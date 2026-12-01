'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { groundProfitLossNumbers } = require('./ground-profit-loss.cjs');

test('rejects a model figure absent from the visible rows', () => {
  const values = { income: { value: '62.50' }, expense: { value: '15' } };
  const result = groundProfitLossNumbers(values, [{ E2: '62.5' }]);
  assert.equal(result.rejected, 1);
  assert.deepEqual(result.data, { income: { value: '62.50' }, expense: { value: '' } });
});

test('matches accounting parentheses, grouping and negative zero', () => {
  const values = { expense: { value: '-1500' }, other: { value: '-0.0' } };
  assert.equal(groundProfitLossNumbers(values, [{ A1: '(1,500.00)', A2: '0' }]).rejected, 0);
});

test('preserves a reporting date and non-numeric annotation', () => {
  const values = { FiguresCurrentDate: { value: '2026' }, comment: { value: 'provisional' } };
  assert.equal(groundProfitLossNumbers(values, []).rejected, 0);
  assert.equal(values.FiguresCurrentDate.value, '2026');
});

test('demonstrates the limit of checking number presence alone', () => {
  const values = { revenue: { value: '500' } };
  assert.equal(groundProfitLossNumbers(values, [{ B1: 'Expense', C1: '500' }]).rejected, 0);
});
