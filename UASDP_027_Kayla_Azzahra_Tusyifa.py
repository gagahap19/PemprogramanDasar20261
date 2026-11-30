# SISTEM PEMBELIAN TIKET BIOSKOP

# DATA FILM (ARRAY 1 DIMENSI BERISI TUPLE)
daftar_film = [
    ("F01", "Hope", 50000),
    ("F02", "Insidious", 45000),
    ("F03", "Operasi Pesta Copet", 40000),
    ("F04", "Runner", 45000)
]
# DATA TRANSAKSI
data_tiket = []

# DENAH KURSI BIOSKOP (ARRAY 2 DIMENSI)
denah_kursi = [
    ["A1", "A2", "A3", "A4"],
    ["B1", "B2", "B3", "B4"],
    ["C1", "C2", "C3", "C4"]
]
# STATUS KURSI (0 = TERSEDIA, 1 = TERISI)
status_kursi = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]
# KONSTANTA PROGRAM
BATAS_INT32 = 2147483647
FLAG_VIP = 1
FLAG_REGULER = 0

# BUBBLE SORT UNTUK MENGURUTKAN FILM BERDASARKAN HARGA
def bubble_sort_film():
    hasil = daftar_film.copy()

    for i in range(len(hasil) - 1):
        berubah = False

        for j in range(len(hasil) - 1 - i):
            if hasil[j][2] > hasil[j + 1][2]:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                berubah = True

        if not berubah:
            break

    return hasil

# MENAMPILKAN DAFTAR FILM
def tampilkan_film():
    print("\n===== DAFTAR FILM =====")
    print("{:<6} {:<25} {:>12}".format(
        "ID", "Nama Film", "Harga"
    ))

    hasil = bubble_sort_film()

    for film in hasil:
        print("{:<6} {:<25} Rp{:>10,}".format(
            film[0], film[1], film[2]
        ))

# LINEAR SEARCH UNTUK MENCARI FILM
def cari_film(id_film):
    for film in daftar_film:
        if film[0] == id_film:
            return film

    return None

# MENGHITUNG TOTAL HARGA
def hitung_total(harga, jumlah):
    return harga * jumlah

# MENGHITUNG JUMLAH KURSI TERSEDIA
def hitung_kursi_tersedia():
    jumlah = 0

    for baris in status_kursi:
        for status in baris:
            if status == 0:
                jumlah += 1

    return jumlah

# MENCARI POSISI KURSI MENGGUNAKAN LINEAR SEARCH
def cari_posisi_kursi(kode):
    # Manipulasi string menggunakan list karakter
    karakter = list(kode)

    for i in range(len(denah_kursi)):
        for j in range(len(denah_kursi[i])):
            if denah_kursi[i][j] == "".join(karakter):
                return (i, j)

    return None

# MENAMPILKAN DENAH KURSI
def tampilkan_denah():
    print("\n===== DENAH KURSI BIOSKOP =====")
    print("[XX] = Kursi sudah terisi")

    for i in range(len(denah_kursi)):
        for j in range(len(denah_kursi[i])):

            if status_kursi[i][j] == 0:
                print("[{}]".format(denah_kursi[i][j]), end=" ")
            else:
                print("[XX]", end=" ")

        print()

    print("Kursi tersedia :", hitung_kursi_tersedia())

# MEMILIH KURSI
def pilih_kursi(jumlah):
    kursi_dipilih = []

    tampilkan_denah()

    while len(kursi_dipilih) < jumlah:
        print("\nKursi yang sudah dipilih:", kursi_dipilih)

        kode = input(
            "Pilih kursi ke-{}: ".format(len(kursi_dipilih) + 1)
        ).upper().strip()

        posisi = cari_posisi_kursi(kode)

        if posisi is None:
            print("Kode kursi tidak ditemukan!")

        elif status_kursi[posisi[0]][posisi[1]] == 1:
            print("Kursi sudah terisi!")

        elif kode in kursi_dipilih:
            print("Kursi sudah dipilih sebelumnya!")

        else:
            kursi_dipilih.append(kode)
            print("Kursi berhasil dipilih.")

    return kursi_dipilih

# PEMBELIAN TIKET
def beli_tiket():
    print("\n===== PEMBELIAN TIKET =====")

    nama = input("Nama pembeli: ").strip()

    while nama == "":
        print("Nama tidak boleh kosong!")
        nama = input("Nama pembeli: ").strip()

    tampilkan_film()

    id_film = input("Masukkan ID film: ").upper().strip()
    film = cari_film(id_film)

    if film is None:
        print("Film tidak ditemukan.")
        return

    kategori = input(
        "Kategori tiket (REGULER/VIP): "
    ).upper().strip()

    while kategori != "REGULER" and kategori != "VIP":
        print("Kategori hanya REGULER atau VIP!")
        kategori = input(
            "Kategori tiket (REGULER/VIP): "
        ).upper().strip()

    # PENENTUAN KATEGORI MENGGUNAKAN BITWISE FLAG
    if kategori == "VIP":
        kode_kategori = FLAG_VIP
    else:
        kode_kategori = FLAG_REGULER

    if (kode_kategori & FLAG_VIP) == FLAG_VIP:
        harga_tiket = film[2] + 20000
    else:
        harga_tiket = film[2]

    # VALIDASI JUMLAH TIKET
    while True:
        try:
            jumlah = int(input("Jumlah tiket: "))

            if jumlah <= 0:
                print("Jumlah tiket harus lebih dari 0!")

            elif jumlah > hitung_kursi_tersedia():
                print("Jumlah tiket melebihi kursi yang tersedia!")

            else:
                break

        except ValueError:
            print("Masukkan jumlah berupa angka!")

    # PEMILIHAN KURSI
    kursi_dipilih = pilih_kursi(jumlah)

    # PERHITUNGAN TOTAL
    # Konversi implisit integer menjadi float
    total_float = hitung_total(harga_tiket, jumlah) + 0.0

    # Pembulatan untuk menjaga presisi
    total = round(total_float, 2)

    # PEMBATASAN ID TRANSAKSI
    id_transaksi = len(data_tiket) + 1

    if id_transaksi > BATAS_INT32:
        print("Kapasitas ID transaksi sudah mencapai batas!")
        return

    # MENYIMPAN STATUS KURSI SETELAH PEMBELIAN BERHASIL
    for kode in kursi_dipilih:
        posisi = cari_posisi_kursi(kode)
        status_kursi[posisi[0]][posisi[1]] = 1

    # DATA TRANSAKSI
    transaksi = (
        id_transaksi,
        nama,
        film[1],
        kategori,
        jumlah,
        total,
        kursi_dipilih.copy()
    )

    data_tiket.append(transaksi)

    print("\nPembelian berhasil!")
    print("ID Transaksi :", id_transaksi)
    print("Nama         :", nama)
    print("Film         :", film[1])
    print("Kategori     :", kategori)
    print("Jumlah       :", jumlah)
    print("Kursi        :", ", ".join(kursi_dipilih))
    print("Total        : Rp{:,.0f}".format(total))

# SELECTION SORT UNTUK RIWAYAT TRANSAKSI
def selection_sort_transaksi():
    hasil = data_tiket.copy()

    for i in range(len(hasil) - 1):
        indeks_minimum = i

        for j in range(i + 1, len(hasil)):
            if hasil[j][0] < hasil[indeks_minimum][0]:
                indeks_minimum = j

        hasil[i], hasil[indeks_minimum] = (
            hasil[indeks_minimum],
            hasil[i]
        )

    return hasil

# MENAMPILKAN RIWAYAT PEMBELIAN
def tampilkan_transaksi():
    print("\n===== RIWAYAT PEMBELIAN =====")

    if len(data_tiket) == 0:
        print("Belum ada transaksi.")

    else:
        print("{:<5} {:<15} {:<22} {:<10} {:>6} {:>13}".format(
            "ID", "Nama", "Film", "Kategori", "Jumlah", "Total"
        ))

        hasil = selection_sort_transaksi()

        for tiket in hasil:
            print("{:<5} {:<15} {:<22} {:<10} {:>6} Rp{:>10,.0f}".format(
                tiket[0], tiket[1], tiket[2],
                tiket[3], tiket[4], tiket[5]
            ))
            print("     Kursi:", ", ".join(tiket[6]))

# LINEAR SEARCH UNTUK MENCARI TRANSAKSI
def cari_transaksi(id_dicari):
    for tiket in data_tiket:
        if tiket[0] == id_dicari:
            return tiket

    return None

# PENCARIAN TRANSAKSI
def cari_berdasarkan_id():
    if len(data_tiket) == 0:
        print("Belum ada transaksi.")
        return

    try:
        id_dicari = int(input("Masukkan ID transaksi: "))

        hasil = cari_transaksi(id_dicari)

        if hasil is None:
            print("Transaksi tidak ditemukan.")

        else:
            print("\nTransaksi ditemukan:")
            print("ID       :", hasil[0])
            print("Nama     :", hasil[1])
            print("Film     :", hasil[2])
            print("Kategori :", hasil[3])
            print("Jumlah   :", hasil[4])
            print("Kursi    :", ", ".join(hasil[6]))
            print("Total    : Rp{:,.0f}".format(hasil[5]))

    except ValueError:
        print("ID transaksi harus berupa angka.")

# FUNGSI REKURSIF MENGHITUNG JUMLAH TIKET
def jumlah_tiket_rekursif(index):
    # BASE CASE
    if index == len(data_tiket):
        return 0
    # RECURSIVE CASE
    return data_tiket[index][4] + jumlah_tiket_rekursif(index + 1)

# RINGKASAN PEMBELIAN
def laporan():
    total_pendapatan = 0

    for tiket in data_tiket:
        total_pendapatan += tiket[5]

    jumlah_tiket = jumlah_tiket_rekursif(0)

    print("\n===== RINGKASAN PEMBELIAN =====")
    print("Jumlah transaksi :", len(data_tiket))
    print("Jumlah tiket     :", jumlah_tiket)
    print("Total pendapatan : Rp{:,.0f}".format(total_pendapatan))
    print("Kursi tersedia   :", hitung_kursi_tersedia())
    print("Kursi terisi     :", 12 - hitung_kursi_tersedia())

# KONFIRMASI KELUAR
# SIMULASI PERULANGAN DO-WHILE
def konfirmasi_keluar():
    while True:
        jawaban = input("Yakin ingin keluar? (Y/N): ").upper().strip()

        if jawaban == "Y" or jawaban == "N":
            return jawaban

        print("Masukkan Y atau N!")

# MENU UTAMA
while True:
    print("\n========== BIOSKOP ==========")
    print("1. Lihat Daftar Film")
    print("2. Beli Tiket")
    print("3. Riwayat Pembelian")
    print("4. Cari Transaksi")
    print("5. Denah Kursi")
    print("6. Ringkasan Pembelian")
    print("7. Keluar")

    pilihan = input("Pilih menu: ").strip()

    if pilihan == "1":
        tampilkan_film()

    elif pilihan == "2":
        beli_tiket()

    elif pilihan == "3":
        tampilkan_transaksi()

    elif pilihan == "4":
        cari_berdasarkan_id()

    elif pilihan == "5":
        tampilkan_denah()

    elif pilihan == "6":
        laporan()

    elif pilihan == "7":

        jawaban = konfirmasi_keluar()

        if jawaban == "Y":
            print("Terima kasih telah menggunakan layanan bioskop.")
            break

        else:
            continue

    else:
        print("Pilihan menu tidak valid!")