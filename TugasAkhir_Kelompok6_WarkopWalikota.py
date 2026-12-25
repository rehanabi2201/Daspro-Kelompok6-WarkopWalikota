# ==============================================================================
# TUGAS AKHIR MATA KULIAH DASAR PEMROGRAMAN
# SISTEM KASIR WARKOP WALIKOTA - KELOMPOK 6
# ==============================================================================
# Anggota 1 : Hilmi Fauzi                - NIM : 266250069
# Anggota 2 : Naela                      - NIM : 266250074
# Anggota 3 : Rehan Abiginiung (Ketua)   - NIM : 246250065
# Anggota 4 : Zhayyan Algusghairil       - NIM : 266250082
# ==============================================================================

# ------------------------------------------------------------------------------
# DATA MENU AWAL HARIAN (LIST PARALEL)
# ------------------------------------------------------------------------------
kode_menu = [1, 2, 3, 4]
nama_menu = ["Kopi Susu Gula Aren", "Es Teh Tarik", "Pisang Epe Cokelat Keju", "Jalangkote (isi 3)"]
kategori_menu = ["Minuman Dingin", "Minuman Dingin", "Makanan", "Makanan"]
harga_menu = [15000, 12000, 18000, 10000]
stok_menu = [10, 8, 5, 12]


# ==============================================================================
# ANGGOTA 1 - FUNGSI MENU & VALIDASI STOK
# Pembuat : Hilmi Fauzi
# NIM     : 266250069
# Fungsi  : hilmi_proses_pesanan
# Tugas   : Menampilkan menu, mengulang input kode menu dan jumlah porsi,
#           memeriksa ketersediaan stok pada list paralel, menolak pesanan
#           yang melebihi stok, serta mengurangi stok secara real-time saat
#           pesanan dikonfirmasi.
# ==============================================================================
def hilmi_proses_pesanan(hilmi_kode, hilmi_nama, hilmi_kategori, hilmi_harga, hilmi_stok):
    hilmi_kode_pesanan = []
    hilmi_nama_pesanan = []
    hilmi_jumlah_pesanan = []
    hilmi_harga_pesanan = []
    hilmi_selesai = False
    hilmi_jumlah_menu = len(hilmi_kode)

    # Ulangi tampil menu dan input kode menu sampai kasir mengetik 0
    while not hilmi_selesai:
        print("")
        print("---------------- DAFTAR MENU WARKOP WALIKOTA ----------------")
        for hilmi_i in range(hilmi_jumlah_menu):
            if hilmi_stok[hilmi_i] > 0:
                hilmi_info_stok = "sisa stok " + str(hilmi_stok[hilmi_i]) + " porsi"
            else:
                hilmi_info_stok = "STOK HABIS"
            hilmi_teks_harga = format(hilmi_harga[hilmi_i], ",d").replace(",", ".")
            print(str(hilmi_kode[hilmi_i]) + ". " + hilmi_nama[hilmi_i] + " [" + hilmi_kategori[hilmi_i] + "] - Rp " + hilmi_teks_harga + " - " + hilmi_info_stok)
        print("0. Selesai memilih menu")
        hilmi_input_kode = input("Pilih kode menu: ").strip()

        if hilmi_input_kode == "0":
            hilmi_selesai = True
        elif not hilmi_input_kode.isdigit():
            print("Input tidak valid! Kode menu harus berupa angka.")
        else:
            hilmi_pilihan = int(hilmi_input_kode)
            if hilmi_pilihan < 1 or hilmi_pilihan > hilmi_jumlah_menu:
                print("Kode menu tidak ditemukan!")
            else:
                hilmi_posisi = hilmi_pilihan - 1
                if hilmi_stok[hilmi_posisi] <= 0:
                    print("Maaf, stok " + hilmi_nama[hilmi_posisi] + " sudah habis.")
                else:
                    hilmi_input_jumlah = input("Jumlah porsi: ").strip()
                    if not hilmi_input_jumlah.isdigit():
                        print("Input tidak valid! Jumlah porsi harus berupa angka.")
                    elif int(hilmi_input_jumlah) <= 0:
                        print("Jumlah porsi harus lebih dari 0.")
                    else:
                        hilmi_jumlah = int(hilmi_input_jumlah)
                        # Jumlahkan porsi menu yang sama dari pesanan sebelumnya (stok kumulatif)
                        hilmi_sudah_dipesan = 0
                        for hilmi_j in range(len(hilmi_kode_pesanan)):
                            if hilmi_kode_pesanan[hilmi_j] == hilmi_pilihan:
                                hilmi_sudah_dipesan = hilmi_sudah_dipesan + hilmi_jumlah_pesanan[hilmi_j]
                        # Sisa stok yang masih bisa dipesan = stok saat ini - porsi yang sudah dipesan
                        hilmi_sisa_stok = hilmi_stok[hilmi_posisi] - hilmi_sudah_dipesan
                        if hilmi_jumlah > hilmi_sisa_stok:
                            print("Stok tidak cukup! Sisa stok " + hilmi_nama[hilmi_posisi] + " yang dapat dipesan: " + str(hilmi_sisa_stok) + " porsi.")
                        else:
                            if hilmi_sudah_dipesan == 0:
                                hilmi_kode_pesanan.append(hilmi_pilihan)
                                hilmi_nama_pesanan.append(hilmi_nama[hilmi_posisi])
                                hilmi_jumlah_pesanan.append(hilmi_jumlah)
                                hilmi_harga_pesanan.append(hilmi_harga[hilmi_posisi])
                            else:
                                for hilmi_j in range(len(hilmi_kode_pesanan)):
                                    if hilmi_kode_pesanan[hilmi_j] == hilmi_pilihan:
                                        hilmi_jumlah_pesanan[hilmi_j] = hilmi_jumlah_pesanan[hilmi_j] + hilmi_jumlah
                            print("Ditambahkan: " + str(hilmi_jumlah) + " porsi " + hilmi_nama[hilmi_posisi] + ".")

    if len(hilmi_kode_pesanan) == 0:
        print("Belum ada pesanan yang dipilih.")
        return [[], [], [], []]

    print("")
    print("---------------- RINGKASAN PESANAN ----------------")
    for hilmi_i in range(len(hilmi_kode_pesanan)):
        hilmi_subtotal_item = hilmi_jumlah_pesanan[hilmi_i] * hilmi_harga_pesanan[hilmi_i]
        hilmi_teks_harga = format(hilmi_harga_pesanan[hilmi_i], ",d").replace(",", ".")
        hilmi_teks_item = format(hilmi_subtotal_item, ",d").replace(",", ".")
        print(hilmi_nama_pesanan[hilmi_i] + " - " + str(hilmi_jumlah_pesanan[hilmi_i]) + " porsi x Rp " + hilmi_teks_harga + " = Rp " + hilmi_teks_item)

    # Minta konfirmasi kasir; pesanan diproses hanya jika mengetik y
    hilmi_konfirmasi = ""
    while hilmi_konfirmasi != "y" and hilmi_konfirmasi != "t":
        hilmi_konfirmasi = input("Konfirmasi pesanan? (y/t): ").strip().lower()
        if hilmi_konfirmasi != "y" and hilmi_konfirmasi != "t":
            print("Input tidak valid! Ketik y untuk ya atau t untuk tidak.")

    # Stok baru dikurangi setelah konfirmasi y (real-time); jika t stok tidak berubah
    if hilmi_konfirmasi == "y":
        for hilmi_i in range(len(hilmi_kode_pesanan)):
            hilmi_posisi_stok = hilmi_kode_pesanan[hilmi_i] - 1
            hilmi_stok[hilmi_posisi_stok] = hilmi_stok[hilmi_posisi_stok] - hilmi_jumlah_pesanan[hilmi_i]
        print("Pesanan dikonfirmasi. Stok menu telah dikurangi secara real-time.")
        return [hilmi_kode_pesanan, hilmi_nama_pesanan, hilmi_jumlah_pesanan, hilmi_harga_pesanan]
    else:
        print("Pesanan dibatalkan. Stok menu tidak berubah.")
        return [[], [], [], []]


# ==============================================================================
# ANGGOTA 2 - FUNGSI DISKON & BIAYA VARIAN (MATRIKS KELOMPOK 6)
# Pembuat : Naela
# NIM     : 266250074
# Fungsi  : naela_hitung_diskon_biaya
# Tugas   : Menghitung diskon khusus (potongan Rp 5.000 untuk setiap kelipatan
#           subtotal Rp 35.000), potongan voucher Rp 5.000 jika voucher valid,
#           serta pajak restoran 8% yang menjadi 4% jika memesan Es Teh Tarik.
# ==============================================================================
def naela_hitung_diskon_biaya(naela_subtotal, naela_kode_pesanan, naela_jumlah_pesanan, naela_voucher_valid):
    # Hitung diskon khusus: Rp 5.000 untuk setiap kelipatan subtotal Rp 35.000
    naela_ambang_diskon = 35000
    naela_diskon_per_kelipatan = 5000
    naela_kelipatan = naela_subtotal // naela_ambang_diskon
    naela_diskon_khusus = naela_kelipatan * naela_diskon_per_kelipatan

    # Potongan voucher Rp 5.000 diberikan hanya jika voucher valid
    if naela_voucher_valid:
        naela_potongan_voucher = 5000
    else:
        naela_potongan_voucher = 0

    # Dasar pengenaan pajak: subtotal setelah diskon khusus dan potongan voucher
    naela_setelah_diskon = naela_subtotal - naela_diskon_khusus - naela_potongan_voucher
    if naela_setelah_diskon < 0:
        naela_setelah_diskon = 0

    # Cek apakah pesanan mengandung Es Teh Tarik (kode menu 2)
    naela_ada_es_teh_tarik = False
    for naela_i in range(len(naela_kode_pesanan)):
        if naela_kode_pesanan[naela_i] == 2 and naela_jumlah_pesanan[naela_i] > 0:
            naela_ada_es_teh_tarik = True

    # Pajak 8% mendapat diskon 50% menjadi 4% jika pesanan memuat Es Teh Tarik
    if naela_ada_es_teh_tarik:
        naela_persen_pajak = 4
        naela_label_pajak = "Pajak restoran 4% (diskon pajak 50% karena memesan Es Teh Tarik)"
    else:
        naela_persen_pajak = 8
        naela_label_pajak = "Pajak restoran 8%"

    naela_pajak = (naela_setelah_diskon * naela_persen_pajak) // 100
    naela_total = naela_setelah_diskon + naela_pajak

    print("")
    print("---------------- RINCIAN PERHITUNGAN ----------------")
    print("Subtotal              : Rp " + format(naela_subtotal, ",d").replace(",", "."))
    print("Diskon khusus (Kel. 6): Rp " + format(naela_diskon_khusus, ",d").replace(",", "."))
    print("  (Rp 5.000 x " + str(naela_kelipatan) + " kelipatan Rp 35.000)")
    print("Potongan voucher      : Rp " + format(naela_potongan_voucher, ",d").replace(",", "."))
    print("Dasar pengenaan pajak : Rp " + format(naela_setelah_diskon, ",d").replace(",", "."))
    print("Pajak                 : Rp " + format(naela_pajak, ",d").replace(",", "."))
    print("  (" + naela_label_pajak + ")")
    print("TOTAL BAYAR           : Rp " + format(naela_total, ",d").replace(",", "."))
    return [naela_diskon_khusus, naela_potongan_voucher, naela_pajak, naela_total]


# ==============================================================================
# ANGGOTA 3 - FUNGSI VALIDASI STRING VOUCHER (MATRIKS KELOMPOK 6)
# Pembuat : Rehan Abiginiung
# NIM     : 246250065 (Ketua Kelompok)
# Fungsi  : rehan_cek_voucher
# Tugas   : Memeriksa kode voucher sesuai aturan Kelompok 6, yaitu panjang
#           tepat 8 karakter serta karakter pada indeks ke-3 dan ke-4 (indeks
#           Python dimulai dari 0) wajib berupa angka ganjil (1, 3, 5, 7, 9).
#           Mengembalikan nilai boolean True jika valid atau False jika tidak.
# ==============================================================================
def rehan_cek_voucher(rehan_kode_voucher):
    # Bersihkan spasi di awal dan akhir kode voucher
    rehan_kode = rehan_kode_voucher.strip()
    # Panjang kode voucher yang diminta aturan Kelompok 6
    rehan_panjang_voucher = 8
    # Panjang kode voucher wajib tepat 8 karakter
    if len(rehan_kode) != rehan_panjang_voucher:
        return False
    # Ambil karakter indeks ke-3 dan ke-4 (indeks Python mulai dari 0,
    # jadi ini karakter ke-4 dan ke-5 jika dihitung dari 1)
    rehan_karakter_indeks_3 = rehan_kode[3]
    rehan_karakter_indeks_4 = rehan_kode[4]
    # Kedua karakter wajib angka ganjil (1, 3, 5, 7, 9)
    if rehan_karakter_indeks_3 in "13579" and rehan_karakter_indeks_4 in "13579":
        return True
    # Ada karakter yang bukan angka ganjil, voucher tidak valid
    return False


# ==============================================================================
# ANGGOTA 4 - FUNGSI STRUK & FILE I/O LAPORAN
# Pembuat : Zhayyan Algusghairil
# NIM     : 266250082
# Fungsi  : zhayyan_laporan_harian
# Tugas   : Mencetak struk transaksi lengkap di terminal, menyimpan riwayat
#           transaksi ke file laporan_warkop_walikota.txt dengan mode append,
#           serta membaca ulang file tersebut untuk menampilkan Total
#           Pendapatan Harian ketika opsi TUTUP KASIR dipilih.
# ==============================================================================
def zhayyan_laporan_harian(zhayyan_opsi, zhayyan_nama_pelanggan, zhayyan_kode_pesanan, zhayyan_nama_pesanan, zhayyan_jumlah_pesanan, zhayyan_harga_pesanan, zhayyan_subtotal, zhayyan_diskon, zhayyan_potongan_voucher, zhayyan_pajak, zhayyan_total):
    if zhayyan_opsi == "struk":
        zhayyan_baris = []
        zhayyan_baris.append("==================================================")
        zhayyan_baris.append("         WARKOP WALIKOTA - STRUK TRANSAKSI")
        zhayyan_baris.append("==================================================")
        zhayyan_baris.append("Nama Pelanggan : " + zhayyan_nama_pelanggan)
        zhayyan_baris.append("--------------------------------------------------")
        for zhayyan_i in range(len(zhayyan_kode_pesanan)):
            zhayyan_subtotal_item = zhayyan_jumlah_pesanan[zhayyan_i] * zhayyan_harga_pesanan[zhayyan_i]
            zhayyan_harga_teks = format(zhayyan_harga_pesanan[zhayyan_i], ",d").replace(",", ".")
            zhayyan_item_teks = format(zhayyan_subtotal_item, ",d").replace(",", ".")
            zhayyan_baris.append(zhayyan_nama_pesanan[zhayyan_i])
            zhayyan_baris.append("  " + str(zhayyan_jumlah_pesanan[zhayyan_i]) + " x Rp " + zhayyan_harga_teks + " = Rp " + zhayyan_item_teks)
        zhayyan_baris.append("--------------------------------------------------")
        zhayyan_baris.append("Subtotal              : Rp " + format(zhayyan_subtotal, ",d").replace(",", "."))
        zhayyan_baris.append("Diskon khusus         : Rp " + format(zhayyan_diskon, ",d").replace(",", "."))
        zhayyan_baris.append("Potongan voucher      : Rp " + format(zhayyan_potongan_voucher, ",d").replace(",", "."))
        zhayyan_baris.append("Pajak restoran        : Rp " + format(zhayyan_pajak, ",d").replace(",", "."))
        zhayyan_baris.append("--------------------------------------------------")
        zhayyan_baris.append("TOTAL BAYAR           : Rp " + format(zhayyan_total, ",d").replace(",", "."))
        zhayyan_baris.append("==================================================")

        for zhayyan_i in range(len(zhayyan_baris)):
            print(zhayyan_baris[zhayyan_i])

        zhayyan_file = open("laporan_warkop_walikota.txt", "a")
        for zhayyan_i in range(len(zhayyan_baris)):
            zhayyan_file.write(zhayyan_baris[zhayyan_i] + "\n")
        zhayyan_file.write("\n")
        zhayyan_file.close()
        print("Struk telah disimpan ke file laporan_warkop_walikota.txt")
    elif zhayyan_opsi == "rekap":
        zhayyan_file = open("laporan_warkop_walikota.txt", "a")
        zhayyan_file.close()
        zhayyan_file = open("laporan_warkop_walikota.txt", "r")
        zhayyan_semua_baris = zhayyan_file.readlines()
        zhayyan_file.close()

        zhayyan_jumlah_transaksi = 0
        zhayyan_total_pendapatan = 0
        for zhayyan_baris in zhayyan_semua_baris:
            zhayyan_baris = zhayyan_baris.strip()
            if zhayyan_baris.startswith("TOTAL BAYAR"):
                zhayyan_pecahan = zhayyan_baris.split("Rp")
                zhayyan_angka_teks = zhayyan_pecahan[1].strip().replace(".", "")
                zhayyan_total_pendapatan += int(zhayyan_angka_teks)
                zhayyan_jumlah_transaksi += 1

        print("")
        print("================ REKAP LAPORAN HARIAN ================")
        if zhayyan_jumlah_transaksi == 0:
            print("Belum ada transaksi yang tercatat.")
        print("Jumlah transaksi        : " + str(zhayyan_jumlah_transaksi))
        print("Total Pendapatan Harian : Rp " + format(zhayyan_total_pendapatan, ",d").replace(",", "."))
        print("======================================================")
    else:
        print("Opsi laporan tidak dikenali.")


# ==============================================================================
# PROGRAM UTAMA - LOOP ANTREAN PELANGGAN SATU SHIFT HARIAN
# ==============================================================================
print("==================================================")
print("     SISTEM KASIR WARKOP WALIKOTA - KELOMPOK 6")
print("==================================================")

# Loop menu utama: melayani pelanggan berulang atau menutup kasir
while True:
    print("")
    print("================ MENU UTAMA ================")
    print("[1] Layani Pelanggan")
    print("[2] TUTUP KASIR")
    pilihan_menu = input("Pilih menu (1/2): ").strip()

    if pilihan_menu == "1":
        nama_pelanggan = input("Masukkan nama pelanggan: ").strip()
        if nama_pelanggan == "":
            nama_pelanggan = "Pelanggan"

        # Fungsi Hilmi mengembalikan 4 list pesanan: kode, nama, jumlah, harga
        hasil_pesanan = hilmi_proses_pesanan(kode_menu, nama_menu, kategori_menu, harga_menu, stok_menu)
        kode_pesanan = hasil_pesanan[0]
        nama_pesanan = hasil_pesanan[1]
        jumlah_pesanan = hasil_pesanan[2]
        harga_pesanan = hasil_pesanan[3]

        if len(kode_pesanan) == 0:
            print("Tidak ada pesanan yang diproses.")
        else:
            subtotal = 0
            for i in range(len(kode_pesanan)):
                subtotal = subtotal + jumlah_pesanan[i] * harga_pesanan[i]

            print("")
            print("Masukkan kode voucher promo (kosongkan jika tidak memakai voucher).")
            kode_voucher = input("Kode voucher: ").strip()
            # Voucher kosong dianggap tidak memakai voucher
            if kode_voucher == "":
                voucher_valid = False
                print("Tidak menggunakan voucher.")
            else:
                # Fungsi Rehan mengembalikan True atau False
                voucher_valid = rehan_cek_voucher(kode_voucher)
                if voucher_valid:
                    print("Voucher VALID! Mendapatkan potongan Rp 5.000.")
                else:
                    print("Voucher TIDAK VALID! Tidak mendapatkan potongan.")

            # Fungsi Naela mengembalikan list: diskon, potongan voucher, pajak, total
            hasil_hitung = naela_hitung_diskon_biaya(subtotal, kode_pesanan, jumlah_pesanan, voucher_valid)
            diskon_khusus = hasil_hitung[0]
            potongan_voucher = hasil_hitung[1]
            pajak = hasil_hitung[2]
            total_bayar = hasil_hitung[3]

            zhayyan_laporan_harian("struk", nama_pelanggan, kode_pesanan, nama_pesanan, jumlah_pesanan, harga_pesanan, subtotal, diskon_khusus, potongan_voucher, pajak, total_bayar)
    elif pilihan_menu == "2":
        zhayyan_laporan_harian("rekap", "", [], [], [], [], 0, 0, 0, 0, 0)
        print("Kasir ditutup. Terima kasih!")
        break
    else:
        print("Pilihan tidak valid! Masukkan 1 atau 2.")
