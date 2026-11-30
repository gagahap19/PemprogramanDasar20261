mahasiswa = []

def tambah_data():
    nama = input("Masukkan Nama: ")
    nim = input("Masukkan NIM: ")
    nilai = float(input("Masukkan Nilai: "))

    mahasiswa.append([nama, nim, nilai])
    print("Data berhasil ditambahkan!")

def tampilkan_data():
    if len(mahasiswa) == 0:
        print("Tidak ada data mahasiswa.")
    else:
        print("=== DATA NILAI MAHASISWA ===")
        for i in range(len(mahasiswa)):
            print("Nama: ", mahasiswa[i][0])
            print("NIM: ", mahasiswa[i][1])
            print("Nilai: ", mahasiswa[i][2])

            if mahasiswa[i][2] >= 75:
                print("Status: Lulus")
            else:
                print("Status: Tidak Lulus")

def cari_data(nim, indeks=0):
    if indeks == len(mahasiswa):
        return -1
    elif mahasiswa[indeks][1] == nim:
        return indeks
    else:
        return cari_data(nim, indeks + 1)

def pencarian():
    nim = input("Masukkan NIM yang dicari: ")
    hasil = cari_data(nim)

    if hasil != -1:
        print("Nama: ", mahasiswa[hasil][0])
        print("NIM: ", mahasiswa[hasil][1])
        print("Nilai: ", mahasiswa[hasil][2])
    else:
        print("Data mahasiswa tidak ditemukan.")

def pengurutan():
    for i in range(len(mahasiswa)):
        for j in range(i + 1, len(mahasiswa)):
            if mahasiswa[i][2] < mahasiswa[j][2]:
                sementara = mahasiswa[1]
                mahasiswa[1] = mahasiswa[j]
                mahasiswa[j] = sementara

    print("Data berhasil diurutkan.")
    tampilkan_data()

def menu():
    while True:
        print("=== SISTEM PENGELOLAAN NILAI ===")
        print("1. Tambah Data Mahasiswa")
        print("2. Tampilkan Data Mahasiswa")
        print("3. Cari Data Mahasiswa")
        print("4. Urutkan Nilai")
        print("5. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            tampilkan_data()
        elif pilihan == "3":
            pencarian()
        elif pilihan == "4":
            pengurutan()
        elif pilihan == "5":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")

menu()