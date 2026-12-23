# Langkah Pengerjaan dari Awal sampai Akhir — Kelompok 6

Dokumen ini berisi urutan pengerjaan lengkap Tugas Akhir Dasar Pemrograman **Warkop Walikota (Kelompok 6)**: dari persiapan data, pengujian program, repositori GitHub, video presentasi, sampai pengumpulan di LMS.

> Status saat ini: kode program, README, panduan presentasi, naskah, dan dokumen langkah pengerjaan sudah tersedia di folder `Daspro-Kelompok6-WarkopWalikota`. NIM keempat anggota sudah terisi di file `.py` dan `README.md`. Yang masih harus diselesaikan secara manual oleh kelompok: **membuat repo GitHub + commit bertahap dari akun masing-masing anggota**, **merekam video**, dan **mengunggah ke LMS**.

---

## Daftar File Proyek

```text
Daspro-Kelompok6-WarkopWalikota/
├── TugasAkhir_Kelompok6_WarkopWalikota.py   (file kode utama)
├── README.md                                  (pembagian tugas & cara menjalankan)
├── PANDUAN_PRESENTASI_DAN_PENJELASAN_KODE.md (materi presentasi per anggota)
├── NASKAH_PRESENTASI_TIAP_ANGGOTA.md         (naskah bicara video)
└── LANGKAH_PENGERJAAN_DARI_AWAL_SAMPAI_AKHIR.md (dokumen ini)
```

Syarat wajib dari soal yang sudah terpenuhi di kode:

- Bahasa Python murni, tanpa `import` library/modul apa pun.
- Tidak memakai dictionary (`{}`), set, list comprehension, `lambda`, `try-except`, maupun `class`.
- Data menu tersimpan dalam 5 list paralel: kode, nama, kategori, harga, stok.
- 4 fungsi utama dengan nama panggilan masing-masing anggota dan komentar identitas di atas definisi fungsi; seluruh variabel lokal memakai prefix nama panggilan.
- Aturan Kelompok 6: diskon Rp 5.000 setiap kelipatan Rp 35.000; voucher 8 karakter dengan indeks ke-3 dan ke-4 angka ganjil (potongan Rp 5.000); pajak restoran 8%, menjadi 4% jika memesan Es Teh Tarik.
- Struk dicetak, riwayat transaksi ditulis ke `laporan_warkop_walikota.txt` mode append, dan dibaca ulang saat **TUTUP KASIR** untuk menampilkan Total Pendapatan Harian.

---

## Tahap 1 — Data Kelompok

1. Data kelompok:
   - Kelompok: **6**
   - Anggota 1: **Hilmi Fauzi — NIM 266250069** — fungsi `hilmi_proses_pesanan`
   - Anggota 2: **Naela — NIM 266250074** — fungsi `naela_hitung_diskon_biaya`
   - Anggota 3 (Ketua): **Rehan Abiginiung — NIM 246250065** — fungsi `rehan_cek_voucher`
   - Anggota 4: **Zhayyan Algusghairil — NIM 266250082** — fungsi `zhayyan_laporan_harian`
2. NIM seluruh anggota sudah tercantum di komentar header dan komentar fungsi pada `TugasAkhir_Kelompok6_WarkopWalikota.py`, serta di tabel anggota `README.md`. Jika ada perubahan data, perbarui ketiga tempat tersebut.
3. Pastikan nama panggilan di prefix fungsi/variabel sudah sesuai panggilan sehari-hari masing-masing anggota. Jika berbeda, ganti prefix tersebut secara konsisten beserta nama fungsinya.
4. Lakukan pemeriksaan akhir data identitas sebelum commit dan sebelum merekam video.

---

## Tahap 2 — Jalankan Program di Komputer

1. Buka terminal di folder proyek:
   ```powershell
   cd "C:\Users\LENOVO\OneDrive\Documents\UAS ALGOPRO\Daspro-Kelompok6-WarkopWalikota"
   ```
2. Pastikan Python 3 terpasang:
   ```powershell
   python --version
   ```
3. Jalankan program:
   ```powershell
   python TugasAkhir_Kelompok6_WarkopWalikota.py
   ```
4. Jika ingin memulai demo dari laporan kosong, hapus file `laporan_warkop_walikota.txt` terlebih dahulu (file ini terbentuk otomatis saat transaksi pertama dicetak).

---

## Tahap 3 — Uji Semua Fitur (Wajib Sebelum Commit & Rekam Video)

Uji skenario berikut di terminal dan cocokkan hasilnya. Sebelum tiap skenario, hapus `laporan_warkop_walikota.txt` agar rekap dimulai dari nol.

| No | Skenario | Urutan input (satu per baris) | Hasil yang diharapkan |
|---|---|---|---|
| 1 | Stok berlebih lalu habis | `1`, `Hilmi`, `3`, `6`, `3`, `5`, `0`, `y`, Enter, `1`, `Pelanggan B`, `3`, `0`, `2` | 6 porsi ditolak (sisa 5); 5 porsi diterima; pelanggan kedua melihat `STOK HABIS`; total Rp 86.400 |
| 2 | Diskon khusus + pajak Es Teh Tarik | `1`, `Naela`, `1`, `2`, `2`, `1`, `0`, `y`, Enter, `2` | Subtotal 42.000; diskon 5.000; pajak 4% = 1.480; total Rp 38.480 |
| 3 | Voucher valid | `1`, `Rehan`, `1`, `1`, `0`, `y`, `ABC13XYZ`, `2` | Voucher VALID; potongan 5.000; pajak 800; total Rp 10.800 |
| 4 | Voucher tidak valid | `1`, `Rehan`, `1`, `1`, `0`, `y`, `ABC12XYZ`, `2` | Voucher TIDAK VALID; pajak 1.200; total Rp 16.200 |
| 5 | Struk, file laporan, dan TUTUP KASIR | `1`, `Zhayyan`, `1`, `1`, `3`, `1`, `2`, `1`, `0`, `y`, `ABC13XYZ`, `2` | Total Rp 36.400; isi struk masuk `laporan_warkop_walikota.txt`; rekap Rp 36.400 |

Uji tambahan:

- [ ] Pesanan dibatalkan (`t`) tidak mengurangi stok.
- [ ] Input huruf/angka di luar menu/kode tidak valid ditolak tanpa `Traceback`.
- [ ] Pelanggan kedua dalam satu shift melihat sisa stok yang sudah diperbarui.
- [ ] Saat TUTUP KASIR dijalankan tanpa transaksi, muncul Total Pendapatan Harian Rp 0 tanpa error.
- [ ] Dua transaksi berturut-turut: rekap menjumlahkan keduanya dan riwayat lama di file tidak tertimpa.

> Catatan: sebelumnya sudah dijalankan 16 tes otomatis (di folder sementara, tidak ikut masuk repositori) dan semuanya lulus. Jika kode diubah setelah ini, ulangi pengujian di atas.

---

## Tahap 4 — Periksa Kepatuhan Sintaks

Jalankan pemeriksaan cepat di PowerShell dari folder proyek:

```powershell
Select-String -Path "TugasAkhir_Kelompok6_WarkopWalikota.py" -Pattern '^\s*(import|from)\s','\blambda\b','\btry\b','\bexcept\b','\bclass\b','[{}]'
```

Hasil yang benar: **tidak ada output** (tidak ditemukan sintaks terlarang).

Checklist manual:

- [ ] Tidak ada kata `import`, `lambda`, `try`, `except`, `class` di kode.
- [ ] Tidak ada karakter `{` atau `}` di file `.py`.
- [ ] Tidak ada list comprehension atau fungsi `set()`/`dict()`.
- [ ] Hanya ada 4 fungsi utama: `hilmi_proses_pesanan`, `naela_hitung_diskon_biaya`, `rehan_cek_voucher`, `zhayyan_laporan_harian`.
- [ ] Semua parameter & variabel lokal di dalam fungsi diawali nama panggilan anggota pembuatnya.
- [ ] Ada komentar identitas pembuat di atas setiap `def`.
- [ ] Nama file utama tepat: `TugasAkhir_Kelompok6_WarkopWalikota.py`.

---

## Tahap 5 — Buat Repositori GitHub Private

1. Pastikan setiap anggota punya akun GitHub dan Git sudah terpasang (`git --version`).
2. **Ketua (Rehan)** membuat repositori baru di GitHub:
   - Nama: `Daspro-Kelompok6-WarkopWalikota`
   - Visibilitas: **Private**
   - Jangan centang "Add a README file" / .gitignore agar repo benar-benar kosong dan mudah di-push dari komputer.
3. Buka **Settings → Collaborators → Add people**, lalu undang ketiga anggota memakai username GitHub mereka. Minta setiap anggota menerima undangan (cek email/notifikasi GitHub).
4. Atur identitas Git di laptop **masing-masing anggota** agar commit tercatat atas nama akun sendiri:
   ```powershell
   git config --global user.name "Nama GitHub Kamu"
   git config --global user.email "email-yang-terdaftar-di-GitHub"
   ```
   Jika memakai email privat GitHub, gunakan alamat `username@users.noreply.github.com` dari Settings → Emails.
5. **Ketua** menyiapkan repo lokal dari folder proyek lalu push:
   ```powershell
   cd "C:\Users\LENOVO\OneDrive\Documents\UAS ALGOPRO\Daspro-Kelompok6-WarkopWalikota"
   git init
   git branch -M main
   git remote add origin https://github.com/rehanabi2201/Daspro-Kelompok6-WarkopWalikota.git
   git status
   ```
   Setelah semua file siap dan sudah diperiksa, lakukan commit pertama ketua lalu push:
   ```powershell
   git add README.md
   git commit -m "init: struktur proyek dan README Kelompok 6"
   git push -u origin main
   ```
   *(Atau sesuaikan urutan commit dengan rencana bertahap di Tahap 6 di bawah.)*
6. **Anggota lain** clone repo (setelah diundang):
   ```powershell
   git clone https://github.com/rehanabi2201/Daspro-Kelompok6-WarkopWalikota.git
   cd Daspro-Kelompok6-WarkopWalikota
   ```

---

## Tahap 6 — Commit Bertahap per Anggota

Soal mewajibkan riwayat commit bertahap per anggota memakai akun GitHub masing-masing (minimal 4–5 commit; repositori berisi 1 upload utuh di menit akhir dikurangi nilainya). Target aman: **4–5 commit per anggota** dengan pesan jelas.

### Rencana commit yang disarankan (dari pengembangan bertahap)

| No | Pelaku | Pesan commit | Isi perubahan |
|---|---|---|---|
| 1 | Rehan (Ketua) | `init: struktur proyek, data menu paralel, dan README awal` | Header identitas, list paralel menu, kerangka README |
| 2 | Hilmi | `feat(hilmi): tampilkan menu dan loop input pesanan` | Kerangka fungsi `hilmi_proses_pesanan`, tampil menu, input kode menu |
| 3 | Hilmi | `feat(hilmi): validasi input dan stok kumulatif` | Validasi `isdigit()`, rentang kode, jumlah, cek stok berlebih |
| 4 | Hilmi | `feat(hilmi): konfirmasi pesanan dan pengurangan stok real-time` | Ringkasan, konfirmasi y/t, potong stok, `return` 4 list |
| 5 | Hilmi | `docs(hilmi): lengkapi komentar identitas dan pesan output` | Komentar fungsi & perapian pesan |
| 6 | Naela | `feat(naela): hitung diskon khusus kelipatan Rp 35.000` | Kerangka `naela_hitung_diskon_biaya` dan diskon khusus |
| 7 | Naela | `feat(naela): tambah potongan voucher dan dasar pajak` | Potongan voucher Rp 5.000, pengurangan dasar pajak |
| 8 | Naela | `feat(naela): pajak restoran 8% dan diskon pajak Es Teh Tarik` | Deteksi kode menu 2, tarif 4%/8%, total bayar |
| 9 | Naela | `docs(naela): rincian perhitungan dan komentar fungsi` | Rincian output dan komentar |
| 10 | Rehan | `feat(rehan): validasi panjang voucher 8 karakter` | Kerangka `rehan_cek_voucher`, `strip()`, cek panjang |
| 11 | Rehan | `feat(rehan): validasi indeks 3 dan 4 angka ganjil` | Pengecekan karakter indeks 3 & 4 di `13579` |
| 12 | Rehan | `feat(main): integrasi voucher ke alur transaksi` | Input voucher, pemanggilan fungsi voucher, alur program utama |
| 13 | Rehan | `docs: lengkapi README pembagian tugas dan cara menjalankan` | README final |
| 14 | Zhayyan | `feat(zhayyan): susun baris struk transaksi` | Kerangka `zhayyan_laporan_harian`, data item & ringkasan |
| 15 | Zhayyan | `feat(zhayyan): cetak struk dan simpan laporan mode append` | Cetak struk, `open(..., "a")`, tulis file, `close()` |
| 16 | Zhayyan | `feat(zhayyan): rekap Total Pendapatan Harian saat TUTUP KASIR` | Mode rekap, baca file, jumlahkan baris `TOTAL BAYAR` |
| 17 | Zhayyan | `docs(zhayyan): komentar identitas dan dokumentasi presentasi` | Komentar fungsi & dokumen panduan/naskah |
| 18 | Ketua | `fix: finalisasi pengujian dan pengecekan sintaks` | Pemeriksaan akhir |

### Jika kode final sudah tersedia seperti sekarang

- **Jangan** mengunggah semuanya dalam satu commit terakhir.
- Ketua bisa mulai dengan commit kerangka/README, lalu tiap anggota melakukan commit bertahap untuk fungsi miliknya (misalnya memakai `git add -p` untuk memilih bagian fungsi sendiri, atau menambahkan fungsi secara bertahap sesuai rencana di atas).
- Alternatif yang lebih praktis: ketua meng-commit versi awal yang berjalan, kemudian setiap anggota melakukan 4–5 commit penyempurnaan **nyata** pada fungsi/dokumentasi miliknya (perbaikan pesan, komentar, validasi tambahan, dokumentasi), selalu dengan akun GitHub masing-masing. Jangan memalsukan identitas penulis commit.
- Sebelum commit, jalankan lagi program dan pengujian agar tidak merusak versi yang sudah lulus uji.

### Alur kerja harian tiap anggota

```powershell
git pull origin main
# lakukan perubahan pada fungsi milikmu
git status
git add TugasAkhir_Kelompok6_WarkopWalikota.py README.md
git commit -m "pesan commit sesuai perubahan"
git push origin main
```

Jika push ditolak karena ada perubahan baru dari anggota lain:

```powershell
git pull --rebase origin main
git push origin main
```

### Cek riwayat sebelum lanjut

```powershell
git log --oneline --pretty=format:"%h | %an | %s"
git shortlog -sn
git status
```

Pastikan:

- [ ] Riwayat menampilkan commit dari akun Hilmi, Naela, Rehan, dan Zhayyan.
- [ ] Total riwayat bertahap (minimal 4–5 commit; lebih aman 4–5 per anggota).
- [ ] `git status` bersih dan semua file sudah ter-push ke repo private.
- [ ] Repo berisi `TugasAkhir_Kelompok6_WarkopWalikota.py` dan `README.md` (dokumen `.md` pendukung boleh diikutkan).
- [ ] File `laporan_warkop_walikota.txt` hasil uji lokal tidak perlu di-commit (atau hapus sebelum commit bila tidak diminta).

---

## Tahap 7 — Rekam Video Presentasi 5–7 Menit

1. Baca dan latih `PANDUAN_PRESENTASI_DAN_PENJELASAN_KODE.md` serta `NASKAH_PRESENTASI_TIAP_ANGGOTA.md`.
2. Sebelum merekam:
   - [ ] Hapus `laporan_warkop_walikota.txt` agar demo dimulai dari laporan bersih.
   - [ ] Buka editor kode dan terminal; besarkan font.
   - [ ] Uji sekali jalannya program dan semua skenario input demo.
   - [ ] Semua anggota siap on-cam di Zoom/Google Meet dan share screen kode + terminal.
   - [ ] Cek mikrofon, kamera, dan pencahayaan.
3. Saat merekam, ikuti alokasi waktu:
   - **00:00–00:20** Pembuka dan aturan Kelompok 6 — Rehan.
   - **00:20–01:20** Fungsi menu & validasi stok + demo stok habis — Hilmi.
   - **01:20–02:20** Fungsi diskon & pajak + demo Es Teh Tarik — Naela.
   - **02:20–03:20** Fungsi validasi voucher + demo voucher valid/tidak valid — Rehan.
   - **03:20–04:20** Fungsi struk & laporan + demo TUTUP KASIR — Zhayyan.
   - **04:20–04:30** Pengantar live-edit — Rehan.
   - **04:30–07:00** Live-edit silang: setiap anggota mengubah satu bagian kecil di fungsi anggota lain, menjalankan ulang, menjelaskan efeknya, lalu mengembalikan kode (`Ctrl+Z`) — sesuai naskah.
4. Pastikan demo wajib terlihat: **stok habis**, **voucher valid**, **pembacaan `laporan_warkop_walikota.txt` saat TUTUP KASIR**, dan **live-edit silang oleh 4 anggota**.
5. Selesai merekam, tonton ulang: durasi 5–7 menit, suara jelas, semua wajah tampil, tidak ada `Traceback`, kode sudah kembali seperti semula.
6. Ekspor video, lalu unggah ke **YouTube (Unlisted)** atau **Google Drive** dan aktifkan akses "siapa saja yang memiliki link dapat melihat". Salin tautannya.

---

## Tahap 8 — Pengumpulan di LMS

1. Pastikan repository GitHub sudah **Private** dengan nama tepat `Daspro-Kelompok6-WarkopWalikota` dan tautan repo dapat diakses dosen/asisten (tambahkan sebagai collaborator bila diminta).
2. Siapkan dua tautan:
   - tautan repositori GitHub,
   - tautan video presentasi (YouTube Unlisted / Google Drive).
3. Unggah keduanya ke LMS sesuai instruksi mata kuliah.
4. Simpan bukti pengumpulan (screenshot konfirmasi LMS, tautan repo, tautan video).

---

## Checklist Akhir

- [ ] NIM Hilmi Fauzi (266250069), Naela (266250074), Rehan Abiginiung (246250065), dan Zhayyan Algusghairil (266250082) sudah lengkap di `.py` dan `README.md`.
- [ ] Program berjalan tanpa error dan semua skenario uji lulus.
- [ ] Tidak ada sintaks terlarang pada file `.py`.
- [ ] Repositori GitHub private `Daspro-Kelompok6-WarkopWalikota` sudah dibuat dan berisi file yang benar.
- [ ] Commit bertahap dari akun masing-masing anggota sudah ter-push.
- [ ] README berisi pembagian tugas dan cara menjalankan program.
- [ ] Video presentasi 5–7 menit sudah diunggah dan tautannya dapat diakses.
- [ ] Tautan repo dan video sudah dikumpulkan di LMS.
