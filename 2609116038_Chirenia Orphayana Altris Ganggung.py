#============================
#SISTEM MANAJEMEN DAFTAR TUGAS
#============================

#Array 1 Dimensi
kategori_tugas = ["Kuliah", "Organisasi", "Pribadi"]

#Array Multidimensi
daftar_tugas = []

#============================
#FUNCTION MENU UTAMA
#============================

def menu_utama():
    while True:
        print("----------------------------")
        print("SISTEM MANAJEMEN DAFTAR TUGAS")
        print("----------------------------")
        print("1. Tambahkan Tugas")
        print("2. Tampilkan Daftar Tugas")
        print("3. Cari Tugas")
        print("4. Urutkan Tugas Berdasarkan Prioritas")
        print("5. Urutkan Tugas Berdasarkan Kategori")
        print("6. Ubah Status Tugas")
        print("7. Hapus Tugas")
        print("8. Keluar")

        pilihan =input("Pilih menu(1-8): ")

        if pilihan == "1":
            tambah_tugas()
        elif pilihan == "2":
            tampilkan_tugas()
        elif pilihan == "3":
            cari_tugas()
        elif pilihan == "4":
            bubble_sort()
        elif pilihan == "5":
            selection_sort()
        elif pilihan == "6":
            ubah_status()
        elif pilihan == "7":
            hapus_tugas()
        elif pilihan == "8":
            print("Terima kasih telah menggunakan program ini.")
            break

        else:
            print("Pilihan tidak sesuai. Silakan pilih 1-8")

#FUNCTION TAMBAH TUGAS

def tambah_tugas():
    print("---TAMBAHKAN TUGAS---")

    nama = input("Masukan nama tugas:")

    print("kategori tugas:")
    for i in range(len(kategori_tugas)):
        print(i + 1, ".", kategori_tugas[i])

    kategori = int(input("Pilih kategori (1-3):"))
    while kategori < 1 or kategori > 3:
        print("Kategori tidak valid!")
        kategori = int(input("Pilih kategori (1-3):"))

    print("Prioritas Tugas:")
    print("1. Sangat Penting")
    print("2. Penting")
    print("3. Cukup Penting")
    prioritas = int(input("Pilih prioritas (1-3):"))
    while prioritas < 1 or prioritas > 3:
        print("Prioritas tidak valid!")
        prioritas = int(input("Pilih prioritas (1-3):"))

    id_tugas = "T" + str(len(daftar_tugas) + 1).zfill(3)

    data_baru = [id_tugas, nama, kategori_tugas[kategori - 1], prioritas, 0]
    daftar_tugas.append(data_baru)
    print("Tugas berhasil ditambahkan!")

#FUNCTION TAMPILKAN TUGAS

def tampilkan_tugas():
    print("---DAFTAR TUGAS---")
    if len(daftar_tugas) == 0:
        print("Belum ada tugas yang ditambahkan.")
        return

    print("-" * 85)
    print(f"{'ID':<8}{'NAMA TUGAS':<25}{'KATEGORI':<18}{'PRIORITAS':<18}{'STATUS':<20}")
    print("-" * 85)

    for tugas in daftar_tugas:
        prioritas = ["", "Sangat Penting", "Penting", "Cukup Penting"][tugas[3]]
        status = tugas[4]
        status = "Selesai" if status & 1 else "Belum Selesai"

        print(f"{tugas[0]:<8}{tugas[1]:<25}{tugas[2]:<18}{prioritas:<18}{status:<20}")

    print("-" * 85)
    jumlah_belum = hitung_belum_selesai(0)
    print("Jumlah tugas belum selesai:", jumlah_belum)
    if len(daftar_tugas) > 0:
        presentase = (len(daftar_tugas) - jumlah_belum) / len(daftar_tugas) * 100
        print("presentase tugas selesai:", round(presentase, 2), "%")

#FUNCTION CARI TUGAS

def cari_tugas():
    print("---CARI TUGAS---")

    nama_cari = input("masukan nama tugas yang dicari :").lower()
    ditemukan = False

    for tugas in daftar_tugas:
        if nama_cari in tugas[1].lower():
            print("Tugas ditemukan:")
            print("ID:", tugas[0])
            print("Nama Tugas:", tugas[1])
            print("Kategori:", tugas[2])
            print("Prioritas:", tugas[3])
            print("status :", "Selesai" if tugas[4] else "Belum Selesai")
            ditemukan = True
            break

    if not ditemukan:
        print("Tugas tidak ditemukan.")

#URUTKAN TUGAS BERDASARKAN PRIORITAS (BUBBLE SORT)
def bubble_sort():
    print("---URUTKAN TUGAS BERDASARKAN PRIORITAS---")

    n = len(daftar_tugas)

    for i in range(n):
        for j in range(0, n - i - 1):
            if daftar_tugas[j][3] > daftar_tugas[j + 1][3]:
                daftar_tugas[j], daftar_tugas[j + 1] = daftar_tugas[j + 1], daftar_tugas[j]

        print("Tugas berhasil di urutkan berdasarkan prioritas!")
        tampilkan_tugas()

#URUTKAN TUGAS BERDASARKAN KATEGORI (SELECTION SORT)
def selection_sort():
    print("---URUTKAN TUGAS BERDASARKAN KATEGORI---")

    n = len(daftar_tugas)

    for i in range(n):
        indeks_min = 1

        for j in range(i + 1, n):
            if daftar_tugas[j][2] < daftar_tugas[indeks_min][2]:
                indeks_min = j

        daftar_tugas[i], daftar_tugas[indeks_min] = daftar_tugas[indeks_min], daftar_tugas[i]

        print("Tugas berhasil di urutkan berdasarkan kategori!")
        tampilkan_tugas()

#FUNCTION UBAH STATUS TUGAS

def ubah_status():
    print("---UBAH STATUS TUGAS---")

    id_cari = input("Masukan ID tugas:")
    ditemukan = False

    for tugas in daftar_tugas:
        if tugas[0] == id_cari:
            print("Nama Tugas:", tugas[1])
            print("Status saat ini:", "Selesai" if tugas[4] else "Belum Selesai")

            tugas[4] = tugas[4] ^ 1

            print("status berhasil di ubah!")
            ditemukan = True

    if not ditemukan:
        print("ID tugas tidak di temukan!")

#FUNCTION HAPUS TUGAS

def hapus_tugas():
    print("---HAPUS TUGAS---")

    id_hapus = input("Masukan ID tugas yang akan dihapus:")
    ditemukan = False

    for tugas in daftar_tugas:
        if tugas[0] == id_hapus:
            daftar_tugas.remove(tugas)
            print("Tugas berhasil dihapus!")
            ditemukan = True
            break

    if not ditemukan:
        print("ID tugas tidak ditemukan!")

#FUNCTION REKURSIF

def hitung_belum_selesai(indeks):
    if indeks == len(daftar_tugas):
        return 0

    jumlah = 0

    if daftar_tugas[indeks][4] & 1 == 0:
        jumlah = 1

    return jumlah + hitung_belum_selesai(indeks + 1)

menu_utama()