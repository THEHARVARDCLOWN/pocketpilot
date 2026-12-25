/* Android integration for the bundled PocketPilot interface. */
const nativeApp = window.PocketPilotAndroid;
const webSettings = settings;
settings = function () {
  const access = nativeApp.hasNotificationAccess();
  const enabled = nativeApp.captureEnabled();
  return webSettings() + `<section class="section-panel settings-panel">
    <h2>UPI notification capture</h2>
    <p>Android notification access lets PocketPilot see notifications. When capture is on, it looks for outgoing payments from PhonePe, Google Pay, Paytm and BHIM. Review each payment in Inbox.</p>
    <p><strong>Android access</strong> · ${access ? 'Granted' : 'Not granted'}</p>
    <div class="form-actions">
      <button class="outline-button" type="button" id="open-access" onclick="nativeApp.openNotificationSettings()">Open Android notification access</button>
      <button class="primary" type="button" id="capture-toggle" ${!access && !enabled ? 'disabled' : ''}
        onclick="toggleCapture()">${enabled ? 'Turn capture off' : 'Turn capture on'}</button>
    </div>
    <p class="field-hint">Only the amount, date and a short payment label are kept. Notification text stays on the device. Some payment alerts may be missed.</p>
  </section>`;
};
function toggleCapture() {
  const enabled = !nativeApp.captureEnabled();
  if (enabled && !nativeApp.hasNotificationAccess()) return;
  nativeApp.setCaptureEnabled(enabled);
  render();
  toast(enabled ? 'Payment capture enabled.' : 'Payment capture disabled.');
}
const webInbox = inbox;
inbox = function () {
  let html = webInbox();
  if (state.pending[0]?.id.startsWith('upi-')) {
    html = html.replace('Simulated UPI ·', 'UPI notification ·')
      .replace('<p class="swipe-hint">', '<button class="outline-button" type="button" id="review-payment" onclick="editIncoming()">Review payment details</button><p class="swipe-hint">');
  }
  const active = nativeApp.hasNotificationAccess() && nativeApp.captureEnabled();
  const banner = `<section class="demo-notice"><span>UPI capture · ${active ? 'On' : 'Off'}</span>
    <button data-action="navigate" data-id="settings">Manage capture →</button></section>`;
  return html.replace('</section>', '</section>' + banner);
};
function editIncoming() {
  const item = state.pending[0];
  if (!item) return;
  showDialog('Review payment', `<label>Merchant<input name="merchant" required ${notBlank} maxlength="80" value="${escapeText(item.merchant)}"></label>
    <div class="form-row"><label>Amount (₹)<input name="amount" type="number" required min="0.01" max="${maxRupees}" step="0.01" value="${item.amount/100}"></label>
    <label>Date<input name="date" type="date" required min="${[item.date,minDate].sort()[0]}" max="${[item.date,dateKey(new Date())].sort()[1]}" value="${escapeText(item.date)}"></label></div>
    <div class="form-actions"><button type="button" class="secondary" onclick="discardIncoming()">Discard</button>
    <button class="primary" type="submit">Update details</button></div>`, 'android-payment-form');
}
function discardIncoming() {
  const item = state.pending.shift();
  dialog.close();
  if (!item) return;
  // Undo puts it back at the front of the inbox, as it does for a sorted payment.
  lastAction = {type:'classify', item};
  persist(); render(); toast('Payment discarded.',true);
}
document.addEventListener('submit', event => {
  if (event.target.id !== 'android-payment-form') return;
  event.preventDefault();
  const data = Object.fromEntries(new FormData(event.target));
  const amount = amountToPaise(data.amount), item = state.pending[0];
  if (!item || !data.merchant.trim() || !Number.isSafeInteger(amount) || amount <= 0) return;
  Object.assign(item, {merchant:data.merchant.trim(), amount, date:data.date, suggested:suggest(data.merchant)});
  dialog.close(); persist(); render(); toast('Payment details updated.');
});
// Waits for the message on screen to go, so an incoming payment never takes Undo away.
let arrivalTimer;
function reportArrival() {
  clearTimeout(arrivalTimer);
  if (document.querySelector('#toast.visible')) arrivalTimer = setTimeout(reportArrival, 500);
  else if (state.pending.length) toast('Payment added to the review inbox.');
}
function syncPayments() {
  if (!state.setup || state.demo || dialog.open || swipeBusy) return;
  try {
    const incoming = JSON.parse(nativeApp.pendingPayments());
    if (!Array.isArray(incoming) || !incoming.length) return;
    const ids = new Set([...state.pending, ...state.expenses].map(item => item.id));
    const ack = [];
    let changed = false;
    for (const item of incoming) {
      if (!item.id || !Number.isSafeInteger(item.amount) || item.amount <= 0 ||
          !/^\d{4}-\d{2}-\d{2}$/.test(item.date) || typeof item.merchant !== 'string') continue;
      if (!ids.has(item.id)) {
        state.pending.push({...item, suggested:suggest(item.merchant)});
        ids.add(item.id); changed = true;
      }
      ack.push(item.id);
    }
    if (!ack.length) return;
    localStorage.setItem(key, JSON.stringify(state));
    nativeApp.acknowledgePayments(JSON.stringify(ack));
    if (changed) {
      if (view === 'inbox' || view === 'home') render();
      reportArrival();
    }
  } catch { /* Keep native records until they can be saved. */ }
}
window.pocketPilotResume = function () {
  syncPayments();
  if (view === 'settings' && !dialog.open) render();
};
window.pocketPilotBack = function () {
  if (dialog.open) { dialog.close(); return true; }
  if (view === 'welcome' && welcomeStep > 0) { keepGoalFields(); welcomeStep--; render(); return true; }
  if (view !== 'home' && state.setup) { view = 'home'; render(); window.scrollTo(0,0); return true; }
  return false;
};
const aiWaiting = new Map();
let aiSequence = 0;
function pocketFetch(path, options) {
  if (!nativeApp) return fetch(path, options);
  return new Promise(resolve => {
    const id = String(++aiSequence);
    const timer = setTimeout(() => {
      if (!aiWaiting.has(id)) return;
      aiWaiting.delete(id);
      resolve(aiResponse({error:'AI request timed out.'}));
    }, 90000);
    aiWaiting.set(id, result => { clearTimeout(timer); resolve(aiResponse(result)); });
    nativeApp.requestAI(id, path, options.body);
  });
}
function aiResponse(result) {
  return {ok:!result.error, headers:{get:() => 'application/json'}, json:async () => result};
}
window.pocketPilotAIResult = function (id, json) {
  const finish = aiWaiting.get(id);
  if (!finish) return;
  aiWaiting.delete(id);
  try { finish(JSON.parse(json)); } catch { finish({error:'Invalid AI response.'}); }
};
setInterval(syncPayments, 4000);
syncPayments();
