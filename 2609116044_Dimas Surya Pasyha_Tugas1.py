# SISTEM PENDATAAN DAN PENGELOLAAN NILAI SISWA

# ================= KONSTANTA =================
MAKS_SISWA = 10
BATAS_LULUS = 70

# Flag status siswa (bitwise)
FLAG_AKTIF = 1          # biner 01
FLAG_LULUS = 1 << 1     # biner 10 (angka 1 digeser 1 bit ke kiri)

# ================= STRUKTUR DATA =================
# Indeks yang sama menunjuk ke siswa yang sama
daftar_nama = []        # list 1 dimensi
daftar_nis = []         # list 1 dimensi
matriks_nilai = []      # list 2 dimensi: [tugas, uts, uas]
daftar_akhir = []       # list 1 dimensi: nilai akhir
daftar_status = []      # list 1 dimensi: flag status


# ================= FUNGSI BANTUAN =================
def rapikan_teks(teks):
    # Menghapus spasi berlebih di awal, tengah, dan akhir
    return " ".join(teks.split())


def input_nilai(pesan):
    # Pola do-while: minta input dulu, baru periksa
    while True:
        teks = input(pesan)
        try:
            nilai = int(teks)           # casting eksplisit: str -> int
        except ValueError:
            print("  Input harus bilangan bulat!")
            continue                    # ulangi dari awal loop

        if nilai >= 0 and nilai <= 100:
            break                       # nilai valid, keluar loop
        print("  Nilai harus 0 sampai 100!")
    return nilai


def hitung_nilai_akhir(tugas, uts, uas):
    # int * float otomatis menjadi float (casting implisit)
    # Precedence: perkalian dikerjakan dulu, baru penjumlahan
    akhir = tugas * 0.3 + uts * 0.3 + uas * 0.4
    return round(akhir, 2)


def buat_status(aktif, nilai_akhir):
    status = 0                          # biner 00
    if aktif:
        status = status | FLAG_AKTIF    # menyalakan bit aktif
    if nilai_akhir >= BATAS_LULUS:
        status = status | FLAG_LULUS    # menyalakan bit lulus
    return status


def teks_status(status):
    # Operator & memeriksa apakah suatu bit menyala
    if status & FLAG_AKTIF:
        aktif = "Aktif"
    else:
        aktif = "Nonaktif"

    if status & FLAG_LULUS:
        lulus = "Lulus"
    else:
        lulus = "Belum Lulus"
    return aktif + ", " + lulus


# ================= LINEAR SEARCH =================
def linear_search(daftar, kunci, harus_sama):
    # Memeriksa data satu per satu dari awal sampai akhir
    hasil = []
    for i in range(len(daftar)):
        data = daftar[i].lower()
        if harus_sama and data == kunci.lower():
            hasil.append(i)
            break                       # NIS unik, pencarian berhenti
        elif not harus_sama and kunci.lower() in data:
            hasil.append(i)             # nama boleh cocok sebagian
    return hasil                        # list indeks yang ditemukan


# ================= 1. TAMBAH DATA =================
def tambah_siswa():
    if len(daftar_nama) >= MAKS_SISWA:
        print("Data penuh! Maksimal", MAKS_SISWA, "siswa.")
        return

    # Simulasi label dan goto memakai variabel "label"
    label = "INPUT_NAMA"
    while label != "SELESAI":
        if label == "INPUT_NAMA":
            nama = rapikan_teks(input("Nama siswa : ")).title()
            huruf = nama.replace(" ", "")
            if len(nama) < 3 or len(nama) > 25 or not huruf.isalpha():
                print("  Nama harus 3-25 karakter dan hanya huruf.")
            else:
                label = "INPUT_NIS"         # goto INPUT_NIS

        elif label == "INPUT_NIS":
            nis = input("NIS        : ").strip()
            if not nis.isdigit() or len(nis) < 4 or len(nis) > 10:
                print("  NIS harus 4-10 digit angka.")
            elif linear_search(daftar_nis, nis, True):
                print("  NIS sudah terdaftar.")
            else:
                label = "INPUT_NILAI"       # goto INPUT_NILAI

        elif label == "INPUT_NILAI":
            tugas = input_nilai("Nilai tugas: ")
            uts = input_nilai("Nilai UTS  : ")
            uas = input_nilai("Nilai UAS  : ")
            label = "INPUT_STATUS"          # goto INPUT_STATUS

        elif label == "INPUT_STATUS":
            jawab = input("Siswa aktif? (y/n): ").strip().lower()
            if jawab == "y" or jawab == "n":
                aktif = (jawab == "y")      # hasilnya True atau False
                label = "KONFIRMASI"        # goto KONFIRMASI
            else:
                print("  Ketik y atau n.")

        elif label == "KONFIRMASI":
            pilih = input("Simpan? (s=simpan, u=ulangi, b=batal): ")
            pilih = pilih.strip().lower()
            if pilih == "s":
                label = "SIMPAN"            # goto SIMPAN
            elif pilih == "u":
                label = "INPUT_NAMA"        # goto kembali ke awal
            elif pilih == "b":
                print("Data dibatalkan.")
                label = "SELESAI"
            else:
                print("  Pilihan tidak dikenal.")

        elif label == "SIMPAN":
            akhir = hitung_nilai_akhir(tugas, uts, uas)
            daftar_nama.append(nama)
            daftar_nis.append(nis)
            matriks_nilai.append([tugas, uts, uas])
            daftar_akhir.append(akhir)
            daftar_status.append(buat_status(aktif, akhir))
            print("Data berhasil disimpan. Nilai akhir:", akhir)
            print("Jumlah data:", str(len(daftar_nama)) + "/" + str(MAKS_SISWA))
            label = "SELESAI"


# ================= 2. TAMPILKAN DATA =================
def tampilkan_siswa(urutan):
    # urutan = daftar indeks siswa yang ingin ditampilkan
    garis = "-" * 78
    print(garis)
    print(f"{'No':<4}{'NIS':<12}{'Nama':<27}{'Akhir':<8}{'Status'}")
    print(garis)
    nomor = 1
    for i in urutan:
        print(f"{nomor:<4}{daftar_nis[i]:<12}{daftar_nama[i]:<27}"
            f"{daftar_akhir[i]:<8.2f}{teks_status(daftar_status[i])}")
        nomor += 1                      # nilai variabel berubah
    print(garis)


# ================= 3. CARI DATA =================
def cari_siswa():
    print("1. Cari berdasarkan NIS")
    print("2. Cari berdasarkan nama")
    pilih = input("Pilih (1/2): ").strip()
    if pilih != "1" and pilih != "2":
        print("Pilihan tidak valid.")
        return

    kunci = rapikan_teks(input("Kata kunci : "))
    if len(kunci) == 0:
        print("Kata kunci tidak boleh kosong.")
        return

    if pilih == "1":
        hasil = linear_search(daftar_nis, kunci, True)
    else:
        hasil = linear_search(daftar_nama, kunci, False)

    if len(hasil) == 0:
        print("Data tidak ditemukan.")
    else:
        print("Ditemukan", len(hasil), "data:")
        tampilkan_siswa(hasil)
        for i in hasil:
            tugas, uts, uas = matriks_nilai[i]
            print(f"{daftar_nama[i].upper()} -> Tugas: {tugas}, "
                f"UTS: {uts}, UAS: {uas}")


# ================= 4. PENGURUTAN =================
def bubble_sort(nilai):
    # Mengurutkan indeks dari nilai TERTINGGI ke terendah
    urutan = list(range(len(nilai)))    # contoh: [0, 1, 2]
    n = len(urutan)
    for i in range(n - 1):
        ada_tukar = False
        for j in range(n - 1 - i):
            # Bandingkan dua data yang bersebelahan
            if nilai[urutan[j]] < nilai[urutan[j + 1]]:
                urutan[j], urutan[j + 1] = urutan[j + 1], urutan[j]
                ada_tukar = True
        if not ada_tukar:
            break                       # data sudah terurut
    return urutan


def selection_sort(nilai):
    # Mengurutkan indeks dari nilai TERTINGGI ke terendah
    urutan = list(range(len(nilai)))
    n = len(urutan)
    for i in range(n - 1):
        terbesar = i
        for j in range(i + 1, n):
            if nilai[urutan[j]] > nilai[urutan[terbesar]]:
                terbesar = j            # posisi nilai terbesar berubah
        urutan[i], urutan[terbesar] = urutan[terbesar], urutan[i]
    return urutan


def menu_urutkan():
    print("1. Bubble Sort")
    print("2. Selection Sort")
    pilih = input("Pilih (1/2): ").strip()
    if pilih == "1":
        hasil = bubble_sort(daftar_akhir)
        print("\nHasil Bubble Sort (tertinggi ke terendah)")
    elif pilih == "2":
        hasil = selection_sort(daftar_akhir)
        print("\nHasil Selection Sort (tertinggi ke terendah)")
    else:
        print("Pilihan tidak valid.")
        return
    tampilkan_siswa(hasil)


# ================= 5. MATRIKS NILAI =================
def tampilkan_matriks(matriks):
    print(f"{'Nama':<27}{'Tugas':>7}{'UTS':>7}{'UAS':>7}")
    print("-" * 48)
    for baris in range(len(matriks)):           # loop luar: siswa
        print(f"{daftar_nama[baris]:<27}", end="")
        for kolom in range(len(matriks[baris])):    # loop dalam: nilai
            print(f"{matriks[baris][kolom]:>7}", end="")
        print()                                 # pindah baris
    print("-" * 48)


# ================= 6. RATA-RATA =================
def hitung_total(data, n):
    # Rekursi: menjumlahkan n data pertama
    if n == 0:                                  # base case
        return 0
    return data[n - 1] + hitung_total(data, n - 1)


def hitung_rata_rata(data):
    if len(data) == 0:                          # cegah pembagian nol
        return 0
    return round(hitung_total(data, len(data)) / len(data), 2)


def menu_rata_rata():
    nama_kolom = ["Tugas", "UTS", "UAS"]
    for kolom in range(len(nama_kolom)):
        nilai_kolom = []
        for baris in matriks_nilai:
            nilai_kolom.append(baris[kolom])
        print(f"Rata-rata {nama_kolom[kolom]:<6}: "
              f"{hitung_rata_rata(nilai_kolom):.2f}")
    print(f"Rata-rata Akhir : {hitung_rata_rata(daftar_akhir):.2f}")

    jumlah_lulus = 0
    for status in daftar_status:
        if status & FLAG_LULUS:
            jumlah_lulus += 1
    print("Jumlah lulus    :", jumlah_lulus, "dari", len(daftar_status))


# ================= PROGRAM UTAMA =================
def tampilkan_menu():
    print("\n" + "=" * 40)
    print("SISTEM NILAI SISWA".center(40))
    print("=" * 40)
    print("1. Tambah data siswa")
    print("2. Tampilkan seluruh data siswa")
    print("3. Cari data siswa")
    print("4. Urutkan data berdasarkan nilai")
    print("5. Tampilkan matriks nilai siswa")
    print("6. Hitung rata-rata nilai")
    print("7. Keluar")
    print("=" * 40)


def main():
    berjalan = True
    while berjalan:                             # while loop menu utama
        tampilkan_menu()
        pilihan = input("Pilih menu (1-7): ").strip()

        if pilihan == "1":
            tambah_siswa()
        elif pilihan == "7":
            print("Terima kasih. Program selesai.")
            berjalan = False
        elif pilihan not in ["2", "3", "4", "5", "6"]:
            print("Menu tidak valid. Masukkan angka 1-7.")
        elif len(daftar_nama) == 0:
            print("Belum ada data. Pilih menu 1 terlebih dahulu.")
        elif pilihan == "2":
            tampilkan_siswa(range(len(daftar_nama)))
        elif pilihan == "3":
            cari_siswa()
        elif pilihan == "4":
            menu_urutkan()
        elif pilihan == "5":
            tampilkan_matriks(matriks_nilai)
        elif pilihan == "6":
            menu_rata_rata()


if __name__ == "__main__":
    main()