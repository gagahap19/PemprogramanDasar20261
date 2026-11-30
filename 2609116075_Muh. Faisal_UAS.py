"""
================================================================================
SISTEM MANAJEMEN STOK DAN PENJUALAN TOKO SEDERHANA
Tugas Besar / UAS Dasar-Dasar Pemrograman (DDP) - Materi Pekan 9 s.d. 15
================================================================================
Program konsol berbasis text mode yang membantu pemilik toko sederhana
mengelola stok barang, pencarian (Linear Search), pengurutan (Bubble Sort &
Selection Sort), transaksi penjualan, laporan & matriks rekap 2D, serta
perhitungan total nilai stok secara rekursif.
"""

import sys
import struct


# ==============================================================================
# KONSTANTA STATUS BARANG (BITWISE FLAGS - PEKAN 10)
# Operator shift kiri (<<) menggeser bit 1 ke posisi bit tertentu:
#   1 << 0 = 0b001 = 1 -> Barang aktif
#   1 << 1 = 0b010 = 2 -> Barang memiliki stok
#   1 << 2 = 0b100 = 4 -> Barang sedang diskon
# ==============================================================================
FLAG_AKTIF = 1 << 0
FLAG_ADA_STOK = 1 << 1
FLAG_DISKON = 1 << 2

PERSEN_DISKON_BARANG = 10  # Diskon 10% untuk barang berstatus diskon


# ==============================================================================
# STRUKTUR DATA GLOBAL (PEKAN 12 & PEKAN 15)
# Array 1D paralel: indeks i pada setiap list merujuk pada barang yang sama.
# Contoh: indeks 0 adalah kode_barang[0], nama_barang[0], harga_barang[0], dst.
# Harga disimpan sebagai integer dalam satuan Rupiah untuk menghindari galat
# presisi floating-point pada perhitungan uang.
# ==============================================================================
kode_barang = ["B001", "B002", "B003", "B004", "B005"]
nama_barang = [
    "Beras Premium 5kg",
    "Gula Pasir 1kg",
    "Minyak Goreng 2L",
    "Telur Ayam 1kg",
    "Kopi Bubuk 250g",
]
harga_barang = [75000, 18000, 38000, 29000, 25000]
stok_barang = [20, 35, 15, 0, 12]
status_barang = [
    FLAG_AKTIF | FLAG_ADA_STOK,
    FLAG_AKTIF | FLAG_ADA_STOK | FLAG_DISKON,
    FLAG_AKTIF | FLAG_ADA_STOK,
    FLAG_AKTIF,  # Stok 0 sehingga FLAG_ADA_STOK tidak aktif
    FLAG_AKTIF | FLAG_ADA_STOK | FLAG_DISKON,
]

# Array 2D (list bersarang) untuk menyimpan daftar transaksi penjualan.
# Setiap baris menyimpan: [kode, nama, jumlah_terjual, harga_satuan, total_harga]
daftar_transaksi = []


# ==============================================================================
# FUNGSI BANTU FORMAT & BITWISE (PEKAN 10, 12, 14)
# ==============================================================================
# Penjelasan Fungsi & Parameter (Pekan 14):
# - Parameter formal: variabel yang ditulis di definisi fungsi, misal `nominal`
#   pada `def format_rupiah(nominal):`.
# - Parameter aktual (argumen): nilai nyata yang dikirim saat memanggil fungsi,
#   misal `format_rupiah(harga_barang[0])`.
# - Nilai balik (`return`): hasil yang dikembalikan fungsi ke pemanggil.
# - Penggunaan memori: setiap kali fungsi dipanggil, Python membuat stack frame
#   baru di memori untuk menyimpan parameter formal dan variabel lokal; frame
#   tersebut dihapus otomatis setelah fungsi selesai mengembalikan nilai.
# ==============================================================================
def format_rupiah(nominal):
    """Mengubah angka integer menjadi string berformat Rupiah (contoh: Rp1.000.000)."""
    angka_int = int(nominal)
    tanda = "-" if angka_int < 0 else ""
    angka_positif = abs(angka_int)
    teks_angka = f"{angka_positif:,}".replace(",", ".")
    return f"{tanda}Rp{teks_angka}"


def aktifkan_status(status, flag):
    """Mengaktifkan bit flag tertentu menggunakan operator bitwise OR (|)."""
    return status | flag


def nonaktifkan_status(status, flag):
    """Menonaktifkan bit flag tertentu menggunakan operator AND (&) dan NOT (~)."""
    return status & (~flag)


def toggle_status(status, flag):
    """Membalik keadaan bit flag (aktif <-> nonaktif) menggunakan bitwise XOR (^)."""
    return status ^ flag


def cek_status(status, flag):
    """Memeriksa apakah bit flag aktif menggunakan operator bitwise AND (&)."""
    return (status & flag) != 0


def cek_bit_posisi(status, posisi):
    """Mengambil nilai bit (0 atau 1) pada posisi tertentu dengan shift kanan (>>)."""
    return (status >> posisi) & 1


def perbarui_status_stok(indeks):
    """Menyelaraskan FLAG_ADA_STOK dengan nilai stok_barang pada indeks tertentu."""
    if stok_barang[indeks] > 0:
        status_barang[indeks] = aktifkan_status(status_barang[indeks], FLAG_ADA_STOK)
    else:
        status_barang[indeks] = nonaktifkan_status(status_barang[indeks], FLAG_ADA_STOK)


def format_status_teks(status):
    """Mengubah nilai integer bitmask menjadi teks status yang mudah dibaca."""
    daftar_label = []
    if cek_bit_posisi(status, 0) == 1:
        daftar_label.append("Aktif")
    else:
        daftar_label.append("Nonaktif")

    if cek_status(status, FLAG_ADA_STOK):
        daftar_label.append("Ada Stok")
    else:
        daftar_label.append("Stok Habis")

    if cek_status(status, FLAG_DISKON):
        daftar_label.append("Diskon 10%")

    return " | ".join(daftar_label)


# ==============================================================================
# FUNGSI VALIDASI INPUT & DEBUGGING GUARD (PEKAN 11 & 14)
# ==============================================================================
def validasi_input(pesan, tipe="int", nilai_min=0):
    """
    Meminta input angka dari pengguna secara berulang hingga valid.
    Mencegah ValueError saat pengguna mengetik huruf pada kolom angka.
    """
    while True:
        teks = input(pesan).strip()
        if len(teks) == 0:
            print("[Peringatan] Input tidak boleh kosong. Silakan coba lagi.")
            # continue melewati sisa iterasi saat ini dan meminta input ulang
            continue

        try:
            if tipe == "float":
                nilai = float(teks)
            else:
                nilai = int(teks)

            if nilai < nilai_min:
                print(f"[Peringatan] Nilai minimal adalah {nilai_min}.")
                continue

            # break menghentikan perulangan karena input sudah valid
            break
        except ValueError:
            print("[Error Input] Harap masukkan angka yang valid, bukan huruf!")

    return nilai


# ==============================================================================
# FUNGSI MENU UTAMA & TAMPILAN TABEL (PEKAN 9, 12, 14)
# ==============================================================================
def tampilkan_menu():
    """Menampilkan menu utama program di konsol."""
    print("\n" + "=" * 50)
    print("       SISTEM MANAJEMEN TOKO SEDERHANA")
    print("=" * 50)
    print("1. Tambah Barang")
    print("2. Tampilkan Semua Barang")
    print("3. Cari Barang dengan Linear Search")
    print("4. Urutkan Barang dengan Bubble Sort")
    print("5. Urutkan Barang dengan Selection Sort")
    print("6. Transaksi Penjualan")
    print("7. Laporan Penjualan")
    print("8. Hitung Total Nilai Stok dengan Rekursi")
    print("0. Keluar")
    print("-" * 50)


def cetak_tabel_barang():
    """Mencetak seluruh data barang dalam format tabel teks yang sejajar."""
    if len(kode_barang) == 0:
        print("\n[Info] Daftar barang masih kosong.")
        return

    garis = "-" * 96
    print("\n" + garis)
    print(
        f"| {'No':<3} | {'Kode':<6} | {'Nama Barang':<22} | "
        f"{'Harga':>13} | {'Stok':>5} | {'Status':<30} |"
    )
    print(garis)

    for i in range(len(kode_barang)):
        teks_nama = nama_barang[i][:22]
        teks_harga = format_rupiah(harga_barang[i])
        teks_status = format_status_teks(status_barang[i])
        print(
            f"| {i + 1:<3} | {kode_barang[i]:<6} | {teks_nama:<22} | "
            f"{teks_harga:>13} | {stok_barang[i]:>5} | {teks_status:<30} |"
        )
    print(garis)


def tampilkan_barang():
    """Menampilkan seluruh barang dan ringkasan barang yang siap dijual."""
    print("\n--- DAFTAR SEMUA BARANG ---")
    cetak_tabel_barang()

    if len(kode_barang) == 0:
        return

    # Demonstrasi penggunaan `continue` (Pekan 9):
    # Menghitung total unit barang yang aktif dan masih memiliki stok.
    jumlah_siap_jual = 0
    total_unit_siap_jual = 0
    for i in range(len(kode_barang)):
        # Lewati barang yang nonaktif atau stoknya 0 menggunakan continue
        if (not cek_status(status_barang[i], FLAG_AKTIF)) or (stok_barang[i] <= 0):
            continue
        jumlah_siap_jual += 1
        total_unit_siap_jual += stok_barang[i]

    print(
        f"Ringkasan: {len(kode_barang)} jenis barang terdaftar, "
        f"{jumlah_siap_jual} jenis siap jual ({total_unit_siap_jual} unit)."
    )


# ==============================================================================
# FUNGSI TAMBAH, UBAH, HAPUS BARANG & SIMULASI GOTO (PEKAN 11 & 12)
# ==============================================================================
def ulang_input_barang():
    """
    Simulasi konsep `goto` menggunakan fungsi dan loop terkontrol (Pekan 11).
    Python tidak memiliki perintah `goto`, sehingga alur pengulangan menuju
    label input barang disimulasikan dengan memanggil fungsi ini dalam loop.
    """
    while True:
        kode = input("Masukkan Kode Barang (contoh B006): ").strip().upper()
        if len(kode) < 2 or len(kode) > 10:
            print("[Peringatan] Panjang kode barang harus 2 s.d. 10 karakter.")
            continue

        # Periksa apakah kode sudah digunakan menggunakan Linear Search
        if linear_search(kode) != -1:
            print(f"[Peringatan] Kode '{kode}' sudah terdaftar! Gunakan kode lain.")
            # Kembali ke awal loop (simulasi melompat kembali ke label input)
            continue

        nama = input("Masukkan Nama Barang (maks 22 huruf disarankan): ").strip()
        if len(nama) < 2:
            print("[Peringatan] Nama barang minimal 2 karakter.")
            continue

        harga = validasi_input("Masukkan Harga Barang (Rp): ", tipe="int", nilai_min=1)
        stok = validasi_input("Masukkan Jumlah Stok Awal: ", tipe="int", nilai_min=0)

        pilihan_diskon = input("Apakah barang mendapat diskon 10%? (y/t): ").strip().upper()
        status_awal = FLAG_AKTIF
        if stok > 0:
            status_awal = aktifkan_status(status_awal, FLAG_ADA_STOK)
        if pilihan_diskon == "Y":
            status_awal = aktifkan_status(status_awal, FLAG_DISKON)

        return kode, nama, harga, stok, status_awal


def tambah_barang():
    """Menambahkan data barang baru ke dalam array 1D paralel."""
    print("\n--- TAMBAH BARANG BARU ---")
    kode, nama, harga, stok, status_awal = ulang_input_barang()

    kode_barang.append(kode)
    nama_barang.append(nama)
    harga_barang.append(harga)
    stok_barang.append(stok)
    status_barang.append(status_awal)

    print(f"[Sukses] Barang '{nama}' ({kode}) berhasil ditambahkan.")


def ubah_barang(indeks):
    """Mengubah data harga, stok, atau status diskon pada array 1D berdasarkan indeks."""
    print(f"\n--- UBAH DATA BARANG ({kode_barang[indeks]} - {nama_barang[indeks]}) ---")
    print("1. Ubah Harga Barang")
    print("2. Ubah Stok Barang")
    print("3. Toggle Status Diskon (Bitwise XOR ^)")
    print("0. Batal")

    pilihan = input("Pilih data yang ingin diubah: ").strip()
    if pilihan == "1":
        harga_baru = validasi_input("Masukkan Harga Baru (Rp): ", tipe="int", nilai_min=1)
        harga_barang[indeks] = harga_baru
        print(f"[Sukses] Harga diperbarui menjadi {format_rupiah(harga_baru)}.")
    elif pilihan == "2":
        stok_baru = validasi_input("Masukkan Stok Baru: ", tipe="int", nilai_min=0)
        stok_barang[indeks] = stok_baru
        perbarui_status_stok(indeks)
        print(f"[Sukses] Stok diperbarui menjadi {stok_baru}.")
    elif pilihan == "3":
        status_barang[indeks] = toggle_status(status_barang[indeks], FLAG_DISKON)
        print(f"[Sukses] Status barang kini: {format_status_teks(status_barang[indeks])}.")
    else:
        print("[Info] Perubahan dibatalkan.")


def hapus_barang(indeks):
    """Menghapus barang pada indeks tertentu dari semua array 1D paralel."""
    kode_hapus = kode_barang[indeks]
    nama_hapus = nama_barang[indeks]

    konfirmasi = input(f"Yakin ingin menghapus {nama_hapus} ({kode_hapus})? (y/t): ").strip().upper()
    if konfirmasi == "Y":
        kode_barang.pop(indeks)
        nama_barang.pop(indeks)
        harga_barang.pop(indeks)
        stok_barang.pop(indeks)
        status_barang.pop(indeks)
        print(f"[Sukses] Barang {kode_hapus} berhasil dihapus.")
    else:
        print("[Info] Penghapusan dibatalkan.")


# ==============================================================================
# FUNGSI SEARCHING DAN SORTING (PEKAN 13)
# ==============================================================================
def linear_search(kode):
    """
    Mencari kode barang secara berurutan dari indeks 0 sampai akhir list.
    Mengembalikan indeks jika ditemukan, atau -1 jika tidak ditemukan.
    """
    kode_bersih = kode.strip().upper()
    hasil_indeks = -1

    for i in range(len(kode_barang)):
        if kode_barang[i] == kode_bersih:
            hasil_indeks = i
            # break menghentikan pencarian segera setelah data ditemukan
            break

    return hasil_indeks


def cari_barang_menu():
    """Antarmuka menu untuk mencari barang menggunakan Linear Search."""
    print("\n--- CARI BARANG (LINEAR SEARCH) ---")
    if len(kode_barang) == 0:
        print("[Info] Daftar barang kosong.")
        return

    kode_dicari = input("Masukkan Kode Barang yang dicari: ").strip().upper()
    if len(kode_dicari) == 0:
        print("[Peringatan] Kode barang tidak boleh kosong.")
        return

    indeks = linear_search(kode_dicari)
    if indeks == -1:
        print(f"[Hasil] Barang dengan kode '{kode_dicari}' tidak ditemukan.")
        return

    print("\n[Hasil Ditemukan]")
    print(f"Indeks List : {indeks}")
    print(f"Kode Barang : {kode_barang[indeks]}")
    print(f"Nama Barang : {nama_barang[indeks]}")
    print(f"Harga       : {format_rupiah(harga_barang[indeks])}")
    print(f"Stok        : {stok_barang[indeks]}")
    print(f"Status      : {format_status_teks(status_barang[indeks])}")

    aksi = input("\nTekan Enter untuk kembali (atau ketik 'U' Ubah / 'H' Hapus): ").strip().upper()
    if aksi == "U":
        ubah_barang(indeks)
    elif aksi == "H":
        hapus_barang(indeks)


def tukar_data_barang(indeks_a, indeks_b):
    """Menukar elemen pada indeks_a dan indeks_b di seluruh list paralel."""
    kode_barang[indeks_a], kode_barang[indeks_b] = kode_barang[indeks_b], kode_barang[indeks_a]
    nama_barang[indeks_a], nama_barang[indeks_b] = nama_barang[indeks_b], nama_barang[indeks_a]
    harga_barang[indeks_a], harga_barang[indeks_b] = harga_barang[indeks_b], harga_barang[indeks_a]
    stok_barang[indeks_a], stok_barang[indeks_b] = stok_barang[indeks_b], stok_barang[indeks_a]
    status_barang[indeks_a], status_barang[indeks_b] = status_barang[indeks_b], status_barang[indeks_a]


def bubble_sort():
    """
    Mengurutkan barang berdasarkan harga termurah ke termahal (ascending)
    menggunakan algoritma Bubble Sort dengan nested loop.
    """
    print("\n--- URUTKAN BARANG BERDASARKAN HARGA (BUBBLE SORT) ---")
    n = len(harga_barang)
    if n < 2:
        print("[Info] Data terlalu sedikit untuk diurutkan.")
        cetak_tabel_barang()
        return

    for i in range(n - 1):
        ada_pertukaran = False
        for j in range(0, n - i - 1):
            if harga_barang[j] > harga_barang[j + 1]:
                tukar_data_barang(j, j + 1)
                ada_pertukaran = True
        # Optimasi: jika satu lintasan tidak ada pertukaran, data sudah terurut
        if not ada_pertukaran:
            break

    print("[Sukses] Barang berhasil diurutkan dari harga termurah ke termahal.")
    cetak_tabel_barang()


def selection_sort():
    """
    Mengurutkan barang berdasarkan stok paling sedikit ke paling banyak (ascending)
    menggunakan algoritma Selection Sort dengan nested loop.
    """
    print("\n--- URUTKAN BARANG BERDASARKAN STOK (SELECTION SORT) ---")
    n = len(stok_barang)
    if n < 2:
        print("[Info] Data terlalu sedikit untuk diurutkan.")
        cetak_tabel_barang()
        return

    for i in range(n - 1):
        indeks_min = i
        for j in range(i + 1, n):
            if stok_barang[j] < stok_barang[indeks_min]:
                indeks_min = j

        if indeks_min != i:
            tukar_data_barang(i, indeks_min)

    print("[Sukses] Barang berhasil diurutkan dari stok tersedikit ke terbanyak.")
    cetak_tabel_barang()


# ==============================================================================
# FUNGSI TRANSAKSI PENJUALAN & LAPORAN MATRIKS 2D (PEKAN 9, 10, 15)
# ==============================================================================
def transaksi_penjualan():
    """
    Memproses transaksi penjualan barang.
    Menggunakan simulasi do-while (`while True` + `break`) sehingga proses input
    transaksi dijalankan minimal satu kali sebelum menanyakan pengulangan.
    """
    print("\n--- TRANSAKSI PENJUALAN ---")
    if len(kode_barang) == 0:
        print("[Info] Belum ada barang yang tersedia untuk dijual.")
        return

    # Simulasi struktur do-while (Pekan 9): blok dijalankan minimal 1 kali
    while True:
        cetak_tabel_barang()
        kode = input("Masukkan Kode Barang yang dibeli: ").strip().upper()
        indeks = linear_search(kode)

        if indeks == -1:
            print(f"[Error] Kode barang '{kode}' tidak ditemukan.")
        elif not cek_status(status_barang[indeks], FLAG_AKTIF):
            print(f"[Error] Barang '{nama_barang[indeks]}' sedang nonaktif.")
        elif stok_barang[indeks] <= 0 or (not cek_status(status_barang[indeks], FLAG_ADA_STOK)):
            print(f"[Error] Stok '{nama_barang[indeks]}' habis (0).")
        else:
            jumlah = validasi_input(
                f"Masukkan jumlah beli '{nama_barang[indeks]}' (stok {stok_barang[indeks]}): ",
                tipe="int",
                nilai_min=1,
            )

            if jumlah > stok_barang[indeks]:
                print(
                    f"[Error] Stok tidak mencukupi! Permintaan {jumlah}, "
                    f"stok tersedia hanya {stok_barang[indeks]}."
                )
            else:
                harga_satuan = harga_barang[indeks]

                # Operator Precedence & Aritmetika (Pekan 10):
                # Tanda kurung memastikan perkalian subtotal dihitung sebelum
                # pengurangan potongan diskon dan promo.
                subtotal = harga_satuan * jumlah

                potongan_diskon = 0
                if cek_status(status_barang[indeks], FLAG_DISKON):
                    # Pembagian bulat (//) menjaga nilai Rupiah tetap integer
                    potongan_diskon = (subtotal * PERSEN_DISKON_BARANG) // 100

                # Operasi modulo (%) dan logika `and`:
                # Promo kelipatan 5 unit untuk subtotal minimal Rp50.000
                potongan_promo = 0
                if (jumlah % 5 == 0) and (subtotal >= 50000):
                    potongan_promo = 5000

                total_harga = (harga_satuan * jumlah) - (potongan_diskon + potongan_promo)
                if total_harga < 0:
                    total_harga = 0

                # Perbarui stok dan status barang pada array 1D
                stok_barang[indeks] = stok_barang[indeks] - jumlah
                perbarui_status_stok(indeks)

                # Simpan ke array 2D daftar_transaksi
                daftar_transaksi.append(
                    [
                        kode_barang[indeks],
                        nama_barang[indeks],
                        jumlah,
                        harga_satuan,
                        total_harga,
                    ]
                )

                print("\n--- STRUK TRANSAKSI ---")
                print(f"Barang         : {nama_barang[indeks]} ({kode_barang[indeks]})")
                print(f"Harga Satuan   : {format_rupiah(harga_satuan)}")
                print(f"Jumlah Beli    : {jumlah}")
                print(f"Subtotal       : {format_rupiah(subtotal)}")
                print(f"Diskon (10%)   : {format_rupiah(potongan_diskon)}")
                print(f"Promo Kel. 5   : {format_rupiah(potongan_promo)}")
                print(f"Total Bayar    : {format_rupiah(total_harga)}")
                print(f"Sisa Stok      : {stok_barang[indeks]}")

        ulang = input("\nIngin melakukan transaksi lagi? (y/t): ").strip().upper()
        # Kondisi akhir do-while diperiksa di bagian bawah loop
        if ulang != "Y":
            break


def laporan_penjualan():
    """
    Menampilkan laporan daftar transaksi dan matriks rekap penjualan 2D
    menggunakan nested loop (Pekan 9 & Pekan 15).
    """
    print("\n--- LAPORAN PENJUALAN ---")
    if len(daftar_transaksi) == 0:
        print("[Info] Belum ada transaksi penjualan yang tercatat.")
        return

    garis = "-" * 86
    print(garis)
    print(
        f"| {'No':<3} | {'Kode':<6} | {'Nama Barang':<22} | "
        f"{'Jumlah':>6} | {'Harga Satuan':>14} | {'Total Harga':>16} |"
    )
    print(garis)

    total_omzet = 0
    total_unit = 0

    # Nested loop untuk membaca baris dan kolom array 2D daftar_transaksi
    for i in range(len(daftar_transaksi)):
        baris = daftar_transaksi[i]
        # Kolom pada baris: [0]=kode, [1]=nama, [2]=jumlah, [3]=harga, [4]=total
        sel_teks = []
        for j in range(len(baris)):
            sel_teks.append(baris[j])

        kode_t = sel_teks[0]
        nama_t = sel_teks[1][:22]
        jumlah_t = sel_teks[2]
        harga_t = sel_teks[3]
        total_t = sel_teks[4]

        total_omzet += total_t
        total_unit += jumlah_t

        print(
            f"| {i + 1:<3} | {kode_t:<6} | {nama_t:<22} | "
            f"{jumlah_t:>6} | {format_rupiah(harga_t):>14} | {format_rupiah(total_t):>16} |"
        )

    print(garis)

    # Cegah ZeroDivisionError sebelum membagi total_omzet dengan jumlah transaksi
    rata_rata = 0.0
    if len(daftar_transaksi) > 0:
        # Pembagian `/` menghasilkan float (contoh casting implisit / hasil float)
        rata_rata = total_omzet / len(daftar_transaksi)

    print(f"Total Transaksi   : {len(daftar_transaksi)}")
    print(f"Total Unit Terjual: {total_unit}")
    print(f"Total Pendapatan  : {format_rupiah(total_omzet)}")
    print(f"Rata-rata/Trans.  : {format_rupiah(round(rata_rata))}")

    # Matriks 2D Rekap Penjualan (jumlah transaksi x jumlah barang) - Pekan 15
    print("\n--- MATRIKS REKAP PENJUALAN (TRANSAKSI x BARANG) ---")
    if len(kode_barang) == 0:
        print("[Info] Tidak ada data barang untuk disusun dalam matriks.")
        return

    matriks_rekap = []
    for t in range(len(daftar_transaksi)):
        baris_matriks = []
        for b in range(len(kode_barang)):
            if daftar_transaksi[t][0] == kode_barang[b]:
                baris_matriks.append(daftar_transaksi[t][2])
            else:
                baris_matriks.append(0)
        matriks_rekap.append(baris_matriks)

    # Cetak header matriks
    header_matriks = f"{'Transaksi':<11} | "
    for b in range(len(kode_barang)):
        header_matriks += f"{kode_barang[b]:>6} | "
    print("-" * len(header_matriks))
    print(header_matriks)
    print("-" * len(header_matriks))

    # Nested loop menampilkan isi matriks_rekap (baris = transaksi, kolom = barang)
    for t in range(len(matriks_rekap)):
        baris_str = f"T-{t + 1:<9} | "
        for b in range(len(matriks_rekap[t])):
            baris_str += f"{matriks_rekap[t][b]:>6} | "
        print(baris_str)
    print("-" * len(header_matriks))


# ==============================================================================
# FUNGSI REKURSI TOTAL NILAI STOK (PEKAN 15)
# ==============================================================================
def hitung_total_stok_rekursif(indeks):
    """
    Menghitung total nilai seluruh stok barang (harga * stok) secara rekursif.

    Cara kerja Call Stack:
    - Setiap pemanggilan `hitung_total_stok_rekursif(indeks)` menumpuk frame baru
      di call stack sambil menunggu hasil dari `indeks + 1`.
    - Saat `indeks == len(kode_barang)`, Base Case tercapai dan mengembalikan 0.
    - Nilai kembalian kemudian dijumlahkan satu per satu dari atas stack ke bawah
      hingga kembali ke pemanggil awal (`indeks = 0`).
    """
    # Base Case: hentikan rekursi jika indeks sudah melewati elemen terakhir
    if indeks >= len(kode_barang):
        return 0

    # Recursive Case: hitung nilai item saat ini + panggil diri sendiri untuk indeks berikutnya
    nilai_item = harga_barang[indeks] * stok_barang[indeks]
    return nilai_item + hitung_total_stok_rekursif(indeks + 1)


def hitung_total_stok():
    """Menampilkan rincian nilai stok per barang dan totalnya menggunakan rekursi."""
    print("\n--- HITUNG TOTAL NILAI STOK (REKURSI) ---")
    if len(kode_barang) == 0:
        print("[Info] Daftar barang kosong. Total nilai stok: Rp0")
        return

    for i in range(len(kode_barang)):
        nilai = harga_barang[i] * stok_barang[i]
        print(
            f"- {kode_barang[i]} ({nama_barang[i]}): "
            f"{stok_barang[i]} x {format_rupiah(harga_barang[i])} = {format_rupiah(nilai)}"
        )

    total_nilai = hitung_total_stok_rekursif(0)
    print("-" * 50)
    print(f"Total Nilai Seluruh Stok (Rekursif): {format_rupiah(total_nilai)}")

# ==============================================================================
# FUNGSI UTAMA / PROGRAM LOOP (PEKAN 9)
# ==============================================================================
def jalankan_program():
    """Menjalankan loop menu utama program sampai pengguna memilih keluar (0)."""
    berjalan = True
    while berjalan:
        tampilkan_menu()
        pilihan = input("Pilih menu (0-9): ").strip()

        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            tampilkan_barang()
        elif pilihan == "3":
            cari_barang_menu()
        elif pilihan == "4":
            bubble_sort()
        elif pilihan == "5":
            selection_sort()
        elif pilihan == "6":
            transaksi_penjualan()
        elif pilihan == "7":
            laporan_penjualan()
        elif pilihan == "8":
            hitung_total_stok()
        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan Sistem Manajemen Toko Sederhana.")
            berjalan = False
            break
        else:
            print("[Peringatan] Pilihan menu tidak valid. Silakan pilih angka 0 sampai 9.")


if __name__ == "__main__":
    jalankan_program()
