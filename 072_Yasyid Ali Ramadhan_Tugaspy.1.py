
# ==================================================
# SISTEM PENGELOLAAN PENJUALAN TOKO
# Materi Pertemuan 10 - 15
# ==================================================

# Data barang
nama_barang = []
harga_barang = []
stok_barang = []

# Matriks penjualan untuk 3 bulan
penjualan = []

# Kapasitas maksimal barang
KAPASITAS = 50
JUMLAH_BULAN = 3


# ==================================================
# PERTEMUAN 10: TYPE CASTING
# ==================================================

def input_angka(pesan):
    while True:
        try:
            angka = int(input(pesan))
            if angka >= 0:
                return angka
            else:
                print("Angka tidak boleh negatif!")
        except ValueError:
            print("Masukkan angka yang benar!")


# ==================================================
# PERTEMUAN 11: VARIABEL DINAMIS
# ==================================================

def contoh_variabel_dinamis():
    data = 100
    print("Nilai awal:", data)

    data = "Sistem Penjualan Toko"
    print("Nilai setelah diubah:", data)


# ==================================================
# PERTEMUAN 12: ARRAY SATU DIMENSI
# ==================================================

def tambah_barang():
    if len(nama_barang) >= KAPASITAS:
        print("Kapasitas barang sudah penuh!")
        return

    nama = input("Masukkan nama barang: ").strip()

    if nama == "":
        print("Nama barang tidak boleh kosong!")
        return

    # Manipulasi teks menjadi kumpulan karakter
    karakter = list(nama)
    nama = "".join(karakter)

    harga = input_angka("Masukkan harga barang: Rp")
    stok = input_angka("Masukkan jumlah stok: ")

    nama_barang.append(karakter)
    harga_barang.append(harga)
    stok_barang.append(stok)

    # Membuat baris baru untuk matriks penjualan
    penjualan.append([0] * JUMLAH_BULAN)

    print("Barang berhasil ditambahkan!")


def tampilkan_barang():
    if len(nama_barang) == 0:
        print("Belum ada data barang!")
        return

    print("\n============== DAFTAR BARANG ==============")
    print(f"{'No':<5}{'Nama Barang':<20}{'Harga':<15}{'Stok':<10}")
    print("-" * 50)

    total_stok = 0

    for i in range(len(nama_barang)):
        nama = "".join(nama_barang[i])

        print(
            f"{i + 1:<5}"
            f"{nama:<20}"
            f"Rp{harga_barang[i]:<13}"
            f"{stok_barang[i]:<10}"
        )

        total_stok += stok_barang[i]

    print("-" * 50)
    print("Total seluruh stok:", total_stok)


# ==================================================
# PERTEMUAN 13: LINEAR SEARCH
# ==================================================

def cari_barang(nama_dicari):
    for i in range(len(nama_barang)):
        nama = "".join(nama_barang[i])

        if nama.lower() == nama_dicari.lower():
            return i

    return -1


def menu_cari_barang():
    if len(nama_barang) == 0:
        print("Belum ada data barang!")
        return

    nama = input("Masukkan nama barang yang dicari: ")

    hasil = cari_barang(nama)

    if hasil != -1:
        print("Barang ditemukan!")
        print("Nama  :", "".join(nama_barang[hasil]))
        print("Harga : Rp", harga_barang[hasil])
        print("Stok  :", stok_barang[hasil])
    else:
        print("Barang tidak ditemukan!")


# ==================================================
# PERTEMUAN 14: FUNGSI DAN RETURN VALUE
# ==================================================

def hitung_total(harga, jumlah):
    total = harga * jumlah
    return total


def menu_hitung_total():
    if len(nama_barang) == 0:
        print("Belum ada data barang!")
        return

    tampilkan_barang()

    nomor = input_angka("Pilih nomor barang: ")

    if nomor < 1 or nomor > len(nama_barang):
        print("Nomor barang tidak tersedia!")
        return

    indeks = nomor - 1
    jumlah = input_angka("Masukkan jumlah pembelian: ")

    if jumlah == 0:
        print("Jumlah pembelian harus lebih dari 0!")
        return

    if jumlah > stok_barang[indeks]:
        print("Stok barang tidak mencukupi!")
        return

    total = hitung_total(harga_barang[indeks], jumlah)

    # Mengurangi stok setelah pembelian
    stok_barang[indeks] -= jumlah

    print("Nama barang :", "".join(nama_barang[indeks]))
    print("Jumlah beli :", jumlah)
    print("Total harga : Rp", total)


# ==================================================
# PERTEMUAN 15: ARRAY DUA DIMENSI
# ==================================================

def input_penjualan():
    if len(nama_barang) == 0:
        print("Belum ada data barang!")
        return

    tampilkan_barang()

    nomor = input_angka("Pilih nomor barang: ")

    if nomor < 1 or nomor > len(nama_barang):
        print("Nomor barang tidak tersedia!")
        return

    print("\nPilih Bulan:")
    print("1. Januari")
    print("2. Februari")
    print("3. Maret")

    bulan = input_angka("Pilih bulan: ")

    if bulan < 1 or bulan > JUMLAH_BULAN:
        print("Pilihan bulan tidak tersedia!")
        return

    indeks = nomor - 1
    jumlah = input_angka("Masukkan jumlah penjualan: ")

    if jumlah == 0:
        print("Jumlah penjualan harus lebih dari 0!")
        return

    if jumlah > stok_barang[indeks]:
        print("Stok barang tidak mencukupi!")
        return

    penjualan[indeks][bulan - 1] += jumlah
    stok_barang[indeks] -= jumlah

    print("Data penjualan berhasil disimpan!")


def tampilkan_penjualan():
    if len(nama_barang) == 0:
        print("Belum ada data barang!")
        return

    bulan = ["Januari", "Februari", "Maret"]

    print("\n============= DATA PENJUALAN =============")
    print(f"{'Nama Barang':<20}", end="")

    for b in bulan:
        print(f"{b:<12}", end="")

    print()
    print("-" * 56)

    # Nested loop untuk menampilkan matriks
    for i in range(len(nama_barang)):
        print(f"{''.join(nama_barang[i]):<20}", end="")

        for j in range(JUMLAH_BULAN):
            print(f"{penjualan[i][j]:<12}", end="")

        print()


# ==================================================
# PROGRAM UTAMA
# ==================================================

def main():
    while True:
        print("\n========================================")
        print("       SISTEM PENGELOLAAN TOKO")
        print("========================================")
        print("1. Tambah Barang")
        print("2. Tampilkan Daftar Barang")
        print("3. Cari Barang")
        print("4. Hitung Total Pembelian")
        print("5. Input Penjualan Bulanan")
        print("6. Tampilkan Matriks Penjualan")
        print("7. Contoh Variabel Dinamis")
        print("0. Keluar")
        print("========================================")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_barang()

        elif pilihan == "2":
            tampilkan_barang()

        elif pilihan == "3":
            menu_cari_barang()

        elif pilihan == "4":
            menu_hitung_total()

        elif pilihan == "5":
            input_penjualan()

        elif pilihan == "6":
            tampilkan_penjualan()

        elif pilihan == "7":
            contoh_variabel_dinamis()

        elif pilihan == "0":
            print("Terima kasih telah menggunakan program!")
            break

        else:
            print("Pilihan tidak valid!")


# Menjalankan program
if __name__ == "__main__":
    main()
