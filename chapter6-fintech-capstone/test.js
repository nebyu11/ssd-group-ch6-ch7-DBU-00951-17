const assert = require('node:assert/strict');
const { calculateFee } = require('./app');

assert.equal(calculateFee(100), 1.5);
assert.equal(calculateFee(250.5), 3.76);
assert.throws(() => calculateFee(-10), RangeError);
assert.throws(() => calculateFee('NaN'), RangeError);
assert.throws(() => calculateFee(Infinity), RangeError);

console.log('ALL FINTECH UNIT TESTS PASSED (5/5)');
