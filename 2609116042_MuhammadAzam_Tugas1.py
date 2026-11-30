# ==========================================================
# PROGRAM SISTEM MANAJEMEN PERPUSTAKAAN
# Bahasa: Python | Kapasitas: 20 buku | Satu file
# ==========================================================

from decimal import Decimal, InvalidOperation
import math

KAPASITAS = 20
BATAS_INT32_MIN = -(2**31)
BATAS_INT32 = 2**31 - 1
BATAS_STOK = 65535
KATEGORI = ["Fiksi", "Nonfiksi", "Sains", "Teknologi"]

# Bit flag: 1 = pernah dipinjam, 2 = favorit
FLAG_DIPINJAM = 1
FLAG_FAVORIT = 2

# Setiap list di bawah merupakan array satu dimensi.
# Data pada indeks yang sama adalah milik buku yang sama.
def buat_data():
    return {
        "kode": [], "judul": [], "penulis": [], "kategori": [],
        "tahun": [], "stok": [], "dipinjam": [], "harga": [], "flag": []
    }


def jumlah_buku(data):
    return len(data["kode"])


# Contoh manipulasi string seperti char array.
def rapikan_teks(teks):
    karakter = list(teks)       # string menjadi list karakter
    while karakter and karakter[0] == " ":
        karakter.pop(0)
    while karakter and karakter[-1] == " ":
        karakter.pop()
    return "".join(karakter)    # list karakter menjadi string lagi


def input_teks(pesan):
    while True:
        teks = rapikan_teks(input(pesan))
        if teks:
            return teks
        print("Input tidak boleh kosong.")


def input_angka(pesan, minimum, maksimum):
    while True:
        try:
            angka = int(input(pesan))  # type casting eksplisit: str -> int
            if minimum <= angka <= maksimum:
                return angka
            print("Angka di luar batas yang diperbolehkan.")
        except ValueError:
            print("Masukkan bilangan bulat.")


def input_harga(pesan):
    while True:
        try:
            harga = Decimal(input(pesan).replace(",", "."))
            if harga.is_finite() and harga >= 0:
                return harga
            print("Harga harus berupa angka nol atau lebih.")
        except InvalidOperation:
            print("Masukkan harga yang valid, misalnya 25000 atau 25000.50.")


def konfirmasi(pesan):
    # Simulasi do-while: pertanyaan dijalankan minimal satu kali.
    while True:
        jawaban = input(pesan + " (y/n): ").lower()
        if jawaban == "y":
            return True
        if jawaban == "n":
            return False
        print("Masukkan y atau n.")


# -------------------- TAMBAH DAN TAMPIL --------------------
def tambah_buku(data):
    if jumlah_buku(data) >= KAPASITAS:
        print("Kapasitas perpustakaan sudah penuh.")
        return

    kode = input_teks("Kode buku: ").upper()
    if kode in data["kode"]:
        print("Kode sudah digunakan.")
        return

    judul = input_teks("Judul buku: ")
    penulis = input_teks("Nama penulis: ")

    print("Kategori:")
    for i in range(len(KATEGORI)):
        print(f"{i + 1}. {KATEGORI[i]}")
    pilih = input_angka("Pilih kategori: ", 1, len(KATEGORI))
    kategori = KATEGORI[pilih - 1]

    tahun = input_angka("Tahun terbit: ", 1450, 2100)
    stok = input_angka("Jumlah stok: ", 0, BATAS_STOK)
    harga = input_harga("Harga buku: ")

    # Menambahkan data ke masing-masing array satu dimensi.
    data["kode"].append(kode)
    data["judul"].append(judul)
    data["penulis"].append(penulis)
    data["kategori"].append(kategori)
    data["tahun"].append(tahun)
    data["stok"].append(stok)
    data["dipinjam"].append(0)
    data["harga"].append(harga)
    data["flag"].append(0)
    print("Buku berhasil ditambahkan.")


def tampilkan_buku(data):
    print("\nDAFTAR BUKU PERPUSTAKAAN")
    print("+----+--------+----------------------+------------+-------+-------+")
    print("| No | Kode   | Judul                | Kategori   | Tahun | Stok  |")
    print("+----+--------+----------------------+------------+-------+-------+")

    if jumlah_buku(data) == 0:
        print("|                 Belum ada data buku.                            |")
    else:
        for i in range(jumlah_buku(data)):
            print(f"| {i+1:<2} | {data['kode'][i]:<6} | {data['judul'][i][:20]:<20} "
                  f"| {data['kategori'][i]:<10} | {data['tahun'][i]:<5} "
                  f"| {data['stok'][i]:<5} |")
    print("+----+--------+----------------------+------------+-------+-------+")
    print(f"Jumlah buku: {jumlah_buku(data)}/{KAPASITAS}")


# ------------------------ PENCARIAN -------------------------
def linear_search(data, kata_kunci):
    # Linear Search: periksa data dari indeks pertama sampai terakhir.
    for i in range(jumlah_buku(data)):
        if (data["kode"][i].lower() == kata_kunci.lower()
                or kata_kunci.lower() in data["judul"][i].lower()):
            return i
    return -1


def cari_buku(data):
    kunci = input_teks("Masukkan kode atau judul: ")
    indeks = linear_search(data, kunci)
    if indeks == -1:
        print("Buku tidak ditemukan.")
    else:
        print("Buku ditemukan:", data["judul"][indeks])
        print("Penulis:", data["penulis"][indeks])
        print("Stok:", data["stok"][indeks])


# ------------------- PEMINJAMAN / PENGEMBALIAN --------------
def pinjam_buku(data):
    kode = input_teks("Kode buku yang dipinjam: ").upper()
    i = linear_search(data, kode)
    if i == -1:
        print("Buku tidak ditemukan.")
    elif data["stok"][i] - data["dipinjam"][i] <= 0:
        print("Stok tidak tersedia.")
    else:
        jumlah = input_angka("Jumlah yang dipinjam: ", 1,
                             data["stok"][i] - data["dipinjam"][i])
        data["dipinjam"][i] += jumlah
        data["flag"][i] |= FLAG_DIPINJAM  # bitwise OR mengaktifkan flag
        print("Peminjaman berhasil.")


def kembalikan_buku(data):
    kode = input_teks("Kode buku yang dikembalikan: ").upper()
    i = linear_search(data, kode)
    if i == -1:
        print("Buku tidak ditemukan.")
    elif data["dipinjam"][i] == 0:
        print("Tidak ada buku yang sedang dipinjam.")
    else:
        jumlah = input_angka("Jumlah yang dikembalikan: ", 1, data["dipinjam"][i])
        data["dipinjam"][i] -= jumlah
        print("Pengembalian berhasil.")


# --------------------------- SORTING -------------------------
def tukar_data(data, a, b):
    # Tukar semua kolom agar informasi buku tetap berada pada baris sama.
    for nama_array in data:
        data[nama_array][a], data[nama_array][b] = data[nama_array][b], data[nama_array][a]


def bubble_sort(data):
    n = jumlah_buku(data)
    for i in range(n - 1):
        for j in range(n - 1 - i):  # nested loop
            if data["judul"][j].lower() > data["judul"][j + 1].lower():
                tukar_data(data, j, j + 1)
    return data


def selection_sort(data):
    n = jumlah_buku(data)
    for i in range(n - 1):
        indeks_terkecil = i
        for j in range(i + 1, n):  # nested loop
            if data["judul"][j].lower() < data["judul"][indeks_terkecil].lower():
                indeks_terkecil = j
        tukar_data(data, i, indeks_terkecil)
    return data


def menu_sorting(data):
    print("1. Bubble Sort\n2. Selection Sort")
    pilihan = input_angka("Pilih metode: ", 1, 2)
    if pilihan == 1:
        bubble_sort(data)
        print("Buku diurutkan dengan Bubble Sort.")
    else:
        selection_sort(data)
        print("Buku diurutkan dengan Selection Sort.")
    tampilkan_buku(data)


# -------------------- MATRIKS DAN REKURSI -------------------
def buat_matriks(data):
    # Matriks 2D: baris = kategori, kolom = jumlah judul dan jumlah stok.
    matriks = [[0, 0] for _ in range(len(KATEGORI))]
    for baris in range(len(KATEGORI)):
        for i in range(jumlah_buku(data)):  # nested loop
            if data["kategori"][i] == KATEGORI[baris]:
                matriks[baris][0] += 1
                matriks[baris][1] += data["stok"][i]
    return matriks


def total_stok_rekursif(data, indeks=0):
    # Base case: semua buku sudah diperiksa.
    if indeks == jumlah_buku(data):
        return 0
    return data["stok"][indeks] + total_stok_rekursif(data, indeks + 1)


def laporan(data):
    matriks = buat_matriks(data)
    print("\nREKAP PERPUSTAKAAN")
    print("+------------+--------------+-------------+")
    print("| Kategori   | Jumlah Judul | Total Stok  |")
    print("+------------+--------------+-------------+")
    for i in range(len(KATEGORI)):
        print(f"| {KATEGORI[i]:<10} | {matriks[i][0]:<12} | {matriks[i][1]:<11} |")
    print("+------------+--------------+-------------+")
    print("Total seluruh stok (rekursi):", total_stok_rekursif(data))


# -------------------- DEMONSTRASI KONSEP --------------------
def demonstrasi():
    print("\nDEMONSTRASI KONSEP PEMROGRAMAN")

    # Pengecekan batas tipe data: simulasi integer 32-bit.
    angka = 100
    print("Batas simulasi int32:", BATAS_INT32_MIN, "sampai", BATAS_INT32)
    print("Angka berada dalam batas:", BATAS_INT32_MIN <= angka <= BATAS_INT32)

    # Casting implisit dan eksplisit.
    hasil_implicit = 5 + 2.5       # int otomatis menjadi float
    hasil_eksplisit = int("25")   # string diubah menjadi integer
    print("Casting implisit 5 + 2.5 =", hasil_implicit)
    print("Casting eksplisit int('25') =", hasil_eksplisit)

    # Aritmetika, logika, bitwise, dan prioritas operator.
    print("Aritmetika 2 + 3 * 4 =", 2 + 3 * 4)
    print("Logika (5 > 2) and (3 > 1) =", (5 > 2) and (3 > 1))
    status = FLAG_DIPINJAM | FLAG_FAVORIT
    print("Bitwise OR status =", status)
    print("Bitwise AND cek favorit =", bool(status & FLAG_FAVORIT))

    # Floating-point tidak selalu tepat; Decimal lebih cocok untuk uang.
    hasil_float = 0.1 + 0.2
    hasil_decimal = Decimal("0.1") + Decimal("0.2")
    print("Float 0.1 + 0.2 =", hasil_float)
    print("isclose ke 0.3 =", math.isclose(hasil_float, 0.3))
    print("Decimal 0.1 + 0.2 =", hasil_decimal)

    # Variabel dinamis: tipe nilai dapat berubah ketika program berjalan.
    nilai = 10
    print("Variabel tahap 1:", nilai, type(nilai).__name__)
    nilai = "sepuluh"
    print("Variabel tahap 2:", nilai, type(nilai).__name__)


# -------------------------- MENU -----------------------------
def tampilkan_menu():
    print("\n========================================")
    print("       SISTEM MANAJEMEN PERPUSTAKAAN")
    print("========================================")
    print("1. Tambah buku")
    print("2. Tampilkan buku")
    print("3. Cari buku")
    print("4. Pinjam buku")
    print("5. Kembalikan buku")
    print("6. Urutkan buku")
    print("7. Laporan matriks dan rekursi")
    print("8. Demonstrasi konsep")
    print("9. Keluar")


def jalankan_program(data):
    # Simulasi goto: variabel label menentukan bagian yang dijalankan.
    label = "MENU"
    while label != "SELESAI":
        if label == "MENU":
            tampilkan_menu()
            pilihan = input("Pilih menu: ")
            tujuan = {
                "1": "TAMBAH", "2": "TAMPIL", "3": "CARI",
                "4": "PINJAM", "5": "KEMBALI", "6": "SORT",
                "7": "LAPORAN", "8": "DEMO", "9": "KONFIRMASI_KELUAR"
            }
            label = tujuan.get(pilihan, "MENU")
            if pilihan not in tujuan:
                print("Pilihan tidak tersedia.")

        elif label == "TAMBAH":
            tambah_buku(data)
            label = "MENU"
        elif label == "TAMPIL":
            tampilkan_buku(data)
            label = "MENU"
        elif label == "CARI":
            cari_buku(data)
            label = "MENU"
        elif label == "PINJAM":
            pinjam_buku(data)
            label = "MENU"
        elif label == "KEMBALI":
            kembalikan_buku(data)
            label = "MENU"
        elif label == "SORT":
            menu_sorting(data)
            label = "MENU"
        elif label == "LAPORAN":
            laporan(data)
            label = "MENU"
        elif label == "DEMO":
            demonstrasi()
            label = "MENU"
        elif label == "KONFIRMASI_KELUAR":
            if konfirmasi("Yakin ingin keluar?"):
                label = "SELESAI"
            else:
                label = "MENU"

    print("Terima kasih telah menggunakan program perpustakaan.")


def main():
    data_perpustakaan = buat_data()
    jalankan_program(data_perpustakaan)


if __name__ == "__main__":
    main()
