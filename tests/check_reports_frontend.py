"""Isolated report UI check; no real network requests or database writes."""
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    page=browser.new_page(viewport={'width':390,'height':850})
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content('<main id="app"></main>')
    page.evaluate('''() => {
      window.translations={};window.translate=k=>translations[k]?.[1]||k;
      window.S={user:{id:2},page:0};window.h=v=>String(v??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
      window.link=(path,text)=>`<a href="#/${path}">${text}</a>`;
      window.heading=(title)=>`<h1>${title}</h1>`;window.date=()=> '01.12.2026';
      window.empty=()=>'<p>Empty</p>';window.pagination=()=>'';window.accountLayout=v=>v;window.errorText=e=>e.message;
      window.rows=[];window.api=async(path,options={})=>{
        if(options.method==='POST'){rows.push({id:1,listing_id:7,listing_title:'Camera',reason:options.json.reason,status:'pending',response:null});return rows[0];}
        if(options.method==='PATCH'){Object.assign(rows[0],options.json);return rows[0];}
        return rows;
      };
      window.render=async()=>document.querySelector('#app').innerHTML=await tradeLoopReports.page(true);
    }''')
    page.add_script_tag(path=str(root/'app/static/reports.js'))
    page.evaluate("document.querySelector('#app').innerHTML=tradeLoopReports.listing({id:7,owner_id:1})")
    page.locator('summary').click()
    page.locator('textarea').fill('Misleading description of this item.')
    page.locator('form button').click()
    page.wait_for_function("document.querySelector('#app').textContent.includes('Жалоба отправлена')")
    page.evaluate('render()')
    page.locator('textarea').fill('Checked the listing and contacted its owner.')
    page.locator('button[value=resolved]').click()
    page.wait_for_function("rows[0].status==='resolved'")
    page.wait_for_function("!document.querySelector('[data-report-decision]')")
    page.evaluate("async()=>document.querySelector('#app').innerHTML=await tradeLoopReports.page(false)")
    assert 'Checked the listing' in page.locator('#app').inner_text()
    # Parse the integrated SPA without invoking its startup or real API.
    page.evaluate('(source)=>new Function(source)',(root/'app/static/workspace.js').read_text(encoding='utf-8-sig'))
    assert not errors,errors
    browser.close()
print('PASS: report submission, administrator response, reporter status and SPA syntax; all API calls mocked.')
