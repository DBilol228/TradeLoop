/* Conversation stays in memory and is cleared when the account changes. */
(() => {
  'use strict';
  Object.assign(window.translations, {
    aiTitle:['TradeLoop assistant','Помощник TradeLoop','Ёвари TradeLoop'],
    aiOpen:['Ask the assistant','Спросить помощника','Аз ёвар пурсед'],
    aiIntro:['What are you looking for?','Что вы ищете?','Шумо чиро меҷӯед?'],
    aiHelp:['Find an item, compare values, or understand your next exchange.','Найдите вещь, сравните стоимость или разберитесь, как обменяться.','Ашёро ёбед, арзишҳоро муқоиса кунед ё тарзи мубодиларо омӯзед.'],
    aiSearch:['Find listings in Dushanbe','Найди объявления в Душанбе','Эълонҳоро дар Душанбе ёб'],
    aiMine:['What can I exchange?','Что я могу обменять?','Ман чиро мубодила карда метавонам?'],
    aiHow:['How does an exchange work?','Как проходит обмен?','Мубодила чӣ тавр мегузарад?'],
    aiPlaceholder:['Ask about listings or exchanges…','Спросите об объявлениях или обмене…','Дар бораи эълонҳо ё мубодила пурсед…'],
    aiSend:['Send','Отправить','Фиристодан'],
    aiClear:['New conversation','Новый разговор','Суҳбати нав'],
    aiThinking:['Looking into it…','Смотрю, что можно найти…','Ҷустуҷӯ мекунам…'],
    aiPrivacy:['Messages and relevant listing data are sent to Groq. Answers may contain mistakes.','Сообщения и данные подходящих объявлений передаются Groq. В ответах возможны ошибки.','Паёмҳо ва маълумоти эълонҳои мувофиқ ба Groq фиристода мешаванд. Ҷавобҳо метавонанд хато дошта бошанд.'],
    aiLogin:['Sign in to ask about listings and your exchanges.','Войдите, чтобы спрашивать об объявлениях и своих обменах.','Барои пурсидан дар бораи эълонҳо ва мубодилаҳои худ ворид шавед.'],
    aiSetup:['The assistant is not connected yet. Please try again later.','Помощник ещё не подключён. Попробуйте позже.','Ёвар ҳоло пайваст нашудааст. Баъдтар кӯшиш кунед.'],
    aiLoading:['Connecting to the assistant…','Подключаюсь к помощнику…','Ба ёвар пайваст мешавам…'],
    aiFailure:['Could not get an answer. Your message is still here; please try again.','Не удалось получить ответ. Сообщение сохранено в поле — попробуйте ещё раз.','Ҷавоб гирифта нашуд. Паём дар майдон монд — боз кӯшиш кунед.'],
    aiLimit:['Too many requests. Please wait a minute and try again.','Слишком много запросов. Подождите минуту и повторите.','Дархостҳо зиёданд. Як дақиқа интизор шавед ва боз кӯшиш кунед.'],
    aiTimeout:['The answer took too long. Please try again.','Ответ занял слишком много времени. Попробуйте ещё раз.','Ҷавоб дер шуд. Боз кӯшиш кунед.'],
    aiKeyError:['The assistant connection needs attention. Please try again later.','Подключение помощника требует настройки. Попробуйте позже.','Пайвасти ёвар ба танзим ниёз дорад. Баъдтар кӯшиш кунед.'],
    aiModelError:['The configured AI model is unavailable. The site administrator needs to select an available Groq model and restart the server.','Выбранная модель ИИ недоступна. Администратору нужно выбрать доступную модель Groq и перезапустить сервер.','Модели интихобшудаи зеҳни сунъӣ дастнорас аст. Мудир бояд модели дастраси Groq-ро интихоб карда, серверро аз нав оғоз кунад.'],
    aiYou:['You','Вы','Шумо'],
    aiRelated:['Listings found','Найденные объявления','Эълонҳои ёфтшуда'],
    aiReadOnly:['Helps you choose. You make the exchange.','Помогает выбрать. Обмен подтверждаете вы.','Дар интихоб ёрӣ медиҳад. Мубодиларо шумо тасдиқ мекунед.'],
  });
  const t = window.translate;
  const node = (tag, className, value) => {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (value !== undefined) element.textContent = value;
    return element;
  };
  const symbol = name => `<svg aria-hidden="true"><use href="#i-${name}"/></svg>`;
  const launcher = node('button','ai-launcher');
  launcher.type='button';launcher.id='assistant-launcher';
  launcher.setAttribute('aria-controls','assistant-panel');
  launcher.setAttribute('aria-expanded','false');
  const panel = node('section','ai-panel');
  panel.id='assistant-panel';panel.hidden=true;
  panel.setAttribute('role','dialog');panel.setAttribute('aria-labelledby','assistant-title');
  document.body.append(launcher,panel);
  const state = {userId:null, open:false, configured:null, busy:false, turns:[], messages:[], error:'', draft:'', request:null, version:0};
  const voice=window.createTradeLoopVoice({getContext:()=>state,onChange:()=>render(),onDraft:value=>{
    state.draft=value;const input=document.querySelector('#assistant-input');if(input)input.value=value;
  }});

  function close() {
    voice.reset();
    state.open=false;panel.hidden=true;launcher.setAttribute('aria-expanded','false');launcher.focus();
  }

  function card(item) {
    if (!Number.isSafeInteger(item.id) || item.id<=0) return null;
    const link=node('a','ai-listing');link.href=`#/listing/${item.id}`;
    const photo=node('img');photo.alt='';photo.loading='lazy';
    const url=item.images?.[0]?.image_url;
    photo.src=typeof url==='string' && /^\/media\/listings\/[a-f0-9]+\.(jpg|png|webp)$/.test(url)?url:'/static/assets/no-photo.svg';
    const details=node('span','ai-listing-copy');
    details.append(node('strong','',item.title));
    const amount=new Intl.NumberFormat({en:'en-US',ru:'ru-RU',tg:'tg-TJ'}[document.documentElement.lang],{maximumFractionDigits:2}).format(Number(item.estimated_value)||0);
    details.append(node('small','',`${item.city} · ${amount} USD`));
    link.append(photo,details);
    link.addEventListener('click',close);
    return link;
  }

  function render() {
    launcher.innerHTML=symbol('spark');launcher.append(node('span','',t('aiOpen')));
    launcher.setAttribute('aria-label',t('aiOpen'));
    if (!state.open) return;
    const previousFocus=document.activeElement?.id;
    const selection=document.activeElement?.selectionStart;
    panel.replaceChildren();
    const header=node('div','ai-header');
    const emblem=node('span','ai-emblem');emblem.innerHTML=symbol('spark');
    const title=node('div','ai-title-block');const h2=node('h2','',t('aiTitle'));h2.id='assistant-title';
    title.append(h2,node('p','',t('aiReadOnly')));
    const clear=node('button','icon-button ai-clear');clear.type='button';clear.innerHTML=symbol('trash');clear.title=t('aiClear');clear.setAttribute('aria-label',t('aiClear'));clear.disabled=state.busy||!state.messages.length;
    clear.addEventListener('click',()=>{voice.reset();state.turns=[];state.messages=[];state.error='';state.draft='';render();document.querySelector('#assistant-input')?.focus();});
    const exit=node('button','icon-button');exit.type='button';exit.innerHTML=symbol('close');exit.setAttribute('aria-label',t('close'));exit.addEventListener('click',close);
    header.append(emblem,title,clear,exit);panel.append(header);
    const body=node('div','ai-conversation');body.id='assistant-conversation';body.setAttribute('aria-busy',String(state.busy));
    if (!state.userId) {
      const gate=node('div','ai-welcome');gate.append(node('h3','',t('aiIntro')),node('p','',t('aiLogin')));
      const login=node('a','button button-blue',t('login'));login.href='#/login';login.addEventListener('click',close);gate.append(login);body.append(gate);panel.append(body);return;
    }
    if (!state.messages.length) {
      const intro=node('div','ai-welcome');intro.append(node('span','eyebrow','TradeLoop AI'),node('h3','',t('aiIntro')),node('p','',t('aiHelp')));
      const suggestions=node('div','ai-suggestions');
      for (const key of ['aiSearch','aiMine','aiHow']) {
        const button=node('button','',t(key));button.type='button';button.disabled=state.configured!==true||state.busy;
        button.addEventListener('click',()=>{state.draft=t(key);render();document.querySelector('#assistant-input')?.focus();});suggestions.append(button);
      }
      intro.append(suggestions);body.append(intro);
    }
    for (const message of state.messages) {
      const bubble=node('article',`ai-message ai-message-${message.role}`);
      bubble.append(node('span','ai-message-author',t(message.role==='user'?'aiYou':'aiTitle')),node('p','',message.content));
      if(message.role==='assistant'){
        const read=node('button','ai-read',t(voice.isReading(message)?'avStopRead':'avRead'));
        read.type='button';read.disabled=state.busy||!voice.canSpeak;read.dataset.voiceRead='';
        read.setAttribute('aria-pressed',String(voice.isReading(message)));
        if(!voice.canSpeak)read.title=t('avNoVoice');
        read.addEventListener('click',()=>voice.read(message));bubble.append(read);
      }
      body.append(bubble);
      if (message.listings?.length) {
        const results=node('div','ai-results');results.append(node('p','ai-results-label',t('aiRelated')));
        for (const item of message.listings) { const result=card(item);if(result)results.append(result); }
        body.append(results);
      }
    }
    const status=node('p','ai-status');status.setAttribute('role','status');status.setAttribute('aria-live','polite');
    if (state.busy) status.textContent=t('aiThinking');
    else if (state.error) {status.textContent=t(state.error);status.classList.add('ai-status-error');}
    else if (state.configured===false) status.textContent=t('aiSetup');
    else if (state.configured===null) status.textContent=t('aiLoading');
    body.append(status);panel.append(body);
    const form=node('form','ai-composer');form.id='assistant-form';
    const label=node('label','sr-only',t('aiPlaceholder'));label.htmlFor='assistant-input';
    const input=node('textarea');input.id='assistant-input';input.name='message';input.rows=2;input.maxLength=2000;input.required=true;
    input.placeholder=t('aiPlaceholder');input.value=state.draft;input.disabled=state.busy||state.configured!==true;
    input.readOnly=voice.listening;
    input.addEventListener('input',()=>{state.draft=input.value;});
    input.addEventListener('keydown',event=>{if(event.key==='Enter'&&!event.shiftKey&&!event.isComposing){event.preventDefault();form.requestSubmit();}});
    const send=node('button','button button-blue compact',t('aiSend'));send.type='submit';send.disabled=state.busy||state.configured!==true||voice.listening;
    form.append(label,input,send);form.addEventListener('submit',submit);
    panel.append(form);
    const controls=node('div','ai-voice-controls');
    const mic=node('button','ai-mic',t(voice.listening?'avStopMic':'avMic'));mic.type='button';mic.id='assistant-mic';
    mic.disabled=state.busy||state.configured!==true||!voice.canRecord;mic.setAttribute('aria-pressed',String(voice.listening));
    mic.title=t(voice.micUnavailable||'avMic');mic.addEventListener('click',()=>voice.startRecording());
    const languageLabel=node('label','ai-voice-language',t('avLanguageLabel'));
    const language=node('select');language.id='assistant-voice-language';language.disabled=state.busy;
    for(const [value,label] of [['en','English'],['ru','Русский']]){
      const option=node('option','',label);option.value=value;option.selected=voice.language===value;language.append(option);
    }
    language.addEventListener('change',()=>voice.setLanguage(language.value));languageLabel.append(language);
    controls.append(mic,languageLabel);panel.append(controls);
    const voiceStatus=node('p','ai-voice-status',voice.notice?t(voice.notice):voice.micUnavailable?t(voice.micUnavailable):'');
    voiceStatus.setAttribute('role','status');voiceStatus.setAttribute('aria-live','polite');panel.append(voiceStatus);
    const privacy=node('details','ai-voice-privacy');privacy.append(node('summary','',t('avPrivacy').split('.')[0]),node('p','',t('avPrivacy')));
    panel.append(privacy,node('p','ai-privacy',t('aiPrivacy')));
    requestAnimationFrame(()=>{
      if (!state.open) return;
      if(state.messages.length) body.scrollTop=body.scrollHeight;
      if(previousFocus==='assistant-input'&&!input.disabled){input.focus();if(typeof selection==='number')input.setSelectionRange(selection,selection);}
    });
  }

  async function status() {
    try {state.configured=Boolean((await api('/assistant/status')).configured);state.error='';}
    catch {state.configured=null;state.error='aiFailure';}
    render();
  }

  async function submit(event) {
    event.preventDefault();
    event.stopPropagation();
    const message=state.draft.trim();
    if(!message||state.busy||!state.userId||!state.configured)return;
    if(voice.listening)return;
    voice.reset();
    state.busy=true;state.error='';state.draft='';
    state.messages.push({role:'user',content:message});
    const version=++state.version;
    const controller=new AbortController();state.request=controller;
    const timer=setTimeout(()=>controller.abort(),90000);
    render();
    try {
      const parts=location.hash.replace(/^#\/?/,'').split('/');
      const listingId=parts[0]==='listing'&&/^\d+$/.test(parts[1]||'')?Number(parts[1]):null;
      const result=await api('/assistant/chat',{method:'POST',signal:controller.signal,json:{message,history:state.turns.slice(-10),language:document.documentElement.lang,listing_id:listingId}});
      if(version!==state.version)return;
      if(typeof result?.answer!=='string')throw new Error('Invalid response');
      state.turns.push({role:'user',content:message},{role:'assistant',content:result.answer.slice(0,4000)});
      state.turns=state.turns.slice(-10);
      state.messages.push({role:'assistant',content:result.answer,listings:Array.isArray(result.listings)?result.listings:[]});
      // Keep the panel bounded, with no browser storage of conversation text.
      state.messages=state.messages.slice(-20);
    } catch(error) {
      if(version!==state.version)return;
      state.messages.pop();state.draft=message;
      state.error=error.status===429?'aiLimit':error.status===504||error.name==='AbortError'?'aiTimeout':error.message==='assistant_not_configured'?'aiSetup':error.message==='assistant_key_error'?'aiKeyError':error.message==='assistant_model_error'?'aiModelError':error.status===401?'sessionExpired':error.status===403?'denied':'aiFailure';
      if(error.message==='assistant_not_configured')state.configured=false;
    } finally {
      clearTimeout(timer);
      if(version===state.version){state.busy=false;state.request=null;render();document.querySelector('#assistant-input')?.focus();}
    }
  }

  launcher.addEventListener('click',()=>{
    if(state.open){close();return;}
    state.open=true;panel.hidden=false;launcher.setAttribute('aria-expanded','true');render();
    if(state.userId)status();
    requestAnimationFrame(()=>{(document.querySelector('#assistant-input:not(:disabled)')||panel.querySelector('button:not(:disabled),a'))?.focus();});
  });
  document.addEventListener('keydown',event=>{if(event.key==='Escape'&&state.open){event.preventDefault();close();}});
  window.tradeLoopAssistant={sync(userId){
    voice.syncLanguage();
    if(userId!==state.userId){
      voice.reset();
      state.version++;state.request?.abort();state.request=null;state.busy=false;state.userId=userId;state.turns=[];state.messages=[];state.draft='';state.error='';state.configured=null;
      if(state.open&&userId)status();
    }
    render();
  }};
  window.addEventListener('pagehide',()=>voice.reset());
  document.addEventListener('visibilitychange',()=>{if(document.hidden){voice.reset();render();}});
  window.tradeLoopAssistant.sync(typeof S!=='undefined'?(S.user?.id||null):null);
})();
