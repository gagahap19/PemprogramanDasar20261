
import sys
from decimal import Decimal

# ==========================================
# SISTEM PEMESANAN TIKET EVENT BAZAR
# ==========================================

# Matriks 2 dimensi: data tiket [kode, kategori, harga, stok]
data_tiket = [
    ["T01", "Reguler", 15000, 100],
    ["T02", "VIP", 30000, 50],
    ["T03", "VVIP", 50000, 25]
]

# Array 1 dimensi untuk menyimpan data pembeli
nama_pembeli = []
kategori_pembeli = []
jumlah_tiket = []
total_bayar = []
status_transaksi = []

# Batas kapasitas data
MAX_TRANSAKSI = 100

# Bitwise flag
LUNAS = 1
TERVERIFIKASI = 2


# ==========================================
# FUNGSI MENAMPILKAN DAFTAR TIKET
# ==========================================

def tampilkan_tiket():
    print("\n========== DAFTAR TIKET BAZAR ==========")

    print("-" * 48)

    print("{:<8} {:<12} {:<15} {:<10}".format(
        "Kode", "Kategori", "Harga", "Stok"
    ))

    # Nested loop untuk menampilkan matriks
    for baris in data_tiket:
        for kolom in baris:
            print(str(kolom), end=" | ")
        print()

    print("-" * 48)


# ==========================================
# FUNGSI INPUT JUMLAH TIKET
# ==========================================

def input_jumlah():
    # Simulasi do-while menggunakan while True
    while True:
        try:
            jumlah = int(input("Masukkan jumlah tiket: "))

            if 1 <= jumlah <= sys.maxsize:
                return jumlah
            else:
                print("Jumlah tiket tidak valid!")

        except ValueError:
            print("Input harus berupa angka!")


# ==========================================
# FUNGSI PEMBELIAN TIKET
# ==========================================

def beli_tiket():
    if len(nama_pembeli) >= MAX_TRANSAKSI:
        print("Kapasitas transaksi sudah penuh!")
        return

    tampilkan_tiket()

    nama = input("Masukkan nama pembeli: ").strip()

    if nama == "":
        print("Nama tidak boleh kosong!")
        return

    # Manipulasi string menggunakan char array
    nama_char = list(nama)

    # Menggabungkan kembali karakter menjadi string
    nama = "".join(nama_char).title()

    kode = input("Masukkan kode tiket: ").upper()

    # Linear Search untuk mencari kategori tiket
    indeks = -1

    for i in range(len(data_tiket)):
        if data_tiket[i][0] == kode:
            indeks = i
            break

    if indeks == -1:
        print("Kode tiket tidak ditemukan!")
        return

    jumlah = input_jumlah()

    harga = data_tiket[indeks][2]
    stok = data_tiket[indeks][3]

    if jumlah > stok:
        print("Stok tiket tidak mencukupi!")
        return

    # Type casting implisit: int dikonversi menjadi Decimal
    # Type casting eksplisit: konversi menggunakan Decimal()
    harga_decimal = Decimal(str(harga))
    jumlah_decimal = Decimal(str(jumlah))

    total = harga_decimal * jumlah_decimal

    # Pengecekan batas kapasitas tipe data
    if harga > sys.maxsize or jumlah > sys.maxsize:
        print("Nilai melebihi batas kapasitas!")
        return

    # Operasi bitwise untuk status transaksi
    status = LUNAS | TERVERIFIKASI

    # Menyimpan data ke array 1 dimensi
    nama_pembeli.append(nama)
    kategori_pembeli.append(data_tiket[indeks][1])
    jumlah_tiket.append(jumlah)
    total_bayar.append(total)
    status_transaksi.append(status)

    # Mengurangi stok tiket
    data_tiket[indeks][3] -= jumlah

    print("\n========== PEMBELIAN BERHASIL ==========")
    print("Nama Pembeli :", nama)
    print("Kategori     :", data_tiket[indeks][1])
    print("Jumlah Tiket :", jumlah)
    print("Total Bayar  : Rp", format(total, ",.0f"))

    if status & LUNAS:
        print("Status       : LUNAS")

    print("========================================")


# ==========================================
# FUNGSI MENAMPILKAN DATA PEMBELI
# ==========================================

def tampilkan_pembeli():
    if len(nama_pembeli) == 0:
        print("\nBelum ada data pembelian!")
        return

    print("\n================ DATA PEMBELI ================")

    print("{:<4} {:<18} {:<12} {:<8} {:<15}".format(
        "No", "Nama", "Kategori", "Jumlah", "Total"
    ))

    # Perulangan for
    for i in range(len(nama_pembeli)):
        print("{:<4} {:<18} {:<12} {:<8} Rp {:<12}".format(
            i + 1,
            nama_pembeli[i],
            kategori_pembeli[i],
            jumlah_tiket[i],
            format(total_bayar[i], ",.0f")
        ))

    print("================================================")


# ==========================================
# FUNGSI LINEAR SEARCH
# ==========================================

def cari_pembeli():
    cari = input("\nMasukkan nama yang dicari: ").strip().casefold()

    ditemukan = False

    for i in range(len(nama_pembeli)):
        if nama_pembeli[i].casefold() == cari:
            print("\nData ditemukan!")
            print("Nama     :", nama_pembeli[i])
            print("Kategori :", kategori_pembeli[i])
            print("Jumlah   :", jumlah_tiket[i])
            print("Total    : Rp", format(total_bayar[i], ",.0f"))
            ditemukan = True
            break

    if not ditemukan:
        print("Data pembeli tidak ditemukan!")


# ==========================================
# FUNGSI BUBBLE SORT
# Mengurutkan berdasarkan total pembayaran
# ==========================================

def bubble_sort():
    n = len(nama_pembeli)

    if n == 0:
        print("Belum ada data!")
        return

    for i in range(n - 1):
        for j in range(n - i - 1):

            if total_bayar[j] > total_bayar[j + 1]:

                # Menukar semua data yang berkaitan
                nama_pembeli[j], nama_pembeli[j + 1] = nama_pembeli[j + 1], nama_pembeli[j]

                kategori_pembeli[j], kategori_pembeli[j + 1] = kategori_pembeli[j + 1], kategori_pembeli[j]

                jumlah_tiket[j], jumlah_tiket[j + 1] = jumlah_tiket[j + 1], jumlah_tiket[j]

                total_bayar[j], total_bayar[j + 1] = total_bayar[j + 1], total_bayar[j]

                status_transaksi[j], status_transaksi[j + 1] = status_transaksi[j + 1], status_transaksi[j]

    print("\nData berhasil diurutkan menggunakan Bubble Sort!")
    tampilkan_pembeli()


# ==========================================
# FUNGSI SELECTION SORT
# Mengurutkan berdasarkan nama pembeli
# ==========================================

def selection_sort():
    n = len(nama_pembeli)

    if n == 0:
        print("Belum ada data!")
        return

    for i in range(n):
        indeks_min = i

        for j in range(i + 1, n):
            if nama_pembeli[j].lower() < nama_pembeli[indeks_min].lower():
                indeks_min = j

        # Menukar data
        nama_pembeli[i], nama_pembeli[indeks_min] = nama_pembeli[indeks_min], nama_pembeli[i]

        kategori_pembeli[i], kategori_pembeli[indeks_min] = kategori_pembeli[indeks_min], kategori_pembeli[i]

        jumlah_tiket[i], jumlah_tiket[indeks_min] = jumlah_tiket[indeks_min], jumlah_tiket[i]

        total_bayar[i], total_bayar[indeks_min] = total_bayar[indeks_min], total_bayar[i]

        status_transaksi[i], status_transaksi[indeks_min] = status_transaksi[indeks_min], status_transaksi[i]

    print("\nData berhasil diurutkan menggunakan Selection Sort!")
    tampilkan_pembeli()


# ==========================================
# FUNGSI REKURSIF
# Menghitung total seluruh tiket terjual
# ==========================================

def hitung_total_tiket(indeks):
    # Base case
    if indeks >= len(jumlah_tiket):
        return 0

    # Recursive case
    return jumlah_tiket[indeks] + hitung_total_tiket(indeks + 1)


# ==========================================
# FUNGSI LAPORAN
# ==========================================

def laporan():
    total_transaksi = len(nama_pembeli)

    total_tiket = hitung_total_tiket(0)

    total_pendapatan = sum(total_bayar)

    print("\n========== LAPORAN BAZAR ==========")
    print("Total Transaksi :", total_transaksi)
    print("Total Tiket     :", total_tiket)
    print("Total Pendapatan: Rp", format(total_pendapatan, ",.0f"))
    print("===================================")


# ==========================================
# FUNGSI DEMONSTRASI TIPE DATA
# ==========================================

def demonstrasi_tipe_data():
    print("\n========== DEMONSTRASI TIPE DATA ==========")

    # Pengecekan kapasitas tipe data
    print("Batas integer praktis :", sys.maxsize)
    print("Batas float            :", sys.float_info.max)

    # Type casting implisit
    angka = 10
    desimal = 2.5
    hasil = angka + desimal

    print("Casting implisit       :", hasil)
    print("Tipe data hasil        :", type(hasil))

    # Type casting eksplisit
    harga = "15000"
    harga_angka = int(harga)

    print("Casting eksplisit      :", harga_angka)

    # Floating-point
    print("Perhitungan float      :", 0.1 + 0.2)

    # Presisi menggunakan Decimal
    print("Perhitungan Decimal    :", Decimal("0.1") + Decimal("0.2"))

    print("============================================")


# ==========================================
# PROGRAM UTAMA
# ==========================================

# Variabel label sebagai simulasi perpindahan goto
label = "MENU_UTAMA"

while label != "SELESAI":

    if label == "MENU_UTAMA":

        print("\n====================================")
        print("       SISTEM TIKET EVENT BAZAR")
        print("====================================")
        print("1. Lihat Daftar Tiket")
        print("2. Beli Tiket")
        print("3. Lihat Data Pembeli")
        print("4. Cari Data Pembeli")
        print("5. Urutkan Data (Bubble Sort)")
        print("6. Urutkan Data (Selection Sort)")
        print("7. Laporan Penjualan")
        print("8. Demonstrasi Tipe Data")
        print("9. Keluar")
        print("====================================")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tampilkan_tiket()

        elif pilihan == "2":
            beli_tiket()

        elif pilihan == "3":
            tampilkan_pembeli()

        elif pilihan == "4":
            cari_pembeli()

        elif pilihan == "5":
            bubble_sort()

        elif pilihan == "6":
            selection_sort()

        elif pilihan == "7":
            laporan()

        elif pilihan == "8":
            demonstrasi_tipe_data()

        elif pilihan == "9":
            label = "SELESAI"
            continue

        else:
            print("Pilihan tidak tersedia!")

        # Kembali ke label menu utama
        label = "MENU_UTAMA"

print("\nTerima kasih telah menggunakan program!")
print("Program selesai.")
