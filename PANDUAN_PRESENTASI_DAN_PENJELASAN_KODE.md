# Panduan Presentasi & Penjelasan Kode — Kelompok 6

Panduan ini dipakai untuk **video presentasi estafet 5–7 menit** (semua anggota on-cam, share screen kode dan terminal). Fokus penjelasan adalah **alur logika**, bukan membaca sintaks baris per baris.

> Naskah bicara lengkap per anggota tersedia di [NASKAH_PRESENTASI_TIAP_ANGGOTA.md](NASKAH_PRESENTASI_TIAP_ANGGOTA.md).
>
> Nomor baris mengacu pada file `TugasAkhir_Kelompok6_WarkopWalikota.py` saat panduan ini dibuat. Jika ada penambahan baris, gunakan nama fungsi/variabel sebagai patokan.

---

## 0. Persiapan Sebelum Merekam

- [ ] Lengkapi NIM seluruh anggota di header `.py`, komentar fungsi, dan README.
- [ ] Hapus file lama `laporan_warkop_walikota.txt` (jika ada) supaya demo dimulai dari laporan kosong.
- [ ] Buka dua jendela: **editor kode** dan **terminal** di folder proyek.
- [ ] Besarkan font terminal/editor agar terbaca di video.
- [ ] Uji dulu perintah: `python TugasAkhir_Kelompok6_WarkopWalikota.py`.
- [ ] Rekam lewat Zoom/Google Meet: wajah **semua anggota tampil bersamaan** + share screen.
- [ ] Siapkan skenario input demo (bagian 3–6) di catatan masing-masing.
- [ ] Durasi total 5–7 menit; unggah ke YouTube (Unlisted) atau Google Drive.

### Pembagian waktu yang disarankan

| Waktu | Bagian | Penanggung Jawab |
|---|---|---|
| 00:00 – 00:20 | Pembuka: perkenalan kelompok, aturan Kelompok 6, urutan fungsi | Rehan (Ketua) |
| 00:20 – 01:20 | Fungsi Menu & Validasi Stok + demo stok habis | Hilmi |
| 01:20 – 02:20 | Fungsi Diskon & Pajak + demo diskon dan Es Teh Tarik | Naela |
| 02:20 – 03:20 | Fungsi Validasi Voucher + demo voucher valid/tidak valid | Rehan |
| 03:20 – 04:20 | Fungsi Struk & Laporan + demo `TUTUP KASIR` | Zhayyan |
| 04:20 – 04:30 | Transisi ke tantangan live-edit | Rehan |
| 04:30 – 07:00 | Live-edit silang (4 edit × ±35 detik) + penutup | Semua bergiliran |

---

## 1. Alur Besar Program (Wajib Dipahami Semua Anggota)

Data menu disimpan dalam **5 list paralel** (baris 14–18). Satu indeks mewakili satu menu yang sama:

| Indeks | `kode_menu` | `nama_menu` | `kategori_menu` | `harga_menu` | `stok_menu` |
|---|---|---|---|---|---|
| 0 | 1 | Kopi Susu Gula Aren | Minuman Dingin | 15000 | 10 |
| 1 | 2 | Es Teh Tarik | Minuman Dingin | 12000 | 8 |
| 2 | 3 | Pisang Epe Cokelat Keju | Makanan | 18000 | 5 |
| 3 | 4 | Jalangkote (isi 3) | Makanan | 10000 | 12 |

Alur program utama (baris 262–316):

```text
Program utama (while True)
│
├─ [1] Layani Pelanggan
│   ├─ input nama pelanggan (kosong -> "Pelanggan")
│   ├─ hilmi_proses_pesanan(...)  -> mengembalikan 4 list pesanan
│   ├─ hitung subtotal = jumlah x harga tiap item
│   ├─ input kode voucher
│   │   ├─ kosong -> voucher_valid = False
│   │   └─ diisi  -> rehan_cek_voucher(kode) -> True / False
│   ├─ naela_hitung_diskon_biaya(...) -> [diskon, potongan voucher, pajak, total]
│   └─ zhayyan_laporan_harian("struk", ...) -> cetak struk + append file laporan
│
└─ [2] TUTUP KASIR
    └─ zhayyan_laporan_harian("rekap", ...) -> baca file + Total Pendapatan Harian
```

Poin yang bisa diucapkan saat pembuka:

- Program melayani antrean pelanggan berulang dalam satu shift.
- Empat fungsi utama dibuat oleh empat anggota berbeda dan saling terhubung lewat nilai parameter dan `return`.
- Aturan Kelompok 6: diskon Rp 5.000 setiap kelipatan subtotal Rp 35.000; voucher 8 karakter dengan indeks ke-3 dan ke-4 angka ganjil (potongan Rp 5.000); pajak restoran 8%, menjadi 4% jika membeli Es Teh Tarik.

---

## 2. Anggota 1 — Hilmi Fauzi

**Fungsi:** `hilmi_proses_pesanan` (baris 31–116)  
**Tugas:** menampilkan menu, mengulang input pesanan, memvalidasi stok, dan mengurangi stok secara real-time setelah pesanan dikonfirmasi.

### Langkah menjelaskan kode (urutan bicara)

1. **Tujuan & parameter (baris 31).** Sebutkan fungsi menerima 5 list paralel: kode, nama, kategori, harga, dan stok menu.
2. **Siapkan wadah pesanan (baris 32–36).** Fungsi menyiapkan 4 list kosong (kode, nama, jumlah, harga pesanan) dan penanda `hilmi_selesai = False` untuk mengulang input.
3. **Loop tampil menu (baris 38–48).** `while not hilmi_selesai` menampilkan menu. Jika stok > 0 tampil "sisa stok ... porsi"; jika 0 tampil "STOK HABIS". Harga diformat bertitik dengan `format(..., ",d").replace(",", ".")`.
4. **Validasi kode menu berlapis (baris 49–58).**
   - Input `"0"` -> selesai memilih menu.
   - Bukan angka (`not isdigit()`) -> tampil pesan, tidak crash.
   - Angka di luar 1–4 -> "Kode menu tidak ditemukan!".
5. **Cek stok habis (baris 60–62).** Kode dikurangi 1 untuk mendapat indeks list (`hilmi_posisi = hilmi_pilihan - 1`). Jika stok <= 0, pesanan ditolak dengan pesan.
6. **Validasi jumlah porsi (baris 64–68).** Harus angka dan lebih dari 0.
7. **Cek stok kumulatif (baris 70–77).** Sebelum menerima, fungsi menghitung porsi menu yang sama yang sudah masuk daftar pesanan (`hilmi_sudah_dipesan`), lalu `hilmi_sisa_stok = stok - sudah_dipesan`. Jika jumlah melebihi sisa stok -> ditolak tanpa crash. Ini mencegah satu pelanggan memesan menu yang sama dua kali melebihi stok.
8. **Simpan pesanan (baris 79–88).** Menu baru -> append ke 4 list pesanan. Menu yang sama -> jumlahnya digabung.
9. **Jika tidak ada pesanan (baris 90–92).** Mengembalikan list kosong.
10. **Ringkasan & konfirmasi (baris 94–106).** Menampilkan ringkasan item lalu meminta `y`/`t`; input selain itu ditolak dan ditanya ulang.
11. **Konfirmasi & potong stok real-time (baris 108–113).** Jika `y`, stok menu di list `hilmi_stok` dikurangi sesuai jumlah pesanan (`kode - 1`), lalu fungsi mengembalikan 4 list pesanan.
12. **Batal (baris 114–116).** Jika `t`, stok tidak berubah dan fungsi mengembalikan list kosong.

### Kalimat kunci yang diucapkan

- "Fungsi saya adalah gerbang pertama yang memastikan pesanan valid dan stok cukup sebelum transaksi dihitung."
- "Karena `try-except` dilarang, validasi input angka memakai `isdigit()` sebelum diubah dengan `int()`."
- "Stok hanya dikurangi setelah konfirmasi `y`; kalau batal, stok tetap."

### Demo wajib: stok berlebih lalu stok habis

Input yang diketik (satu per baris):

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

Urutan kejadian yang dijelaskan:

1. Pilih menu 3 (Pisang Epe Cokelat Keju, stok 5), minta 6 -> **ditolak**: "Stok tidak cukup! Sisa stok ... 5 porsi."
2. Pilih menu 3 lagi, minta 5 -> diterima. Ketik `0`, konfirmasi `y` -> stok Pisang Epe menjadi **STOK HABIS**. Voucher dikosongkan (Enter).
3. Pelanggan kedua: menu menampilkan Pisang Epe **STOK HABIS**. Pilih 3 -> "Maaf, stok ... sudah habis." Ketik `0`, lalu `2` untuk tutup kasir.

Hasil yang muncul: subtotal Rp 90.000, diskon Rp 10.000 (2 kelipatan), pajak 8% Rp 6.400, **TOTAL Rp 86.400**, dan rekap Rp 86.400.

### Jika fungsi saya diedit saat live-edit

Siapkan penjelasan: perubahan pada pengecekan `hilmi_sisa_stok`, batas `isdigit()`, atau baris pengurangan stok akan langsung mengubah apakah pesanan diterima dan berapa sisa stok yang tampil untuk pelanggan berikutnya.

---

## 3. Anggota 2 — Naela

**Fungsi:** `naela_hitung_diskon_biaya` (baris 128–166)  
**Tugas:** menghitung diskon khusus Kelompok 6, potongan voucher, pajak restoran, dan total bayar.

### Langkah menjelaskan kode (urutan bicara)

1. **Tujuan & parameter (baris 128).** Fungsi menerima subtotal, list kode pesanan, list jumlah pesanan, dan `naela_voucher_valid` (boolean dari fungsi Rehan).
2. **Diskon khusus (baris 129–130).** `naela_kelipatan = naela_subtotal // 35000` (pembagian bulat menghitung berapa kelipatan Rp 35.000), lalu `naela_diskon_khusus = naela_kelipatan * 5000`. Contoh: 42.000 // 35.000 = 1 -> Rp 5.000; 70.000 -> 2 -> Rp 10.000.
3. **Potongan voucher (baris 132–135).** Jika `naela_voucher_valid` bernilai `True`, potongan Rp 5.000; jika tidak, Rp 0.
4. **Dasar pengenaan pajak (baris 137–139).** `subtotal - diskon khusus - potongan voucher`. Jika hasilnya negatif, dibuat 0 sebagai pengaman.
5. **Deteksi Es Teh Tarik (baris 141–144).** Menelusuri list pesanan; jika ada kode menu 2 dengan jumlah > 0, `naela_ada_es_teh_tarik = True`.
6. **Tarif pajak (baris 146–151).** Jika ada Es Teh Tarik -> 4% (8% didiskon 50%); jika tidak -> 8%.
7. **Hitung pajak & total (baris 153–154).** `pajak = (dasar * persen) // 100`, `total = dasar + pajak`.
8. **Tampilkan rincian (baris 156–165).** Mencetak subtotal, diskon khusus, potongan voucher, dasar pajak, pajak, dan total bayar.
9. **Nilai balik (baris 166).** Mengembalikan list `[diskon khusus, potongan voucher, pajak, total]` yang dipakai program utama untuk struk.

### Kalimat kunci yang diucapkan

- "Saya menghitung dua jenis potongan: diskon khusus kelipatan Rp 35.000 dan potongan voucher Rp 5.000."
- "Pajak dihitung dari subtotal yang sudah dikurangi diskon khusus dan voucher."
- "Jika pesanan mengandung Es Teh Tarik, tarif pajak otomatis turun dari 8% menjadi 4%."

### Demo: diskon + pajak Es Teh Tarik

Input:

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

Perhitungan yang dijelaskan:

- 2 Kopi Susu Gula Aren = Rp 30.000; 1 Es Teh Tarik = Rp 12.000 -> **subtotal Rp 42.000**.
- Diskon khusus = 1 × Rp 5.000 = **Rp 5.000**.
- Voucher kosong -> **Rp 0**.
- Dasar pajak = 42.000 − 5.000 = **Rp 37.000**.
- Ada Es Teh Tarik -> pajak 4% = **Rp 1.480**.
- **TOTAL BAYAR = Rp 38.480**; rekap saat tutup kasir Rp 38.480.

Pembanding (bisa disebut tanpa dijalankan): tanpa Es Teh Tarik pajaknya 8% = Rp 2.960 dan totalnya Rp 39.960.

### Jika fungsi saya diedit saat live-edit

Jika konstanta `5000` diganti menjadi `6000`, diskon per kelipatan berubah dan total ikut berubah. Jika baris `naela_persen_pajak = 4`/`8` diubah, nominal pajak dan total berubah; laporkan angka barunya saat demo.

---

## 4. Anggota 3 — Rehan Abiginiung (Ketua)

**Fungsi:** `rehan_cek_voucher` (baris 179–187)  
**Tugas:** memvalidasi kode voucher sesuai aturan manipulasi string Kelompok 6 dan mengembalikan `True`/`False`.

### Langkah menjelaskan kode (urutan bicara)

1. **Tujuan & parameter (baris 179).** Fungsi menerima satu string `rehan_kode_voucher`.
2. **Bersihkan spasi tepi (baris 180).** `.strip()` menghapus spasi/keterangan tak sengaja di awal/akhir kode.
3. **Cek panjang (baris 181–182).** Jika panjang tidak tepat 8 karakter -> langsung `return False`.
4. **Ambil karakter indeks ke-3 dan ke-4 (baris 183–184).** `rehan_kode[3]` dan `rehan_kode[4]`. Jelaskan bahwa indeks Python mulai dari 0, sehingga yang diperiksa adalah karakter ke-4 dan ke-5 jika dihitung dari 1. Ini sesuai aturan Kelompok 6.
5. **Cek angka ganjil (baris 185–186).** `in "13579"` memastikan karakter termasuk angka ganjil. Jika keduanya ganjil -> `return True`.
6. **Selain itu (baris 187).** `return False`.
7. **Hubungan dengan program utama (baris 293–302).** Program hanya memanggil fungsi ini jika voucher diisi. Jika `True`, tampil "Voucher VALID!" dan Naela memberi potongan Rp 5.000; jika `False`, tampil "Voucher TIDAK VALID!".

### Kalimat kunci yang diucapkan

- "Validasi voucher murni manipulasi string: cek panjang 8, lalu cek dua posisi karakter."
- "Karena indeks string Python dimulai dari 0, indeks 3 dan 4 berarti karakter keempat dan kelima."
- "Fungsi ini hanya mengembalikan boolean; pemberian potongan Rp 5.000 dihitung oleh fungsi Naela berdasarkan nilai boolean tersebut."

### Demo: voucher valid vs tidak valid

Input:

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

Penjelasan tiap pelanggan:

1. Pelanggan pertama pesan 1 Kopi Susu (Rp 15.000), voucher **`ABC13XYZ`**:
   - Panjang 8: `A B C 1 3 X Y Z`.
   - Indeks 3 = `1` (ganjil), indeks 4 = `3` (ganjil) -> **VALID**.
   - Potongan Rp 5.000; dasar pajak Rp 10.000; pajak 8% Rp 800; **total Rp 10.800**.
2. Pelanggan kedua pesan 1 Kopi Susu, voucher **`ABC12XYZ`**:
   - Indeks 3 = `1`, indeks 4 = `2` (genap) -> **TIDAK VALID**.
   - Tanpa potongan; pajak 8% Rp 1.200; **total Rp 16.200**.
3. TUTUP KASIR -> rekap **Rp 27.000**.

Contoh tambahan untuk tanya jawab: `AB13XYZW` tidak valid karena indeks 4 adalah `X`; `AB13XYZ` tidak valid karena hanya 7 karakter.

### Jika fungsi saya diedit saat live-edit

Contoh dari PDF: Anggota 1 (Hilmi) mengubah daftar angka ganjil `"13579"` di fungsi saya. Jelaskan bahwa perubahan itu mengubah aturan kelayakan karakter sehingga voucher yang tadinya valid bisa ditolak atau sebaliknya.

---

## 5. Anggota 4 — Zhayyan Algusghairil

**Fungsi:** `zhayyan_laporan_harian` (baris 200–256)  
**Tugas:** mencetak struk, menyimpan riwayat transaksi ke `laporan_warkop_walikota.txt` (mode append), dan membaca ulang file untuk menampilkan Total Pendapatan Harian saat **TUTUP KASIR**.

### Langkah menjelaskan kode (urutan bicara)

Fungsi memiliki 2 mode berdasarkan parameter `zhayyan_opsi`: `"struk"` dan `"rekap"`.

**A. Mode `"struk"` (baris 201–231)**

1. Siapkan list `zhayyan_baris` untuk menampung semua baris struk (baris 202).
2. Tambahkan header, nama pelanggan, dan garis pemisah (baris 203–207).
3. Loop tiap item pesanan: hitung subtotal item `jumlah × harga`, format harga bertitik, lalu tambahkan nama menu dan baris `jumlah x Rp harga = Rp subtotal` (baris 208–213).
4. Tambahkan ringkasan: subtotal, diskon khusus, potongan voucher, pajak restoran, garis, dan `TOTAL BAYAR` (baris 214–221).
5. Cetak seluruh baris ke terminal dengan loop `print` (baris 223–224).
6. Buka file `laporan_warkop_walikota.txt` dengan mode **`"a"` (append)** (baris 226). Tulis setiap baris + newline, tambah satu baris kosong sebagai pemisah transaksi, lalu `close()` (baris 227–230). Mode append membuat riwayat lama tidak tertimpa.

**B. Mode `"rekap"` (baris 233–254)**

1. Pastikan file ada: buka dengan mode `"a"` lalu langsung tutup (baris 234–235). Jika file belum pernah dibuat, mode `"a"` membuat file kosong sehingga tidak error saat dibaca (pengganti `try-except` yang dilarang).
2. Buka file mode `"r"`, baca semua baris dengan `readlines()`, lalu tutup (baris 236–238).
3. Siapkan penghitung jumlah transaksi dan total pendapatan, mulai dari 0 (baris 240–241).
4. Loop semua baris file (baris 242–248):
   - `.strip()` membersihkan spasi/newline.
   - Hanya baris yang diawali `"TOTAL BAYAR"` yang dihitung.
   - `split("Rp")` mengambil bagian setelah "Rp", menghapus titik ribuan dengan `.replace(".", "")`, lalu `int()` untuk menjumlahkan.
   - Jumlah transaksi ditambah 1 setiap baris total ditemukan.
5. Tampilkan jumlah transaksi dan **Total Pendapatan Harian** (baris 250–254).
6. Jika opsi tidak dikenali, tampil pesan (baris 255–256).

### Kalimat kunci yang diucapkan

- "Satu fungsi punya dua mode: mencetak/menyimpan struk dan merekap laporan harian."
- "Mode `a` berarti append, jadi transaksi baru ditambahkan di bawah riwayat lama."
- "Saat rekap, program membaca ulang file lalu menjumlahkan semua baris `TOTAL BAYAR`."

### Demo: struk, file laporan, dan TUTUP KASIR

Input:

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

Perhitungan yang dijelaskan:

- 1 Kopi Susu Rp 15.000 + 1 Pisang Epe Rp 18.000 + 1 Es Teh Tarik Rp 12.000 = **subtotal Rp 45.000**.
- Diskon khusus 1 kelipatan = **Rp 5.000**; voucher valid = **Rp 5.000**.
- Dasar pajak = Rp 35.000; ada Es Teh Tarik -> pajak 4% = **Rp 1.400**.
- **TOTAL BAYAR = Rp 36.400**.

Tunjukkan di layar:

1. Struk lengkap tercetak di terminal (nama pelanggan, 3 item, subtotal, diskon, voucher, pajak, total).
2. Buka file `laporan_warkop_walikota.txt` di editor untuk menunjukkan isi struk tersimpan.
3. Pilih `2` (TUTUP KASIR) -> muncul "Jumlah transaksi: 1" dan "Total Pendapatan Harian : Rp 36.400".

Bisa ditambahkan penjelasan: jika ada pelanggan kedua, struknya ditambahkan ke file yang sama dan rekap menjumlahkan keduanya.

### Jika fungsi saya diedit saat live-edit

Perubahan pada teks judul struk terlihat langsung di terminal dan file. Perubahan pada baris `TOTAL BAYAR` atau pemisah `"Rp"` akan memengaruhi pembacaan rekap karena rekap mencari pola baris tersebut.

---

## 6. Tantangan Live-Edit Silang (04:30–07:00)

Aturan: setiap anggota wajib melakukan **1 perubahan kecil pada fungsi milik anggota lain secara langsung di kamera**, menyimpan file, menjalankan ulang program, menunjukkan efeknya, lalu mengembalikan kode seperti semula (`Ctrl+Z`). Jelaskan singkat apa yang diubah dan dampaknya.

| Pelaku edit | Fungsi target (pemilik) | Perubahan kecil | Skenario uji singkat | Efek yang terlihat |
|---|---|---|---|---|
| **Hilmi** | `rehan_cek_voucher` (Rehan), baris 185 | Ubah `"13579"` menjadi `"02468"` di kedua pengecekan | `1`, nama, `1`, `1`, `0`, `y`, voucher `ABC24XYZ`, `2` | Sebelum edit voucher `ABC24XYZ` tidak valid (total Rp 16.200); setelah edit menjadi valid (total Rp 10.800) |
| **Rehan** | `hilmi_proses_pesanan` (Hilmi), baris 111 | Ubah `- hilmi_jumlah_pesanan[hilmi_i]` menjadi `- 1` | `1`, nama, `1`, `2`, `0`, `y`, Enter, `1`, `Cek`, `0`, `2` | Tanpa edit sisa stok Kopi menjadi 8; setelah edit hanya berkurang 1 sehingga tampil sisa stok 9 untuk pelanggan berikutnya |
| **Naela** | `zhayyan_laporan_harian` (Zhayyan), baris 204 | Ubah judul `WARKOP WALIKOTA - STRUK TRANSAKSI` menjadi `WARKOP WALIKOTA - STRUK RESMI` | `1`, nama, `1`, `1`, `0`, `y`, Enter, `2` | Judul struk di terminal dan file laporan berubah |
| **Zhayyan** | `naela_hitung_diskon_biaya` (Naela), baris 130 | Ubah `* 5000` menjadi `* 6000` | `1`, nama, `1`, `2`, `2`, `1`, `0`, `y`, Enter, `2` | Diskon menjadi Rp 6.000; total berubah dari Rp 38.480 menjadi Rp 37.440 |

Setelah masing-masing selesai: kembalikan kode ke versi asli, lalu ucapkan "kode sudah dikembalikan seperti semula". Jika ada waktu lebih, tunjukkan sekali lagi bahwa program berjalan normal.

---

## 7. Tips Menjelaskan Kode Tanpa Membaca Sintaks

Gunakan pola **Tujuan → Cara kerja → Hasil** untuk setiap blok kode:

1. **Tujuan:** "Blok ini bertugas untuk ..."
2. **Cara kerja:** tunjuk blok kode dan jelaskan logikanya dengan bahasa sendiri (bukan membaca `print`, `if`, `for` kata per kata).
3. **Hasil:** "Setelah blok ini, nilai/variabel ... menjadi ..."

Hindari:
- Membaca kode baris per baris seperti membaca teks.
- Menyebut istilah tanpa menjelaskan fungsinya.

Gunakan analogi sederhana:
- **List paralel** = tabel dengan kolom-kolom terpisah tetapi nomor barisnya sama.
- **Indeks mulai 0** = urutan dimulai dari nol, seperti nomor array di Python.
- **Mode append `"a"`** = menumpuk struk baru di bawah struk lama.
- **`//`** = pembagian yang mengambil jumlah kelipatan bulat.

---

## 8. Tanya Jawab yang Sering Muncul

| Pertanyaan | Jawaban singkat |
|---|---|
| Kenapa memakai list paralel, bukan dictionary? | Aturan tugas melarang dictionary; list paralel menghubungkan data menu lewat indeks yang sama. |
| Kenapa tidak memakai `try-except` saat input? | `try-except` dilarang; validasi input memakai `.isdigit()` sebelum `int()` agar input salah tidak membuat program crash. |
| Kenapa voucher mengecek indeks 3 dan 4? | Aturan Kelompok 6 menyebut indeks ke-3 dan ke-4; indeks string Python dimulai dari 0 sehingga menunjuk karakter ke-4 dan ke-5. |
| Bagaimana jika voucher kosong? | Program utama menganggap tidak memakai voucher (`voucher_valid = False`), sehingga potongan voucher Rp 0. |
| Bagaimana stok bisa berubah untuk pelanggan berikutnya? | `stok_menu` adalah list yang bersifat mutable; fungsi Anggota 1 mengurangi isi list tersebut langsung, sehingga perubahan terlihat oleh pemanggilan berikutnya dalam shift yang sama. |
| Bagaimana jika file laporan belum ada saat TUTUP KASIR? | Mode `"a"` membuat file kosong terlebih dahulu, lalu file dibaca dengan mode `"r"`; hasilnya jumlah transaksi 0 dan Total Pendapatan Harian Rp 0. |
| Kenapa laporan memakai mode append? | Agar riwayat transaksi lama tidak hilang dan rekap membaca seluruh transaksi yang tersimpan. |
| Bagaimana pajak dihitung? | Dari subtotal setelah diskon khusus dan potongan voucher; tarif 8%, menjadi 4% jika pesanan mengandung Es Teh Tarik. |
| Apa fungsi `return` di tiap fungsi? | Mengirim hasil ke program utama: fungsi 1 mengirim 4 list pesanan, fungsi 2 mengirim nominal diskon/pajak/total, fungsi 3 mengirim `True`/`False`, fungsi 4 mencetak dan menulis/membaca file. |
| Kenapa tidak boleh ada `import`? | Batasan sintaks tugas; seluruh kebutuhan program cukup memakai fungsi bawaan Python dasar dan `open()`. |

---

## 9. Checklist Akhir Sebelum Unggah

- [ ] Semua anggota on-cam dan bicara sesuai porsi waktu.
- [ ] Demo **stok habis**, **voucher valid**, dan **pembacaan laporan saat TUTUP KASIR** terlihat di video.
- [ ] Live-edit silang dilakukan 4 anggota dan kode dikembalikan seperti semula.
- [ ] Durasi video 5–7 menit.
- [ ] Repositori GitHub private `Daspro-Kelompok6-WarkopWalikota` berisi `TugasAkhir_Kelompok6_WarkopWalikota.py` dan `README.md`, dengan riwayat commit bertahap dari akun masing-masing anggota.
- [ ] NIM semua anggota sudah terisi.
- [ ] Tautan repositori dan video dikumpulkan di LMS.
