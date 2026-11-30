data_barang = [
    ["B001", "Beras", 75000, 20],
    ["B002", "Minyak Goreng", 18000, 15],
    ["B003", "Gula", 17000, 25],
    ["B004", "Tepung", 12000, 10],
    ["B005", "Telur", 28000, 30]
]

def menu_utama():
    print("\n========================================")
    print("       SISTEM MANAJEMEN STOK BARANG")
    print("========================================")
    print("1. Kelola Barang")
    print("2. Cari Barang")
    print("3. Urutkan Barang Berdasarkan Stok")
    print("4. Hitung Total Stok")
    print("0. Keluar")
    print("========================================")

def menu_kelola():
    print("\n========================================")
    print("             KELOLA BARANG")
    print("========================================")
    print("1. Tambah Barang")
    print("2. Tampilkan Semua Barang")
    print("3. Ubah Data Barang")
    print("4. Hapus Barang")
    print("0. Kembali")
    print("========================================")

def input_angka(pesan, tipe):
    while True:
        try:
            angka = tipe(input(pesan))
            if angka < 0:
                print("Angka tidak boleh negatif.")
            else:
                return angka
        except ValueError:
            print("Input harus berupa angka. Silakan coba lagi.")

def tambah_barang():
    print("\n=== TAMBAH BARANG ===")
    while True:
        kode = input("Masukkan kode barang: ").upper().strip()
        if kode == "":
            print("Kode barang tidak boleh kosong.")
            continue
        kode_ada = False
        for barang in data_barang:
            if barang[0] == kode:
                kode_ada = True
                break
        if kode_ada:
            print("Kode barang sudah digunakan.")
        else:
            break
    while True:
        nama = input("Masukkan nama barang: ").strip()
        if nama == "":
            print("Nama barang tidak boleh kosong.")
        else:
            break
    harga = input_angka("Masukkan harga barang: ", int)
    stok = input_angka("Masukkan jumlah stok: ", int)
    barang_baru = [kode, nama, harga, stok]
    data_barang.append(barang_baru)
    print("Barang berhasil ditambahkan.")

def tampilkan_barang():
    print("\n=== DAFTAR BARANG ===")
    if len(data_barang) == 0:
        print("Belum ada barang.")
        return
    print("-" * 65)
    print(f"{'KODE':<10}{'NAMA':<20}{'HARGA':<18}{'STOK':<10}")
    print("-" * 65)
    for barang in data_barang:
        print(
            f"{barang[0]:<10}"
            f"{barang[1]:<20}"
            f"{barang[2]:<18}"
            f"{barang[3]:<10}"
        )
    print("-" * 65)

def ubah_barang():
    print("\n=== UBAH DATA BARANG ===")
    kode = input("Masukkan kode barang: ").upper().strip()
    for i in range(len(data_barang)):
        if data_barang[i][0] == kode:
            print("Barang ditemukan.")
            print("Nama lama :", data_barang[i][1])
            print("Harga lama:", data_barang[i][2])
            print("Stok lama :", data_barang[i][3])
            while True:
                nama = input("Masukkan nama baru: ").strip()
                if nama == "":
                    print("Nama tidak boleh kosong.")
                else:
                    break
            harga = input_angka("Masukkan harga baru: ", int)
            stok = input_angka("Masukkan stok baru: ", int)
            data_barang[i] = [kode, nama, harga, stok]
            print("Data barang berhasil diubah.")
            return
    print("Barang tidak ditemukan.")

def hapus_barang():
    print("\n=== HAPUS BARANG ===")
    kode = input("Masukkan kode barang: ").upper().strip()
    for barang in data_barang:
        if barang[0] == kode:
            data_barang.remove(barang)
            print("Barang berhasil dihapus.")
            return
    print("Barang tidak ditemukan.")

def cari_barang():
    print("\n=== CARI BARANG ===")
    keyword = input("Masukkan kode atau nama barang: ").lower().strip()
    if keyword == "":
        print("Kata pencarian tidak boleh kosong.")
        return
    ditemukan = False
    for barang in data_barang:
        if keyword == barang[0].lower() or keyword in barang[1].lower():
            print("\nBarang ditemukan!")
            print("Kode  :", barang[0])
            print("Nama  :", barang[1])
            print("Harga :", barang[2])
            print("Stok  :", barang[3])
            ditemukan = True
    if not ditemukan:
        print("Barang tidak ditemukan.")

def urutkan_barang():
    print("\n=== URUTKAN BARANG BERDASARKAN STOK ===")
    if len(data_barang) == 0:
        print("Belum ada barang untuk diurutkan.")
        return
    print("1. Stok terkecil ke terbesar (Ascending)")
    print("2. Stok terbesar ke terkecil (Descending)")
    pilihan = input("Pilih arah pengurutan: ")
    if pilihan == "1":
        ascending = True
    elif pilihan == "2":
        ascending = False
    else:
        print("Pilihan tidak tersedia.")
        return
    n = len(data_barang)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if ascending:
                kondisi = data_barang[j][3] > data_barang[j + 1][3]
            else:
                kondisi = data_barang[j][3] < data_barang[j + 1][3]
            if kondisi:
                data_barang[j], data_barang[j + 1] = data_barang[j + 1], data_barang[j]
    print("\nBarang berhasil diurutkan berdasarkan stok.")
    tampilkan_barang()

def hitung_total_stok(data, index=0):
    if index == len(data):
        return 0
    return data[index][3] + hitung_total_stok(data, index + 1)

def tampilkan_total_stok():
    total = hitung_total_stok(data_barang)
    print("\n=== TOTAL STOK BARANG ===")
    print("Jumlah jenis barang :", len(data_barang))
    print("Total seluruh stok :", total)

def kelola_barang():
    while True:
        menu_kelola()
        pilihan = input("Pilih menu: ")
        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            tampilkan_barang()
        elif pilihan == "3":
            ubah_barang()
        elif pilihan == "4":
            hapus_barang()
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak tersedia. Silakan coba lagi.")

def main():
    while True:
        menu_utama()
        pilihan = input("Pilih menu: ")
        if pilihan == "1":
            kelola_barang()
        elif pilihan == "2":
            cari_barang()
        elif pilihan == "3":
            urutkan_barang()
        elif pilihan == "4":
            tampilkan_total_stok()
        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan program.")
            break
        else:
            print("Pilihan tidak tersedia. Silakan coba lagi.")

while True:
    try:
        main()
        break
    except KeyboardInterrupt:
        print("\nProgram dihentikan oleh pengguna.")
        break
    except Exception as error:
        print("Terjadi kesalahan:", error)