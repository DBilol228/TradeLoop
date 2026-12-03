"""Mocked browser checks for exchange disputes; no real user data is changed."""
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    page=browser.new_page(viewport={'width':390,'height':850})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content('<main id="app"></main>')
    page.evaluate('''() => {
      window.translations={};window.translate=k=>translations[k]?.[1]||k;
      window.S={user:{id:2},page:0};window.h=v=>String(v??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
      window.link=(path,text)=>`<a href="#/${path}">${text}</a>`;
      window.heading=t=>`<h1>${t}</h1>`;window.date=()=> '01.12.2026';
      window.empty=()=>'<p>Empty</p>';window.pagination=()=>'';window.accountLayout=v=>v;window.errorText=e=>e.message;
      window.confirmAction=async()=>true;window.dispute=null;window.adminMode=false;
      window.api=async(path,options={})=>{
        if(options.method==='POST'){dispute={id:1,trade_id:7,opened_by:2,reason:options.json.reason,status:'open',response:null};return dispute;}
        if(options.method==='PATCH'){Object.assign(dispute,options.json);return dispute;}
        if(path.startsWith('/admin/disputes'))return dispute?[dispute]:[];
        return dispute;
      };
      window.render=async()=>{document.querySelector('#app').innerHTML=adminMode?await tradeLoopDisputes.adminPage():`<button data-trade-action="confirm">Confirm</button>`+await tradeLoopDisputes.panel({id:7,status:'accepted'});tradeLoopDisputes.mount();};
    }''')
    page.add_script_tag(path=str(root/'app/static/disputes.js'))
    page.evaluate('tradeLoopDisputes.sync(2);render()')
    page.locator('summary').click()
    page.locator('textarea').fill('Problem with exchange <img src=x onerror="window.injected=true">')
    page.locator('form button').click()
    page.wait_for_function("document.querySelector('[data-dispute-open=true]') !== null")
    assert page.locator('[data-trade-action=confirm]').is_disabled()
    assert '<img' in page.locator('.detail-description').inner_text()
    assert not page.evaluate('Boolean(window.injected)')
    page.evaluate('adminMode=true;render()')
    page.locator('textarea').fill('The exchange is cancelled after the administrator review.')
    page.locator('button[value=cancelled]').click()
    page.wait_for_function("dispute.status==='cancelled' && !document.querySelector('form')")
    page.evaluate('adminMode=false;render()')
    assert 'Обмен отменён' in page.locator('#app').inner_text()
    page.evaluate('(source)=>new Function(source)',(root/'app/static/workspace.js').read_text(encoding='utf-8-sig'))
    assert not errors,errors
    browser.close()
print('PASS: dispute form, safe text rendering, disabled confirmation, administrator decision and participant view; mocked API.')
