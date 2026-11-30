import sys
from datetime import datetime
from decimal import Decimal

# Konstanta kapasitas dan batas integer berdasarkan ukuran platform Python.
# Batas ini merupakan batas sys.maxsize, bukan batas maksimum integer Python.
KAPASITAS = 100
BATAS_INT_MIN = -sys.maxsize - 1
BATAS_INT_MAX = sys.maxsize

# Operasi bitwise: setiap flag menggunakan nilai pangkat dua agar bisa digabungkan.
FLAG_TERSEDIA = 1
FLAG_DIPINJAM = 2
FLAG_TERLAMBAT = 4
FLAG_AKTIF = 8

# Array satu dimensi untuk menyimpan data film.
# bytearray digunakan sebagai pendekatan char array untuk menyimpan teks.
data_judul = [
    bytearray("Interstellar".encode()),
    bytearray("Inception".encode()),
    bytearray("The Dark Knight".encode()),
    bytearray("The Shawshank Redemption".encode()),
    bytearray("Parasite".encode()),
    bytearray("Spirited Away".encode()),
    bytearray("Your Name".encode()),
    bytearray("The Godfather".encode())
]

data_genre = [
    bytearray("Sci-Fi".encode()),
    bytearray("Thriller".encode()),
    bytearray("Action".encode()),
    bytearray("Drama".encode()),
    bytearray("Thriller".encode()),
    bytearray("Animation".encode()),
    bytearray("Romance".encode()),
    bytearray("Crime".encode())
]

data_tahun = [2014, 2010, 2008, 1994, 2019, 2001, 2016, 1972]
data_stok = [5, 4, 3, 4, 3, 5, 4, 2]
data_harga = [3000, 3000, 3500, 2500, 3000, 2500, 2500, 3500]

# Array dua dimensi: setiap baris menyimpan data seorang anggota.
anggota = [
    [bytearray("A001".encode()), bytearray("Andi".encode()), bytearray("Mahasiswa".encode()), 1],
    [bytearray("A002".encode()), bytearray("Budi".encode()), bytearray("Umum".encode()), 1],
    [bytearray("A003".encode()), bytearray("Citra".encode()), bytearray("Mahasiswa".encode()), 1]
]

# Array dua dimensi untuk menyimpan transaksi dan riwayat peminjaman.
peminjaman = []
riwayat_peminjaman = []

jumlah_transaksi = 0
total_pendapatan = Decimal("0.00")


def garis():
    print("=" * 85)


def judul(teks):
    garis()
    print(teks.center(85))
    garis()


# Fungsi input teks menggunakan while agar input diperiksa sampai benar.
def baca_teks(pesan, batas=40):
    while True:
        teks = input(pesan).strip()
        if teks and len(teks.encode("utf-8")) <= batas:
            return bytearray(teks.encode("utf-8"))
        print("Input tidak boleh kosong atau terlalu panjang.")


# Fungsi input angka dengan pengecekan batas nilai.
def baca_angka(pesan, minimum=0, maksimum=BATAS_INT_MAX):
    while True:
        try:
            angka = int(input(pesan))
            if BATAS_INT_MIN <= angka <= BATAS_INT_MAX and minimum <= angka <= maksimum:
                return angka
            print("Angka tidak sesuai batas.")
        except ValueError:
            print("Masukkan angka yang benar.")


# Fungsi input desimal menggunakan Decimal untuk menjaga presisi angka.
def baca_desimal(pesan):
    while True:
        try:
            angka = Decimal(input(pesan))
            if angka.is_finite() and angka >= 0:
                return angka.quantize(Decimal("0.01"))
            print("Masukkan angka yang valid.")
        except:
            print("Format angka tidak valid.")


# Menampilkan tabel DVD dengan lebar kolom yang konsisten.
def tampilkan_dvd():
    judul("DAFTAR DVD FILM")
    print(f"{'No':<5}{'Judul Film':<30}{'Genre':<15}{'Tahun':<10}{'Stok':<10}{'Harga':>15}")
    print("-" * 85)

    for i in range(len(data_judul)):
        print(f"{i+1:<5}{data_judul[i].decode():<30}{data_genre[i].decode():<15}{data_tahun[i]:<10}{data_stok[i]:<10}{data_harga[i]:>15,}")

    garis()


# Menambahkan data DVD ke dalam array satu dimensi.
def tambah_dvd():
    if len(data_judul) >= KAPASITAS:
        print("Kapasitas DVD sudah penuh.")
        return

    judul("TAMBAH DVD FILM")
    nama = baca_teks("Judul film: ")
    genre = baca_teks("Genre film: ")
    tahun = baca_angka("Tahun rilis: ", 1888, 2100)
    stok = baca_angka("Jumlah DVD: ", 0)
    harga = baca_angka("Harga sewa per hari: ", 1)

    data_judul.append(nama)
    data_genre.append(genre)
    data_tahun.append(tahun)
    data_stok.append(stok)
    data_harga.append(harga)

    print("Data DVD berhasil ditambahkan.")


# Linear Search: mencari judul dengan memeriksa data satu per satu.
def cari_judul(kata):
    for i in range(len(data_judul)):
        if data_judul[i].decode().lower() == kata.decode().lower():
            return i
    return -1


def cari_anggota(kode):
    for i in range(len(anggota)):
        if anggota[i][0].decode().lower() == kode.decode().lower():
            return i
    return -1


def cari_transaksi(kode):
    for i in range(len(peminjaman)):
        if peminjaman[i][0] == kode:
            return i
    return -1


# Menambahkan anggota ke dalam array dua dimensi.
def tambah_anggota():
    if len(anggota) >= KAPASITAS:
        print("Kapasitas anggota penuh.")
        return

    judul("PENDAFTARAN ANGGOTA")
    kode = baca_teks("Kode anggota: ", 10)

    if cari_anggota(kode) != -1:
        print("Kode anggota sudah digunakan.")
        return

    nama = baca_teks("Nama anggota: ")
    jenis = baca_teks("Jenis anggota: ")

    anggota.append([kode, nama, jenis, 1])
    print("Anggota berhasil didaftarkan.")


# Menampilkan tabel anggota dengan format yang rapi.
def tampilkan_anggota():
    judul("DAFTAR ANGGOTA")
    print(f"{'Kode':<15}{'Nama':<25}{'Jenis':<25}{'Status':<15}")
    print("-" * 80)

    for data in anggota:
        status = "Aktif" if data[3] == 1 else "Nonaktif"
        print(f"{data[0].decode():<15}{data[1].decode():<25}{data[2].decode():<25}{status:<15}")

    garis()


# Parameter hari merupakan parameter formal.
# Nilai yang dikirim saat fungsi dipanggil merupakan parameter aktual.
def hitung_denda(hari):
    if hari <= 7:
        return 0
    return (hari - 7) * 2000


# Proses peminjaman menggunakan operasi aritmetika, logika, dan bitwise.
def pinjam_dvd():
    global jumlah_transaksi

    if len(peminjaman) >= KAPASITAS:
        print("Kapasitas transaksi penuh.")
        return

    judul("PEMINJAMAN DVD")
    kode = baca_teks("Kode anggota: ", 10)
    posisi = cari_anggota(kode)

    # Operator logika OR digunakan untuk memeriksa dua kondisi.
    if posisi == -1 or anggota[posisi][3] != 1:
        print("Anggota tidak ditemukan atau tidak aktif.")
        return

    nomor = baca_angka("Nomor DVD: ", 1, len(data_judul)) - 1

    # Operator logika AND memastikan stok tersedia dan jumlah valid.
    if data_stok[nomor] <= 0:
        print("DVD tidak tersedia.")
        return

    jumlah = baca_angka("Jumlah DVD: ", 1, data_stok[nomor])

    # Operasi aritmetika untuk menghitung total biaya sewa.
    total = data_harga[nomor] * jumlah
    tanggal = datetime.now().strftime("%d-%m-%Y")
    kode_transaksi = f"TR{jumlah_transaksi+1:03d}"

    # Operator bitwise OR menggabungkan dua status dalam satu integer.
    status = FLAG_DIPINJAM | FLAG_AKTIF

    transaksi = [
        kode_transaksi,
        kode.decode(),
        anggota[posisi][1].decode(),
        data_judul[nomor].decode(),
        jumlah,
        tanggal,
        total,
        status,
        nomor
    ]

    peminjaman.append(transaksi)
    riwayat_peminjaman.append(transaksi[:])

    data_stok[nomor] -= jumlah
    jumlah_transaksi += 1

    print("\nPeminjaman berhasil.")
    print("Kode transaksi :", kode_transaksi)
    print("Nama anggota   :", anggota[posisi][1].decode())
    print("Film           :", data_judul[nomor].decode())
    print("Jumlah DVD     :", jumlah)
    print("Total biaya    :", f"Rp{total:,}")
    print("Batas pinjaman : 7 hari")


# Mengembalikan DVD, menghitung denda, dan memperbarui riwayat.
def kembalikan_dvd():
    global total_pendapatan

    if not peminjaman:
        print("Tidak ada peminjaman aktif.")
        return

    tampilkan_peminjaman()
    kode = baca_teks("Kode transaksi: ", 10).decode()
    posisi = cari_transaksi(kode)

    if posisi == -1:
        print("Transaksi tidak ditemukan.")
        return

    transaksi = peminjaman[posisi]
    hari = baca_angka("Lama peminjaman (hari): ", 1)

    denda = hitung_denda(hari)
    total = Decimal(transaksi[6]) + Decimal(denda)

    nomor = transaksi[8]
    data_stok[nomor] += transaksi[4]

    # Status diperbarui menggunakan operasi bitwise.
    status = FLAG_TERSEDIA

    if denda > 0:
        status = status | FLAG_TERLAMBAT

    transaksi[7] = status
    transaksi.extend([hari, denda, total])

    for data in riwayat_peminjaman:
        if data[0] == kode:
            data[7] = status
            data.extend([hari, denda, total])
            break

    total_pendapatan += total
    peminjaman.pop(posisi)

    judul("BUKTI PENGEMBALIAN")
    print("Kode transaksi :", kode)
    print("Nama anggota   :", transaksi[2])
    print("Judul film     :", transaksi[3])
    print("Jumlah DVD     :", transaksi[4])
    print("Lama pinjaman  :", hari, "hari")
    print("Biaya sewa     :", f"Rp{transaksi[6]:,}")
    print("Denda          :", f"Rp{denda:,}")
    print("Total          :", f"Rp{total:,.2f}")
    print("Status         :", "Terlambat" if denda > 0 else "Tepat waktu")
    garis()


# Menampilkan seluruh peminjaman yang belum dikembalikan.
def tampilkan_peminjaman():
    judul("DATA PEMINJAMAN AKTIF")

    if not peminjaman:
        print("Belum ada peminjaman.")
        return

    print(f"{'Kode':<12}{'Anggota':<18}{'Film':<30}{'Jumlah':<10}{'Biaya':>15}")
    print("-" * 85)

    for data in peminjaman:
        print(f"{data[0]:<12}{data[2]:<18}{data[3]:<30}{data[4]:<10}{data[6]:>15,}")

    garis()


# Bubble Sort menggunakan nested loop untuk mengurutkan judul film.
def bubble_sort(data):
    hasil = [baris[:] for baris in data]
    n = len(hasil)

    for i in range(n - 1):
        for j in range(n - i - 1):
            if hasil[j][3].lower() > hasil[j+1][3].lower():
                hasil[j], hasil[j+1] = hasil[j+1], hasil[j]

    return hasil


# Selection Sort menggunakan nested loop untuk mengurutkan biaya sewa.
def selection_sort(data):
    hasil = [baris[:] for baris in data]
    n = len(hasil)

    for i in range(n):
        posisi_min = i

        for j in range(i + 1, n):
            if hasil[j][6] < hasil[posisi_min][6]:
                posisi_min = j

        hasil[i], hasil[posisi_min] = hasil[posisi_min], hasil[i]

    return hasil


# Menampilkan riwayat transaksi dalam bentuk tabel.
def tampilkan_riwayat(data):
    judul("RIWAYAT PEMINJAMAN")

    if not data:
        print("Belum ada riwayat.")
        return

    print(f"{'Kode':<12}{'Anggota':<18}{'Film':<30}{'Jumlah':<10}{'Biaya':>15}")
    print("-" * 85)

    for baris in data:
        print(f"{baris[0]:<12}{baris[2]:<18}{baris[3]:<30}{baris[4]:<10}{baris[6]:>15,}")

    garis()


# Pencarian film menggunakan algoritma Linear Search.
def cari_film():
    judul("PENCARIAN FILM")
    kata = baca_teks("Masukkan judul film: ")
    posisi = cari_judul(kata)

    if posisi != -1:
        print("\nFilm ditemukan.")
        print("Judul :", data_judul[posisi].decode())
        print("Genre :", data_genre[posisi].decode())
        print("Tahun :", data_tahun[posisi])
        print("Stok  :", data_stok[posisi])
        print("Harga :", f"Rp{data_harga[posisi]:,}")
    else:
        print("Film tidak ditemukan.")


# Menampilkan laporan stok dengan perulangan for.
def laporan_stok():
    judul("LAPORAN STOK DVD")
    print(f"{'Judul Film':<35}{'Stok':<15}{'Status':<20}")
    print("-" * 70)

    for i in range(len(data_judul)):
        if data_stok[i] == 0:
            status = "Habis"
        elif data_stok[i] <= 2:
            status = "Menipis"
        else:
            status = "Tersedia"

        print(f"{data_judul[i].decode():<35}{data_stok[i]:<15}{status:<20}")

    garis()


# Fungsi rekursif dengan base case untuk menghentikan pemanggilan.
def faktorial_rekursif(angka):
    if angka <= 1:
        return 1
    return angka * faktorial_rekursif(angka - 1)


# Demonstrasi casting implisit dan eksplisit serta prioritas operator.
def demonstrasi_casting():
    jumlah = 5
    harga = 2500.75

    # Casting implisit: integer otomatis dipromosikan menjadi float.
    hasil_implisit = jumlah * harga

    # Casting eksplisit: float diubah menjadi integer menggunakan int().
    hasil_eksplisit = int(harga)

    print("Integer:", jumlah)
    print("Float:", harga)
    print("Casting implisit:", hasil_implisit)
    print("Casting eksplisit:", hasil_eksplisit)

    # Prioritas operator: perkalian dikerjakan sebelum penjumlahan.
    hasil_precedence = 10 + 5 * 2
    hasil_kurung = (10 + 5) * 2

    print("10 + 5 * 2 =", hasil_precedence)
    print("(10 + 5) * 2 =", hasil_kurung)

    # Perbandingan presisi float dengan Decimal.
    print("0.1 + 0.2 menggunakan float:", 0.1 + 0.2)
    print("0.1 + 0.2 menggunakan Decimal:", Decimal("0.1") + Decimal("0.2"))


# Demonstrasi operasi bitwise AND, OR, dan NOT.
def demonstrasi_bitwise():
    status = FLAG_TERSEDIA
    status = status | FLAG_DIPINJAM

    print("Status gabungan:", status)
    print("Cek dipinjam:", bool(status & FLAG_DIPINJAM))
    print("Cek tersedia:", bool(status & FLAG_TERSEDIA))

    status = status & ~FLAG_DIPINJAM
    print("Status setelah pengembalian:", status)


# Demonstrasi variabel dinamis pada Python.
def demonstrasi_variabel():
    nilai = 100
    print("Nilai awal:", nilai, "| Tipe:", type(nilai).__name__)

    nilai = "Peminjaman DVD"
    print("Nilai setelah diubah:", nilai, "| Tipe:", type(nilai).__name__)


# Menu fitur tambahan menggunakan while True.
# Pola while True dan break membuat perulangan berjalan minimal satu kali,
# sehingga dapat digunakan sebagai pendekatan do-while pada Python.
def fitur_tambahan():
    while True:
        judul("FITUR TAMBAHAN")
        print("1. Cek batas tipe data")
        print("2. Type casting dan presisi")
        print("3. Operasi bitwise")
        print("4. Perhitungan rekursif")
        print("5. Variabel dinamis")
        print("6. Kembali")

        pilihan = baca_angka("Pilih fitur: ", 1, 6)

        if pilihan == 1:
            print("Batas minimum sys.maxsize:", BATAS_INT_MIN)
            print("Batas maksimum sys.maxsize:", BATAS_INT_MAX)
            print("Catatan: integer Python sebenarnya dapat menyimpan angka lebih besar.")
            angka = baca_angka("Masukkan angka: ", BATAS_INT_MIN, BATAS_INT_MAX)
            print("Angka berada dalam rentang sys.maxsize.")

        elif pilihan == 2:
            demonstrasi_casting()

        elif pilihan == 3:
            demonstrasi_bitwise()

        elif pilihan == 4:
            angka = baca_angka("Masukkan angka faktorial: ", 0, 20)
            print("Hasil:", faktorial_rekursif(angka))

        elif pilihan == 5:
            demonstrasi_variabel()

        else:
            break


# Simulasi perpindahan label menggunakan variabel.
# Python tidak menyediakan perintah goto secara langsung.
def simulasi_label():
    label = "MULAI"

    while True:
        if label == "MULAI":
            print("Memulai proses.")
            label = pindah_label("PROSES")

        elif label == "PROSES":
            print("Proses berjalan.")
            label = pindah_label("SELESAI")

        elif label == "SELESAI":
            print("Proses selesai.")
            break


def pindah_label(tujuan):
    return tujuan


# Menu utama menggunakan while untuk mengulang pilihan pengguna.
def menu_utama():
    while True:
        print("\nMENU UTAMA")
        garis()
        print("1. Daftar DVD film")
        print("2. Tambah DVD film")
        print("3. Daftar anggota")
        print("4. Tambah anggota")
        print("5. Peminjaman DVD")
        print("6. Pengembalian DVD")
        print("7. Pencarian film")
        print("8. Data peminjaman aktif")
        print("9. Riwayat peminjaman")
        print("10. Laporan stok")
        print("11. Fitur tambahan")
        print("12. Simulasi label")
        print("0. Keluar")
        garis()

        pilihan = baca_angka("Pilih menu: ", 0, 12)

        if pilihan == 1:
            tampilkan_dvd()

        elif pilihan == 2:
            tambah_dvd()

        elif pilihan == 3:
            tampilkan_anggota()

        elif pilihan == 4:
            tambah_anggota()

        elif pilihan == 5:
            pinjam_dvd()

        elif pilihan == 6:
            kembalikan_dvd()

        elif pilihan == 7:
            cari_film()

        elif pilihan == 8:
            tampilkan_peminjaman()

        elif pilihan == 9:
            tampilkan_riwayat(bubble_sort(riwayat_peminjaman))
            tampilkan_riwayat(selection_sort(riwayat_peminjaman))

        elif pilihan == 10:
            laporan_stok()

        elif pilihan == 11:
            fitur_tambahan()

        elif pilihan == 12:
            simulasi_label()

        elif pilihan == 0:
            print("Terima kasih telah menggunakan aplikasi.")
            break


# Fungsi utama sebagai titik awal program.
def main():
    judul("SISTEM PEMINJAMAN DVD FILM")
    menu_utama()


if __name__ == "__main__":
    main()