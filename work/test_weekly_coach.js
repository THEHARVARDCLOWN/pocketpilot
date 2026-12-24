const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const elements = {};
const context = vm.createContext({
  document: {
    documentElement:{dataset:{}},
    getElementById:id => elements[id] ||= {},
    addEventListener() {}
  },
  localStorage:{getItem:() => null, setItem() {}},
  console
});
vm.runInContext(fs.readFileSync('outputs/pocketpilot-web/app.js','utf8'), context);
const run = code => vm.runInContext(code, context);
run(`const monday = weekInfo().days[0];
const prior = new Date(monday + 'T12:00:00'); prior.setDate(prior.getDate()-7);
const future = new Date(monday + 'T12:00:00'); future.setDate(future.getDate()+7);
state.expenses = [
  {merchant:'Private merchant',amount:8500,category:'food',date:monday},
  {merchant:'Another',amount:2500,category:'transport',date:dateKey(prior)},
  {merchant:'Future',amount:9900,category:'shopping',date:dateKey(future)}
];`);
const snapshot = JSON.parse(run('JSON.stringify(weeklySnapshot())'));
assert.equal(snapshot.current.totalRupees, 85);
assert.equal(snapshot.previousComparable.totalRupees, 25);
assert.equal(snapshot.current.daily.length, snapshot.daysElapsed);
assert.equal(snapshot.previousComparable.daily.length, snapshot.daysElapsed);
assert.equal(snapshot.availableRupees, snapshot.weeklyAllowanceRupees - 85);
assert.ok(!JSON.stringify(snapshot).includes('Private merchant'));
assert.match(run('insight()'), /Food/);
console.log('Weekly snapshot checks passed');
