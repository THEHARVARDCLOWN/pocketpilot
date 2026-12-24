// Starts a headless Edge or Chrome against a folder of static files. Used by the screenshot and UI check scripts.
// Needs Node 22+. Set BROWSER to the browser's path if it is not found.
import {spawn} from 'node:child_process';
import {createServer} from 'node:http';
import {existsSync, mkdtempSync, readFileSync, rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {extname, join, resolve, sep} from 'node:path';

const types = {'.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.svg':'image/svg+xml', '.webp':'image/webp', '.png':'image/png'};
export const wait = ms => new Promise(done => setTimeout(done, ms));

// `folders` maps a URL prefix to a folder, such as {'/':'outputs/pocketpilot-web'}.
export async function openBrowser(folders) {
  const browserPath = [process.env.BROWSER,
    'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe',
    'C:/Program Files/Google/Chrome/Application/chrome.exe', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/usr/bin/google-chrome', '/usr/bin/chromium'].find(path => path && existsSync(path));
  if (!browserPath) throw new Error('Set BROWSER to the path of Edge or Chrome.');
  const composed = new Map(), prefixes = Object.keys(folders).sort((a, b) => b.length - a.length);
  const server = createServer((request, response) => {
    const path = decodeURIComponent(new URL(request.url, 'http://x').pathname);
    if (composed.has(path)) { response.setHeader('Content-Type', 'text/html; charset=utf-8'); response.end(composed.get(path)); return; }
    const prefix = prefixes.find(item => path.startsWith(item)), root = resolve(folders[prefix]);
    const file = join(root, path.slice(prefix.length) || 'index.html');
    if (!file.startsWith(root + sep) || !existsSync(file)) { response.statusCode = 404; response.end(); return; }
    response.setHeader('Content-Type', types[extname(file)] || 'application/octet-stream');
    response.end(readFileSync(file));
  });
  await new Promise(done => server.listen(0, '127.0.0.1', done));
  const base = `http://127.0.0.1:${server.address().port}`;
  const temp = mkdtempSync(join(tmpdir(), 'pocketpilot-'));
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
  const waiting = new Map(), errors = [];
  socket.onmessage = ({data}) => {
    const message = JSON.parse(data), entry = waiting.get(message.id);
    if (message.method === 'Runtime.exceptionThrown') errors.push(message.params.exceptionDetails.exception?.description || message.params.exceptionDetails.text);
    if (!entry) return;
    waiting.delete(message.id);
    message.error ? entry.fail(new Error(message.error.message)) : entry.done(message.result);
  };
  const send = (method, params = {}) => new Promise((done, fail) => {
    waiting.set(++nextId, {done, fail});
    socket.send(JSON.stringify({id:nextId, method, params, sessionId:session}));
  });
  const {targetId} = await send('Target.createTarget', {url:'about:blank'});
  session = (await send('Target.attachToTarget', {targetId, flatten:true})).sessionId;
  await send('Page.enable'); await send('Runtime.enable');
  async function run(expression) {
    const result = await send('Runtime.evaluate', {expression:`(async () => {${expression}})()`, awaitPromise:true, returnByValue:true});
    if (result.exceptionDetails) throw new Error(result.exceptionDetails.exception?.description || result.exceptionDetails.text);
    return result.result.value;
  }
  async function open(path) {
    await send('Page.navigate', {url:base + path});
    for (let i = 0; i < 100; i++) { await wait(50); if (await run(`return document.readyState === 'complete' && location.pathname === ${JSON.stringify(path)}`).catch(() => false)) return; }
    throw new Error('Page did not load: ' + path);
  }
  async function press(name, modifiers = 0) {
    const keys = {Tab:9, Enter:13, Escape:27, ArrowLeft:37, ArrowUp:38, ArrowRight:39}, event = {key:name, code:name, windowsVirtualKeyCode:keys[name], modifiers};
    await send('Input.dispatchKeyEvent', {type:'keyDown', ...event, ...(name === 'Enter' ? {text:'\r'} : {})});
    await send('Input.dispatchKeyEvent', {type:'keyUp', ...event});
  }
  return {
    send, run, open, press, temp, composed, errors,
    size:(width, height, scale = 2) => send('Emulation.setDeviceMetricsOverride', {width, height, deviceScaleFactor:scale, mobile:false}),
    motion:value => send('Emulation.setEmulatedMedia', {features:[{name:'prefers-reduced-motion', value}, {name:'prefers-color-scheme', value:'light'}]}),
    image:async (format = 'webp', quality = 88) => Buffer.from((await send('Page.captureScreenshot', {format, ...(format === 'png' ? {} : {quality})})).data, 'base64'),
    async close() {
      await Promise.race([new Promise(done => { browser.once('exit', done); session = undefined; send('Browser.close').catch(() => {}); }), wait(5000)]);
      browser.kill(); socket.close(); server.close(); server.closeAllConnections();
      try { rmSync(temp, {recursive:true, force:true, maxRetries:5, retryDelay:200}); } catch { console.log('Temporary files left in ' + temp); }
    }
  };
}
