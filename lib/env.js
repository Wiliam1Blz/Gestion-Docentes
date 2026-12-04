'use strict';
const path = require('path');
try {
    process.loadEnvFile(path.join(__dirname, '..', '.env'));
} catch {
    /* no hay .env: se usan los valores por defecto o las variables del sistema */
}
