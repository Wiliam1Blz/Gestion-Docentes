const test = require('node:test');
const assert = require('node:assert/strict');
const { hashPassword, checkPassword, signToken, verifyToken } = require('../lib/auth');

test('las contraseñas se verifican sin almacenarse en texto plano', () => {
    const hash = hashPassword('ClaveSegura123');
    assert.notEqual(hash, 'ClaveSegura123');
    assert.equal(checkPassword('ClaveSegura123', hash), true);
    assert.equal(checkPassword('otraClave123', hash), false);
});

test('los tokens válidos se verifican y los alterados se rechazan', () => {
    const token = signToken({ uid: 42 });
    assert.equal(verifyToken(token).uid, 42);
    assert.equal(verifyToken(token + 'alterado'), null);
    assert.equal(verifyToken(''), null);
});
