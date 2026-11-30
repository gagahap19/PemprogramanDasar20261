
import sys
import math

# ==========================================
# SISTEM MANAJEMEN OBAT PUSKESMAS
# ==========================================

MAX = 10

# Status obat menggunakan bitwise
AKTIF = 1
STOK_RENDAH = 2
PERLU_CEK = 4

# ==========================================
# INISIALISASI DATA AWAL
# ==========================================

nama_obat = [
    "Paracetamol",
    "Amoxicillin",
    "Antasida",
    "Vitamin C",
    "Ibuprofen"
]

kategori_obat = [
    "Tablet",
    "Kapsul",
    "Tablet",
    "Tablet",
    "Tablet"
]

stok_obat = [20, 15, 30, 25, 10]
harga_obat = [5000, 8000, 4000, 6000, 7000]

# Matriks stok: kolom 1 gudang, kolom 2 etalase
matriks_stok = [
    [10, 10],
    [5, 10],
    [15, 15],
    [10, 15],
    [5, 5]
]

status_obat = [AKTIF] * len(nama_obat)

# Inisialisasi Dictionary
data_obat = {}

for i in range(len(nama_obat)):
    data_obat[nama_obat[i]] = {
        "kategori": kategori_obat[i],
        "stok": stok_obat[i],
        "harga": harga_obat[i]
    }

    if stok_obat[i] <= 5:
        status_obat[i] |= STOK_RENDAH


# ==========================================
# FUNGSI INPUT ANGKA
# ==========================================

def input_angka(pesan):
    while True:
        nilai = input(pesan)

        if nilai.isdigit():
            return int(nilai)

        print("Input harus berupa angka!")


def input_desimal(pesan):
    while True:
        try:
            nilai = float(input(pesan))

            if math.isfinite(nilai) and nilai >= 0:
                return nilai

            print("Masukkan angka desimal yang valid!")

        except ValueError:
            print("Input harus berupa angka!")


# ==========================================
# MEMPERBARUI STATUS OBAT
# ==========================================

def perbarui_status(i):
    status_obat[i] = AKTIF

    if stok_obat[i] <= 5:
        status_obat[i] |= STOK_RENDAH

    if stok_obat[i] == 0:
        status_obat[i] |= PERLU_CEK


# ==========================================
# MENU 1: TAMBAH DATA OBAT
# ==========================================

def tambah_obat():
    if len(nama_obat) >= MAX:
        print("Kapasitas data obat sudah penuh!")
        return

    print("\n=== TAMBAH DATA OBAT ===")

    nama = input("Nama obat: ").strip().title()

    if nama == "":
        print("Nama obat tidak boleh kosong!")
        return

    if nama in data_obat:
        print("Obat sudah terdaftar!")
        return

    kategori = input("Kategori obat: ").strip().title()

    if kategori == "":
        print("Kategori tidak boleh kosong!")
        return

    stok = input_angka("Jumlah stok: ")
    harga = input_angka("Harga obat: ")

    gudang = input_angka("Stok di gudang: ")

    if gudang > stok:
        print("Stok gudang tidak boleh melebihi jumlah stok!")
        return

    etalase = stok - gudang

    nama_obat.append(nama)
    kategori_obat.append(kategori)
    stok_obat.append(stok)
    harga_obat.append(harga)

    matriks_stok.append([gudang, etalase])

    data_obat[nama] = {
        "kategori": kategori,
        "stok": stok,
        "harga": harga
    }

    status_obat.append(AKTIF)
    perbarui_status(len(nama_obat) - 1)

    print("Data obat berhasil ditambahkan!")


# ==========================================
# MENU 2: TAMPILKAN DATA OBAT
# ==========================================

def tampil_data():
    print("\n=== DAFTAR DATA OBAT ===")

    if len(nama_obat) == 0:
        print("Belum ada data obat!")
        return

    print("-" * 75)
    print(f"{'No':<5}{'Nama Obat':<18}{'Kategori':<15}{'Stok':<10}{'Harga':<12}")
    print("-" * 75)

    for i in range(len(nama_obat)):
        nama = nama_obat[i]
        data = data_obat[nama]

        print(
            f"{i+1:<5}"
            f"{nama:<18}"
            f"{data['kategori']:<15}"
            f"{data['stok']:<10}"
            f"Rp{data['harga']:<10}"
        )

    print("-" * 75)


# ==========================================
# LINEAR SEARCH
# ==========================================

def linear_search(kunci):
    for i in range(len(nama_obat)):
        if nama_obat[i].lower() == kunci.lower():
            return i

    return -1


# ==========================================
# MENU 3: CARI DATA OBAT
# ==========================================

def cari_obat():
    print("\n=== CARI DATA OBAT ===")

    kunci = input("Masukkan nama obat: ").strip()

    posisi = linear_search(kunci)

    if posisi != -1:
        nama = nama_obat[posisi]
        data = data_obat[nama]

        print("Data obat ditemukan!")
        print("Nama     :", nama)
        print("Kategori :", data["kategori"])
        print("Stok     :", data["stok"])
        print("Harga    : Rp", data["harga"])
    else:
        print("Data obat tidak ditemukan!")


# ==========================================
# MENUKAR DATA UNTUK SORTING
# ==========================================

def tukar_data(a, b):
    nama_obat[a], nama_obat[b] = nama_obat[b], nama_obat[a]
    kategori_obat[a], kategori_obat[b] = kategori_obat[b], kategori_obat[a]
    stok_obat[a], stok_obat[b] = stok_obat[b], stok_obat[a]
    harga_obat[a], harga_obat[b] = harga_obat[b], harga_obat[a]
    matriks_stok[a], matriks_stok[b] = matriks_stok[b], matriks_stok[a]
    status_obat[a], status_obat[b] = status_obat[b], status_obat[a]


# ==========================================
# MENU 4: BUBBLE SORT BERDASARKAN HARGA
# ==========================================

def bubble_sort():
    n = len(nama_obat)

    for i in range(n - 1):
        for j in range(n - i - 1):

            if harga_obat[j] > harga_obat[j + 1]:
                tukar_data(j, j + 1)

    print("Data berhasil diurutkan berdasarkan harga!")
    tampil_data()


# ==========================================
# MENU 5: SELECTION SORT BERDASARKAN STOK
# ==========================================

def selection_sort():
    n = len(nama_obat)

    for i in range(n):
        indeks_min = i

        for j in range(i + 1, n):
            if stok_obat[j] < stok_obat[indeks_min]:
                indeks_min = j

        if indeks_min != i:
            tukar_data(i, indeks_min)

    print("Data berhasil diurutkan berdasarkan stok!")
    tampil_data()


# ==========================================
# REKURSI MENGHITUNG TOTAL STOK
# ==========================================

def total_stok_rekursif(n):
    if n == 0:
        return 0

    return stok_obat[n - 1] + total_stok_rekursif(n - 1)


# ==========================================
# MENU 6: TOTAL SELURUH STOK
# ==========================================

def tampil_total_stok():
    total = total_stok_rekursif(len(stok_obat))

    print("\n=== TOTAL STOK OBAT ===")
    print("Jumlah seluruh stok obat:", total)


# ==========================================
# MENU 7: MENAMPILKAN MATRIKS STOK
# ==========================================

def tampil_matriks():
    print("\n=== MATRIKS STOK OBAT ===")

    print(f"{'Nama Obat':<18}{'Gudang':<12}{'Etalase':<12}")

    for i in range(len(nama_obat)):
        print(
            f"{nama_obat[i]:<18}"
            f"{matriks_stok[i][0]:<12}"
            f"{matriks_stok[i][1]:<12}"
        )


# ==========================================
# MENU 8: HAPUS DATA OBAT
# ==========================================

def hapus_obat():
    print("\n=== HAPUS DATA OBAT ===")

    nama = input("Masukkan nama obat yang ingin dihapus: ").strip()

    posisi = linear_search(nama)

    if posisi == -1:
        print("Data obat tidak ditemukan!")
        return

    kunci = nama_obat[posisi]

    del nama_obat[posisi]
    del kategori_obat[posisi]
    del stok_obat[posisi]
    del harga_obat[posisi]
    del matriks_stok[posisi]
    del status_obat[posisi]

    del data_obat[kunci]

    print("Data obat berhasil dihapus!")


# ==========================================
# MENU 9: INFORMASI TIPE DATA DAN CASTING
# ==========================================

def informasi_tipe_data():
    print("\n=== INFORMASI TIPE DATA ===")

    angka = 100
    desimal = 25.5

    hasil_implicit = angka + desimal
    hasil_eksplisit = int(desimal)

    print("Nilai integer       :", angka)
    print("Tipe data           :", type(angka))
    print("Ukuran integer      :", sys.getsizeof(angka), "byte")

    print("Nilai desimal       :", desimal)
    print("Tipe data           :", type(desimal))

    print("Casting implisit    :", hasil_implicit)
    print("Casting eksplisit   :", hasil_eksplisit)

    print("Batas contoh int32  : -2147483648 sampai 2147483647")


# ==========================================
# MENU 10: MENGHITUNG NILAI SELURUH STOK
# ==========================================

def hitung_nilai_stok():
    total = 0

    for i in range(len(nama_obat)):
        total += stok_obat[i] * harga_obat[i]

    print("\n=== NILAI SELURUH STOK ===")
    print("Total nilai persediaan: Rp", total)


# ==========================================
# MENU 11: MENGUJI PRESISI FLOAT
# ==========================================

def cek_presisi():
    print("\n=== PENGUJIAN PRESISI FLOAT ===")

    a = 0.1
    b = 0.2

    hasil = a + b

    print("0.1 + 0.2 =", hasil)

    if math.isclose(hasil, 0.3):
        print("Hasil mendekati 0.3")
    else:
        print("Hasil tidak sama dengan 0.3")


# ==========================================
# MENU 12: MENAMPILKAN DICTIONARY
# ==========================================

def tampil_dictionary():
    print("\n=== DATA OBAT DALAM DICTIONARY ===")

    if len(data_obat) == 0:
        print("Dictionary masih kosong!")
        return

    for nama, data in data_obat.items():
        print("Nama     :", nama)
        print("Kategori :", data["kategori"])
        print("Stok     :", data["stok"])
        print("Harga    : Rp", data["harga"])
        print("-" * 35)


# ==========================================
# MENU UTAMA
# ==========================================

def main():

    while True:
        print("\n===================================")
        print(" SISTEM MANAJEMEN OBAT PUSKESMAS")
        print("===================================")

        print("1.  Tambah Data Obat")
        print("2.  Tampilkan Data Obat")
        print("3.  Cari Data Obat")
        print("4.  Bubble Sort (Harga)")
        print("5.  Selection Sort (Stok)")
        print("6.  Hitung Total Stok (Rekursi)")
        print("7.  Tampilkan Matriks Stok")
        print("8.  Hapus Data Obat")
        print("9.  Informasi Tipe Data dan Casting")
        print("10. Hitung Nilai Seluruh Stok")
        print("11. Uji Presisi Float")
        print("12. Tampilkan Dictionary")
        print("13. Keluar")

        pilihan = input_angka("Pilih menu (1-13): ")

        if pilihan == 1:
            tambah_obat()

        elif pilihan == 2:
            tampil_data()

        elif pilihan == 3:
            cari_obat()

        elif pilihan == 4:
            bubble_sort()

        elif pilihan == 5:
            selection_sort()

        elif pilihan == 6:
            tampil_total_stok()

        elif pilihan == 7:
            tampil_matriks()

        elif pilihan == 8:
            hapus_obat()

        elif pilihan == 9:
            informasi_tipe_data()

        elif pilihan == 10:
            hitung_nilai_stok()

        elif pilihan == 11:
            cek_presisi()

        elif pilihan == 12:
            tampil_dictionary()

        elif pilihan == 13:
            print("Terima kasih telah menggunakan program!")
            break

        else:
            print("Pilihan menu tidak tersedia!")


# ==========================================
# MENJALANKAN PROGRAM
# ==========================================

if __name__ == "__main__":
    main()
