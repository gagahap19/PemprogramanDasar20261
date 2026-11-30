data_barang = [
    ["L001", "Tumbler", "Hilang"],
    ["L002", "Dompet", "Ditemukan"],
    ["L003", "Buku", "Hilang"]
]


# MENAMPILKAN SELURUH LAPORAN
def tampilkan_barang():
    print("\nDAFTAR LAPORAN")
    print("{:<8} {:<20} {:<15}".format(
        "Kode", "Nama Barang", "Status"))

    for barang in data_barang:
        print("{:<8} {:<20} {:<15}".format(
            barang[0], barang[1], barang[2]))


# PERTEMUAN 9: PERULANGAN
def pertemuan_9():
    while True:
        print("\nPERTEMUAN 9 - PERULANGAN")
        print("1. Tampilkan laporan (for)")
        print("2. Contoh pola do-while")
        print("3. Tampilkan nama per karakter")
        print("0. Kembali")

        pilih = input("Pilih: ")

        if pilih == "1":
            for barang in data_barang:
                print(barang[0], barang[1], barang[2])

        elif pilih == "2":
            # Python tidak memiliki do-while langsung.
            # Proses dijalankan dahulu, kondisi diperiksa setelahnya.
            while True:
                print("Proses dijalankan minimal satu kali.")
                ulang = input("Ulangi? (y/t): ")

                if ulang != "y":
                    break

        elif pilih == "3":
            # Nested loop
            for barang in data_barang:
                print(barang[1], end=": ")

                for huruf in barang[1]:
                    print(huruf, end=" ")

                print()

        elif pilih == "0":
            break

        else:
            print("Pilihan tidak valid.")


# PERTEMUAN 10: TIPE DATA DAN OPERATOR
def pertemuan_10():
    teks = "10"
    angka = int(teks)             # Konversi eksplisit
    angka_desimal = angka + 0.5   # Konversi int ke float

    print("\nPERTEMUAN 10 - TIPE DATA DAN OPERATOR")
    print("Teks:", teks, type(teks))
    print("Angka:", angka, type(angka))
    print("Angka desimal:", angka_desimal, type(angka_desimal))

    print("\nContoh operator:")
    print("2 + 3 * 4 =", 2 + 3 * 4)
    print("Apakah ada laporan?", len(data_barang) > 0)

    # Bitwise flag
    # 1 = member
    # 2 = laporan prioritas
    flag = 1 | 2

    print("\nContoh Bitwise Flag")
    print("Nilai flag:", flag)
    print("Member aktif?", (flag & 1) != 0)
    print("Prioritas aktif?", (flag & 2) != 0)

    # Contoh presisi floating-point
    hasil = 0.1 + 0.2

    print("\nContoh presisi:")
    print("0.1 + 0.2 =", hasil)
    print("Format 2 desimal: {:.2f}".format(hasil))

    input("\nTekan Enter untuk kembali...")


# PERTEMUAN 11: VARIABEL DINAMIS DAN PENAMBAHAN DATA
def pertemuan_11():
    kode = "L" + str(len(data_barang) + 1).zfill(3)

    nama = input("Nama barang yang dilaporkan: ")
    status = input("Status (Hilang/Ditemukan): ")

    if nama != "" and (
        status == "Hilang" or status == "Ditemukan"
    ):
        data_barang.append([kode, nama, status])
        print("Laporan berhasil ditambahkan:", kode)

    else:
        print("Input tidak valid.")
        print("Nama barang tidak boleh kosong.")
        print("Status harus Hilang atau Ditemukan.")


# PERTEMUAN 12: ARRAY 1D DAN STRING
def pertemuan_12():
    nama_barang = []

    for barang in data_barang:
        nama_barang.append(barang[1])

    print("\nPERTEMUAN 12 - ARRAY 1D DAN STRING")
    print("Daftar nama barang:", nama_barang)

    teks = input("Masukkan teks untuk melihat karakter: ")
    karakter = list(teks)

    print("Karakter:", karakter)

    tampilkan_barang()


# PERTEMUAN 13: SEARCHING DAN SORTING
def pertemuan_13():
    print("\nPERTEMUAN 13 - SEARCHING DAN SORTING")
    print("1. Cari barang (Linear Search)")
    print("2. Bubble Sort berdasarkan nama")
    print("3. Selection Sort berdasarkan kode")

    pilih = input("Pilih: ")

    if pilih == "1":
        nama_cari = input("Nama barang yang dicari: ")
        ditemukan = False

        # Linear Search
        for barang in data_barang:
            if barang[1] == nama_cari:
                print("Barang ditemukan:", barang)
                ditemukan = True
                break

        if not ditemukan:
            print("Barang tidak ditemukan.")

    elif pilih == "2":
        daftar = data_barang.copy()

        # Bubble Sort
        for i in range(len(daftar) - 1):
            for j in range(len(daftar) - 1 - i):
                if daftar[j][1] > daftar[j + 1][1]:
                    daftar[j], daftar[j + 1] = (
                        daftar[j + 1], daftar[j]
                    )

        print("\nHasil Bubble Sort:")
        for barang in daftar:
            print(barang)

    elif pilih == "3":
        daftar = data_barang.copy()

        # Selection Sort
        for i in range(len(daftar) - 1):
            indeks_min = i

            for j in range(i + 1, len(daftar)):
                if daftar[j][0] < daftar[indeks_min][0]:
                    indeks_min = j

            daftar[i], daftar[indeks_min] = (
                daftar[indeks_min], daftar[i]
            )

        print("\nHasil Selection Sort:")
        for barang in daftar:
            print(barang)

    else:
        print("Pilihan tidak valid.")


# PERTEMUAN 14: FUNGSI, PARAMETER, DAN RETURN
def jumlah_huruf(nama):
    hasil = len(nama)  # Variabel lokal
    return hasil


def pertemuan_14():
    nama_barang = input("Masukkan nama barang: ")

    # nama_barang merupakan argumen aktual
    hasil = jumlah_huruf(nama_barang)

    print("Jumlah karakter:", hasil)
    input("Tekan Enter untuk kembali...")


# PERTEMUAN 15: REKURSI
def hitung_rekursif(indeks):
    # Base case
    if indeks >= len(data_barang):
        return 0

    # Recursive call
    return 1 + hitung_rekursif(indeks + 1)


# PERTEMUAN 15: REKURSI DAN MATRIKS 2D
def pertemuan_15():
    print("\nPERTEMUAN 15 - REKURSI DAN MATRIKS")

    jumlah = hitung_rekursif(0)
    print("Jumlah laporan secara rekursif:", jumlah)

    # Matriks 2D untuk rekap status
    rekap = [
        ["Hilang", 0],
        ["Ditemukan", 0]
    ]

    for barang in data_barang:
        for baris in rekap:
            if barang[2] == baris[0]:
                baris[1] += 1

    print("\nRekap status:")
    print("{:<15} {:>8}".format("Status", "Jumlah"))

    for baris in rekap:
        print("{:<15} {:>8}".format(
            baris[0], baris[1]))


# CONTOH PEMERIKSAAN BATAS TIPE DATA
def periksa_batas():
    print("\nPEMERIKSAAN BATAS SIGNED 8-BIT")
    print("Rentang nilai: -128 sampai 127")

    try:
        nilai = int(input("Masukkan nilai: "))

        if nilai < -128 or nilai > 127:
            print("Nilai berada di luar rentang.")

        else:
            print("Nilai berada dalam rentang.")

    except ValueError:
        print("Input harus berupa bilangan bulat.")

    input("Tekan Enter untuk kembali...")


# CONTOH PENGUJIAN DATA / DEBUGGING
def uji_data():
    print("\nPENGUJIAN DATA SILAK")

    jumlah_data = len(data_barang)
    data_valid = True

    for barang in data_barang:
        if len(barang) != 3:
            data_valid = False

        elif barang[0] == "" or barang[1] == "":
            data_valid = False

        elif (
            barang[2] != "Hilang"
            and barang[2] != "Ditemukan"
        ):
            data_valid = False

    if data_valid:
        print("Struktur data laporan valid.")

    else:
        print("Ditemukan data yang tidak valid.")

    print("Jumlah laporan:", jumlah_data)
    input("Tekan Enter untuk kembali...")


# MENU UTAMA
def menu_utama():
    while True:
        print("\n===== SILAK: LOST & FOUND =====")
        print("1. Pertemuan 9 - Perulangan")
        print("2. Pertemuan 10 - Tipe data dan operator")
        print("3. Pertemuan 11 - Tambah laporan")
        print("4. Pertemuan 12 - Array 1D dan string")
        print("5. Pertemuan 13 - Searching dan sorting")
        print("6. Pertemuan 14 - Fungsi")
        print("7. Pertemuan 15 - Rekursi dan matriks")
        print("8. Pemeriksaan batas tipe data")
        print("9. Pengujian data")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            pertemuan_9()

        elif pilihan == "2":
            pertemuan_10()

        elif pilihan == "3":
            pertemuan_11()

        elif pilihan == "4":
            pertemuan_12()

        elif pilihan == "5":
            pertemuan_13()

        elif pilihan == "6":
            pertemuan_14()

        elif pilihan == "7":
            pertemuan_15()

        elif pilihan == "8":
            periksa_batas()

        elif pilihan == "9":
            uji_data()

        elif pilihan == "0":
            print("Terima kasih telah menggunakan SILAK.")
            break

        else:
            print("Pilihan tidak valid.")


# PROGRAM DIMULAI
menu_utama()
