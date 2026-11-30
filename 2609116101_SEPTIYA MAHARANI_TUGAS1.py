
from datetime import datetime

# ==============================
# DATA DAN KONSTANTA
# ==============================

data_pasien = []

AKTIF = 1
TERKONFIRMASI = 2
nomor_pasien = 1

# ==============================
# FUNGSI INPUT
# ==============================

def input_teks(pesan):
    while True:
        teks = input(pesan).strip()

        if teks:
            return teks

        print("Input tidak boleh kosong!")


def input_angka(pesan, minimum, maksimum):
    while True:
        try:
            angka = int(input(pesan))

            if minimum <= angka <= maksimum:
                return angka

            print("Masukkan angka antara", minimum, "sampai", maksimum)

        except ValueError:
            print("Input harus berupa angka!")


def input_telepon():
    while True:
        telepon = input("Masukkan nomor telepon: ").strip()

        if telepon.isdigit() and 10 <= len(telepon) <= 13:
            return telepon

        print("Nomor telepon harus terdiri dari 10-13 digit!")


def input_tanggal():
    while True:
        tanggal = input(
            "Masukkan tanggal reservasi (YYYY-MM-DD): "
        ).strip()

        try:
            tanggal_obj = datetime.strptime(
                tanggal, "%Y-%m-%d"
            ).date()

            if tanggal_obj < datetime.now().date():
                print("Tanggal reservasi tidak boleh sebelum hari ini!")
                continue

            return tanggal

        except ValueError:
            print("Format tanggal salah! Contoh: 2026-12-01")


def input_jam(tanggal):
    while True:
        jam = input("Masukkan jam reservasi (HH:MM): ").strip()

        try:
            waktu_reservasi = datetime.strptime(
                tanggal + " " + jam, "%Y-%m-%d %H:%M"
            )

            if waktu_reservasi <= datetime.now():
                print("Jam reservasi harus setelah waktu sekarang!")
                continue

            return jam

        except ValueError:
            print("Format jam salah! Contoh: 09:30")


# ==============================
# FUNGSI PENCARIAN PASIEN
# ==============================

def cari_pasien(kode):
    kode = kode.strip().upper()

    for i in range(len(data_pasien)):
        if data_pasien[i][0] == kode:
            return i

    return -1


# ==============================
# CEK KETERSEDIAAN JADWAL
# ==============================

def cek_jadwal(tanggal, jam, indeks_dikecualikan=-1):
    for i in range(len(data_pasien)):
        pasien = data_pasien[i]

        if i == indeks_dikecualikan:
            continue

        status = pasien[7]

        if status & AKTIF:
            if pasien[5] == tanggal and pasien[6] == jam:
                return False

    return True


# ==============================
# TAMBAH RESERVASI PASIEN
# ==============================

def tambah_pasien():
    global nomor_pasien

    print("\n=== TAMBAH RESERVASI PASIEN ===")

    nama = input_teks("Masukkan nama pasien: ")
    umur = input_angka("Masukkan umur pasien: ", 1, 120)
    telepon = input_telepon()
    keluhan = input_teks("Masukkan keluhan pasien: ")
    tanggal = input_tanggal()
    jam = input_jam(tanggal)

    if not cek_jadwal(tanggal, jam):
        print("Jadwal tersebut sudah dipesan pasien lain!")
        return

    kode = "P" + str(nomor_pasien).zfill(3)
    nomor_pasien += 1

    status = AKTIF | TERKONFIRMASI

    pasien = [
        kode, nama, umur, telepon,
        keluhan, tanggal, jam, status
    ]

    data_pasien.append(pasien)

    print("\nReservasi berhasil ditambahkan!")
    print("Kode pasien:", kode)
    print("Tanggal:", tanggal)
    print("Jam:", jam)


# ==============================
# PENGURUTAN DATA PASIEN
# ==============================

def bubble_sort_tanggal(data):
    n = len(data)

    for i in range(n):
        berubah = False

        for j in range(0, n - i - 1):
            if data[j][5] > data[j + 1][5]:
                data[j], data[j + 1] = data[j + 1], data[j]
                berubah = True

        if not berubah:
            break


def selection_sort_jam(data, awal, akhir):
    for i in range(awal, akhir - 1):
        indeks_minimum = i

        for j in range(i + 1, akhir):
            if data[j][6] < data[indeks_minimum][6]:
                indeks_minimum = j

        if indeks_minimum != i:
            data[i], data[indeks_minimum] = (
                data[indeks_minimum], data[i]
            )


def urutkan_jadwal(data):
    bubble_sort_tanggal(data)

    awal = 0

    while awal < len(data):
        akhir = awal + 1

        while akhir < len(data) and data[akhir][5] == data[awal][5]:
            akhir += 1

        selection_sort_jam(data, awal, akhir)

        awal = akhir


# ==============================
# FUNGSI REKURSI
# ==============================

def hitung_pasien(indeks):
    if indeks >= len(data_pasien):
        return 0

    return 1 + hitung_pasien(indeks + 1)


# ==============================
# PERSENTASE RESERVASI BERDASARKAN KELUHAN
# ==============================

def persentase_keluhan():
    if len(data_pasien) == 0:
        print("\nBelum ada data pasien!")
        return

    keluhan_unik = []

    # Mengumpulkan jenis keluhan yang berbeda
    for pasien in data_pasien:
        keluhan = pasien[4].strip().lower()
        ditemukan = False

        for data in keluhan_unik:
            if data == keluhan:
                ditemukan = True
                break

        if not ditemukan:
            keluhan_unik.append(keluhan)

    print("\n=== PERSENTASE RESERVASI BERDASARKAN KELUHAN ===")

    # Menghitung persentase setiap jenis keluhan
    for keluhan in keluhan_unik:
        jumlah = 0

        for pasien in data_pasien:
            if pasien[4].strip().lower() == keluhan:
                jumlah += 1

        persentase = (jumlah / len(data_pasien)) * 100

        print(keluhan, ":", format(persentase, ".2f") + "%")


# ==============================
# TAMPILKAN DATA PASIEN
# ==============================

def tampil_pasien():
    if len(data_pasien) == 0:
        print("\nBelum ada data pasien!")
        return

    print("\n=== DATA RESERVASI PASIEN ===")

    data_tampil = data_pasien.copy()
    urutkan_jadwal(data_tampil)

    matriks = [[
        "Kode", "Nama", "Umur", "Telepon",
        "Keluhan", "Tanggal", "Jam", "Status"
    ]]

    for pasien in data_tampil:
        status = pasien[7]

        if status & AKTIF:
            if status & TERKONFIRMASI:
                status_teks = "Terkonfirmasi"
            else:
                status_teks = "Aktif"
        else:
            status_teks = "Tidak Aktif"

        baris = [
            pasien[0], pasien[1], str(pasien[2]),
            pasien[3], pasien[4], pasien[5],
            pasien[6], status_teks
        ]

        matriks.append(baris)

    lebar_kolom = [12, 20, 8, 15, 24, 15, 10, 18]

    for baris in matriks:
        for i in range(len(baris)):
            print(baris[i].ljust(lebar_kolom[i]), end="")

        print()

    print("\nJumlah pasien:", hitung_pasien(0))

    persentase_keluhan()


# ==============================
# UBAH DATA PASIEN
# ==============================

def ubah_pasien():
    if len(data_pasien) == 0:
        print("\nBelum ada data pasien!")
        return

    print("\n=== UBAH DATA PASIEN ===")

    kode = input_teks("Masukkan kode pasien: ").upper()
    indeks = cari_pasien(kode)

    if indeks == -1:
        print("Kode pasien tidak ditemukan!")
        return

    print("\nData pasien ditemukan.")
    print("Masukkan data pasien yang baru.")

    nama = input_teks("Masukkan nama baru: ")
    umur = input_angka("Masukkan umur baru: ", 1, 120)
    telepon = input_telepon()
    keluhan = input_teks("Masukkan keluhan baru: ")
    tanggal = input_tanggal()
    jam = input_jam(tanggal)

    if not cek_jadwal(tanggal, jam, indeks):
        print("Jadwal tersebut sudah dipesan pasien lain!")
        return

    data_pasien[indeks][1] = nama
    data_pasien[indeks][2] = umur
    data_pasien[indeks][3] = telepon
    data_pasien[indeks][4] = keluhan
    data_pasien[indeks][5] = tanggal
    data_pasien[indeks][6] = jam

    print("\nData pasien berhasil diubah!")


# ==============================
# HAPUS DATA PASIEN
# ==============================

def hapus_pasien():
    if len(data_pasien) == 0:
        print("\nBelum ada data pasien!")
        return

    print("\n=== HAPUS DATA PASIEN ===")

    kode = input_teks("Masukkan kode pasien: ").upper()
    indeks = cari_pasien(kode)

    if indeks == -1:
        print("Kode pasien tidak ditemukan!")
        return

    konfirmasi = input(
        "Yakin ingin menghapus data pasien ini? (y/n): "
    ).strip().lower()

    if konfirmasi == "y":
        data_pasien.pop(indeks)
        print("Data pasien berhasil dihapus!")
    else:
        print("Penghapusan data dibatalkan.")


# ==============================
# MENU UTAMA
# ==============================

def menu():
    print("\n" + "=" * 45)
    print("       RESERVASI PASIEN KLINIK GIGI")
    print("              Drg. Septiya")
    print("=" * 45)
    print("1. Tambah reservasi pasien")
    print("2. Tampilkan data pasien")
    print("3. Ubah data pasien")
    print("4. Hapus data pasien")
    print("5. Keluar")
    print("=" * 45)


# ==============================
# PROGRAM UTAMA
# ==============================

while True:
    menu()

    pilihan = input("Pilih menu (1-5): ").strip()

    if pilihan == "1":
        tambah_pasien()

    elif pilihan == "2":
        tampil_pasien()

    elif pilihan == "3":
        ubah_pasien()

    elif pilihan == "4":
        hapus_pasien()

    elif pilihan == "5":
        print("\nTerima kasih telah menggunakan program.")
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid! Silakan pilih menu 1-5.")
