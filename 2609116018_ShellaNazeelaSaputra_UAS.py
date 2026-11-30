#Nama : Shella Nazeela Saputra
#NIM : 2609116018
#Kelas : Sistem Informasi A'26
from prettytable import prettytable
Data_buku = [
    ["B1", "Pemrograman Python", "Shelly", 2020, 5],
    ["B2", "Data Science dengan Python", "Najel", 2021, 3],
    ["B3", "Cara jadi usahawan sampai miliader", "ngimpi", 2027, 8],
    ["B4", "cara cepat belajar kebut semalam buat uas","mahasiswa abadi",2040, 10],
    ["B5", "Keluar dari wni dengan dana seadanya", "oke gas", 2025, 2]
]
Kapasitas = 100

def input_angka(pesan):
    try:
        return int(input(pesan))
    except ValueError:
        print("Input harus berupa angka!")
        return None

def Cari_buku(kode_buku):
    for i in range(len(Data_buku)):
        if Data_buku[i][0] == kode_buku:
            return i
    return -1

def tampilkan_buku():
    print("======= Daftar Buku =======")

    if not Data_buku:
        print("buku yang kamu mau gak ada.")
        return
    
    tabel = prettytable.PrettyTable()
    tabel.field_names = ["Kode Buku", "Judul Buku", "Pengarang", "Tahun Terbit", "Jumlah Stok"]
    for buku in Data_buku:
        tabel.add_row(buku)
    print(tabel)

def tambah_buku():
    print("======= Tambah Buku =======")
    kode_buku = input("Masukkan Kode Buku: ")

    if Cari_buku(kode_buku) != -1:
        print("Kode buku sudah ada. Tidak dapat menambahkan buku.")
        return

    judul_buku = input("Masukkan Judul Buku: ")
    pengarang = input("Masukkan Pengarang: ")

    try:
        tahun_terbit = int(input("Masukkan Tahun Terbit: "))
        jumlah_stok = int(input("Masukkan Jumlah Stok: "))

        if tahun_terbit < 0 or jumlah_stok < 0:
            print("Tahun terbit dan jumlah stok harus berupa angka positif.")
            return

        data_baru = [kode_buku, judul_buku, pengarang, tahun_terbit, jumlah_stok]
        Data_buku.append(data_baru)
        print("Buku berhasil ditambahkan.")

    except ValueError:
        print("Tahun terbit dan jumlah stok harus berupa angka.")

def cari_buku():
    print("======= Cari Buku =======")
    kode_buku = input("Masukkan Kode Buku yang ingin dicari: ")
    index = Cari_buku(kode_buku)

    if index != -1:
        tabel = prettytable.PrettyTable()
        tabel.field_names = ["Kode", "Judul", "Penulis", "Tahun", "Stok"]
        tabel.add_row(Data_buku[index])
        print(tabel)
    else:
        print("Buku tidak ditemukan.")

def ubah_buku():
    print("======= Ubah Buku =======")
    kode_buku = input("Masukkan Kode Buku yang ingin diubah: ")
    index = Cari_buku(kode_buku)

    if index != -1:
        judul_buku = input("Masukkan Judul Buku baru: ")
        pengarang = input("Masukkan Pengarang baru: ")

        try:
            tahun_terbit = int(input("Masukkan Tahun Terbit baru: "))
            jumlah_stok = int(input("Masukkan Jumlah Stok baru: "))

            if tahun_terbit < 0 or jumlah_stok < 0:
                print("Tahun terbit dan jumlah stok harus berupa angka positif.")
                return

            Data_buku[index] = [kode_buku, judul_buku, pengarang, tahun_terbit, jumlah_stok]
            print("Buku berhasil diubah.")

        except ValueError:
            print("Tahun terbit dan jumlah stok harus berupa angka.")
    else:
        print("Buku tidak ditemukan.")

def hapus_buku():
    print("======= Hapus Buku =======")
    kode_buku = input("Masukkan Kode Buku yang ingin dihapus: ")
    index = Cari_buku(kode_buku)

    if index != -1:
        Data_buku.pop(index)
        print("Buku berhasil dihapus.")
    else:
        print("Buku tidak ditemukan.")

def bubble_sort_buku():
    n = len(Data_buku)
    for i in range(n):
        berubah = False

        for j in range(0, n-i-1):
            if Data_buku[j][1] > Data_buku[j+1][1]:
                Data_buku[j], Data_buku[j+1] = Data_buku[j+1], Data_buku[j]
                berubah = True

        if not berubah:
            break

    print("Buku berhasil diurutkan berdasarkan judul.")
    tampilkan_buku()

def selection_sort_buku():
    n = len(Data_buku)

    for i in range(n):
        terkecil = i

        for j in range(i+1, n):
            if Data_buku[j][3] < Data_buku[terkecil][3]:
                terkecil = j

        Data_buku[i], Data_buku[terkecil] = Data_buku[terkecil], Data_buku[i]

    print("Buku berhasil diurutkan berdasarkan tahun.")
    tampilkan_buku()

def total_stok_buku():
    def hitung(data, indeks):
        if indeks == len(data):
            return 0
        return data[indeks][4] + hitung(data, indeks + 1)
    total_stok = hitung(Data_buku, 0)
    print(f"Total stok semua buku: {total_stok}")

def demo_tipe_data():
    print("======= Demo Tipe Data =======")
    angka = 10
    desimal = 15.5
    teks = "Buku"
    status = True
    karakter = "A"

    print("\n=== TIPE DATA ===")
    print(type(angka), type(desimal), type(teks), type(status), karakter)
    
    print("\nKonversi:", float(angka), int(desimal), str(angka))
    print("Simulasi overflow 8-bit:", -128 if 127 + 1 > 127 else 127 + 1)
    print("Aritmatika:", 10 + 5, 10 - 5, 10 * 5, 10 / 5, 10 % 3)
    print("Prioritas operator:", 2 + 3 * 4, (2 + 3) * 4)
    print("Floating point:", 0.1 + 0.2, 1e-400)

    a, b = 5, 3
    print("Bitwise AND, OR, XOR:", a & b, a | b, a ^ b)
    print("Bitwise NOT:", ~a)
    print("Shift kiri dan kanan:", a << 1, a >> 1)
    
    print("Short circuit:", False and (10 / 0 > 1), True or (10 / 0 > 1))
    print("Integer Python memiliki ukuran dinamis.")

    print(type(angka), type(desimal), type(teks), type(status), karakter)
