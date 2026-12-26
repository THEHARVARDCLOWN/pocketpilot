// Check every page, theme and size in a real browser. Run from the repository root: node work/check_ui.mjs
// The screen checks and the behaviour checks run side by side in separate browsers.
import {spawn} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {openBrowser, wait} from './browser.mjs';

const part = process.argv[2];
if (!part) {
  const codes = await Promise.all(['screens', 'behaviour'].map(name => new Promise(done => spawn(process.execPath, [fileURLToPath(import.meta.url), name], {stdio:'inherit'}).on('exit', done))));
  process.exit(codes.some(Boolean) ? 1 : 0);
}

const browser = await openBrowser({'/':'outputs/pocketpilot-web', '/android/':'outputs/pocketpilot-android/app/src/main/assets/www'});
const {run, open, press, size, motion, errors} = browser;
let failed = 0;
const check = (name, problems) => {
  const list = Array.isArray(problems) ? problems : problems ? [] : ['failed'];
  if (list.length) failed++;
  console.log((list.length ? 'FAIL ' : 'ok   ') + name + (list.length ? ` (${list.length})\n       ` + list.slice(0, 14).join('\n       ') : ''));
};
// The same problem in several themes or pages is one line, with the places it was seen.
const grouped = found => {
  const places = new Map();
  for (const item of found) { const at = item.indexOf(': '), [where, what] = at < 0 ? ['', item] : [item.slice(0, at), item.slice(at + 2)]; places.set(what, [...(places.get(what) || []), where]); }
  return [...places].map(([what, where]) => `${what}  [${where.length > 3 ? where.slice(0, 2).join(', ') + ` and ${where.length - 2} more` : where.join(', ')}]`);
};
const fresh = (extra = '') => run(`const s = seed(); s.setup = true; s.demo = false; ${extra}; localStorage.setItem(key, JSON.stringify(s));`);

// Runs in the page: everything wrong with the current screen.
const inspect = `const inspect = where => {
  const found = [], add = text => found.push(where + ': ' + text), visible = el => el.getClientRects().length && getComputedStyle(el).visibility !== 'hidden';
  const label = el => (el.textContent.trim().replace(/\\s+/g, ' ').slice(0, 34) || el.className || el.tagName);
  if (document.documentElement.scrollWidth > innerWidth) add('scrolls sideways by ' + (document.documentElement.scrollWidth - innerWidth));
  const root = dialog.open ? dialog : document;
  for (const el of root.querySelectorAll('button,a,input,select,[tabindex]')) {
    if (!visible(el)) continue;
    const name = el.getAttribute('aria-label') || el.labels?.[0]?.textContent.trim() || (el.matches('button,a,[tabindex]') && el.textContent.trim());
    if (!name) add('no name on ' + el.outerHTML.slice(0, 60));
    const box = el.getBoundingClientRect();
    if (box.width < 24 || box.height < 24) add('small target ' + Math.round(box.width) + 'x' + Math.round(box.height) + ' ' + label(el));
  }
  const ids = [...document.querySelectorAll('[id]')].map(el => el.id), twice = ids.filter((id, i) => ids.indexOf(id) !== i);
  if (twice.length) add('repeated ids ' + [...new Set(twice)]);
  if (!dialog.open) {
    const levels = [...document.querySelectorAll('h1,h2,h3,h4')].filter(visible).map(el => +el.tagName[1]);
    if (levels.filter(level => level === 1).length !== 1) add('h1 count ' + levels.filter(level => level === 1).length);
    levels.forEach((level, i) => { if (i && level > levels[i-1] + 1) add('heading skips to h' + level); });
  }
  const rgb = text => { const n = text.match(/[\\d.]+/g).map(Number); return /srgb/.test(text) ? [n[0]*255, n[1]*255, n[2]*255, n[3] ?? 1] : [n[0], n[1], n[2], n[3] ?? 1]; };
  const lum = c => { const f = v => { v /= 255; return v <= .03928 ? v/12.92 : ((v+.055)/1.055)**2.4; }; return .2126*f(c[0]) + .7152*f(c[1]) + .0722*f(c[2]); };
  const over = (top, base) => [0,1,2].map(i => top[i]*top[3] + base[i]*(1-top[3])).concat(1);
  const texts = document.createTreeWalker(root === document ? document.body : root, NodeFilter.SHOW_TEXT);
  for (let node; node = texts.nextNode();) {
    const el = node.parentElement;
    if (!node.nodeValue.trim() || !visible(el) || el.closest('svg,option,script,style,[disabled]')) continue;
    const layers = []; let solid = false, skip = false, fade = 1;
    for (let up = el; up; up = up.parentElement) {
      const style = getComputedStyle(up); fade *= +style.opacity;
      const gradient = style.backgroundImage.match(/^linear-gradient\\(.*?((?:rgb|color)[^)]*\\))/);
      if (gradient) { layers.push(rgb(gradient[1])); solid = true; break; }
      const colour = rgb(style.backgroundColor); if (colour[3]) layers.push(colour);
      if (colour[3] === 1) { solid = true; break; }
    }
    const back = layers.reverse().reduce((base, layer) => over(layer, base), [255,255,255,1]);
    const style = getComputedStyle(el), ink = rgb(style.color); ink[3] *= fade;
    const [a, b] = [lum(over(ink, back)), lum(back)].sort((x, y) => y - x), ratio = (a+.05)/(b+.05), px = parseFloat(style.fontSize);
    if (ratio < (px >= 24 || px >= 18.6 && +style.fontWeight >= 700 ? 3 : 4.5)) add('contrast ' + ratio.toFixed(2) + ' "' + label(el) + '" ' + px + 'px');
    if (px < 11) add('text ' + px + 'px "' + label(el) + '"');
    const box = el.getBoundingClientRect();
    if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).overflow === 'hidden' && getComputedStyle(el).textOverflow !== 'ellipsis' && el.clientWidth) add('cut off "' + label(el) + '"');
  }
  for (const field of root.querySelectorAll('input,select')) {
    if (!visible(field)) continue;
    let up = field.parentElement; while (up && rgb(getComputedStyle(up).backgroundColor)[3] < 1) up = up.parentElement;
    const [a, b] = [lum(rgb(getComputedStyle(field).borderTopColor)), lum(rgb(getComputedStyle(up || document.body).backgroundColor))].sort((x, y) => y - x);
    if ((a+.05)/(b+.05) < 3) add('faint edge ' + ((a+.05)/(b+.05)).toFixed(2) + ' on ' + (field.name || field.id));
  }
  for (const text of root.querySelectorAll('.monthly-chart text,.bar-chart text')) {
    const px = parseFloat(getComputedStyle(text).fontSize) * text.getScreenCTM().a;
    if (px < 10) add('chart label ' + px.toFixed(1) + 'px');
  }
  return found;
};`;
const pages = ['home', 'inbox', 'coach', 'recap', 'history', 'settings'];

try {
  await motion('reduce'); await size(390, 844, 1); await open('/');
  if (part === 'screens') {
  for (const [width, height] of [[320, 640], [390, 844], [820, 1000], [1280, 800]]) {
    await size(width, height, 1);
    check(`${width}px: 7 themes, 6 pages, empty and filled`, grouped(await run(`${inspect} const all = [];
      for (const theme of Object.keys(themes)) for (const full of [true, false]) for (const page of ${JSON.stringify(pages)}) {
        state = seed(); state.setup = true; state.theme = theme; state.demo = full; state.demoMonthHistory = true;
        if (full) state.pending = [{id:'p', merchant:'Campus Canteen', amount:8500, date:dateKey(new Date()), suggested:'food'}]; else state.expenses = [];
        view = page; render(); await document.fonts.ready; all.push(...inspect(theme + '/' + page + (full ? '' : '/empty')));
      } return [...new Set(all)];`)));
    check(`${width}px: setup and dialogs`, grouped(await run(`${inspect} const all = [];
      for (const theme of Object.keys(themes)) {
        state = seed(); state.theme = theme; view = 'welcome'; draft.theme = theme;
        for (welcomeStep = 0; welcomeStep < 3; welcomeStep++) { render(); all.push(...inspect(theme + '/setup ' + (welcomeStep + 1))); }
        welcomeStep = 0; state.setup = true; view = 'home'; render();
        for (const [name, show] of Object.entries({expense:() => expenseDialog(), edit:() => expenseDialog(state.expenses[0]), simulate:() => expenseDialog(null, true),
          goal:() => document.querySelector('[data-action=edit-goal]').click(), themes:() => themeDialog()})) {
          show(); if (!dialog.getAttribute('aria-label') && !dialog.getAttribute('aria-labelledby')) all.push(name + ' dialog has no name');
          const box = dialog.getBoundingClientRect(); if (box.right > innerWidth || box.left < 0) all.push(name + ' dialog is off screen');
          all.push(...inspect(theme + '/' + name + ' dialog')); dialog.close();
        }
      } return [...new Set(all)];`)));
  }

  for (const width of [320, 390, 900, 1280]) {
    await size(width, 800, 1);
    check(`${width}px: long names and large amounts`, grouped(await run(`${inspect} const all = [];
      for (const theme of Object.keys(themes)) for (const page of ${JSON.stringify(pages)}) {
        state = seed(); state.setup = true; state.theme = theme; Object.assign(state.profile, {name:'Venkatanarasimharajuvaripetaaaaaaaaaaaa', aim:'Supercalifragilisticexpialidocious headphones', income:999999999, target:987654321, saved:912345678});
        state.expenses.forEach(item => Object.assign(item, {merchant:'Sriramakrishnavenkateswaraprovisionstoresandgeneralmerchants', amount:123456789})); state.pending = [{...state.expenses[0], suggested:'food'}];
        view = page; render(); all.push(...inspect(theme + '/' + page));
      } return [...new Set(all)];`)));
  }

  } else {
  // Keyboard focus
  await size(1280, 800, 1); await fresh(); await open('/');
  const focus = () => run(`const el = document.activeElement; return el === document.body ? 'body' : (el.dataset.action || '') + ':' + (el.dataset.id || el.id || el.tagName)`);
  const click = selector => run(`const el = document.querySelector('${selector}'); el.focus(); el.click();`);
  const lost = [];
  const kept = async name => { await wait(60); if (await focus() === 'body') lost.push(name); };
  await click('.side-nav [data-id=history]'); await kept('after changing page');
  await click('[data-action=add-expense]'); await run(`document.querySelector('[name=merchant]').value = 'Test'; document.querySelector('[name=amount]').value = 20; document.querySelector('#expense-form').requestSubmit();`); await kept('after saving an expense');
  await click('[data-action=edit-expense]'); await run(`document.querySelector('[data-action=delete-expense]').click()`); await kept('after deleting an expense');
  await click('.side-nav [data-id=home]'); await click('[data-action=edit-goal]'); await run(`document.querySelector('#goal-form').requestSubmit()`); await kept('after saving the goal');
  await click('.side-nav [data-id=coach]'); await run(`const f = document.querySelector('#scenario-form input'); f.focus(); f.value = 100; f.form.requestSubmit();`); await kept('after checking a purchase');
  await click('.side-nav [data-id=recap]'); await run(`const f = document.querySelector('#recap-month'); f.focus(); f.dispatchEvent(new Event('change', {bubbles:true}));`); await kept('after choosing a month');
  await click('.side-nav [data-id=inbox]'); await click('[data-action=simulate]'); await run(`document.querySelector('#simulate-form').requestSubmit()`); await kept('after simulating a payment');
  await click('[data-action=classify]'); await kept('after sorting a payment');
  await click('#toast button'); await kept('after undo');
  check('keyboard focus is kept', lost);
  await run(`view = 'home'; render(); document.querySelector('[data-action=add-expense]').click()`); await press('Escape');
  check('Escape closes a dialog', await run('return !dialog.open'));

  // Page changes, Back and titles
  await fresh(); await open('/');
  const titles = []; for (const page of pages) { await run(`document.querySelector('[data-action=navigate][data-id=${page}]').click()`); titles.push(await run('return document.title')); }
  check('each page has its own title', new Set(titles).size === pages.length);
  await run(`document.querySelector('[data-id=history]').click(); document.querySelector('[data-id=coach]').click(); setTimeout(() => history.back(), 20)`); await wait(400);
  check('Back returns to the previous page', await run(`return typeof view !== 'undefined' && view === 'history'`).catch(() => false));

  // Damaged or hostile saved data
  const damaged = {
    'unknown theme':`s.theme = 'gone'`, 'missing theme':`delete s.theme`, 'missing name':`delete s.profile.name`, 'unknown category':`s.expenses[0].category = 'gone'`,
    'expense without a date':`delete s.expenses[0].date`, 'broken amount':`s.expenses[0].amount = 'abc'`, 'empty expense':`s.expenses.push(null)`,
    'broken goal':`s.profile.target = null; s.profile.saved = 'x'`, 'unknown suggestion':`s.pending = [{id:'p', merchant:'x', amount:100, date:'2026-12-24', suggested:'gone'}]`,
    'script text':`const x = '"><img src=x onerror="window.hacked=1">'; s.profile.name = s.profile.aim = x; s.expenses[0] = {id:x, merchant:x, amount:100, category:'food', date:x}; s.expenses[1].category = x; s.expenses[2].amount = x; s.pending = [{id:x, merchant:x, amount:100, date:x, suggested:x}]`
  };
  const broken = [];
  for (const [name, change] of Object.entries(damaged)) {
    await open('/'); errors.length = 0; await fresh(change); await open('/');
    const result = await run(`const bad = []; for (const page of ${JSON.stringify(pages)}) { try { view = page; render(); const text = document.querySelector('.main-content').innerText; if (/NaN|undefined|Invalid Date/.test(text)) bad.push(page + ' shows ' + text.match(/.{0,20}(NaN|undefined|Invalid Date).{0,12}/)[0].replace(/\\s+/g, ' ')); } catch (error) { bad.push(page + ' crashes: ' + error.message); } } await new Promise(r => setTimeout(r, 60)); if (window.hacked) bad.push('SCRIPT RAN'); return bad;`).catch(error => [String(error.message).split('\n')[0]]);
    if (errors.length) result.push('error on opening: ' + errors[0].split('\n')[0]);
    if (result.length) broken.push(name + ' -> ' + result.join('; '));
  }
  await run(`const s = seed(); s.setup = true; s.expenses[0].amount = 'abc'; localStorage.removeItem(key + '-damaged'); localStorage.setItem(key, JSON.stringify(s));`); await open('/');
  if (!await run(`return localStorage.getItem(key + '-damaged')?.includes('abc') && state.expenses.length >= 4`)) broken.push('the unreadable original was not kept');
  check('damaged saved data is survived', broken);

  await run('localStorage.clear()'); await open('/');
  check('setup starts empty and keeps typing after Back', await run(`const q = s => document.querySelector(s), bad = [];
    q('[name=name]').value = 'Meera'; q('#setup-form').requestSubmit();
    if (q('[name=target]').value || q('[name=income]').value) bad.push('sample amounts are filled in');
    q('[name=target]').value = 900; q('[data-action=setup-back]').click(); q('#setup-form').requestSubmit(); if (q('[name=target]').value !== '900') bad.push('the goal was lost');
    q('[name=aim]').value = 'Bicycle'; q('[name=income]').value = 1000; q('[name=reserve]').value = 2000; q('#setup-form').requestSubmit();
    if (!q('[name=reserve]').validationMessage) bad.push('a reserve above the income is accepted');
    q('[name=reserve]').value = 200; q('[name=reserve]').dispatchEvent(new Event('input', {bubbles:true})); q('#setup-form').requestSubmit(); q('#setup-form').requestSubmit();
    if (view !== 'home' || state.demo || state.profile.name !== 'Meera' || state.profile.target !== 90000 || state.expenses.length) bad.push('the budget was not saved: ' + JSON.stringify(state.profile));
    return bad;`));

  await run('localStorage.clear()'); await open('/');
  check('setup clears the sample but keeps added expenses', await run(`const bad = [], q = s => document.querySelector(s); q('[data-action=explore]').click();
    expenseDialog(); q('[name=merchant]').value = 'My lunch'; q('[name=amount]').value = 60; q('#expense-form').requestSubmit();
    expenseDialog(null, true); q('#simulate-form').requestSubmit(); classify('food');
    expenseDialog(null, true); q('#simulate-form').requestSubmit();
    q('.side-nav [data-id=home]').click(); q('[data-action=setup]').click(); q('[name=name]').value = 'Meera'; q('#setup-form').requestSubmit();
    for (const [name, value] of Object.entries({aim:'Bicycle', target:900, income:1000, reserve:200})) q('[name=' + name + ']').value = value;
    q('#setup-form').requestSubmit(); q('#setup-form').requestSubmit();
    const saved = JSON.parse(localStorage.getItem(key));
    if (saved.expenses.map(item => item.merchant).join() !== 'My lunch' || saved.pending.length) bad.push('left: ' + JSON.stringify([saved.expenses, saved.pending]));
    if (!q('#toast').textContent.includes('1 expense you added was kept')) bad.push('message: ' + q('#toast').textContent);
    return bad;`));

  // Forms refuse values that would spoil the budget
  await fresh(); await open('/'); errors.length = 0;
  check('forms refuse impossible values', await run(`const bad = [], q = s => document.querySelector(s), future = new Date(); future.setDate(future.getDate() + 40);
    const attempt = (open, form, values) => { open(); for (const [name, value] of Object.entries(values)) q(form + ' [name=' + name + ']').value = value; q(form).requestSubmit(); if (dialog.open) dialog.close(); };
    let before = state.expenses.length; attempt(() => expenseDialog(), '#expense-form', {merchant:'Future', amount:'10', date:dateKey(future)}); if (state.expenses.length !== before) bad.push('an expense 40 days ahead was saved');
    before = state.expenses.length; attempt(() => expenseDialog(), '#expense-form', {merchant:'Huge', amount:'99999999999999', date:dateKey(new Date())}); if (state.expenses.length !== before) bad.push('a 99,999,999,999,999 rupee expense was saved');
    attempt(() => q('[data-action=edit-goal]').click(), '#goal-form', {target:'1e300', saved:'5'}); if (!Number.isSafeInteger(state.profile.target)) bad.push('goal target became ' + state.profile.target);
    return bad;`));

  await fresh(); await open('/');
  check('saving problems and other tabs are handled', await run(`const bad = [], q = s => document.querySelector(s), message = () => q('#toast').textContent, real = Storage.prototype.setItem;
    Storage.prototype.setItem = () => { throw new Error('full'); };
    q('[data-action=edit-goal]').click(); q('#goal-form').requestSubmit(); if (!message().includes('could not be saved')) bad.push('a failed save says: ' + message());
    Storage.prototype.setItem = real; persist(); toast('Saved.'); if (message() !== 'Saved.') bad.push('the warning stays after saving works again');
    const other = JSON.parse(localStorage.getItem(key)); other.expenses.push({id:'other-tab', merchant:'Other tab', amount:100, category:'food', date:dateKey(new Date())});
    localStorage.setItem(key, JSON.stringify(other)); window.dispatchEvent(new StorageEvent('storage', {key, newValue:JSON.stringify(other)})); persist();
    if (!JSON.parse(localStorage.getItem(key)).expenses.some(item => item.id === 'other-tab')) bad.push('an expense from another tab was overwritten');
    return bad;`));
  check('AI buttons show progress, explain errors and keep focus', await run(`const bad = [], real = window.fetch; apiKey = 'test';
    for (const [page, make] of [['recap', generateRecap], ['coach', generateCoach]]) {
      window.fetch = () => new Promise((done, fail) => setTimeout(() => fail(new TypeError('offline')), 30)); view = page; render();
      const button = () => document.querySelector('[data-action^=generate]'); button().focus(); const waiting = make();
      if (!button().textContent.includes('Generating') || document.activeElement !== button()) bad.push(page + ' loses focus while loading'); await waiting;
      if (!document.querySelector('[role=alert]') || document.activeElement !== button()) bad.push(page + ' does not explain the error or loses focus');
    } window.fetch = real; apiKey = ''; return bad;`));

  // AI text belongs to its month and figures. Replies are given by hand here, and nothing is sent.
  await fresh(); await open('/');
  check('AI text stays with its month, figures and key', await run(`const bad = [], real = window.fetch, asked = [], q = s => document.querySelector(s), shows = text => q('.ai-recap').textContent.includes(text), pause = () => new Promise(done => setTimeout(done, 20));
    window.fetch = () => new Promise(done => asked.push(result => { done({ok:true, headers:{get:() => 'application/json'}, json:async () => result}); return pause(); }));
    const words = {coach:{observation:'AI-WEEK', comparison:'b', action:'c'}}, past = new Date(); past.setDate(0); const last = dateKey(past), now = recapMonth;
    state.expenses.push({id:'last', merchant:'Last', amount:5000, category:'food', date:last}); apiKey = 'test'; view = 'coach'; render();
    q('[data-action=generate-coach]').click(); q('[data-action=generate-coach]').click(); if (asked.length !== 1) bad.push('two clicks ask ' + asked.length + ' times');
    const field = q('[name=cost]'); field.focus(); field.value = '12'; field.dispatchEvent(new Event('input', {bubbles:true})); await asked[0](words);
    if (q('[name=cost]') !== field || document.activeElement !== field || field.value !== '12') bad.push('a reply disturbs the purchase being typed');
    render(); if (q('[name=cost]').value !== '12') bad.push('the purchase is lost when the page is redrawn');
    state.theme = 'punjab'; persist(); render(); if (!shows('AI-WEEK')) bad.push('a theme change removes the text');
    const item = state.expenses.shift(); persist(); render(); if (shows('AI-WEEK')) bad.push('the text stays after the figures change');
    state.expenses.unshift(item); persist(); render(); if (!shows('AI-WEEK')) bad.push('the text does not return with its figures');
    view = 'recap'; render(); q('[data-action=generate-recap]').click(); recapMonth = last.slice(0, 7); render(); q('[data-action=generate-recap]').click(); if (asked.length !== 3) bad.push('two months cannot be asked for at once');
    await asked[1]?.({text:'AI-NOW'}); if (shows('AI-NOW')) bad.push('one month shows the text of another'); recapMonth = now; render(); if (!shows('AI-NOW')) bad.push('the first month has no text');
    view = 'settings'; render(); q('[data-action=clear-key]').click(); apiKey = 'new'; await asked[2]?.({text:'AI-OLD'}); view = 'recap'; recapMonth = last.slice(0, 7); render(); if (shows('AI-OLD')) bad.push('a reply for a cleared key is shown');
    recapMonth = now; apiKey = ''; window.fetch = real; return bad;`));

  await fresh(); await open('/');
  check('each action is announced once', await run(`const bad = [], q = s => document.querySelector(s), box = q('#announcer'), heard = []; if (!box) return ['there is no announcer'];
    new MutationObserver(() => { if (box.textContent) heard.push(box.textContent); }).observe(box, {childList:true, characterData:true, subtree:true});
    const says = async (name, wanted, act) => { heard.length = 0; act(); for (let i = 0; i < 80 && !heard.length; i++) await new Promise(done => setTimeout(done, 25)); await new Promise(done => setTimeout(done, 80)); if (heard.length !== 1 || !heard[0].startsWith(wanted)) bad.push(name + ' says ' + JSON.stringify(heard)); };
    const save = () => { expenseDialog(); q('[name=merchant]').value = 'Tea'; q('[name=amount]').value = 5; q('#expense-form').requestSubmit(); };
    await says('saving', 'Expense saved.', save);
    await says('deleting', 'Expense deleted. Undo is available.', () => { view = 'history'; render(); q('[data-action=edit-expense]').click(); q('[data-action=delete-expense]').click(); });
    await says('searching', '1 expense', () => { for (const text of ['m', 'metro']) { q('#history-search').value = text; q('#history-search').dispatchEvent(new Event('input', {bubbles:true})); } });
    await says('checking a purchase', 'Within your allowance. After ₹10,', () => { view = 'coach'; render(); q('[name=cost]').value = 10; q('#scenario-form').requestSubmit(); });
    const real = Storage.prototype.setItem; Storage.prototype.setItem = () => { throw new Error('full'); }; await says('a failed save', 'Changes could not be saved', save); Storage.prototype.setItem = real;
    if (q('#announcer') !== box) bad.push('the announcer was redrawn'); return bad;`));

  await motion('no-preference'); await fresh(); await open('/');
  // Pages slide in from the side they are on, and end exactly in place.
  const slides = await run(`const bad = [], pause = ms => new Promise(done => setTimeout(done, ms)), first = () => document.querySelector('.main-content > *'), at = () => new DOMMatrix(getComputedStyle(first()).transform).e;
    for (const theme of ['tamil', 'kerala', 'neutral']) { state = seed(); state.setup = true; state.theme = theme; view = 'home'; render(); await pause(700);
      for (const [id, side] of [['recap', 1], ['inbox', -1]]) {
        document.querySelector('[data-action=navigate][data-id=' + id + ']').click(); const moving = first().getAnimations()[0], where = theme + ' to ' + id + ': ';
        if (!moving) { bad.push(where + 'does not move'); continue; }
        moving.pause(); moving.currentTime = 0; if (Math.sign(at()) !== side) bad.push(where + 'starts at ' + at()); if (document.documentElement.scrollWidth > innerWidth) bad.push(where + 'scrolls sideways');
        moving.finish(); if (at() || getComputedStyle(first()).opacity !== '1') bad.push(where + 'ends out of place'); await pause(700);
      } }
    expenseDialog(); await pause(500); const box = dialog.getBoundingClientRect(); if (getComputedStyle(dialog).opacity !== '1' || box.bottom > innerHeight) bad.push('the dialog is not fully shown');
    dialog.close(); await pause(500); if (getComputedStyle(dialog).display !== 'none') bad.push('the closed dialog stays on screen');
    toast('Hello'); await pause(500); const note = document.getElementById('toast'); if (getComputedStyle(note).opacity !== '1') bad.push('the message is not shown');
    note.classList.remove('visible'); await pause(500); if (getComputedStyle(note).display !== 'none') bad.push('the message stays on screen'); return bad;`);
  await motion('reduce'); slides.push(...await run(`document.querySelector('[data-action=navigate][data-id=home]').click(); return document.querySelector('.main-content').getAnimations({subtree:true}).length ? ['moves although less motion was asked for'] : [];`));
  check('pages, dialogs and messages slide smoothly into place', slides);
  const crowded = [];
  for (const width of [320, 390, 761, 961, 1051, 1280]) { await size(width, 800, 1); crowded.push(...await run(`const bad = []; for (const rupees of [675, 1500, 15000, 999999]) { state = seed(); state.setup = true; view = 'home'; state.expenses = weekInfo().days.map((date, i) => ({id:'d' + i, merchant:'Shop', amount:rupees * 100, category:'food', date})); render();
    const boxes = [...document.querySelectorAll('.bar-value')].map(el => el.getBoundingClientRect()); if (boxes.some((box, i) => i && box.left < boxes[i - 1].right - 1)) bad.push('${width}px: amounts of ' + rupees + ' overlap'); } return bad;`)); }
  check('amounts on the weekly chart do not overlap', crowded); await size(390, 844, 1);
  await motion('no-preference'); await fresh(); await open('/');
  check('the payment on the card is the one sorted', await run(`const pay = id => ({id, merchant:id, amount:100, date:dateKey(new Date()), suggested:'food'}); state.expenses = []; state.pending = ['a', 'b'].map(pay); view = 'inbox'; render();
    animateClassify('shopping'); state.pending.unshift(pay('new')); render(); for (let i = 0; i < 80 && swipeBusy; i++) await new Promise(done => setTimeout(done, 25));
    const got = state.expenses.map(item => item.id + ':' + item.category).join() + '|' + state.pending.map(item => item.id).join(); return got === 'a:shopping|new,b' ? [] : [got];`));
  check('the characters move, then stop within 5 seconds', await run(`const bad = [], box = document.createElement('div'); document.body.append(box);
    for (const theme of Object.keys(themes).filter(id => themes[id].look === 'folk')) for (const file of [sticker(theme, 'goal'), 'assets/' + theme + '/town/welcome.svg']) {
      box.innerHTML = await (await fetch(file)).text(); const ends = box.getAnimations({subtree:true}).map(item => item.effect.getComputedTiming().endTime); if (!ends.length || Math.max(...ends) > 5000) bad.push(file + ' ends at ' + ends);
    } box.remove(); return bad;`));
  await motion('reduce');

  // The Android page, with a stand-in for the phone
  const {identifier} = await browser.send('Page.addScriptToEvaluateOnNewDocument', {source:`window.incoming = []; window.PocketPilotAndroid = {hasNotificationAccess:() => true, captureEnabled:() => true, pendingPayments:() => JSON.stringify(incoming), acknowledgePayments:() => { incoming = []; }};`});
  await fresh(`s.pending = ['upi-1', 'upi-2'].map(id => ({id, merchant:id, amount:100, date:dateKey(new Date()), suggested:'food'}))`); await open('/android/');
  check('Android keeps Undo, focus and setup fields', await run(`const bad = [], q = s => document.querySelector(s), first = () => state.pending.map(item => item.id).join(), message = () => q('#toast').textContent, review = () => q('[onclick^=editIncoming]');
    view = 'inbox'; render(); review().focus(); review().click(); discardIncoming(); if (first() !== 'upi-2' || document.activeElement !== review()) bad.push('discarding leaves ' + first() + ' and focus on ' + document.activeElement.tagName);
    incoming = [{id:'upi-3', merchant:'c', amount:100, date:dateKey(new Date())}]; syncPayments(); if (first() !== 'upi-2,upi-3' || !q('#toast [data-action=undo]')) bad.push('an arriving payment takes Undo away'); else q('#toast button').click();
    if (first() !== 'upi-1,upi-2,upi-3') bad.push('Undo leaves ' + first()); q('#toast').classList.remove('visible'); for (let i = 0; i < 60 && !message().includes('added'); i++) await new Promise(done => setTimeout(done, 25)); if (!message().includes('Payment added')) bad.push('the arrival is never reported');
    draft = newDraft(); view = 'welcome'; welcomeStep = 1; render(); q('[name=aim]').value = 'Bicycle'; pocketPilotBack(); welcomeStep = 1; render(); if (q('[name=aim]').value !== 'Bicycle') bad.push('Back loses the goal'); return bad;`));
  await browser.send('Page.removeScriptToEvaluateOnNewDocument', {identifier});

  await fresh(); await open('/');
  check('recap refuses months that make no sense', await run(`const bad = []; view = 'recap'; const now = dateKey(new Date()).slice(0, 7);
    for (const value of ['2099-05', 'hello', '2026-13', '']) { recapMonth = now; render(); const field = document.querySelector('#recap-month'); field.type = 'text'; field.value = value; field.dispatchEvent(new Event('change', {bubbles:true})); if (recapMonth !== now) bad.push('"' + value + '" was accepted'); }
    return bad;`));
  check('dates refresh when the app stays open overnight', await run(`const bad = [], Real = Date, at = time => { globalThis.Date = class extends Real { constructor(...a) { super(...(a.length ? a : [time])); } static now() { return time; } }; };
    at(new Real(2026, 11, 27, 22).getTime()); recapMonth = '2026-12'; view = 'home'; render(); if (!document.querySelector('.balance-content p').textContent.includes('1 day left')) bad.push('Sunday says ' + document.querySelector('.balance-content p').textContent);
    state.expenses = [{id:'q', merchant:'x', amount:100, category:'food', date:'2026-12-27'}]; view = 'history'; render(); at(new Real(2027, 0, 1, 9).getTime()); document.dispatchEvent(new Event('visibilitychange'));
    if (document.querySelector('.day-group h3').textContent.includes('Today')) bad.push('an old expense still says Today'); if (recapMonth !== '2027-01') bad.push('recap month stays at ' + recapMonth);
    globalThis.Date = Real; return bad;`));
  // Dates and the recap month, typed with real keys
  await fresh(`s.expenses = [{id:'old', merchant:'Old', amount:100, category:'food', date:'0025-12-20'}, {id:'may', merchant:'May', amount:12345, category:'food', date:'2025-05-14'}, {id:'next', merchant:'Next', amount:5000, category:'food', date:'2026-05-03'}]`); await open('/');
  check('two-digit years are refused but can be corrected', await run(`const bad = [], q = s => document.querySelector(s), old = () => state.expenses.find(item => item.id === 'old'), count = state.expenses.length;
    if (!old()) return ['a stored year 0025 was lost on reload'];
    expenseDialog(); q('[name=merchant]').value = 'New'; q('[name=amount]').value = 20; q('[name=date]').value = '0025-12-20'; q('#expense-form').requestSubmit();
    if (!dialog.open || state.expenses.length !== count || !q('[name=date]').validationMessage) bad.push('a new expense in the year 0025 was saved'); dialog.close();
    expenseDialog(old()); if (!q('#expense-form').checkValidity()) bad.push('the stored expense cannot be edited'); q('[name=date]').value = '2025-12-20'; q('#expense-form').requestSubmit();
    if (dialog.open || old()?.date !== '2025-12-20') bad.push('the stored date was not corrected'); return bad;`));

  const typeText = async text => { for (const letter of text) await browser.send('Input.dispatchKeyEvent', {type:'char', text:letter}); };
  const month = () => run(`const text = s => document.querySelector(s)?.textContent || ''; return [document.querySelector('#recap-month').value, recapMonth, text('.recap-overview strong'), document.querySelector('.monthly-chart')?.getAttribute('aria-label').includes('May 2025'), text('.generated-recap').includes('123.45'), document.activeElement.id, text('#toast')].join('|')`);
  const months = [], expect = async (name, wanted) => { const shown = await month(); if (shown !== wanted) months.push(`${name}: ${shown}`); };
  const may = '2025-05|2025-05|₹123.45|true|true|recap-month|', advice = 'Choose this month or an earlier one, such as 2026-05.';
  await run(`recapMonth = '2026-05'; view = 'recap'; render(); document.querySelector('#toast').textContent = ''; document.querySelector('#recap-month').focus();`);
  await press('ArrowRight'); await typeText('2025'); await expect('typing a year', may);
  await press('ArrowLeft'); await press('ArrowRight'); await typeText('20'); if ((await month()).includes('Choose')) months.push('a half-typed year is explained too early');
  await press('Enter'); await expect('Enter on a bad year', may + advice);
  await run(`const field = document.querySelector('#recap-month'); document.querySelector('#toast').textContent = ''; field.type = 'text'; field.focus(); field.select();`);
  await typeText('2025-1'); if ((await month()).includes('Choose')) months.push('a half-typed text month is explained too early');
  await run(`document.querySelector('#recap-month').blur()`); await expect('leaving a bad text month', may.replace('recap-month', '') + advice);
  // Leaving straight after typing must not replace the button being moved to.
  await run(`apiKey = 'test'; window.fetch = () => { window.asked = (window.asked || 0) + 1; return new Promise(() => {}); };`);
  for (const way of ['Tab', 'a click']) {
    await run(`recapMonth = '2026-05'; render(); const field = document.querySelector('#recap-month'); field.type = 'text'; field.focus(); field.select();`); await typeText('2025-05');
    if (way === 'Tab') await press('Tab');
    else {
      const [x, y] = await run(`const button = document.querySelector('[data-action=generate-recap]'); button.scrollIntoView({block:'center'}); const box = button.getBoundingClientRect(); return [box.x + box.width / 2, box.y + box.height / 2];`);
      for (const type of ['mousePressed', 'mouseReleased']) await browser.send('Input.dispatchMouseEvent', {type, x, y, button:'left', clickCount:1});
    }
    if (await focus() !== 'generate-recap:BUTTON' || !await run(`return recapMonth === '2025-05' && (window.asked || 0) === ${way === 'Tab' ? 0 : 1}`)) months.push(`after typing a text month, ${way} ends on ` + await focus());
  }
  check('the recap month can be typed', months);

  // Another tab deletes expenses while a dialog is open here
  const elsewhere = id => run(`const other = JSON.parse(localStorage.getItem(key)); other.expenses = other.expenses.filter(item => item.id !== '${id}'); localStorage.setItem(key, JSON.stringify(other)); window.dispatchEvent(new StorageEvent('storage', {key, newValue:JSON.stringify(other)}));`);
  const edit = id => run(`const row = document.querySelector('[data-action=edit-expense][data-id=${id}]'); row.focus(); row.click();`);
  const tabs = []; await fresh(); await open('/'); await run(`view = 'history'; render();`);
  await edit('e1'); await elsewhere('e2'); await press('Escape');
  // The browser can report a closed dialog late, so wait for the redraw.
  for (let i = 0; i < 100 && await run(`return dialog.open || !!document.querySelector('[data-id=e2]')`); i++) await wait(50);
  if (await run(`return dialog.open || !!document.querySelector('[data-id=e2]')`)) tabs.push('a deleted row stays after Escape');
  if (await focus() !== 'edit-expense:e1') tabs.push('focus goes to ' + await focus());
  await edit('e1'); await elsewhere('e1'); await run(`document.querySelector('[name=merchant]').value = 'Edited'; document.querySelector('#expense-form').requestSubmit();`);
  if (await run(`return JSON.parse(localStorage.getItem(key)).expenses.filter(item => item.id === 'e1' && item.merchant === 'Edited').length !== 1`)) tabs.push('the edit was lost');
  if (await run(`state.expenses = state.expenses.filter(item => item.id !== 'e3'); document.querySelector('[data-id=e3]').click(); return dialog.open;`)) tabs.push('a missing row opens a dialog');
  check('dialogs cope with changes in another tab', tabs);

  // Keyboard focus is easy to see
  await fresh(); await open('/');
  const rings = [], ring = (where, on) => run(`const lum = c => { const [r, g, b] = c.match(/[\\d.]+/g).map(v => { v /= 255; return v <= .03928 ? v/12.92 : ((v+.055)/1.055)**2.4; }); return .2126*r + .7152*g + .0722*b; };
    const el = document.activeElement, style = getComputedStyle(el), behind = ${on}; if (!el.matches('${where}')) return ['the ring check reached ' + el.outerHTML.slice(0, 60)];
    const [a, b] = [lum(style.outlineColor), lum(behind)].sort((x, y) => y - x), ratio = (a+.05)/(b+.05);
    return style.outlineStyle === 'none' || ratio < 3 ? [state.theme + ' ${where} ' + ratio.toFixed(2)] : [];`);
  const own = 'getComputedStyle(el).backgroundColor', around = part => `getComputedStyle(document.querySelector('${part}')).backgroundColor`;
  for (const width of [1280, 390]) {
    await size(width, 800, 1);
    for (const theme of await run('return Object.keys(themes)')) {
      await run(`view = 'home'; state.theme = '${theme}'; render(); toast('Expense deleted.', true);`);
      for (const [where, on] of [['.balance-panel button', `style.boxShadow.match(/rgb[^)]*\\)/)?.[0] || 'rgb(127,127,127)'`], ['#toast button', around('#toast')],
        ...(width > 760 ? [['.side-nav [data-id=coach]', around('.sidebar')]] : [['.bottom-nav .current', own], ['.bottom-nav [data-id=history]', around('.bottom-nav')]])]) {
        await run(`document.querySelector('${where}').focus()`); await press('Tab', 8); await press('Tab'); rings.push(...await ring(where, on));
      }
    }
  }
  check('the focus ring stands out in every theme', rings);

  const hidden = []; await size(390, 700, 1); await fresh(); await open('/');
  for (const page of ['home', 'history', 'settings']) {
    await run(`view = '${page}'; render(); scrollTo(0, 0); document.activeElement.blur();`);
    for (let i = 0; i < 30; i++) {
      await press('Tab'); const found = await run(`const el = document.activeElement; if (el.closest('.bottom-nav') || el === document.body) return 'end'; return el.getBoundingClientRect().top >= document.querySelector('.bottom-nav').getBoundingClientRect().top ? '${page}: ' + el.textContent.trim().slice(0, 30) : '';`);
      if (found === 'end') { if (!i) hidden.push(page + ': Tab reached nothing'); break; } if (found) hidden.push(found);
    }
  }
  check('Tab never stops behind the bottom bar', hidden);
  await size(844, 390, 1); await fresh(); await open('/');
  check('Settings can be reached on a phone held sideways', await run(`return [...document.querySelectorAll('[data-id=settings]')].some(button => { const box = button.getBoundingClientRect(); return box.width && box.bottom <= innerHeight; })`));
  await size(1280, 800, 1);

  // Sorting a payment by touch
  const finger = (type, ...points) => browser.send('Input.dispatchTouchEvent', {type, touchPoints:points.map(([x, y], id) => ({x, y, id}))});
  await browser.send('Emulation.setDeviceMetricsOverride', {width:390, height:700, deviceScaleFactor:1, mobile:true});
  await browser.send('Emulation.setTouchEmulationEnabled', {enabled:true, maxTouchPoints:5});
  const swipes = []; await fresh(); await open('/');
  if (!await run(`view = 'inbox'; state.pending = [{id:'p', merchant:'Canteen', amount:8500, date:dateKey(new Date()), suggested:'food'}]; render(); return document.querySelector('.swipe-hint').innerText.includes('Hold it first')`)) swipes.push('the hint does not explain holding');
  for (const [name, [dx, dy], hold, redraw, wanted] of [['up', [0, -130], 0, false, ''], ['down', [0, 130], 0, false, ''], ['left', [-130, 0], 0, false, 'food'], ['right', [130, 0], 0, false, 'shopping'],
    ['hold then up', [0, -130], 350, false, 'transport'], ['hold and release', [0, 0], 350, false, ''], ['left with a redraw', [-130, 0], 0, true, '']]) {
    const [x, y, from] = await run(`state = seed(); state.setup = true; state.demo = false; state.expenses = []; state.pending = ['p', 'q'].map(id => ({id, merchant:'Canteen', amount:8500, date:dateKey(new Date()), suggested:'food'}));
      document.documentElement.style.scrollBehavior = 'auto'; view = 'inbox'; render(); scrollTo(0, 300); await new Promise(done => setTimeout(done, 80)); const box = document.querySelector('#swipe-card').getBoundingClientRect(); return [box.x + box.width / 2, box.y + box.height / 2, scrollY];`);
    await finger('touchStart', [x, y]); await wait(hold);
    for (let i = 1; i <= 8 && (dx || dy); i++) { if (redraw && i === 4) await run('render()'); await finger('touchMove', [x + dx*i/8, y + dy*i/8]); await wait(16); }
    await finger('touchEnd'); await wait(120);
    const [saved, card, moved] = await run(`const card = document.querySelector('#swipe-card'); return [state.expenses.map(item => item.category).join(), card.style.transform + (card.dataset.hint || '') + (card.classList.contains('dragging') ? 'dragging' : ''), scrollY - ${from}];`);
    if (saved !== wanted) swipes.push(`${name} saves "${saved}"`); if (card) swipes.push(`${name} leaves the card ${card}`);
    if (['up', 'down'].includes(name) ? moved * dy >= 0 : moved) swipes.push(`${name} scrolls by ${moved}`);
  }
  check('touch scrolls past the swipe card and sorts it', swipes);
  // Two fingers zoom or scroll. They never sort the payment, and the next swipe still does.
  const pinches = [];
  for (const [name, first, second, hold] of [['pinch', [-120, 0], [20, 0, 120, 0], 0], ['held pinch', [0, -120], [20, 20, 0, 120], 350], ['second finger off the card', [-130, 0], [0, 190, 0, 0], 0]]) {
    const place = () => run(`scrollTo(0, 300); await new Promise(done => setTimeout(done, 80)); const box = document.querySelector('#swipe-card').getBoundingClientRect(); return [box.x + box.width / 2, box.y + box.height / 2];`);
    await run(`state.expenses = []; state.pending = [{id:'p', merchant:'Canteen', amount:8500, date:dateKey(new Date()), suggested:'food'}]; view = 'inbox'; render();`);
    let [x, y] = await place(); const [left, top, dx, dy] = second;
    await finger('touchStart', [x, y]); await finger('touchStart', [x, y], [x + left, y + top]); await wait(hold);
    for (let i = 1; i <= 8; i++) { await finger('touchMove', [x + first[0]*i/8, y + first[1]*i/8], [x + left + dx*i/8, y + top + dy*i/8]); await wait(16); }
    await finger('touchEnd'); await wait(120);
    const after = await run(`const card = document.querySelector('#swipe-card'); return state.expenses.map(item => item.category).join() + (card ? card.style.transform + (card.dataset.hint || '') : '');`);
    if (after) { pinches.push(`${name} leaves "${after}"`); continue; }
    // The gesture zoomed the page, and a swipe on a zoomed page moves it instead. A busy computer can apply the zoom late, so wait until it stays at 1.
    for (let i = 0, steady = 0; i < 100 && steady < 4; i++) { steady = await run('return visualViewport.scale') === 1 ? steady + 1 : 0; if (!steady) await browser.send('Emulation.setPageScaleFactor', {pageScaleFactor:1}); await wait(25); }
    [x, y] = await place(); await finger('touchStart', [x, y]); for (let i = 1; i <= 8; i++) { await finger('touchMove', [x - 16*i, y]); await wait(16); } await finger('touchEnd');
    for (let i = 0; i < 40 && !await run('return state.expenses.length'); i++) await wait(25);
    if (await run(`return state.expenses.map(item => item.category).join()`) !== 'food') pinches.push(`a swipe after ${name} does not save`);
  }
  check('two fingers on the swipe card save nothing', pinches);
  await browser.send('Emulation.setTouchEmulationEnabled', {enabled:false}); await size(1280, 600, 1);

  await run('localStorage.clear()'); await open('/');
  check('a new page opens at the top', await run(`const bad = [], q = s => document.querySelector(s); document.documentElement.style.scrollBehavior = 'auto';
    const top = async (name, act) => { document.body.style.minHeight = '3000px'; scrollTo(0, 700); const from = scrollY; act(); await new Promise(done => setTimeout(done, 60)); if (from !== 700 || scrollY) bad.push(name + ' opens at ' + scrollY); };
    q('[name=name]').value = 'Meera'; await top('setup step 2', () => q('#setup-form').requestSubmit());
    for (const [name, value] of Object.entries({aim:'Bicycle', target:900, income:1000, reserve:200})) q('[name=' + name + ']').value = value;
    await top('setup step 3', () => q('#setup-form').requestSubmit()); await top('Home after setup', () => q('#setup-form').requestSubmit());
    view = 'settings'; render(); await top('Inbox after simulating', () => { q('.settings-panel [data-action=simulate]').click(); q('#simulate-form').requestSubmit(); });
    view = 'settings'; render(); await top('setup from Settings', () => q('.settings-panel [data-action=setup]').click());
    q('[data-action=explore]').click(); scrollTo(0, 700); render(); if (scrollY !== 700) bad.push('redrawing the same page moves it to ' + scrollY); return bad;`));

  // Page headers on phones stay short
  const headers = [];
  for (const width of [320, 390]) { await size(width, 844, 1); headers.push(...await run(`const bad = [];
    for (const theme of Object.keys(themes)) for (view of ${JSON.stringify(pages)}) {
      state = seed(); state.setup = true; state.theme = theme; render(); await document.fonts.ready;
      const box = document.querySelector('.page-heading'), title = box.querySelector('h1'), high = box.getBoundingClientRect().height;
      if (high >= 260 && title.getBoundingClientRect().height < parseFloat(getComputedStyle(title).fontSize) * 1.7) bad.push('${width}px ' + theme + '/' + view + ': header is ' + Math.round(high) + 'px high');
    } return bad;`)); }
  check('page headers on phones are under 260px high', headers);

  // Category choice in the expense form
  const choices = []; await size(390, 844, 1); await fresh('s.expenses = []'); await open('/');
  for (const id of ['food', 'shopping', 'transport', 'other']) {
    const picked = await run(`document.querySelector('[data-action=add-expense]').click(); const field = name => dialog.querySelector('[name=' + name + ']'); field('merchant').value = 'Shop'; field('amount').value = 10;
      const radio = dialog.querySelector('[name=category][value=${id}]'), box = radio.getBoundingClientRect(); document.elementFromPoint(box.x + box.width / 2, box.y + box.height / 2).click(); dialog.querySelector('#expense-form').requestSubmit(); return state.expenses.at(-1)?.category;`);
    if (picked !== id) choices.push(`choosing ${id} saves ${picked}`);
  }
  await run(`expenseDialog(state.expenses[1]); dialog.querySelector('[name=category]:checked').focus();`); await press('ArrowRight');
  const edited = await run(`const shown = dialog.querySelector('[name=category]:checked').value; dialog.querySelector('#expense-form').requestSubmit(); return shown + ',' + state.expenses[1].category;`);
  if (edited !== 'transport,transport') choices.push('the right arrow while editing Shopping gives ' + edited);
  check('the chosen category is saved', choices);

  check('the weekly chart shows the daily allowance', await run(`const bad = [], q = s => document.querySelector(s);
    for (const theme of Object.keys(themes)) for (const [income, wanted] of [[250000, '₹286'], [50000, ''], [10000, '']]) {
      state = seed(); state.setup = true; state.theme = theme; Object.assign(state.profile, {income, reserve:50000}); view = 'home'; render();
      const line = document.querySelectorAll('.chart-limit').length, note = q('.chart-note')?.textContent || '', label = q('.chart').getAttribute('aria-label');
      if (line !== (wanted ? 1 : 0) || note !== (wanted ? 'Dashed line: ' + wanted + ' a day' : '') || label.includes('allowance') !== !!wanted || !label.includes(wanted)) bad.push(theme + ', ' + income + ': ' + line + ' lines, "' + note + '", ' + label);
      if (document.querySelectorAll('.chart-column.is-today').length !== 1) bad.push(theme + ': today is not marked');
    } return bad;`));
  check('the monthly chart has a bar for each day with spending', await run(`const bad = [];
    for (const when of ['May 2025', 'now']) for (const theme of Object.keys(themes)) {
      state = seed(); state.setup = true; state.theme = theme; state.expenses.push(...['2025-05-01', '2025-05-14', '2025-05-14', '2025-05-31'].map((date, i) => ({id:'may' + i, merchant:'May', amount:100 + i * 9000, category:'food', date})));
      recapMonth = when === 'now' ? dateKey(new Date()).slice(0, 7) : '2025-05'; view = 'recap'; render();
      const days = new Set(state.expenses.map(item => item.date).filter(date => date.startsWith(recapMonth))), bars = [...document.querySelectorAll('.monthly-chart .month-bar')], today = days.has(dateKey(new Date())) ? 1 : 0;
      if (!bars.length || bars.length !== days.size) bad.push(theme + ', ' + when + ': ' + bars.length + ' bars for ' + days.size + ' days');
      if (bars.some(bar => bar.getBoundingClientRect().height < 1)) bad.push(theme + ', ' + when + ': a bar cannot be seen');
      if (bars.filter(bar => bar.matches('.today')).length !== today) bad.push(theme + ', ' + when + ': today is not marked correctly');
      const label = document.querySelector('.monthly-chart').getAttribute('aria-label'); for (const day of days) if (!label.includes(dateLabel(day))) bad.push(theme + ': the label leaves out ' + day);
    } recapMonth = dateKey(new Date()).slice(0, 7); return bad;`));

  // Long histories
  const long = [];
  for (const width of [390, 1280]) for (const perDay of [1, 5]) {
    await size(width, 800, 1); await fresh(); await open('/');
    long.push(...await run(`const bad = [], q = s => document.querySelector(s), pause = () => new Promise(done => setTimeout(done, 120)), where = '${width}px, ${perDay} a day: ';
      document.documentElement.style.scrollBehavior = 'auto'; view = 'history'; state.expenses = Array.from({length:300}, (_, i) => { const d = new Date(); d.setDate(d.getDate() - Math.floor(i / ${perDay})); return {id:'x' + (300 - i), merchant:'Shop', amount:1000, category:'food', date:dateKey(d)}; }).reverse(); persist(); render();
      const height = () => document.documentElement.scrollHeight, first = height(); scrollTo(0, first); await pause(); if (Math.abs(height() - first) > 40) bad.push(where + 'the page height changes by ' + (height() - first));
      q('[data-id=x20]').scrollIntoView({block:'center'}); await pause(); const row = () => q('[data-id=x21]').getBoundingClientRect().top, start = row();
      for (const [name, act] of Object.entries({editing:() => { q('[data-id=x20]').click(); q('#expense-form').requestSubmit(); }, deleting:() => { q('[data-id=x20]').click(); q('[data-action=delete-expense]').click(); }, undoing:() => q('#toast button').click()})) { act(); await pause(); if (Math.abs(row() - start) > 30) bad.push(where + name + ' moves the row above by ' + Math.round(row() - start)); }
      return bad;`));
  }
  check('long histories stay in place', long);

  // Closing the theme dialog after a choice
  const themeFocus = []; await fresh(); await open('/');
  for (const page of pages) for (const way of ['Escape', 'Done']) {
    await run(`view = '${page}'; render(); const button = document.querySelector('[data-action=pick-theme]'); button.focus(); button.click(); dialog.querySelector('[data-id=${way === 'Done' ? 'punjab' : 'bengal'}]').click();`);
    if (way === 'Done') await run(`dialog.querySelector('.form-actions [data-action=close-dialog]').click()`); else await press('Escape');
    for (let i = 0; i < 60 && await focus() !== 'pick-theme:BUTTON'; i++) await wait(25);
    if (await focus() !== 'pick-theme:BUTTON') themeFocus.push(`${page}, ${way}: focus goes to ` + await focus());
  }
  check('focus returns to the theme button', themeFocus);

  const contrast = [];
  for (const scheme of ['dark', 'light']) {
    await browser.send('Emulation.setEmulatedMedia', {features:[{name:'forced-colors', value:'active'}, {name:'prefers-color-scheme', value:scheme}, {name:'prefers-reduced-motion', value:'reduce'}]});
    contrast.push(...await run(`const bad = [], colour = name => { const box = document.createElement('i'); box.style.cssText = 'forced-color-adjust:none;color:' + name; document.body.append(box); const value = getComputedStyle(box).color; box.remove(); return value; }, text = colour('CanvasText'), mark = colour('Highlight');
      const all = (where, selector, property, wanted) => { const items = [...document.querySelectorAll(selector)]; if (!items.length || items.some(el => getComputedStyle(el)[property] !== wanted)) bad.push('${scheme} ' + where + ': ' + selector + ' is hard to see'); };
      for (const theme of Object.keys(themes)) {
        state = seed(); state.setup = true; state.theme = draft.theme = theme;
        for (view of ['home', 'inbox', 'recap']) { render(); if (themes[theme].icons) all(theme + '/' + view, '.glyph-icon', 'backgroundColor', text); }
        all(theme, '.monthly-chart text', 'fill', text); all(theme, '.monthly-chart .month-bar', 'fill', mark); view = 'welcome'; render(); all(theme, '.step-track .active i', 'backgroundColor', mark);
      } return bad;`));
  }
  check('high contrast keeps icons, charts and setup steps visible', contrast);
  await motion('reduce'); await size(1280, 800, 1);

  // Speed
  const speed = await run(`const out = {}, day = new Date(); state = seed(); state.setup = true;
    state.expenses = Array.from({length:1000}, (_, i) => { const d = new Date(day); d.setDate(d.getDate() - i % 300); return {id:'x' + i, merchant:'Shop ' + i % 40, amount:1000 + i, category:categories[i % 4].id, date:dateKey(d)}; });
    for (const page of ${JSON.stringify(pages)}) { view = page; render(); const from = performance.now(); for (let i = 0; i < 5; i++) { render(); document.body.offsetHeight; } out[page] = Math.round((performance.now() - from) / 5); } return out;`);
  console.log('     milliseconds to draw 1,000 expenses:', JSON.stringify(speed));
  check('pages draw in under 50 ms with 1,000 expenses', Object.entries(speed).filter(([, ms]) => ms > 50).map(([page, ms]) => page + ' ' + ms + ' ms'));
  }
} finally { await browser.close(); }
process.exitCode = failed ? 1 : 0;
