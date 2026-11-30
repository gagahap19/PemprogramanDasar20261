# APLIKASI DATA NILAI MAHASISWA

# Data awal mahasiswa
nama = ["Andi", "Budi", "Citra"]
nim = ["23001", "23002", "23003"]

# Array dua dimensi (3 nilai setiap mahasiswa)
nilai = [
    [85, 90, 80],
    [70, 75, 80],
    [90, 95, 85]
]

KAPASITAS = 5


# Fungsi tambah data
def tambah_data():
    if len(nama) >= KAPASITAS:
        print("Data sudah penuh!")
        return

    n = input("Nama: ")
    id = input("NIM: ")

    if id in nim:
        print("NIM sudah terdaftar!")
        return

    data_nilai = []

    for i in range(3):
        angka = float(input(f"Nilai ke-{i+1}: "))

        if angka < 0 or angka > 100:
            print("Nilai harus 0-100!")
            return

        data_nilai.append(angka)

    nama.append("".join(list(n)))
    nim.append(id)
    nilai.append(data_nilai)

    print("Data berhasil ditambahkan!")


# Fungsi menampilkan data
def tampil_data():
    print("\n=== DATA MAHASISWA ===")

    for i in range(len(nama)):
        total = 0

        for j in range(3):
            total += nilai[i][j]

        rata = total / 3

        print(f"{nim[i]} | {nama[i]} | Nilai: {nilai[i]} | Rata-rata: {rata:.2f}")


# Linear Search
def cari_data():
    cari = input("Masukkan NIM: ")

    for i in range(len(nim)):
        if nim[i] == cari:
            print("Nama:", nama[i])
            print("Nilai:", nilai[i])
            return

    print("Data tidak ditemukan!")


# Bubble Sort
def bubble_sort():
    for i in range(len(nama)-1):
        for j in range(len(nama)-i-1):
            if sum(nilai[j]) < sum(nilai[j+1]):
                nama[j], nama[j+1] = nama[j+1], nama[j]
                nim[j], nim[j+1] = nim[j+1], nim[j]
                nilai[j], nilai[j+1] = nilai[j+1], nilai[j]

    print("Berhasil diurutkan dengan Bubble Sort!")


# Selection Sort
def selection_sort():
    for i in range(len(nama)):
        terbesar = i

        for j in range(i+1, len(nama)):
            if sum(nilai[j]) > sum(nilai[terbesar]):
                terbesar = j

        nama[i], nama[terbesar] = nama[terbesar], nama[i]
        nim[i], nim[terbesar] = nim[terbesar], nim[i]
        nilai[i], nilai[terbesar] = nilai[terbesar], nilai[i]

    print("Berhasil diurutkan dengan Selection Sort!")


# Fungsi rekursif
def faktorial(n):
    if n <= 1:
        return 1
    return n * faktorial(n-1)


# Status menggunakan Bitwise
def status_mahasiswa():
    for i in range(len(nama)):
        rata = sum(nilai[i]) / 3
        status = 1

        if rata >= 75:
            status = status | 2

        print(nama[i], ":", end=" ")

        if status & 2:
            print("Lulus")
        else:
            print("Belum Lulus")


# Program utama
while True:
    print("\n=== MENU MAHASISWA ===")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Cari Data")
    print("4. Bubble Sort")
    print("5. Selection Sort")
    print("6. Status Mahasiswa")
    print("7. Faktorial")
    print("8. Keluar")

    # Simulasi do-while
    while True:
        pilihan = input("Pilih menu: ")

        if pilihan in ["1", "2", "3", "4", "5", "6", "7", "8"]:
            break

        print("Pilihan tidak valid!")

    if pilihan == "1":
        tambah_data()

    elif pilihan == "2":
        tampil_data()

    elif pilihan == "3":
        cari_data()

    elif pilihan == "4":
        bubble_sort()

    elif pilihan == "5":
        selection_sort()

    elif pilihan == "6":
        status_mahasiswa()

    elif pilihan == "7":
        angka = int(input("Masukkan angka: "))
        print("Hasil faktorial:", faktorial(angka))

    elif pilihan == "8":
        print("Program selesai!")
        break
