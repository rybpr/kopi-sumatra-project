# e-CRM Kopi Masgart Jaya

Website e-CRM untuk usaha kopi robusta Kopi Masgart Jaya di Bengkulu. Dibuat untuk tugas mata
kuliah Customer Relationship Management, Kelompok 12D, Universitas Mercu Buana Yogyakarta.

Berjalan sepenuhnya di komputer sendiri. Tidak memakai hosting, tidak memanggil layanan luar.

## Halaman

| Alamat | Isi | Pilar CRM |
|---|---|---|
| `/` | beranda, tiga produk unggulan, testimoni | Acquiring |
| `/produk` | katalog dengan penyaring asal dan urutan harga | Acquiring |
| `/produk/:id` | detail produk, tambah ke keranjang | Acquiring |
| `/keranjang` | ubah jumlah, ringkasan, checkout | Acquiring |
| `/daftar` `/masuk` | registrasi dan login, bonus 50 poin | Acquiring |
| `/sampel` | permintaan sampel 100 sampai 500 gram | Acquiring |
| `/profil` | riwayat pesanan, total belanja, level, poin | Enhancing |
| `/admin` | verifikasi pesanan, tiket, moderasi ulasan, sampel | Enhancing |
| `/testimoni` | ulasan pelanggan dengan moderasi | Retaining |
| `/pengaduan` | tiket keluhan dengan status | Retaining |

## Kebutuhan

Node.js 22.5 atau lebih baru. Versi ini wajib karena aplikasi memakai modul `node:sqlite` yang
sudah ada di dalam Node. Cek dengan `node --version`.

Tidak perlu MySQL, Apache, XAMPP, atau Composer.

## Menjalankan

```
npm install
npm start
```

Buka `http://localhost:3000`.

Di Windows ada `start.bat`. Berkas itu memakai `node.exe` kalau ada di folder, dan perintah `node`
kalau tidak. Ada juga `cek.bat` untuk memeriksa kesiapan sebelum menjalankan.

Database `kopi.db` dibuat sendiri pada jalannya yang pertama, lengkap dengan 4 produk dan 4 akun
contoh. Tidak ada langkah impor manual.

## Akun demo

| Peran | Email | Sandi |
|---|---|---|
| Admin | admin@masgart.test | admin123 |
| Kedai kopi | kedai@masgart.test | kedai123 |
| Roastery | roastery@masgart.test | roastery123 |
| Pengepul | pengepul@masgart.test | pengepul123 |

Untuk mengosongkan data dan mengisi ulang: `node seed.js`

## Struktur

```
server.js         route dan logika setiap halaman
db.js             skema 8 tabel, dijalankan otomatis
data-awal.js      isi data contoh, dipakai db.js dan seed.js
auth.js           hash kata sandi scrypt, penjaga halaman
seed.js           kosongkan lalu isi ulang
ekspor-sql.js     hasilkan database.sql dari kopi.db
database.sql      skema dan data, lampiran laporan

views/            template EJS
  partials/       head, foot, bintang
  beranda.ejs produk.ejs detail.ejs keranjang.ejs
  daftar.ejs masuk.ejs profil.ejs sampel.ejs
  testimoni.ejs pengaduan.ejs admin.ejs pesan.ejs

public/
  css/app.css     palet kopi, tata letak
  img/            7 ilustrasi SVG
  vendor/         Bootstrap 5, disimpan lokal

uji/              skrip pengujian PowerShell
dev/              skrip Python pembuat gambar dan pemeriksa kontras
```

## Basis data

Delapan tabel dengan relasi dan foreign key aktif.

| Tabel | Isi |
|---|---|
| `users` | akun, peran, segmen, poin, level |
| `produk` | kode, asal, proses, ketinggian, harga per kg, stok, gambar |
| `pesanan` | kode pesanan, pembeli, subtotal, ongkir, total, status |
| `pesanan_item` | rincian produk per pesanan |
| `sampel` | permintaan sampel |
| `testimoni` | ulasan dan rating |
| `pengaduan` | tiket keluhan, status, tanggapan |
| `poin_riwayat` | riwayat perolehan dan penukaran poin |

`database.sql` berisi skema dan data yang sama, untuk dibuka di DB Browser for SQLite.

## Aturan poin

Satu poin untuk setiap Rp 10.000 dari subtotal produk. Ongkir tidak dihitung.

Poin masuk saat admin menandai pesanan selesai, bukan saat pesanan dibuat. Pesanan yang dibatalkan
tidak menghasilkan poin dan stoknya dikembalikan.

Bonus 50 poin saat pendaftaran. Level Silver, Gold di Rp 5 juta, Platinum di Rp 15 juta, dihitung
dari total belanja yang berstatus dikirim atau selesai.

Ongkir Rp 25.000, gratis untuk pesanan di atas Rp 1.000.000.

## Pengujian

Dua skrip di folder `uji/`. Keduanya menyalakan server sendiri lalu mematikannya.

```
powershell -ExecutionPolicy Bypass -File uji\uji-alur.ps1
powershell -ExecutionPolicy Bypass -File uji\uji-halaman.ps1
powershell -ExecutionPolicy Bypass -File uji\uji-gambar.ps1
```

`uji-alur.ps1` menjalankan 26 skenario, termasuk 6 masukan tidak valid. Hasil akhirnya mencetak
jumlah lulus dan gagal. `uji-halaman.ps1` membuka semua halaman sebagai tamu, pelanggan, dan admin,
lalu memeriksa error template dan hak akses.

## Gambar

Tujuh ilustrasi SVG di `public/img/`, seluruhnya digambar dengan skrip Python di `dev/`. Bebas
dipakai, tidak perlu atribusi, dan tetap tajam saat dicetak. Total ukuran sekitar 13 KB.

Untuk mengganti dengan foto, simpan berkas di `public/img/` lalu perbarui kolom `gambar` pada tabel
produk. Ukuran yang cocok 800 x 500 piksel.

## Catatan

Semua aset ada di dalam folder, termasuk Bootstrap dan font. Tidak ada permintaan ke internet saat
website berjalan, jadi tetap normal meski wifi dimatikan.

`kopi.db` tidak disertakan di repositori karena dibuat otomatis. Berkas itu juga tidak perlu
di-commit saat pengembangan.
