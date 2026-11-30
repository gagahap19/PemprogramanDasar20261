# Sistem Pengelolaan Nilai Mahasiswa

# materi yang diterapkan:
# 1. perulangan for, while, do-while simulasi, nested loop
# 2. matriks 2 dimensi
# 3. manipulasi string dan array karakter
# 4. input/output terformat
# 5. tipe data, casting, operator, dan presisi float
# 6. variabel dinamis 
# 7. fungsi, parameter, dan return
# 8. linear search, selection Sort
# 9. fungsi rekursif


# 1. DATA AWAL PROGRAM

daftar_nim = ["23001", "23002", "23003"]
daftar_nama = ["Andi", "Budi", "Citra"]

# Matriks 2 dimensi:
# Kolom 0 = Tugas
# Kolom 1 = Kuis
# Kolom 2 = UTS
# Kolom 3 = UAS

matriks_nilai = [
    [85, 90, 80, 88],
    [78, 85, 90, 82],
    [90, 88, 95, 92]
]

daftar_nilai_akhir = []

# Bobot penilaian
BOBOT = [0.20, 0.20, 0.25, 0.35]

# Batas kapasitas integer signed 32-bit
INT_MIN = -(2 ** 31)
INT_MAX = (2 ** 31) - 1

# Status menggunakan bitwise
AKTIF = 1
LULUS = 2
REMIDI = 4

# Variabel dinamis
variabel_dinamis = {}


# 2. FUNGSI FORMAT DAN VALIDASI

def format_rupiah(angka):
    return "Rp" + f"{angka:,.0f}".replace(",", ".")


def input_teks(pesan):
    while True:
        teks = input(pesan).strip()

        if teks:
            return teks
        else:
            print("[!] Input tidak boleh kosong.")


def input_angka(pesan, minimum=0, maksimum=100):
    while True:
        try:
            angka = float(input(pesan))

            if angka < minimum or angka > maksimum:
                print(f"[!] Masukkan angka antara {minimum} sampai {maksimum}.")
                continue

            return angka

        except ValueError:
            print("[!] Input harus berupa angka.")


def input_pilihan(pesan, pilihan_valid):
    while True:
        pilihan = input(pesan).strip()

        if pilihan in pilihan_valid:
            return pilihan

        print("[!] Pilihan tidak tersedia.")


def manipulasi_nama(nama):
    nama = nama.strip().title()

    array_karakter = list(nama)

    array_karakter.append("\0")

    nama_bersih = "".join(array_karakter[:-1])

    return nama_bersih


def cek_kapasitas_integer(angka):
    return INT_MIN <= angka <= INT_MAX


# 3. PERHITUNGAN NILAI

def hitung_nilai_akhir(nilai):
    hasil = (
        nilai[0] * BOBOT[0]
        + nilai[1] * BOBOT[1]
        + nilai[2] * BOBOT[2]
        + nilai[3] * BOBOT[3]
    )

    return round(hasil, 2)


def tentukan_status(nilai_akhir):
    status = AKTIF

    if nilai_akhir >= 60:
        status = status | LULUS
    else:
        status = status | REMIDI

    if status & LULUS:
        return "LULUS"

    return "REMIDI"


def konversi_nilai(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"


def perbarui_nilai_akhir():
    daftar_nilai_akhir.clear()

    for nilai in matriks_nilai:
        daftar_nilai_akhir.append(hitung_nilai_akhir(nilai))


# 4. MENAMPILKAN DATA

def tampilkan_matriks():
    print("\nMATRIKS NILAI MAHASISWA")
    print("-" * 75)

    print(
        f"{'No':<5}"
        f"{'NIM':<12}"
        f"{'Nama':<18}"
        f"{'Tugas':>8}"
        f"{'Kuis':>8}"
        f"{'UTS':>8}"
        f"{'UAS':>8}"
    )

    print("-" * 75)

    for i in range(len(daftar_nim)):
        print(
            f"{i + 1:<5}"
            f"{daftar_nim[i]:<12}"
            f"{daftar_nama[i]:<18}",
            end=""
        )

        for j in range(len(matriks_nilai[i])):
            print(f"{matriks_nilai[i][j]:>8.1f}", end="")

        print()

    print("-" * 75)


def tampilkan_data():
    perbarui_nilai_akhir()

    print("\nDAFTAR NILAI MAHASISWA")
    print("=" * 95)

    print(
        f"{'No':<5}"
        f"{'NIM':<12}"
        f"{'Nama':<18}"
        f"{'Nilai Akhir':>15}"
        f"{'Huruf':>12}"
        f"{'Status':>15}"
    )

    print("-" * 95)

    for i in range(len(daftar_nim)):
        nilai = daftar_nilai_akhir[i]

        print(
            f"{i + 1:<5}"
            f"{daftar_nim[i]:<12}"
            f"{daftar_nama[i]:<18}"
            f"{nilai:>15.2f}"
            f"{konversi_nilai(nilai):>12}"
            f"{tentukan_status(nilai):>15}"
        )

    print("=" * 95)


# 5. MENAMBAHKAN DATA

def input_mahasiswa():
    print("\nTAMBAH DATA MAHASISWA")
    print("-" * 40)

    nim = input_teks("Masukkan NIM       : ")

    if nim in daftar_nim:
        print("[!] NIM sudah terdaftar.")
        return

    try:
        nim_angka = int(nim)

        if not cek_kapasitas_integer(nim_angka):
            print("[!] NIM melebihi batas integer 32-bit.")
            return

    except ValueError:
        print("[!] NIM harus berupa angka.")
        return

    nama = manipulasi_nama(input_teks("Masukkan Nama     : "))

    nilai = []

    print("\nMasukkan Nilai Mahasiswa (0-100)")

    nilai.append(input_angka("Nilai Tugas : "))
    nilai.append(input_angka("Nilai Kuis  : "))
    nilai.append(input_angka("Nilai UTS   : "))
    nilai.append(input_angka("Nilai UAS   : "))

    daftar_nim.append(nim)
    daftar_nama.append(nama)
    matriks_nilai.append(nilai)

    nilai_akhir = hitung_nilai_akhir(nilai)

    print("\n[✓] Data berhasil ditambahkan.")
    print(f"Nilai akhir : {nilai_akhir:.2f}")
    print(f"Nilai huruf : {konversi_nilai(nilai_akhir)}")


# 6. LINEAR SEARCH

def linear_search(kunci):
    kunci = kunci.strip().lower()

    for i in range(len(daftar_nim)):
        if (
            daftar_nim[i].lower() == kunci
            or daftar_nama[i].lower() == kunci
        ):
            return i

    return -1


def cari_mahasiswa():
    print("\nCARI DATA MAHASISWA")

    kunci = input_teks("Masukkan NIM atau Nama: ")

    indeks = linear_search(kunci)

    if indeks == -1:
        print("[!] Data mahasiswa tidak ditemukan.")
    else:
        nilai_akhir = hitung_nilai_akhir(matriks_nilai[indeks])

        print("\nDATA DITEMUKAN")
        print("-" * 40)
        print(f"NIM         : {daftar_nim[indeks]}")
        print(f"Nama        : {daftar_nama[indeks]}")
        print(f"Nilai akhir : {nilai_akhir:.2f}")
        print(f"Nilai huruf : {konversi_nilai(nilai_akhir)}")
        print(f"Status      : {tentukan_status(nilai_akhir)}")


# 7. BUBBLE SORT

def bubble_sort(data):
    hasil = data.copy()
    n = len(hasil)

    for i in range(n - 1):
        for j in range(n - i - 1):
            if hasil[j] > hasil[j + 1]:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]

    return hasil


# 8. SELECTION SORT

def selection_sort(data):
    hasil = data.copy()
    n = len(hasil)

    for i in range(n):
        indeks_minimum = i

        for j in range(i + 1, n):
            if hasil[j] < hasil[indeks_minimum]:
                indeks_minimum = j

        hasil[i], hasil[indeks_minimum] = (
            hasil[indeks_minimum],
            hasil[i]
        )

    return hasil


def urutkan_nilai():
    perbarui_nilai_akhir()

    if len(daftar_nim) == 0:
        print("[!] Belum ada data mahasiswa.")
        return

    print("\nMENU PENGURUTAN NILAI")
    print("1. Bubble Sort")
    print("2. Selection Sort")

    pilihan = input_pilihan("Pilih metode: ", ["1", "2"])

    if pilihan == "1":
        hasil = bubble_sort(daftar_nilai_akhir)
        metode = "Bubble Sort"
    else:
        hasil = selection_sort(daftar_nilai_akhir)
        metode = "Selection Sort"

    print(f"\nHASIL PENGURUTAN - {metode}")
    print("-" * 50)
    print(f"{'No':<5}{'Nilai Akhir':<18}{'Nilai Huruf':<15}")
    print("-" * 50)

    for i in range(len(hasil)):
        print(
            f"{i + 1:<5}"
            f"{hasil[i]:<18.2f}"
            f"{konversi_nilai(hasil[i]):<15}"
        )

    print("-" * 50)


# 9. FUNGSI REKURSIF

def jumlah_rekursif(data, indeks):
    if indeks == len(data):
        return 0

    return data[indeks] + jumlah_rekursif(data, indeks + 1)


# 10. REKAPITULASI

def tampilkan_rekap():
    perbarui_nilai_akhir()

    jumlah_mahasiswa = len(daftar_nim)

    if jumlah_mahasiswa == 0:
        print("[!] Belum ada data mahasiswa.")
        return

    total_nilai = jumlah_rekursif(daftar_nilai_akhir, 0)

    rata_rata = total_nilai / jumlah_mahasiswa
    nilai_tertinggi = max(daftar_nilai_akhir)
    nilai_terendah = min(daftar_nilai_akhir)

    jumlah_lulus = 0
    jumlah_remidi = 0

    for nilai in daftar_nilai_akhir:
        if nilai >= 60:
            jumlah_lulus += 1
        else:
            jumlah_remidi += 1

    print("\nREKAPITULASI NILAI MAHASISWA")
    print("=" * 45)
    print(f"Jumlah mahasiswa : {jumlah_mahasiswa}")
    print(f"Total nilai      : {total_nilai:.2f}")
    print(f"Rata-rata nilai  : {rata_rata:.2f}")
    print(f"Nilai tertinggi  : {nilai_tertinggi:.2f}")
    print(f"Nilai terendah   : {nilai_terendah:.2f}")
    print(f"Jumlah lulus     : {jumlah_lulus}")
    print(f"Jumlah remidi    : {jumlah_remidi}")
    print("=" * 45)


# 11. DEMONSTRASI OPERATOR

def demonstrasi_operator():
    print("\nDEMONSTRASI OPERATOR")
    print("-" * 45)

    angka_a = 10
    angka_b = 3

    # Operator aritmatika
    print("Aritmatika:")
    print(f"Penjumlahan : {angka_a + angka_b}")
    print(f"Pengurangan : {angka_a - angka_b}")
    print(f"Perkalian   : {angka_a * angka_b}")
    print(f"Pembagian   : {angka_a / angka_b:.2f}")
    print(f"Modulus     : {angka_a % angka_b}")
    print(f"Pangkat     : {angka_a ** angka_b}")

    # Operator perbandingan dan logika
    print("\nOperator Logika:")
    print(f"10 > 3 dan 10 != 3 : {angka_a > angka_b and angka_a != angka_b}")
    print(f"10 < 3 atau 10 > 3 : {angka_a < angka_b or angka_a > angka_b}")
    print(f"Tidak (10 > 3)     : {not (angka_a > angka_b)}")

    # Operator bitwise
    print("\nOperator Bitwise:")
    print(f"AND : {angka_a & angka_b}")
    print(f"OR  : {angka_a | angka_b}")
    print(f"XOR : {angka_a ^ angka_b}")
    print(f"NOT : {~angka_a}")
    print(f"Left Shift  : {angka_a << 1}")
    print(f"Right Shift : {angka_a >> 1}")

    # Casting tipe data
    print("\nType Casting:")
    teks_angka = "25"
    angka_integer = int(teks_angka)
    angka_float = float(angka_integer)

    print(f"String ke Integer : {angka_integer}")
    print(f"Integer ke Float  : {angka_float:.2f}")

    # Urutan operasi
    hasil_precedence = 10 + 5 * 2
    print(f"\nUrutan operasi 10 + 5 * 2 = {hasil_precedence}")

    # Presisi floating point
    hasil_float = 0.1 + 0.2
    print(f"Presisi float 0.1 + 0.2 = {hasil_float}")
    print(f"Setelah round = {round(hasil_float, 2)}")

    # Pemeriksaan kapasitas integer
    angka_besar = 2147483647
    print(f"\nInteger {angka_besar} termasuk rentang 32-bit: "
        f"{cek_kapasitas_integer(angka_besar)}")


# 12. VARIABEL DINAMIS

def demonstrasi_variabel_dinamis():
    print("\nVARIABEL DINAMIS")
    print("-" * 45)

    nama_variabel = input_teks("Masukkan nama variabel baru: ")
    nilai_variabel = input_teks("Masukkan isi variabel: ")

    variabel_dinamis[nama_variabel] = nilai_variabel

    print("\nVariabel berhasil dibuat saat program berjalan.")

    for nama, nilai in variabel_dinamis.items():
        print(f"{nama:<20} = {nilai}")


# 13. MENU UTAMA

def tampilkan_menu():
    print("\n" + "=" * 50)
    print("       SISTEM PENGELOLAAN NILAI MAHASISWA")
    print("=" * 50)
    print("1. Tambah Data Mahasiswa")
    print("2. Tampilkan Data Mahasiswa")
    print("3. Cari Mahasiswa")
    print("4. Urutkan Nilai")
    print("5. Rekapitulasi Nilai")
    print("6. Tampilkan Matriks Nilai")
    print("7. Keluar")
    print("=" * 50)


# 14. FUNGSI MAIN

def main():
    label = "MENU_UTAMA"

    while True:

        if label == "MENU_UTAMA":
            tampilkan_menu()

            pilihan = input_pilihan(
                "Masukkan pilihan (1-7): ",
                ["1", "2", "3", "4", "5", "6", "7"]
            )

            if pilihan == "1":
                label = "TAMBAH_DATA"

            elif pilihan == "2":
                label = "TAMPILKAN_DATA"

            elif pilihan == "3":
                label = "CARI_DATA"

            elif pilihan == "4":
                label = "URUTKAN_NILAI"

            elif pilihan == "5":
                label = "REKAPITULASI"

            elif pilihan == "6":
                label = "MATRIKS_NILAI"

            elif pilihan == "7":
                label = "SELESAI"

        elif label == "TAMBAH_DATA":
            input_mahasiswa()
            label = "MENU_UTAMA"

        elif label == "TAMPILKAN_DATA":
            tampilkan_data()
            label = "MENU_UTAMA"

        elif label == "CARI_DATA":
            cari_mahasiswa()
            label = "MENU_UTAMA"

        elif label == "URUTKAN_NILAI":
            urutkan_nilai()
            label = "MENU_UTAMA"

        elif label == "REKAPITULASI":
            tampilkan_rekap()
            label = "MENU_UTAMA"

        elif label == "MATRIKS_NILAI":
            tampilkan_matriks()
            label = "MENU_UTAMA"

        elif label == "SELESAI":
            print("\nTerima kasih telah menggunakan program.")
            break


if __name__ == "__main__":
    perbarui_nilai_akhir()
    main()
