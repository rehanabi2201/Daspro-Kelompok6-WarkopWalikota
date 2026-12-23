# Naskah Presentasi Video — Kelompok 6

Naskah untuk video presentasi estafet **5–7 menit** (semua anggota on-cam, share screen kode dan terminal). Bagian dalam tanda kurung siku adalah **arahan kamera/terminal**, bukan untuk dibaca. Naskah boleh disesuaikan dengan gaya bicara masing-masing; yang penting jelaskan **alur logika**, bukan membaca sintaks baris per baris.

> Panduan detail kode dan skenario demo ada di `PANDUAN_PRESENTASI_DAN_PENJELASAN_KODE.md`.

---

## Peta Waktu dan Pembicara

| Waktu | Bagian | Pembicara |
|---|---|---|
| 00:00 – 00:20 | Pembuka dan aturan Kelompok 6 | Rehan (Ketua) |
| 00:20 – 01:20 | Fungsi Menu & Validasi Stok + demo stok habis | Hilmi |
| 01:20 – 02:20 | Fungsi Diskon & Pajak + demo Es Teh Tarik | Naela |
| 02:20 – 03:20 | Fungsi Validasi Voucher + demo valid/tidak valid | Rehan |
| 03:20 – 04:20 | Fungsi Struk & Laporan + demo TUTUP KASIR | Zhayyan |
| 04:20 – 04:30 | Pengantar tantangan live-edit | Rehan |
| 04:30 – 05:05 | Live-edit 1: Hilmi mengedit fungsi Rehan | Hilmi |
| 05:05 – 05:40 | Live-edit 2: Rehan mengedit fungsi Hilmi | Rehan |
| 05:40 – 06:15 | Live-edit 3: Naela mengedit fungsi Zhayyan | Naela |
| 06:15 – 06:50 | Live-edit 4: Zhayyan mengedit fungsi Naela | Zhayyan |
| 06:50 – 07:00 | Penutup | Rehan |

Sebelum mulai: hapus file lama `laporan_warkop_walikota.txt`, buka editor kode dan terminal di folder proyek, besarkan font, dan pastikan semua wajah tampil di Zoom/Google Meet.

---

## 1. Pembuka — Rehan (00:00 – 00:20)

*[Semua anggota on-cam. Rehan berbicara ke kamera, lalu mulai share screen.]*

> Selamat pagi, kami Kelompok 6 mata kuliah Dasar Pemrograman dengan proyek sistem kasir CLI Warkop Walikota berbasis Python murni. Saya Rehan, ketua kelompok, bersama Hilmi, Naela, dan Zhayyan. Aturan Kelompok 6: diskon Rp 5.000 setiap kelipatan subtotal Rp 35.000; voucher 8 karakter dengan karakter indeks ke-3 dan ke-4 angka ganjil memberi potongan Rp 5.000; pajak restoran 8%, menjadi 4% jika memesan Es Teh Tarik. Pertama, Hilmi akan menjelaskan fungsi menu dan validasi stok.

*[Rehan menyerahkan giliran; kamera tetap menampilkan semua anggota.]*

---

## 2. Hilmi — Fungsi Menu & Validasi Stok (00:20 – 01:20)

**Cue card:** 5 list paralel → loop tampil menu & input → validasi `isdigit()` & rentang → cek stok kumulatif → konfirmasi y/t → potong stok real-time → return 4 list pesanan.

### Naskah saat menjelaskan kode

> Terima kasih, Rehan. Saya Hilmi, pembuat fungsi `hilmi_proses_pesanan`. Fungsi ini menerima lima list paralel menu: kode, nama, kategori, harga, dan stok. Fungsi menampilkan daftar menu beserta sisa stok, lalu mengulang input kode menu dan jumlah porsi sampai kasir mengetik nol. Setiap input divalidasi: kode harus angka 1 sampai 4, jumlah porsi harus angka lebih dari nol; karena `try-except` dilarang, saya memakai `isdigit()` sebelum mengubah input menjadi angka agar input salah tidak membuat program crash. Sebelum menerima pesanan, fungsi menghitung porsi menu yang sama yang sudah dipesan, lalu membandingkannya dengan sisa stok; kalau melebihi stok, pesanan ditolak. Menu yang sama akan digabung jumlahnya. Setelah selesai memilih, muncul ringkasan dan konfirmasi `y` atau `t`. Stok baru dikurangi saat konfirmasi `y`, lalu fungsi mengembalikan empat list pesanan ke program utama.

### Aksi demo + narasi

*[Buka terminal, jalankan program, lalu ketik input berikut sambil menjelaskan.]*

```text
1
Hilmi
3
6
3
5
0
y
(kosong / Enter)
1
Pelanggan B
3
0
2
```

> Saya demo. Pelanggan pertama memesan menu 3, Pisang Epe Cokelat Keju, sebanyak enam porsi, padahal stoknya lima, sehingga langsung ditolak dan program tetap berjalan. Saya coba lagi lima porsi, diterima. Saya ketik nol untuk selesai, lalu konfirmasi `y`; stok Pisang Epe sekarang habis. Pelanggan kedua memilih menu 3 dan langsung mendapat pesan stok habis. Saya tutup kasir, Total Pendapatan Harian Rp 86.400. Selanjutnya Naela akan menjelaskan perhitungan diskon dan pajak.

*[Serahkan giliran ke Naela.]*

---

## 3. Naela — Fungsi Diskon & Pajak (01:20 – 02:20)

**Cue card:** kelipatan `// 35000` × Rp 5.000 → voucher valid Rp 5.000 → dasar pajak setelah diskon → cek Es Teh Tarik → 4% atau 8% → return diskon, voucher, pajak, total.

### Naskah saat menjelaskan kode

> Terima kasih, Hilmi. Saya Naela, pembuat fungsi `naela_hitung_diskon_biaya`. Fungsi ini menerima subtotal, list kode pesanan, list jumlah pesanan, dan status voucher valid dari Rehan. Pertama, diskon khusus Kelompok 6: subtotal dibagi bulat dengan Rp 35.000 untuk menghitung jumlah kelipatan, lalu dikali Rp 5.000. Kedua, jika voucher valid, ada potongan Rp 5.000. Dasar pengenaan pajak adalah subtotal setelah dikurangi diskon khusus dan potongan voucher. Fungsi kemudian memeriksa apakah pesanan mengandung Es Teh Tarik; jika ada, tarif pajak menjadi 4% karena diskon pajak 50%, jika tidak 8%. Pajak dihitung dengan pembagian bulat seratus, lalu total adalah dasar pajak ditambah pajak. Fungsi mencetak rincian dan mengembalikan diskon khusus, potongan voucher, pajak, dan total kepada program utama.

### Aksi demo + narasi

*[Jalankan program lalu ketik input berikut.]*

```text
1
Naela
1
2
2
1
0
y
(kosong / Enter)
2
```

> Saya demo dua Kopi Susu Gula Aren dan satu Es Teh Tarik. Subtotalnya Rp 42.000. Diskon khusus satu kelipatan Rp 35.000, jadi Rp 5.000. Karena voucher dikosongkan, potongannya nol. Dasar pajak Rp 37.000. Karena ada Es Teh Tarik, pajaknya 4% yaitu Rp 1.480, sehingga total bayar Rp 38.480, dan rekapnya juga Rp 38.480. Berikutnya Rehan akan mendemokan validasi voucher.

*[Serahkan giliran ke Rehan.]*

---

## 4. Rehan — Fungsi Validasi Voucher (02:20 – 03:20)

**Cue card:** `strip()` → panjang harus 8 → ambil indeks 3 dan 4 (0-based = karakter ke-4 & ke-5) → cek angka ganjil `13579` → return `True`/`False`.

### Naskah saat menjelaskan kode

> Terima kasih, Naela. Saya Rehan, pembuat fungsi `rehan_cek_voucher`. Fungsi ini memeriksa string kode voucher dan mengembalikan `True` atau `False`. Langkah pertama, spasi di awal dan akhir dibuang dengan `strip()`. Kedua, panjang kode harus tepat delapan karakter; jika tidak, langsung `False`. Ketiga, saya mengambil karakter pada indeks ke-3 dan indeks ke-4. Perlu diingat, indeks Python dimulai dari nol, jadi itu adalah karakter keempat dan kelima jika dihitung dari satu. Keduanya wajib angka ganjil, dicek dengan melihat apakah karakternya ada di dalam teks `13579`. Jika keduanya ganjil hasilnya `True`; selain itu `False`. Program utama hanya memanggil fungsi ini kalau voucher diisi; jika `True`, Naela memberi potongan Rp 5.000.

### Aksi demo + narasi

*[Jalankan program lalu ketik input berikut.]*

```text
1
Rehan
1
1
0
y
ABC13XYZ
1
Rehan Dua
1
1
0
y
ABC12XYZ
2
```

> Pelanggan pertama memesan satu Kopi Susu dengan voucher `ABC13XYZ`. Panjangnya delapan; indeks 3 adalah angka 1 dan indeks 4 adalah angka 3, keduanya ganjil, jadi voucher valid. Potongan Rp 5.000, dasar pajak Rp 10.000, pajak 8% Rp 800, total Rp 10.800. Pelanggan kedua memakai voucher `ABC12XYZ`; indeks 4 adalah angka 2, genap, jadi voucher tidak valid. Pajak 8% dari Rp 15.000 adalah Rp 1.200, total Rp 16.200. Saat tutup kasir, rekapnya Rp 27.000. Selanjutnya Zhayyan menjelaskan struk dan laporan.

*[Serahkan giliran ke Zhayyan.]*

---

## 5. Zhayyan — Fungsi Struk & Laporan (03:20 – 04:20)

**Cue card:** dua mode (`"struk"` / `"rekap"`) → susun baris struk → cetak → `open(..., "a")` tulis & tutup → mode rekap pastikan file ada → baca `readlines()` → jumlahkan baris `TOTAL BAYAR` → tampilkan Total Pendapatan Harian.

### Naskah saat menjelaskan kode

> Terima kasih, Rehan. Saya Zhayyan, pembuat fungsi `zhayyan_laporan_harian`. Fungsi ini punya dua mode melalui parameter opsi: `struk` dan `rekap`. Pada mode struk, saya menyusun baris-baris struk dalam sebuah list: header, nama pelanggan, setiap item dengan jumlah kali harga, lalu subtotal, diskon khusus, potongan voucher, pajak, dan total bayar. Baris-baris itu dicetak ke terminal, lalu file `laporan_warkop_walikota.txt` dibuka dengan mode append, ditulis semua barisnya, dan ditutup. Karena mode append, riwayat transaksi lama tidak tertimpa. Pada mode rekap, saya pastikan file ada dengan membuka mode append lalu menutupnya, sehingga tidak error jika file belum ada. Setelah itu file dibuka mode baca, semua baris dibaca, dan hanya baris yang diawali `TOTAL BAYAR` yang dijumlahkan setelah tanda `Rp` dihapus beserta titik ribuan. Hasilnya jumlah transaksi dan Total Pendapatan Harian.

### Aksi demo + narasi

*[Jalankan program lalu ketik input berikut.]*

```text
1
Zhayyan
1
1
3
1
2
1
0
y
ABC13XYZ
2
```

> Saya demo satu Kopi Susu, satu Pisang Epe, dan satu Es Teh Tarik. Subtotal Rp 45.000, diskon khusus Rp 5.000, voucher valid Rp 5.000, dasar pajak Rp 35.000, pajak 4% Rp 1.400, total bayar Rp 36.400. Struk lengkap tercetak dan tersimpan di file laporan. Saya buka file `laporan_warkop_walikota.txt` di editor untuk menunjukkan isinya. Setelah itu saya pilih TUTUP KASIR: muncul jumlah transaksi satu dan Total Pendapatan Harian Rp 36.400. Selanjutnya kita masuk ke tantangan live-edit silang.

*[Tunjukkan isi file laporan di editor, lalu kembali ke terminal.]*

---

## 6. Pengantar Live-Edit — Rehan (04:20 – 04:30)

> Sekarang tantangan live-edit silang. Setiap anggota akan mengubah satu bagian kecil pada fungsi milik anggota lain secara langsung, menjalankan ulang program untuk melihat efeknya, lalu mengembalikan kode seperti semula. Saya mulai dengan Hilmi yang mengedit fungsi voucher milik saya.

---

## 7. Live-Edit 1 — Hilmi mengedit fungsi Rehan (04:30 – 05:05)

**File/baris target:** `rehan_cek_voucher`, baris 185.  
**Perubahan:** `"13579"` → `"02468"` pada kedua pengecekan.

*[Aksi: buka bagian fungsi `rehan_cek_voucher`, ubah kedua `"13579"` menjadi `"02468"`, simpan.]*

> Saya mengubah syarat angka ganjil di fungsi voucher milik Rehan menjadi angka genap, yaitu `13579` menjadi `02468`. Sebelum diubah, voucher `ABC24XYZ` akan ditolak dan totalnya Rp 16.200. Sekarang saya jalankan ulang.

```text
1
Hilmi
1
1
0
y
ABC24XYZ
2
```

> Sekarang voucher `ABC24XYZ` valid, mendapat potongan Rp 5.000, pajak Rp 800, dan totalnya berubah menjadi Rp 10.800. Saya kembalikan kode ke semula dengan Ctrl+Z, simpan, dan silakan Rehan melanjutkan.

*[Aksi: Ctrl+Z untuk mengembalikan kode, simpan file.]*

---

## 8. Live-Edit 2 — Rehan mengedit fungsi Hilmi (05:05 – 05:40)

**File/baris target:** `hilmi_proses_pesanan`, baris 111.  
**Perubahan:** `- hilmi_jumlah_pesanan[hilmi_i]` → `- 1`.

*[Aksi: buka bagian pengurangan stok di fungsi Hilmi, ubah pengurangnya menjadi `- 1`, simpan.]*

> Saya mengubah pengurangan stok di fungsi milik Hilmi. Normalnya, memesan dua Kopi Susu mengurangi stok dari sepuluh menjadi delapan. Sekarang saya ubah agar stok hanya berkurang satu berapa pun jumlah pesanannya. Saya jalankan program.

```text
1
Rehan
1
2
0
y
(kosong / Enter)
1
Cek
0
2
```

> Setelah memesan dua Kopi Susu dan konfirmasi, pelanggan berikutnya melihat sisa stok Kopi Susu sembilan porsi, bukan delapan. Ini membuktikan baris pengurangan stok itulah yang mengatur stok real-time. Saya kembalikan kode seperti semula.

*[Aksi: Ctrl+Z, simpan file.]*

---

## 9. Live-Edit 3 — Naela mengedit fungsi Zhayyan (05:40 – 06:15)

**File/baris target:** `zhayyan_laporan_harian`, baris 204.  
**Perubahan:** judul `WARKOP WALIKOTA - STRUK TRANSAKSI` → `WARKOP WALIKOTA - STRUK RESMI`.

*[Aksi: buka bagian penyusunan baris struk di fungsi Zhayyan, ubah teks judul, simpan.]*

> Saya mengubah judul struk di fungsi milik Zhayyan dari `STRUK TRANSAKSI` menjadi `STRUK RESMI`. Saya jalankan satu transaksi untuk melihat hasilnya.

```text
1
Naela
1
1
0
y
(kosong / Enter)
2
```

> Judul struk di terminal berubah menjadi `WARKOP WALIKOTA - STRUK RESMI`, dan karena baris yang sama yang ditulis ke file laporan, isi file juga ikut berubah. Saya kembalikan kode ke semula.

*[Aksi: Ctrl+Z, simpan file.]*

---

## 10. Live-Edit 4 — Zhayyan mengedit fungsi Naela (06:15 – 06:50)

**File/baris target:** `naela_hitung_diskon_biaya`, baris 130.  
**Perubahan:** `* 5000` → `* 6000`.

*[Aksi: buka bagian diskon khusus di fungsi Naela, ubah `5000` menjadi `6000`, simpan.]*

> Saya mengubah pengali diskon khusus di fungsi milik Naela dari Rp 5.000 menjadi Rp 6.000 per kelipatan. Saya jalankan lagi pesanan dua Kopi Susu dan satu Es Teh Tarik.

```text
1
Zhayyan
1
2
2
1
0
y
(kosong / Enter)
2
```

> Sebelumnya diskonnya Rp 5.000 dan total Rp 38.480. Sekarang diskonnya menjadi Rp 6.000, dasar pajak Rp 36.000, pajak 4% Rp 1.440, dan total berubah menjadi Rp 37.440. Saya kembalikan kode ke semula.

*[Aksi: Ctrl+Z, simpan file.]*

---

## 11. Penutup — Rehan (06:50 – 07:00)

*[Semua anggota on-cam. Tampilkan kembali kode yang sudah utuh dan terminal.]*

> Demikian presentasi Kelompok 6. Empat fungsi utama sudah kami jelaskan dan demokan, termasuk validasi stok, diskon dan pajak, voucher, serta laporan harian. Semua perubahan live-edit sudah dikembalikan seperti semula dan program berjalan normal. Terima kasih.

---

## Cue Card Ringkas (Boleh Dicetak/Disimpan di Dekat Kamera)

**Rehan — Pembuka & Transisi**
- Perkenalan kelompok + 3 aturan Kelompok 6.
- Pindahkan ke Hilmi → Naela → Rehan → Zhayyan.
- Pengantar live-edit: ubah fungsi anggota lain, jalankan ulang, kembalikan.

**Hilmi — `hilmi_proses_pesanan`**
- 5 list paralel; tampil menu + stok; loop input sampai 0.
- Validasi `isdigit()`, rentang kode, jumlah > 0; cek stok kumulatif.
- Konfirmasi y/t; stok dipotong hanya saat y; return 4 list.
- Demo: 6 ditolak, 5 diterima, pelanggan kedua stok habis; total Rp 86.400.
- Live-edit: `"13579"` → `"02468"` di fungsi Rehan; voucher `ABC24XYZ` jadi valid; total 16.200 → 10.800.

**Naela — `naela_hitung_diskon_biaya`**
- Diskon `(subtotal // 35000) * 5000`; voucher valid Rp 5.000.
- Dasar pajak = subtotal − diskon − voucher; Es Teh Tarik → 4%, selain itu 8%.
- Return diskon, voucher, pajak, total.
- Demo: 2 Kopi + 1 Es Teh; subtotal 42.000, diskon 5.000, pajak 1.480, total 38.480.
- Live-edit: `* 5000` → `* 6000` di fungsi Naela; diskon 6.000, total 37.440.

**Rehan — `rehan_cek_voucher`**
- `strip()`; panjang wajib 8; indeks 3 & 4 (0-based) wajib ada di `13579`.
- Return `True`/`False`; potongan Rp 5.000 dihitung di fungsi Naela.
- Demo: `ABC13XYZ` valid → total 10.800; `ABC12XYZ` tidak valid → total 16.200; rekap 27.000.
- Live-edit: `- hilmi_jumlah_pesanan[hilmi_i]` → `- 1` di fungsi Hilmi; sisa stok 9 bukan 8.

**Zhayyan — `zhayyan_laporan_harian`**
- Mode `struk`: susun baris, cetak, append ke `laporan_warkop_walikota.txt`.
- Mode `rekap`: pastikan file ada (mode `a` lalu tutup), baca `r`, jumlahkan baris `TOTAL BAYAR`.
- Demo: subtotal 45.000, diskon 5.000, voucher 5.000, pajak 1.400, total 36.400; TUTUP KASIR → rekap 36.400.
- Live-edit: judul struk `STRUK TRANSAKSI` → `STRUK RESMI` di fungsi Zhayyan.

**Penutup**
- Semua fungsi dijelaskan, demo sesuai aturan, kode dikembalikan, program normal, terima kasih.
