(() => {
  'use strict';
  Object.assign(window.translations, {
    reviewsTitle:['Reviews and rating','Отзывы и рейтинг','Шарҳҳо ва баҳо'],
    reviewsEmpty:['No reviews yet','Пока нет отзывов','Ҳоло шарҳ нест'],
    reviewsVerified:['From a completed exchange','После завершённого обмена','Пас аз мубодилаи анҷомёфта'],
    reviewsHelp:['Rate the other participant after both of you confirm the exchange. One review per participant, per exchange.','Оцените второго участника после подтверждения обмена с обеих сторон. Один отзыв от каждого участника за обмен.','Пас аз тасдиқи ҳар ду тараф ба иштирокчии дигар баҳо диҳед. Аз ҳар иштирокчӣ як шарҳ барои ҳар мубодила.'],
    reviewsLeave:['Leave a review','Оставить отзыв','Навиштани шарҳ'],
    reviewsScore:['Your rating','Ваша оценка','Баҳои шумо'],
    reviewsComment:['Comment (optional)','Комментарий (необязательно)','Шарҳ (ихтиёрӣ)'],
    reviewsPlaceholder:['What went well? Was the item as described?','Как прошёл обмен? Соответствовала ли вещь описанию?','Мубодила чӣ гуна гузашт? Оё ашё ба тавсиф мувофиқ буд?'],
    reviewsSend:['Publish review','Опубликовать отзыв','Нашр кардани шарҳ'],
    reviewsSending:['Publishing…','Публикация…','Нашр шуда истодааст…'],
    reviewsSaved:['Your review is published','Ваш отзыв опубликован','Шарҳи шумо нашр шуд'],
    reviewsCount:['Reviews','Отзывов','Шарҳҳо'],
    reviewsMore:['More reviews','Ещё отзывы','Шарҳҳои бештар'],
    reviewsSelect:['Choose a rating from 1 to 5.','Выберите оценку от 1 до 5.','Аз 1 то 5 баҳо интихоб кунед.'],
  });
  const tr=key=>window.translate(key),drafts=new Map(),sending=new Set();
  let owner=null,version=0;
  function sync(userId){if(owner!==userId){owner=userId;version++;drafts.clear();sending.clear();}}
  function tradePanel(trade){return `<section class="panel reviews-panel" data-review-trade="${trade.id}" data-review-completed="${trade.status==='completed'}"><h2>${tr('reviewsTitle')}</h2><p class="muted review-help">${tr('reviewsHelp')}</p><div class="reviews-content"><p class="muted">${tr('loading')}</p></div></section>`;}
  function profilePanel(userId){return `<section class="panel reviews-panel" data-review-user="${userId}"><h2>${tr('reviewsTitle')}</h2><div class="reviews-content"><p class="muted">${tr('loading')}</p></div></section>`;}
  function card(review){return `<article class="review-card"><div class="review-card-heading"><a href="#/profile/${review.author.id}" class="review-author">${avatar(review.author,'small')}<strong>${h(review.author.username)}</strong></a><span class="review-score" aria-label="${review.rating} / 5">${'★'.repeat(review.rating)}<span class="review-unfilled">${'☆'.repeat(5-review.rating)}</span></span></div>${review.comment?`<p class="review-comment">${h(review.comment)}</p>`:''}<p class="muted review-meta">${tr('reviewsVerified')} · ${date(review.created_at)}</p></article>`;}
  function form(id){
    const draft=drafts.get(id)||{},busy=sending.has(id);
    return `<form id="review-form" data-trade="${id}"><h3>${tr('reviewsLeave')}</h3><fieldset class="review-rating"><legend>${tr('reviewsScore')}</legend><div>${[1,2,3,4,5].map(score=>`<label class="review-choice"><input type="radio" name="rating" value="${score}" required ${draft.rating===score?'checked':''} ${busy?'disabled':''}><span>${score} ★</span></label>`).join('')}</div></fieldset><label class="field"><span>${tr('reviewsComment')}</span><textarea name="comment" maxlength="2000" rows="3" placeholder="${tr('reviewsPlaceholder')}" ${busy?'disabled':''}>${h(draft.comment||'')}</textarea></label><p class="form-error" role="alert"></p><button class="button button-blue" ${busy?'disabled':''}>${tr(busy?'reviewsSending':'reviewsSend')}</button></form>`;
  }
  async function mount(){
    sync(S.user?.id||null);const run=++version;
    const panel=document.querySelector('[data-review-trade],[data-review-user]');if(!panel)return;
    const content=panel.querySelector('.reviews-content'),tradeId=Number(panel.dataset.reviewTrade),userId=Number(panel.dataset.reviewUser);
    const valid=()=>version===run&&panel.isConnected;
    const showError=error=>{if(valid()){content.innerHTML=`<p class="form-error" role="alert">${h(errorText(error))}</p><button type="button" class="button button-outline review-retry">${tr('retry')}</button>`;content.querySelector('button').onclick=mount;}};
    try{
      if(tradeId){
        const reviews=await api(`/trades/${tradeId}/reviews`);if(!valid())return;
        const own=reviews.find(review=>review.author.id===owner);
        content.innerHTML=`${own?`<p class="review-saved" role="status">${tr('reviewsSaved')}</p>`:''}${reviews.map(card).join('')}${!own&&panel.dataset.reviewCompleted==='true'?form(tradeId):''}`;
      }else{
        let offset=0,items=[];
        const load=async()=>{
          const result=await api(`/users/${userId}/reviews?limit=10&offset=${offset}`);if(!valid())return;
          items.push(...result.items);offset+=result.items.length;
          content.innerHTML=`<div class="review-summary"><strong>${result.average_rating===null?'—':number(result.average_rating)}<small> / 5</small></strong><span>${tr('reviewsCount')}: ${number(result.total)}</span></div>${items.length?items.map(card).join(''):`<p class="muted">${tr('reviewsEmpty')}</p>`}${offset<result.total?`<button type="button" class="button button-outline review-more">${tr('reviewsMore')}</button>`:''}`;
          const more=content.querySelector('.review-more');if(more)more.onclick=async()=>{more.disabled=true;try{await load();}catch(error){if(valid()){toast(errorText(error));more.disabled=false;}}};
        };
        await load();
      }
    }catch(error){showError(error);}
  }
  document.addEventListener('input',event=>{
    const form=event.target.closest('#review-form');if(!form)return;
    const values=new FormData(form);drafts.set(Number(form.dataset.trade),{rating:Number(values.get('rating'))||null,comment:String(values.get('comment')||'')});
  });
  document.addEventListener('submit',async event=>{
    const form=event.target;if(form.id!=='review-form')return;event.preventDefault();
    const id=Number(form.dataset.trade);if(sending.has(id))return;
    const values=new FormData(form),rating=Number(values.get('rating')),comment=String(values.get('comment')||'').trim();
    const errorNode=form.querySelector('.form-error');if(rating<1||rating>5){errorNode.textContent=tr('reviewsSelect');return;}
    const originalOwner=owner;errorNode.textContent='';sending.add(id);form.querySelectorAll('input,textarea,button').forEach(node=>node.disabled=true);
    form.querySelector('button').textContent=tr('reviewsSending');
    try{
      await api(`/trades/${id}/reviews`,{method:'POST',json:{rating,comment:comment||null}});
      if(owner!==originalOwner)return;
      drafts.delete(id);if(form.isConnected||document.querySelector(`[data-review-trade="${id}"]`))await mount();
    }catch(error){
      if(owner!==originalOwner)return;
      if(error.status===409&&document.querySelector(`[data-review-trade="${id}"]`))await mount();
      else if(form.isConnected)errorNode.textContent=errorText(error);
    }finally{if(owner===originalOwner){sending.delete(id);const visible=document.querySelector(`#review-form[data-trade="${id}"]`);if(visible){visible.querySelectorAll('input,textarea,button').forEach(node=>node.disabled=false);visible.querySelector('button').textContent=tr('reviewsSend');}}}
  });
  window.tradeLoopReviews={tradePanel,profilePanel,mount,sync};
})();
