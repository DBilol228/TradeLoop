'use strict';

const $ = (selector, parent = document) => parent.querySelector(selector);
const $$ = (selector, parent = document) => [...parent.querySelectorAll(selector)];
const h = value => String(value ?? '').replace(/[&<>"']/g, value => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[value]));
const t = window.translate;
const icon = name => `<svg aria-hidden="true"><use href="#i-${name}"/></svg>`;
const storage = {
  get(key, fallback = '') { try { return localStorage.getItem(key) || fallback; } catch { return fallback; } },
  set(key, value) { try { localStorage.setItem(key, value); } catch {} }
};
const locale = () => ({en:'en-US', ru:'ru-RU', tg:'tg-TJ'}[document.documentElement.lang]);
const number = value => new Intl.NumberFormat(locale(), {maximumFractionDigits:2}).format(Number(value) || 0);
const date = value => value ? new Intl.DateTimeFormat(locale(), {dateStyle:'medium'}).format(new Date(value)) : '—';
const money = value => `${number(value)} USD`;
let token = sessionStorage.getItem('tradeloop-token') || '';
let savedExamples;
try { savedExamples = new Set(JSON.parse(storage.get('tradeloop-saved', '[]'))); } catch { savedExamples = new Set(); }
const S = {user:null, categories:[], subcategories:[], saved:new Set(), examples:savedExamples, next:'dashboard', page:0, version:0, filter:{}, tab:{}, cache:new Map(), unread:0, view:'', editor:null, previewCatalog:false};
const samples = () => [];
const isDemo = id => String(id).startsWith('demo-');
const categoryName = category => category && ['products','vehicles','properties'].includes(category.slug) ? t(category.slug) : category?.name || '—';
const categoryOf = item => S.categories.find(category => category.id === item.category_id) || {slug:item.slug};
const imageURL = value => typeof value === 'string' && /^\/media\/(listings|avatars)\/[a-f0-9]+\.(jpg|png|webp)$/.test(value) ? value : '';
const imageFor = item => item.image || imageURL(item.images?.[0]?.image_url) || '/static/assets/no-photo.svg';
const avatar = (user, size = '') => imageURL(user?.avatar_url) ? `<img class="avatar ${size}" src="${h(imageURL(user.avatar_url))}" alt="${h(user.username)}">` : `<span class="avatar avatar-letter ${size}" aria-hidden="true">${h(user?.username?.slice(0,1).toUpperCase() || 'T')}</span>`;
const link = (path, text, style = 'button button-blue') => `<a class="${style}" href="#/${path}">${text}</a>`;
const statusBadge = status => `<span class="status-badge status-${h(status)}">${h(t(status))}</span>`;
let toastTimer;
let confirmationResolve;
let themeTransition;

function toast(message) {
  clearTimeout(toastTimer);
  $('#toast').textContent = message;
  $('#toast').hidden = false;
  toastTimer = setTimeout(() => { $('#toast').hidden = true; }, 4500);
}

async function api(path, options = {}) {
  const headers = new Headers(options.headers || {});
  if (token) headers.set('Authorization', `Bearer ${token}`);
  if (options.json !== undefined) { headers.set('Content-Type','application/json'); options.body = JSON.stringify(options.json); }
  const response = await fetch(path, {...options, headers});
  const body = response.status === 204 ? null : await response.json().catch(() => null);
  if (!response.ok) {
    const error = new Error(typeof body?.detail === 'string' ? body.detail : 'Request failed');
    error.status = response.status;
    if (response.status === 401 && token) { token = ''; sessionStorage.removeItem('tradeloop-token'); S.user = null; shell(); }
    throw error;
  }
  return body;
}

function errorText(error) {
  if (error.status === 401) return t('sessionExpired');
  if (error.status === 403) return error.message.includes('admin') ? t('moderationHelp') : t('denied');
  if (error.status === 404) return t('notFound');
  if (error.status === 409) return t('conflict');
  if (error.status === 413) return t('photoInvalid');
  if (error.status === 422) return t('invalid');
  return t('errorHelp');
}

function go(path, replace = false) {
  if (location.hash === `#/${path}`) render();
  else if (replace) { history.replaceState(null, '', `#/${path}`); render(); }
  else location.hash = `/${path}`;
}

function route() {
  const raw = location.hash.replace(/^#\/?/, '');
  const [path, query = ''] = raw.split('?');
  return {parts:path.split('/').filter(Boolean), query:new URLSearchParams(query)};
}

function confirmAction(message) {
  if (confirmationResolve) confirmationResolve(false);
  $('#confirm-title').textContent = t('confirmTitle');
  $('#confirm-message').textContent = message;
  $('#confirm-cancel').textContent = t('cancel');
  $('#confirm-yes').textContent = t('confirm');
  $('#confirm-dialog').returnValue = '';
  $('#confirm-dialog').showModal();
  return new Promise(resolve => { confirmationResolve = resolve; });
}

async function toggleTheme(event) {
  if (themeTransition) return;
  const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  const update = () => { document.documentElement.dataset.theme = next; storage.set('tradeloop-theme',next); themeControls(); };
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!document.startViewTransition || reduced) { update(); return; }
  const bounds = event?.target?.closest('button')?.getBoundingClientRect();
  const x = bounds ? bounds.left + bounds.width/2 : innerWidth/2;
  const y = bounds ? bounds.top + bounds.height/2 : 80;
  const radius = Math.hypot(Math.max(x,innerWidth-x),Math.max(y,innerHeight-y));
  themeTransition = document.startViewTransition(update);
  try {
    await themeTransition.ready;
    await document.documentElement.animate({clipPath:[`circle(0px at ${x}px ${y}px)`,`circle(${radius}px at ${x}px ${y}px)`]}, {duration:550,easing:'cubic-bezier(.2,.7,.2,1)',pseudoElement:'::view-transition-new(root)'}).finished;
  } catch {} finally { themeTransition = null; }
}

function themeControls() {
  const dark = document.documentElement.dataset.theme === 'dark';
  $$('[data-action="theme"]').forEach(button => { button.innerHTML = icon(dark ? 'sun' : 'moon'); button.setAttribute('aria-label', t('switchTheme')); button.setAttribute('aria-pressed',String(dark)); });
  $$('[data-theme-choice]').forEach(button => button.classList.toggle('selected', button.dataset.themeChoice === document.documentElement.dataset.theme));
  $('meta[name="theme-color"]').content = dark ? '#10141e' : '#2952ee';
}

function shell() {
  window.tradeLoopAssistant?.sync(S.user?.id || null);
  $('#announcement').textContent = t('announcement');
  const current = route().parts[0] || 'home';
  $('#site-header').innerHTML = `<a class="logo" href="#/" aria-label="TradeLoop"><span class="logo-mark">${icon('loop')}</span>trade<span>loop</span></a><nav class="nav" aria-label="${t('catalog')}"><a href="#/catalog" class="${current==='catalog'?'active':''}">${t('catalog')}</a><a href="#/how">${t('how')}</a><a href="#/dashboard">${t('dashboard')}</a></nav><div class="header-actions"><label class="language-control"><span class="sr-only">${t('language')}</span><select id="language-select" aria-label="${t('language')}"><option value="en">ENG</option><option value="ru">RUS</option><option value="tg">TJK</option></select></label><button class="icon-button" data-action="theme"></button><a class="icon-button header-notifications" href="#/notifications" aria-label="${t('notifications')}">${icon('bell')}${S.unread ? `<span class="notification-count">${S.unread>9?'9+':S.unread}</span>`:''}</a><a class="header-account" href="#/${S.user?'dashboard':'login'}">${S.user ? avatar(S.user,'small') : t('login')}</a>${link('create',`${icon('plus')}<span>${t('create')}</span>`,'button button-dark header-create')}</div>`;
  $('#language-select').value = document.documentElement.lang;
  $('#site-footer').innerHTML = `<a class="logo" href="#/">trade<span>loop</span></a><p>${t('footer')}</p><span>© ${new Date().getFullYear()} TradeLoop</span><a href="#/how">${t('how')}</a>`;
  themeControls();
}

function heading(title, subtitle = '', action = '') {
  return `<div class="page-heading"><div><p class="eyebrow">TradeLoop / ${t('catalog')}</p><h1>${title}<span class="blue-period">.</span></h1>${subtitle?`<p>${subtitle}</p>`:''}</div>${action}</div>`;
}

function empty(title = t('empty'), description = t('emptyHelp'), action = '') {
  return `<div class="empty-panel"><span class="empty-symbol">${icon('spark')}</span><h2>${title}</h2><p>${description}</p>${action}</div>`;
}

function accountLayout(content, active) {
  const nav = [['dashboard','grid','dashboard'],['my-listings','box','myListings'],['trades','loop','trades'],['favorites','heart','favorites'],['notifications','bell','notifications'],['matches','spark','matches'],['settings','settings','settings']];
  if (S.user?.role === 'admin') nav.push(['admin','shield','admin']);
  return `<div class="workspace wrap"><aside class="workspace-sidebar"><div class="sidebar-person">${avatar(S.user)}<div><strong>${h(S.user?.username)}</strong><span>${t(S.user?.role === 'admin'?'admin':'account')}</span></div></div><nav class="workspace-nav">${nav.map(([path,graphic,key])=>`<a href="#/${path}" class="${active===path?'selected':''}">${icon(graphic)}<span>${t(key)}</span>${path==='notifications'&&S.unread?`<span class="nav-count">${S.unread}</span>`:''}</a>`).join('')}</nav><button class="sidebar-logout" data-action="logout">${t('logout')}</button><div class="sidebar-note">${icon('loop')}<p>${t('footer')}</p></div></aside><div class="workspace-main">${content}</div></div>`;
}

function loginGate() {
  S.next = location.hash.replace(/^#\//,'') || 'dashboard';
  return `<div class="wrap standalone">${empty(t('loginNeeded'),t('loginNeededHelp'),link('login',t('login')))}</div>`;
}

function categoryTabs(active = 'all') {
  return `<div class="category-row"><a class="category ${active==='all'?'active':''}" href="#/catalog"><span class="category-icon">✳</span>${t('allCategories')}</a>${[['products','box'],['vehicles','car'],['properties','home']].map(([slug,graphic])=>`<a class="category ${active===slug?'active':''}" href="#/catalog/${slug}">${icon(graphic)}${t(slug)}</a>`).join('')}<span class="category-note">${t('noShopping')}</span></div>`;
}

function card(item, options = {}) {
  const demo = isDemo(item.id);
  const saved = demo ? S.examples.has(String(item.id)) : S.saved.has(String(item.id));
  return `<article class="listing-card"><div class="card-image"><a href="#/listing/${item.id}" aria-label="${h(item.title)}"><img src="${h(imageFor(item))}" alt="${h(item.title)}" loading="lazy"></a><button class="favorite-button ${saved?'saved':''}" data-save="${item.id}" aria-label="${t(saved?'removeSaved':'saveItem')}" aria-pressed="${saved}">${icon('heart')}</button><span class="card-badge">${demo?t('example'):t(item.condition==='new'?'new':'used')}</span></div><div class="card-meta"><span>${h(item.city)}</span>${!demo?statusBadge(item.status):`<span>${t('example')}</span>`}</div><a class="card-title" href="#/listing/${item.id}">${h(item.title)}</a><p class="card-value">${t('estimatedValue')}: <strong>${money(item.estimated_value)}</strong></p><div class="card-exchange">${icon('loop')}<span>${t('exchangeFor')}: <strong>${demo?t('sampleExchange'):t('openOffers')}</strong></span></div>${options.manage?`<div class="card-manage">${link(`edit/${item.id}`,`${icon('edit')}${t('edit')}`,'text-button')}${['available','paused'].includes(item.status)?`<button class="text-button" data-listing-status="${item.id}" data-next-status="${item.status==='available'?'paused':'available'}">${t(item.status==='available'?'pause':'reactivate')}</button><button class="icon-button danger-text" data-delete-listing="${item.id}" aria-label="${t('delete')}">${icon('trash')}</button>`:''}</div>`:''}${options.score!==undefined?`<div class="match-card-score"><strong>${options.score}%</strong><span>${t('matchScore')}</span></div><div class="card-manage">${link(`offer/${item.id}`,t('propose'),'button button-blue compact')}</div>`:''}</article>`;
}

function pagination(shown, total, page = 0) {
  return `<div class="results-footer"><span>${t('showing',{shown,total})}</span><div class="pager">${page>0?`<button class="button button-outline compact" data-page="${page-1}">${t('previous')}</button>`:''}${shown<total?`<button class="button button-outline compact" data-page="${page+1}">${t('next')}</button>`:''}</div></div>`;
}

function howSection() {
  return `<section class="how-section"><div class="wrap"><div class="how-heading"><p class="eyebrow">${t('whyExchange')}</p><h2>${t('howTitle')}</h2></div><div class="how-grid">${[['plus','step1'],['search','step2'],['loop','step3']].map(([graphic,key])=>`<article><span class="how-icon">${icon(graphic)}</span><h3>${t(key)}</h3><p>${t(`${key}Help`)}</p></article>`).join('')}</div></div></section>`;
}

async function homeView() {
  let items = [];
  let examples = false;
  try { items = (await api('/listings?limit=6')).items; } catch {}


  return `<section class="hero wrap"><div class="hero-copy"><p class="eyebrow"><span class="small-loop">↔</span>${t('heroEyebrow')}</p><h1>${t('heroLine1')}<br><span class="underlined">${t('heroLine2')}</span></h1><p class="hero-description">${t('heroDescription')}</p>${link('catalog',`${t('findExchange')}${icon('search')}`)}<div class="hero-caption"><span class="mini-check">${icon('check')}</span>${t('heroCaption')}</div></div><div class="hero-art"><span class="orbit orbit-one"></span><span class="orbit orbit-two"></span><div class="hero-card headphones-card"><div class="hero-image"><img src="/static/assets/headphones.jpg" alt="${t('demo1')}" fetchpriority="high"></div><div class="hero-card-text"><span>${t('heroCard1')}</span><strong>${t('heroCard1b')}</strong></div></div><div class="hero-card camera-card"><div class="hero-image"><img src="/static/assets/camera.jpg" alt="${t('demo2')}" fetchpriority="high"></div><div class="hero-card-text"><span>${t('heroCard2')}</span><strong>${t('heroCard2b')}</strong></div></div><div class="exchange-seal">${icon('loop')}<span>${t('mutual')}</span></div><span class="art-note">${t('heroNote')}</span></div><div class="hero-bottom"><span>${t('heroBottom')}</span><span class="hero-bottom-end">${t('heroBottom2')} ✳</span></div></section><section class="search-section wrap"><form id="home-search" class="search-bar">${icon('search')}<input name="search" aria-label="${t('search')}" placeholder="${t('searchPlaceholder')}" maxlength="150"><button class="button button-blue">${t('search')}</button></form>${categoryTabs()}</section><section class="catalog wrap"><div class="section-heading"><div><p class="eyebrow">${t('catalogEyebrow')}</p><h2>${t('catalogTitle')}</h2></div>${link('catalog',t('catalog'),'text-button')}</div>${examples?`<p class="catalog-notice">${t('demoNotice')}</p>`:''}${items.length?`<div class="listing-grid home-grid">${items.map(item=>card(item)).join('')}</div>`:empty(t('noResults'),t('noResultsHelp'),link('create',t('firstListing')))}</section>${howSection()}<section class="final-cta wrap"><div><p class="eyebrow">${t('ctaEyebrow')}</p><h2>${t('ctaTitle')}</h2></div>${link('create',`${t('firstListing')}${icon('plus')}`)}<span class="cta-asterisk" aria-hidden="true">✳</span></section>`;
}

function field(name, label, value = '', type = 'text', attributes = '') {
  return `<label class="field"><span>${t(label)}</span><input name="${name}" type="${type}" value="${h(value ?? '')}" ${attributes}></label>`;
}

function selectField(name, label, options, value = '', attributes = '') {
  return `<label class="field"><span>${t(label)}</span><select name="${name}" ${attributes}>${options.map(([option,text])=>`<option value="${h(option)}" ${String(value)===String(option)?'selected':''}>${h(text)}</option>`).join('')}</select></label>`;
}

const sortOptions = () => ['newest','oldest','value_asc','value_desc'].map(key=>[key,t({value_asc:'valueAsc',value_desc:'valueDesc'}[key]||key)]);
const conditionOptions = () => [['',t('anyCondition')],['new',t('new')],['used',t('used')]];

async function catalogView(slug = 'all') {
  if (!['all','products','vehicles','properties'].includes(slug)) return empty(t('notFound'));
  const filters = S.filter[slug] || {};
  const params = new URLSearchParams({limit:'12',offset:String(S.page*12),sort:filters.sort||'newest'});
  for (const [key,value] of Object.entries(filters)) if (value !== '' && key !== 'sort') params.set(key,value);
  const page = await api(`/${slug==='all'?'listings':slug}?${params}`);
  let items = page.items;
  let total = page.total;
  let examples = false;
  const subcategories = S.subcategories.filter(item=>slug==='all'||S.categories.find(category=>category.id===item.category_id)?.slug===slug);
  return `<section class="wrap catalog-page">${heading(slug==='all'?t('catalogTitle'):t(slug),t('smartHelp'))}${categoryTabs(slug)}<div class="catalog-layout"><aside class="filters catalog-filters"><form id="catalog-filters"><div class="filter-title"><h3>${t('filters')}</h3><button class="text-button" type="button" data-action="reset-filters">${t('reset')}</button></div>${field('search','search',filters.search||'','search','maxlength="150"')}${field('city','city',filters.city||'','text','maxlength="100"')}${selectField('subcategory_id','subcategory',[['',t('all')],...subcategories.map(item=>[item.id,item.name])],filters.subcategory_id)}${['all','products'].includes(slug)?selectField('condition','condition',conditionOptions(),filters.condition):''}<div class="form-columns">${field('min_value','from',filters.min_value,'number','min="0" step="0.01"')}${field('max_value','to',filters.max_value,'number','min="0" step="0.01"')}</div>${slug==='products'||slug==='vehicles'?field('brand','brand',filters.brand||''):''}${slug==='vehicles'?`${field('model','model',filters.model||'')}<div class="form-columns">${field('min_year','minYear',filters.min_year,'number','min="1800"')}${field('max_year','maxYear',filters.max_year,'number','min="1800"')}${field('min_mileage','minMileage',filters.min_mileage,'number','min="0"')}${field('max_mileage','maxMileage',filters.max_mileage,'number','min="0"')}</div>${selectField('fuel_type','fuel_type',[['',t('all')],...['petrol','diesel','electric','hybrid'].map(key=>[key,t(key)])],filters.fuel_type)}${selectField('transmission','transmission',[['',t('all')],...['manual','automatic'].map(key=>[key,t(key)])],filters.transmission)}`:''}${slug==='properties'?`<div class="form-columns">${field('min_area','minArea',filters.min_area,'number','min="0.01" step="0.01"')}${field('max_area','maxArea',filters.max_area,'number','min="0.01" step="0.01"')}</div>${field('rooms','rooms',filters.rooms,'number','min="0"')}${field('renovation','renovation',filters.renovation||'')}`:''}${selectField('sort','sort',sortOptions(),filters.sort||'newest')}<button class="button button-dark full-width">${t('apply')}</button><p class="filter-footnote">${t('valueNote')}</p></form></aside><div class="results-area">${examples?`<p class="catalog-notice">${t('demoNotice')}</p>`:''}${items.length?`<div class="listing-grid">${items.map(item=>card(item)).join('')}</div>`:empty(t('noResults'),t('noResultsHelp'),'<button class="button button-outline" data-action="reset-filters">'+t('reset')+'</button>')}${pagination(Math.min((S.page+1)*12,total),total,S.page)}</div></div></section>`;
}

async function getListing(id) {
  if (isDemo(id)) return samples().find(item=>item.id===id);
  if (!S.cache.has(String(id))) S.cache.set(String(id),await api(`/listings/${Number(id)}`));
  return S.cache.get(String(id));
}

async function listingView(id) {
  const item = await getListing(id);
  if (!item) return empty(t('notFound'));
  const demo = isDemo(id);
  let seller = null, similar = [];
  if (!demo) [seller,similar] = await Promise.all([api(`/users/${item.owner_id}`).catch(()=>null),api(`/listings/${item.id}/similar?limit=3`).catch(()=>[])]);
  const mine = item.owner_id === S.user?.id;
  const photos = item.images?.map(image=>imageURL(image.image_url)).filter(Boolean) || [];
  const details = item.product || item.vehicle || item.property_detail || {};
  const attributes = Object.entries(details).filter(([key,value])=>key!=='listing_id' && value!==null && value!=='');
  const preferenceNames = item.preferences?.map(pref=>`${categoryName(S.categories.find(category=>category.id===pref.category_id))}${pref.subcategory_id?' / '+(S.subcategories.find(sub=>sub.id===pref.subcategory_id)?.name||''):''}`) || [];
  return `<section class="wrap listing-page"><button type="button" class="button button-outline compact listing-back" data-action="listing-back"><span aria-hidden="true">←</span> ${t('back')}</button><div class="breadcrumbs"><a href="#/catalog">${t('catalog')}</a><span>/</span><span>${h(categoryName(categoryOf(item)))}</span></div><div class="detail-layout"><div><div class="gallery-main"><img id="gallery-main" src="${h(imageFor(item))}" alt="${h(item.title)}">${demo?`<span class="card-badge">${t('example')}</span>`:''}</div>${photos.length>1?`<div class="gallery-thumbs">${photos.map(url=>`<button data-gallery="${h(url)}"><img src="${h(url)}" alt="${t('photos')}"></button>`).join('')}</div>`:''}<div class="detail-body"><h2>${t('description')}</h2><p class="detail-description">${h(item.description||t('sampleDescription'))}</p>${attributes.length?`<h2>${t('itemDetails')}</h2><dl class="spec-grid">${attributes.map(([key,value])=>`<div><dt>${t(key)}</dt><dd>${h(['fuel_type','transmission'].includes(key)&&window.translations[value]?t(value):value)}</dd></div>`).join('')}</dl>`:''}<h2>${t('exchangePreferences')}</h2><div class="preference-tags">${preferenceNames.length?preferenceNames.map(value=>`<span>${h(value)}</span>`).join(''):`<span>${t('openOffers')}</span>`}</div></div></div><aside class="detail-summary panel"><p class="eyebrow">${demo?t('example'):t(mine?'yourItem':'details')}</p><h1>${h(item.title)}</h1><div class="detail-meta">${icon('pin')}${h(item.city)} · ${t(item.condition==='new'?'new':'used')}</div>${!demo?statusBadge(item.status):''}<p class="detail-value">${money(item.estimated_value)}</p><p class="muted small-text">${t('fairNote')}</p><div class="stack-actions">${mine?link(`edit/${id}`,`${icon('edit')}${t('edit')}`):link(demo?'create':`offer/${id}`,t(demo?'firstListing':'propose'))}<button class="button button-outline" data-save="${id}">${icon('heart')}${t('saveItem')}</button></div>${seller?`<a class="seller-card" href="#/profile/${seller.id}">${avatar(seller)}<div><span>${t('seller')}</span><strong>${h(seller.username)}</strong><small>${t('memberSince')} ${date(seller.created_at)}</small></div></a>`:''}${categoryOf(item).slug!=='products'?`<p class="small-text muted">${t('agreementNote')}</p>`:''}</aside></div>${similar.length?`<section class="related-section"><div class="section-heading"><h2>${t('catalogEyebrow')}</h2></div><div class="listing-grid home-grid">${similar.map(value=>card(value)).join('')}</div></section>`:''}</section>`;
}

function authView(register = false) {
  return `<section class="wrap auth-layout"><div class="auth-art"><img src="/static/assets/camera.jpg" alt="${t('demo2')}"><div><p class="eyebrow">TradeLoop</p><h2>${t('heroLine1')}<br>${t('heroLine2')}</h2></div></div><div class="auth-panel"><p class="eyebrow">${t('account')}</p><h1>${t(register?'welcomeNew':'welcome')}</h1><p class="muted">${t('authHelp')}</p><form id="auth-form" data-register="${register}">${field('username','username','','text','required minlength="3" maxlength="50" autocomplete="username"')}${register?field('email','email','','email','required autocomplete="email"'):''}${field('password','password','','password',`required minlength="8" maxlength="128" autocomplete="${register?'new':'current'}-password"`)}<p class="form-error" role="alert"></p><button class="button button-blue full-width">${t(register?'register':'login')}</button></form><a class="text-button auth-switch" href="#/${register?'login':'register'}">${t(register?'hasAccount':'noAccount')}</a></div></section>`;
}

async function dashboardView() {
  const [page,trades,profile] = await Promise.all([api('/listings/mine?limit=6'),api('/trades?status=pending&limit=100'),api(`/users/${S.user.id}`)]);
  return accountLayout(`${heading(`${t('welcome')} ${h(S.user.username)}`,t('overviewHelp'),link('create',`${icon('plus')}${t('create')}`))}<div class="metric-grid">${[[profile.active_listing_count,'activeListings','box'],[trades.length,'pending','loop'],[profile.completed_trade_count,'completedTrades','check'],[S.unread,'notifications','bell']].map(([value,key,graphic])=>`<article class="metric panel"><span>${icon(graphic)}</span><strong>${number(value)}</strong><p>${t(key)}</p></article>`).join('')}</div><div class="dashboard-banner"><div><span class="eyebrow">SmartSwap</span><h2>${t('smartTitle')}</h2><p>${t('smartHelp')}</p></div>${link('matches',t('discoverMatches'),'button button-outline')}</div><div class="section-heading"><h2>${t('recentListings')}</h2>${link('my-listings',t('manageAll'),'text-button')}</div>${page.items.length?`<div class="listing-grid workspace-grid">${page.items.map(item=>card(item,{manage:true})).join('')}</div>`:empty(t('empty'),t('needListing'),link('create',t('firstListing')))}`,'dashboard');
}

async function myListingsView() {
  const status = S.tab['my-listings'] || '';
  const page = await api(`/listings/mine?limit=12&offset=${S.page*12}${status?'&status='+status:''}`);
  return accountLayout(`${heading(t('myListings'),t('overviewHelp'),link('create',`${icon('plus')}${t('create')}`))}${tabs('my-listings',['','available','paused','reserved','traded'],status)}${page.items.length?`<div class="listing-grid workspace-grid">${page.items.map(item=>card(item,{manage:true})).join('')}</div>`:empty(t('empty'),t('needListing'),link('create',t('firstListing')))}${pagination(Math.min((S.page+1)*12,page.total),page.total,S.page)}`,'my-listings');
}

function tabs(group, values, active = '') {
  return `<div class="tabs" role="group">${values.map(value=>`<button class="tab ${active===value?'selected':''}" data-tab-group="${group}" data-tab="${value}">${t(value||'all')}</button>`).join('')}</div>`;
}

async function favoritesView() {
  const records = S.user ? await api(`/favorites?limit=12&offset=${S.page*12}`) : [];
  const examples = samples().filter(item=>S.examples.has(item.id));
  const items = [...records.map(record=>record.listing),...(S.page===0?examples:[])];
  records.forEach(record=>S.saved.add(String(record.listing.id)));
  const content = `${heading(t('favorites'),t('catalogEyebrow'))}${examples.length?`<p class="catalog-notice">${t('noRealData')}</p>`:''}${items.length?`<div class="listing-grid workspace-grid">${items.map(item=>card(item)).join('')}</div>`:empty(t('empty'),t('emptyHelp'),link('catalog',t('catalog')))}${S.user?pagination(S.page*12+records.length,records.length===12?(S.page+1)*12+1:S.page*12+records.length,S.page):''}`;
  return S.user?accountLayout(content,'favorites'):`<section class="wrap standalone">${content}</section>`;
}

async function profileView(id) {
  const [person,page] = await Promise.all([api(`/users/${Number(id)}`),api(`/users/${Number(id)}/listings?limit=12&offset=${S.page*12}`)]);
  return `<section class="wrap standalone"><div class="public-profile panel">${avatar(person,'large')}<div><p class="eyebrow">${t('publicProfile')}</p><h1>${h(person.username)}</h1><p class="muted">${t('memberSince')} ${date(person.created_at)}</p></div><div class="profile-numbers"><strong>${number(person.active_listing_count)}<span>${t('activeListings')}</span></strong><strong>${number(person.completed_trade_count)}<span>${t('completedTrades')}</span></strong></div></div><div class="section-heading"><h2>${t('listings')}</h2></div>${page.items.length?`<div class="listing-grid home-grid">${page.items.map(item=>card(item)).join('')}</div>`:empty()}${pagination(Math.min((S.page+1)*12,page.total),page.total,S.page)}</section>`;
}

async function settingsView() {
  return accountLayout(`${heading(t('settings'),t('settingsHelp'),link(`profile/${S.user.id}`,t('publicProfile'),'button button-outline'))}<div class="settings-layout"><section class="panel settings-panel"><h2>${t('account')}</h2><div class="avatar-editor">${avatar(S.user,'large')}<div><label class="button button-outline compact">${t('changeAvatar')}<input type="file" id="avatar-file" accept="image/jpeg,image/png,image/webp" hidden></label>${S.user.avatar_url?`<button class="text-button danger-text" data-action="remove-avatar">${t('removeAvatar')}</button>`:''}<p class="small-text muted">JPEG, PNG, WebP · 5 MB</p></div></div><form id="profile-form">${field('username','username',S.user.username,'text','required minlength="3" maxlength="50" autocomplete="username"')}${field('email','email',S.user.email,'email','required autocomplete="email"')}<p class="form-error" role="alert"></p><button class="button button-blue">${t('save')}</button></form></section><section class="panel settings-panel"><h2>${t('theme')}</h2><p class="muted">${t('appearanceHelp')}</p><div class="theme-options">${['light','dark'].map(theme=>`<button class="theme-preview ${document.documentElement.dataset.theme===theme?'selected':''}" data-theme-choice="${theme}"><span class="theme-swatch ${theme}"><i></i><i></i><i></i></span><strong>${icon(theme==='dark'?'moon':'sun')}${t(theme)}</strong></button>`).join('')}</div><label class="field"><span>${t('language')}</span><select id="settings-language"><option value="en" ${document.documentElement.lang==='en'?'selected':''}>English · ENG</option><option value="ru" ${document.documentElement.lang==='ru'?'selected':''}>Русский · RUS</option><option value="tg" ${document.documentElement.lang==='tg'?'selected':''}>Тоҷикӣ · TJK</option></select></label><p class="small-text muted">${t('preferencesSaved')}</p></section></div>`,'settings');
}

function preferenceRow(pref = {}) {
  const category = pref.category_id || S.categories[0]?.id;
  const subs = S.subcategories.filter(sub=>sub.category_id===Number(category));
  return `<div class="preference-row">${selectField('pref_category','category',S.categories.map(item=>[item.id,categoryName(item)]),category,'data-pref-category')}${selectField('pref_subcategory','subcategory',[['',t('all')],...subs.map(sub=>[sub.id,sub.name])],pref.subcategory_id||'')}${selectField('pref_condition','condition',conditionOptions(),pref.condition||'')}<button type="button" class="icon-button danger-text" data-action="remove-preference" aria-label="${t('delete')}">${icon('close')}</button></div>`;
}

function readPreferences(form) {
  return $$('.preference-row',form).map(row=>({category_id:Number($('[name="pref_category"]',row).value),subcategory_id:Number($('[name="pref_subcategory"]',row).value)||null,condition:$('[name="pref_condition"]',row).value||null}));
}

const detailFields = {
  products:[['brand','text'],['model','text']],
  vehicles:[['brand','text'],['model','text'],['year','number'],['mileage','number'],['color','text'],['fuel_type','select'],['transmission','select'],['engine_volume','number']],
  properties:[['area','number'],['rooms','number'],['bathrooms','number'],['floor','number'],['total_floors','number'],['renovation','text']]
};

function editorDetails(slug, values = {}) {
  return (detailFields[slug]||[]).map(([name,type])=>{
    if (name==='fuel_type') return selectField(name,name,[['',t('optional')],...['petrol','diesel','electric','hybrid'].map(key=>[key,t(key)])],values[name]);
    if (name==='transmission') return selectField(name,name,[['',t('optional')],...['manual','automatic'].map(key=>[key,t(key)])],values[name]);
    let attributes = type==='text'?'maxlength="100"':'';
    if (name==='area') attributes = 'required min="0.01" step="0.01"';
    else if (name==='engine_volume') attributes = 'min="0.01" max="999.99" step="0.01"';
    else if (name==='year') attributes = `min="1800" max="${new Date().getFullYear()+1}" step="1"`;
    else if (type==='number') attributes = name==='floor'?'step="1"':`min="${name==='total_floors'?1:0}" step="1"`;
    return field(name,name,values[name],type,attributes);
  }).join('');
}

async function editorView(id) {
  if (!S.categories.length) return accountLayout(empty(t('create'),t('categorySetup'),S.user.role==='admin'?link('admin/categories',t('categories')):''),'my-listings');
  let item = id ? await getListing(id) : null;
  if (item && item.owner_id!==S.user.id) { const error = new Error('Not owner'); error.status = 403; throw error; }
  if (item && !['available','paused'].includes(item.status)) return accountLayout(empty(t('edit'),t('conflict')),'my-listings');
  const category = item?categoryOf(item):S.categories[0];
  const slug = category.slug;
  const details = item?.product || item?.vehicle || item?.property_detail || {};
  S.editor = {id:item?.id||null,slug,selectedFiles:[],images:item?.images||[]};
  const subs = S.subcategories.filter(sub=>sub.category_id===category.id);
  return accountLayout(`${heading(t(item?'edit':'create'),t('step1Help'))}<form id="listing-form" data-id="${item?.id||''}" class="editor-layout"><div class="editor-sections"><section class="panel editor-panel"><div class="panel-heading"><span class="how-icon">${icon('box')}</span><h2>${t('basicInfo')}</h2></div>${field('title','title',item?.title,'text','required minlength="3" maxlength="150"') }<div class="form-columns">${selectField('category_id','category',S.categories.map(value=>[value.id,categoryName(value)]),category.id,item?'disabled':'')}${selectField('subcategory_id','subcategory',[['',t('optional')],...subs.map(sub=>[sub.id,sub.name])],item?.subcategory_id||'',item?'disabled':'')}</div><label class="field"><span>${t('description')}</span><textarea name="description" rows="5" required minlength="10" maxlength="10000">${h(item?.description||'')}</textarea></label><div class="form-columns">${field('city','city',item?.city,'text','required maxlength="100"')}${field('estimated_value','estimatedValue',item?.estimated_value,'number','required min="0" max="999999999999.99" step="0.01"')}${selectField('condition','condition',conditionOptions(),item?.condition||'')}</div></section><section class="panel editor-panel"><div class="panel-heading"><span class="how-icon">${icon('settings')}</span><h2>${t('itemDetails')}</h2></div><div id="editor-details" class="form-columns">${editorDetails(slug,details)}</div></section><section class="panel editor-panel"><div class="panel-heading"><span class="how-icon">${icon('loop')}</span><h2>${t('exchangePreferences')}</h2></div><p class="muted small-text">${t('preferenceHelp')}</p><div id="preference-list">${(item?.preferences||[]).map(preference=>preferenceRow(preference)).join('')}</div><button type="button" class="button button-outline compact" data-action="add-preference">${icon('plus')}${t('addPreference')}</button></section><section class="panel editor-panel"><div class="panel-heading"><span class="how-icon">${icon('upload')}</span><h2>${t('photos')}</h2></div><p class="muted small-text">${t('photoHelp')}</p>${item?.images?.length?`<div class="existing-photos">${item.images.map(image=>`<div class="photo-preview"><img src="${h(imageURL(image.image_url))}" alt="${t('photos')}"><button type="button" class="icon-button" data-delete-photo="${image.id}" data-listing-id="${item.id}" aria-label="${t('delete')}">${icon('trash')}</button></div>`).join('')}</div>`:''}<label class="upload-zone">${icon('upload')}<strong>${t('addPhotos')}</strong><span>JPEG · PNG · WebP</span><input id="listing-files" type="file" accept="image/jpeg,image/png,image/webp" multiple hidden></label><div id="new-photo-previews" class="existing-photos"></div></section></div><aside class="panel editor-summary"><p class="eyebrow">${t('summary')}</p><h2>${t(item?'save':'firstListing')}</h2><p class="muted">${t('valueNote')}</p><div class="summary-preview"><span id="editor-summary-title">${h(item?.title||t('yourItem'))}</span><strong id="editor-summary-value">${money(item?.estimated_value||0)}</strong></div><p class="form-error" role="alert"></p><button class="button button-blue full-width" type="submit">${t(item?'save':'publish')}</button><a href="#/my-listings" class="button button-outline full-width">${t('cancel')}</a></aside></form>`,'my-listings');
}

function refreshEditorCategory() {
  const form = $('#listing-form');
  const category = S.categories.find(item=>item.id===Number($('[name="category_id"]',form).value));
  if (!category) return;
  S.editor.slug = category.slug;
  $('#editor-details').innerHTML = editorDetails(category.slug);
  $('[name="subcategory_id"]',form).innerHTML = `<option value="">${t('optional')}</option>` + S.subcategories.filter(sub=>sub.category_id===category.id).map(sub=>`<option value="${sub.id}">${h(sub.name)}</option>`).join('');
}

async function submitListing(form) {
  const data = new FormData(form);
  const category = S.categories.find(item=>item.id===Number(data.get('category_id')||S.categories.find(value=>value.slug===S.editor.slug)?.id));
  const files = S.editor.selectedFiles;
  if (files.length + S.editor.images.length > 10 || files.some(file=>file.size>5*1024*1024 || !['image/jpeg','image/png','image/webp'].includes(file.type))) throw new Error(t('photoInvalid'));
  const core = {title:String(data.get('title')).trim(),description:String(data.get('description')).trim(),city:String(data.get('city')).trim(),estimated_value:data.get('estimated_value'),condition:data.get('condition')||null};
  const details = {};
  for (const [name,type] of detailFields[category.slug]) { const value = data.get(name); details[name] = value===''||value===null?null:type==='number'?Number(value):String(value).trim(); }
  const preferences = readPreferences(form);
  const detailKey = {products:'product',vehicles:'vehicle',properties:'property_detail'}[category.slug];
  let id = Number(form.dataset.id)||null;
  let changed = false;
  try {
    if (id) {
      await api(`/listings/${id}`,{method:'PATCH',json:core}); changed = true;
      await api(`/listings/${id}/${category.slug==='properties'?'property':category.slug==='vehicles'?'vehicle':'product'}`,{method:'PATCH',json:details});
      await api(`/listings/${id}/preferences`,{method:'PATCH',json:{preferences}});
    } else {
      const created = await api('/listings',{method:'POST',json:{...core,category_id:category.id,subcategory_id:Number(data.get('subcategory_id'))||null,preferences,[detailKey]:details}});
      id = created.id; changed = true; form.dataset.id = String(id); S.editor.id = id;
      $('[name="category_id"]',form).disabled = true;
    }
    if (files.length) { const upload = new FormData(); files.forEach(file=>upload.append('files',file)); await api(`/listings/${id}/images`,{method:'POST',body:upload}); S.editor.selectedFiles = []; }
  } catch (error) { S.cache.delete(String(id)); if (changed) error.partial = true; throw error; }
  S.cache.delete(String(id));
  S.previewCatalog = false;
  toast(t('updated')); go(`listing/${id}`);
}

async function tradeItems(trade) {
  const [offered,requested] = await Promise.all([getListing(trade.offered_listing_id),getListing(trade.requested_listing_id)]);
  return {offered,requested};
}

function tradeButtons(trade) {
  const recipient = trade.receiver_id===S.user.id;
  if (trade.status==='pending') return recipient?`<button class="button button-blue compact" data-trade-action="accept" data-trade-id="${trade.id}">${t('accept')}</button><button class="button button-outline compact" data-trade-action="reject" data-trade-id="${trade.id}">${t('reject')}</button>`:`<button class="button button-outline compact" data-trade-action="cancel" data-trade-id="${trade.id}">${t('cancelOffer')}</button>`;
  if (trade.status==='accepted') return (recipient?trade.receiver_confirmed:trade.sender_confirmed)?`<span class="muted">${t('youConfirmed')} · ${t('waitingOther')}</span>`:`<button class="button button-blue" data-trade-action="confirm" data-trade-id="${trade.id}">${t('confirmExchange')}</button>`;
  return '';
}

async function tradesView() {
  const tab = S.tab.trades || '';
  const params = new URLSearchParams({limit:'12',offset:String(S.page*12)});
  if (['incoming','outgoing'].includes(tab)) params.set('direction',tab);
  if (tab==='history') params.set('status','completed');
  const trades = await api(`/trades?${params}`);
  const contents = await Promise.all(trades.map(async trade=>{
    const {offered,requested} = await tradeItems(trade);
    return `<article class="trade-card panel"><div class="trade-card-heading"><span class="muted small-text">${t(trade.receiver_id===S.user.id?'incoming':'outgoing')} · ${date(trade.created_at)}</span>${statusBadge(trade.status)}</div><a href="#/trades/${trade.id}" class="trade-pair"><div><img src="${h(imageFor(offered))}" alt="${h(offered.title)}"><strong>${h(offered.title)}</strong><span>${money(offered.estimated_value)}</span></div><span class="pair-symbol">${icon('loop')}</span><div><img src="${h(imageFor(requested))}" alt="${h(requested.title)}"><strong>${h(requested.title)}</strong><span>${money(requested.estimated_value)}</span></div></a><div class="trade-card-actions">${link(`trades/${trade.id}`,t('details'),'text-button')}<div>${tradeButtons(trade)}</div></div></article>`;
  }));
  return accountLayout(`${heading(t('trades'),t('offerTitle'))}${tabs('trades',['','incoming','outgoing','history'],tab)}${contents.length?`<div class="trade-grid">${contents.join('')}</div>`:empty(t('empty'),t('needListing'),link('catalog',t('catalog')))}${pagination(S.page*12+trades.length,trades.length===12?(S.page+1)*12+1:S.page*12+trades.length,S.page)}`,'trades');
}

function miniItem(item, label) {
  return `<a href="#/listing/${item.id}" class="panel mini-item"><img src="${h(imageFor(item))}" alt="${h(item.title)}"><div><p class="eyebrow">${label}</p><h3>${h(item.title)}</h3><p>${money(item.estimated_value)}</p><span class="small-text muted">${h(item.city)}</span></div></a>`;
}

async function tradeView(id) {
  const trade = await api(`/trades/${Number(id)}`);
  const {offered,requested} = await tradeItems(trade);
  const comparison = await api(`/trades/compare/${offered.id}/${requested.id}`);
  return accountLayout(`${heading(t('tradeDetails'),date(trade.created_at),statusBadge(trade.status))}<div class="trade-detail-pair">${miniItem(offered,t(offered.owner_id===S.user.id?'yourItem':'otherItem'))}<span class="pair-symbol">${icon('loop')}</span>${miniItem(requested,t(requested.owner_id===S.user.id?'yourItem':'otherItem'))}</div><div class="trade-detail-layout"><section class="panel editor-panel"><h2>${t('timeline')}</h2><ol class="trade-timeline">${[[true,'offerCreated'],[['accepted','completed'].includes(trade.status),'itemsReserved'],[trade.sender_confirmed,'senderConfirmed'],[trade.receiver_confirmed,'receiverConfirmed'],[trade.status==='completed','bothConfirmed']].map(([done,key])=>`<li class="${done?'done':''}"><span>${done?icon('check'):''}</span>${t(key)}</li>`).join('')}</ol>${trade.comment?`<p class="eyebrow">${t('comment')}</p><p class="detail-description">${h(trade.comment)}</p>`:''}<div class="stack-actions">${tradeButtons(trade)}</div>${trade.status==='accepted'?`<p class="small-text muted">${t('confirmationHelp')}</p>`:''}${categoryOf(offered).slug!=='products'||categoryOf(requested).slug!=='products'?`<p class="notice">${t('agreementNote')}</p>`:''}</section>${comparisonPanel(comparison)}</div>`,'trades');
}

function comparisonPanel(comparison) {
  return `<aside class="panel comparison-panel"><p class="eyebrow">FairTrade</p><h2>${t('fairTrade')}</h2><div class="score-ring" style="--score:${Math.max(0,Math.min(100,comparison.closeness_score))}"><strong>${number(comparison.closeness_score)}<small>/ 100</small></strong></div><p class="center muted">${t('closeness')}</p><dl class="comparison-values"><div><dt>${t('yourItem')}</dt><dd>${money(comparison.offered_value)}</dd></div><div><dt>${t('otherItem')}</dt><dd>${money(comparison.requested_value)}</dd></div><div><dt>${t('valueDifference')}</dt><dd>${money(comparison.value_difference)}</dd></div></dl><p class="small-text muted">${t('fairNote')}</p></aside>`;
}

async function offerView(id) {
  const target = await getListing(id);
  if (!target || isDemo(id)) return accountLayout(empty(t('example'),t('noRealData'),link('create',t('create'))),'trades');
  if (target.owner_id===S.user.id) return accountLayout(empty(t('yourItem'),t('needListing'),link('catalog',t('catalog'))),'trades');
  const mine = (await api('/listings/mine?status=available&limit=100')).items;
  const selectedId = Number(S.tab[`offer-${id}`]) || mine[0]?.id;
  const selected = mine.find(item=>item.id===selectedId);
  const comparison = selected?await api(`/trades/compare/${selected.id}/${target.id}`):null;
  return accountLayout(`${heading(t('offerTitle'),t('chooseOffer'))}${mine.length?`<div class="offer-layout"><div>${miniItem(target,t('otherItem'))}<form id="offer-form" data-target="${target.id}"><section class="panel editor-panel"><h2>${t('chooseOffer')}</h2><div class="offer-choices">${mine.map(item=>`<label class="offer-choice ${selectedId===item.id?'selected':''}"><input type="radio" name="offered_listing_id" value="${item.id}" ${selectedId===item.id?'checked':''} required><img src="${h(imageFor(item))}" alt="${h(item.title)}"><span><strong>${h(item.title)}</strong><small>${money(item.estimated_value)}</small></span></label>`).join('')}</div><label class="field"><span>${t('comment')}</span><textarea name="comment" rows="3" maxlength="2000"></textarea></label><p class="form-error" role="alert"></p><button class="button button-blue">${t('sendOffer')}</button></section></form></div>${comparisonPanel(comparison)}</div>`:empty(t('empty'),t('needListing'),link('create',t('create')))}`,'trades');
}

async function notificationsView() {
  const tab = S.tab.notifications || '';
  const notifications = await api(`/notifications?limit=20&offset=${S.page*20}${tab==='unread'?'&is_read=false':''}`);
  return accountLayout(`${heading(t('notifications'),t('authHelp'),`<button class="button button-outline" data-action="read-all">${icon('check')}${t('readAll')}</button>`)}${tabs('notifications',['','unread'],tab)}${notifications.length?`<div class="notification-list">${notifications.map(note=>`<article class="notification-row panel ${note.is_read?'':'unread'}"><span class="notification-symbol">${icon(note.event_type==='trade_completed'?'check':'loop')}</span><div><h3>${window.translations[note.event_type]?t(note.event_type):h(note.message)}</h3><p class="muted small-text">${date(note.created_at)}</p>${note.trade_id?link(`trades/${note.trade_id}`,t('details'),'text-button'):''}</div>${!note.is_read?`<button class="icon-button" data-read-note="${note.id}" aria-label="${t('markRead')}">${icon('check')}</button>`:''}</article>`).join('')}</div>`:empty(t('allCaughtUp'),t('emptyHelp'))}${pagination(S.page*20+notifications.length,notifications.length===20?(S.page+1)*20+1:S.page*20+notifications.length,S.page)}`,'notifications');
}

async function matchesView() {
  const mine = (await api('/listings/mine?status=available&limit=100')).items;
  const id = Number(S.tab.matches) || mine[0]?.id;
  const matches = id?await api(`/matches/${id}?limit=30`):[];
  const reason = text => text.startsWith('Value similarity')?t('matchValue'):text.includes('your exchange')?t('matchYou'):text.includes('other user')?t('matchThem'):text==='Same city'?t('matchCity'):t('matchCondition');
  return accountLayout(`${heading(t('matches'),t('smartHelp'))}${mine.length?`<section class="panel matching-source">${icon('spark')}${selectField('match-listing','selectListing',mine.map(item=>[item.id,item.title]),id)}<p>${t('preferenceHelp')}</p></section>${matches.length?`<div class="listing-grid workspace-grid match-grid">${matches.map(match=>`<div>${card(match.listing,{score:match.score})}<details class="match-reasons"><summary>${t('matchingWhy')}</summary><ul>${match.reasons.map(value=>`<li>${reason(value)}</li>`).join('')}</ul><p>${t('valueDifference')}: ${money(match.value_difference)}</p></details></div>`).join('')}</div>`:empty(t('noResults'),t('noResultsHelp'))}`:empty(t('empty'),t('needListing'),link('create',t('create')))}`,'matches');
}

function table(headers, rows) {
  return `<div class="table-scroll"><table class="data-table"><thead><tr>${headers.map(header=>`<th>${header}</th>`).join('')}</tr></thead><tbody>${rows.join('')}</tbody></table></div>`;
}

async function adminView(tab = 'overview') {
  if (S.user.role!=='admin') return accountLayout(empty(t('forbidden'),t('denied')),'admin');
  const nav = `<div class="admin-tabs">${[['overview','statistics'],['users','users'],['listings','listings'],['trades','trades'],['categories','categories']].map(([value,key])=>link(`admin/${value}`,t(key),`tab ${tab===value?'selected':''}`)).join('')}</div>`;
  let body = '';
  if (tab==='overview') {
    const stats = await api('/admin/statistics');
    const maximum = Math.max(1,...stats.popular_categories.map(category=>category.listings_count));
    body = `<div class="metric-grid">${[[stats.users_count,'totalUsers','user'],[stats.listings_count,'totalListings','box'],[stats.active_trades_count,'activeTrades','loop'],[stats.completed_trades_count,'completedTrades','check']].map(([value,key,graphic])=>`<article class="metric panel"><span>${icon(graphic)}</span><strong>${number(value)}</strong><p>${t(key)}</p></article>`).join('')}</div><section class="panel editor-panel"><div class="section-heading"><h2>${t('popularCategories')}</h2>${icon('chart')}</div>${stats.popular_categories.length?`<div class="bar-chart">${stats.popular_categories.map(category=>`<div><label>${h(categoryName(category))}<strong>${number(category.listings_count)}</strong></label><span><i style="width:${Math.max(0,Math.min(100,category.listings_count/maximum*100))}%"></i></span></div>`).join('')}</div>`:empty()}</section>`;
  } else if (tab==='users') {
    const people = await api(`/admin/users?limit=20&offset=${S.page*20}`);
    body = `<section class="panel">${table([t('user'),t('role'),t('status'),t('settings')],people.map(person=>`<tr><td><a class="table-person" href="#/profile/${person.id}">${avatar(person,'small')}<span><strong>${h(person.username)}</strong><small>${h(person.email)}</small></span></a></td><td>${t(person.role)}</td><td>${statusBadge(person.is_active?'active':'blocked')}</td><td><button class="button button-outline compact ${person.is_active?'danger-text':''}" data-user-status="${person.id}" data-active="${!person.is_active}" ${person.id===S.user.id?'disabled':''}>${t(person.is_active?'block':'unblock')}</button></td></tr>`))}</section>${pagination(S.page*20+people.length,people.length===20?(S.page+1)*20+1:S.page*20+people.length,S.page)}`;
  } else if (tab==='listings') {
    const status = S.tab['admin-listings'] || '';
    const page = await api(`/admin/listings?limit=12&offset=${S.page*12}${status?'&status='+status:''}`);
    body = `${tabs('admin-listings',['','available','paused','reserved','traded'],status)}<section class="panel">${table([t('listings'),t('estimatedValue'),t('status'),t('moderation')],page.items.map(item=>`<tr><td><a class="table-person" href="#/listing/${item.id}"><img class="table-thumb" src="${h(imageFor(item))}" alt="${h(item.title)}"><span><strong>${h(item.title)}</strong><small>${h(item.city)}</small></span></a></td><td>${money(item.estimated_value)}</td><td>${statusBadge(item.status)}</td><td>${['available','paused'].includes(item.status)?`<button class="button button-outline compact" data-moderate="${item.id}" data-next-status="${item.status==='available'?'paused':'available'}">${t(item.status==='available'?'pause':'reactivate')}</button>`:'—'}</td></tr>`))}</section>${pagination(Math.min((S.page+1)*12,page.total),page.total,S.page)}`;
  } else if (tab==='trades') {
    const status = S.tab['admin-trades'] || '';
    const trades = await api(`/admin/trades?limit=20&offset=${S.page*20}${status?'&status='+status:''}`);
    body = `${tabs('admin-trades',['','pending','accepted','completed','rejected','cancelled'],status)}<section class="panel">${table([t('trades'),t('outgoing'),t('incoming'),t('status'),t('date')],trades.map(trade=>`<tr><td>#${trade.id}</td><td>${link(`profile/${trade.sender_id}`,`#${trade.sender_id}`,'text-button')}</td><td>${link(`profile/${trade.receiver_id}`,`#${trade.receiver_id}`,'text-button')}</td><td>${statusBadge(trade.status)}</td><td>${date(trade.created_at)}</td></tr>`))}</section>${pagination(S.page*20+trades.length,trades.length===20?(S.page+1)*20+1:S.page*20+trades.length,S.page)}`;
  } else if (tab==='categories') {
    body = `<div class="admin-category-actions"><button class="button button-blue" data-category-form="category" ${S.categories.length>=3?'disabled':''}>${icon('plus')}${t('addCategory')}</button><button class="button button-outline" data-category-form="subcategory">${icon('plus')}${t('addSubcategory')}</button></div>${S.categories.length>=3?`<p class="muted small-text">${t('categoryLimit')}</p>`:''}<div class="category-management">${S.categories.map(category=>{
      const subs = S.subcategories.filter(sub=>sub.category_id===category.id);
      return `<section class="panel category-panel"><div class="panel-heading"><span class="how-icon">${icon({products:'box',vehicles:'car',properties:'home'}[category.slug]||'box')}</span><div><h2>${h(categoryName(category))}</h2><p class="muted small-text">${h(category.name)}</p></div><div class="row-actions"><button class="icon-button" data-category-form="category" data-edit-category="${category.id}" aria-label="${t('edit')}">${icon('edit')}</button><button class="icon-button danger-text" data-delete-category="${category.id}" aria-label="${t('delete')}">${icon('trash')}</button></div></div><div class="subcategory-list">${subs.length?subs.map(sub=>`<div><span>${h(sub.name)}</span><div><button class="icon-button" data-category-form="subcategory" data-edit-category="${sub.id}" aria-label="${t('edit')}">${icon('edit')}</button><button class="icon-button danger-text" data-delete-subcategory="${sub.id}" aria-label="${t('delete')}">${icon('trash')}</button></div></div>`).join(''):`<p class="muted">${t('noSubcategories')}</p>`}</div><button class="text-button" data-category-form="subcategory" data-parent-category="${category.id}">${t('addSubcategory')}</button></section>`;
    }).join('')}</div>`;
  } else body = empty(t('notFound'));
  return accountLayout(`${heading(t('admin'),t('moderation'))}${nav}${body}`,'admin');
}

async function refreshCategories() {
  [S.categories,S.subcategories] = await Promise.all([api('/categories'),api('/subcategories')]);
}

function categoryDialog(type, id = '', parent = '') {
  const editing = id ? (type==='category'?S.categories:S.subcategories).find(item=>item.id===Number(id)) : null;
  const existingSlugs = new Set(S.categories.map(category=>category.slug));
  const slugs = ['products','vehicles','properties'].filter(slug=>!existingSlugs.has(slug));
  $('#category-dialog-title').textContent = t(editing?'edit':type==='category'?'addCategory':'addSubcategory');
  const form = $('#category-form');
  form.dataset.type = type; form.dataset.id = String(id||'');
  form.innerHTML = `${field('name','name',editing?.name||'','text','required minlength="1" maxlength="100"')}${!editing?(type==='category'?selectField('slug','slug',slugs.map(slug=>[slug,t(slug)]),slugs[0],'required'):selectField('category_id','category',S.categories.map(category=>[category.id,categoryName(category)]),parent||S.categories[0]?.id,'required')):''}<p class="form-error" role="alert"></p><button class="button button-blue full-width">${t('save')}</button>`;
  $('#category-dialog').showModal();
}

async function updateUnread() {
  if (!S.user) { S.unread = 0; shell(); return; }
  try { S.unread = (await api('/notifications/unread-count')).unread_count; } catch { S.unread = 0; }
  shell();
}

function protectedView(view) { return ['dashboard','my-listings','settings','create','edit','trades','offer','notifications','matches','admin'].includes(view); }

async function render(keepScroll = false) {
  const version = ++S.version;
  const {parts} = route();
  const view = parts[0] || 'home';
  S.view = view;
  $('#app').setAttribute('aria-busy','true');
  delete $('#app').dataset.route;
  delete $('#app').dataset.error;
  shell();
  if (!keepScroll) { $('#app').innerHTML = `<div class="wrap page-loading"><span class="loading-spinner"></span><p>${t('loading')}</p></div>`; window.scrollTo({top:0,behavior:'instant'}); }
  let content;
  try {
    if (protectedView(view) && !S.user) content = loginGate();
    else if (view==='home') content = await homeView();
    else if (view==='catalog') content = await catalogView(parts[1]||'all');
    else if (view==='how') content = `<div class="how-page">${howSection()}<div class="wrap center standalone">${link('create',t('create'))}</div></div>`;
    else if (view==='listing') content = await listingView(parts[1]);
    else if (view==='login'||view==='register') content = S.user ? await dashboardView() : authView(view==='register');
    else if (view==='dashboard') content = await dashboardView();
    else if (view==='my-listings') content = await myListingsView();
    else if (view==='profile') content = await profileView(parts[1]);
    else if (view==='settings') content = await settingsView();
    else if (view==='favorites') content = await favoritesView();
    else if (view==='create'||view==='edit') content = await editorView(view==='edit'?parts[1]:null);
    else if (view==='trades') content = parts[1]?await tradeView(parts[1]):await tradesView();
    else if (view==='offer') content = await offerView(parts[1]);
    else if (view==='notifications') content = await notificationsView();
    else if (view==='matches') content = await matchesView();
    else if (view==='admin') content = await adminView(parts[1]||'overview');
    else content = `<div class="wrap standalone">${empty(t('notFound'),t('emptyHelp'),link('',t('home')))}</div>`;
    if (version!==S.version) return;
    $('#app').innerHTML = content;
    $('#app').dataset.view = view;
    $('#app').dataset.route = location.hash || '#/';
    $('#app').setAttribute('aria-busy','false');
    document.title = `${t({home:'home','my-listings':'myListings',listing:'details',create:'create',edit:'edit',offer:'propose',how:'how'}[view]||view)} · TradeLoop`;
    themeControls();
  } catch (error) {
    if (version!==S.version) return;
    $('#app').innerHTML = `<div class="wrap standalone">${empty(error.status===404?t('notFound'):t('error'),h(errorText(error)),`<button class="button button-blue" data-action="retry">${t('retry')}</button>`)}</div>`;
    $('#app').dataset.route = location.hash || '#/';
    $('#app').dataset.error = 'true';
    $('#app').setAttribute('aria-busy','false');
  }
}

async function changeLanguage(language) {
  if (!['en','ru','tg'].includes(language)) return;
  const form = $('#listing-form,#profile-form,#auth-form');
  const draft = form ? {id:form.id,values:[...new FormData(form).entries()].filter(([,value])=>typeof value==='string'),preferences:form.id==='listing-form'?readPreferences(form):null,files:S.editor?.selectedFiles||[]} : null;
  document.documentElement.lang = language;
  storage.set('tradeloop-lang',language);
  await render(true);
  if (draft) {
    const restored = $('#'+draft.id);
    if (restored) {
      for (const [name,value] of draft.values) {
        if (name.startsWith('pref_')) continue;
        const input = [...restored.elements].find(element=>element.name===name);
        if (input && input.type!=='file') input.value = value;
      }
      if (draft.id==='listing-form') {
        if (!restored.dataset.id) refreshEditorCategory();
        for (const [name,value] of draft.values) { if (name.startsWith('pref_')) continue; const input = [...restored.elements].find(element=>element.name===name); if (input && input.type!=='file') input.value = value; }
        $('#preference-list').innerHTML = draft.preferences.map(pref=>preferenceRow(pref)).join('');
        S.editor.selectedFiles = draft.files;
        renderNewPhotos();
      }
    }
  }
}

function renderNewPhotos() {
  const container = $('#new-photo-previews');
  if (!container) return;
  $$('.photo-preview img',container).forEach(image=>URL.revokeObjectURL(image.src));
  container.innerHTML = S.editor.selectedFiles.map(file=>`<div class="photo-preview"><img src="${URL.createObjectURL(file)}" alt="${h(file.name)}"><span>${h(file.name)}</span></div>`).join('');
}

async function toggleSaved(id) {
  if (isDemo(id)) {
    if (S.examples.has(id)) S.examples.delete(id); else S.examples.add(id);
    storage.set('tradeloop-saved',JSON.stringify([...S.examples]));
    toast(t('sampleSaved'));
  } else {
    if (!S.user) { S.next = location.hash.replace(/^#\//,''); go('login'); return; }
    const saved = S.saved.has(String(id));
    await api(saved?`/favorites/${Number(id)}`:'/favorites',{method:saved?'DELETE':'POST',...(saved?{}:{json:{listing_id:Number(id)}})});
    if (saved) S.saved.delete(String(id)); else S.saved.add(String(id));
    toast(t('actionDone'));
  }
  if (S.view==='favorites') { await render(true); return; }
  $$(`[data-save="${CSS.escape(String(id))}"]`).forEach(button=>{const saved=isDemo(id)?S.examples.has(id):S.saved.has(String(id));button.classList.toggle('saved',saved);button.setAttribute('aria-pressed',String(saved));button.setAttribute('aria-label',t(saved?'removeSaved':'saveItem'));});
}

document.addEventListener('click', async event=>{
  const button = event.target.closest('button,[data-theme-choice]');
  if (!button) return;
  if (button.dataset.action==='listing-back') { go(listingBackRoute); return; }
  if (button.dataset.action==='theme') { toggleTheme(event); return; }
  if (button.dataset.themeChoice) { if (button.dataset.themeChoice!==document.documentElement.dataset.theme) toggleTheme(event); return; }
  if (button.dataset.gallery) { $('#gallery-main').src = button.dataset.gallery; return; }
  if (button.dataset.action==='close-category') { $('#category-dialog').close(); return; }
  if (button.dataset.action==='add-preference') { $('#preference-list').insertAdjacentHTML('beforeend',preferenceRow()); return; }
  if (button.dataset.action==='remove-preference') { button.closest('.preference-row').remove(); return; }
  if (button.dataset.categoryForm) { categoryDialog(button.dataset.categoryForm,button.dataset.editCategory,button.dataset.parentCategory); return; }
  button.disabled = true;
  try {
    if (button.dataset.save) await toggleSaved(button.dataset.save);
    else if (button.dataset.page!==undefined) { S.page = Number(button.dataset.page); await render(); }
    else if (button.dataset.tabGroup) { S.tab[button.dataset.tabGroup] = button.dataset.tab; S.page = 0; await render(true); }
    else if (button.dataset.action==='retry') await render();
    else if (button.dataset.action==='reset-filters') { S.filter[route().parts[1]||'all'] = {}; S.page = 0; await render(true); }
    else if (button.dataset.action==='logout') { token='';sessionStorage.removeItem('tradeloop-token');S.user=null;S.saved.clear();S.cache.clear();S.unread=0;toast(t('signedOut'));go(''); }
    else if (button.dataset.listingStatus) { await api(`/listings/${button.dataset.listingStatus}/status`,{method:'PATCH',json:{status:button.dataset.nextStatus}}); S.cache.delete(button.dataset.listingStatus); toast(t('updated')); await render(true); }
    else if (button.dataset.deleteListing) { if (await confirmAction(t('deleteQuestion'))) { await api(`/listings/${button.dataset.deleteListing}`,{method:'DELETE'});S.cache.delete(button.dataset.deleteListing);toast(t('actionDone'));await render(true); } }
    else if (button.dataset.deletePhoto) { if (await confirmAction(t('deleteQuestion'))) { await api(`/listings/${button.dataset.listingId}/images/${button.dataset.deletePhoto}`,{method:'DELETE'});S.cache.delete(button.dataset.listingId);toast(t('photoDeleted'));await render(true); } }
    else if (button.dataset.action==='remove-avatar') { if (await confirmAction(t('deleteQuestion'))) { await api('/users/me/avatar',{method:'DELETE'});S.user.avatar_url=null;toast(t('photoDeleted'));await render(true); } }
    else if (button.dataset.action==='read-all') { await api('/notifications/read-all',{method:'PATCH'});await updateUnread();await render(true); }
    else if (button.dataset.readNote) { await api(`/notifications/${button.dataset.readNote}/read`,{method:'PATCH'});await updateUnread();await render(true); }
    else if (button.dataset.tradeAction) {
      const message = {accept:'acceptConfirm',reject:'declineConfirm',cancel:'cancelConfirm',confirm:'completedConfirm'}[button.dataset.tradeAction];
      if (await confirmAction(t(message))) { await api(`/trades/${button.dataset.tradeId}/${button.dataset.tradeAction}`,{method:'PATCH'});S.cache.clear();await updateUnread();toast(t('updated'));await render(true); }
    }
    else if (button.dataset.userStatus) { if (await confirmAction(t(button.dataset.active==='true'?'unblock':'block')+'?')) { await api(`/admin/users/${button.dataset.userStatus}/status`,{method:'PATCH',json:{is_active:button.dataset.active==='true'}});toast(t('updated'));await render(true); } }
    else if (button.dataset.moderate) { await api(`/admin/listings/${button.dataset.moderate}/status`,{method:'PATCH',json:{status:button.dataset.nextStatus}});S.cache.delete(button.dataset.moderate);toast(t('updated'));await render(true); }
    else if (button.dataset.deleteCategory||button.dataset.deleteSubcategory) { if (await confirmAction(t('deleteQuestion'))) { await api(`/${button.dataset.deleteCategory?'categories':'subcategories'}/${button.dataset.deleteCategory||button.dataset.deleteSubcategory}`,{method:'DELETE'});await refreshCategories();toast(t('actionDone'));await render(true); } }
  } catch (error) { toast(errorText(error)); }
  finally { if (button.isConnected) button.disabled=false; }
});

document.addEventListener('change',async event=>{
  const input = event.target;
  try {
    if (input.id==='language-select'||input.id==='settings-language') await changeLanguage(input.value);
    else if (input.name==='category_id' && input.closest('#listing-form')) refreshEditorCategory();
    else if (input.hasAttribute('data-pref-category')) {
      const sub = $('[name="pref_subcategory"]',input.closest('.preference-row'));
      sub.innerHTML = `<option value="">${t('all')}</option>`+S.subcategories.filter(item=>item.category_id===Number(input.value)).map(item=>`<option value="${item.id}">${h(item.name)}</option>`).join('');
    }
    else if (input.id==='listing-files') { S.editor.selectedFiles = [...input.files];renderNewPhotos(); }
    else if (input.id==='avatar-file') {
      const file = input.files[0];if (!file) return;
      if (file.size>5*1024*1024 || !['image/jpeg','image/png','image/webp'].includes(file.type)) { toast(t('photoInvalid'));return; }
      const data = new FormData();data.append('file',file);S.user=await api('/users/me/avatar',{method:'POST',body:data});toast(t('updated'));await render(true);
    }
    else if (input.name==='match-listing') { S.tab.matches=input.value;await render(true); }
    else if (input.name==='offered_listing_id') { S.tab[`offer-${route().parts[1]}`]=input.value;await render(true); }
  } catch (error) { toast(errorText(error)); }
});

document.addEventListener('input',event=>{
  if (event.target.closest('#listing-form')) {
    if (event.target.name==='title') $('#editor-summary-title').textContent=event.target.value||t('yourItem');
    if (event.target.name==='estimated_value') $('#editor-summary-value').textContent=money(event.target.value);
  }
});

document.addEventListener('submit',async event=>{
  const form = event.target;
  if (!['home-search','catalog-filters','auth-form','profile-form','listing-form','offer-form','category-form'].includes(form.id)) return;
  event.preventDefault();
  const button = $('button[type="submit"],button:not([type])',form);
  if (button) button.disabled=true;
  const errorElement = $('.form-error',form);
  if (errorElement) errorElement.textContent='';
  try {
    const data = new FormData(form);
    if (form.id==='home-search') { S.filter.all = {search:String(data.get('search')).trim()};S.page=0;go('catalog'); }
    else if (form.id==='catalog-filters') {
      const values=Object.fromEntries(data);
      for (const [min,max] of [['min_value','max_value'],['min_year','max_year'],['min_mileage','max_mileage'],['min_area','max_area']]) if (values[min]&&values[max]&&Number(values[min])>Number(values[max])) { const error=new Error('Range');error.status=422;throw error; }
      S.filter[route().parts[1]||'all']=values;S.page=0;await render(true);
    }
    else if (form.id==='auth-form') {
      const username=String(data.get('username')).trim(),password=data.get('password');
      if (form.dataset.register==='true') await api('/auth/register',{method:'POST',json:{username,email:String(data.get('email')).trim(),password}});
      const response=await api('/auth/login',{method:'POST',body:new URLSearchParams({username,password})});token=response.access_token;sessionStorage.setItem('tradeloop-token',token);
      S.user=await api('/auth/me');await refreshCategories();
      const favorites=await api('/favorites?limit=100').catch(()=>[]);S.saved=new Set(favorites.map(record=>String(record.listing.id)));
      await updateUnread();toast(t('signedIn'));const next=S.next||'dashboard';S.next='dashboard';go(next);
    }
    else if (form.id==='profile-form') { S.user=await api('/users/me',{method:'PATCH',json:{username:String(data.get('username')).trim(),email:String(data.get('email')).trim()}});toast(t('updated'));await render(true); }
    else if (form.id==='listing-form') await submitListing(form);
    else if (form.id==='offer-form') { const trade=await api('/trades',{method:'POST',json:{offered_listing_id:Number(data.get('offered_listing_id')),requested_listing_id:Number(form.dataset.target),comment:String(data.get('comment')).trim()||null}});toast(t('offerSent'));go(`trades/${trade.id}`); }
    else if (form.id==='category-form') {
      const type=form.dataset.type==='category'?'categories':'subcategories';
      const id=form.dataset.id;
      const body={name:String(data.get('name')).trim()};
      if (!id) { if (type==='categories') body.slug=data.get('slug');else body.category_id=Number(data.get('category_id')); }
      await api(`/${type}${id?'/'+id:''}`,{method:id?'PATCH':'POST',json:body});$('#category-dialog').close();await refreshCategories();toast(t('updated'));await render(true);
    }
  } catch (error) {
    const message=error.partial?t('partialSave'):form.id==='auth-form'&&error.status===401?t('invalidLogin'):error.message===t('photoInvalid')?error.message:errorText(error);
    if (errorElement && errorElement.isConnected) errorElement.textContent=message;else toast(message);
  } finally { if (button?.isConnected) button.disabled=false; }
});

$('#confirm-dialog').addEventListener('close',()=>{const resolve=confirmationResolve;confirmationResolve=null;if(resolve)resolve($('#confirm-dialog').returnValue==='yes');});
let listingBackRoute = 'catalog';
window.addEventListener('hashchange',event=>{
  if (route().parts[0]==='listing') {
    const previous = new URL(event.oldURL).hash.replace(/^#\/?/, '');
    listingBackRoute = previous || 'catalog';
  }
  S.page=0;render();
});
window.addEventListener('storage',event=>{if(event.key==='tradeloop-lang'&&['en','ru','tg'].includes(event.newValue)){document.documentElement.lang=event.newValue;render(true);}if(event.key==='tradeloop-theme'&&['light','dark'].includes(event.newValue)){document.documentElement.dataset.theme=event.newValue;themeControls();}});

async function initialize() {
  shell();
  if (token) {
    try { S.user=await api('/auth/me');const favorites=await api('/favorites?limit=100');S.saved=new Set(favorites.map(record=>String(record.listing.id))); }
    catch { token='';sessionStorage.removeItem('tradeloop-token');S.user=null; }
  }
  try { await refreshCategories(); } catch { S.categories=[];S.subcategories=[]; }
  await updateUnread();
  await render();
}
initialize();
