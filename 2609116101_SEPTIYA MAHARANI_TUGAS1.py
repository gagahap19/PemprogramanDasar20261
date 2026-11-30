from datetime import datetime

# ==========================================
# RESERVASI PASIEN KLINIK GIGI
# Nama: Septiya Maharani
# ==========================================

data_pasien = []

AKTIF = 1
TERKONFIRMASI = 2

nomor_pasien = 1

DEBUG = False

BATAS_INT_MIN = -2147483648
BATAS_INT_MAX = 2147483647


# ==========================================
# DEBUGGING
# ==========================================

def debug(pesan):
    if DEBUG:
        print("[DEBUG]", pesan)


# ==========================================
# INPUT DAN VALIDASI
# ==========================================

def input_teks(pesan):
    while True:
        teks = input(pesan).strip()

        if teks != "":
            return teks

        print("Input tidak boleh kosong!")


def input_angka(pesan, minimum=1, maksimum=120):
    while True:
        try:
            angka = int(input(pesan))

            if angka < BATAS_INT_MIN or angka > BATAS_INT_MAX:
                print("Angka melewati batas integer 32-bit!")
                continue

            if minimum <= angka <= maksimum:
                return angka

            print(f"Masukkan angka antara {minimum} sampai {maksimum}.")

        except ValueError:
            print("Input harus berupa angka bulat!")


def input_telepon(pesan):
    while True:
        telepon = input(pesan).strip()

        if telepon.isdigit() and 10 <= len(telepon) <= 13:
            return telepon

        print("Nomor telepon harus 10 sampai 13 digit!")


def input_tanggal(pesan):
    while True:
        try:
            tanggal = input(pesan).strip()
            tanggal_obj = datetime.strptime(tanggal, "%Y-%m-%d").date()

            if tanggal_obj < datetime.now().date():
                print("Tanggal reservasi tidak boleh lewat!")
                continue

            return tanggal_obj.strftime("%Y-%m-%d")

        except ValueError:
            print("Format tanggal harus YYYY-MM-DD!")


def input_jam(tanggal, pesan):
    while True:
        try:
            jam = input(pesan).strip()
            jam_obj = datetime.strptime(jam, "%H:%M").time()

            waktu_reservasi = datetime.combine(
                datetime.strptime(tanggal, "%Y-%m-%d").date(),
                jam_obj
            )

            if waktu_reservasi <= datetime.now():
                print("Jam reservasi harus setelah waktu sekarang!")
                continue

            return jam_obj.strftime("%H:%M")

        except ValueError:
            print("Format jam harus HH:MM!")


# ==========================================
# LINEAR SEARCH
# ==========================================

def cari_pasien(kode):
    kode = kode.strip().upper()

    for indeks in range(len(data_pasien)):
        if data_pasien[indeks][0].upper() == kode:
            return indeks

    return -1


# ==========================================
# CEK JADWAL RESERVASI
# ==========================================

def cek_jadwal(tanggal, jam, indeks_dikecualikan=-1):
    for indeks in range(len(data_pasien)):
        pasien = data_pasien[indeks]

        if indeks == indeks_dikecualikan:
            continue

        status = pasien[7]

        if status & AKTIF:
            if pasien[5] == tanggal and pasien[6] == jam:
                return False

    return True


# ==========================================
# TAMBAH PASIEN
# ==========================================

def tambah_pasien():
    global nomor_pasien

    print("\n=== TAMBAH RESERVASI PASIEN ===")

    nama = input_teks("Nama pasien: ")
    umur = input_angka("Umur pasien: ", 1, 120)
    telepon = input_telepon("Nomor telepon: ")
    keluhan = input_teks("Keluhan pasien: ")

    tanggal = input_tanggal("Tanggal reservasi (YYYY-MM-DD): ")
    jam = input_jam(tanggal, "Jam reservasi (HH:MM): ")

    if not cek_jadwal(tanggal, jam):
        print("Jadwal tersebut sudah digunakan pasien lain!")
        return

    kode = "P" + str(nomor_pasien).zfill(3)
    nomor_pasien += 1

    status = AKTIF | TERKONFIRMASI

    pasien = [
        kode,
        nama,
        umur,
        telepon,
        keluhan,
        tanggal,
        jam,
        status
    ]

    data_pasien.append(pasien)

    debug("Data pasien berhasil ditambahkan.")

    print("\nReservasi berhasil ditambahkan!")
    print("Kode pasien:", kode)


# ==========================================
# BUBBLE SORT
# Mengurutkan berdasarkan tanggal
# ==========================================

def bubble_sort(data):
    jumlah = len(data)

    for i in range(jumlah - 1):
        for j in range(jumlah - i - 1):

            if data[j][5] > data[j + 1][5]:
                data[j], data[j + 1] = data[j + 1], data[j]


# ==========================================
# SELECTION SORT
# Mengurutkan berdasarkan jam
# ==========================================

def selection_sort(data):
    jumlah = len(data)

    for i in range(jumlah):
        indeks_minimum = i

        for j in range(i + 1, jumlah):
            if data[j][6] < data[indeks_minimum][6]:
                indeks_minimum = j

        data[i], data[indeks_minimum] = (
            data[indeks_minimum],
            data[i]
        )


# ==========================================
# URUTKAN JADWAL
# ==========================================

def urutkan_jadwal():
    data_urut = data_pasien.copy()

    bubble_sort(data_urut)

    tanggal_unik = []

    for pasien in data_urut:
        if pasien[5] not in tanggal_unik:
            tanggal_unik.append(pasien[5])

    hasil = []

    for tanggal in tanggal_unik:
        kelompok = []

        for pasien in data_urut:
            if pasien[5] == tanggal:
                kelompok.append(pasien)

        selection_sort(kelompok)

        for pasien in kelompok:
            hasil.append(pasien)

    return hasil


# ==========================================
# REKURSI DAN BASE CASE
# ==========================================

def hitung_pasien(indeks=0, kedalaman=0, tampil_stack=False):
    if tampil_stack:
        print("Call stack tingkat:", kedalaman)

    if indeks >= len(data_pasien):
        return 0

    return 1 + hitung_pasien(
        indeks + 1,
        kedalaman + 1,
        tampil_stack
    )


# ==========================================
# PERSENTASE KELUHAN
# Nested loop
# ==========================================

def persentase_keluhan():
    if len(data_pasien) == 0:
        return []

    daftar_keluhan = []

    for pasien in data_pasien:
        keluhan = pasien[4].lower()

        ditemukan = False

        for item in daftar_keluhan:
            if item[0] == keluhan:
                item[1] += 1
                ditemukan = True
                break

        if not ditemukan:
            daftar_keluhan.append([keluhan, 1])

    hasil = []

    for item in daftar_keluhan:
        persentase = item[1] / len(data_pasien) * 100

        hasil.append([
            item[0],
            item[1],
            persentase
        ])

    return hasil


# ==========================================
# TAMPILKAN DATA PASIEN
# Matriks 2D dan formatted I/O
# ==========================================

def tampil_pasien():
    if len(data_pasien) == 0:
        print("\nBelum ada data pasien.")
        return

    data_urut = urutkan_jadwal()

    matriks = [
        [
            "Kode",
            "Nama",
            "Umur",
            "Telepon",
            "Keluhan",
            "Tanggal",
            "Jam"
        ]
    ]

    for pasien in data_urut:
        matriks.append([
            pasien[0],
            pasien[1],
            str(pasien[2]),
            pasien[3],
            pasien[4],
            pasien[5],
            pasien[6]
        ])

    print("\n=== DATA RESERVASI PASIEN ===")

    lebar_kolom = [8, 18, 6, 15, 20, 12, 8]

    for baris in matriks:
        for indeks in range(len(baris)):
            print(
                str(baris[indeks]).ljust(lebar_kolom[indeks]),
                end=""
            )

        print()

    print("\nTotal pasien:", hitung_pasien())

    print("\n=== PERSENTASE KELUHAN ===")

    for item in persentase_keluhan():
        print(
            f"{item[0].title()} : "
            f"{item[1]} pasien "
            f"({item[2]:.2f}%)"
        )


# ==========================================
# UBAH DATA PASIEN
# ==========================================

def ubah_pasien():
    print("\n=== UBAH RESERVASI PASIEN ===")

    kode = input_teks("Masukkan kode pasien: ").upper()

    indeks = cari_pasien(kode)

    if indeks == -1:
        print("Data pasien tidak ditemukan!")
        return

    pasien = data_pasien[indeks]

    print("Nama pasien:", pasien[1])
    print("Tanggal lama:", pasien[5])
    print("Jam lama:", pasien[6])

    tanggal = input_tanggal("Tanggal baru (YYYY-MM-DD): ")
    jam = input_jam(tanggal, "Jam baru (HH:MM): ")

    if not cek_jadwal(tanggal, jam, indeks):
        print("Jadwal tersebut sudah digunakan pasien lain!")
        return

    pasien[5] = tanggal
    pasien[6] = jam

    debug("Jadwal pasien berhasil diubah.")

    print("Jadwal reservasi berhasil diubah!")


# ==========================================
# HAPUS DATA PASIEN
# ==========================================

def hapus_pasien():
    print("\n=== HAPUS RESERVASI PASIEN ===")

    kode = input_teks("Masukkan kode pasien: ").upper()

    indeks = cari_pasien(kode)

    if indeks == -1:
        print("Data pasien tidak ditemukan!")
        return

    konfirmasi = input(
        "Yakin ingin menghapus reservasi? (y/n): "
    ).strip().lower()

    if konfirmasi == "y":
        data_pasien.pop(indeks)

        debug("Data pasien berhasil dihapus.")

        print("Reservasi berhasil dihapus!")

    else:
        print("Penghapusan dibatalkan.")


# ==========================================
# DEMO MATERI PEMROGRAMAN
# ==========================================

def demo_materi():
    print("\n=== DEMO MATERI PEMROGRAMAN ===")

    # 1. Explicit casting
    angka_teks = "20"
    angka_integer = int(angka_teks)

    print("Explicit casting:", angka_integer)

    # 2. Implicit casting
    hasil_implicit = 5 + 2.5

    print("Implicit casting:", hasil_implicit)

    # 3. Batas tipe integer
    print("Batas integer minimum:", BATAS_INT_MIN)
    print("Batas integer maksimum:", BATAS_INT_MAX)

    # 4. Presisi float
    hasil_float = 0.1 + 0.2

    print("Hasil float:", hasil_float)

    if abs(hasil_float - 0.3) < 0.000001:
        print("Hasil float mendekati 0.3")

    # 5. Operator aritmatika dan precedence
    hasil_precedence = 2 + 3 * 4

    print("Precedence aritmatika:", hasil_precedence)

    # 6. Operator logika dan precedence
    hasil_logika = 5 > 3 and 10 > 4 or 2 > 8

    print("Precedence logika:", hasil_logika)

    # 7. Operator bitwise
    status_demo = AKTIF | TERKONFIRMASI

    print("Bitwise OR:", status_demo)
    print("Bitwise AND:", status_demo & AKTIF)

    # 8. Dynamic variable
    variabel = 10

    print("Tipe awal:", type(variabel).__name__)

    variabel = "Reservasi"

    print("Tipe setelah berubah:", type(variabel).__name__)

    # 9. Array 1D
    daftar_contoh = ["Pasien", "Dokter", "Reservasi"]

    print("Array 1D:", daftar_contoh)

    # 10. Manipulasi string dan karakter
    teks = "reservasi"

    print("Karakter pertama:", teks[0])
    print("String uppercase:", teks.upper())
    print("String lowercase:", teks.lower())

    # 11. Pola do-while menggunakan while
    print("\nDemo pola do-while:")

    jumlah = 0

    while True:
        jumlah += 1
        print("Perulangan ke:", jumlah)

        if jumlah >= 1:
            break

    # 12. Demo call stack dan base case
    print("\nDemo call stack:")

    total = hitung_pasien(0, 0, True)

    print("Total pasien dari rekursi:", total)

    # 13. Debugging
    print("\nDebugging:")
    debug("Pesan ini hanya muncul jika DEBUG = True")

    print("\nDemo materi selesai.")


# ==========================================
# MENU UTAMA
# Simulasi alur label menggunakan state
# ==========================================

def menu():
    label = "MENU"

    while label == "MENU":
        print("\n" + "=" * 40)
        print("     RESERVASI PASIEN KLINIK GIGI")
        print("=" * 40)

        print("1. Tambah reservasi pasien")
        print("2. Tampilkan data pasien")
        print("3. Ubah jadwal reservasi")
        print("4. Hapus reservasi pasien")
        print("5. Demo materi pemrograman")
        print("6. Keluar")

        pilihan = input("Pilih menu (1-6): ").strip()

        if pilihan == "1":
            tambah_pasien()

        elif pilihan == "2":
            tampil_pasien()

        elif pilihan == "3":
            ubah_pasien()

        elif pilihan == "4":
            hapus_pasien()

        elif pilihan == "5":
            demo_materi()

        elif pilihan == "6":
            label = "SELESAI"
            print("Terima kasih telah menggunakan program!")

        else:
            print("Pilihan tidak valid!")


# ==========================================
# PROGRAM UTAMA
# ==========================================

def main():
    menu()


main()
