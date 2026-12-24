const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const elements = {}, listeners = {};
// Friday 18 December 2026
const NOW = new Date(2026,11,18,12).getTime();
class FixedDate extends Date { constructor(...args) { super(...(args.length ? args : [NOW])); } static now() { return NOW; } }
const context = vm.createContext({
  document:{documentElement:{dataset:{}}, getElementById:id => elements[id] ||= {}, addEventListener:(type,fn) => listeners[type] = fn},
  localStorage:{getItem:() => null, setItem() {}}, Date:FixedDate, console
});
vm.runInContext(fs.readFileSync('outputs/pocketpilot-web/app.js','utf8'), context);
const run = code => vm.runInContext(code, context);
const expenses = list => run('state.expenses = ' + JSON.stringify(list.map(([date,category,amount]) => ({merchant:'Private merchant',date,category,amount}))));
const coach = () => run('localCoach(weeklySnapshot())');
run('state.profile.income = 250000; state.profile.reserve = 50000');

expenses([]);
assert.equal(coach(), null);
assert.equal(run("localRecap('2026-12')"), '');

expenses([['2026-12-14','food',30000],['2026-12-16','food',10000],['2026-12-17','transport',5000],['2026-12-08','food',10000]]);
let result = coach();
assert.match(result.observation, /Food makes up 89% .* 2 purchases\. Monday was your biggest day at ₹300/);
assert.match(result.comparison, /Food changed the most: ₹300 more/);
assert.match(result.action, /on track\. Up to ₹516 a day for the next 3 days/);
assert.match(result.limitation, /3 recorded expenses/);

expenses([['2026-12-14','food',150000]]);
result = coach();
assert.match(result.action, /about ₹166 a day.*one Food purchase would save about ₹1,500/);
assert.match(result.comparison, /no comparison yet/);
expenses([['2026-12-14','transport',210000]]);
assert.match(coach().action, /₹100 over/);
expenses([['2026-12-14','food',200000]]);
assert.match(coach().action, /used all/);

expenses([['2026-12-05','food',60000],['2026-12-10','transport',90000],['2026-11-10','food',100000],['2026-11-25','food',500000]]);
let text = run("localRecap('2026-12')");
assert.match(text, /₹1,500 across 2 expenses\. Transport was the largest category at 60%/);
assert.match(text, /₹500 more than the same days last month/);
assert.match(text, /trimming Food by 10% would have freed about ₹60 so far/);
assert.match(run("localRecap('2026-11')"), /in a similar month/);
expenses([['2027-01-05','food',10000],['2026-12-10','food',20000]]);
assert.match(run("localRecap('2027-01')"), /₹100 less than the month before/);
assert.ok(!text.includes('Private merchant'));

// Keys must never follow the user to another provider.
run("apiKey = 'example-key'; view = 'settings'");
listeners.change({target:{id:'ai-provider',value:'openai'}});
assert.equal(run('apiKey'), '');
assert.equal(run('apiModel'), 'gpt-4.1-mini');
for (const view of ['coach','recap','settings','home']) { run(`view = '${view}'; render()`); assert.ok(!elements.app.innerHTML.includes('undefined')); }
console.log('Local coach checks passed');
