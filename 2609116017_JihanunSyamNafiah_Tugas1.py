print("\n" + "="*45)
print("DAFTAR TUGAS MAHASISWA")
print("="*45)

daftar_tugas = []

# function tambah tugas
def tambah_tugas():
    print("\n === TAMBAH TUGAS ===")

    nama_tugas = input("Nama tugas: ")
    matkul = input("Mata kuliah: ")
    deadline = input("Deadline: ")

    tugas = [nama_tugas, matkul, deadline, "Belum selesai"]
    daftar_tugas.append(tugas)
    print("\nTugas baru berhasil ditambahkan.")

# function lihat daftar tugas
def lihat_tugas(daftar_tugas):
    print("\n === DAFTAR TUGAS ===")

    if len(daftar_tugas) == 0:
        print("Belum ada tugas")
    else:
        for i in range(len(daftar_tugas)):
            print("\nTugas ke", i + 1)
            print("Nama Tugas:", daftar_tugas[i][0])
            print("Mata Kuliah:", daftar_tugas[i][1])
            print("Deadline:", daftar_tugas[i][2])
            print("Status:", daftar_tugas[i][3])

# function mencari tugas
def cari_tugas():
    cari = input("Masukkan nama tugas: ")

    for tugas in daftar_tugas:
        if tugas[0].lower() == cari.lower():
            print("\nTugas berhasil ditemukan:")
            print("Nama Tugas: ", tugas[0])
            print("Mata Kuliah: ", tugas[1])
            print("Deadline: ", tugas[2])
            print("Status: ", tugas[3])
            return

    print("\nTugas tidak ditemukan.")

# function mengurutkan tugas
def urutkan_tugas():
    for i in range(len(daftar_tugas)):
        posisi = i 

        for j in range(i + 1, len(daftar_tugas)):
            if daftar_tugas[j][2] < daftar_tugas[posisi][2]:
                posisi = j

        daftar_tugas[i], daftar_tugas[posisi] = daftar_tugas[posisi], daftar_tugas[i]

    print("\nTugas sudah diurutkan sesuai deadline.")

# function mengubah status tugas
def ubah_status():
    lihat_tugas(daftar_tugas)

    nomor = input("\nPilih nomor tugas: ")

    if nomor.isdigit():
        nomor = int(nomor)

        if nomor >= 1 and nomor <= len(daftar_tugas):
            daftar_tugas[nomor - 1][3] = "Selesai"
            print("Status berhasil diubah.")
        else:
            print("Nomor tugas tidak valid.")
    else:
        print("Masukkan nomor yang benar.")

# function hitung tugas yg belum selesai
def hitung_belum(indeks):
    if indeks == len(daftar_tugas):
        return 0

    if daftar_tugas[indeks][3] == "Belum selesai":
        return 1 + hitung_belum(indeks + 1)
    else:
        return hitung_belum(indeks + 1)

# function menampilkan matriks tugad
def tampilkan_matriks():
    print("\n=== MATRIKS DAFTAR TUGAS ===")

    for i in range(len(daftar_tugas)):
        for j in range(len(daftar_tugas[i])):
            print(daftar_tugas[i][j], end=" | ")
        print()

# function menu utama
def menu_utama():
    while True:
        print("\n=== MENU UTAMA ===")
        print("1. Tambah Tugas")
        print("2. Lihat Tugas")
        print("3. Cari Tugas")
        print("4. Urutkan Tugas")
        print("5. Ubah Status")
        print("6. Hitung Tugas Belum Selesai")
        print("7. Tampilkan Matriks")
        print("8. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            tambah_tugas()
        elif pilih == "2":
            lihat_tugas(daftar_tugas)
        elif pilih == "3":
            cari_tugas()
        elif pilih == "4":
            urutkan_tugas()
        elif pilih == "5":
            ubah_status()
        elif pilih == "6":
            print("Tugas belum selesai:", hitung_belum(0))
        elif pilih == "7":
            tampilkan_matriks()
        elif pilih == "8":
            print("Program selesai. Terima kasih")
            break
        else:
            print("Pilihan tidak valid.")

menu_utama()