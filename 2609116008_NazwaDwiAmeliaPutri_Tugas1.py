
# SISTEM PENGELOLAAN KEBUN RAYA

# Array data tanaman
tanaman = []

# Matriks kategori
kategori = [
    ["Anggrek", 0],
    ["Kaktus", 0],
    ["Pohon", 0],
    ["Lainnya", 0]
]

# Flag bitwise
AKTIF = 1
LANGKA = 2


# FUNCTION TAMBAH
def tambah():
    nama = input("Nama tanaman: ").strip()
    jenis = input("Kategori (Anggrek/Kaktus/Pohon/Lainnya): ").title()
    jumlah = int(input("Jumlah tanaman: "))
    tinggi = float(input("Tinggi (cm): "))

    # Pengecekan batas integer
    if jumlah < 0 or jumlah > 2147483647:
        print("Jumlah tidak valid!")
        return

    # Pengecekan float
    if tinggi < 0 or tinggi > 3.4028235e38:
        print("Tinggi tidak valid!")
        return

    # Manipulasi string
    nama = "".join(list(nama))

    # Bitwise flag
    status = AKTIF
    if jumlah <= 10:
        status = status | LANGKA

    # Type casting dan konversi implisit
    jumlah = int(jumlah)
    tinggi = float(tinggi)
    hasil = jumlah + tinggi

    tanaman.append([nama, jenis, jumlah, tinggi, status])

    print("Data berhasil ditambahkan!")
    print("Hasil jumlah + tinggi:", hasil)


# FUNCTION TAMPIL
def tampil():
    if len(tanaman) == 0:
        print("Data masih kosong!")
        return

    print("\n=== DATA TANAMAN ===")

    # Nested loop
    for data in tanaman:
        for isi in data:
            print(isi, end=" | ")
        print()

    # Matriks kategori
    print("\n=== JUMLAH PER KATEGORI ===")

    for baris in kategori:
        for kolom in baris:
            print(kolom, end=" | ")
        print()

    # Menghitung kategori
    for baris in kategori:
        baris[1] = 0

    for data in tanaman:
        for baris in kategori:
            if data[1] == baris[0]:
                baris[1] += data[2]


# FUNCTION PENCARIAN (LINEAR SEARCH)
def cari():
    nama = input("Nama tanaman yang dicari: ").lower()

    for data in tanaman:
        if nama == data[0].lower():
            print("Tanaman ditemukan!")
            print(data)
            return

    print("Tanaman tidak ditemukan!")


# FUNCTION BUBBLE SORT
def bubble_sort():
    for i in range(len(tanaman)):
        for j in range(len(tanaman) - i - 1):
            if tanaman[j][0].lower() > tanaman[j + 1][0].lower():
                tanaman[j], tanaman[j + 1] = tanaman[j + 1], tanaman[j]

    print("Data berhasil diurutkan berdasarkan nama!")
    tampil()


# FUNCTION SELECTION SORT
def selection_sort():
    for i in range(len(tanaman)):
        minimum = i

        for j in range(i + 1, len(tanaman)):
            if tanaman[j][2] < tanaman[minimum][2]:
                minimum = j

        tanaman[i], tanaman[minimum] = tanaman[minimum], tanaman[i]

    print("Data berhasil diurutkan berdasarkan jumlah!")
    tampil()


# FUNCTION REKURSIF
def total(indeks):
    if indeks == len(tanaman):
        return 0

    return tanaman[indeks][2] + total(indeks + 1)


# FUNCTION STATISTIK
def statistik():
    if len(tanaman) == 0:
        print("Data masih kosong!")
        return

    jumlah = total(0)
    rata = jumlah / len(tanaman)

    print("Total tanaman:", jumlah)
    print("Rata-rata:", round(rata, 2))
    print("Hasil operasi:", jumlah + len(tanaman) * 2)


# MENU UTAMA
def menu():
    while True:
        print("\n=== SISTEM PENGELOLAAN KEBUN RAYA ===")
        print("1. Tambah tanaman")
        print("2. Tampilkan tanaman")
        print("3. Cari tanaman")
        print("4. Bubble Sort (nama)")
        print("5. Selection Sort (jumlah)")
        print("6. Statistik (rekursif)")
        print("7. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            tambah()
        elif pilih == "2":
            tampil()
        elif pilih == "3":
            cari()
        elif pilih == "4":
            bubble_sort()
        elif pilih == "5":
            selection_sort()
        elif pilih == "6":
            statistik()
        elif pilih == "7":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!")

        # Simulasi do-while
        ulang = input("Kembali ke menu? (y/n): ").lower()
        if ulang != "y":
            break


menu()
