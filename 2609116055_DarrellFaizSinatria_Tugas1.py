
import sys
import math

MAX_BUKU = 100
MAX_INT = sys.maxsize
MAX_FLOAT = sys.float_info.max

# Array satu dimensi
kode = []
judul = []
penulis = []
harga = []
status = []

# Matriks dua dimensi (3 gudang)
stok = []

# Konstanta bitwise
TERSEDIA = 1
POPULER = 2
DISKON = 4


# input buku dengan validasi
# FUNGSI INPUT

def input_angka(pesan):
    while True:
        try:
            nilai = int(input(pesan))
            if 0 <= nilai <= MAX_INT:
                return nilai
            print("Angka melebihi batas!")
        except ValueError:
            print("Input harus berupa angka!")


# append buku baru ke dalam array dan matrikss
# TAMBAH BUKU


def tambah_buku():
    if len(kode) >= MAX_BUKU:
        print("Kapasitas buku penuh!")
        return

    k = input("Kode buku: ").upper()

    if k in kode:
        print("Kode sudah terdaftar!")
        return

    j = input("Judul buku: ")[:50]
    p = input("Nama penulis: ")[:40]

    h = float(input("Harga buku: "))

    if not math.isfinite(h) or h < 0 or h > MAX_FLOAT:
        print("Harga tidak valid!")
        return

    # Array karakter (char array)
    karakter_judul = list(j)
    karakter_penulis = list(p)

    # Matriks stok
    data_stok = []

    for i in range(3):
        data_stok.append(input_angka(f"Stok gudang {i+1}: "))

    kode.append(k)
    judul.append(karakter_judul)
    penulis.append(karakter_penulis)
    harga.append(h)
    stok.append(data_stok)

    # Status awal menggunakan bitwise
    status.append(TERSEDIA)

    print("Buku berhasil ditambahkan!")


# menampillkan data awal buuku
# TAMPILKAN DATA

def tampilkan_buku():
    print("\n========== DAFTAR BUKU ==========")

    if len(kode) == 0:
        print("Data masih kosong!")
        return

    print(f"{'Kode':<10}{'Judul':<20}{'Penulis':<20}{'Harga':>12}{'Stok':>8}")

    for i in range(len(kode)):
        total = sum(stok[i])

        print(
            f"{kode[i]:<10}"
            f"{''.join(judul[i]):<20}"
            f"{''.join(penulis[i]):<20}"
            f"{harga[i]:>12,.2f}"
            f"{total:>8}"
        )


# pencaarian bukuu
# LINEAR SEARCH


def cari_buku(target):
    for i in range(len(kode)):
        if kode[i] == target:
            return i

    return -1


# BUBBLE SORT
# Mengurutkan harga DdARi yang taermurah


def bubble_sort():
    n = len(kode)

    for i in range(n - 1):
        for j in range(n - i - 1):

            if harga[j] > harga[j + 1]:

                # Tukar seluruh data buku
                for data in [kode, judul, penulis, harga, stok, status]:
                    data[j], data[j+1] = data[j+1], data[j]

    print("Berhasil diurutkan dengan Bubble Sort!")



# SELECTION SORT
# Mengurutkan stok terbanyak

def selection_sort():
    n = len(kode)

    for i in range(n - 1):
        terbesar = i

        for j in range(i + 1, n):
            if sum(stok[j]) > sum(stok[terbesar]):
                terbesar = j

        for data in [kode, judul, penulis, harga, stok, status]:
            data[i], data[terbesar] = data[terbesar], data[i]

    print("Berhasil diurutkan dengan Selection Sort!")


# NESTED LOOP DAN MATRIKS

def tampilkan_stok():
    print("\n========== MATRIKS STOK ==========")

    for i in range(len(kode)):
        print(kode[i], end=" : ")

        for j in range(3):
            print(f"Gudang {j+1} = {stok[i][j]}", end=" | ")

        print()


# BITWISE STATUS BUKU

def kelola_status():
    target = input("Masukkan kode buku: ").upper()
    i = cari_buku(target)

    if i == -1:
        print("Buku tidak ditemukan!")
        return

    print("1. Aktifkan status populer")
    print("2. Aktifkan diskon")
    print("3. Hapus status populer")
    print("4. Hapus status diskon")

    pilih = input_angka("Pilih: ")

    if pilih == 1:
        status[i] |= POPULER
    elif pilih == 2:
        status[i] |= DISKON
    elif pilih == 3:
        status[i] &= ~POPULER
    elif pilih == 4:
        status[i] &= ~DISKON
    else:
        print("Pilihan tidak valid!")
        return

    print("Status berhasil diperbarui!")
    print("Kode status:", format(status[i], "04b"))

    if status[i] & POPULER:
        print("Buku populer")
    if status[i] & DISKON:
        print("Buku mendapatkan diskon")


#BAGIAN  FUNGSI REKURSIF

def hitung_stok(data, i=0):
    # Base case
    if i == len(data):
        return 0

    # Recursive case
    return data[i] + hitung_stok(data, i + 1)


def laporan():
    semua_stok = []

    for baris in stok:
        for nilai in baris:
            semua_stok.append(nilai)

    total = hitung_stok(semua_stok)

    print("Jumlah jenis buku:", len(kode))
    print("Total seluruh stok:", total)



# BAGIAN  DEMONSTRASI TIPE DATA DAN OPERATOR .....................

def demonstrasi():
    # Konversi implisit
    a = 10
    b = 2.5
    hasil = a + b

    # Konversi eksplisit
    c = int(hasil)

    print("Konversi implisit:", hasil)
    print("Konversi eksplisit:", c)

    # Batas tipe data
    print("Batas integer:", MAX_INT)
    print("Batas float:", MAX_FLOAT)

    # Aritmetika dan precedence
    print("10 + 5 * 2 =", 10 + 5 * 2)

    # Operasi logika
    print("Hasil logika:", a > 5 and b > 2)

    # Presisi floating-point
    print("0.1 + 0.2 =", format(0.1 + 0.2, ".17f"))
    print("Presisi:", math.isclose(0.1 + 0.2, 0.3))


# ini b agian menu utama
# PROGRAM UTAMA

def menu():

    # Simulasi label dan goto
    label = "MENU"

    # Simulasi do-while menggunakan while
    while label != "SELESAI":

        if label == "MENU":

            print("\n===== TOKO BUKU CERDAS =====")
            print("1. Tambah buku")
            print("2. Tampilkan buku")
            print("3. Cari buku")
            print("4. Bubble Sort")
            print("5. Selection Sort")
            print("6. Tampilkan stok")
            print("7. Kelola status")
            print("8. Laporan stok")
            print("9. Demonstrasi tipe data")
            print("0. Keluar")

            pilih = input("Pilih menu: ")

            if pilih == "1":
                tambah_buku()

            elif pilih == "2":
                tampilkan_buku()

            elif pilih == "3":
                target = input("Kode buku: ").upper()
                i = cari_buku(target)

                if i != -1:
                    print("Buku ditemukan:", "".join(judul[i]))
                else:
                    print("Buku tidak ditemukan!")

            elif pilih == "4":
                bubble_sort()
                tampilkan_buku()

            elif pilih == "5":
                selection_sort()
                tampilkan_buku()

            elif pilih == "6":
                tampilkan_stok()

            elif pilih == "7":
                kelola_status()

            elif pilih == "8":
                laporan()

            elif pilih == "9":
                demonstrasi()

            elif pilih == "0":
                label = "SELESAI"
                continue

            else:
                print("Pilihan tidak tersedia!")

            # Kembali ke label MENU
            label = "MENU"

            input("\nTekan ENTER untuk lanjut...")

    print("\nTerima kasih telah menggunakan aplikasi!")


if __name__ == "__main__":
    menu()
