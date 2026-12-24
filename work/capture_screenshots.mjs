// Capture docs/screenshots from the running web app. Run from the repository root:
//   node work/capture_screenshots.mjs
// Needs Node 22+, and Edge or Chrome (set BROWSER to its path if it is not found).
// The swipe clip also needs ffmpeg and is skipped without it.
// Every picture shows sample data on a fixed date, so reruns match.
import {spawn, spawnSync} from 'node:child_process';
import {createServer} from 'node:http';
import {existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {extname, join, resolve, sep} from 'node:path';

const web = resolve('outputs/pocketpilot-web'), out = resolve('docs/screenshots');
const browserPath = [process.env.BROWSER,
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe',
  'C:/Program Files/Google/Chrome/Application/chrome.exe', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/usr/bin/google-chrome', '/usr/bin/chromium'].find(path => path && existsSync(path));
if (!browserPath) throw new Error('Set BROWSER to the path of Edge or Chrome.');
mkdirSync(out, {recursive:true});

const types = {'.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.svg':'image/svg+xml', '.webp':'image/webp', '.png':'image/png'};
const composed = new Map();
const server = createServer((request, response) => {
  const path = decodeURIComponent(new URL(request.url, 'http://x').pathname);
  if (composed.has(path)) { response.setHeader('Content-Type', 'text/html; charset=utf-8'); response.end(composed.get(path)); return; }
  const file = path.startsWith('/shots/') ? join(out, path.slice(7)) : join(web, path === '/' ? 'index.html' : path);
  if (!(file.startsWith(web + sep) || file.startsWith(out + sep)) || !existsSync(file)) { response.statusCode = 404; response.end(); return; }
  response.setHeader('Content-Type', types[extname(file)] || 'application/octet-stream');
  response.end(readFileSync(file));
});
await new Promise(done => server.listen(0, '127.0.0.1', done));
const base = `http://127.0.0.1:${server.address().port}`;

const temp = mkdtempSync(join(tmpdir(), 'pocketpilot-shots-'));
const browser = spawn(browserPath, ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${join(temp, 'profile')}`,
  '--no-first-run', '--no-default-browser-check', '--disable-extensions', '--hide-scrollbars', 'about:blank'], {stdio:['ignore', 'ignore', 'pipe']});
const endpoint = await new Promise((done, fail) => {
  let log = '';
  browser.stderr.on('data', chunk => { log += chunk; const match = log.match(/ws:\/\/\S+/); if (match) done(match[0]); });
  browser.on('exit', () => fail(new Error('Browser closed early.\n' + log)));
  setTimeout(() => fail(new Error('Browser did not start.')), 20000).unref();
});
const socket = new WebSocket(endpoint);
await new Promise((done, fail) => { socket.onopen = done; socket.onerror = fail; });
let nextId = 0, session;
const waiting = new Map();
socket.onmessage = ({data}) => {
  const message = JSON.parse(data), entry = waiting.get(message.id);
  if (!entry) return;
  waiting.delete(message.id);
  message.error ? entry.fail(new Error(message.error.message)) : entry.done(message.result);
};
const send = (method, params = {}) => new Promise((done, fail) => {
  waiting.set(++nextId, {done, fail});
  socket.send(JSON.stringify({id:nextId, method, params, sessionId:session}));
});
const wait = ms => new Promise(done => setTimeout(done, ms));
async function run(expression) {
  const result = await send('Runtime.evaluate', {expression:`(async () => {${expression}})()`, awaitPromise:true, returnByValue:true});
  if (result.exceptionDetails) throw new Error(result.exceptionDetails.exception?.description || result.exceptionDetails.text);
  return result.result.value;
}
const size = (width, height, scale = 2) => send('Emulation.setDeviceMetricsOverride', {width, height, deviceScaleFactor:scale, mobile:false});
const motion = value => send('Emulation.setEmulatedMedia', {features:[{name:'prefers-reduced-motion', value}, {name:'prefers-color-scheme', value:'light'}]});
async function image(format = 'webp', quality = 88) {
  return Buffer.from((await send('Page.captureScreenshot', {format, ...(format === 'png' ? {} : {quality})})).data, 'base64');
}
async function open(path) {
  await send('Page.navigate', {url:base + path});
  for (let i = 0; i < 100; i++) { await wait(50); if (await run(`return document.readyState === 'complete' && location.pathname === ${JSON.stringify(path)}`)) return; }
  throw new Error('Page did not load: ' + path);
}
const settled = `await document.fonts.ready;
  const missing = [];
  await Promise.all([...document.images].map(item => item.decode().catch(() => missing.push(item.src))));
  if (missing.length) throw new Error('Missing pictures: ' + missing);
  await new Promise(done => setTimeout(done, 350));`;

const today = '2026-12-24T10:30:00';
const sample = [
  ['2026-12-24', 'Campus Canteen', 85, 'food'], ['2026-12-24', 'Metro Pass', 180, 'transport'],
  ['2026-12-23', 'Chai & Snacks', 60, 'food'], ['2026-12-23', 'Auto to College', 95, 'transport'], ['2026-12-22', 'Book Corner', 240, 'shopping'],
  ['2026-12-22', 'Cafe Junction', 150, 'food'], ['2026-12-21', 'Print Shop', 45, 'other'], ['2026-12-21', 'Campus Canteen', 90, 'food'],
  ['2026-12-19', 'Grocery Stop', 310, 'food'], ['2026-12-17', 'Bus Pass', 150, 'transport'], ['2026-12-16', 'Stationery Hub', 125, 'shopping'],
  ['2026-12-15', 'Dosa Corner', 110, 'food'], ['2026-12-14', 'Chai & Snacks', 45, 'food'], ['2026-12-12', 'Movie Night', 220, 'other'],
  ['2026-12-10', 'Campus Canteen', 95, 'food'], ['2026-12-08', 'Metro Pass', 120, 'transport'], ['2026-12-05', 'T-shirt Shop', 399, 'shopping'], ['2026-12-03', 'Cafe Junction', 140, 'food'],
  ['2026-11-26', 'Grocery Stop', 280, 'food'], ['2026-11-18', 'Bus Pass', 150, 'transport'], ['2026-11-11', 'Book Corner', 350, 'shopping'], ['2026-11-05', 'Campus Canteen', 90, 'food'],
].map(([date, merchant, rupees, category], index) => ({id:'s' + index, date, merchant, amount:rupees * 100, category}));
const pending = [['p1', 'Campus Canteen', 85, 'food'], ['p2', 'Book Corner', 240, 'shopping'], ['p3', 'Metro Recharge', 100, 'transport']]
  .map(([id, merchant, rupees, suggested]) => ({id, merchant, amount:rupees * 100, date:'2026-12-24', suggested}));
const show = (page, theme, extra = '') => `
  state.expenses = ${JSON.stringify(sample)}; state.pending = ${JSON.stringify(pending)}; state.demo = true;
  state.theme = '${theme}'; view = '${page}'; render(); window.scrollTo(0, 0); ${extra} ${settled}
  if (document.documentElement.scrollWidth > innerWidth) throw new Error('Overflow on ${page} ${theme}');`;
const save = (name, data) => { writeFileSync(join(out, name), data); console.log(name, Math.round(data.length / 1024) + ' KB'); };
async function compose(name, width, height, body, {scale = 1, format = 'webp', transparent = true} = {}) {
  composed.set('/compose', `<!doctype html><style>*{box-sizing:border-box;margin:0}body{width:${width}px;height:${height}px;overflow:hidden}</style>${body}`);
  await size(width, height, scale);
  await send('Emulation.setDefaultBackgroundColorOverride', transparent ? {color:{r:0, g:0, b:0, a:0}} : {});
  await open('/compose'); await run(settled);
  save(name, await image(format, 90));
  await send('Emulation.setDefaultBackgroundColorOverride', {});
}
const frame = (src, style = '') => `<div style="border:9px solid #221b18;border-radius:44px;overflow:hidden;line-height:0;${style}"><img src="${src}" style="width:100%;display:block"></div>`;

try {
  const {targetId} = await send('Target.createTarget', {url:'about:blank'});
  session = (await send('Target.attachToTarget', {targetId, flatten:true})).sessionId;
  await send('Page.enable'); await send('Runtime.enable');
  await send('Page.addScriptToEvaluateOnNewDocument', {source:`{ const Real = Date, offset = new Real('${today}').getTime() - Real.now();
    globalThis.Date = class extends Real { constructor(...a) { a.length ? super(...a) : super(Real.now() + offset); } static now() { return Real.now() + offset; } }; }`});
  await motion('reduce');

  // Desktop pages
  await size(1280, 800, 1.5); await open('/');
  for (const [name, page, theme, extra] of [['desktop-home', 'home', 'tamil'], ['desktop-recap', 'recap', 'rajasthan'], ['desktop-coach', 'coach', 'maharashtra'],
    ['desktop-themes', 'home', 'tamil', `document.querySelector('[data-action="pick-theme"]').click(); document.activeElement?.blur();`]]) {
    await run(show(page, theme, extra)); save(name + '.webp', await image());
    await run(`document.querySelector('dialog')?.close();`);
  }
  // One home page per theme
  await size(1280, 800, 1);
  for (const theme of await run('return Object.keys(themes)')) { await run(show('home', theme)); save(`theme-${theme}.webp`, await image()); }

  // Every savings jar in one row
  await size(1400, 250, 1.5);
  await run(`state.profile.saved = 1; app.innerHTML = '<div style="position:fixed;inset:0;z-index:9;display:flex;gap:16px;align-items:center;padding:14px 20px;background:#fffaf0">'
    + Object.keys(jars).map((id, i) => '<div style="flex:1">' + savingsJar(id, [45, 60, 35, 70, 50, 80, 65][i]).replaceAll('jar-inside', 'jar-inside-' + id) + '</div>').join('') + '</div>'; ${settled}`);
  save('jars.webp', await image()); await open('/');

  // Phone pages, with a plain frame added
  const phones = ['home', 'inbox', 'coach', 'recap', 'history'];
  await size(390, 844, 2);
  for (const page of phones) { await run(show(page, 'tamil')); writeFileSync(join(out, `raw-${page}.png`), await image('png')); }
  for (const [page, theme] of [['inbox', 'punjab'], ['home', 'bengal']]) { await run(show(page, theme)); writeFileSync(join(out, `raw-card-${page}.png`), await image('png')); }
  // Pitch deck pictures
  await size(375, 811, 2);
  for (const page of ['home', 'inbox', 'recap']) { await run(show(page, 'tamil')); writeFileSync(`work/mobile_capture/${page}.jpg`, await image('jpeg', 88)); }
  for (const page of phones) await compose(`phone-${page}.webp`, 408, 862, frame(`/shots/raw-${page}.png`), {scale:1.5});

  // Link preview card
  await compose('social-card.png', 1200, 630, `<div style="position:relative;width:1200px;height:630px;background:#571822;color:#fdf3dc;font-family:Georgia,serif;overflow:hidden">
    <div style="position:absolute;left:70px;top:150px;width:510px"><div style="font:700 34px 'Segoe UI',sans-serif;color:#f2b632">PocketPilot</div>
    <div style="font-size:68px;line-height:1.08;margin-top:22px">Make room for your goals.</div>
    <div style="font:27px/1.45 'Segoe UI',sans-serif;margin-top:26px;color:#f3d9c0">A student budget coach for everyday UPI spending</div></div>
    ${frame('/shots/raw-card-inbox.png', 'position:absolute;left:880px;top:120px;width:270px')}
    ${frame('/shots/raw-card-home.png', 'position:absolute;left:640px;top:60px;width:270px')}</div>`, {format:'png', transparent:false});

  // Swipe clip: real pointer drags on the inbox
  if (spawnSync('ffmpeg', ['-version']).status === 0) {
    await motion('no-preference'); await size(390, 700, 1); await open('/');
    await run(show('inbox', 'tamil', `document.querySelector('.swipe-card').scrollIntoView({block:'center'});`));
    const frames = [];
    const snap = async () => { const file = join(temp, `f${String(frames.length).padStart(3, '0')}.png`); writeFileSync(file, await image('png')); frames.push([file, performance.now()]); };
    const film = async ms => { const end = performance.now() + ms; do { await snap(); await wait(15); } while (performance.now() < end); };
    const mouse = (type, x, y) => send('Input.dispatchMouseEvent', {type, x, y, button:'left', buttons:type === 'mouseReleased' ? 0 : 1, clickCount:1});
    await film(700);
    for (const [dx, dy] of [[-150, 0], [150, 0], [0, -150]]) {
      const [x, y] = await run(`const box = document.querySelector('.swipe-card').getBoundingClientRect(); return [box.x + box.width / 2, box.y + box.height / 2];`);
      await mouse('mousePressed', x, y);
      for (let step = 1; step <= 12; step++) { const part = 1 - (1 - step / 12) ** 2; await mouse('mouseMoved', x + dx * part, y + dy * part); await snap(); }
      await mouse('mouseReleased', x + dx, y + dy); await film(1100);
    }
    const left = await run('return state.pending.length');
    if (left) throw new Error(`Swipe clip left ${left} payments unsorted.`);
    await run(`view = 'home'; render(); scrollTo(0, 0);`); await film(1600);
    const list = frames.map(([file, time], index) => `file '${file.replaceAll('\\', '/')}'\nduration ${(((frames[index + 1]?.[1] ?? time + 900) - time) / 1000).toFixed(3)}`).join('\n');
    writeFileSync(join(temp, 'list.txt'), list);
    const made = spawnSync('ffmpeg', ['-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', join(temp, 'list.txt'), '-vf', 'fps=15', '-c:v', 'libwebp_anim', '-quality', '88', '-compression_level', '6', '-loop', '0', join(out, 'swipe.webp')]);
    if (made.status) throw new Error(String(made.stderr));
    console.log('swipe.webp', Math.round(readFileSync(join(out, 'swipe.webp')).length / 1024) + ' KB', frames.length + ' frames');
  } else console.log('ffmpeg not found: swipe.webp skipped');
} finally {
  for (const name of ['home', 'inbox', 'coach', 'recap', 'history', 'card-inbox', 'card-home']) rmSync(join(out, `raw-${name}.png`), {force:true});
  await Promise.race([new Promise(done => { browser.once('exit', done); session = undefined; send('Browser.close').catch(() => {}); }), wait(5000)]);
  browser.kill(); socket.close(); server.close(); server.closeAllConnections();
  try { rmSync(temp, {recursive:true, force:true, maxRetries:5, retryDelay:200}); } catch { console.log('Temporary files left in ' + temp); }
}
