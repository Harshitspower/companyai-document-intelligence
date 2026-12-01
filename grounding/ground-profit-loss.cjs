'use strict';

const { canonicalNumber } = require('./canonical-number.cjs');

function groundProfitLossNumbers(extracted, visibleRows) {
  if (!extracted || typeof extracted !== 'object' || Array.isArray(extracted)) {
    return { data: extracted, rejected: 0 };
  }

  const visibleNumbers = new Set();
  for (const row of visibleRows || []) {
    for (const value of Object.values(row || {})) {
      const number = canonicalNumber(value);
      if (number !== null) visibleNumbers.add(number);
    }
  }

  let rejected = 0;
  for (const [key, field] of Object.entries(extracted)) {
    if (/^Figures(?:CurrentDate|dateTwo|previousDate|datethird)$/i.test(key)) continue;
    if (!field || typeof field !== 'object' || Array.isArray(field) ||
        !Object.hasOwn(field, 'value')) continue;
    const number = canonicalNumber(field.value);
    if (number !== null && !visibleNumbers.has(number)) {
      field.value = '';
      rejected += 1;
    }
  }
  return { data: extracted, rejected };
}

module.exports = { groundProfitLossNumbers };
