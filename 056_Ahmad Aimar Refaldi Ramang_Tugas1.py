# APLIKASI DATA NILAI MAHASISWA

nama = []
nim = []
nilai = []
KAPASITAS = 5

# Fungsi menambah data
def tambah_data():
    if len(nama) >= KAPASITAS:
        print("Data sudah penuh!")
        return

    n = input("Nama mahasiswa: ")
    id = input("NIM: ")

    if id in nim:
        print("NIM sudah terdaftar!")
        return

    # Array dua dimensi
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

        print(f"{i+1}. {nim[i]} | {nama[i]} | Rata-rata: {rata:.2f}")


# Fungsi pencarian Linear Search
def cari_data():
    cari = input("Masukkan NIM: ")

    for i in range(len(nim)):
        if nim[i] == cari:
            print("Nama:", nama[i])
            print("Nilai:", nilai[i])
            return

    print("Data tidak ditemukan!")


# Fungsi Bubble Sort
def bubble_sort():
    for i in range(len(nama)-1):
        for j in range(len(nama)-i-1):
            if sum(nilai[j]) < sum(nilai[j+1]):
                nama[j], nama[j+1] = nama[j+1], nama[j]
                nim[j], nim[j+1] = nim[j+1], nim[j]
                nilai[j], nilai[j+1] = nilai[j+1], nilai[j]

    print("Data berhasil diurutkan dengan Bubble Sort!")


# Fungsi Selection Sort
def selection_sort():
    for i in range(len(nama)):
        terbesar = i

        for j in range(i+1, len(nama)):
            if sum(nilai[j]) > sum(nilai[terbesar]):
                terbesar = j

        nama[i], nama[terbesar] = nama[terbesar], nama[i]
        nim[i], nim[terbesar] = nim[terbesar], nim[i]
        nilai[i], nilai[terbesar] = nilai[terbesar], nilai[i]

    print("Data berhasil diurutkan dengan Selection Sort!")


# Fungsi rekursif
def faktorial(n):
    if n <= 1:          # Base case
        return 1
    return n * faktorial(n-1)


# Fungsi status bitwise
def status_mahasiswa():
    for i in range(len(nama)):
        status = 1

        if sum(nilai[i])/3 >= 75:
            status = status | 2

        print(nama[i], "Status:", status)

        if status & 2:
            print("Lulus")
        else:
            print("Belum lulus")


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
