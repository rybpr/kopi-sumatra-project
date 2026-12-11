// data-awal.js - isi data contoh. Dipakai seed.js dan juga db.js
// saat database baru dibuat, supaya hasil clone langsung punya data.
const { hashSandi } = require('./auth');

const URUTAN = ['poin_riwayat', 'pengaduan', 'testimoni', 'sampel',
  'pesanan_item', 'pesanan', 'produk', 'users'];

function kosongkan(db) {
  for (const t of URUTAN) {
    db.exec('DELETE FROM ' + t);
    db.exec("DELETE FROM sqlite_sequence WHERE name='" + t + "'");
  }
}

function isiDataAwal(db) {
  const tambahUser = db.prepare(
    'INSERT INTO users (nama, email, sandi, telepon, usaha, segmen, role, poin, level) VALUES (?,?,?,?,?,?,?,?,?)'
  );

  tambahUser.run('Admin Masgart', 'admin@masgart.test', hashSandi('admin123'),
    '0812-0000-0001', 'Kopi Masgart Jaya', 'internal', 'admin', 0, 'Silver');
  tambahUser.run('Kedai Kopi Bantul', 'kedai@masgart.test', hashSandi('kedai123'),
    '0812-0000-0002', 'Kedai Kopi Bantul', 'kedai kopi', 'pelanggan', 0, 'Silver');
  tambahUser.run('Roastery Sleman', 'roastery@masgart.test', hashSandi('roastery123'),
    '0812-0000-0003', 'Roastery Sleman', 'roastery', 'pelanggan', 0, 'Silver');
  tambahUser.run('Pengepul Curup', 'pengepul@masgart.test', hashSandi('pengepul123'),
    '0812-0000-0004', 'UD Sumber Rejeki', 'pengepul', 'pelanggan', 0, 'Silver');

  const tambahProduk = db.prepare(
    'INSERT INTO produk (kode, nama, asal, proses, ketinggian, harga_kg, stok_kg, catatan, gambar) VALUES (?,?,?,?,?,?,?,?,?)'
  );

  tambahProduk.run('RB-01', 'Robusta Bengkulu Grade 1', 'Bengkulu', 'Natural', '700 mdpl',
    90000, 120, 'Biji seragam, kadar air 11 persen, cocok untuk espresso dan tubruk.',
    'kopi-rb-01.svg');
  tambahProduk.run('RB-02', 'Robusta Kepahiang', 'Kepahiang', 'Natural', '900 mdpl',
    85000, 80, 'Aroma cokelat pekat, sedikit rempah, favorit kedai kopi susu.',
    'kopi-rb-02.svg');
  tambahProduk.run('RB-03', 'Robusta Rejang Lebong', 'Rejang Lebong', 'Semi washed', '1.000 mdpl',
    95000, 45, 'Body tebal, keasaman rendah, cocok untuk blend rumahan.',
    'kopi-rb-03.svg');
  tambahProduk.run('RB-04', 'Robusta Semendo', 'Muara Enim', 'Honey', '800 mdpl',
    88000, 60, 'Manis alami, sisa rasa kacang, stok terbatas tiap panen.',
    'kopi-rb-04.svg');
}

function infoAkun() {
  console.log('Data awal siap.');
  console.log('  admin    : admin@masgart.test / admin123');
  console.log('  pelanggan: kedai@masgart.test / kedai123');
  console.log('  pelanggan: roastery@masgart.test / roastery123');
  console.log('  pelanggan: pengepul@masgart.test / pengepul123');
  console.log('  produk   : 4 jenis robusta');
}

module.exports = { kosongkan, isiDataAwal, infoAkun };
