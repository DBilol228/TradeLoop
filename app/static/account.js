/* Password/email actions use one-time links; secrets are never stored in localStorage. */
(() => {
  'use strict';
  Object.assign(window.translations, {
    forgotPassword:['Forgot password?','Забыли пароль?','Рамзро фаромӯш кардед?'],
    forgotTitle:['Get back to your account','Восстановите доступ','Дастрасиро барқарор кунед'],
    forgotHelp:['Enter your account email. We will send a one-time reset link if the account exists.','Укажите почту аккаунта. Если аккаунт существует, мы отправим одноразовую ссылку для восстановления.','Почтаи аккаунти худро ворид кунед. Агар аккаунт вуҷуд дошта бошад, истиноди якдафъаина мефиристем.'],
    sendReset:['Send reset link','Отправить ссылку','Фиристодани истинод'],
    resetTitle:['Choose a new password','Придумайте новый пароль','Рамзи нав интихоб кунед'],
    resetHelp:['Use 8–128 characters. After saving, sign in again with your new password.','Используйте от 8 до 128 символов. После сохранения войдите с новым паролем.','Аз 8 то 128 аломат истифода баред. Пас аз сабт бо рамзи нав ворид шавед.'],
    newPassword:['New password','Новый пароль','Рамзи нав'],
    repeatPassword:['Repeat password','Повторите пароль','Рамзро такрор кунед'],
    savePassword:['Save new password','Сохранить пароль','Сабт кардани рамз'],
    passwordMismatch:['The passwords do not match.','Пароли не совпадают.','Рамзҳо мувофиқат намекунанд.'],
    resetEmailSent:['If an active account uses that email, a reset link has been requested. Check your inbox and spam folder.','Если эта почта привязана к активному аккаунту, ссылка запрошена. Проверьте входящие и папку «Спам».','Агар аккаунти фаъол бо ин почта бошад, истинод дархост шуд. Паёмдон ва ҷузвдони спамро санҷед.'],
    localMailHint:['Local testing: emails are saved as .eml files in .local/mail on the server computer. Open the latest matching file in a text editor and copy its link. Nothing is sent to your inbox in this mode.','Локальный режим: письма сохраняются в файлы .eml в папке .local/mail на компьютере сервера. Откройте последнее подходящее письмо в текстовом редакторе и скопируйте ссылку. На настоящую почту в этом режиме ничего не отправляется.','Реҷаи маҳаллӣ: паёмҳо дар файлҳои .eml дар ҷузвдони .local/mail дар компютери сервер сабт мешаванд. Файли мувофиқи охиринро дар муҳаррири матн кушоед ва истинодро нусха кунед. Дар ин реҷа ба почтаи воқеӣ чизе фиристода намешавад.'],
    passwordResetDone:['Password changed','Пароль изменён','Рамз иваз шуд'],
    passwordResetDoneHelp:['Your old login sessions have expired. Sign in with your new password.','Старые сеансы входа отключены. Войдите с новым паролем.','Сеансҳои пешинаи воридшавӣ бекор шуданд. Бо рамзи нав ворид шавед.'],
    emailConfirmation:['Email confirmation','Подтверждение почты','Тасдиқи почта'],
    emailConfirmed:['Email confirmed','Почта подтверждена','Почта тасдиқ шуд'],
    emailNotConfirmed:['Email not confirmed','Почта не подтверждена','Почта тасдиқ нашудааст'],
    emailConfirmationHelp:['We will send a one-time link to the saved email address below.','Одноразовая ссылка будет отправлена на сохранённый адрес ниже.','Истиноди якдафъаина ба суроғаи сабтшудаи зер фиристода мешавад.'],
    requestVerification:['Send confirmation email','Отправить подтверждение','Фиристодани тасдиқ'],
    verificationSent:['A confirmation email has been requested. Check your inbox and spam folder.','Письмо подтверждения запрошено. Проверьте входящие и папку «Спам».','Паёми тасдиқ дархост шуд. Паёмдон ва ҷузвдони спамро санҷед.'],
    verifyTitle:['Confirm your email','Подтвердите вашу почту','Почтаи худро тасдиқ кунед'],
    verifyHelp:['Press the button to confirm the email address that received this link.','Нажмите кнопку, чтобы подтвердить адрес, на который пришло это письмо.','Тугмаро пахш кунед, то суроғаеро, ки ин истинодро гирифтааст, тасдиқ намоед.'],
    verifyAction:['Confirm email','Подтвердить почту','Тасдиқ кардани почта'],
    verifiedHelp:['The email address from this link is now confirmed.','Адрес из этого письма успешно подтверждён.','Суроғаи ин паём бомуваффақият тасдиқ шуд.'],
    invalidLink:['This link is invalid, expired, or already used. Request a new one.','Ссылка недействительна, истекла или уже использована. Запросите новую.','Истинод нодуруст аст, муҳлаташ гузаштааст ё истифода шудааст. Истиноди нав дархост кунед.'],
    emailUnavailable:['Email delivery is not configured. Please contact the site administrator.','Отправка писем не настроена. Обратитесь к администратору сайта.','Фиристодани паёмҳо танзим нашудааст. Ба мудири сайт муроҷиат кунед.'],
    accountLimit:['Please wait a minute before trying again.','Подождите минуту перед повторным запросом.','Пеш аз дархости нав як дақиқа интизор шавед.'],
    backToLogin:['Back to sign in','Вернуться ко входу','Бозгашт ба воридшавӣ'],
    requestNewLink:['Request a new link','Запросить новую ссылку','Дархости истиноди нав'],
    accountWorking:['Please wait…','Подождите…','Интизор шавед…'],
  });
  const text=window.translate;
  let state={key:'',kind:'',token:'',email:'',password:'',repeat:'',message:'',delivery:null,complete:false,invalid:false,busy:false};
  let verification={userId:null,busy:false,message:'',delivery:null};
  let accountId=null,accountVersion=0;
  function errorMessage(error) {
    if(error.message==='invalid_or_expired_token')return text('invalidLink');
    if(error.message==='email_not_configured')return text('emailUnavailable');
    if(error.status===429)return text('accountLimit');
    return errorText(error);
  }
  function layout(title,help,body) {
    return `<section class="wrap auth-layout account-action-layout"><div class="auth-art"><img src="/static/assets/camera.jpg" alt="${text('demo2')}"><div><p class="eyebrow">TradeLoop</p><h2>${text('heroLine1')}<br>${text('heroLine2')}</h2></div></div><div class="auth-panel"><p class="eyebrow">TradeLoop</p><h1>${title}</h1><p class="muted">${help}</p>${body}</div></section>`;
  }
  function notice() {
    return `${state.message?`<p class="account-notice" role="status">${text(state.message)}</p>`:''}${state.delivery==='local'?`<p class="account-local-note">${text('localMailHint')}</p>`:''}`;
  }
  function view(kind) {
    if(state.key!==location.hash){
      state={key:location.hash,kind,token:route().query.get('token')||'',email:'',password:'',repeat:'',message:'',delivery:null,complete:false,invalid:false,busy:false};
    }
    if(state.complete){
      return layout(text(kind==='reset-password'?'passwordResetDone':'emailConfirmed'),text(kind==='reset-password'?'passwordResetDoneHelp':'verifiedHelp'),link(kind==='verify-email'&&S.user?'settings':'login',text(kind==='verify-email'&&S.user?'settings':'login')));
    }
    if(kind!=='forgot-password'&&(!/^[A-Za-z0-9_-]{43}$/.test(state.token)||state.invalid)){
      return layout(text(kind==='reset-password'?'resetTitle':'verifyTitle'),text('invalidLink'),link(kind==='reset-password'?'forgot-password':S.user?'settings':'login',text('requestNewLink')));
    }
    if(kind==='forgot-password'){
      return layout(text('forgotTitle'),text('forgotHelp'),`${notice()}<form id="forgot-password-form">${field('email','email','','email','required autocomplete="email" maxlength="254"')}<p class="form-error" role="alert"></p><button class="button button-blue full-width" ${state.busy?'disabled':''}>${text(state.busy?'accountWorking':'sendReset')}</button></form><a href="#/login" class="text-button auth-switch">${text('backToLogin')}</a>`);
    }
    if(kind==='reset-password'){
      return layout(text('resetTitle'),text('resetHelp'),`<form id="reset-password-form">${field('new_password','newPassword','','password','required minlength="8" maxlength="128" autocomplete="new-password"')}${field('repeat_password','repeatPassword','','password','required minlength="8" maxlength="128" autocomplete="new-password"')}<p class="form-error" role="alert"></p><button class="button button-blue full-width" ${state.busy?'disabled':''}>${text(state.busy?'accountWorking':'savePassword')}</button></form>`);
    }
    return layout(text('verifyTitle'),text('verifyHelp'),`<form id="verify-email-form"><p class="form-error" role="alert"></p><button class="button button-blue full-width" ${state.busy?'disabled':''}>${text(state.busy?'accountWorking':'verifyAction')}</button></form>`);
  }
  function afterRender() {
    if(state.key!==location.hash)return;
    const email=document.querySelector('#forgot-password-form [name=email]');if(email)email.value=state.email;
    const password=document.querySelector('#reset-password-form [name=new_password]');if(password)password.value=state.password;
    const repeat=document.querySelector('#reset-password-form [name=repeat_password]');if(repeat)repeat.value=state.repeat;
  }
  function verificationPanel(user) {
    const current=verification.userId===user.id?verification:{busy:false,message:'',delivery:null};
    return `<div id="email-verification" class="email-verification"><div class="verification-heading"><span class="verification-icon">${icon(user.is_email_verified?'check':'bell')}</span><strong>${text(user.is_email_verified?'emailConfirmed':'emailNotConfirmed')}</strong></div><p class="verification-address">${h(user.email)}</p>${user.is_email_verified?'':`<p class="small-text muted">${text('emailConfirmationHelp')}</p><button type="button" class="button button-outline compact" data-account-action="request-verification" ${current.busy?'disabled':''}>${text(current.busy?'accountWorking':'requestVerification')}</button>`}${current.message?`<p class="account-notice" role="status">${h(current.message)}</p>`:''}${current.delivery==='local'?`<p class="account-local-note">${text('localMailHint')}</p>`:''}</div>`;
  }
  function refreshVerification(){
    const target=document.querySelector('#email-verification');
    if(target&&S.user)target.outerHTML=verificationPanel(S.user);
  }
  document.addEventListener('input',event=>{
    if(event.target.closest('#forgot-password-form'))state.email=event.target.value;
    if(event.target.closest('#reset-password-form')){
      if(event.target.name==='new_password')state.password=event.target.value;
      if(event.target.name==='repeat_password')state.repeat=event.target.value;
    }
  });
  document.addEventListener('click',async event=>{
    const button=event.target.closest('[data-account-action="request-verification"]');
    if(!button||!S.user||verification.busy)return;
    const version=accountVersion;
    verification={userId:S.user.id,busy:true,message:'',delivery:null};refreshVerification();
    try{
      const response=await api('/auth/request-email-verification',{method:'POST',json:{language:document.documentElement.lang}});
      if(version!==accountVersion)return;
      verification.message=text('verificationSent');verification.delivery=response.delivery;
    }catch(error){if(version===accountVersion)verification.message=errorMessage(error);}
    finally{if(version===accountVersion){verification.busy=false;refreshVerification();}}
  });
  document.addEventListener('submit',async event=>{
    const form=event.target;
    if(!['forgot-password-form','reset-password-form','verify-email-form'].includes(form.id))return;
    event.preventDefault();event.stopPropagation();
    if(state.busy)return;
    const key=state.key;
    const errorElement=form.querySelector('.form-error');errorElement.textContent='';
    if(form.id==='reset-password-form'&&state.password!==state.repeat){errorElement.textContent=text('passwordMismatch');return;}
    const button=form.querySelector('button');state.busy=true;button.disabled=true;button.textContent=text('accountWorking');
    try{
      if(form.id==='forgot-password-form'){
        const result=await api('/auth/forgot-password',{method:'POST',json:{email:state.email.trim(),language:document.documentElement.lang}});
        if(state.key!==key||location.hash!==key)return;
        state.message='resetEmailSent';state.delivery=result.delivery;state.busy=false;await render(true);
      }else{
        const reset=form.id==='reset-password-form';
        const body=reset?{token:state.token,new_password:state.password}:{token:state.token};
        await api(reset?'/auth/reset-password':'/auth/verify-email',{method:'POST',json:body});
        if(reset){token='';sessionStorage.removeItem('tradeloop-token');S.user=null;S.saved.clear();S.cache.clear();S.unread=0;}
        else if(token){try{S.user=await api('/auth/me');}catch{S.user=null;}}
        if(state.key!==key||location.hash!==key)return;
        state.complete=true;state.busy=false;state.token='';state.password='';state.repeat='';
        history.replaceState(null,'',reset?'#/reset-password':'#/verify-email');state.key=location.hash;
        await render(true);
      }
    }catch(error){
      if(state.key!==key||location.hash!==key)return;
      if(error.message==='invalid_or_expired_token'){state.invalid=true;state.password='';state.repeat='';state.busy=false;await render(true);}
      else if(errorElement.isConnected)errorElement.textContent=errorMessage(error);
    }finally{
      if(state.key===key)state.busy=false;
      if(button.isConnected){button.disabled=false;button.textContent=text(form.id==='forgot-password-form'?'sendReset':form.id==='reset-password-form'?'savePassword':'verifyAction');}
    }
  });
  window.tradeLoopAccount={view,afterRender,verificationPanel,sync(userId){
    if(userId!==accountId){accountVersion++;accountId=userId;verification={userId,busy:false,message:'',delivery:null};}
    if(state.kind&&state.kind!==route().parts[0])state={key:'',password:'',repeat:''};
  }};
})();
