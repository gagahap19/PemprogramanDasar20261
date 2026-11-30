import sys
import math

# =====================================================
# SISTEM INFORMASI PENGELOLAAN TEMPAT WISATA
# =====================================================

# ARRAY 1 DIMENSI
nama_wisata = ["Pantai Melawai", "Lembah Hijau", "Pulau Derawan"]
harga_wisata = [15000, 25000, 50000]
rating_wisata = [4.5, 4.2, 4.8]
status_wisata = ["Aktif", "Aktif", "Aktif"]

# ARRAY 2 DIMENSI / MATRIKS
matriks_penilaian = [
    [4, 5, 3],
    [5, 4, 4],
    [3, 5, 5]
]

# KONSTANTA / BATAS DATA
BATAS_DATA = 10
BATAS_INTEGER = sys.maxsize
BATAS_FLOAT = sys.float_info.max


# =====================================================
# FUNGSI INPUT
# =====================================================

def input_angka(pesan):
    while True:
        try:
            angka = int(input(pesan))
            return angka
        except ValueError:
            print("Input harus berupa angka!")


def input_rating(pesan):
    while True:
        try:
            angka = float(input(pesan))

            if 0 <= angka <= 5:
                return angka
            else:
                print("Rating harus antara 0 sampai 5!")

        except ValueError:
            print("Input harus berupa angka!")


# =====================================================
# FUNGSI MENAMPILKAN DATA
# =====================================================

def tampilkan_data():
    print("\n========== DATA TEMPAT WISATA ==========")

    # PERULANGAN FOR
    for i in range(len(nama_wisata)):
        print(f"{i + 1}. {nama_wisata[i]}")
        print(f"   Harga : Rp{harga_wisata[i]:,}")
        print(f"   Rating: {rating_wisata[i]:.2f}")
        print(f"   Status: {status_wisata[i]}")
        print("----------------------------------------")


# =====================================================
# FUNGSI TAMBAH DATA
# =====================================================

def tambah_data():
    if len(nama_wisata) >= BATAS_DATA:
        print("Kapasitas data sudah penuh!")
        return

    nama = input("Masukkan nama wisata: ")

    # SIMULASI ARRAY KARAKTER
    array_karakter = list(nama)
    array_karakter.append('\0')

    print("Array karakter:", array_karakter)

    harga = input_angka("Masukkan harga tiket: ")
    rating = input_rating("Masukkan rating (0-5): ")

    nama_wisata.append(nama)
    harga_wisata.append(harga)
    rating_wisata.append(rating)
    status_wisata.append("Aktif")

    print("Data berhasil ditambahkan!")


# =====================================================
# FUNGSI PENCARIAN LINEAR
# =====================================================

def cari_data(nama):
    # LINEAR SEARCH
    for i in range(len(nama_wisata)):
        if nama_wisata[i].lower() == nama.lower():
            return i

    return -1


def pencarian_data():
    nama = input("Masukkan nama wisata yang dicari: ")

    hasil = cari_data(nama)

    if hasil != -1:
        print("\nData ditemukan!")
        print("Nama   :", nama_wisata[hasil])
        print("Harga  :", harga_wisata[hasil])
        print("Rating :", rating_wisata[hasil])
        print("Status :", status_wisata[hasil])
    else:
        print("Data tidak ditemukan!")


# =====================================================
# FUNGSI BUBBLE SORT
# MENGURUTKAN HARGA TERMURAH
# =====================================================

def bubble_sort():
    n = len(harga_wisata)

    for i in range(n):
        for j in range(0, n - i - 1):

            if harga_wisata[j] > harga_wisata[j + 1]:

                # TUKAR HARGA
                harga_wisata[j], harga_wisata[j + 1] = (
                    harga_wisata[j + 1], harga_wisata[j]
                )

                # TUKAR DATA NAMA
                nama_wisata[j], nama_wisata[j + 1] = (
                    nama_wisata[j + 1], nama_wisata[j]
                )

                # TUKAR RATING
                rating_wisata[j], rating_wisata[j + 1] = (
                    rating_wisata[j + 1], rating_wisata[j]
                )

                # TUKAR STATUS
                status_wisata[j], status_wisata[j + 1] = (
                    status_wisata[j + 1], status_wisata[j]
                )

    print("Data berhasil diurutkan berdasarkan harga!")
    tampilkan_data()


# =====================================================
# FUNGSI SELECTION SORT
# MENGURUTKAN RATING TERTINGGI
# =====================================================

def selection_sort():
    n = len(rating_wisata)

    for i in range(n):
        indeks_max = i

        for j in range(i + 1, n):

            if rating_wisata[j] > rating_wisata[indeks_max]:
                indeks_max = j

        # TUKAR DATA
        rating_wisata[i], rating_wisata[indeks_max] = (
            rating_wisata[indeks_max], rating_wisata[i]
        )

        nama_wisata[i], nama_wisata[indeks_max] = (
            nama_wisata[indeks_max], nama_wisata[i]
        )

        harga_wisata[i], harga_wisata[indeks_max] = (
            harga_wisata[indeks_max], harga_wisata[i]
        )

        status_wisata[i], status_wisata[indeks_max] = (
            status_wisata[indeks_max], status_wisata[i]
        )

    print("Data berhasil diurutkan berdasarkan rating!")
    tampilkan_data()


# =====================================================
# FUNGSI REKURSI
# =====================================================

def total_rating(indeks):
    # BASE CASE
    if indeks == len(rating_wisata):
        return 0

    # RECURSIVE CASE
    return rating_wisata[indeks] + total_rating(indeks + 1)


def tampilkan_total_rating():
    hasil = total_rating(0)

    print("\nTotal seluruh rating:", hasil)
    print("Rekursi menggunakan base case untuk menghentikan pemanggilan.")


# =====================================================
# FUNGSI MENAMPILKAN MATRIKS
# =====================================================

def tampilkan_matriks():

    print("\n===== MATRIKS PENILAIAN =====")

    # NESTED LOOP
    for baris in range(len(matriks_penilaian)):
        for kolom in range(len(matriks_penilaian[baris])):
            print(matriks_penilaian[baris][kolom], end=" ")
        print()


# =====================================================
# FUNGSI OPERATOR DAN TIPE DATA
# =====================================================

def demonstrasi_operator():

    print("\n===== DEMONSTRASI OPERATOR =====")

    # TIPE DATA PRIMITIF / DASAR
    bilangan_integer = 10
    bilangan_float = 3.5
    bilangan_string = "25"
    bilangan_boolean = True

    print("Integer :", bilangan_integer)
    print("Float   :", bilangan_float)
    print("String  :", bilangan_string)
    print("Boolean :", bilangan_boolean)

    # IMPLICIT CASTING
    hasil_implicit = bilangan_integer + bilangan_float
    print("Implicit casting:", hasil_implicit)

    # EXPLICIT CASTING
    hasil_explicit = int(bilangan_string)
    print("Explicit casting:", hasil_explicit)

    # OPERATOR ARITMATIKA
    a = 10
    b = 3

    print("\nOperator aritmatika:")
    print("Penjumlahan :", a + b)
    print("Pengurangan :", a - b)
    print("Perkalian   :", a * b)
    print("Pembagian   :", a / b)
    print("Modulus     :", a % b)
    print("Pangkat     :", a ** b)

    # OPERATOR LOGIKA
    print("\nOperator logika:")
    print(a > b and b > 0)
    print(a < b or b > 0)
    print(not (a == b))

    # OPERATOR BITWISE
    print("\nOperator bitwise:")
    print("AND :", a & b)
    print("OR  :", a | b)
    print("XOR :", a ^ b)
    print("NOT :", ~a)

    # PRIORITAS OPERATOR
    hasil_prioritas = 10 + 5 * 2
    hasil_kurung = (10 + 5) * 2

    print("\nPrioritas operator:")
    print("10 + 5 * 2 =", hasil_prioritas)
    print("(10 + 5) * 2 =", hasil_kurung)

    # PRESISI FLOAT
    x = 0.1 + 0.2
    y = 0.3

    print("\nPresisi float:")
    print("0.1 + 0.2 =", x)
    print("0.3 =", y)
    print("Perbandingan langsung:", x == y)
    print("Perbandingan toleransi:", math.isclose(x, y))

    # VARIABEL DINAMIS
    variabel_dinamis = 100
    print("\nVariabel dinamis:", variabel_dinamis)

    variabel_dinamis = "Belajar Python"
    print("Variabel dinamis:", variabel_dinamis)

    variabel_dinamis = 4.5
    print("Variabel dinamis:", variabel_dinamis)

    # BATAS TIPE DATA
    print("\nBatas tipe data:")
    print("sys.maxsize:", BATAS_INTEGER)
    print("Batas float:", BATAS_FLOAT)

    print("Python memiliki integer yang dapat berkembang.")
    print("sys.maxsize bukan batas mutlak integer Python.")


# =====================================================
# FUNGSI DEBUGGING
# =====================================================

def debugging_program():

    print("\n===== DEMONSTRASI DEBUGGING =====")

    angka = 10
    pembagi = 2

    # DEBUG: MENAMPILKAN NILAI VARIABEL
    print("[DEBUG] angka =", angka)
    print("[DEBUG] pembagi =", pembagi)

    if pembagi != 0:
        hasil = angka / pembagi
        print("[DEBUG] hasil pembagian =", hasil)
    else:
        print("[DEBUG] Kesalahan: pembagi bernilai nol!")

    print("Debugging dilakukan dengan memeriksa nilai variabel.")
    print("Contoh ini menunjukkan pemeriksaan sederhana.")


# =====================================================
# SIMULASI DO-WHILE
# =====================================================

def simulasi_do_while():

    print("\n===== SIMULASI DO-WHILE =====")

    # Python tidak memiliki do-while asli.
    # Simulasi: jalankan dahulu, kemudian periksa kondisi.

    while True:

        angka = input_angka("Masukkan angka positif: ")

        if angka > 0:
            print("Angka valid!")
        else:
            print("Angka harus positif!")

        # KONDISI DI AKHIR LOOP
        if angka > 0:
            break


# =====================================================
# SIMULASI LABEL DAN GOTO
# =====================================================

def simulasi_label_goto():

    print("\n===== SIMULASI LABEL DAN GOTO =====")

    # LABEL
    label = "MULAI"

    while True:

        if label == "MULAI":
            print("Program berada pada label MULAI.")
            pilihan = input("Ketik lanjut untuk menuju label LANJUT: ")

            if pilihan.lower() == "lanjut":
                label = "LANJUT"
            else:
                label = "MULAI"

        elif label == "LANJUT":
            print("Program berpindah ke label LANJUT.")
            break

    print("Simulasi perpindahan label selesai.")


# =====================================================
# MENU UTAMA
# =====================================================

def menu_utama():

    # SIMULASI GOTO MENU
    label_menu = "MENU"

    while label_menu == "MENU":

        print("\n====================================")
        print(" SISTEM INFORMASI TEMPAT WISATA")
        print("====================================")
        print("1. Tampilkan Data Wisata")
        print("2. Tambah Data Wisata")
        print("3. Cari Data Wisata")
        print("4. Urutkan Harga (Bubble Sort)")
        print("5. Urutkan Rating (Selection Sort)")
        print("6. Total Rating (Rekursi)")
        print("7. Tampilkan Matriks")
        print("8. Demonstrasi Operator")
        print("9. Demonstrasi Debugging")
        print("10. Simulasi Do-While")
        print("11. Simulasi Label dan Goto")
        print("0. Keluar")
        print("====================================")

        pilihan = input("Pilih menu: ")

        # IF / ELIF
        if pilihan == "1":
            tampilkan_data()

        elif pilihan == "2":
            tambah_data()

        elif pilihan == "3":
            pencarian_data()

        elif pilihan == "4":
            bubble_sort()

        elif pilihan == "5":
            selection_sort()

        elif pilihan == "6":
            tampilkan_total_rating()

        elif pilihan == "7":
            tampilkan_matriks()

        elif pilihan == "8":
            demonstrasi_operator()

        elif pilihan == "9":
            debugging_program()

        elif pilihan == "10":
            simulasi_do_while()

        elif pilihan == "11":
            simulasi_label_goto()

        elif pilihan == "0":
            print("Terima kasih telah menggunakan program!")
            label_menu = "KELUAR"

        else:
            print("Pilihan tidak valid!")

        # CONTINUE
        if label_menu == "MENU":
            continue


# =====================================================
# PROGRAM UTAMA
# =====================================================

menu_utama()
