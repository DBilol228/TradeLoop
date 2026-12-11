(() => {
'use strict';
Object.assign(window.translations, {
 bundleMore:['Load more items','Загрузить ещё вещи','Ашёи бештар'],
 aiSearch:['AI search','AI-поиск','Ҷустуҷӯи AI'],
 aiSearchHelp:['Understands synonyms and item models. Requires sign-in.','Понимает синонимы и модели вещей. Нужен вход.','Синонимҳо ва моделҳоро мефаҳмад. Ворид шавед.'],
 aiFallback:['AI is unavailable. Showing regular search results.','AI недоступен. Показаны результаты обычного поиска.','AI дастнорас аст. Натиҷаи ҷустуҷӯи оддӣ.'],
 aiPhotos:['AI draft from photos','AI-черновик по фото','Пешнависи AI аз аксҳо'],
 aiPhotoHelp:['Up to 3 photos are sent to Groq. Review the draft and estimated USD price before publishing.','До 3 фото передаются Groq. Проверьте черновик и примерную цену в USD перед публикацией.','То 3 акс ба Groq фиристода мешавад. Пешнавис ва нархи тахминиро пеш аз нашр санҷед.'],
 aiLoading:['Preparing a draft…','Готовлю черновик…','Пешнавис омода мешавад…'],
 aiApply:['Apply draft','Применить черновик','Истифодаи пешнавис'],
 aiRetry:['Recognize photos again','Распознать фото ещё раз','Шинохти дубораи аксҳо'],
 aiReview:['AI draft is ready. Check all fields; the price is an estimate.','AI-черновик готов. Проверьте поля; цена приблизительная.','Пешнависи AI омода аст. Майдонҳоро санҷед; нарх тахминист.'],
 aiChanged:['You edited the form. Review the suggestion and apply it if needed.','Вы изменили форму. Проверьте предложение и примените при необходимости.','Шумо шаклро тағйир додед. Пешниҳодро санҷед.'],
 multiHelp:['Choose 1–10 items on each side. Values do not have to match. All requested items must belong to the same person.','Выберите 1–10 вещей с каждой стороны. Стоимость может отличаться. Все запрашиваемые вещи должны принадлежать одному человеку.','Аз ҳар тараф 1–10 ашё интихоб кунед. Нархҳо метавонанд фарқ кунанд. Ашёи дархостшуда аз як шахс бошад.'],
 multiSelection:['Choose at least one and at most ten items on each side.','Выберите от одной до десяти вещей с каждой стороны.','Аз ҳар тараф аз як то даҳ ашё интихоб кунед.'],
 aiExpenses:['AI expenses','Расходы AI','Хароҷоти AI'],
 aiBillingNote:['Estimated cost uses configured per-model rates. Actual Groq billing is not available here. A dash means the rate or token count is unknown.','Расчёт по настроенным тарифам моделей. Фактический счёт Groq здесь недоступен. Прочерк означает неизвестный тариф или число токенов.','Ҳисоб аз тарифҳои танзимшуда. Ҳисоби воқеии Groq дастрас нест. Хатча маънои маълумоти номаълумро дорад.'],
 aiRequests:['Requests','Запросы','Дархостҳо'], aiTokens:['Tokens','Токены','Токенҳо'], aiEstimate:['Estimated USD','Расчётная сумма USD','Маблағи тахминӣ USD'],
 aiOperation:['Feature','Функция','Вазифа'], aiErrors:['Errors','Ошибки','Хатоҳо'], aiDays:['Last 30 days','Последние 30 дней','30 рӯзи охир'],
 aiPriced:['Requests with a cost estimate','Запросов с расчётом стоимости','Дархостҳо бо ҳисоби нарх']
});
const tr=key=>window.translate(key);
 let searchMode='',draft=null,draftVersion=0;
const snapshot=form=>JSON.stringify([...new FormData(form)].filter(([key])=>!key.startsWith('pref_')));
async function search(slug,filters,params){
 searchMode='';
 if(S.user&&filters.search?.trim()&&filters.ai!=='off'){
  const body={category:slug,query:filters.search.trim(),limit:12,offset:S.page*12,sort:filters.sort||'newest'};
  for(const [key,value] of Object.entries(filters))if(value!==''&&!['search','ai','sort'].includes(key))body[key]=value;
  const result=await api('/ai/search',{method:'POST',json:body});searchMode=result.mode;return result;
 }
 return api(`/${slug==='all'?'listings':slug}?${params}`);
}
function mount(){
 const filter=$('#catalog-filters');
 if(filter){
  const slug=route().parts[1]||'all',selected=S.filter[slug]?.ai!=='off';
  $('[name="search"]',filter).closest('.field').insertAdjacentHTML('afterend',`<label class="ai-control"><input type="checkbox" id="ai-search-toggle" ${selected?'checked':''} ${S.user?'':'disabled'}>${icon('spark')} ${tr('aiSearch')}</label><input type="hidden" name="ai" value="${selected?'on':'off'}"><p class="small-text muted">${tr('aiSearchHelp')}</p>`);
  if(searchMode==='literal_fallback')$('.results-area').insertAdjacentHTML('afterbegin',`<p class="ai-note" role="status">${tr('aiFallback')}</p>`);
 }
 const form=$('#listing-form');
 if(form){
  draftVersion++;draft=null;
  $('#new-photo-previews').insertAdjacentHTML('beforebegin',`<label class="ai-control"><input type="checkbox" id="ai-photo-toggle" ${form.dataset.id?'':'checked'}>${icon('spark')} ${tr('aiPhotos')}</label><p class="small-text muted">${tr('aiPhotoHelp')}</p><div id="ai-draft" class="ai-note ai-draft" role="status"></div><button type="button" class="button button-outline compact" data-ai-retry>${tr('aiRetry')}</button>`);
 }
 if(S.view==='admin'||route().parts[0]==='admin'){
  const nav=$('.admin-tabs');if(nav&&!nav.querySelector('[href="#/admin/ai-usage"]'))nav.insertAdjacentHTML('beforeend',link('admin/ai-usage',tr('aiExpenses'),'tab'));
 }
 updateTotals();
}
function applyDraft(overwrite=false){
 const form=$('#listing-form');if(!form||!draft)return;
 const set=(name,value)=>{const el=form.elements.namedItem(name);if(el&&value!==null&&value!==undefined&&(overwrite||!el.value))el.value=value;};
 if(!form.dataset.id&&draft.category_id&&(overwrite||!form.elements.title.value)){
  if(Number(form.elements.category_id.value)!==draft.category_id){
   const retained={brand:form.elements.namedItem('brand')?.value,model:form.elements.namedItem('model')?.value};
   form.elements.category_id.value=draft.category_id;refreshEditorCategory();
   if(!overwrite)for(const [key,value] of Object.entries(retained))if(value)set(key,value);
  }
  set('subcategory_id',draft.subcategory_id);
 }
 for(const key of ['title','description','estimated_value','brand','model'])set(key,draft[key]);
 const summary=$('#editor-summary-value');if(summary)summary.textContent=money(form.elements.estimated_value.value);
}
async function photosChanged(){
 const form=$('#listing-form'),output=$('#ai-draft');
 if(!form||!output||!$('#ai-photo-toggle')?.checked)return;
 const files=S.editor.selectedFiles.slice(0,3);if(!files.length)return;
 const version=++draftVersion,uid=S.user.id,before=snapshot(form);
 output.textContent=tr('aiLoading');
 try{
  const body=new FormData();files.forEach(file=>body.append('files',file));body.append('language',document.documentElement.lang);
  const result=await api('/ai/listing-draft',{method:'POST',body});
  if(version!==draftVersion||!form.isConnected||S.user?.id!==uid||!$('#ai-photo-toggle')?.checked)return;
  draft=result;const changed=snapshot(form)!==before;
  if(!changed)applyDraft(false);
  output.innerHTML=`<strong>${tr('aiReview')}</strong><p>${h(result.title)}${result.estimated_value!==null?' · '+money(result.estimated_value):''}</p><p>${h(result.note)}</p>${changed?`<p>${tr('aiChanged')}</p>`:''}<button type="button" class="button button-outline compact" data-ai-apply>${tr('aiApply')}</button>`;
 }catch(error){if(version===draftVersion&&form.isConnected)output.textContent=errorText(error);}
}
function choices(items,name,checked){
 return `<div class="bundle-picks">${items.map(item=>`<label class="offer-choice"><input type="checkbox" name="${name}" value="${item.id}" data-value="${item.estimated_value}" ${checked.includes(item.id)?'checked':''}><img src="${h(imageFor(item))}" alt="${h(item.title)}"><span><strong>${h(item.title)}</strong><small>${money(item.estimated_value)}</small></span></label>`).join('')}</div>`;
}
function moreItems(page,url,name){
 const offset=Number(page.offset||0)+page.items.length;
 return offset<page.total?`<button type="button" class="button button-outline compact" data-bundle-more data-url="${h(url)}" data-offset="${offset}" data-side="${name}">${tr('bundleMore')}</button><p class="bundle-error form-error" role="alert"></p>`:'';
}
async function loadMoreItems(button){
 const form=button.closest('#offer-form'),uid=S.user?.id,side=button.dataset.side;
 if(!form||button.disabled)return;
 button.disabled=true;
 const error=button.parentElement.querySelector('.bundle-error');if(error)error.textContent='';
 try{
  const separator=button.dataset.url.includes('?')?'&':'?';
  const page=await api(`${button.dataset.url}${separator}limit=100&offset=${Number(button.dataset.offset)}`);
  if(!form.isConnected||S.user?.id!==uid)return;
  const picks=button.parentElement.querySelector('.bundle-picks');
  const known=new Set($$(`input[name="${side}"]`,picks).map(input=>Number(input.value)));
  const items=page.items.filter(item=>item.status==='available'&&!known.has(item.id));
  const holder=document.createElement('div');holder.innerHTML=choices(items,side,[]);
  picks.append(...holder.firstElementChild.children);
  const offset=Number(button.dataset.offset)+page.items.length;button.dataset.offset=offset;
  if(!page.items.length||offset>=page.total)button.remove();
 }catch(failure){if(form.isConnected&&S.user?.id===uid&&error)error.textContent=errorText(failure);}
 finally{if(button.isConnected)button.disabled=false;}
}
async function offerView(id){
 const target=await getListing(id);
 if(target.owner_id===S.user.id||target.status!=='available')return accountLayout(empty(tr('conflict')),'trades');
 const [mine,theirs]=await Promise.all([api('/listings/mine?status=available&limit=100'),api(`/users/${target.owner_id}/listings?limit=100`)]);
 const items=theirs.items.filter(item=>item.status==='available');if(!items.some(item=>item.id===target.id))items.unshift(target);
 return accountLayout(`${heading('MultiSwap',tr('multiHelp'))}${mine.items.length?`<form id="offer-form" data-target="${target.id}"><div class="bundle-columns"><section class="panel editor-panel"><h2>${tr('yourItem')}</h2>${choices(mine.items,'offered_listing_id',[])}${moreItems(mine,'/listings/mine?status=available','offered_listing_id')}<strong data-bundle-total="offered_listing_id"></strong></section><section class="panel editor-panel"><h2>${tr('otherItem')}</h2>${choices(items,'requested_listing_id',[target.id])}${moreItems(theirs,`/users/${target.owner_id}/listings`,'requested_listing_id')}<strong data-bundle-total="requested_listing_id"></strong></section></div><section class="panel editor-panel"><label class="field"><span>${tr('comment')}</span><textarea name="comment" rows="3" maxlength="2000"></textarea></label><p class="form-error" role="alert"></p><button class="button button-blue" type="submit">${tr('sendOffer')}</button></section></form>`:empty(tr('empty'),tr('needListing'),link('create',tr('create')))}`,'trades');
}
function updateTotals(){for(const name of ['offered_listing_id','requested_listing_id']){
 const el=$(`[data-bundle-total="${name}"]`);if(!el)continue;
 const inputs=$$(`[name="${name}"]:checked`);el.textContent=`${inputs.length}/10 · ${money(inputs.reduce((sum,i)=>sum+Number(i.dataset.value),0))}`;
}}
async function submitOffer(form){
 const data=new FormData(form),offered=data.getAll('offered_listing_id').map(Number),requested=data.getAll('requested_listing_id').map(Number);
 if(!offered.length||!requested.length||offered.length>10||requested.length>10)throw new Error(tr('multiSelection'));
 const trade=await api('/trades',{method:'POST',json:{offered_listing_ids:offered,requested_listing_ids:requested,comment:String(data.get('comment')).trim()||null}});
 S.cache.clear();toast(tr('offerSent'));go(`trades/${trade.id}`);
}
function comparison(offered,requested){
 const a=offered.reduce((s,i)=>s+Number(i.estimated_value),0),b=requested.reduce((s,i)=>s+Number(i.estimated_value),0),diff=Math.abs(a-b),pct=Math.max(a,b)?diff/Math.max(a,b)*100:0;
 return {offered_value:a,requested_value:b,value_difference:diff,percentage_difference:pct,closeness_score:Math.round(100-pct),currency:'USD'};
}
async function tradeView(id){
 const trade=await api(`/trades/${Number(id)}`),{offeredItems,requestedItems}=await tradeItems(trade);
 return accountLayout(`${heading(tr('tradeDetails'),date(trade.created_at),statusBadge(trade.status))}<p class="ai-note">MultiSwap · ${offeredItems.length} ↔ ${requestedItems.length} · ${tr('multiHelp')}</p><div class="bundle-columns">${[offeredItems,requestedItems].map(items=>`<div class="bundle-column">${items.map(item=>miniItem(item,tr(item.owner_id===S.user.id?'yourItem':'otherItem'))).join('')}</div>`).join('')}</div><div class="trade-detail-layout"><section class="panel editor-panel"><h2>${tr('timeline')}</h2><ol class="trade-timeline">${[[true,'offerCreated'],[['accepted','completed'].includes(trade.status),'itemsReserved'],[trade.sender_confirmed,'senderConfirmed'],[trade.receiver_confirmed,'receiverConfirmed'],[trade.status==='completed','bothConfirmed']].map(([done,key])=>`<li class="${done?'done':''}"><span>${done?icon('check'):''}</span>${tr(key)}</li>`).join('')}</ol>${trade.comment?`<p class="detail-description">${h(trade.comment)}</p>`:''}<div class="stack-actions">${tradeButtons(trade)}<button class="button button-outline" data-open-chat>${tr('chatWrite')}</button></div><p class="muted">${tr('confirmationHelp')}</p></section>${comparisonPanel(comparison(offeredItems,requestedItems))}</div>${await window.tradeLoopDisputes.panel(trade)}${window.tradeLoopReviews.tradePanel(trade)}${window.tradeLoopChat.markup(trade)}`,'trades');
}
const cost=value=>value===null||value===undefined?'—':Number(value).toFixed(6);
async function adminPage(){
 const data=await api(`/admin/ai-usage?days=30&limit=20&offset=${S.page*20}`),totals=data.totals;
 const nav=`<div class="admin-tabs">${[['overview','statistics'],['users','users'],['listings','listings'],['trades','trades'],['categories','categories'],['reports','reports'],['disputes','disputes'],['ai-usage','aiExpenses']].map(([value,key])=>link('admin/'+value,tr(key),'tab '+(value==='ai-usage'?'selected':''))).join('')}</div>`;
 return accountLayout(`${heading(tr('aiExpenses'),tr('aiDays'))}${nav}<p class="ai-note">${tr('aiBillingNote')}</p><div class="ai-metrics">${[[tr('aiRequests'),totals.requests],[tr('aiTokens'),totals.prompt_tokens===null?'—':Number(totals.prompt_tokens)+Number(totals.completion_tokens)],[tr('aiEstimate'),cost(totals.estimated_cost_usd)]].map(([label,value])=>`<article class="panel"><span>${label}</span><strong>${h(value)}</strong></article>`).join('')}</div><p>${tr('aiPriced')}: ${totals.priced_requests}/${totals.requests} · ${tr('aiErrors')}: ${totals.errors}</p><section class="panel">${table([tr('model'),tr('aiOperation'),tr('aiRequests'),tr('aiTokens'),tr('aiEstimate')],data.groups.map(row=>`<tr><td>${h(row.model)}</td><td>${h(row.operation)}</td><td>${row.requests}</td><td>${row.prompt_tokens===null?'—':Number(row.prompt_tokens)+Number(row.completion_tokens)}</td><td>${cost(row.estimated_cost_usd)}</td></tr>`))}</section><section class="panel editor-panel"><h2>${tr('aiRequests')}</h2>${table([tr('date'),tr('user'),tr('aiOperation'),tr('model'),tr('status'),tr('aiEstimate')],data.records.map(row=>`<tr><td>${date(row.created_at)}</td><td>${row.user_id===null?'—':'#'+row.user_id}</td><td>${h(row.operation)}</td><td>${h(row.model)}</td><td>${h(row.status)}</td><td>${cost(row.estimated_cost_usd)}</td></tr>`))}</section>${pagination(S.page*20+data.records.length,totals.requests,S.page)}`,'admin');
}
document.addEventListener('change',event=>{
 if(event.target.id==='ai-search-toggle')$('#catalog-filters [name="ai"]').value=event.target.checked?'on':'off';
 if(event.target.id==='ai-photo-toggle'){if(event.target.checked)photosChanged();else draftVersion++;}
});
document.addEventListener('click',event=>{
 const more=event.target.closest('[data-bundle-more]');if(more){event.preventDefault();event.stopImmediatePropagation();loadMoreItems(more);return;}
 if(event.target.closest('[data-ai-retry]'))photosChanged();
 if(event.target.closest('[data-ai-apply]')&&draft)applyDraft(true);
});
window.tradeLoopAI={search,mount,photosChanged,offerView,submitOffer,updateTotals,tradeView,adminPage};
})();
