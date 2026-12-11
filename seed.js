// seed.js - kosongkan lalu isi ulang data contoh.
// Jalankan: node seed.js
process.env.KOPI_TANPA_SEED = '1';
const db = require('./db');
const { kosongkan, isiDataAwal, infoAkun } = require('./data-awal');

kosongkan(db);
isiDataAwal(db);
infoAkun();
db.close();
