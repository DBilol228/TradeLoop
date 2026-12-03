(() => {
Object.assign(window.translations,{reports:['Reports','Жалобы','Шикоятҳо'],reportListing:['Report listing','Пожаловаться','Шикоят кардан'],reportReason:['Describe the problem (10–2000 characters)','Опишите проблему (10–2000 символов)','Мушкилиро тавсиф кунед (10–2000 аломат)'],reportSent:['Report submitted','Жалоба отправлена','Шикоят фиристода шуд'],reportReply:['Administrator response','Ответ администратора','Ҷавоби мудир'],reportResolve:['Resolve','Рассмотрено','Баррасӣ шуд'],reportDismiss:['Dismiss','Отклонить','Рад кардан'],reportPending:['Pending','На рассмотрении','Дар баррасӣ'],reportResolved:['Resolved','Рассмотрено','Баррасӣ шуд'],reportDismissed:['Dismissed','Отклонено','Рад шуд']});
'use strict';
const tr=key=>window.translate(key),drafts=new Map(),pending=new Set();
let account=null,generation=0;
function sync(id){if(account!==id){account=id;generation++;drafts.clear();pending.clear();}}
function key(form){return form.dataset.reportListing?'listing:'+form.dataset.reportListing:'decision:'+form.dataset.reportDecision;}
function listing(item){
 if(!S.user||item.owner_id===S.user.id)return '';
 const draft=drafts.get('listing:'+item.id)||'';
 return `<details class="panel editor-panel"><summary>${tr('reportListing')}</summary><form data-report-listing="${item.id}"><label class="field"><span>${tr('reportReason')}</span><textarea name="reason" required minlength="10" maxlength="2000" rows="3">${h(draft)}</textarea></label><p class="form-error" role="alert"></p><button class="button button-outline" ${pending.has('listing:'+item.id)?'disabled':''}>${tr('reportListing')}</button></form></details>`;
}
async function page(admin=false){
 const rows=await api((admin?'/admin/reports':'/reports/mine')+'?limit=20&offset='+S.page*20);
 return accountLayout(`${heading(tr('reports'),'')}${rows.length?rows.map(r=>`<section class="panel editor-panel"><h2>${r.listing_id?link('listing/'+r.listing_id,h(r.listing_title),'text-button'):h(r.listing_title)}</h2><p class="muted">${tr('report'+r.status[0].toUpperCase()+r.status.slice(1))} · ${date(r.created_at)}</p><p class="detail-description">${h(r.reason)}</p>${r.response?`<strong>${tr('reportReply')}</strong><p class="detail-description">${h(r.response)}</p>`:''}${admin&&r.status==='pending'?`<form data-report-decision="${r.id}"><label class="field"><span>${tr('reportReply')}</span><textarea name="response" required minlength="5" maxlength="2000">${h(drafts.get('decision:'+r.id)||'')}</textarea></label><p class="form-error" role="alert"></p><button name="decision" value="resolved" class="button button-blue" ${pending.has('decision:'+r.id)?'disabled':''}>${tr('reportResolve')}</button> <button name="decision" value="dismissed" class="button button-outline" ${pending.has('decision:'+r.id)?'disabled':''}>${tr('reportDismiss')}</button></form>`:''}</section>`).join(''):empty()}${pagination(S.page*20+rows.length,rows.length===20?(S.page+1)*20+1:S.page*20+rows.length,S.page)}`,admin?'admin':'dashboard');
}
document.addEventListener('input',event=>{
 const form=event.target.closest('[data-report-listing],[data-report-decision]');
 if(form)drafts.set(key(form),event.target.value);
});
document.addEventListener('submit',async event=>{
 const form=event.target;
 if(!form.matches('[data-report-listing],[data-report-decision]'))return;
 event.preventDefault();const formKey=key(form);if(pending.has(formKey))return;
 const version=generation,hash=location.hash,values=new FormData(form),decision=event.submitter?.value;
 pending.add(formKey);form.querySelectorAll('button').forEach(button=>button.disabled=true);
 form.querySelector('.form-error').textContent='';
 try{
  if(form.dataset.reportListing){
   await api(`/listings/${form.dataset.reportListing}/reports`,{method:'POST',json:{reason:values.get('reason')}});
   if(version!==generation)return;
   drafts.delete(formKey);
   if(form.isConnected)form.replaceWith(Object.assign(document.createElement('p'),{textContent:tr('reportSent')}));
  }else{
   await api(`/admin/reports/${form.dataset.reportDecision}`,{method:'PATCH',json:{status:decision,response:values.get('response')}});
   if(version!==generation)return;
   drafts.delete(formKey);if(hash===location.hash)await render(true);
  }
 }catch(error){if(version===generation&&form.isConnected)form.querySelector('.form-error').textContent=errorText(error);}
 finally{
  if(version===generation){pending.delete(formKey);document.querySelectorAll('[data-report-listing],[data-report-decision]').forEach(current=>{if(key(current)===formKey)current.querySelectorAll('button').forEach(button=>button.disabled=false);});}
 }
});
window.tradeLoopReports={listing,page,sync};
})();