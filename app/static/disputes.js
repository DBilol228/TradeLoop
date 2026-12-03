(() => {
'use strict';
Object.assign(window.translations,{
 disputes:['Disputes','Споры','Баҳсҳо'],disputeOpen:['Open a dispute','Открыть спор','Кушодани баҳс'],
 disputeHelp:['Both participants and administrators can see your explanation. Confirmations pause while the dispute is open.','Объяснение увидят оба участника и администраторы. Пока спор открыт, подтверждение обмена приостановлено.','Шарҳи шуморо ҳар ду иштирокчӣ ва мудирон мебинанд. То ҳалли баҳс тасдиқи мубодила боздошта мешавад.'],
 disputeReason:['Describe the problem (10–2000 characters)','Опишите проблему (10–2000 символов)','Мушкилиро тавсиф кунед (10–2000 аломат)'],
 disputeOpened:['Dispute opened','Спор открыт','Баҳс кушода шуд'],disputeResponse:['Administrator response','Ответ администратора','Ҷавоби мудир'],
 disputeResolved:['Resolved','Решён','Ҳал шуд'],disputeDismissed:['Dismissed','Отклонён','Рад шуд'],disputeCancelled:['Exchange cancelled','Обмен отменён','Мубодила бекор шуд'],
 disputeResolve:['Close as resolved','Закрыть как решённый','Ҳалшуда пӯшидан'],disputeDismiss:['Dismiss dispute','Отклонить спор','Рад кардани баҳс'],disputeCancel:['Cancel accepted exchange','Отменить принятый обмен','Бекор кардани мубодилаи қабулшуда'],
 disputeCancelHelp:['Cancellation is only available before completion. Both listings enter an administrator pause; completed exchanges stay completed.','Отмена доступна только до завершения: обе вещи перейдут на административную паузу. Завершённый обмен остаётся завершённым.','Бекоркунӣ танҳо пеш аз анҷом имкон дорад. Ҳар ду эълон аз ҷониби мудир боздошта мешаванд.'],
 dispute_opened:['A dispute was opened in your exchange.','По вашему обмену открыт спор.','Барои мубодилаи шумо баҳс кушода шуд.'],
 dispute_reviewed:['An administrator reviewed your exchange dispute.','Администратор рассмотрел спор по вашему обмену.','Мудир баҳси мубодилаи шуморо баррасӣ кард.']
});
const tr=k=>window.translate(k);
let account=null;const drafts=new Map();
function sync(id){if(account!==id){account=id;drafts.clear();}}
function item(d,admin=false){return `<section class="panel editor-panel"><h3>${tr('disputes')} #${d.id} · ${link(admin?'admin/trades':'trades/'+d.trade_id,'#'+d.trade_id,'text-button')}</h3><p class="muted">${tr({open:'disputeOpened',resolved:'disputeResolved',dismissed:'disputeDismissed',cancelled:'disputeCancelled'}[d.status])} · ${date(d.created_at)}</p><p class="detail-description">${h(d.reason)}</p>${d.response?`<strong>${tr('disputeResponse')}</strong><p class="detail-description">${h(d.response)}</p>`:''}</section>`;}
async function panel(trade){
 const d=await api(`/trades/${trade.id}/dispute`);
 if(d)return `<div data-dispute-open="${d.status==='open'}">${item(d)}</div>`;
 if(!['accepted','completed'].includes(trade.status))return '';
 return `<details class="panel editor-panel"><summary>${tr('disputeOpen')}</summary><p class="muted">${tr('disputeHelp')}</p><form data-dispute-trade="${trade.id}"><label class="field"><span>${tr('disputeReason')}</span><textarea name="reason" minlength="10" maxlength="2000" required rows="3">${h(drafts.get(trade.id)||'')}</textarea></label><p class="form-error" role="alert"></p><button class="button button-outline">${tr('disputeOpen')}</button></form></details>`;
}
async function adminPage(){
 const rows=await api(`/admin/disputes?limit=20&offset=${S.page*20}`);
 return accountLayout(`${heading(tr('disputes'),'')}${rows.length?rows.map(d=>`<div>${item(d,true)}${d.status==='open'?`<section class="panel editor-panel"><p class="muted">${tr('disputeCancelHelp')}</p><form data-dispute-decision="${d.id}"><label class="field"><span>${tr('disputeResponse')}</span><textarea name="response" minlength="10" maxlength="2000" required rows="3">${h(drafts.get('decision:'+d.id)||'')}</textarea></label><p class="form-error" role="alert"></p>${[['resolved','disputeResolve'],['dismissed','disputeDismiss'],['cancelled','disputeCancel']].map(([value,key])=>`<button class="button button-outline compact" name="status" value="${value}">${tr(key)}</button>`).join(' ')}</form></section>`:''}</div>`).join(''):empty()}${pagination(S.page*20+rows.length,rows.length===20?(S.page+1)*20+1:S.page*20+rows.length,S.page)}`,'admin');
}
function mount(){if(document.querySelector('[data-dispute-open="true"]'))document.querySelectorAll('[data-trade-action="confirm"]').forEach(button=>button.disabled=true);}
document.addEventListener('input',event=>{const form=event.target.closest('[data-dispute-trade]');if(form)drafts.set(Number(form.dataset.disputeTrade),event.target.value);const decisionForm=event.target.closest('[data-dispute-decision]');if(decisionForm)drafts.set('decision:'+decisionForm.dataset.disputeDecision,event.target.value);});
document.addEventListener('submit',async event=>{
 const form=event.target;if(!form.matches('[data-dispute-trade],[data-dispute-decision]'))return;
 event.preventDefault();if(form.dataset.sending)return;
 const userId=S.user?.id,hash=location.hash,values=new FormData(form),decision=event.submitter?.value;
 if(form.dataset.disputeDecision&&decision==='cancelled'&&!await confirmAction(tr('disputeCancelHelp')))return;
 if(!form.isConnected||userId!==S.user?.id)return;
 form.dataset.sending='true';form.querySelectorAll('button').forEach(button=>button.disabled=true);
 try{
  if(form.dataset.disputeTrade){await api(`/trades/${form.dataset.disputeTrade}/dispute`,{method:'POST',json:{reason:values.get('reason')}});drafts.delete(Number(form.dataset.disputeTrade));}
  else await api(`/admin/disputes/${form.dataset.disputeDecision}`,{method:'PATCH',json:{status:decision,response:values.get('response')}});
  if(userId===S.user?.id&&hash===location.hash)await render(true);
 }catch(error){if(userId===S.user?.id&&form.isConnected)form.querySelector('.form-error').textContent=errorText(error);}
 finally{delete form.dataset.sending;if(form.isConnected)form.querySelectorAll('button').forEach(button=>button.disabled=false);}
});
window.tradeLoopDisputes={panel,adminPage,mount,sync};
})();
