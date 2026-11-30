
import sys
import math

# =====================================
# APLIKASI PENGELOLAAN NILAI SISWA
# =====================================

MAX_SISWA = 100
BATAS_INTEGER = sys.maxsize
BATAS_FLOAT = sys.float_info.max

# Flag menggunakan operasi bitwise
AKTIF = 1
LULUS = 2
REMEDIAL = 4

# Array satu dimensi
nama_siswa = []

# Matriks dua dimensi: tugas, UTS, UAS
data_nilai = []

# Variabel dinamis
jumlah_siswa = 0


# =====================================
# FUNGSI INPUT
# =====================================

def input_angka(pesan, minimum=0, maksimum=100):
    while True:
        try:
            angka = int(input(pesan))

            if minimum <= angka <= maksimum:
                return angka
            else:
                print("Angka di luar batas!")

        except ValueError:
            print("Masukkan angka yang benar!")


def input_nama():
    while True:
        nama = input("Masukkan nama siswa: ").strip()

        if nama == "":
            print("Nama tidak boleh kosong!")
        elif len(nama) > 30:
            print("Nama maksimal 30 karakter!")
        else:
            # Manipulasi string seperti char array
            char_array = list(nama)
            nama = "".join(char_array)
            return nama


# =====================================
# FUNGSI MENGHITUNG NILAI
# =====================================

def hitung_rata_rata(nilai):
    total = sum(nilai)

    # Type casting eksplisit
    rata = float(total) / len(nilai)

    return round(rata, 2)


def status_siswa(rata):
    if rata >= 75:
        return "LULUS", AKTIF | LULUS
    else:
        return "REMEDIAL", AKTIF | REMEDIAL


# =====================================
# TAMBAH DATA
# =====================================

def tambah_data():
    global jumlah_siswa

    if jumlah_siswa >= MAX_SISWA:
        print("Kapasitas siswa sudah penuh!")
        return

    print("\n=== TAMBAH DATA SISWA ===")

    nama = input_nama()

    nilai_tugas = input_angka("Nilai tugas: ")
    nilai_uts = input_angka("Nilai UTS: ")
    nilai_uas = input_angka("Nilai UAS: ")

    nama_siswa.append(nama)

    # Menyimpan data dalam matriks
    data_nilai.append([
        nilai_tugas,
        nilai_uts,
        nilai_uas
    ])

    jumlah_siswa += 1

    print("Data berhasil ditambahkan!")


# =====================================
# TAMPILKAN DATA
# =====================================

def tampilkan_data():
    if jumlah_siswa == 0:
        print("\nBelum ada data siswa!")
        return

    print("\n" + "=" * 85)
    print("                 DAFTAR NILAI SISWA")
    print("=" * 85)

    print(f"{'No':<5}{'Nama':<20}{'Tugas':<10}"
          f"{'UTS':<10}{'UAS':<10}{'Rata-rata':<12}{'Status':<12}")

    print("-" * 85)

    # Perulangan for
    for i in range(jumlah_siswa):
        rata = hitung_rata_rata(data_nilai[i])
        status, flag = status_siswa(rata)

        print(f"{i+1:<5}{nama_siswa[i]:<20}"
              f"{data_nilai[i][0]:<10}"
              f"{data_nilai[i][1]:<10}"
              f"{data_nilai[i][2]:<10}"
              f"{rata:<12.2f}{status:<12}")

    print("=" * 85)

    # Nested loop untuk menampilkan matriks
    print("\n=== MATRIKS DATA NILAI ===")

    for i in range(jumlah_siswa):
        print(nama_siswa[i], end=" : ")

        for j in range(3):
            print(data_nilai[i][j], end=" ")

        print()


# =====================================
# LINEAR SEARCH
# =====================================

def cari_siswa():
    if jumlah_siswa == 0:
        print("Belum ada data!")
        return

    cari = input("Masukkan nama yang dicari: ").lower()

    ditemukan = False

    # Linear Search
    for i in range(jumlah_siswa):
        if nama_siswa[i].lower() == cari:
            rata = hitung_rata_rata(data_nilai[i])

            print("\nData ditemukan!")
            print("Nama:", nama_siswa[i])
            print("Nilai:", data_nilai[i])
            print("Rata-rata:", rata)

            ditemukan = True
            break

    if not ditemukan:
        print("Data siswa tidak ditemukan!")


# =====================================
# BUBBLE SORT
# =====================================

def bubble_sort():
    if jumlah_siswa < 2:
        print("Data belum cukup untuk diurutkan!")
        return

    # Mengurutkan rata-rata dari terbesar
    for i in range(jumlah_siswa - 1):
        for j in range(jumlah_siswa - i - 1):

            rata1 = hitung_rata_rata(data_nilai[j])
            rata2 = hitung_rata_rata(data_nilai[j + 1])

            if rata1 < rata2:
                nama_siswa[j], nama_siswa[j + 1] = (
                    nama_siswa[j + 1], nama_siswa[j]
                )

                data_nilai[j], data_nilai[j + 1] = (
                    data_nilai[j + 1], data_nilai[j]
                )

    print("Data berhasil diurutkan menggunakan Bubble Sort!")
    tampilkan_data()


# =====================================
# SELECTION SORT
# =====================================

def selection_sort():
    if jumlah_siswa < 2:
        print("Data belum cukup untuk diurutkan!")
        return

    for i in range(jumlah_siswa - 1):

        indeks_terbesar = i

        for j in range(i + 1, jumlah_siswa):

            rata1 = hitung_rata_rata(data_nilai[j])
            rata2 = hitung_rata_rata(
                data_nilai[indeks_terbesar]
            )

            if rata1 > rata2:
                indeks_terbesar = j

        nama_siswa[i], nama_siswa[indeks_terbesar] = (
            nama_siswa[indeks_terbesar], nama_siswa[i]
        )

        data_nilai[i], data_nilai[indeks_terbesar] = (
            data_nilai[indeks_terbesar], data_nilai[i]
        )

    print("Data berhasil diurutkan menggunakan Selection Sort!")
    tampilkan_data()


# =====================================
# FUNGSI REKURSIF
# =====================================

def hitung_total_rekursif(nilai, indeks=0):

    # Base case
    if indeks >= len(nilai):
        return 0

    # Recursive call
    return nilai[indeks] + hitung_total_rekursif(
        nilai, indeks + 1
    )


def total_nilai():
    if jumlah_siswa == 0:
        print("Belum ada data siswa!")
        return

    for i in range(jumlah_siswa):
        total = hitung_total_rekursif(data_nilai[i])

        print("\nNama:", nama_siswa[i])
        print("Total seluruh nilai:", total)


# =====================================
# PROGRAM UTAMA
# =====================================

def main():

    # Simulasi label dan perpindahan alur
    menu_label = "MENU_UTAMA"

    while menu_label == "MENU_UTAMA":

        print("\n================================")
        print("    APLIKASI NILAI SISWA")
        print("================================")
        print("1. Tambah Data Siswa")
        print("2. Tampilkan Data Siswa")
        print("3. Cari Siswa")
        print("4. Urutkan (Bubble Sort)")
        print("5. Urutkan (Selection Sort)")
        print("6. Hitung Total (Rekursif)")
        print("7. Keluar")
        print("================================")

        pilihan = input_angka("Pilih menu: ", 1, 7)

        if pilihan == 1:
            tambah_data()

        elif pilihan == 2:
            tampilkan_data()

        elif pilihan == 3:
            cari_siswa()

        elif pilihan == 4:
            bubble_sort()

        elif pilihan == 5:
            selection_sort()

        elif pilihan == 6:
            total_nilai()

        elif pilihan == 7:
            print("Terima kasih telah menggunakan program!")
            menu_label = "SELESAI"

        # Contoh pengecekan kapasitas tipe data
        if jumlah_siswa > BATAS_INTEGER:
            print("Batas integer terlampaui!")
            break

        # Contoh pengecekan presisi floating-point
        contoh = 0.1 + 0.2

        if math.isclose(contoh, 0.3):
            pass

    # LABEL: SELESAI
    print("\nProgram selesai.")


# Pemanggilan program
if __name__ == "__main__":
    main()
