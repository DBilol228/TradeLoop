"""Real browser -> HTTP -> FastAPI -> PostgreSQL checks in an isolated schema.
No API mocks. Existing public records and sequences are compared before/after.
"""
import re
import socket
import sys
import threading
import time
import tempfile
from contextlib import ExitStack
from io import BytesIO
from unittest.mock import patch
from PIL import Image
from pathlib import Path
from uuid import uuid4
import httpx
import uvicorn
from playwright.sync_api import sync_playwright
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session
from sqlalchemy.pool import NullPool
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app.main import app
from app.database.base import Base
from app.database.database import engine, DATABASE_URL, get_db
from app.core.security import hash_password
from app.models.user import User
from app.models.category import Category
from app.models.listing import Listing
from app.models.product import ProductDetail
from app.models.trade import Trade
from app.models.ai_usage import AIUsage
from app.schemas.ai import SearchExpansion, ListingDraft
from app.services import ai_features
from test_backend import public_snapshot
from app.services import uploads
from app.services import runtime_state
from app.routers import listings

snapshot=public_snapshot()
schema='tradeloop_e2e_'+uuid4().hex
isolated=None;server=None;thread=None;sock=None;created=False
previous=app.dependency_overrides.copy()
resources=ExitStack()
media=Path(resources.enter_context(tempfile.TemporaryDirectory(prefix='tradeloop_e2e_media_')))
resources.enter_context(patch.object(runtime_state,'STATE_PATH',media/'runtime.sqlite3'))
for module in (uploads,listings):resources.enter_context(patch.object(module,'MEDIA_DIR',media))
static=next(route.app for route in app.routes if getattr(route,'path','')=='/media')
resources.enter_context(patch.object(static,'directory',str(media)))
resources.enter_context(patch.object(static,'all_directories',[str(media)]))
try:
    with engine.begin() as connection:
        connection.execute(text(f'CREATE SCHEMA "{schema}"'))
    created=True
    isolated=create_engine(DATABASE_URL,poolclass=NullPool,connect_args={'options':f'-csearch_path={schema} -clock_timeout=5000 -cstatement_timeout=15000','connect_timeout':5})
    Base.metadata.create_all(isolated)
    password='TemporaryE2EPassword123!'
    with Session(isolated) as db:
        people={name:User(username=name+'_'+schema[-8:],email=name+'@example.com',password_hash=hash_password(password),role='admin' if name=='admin' else 'user') for name in ('alice','bob','admin','outsider')}
        db.add_all(people.values());db.flush()
        category=Category(name='Products',slug='products');db.add(category);db.flush()
        def listing(owner,title,status):
            value=Listing(owner_id=people[owner].id,category_id=category.id,title=title,description='Temporary integration check listing.',estimated_value=100,city='Dushanbe',condition='used',status=status,product=ProductDetail(brand='Test',model='Fixture'))
            db.add(value);db.flush();return value
        reported=listing('alice','Report integration listing','available')
        offered=listing('alice','Offered integration listing','reserved')
        requested=listing('bob','Requested integration listing','reserved')
        macbook=listing('alice','MacBook Air integration','available');macbook.estimated_value=1000
        phones=[listing('bob',f'iPhone integration {i}','available') for i in (1,2)]
        for phone in phones:phone.estimated_value=350
        # Put the wanted items beyond page one on both sides.
        for i in range(100):
            listing('alice',f'Extra own item {i}','available')
            listing('bob',f'Extra other item {i}','available')
        trade=Trade(sender_id=people['alice'].id,receiver_id=people['bob'].id,offered_listing_id=offered.id,requested_listing_id=requested.id,status='accepted')
        db.add(trade);db.commit()
        listing_id,trade_id=reported.id,trade.id
        offered_id,requested_id=offered.id,requested.id
        macbook_id=macbook.id;phone_ids=[phone.id for phone in phones];category_id=category.id
        db.add(AIUsage(user_id=people['alice'].id,operation='search',model='test-provider',status='success',prompt_tokens=100,completion_tokens=20,duration_ms=12,estimated_cost_usd=.00016));db.commit()
        usernames={name:person.username for name,person in people.items()}
        ids={name:person.id for name,person in people.items()}
    def mock_ai(db,user,operation,model_schema,instructions,content,model):
        if operation=='search':return SearchExpansion(terms=['MacBook'])
        return ListingDraft(title='Photo draft laptop',description='Visible test laptop. Check all specifications before posting.',category_id=category_id,brand='Test brand',model='Draft model',estimated_value=450,confidence='low',note='Owner review required.')
    resources.enter_context(patch.object(ai_features,'json_completion',side_effect=mock_ai))
    def real_db():
        with Session(isolated,autoflush=False) as db:
            try:yield db
            except Exception:db.rollback();raise
    app.dependency_overrides[get_db]=real_db
    sock=socket.socket();sock.bind(('127.0.0.1',0));sock.listen(128)
    url=f'http://127.0.0.1:{sock.getsockname()[1]}'
    server=uvicorn.Server(uvicorn.Config(app,log_level='critical',access_log=False))
    thread=threading.Thread(target=server.run,kwargs={'sockets':[sock]},daemon=True);thread.start()
    for _ in range(100):
        if server.started:break
        time.sleep(.05)
    assert server.started,'Local server did not start'
    with sync_playwright() as p:
        browser=p.chromium.launch(channel='chrome',headless=True)
        errors=[];contexts=[]
        def ready(page):
            page.wait_for_function("document.querySelector('#app').getAttribute('aria-busy')==='false' && document.querySelector('#app').dataset.route===(location.hash||'#/')")
            assert not page.locator('#app').get_attribute('data-error'),page.locator('#app').inner_text()
        def visit(page,path):
            target=url+'/#/'+path
            if page.url==target:page.reload(wait_until='domcontentloaded')
            else:page.goto(target,wait_until='domcontentloaded')
            ready(page)
        def login(name):
            context=browser.new_context(viewport={'width':1280,'height':900})
            context.add_init_script("localStorage.setItem('tradeloop-lang','en');localStorage.setItem('tradeloop-theme','light')")
            contexts.append(context);page=context.new_page();page.on('pageerror',lambda error:errors.append(str(error)))
            visit(page,'login')
            page.locator('#auth-form [name=username]').fill(usernames[name]);page.locator('#auth-form [name=password]').fill(password)
            page.locator('#auth-form button').click();page.wait_for_url(re.compile(r'.*#/dashboard$'));ready(page)
            return page
        alice,bob,admin=login('alice'),login('bob'),login('admin')
        print('PASS: three temporary accounts signed in through real UI and backend',flush=True)
        visit(alice,'catalog')
        alice.locator('#catalog-filters [name=search]').fill('laptop')
        alice.locator('#catalog-filters button.button-dark').click();ready(alice)
        alice.locator('.listing-card').filter(has_text='MacBook Air integration').wait_for()
        assert 'MacBook Air integration' in alice.locator('#app').inner_text()
        visit(alice,'create')
        photo=BytesIO();Image.new('RGB',(32,32),'blue').save(photo,format='PNG')
        alice.locator('#listing-files').set_input_files({'name':'draft.png','mimeType':'image/png','buffer':photo.getvalue()})
        alice.wait_for_function("document.querySelector('[name=title]').value==='Photo draft laptop'")
        assert alice.locator('[name=brand]').input_value()=='Test brand'
        assert alice.locator('[name=estimated_value]').input_value()=='450'
        alice.locator('[name=title]').fill('Owner edited the suggested name')
        assert alice.locator('[name=title]').input_value()=='Owner edited the suggested name'
        visit(alice,f'offer/{phone_ids[0]}')
        alice.locator('#offer-form [name=comment]').fill('Keep this draft while loading older items.')
        more=alice.locator('[data-bundle-more][data-side=offered_listing_id]')
        more.click()
        alice.locator(f'[name=offered_listing_id][value="{macbook_id}"]').wait_for()
        alice.locator('[data-bundle-more][data-side=requested_listing_id]').click()
        alice.locator(f'[name=requested_listing_id][value="{phone_ids[1]}"]').wait_for()
        assert alice.locator(f'[name=requested_listing_id][value="{phone_ids[0]}"]').is_checked()
        assert alice.locator(f'[name=requested_listing_id][value="{phone_ids[0]}"]').count()==1
        assert alice.locator('#offer-form [name=comment]').input_value()=='Keep this draft while loading older items.'
        alice.locator(f'[name=offered_listing_id][value="{macbook_id}"]').check()
        alice.locator(f'[name=requested_listing_id][value="{phone_ids[1]}"]').check()
        assert '2/10' in alice.locator('[data-bundle-total=requested_listing_id]').inner_text()
        alice.locator('#offer-form button[type=submit]').click()
        alice.wait_for_url(re.compile(r'.*#/trades/\d+$'));ready(alice)
        bundle_id=int(alice.url.rsplit('/',1)[1])
        assert alice.locator('.bundle-column .mini-item').count()==3
        alice.set_viewport_size({'width':390,'height':850})
        assert not alice.evaluate('document.documentElement.scrollWidth>innerWidth')
        alice.set_viewport_size({'width':1280,'height':900})
        visit(bob,f'trades/{bundle_id}')
        bob.locator('[data-trade-action=accept]').click();bob.locator('#confirm-yes').click()
        bob.locator('[data-trade-action=confirm]').wait_for()
        with Session(isolated) as db:
            assert all(db.get(Listing,i).status=='reserved' for i in [macbook_id]+phone_ids)
        visit(admin,'admin/ai-usage')
        assert 'test-provider' in admin.locator('#app').inner_text()
        admin.set_viewport_size({'width':390,'height':850})
        for lang in ('ru','tg','en'):
            admin.locator('#language-select').select_option(lang);ready(admin)
            assert not admin.evaluate('document.documentElement.scrollWidth>innerWidth')
        print('PASS: semantic search, editable photo draft, unequal 1:2 MultiSwap, admin AI expenses (provider mocked)',flush=True)
        admin.set_viewport_size({'width':1280,'height':900})
        visit(alice,f'edit/{listing_id}')
        alice.locator('#listing-form [name=title]').fill('Updated through actual editor')
        image=BytesIO();Image.new('RGB',(32,32),'blue').save(image,format='PNG')
        alice.locator('#listing-files').set_input_files({'name':'test.png','mimeType':'image/png','buffer':image.getvalue()})
        alice.locator('#listing-form button[type=submit]').click()
        alice.wait_for_url(re.compile(r'.*#/listing/'+str(listing_id)+r'$'));ready(alice)
        with Session(isolated) as db:
            edited=db.get(Listing,listing_id)
            assert edited.title=='Updated through actual editor' and len(edited.images)==1
        print('PASS: real editor atomically saves metadata and uploaded image',flush=True)
        visit(bob,f'listing/{listing_id}')
        bob.locator('[data-report-listing] summary').count() # summary belongs to the surrounding details
        bob.locator('details summary').click()
        reason='The description is misleading. <img src=x onerror="window.bad=true">'
        bob.locator('[data-report-listing] textarea').fill(reason)
        bob.locator('#language-select').select_option('ru');ready(bob)
        bob.locator('details summary').click()
        assert bob.locator('[data-report-listing] textarea').input_value()==reason,'Report draft lost after language change'
        bob.locator('[data-report-listing] button').click()
        bob.wait_for_function("!document.querySelector('[data-report-listing]')")
        visit(admin,'admin/reports')
        admin.locator('[data-report-decision] textarea').fill('Reviewed and contacted the listing owner.')
        admin.locator('[data-report-decision] button[value=resolved]').click()
        admin.wait_for_function("!document.querySelector('[data-report-decision]')")
        visit(bob,'reports')
        assert 'Reviewed and contacted' in bob.locator('#app').inner_text()
        assert not bob.evaluate('Boolean(window.bad)')
        assert bob.locator('.workspace-nav a[href="#/reports"]').count()==1
        print('PASS: report -> administrator decision -> reporter sees response; safe text',flush=True)
        visit(alice,f'trades/{trade_id}')
        alice.locator('details:has([data-dispute-trade]) summary').click()
        alice.locator('[data-dispute-trade] textarea').fill('The agreed exchange conditions were not followed.')
        alice.locator('[data-dispute-trade] button').click()
        alice.locator('[data-dispute-open=true]').wait_for()
        visit(bob,f'trades/{trade_id}')
        assert bob.locator('[data-trade-action=confirm]').is_disabled()
        visit(admin,'admin/disputes')
        admin.locator('[data-dispute-decision] textarea').fill('Cancel the accepted exchange; listings need review.')
        admin.locator('#language-select').select_option('ru');ready(admin)
        assert admin.locator('[data-dispute-decision] textarea').input_value().startswith('Cancel the accepted'),'Administrator draft lost after language change'
        admin.locator('[data-dispute-decision] button[value=cancelled]').click()
        admin.locator('#confirm-yes').click()
        admin.wait_for_function("!document.querySelector('[data-dispute-decision]')")
        visit(alice,f'trades/{trade_id}')
        assert alice.locator('[data-dispute-open=false]').count()==1
        with Session(isolated) as db:
            assert db.get(Trade,trade_id).status=='cancelled'
            for item_id in (offered_id,requested_id):
                item=db.get(Listing,item_id);assert item.status=='paused' and item.is_admin_paused
        print('PASS: dispute -> second participant sees freeze -> admin cancellation -> listings paused',flush=True)
        for page in (alice,bob,admin):
            page.set_viewport_size({'width':390,'height':850})
            assert not page.evaluate('document.documentElement.scrollWidth>innerWidth'),'Mobile horizontal overflow'
        # Verify denied requests over real HTTP; never print tokens or credentials.
        with httpx.Client(base_url=url) as client:
            token=client.post('/auth/login',data={'username':usernames['outsider'],'password':password}).json()['access_token']
            headers={'Authorization':'Bearer '+token}
            assert client.get(f'/trades/{trade_id}/dispute',headers=headers).status_code==404
            assert client.get('/admin/disputes',headers=headers).status_code==403
            assert client.get('/admin/reports',headers=headers).status_code==403
            assert client.get('/reports/mine',headers=headers).json()==[]
        assert not errors,errors
        for context in contexts:context.close()
        browser.close()
        print('PASS: mobile layouts, outsider access denied, no browser errors',flush=True)
finally:
    if server:server.should_exit=True
    if thread:thread.join(timeout=10)
    if thread and thread.is_alive():raise RuntimeError('Test server did not stop; schema retained for safety')
    if sock:sock.close()
    resources.close()
    app.dependency_overrides.clear();app.dependency_overrides.update(previous)
    if isolated:isolated.dispose()
    if created:
        if not re.fullmatch(r'tradeloop_e2e_[0-9a-f]{32}',schema):raise RuntimeError('Invalid test schema')
        with engine.begin() as connection:connection.execute(text(f'DROP SCHEMA "{schema}" CASCADE'))
    assert public_snapshot()==snapshot,'Existing public data changed'
    print('CLEANUP: temporary schema removed; existing public data and sequences unchanged',flush=True)
