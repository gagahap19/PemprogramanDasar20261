kontak = [
    ["sarah", "6281111111"],
    ["lintang", "111111111111"],
    ["muti", "222222222222"]
]

def lanjut():
    input("\n tekan enter untuk lanjut.")

# menambah
def tambah_kontak():
    while True:
        nama = input("Masukkan Nama kontak: ")
        if nama == "":
            print("Nama tidak boleh kosong.")
            continue
        break

    while True:
        try:
            nomor = input("Masukkan nomor telepon: ")
            if nomor.isdigit() and len(nomor) == 12:
                nomor = int(nomor)
                break
            else:
                print("Nomor telepon harus 12 digit.")
        except ValueError:
            print("Nomor telepon harus berupa angka")

    data = [nama, nomor]

    kontak.append(data)
    print("Kontak berhasil ditambahkan!")
    lanjut()

# data kontak (keseluruhan)
def lihat_kontak():
    if len(kontak) == 0:
        print("Belum ada kontak.")
    else:
        for i in range(len(kontak)):
            print(i + 1, kontak[i][0], ":", kontak[i][1])
    
        lanjut()

# pencarian
def cari_kontak():
    nama = input("Masukkan nama kontak yang dicari: ")

    kontak_ada = False

    for data in kontak:
        if data[0] == nama:
            print("Nama:", data[0])
            print("Nomor:", data[1])
            kontak_ada = True
            lanjut()

    if not kontak_ada:
        print("Kontak tidak ada")
        lanjut()


# menghapus
def hapus_kontak():
    nama = input("Masukkan nama kontak yang ingin dihapus: ")

    for data in kontak:
        if data[0] == nama:
            kontak.remove(data)
            print("Kontak telah dihapus")
            return

    print("\nKontak tidak ditemukan.")
    lanjut()

# urutan berdasarkan alphabet
def urutkan_kontak():
    n = len(kontak)

    for i in range(n):
        for j in range(0, n - i - 1):
            if kontak[j][0] > kontak[j+1][0]:
                kontak[j], kontak[j+1] = kontak[j+1], kontak[j]

    print("Kontak diurutkan berdasarkan alphabet.")
    lihat_kontak()

#rekursif
def hitung(jumlah):
    if jumlah == 0:
        return 0
    else:
        return 1 + hitung(jumlah - 1)
# main
while True:
    print("\n===== PROGRAM DATA KONTAK =====")
    print("1. Tambah Kontak")
    print("2. Lihat Semua Kontak")
    print("3. Cari Kontak")
    print("4. Hapus Kontak")
    print("5. Urutkan Kontak")
    print("6. Hitung Kontak")
    print("0. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_kontak()

    elif pilihan == "2":
        lihat_kontak()

    elif pilihan == "3":
        cari_kontak()

    elif pilihan == "4":
        hapus_kontak()

    elif pilihan == "5":
        urutkan_kontak()
        lihat_kontak()

    elif pilihan == "6":
        print("jumlah Kontak:", hitung(len(kontak)))

    elif pilihan == "0":
        print("sampai jumpa lagi.")
        break

    else:
        print("Error.")
