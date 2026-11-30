# ==========================================================
# MINILIBRARY - APLIKASI PENGELOLAAN PERPUSTAKAAN MINI
# Bahasa : Python
# ==========================================================

# ---------------- DATA BUKU (ARRAY 1 DIMENSI) ----------------

id_buku = [101, 102, 103, 104, 105]

nama_buku = [
    "Laskar Pelangi",
    "Bumi",
    "Laut",
    "Pemrograman Python",
    "Negeri 5 Menara"
]

kategori = [
    "Novel",
    "Fantasi",
    "Novel",
    "Teknologi",
    "Novel"
]

stok = [5, 3, 4, 8, 6]

# Matriks transaksi:
# Kolom 0 = total peminjaman
# Kolom 1 = total pengembalian

transaksi = [
    [0, 0],
    [0, 0],
    [0, 0],
    [0, 0],
    [0, 0]
]

# ---------------- KONSTANTA PROGRAM ----------------

BATAS_STOK = 1000
FLAG_AKTIF = 1
FLAG_TERSEDIA = 2

# Variabel dinamis (demonstrasi perubahan tipe data)
variabel_dinamis = 10
variabel_dinamis = "MiniLibrary"


# ==========================================================
# FUNGSI INPUT
# ==========================================================

def input_integer(pesan):
    while True:
        try:
            angka = int(input(pesan))
            return angka
        except ValueError:
            print("Input harus berupa angka bulat!")


def input_float(pesan):
    while True:
        try:
            angka = float(input(pesan))
            return angka
        except ValueError:
            print("Input harus berupa angka!")


def input_teks(pesan):
    while True:
        teks = input(pesan).strip()

        # Manipulasi string / char array
        karakter = list(teks)

        if len(karakter) > 0:
            return teks
        else:
            print("Input tidak boleh kosong!")


# ==========================================================
# FUNGSI MENU
# ==========================================================

def tampilkan_menu():
    print("\n" + "=" * 45)
    print("           MINI LIBRARY SYSTEM")
    print("=" * 45)
    print("1. Tambah Buku")
    print("2. Tampilkan Daftar Buku")
    print("3. Cari Buku (Linear Search)")
    print("4. Urutkan Buku (Bubble Sort)")
    print("5. Urutkan Stok (Selection Sort)")
    print("6. Peminjaman Buku")
    print("7. Pengembalian Buku")
    print("8. Rekap Transaksi")
    print("9. Hitung Total Stok (Rekursif)")
    print("10. Statistik Perpustakaan")
    print("0. Keluar")
    print("=" * 45)


# ==========================================================
# FUNGSI TAMBAH BUKU
# ==========================================================

def tambah_buku():
    print("\n--- TAMBAH BUKU ---")

    id_baru = input_integer("Masukkan ID buku: ")

    # Pengecekan ID duplikat
    for i in range(len(id_buku)):
        if id_buku[i] == id_baru:
            print("ID buku sudah digunakan!")
            return

    nama_baru = input_teks("Masukkan nama buku: ")
    kategori_baru = input_teks("Masukkan kategori buku: ")
    stok_baru = input_integer("Masukkan jumlah stok: ")

    # Validasi batas stok
    if stok_baru < 0 or stok_baru > BATAS_STOK:
        print("Stok harus antara 0 sampai", BATAS_STOK)
        return

    id_buku.append(id_baru)
    nama_buku.append(nama_baru)
    kategori.append(kategori_baru)
    stok.append(stok_baru)

    # Menambah baris baru pada matriks transaksi
    transaksi.append([0, 0])

    print("Buku berhasil ditambahkan!")


# ==========================================================
# FUNGSI TAMPILKAN BUKU
# ==========================================================

def tampilkan_buku():
    print("\n--- DAFTAR BUKU ---")

    if len(id_buku) == 0:
        print("Belum ada data buku.")
        return

    print("-" * 75)
    print("{:<8} {:<30} {:<18} {:>8}".format(
        "ID", "Nama Buku", "Kategori", "Stok"
    ))
    print("-" * 75)

    for i in range(len(id_buku)):
        print("{:<8} {:<30} {:<18} {:>8}".format(
            id_buku[i],
            nama_buku[i],
            kategori[i],
            stok[i]
        ))

    print("-" * 75)


# ==========================================================
# LINEAR SEARCH
# ==========================================================

def cari_buku_linear(id_dicari):
    for i in range(len(id_buku)):
        if id_buku[i] == id_dicari:
            return i

    return -1


def cari_buku():
    print("\n--- PENCARIAN BUKU ---")

    id_dicari = input_integer("Masukkan ID buku: ")

    hasil = cari_buku_linear(id_dicari)

    if hasil != -1:
        print("\nBuku ditemukan!")
        print("ID       :", id_buku[hasil])
        print("Nama     :", nama_buku[hasil])
        print("Kategori :", kategori[hasil])
        print("Stok    :", stok[hasil])
    else:
        print("Buku tidak ditemukan.")


# ==========================================================
# BUBBLE SORT (BERDASARKAN NAMA)
# ==========================================================

def bubble_sort():
    print("\n--- BUBBLE SORT BERDASARKAN NAMA ---")

    n = len(nama_buku)

    for i in range(n - 1):
        for j in range(n - 1 - i):

            if nama_buku[j].lower() > nama_buku[j + 1].lower():

                # Tukar ID
                id_buku[j], id_buku[j + 1] = (
                    id_buku[j + 1], id_buku[j]
                )

                # Tukar nama
                nama_buku[j], nama_buku[j + 1] = (
                    nama_buku[j + 1], nama_buku[j]
                )

                # Tukar kategori
                kategori[j], kategori[j + 1] = (
                    kategori[j + 1], kategori[j]
                )

                # Tukar stok
                stok[j], stok[j + 1] = (
                    stok[j + 1], stok[j]
                )

                # Tukar matriks transaksi
                transaksi[j], transaksi[j + 1] = (
                    transaksi[j + 1], transaksi[j]
                )

    print("Buku berhasil diurutkan berdasarkan nama (A-Z).")
    tampilkan_buku()


# ==========================================================
# SELECTION SORT (BERDASARKAN STOK)
# ==========================================================

def selection_sort():
    print("\n--- SELECTION SORT BERDASARKAN STOK ---")

    n = len(stok)

    for i in range(n):
        indeks_minimum = i

        for j in range(i + 1, n):
            if stok[j] < stok[indeks_minimum]:
                indeks_minimum = j

        # Menukar data jika indeks minimum berbeda
        if indeks_minimum != i:

            id_buku[i], id_buku[indeks_minimum] = (
                id_buku[indeks_minimum], id_buku[i]
            )

            nama_buku[i], nama_buku[indeks_minimum] = (
                nama_buku[indeks_minimum], nama_buku[i]
            )

            kategori[i], kategori[indeks_minimum] = (
                kategori[indeks_minimum], kategori[i]
            )

            stok[i], stok[indeks_minimum] = (
                stok[indeks_minimum], stok[i]
            )

            transaksi[i], transaksi[indeks_minimum] = (
                transaksi[indeks_minimum], transaksi[i]
            )

    print("Buku berhasil diurutkan berdasarkan stok (terkecil).")
    tampilkan_buku()


# ==========================================================
# PEMINJAMAN BUKU
# ==========================================================

def pinjam_buku():
    print("\n--- PEMINJAMAN BUKU ---")

    id_dicari = input_integer("Masukkan ID buku: ")
    indeks = cari_buku_linear(id_dicari)

    if indeks == -1:
        print("Buku tidak ditemukan.")
        return

    print("Nama buku :", nama_buku[indeks])
    print("Stok tersedia :", stok[indeks])

    jumlah = input_integer("Jumlah yang ingin dipinjam: ")

    if jumlah <= 0:
        print("Jumlah peminjaman harus lebih dari 0.")
    elif jumlah > stok[indeks]:
        print("Stok tidak mencukupi.")
    else:
        stok[indeks] -= jumlah
        transaksi[indeks][0] += jumlah

        print("Peminjaman berhasil!")
        print("Sisa stok :", stok[indeks])


# ==========================================================
# PENGEMBALIAN BUKU
# ==========================================================

def kembalikan_buku():
    print("\n--- PENGEMBALIAN BUKU ---")

    id_dicari = input_integer("Masukkan ID buku: ")
    indeks = cari_buku_linear(id_dicari)

    if indeks == -1:
        print("Buku tidak ditemukan.")
        return

    jumlah_dipinjam = transaksi[indeks][0]
    jumlah_dikembalikan = transaksi[indeks][1]

    # Menghitung buku yang masih dipinjam
    masih_dipinjam = jumlah_dipinjam - jumlah_dikembalikan

    print("Nama buku :", nama_buku[indeks])
    print("Buku yang masih dipinjam :", masih_dipinjam)

    jumlah = input_integer("Jumlah yang dikembalikan: ")

    if jumlah <= 0:
        print("Jumlah pengembalian harus lebih dari 0.")
    elif jumlah > masih_dipinjam:
        print("Jumlah melebihi buku yang sedang dipinjam.")
    elif stok[indeks] + jumlah > BATAS_STOK:
        print("Stok melebihi batas kapasitas.")
    else:
        stok[indeks] += jumlah
        transaksi[indeks][1] += jumlah

        print("Pengembalian berhasil!")
        print("Stok sekarang :", stok[indeks])

# ==========================================================
# REKAP TRANSAKSI (ARRAY 2 DIMENSI / MATRIKS)
# ==========================================================

def tampilkan_rekap():
    print("\n--- REKAP TRANSAKSI ---")

    if len(id_buku) == 0:
        print("Belum ada data buku.")
        return

    print("-" * 70)
    print("{:<8} {:<28} {:>12} {:>12}".format(
        "ID", "Nama Buku", "Dipinjam", "Kembali"
    ))
    print("-" * 70)

    # Nested loop untuk menampilkan matriks transaksi
    for i in range(len(transaksi)):
        print("{:<8} {:<28}".format(
            id_buku[i], nama_buku[i]
        ), end="")

        for j in range(2):
            print("{:>12}".format(transaksi[i][j]), end="")

        print()

    print("-" * 70)
    print("Kolom matriks: [Total Pinjam, Total Kembali]")


# ==========================================================
# FUNGSI REKURSIF MENGHITUNG TOTAL STOK
# ==========================================================

def hitung_total_rekursif(indeks):
    # BASE CASE
    if indeks == len(stok):
        return 0

    # RECURSIVE CASE
    return stok[indeks] + hitung_total_rekursif(indeks + 1)


def menu_total_stok():
    print("\n--- TOTAL STOK BUKU ---")

    total = hitung_total_rekursif(0)

    print("Total seluruh stok buku :", total)


# ==========================================================
# STATISTIK PERPUSTAKAAN
# ==========================================================

def statistik_perpustakaan():
    print("\n--- STATISTIK PERPUSTAKAAN ---")

    total_buku = hitung_total_rekursif(0)
    jumlah_jenis = len(id_buku)

    total_pinjam = 0
    total_kembali = 0

    for i in range(len(transaksi)):
        total_pinjam += transaksi[i][0]
        total_kembali += transaksi[i][1]

    # Type casting eksplisit ke float
    if jumlah_jenis > 0:
        rata_stok = float(total_buku) / jumlah_jenis
    else:
        rata_stok = 0.0

    # Demonstrasi flag bitwise
    status = FLAG_AKTIF

    if total_buku > 0:
        status = status | FLAG_TERSEDIA

    print("Jumlah jenis buku      :", jumlah_jenis)
    print("Total stok buku       :", total_buku)
    print("Total peminjaman     :", total_pinjam)
    print("Total pengembalian   :", total_kembali)
    print("Rata-rata stok       : {:.2f}".format(rata_stok))

    print("\n--- STATUS FLAG ---")
    print("Nilai flag :", status)

    # Bitwise AND untuk mengecek status
    if status & FLAG_AKTIF:
        print("Perpustakaan aktif.")

    if status & FLAG_TERSEDIA:
        print("Terdapat stok buku tersedia.")
    else:
        print("Tidak ada stok buku.")

    # Demonstrasi operator precedence
    if jumlah_jenis > 0 and total_buku >= 0:
        print("Data statistik valid.")


# ==========================================================
# DEMONSTRASI DYNAMIC VARIABLE
# ==========================================================

def demo_variabel_dinamis():
    print("\n--- DEMONSTRASI VARIABEL DINAMIS ---")

    data = 100
    print("Nilai :", data)
    print("Tipe  :", type(data))

    data = "MiniLibrary"
    print("Nilai :", data)
    print("Tipe  :", type(data))

    data = 12.5
    print("Nilai :", data)
    print("Tipe  :", type(data))


# ==========================================================
# SIMULASI ALUR LABEL (PENGGANTI GOTO)
# ==========================================================

def kembali_ke_menu():
    # Label tujuan simulasi
    return "MENU_UTAMA"


# ==========================================================
# PROGRAM UTAMA
# ==========================================================

def main():

    # Demonstrasi variabel dinamis
    demo_variabel_dinamis()

    # Label awal program
    label_program = "MENU_UTAMA"

    # WHILE LOOP sebagai menu utama
    while label_program == "MENU_UTAMA":

        tampilkan_menu()
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_buku()

        elif pilihan == "2":
            tampilkan_buku()

        elif pilihan == "3":
            cari_buku()

        elif pilihan == "4":
            bubble_sort()

        elif pilihan == "5":
            selection_sort()

        elif pilihan == "6":
            pinjam_buku()

        elif pilihan == "7":
            kembalikan_buku()

        elif pilihan == "8":
            tampilkan_rekap()

        elif pilihan == "9":
            menu_total_stok()

        elif pilihan == "10":
            statistik_perpustakaan()

        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan MiniLibrary!")
            label_program = "SELESAI"

        else:
            print("Pilihan tidak valid!")

        # Simulasi goto terkendali:
        # kembali ke label MENU_UTAMA setelah fitur selesai
        if label_program != "SELESAI":
            label_program = kembali_ke_menu()

    print("Program selesai.")


# ==========================================================
# EKSEKUSI PROGRAM
# ==========================================================

main()