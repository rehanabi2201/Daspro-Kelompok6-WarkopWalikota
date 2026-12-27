# Daspro-Kelompok6-WarkopWalikota

Tugas Akhir Mata Kuliah Dasar Pemrograman — Sistem Kasir berbasis terminal (Command Line Interface) untuk **Warkop Walikota**, dibuat dengan Python murni tanpa library eksternal.

## Video Presentasi

Video presentasi Tugas Akhir **Warkop Walikota — Kelompok 6**:

- [Tonton di YouTube](https://youtu.be/8eAXC7SAFww)
- [Berkas PDF video presentasi](Video%20presentasi%20Kelompok%206.pdf) — berisi tautan video yang sama, untuk pengumpulan LMS.

## Anggota Kelompok dan Pembagian Tugas

| Peran | Nama | NIM | Fungsi Utama | Tanggung Jawab |
|---|---|---|---|---|
| Anggota 1 | Hilmi Fauzi | 266250069 | `hilmi_proses_pesanan` | Menu & Validasi Stok: menampilkan menu, mengulang input kode menu dan jumlah porsi, memeriksa stok pada list paralel, menolak pesanan yang melebihi stok, serta mengurangi stok secara real-time saat pesanan dikonfirmasi. |
| Anggota 2 | Naela | 266250074 | `naela_hitung_diskon_biaya` | Diskon & Biaya Varian: menghitung diskon khusus dan pajak/biaya tambahan sesuai aturan Kelompok 6. |
| Anggota 3 (Ketua) | Rehan Abiginiung | 246250065 | `rehan_cek_voucher` | Validasi String Voucher: memeriksa syarat manipulasi string kode voucher dan mengembalikan `True`/`False`. |
| Anggota 4 | Zhayyan Algusghairil | 266250082 | `zhayyan_laporan_harian` | Struk & File I/O Laporan: mencetak struk, menyimpan riwayat transaksi ke `laporan_warkop_walikota.txt`, dan membaca ulang laporan untuk menampilkan Total Pendapatan Harian saat **TUTUP KASIR**. |

## Aturan Bisnis Kelompok 6

1. **Diskon Khusus:** potongan **Rp 5.000 untuk setiap kelipatan subtotal Rp 35.000**.
   - Contoh: subtotal Rp 35.000 → diskon Rp 5.000; subtotal Rp 70.000 → diskon Rp 10.000.
2. **Voucher Promo:** panjang kode tepat **8 karakter**; karakter pada **indeks ke-3 dan indeks ke-4** wajib berupa **angka ganjil** (1, 3, 5, 7, 9).
   - Indeks mengikuti Python (dimulai dari 0), sehingga yang diperiksa adalah karakter ke-4 dan ke-5.
   - Voucher valid memberikan potongan **Rp 5.000**.
   - Contoh valid: `ABC13XYZ` (indeks 3 = `1`, indeks 4 = `3`).
   - Contoh tidak valid: `ABC12XYZ` (indeks 4 = `2`, bilangan genap), `AB13XYZW` (indeks 4 = `X`).
3. **Pajak Restoran:** **8%** dari subtotal setelah diskon khusus dan potongan voucher. Jika pesanan memuat **Es Teh Tarik**, pajak mendapat diskon 50% sehingga menjadi **4%**.
4. **Biaya Tambahan:** tidak ada biaya layanan tambahan untuk Kelompok 6.

## Struktur Repositori

- `TugasAkhir_Kelompok6_WarkopWalikota.py` — file kode utama program kasir.
- `README.md` — dokumentasi singkat proyek.
- `laporan_warkop_walikota.txt` — file laporan transaksi yang dibuat otomatis saat program dijalankan; tidak disimpan di repositori.

## Cara Menjalankan Program

1. Pastikan **Python 3** sudah terpasang (program tidak membutuhkan library eksternal).
2. Buka terminal dan masuk ke folder repositori ini.
3. Jalankan perintah berikut:

   ```bash
   python TugasAkhir_Kelompok6_WarkopWalikota.py
   ```

4. Pilih **[1] Layani Pelanggan** untuk melayani pelanggan:
   - Masukkan nama pelanggan.
   - Pilih kode menu (1–4), lalu masukkan jumlah porsi.
   - Ulangi hingga selesai, lalu ketik `0` untuk mengakhiri pemilihan menu.
   - Konfirmasi pesanan dengan `y` (ya) atau `t` (tidak). Stok baru dikurangi setelah pesanan dikonfirmasi.
   - Masukkan kode voucher (kosongkan jika tidak memakai voucher).
   - Program menampilkan rincian perhitungan dan struk transaksi, lalu menyimpannya ke `laporan_warkop_walikota.txt`.
5. Pilih **[2] TUTUP KASIR** untuk mengakhiri shift. Program membaca ulang `laporan_warkop_walikota.txt` dan menampilkan **Total Pendapatan Harian**.

File `laporan_warkop_walikota.txt` dibuat otomatis di folder kerja saat program dijalankan. Riwayat transaksi ditambahkan (mode append), sehingga rekap saat tutup kasir mencakup seluruh transaksi yang tersimpan. Hapus file tersebut jika ingin memulai rekap hari baru.

## Skenario Pengujian Voucher

Hapus `laporan_warkop_walikota.txt` sebelum menguji, lalu pesan 1 Kopi Susu Gula Aren (Rp 15.000):

| Kode voucher | Hasil validasi | Total bayar |
|---|---|---|
| `ABC13XYZ` | Valid (indeks 3 = `1`, indeks 4 = `3`, keduanya ganjil) | Rp 10.800 |
| `ABC12XYZ` | Tidak valid (indeks 4 = `2`, bilangan genap) | Rp 16.200 |
| *(kosong)* | Tidak memakai voucher | Rp 16.200 |

## Skenario Pengujian Diskon dan Pajak

Hapus `laporan_warkop_walikota.txt` sebelum menguji, lalu pesan 2 Kopi Susu Gula Aren dan 1 Es Teh Tarik:

| Komponen | Nilai |
|---|---|
| Subtotal (2 x Rp 15.000 + 1 x Rp 12.000) | Rp 42.000 |
| Diskon khusus (1 kelipatan Rp 35.000) | Rp 5.000 |
| Potongan voucher (tanpa voucher) | Rp 0 |
| Dasar pengenaan pajak | Rp 37.000 |
| Pajak restoran 4% (ada Es Teh Tarik) | Rp 1.480 |
| TOTAL BAYAR | Rp 38.480 |

## Skenario Pengujian Stok

Hapus `laporan_warkop_walikota.txt` sebelum menguji, lalu pesan **Pisang Epe Cokelat Keju** (Rp 18.000, stok awal 5 porsi):

| Tahap | Hasil yang diharapkan |
|---|---|
| Pelanggan pertama meminta 6 porsi | Ditolak: `Stok tidak cukup! Sisa stok Pisang Epe Cokelat Keju yang dapat dipesan: 5 porsi.` |
| Pelanggan pertama meminta 5 porsi lalu konfirmasi `y` | Diterima; stok Pisang Epe Cokelat Keju menjadi **STOK HABIS** |
| Pelanggan kedua memilih menu yang sama | `Maaf, stok Pisang Epe Cokelat Keju sudah habis.` |
| TUTUP KASIR setelah transaksi pertama | Diskon khusus Rp 10.000, pajak 8% Rp 6.400, **TOTAL BAYAR Rp 86.400**, **Total Pendapatan Harian Rp 86.400** |

## Alur Program

1. Program utama menampilkan menu utama dan melayani antrean pelanggan secara berulang dalam satu shift.
2. `hilmi_proses_pesanan` menampilkan menu beserta sisa stok, mengulang input kode menu dan jumlah porsi dengan validasi `isdigit()` serta rentang kode 1–4, memeriksa stok kumulatif per menu sehingga pesanan yang melebihi stok ditolak, meminta konfirmasi `y`/`t`, lalu mengurangi stok secara real-time hanya jika pesanan dikonfirmasi `y`.
3. `rehan_cek_voucher` memvalidasi kode voucher (mengembalikan `True`/`False`).
4. `naela_hitung_diskon_biaya` menghitung diskon khusus Rp 5.000 untuk setiap kelipatan subtotal Rp 35.000, potongan voucher Rp 5.000 jika voucher valid, dasar pengenaan pajak setelah potongan, pajak restoran 8% (menjadi 4% jika pesanan memuat Es Teh Tarik), dan total bayar.
5. `zhayyan_laporan_harian` mencetak struk, menyimpan transaksi ke file laporan, dan menampilkan rekap saat **TUTUP KASIR**.

## Catatan Kepatuhan Sintaks

Program hanya menggunakan konsep dasar Python: variabel, tipe data primitif, list paralel, string slicing/indexing dan method dasar, `if-elif-else`, `while`/`for`, fungsi (`def`), serta `open()`. Tidak menggunakan `import`, dictionary (`{}`), set, list comprehension, `lambda`, `try-except`, maupun OOP (`class`). Setiap fungsi utama diawali nama panggilan anggota pembuatnya dan dilengkapi komentar identitas pembuat.
