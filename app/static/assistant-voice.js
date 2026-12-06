/* Browser speech only: no audio uploads, storage, new API keys or AI token charges. */
(() => {
  'use strict';
  Object.assign(window.translations, {
    avMic:['Dictate message','Продиктовать сообщение','Паёмро дикта кунед'],
    avStopMic:['Stop microphone','Остановить микрофон','Микрофонро қатъ кунед'],
    avRead:['Listen','Прослушать','Гӯш кардан'],
    avStopRead:['Stop playback','Остановить озвучивание','Овозро қатъ кунед'],
    avListening:['Listening… Speak, then stop and check the text before sending.','Слушаю… Говорите, затем остановите запись и проверьте текст перед отправкой.','Гӯш мекунам… Гап занед, баъд сабтро қатъ карда матнро пеш аз фиристодан санҷед.'],
    avSpeaking:['Reading the answer aloud…','Озвучиваю ответ…','Ҷавобро мехонам…'],
    avNoMic:['Voice input is unavailable in this browser. You can still type.','Голосовой ввод недоступен в этом браузере. Можно написать сообщение.','Вуруди овозӣ дар ин браузер дастрас нест. Паёмро нависед.'],
    avSecure:['Microphone access requires HTTPS or localhost.','Для микрофона нужен HTTPS или localhost.','Барои микрофон HTTPS ё localhost лозим аст.'],
    avPermission:['Microphone access was denied. Allow it in the browser site settings and try again.','Доступ к микрофону запрещён. Разрешите его в настройках сайта в браузере и повторите.','Дастрасӣ ба микрофон рад шуд. Онро дар танзимоти сайт иҷозат диҳед.'],
    avNoAudio:['No microphone is available. Check your device connection.','Микрофон недоступен. Проверьте подключение устройства.','Микрофон дастрас нест. Пайвасти дастгоҳро санҷед.'],
    avNoSpeech:['No speech detected. Try again or type your message.','Речь не распознана. Попробуйте снова или напишите сообщение.','Сухан шинохта нашуд. Боз кӯшиш кунед ё паёмро нависед.'],
    avNetwork:['The browser speech service is unavailable. Check your connection or type your message.','Сервис распознавания браузера недоступен. Проверьте интернет или напишите сообщение.','Хидмати шинохти овоз дастнорас аст. Интернетро санҷед ё паём нависед.'],
    avLanguage:['This speech language is unavailable. Select another language or use text.','Этот язык речи недоступен. Выберите другой язык или используйте текст.','Ин забони овоз дастрас нест. Забони дигарро интихоб кунед ё матнро истифода баред.'],
    avNoVoice:['Speech playback is unavailable in this browser.','Озвучивание недоступно в этом браузере.','Хондани овозӣ дар ин браузер дастрас нест.'],
    avFailure:['Speech failed. Try again; text chat is still available.','Не удалось обработать речь. Повторите; текстовый чат доступен.','Овоз коркард нашуд. Боз кӯшиш кунед; чати матнӣ дастрас аст.'],
    avFull:['The message reached the 2,000-character limit. Review it before sending.','Достигнут лимит 2000 символов. Проверьте сообщение перед отправкой.','Ҳадди 2000 аломат расид. Паёмро пеш аз фиристодан санҷед.'],
    avLanguageLabel:['Speech language','Язык речи','Забони овоз'],
    avPrivacy:['Voice uses your browser/device speech services; audio or text may be processed by their provider. Nothing is sent to TradeLoop until you press Send. Available languages and voices vary.','Речь обрабатывают голосовые сервисы браузера/устройства; аудио или текст могут передаваться их провайдеру. До нажатия «Отправить» диктовка не отправляется в TradeLoop. Языки и голоса зависят от устройства.','Овозро хидматҳои браузер/дастгоҳ коркард мекунанд; аудио ё матн метавонад ба провайдери онҳо фиристода шавад. То пахши «Фиристодан» дикта ба TradeLoop намеравад. Забонҳо ва овозҳо аз дастгоҳ вобастаанд.'],
  });

  window.createTradeLoopVoice = ({getContext, onDraft, onChange}) => {
    const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    const synth = window.speechSynthesis;
    const speechLanguage=value=>value==='en'?'en':'ru';
    let pageLanguage=document.documentElement.lang, language=speechLanguage(pageLanguage), recording=null, playback=null, timer=null, endTimer=null;
    let notice='', disposed=false;
    const codes={en:'en-US',ru:'ru-RU'};
    const usable=()=>{const c=getContext();return !disposed&&c.open&&c.userId&&!c.busy&&c.configured===true;};
    const update=()=>{if(!disposed)onChange();};
    const clearTimers=()=>{clearTimeout(timer);clearTimeout(endTimer);timer=endTimer=null;};
    function abortRecording(){
      const active=recording;recording=null;clearTimers();
      if(active){active.recognition.onresult=active.recognition.onerror=active.recognition.onend=null;try{active.recognition.abort();}catch{}}
    }
    function stopPlayback(){
      const active=playback;playback=null;
      if(active){if(active.utterance)active.utterance.onend=active.utterance.onerror=null;try{synth.cancel();}catch{}}
    }
    function reset(){abortRecording();stopPlayback();notice='';}
    function stopRecording(){
      if(!recording)return;
      const active=recording;
      try{active.recognition.stop();}
      catch{abortRecording();update();return;}
      // Some implementations fail to dispatch end after stop.
      if(recording===active){clearTimeout(endTimer);endTimer=setTimeout(()=>{if(recording===active){abortRecording();update();}},3000);}
    }
    function startRecording(){
      if(!usable())return;
      if(recording){stopRecording();return;}
      notice='';stopPlayback();
      if(!window.isSecureContext){notice='avSecure';update();return;}
      if(!Recognition){notice='avNoMic';update();return;}
      const context=getContext(),base=context.draft.trimEnd();
      if(base.length>=2000){notice='avFull';update();return;}
      try{
        const recognition=new Recognition();
        const active={recognition,userId:context.userId,language,base,hasResult:false};recording=active;
        const current=()=>recording===active&&usable()&&getContext().userId===active.userId&&language===active.language;
        recognition.lang=codes[language];recognition.continuous=false;recognition.interimResults=true;recognition.maxAlternatives=1;
        recognition.onresult=event=>{
          if(!current())return;
          // Results are cumulative; rebuilding avoids repeating interim words.
          let transcript='';for(let i=0;i<event.results.length;i++)transcript+=event.results[i][0].transcript+' ';
          transcript=transcript.trim();active.hasResult=Boolean(transcript);
          const combined=[active.base,transcript].filter(Boolean).join(' ');
          onDraft(combined.slice(0,2000));
          if(combined.length>=2000){notice='avFull';stopRecording();}
        };
        recognition.onerror=event=>{
          if(!current())return;
          notice=({'not-allowed':'avPermission','service-not-allowed':'avPermission','audio-capture':'avNoAudio',
            'no-speech':'avNoSpeech','network':'avNetwork','language-not-supported':'avLanguage','aborted':''})[event.error]??'avFailure';
          abortRecording();update();
        };
        recognition.onend=()=>{
          if(recording!==active)return;
          if(!active.hasResult&&!notice)notice='avNoSpeech';
          recording=null;clearTimers();update();
        };
        update();recognition.start();timer=setTimeout(stopRecording,60000);
      }catch{abortRecording();notice='avFailure';update();}
    }
    function read(message){
      if(!usable())return;
      if(playback?.message===message){stopPlayback();notice='';update();return;}
      abortRecording();stopPlayback();notice='';
      if(!synth||!window.SpeechSynthesisUtterance){notice='avNoVoice';update();return;}
      try{
        const voices=synth.getVoices(),matching=voices.filter(v=>v.lang?.toLowerCase().split(/[-_]/)[0]===language);
        if(voices.length&&!matching.length){notice='avLanguage';update();return;}
        const voice=matching.find(v=>v.localService)||matching[0];
        // Small utterances avoid engines silently stopping on long answers.
        const text=String(message.content).slice(0,6000),chunks=text.match(/.{1,180}(?:\s|$)|\S{1,180}/gs)||[];
        if(!chunks.length)return;
        const active={message,utterance:null,index:0};playback=active;
        const next=()=>{
          if(playback!==active)return;
          if(active.index>=chunks.length){playback=null;update();return;}
          const utterance=new SpeechSynthesisUtterance(chunks[active.index++]);active.utterance=utterance;
          utterance.lang=codes[language];utterance.rate=1;utterance.pitch=1;if(voice)utterance.voice=voice;
          utterance.onend=next;
          utterance.onerror=()=>{if(playback===active){stopPlayback();notice='avFailure';update();}};
          synth.speak(utterance);
        };
        next();update();
      }catch{stopPlayback();notice='avFailure';update();}
    }
    return {
      get listening(){return Boolean(recording);},get speaking(){return Boolean(playback);},
      get language(){return language;},get notice(){return notice||(recording?'avListening':playback?'avSpeaking':'');},
      get canRecord(){return Boolean(Recognition)&&window.isSecureContext;},
      get canSpeak(){return Boolean(synth&&window.SpeechSynthesisUtterance);},
      get micUnavailable(){return !window.isSecureContext?'avSecure':!Recognition?'avNoMic':'';},
      isReading:message=>playback?.message===message,
      startRecording,read,reset,
      setLanguage(value){if(codes[value]){reset();language=value;update();}},
      syncLanguage(){if(pageLanguage!==document.documentElement.lang){reset();pageLanguage=document.documentElement.lang;language=speechLanguage(pageLanguage);}},
      dispose(){reset();disposed=true;},
    };
  };
})();
