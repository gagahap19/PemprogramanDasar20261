import math
import sys
from decimal import Decimal

nama_menu = ["Nasi Goreng", "Mie Ayam", "Ayam Bakar", "Es Teh", "Jus Alpukat"]
jenis_menu = ["Makanan", "Makanan", "Makanan", "Minuman", "Minuman"]
harga_menu = [25000, 18000, 30000, 5000, 12000]
stok_menu = [20, 25, 15, 40, 20]
rating_menu = [4.5, 4.3, 4.7, 4.0, 4.6]
fasilitas_menu = [0, 0, 0, 0, 0]

nama_hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
penjualan = [[0 for kolom in range(len(nama_menu))] for baris in range(7)]
pendapatan_harian = [Decimal("0") for hari in range(7)]
riwayat_transaksi = []

BATAS_MIN = -2147483648
BATAS_MAX = 2147483647

WIFI = 1
AC = 2
MUSALA = 4
PARKIR = 8
TOILET = 16

fasilitas_restoran = WIFI | AC | MUSALA | PARKIR | TOILET


def garis():
    print("=" * 65)


def rupiah(angka):
    return "Rp" + format(int(angka), ",").replace(",", ".")


def input_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if teks != "":
            return teks
        print("Input tidak boleh kosong.")


def input_integer(pesan, minimum=None, maksimum=None):
    while True:
        try:
            angka = int(input(pesan))

            if angka < BATAS_MIN or angka > BATAS_MAX:
                print("Angka melewati kapasitas integer 32-bit.")
                continue

            if minimum is not None and angka < minimum:
                print("Nilai minimal adalah", minimum)
                continue

            if maksimum is not None and angka > maksimum:
                print("Nilai maksimal adalah", maksimum)
                continue

            return angka

        except ValueError:
            print("Masukkan bilangan bulat yang benar.")


def input_float(pesan, minimum=None, maksimum=None):
    while True:
        try:
            angka = float(input(pesan))

            if not math.isfinite(angka) or abs(angka) > sys.float_info.max:
                print("Nilai float tidak valid atau melebihi kapasitas.")
                continue

            if minimum is not None and angka < minimum:
                print("Nilai minimal adalah", minimum)
                continue

            if maksimum is not None and angka > maksimum:
                print("Nilai maksimal adalah", maksimum)
                continue

            return angka

        except ValueError:
            print("Masukkan angka yang benar.")


def demonstrasi_tipe_data():
    garis()
    print("DEMONSTRASI TIPE DATA")

    angka_integer = 100
    angka_float = 12.5
    teks = "RESTORA"
    status = True

    print("Integer:", angka_integer)
    print("Float:", angka_float)
    print("String:", teks)
    print("Boolean:", status)

    print("Kapasitas integer 32-bit:", BATAS_MIN, "sampai", BATAS_MAX)
    print("Kapasitas maksimum float:", sys.float_info.max)

    hasil_implicit = angka_integer + angka_float
    hasil_explicit = int(angka_float)

    print("Casting implisit:", hasil_implicit)
    print("Casting eksplisit:", hasil_explicit)

    nilai_float = 0.1 + 0.2
    print("Contoh presisi float 0.1 + 0.2:", nilai_float)
    print("Perbandingan dengan 0.3:", nilai_float == 0.3)

    data_dinamis = 25
    print("Variabel dinamis awal:", data_dinamis, type(data_dinamis))

    data_dinamis = "RESTORA"
    print("Variabel dinamis setelah diubah:", data_dinamis, type(data_dinamis))

    kata = "RESTORA"
    array_karakter = list(kata)
    array_karakter[0] = "r"
    hasil_string = "".join(array_karakter)

    print("Array karakter:", array_karakter)
    print("Manipulasi string:", hasil_string)


def tampilkan_fasilitas():
    daftar = [
        (WIFI, "Wi-Fi"),
        (AC, "AC"),
        (MUSALA, "Musala"),
        (PARKIR, "Parkir"),
        (TOILET, "Toilet")
    ]

    hasil = []

    for kode, nama in daftar:
        if fasilitas_restoran & kode:
            hasil.append(nama)

    print("Fasilitas restoran:", ", ".join(hasil))


def pilih_fasilitas():
    print("Pilih fasilitas menu:")
    print("1. Wi-Fi")
    print("2. AC")
    print("3. Musala")
    print("4. Parkir")
    print("5. Toilet")
    print("0. Tidak ada")

    pilihan = input("Masukkan nomor fasilitas dipisahkan koma: ").strip()

    if pilihan == "0" or pilihan == "":
        return 0

    fasilitas = 0

    for nomor in pilihan.split(","):
        nomor = nomor.strip()

        if nomor == "1":
            fasilitas = fasilitas | WIFI
        elif nomor == "2":
            fasilitas = fasilitas | AC
        elif nomor == "3":
            fasilitas = fasilitas | MUSALA
        elif nomor == "4":
            fasilitas = fasilitas | PARKIR
        elif nomor == "5":
            fasilitas = fasilitas | TOILET

    return fasilitas


def nama_fasilitas(kode_fasilitas):
    daftar = [
        (WIFI, "Wi-Fi"),
        (AC, "AC"),
        (MUSALA, "Musala"),
        (PARKIR, "Parkir"),
        (TOILET, "Toilet")
    ]

    hasil = []

    for kode, nama in daftar:
        if kode_fasilitas & kode:
            hasil.append(nama)

    if len(hasil) == 0:
        return "-"

    return ", ".join(hasil)


def tampilkan_menu():
    garis()
    print("DAFTAR MENU RESTORA")

    print("{:<4} {:<22} {:<12} {:>12} {:>7}".format(
        "No", "Nama Menu", "Jenis", "Harga", "Stok"
    ))

    garis()

    for i in range(len(nama_menu)):
        print("{:<4} {:<22} {:<12} {:>12} {:>7}".format(
            i + 1,
            nama_menu[i],
            jenis_menu[i],
            rupiah(harga_menu[i]),
            stok_menu[i]
        ))

        print("     Fasilitas: " + nama_fasilitas(fasilitas_menu[i]))

    garis()


def tambah_menu():
    garis()
    print("TAMBAH MENU")

    nama = input_teks("Nama menu: ")

    for item in nama_menu:
        if item.lower() == nama.lower():
            print("Nama menu sudah tersedia.")
            return

    print("1. Makanan")
    print("2. Minuman")

    pilihan_jenis = input_integer("Jenis menu: ", 1, 2)

    if pilihan_jenis == 1:
        jenis = "Makanan"
    else:
        jenis = "Minuman"

    harga = input_integer("Harga menu: ", 1)
    stok = input_integer("Jumlah stok: ", 0)
    rating = input_float("Rating (0-5): ", 0, 5)
    fasilitas = pilih_fasilitas()

    nama_menu.append(nama)
    jenis_menu.append(jenis)
    harga_menu.append(harga)
    stok_menu.append(stok)
    rating_menu.append(rating)
    fasilitas_menu.append(fasilitas)

    for baris in penjualan:
        baris.append(0)

    print("Menu berhasil ditambahkan.")


def cari_menu(kata_kunci):
    for i in range(len(nama_menu)):
        if kata_kunci.lower() in nama_menu[i].lower():
            return i

    return -1


def fitur_pencarian():
    garis()
    print("PENCARIAN MENU")

    kata_kunci = input_teks("Masukkan nama menu: ")
    indeks = cari_menu(kata_kunci)

    if indeks == -1:
        print("Menu tidak ditemukan.")
    else:
        print("Menu ditemukan.")
        print("Nama:", nama_menu[indeks])
        print("Jenis:", jenis_menu[indeks])
        print("Harga:", rupiah(harga_menu[indeks]))
        print("Stok:", stok_menu[indeks])
        print("Rating:", rating_menu[indeks])


def tukar_data(indeks_a, indeks_b):
    nama_menu[indeks_a], nama_menu[indeks_b] = nama_menu[indeks_b], nama_menu[indeks_a]
    jenis_menu[indeks_a], jenis_menu[indeks_b] = jenis_menu[indeks_b], jenis_menu[indeks_a]
    harga_menu[indeks_a], harga_menu[indeks_b] = harga_menu[indeks_b], harga_menu[indeks_a]
    stok_menu[indeks_a], stok_menu[indeks_b] = stok_menu[indeks_b], stok_menu[indeks_a]
    rating_menu[indeks_a], rating_menu[indeks_b] = rating_menu[indeks_b], rating_menu[indeks_a]
    fasilitas_menu[indeks_a], fasilitas_menu[indeks_b] = fasilitas_menu[indeks_b], fasilitas_menu[indeks_a]

    for baris in penjualan:
        baris[indeks_a], baris[indeks_b] = baris[indeks_b], baris[indeks_a]


def bubble_sort():
    jumlah = len(harga_menu)

    for i in range(jumlah - 1):
        for j in range(jumlah - i - 1):
            if harga_menu[j] > harga_menu[j + 1]:
                tukar_data(j, j + 1)


def selection_sort():
    jumlah = len(stok_menu)

    for i in range(jumlah - 1):
        indeks_terbesar = i

        for j in range(i + 1, jumlah):
            if stok_menu[j] > stok_menu[indeks_terbesar]:
                indeks_terbesar = j

        if indeks_terbesar != i:
            tukar_data(i, indeks_terbesar)


def fitur_pengurutan():
    while True:
        garis()
        print("PENGURUTAN MENU")
        print("1. Harga termurah")
        print("2. Stok terbanyak")
        print("3. Kembali")

        pilihan = input_integer("Pilih: ", 1, 3)

        if pilihan == 1:
            bubble_sort()
            print("Menu berhasil diurutkan berdasarkan harga termurah.")
            tampilkan_menu()

        elif pilihan == 2:
            selection_sort()
            print("Menu berhasil diurutkan berdasarkan stok terbanyak.")
            tampilkan_menu()

        else:
            break


def kelola_stok():
    tampilkan_menu()

    nomor = input_integer("Pilih nomor menu: ", 1, len(nama_menu))
    indeks = nomor - 1

    print("1. Tambah stok")
    print("2. Kurangi stok")

    pilihan = input_integer("Pilih: ", 1, 2)
    jumlah = input_integer("Jumlah: ", 1)

    if pilihan == 1:
        stok_menu[indeks] += jumlah
        print("Stok berhasil ditambahkan.")

    elif jumlah <= stok_menu[indeks]:
        stok_menu[indeks] -= jumlah
        print("Stok berhasil dikurangi.")

    else:
        print("Stok tidak mencukupi.")


def hitung_total(subtotal):
    diskon = Decimal("0")

    if subtotal >= Decimal("100000"):
        diskon = subtotal * Decimal("0.05")

    total = subtotal - diskon

    return diskon, total


def transaksi():
    garis()
    print("TRANSAKSI PEMBELIAN")

    tampilkan_menu()

    hari = input_integer("Hari transaksi (1 Senin - 7 Minggu): ", 1, 7) - 1

    keranjang = []
    subtotal = Decimal("0")

    while True:
        nomor = input_integer("Pilih nomor menu (0 untuk selesai): ", 0, len(nama_menu))

        if nomor == 0:
            break

        indeks = nomor - 1

        if stok_menu[indeks] == 0:
            print("Stok menu habis.")
            continue

        jumlah = input_integer("Jumlah pembelian: ", 1)

        if jumlah > stok_menu[indeks]:
            print("Stok tidak mencukupi. Stok tersedia:", stok_menu[indeks])
            continue

        harga_float = harga_menu[indeks] * 1.0
        print("Harga dalam tipe float:", harga_float)

        nilai = Decimal(str(harga_menu[indeks])) * Decimal(jumlah)

        subtotal += nilai
        keranjang.append((indeks, jumlah, nilai))

        stok_menu[indeks] -= jumlah
        penjualan[hari][indeks] += jumlah

    if len(keranjang) == 0:
        print("Tidak ada transaksi.")
        return

    diskon, total = hitung_total(subtotal)

    pendapatan_harian[hari] += total

    garis()
    print("STRUK PEMBELIAN RESTORA")

    for indeks, jumlah, nilai in keranjang:
        print("{} x {} = {}".format(
            nama_menu[indeks],
            jumlah,
            rupiah(nilai)
        ))

    garis()
    print("Subtotal :", rupiah(subtotal))
    print("Diskon   :", rupiah(diskon))
    print("Total    :", rupiah(total))
    print("Hari     :", nama_hari[hari])
    garis()

    riwayat_transaksi.append({
        "hari": nama_hari[hari],
        "subtotal": subtotal,
        "diskon": diskon,
        "total": total
    })


def total_penjualan(data, indeks=0):
    if indeks >= len(data):
        return 0

    return data[indeks] + total_penjualan(data, indeks + 1)


def tampilkan_matriks():
    garis()
    print("MATRIKS JUMLAH PENJUALAN")

    print("{:<12}".format("Hari"), end="")

    for nama in nama_menu:
        print("{:>14}".format(nama[:12]), end="")

    print()
    garis()

    for i in range(len(penjualan)):
        print("{:<12}".format(nama_hari[i]), end="")

        for j in range(len(penjualan[i])):
            print("{:>14}".format(penjualan[i][j]), end="")

        print()

    garis()


def laporan_penjualan():
    garis()
    print("LAPORAN PENJUALAN")

    tampilkan_matriks()

    total_item = 0

    for i in range(len(penjualan)):
        total_item += total_penjualan(penjualan[i])

    print("Total item terjual:", total_item)
    print("Pendapatan per hari:")

    total_pendapatan = Decimal("0")

    for i in range(len(nama_hari)):
        print(nama_hari[i] + ":", rupiah(pendapatan_harian[i]))
        total_pendapatan += pendapatan_harian[i]

    print("Total pendapatan:", rupiah(total_pendapatan))
    print("Jumlah transaksi:", len(riwayat_transaksi))


def menu_utama():
    while True:
        garis()
        print("RESTORA - RESTAURANT MANAGEMENT APPLICATION")
        print("1. Tampilkan menu")
        print("2. Tambah menu")
        print("3. Cari menu")
        print("4. Urutkan menu")
        print("5. Kelola stok")
        print("6. Transaksi")
        print("7. Laporan penjualan")
        print("8. Demonstrasi tipe data")
        print("9. Fasilitas restoran")
        print("0. Keluar")
        garis()

        pilihan = input_integer("Pilih menu: ", 0, 9)

        if pilihan == 1:
            tampilkan_menu()

        elif pilihan == 2:
            tambah_menu()

        elif pilihan == 3:
            fitur_pencarian()

        elif pilihan == 4:
            fitur_pengurutan()

        elif pilihan == 5:
            kelola_stok()

        elif pilihan == 6:
            transaksi()

        elif pilihan == 7:
            laporan_penjualan()

        elif pilihan == 8:
            demonstrasi_tipe_data()

        elif pilihan == 9:
            tampilkan_fasilitas()

        elif pilihan == 0:
            print("Terima kasih telah menggunakan RESTORA.")
            break


if __name__ == "__main__":
    menu_utama()
