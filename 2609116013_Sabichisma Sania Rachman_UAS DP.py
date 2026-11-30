# SISTEM PENGELOLAAN NILAI MAHASISWA

import sys

# ARRAY 2 DIMENSI
mahasiswa = []

# KAPASITAS DATA
KAPASITAS = 100
FLAG_LULUS = 1
FLAG_TIDAK_LULUS = 2

# FUNCTION TAMBAH DATA
def tambah_data():
    if len(mahasiswa) >= KAPASITAS:
        print("Kapasitas data mahasiswa sudah penuh!")
        return

    nim = input("Masukkan NIM: ").strip()
    nama = input("Masukkan Nama: ").strip()

    if nim == "" or nama == "":
        print("NIM dan nama tidak boleh kosong!")
        return

    # CHAR ARRAY
    nama_array = list(nama)

    # PERULANGAN WHILE DAN VALIDASI
    while True:
        try:
            nilai = float(input("Masukkan Nilai: "))

            if 0 <= nilai <= 100:
                break

            print("Nilai harus antara 0 sampai 100!")

        except ValueError:
            print("Input harus berupa angka!")

    # OPERASI FLOATING POINT
    nilai_akhir = round(nilai, 2)

    # PERCABANGAN DAN OPERATOR LOGIKA
    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 75:
        grade = "B"
    elif nilai_akhir >= 65:
        grade = "C"
    elif nilai_akhir >= 50:
        grade = "D"
    else:
        grade = "E"

    # OPERASI BITWISE
    if nilai_akhir >= 60:
        status = FLAG_LULUS
    else:
        status = FLAG_TIDAK_LULUS

    # ARRAY 1 DIMENSI
    data = [nim, nama_array, nilai_akhir, grade, status]

    # ARRAY 2 DIMENSI
    mahasiswa.append(data)

    print("Data berhasil ditambahkan!")

# FUNCTION TAMPILKAN DATA
def tampilkan_data():
    if not mahasiswa:
        print("Belum ada data mahasiswa.")
        return

    print("\n" + "=" * 75)
    print("                  DAFTAR NILAI MAHASISWA")
    print("=" * 75)

    print(f"{'No':<5}{'NIM':<15}{'Nama':<20}"
        f"{'Nilai':<12}{'Grade':<10}{'Status'}")

    print("-" * 75)

    # PERULANGAN FOR
    for i, data in enumerate(mahasiswa, start=1):
        nama = "".join(data[1])

        print(f"{i:<5}{data[0]:<15}{nama:<20}"
            f"{data[2]:<12.2f}{data[3]:<10}"
            f"{cek_kelulusan(data)}")

    print("=" * 75)

# FUNCTION CEK KELULUSAN
def cek_kelulusan(data):
    status = data[4]

    # OPERATOR BITWISE AND
    if status & FLAG_LULUS:
        return "Lulus"

    return "Tidak Lulus"

# FUNCTION CARI DATA LINEAR SEARCH
def cari_data():
    if not mahasiswa:
        print("Belum ada data mahasiswa.")
        return

    nim = input("Masukkan NIM yang dicari: ")

    # LINEAR SEARCH
    for data in mahasiswa:
        if data[0] == nim:
            print("\nData ditemukan!")
            print("NIM   :", data[0])
            print("Nama  :", "".join(data[1]))
            print("Nilai :", data[2])
            print("Grade :", data[3])
            print("Status:", cek_kelulusan(data))
            return

    print("Data tidak ditemukan.")

# FUNCTION BUBBLE SORT
def bubble_sort():
    jumlah = len(mahasiswa)

    for i in range(jumlah):
        for j in range(jumlah - i - 1):

            if mahasiswa[j][2] < mahasiswa[j + 1][2]:
                mahasiswa[j], mahasiswa[j + 1] = (
                    mahasiswa[j + 1], mahasiswa[j]
                )

    print("Data berhasil diurutkan!")
    tampilkan_data()

# FUNCTION SELECTION SORT
def selection_sort():
    jumlah = len(mahasiswa)

    for i in range(jumlah):
        posisi = i

        for j in range(i + 1, jumlah):
            if mahasiswa[j][2] > mahasiswa[posisi][2]:
                posisi = j

        mahasiswa[i], mahasiswa[posisi] = (
            mahasiswa[posisi], mahasiswa[i]
        )

    print("Data berhasil diurutkan!")
    tampilkan_data()

# FUNCTION REKURSIF
def hitung_total(index):
    # BASE CASE
    if index >= len(mahasiswa):
        return 0
    # RECURSIVE CALL
    return mahasiswa[index][2] + hitung_total(index + 1)

# FUNCTION LAPORAN
def laporan():
    if not mahasiswa:
        print("Belum ada data.")
        return

    total = hitung_total(0)
    jumlah = len(mahasiswa)

    # OPERASI ARITMATIKA
    rata = total / jumlah

    print("\n======= LAPORAN NILAI =======")
    print("Jumlah Mahasiswa :", jumlah)
    print("Total Nilai      :", round(total, 2))
    print("Rata-rata Nilai  :", round(rata, 2))
    print("=============================")

# FUNCTION INFORMASI DATA
def informasi_data():
    print("\n======= INFORMASI DATA =======")

    print("Jumlah Mahasiswa :", len(mahasiswa))
    print("Kapasitas Data   :", KAPASITAS)
    print("Sisa Kapasitas   :", KAPASITAS - len(mahasiswa))

    # PENGECEKAN TIPE DATA PRIMITIF
    print("Batas indeks sistem:", sys.maxsize)
    print("Presisi angka float:", sys.float_info.dig)

    print("===============================")

# FUNCTION MENU INFORMASI
def menu_informasi():
    # SIMULASI DO-WHILE
    while True:
        print("\n======= INFORMASI PROGRAM =======")
        print("1. Informasi Data")
        print("2. Kembali")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            informasi_data()

        elif pilihan == "2":
            break

        else:
            print("Pilihan tidak tersedia.")

# FUNCTION UTAMA
def main():
    # PERULANGAN WHILE
    while True:
        print("\n======= SISTEM NILAI MAHASISWA =======")
        print("1. Tambah Data")
        print("2. Tampilkan Data")
        print("3. Cari Data")
        print("4. Urutkan (Bubble Sort)")
        print("5. Urutkan (Selection Sort)")
        print("6. Laporan Nilai")
        print("7. Informasi Data")
        print("8. Keluar")
        print("======================================")

        pilihan = input("Pilih menu: ")

        # PERCABANGAN
        if pilihan == "1":
            tambah_data()

        elif pilihan == "2":
            tampilkan_data()

        elif pilihan == "3":
            cari_data()

        elif pilihan == "4":
            bubble_sort()

        elif pilihan == "5":
            selection_sort()

        elif pilihan == "6":
            laporan()

        elif pilihan == "7":
            menu_informasi()

        elif pilihan == "8":
            print("Terima kasih telah menggunakan program!")
            break

        else:
            print("Pilihan tidak tersedia!")

# PEMANGGILAN FUNCTION
main()