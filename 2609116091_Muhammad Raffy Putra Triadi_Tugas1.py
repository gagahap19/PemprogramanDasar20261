
import sys

nama = []
stok = []
harga = []
data = []

def tambah():
    print("\n--- Tambah Buku ---")
    n = input("Nama buku: ")
    s = int(input("Jumlah stok: "))
    h = float(input("Harga buku: "))

    if s < 0 or s > 1000 or h < 0 or h > 10000000:
        print("Data tidak valid!")
        return

    nama.append(n)
    stok.append(s)
    harga.append(h)
    data.append([n, s, h, 1])

    print("Data berhasil disimpan.")

def tampil():
    print("\n--- Daftar Buku ---")
    print("{:<5} {:<20} {:<10} {:<12}".format(
        "No", "Nama", "Stok", "Harga"))

    for i in range(len(nama)):
        print("{:<5} {:<20} {:<10} Rp{:<10.0f}".format(
            i+1, nama[i], stok[i], harga[i]))

def cari():
    keyword = input("Masukkan nama buku: ").lower()
    ketemu = False

    for i in range(len(nama)):
        if nama[i].lower() == keyword:
            print("Buku ditemukan:", nama[i])
            print("Stok:", stok[i])
            ketemu = True
            break

    if ketemu == False:
        print("Buku tidak ditemukan.")

def bubble():
    for i in range(len(nama)):
        for j in range(len(nama)-i-1):
            if nama[j].lower() > nama[j+1].lower():
                nama[j], nama[j+1] = nama[j+1], nama[j]
                stok[j], stok[j+1] = stok[j+1], stok[j]
                harga[j], harga[j+1] = harga[j+1], harga[j]
                data[j], data[j+1] = data[j+1], data[j]

    print("Data berhasil diurutkan.")

def selection():
    for i in range(len(nama)):
        kecil = i

        for j in range(i+1, len(nama)):
            if nama[j].lower() < nama[kecil].lower():
                kecil = j

        nama[i], nama[kecil] = nama[kecil], nama[i]
        stok[i], stok[kecil] = stok[kecil], stok[i]
        harga[i], harga[kecil] = harga[kecil], harga[i]
        data[i], data[kecil] = data[kecil], data[i]

    print("Data berhasil diurutkan.")

def jumlah(n):
    if n == 0:
        return 0
    return 1 + jumlah(n-1)

def pinjam():
    tampil()

    if len(nama) == 0:
        return

    no = int(input("Pilih nomor buku: ")) - 1

    if no >= 0 and no < len(nama):
        if stok[no] > 0:
            stok[no] -= 1
            data[no][1] = stok[no]
            data[no][3] = data[no][3] | 2
            print("Buku berhasil dipinjam.")
        else:
            print("Stok buku habis.")
    else:
        print("Nomor buku salah.")

def menu():
    while True:
        print("\n===== PERPUSTAKAAN =====")
        print("1. Tambah buku")
        print("2. Lihat buku")
        print("3. Cari buku")
        print("4. Urutkan Bubble Sort")
        print("5. Urutkan Selection Sort")
        print("6. Pinjam buku")
        print("7. Jumlah buku")
        print("8. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            tambah()
        elif pilih == "2":
            tampil()
        elif pilih == "3":
            cari()
        elif pilih == "4":
            bubble()
        elif pilih == "5":
            selection()
        elif pilih == "6":
            pinjam()
        elif pilih == "7":
            print("Jumlah buku:", jumlah(len(nama)))
        elif pilih == "8":
            print("Program selesai.")
            break
        else:
            print("Pilihan salah.")

        ulang = input("Kembali ke menu? (y/n): ").lower()
        if ulang != "y":
            break

if sys.maxsize > 0:
    menu()
