nama_program = "Koleksi Buah"

kategori = ["Lokal", "Impor"]

data_buah = [
    [["Apel", 5000, 1], ["Jeruk", 3000, 1]],
    [["Anggur", 10000, 3], ["Kiwi", 8000, 3]]
]

batas_min = 0
batas_maks = 2147483647

FLAG_TERSEDIA = 1
FLAG_IMPOR = 2

data_dinamis = 10
data_dinamis = "Koleksi Buah"

def hitung_total(indeks=0):
    if indeks == 2:
        return 0

    total = 0
    for buah in data_buah[indeks]:
        total += 1

    return total + hitung_total(indeks + 1)

def hitung_harga():
    total = 0

    for daftar in data_buah:
        for buah in daftar:
            total += buah[1]

    return total

def tampilkan_buah():
    print("Kategori:", kategori[0])
    for buah in data_buah[0]:
        print("Nama:", buah[0])
        print("Harga:", buah[1])

        if buah[2] & FLAG_TERSEDIA:
            print("Status: Tersedia")
        else:
            print("Status: Habis")

    print("Kategori:", kategori[1])
    for buah in data_buah[1]:
        print("Nama:", buah[0])
        print("Harga:", buah[1])

        if buah[2] & FLAG_TERSEDIA:
            print("Status: Tersedia")
        else:
            print("Status: Habis")

def cari_buah(nama):
    for daftar in data_buah:
        for buah in daftar:
            if buah[0].lower() == nama.lower():
                print("Buah ditemukan:", buah[0])
                print("Harga:", buah[1])
                return
    print("Buah tidak ditemukan.")

def pilih_kategori():
    while True:
        print("1.", kategori[0])
        print("2.", kategori[1])
        pilih = input("Pilih kategori: ")

        if pilih == "1":
            return 0
        if pilih == "2":
            return 1

        print("Kategori tidak valid.")

def bubble_sort(daftar):
    for i in range(len(daftar)):
        for j in range(len(daftar) - i - 1):

            if daftar[j][1] > daftar[j + 1][1]:
                daftar[j], daftar[j + 1] = (
                    daftar[j + 1], daftar[j]
                )

def urutkan(daftar):
    i = 0
    for _ in daftar:
        terkecil = i
        j = 0
        for buah in daftar:
            if j > i and buah[1] < daftar[terkecil][1]:
                terkecil = j
            j += 1
        daftar[i], daftar[terkecil] = daftar[terkecil], daftar[i]
        i += 1

def tambah_buah():
    nama = input("Masukkan nama buah: ")
    if not nama:
        print("Nama tidak boleh kosong.")
        return
    nama = nama[0].upper() + nama[1:]

    harga = input("Masukkan harga buah: ")
    if not harga.isdigit():
        print("Harga harus berupa angka.")
        return

    harga = int(harga)
    if harga < batas_min or harga > batas_maks:
        print("Harga melebihi batas kapasitas.")
        return

    indeks = pilih_kategori()
    status = FLAG_TERSEDIA
    if indeks == 1:
        status |= FLAG_IMPOR

    data_buah[indeks].append([nama, harga, status])
    print("Buah berhasil ditambahkan.")

def tampilkan_total():
    jumlah = hitung_total(0)
    total = hitung_harga()

    print("Total buah:", jumlah)
    print("Total harga:", total)
    hasil = total + 0.5

    rata_rata = float(total) / float(jumlah)
    rata_rata = round(rata_rata, 2)

    print("Contoh hasil float:", hasil)
    print("Rata-rata harga:", rata_rata)

label_menu = "MENU_UTAMA"

while label_menu == "MENU_UTAMA":
    print("Menu Koleksi Buah")
    print("1. Tampilkan Buah")
    print("2. Cari Buah")
    print("3. Urutkan Buah")
    print("4. Hitung Total Buah")
    print("5. Tambah Buah")
    print("6. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        tampilkan_buah()
    elif pilih == "2":
        nama = input("Masukkan nama buah yang dicari: ")
        cari_buah(nama)
    elif pilih == "3":
        indeks = pilih_kategori()
        urutkan(data_buah[indeks])
        print("Buah berhasil diurutkan.")
    elif pilih == "4":
        tampilkan_total()
    elif pilih == "5":
        tambah_buah()
    elif pilih == "6":
        print("Terima kasih telah menggunakan program ini.")
        break
    else:
        print("Pilihan tidak valid.")
