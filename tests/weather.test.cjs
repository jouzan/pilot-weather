const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const source = fs.readFileSync(path.join(__dirname, '..', 'app.js'), 'utf8');
const context = vm.createContext({});
vm.runInContext(source.slice(source.indexOf('const ids='), source.indexOf('function render(')), context);
const evaluate = context.evaluate;
const report = () => ({ wspd: 5, visib: 10, clouds: [{ cover: 'CLR' }], obsTime: Date.now() / 1000, rawOb: '', wxString: '' });
test('missing reports cannot produce a complete rating', () => {
  assert.equal(evaluate(null).missing, true);
  assert.equal(evaluate(null).rating, null);
});
test('stale observations stay incomplete even in benign conditions', () => {
  const result = evaluate({ ...report(), obsTime: (Date.now() - 2 * 3600000) / 1000 });
  assert.equal(result.missing, true);
  assert.equal(result.fresh, false);
});
test('missing cloud or visibility data stays incomplete', () => {
  assert.equal(evaluate({ ...report(), clouds: [] }).missing, true);
  assert.equal(evaluate({ ...report(), visib: null }).missing, true);
});
test('freezing precipitation and thunderstorms trigger adverse screening', () => {
  assert.equal(evaluate({ ...report(), wxString: 'FZRA' }).rating, 2);
  assert.equal(evaluate({ ...report(), wxString: 'TSRA' }).rating, 2);
});
test('high gusts and low ceilings trigger adverse screening', () => {
  assert.equal(evaluate({ ...report(), wgst: 25 }).rating, 2);
  assert.equal(evaluate({ ...report(), clouds: [{ cover: 'OVC', base: 1000 }] }).rating, 2);
});
test('variable winds require additional review', () => {
  assert.equal(evaluate({ ...report(), wdir: 'VRB' }).rating, 1);
});
