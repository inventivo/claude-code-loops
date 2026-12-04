const test = require('node:test');
const assert = require('node:assert');
const { bruttoPreis } = require('./preis.js');

test('10 Euro netto ergeben 11,90 brutto', () => {
  assert.strictEqual(bruttoPreis(10), 11.9);
});
test('4,99 Euro netto ergeben 5,94 brutto', () => {
  assert.strictEqual(bruttoPreis(4.99), 5.94);
});
test('0 Euro bleibt 0', () => {
  assert.strictEqual(bruttoPreis(0), 0);
});
test('1 Euro netto ergeben 1,19 brutto', () => {
  assert.strictEqual(bruttoPreis(1), 1.19);
});
test('100 Euro netto ergeben 119 brutto', () => {
  assert.strictEqual(bruttoPreis(100), 119);
});
test('1000 Euro netto ergeben 1190 brutto', () => {
  assert.strictEqual(bruttoPreis(1000), 1190);
});
test('0,01 Euro netto ergeben 0,01 brutto', () => {
  assert.strictEqual(bruttoPreis(0.01), 0.01);
});
test('19,99 Euro netto ergeben 23,79 brutto (Rundung auf Cent)', () => {
  assert.strictEqual(bruttoPreis(19.99), 23.79);
});
test('12,34 Euro netto ergeben 14,68 brutto (Rundung abwärts)', () => {
  assert.strictEqual(bruttoPreis(12.34), 14.68);
});
test('7,77 Euro netto ergeben 9,25 brutto (Rundung aufwärts)', () => {
  assert.strictEqual(bruttoPreis(7.77), 9.25);
});
test('33,33 Euro netto ergeben 39,66 brutto', () => {
  assert.strictEqual(bruttoPreis(33.33), 39.66);
});
test('100,01 Euro netto ergeben 119,01 brutto', () => {
  assert.strictEqual(bruttoPreis(100.01), 119.01);
});
test('0,5 Euro netto ergeben 0,6 brutto (halber Cent wird aufgerundet)', () => {
  assert.strictEqual(bruttoPreis(0.5), 0.6);
});
