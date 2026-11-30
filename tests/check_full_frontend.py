"""Local browser QA with mocked data; no real accounts, uploads or records are changed."""
import argparse
import copy
import json
import re
from io import BytesIO
from pathlib import Path
from urllib.parse import parse_qs, urlparse
from PIL import Image
from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser()
parser.add_argument('--screenshots', action='store_true', help='Save design screenshots')
parser.add_argument('--url', default='http://127.0.0.1:8000')
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
screens = root / 'design' / 'screens'
if args.screenshots:
    screens.mkdir(parents=True, exist_ok=True)
photo = BytesIO()
Image.new('RGB', (32,32), '#5270de').save(photo,format='PNG')
png = photo.getvalue()

class MockAPI:
    def __init__(self):
        self.writes = []
        self.current = 1
        self.ai_configured = True
        self.ai_mode = 'success'
        self.categories = [{'id':i,'name':name,'slug':slug} for i,name,slug in [(1,'Товары','products'),(2,'Транспорт','vehicles'),(3,'Недвижимость','properties')]]
        self.subcategories = [{'id':1,'category_id':1,'name':'Электроника'},{'id':2,'category_id':2,'name':'Автомобили'},{'id':3,'category_id':3,'name':'Квартиры'},{'id':4,'category_id':1,'name':'Аксессуары'}]
        self.users = {i:{'id':i,'username':name,'email':name+'@example.com','role':'admin' if i==1 else 'user','is_active':True,'created_at':'2026-11-01T08:00:00Z','avatar_url':None} for i,name in [(1,'mira'),(2,'daler'),(3,'anisa')]}
        self.listings = {}
        fixtures = [(1,1,1,'Mirrorless camera','camera',650),(2,2,1,'Wireless headphones','headphones',180),(3,1,2,'City bicycle','bicycle',350),(4,2,2,'Weekend road trips','car',24000),(5,3,3,'A place to call home','home',95000),(6,1,1,'A laptop for new ideas','laptop',800)]
        for i,owner,category,title,image,value in fixtures:
            detail = {1:('product',{'brand':'TestBrand','model':'Model X'}),2:('vehicle',{'brand':'TestBrand','model':'City','year':2020,'mileage':5000,'color':'Blue','fuel_type':'petrol','transmission':'automatic','engine_volume':'2.00'}),3:('property_detail',{'area':'80.00','rooms':2,'bathrooms':1,'floor':2,'total_floors':5,'renovation':'Good'})}[category]
            item={'id':i,'owner_id':owner,'category_id':category,'subcategory_id':category,'title':title,'description':'A carefully kept item, ready for a new story. Happy to discuss a thoughtful exchange.','estimated_value':str(value),'city':'Душанбе','condition':'used','status':'available','created_at':'2026-11-26T08:00:00Z','preferences':[{'id':i,'category_id':1,'subcategory_id':None,'condition':None}],'images':[{'id':i,'image_url':f'/media/listings/{i:032x}.png'}],'product':None,'vehicle':None,'property_detail':None,'is_admin_paused':False}
            item[detail[0]]={'listing_id':i,**detail[1]}
            self.listings[i]=item
        self.trades = {11:{'id':11,'sender_id':2,'receiver_id':1,'offered_listing_id':2,'requested_listing_id':1,'comment':'Would you like to exchange?','status':'pending','sender_confirmed':False,'receiver_confirmed':False,'created_at':'2026-11-26T08:00:00Z','completed_at':None},12:{'id':12,'sender_id':1,'receiver_id':2,'offered_listing_id':3,'requested_listing_id':4,'comment':None,'status':'accepted','sender_confirmed':False,'receiver_confirmed':False,'created_at':'2026-11-25T08:00:00Z','completed_at':None}}
        self.notes = [{'id':21,'trade_id':11,'event_type':'trade_created','message':'New offer','is_read':False,'created_at':'2026-11-26T08:00:00Z'},{'id':22,'trade_id':12,'event_type':'trade_accepted','message':'Accepted','is_read':True,'created_at':'2026-11-25T08:00:00Z'}]
        self.favorites = {2}

    def respond(self, route):
        request=route.request
        parsed=urlparse(request.url)
        path=parsed.path
        if parsed.netloc!=urlparse(args.url).netloc or path=='/' or path.startswith('/static/'):
            route.continue_();return
        if path.startswith('/media/'):
            stem=Path(path).stem
            images={1:'camera',2:'headphones',3:'bicycle',4:'car',5:'home',6:'laptop'}
            name=images.get(int(stem,16)) if re.fullmatch(r'[0-9a-f]{32}',stem) else None
            route.fulfill(body=(root/'app/static/assets'/f'{name}.jpg').read_bytes() if name else png,content_type='image/jpeg' if name else 'image/png');return
        method=request.method
        query={key:values[0] for key,values in parse_qs(parsed.query).items()}
        payload=request.post_data_json if 'application/json' in request.headers.get('content-type','') else {}
        if method!='GET': self.writes.append((method,path,copy.deepcopy(payload)))
        try:
            status,result=self.handle(method,path,query,payload or {})
            if status==204: route.fulfill(status=204)
            else: route.fulfill(status=status,json=result)
        except Exception as error:
            route.fulfill(status=500,json={'detail':'Mock failure: '+type(error).__name__})

    def handle(self, method, path, query, body):
        parts=path.strip('/').split('/')
        limit=int(query.get('limit',20));offset=int(query.get('offset',0))
        user=self.users[self.current]
        if path=='/assistant/status': return 200,{'configured':self.ai_configured}
        if path=='/assistant/chat':
            if self.ai_mode=='limit': return 429,{'detail':'assistant_rate_limit'}
            return 200,{'answer':'Here is a matching listing. <img src=x onerror="window.aiInjected=true">','listings':[copy.deepcopy(self.listings[2])]}
        if path=='/auth/login': return 200,{'access_token':'mock-token','token_type':'bearer'}
        if path=='/auth/register': return 201,{**user,'username':body['username'],'role':'user'}
        if path in ('/auth/me','/users/me'):
            if method=='PATCH': user.update(body)
            return 200,copy.deepcopy(user)
        if path=='/users/me/avatar':
            user['avatar_url']='/media/avatars/abcdef123456.png' if method=='POST' else None
            return (204,None) if method=='DELETE' else (200,copy.deepcopy(user))
        if path in ('/categories','/subcategories'):
            collection=self.categories if path=='/categories' else self.subcategories
            if method=='POST':
                value={**body,'id':max([item['id'] for item in collection]+[0])+1};collection.append(value);return 201,value
            return 200,copy.deepcopy([item for item in collection if not query.get('category_id') or item.get('category_id')==int(query['category_id'])])
        if parts[0] in ('categories','subcategories') and len(parts)==2:
            collection=self.categories if parts[0]=='categories' else self.subcategories
            item=next(item for item in collection if item['id']==int(parts[1]))
            if method=='PATCH': item.update(body);return 200,copy.deepcopy(item)
            if method=='DELETE':
                used=any(row.get('subcategory_id')==item['id'] for row in self.listings.values()) if parts[0]=='subcategories' else any(row['category_id']==item['id'] for row in self.listings.values())
                if used:return 409,{'detail':'Category is used'}
                collection.remove(item);return 204,None
        if parts[0]=='users' and parts[1].isdigit():
            owner=self.users[int(parts[1])]
            rows=[item for item in self.listings.values() if item['owner_id']==owner['id'] and item['status']=='available']
            if len(parts)==3:return 200,self.page(rows,limit,offset)
            return 200,{**owner,'active_listing_count':len(rows),'completed_trade_count':2}
        if path in ('/listings','/listings/mine','/products','/vehicles','/properties','/admin/listings') and method=='GET':
            rows=list(self.listings.values())
            if path=='/listings/mine':rows=[item for item in rows if item['owner_id']==self.current]
            elif path!='/admin/listings':rows=[item for item in rows if item['status']=='available']
            if path in ('/products','/vehicles','/properties'):
                category={'/products':1,'/vehicles':2,'/properties':3}[path];rows=[item for item in rows if item['category_id']==category]
            for key in ('status','city','condition'):
                if query.get(key):rows=[item for item in rows if item[key]==query[key]]
            if query.get('subcategory_id'):rows=[item for item in rows if item['subcategory_id']==int(query['subcategory_id'])]
            if query.get('search'):rows=[item for item in rows if query['search'].lower() in item['title'].lower()]
            if query.get('min_value'):rows=[item for item in rows if float(item['estimated_value'])>=float(query['min_value'])]
            if query.get('max_value'):rows=[item for item in rows if float(item['estimated_value'])<=float(query['max_value'])]
            if query.get('sort')=='value_asc':rows.sort(key=lambda item:float(item['estimated_value']))
            if query.get('sort')=='value_desc':rows.sort(key=lambda item:-float(item['estimated_value']))
            return 200,self.page(rows,limit,offset)
        if path=='/listings' and method=='POST':
            identifier=max(self.listings)+1
            item={**copy.deepcopy(self.listings[1]),**body,'id':identifier,'owner_id':self.current,'images':[],'status':'available'}
            self.listings[identifier]=item;return 201,copy.deepcopy(item)
        if parts[0]=='listings' and parts[1].isdigit():
            item=self.listings[int(parts[1])]
            if len(parts)==2:
                if method=='GET':return 200,copy.deepcopy(item)
                if method=='PATCH':item.update(body);return 200,copy.deepcopy(item)
                if method=='DELETE':del self.listings[item['id']];return 204,None
            action=parts[2]
            if action=='similar':return 200,[copy.deepcopy(row) for row in self.listings.values() if row['id']!=item['id'] and row['category_id']==item['category_id']]
            if action=='images':
                if method=='POST':
                    image={'id':501+len(item['images']),'image_url':'/media/listings/abcdef123456.png'};item['images'].append(image);return 201,[image]
                item['images']=[image for image in item['images'] if image['id']!=int(parts[3])];return 204,None
            if action=='preferences':item['preferences']=body['preferences']
            elif action=='status':
                if item.get('is_admin_paused'):return 403,{'detail':'Only an admin can reactivate'}
                item['status']=body['status']
            else:item[{'property':'property_detail','product':'product','vehicle':'vehicle'}[action]].update(body)
            return 200,copy.deepcopy(item)
        if path=='/favorites':
            if method=='POST':self.favorites.add(body['listing_id']);return 201,{'id':10,'listing':self.listings[body['listing_id']]}
            return 200,[{'id':identifier,'listing':copy.deepcopy(self.listings[identifier]),'created_at':'2026-11-26T08:00:00Z'} for identifier in sorted(self.favorites) if identifier in self.listings][offset:offset+limit]
        if parts[0]=='favorites' and method=='DELETE':self.favorites.discard(int(parts[1]));return 204,None
        if path=='/notifications/unread-count':return 200,{'unread_count':sum(not note['is_read'] for note in self.notes)}
        if path=='/notifications/read-all':
            for note in self.notes:note['is_read']=True
            return 204,None
        if path=='/notifications':return 200,[copy.deepcopy(note) for note in self.notes if not query.get('is_read') or note['is_read']==(query['is_read']=='true')][offset:offset+limit]
        if parts[0]=='notifications':
            note=next(note for note in self.notes if note['id']==int(parts[1]));note['is_read']=True;return 200,copy.deepcopy(note)
        if path.startswith('/trades/compare/'):
            a,b=[float(self.listings[int(value)]['estimated_value']) for value in parts[-2:]]
            percent=abs(a-b)/max(a,b)*100 if max(a,b) else 0
            return 200,{'offered_value':a,'requested_value':b,'value_difference':abs(a-b),'percentage_difference':round(percent,2),'closeness_score':round(100-percent),'currency':'USD'}
        if path in ('/trades','/admin/trades'):
            if method=='POST':
                identifier=max(self.trades)+1;trade={**copy.deepcopy(self.trades[11]),**body,'id':identifier,'sender_id':self.current,'receiver_id':self.listings[body['requested_listing_id']]['owner_id'],'status':'pending'};self.trades[identifier]=trade;return 201,trade
            rows=list(self.trades.values())
            if query.get('direction')=='incoming':rows=[trade for trade in rows if trade['receiver_id']==self.current]
            if query.get('direction')=='outgoing':rows=[trade for trade in rows if trade['sender_id']==self.current]
            if query.get('status'):rows=[trade for trade in rows if trade['status']==query['status']]
            return 200,copy.deepcopy(rows[offset:offset+limit])
        if parts[0]=='trades' and parts[1].isdigit():
            trade=self.trades[int(parts[1])]
            if method=='PATCH':
                action=parts[2]
                if action=='confirm':
                    trade['sender_confirmed' if trade['sender_id']==self.current else 'receiver_confirmed']=True
                    if trade['sender_confirmed'] and trade['receiver_confirmed']:trade['status']='completed'
                else:trade['status']={'accept':'accepted','reject':'rejected','cancel':'cancelled'}[action]
            return 200,copy.deepcopy(trade)
        if parts[0]=='matches':return 200,[{'listing':copy.deepcopy(self.listings[2]),'score':94,'reasons':['Matches your exchange preferences','Your listing matches the other user\'s preferences','Same city'],'value_difference':'470.00'}]
        if path=='/admin/statistics':return 200,{'users_count':len(self.users),'listings_count':len(self.listings),'products_count':3,'vehicles_count':2,'properties_count':1,'active_trades_count':2,'completed_trades_count':4,'popular_categories':[{'category_id':category['id'],'name':category['name'],'slug':category['slug'],'listings_count':4-category['id']} for category in self.categories]}
        if path=='/admin/users':return 200,copy.deepcopy(list(self.users.values())[offset:offset+limit])
        if path.startswith('/admin/users/'):
            person=self.users[int(parts[2])];person.update(body);return 200,copy.deepcopy(person)
        if path.startswith('/admin/listings/'):
            item=self.listings[int(parts[2])];item['status']=body['status'];item['is_admin_paused']=body['status']=='paused';return 200,copy.deepcopy(item)
        return 404,{'detail':'Unhandled mock endpoint: '+method+' '+path}

    @staticmethod
    def page(rows,limit,offset):return {'items':copy.deepcopy(rows[offset:offset+limit]),'total':len(rows),'limit':limit,'offset':offset}


def ready(page):
    page.wait_for_function("document.querySelector('#app').getAttribute('aria-busy') === 'false' && document.querySelector('#app').dataset.route === (location.hash || '#/')")
    page.evaluate("async () => { await document.fonts.ready; await Promise.all(document.getAnimations().filter(a => a.effect?.getTiming().iterations !== Infinity).map(a => a.finished.catch(() => {}))); }")
    assert not page.locator('#app').get_attribute('data-error'), page.locator('#app').inner_text()

def visit(page,path):
    page.evaluate('(value) => { location.hash = value; }','#/'+path)
    ready(page)

with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    context=browser.new_context(viewport={'width':1440,'height':1000},device_scale_factor=1)
    context.add_init_script("sessionStorage.setItem('tradeloop-token','mock-token');localStorage.setItem('tradeloop-theme','light');localStorage.setItem('tradeloop-lang','en');")
    api=MockAPI()
    context.route('**/*',api.respond)
    page=context.new_page()
    errors=[]
    page.on('pageerror',lambda error:errors.append(str(error)))
    page.set_default_timeout(10000)
    page.goto(args.url,wait_until='domcontentloaded');ready(page)
    views=['','catalog','catalog/products','catalog/vehicles','catalog/properties','how','listing/2','dashboard','my-listings','profile/2','settings','favorites','create','edit/1','trades','trades/11','offer/2','notifications','matches','admin/overview','admin/users','admin/listings','admin/trades','admin/categories']
    count=0
    captures={'':'home','dashboard':'dashboard','settings':'settings','edit/1':'editor','listing/2':'listing','trades/11':'trade','admin/overview':'admin','matches':'matches'}
    for language in ('en','ru','tg'):
        page.locator('#language-select').select_option(language);ready(page)
        for theme in ('light','dark'):
            if page.locator('html').get_attribute('data-theme')!=theme:
                page.locator('[data-action="theme"]').click()
                page.wait_for_function('(theme)=>document.documentElement.dataset.theme===theme',arg=theme)
                page.wait_for_timeout(650)
            for view in views:
                visit(page,view)
                assert page.locator('html').get_attribute('lang')==language
                assert not page.evaluate('document.documentElement.scrollWidth > innerWidth'),f'Overflow: {language}/{theme}/{view}'
                count+=1
                if args.screenshots and language=='en' and view in captures:
                    page.screenshot(path=str(screens/f'{captures[view]}-{theme}.png'),full_page=True)
        print('Rendered:',language,flush=True)
    assert page.evaluate('[...window.translationMissing]')==[],page.evaluate('[...window.translationMissing]')
    page.locator('#language-select').select_option('en');ready(page)
    for width in (390,768,1024):
        page.set_viewport_size({'width':width,'height':900})
        for view in ('','dashboard','settings','create','trades/11','admin/users','admin/categories','catalog/properties','listing/2'):
            visit(page,view)
            assert not page.evaluate('document.documentElement.scrollWidth > innerWidth'),f'Mobile overflow {width}/{view}'
            if args.screenshots and width==390 and view in ('','dashboard','create'):
                page.screenshot(path=str(screens/f'{captures.get(view,view or "home")}-mobile.png'),full_page=True)
    page.set_viewport_size({'width':1440,'height':1000})
    visit(page,'settings')
    page.locator('#profile-form [name="username"]').fill('mira_updated')
    page.locator('#profile-form button').click();ready(page)
    page.wait_for_function("document.querySelector('#profile-form [name=username]').value==='mira_updated'")
    page.locator('#avatar-file').set_input_files({'name':'avatar.png','mimeType':'image/png','buffer':png})
    page.wait_for_function("document.querySelector('.avatar-editor img') !== null")
    page.locator('[data-action="remove-avatar"]').click()
    page.locator('#confirm-yes').click()
    page.wait_for_function("document.querySelector('.avatar-editor img') === null")
    visit(page,'edit/1')
    page.locator('[name="title"]').fill('Updated camera')
    page.locator('[data-action="add-preference"]').click()
    page.locator('.preference-row [name="pref_category"]').last.select_option('2')
    page.locator('#listing-files').set_input_files({'name':'photo.png','mimeType':'image/png','buffer':png})
    page.locator('#listing-form button[type="submit"]').click()
    page.wait_for_url(re.compile(r'.*#/listing/1$'));ready(page)
    assert api.listings[1]['title']=='Updated camera'
    assert any(method=='POST' and path=='/listings/1/images' for method,path,_ in api.writes)
    visit(page,'create')
    page.locator('[name="title"]').fill('A new camera')
    page.locator('textarea[name="description"]').fill('A new example listing with a long description')
    page.locator('[name="city"]').fill('Dushanbe')
    page.locator('[name="estimated_value"]').fill('400')
    page.locator('#listing-form button[type="submit"]').click()
    page.wait_for_url(re.compile(r'.*#/listing/7$'));ready(page)
    assert api.listings[7]['title']=='A new camera'
    visit(page,'offer/2')
    page.locator('#offer-form button').click()
    page.wait_for_url(re.compile(r'.*#/trades/13$'));ready(page)
    visit(page,'trades/11')
    page.locator('[data-trade-action="accept"]').click();page.locator('#confirm-yes').click()
    page.wait_for_function("document.querySelector('[data-trade-action=confirm]') !== null")
    assert api.trades[11]['status']=='accepted'
    visit(page,'notifications')
    page.locator('[data-action="read-all"]').click()
    page.wait_for_function("document.querySelectorAll('[data-read-note]').length===0")
    visit(page,'admin/users')
    page.locator('[data-user-status="2"]').click();page.locator('#confirm-yes').click()
    page.wait_for_function("document.querySelector('[data-user-status=\"2\"]').dataset.active==='true'")
    assert not api.users[2]['is_active']
    visit(page,'admin/categories')
    page.locator('[data-category-form="subcategory"]').first.click()
    page.locator('#category-form [name="name"]').fill('New subcategory')
    page.locator('#category-form button').click()
    page.wait_for_function("!document.querySelector('#category-dialog').open")
    assert any(item['name']=='New subcategory' for item in api.subcategories)
    assert page.evaluate('[...window.translationMissing]')==[],page.evaluate('[...window.translationMissing]')
    # Assistant: translations, mobile layout, setup/error states, safe text, and account changes.
    for language in ('en','ru','tg'):
        page.locator('#language-select').select_option(language);ready(page)
        for width in (390,768,1440):
            page.set_viewport_size({'width':width,'height':900})
            page.locator('#assistant-launcher').click()
            page.locator('#assistant-input').wait_for(state='visible')
            page.wait_for_function("!document.querySelector('#assistant-input').disabled")
            assert not page.evaluate('document.documentElement.scrollWidth > innerWidth')
            assert page.locator('#assistant-title').inner_text()==page.evaluate("window.translate('aiTitle')")
            if args.screenshots and width in (390,1440):
                page.screenshot(path=str(screens/f'assistant-{language}-{width}.png'),full_page=True)
            page.keyboard.press('Escape')
            assert not page.locator('#assistant-panel').is_visible()
    page.set_viewport_size({'width':1440,'height':1000})
    api.ai_configured=False
    page.locator('#assistant-launcher').click()
    page.wait_for_function("document.querySelector('.ai-status').textContent===window.translate('aiSetup')")
    assert page.locator('#assistant-input').is_disabled()
    page.keyboard.press('Escape');api.ai_configured=True
    page.locator('#assistant-launcher').click()
    page.wait_for_function("!document.querySelector('#assistant-input').disabled")
    page.locator('#assistant-input').fill('Find headphones in Dushanbe')
    page.locator('#assistant-form button').click()
    page.locator('.ai-message-assistant').wait_for()
    assert '<img' in page.locator('.ai-message-assistant p').inner_text()
    assert not page.evaluate('Boolean(window.aiInjected)')
    assert page.locator('.ai-listing').get_attribute('href')=='#/listing/2'
    api.ai_mode='limit'
    page.locator('#assistant-input').fill('Try again')
    page.locator('#assistant-form button').click()
    page.wait_for_function("document.querySelector('.ai-status-error')?.textContent===window.translate('aiLimit')")
    assert page.locator('#assistant-input').input_value()=='Try again'
    api.ai_mode='success'
    page.locator('.ai-clear').click()
    assert page.locator('.ai-message').count()==0
    page.locator('[data-action="logout"]').click();ready(page)
    assert page.locator('#assistant-panel a[href="#/login"]').is_visible()
    assert page.locator('.ai-message').count()==0
    assert page.evaluate('[...window.translationMissing]')==[],page.evaluate('[...window.translationMissing]')
    assert not errors,errors
    context.close()
    guest=browser.new_context(viewport={'width':390,'height':850})
    guest.route('**/*',api.respond)
    guest_page=guest.new_page();guest_page.goto(args.url,wait_until='domcontentloaded');ready(guest_page)
    for view in ('login','register','dashboard'):
        visit(guest_page,view)
        assert not guest_page.evaluate('document.documentElement.scrollWidth > innerWidth')
    visit(guest_page,'login')
    guest_page.locator('[name="username"]').fill('mira_updated')
    guest_page.locator('[name="password"]').fill('TestingPassword123!')
    guest_page.locator('#auth-form button').click()
    guest_page.wait_for_url(re.compile(r'.*#/dashboard$'));ready(guest_page)
    guest.close();browser.close()
print(f'PASS: {count} translated/themed screen renders, mobile widths, forms, uploads, exchanges, moderation, categories, login, and assistant chat. All API data mocked.')
