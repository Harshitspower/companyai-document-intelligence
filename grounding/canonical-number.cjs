'use strict';

function canonicalNumber(value) {
  if (value === null || value === undefined) return null;
  let text = String(value).trim().replace(/\s/g, '');
  text = text.replace(/^(?:₹|Rs\.?|INR)/i, '').replace(/\/-$/, '');
  const parenthesized = /^\(.*\)$/.test(text);
  if (parenthesized) text = text.slice(1, -1);
  text = text.replace(/,/g, '');
  if (!/^-?\d+(?:\.\d+)?$/.test(text)) return null;
  const negative = parenthesized || text.startsWith('-');
  const unsigned = text.replace(/^-/, '');
  const [whole, fraction = ''] = unsigned.split('.');
  const normalizedWhole = whole.replace(/^0+(?=\d)/, '');
  const normalizedFraction = fraction.replace(/0+$/, '');
  const number = normalizedWhole + (normalizedFraction ? `.${normalizedFraction}` : '');
  return negative && number !== '0' ? `-${number}` : number;
}

module.exports = { canonicalNumber };
