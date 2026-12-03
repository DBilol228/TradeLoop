/* Private trade chat. Drafts live only in memory and clear on account changes. */
(() => {
  'use strict';
  Object.assign(window.translations, {
    tradeChat:['Trade chat','Чат обмена','Чати мубодила'],
    chatHelp:['Discuss the exchange here. Only the two participants can read these messages.','Обсудите условия здесь. Переписку видят только два участника обмена.','Шартҳоро ин ҷо муҳокима кунед. Паёмҳоро танҳо ду иштирокчии мубодила мебинанд.'],
    chatWrite:['Write a message','Написать','Навиштан'],
    chatPlaceholder:['Your message…','Ваше сообщение…','Паёми шумо…'],
    chatSend:['Send','Отправить','Фиристодан'],
    chatSending:['Sending…','Отправка…','Фиристодан…'],
    chatEmpty:['No messages yet. Start the conversation.','Пока нет сообщений. Начните разговор.','Ҳоло паём нест. Суҳбатро оғоз кунед.'],
    chatOlder:['Earlier messages','Предыдущие сообщения','Паёмҳои пешина'],
    chatUnavailable:['Messages could not be loaded. Retrying automatically.','Не удалось загрузить сообщения. Повторяем попытку автоматически.','Паёмҳо бор нашуданд. Боз кӯшиш мекунем.'],
    chatUnread:['Unread messages','Непрочитанные сообщения','Паёмҳои хонданашуда'],
    chatSent:['Sent','Отправлено','Фиристода шуд'],
    chatRead:['Read','Прочитано','Хонда шуд'],
  });
  let owner=null, generation=0, active=null, counts={}, badgeBusy=false;
  const drafts=new Map();
  const tr=key=>window.translate(key);
  function sync(userId) {
    if(owner!==userId){owner=userId;generation++;active=null;counts={};drafts.clear();badgeBusy=false;}
    if(active&&(route().parts[0]!=='trades'||Number(route().parts[1])!==active.id))active=null;
  }
  function markup(trade) {
    return `<section id="trade-chat" class="panel trade-chat" data-chat-trade="${trade.id}"><div class="section-heading"><h2>${tr('tradeChat')}</h2><span class="chat-unread" data-chat-count="${trade.id}" hidden></span></div><p class="muted chat-help">${tr('chatHelp')}</p><button type="button" class="text-button" id="chat-older" hidden>${tr('chatOlder')}</button><div id="chat-messages" class="chat-messages" role="log" aria-label="${tr('tradeChat')}" aria-live="polite"><p class="muted">${tr('loading')}</p></div><p id="chat-status" class="form-error" role="status"></p><form id="trade-chat-form"><label for="chat-body">${tr('chatWrite')}</label><textarea id="chat-body" name="body" rows="3" maxlength="2000" required placeholder="${tr('chatPlaceholder')}"></textarea><div class="chat-compose-footer"><span id="chat-length" class="muted">0 / 2000</span><button type="submit" class="button button-blue">${tr('chatSend')}</button></div></form></section>`;
  }
  function badges() {
    document.querySelectorAll('[data-chat-count]').forEach(node=>{
      const count=counts[node.dataset.chatCount]||0;
      node.hidden=!count;node.textContent=`${tr('chatUnread')}: ${count}`;
    });
    document.querySelectorAll('.workspace-sidebar a[href="#/trades"] .chat-total').forEach(node=>node.remove());
    const nav=document.querySelector('.workspace-sidebar a[href="#/trades"]');
    const total=Object.values(counts).reduce((sum,count)=>sum+count,0);
    if(nav&&total){const badge=document.createElement('span');badge.className='chat-total';badge.textContent=String(total);badge.title=tr('chatUnread');nav.append(badge);}
  }
  async function unread() {
    if(!owner||badgeBusy||document.hidden)return;
    const version=generation;badgeBusy=true;
    try{const data=await api('/chat/unread');if(version===generation){counts=data.trades;badges();}}
    catch{}finally{if(version===generation)badgeBusy=false;}
  }
  function current(chat){return active===chat&&chat.version===generation&&!!document.querySelector('#trade-chat');}
  function draw(chat, forceBottom=false) {
    if(!current(chat))return;
    const list=document.querySelector('#chat-messages');
    const nearBottom=list.scrollHeight-list.scrollTop-list.clientHeight<90;
    const markup=chat.messages.length?chat.messages.map(message=>{
      const mine=message.sender_id===owner;
      const stamp=new Intl.DateTimeFormat(locale(),{dateStyle:'short',timeStyle:'short'}).format(new Date(message.created_at));
      return `<article class="chat-message ${mine?'chat-mine':''}"><p>${h(message.body)}</p><div class="chat-meta"><time datetime="${h(message.created_at)}">${h(stamp)}</time>${mine?`<span>${tr(message.read_at?'chatRead':'chatSent')}</span>`:''}</div></article>`;
    }).join(''):`<p class="muted chat-empty">${tr('chatEmpty')}</p>`;
    if(list.innerHTML!==markup)list.innerHTML=markup;
    if(forceBottom||nearBottom)list.scrollTop=list.scrollHeight;
    document.querySelector('#chat-older').hidden=!chat.more;
  }
  async function markRead(chat) {
    if(!current(chat)||chat.readBusy||document.hidden)return;
    const panel=document.querySelector('#chat-messages'),rect=panel.getBoundingClientRect();
    if(rect.top>=innerHeight||rect.bottom<=0||panel.scrollHeight-panel.scrollTop-panel.clientHeight>90)return;
    const incoming=chat.messages.filter(message=>message.sender_id!==owner&&!message.read_at);
    if(!incoming.length)return;
    const through=Math.max(...chat.messages.map(message=>message.id));chat.readBusy=true;
    try{await api(`/trades/${chat.id}/messages/read`,{method:'POST',json:{through_id:through}});
      if(current(chat)){incoming.forEach(message=>message.read_at=new Date().toISOString());await unread();}
    }catch{}finally{chat.readBusy=false;}
  }
  async function poll(chat) {
    if(!current(chat)||chat.busy||document.hidden)return;
    chat.busy=true;
    try{
      // Refresh the latest window as well, so read receipts update without reloading.
      const latest=await api(`/trades/${chat.id}/messages?limit=50`);
      if(!current(chat))return;
      const byId=new Map(chat.messages.map(message=>[message.id,message]));
      // Fetch any gap when more than one page arrived between polls.
      if(chat.loaded&&chat.messages.length&&latest.length&&latest[0].id>chat.messages.at(-1).id){
        let cursor=chat.messages.at(-1).id;
        while(current(chat)){
          const next=await api(`/trades/${chat.id}/messages?after_id=${cursor}&limit=100`);
          if(!current(chat))return;
          next.forEach(message=>byId.set(message.id,message));
          if(next.length<100)break;
          cursor=next.at(-1).id;
        }
      }
      latest.forEach(message=>byId.set(message.id,message));
      const first=!chat.loaded;if(first)chat.more=latest.length===50;
      chat.messages=[...byId.values()].sort((a,b)=>a.id-b.id);chat.loaded=true;
      document.querySelector('#chat-status').textContent='';draw(chat,first);await markRead(chat);
    }catch(error){if(current(chat))document.querySelector('#chat-status').textContent=tr('chatUnavailable');}
    finally{chat.busy=false;}
  }
  function mount() {
    sync(S.user?.id||null);badges();unread();
    const panel=document.querySelector('#trade-chat');
    if(!panel||!owner){active=null;return;}
    const id=Number(panel.dataset.chatTrade);
    if(!active||active.id!==id)active={id,version:generation,messages:[],loaded:false,more:false,busy:false,readBusy:false,sending:false};
    const chat=active,textarea=document.querySelector('#chat-body');
    textarea.value=drafts.get(id)?.body||'';
    textarea.disabled=chat.sending;
    document.querySelector('#trade-chat-form button').disabled=chat.sending;
    document.querySelector('#chat-length').textContent=`${textarea.value.length} / 2000`;
    if(chat.loaded)draw(chat,true);
    poll(chat);
    document.querySelector('#chat-messages').addEventListener('scroll',()=>markRead(chat),{passive:true});
    document.querySelector('#chat-older').onclick=async()=>{
      if(!current(chat)||chat.busy||!chat.messages.length)return;
      chat.busy=true;const button=document.querySelector('#chat-older');button.disabled=true;
      try{
        const messages=await api(`/trades/${id}/messages?before_id=${chat.messages[0].id}&limit=50`);
        if(!current(chat))return;
        const list=document.querySelector('#chat-messages'),height=list.scrollHeight;
        chat.messages=[...messages,...chat.messages];chat.more=messages.length===50;draw(chat);
        list.scrollTop=list.scrollHeight-height;
      }catch(error){if(current(chat))document.querySelector('#chat-status').textContent=errorText(error);}
      finally{chat.busy=false;if(button.isConnected)button.disabled=false;}
    };
  }
  document.addEventListener('input',event=>{
    if(event.target.id!=='chat-body'||!active)return;
    drafts.set(active.id,{body:event.target.value,client_id:crypto.randomUUID()});
    document.querySelector('#chat-length').textContent=`${event.target.value.length} / 2000`;
  });
  document.addEventListener('click',event=>{
    if(event.target.closest('[data-open-chat]')){event.preventDefault();document.querySelector('#trade-chat')?.scrollIntoView({behavior:'smooth',block:'start'});document.querySelector('#chat-body')?.focus({preventScroll:true});}
  });
  document.addEventListener('submit',async event=>{
    if(event.target.id!=='trade-chat-form')return;
    event.preventDefault();const chat=active;if(!chat||chat.sending)return;
    const draft=drafts.get(chat.id);if(!draft?.body.trim())return;
    const button=event.target.querySelector('button'),textarea=event.target.querySelector('textarea');
    chat.sending=true;button.disabled=true;textarea.disabled=true;button.textContent=tr('chatSending');
    try{
      const message=await api(`/trades/${chat.id}/messages`,{method:'POST',json:{body:draft.body.trim(),client_id:draft.client_id}});
      if(!current(chat))return;
      drafts.delete(chat.id);textarea.value='';document.querySelector('#chat-length').textContent='0 / 2000';
      if(!chat.messages.some(item=>item.id===message.id))chat.messages.push(message);
      chat.messages.sort((a,b)=>a.id-b.id);document.querySelector('#chat-status').textContent='';draw(chat,true);await poll(chat);
    }catch(error){if(current(chat))document.querySelector('#chat-status').textContent=errorText(error);}
    finally{chat.sending=false;if(button.isConnected){button.disabled=false;textarea.disabled=false;button.textContent=tr('chatSend');}}
  });
  document.addEventListener('visibilitychange',()=>{if(!document.hidden){unread();if(active)poll(active);}});
  window.addEventListener('scroll',()=>{if(active)markRead(active);},{passive:true});
  setInterval(()=>{sync(S.user?.id||null);if(active)poll(active);},3000);
  setInterval(unread,10000);
  window.tradeLoopChat={markup,mount,sync};
})();
