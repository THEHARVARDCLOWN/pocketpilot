const icons = {
  home: '<path d="m3 10 9-7 9 7v10H3z"/><path d="M9 20v-7h6v7"/>',
  inbox: '<path d="M4 4h16l2 10v6H2v-6z"/><path d="M2 14h6l2 3h4l2-3h6"/>',
  coach: '<path d="M12 2 14.5 9.5 22 12l-7.5 2.5L12 22l-2.5-7.5L2 12l7.5-2.5z"/>',
  history: '<path d="M3 12a9 9 0 1 0 2-5M3 3v6h6"/><path d="M12 7v5l4 2"/>',
  recap: '<path d="M3 20h18M6 16V9m6 7V4m6 12v-5"/>',
  settings: '<path d="m10 3 4 0 1 3 3 1 3 3-2 3 1 3-3 3-3-1-3 3-3-2-3 0-2-4 2-3-1-3 3-3 3 1z"/><circle cx="12" cy="12" r="3"/>',
  plus: '<path d="M12 4v16M4 12h16"/>',
  wallet: '<rect x="3" y="5" width="18" height="15" rx="3"/><path d="M3 9h18m-5 4h5"/>',
  target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
  food: '<path d="M5 3v6c0 3 5 3 5 0V3M7.5 3v18M18 3c-4 4-4 9 0 10v8m0-18v10"/>',
  transport: '<path d="M5 8 7 4h10l2 4 2 3v7H3v-7zM3 11h18M6 18v3m12-3v3M7 15h2m6 0h2"/>',
  shopping: '<path d="M4 8h16l1 13H3zM8 9V6a4 4 0 0 1 8 0v3"/>',
  other: '<circle cx="5" cy="12" r="1.5"/><circle cx="12" cy="12" r="1.5"/><circle cx="19" cy="12" r="1.5"/>',
  chevron: '<path d="m7 10 5 5 5-5"/>',
  arrow: '<path d="M4 12h15m-6-6 6 6-6 6"/>',
  calendar: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 3v4m10-4v4M3 10h18"/>',
  palette: '<path d="M12 3a9 9 0 1 0 0 18h2c2 0 3-3 1-4-1-1 0-3 2-3h2c4-6-1-11-7-11z"/><circle cx="8" cy="9" r="1"/><circle cx="13" cy="7" r="1"/>',
  spark: '<path d="m12 2 2 7 7 3-7 2-2 8-3-8-7-2 7-3z"/>',
  check: '<path d="m4 12 5 5L20 6"/>',
  phone: '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M10 18h4"/>',
  close: '<path d="m6 6 12 12M18 6 6 18"/>'
};
const standardIcon = (name, size = 20) => `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${icons[name] || icons.other}</svg>`;
const regionalIcons = new Set(['home','inbox','coach','recap','history','settings','food','transport','shopping','other']);
const icon = (name, size = 20) => {
  const theme = themes[document.documentElement.dataset.theme];
  return theme?.icons && regionalIcons.has(name)
    ? `<span class="glyph-icon" aria-hidden="true" style="width:${size}px;height:${size}px;--glyph:url('assets/${theme.icons}/ui/icon-${name}.svg')"></span>`
    : standardIcon(name,size);
};
const categories = [
  {id:'food', name:'Food', icon:'food', gesture:'← Left'},
  {id:'shopping', name:'Shopping', icon:'shopping', gesture:'→ Right'},
  {id:'transport', name:'Transport', icon:'transport', gesture:'↑ Up'},
  {id:'other', name:'Other', icon:'other', gesture:'Tap'}
];
// Each region is data: colours live in regional.css, artwork in assets/<id>/.
const themes = {
  tamil: {name:'Tamil Nadu', art:'Gopuram & kolam', description:'Temple silk, terracotta and turmeric', look:'folk', icons:'tamil', lang:'ta', bar:'#571822', swatches:['#571822','#b5472a','#f0b632'],
    titles:{home:'வீடு', inbox:'செலவுகள்', coach:'ஆலோசனை', recap:'மாதக் கணக்கு', history:'பதிவுகள்', settings:'அமைப்புகள்'},
    words:{weekly:'வாரச் செலவு', spending:'செலவு', categories:'வகைகள்', amount:'தொகை', date:'தேதி', target:'இலக்கு', saved:'சேமிப்பு'},
    days:['தி','செ','பு','வி','வெ','ச','ஞா'], stickers:{mark:'kolam-mark', cover:'gopuram', host:'bommai', goal:'undiyal', ledger:'olai', postbox:'postbox'}},
  kerala: {name:'Kerala', art:'Kasavu & pookalam', description:'Backwaters, brass and floral borders', icons:'kerala', lang:'ml', bar:'#52281a', swatches:['#74351e','#2f6b57','#e0b75f'],
    titles:{home:'വീട്', inbox:'ചെലവുകൾ', coach:'ഉപദേശം', recap:'മാസക്കണക്ക്', history:'രേഖകൾ', settings:'ക്രമീകരണങ്ങൾ'},
    words:{weekly:'ആഴ്ചയിലെ ചെലവ്', spending:'ചെലവ്', categories:'വിഭാഗങ്ങൾ', amount:'തുക', date:'തീയതി', target:'ലക്ഷ്യം', saved:'സമ്പാദ്യം'},
    days:['തി','ചൊ','ബു','വ്യാ','വെ','ശ','ഞാ']},
  rajasthan: {name:'Rajasthan', art:'Hawa Mahal & bandhani', description:'Jaipur pink, cobalt and marigold', look:'folk', icons:'tamil', lang:'hi', bar:'#1c3873', swatches:['#1c3873','#b52a5e','#f7b733'],
    titles:{home:'घर', inbox:'खर्चे', coach:'सलाह', recap:'महीने का हिसाब', history:'बही खाता', settings:'सेटिंग्स'},
    words:{weekly:'साप्ताहिक खर्च', spending:'खर्च', categories:'श्रेणियाँ', amount:'राशि', date:'तारीख', target:'लक्ष्य', saved:'बचत'},
    days:['सो','मं','बु','गु','शु','श','र'], stickers:{mark:'motif-mark', cover:'landmark', host:'host', goal:'pot', ledger:'ledger', postbox:'postbox'}},
  punjab: {name:'Punjab', art:'Dhol & phulkari', description:'Mustard fields, green and magenta', look:'folk', icons:'tamil', lang:'pa', bar:'#1d4a33', swatches:['#1d4a33','#c22a62','#f5c02f'],
    titles:{home:'ਘਰ', inbox:'ਖ਼ਰਚੇ', coach:'ਸਲਾਹ', recap:'ਮਹੀਨੇ ਦਾ ਹਿਸਾਬ', history:'ਰਿਕਾਰਡ', settings:'ਸੈਟਿੰਗਾਂ'},
    words:{weekly:'ਹਫ਼ਤੇ ਦਾ ਖ਼ਰਚ', spending:'ਖ਼ਰਚ', categories:'ਸ਼੍ਰੇਣੀਆਂ', amount:'ਰਕਮ', date:'ਤਾਰੀਖ਼', target:'ਟੀਚਾ', saved:'ਬੱਚਤ'},
    days:['ਸੋ','ਮੰ','ਬੁੱ','ਵੀ','ਸ਼ੁੱ','ਸ਼','ਐ'], stickers:{mark:'motif-mark', cover:'landmark', host:'host', goal:'pot', ledger:'ledger', postbox:'postbox'}},
  bengal: {name:'West Bengal', art:'Howrah & alpona', description:'White and red, with river teal', look:'folk', icons:'tamil', lang:'bn', bar:'#12464f', swatches:['#12464f','#b8262a','#f3bf3f'],
    titles:{home:'বাড়ি', inbox:'খরচ', coach:'পরামর্শ', recap:'মাসের হিসাব', history:'লেনদেন', settings:'সেটিংস'},
    words:{weekly:'সাপ্তাহিক খরচ', spending:'খরচ', categories:'বিভাগ', amount:'পরিমাণ', date:'তারিখ', target:'লক্ষ্য', saved:'সঞ্চয়'},
    days:['সো','ম','বু','বৃ','শু','শ','র'], stickers:{mark:'motif-mark', cover:'landmark', host:'host', goal:'pot', ledger:'ledger', postbox:'postbox'}},
  maharashtra: {name:'Maharashtra', art:'Warli & Paithani', description:'Paithani purple, red earth and gold', look:'folk', icons:'tamil', lang:'mr', bar:'#40204f', swatches:['#40204f','#a5432a','#f3bf3f'],
    titles:{home:'घर', inbox:'खर्च', coach:'सल्ला', recap:'महिन्याचा हिशोब', history:'नोंदी', settings:'सेटिंग्ज'},
    words:{weekly:'आठवड्याचा खर्च', spending:'खर्च', categories:'प्रकार', amount:'रक्कम', date:'तारीख', target:'लक्ष्य', saved:'बचत'},
    days:['सो','मं','बु','गु','शु','श','र'], stickers:{mark:'motif-mark', cover:'landmark', host:'host', goal:'pot', ledger:'ledger', postbox:'postbox'}},
  neutral: {name:'Neutral', art:'Minimal', description:'Quiet, unadorned surfaces', bar:'#22384f', swatches:['#22384f','#2c5d8f','#dfe8f1']}
};
const sticker = (theme, role) => `assets/${theme}/stickers/${themes[theme].stickers[role]}.svg`;
const key = 'pocketpilot-demo-v1';
const escapeText = value => String(value ?? '').replace(/[&<>"']/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));
const moneyFormat = new Intl.NumberFormat('en-IN', {maximumFractionDigits:2});
const money = paise => '₹' + moneyFormat.format(paise / 100);
const maxRupees = 10000000; // The most any amount field accepts.
const minDate = '2000-01-01'; // The earliest date a form accepts, which catches years typed with two digits.
const amountToPaise = value => Math.round(Number(value) * 100);
const today = () => new Date().toLocaleDateString('en-CA');
const dateKey = date => [String(date.getFullYear()).padStart(4,'0'), String(date.getMonth()+1).padStart(2,'0'), String(date.getDate()).padStart(2,'0')].join('-');
const uid = () => globalThis.crypto?.randomUUID?.() || Date.now().toString(36) + Math.random().toString(36).slice(2);
const dayFormat = new Intl.DateTimeFormat('en-IN', {day:'numeric', month:'short'});
const dateLabel = value => dayFormat.format(new Date(value + 'T12:00:00'));
function weekInfo() {
  const start = new Date();
  start.setHours(12,0,0,0);
  start.setDate(start.getDate() - (start.getDay()+6)%7);
  const days = Array.from({length:7}, (_,index) => {
    const day = new Date(start); day.setDate(start.getDate()+index); return dateKey(day);
  });
  return {days, start:days[0], end:days[6], remaining:Math.max(1, 7 - (new Date().getDay()+6)%7)};
}
function seed() {
  const day = dateKey(new Date());
  return {
    profile:{name:'Aarav', aim:'New headphones', target:150000, saved:64000, income:250000, reserve:50000},
    theme:'tamil', setup:false, demo:true,
    expenses:[
      {id:'e1', merchant:'Campus Canteen', amount:8500, category:'food', date:day},
      {id:'e2', merchant:'Chai & Snacks', amount:12000, category:'food', date:day},
      {id:'e3', merchant:'Metro Pass', amount:18000, category:'transport', date:day},
      {id:'e4', merchant:'Book Corner', amount:9000, category:'shopping', date:day},
      {id:'e5', merchant:'Cafe Junction', amount:20000, category:'food', date:day}
    ], pending:[]
  };
}
// Repairs saved data that is damaged or from another version, so one bad value cannot stop the app from opening.
function cleanState(saved) {
  const start = seed(), profile = {...start.profile, ...saved.profile};
  for (const field of ['name','aim']) if (typeof profile[field] !== 'string' || !profile[field].trim()) profile[field] = field === 'name' ? 'Student' : 'My goal';
  for (const field of ['target','saved','income','reserve']) if (!Number.isSafeInteger(profile[field]) || profile[field] < 0) profile[field] = 0;
  const isDate = value => typeof value === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(value) && dateKey(new Date(value + 'T12:00:00')) === value;
  const entries = list => list.filter(item => item && Number.isSafeInteger(item.amount) && item.amount > 0 && isDate(item.date))
    .map(item => ({...item, id:String(item.id || uid()), merchant:String(item.merchant || 'Unknown merchant')}));
  return {...saved, profile, theme:Object.hasOwn(themes,saved.theme) ? saved.theme : start.theme,
    expenses:entries(saved.expenses).map(item => ({...item, category:category(item.category).id})), pending:entries(saved.pending)};
}
function readState() {
  let raw = null, clean = null, complete = false;
  try {
    raw = localStorage.getItem(key);
    const saved = JSON.parse(raw);
    if (saved?.profile && Array.isArray(saved.expenses) && Array.isArray(saved.pending)) {
      clean = cleanState(saved);
      complete = clean.expenses.length + clean.pending.length === saved.expenses.length + saved.pending.length;
    }
  } catch { /* Fall through to the sample data. */ }
  // Keep a copy of the original when any of it could not be read.
  try { if (raw && !complete) localStorage.setItem(key + '-damaged', raw); } catch { /* Storage is full or unavailable. */ }
  return clean || seed();
}
let state = readState();
function addDemoMonthHistory() {
  if (!state.demo || state.demoMonthHistory) return;
  const currentMonth = dateKey(new Date()).slice(0,7);
  const weekStart = weekInfo().start;
  const samples = [
    ['Metro Pass',12000,'transport'], ['Campus Canteen',9500,'food'],
    ['Book Corner',24000,'shopping'], ['Chai & Snacks',6500,'food'],
    ['Cafe Junction',14500,'food'], ['Metro Pass',18000,'transport'],
    ['Stationery Shop',11000,'shopping']
  ];
  samples.forEach(([merchant,amount,category],index) => {
    const date = new Date();
    date.setDate(date.getDate() - (index*2+2));
    const day = dateKey(date);
    if (day.startsWith(currentMonth) && day < weekStart) {
      state.expenses.push({id:'demo-month-'+index,merchant,amount,category,date:day});
    }
  });
  state.demoMonthHistory = true;
}
addDemoMonthHistory();
let view = state.setup ? 'home' : 'welcome';
let welcomeStep = 0;
// Setup starts empty for a new budget. Sample figures are never offered as the user's own.
const newDraft = () => state.demo ? {name:'', aim:'', target:null, saved:0, income:null, reserve:null, theme:state.theme} : {...state.profile, theme:state.theme};
let draft = newDraft();
let lastAction = null;
let filter = 'all';
let search = '';
let scenario = '';
let scenarioDraft; // What is typed in the purchase field, kept when the page is redrawn. Unset until something is typed.
let recapMonth = dateKey(new Date()).slice(0,7);
let apiKey = '';
const aiProviders = {
  groq: {name:'Groq', model:'openai/gpt-oss-20b', note:'Groq has a free plan with daily limits. Accounts are for people aged 18 or over, so ask a parent or guardian if you are younger.'},
  openai: {name:'OpenAI', model:'gpt-4.1-mini', note:'OpenAI bills API usage to your account.'}
};
let aiProvider = 'groq';
let apiModel = aiProviders[aiProvider].model;
// AI text is kept with the figures it describes, and only shown while they are unchanged: {figures, loading, text or result, error}.
const recaps = new Map(); // By month.
let coaching = null;
let swipeBusy = false;
let toastTimer;
let saveFailed = false;
let announcements = [], announceTimer;
const app = document.getElementById('app');
const dialog = document.getElementById('dialog');
function persist() {
  try { localStorage.setItem(key, JSON.stringify(state)); saveFailed = false; } catch { saveFailed = true; toast(''); }
}
// Screen readers hear messages from one hidden place that is never redrawn. Messages close together are read as one,
// and only the newest of each kind is kept. An open dialog silences the page, so they wait for it to close.
// A message that waits can go out of date, so `stillTrue` is checked just before it is read.
function announce(message, kind = '', stillTrue = () => true) {
  announcements = announcements.filter(item => item.message !== message && (!kind || item.kind !== kind));
  announcements.push({message, kind, stillTrue});
  speakSoon();
}
function speakSoon() {
  clearTimeout(announceTimer);
  announceTimer = setTimeout(() => {
    const element = document.getElementById('announcer');
    if (!element || dialog.open) return;
    const text = announcements.filter(item => item.stillTrue()).map(item => item.message).join(' ');
    announcements = [];
    if (!text) return;
    // An empty moment first, so the same message twice is read twice.
    element.textContent = '';
    setTimeout(() => { element.textContent = text; }, 50);
  }, 500);
}
function toast(message, undo = false) {
  // Never report success over a failed save.
  if (saveFailed) message = 'Changes could not be saved on this device. They will be lost when you close the app.';
  const element = document.getElementById('toast');
  element.innerHTML = `${escapeText(message)}${undo ? '<button data-action="undo">Undo</button>' : ''}`;
  element.classList.add('visible');
  announce(message + (undo ? ' Undo is available.' : ''), saveFailed ? 'not saved' : '');
  hideToastLater(undo ? 10000 : 6500);
}
// The message waits while it is being pointed at or has keyboard focus, so Undo is not missed.
function hideToastLater(delay) {
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => {
    const element = document.getElementById('toast');
    if (element.matches?.(':hover,:focus-within')) hideToastLater(2000); else element.classList.remove('visible');
  }, delay);
}
function weekExpenses() {
  const week = weekInfo();
  return state.expenses.filter(item => item.date >= week.start && item.date <= week.end);
}
function newestExpenses() {
  return [...state.expenses].reverse().sort((first,second) => second.date.localeCompare(first.date));
}
function totals() {
  const spent = weekExpenses().reduce((sum,item) => sum + item.amount,0);
  return {spent, available:state.profile.income - state.profile.reserve - spent};
}
function category(id) { return categories.find(item => item.id === id) || categories[3]; }
function suggest(merchant) {
  const previous = state.expenses.find(item => item.merchant.toLowerCase() === merchant.toLowerCase());
  if (previous) return previous.category;
  if (/cafe|café|canteen|food|chai|snack|lunch|restaurant|tea|coffee/i.test(merchant)) return 'food';
  if (/metro|bus|train|auto|ride|fuel|transport/i.test(merchant)) return 'transport';
  if (/book|shop|store|clothes|mall/i.test(merchant)) return 'shopping';
  return 'other';
}
function rosette(kind = 'tamil', className = '') {
  if (kind === 'neutral') return '';
  const petals = Array.from({length:12}, (_,index) => {
    const rotation = index * 30;
    return kind === 'tamil'
      ? `<g transform="rotate(${rotation} 120 120)"><path d="M120 120 99 96 99 66 120 43 141 66 141 96 120 120Z"/><path d="M120 104 108 88 108 70 120 56 132 70 132 88 120 104Z"/></g>`
      : `<g transform="rotate(${rotation} 120 120)"><path d="M120 118 C89 100 90 62 120 34 C150 62 151 100 120 118Z"/><path d="M120 106 Q109 78 120 49 Q132 78 120 106 M120 83 l-12 -12 M120 91 l14 -15"/></g>`;
  }).join('');
  const dots = Array.from({length:36}, (_,index) => {
    const angle = index * Math.PI/18;
    return `<circle cx="${120+104*Math.cos(angle)}" cy="${120+104*Math.sin(angle)}" r="1.6"/>`;
  }).join('');
  return `<svg class="rosette ${className}" viewBox="0 0 240 240" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="120" cy="120" r="112"/><circle cx="120" cy="120" r="96"/>${dots}${petals}<circle cx="120" cy="120" r="13"/><circle cx="120" cy="120" r="6"/></svg>`;
}
function brand() {
  const theme = document.documentElement.dataset.theme;
  const mark = themes[theme]?.stickers ? `<img src="${sticker(theme,'mark')}" alt="">` : theme === 'kerala' ? '<img src="assets/kerala/art/pookalam.svg" alt="">' : rosette('tamil');
  return `<div class="brand"><span class="brand-mark">${mark}</span><span>PocketPilot<small>Student budget studio</small></span></div>`;
}
function themeChoices(selected, action) {
  const cover = id => themes[id].stickers ? `<img src="${sticker(id,'cover')}" alt="">` : id === 'kerala' ? '<img src="assets/kerala/art/pookalam.svg" alt="">' : '<span class="neutral-art"></span>';
  return `<div class="theme-choices" role="group" aria-label="Visual theme">${Object.entries(themes).map(([id,theme]) => `<button type="button" class="theme-choice ${selected === id ? 'selected' : ''}" data-action="${action}" data-id="${id}" aria-pressed="${selected === id}">
    <span class="theme-art ${id}" style="--tile:${theme.bar}">${cover(id)}<span class="theme-check">${standardIcon('check',14)}</span></span>
    <span class="theme-name">${theme.name}</span><small>${theme.art}</small><span class="swatches" aria-hidden="true">${theme.swatches.map(color => `<i style="background:${color}"></i>`).join('')}</span></button>`).join('')}</div>`;
}
function welcomeArt() {
  if (draft.theme === 'kerala') return '<img class="heritage-collage editorial-hero" src="assets/kerala/art/heritage-collage.svg" alt="">';
  return themes[draft.theme].stickers
    ? `<img class="heritage-collage editorial-hero" src="assets/${draft.theme}/town/welcome.svg" alt="">` : rosette('tamil');
}
function balanceArt(theme) {
  if (theme === 'kerala') return '<img class="everyday-pattern editorial-dashboard" src="assets/kerala/art/dashboard-collage.svg?v=3" alt="">';
  return themes[theme].stickers
    ? `<img class="everyday-pattern editorial-dashboard" src="assets/${theme}/town/balance.svg" alt="">` : rosette(theme);
}
// Savings jars. `shape` lists [y, half width] down a 200 x 220 drawing; coins are packed to fit it.
const jarInk = '#3b1d17';
const jars = {
  tamil: {name:'Brass kudam', glass:'#fdeed0', metal:'#e0a02c', shape:[[46,32],[58,27],[70,33],[92,62],[125,79],[160,72],[188,50],[206,30]], rim:[[34,14,43],[50,8,32]],
    back:'', decor:jar => jar.band(80,15,'#8f2436') + jar.dots(80,9,4.6,'#fff6e0') + jar.dots(80,9,1.8,'#f0b632') + jar.kolam(140,'#8f2436')},
  kerala: {name:'Bharani jar', glass:'#fbf0d8', metal:'#74351e', shape:[[46,40],[58,45],[78,64],[115,71],[165,67],[194,55],[207,48]], rim:[[34,15,47]],
    back:'', decor:jar => jar.band(66,24,'#74351e') + jar.band(86,8,'#e0b75f') + jar.band(190,20,'#74351e') + jar.band(173,5,'#e0b75f') + jar.dots(66,7,3.4,'#e0b75f')},
  rajasthan: {name:'Blue pottery vase', glass:'#eaf3fb', metal:'#1c3873', shape:[[42,25],[56,19],[70,21],[90,46],[125,76],[160,76],[190,54],[206,36]], rim:[[31,13,34]],
    back:'', decor:jar => jar.band(94,19,'#2456a6') + jar.flowers(94,5,'#ffffff','#f7b733') + jar.band(190,17,'#2456a6') + jar.dots(190,7,3,'#ffffff') + jar.dots(168,13,2.6,'#b52a5e')},
  punjab: {name:'Chaati and churner', glass:'#fdf0c9', metal:'#c4622f', shape:[[52,55],[64,51],[84,67],[120,81],[155,76],[188,52],[206,36]], rim:[[40,15,61]],
    back:'<path d="M126 2 104 96" stroke="#3b1d17" stroke-width="11"/><path d="M126 2 104 96" stroke="#b97a3d" stroke-width="6"/><path d="m113 24 17 5m-18 2 17 5" stroke="#c22a62" stroke-width="4"/>',
    decor:jar => jar.band(82,19,'#c22a62') + jar.diamonds(82,8,8.4,'#f5c02f') + jar.diamonds(82,8,3.6,'#1d6b45') + jar.band(188,13,'#1d6b45') + jar.diamonds(188,6,5,'#f5c02f')},
  bengal: {name:'Lakshmi coin pot', glass:'#fff8ea', metal:'#b8262a', shape:[[44,15],[52,34],[68,56],[95,72],[128,77],[165,70],[192,56],[207,50]], rim:[[20,12,7],[31,13,18]],
    back:'', decor:jar => jar.band(63,8,'#b8262a') + '<rect x="78" y="70" width="44" height="8" rx="4" fill="#3b1d17"/>' + jar.petals(100,9,'#b8262a') + jar.band(190,17,'#b8262a') + jar.flowers(190,6,'#ffffff','#f3bf3f')},
  maharashtra: {name:'Copper kalash', glass:'#fdeadb', metal:'#bf6331', shape:[[50,39],[62,31],[76,37],[98,64],[128,76],[160,67],[185,43],[197,29],[207,37]], rim:[[38,14,48]],
    back:'<g fill="#4f8a3f" stroke="#3b1d17" stroke-width="3"><path d="M62 44Q36 34 34 8 58 14 74 42Z"/><path d="M138 44Q164 34 166 8 142 14 126 42Z"/><path d="M82 42Q72 22 84 2 100 20 100 42Z"/><path d="M118 42Q128 22 116 2 100 20 100 42Z"/></g>',
    decor:jar => jar.band(94,25,'#8f3520') + jar.dancers(94,5,'#fff3e2') + jar.band(76,5,'#f3bf3f') + jar.band(190,9,'#40204f')},
  neutral: {name:'Glass jar', glass:'#eef4f9', metal:'#7b93aa', plain:true, shape:[[48,49],[60,50],[72,61],[88,65],[188,65],[201,60],[207,51]], rim:[[30,20,53]], back:'', decor:() => '<path d="M50 40H150" stroke="#ffffff" stroke-width="2.5" opacity=".7"/>'}
};
// Half width of a jar at height y. Smooth between points, so the outline and the coins always agree.
function jarSlopes(shape) {
  return shape.map((point,i) => { const a = shape[Math.max(0,i-1)], b = shape[Math.min(shape.length-1,i+1)]; return (b[1]-a[1]) / (b[0]-a[0]); });
}
function jarWidth(shape, y) {
  const slopes = jarSlopes(shape), i = Math.max(0, Math.min(shape.length-2, shape.findIndex(point => point[0] >= y) - 1));
  const [y0,x0] = shape[i], [y1,x1] = shape[i+1], h = y1-y0, t = Math.max(0,Math.min(1,(y-y0)/h));
  return (2*t**3-3*t**2+1)*x0 + (t**3-2*t**2+t)*h*slopes[i] + (3*t**2-2*t**3)*x1 + (t**3-t**2)*h*slopes[i+1];
}
function jarOutline(shape) {
  const slopes = jarSlopes(shape), n = value => value.toFixed(1), last = shape.length-1;
  let right = '', left = '';
  for (let i = 0; i < last; i++) {
    const [y0,x0] = shape[i], [y1,x1] = shape[i+1], h = (y1-y0)/3, a = x0+slopes[i]*h, b = x1-slopes[i+1]*h;
    right += `C${n(100+a)} ${n(y0+h)} ${n(100+b)} ${n(y1-h)} ${n(100+x1)} ${y1}`;
    left = `C${n(100-b)} ${n(y1-h)} ${n(100-a)} ${n(y0+h)} ${n(100-x0)} ${y0}` + left;
  }
  return `M${100-shape[0][1]} ${shape[0][0]}H${100+shape[0][1]}${right}H${100-shape[last][1]}${left}Z`;
}
// Coins: face, rim, edge and engraving colours, a mark and a size. `core` is the centre of a two-metal coin.
const coinKinds = [
  {id:'five', light:'#fff0a8', face:'#f2b92f', dark:'#c07d14', edge:'#8a5410', mark:'5', size:11.6},
  {id:'ten', light:'#ffe79a', face:'#e5a72a', dark:'#b06f12', edge:'#80500f', mark:'10', size:12.8, core:['#ffffff','#cfd6dc','#8d99a4']},
  {id:'one', light:'#ffffff', face:'#c9d1d8', dark:'#85919c', edge:'#5d6873', mark:'1', size:10.2},
  {id:'rupee', light:'#fff3b5', face:'#f7c63f', dark:'#c98a18', edge:'#925a10', mark:'₹', size:12.4},
  {id:'paisa', light:'#ffd0a6', face:'#cf7b42', dark:'#93461f', edge:'#6d3115', mark:'', size:10.8},
  {id:'two', light:'#fbfdff', face:'#b9c4cd', dark:'#74818d', edge:'#525d68', mark:'2', size:11.4}
];
function coinDefs() {
  const shade = (id,[light,face,dark]) => `<radialGradient id="${id}" cx=".34" cy=".26" r=".85"><stop offset="0" stop-color="${light}"/><stop offset=".45" stop-color="${face}"/><stop offset="1" stop-color="${dark}"/></radialGradient>`;
  return coinKinds.map(({id,light,face,dark,edge,mark,core}) => {
    const cut = core ? '#5d6873' : edge, engraving = mark
      ? [['#ffffff',.55,.7],[cut,1,0]].map(([colour,opacity,shift]) => `<text y="${4.3+shift}" x="${shift}" text-anchor="middle" font-family="Georgia,'Nirmala UI',serif" font-weight="700" font-size="${mark.length > 1 ? 9.5 : 12.5}" fill="${colour}" opacity="${opacity}">${mark}</text>`).join('')
      : [0,60,120].map(turn => `<ellipse rx="1.9" ry="5.4" transform="rotate(${turn})" fill="none" stroke="${cut}" stroke-width="1.1"/>`).join('');
    return shade(`coin-face-${id}`,[light,face,dark]) + (core ? shade(`coin-core-${id}`,core) : '')
      + `<linearGradient id="coin-edge-${id}"><stop offset="0" stop-color="${edge}"/><stop offset=".3" stop-color="${face}"/><stop offset=".5" stop-color="${dark}"/><stop offset="1" stop-color="${edge}"/></linearGradient>
      <g id="coin-${id}"><circle r="12" fill="url(#coin-face-${id})" stroke="${edge}" stroke-width="1.1"/><circle r="9.4" fill="${core ? `url(#coin-core-${id})` : 'none'}" stroke="${dark}" stroke-width="1"/><path d="M-9.8-3.2A10.300 10.300 0 0 1 3.200-9.800" fill="none" stroke="#ffffff" stroke-width="1.500" stroke-linecap="round" opacity=".85"/>${engraving}</g>`;
  }).join('');
}
function coin([x,y], i) {
  // A fixed shuffle: the pile looks random but never changes between visits.
  const random = salt => { const value = Math.sin((i+1)*12.9898 + salt*78.233) * 43758.5453; return value - Math.floor(value); };
  const {id, size, edge} = coinKinds[[3,0,1,4,3,2,0,5,3,1,0][(i*4 + Math.floor(random(1)*3)) % 11]]; // mostly gold
  const tilt = [1,.86,.7,.94,.56][Math.floor(random(2)*5)], thick = 2 + 3.6*Math.sqrt(1-tilt*tilt), n = value => value.toFixed(1);
  const wall = `M${-size} 0V${n(thick)}A${size} ${n(size*tilt)} 0 0 0 ${size} ${n(thick)}V0Z`;
  return `<g transform="translate(${n(x+random(3)*3-1.5)} ${n(y-thick/2)}) rotate(${n(random(4)*44-22)})">
    <ellipse cx="1" cy="${n(thick+1.6)}" rx="${n(size+.8)}" ry="${n(size*tilt+.8)}" fill="#4a2508" opacity=".28"/>
    <path d="${wall}" fill="url(#coin-edge-${id})" stroke="${edge}" stroke-width="1"/>
    <use href="#coin-${id}" transform="scale(${n(size/12*100)/100} ${(size/12*tilt).toFixed(3)}) rotate(${n(random(5)*50-25)})"/></g>`;
}
// Coin places from the bottom up. Each row starts in the middle, so the pile heaps like real coins.
function jarCoins(shape) {
  const places = [], top = shape[0][0] + 26;
  for (let y = 196, row = 0; y > top; y -= 11, row++) {
    const room = jarWidth(shape,y) - 11, line = [];
    for (let x = row % 2 ? 9.5 : 0; x <= room; x += 19) line.push(x, ...(x ? [-x] : []));
    line.forEach((x,i) => places.push([100+x, y + (i*7+row*5)%4 - 1.5]));
  }
  return places;
}
function jarPainter(shape) {
  // Bands bow downwards slightly, as they would around a round pot.
  const along = (y,count,draw) => Array.from({length:count},(_,i) => { const t = (i+.5)/count*2-1; return draw(100+t*jarWidth(shape,y), y+7*(1-t*t)); }).join('');
  const n = value => value.toFixed(1);
  return {
    band:(y,height,colour) => { const w = jarWidth(shape,y)+8; return `<path d="M${n(100-w)} ${y}Q100 ${y+14} ${n(100+w)} ${y}" fill="none" stroke="${colour}" stroke-width="${height}"/>`; },
    dots:(y,count,size,colour) => along(y,count,(x,py) => `<circle cx="${n(x)}" cy="${n(py)}" r="${size}" fill="${colour}"/>`),
    diamonds:(y,count,size,colour) => along(y,count,(x,py) => `<path d="M${n(x)} ${n(py-size)}l${size*.8} ${size}-${size*.8} ${size}-${size*.8}-${size}Z" fill="${colour}"/>`),
    flowers:(y,count,petal,centre) => along(y,count,(x,py) => [0,72,144,216,288].map(turn => `<circle cx="${n(x+4*Math.sin(turn*Math.PI/180))}" cy="${n(py-4*Math.cos(turn*Math.PI/180))}" r="2.9" fill="${petal}"/>`).join('') + `<circle cx="${n(x)}" cy="${n(py)}" r="2.1" fill="${centre}"/>`),
    petals:(y,count,colour) => along(y,count,(x,py) => `<path d="M${n(x)} ${n(py+8)}q-7-8 0-16 7 8 0 16Z" fill="${colour}"/>`),
    dancers:(y,count,colour) => along(y,count,(x,py) => `<g transform="translate(${n(x)} ${n(py)})" fill="${colour}" stroke="${colour}" stroke-width="1.6" stroke-linecap="round"><circle cy="-8" r="2.4"/><path d="M-4.5-5h9L0 1-4.500 6.500h9L0 1Z" stroke="none"/><path d="m-4-5-4 5m12-5 4 5M-2 6l-2 4m6-4 2 4" fill="none"/></g>`),
    kolam:(y,colour) => `<g transform="translate(100 ${y})" fill="none" stroke="#fff9ea" stroke-width="7" stroke-linejoin="round"><path id="jar-kolam" d="M0-24C14-24 14-10 0 0-14-10-14-24 0-24ZM0 24C-14 24-14 10 0 0 14 10 14 24 0 24ZM-24 0C-24-14-10-14 0 0-10 14-24 14-24 0ZM24 0C24 14 10 14 0 0 10-14 24-14 24 0Z"/><use href="#jar-kolam" stroke="${colour}" stroke-width="3"/></g>`
  };
}
const goalPercent = () => { const {saved,target} = state.profile; return saved >= target ? 100 : Math.max(0,Math.floor(saved / Math.max(1,target) * 100)); };
function savingsJar(theme, percent) {
  const {name, glass, metal, plain, shape, rim, back, decor} = jars[theme], outline = jarOutline(shape), places = jarCoins(shape);
  const count = percent >= 100 ? places.length : state.profile.saved > 0 ? Math.max(1,Math.min(places.length-1,Math.round(places.length*percent/100))) : 0;
  const ink = plain ? '#22384f' : jarInk, mouth = shape[0][0]-14;
  const step = Math.min(60, 1700/Math.max(1,count));
  const coins = places.slice(0,count).map((place,i) => `<g class="coin" style="--drop:${(mouth-place[1]).toFixed(0)}px;--at:${Math.round(i*step)}ms">${coin(place,i)}</g>`).join('');
  const lip = rim.map(([y,height,half]) => `<rect x="${100-half}" y="${y}" width="${half*2}" height="${height}" rx="${Math.min(7,height/2)}"/>`).join('');
  const shine = [.3,.75].map(part => { const y = shape[0][0] + (207-shape[0][0])*part; return [100-jarWidth(shape,y)+13, y]; });
  return `<svg class="savings-jar" viewBox="0 0 200 220" role="img" aria-label="${name}, ${percent}% full">
    <defs><clipPath id="jar-inside"><path d="${outline}"/></clipPath>${coinDefs()}</defs>
    ${plain ? '' : `<g fill="none" stroke="#fffdf6" stroke-width="11" stroke-linejoin="round"><path d="${outline}"/>${lip}</g>`}
    <g fill="none" stroke-linecap="round" stroke-linejoin="round">${back}</g>
    <path d="${outline}" fill="${glass}"/>
    <g clip-path="url(#jar-inside)"><g class="jar-coins">${coins}</g>${decor(jarPainter(shape))}</g>
    <path d="M${shine[0].map(v => v.toFixed(1)).join(' ')}Q${(shine[1][0]-7).toFixed(1)} ${((shine[0][1]+shine[1][1])/2).toFixed(1)} ${shine[1].map(v => v.toFixed(1)).join(' ')}" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity=".6"/>
    <path d="${outline}" fill="none" stroke="${ink}" stroke-width="3.500" stroke-linejoin="round"/>
    <g fill="${metal}" stroke="${ink}" stroke-width="3.500">${lip}</g>
    ${percent >= 100 ? '<g class="jar-sparkles" fill="#f7c53b" stroke="#9c5f12" stroke-width="1.500"><path d="m24 58 4 10 10 4-10 4-4 10-4-10-10-4 10-4Z"/><path d="m176 40 5 12 12 5-12 5-5 12-5-12-12-5 12-5Z"/><path d="m182 168 3 8 8 3-8 3-3 8-3-8-8-3 8-3Z"/></g>' : ''}
  </svg>`;
}
// The jar fills once each time the app opens, or is brought back to the front.
const jarTime = 2500;
let jarStart = null; // null: not filled yet since opening; otherwise when filling began
const jarStage = () => jarStart === null ? 'jar-waiting' : Date.now() - jarStart < jarTime ? 'jar-filling' : '';
const jarSkip = () => jarStart === null ? 0 : jarStart - Date.now();
function bindJar() {
  const panel = document.querySelector?.('.goal-panel.jar-waiting');
  if (!panel) return;
  const start = () => {
    if (jarStart !== null || !panel.isConnected) return;
    jarStart = Date.now();
    panel.classList.replace('jar-waiting','jar-filling');
  };
  if (typeof IntersectionObserver === 'undefined' || matchMedia('(prefers-reduced-motion: reduce)').matches) { start(); return; }
  // Wait until the jar is on screen, so the filling is not missed on small phones.
  const watch = new IntersectionObserver(entries => {
    if (entries.some(entry => entry.isIntersecting)) { watch.disconnect(); start(); }
  }, {threshold:.6});
  watch.observe(panel.querySelector('.savings-jar'));
}
function reportArt(name, className = 'report-art') {
  if (state.theme === 'kerala' && name === 'empty-ledger') return `<img class="${className}" src="assets/kerala/art/empty-ledger.svg" alt="" aria-hidden="true">`;
  return themes[state.theme].stickers ? `<img class="${className}" src="${sticker(state.theme,'ledger')}" alt="" aria-hidden="true">` : '';
}
function coachMark(size) {
  return themes[state.theme].stickers
    ? `<img class="coach-doll" src="${sticker(state.theme,'host')}" alt="" aria-hidden="true">`
    : `<span class="coach-icon">${icon('spark',size)}</span>`;
}
function pageHeading(scene, title, description, actions = '') {
  const {titles, lang, look} = themes[state.theme];
  const art = look === 'folk' ? `assets/${state.theme}/town/scene-${scene}.svg` : `assets/${state.theme}/scenes/scene-${scene}.svg?v=3`;
  return `<section class="page-heading page-${scene} ${titles ? 'scene-heading' : ''}">
    ${titles ? `<img class="scene-art" src="${art}" alt="" aria-hidden="true">` : ''}
    <div class="scene-copy"><div class="scene-text">${titles ? `<span class="${look === 'folk' ? 'region-caption' : 'kerala-caption'}" lang="${lang}">${titles[scene]}</span>` : ''}<h1 tabindex="-1" data-page-title${title.length > 14 ? ' class="long-title"' : ''}>${escapeText(title)}</h1><p>${escapeText(description)}</p></div>
    ${actions ? `<div class="scene-actions">${actions}</div>` : ''}</div></section>`;
}
function regionLabel(word) {
  const {words, lang} = themes[document.documentElement.dataset.theme] || {};
  return words ? `<span class="region-label" lang="${lang}">${words[word]}</span>` : '';
}
// Going back keeps what has been typed on the goal step.
function keepGoalFields() {
  const fields = document.getElementById('setup-form')?.elements;
  if (welcomeStep !== 1 || !fields) return;
  draft.aim = fields.aim.value;
  for (const field of ['target','saved','income','reserve']) draft[field] = fields[field].value === '' ? null : amountToPaise(fields[field].value);
}
function welcome() {
  const steps = ['Your name','Your goal','Your theme'];
  let fields = '';
  if (welcomeStep === 0) fields = `<label>Your name<input name="name" maxlength="40" required ${notBlank} value="${escapeText(draft.name)}" placeholder="Your first name"></label><p class="field-hint">A nickname works too.</p>`;
  if (welcomeStep === 1) fields = `<label>What are you saving for?<input name="aim" maxlength="60" required ${notBlank} value="${escapeText(draft.aim)}" placeholder="e.g. New headphones"></label><div class="form-row"><label>Goal amount (₹)<input name="target" type="number" min="1" max="${maxRupees}" step="0.01" required value="${draft.target === null ? '' : draft.target/100}" placeholder="e.g. 1500"></label><label>Saved so far (₹)<input name="saved" type="number" min="0" max="${maxRupees}" step="0.01" required value="${draft.saved === null ? '' : draft.saved/100}" placeholder="e.g. 0"></label></div><div class="form-row"><label>Weekly money (₹)<input name="income" type="number" min="0" max="${maxRupees}" step="0.01" required value="${draft.income === null ? '' : draft.income/100}" placeholder="e.g. 2500"></label><label>Weekly savings reserve (₹)<input name="reserve" type="number" min="0" max="${maxRupees}" step="0.01" required value="${draft.reserve === null ? '' : draft.reserve/100}" placeholder="e.g. 500"></label></div>`;
  if (welcomeStep === 2) fields = themeChoices(draft.theme,'draft-theme');
  app.innerHTML = `<div class="welcome-shell"><aside class="welcome-art">${brand()}<div class="welcome-illustration">${welcomeArt()}</div><div class="welcome-caption"><h1>Make room for<br>your goals.</h1><p>A student budget companion for everyday payments and weekly savings.</p></div></aside><main class="welcome-form"><div class="setup-inner"><div class="step-track">${steps.map((step,index) => `<span class="${index <= welcomeStep ? 'active' : ''}"><i></i>${step}</span>`).join('')}</div><h2 tabindex="-1" data-page-title>${['What should we call you?','Set your savings goal','Choose your theme'][welcomeStep]}</h2><p class="intro">${['Your name personalizes your dashboard.','Set a weekly budget and a goal to work toward.','You can switch themes anytime in settings.'][welcomeStep]}</p><form id="setup-form">${fields}<div class="form-actions">${welcomeStep ? '<button type="button" class="secondary" data-action="setup-back">Back</button>' : ''}<button class="primary" type="submit">${welcomeStep === 2 ? 'Create my budget' : 'Continue'} ${icon('arrow',18)}</button></div></form><button class="text-button explore" data-action="explore">${state.demo ? 'Explore the sample dashboard' : 'Keep my current budget'}</button></div></main></div>`;
}
const navItems = [
  ['home','Home','home'],['inbox','Inbox','inbox'],['coach','Coach','coach'],['recap','Recap','recap'],['history','History','history']
];
function navButton([id,label,shape]) {
  return `<button class="nav-item ${view === id ? 'current' : ''}" data-action="navigate" data-id="${id}" ${view === id ? 'aria-current="page"' : ''}>${icon(shape)}<span>${label}</span>${id === 'inbox' && state.pending.length ? `<b class="count">${state.pending.length}</b>` : ''}</button>`;
}
function sidebar() {
  return `<aside class="sidebar">${brand()}<nav class="side-nav" aria-label="Main navigation">${navItems.map(navButton).join('')}</nav><div class="side-bottom"><button class="nav-item ${view === 'settings' ? 'current' : ''}" data-action="navigate" data-id="settings" ${view === 'settings' ? 'aria-current="page"' : ''}>${icon('settings')}<span>Settings</span></button><div class="profile"><span class="avatar">${escapeText(state.profile.name.slice(0,1).toUpperCase())}</span><span><strong>${escapeText(state.profile.name)}</strong><small>${state.demo ? 'Sample profile' : 'Student profile'}</small></span></div></div></aside>`;
}
const pageNames = {welcome:'Set up your budget', home:'Dashboard', inbox:'Expense inbox', coach:'Budget coach', recap:'Monthly recap', history:'Transaction history', settings:'Settings'};
function topbar() {
  return `<header class="topbar"><div class="breadcrumb">PocketPilot <span>/</span> <strong>${pageNames[view]}</strong></div><div class="top-actions"><button class="outline-button" data-action="pick-theme" aria-haspopup="dialog" aria-label="Change theme. Current theme: ${themes[state.theme].name}">${icon('palette',18)}<span>${themes[state.theme].name}</span>${icon('chevron',15)}</button><button class="icon-button mobile-settings" data-action="navigate" data-id="settings" aria-label="Settings">${icon('settings')}</button></div></header>`;
}
function expenseRow(item) {
  const cat = category(item.category);
  return `<button class="expense-row" data-action="edit-expense" data-id="${escapeText(item.id)}"><span class="category-icon ${cat.id}">${icon(cat.icon)}</span><span class="expense-info"><strong>${escapeText(item.merchant)}</strong><small>${cat.name} · ${dateLabel(item.date)}</small></span><b>−${money(item.amount)}</b></button>`;
}
function weeklySnapshot() {
  const week = weekInfo();
  const elapsed = 8 - week.remaining;
  const currentDays = week.days.slice(0,elapsed);
  const previousDays = currentDays.map(day => {
    const date = new Date(day + 'T12:00:00');
    date.setDate(date.getDate()-7);
    return dateKey(date);
  });
  function summarize(days) {
    const entries = state.expenses.filter(item => days.includes(item.date));
    const rupees = items => items.reduce((sum,item) => sum + item.amount,0) / 100;
    return {
      totalRupees:rupees(entries), expenseCount:entries.length,
      categories:categories.map(cat => {
        const items = entries.filter(item => item.category === cat.id);
        return {name:cat.name, rupees:rupees(items), count:items.length};
      }),
      daily:days.map(day => {
        const items = entries.filter(item => item.date === day);
        return {rupees:rupees(items), count:items.length};
      })
    };
  }
  const current = summarize(currentDays);
  const allowance = (state.profile.income - state.profile.reserve) / 100;
  return {daysElapsed:elapsed, daysRemaining:week.remaining, weeklyAllowanceRupees:allowance,
    availableRupees:Math.round((allowance-current.totalRupees)*100)/100,
    current, previousComparable:summarize(previousDays)};
}
function insight(snapshot = weeklySnapshot()) {
  const {current, availableRupees} = snapshot;
  if (!current.expenseCount) return 'Log a few expenses to start seeing your weekly spending habits.';
  if (availableRupees < 0) return 'Your recorded spending is above the weekly allowance. Review upcoming purchases and adjust your plan.';
  const frequent = [...current.categories].sort((a,b) => b.count-a.count || b.rupees-a.rupees)[0];
  const largest = [...current.categories].sort((a,b) => b.rupees-a.rupees)[0];
  if (frequent.count >= 2 && frequent.name !== largest.name)
    return `${frequent.name} is your most frequent category (${frequent.count} expenses). ${largest.name} accounts for the most spending.`;
  return `${largest.name} is your largest category so far this week at ${money(Math.round(largest.rupees*100))}.`;
}
const rupees = value => money(Math.round(value*100));
const plural = (count, word) => `${count} ${word}${count === 1 ? '' : 's'}`;
// Travel is often fixed, so suggest trimming another category first.
const trimmable = list => {
  const spent = list.filter(item => item.value > 0).sort((a,b) => b.value-a.value);
  return spent.find(item => item.name !== 'Transport') || spent[0];
};
function localCoach(snapshot) {
  const {current, previousComparable:previous, availableRupees:available, daysElapsed, daysRemaining} = snapshot;
  if (!current.expenseCount) return null;
  const top = [...current.categories].sort((a,b) => b.rupees-a.rupees)[0];
  const share = Math.round(top.rupees/current.totalRupees*100);
  const peak = current.daily.reduce((best,day,index) => day.rupees > current.daily[best].rupees ? index : best,0);
  const dayName = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'][peak];
  const observation = `${top.name} makes up ${share}% of this week’s spending, across ${plural(top.count,'purchase')}.`
    + (daysElapsed > 1 ? ` ${dayName} was your biggest day at ${rupees(current.daily[peak].rupees)}.` : '');

  let comparison = 'Nothing was recorded for the same days last week, so there is no comparison yet.';
  if (previous.expenseCount) {
    const change = current.categories.map((cat,index) => ({name:cat.name, value:cat.rupees-previous.categories[index].rupees}))
      .sort((a,b) => Math.abs(b.value)-Math.abs(a.value))[0];
    comparison = Math.abs(change.value) < .01 ? 'Every category matches the same days last week.'
      : `${change.name} changed the most: ${rupees(Math.abs(change.value))} ${change.value > 0 ? 'more' : 'less'} than the same days last week.`;
  }

  const daily = Math.max(0,available)/daysRemaining;
  const days = daysRemaining === 1 ? 'today' : `a day for the next ${daysRemaining} days (including today)`;
  const target = trimmable(current.categories.map(cat => ({...cat, value:cat.rupees})));
  let action;
  if (available < 0) action = `You are ${rupees(-available)} over your weekly allowance. Hold off on non-essential purchases until Monday.`;
  else if (available === 0) action = 'You have used all of this week’s allowance. Hold off on non-essential purchases until Monday.';
  else if (current.totalRupees/daysElapsed > daily)
    action = `Keep to about ${rupees(Math.floor(daily))} ${days}. Skipping one ${target.name === 'Other' ? 'purchase in Other' : target.name + ' purchase'} would save about ${rupees(Math.round(target.rupees/target.count))}.`;
  else action = `You are on track. Up to ${rupees(Math.floor(daily))} ${days} keeps your savings reserve safe.`;

  const limitation = daysElapsed === 1 ? 'The week has just started, so this may change quickly.'
    : current.expenseCount < 5 ? `Based on only ${plural(current.expenseCount,'recorded expense')}.` : '';
  return {observation, comparison, action, limitation};
}
function localRecap(month) {
  const summary = monthSummary(month);
  if (!summary.count) return '';
  const sum = values => values.reduce((total,value) => total+value,0);
  const current = month === dateKey(new Date()).slice(0,7);
  const top = [...summary.byCategory].sort((a,b) => b.amount-a.amount)[0];
  const peak = summary.daily.indexOf(Math.max(...summary.daily));
  const lines = [`You spent ${money(summary.total)} across ${plural(summary.count,'expense')}. ${top.name} was the largest category at ${Math.round(top.amount/summary.total*100)}%.`,
    `Your biggest day was ${dateLabel(month + '-' + String(peak+1).padStart(2,'0'))}, at ${money(summary.daily[peak])}.`];
  const [year,number] = month.split('-').map(Number);
  const earlier = monthSummary(dateKey(new Date(year,number-2,1)).slice(0,7));
  // Compare a month in progress with the same days of the month before.
  const before = sum(current ? earlier.daily.slice(0,summary.elapsed) : earlier.daily);
  if (before) {
    const change = summary.total-before, period = current ? 'the same days last month' : 'the month before';
    lines.push(change ? `That is ${money(Math.abs(change))} ${change > 0 ? 'more' : 'less'} than ${period}.` : `That matches ${period}.`);
  }
  const target = trimmable(summary.byCategory.map(cat => ({...cat, value:cat.amount})));
  const saving = Math.round(target.amount/1000)*100;
  if (saving) lines.push(`Next step: trimming ${target.name} by 10% would ${current ? 'have freed' : 'free'} about ${money(saving)}${current ? ' so far' : ' in a similar month'}.`);
  return lines.join('\n\n');
}
function resultTag(generated) {
  return `<span class="suggested">${generated ? 'AI · ' + aiProviders[aiProvider].name : 'Built-in · works offline'}</span>`;
}
// Forgets AI text, and ignores any request still running, after the key, provider or model changes.
function resetAI() { recaps.clear(); coaching = null; }
function currentRecap(month) {
  const {total, count, byCategory, daily} = monthSummary(month);
  const figures = JSON.stringify([total, count, byCategory.map(cat => cat.amount), daily]), saved = recaps.get(month);
  return saved?.figures === figures ? saved : {figures, loading:false, text:'', error:''};
}
function currentCoaching(snapshot) {
  const figures = JSON.stringify(snapshot);
  return coaching?.figures === figures ? coaching : {figures, loading:false, result:null, error:''};
}
// Short amounts such as ₹1.5k and ₹2.4L, for places too narrow for the full figure.
function shortMoney(paise) {
  const rupees = paise/100, [size,letter] = rupees >= 99950 ? [100000,'L'] : [1000,'k'];
  return `₹${+(rupees/size).toFixed(1)}${letter}`;
}
function chart() {
  const week = weekInfo();
  const values = week.days.map(day => weekExpenses().filter(item => item.date === day).reduce((sum,item) => sum+item.amount,0));
  // The dashed line is an even share of the weekly allowance.
  const share = (state.profile.income-state.profile.reserve)/7, limit = share < 100 ? 0 : share;
  const max = Math.max(...values, limit, 10000);
  const days = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
  const {lang, days:labels = ['M','T','W','T','F','S','S']} = themes[state.theme];
  // Neighbouring amounts from ₹1,000 would run into each other in full.
  const crowded = values.some((value,index) => value >= 100000 && values[index+1] >= 100000);
  const shown = value => value >= 1000000 || (crowded && value >= 100000) ? shortMoney(value) : money(Math.round(value/100)*100);
  const today = dateKey(new Date()), limitText = money(Math.round(limit/100)*100);
  return `<div class="chart" role="img" aria-label="Daily spending this week: ${values.map((value,index) => days[index] + ' ' + money(value)).join(', ')}${limit ? `. Daily allowance: ${limitText}` : ''}">${values.map((value,index) => `<div class="chart-column ${week.days[index] === today ? 'is-today' : ''}"><span class="bar-space">${value ? `<b class="bar-value">${shown(value)}</b><i class="${week.days[index] === today ? 'today' : ''}" style="height:${value/max*86}%"></i>` : ''}</span><small ${lang ? `lang="${lang}"` : ''}>${labels[index]}</small></div>`).join('')}${limit ? `<span class="chart-limit" style="--limit:${limit/max*.86}"></span>` : ''}</div>${limit ? `<p class="chart-note" aria-hidden="true">Dashed line: ${limitText} a day</p>` : ''}`;
}
function home() {
  const {spent, available} = totals();
  const week = weekInfo();
  const budget = spent + available;
  const used = budget > 0 ? Math.round(spent/budget*100) : spent ? 100 : 0;
  const progress = Math.max(0,Math.min(100, state.profile.saved / Math.max(1,state.profile.target)*100));
  const percent = goalPercent();
  const recent = newestExpenses().slice(0,4);
  return `${pageHeading('home', `Hi, ${state.profile.name}.`, 'Here’s your budget at a glance.',
    `<span class="date-chip">${icon('calendar',17)} ${dateLabel(week.start)} – ${dateLabel(week.end)}</span>`)}
    ${state.demo ? '<div class="demo-notice"><span>Sample data is active.</span><button data-action="setup">Set up my own budget →</button></div>' : ''}
    <div class="hero-grid"><section class="balance-panel"><div class="balance-art">${balanceArt(state.theme)}</div><div class="balance-content"><div class="panel-label">${icon('wallet',18)} Available to spend</div><div class="balance-amount">${money(available)}</div><p>${money(Math.round(Math.max(0,available)/week.remaining))} per day · ${plural(week.remaining,'day')} left</p><div class="budget-meter ${available < 0 ? 'over' : ''}"><span class="meter-track"><i style="width:${Math.min(100,used)}%"></i></span><small>${available < 0 ? `${money(-available)} over this week’s ${money(budget)}` : `${used}% of ${money(budget)} spent`}</small></div><button class="light-button" data-action="add-expense">${icon('plus',17)} Add expense</button></div></section>
    <section class="goal-panel ${jarStage()}" style="--skip:${jarSkip()}ms"><div class="panel-label">${icon('target',19)} Savings goal</div><h2>${escapeText(state.profile.aim)}</h2><div class="goal-art">${savingsJar(state.theme,percent)}</div><div class="progress-track"><i style="width:${progress}%"></i></div><div class="goal-numbers"><strong>${money(state.profile.saved)}</strong><span>${percent >= 100 ? 'Goal reached!' : `${percent}% of ${money(state.profile.target)}`}</span></div><button class="link-button" data-action="edit-goal">Edit goal ${icon('arrow',15)}</button></section></div>
    <div class="lower-grid"><section class="section-panel"><div class="section-heading"><div><h2>Weekly spending ${regionLabel('weekly')}</h2><p>${money(spent)} spent this week</p></div></div>${chart()}</section>
    <section class="section-panel activity"><div class="section-heading"><div><h2>Recent expenses</h2><p>Your latest transactions</p></div><button class="link-button" data-action="navigate" data-id="history">View all ${icon('arrow',15)}</button></div>${recent.length ? recent.map(expenseRow).join('') : '<p class="empty">No expenses yet. Add one to get started.</p>'}</section></div>
    <section class="coach-strip">${coachMark(23)}<div><h2>Weekly coach note</h2><p>${insight()}</p></div><button class="outline-button" data-action="navigate" data-id="coach">Open coach ${icon('arrow',16)}</button></section>`;
}
function inbox() {
  const item = state.pending[0];
  const suggested = category(item?.suggested);
  return `${pageHeading('inbox', 'Expense inbox', 'Review incoming payments and choose a category.',
    `<button class="outline-button" data-action="simulate">${icon('phone',18)} Simulate UPI</button>`)}
    ${item ? `<div class="inbox-layout"><div class="swipe-area"><div class="pending-label">${state.pending.length} awaiting review</div>
      <div class="card-stack"><div class="swipe-card payment-card payment-${suggested.id}" id="swipe-card" tabindex="0" role="group" aria-label="${escapeText(item.merchant)}, ${money(item.amount)}, ${dateLabel(item.date)}. Suggested: ${suggested.name}. Use arrow keys to choose a category.">
        <span class="payment-card-mark" aria-hidden="true">UPI</span>
        <span class="category-icon ${suggested.id}">${icon(suggested.icon,24)}</span>
        <div class="swipe-amount">${money(item.amount)}</div><h2>${escapeText(item.merchant)}</h2>
        <p>Simulated UPI · ${dateLabel(item.date)}</p><div class="suggested">Suggested · ${suggested.name}</div>
      </div></div><p class="swipe-hint">Drag the card left, right or up.<span class="touch-hint"> Hold it first to go up.</span> Use a button for Other.</p></div>
      <div class="category-picker"><h2>Choose a category</h2><p>Each choice saves this expense.</p>${categories.map(cat => `<button class="pick-row ${cat.id === suggested.id ? 'suggested-pick' : ''}" data-action="classify" data-id="${cat.id}"><span class="category-icon ${cat.id}">${icon(cat.icon)}</span><strong>${cat.name}</strong>${cat.id === suggested.id ? '<em>Suggested</em>' : ''}<small>${cat.gesture}</small></button>`).join('')}</div></div>`
    : `<div class="empty-panel">${themes[state.theme].stickers ? `<img class="empty-art" src="${sticker(state.theme,'postbox')}" alt="">` : state.theme === 'kerala' ? '<img class="empty-art" src="assets/kerala/art/nilavilakku.svg" alt="">' : icon('inbox',34)}<h2>Your inbox is clear</h2><p>Simulate a payment to try the swipe sorter.</p><button class="primary" data-action="simulate">${icon('plus',17)} Simulate UPI payment</button></div>`}
    <p class="footnote">Web demo · Payments are simulated. Real notification capture requires an Android app with user consent.</p>`;
}
function coach() {
  const {available} = totals();
  const cost = amountToPaise(scenario);
  const snapshot = weeklySnapshot();
  const {current, previousComparable} = snapshot;
  const {result:generated, loading, error} = currentCoaching(snapshot);
  const result = generated || localCoach(snapshot);
  const difference = Math.round((current.totalRupees-previousComparable.totalRupees)*100);
  const comparison = previousComparable.expenseCount
    ? difference === 0 ? 'The recorded total matches the same days last week.'
      : `${money(Math.abs(difference))} ${difference > 0 ? 'more' : 'less'} than the same days last week.`
    : 'No expenses recorded for the comparable days last week.';
  return `${pageHeading('coach', 'Budget coach', 'Explore your spending and plan a purchase.')}
    <section class="coach-feature">${coachMark(24)}<div><h2>This week’s insight</h2><p>${insight(snapshot)}</p></div></section>
    <div class="recap-grid weekly-coach-grid">
      <section class="section-panel"><div class="section-heading"><div><h2>Weekly spending habits ${regionLabel('weekly')}</h2>
        <p>Monday through today · ${current.expenseCount} recorded expenses</p></div></div>
        <div class="category-bars">${current.categories.map((cat,index) => {
          const share = current.totalRupees ? cat.rupees/current.totalRupees*100 : 0;
          return `<div class="category-bar"><div><span>${cat.name} · ${cat.count} ${cat.count === 1 ? 'purchase' : 'purchases'}</span><strong>${money(Math.round(cat.rupees*100))}</strong></div>
            <div class="category-track"><i class="${categories[index].id}" style="--share:${share}%;--delay:${index*70}ms"></i></div></div>`;
        }).join('')}</div>
        <p class="weekly-comparison">${comparison}</p>
      </section>
      <section class="section-panel ai-recap"><span class="coach-icon">${icon('spark',22)}</span><h2>Your weekly coaching</h2>
        <p>A pattern, a comparison and one practical step from your recorded spending.</p>
        ${result ? `${resultTag(generated)}<div class="generated-recap coach-result">
          <h3>Spending pattern</h3><p>${escapeText(result.observation)}</p>
          <h3>Weekly comparison</h3><p>${escapeText(result.comparison)}</p>
          <h3>One next step</h3><p>${escapeText(result.action)}</p>
          ${result.limitation ? `<p class="coach-limitation">${escapeText(result.limitation)}</p>` : ''}
        </div>` : ''}
        ${error ? `<p class="error-message" role="alert">${escapeText(error)} The built-in coach still works.</p>` : ''}
        ${apiKey ? `<button class="primary" data-action="generate-coach" ${loading ? 'aria-disabled="true"' : current.expenseCount ? '' : 'disabled'}>${loading ? 'Generating…' : generated ? 'Regenerate with AI' : 'Rewrite with AI'} ${icon('arrow',17)}</button>`
          : '<button class="outline-button" data-action="navigate" data-id="settings">Add optional AI</button>'}
        ${!current.expenseCount ? '<small>Record an expense this week to see coaching.</small>' : ''}
        ${apiKey ? `<small>Using AI sends category totals, counts, daily amounts and your weekly allowance to ${aiProviders[aiProvider].name}. Names and merchants are excluded.</small>` : ''}
      </section>
    </div>
    <section class="section-panel simulator"><h2>Can I afford it?</h2><p>Preview a purchase against your available weekly allowance.</p><form id="scenario-form"><label><span>Purchase amount (₹) ${regionLabel('amount')}</span><input name="cost" type="number" min="0.01" max="${maxRupees}" step="0.01" required value="${escapeText(scenarioDraft ?? scenario)}" placeholder="e.g. 600"></label><button class="primary">Calculate impact ${icon('arrow',17)}</button></form>
    ${scenario && cost > 0 ? `<div class="scenario-result"><h3>${available-cost >= 0 ? 'Within your allowance' : 'Above your allowance'}</h3><p>After ${money(cost)}, you would have <strong>${money(available-cost)}</strong> available this week. ${available-cost < 0 ? 'Consider delaying the purchase or adjusting your plan.' : 'Your planned savings reserve stays included.'}</p></div>` : ''}</section>
    <p class="footnote">The built-in coach and affordability calculator work on this device. AI runs only when you request it.</p>`;
}
function monthSummary(month) {
  const entries = state.expenses.filter(item => item.date.startsWith(month));
  const total = entries.reduce((sum,item) => sum + item.amount,0);
  const byCategory = categories.map(cat => ({
    ...cat, amount:entries.filter(item => item.category === cat.id).reduce((sum,item) => sum+item.amount,0)
  }));
  const [year, monthNumber] = month.split('-').map(Number);
  const dayCount = new Date(year,monthNumber,0).getDate();
  const currentMonth = dateKey(new Date()).slice(0,7);
  const elapsed = month === currentMonth ? new Date().getDate() : dayCount;
  const daily = Array.from({length:dayCount}, (_,index) =>
    entries.filter(item => Number(item.date.slice(-2)) === index+1).reduce((sum,item) => sum+item.amount,0)
  );
  return {total, count:entries.length, byCategory, daily, elapsed};
}
const narrowScreen = globalThis.matchMedia?.('(max-width:600px)');
narrowScreen?.addEventListener?.('change', () => { if (view === 'recap' && !dialog.open) render(); });
function monthlyChart(summary) {
  const {daily} = summary;
  // Phones get a narrower drawing, so the labels stay a readable size.
  const width = narrowScreen?.matches ? 340 : 720;
  const left = width === 340 ? 50 : 65, right = width - (width === 340 ? 10 : 24), top = 18, bottom = 172;
  // Round the scale up to a tidy number of rupees, such as ₹500 or ₹2,000.
  const most = Math.max(100,...daily.map(amount => amount/100)), power = 10 ** Math.floor(Math.log10(most));
  const max = [1,2,4,5,10].find(step => step*power >= most) * power * 100;
  // Each day has an equal slot, with its bar in the middle.
  const slot = (right-left)/daily.length, x = day => left + (day+.5)*slot;
  const y = value => bottom - value/max * (bottom-top);
  const grid = [0,.5,1].map(fraction => `<g><line x1="${left}" x2="${right}" y1="${y(max*fraction)}" y2="${y(max*fraction)}"/><text x="${left-8}" y="${y(max*fraction)+4}" text-anchor="end">${money(Math.round(max*fraction))}</text></g>`).join('');
  const ticks = [...new Set([0,6,13,20,daily.length-1])].filter(day => day < daily.length)
    .map(day => `<text x="${x(day).toFixed(1)}" y="197" text-anchor="middle">${day+1}</text>`).join('');
  const spending = daily.map((amount,index) => ({amount, index, date:`${recapMonth}-${String(index+1).padStart(2,'0')}`})).filter(day => day.amount > 0);
  const wide = slot*.68, today = dateKey(new Date());
  const bars = spending.map(({amount,index,date}) => {
    const height = Math.max(2,bottom-y(amount)), round = Math.min(3,wide/2,height);
    return `<path class="month-bar ${date === today ? 'today' : ''}" d="M${(x(index)-wide/2).toFixed(1)} ${bottom}v${(round-height).toFixed(1)}q0 ${-round} ${round} ${-round}h${(wide-2*round).toFixed(1)}q${round} 0 ${round} ${round}V${bottom}Z"/>`;
  }).join('');
  return `<svg class="monthly-chart" viewBox="0 0 ${width} 210" role="img" aria-label="Daily spending for ${monthSummaryLabel(recapMonth)}. Total ${money(summary.total)}. ${spending.map(day => `${dateLabel(day.date)} ${money(day.amount)}`).join(', ')}."><g class="chart-grid">${grid}</g>${bars}<g class="chart-ticks">${ticks}</g></svg>`;
}
function monthSummaryLabel(month) {
  return new Date(month + '-01T12:00:00').toLocaleDateString('en-IN',{month:'long',year:'numeric'});
}
// Shows the month in the field. The field itself stays in place, because it is updated while the person types.
function chooseMonth(field, explain) {
  // Some browsers show a plain text box here, so check what was entered.
  const month = field.value.trim();
  const valid = /^\d{4}-(0[1-9]|1[0-2])$/.test(month) && month >= minDate.slice(0,7) && month <= dateKey(new Date()).slice(0,7);
  if (!valid) {
    if (explain) { field.value = recapMonth; toast('Choose this month or an earlier one, such as 2026-05.'); }
    return;
  }
  if (month === recapMonth) return;
  recapMonth = month;
  const page = document.createElement('template'), heading = field.closest('.page-heading');
  page.innerHTML = recap();
  while (heading.nextSibling) heading.nextSibling.remove();
  heading.after(...[...page.content.children].slice(1));
}
function recap() {
  const summary = monthSummary(recapMonth);
  const {text:generated, loading, error} = currentRecap(recapMonth);
  const text = generated || localRecap(recapMonth);
  return `${pageHeading('recap', 'Monthly recap', 'A closer look at your spending this month.',
    `<label class="month-select">Recap month<input id="recap-month" type="month" placeholder="YYYY-MM" value="${recapMonth}" min="${minDate.slice(0,7)}" max="${dateKey(new Date()).slice(0,7)}"></label>`)}
    <div class="recap-overview"><div><span>Total spent</span><strong>${money(summary.total)}</strong></div><div><span>Expenses</span><strong>${summary.count}</strong></div><div><span>Daily average</span><strong>${money(Math.round(summary.total / summary.elapsed))}</strong></div></div>
    <section class="section-panel recap-trend report-panel"><div class="section-heading"><div><h2>Daily spending ${regionLabel('spending')}</h2><p>${monthSummaryLabel(recapMonth)} · Amount spent each day</p></div></div>
    ${summary.count ? monthlyChart(summary) : `<div class="report-empty">${reportArt('empty-ledger','report-empty-art')}<p class="empty">No expenses recorded for this month.</p></div>`}</section>
    <div class="recap-grid"><section class="section-panel"><div class="section-heading"><div><h2>By category ${regionLabel('categories')}</h2><p>Share of monthly spending</p></div></div>
    <div class="category-bars">${summary.byCategory.map((cat,index) => {
      const share = summary.total ? cat.amount / summary.total * 100 : 0;
      return `<div class="category-bar"><div><span>${cat.name}</span><strong>${money(cat.amount)} · ${Math.round(share)}%</strong></div><div class="category-track"><i class="${cat.id}" style="--share:${share}%;--delay:${index*70}ms"></i></div></div>`;
    }).join('')}</div></section>
    <section class="section-panel ai-recap"><span class="coach-icon">${icon('spark',22)}</span><h2>Your spending recap</h2>
    <p>A short summary of the month and one practical suggestion.</p>
    ${text ? `${resultTag(generated)}<div class="generated-recap">${escapeText(text)}</div>` : ''}
    ${error ? `<p class="error-message" role="alert">${escapeText(error)} The built-in recap still works.</p>` : ''}
    ${apiKey ? `<button class="primary" data-action="generate-recap" ${loading ? 'aria-disabled="true"' : summary.count ? '' : 'disabled'}>${loading ? 'Generating…' : generated ? 'Regenerate with AI' : 'Rewrite with AI'} ${icon('arrow',17)}</button>` : '<button class="outline-button" data-action="navigate" data-id="settings">Add optional AI</button>'}
    ${apiKey ? `<small>Using AI sends category totals and daily amounts to ${aiProviders[aiProvider].name}. Your name and merchant names are excluded.</small>` : ''}</section></div>`;
}
function historyResults() {
  const query = search.trim().toLowerCase();
  const entries = newestExpenses().filter(item => (filter === 'all' || item.category === filter) && (!query || item.merchant.toLowerCase().includes(query)));
  if (!entries.length) return `<div class="report-empty">${reportArt('empty-ledger','report-empty-art')}<p class="empty">${state.expenses.length ? 'No matching expenses.' : 'No expenses yet. Add one to get started.'}</p>${query || filter !== 'all' ? '<button class="outline-button" data-action="clear-filters">Clear filters</button>' : ''}</div>`;
  const now = new Date(), yesterday = new Date();
  yesterday.setDate(now.getDate()-1);
  const names = {[dateKey(now)]:'Today', [dateKey(yesterday)]:'Yesterday'};
  const days = new Map();
  for (const item of entries) days.has(item.date) ? days.get(item.date).push(item) : days.set(item.date,[item]);
  const sum = items => items.reduce((total,item) => total + item.amount,0);
  return `<p class="result-summary">${entries.length} ${entries.length === 1 ? 'expense' : 'expenses'} · ${money(sum(entries))}</p>${[...days].map(([day,items]) => `<section class="day-group" style="--rows:${items.length}"><h3><span>${names[day] ? names[day] + ' · ' : ''}${dateLabel(day)}</span><span>${money(sum(items))}</span></h3>${items.map(expenseRow).join('')}</section>`).join('')}`;
}
function announceResults() { announce(document.querySelector('#history-results :is(.result-summary,.empty)').textContent, 'results'); }
function historyView() {
  const chips = [{id:'all',name:'All'},...categories];
  return `${pageHeading('history', 'Transaction history', 'Review and edit your saved expenses.',
    `<button class="primary" data-action="add-expense">${icon('plus',17)} Add expense</button>`)}
    <section class="section-panel report-panel"><div class="section-heading history-tools"><h2>Expenses</h2><input id="history-search" type="search" placeholder="Search merchants" aria-label="Search merchants" value="${escapeText(search)}"></div>
    <div class="filter-chips" role="group" aria-label="Filter by category">${chips.map(cat => `<button class="filter-chip" data-action="filter" data-id="${cat.id}" aria-pressed="${filter === cat.id}">${cat.id === 'all' ? '' : icon(cat.icon,16)}${cat.name}</button>`).join('')}</div>
    <div id="history-results">${historyResults()}</div></section>`;
}
function settings() {
  return `${pageHeading('settings', 'Settings', 'Personalize your budget workspace.')}
    <section class="section-panel settings-panel"><h2>Visual theme</h2><p>Switch the artwork and colors across the app.</p>${themeChoices(state.theme,'theme')}</section>
    <section class="section-panel settings-panel"><h2>Profile and budget</h2><p>${escapeText(state.profile.name)} · ${money(state.profile.income)} weekly money</p><button class="outline-button" data-action="setup">Edit setup</button></section>
    <section class="section-panel settings-panel"><h2>Payment demo</h2><p>Generate a sample payment for the expense inbox.</p><button class="outline-button" data-action="simulate">${icon('phone',17)} Simulate UPI</button></section>
    <section class="section-panel settings-panel api-settings"><h2>Optional AI</h2><p>Coaching and recaps already work without AI. Add your own API key if you want AI to rewrite them.</p>
    <form id="api-form"><label>Provider<select id="ai-provider" name="provider">${Object.entries(aiProviders).map(([id,item]) => `<option value="${id}" ${aiProvider === id ? 'selected' : ''}>${item.name}</option>`).join('')}</select></label>
    <p class="field-hint">${aiProviders[aiProvider].note} Changing provider clears the key.</p>
    <label>${aiProviders[aiProvider].name} API key<input name="key" type="password" autocomplete="off" placeholder="${apiKey ? 'Key configured for this session' : 'Enter your API key'}" ${apiKey ? '' : 'required'}></label>
    <label>Model<input name="model" required maxlength="80" value="${escapeText(apiModel)}"></label>
    <div class="form-actions">${apiKey ? '<button type="button" class="secondary" data-action="clear-key">Clear key</button>' : ''}<button class="primary">Apply for this session</button></div></form>
    <p class="field-hint">The key stays in this page's memory and is cleared on refresh. Generating a recap or coaching review sends it to the local demo server for the AI request.</p></section>`;
}
function applyTheme(id) {
  const root = document.documentElement;
  root.dataset.theme = id;
  root.dataset.look = themes[id].look || '';
  document.querySelector?.('meta[name="theme-color"]')?.setAttribute('content', themes[id].bar);
}
// Rendering replaces the buttons, so put keyboard focus back on the one just used.
// Drawing a page replaces its controls, so remember which one had focus and return to it.
function focusedControl() {
  const element = document.activeElement;
  if (!element || element === document.body || !app.contains?.(element)) return '';
  const {action, id} = element.dataset;
  if (element.id) return '#' + CSS.escape(element.id);
  if (action) return `[data-action="${action}"]` + (id ? `[data-id="${CSS.escape(id)}"]` : '');
  return element.form?.id ? `#${element.form.id} ` + (element.name ? `[name="${element.name}"]` : '.primary') : 'h1';
}
function focusOn(selector) {
  const visible = [...app.querySelectorAll(selector)].find(element => element.getClientRects().length);
  (visible || app.querySelector('[data-page-title]'))?.focus({preventScroll:true});
}
// Moves to another page and adds it to the browser's history, so Back works.
function go(next, replace = false) {
  if (next !== view) try { history[replace ? 'replaceState' : 'pushState']({view:next}, ''); } catch { /* Not allowed inside some embedded pages. */ }
  view = next;
}
function refocus(action, id) {
  (dialog.open ? dialog : app).querySelector(`[data-action="${action}"][data-id="${id}"]`)?.focus({preventScroll:true});
}
function themeDialog() {
  showDialog('Choose a theme', `${themeChoices(state.theme,'theme')}<div class="form-actions"><button type="button" class="primary" data-action="close-dialog">Done</button></div>`, 'theme-form');
  dialog.classList.add('wide-dialog');
}
let shownPage = '', shownDay = '', pageOutdated = false, drawing = false;
// Moving to a later page slides it in from the right, and an earlier one from the left.
const pageOrder = ['welcome0','welcome1','welcome2','home','inbox','coach','recap','history','settings'];
function slideIn(page) {
  const area = document.querySelector?.('.main-content,.setup-inner');
  area?.style?.setProperty('--from', pageOrder.indexOf(page) < pageOrder.indexOf(shownPage) ? -1 : 1);
  area?.classList?.add('arriving');
}
function render() {
  pageOutdated = false;
  shownDay = dateKey(new Date());
  const page = view + (view === 'welcome' ? welcomeStep : ''), focused = focusedControl();
  applyTheme(view === 'welcome' ? draft.theme : state.theme);
  document.title = `${pageNames[view]} · PocketPilot`;
  drawing = true; drawPage(); drawing = false;
  // A new page starts at its heading, which also announces it to screen readers.
  if (focused) focusOn(page === shownPage ? focused : '[data-page-title]');
  if (shownPage && page !== shownPage) { slideIn(page); globalThis.scrollTo?.(0,0); }
  shownPage = page;
}
function drawPage() {
  if (view === 'welcome') { welcome(); return; }
  const content = {home,inbox,coach,recap,history:historyView,settings}[view]();
  app.innerHTML = `<div class="app-shell">${sidebar()}<div class="workspace">${topbar()}<main class="main-content">${content}</main></div><nav class="bottom-nav" aria-label="Mobile navigation">${navItems.map(navButton).join('')}</nav></div>`;
  if (view === 'inbox' && state.pending.length) bindSwipe();
  if (view === 'home') bindJar();
}
let dialogOpener = '';
function showDialog(title, body, formType) {
  if (!dialog.open) dialogOpener = focusedControl();
  dialog.classList.remove('wide-dialog');
  dialog.innerHTML = `<div class="dialog-header"><h2 id="dialog-title" tabindex="-1"${body.includes(' autofocus') ? '' : ' autofocus'}>${title}</h2><button class="icon-button" data-action="close-dialog" aria-label="Close">${icon('close')}</button></div><form id="${formType}">${body}</form>`;
  if (!dialog.open) dialog.showModal();
}
const notBlank = 'pattern=".*\\S.*" title="Enter at least one letter or number."';
function expenseDialog(item, simulated = false) {
  const current = item || {merchant:simulated ? 'Campus Canteen' : '', amount:simulated ? 8500 : '', category:'food', date:dateKey(new Date())};
  showDialog(simulated ? 'Simulate UPI payment' : item ? 'Edit expense' : 'Add expense',
    `<label>Merchant<input name="merchant" required ${notBlank} maxlength="80"${item || simulated ? '' : ' autofocus'} value="${escapeText(current.merchant)}" placeholder="Merchant name"></label>
    <div class="form-row"><label><span>Amount (₹) ${regionLabel('amount')}</span><input name="amount" required type="number" min="0.01" max="${maxRupees}" step="0.01" value="${current.amount ? current.amount/100 : ''}"></label><label><span>Date ${regionLabel('date')}</span><input name="date" required type="date" min="${[current.date,minDate].sort()[0]}" max="${[current.date,dateKey(new Date())].sort()[1]}" value="${current.date}"></label></div>
    ${simulated ? '<p class="field-hint">Creates a synthetic payment in the review inbox.</p>' : `<fieldset class="category-choices"><legend>Category</legend>${categories.map(cat => `<label><input type="radio" name="category" value="${cat.id}" ${category(current.category).id === cat.id ? 'checked' : ''}><span class="category-tile"><span class="category-icon ${cat.id}">${icon(cat.icon)}</span>${cat.name}</span></label>`).join('')}</fieldset>`}
    <div class="form-actions">${item ? `<button type="button" class="secondary" data-action="delete-expense" data-id="${escapeText(item.id)}">Delete</button>` : ''}<button class="primary" type="submit">${simulated ? 'Send to inbox' : 'Save expense'}</button></div>`, simulated ? 'simulate-form' : 'expense-form');
  dialog.dataset.editId = item?.id || '';
}
function classify(id, item = state.pending[0]) {
  // The list may have changed during the card's animation, so sort the payment that was on the card.
  const index = state.pending.findIndex(entry => entry.id === item?.id);
  if (index < 0) return;
  [item] = state.pending.splice(index,1);
  const saved = {...item, category:id}; delete saved.suggested;
  state.expenses.push(saved);
  lastAction = {type:'classify', item};
  persist(); render(); document.querySelector?.('.card-stack')?.classList.add('next-card'); toast(`Saved to ${category(id).name}.`,true);
}
function animateClassify(id, direction = null) {
  if (swipeBusy || !state.pending.length) return;
  const card = document.getElementById('swipe-card');
  if (!card || matchMedia('(prefers-reduced-motion: reduce)').matches) { classify(id); return; }
  swipeBusy = true;
  const item = state.pending[0];
  const vector = direction || ({food:[-1,0], shopping:[1,0], transport:[0,-1], other:[0,1]})[id];
  card.classList.remove('dragging');
  card.classList.add('departing');
  card.style.transform = `translate(${vector[0]*120}%,${vector[1]*120}%) rotate(${vector[0]*15}deg) scale(.94)`;
  card.style.opacity = '0';
  setTimeout(() => { swipeBusy = false; classify(id,item); }, 260);
}
// A second finger anywhere means a pinch or two-finger scroll, so it ends the drag. bindSwipe() sets this for each new card.
let cancelSwipe = () => {};
document.addEventListener('pointerdown', event => { if (event.isPrimary === false) cancelSwipe(); }, true);
function bindSwipe() {
  const card = document.getElementById('swipe-card');
  let start = null;
  let position = [0,0];
  let frame = 0;
  // With a finger, moving up or down scrolls the page unless the card was held still first.
  let touch = false, held = false, holdTimer;
  function markTarget(id) { for (const row of app.querySelectorAll('.pick-row')) row.classList.toggle('is-target', row.dataset.id === id); }
  function paint() {
    frame = 0;
    if (!start) return;
    const [dx,dy] = position, lift = touch && !held ? 0 : dy;
    card.style.transform = `translate3d(${dx}px,${lift}px,0) rotate(${dx/28}deg)`;
    const horizontal = Math.abs(dx) > Math.abs(dy);
    const target = horizontal && Math.abs(dx) > 25 ? (dx < 0 ? 'food' : 'shopping') : lift < -25 ? 'transport' : '';
    card.dataset.hint = target ? category(target).name : held ? 'Ready to drag' : '';
    markTarget(target);
    card.style.setProperty('--drag-strength', Math.min(1,Math.max(Math.abs(dx),Math.abs(lift))/100));
  }
  card.addEventListener('pointerdown', event => {
    if (!event.isPrimary || (start && event.pointerId !== start.pointer)) return;
    touch = event.pointerType !== 'mouse';
    if (event.button !== 0 || swipeBusy) return;
    start = {x:event.clientX,y:event.clientY, time:performance.now(), pointer:event.pointerId};
    position = [0,0]; held = false;
    if (touch) holdTimer = setTimeout(() => { held = true; start.time = performance.now(); card.classList.add('dragging'); paint(); }, 250);
    else card.classList.add('dragging');
    card.setPointerCapture(event.pointerId);
  });
  card.addEventListener('pointermove', event => {
    if (!start || event.pointerId !== start.pointer) return;
    position = [event.clientX-start.x,event.clientY-start.y];
    if (touch && !held) {
      const moved = Math.hypot(...position);
      // A finger at rest wobbles a little; more than that is a slow scroll, not a hold.
      if (moved > 4) clearTimeout(holdTimer);
      if (moved < 10) return;
      card.classList.add('dragging');
    }
    if (!frame) frame = requestAnimationFrame(paint);
  });
  function stop() {
    clearTimeout(holdTimer);
    start = null;
    cancelAnimationFrame(frame); frame = 0;
    card.classList.remove('dragging');
  }
  function reset() { card.style.transform = ''; card.dataset.hint = ''; markTarget(''); }
  cancelSwipe = () => { if (start) { stop(); reset(); } };
  function release(event) {
    if (!start || event.pointerId !== start.pointer) return;
    const dx = event.clientX-start.x, dy = event.clientY-start.y;
    const elapsed = Math.max(1,performance.now()-start.time);
    stop();
    const distance = Math.max(Math.abs(dx),Math.abs(dy));
    const commit = distance > Math.min(100,card.clientWidth*.25) || (distance > 40 && distance/elapsed > .65);
    if (event.type !== 'pointercancel' && commit) {
      if ((!touch || held) && dy < 0 && Math.abs(dy) > Math.abs(dx)) { animateClassify('transport',[0,-1]); return; }
      if (Math.abs(dx) > Math.abs(dy)) { animateClassify(dx < 0 ? 'food' : 'shopping',[Math.sign(dx),0]); return; }
    }
    reset();
  }
  card.addEventListener('pointerup', release);
  card.addEventListener('pointercancel', release);
  card.addEventListener('touchmove', event => { if (start && held && event.cancelable) event.preventDefault(); }, {passive:false});
  card.addEventListener('contextmenu', event => { if (touch) event.preventDefault(); });
  card.addEventListener('keydown', event => {
    const chosen = {ArrowLeft:'food', ArrowRight:'shopping', ArrowUp:'transport', ArrowDown:'other'}[event.key];
    if (chosen) { event.preventDefault(); animateClassify(chosen); }
  });
}
// Only the AI panel is redrawn when a reply arrives, so an amount or month being typed is left alone.
function redrawAI(content) {
  const panel = app.querySelector('.ai-recap'), focused = panel.contains(document.activeElement) ? focusedControl() : '';
  const page = document.createElement('template');
  page.innerHTML = content;
  panel.replaceWith(page.content.querySelector('.ai-recap'));
  if (focused) focusOn(focused);
}
function clearRecapErrors() { for (const item of recaps.values()) item.error = ''; }
async function generateRecap() {
  const month = recapMonth, summary = monthSummary(month), before = currentRecap(month);
  if (!apiKey || before.loading || !summary.count) return;
  const request = {...before, loading:true, error:''};
  recaps.set(month,request); render();
  try {
    const response = await fetch('/api/recap', {
      method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({
        provider:aiProvider, key:apiKey, model:apiModel, month,
        totalRupees:summary.total/100, expenseCount:summary.count,
        categories:summary.byCategory.map(cat => ({name:cat.name, rupees:cat.amount/100})),
        dailyRupees:summary.daily.map(amount => amount/100)
      })
    });
    if (!response.headers.get('content-type')?.includes('application/json')) {
      throw new Error('Start the included local server to generate AI recaps. See README.');
    }
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || 'The AI request failed. Please try again.');
    if (!result.text) throw new Error('The model returned no recap. Please try again.');
    request.text = result.text;
  } catch (error) {
    request.error = error instanceof TypeError ? 'Cannot reach the local demo server. See README.' : error.message;
  } finally {
    request.loading = false;
    if (!request.error) announce('Your AI recap is ready.', 'recap', () => view === 'recap' && recapMonth === month && currentRecap(month) === request);
    if (view === 'recap' && recapMonth === month && recaps.get(month) === request) redrawAI(recap());
  }
}
async function generateCoach() {
  const snapshot = weeklySnapshot(), before = currentCoaching(snapshot);
  if (!apiKey || before.loading || !snapshot.current.expenseCount) return;
  const request = coaching = {...before, loading:true, error:''};
  render();
  try {
    const response = await fetch('/api/weekly-coach', {
      method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({provider:aiProvider, key:apiKey, model:apiModel, ...snapshot})
    });
    if (!response.headers.get('content-type')?.includes('application/json'))
      throw new Error('Start the included local server to generate coaching. See README.');
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || 'The AI request failed. Please try again.');
    if (!result.coach?.observation || !result.coach?.comparison || !result.coach?.action)
      throw new Error('The model returned an incomplete review. Please try again.');
    request.result = result.coach;
  } catch (error) {
    request.error = error instanceof TypeError ? 'Cannot reach the local demo server. See README.' : error.message;
  } finally {
    request.loading = false;
    if (!request.error) announce('Your AI coaching is ready.', 'coach', () => view === 'coach' && currentCoaching(weeklySnapshot()) === request);
    if (view === 'coach' && coaching === request) redrawAI(coach());
  }
}
document.addEventListener('click', event => {
  const button = event.target.closest('[data-action]');
  if (!button) return;
  const action = button.dataset.action, id = button.dataset.id;
  if (action === 'navigate') { go(id); clearRecapErrors(); render(); window.scrollTo(0,0); }
  if (action === 'pick-theme') { themeDialog(); refocus('theme',state.theme); }
  if (action === 'theme') {
    state.theme = id; persist(); render();
    if (dialog.open) themeDialog(); else toast('Theme updated.');
    refocus('theme',id);
  }
  if (action === 'draft-theme') { draft.theme = id; render(); }
  if (action === 'filter') { filter = id; render(); document.getElementById('history-results').classList.add('refreshed'); announceResults(); }
  if (action === 'clear-filters') { filter = 'all'; search = ''; render(); announceResults(); }
  if (action === 'setup-back') { keepGoalFields(); welcomeStep = Math.max(0,welcomeStep-1); render(); }
  if (action === 'setup') { draft = newDraft(); welcomeStep = 0; go('welcome'); render(); }
  if (action === 'explore') { state.setup = true; persist(); go('home',true); render(); }
  if (action === 'add-expense') expenseDialog();
  if (action === 'simulate') expenseDialog(null,true);
  if (action === 'edit-expense') {
    const item = state.expenses.find(entry => entry.id === id);
    if (item) expenseDialog(item);
  }
  if (action === 'close-dialog') dialog.close();
  if (action === 'classify') animateClassify(id);
  if (action === 'generate-recap') generateRecap();
  if (action === 'generate-coach') generateCoach();
  if (action === 'clear-key') { apiKey = ''; resetAI(); render(); toast('API key cleared.'); }
  if (action === 'edit-goal') {
    const profile = state.profile;
    showDialog('Edit savings goal', `<label>Goal name<input name="aim" required ${notBlank} maxlength="60" autofocus value="${escapeText(profile.aim)}"></label><div class="form-row"><label><span>Target (₹) ${regionLabel('target')}</span><input name="target" required type="number" min="1" max="${maxRupees}" step="0.01" value="${profile.target/100}"></label><label><span>Saved (₹) ${regionLabel('saved')}</span><input name="saved" required type="number" min="0" max="${maxRupees}" step="0.01" value="${profile.saved/100}"></label></div><div class="form-actions"><button class="primary">Save goal</button></div>`,'goal-form');
  }
  if (action === 'delete-expense') {
    const item = state.expenses.find(entry => entry.id === id);
    if (item) { state.expenses = state.expenses.filter(entry => entry.id !== id); lastAction = {type:'delete',item}; persist(); dialog.close(); render(); toast('Expense deleted.',true); }
    else dialog.close(); // Another tab already deleted it.
  }
  if (action === 'undo' && lastAction) {
    if (lastAction.type === 'classify') { state.expenses = state.expenses.filter(item => item.id !== lastAction.item.id); state.pending.unshift(lastAction.item); }
    if (lastAction.type === 'delete') state.expenses.push(lastAction.item);
    lastAction = null; persist(); render(); toast('Change undone.'); focusOn('[data-page-title]');
  }
});
document.addEventListener('input', event => {
  // Only the results change, so typing keeps its place.
  if (event.target.id === 'history-search') { search = event.target.value; document.getElementById('history-results').innerHTML = historyResults(); announceResults(); }
  if (event.target.form?.id === 'scenario-form') scenarioDraft = event.target.value;
  // Update as soon as the month is complete, so leaving the field never replaces the control being moved to.
  if (event.target.id === 'recap-month') chooseMonth(event.target, false);
});
document.addEventListener('change', event => {
  if (event.target.id === 'ai-provider' && aiProviders[event.target.value]) {
    // A key belongs to one provider, so never carry it over to another.
    aiProvider = event.target.value; apiKey = ''; apiModel = aiProviders[aiProvider].model;
    resetAI(); render();
  }
  // While the field has focus the month may be half typed, so problems are explained on leaving it or on Enter.
  if (event.target.id === 'recap-month') chooseMonth(event.target, !drawing && document.activeElement !== event.target);
});
document.addEventListener('focusout', event => {
  // Focus is still on the field when only the window was left. Redrawing the page is not leaving it either.
  if (!drawing && event.target.id === 'recap-month' && document.activeElement !== event.target) chooseMonth(event.target, true);
});
document.addEventListener('keydown', event => {
  if (event.target.id === 'recap-month' && event.key === 'Enter') chooseMonth(event.target, true);
});
document.addEventListener('submit', event => {
  const form = event.target;
  if (!form.id) return;
  event.preventDefault();
  const data = Object.fromEntries(new FormData(form));
  if (form.id === 'setup-form') {
    if (welcomeStep === 0) { draft.name = data.name.trim(); if (!draft.name) return; }
    if (welcomeStep === 1) {
      if (Number(data.reserve) > Number(data.income)) {
        const field = form.elements.reserve;
        field.setCustomValidity('Keep this at or below your weekly money.'); field.reportValidity();
        form.addEventListener('input', () => field.setCustomValidity(''), {once:true});
        return;
      }
      draft.aim = data.aim.trim(); if (!draft.aim) return;
      ['target','saved','income','reserve'].forEach(field => draft[field] = amountToPaise(data[field]));
    }
    if (welcomeStep < 2) { welcomeStep++; render(); }
    else {
      let kept = 0;
      if (state.demo) {
        // Clear the sample and simulated payments, but keep expenses the person added themselves.
        state.expenses = state.expenses.filter(item => !item.simulated && !/^(e[1-5]|demo-month-\d+)$/.test(item.id));
        state.pending = []; lastAction = null; kept = state.expenses.length;
      }
      state.profile = {name:draft.name, aim:draft.aim, target:draft.target, saved:draft.saved, income:draft.income, reserve:draft.reserve};
      state.theme = draft.theme; state.setup = true; state.demo = false;
      persist(); go('home',true); render(); toast(kept ? `Your budget is ready. ${plural(kept,'expense')} you added ${kept === 1 ? 'was' : 'were'} kept.` : 'Your budget is ready.');
    }
  }
  if (form.id === 'expense-form' || form.id === 'simulate-form') {
    const merchant = data.merchant.trim(), amount = amountToPaise(data.amount);
    if (!merchant || !Number.isSafeInteger(amount) || amount <= 0) return;
    const editId = form.id === 'expense-form' ? dialog.dataset.editId : '';
    const entry = {id:editId || uid(),merchant,amount,date:data.date};
    let message = 'Expense saved.';
    if (form.id === 'simulate-form') {
      state.pending.push({...entry,simulated:true,suggested:suggest(merchant)});
      go('inbox'); message = 'Simulated payment added to inbox.';
    } else {
      entry.category = data.category;
      // Another tab may have deleted the expense during the edit, so add it back.
      if (state.expenses.some(item => item.id === editId)) state.expenses = state.expenses.map(item => item.id === editId ? entry : item);
      else state.expenses.push(entry);
    }
    // Save first, so the message can say if saving failed.
    dialog.close(); persist(); render(); toast(message);
  }
  if (form.id === 'goal-form') {
    state.profile.aim = data.aim.trim() || state.profile.aim;
    state.profile.target = amountToPaise(data.target); state.profile.saved = amountToPaise(data.saved);
    dialog.close(); persist(); render(); toast('Savings goal updated.');
  }
  if (form.id === 'scenario-form') {
    scenario = scenarioDraft = data.cost; render();
    announce([...app.querySelector('.scenario-result').children].map(part => part.textContent).join('. '), 'answer');
  }
  if (form.id === 'api-form') {
    apiKey = data.key.trim() || apiKey;
    apiModel = data.model.trim();
    resetAI(); render(); toast('AI settings applied for this session.');
  }
});
dialog.addEventListener?.('close', () => {
  if (announcements.length) speakSoon();
  if (pageOutdated && !dialog.open) render();
  // The page may have been redrawn while the dialog was open.
  if (dialogOpener && (document.activeElement === document.body || dialog.contains(document.activeElement))) focusOn(dialogOpener);
});
globalThis.addEventListener?.('popstate', event => {
  if (dialog.open) { dialog.close(); try { history.pushState({view}, ''); } catch { /* Not allowed inside some embedded pages. */ } return; }
  view = state.setup ? event.state?.view || 'home' : 'welcome';
  clearRecapErrors(); render(); focusOn('[data-page-title]'); window.scrollTo(0,0);
});
try { history.replaceState({view}, ''); } catch { /* Not allowed inside some embedded pages. */ }
// Another tab saved a change: use it here too, so neither tab overwrites the other.
globalThis.addEventListener?.('storage', event => {
  if (event.key !== key || !event.newValue) return;
  state = readState(); lastAction = null;
  if (view === 'welcome') return;
  if (dialog.open) pageOutdated = true; else render();
});
document.addEventListener('visibilitychange', () => {
  if (document.visibilityState !== 'visible') return;
  const today = dateKey(new Date());
  if (today !== shownDay && view !== 'welcome' && !dialog.open) {
    // The app stayed open into a new day: refresh dates, and the month if it was the current one.
    if (recapMonth === shownDay.slice(0,7)) recapMonth = today.slice(0,7);
    render();
  }
  if ((jarStart !== null && Date.now() - jarStart < jarTime)) return;
  jarStart = null;
  if (view === 'home' && !dialog.open) render();
});
render();
// Load regional styling even when an older demo document is cached.
if (typeof document.querySelector === 'function' && document.head && !document.querySelector('link[href^="kerala.css"]')) {
  const regionalStyles = document.createElement('link');
  regionalStyles.rel = 'stylesheet';
  regionalStyles.href = 'kerala.css?v=2';
  document.head.appendChild(regionalStyles);
}
