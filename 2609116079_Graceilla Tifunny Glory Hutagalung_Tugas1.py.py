# ==========================================================
# UAS DASAR PEMROGRAMAN
# NIM        : 2609116079
# NAMA       : Graceilla Tifunny Glory Hutagalung
# Studi Kasus: Sistem Pengelolaan Inventaris Barang
# ==========================================================

# MODUL 12 : ARRAY SATU DIMENSI (daftar kategori barang)
kategori_barang = ["ATK", "PERALATAN", "LAINNYA"]

# MODUL 15 : ARRAY MULTIDIMENSI / MATRIKS 2D
# [Kode, NamaBarang, Jumlah, Harga, StatusFlag, IndexKategori]
data_inventaris = [
    [1, "Kertas A4", 50, 45000.00, 0, 0],
    [2, "Pulpen Hitam", 120, 3500.00, 0, 0],
    [3, "Stapler Besar", 15, 85000.00, 1, 1],
    [4, "Penggaris 30cm", 35, 12000.00, 2, 0],
    [5, "Penghapus Putih", 200, 2500.00, 0, 0]
]

# MODUL 15 : FUNGSI REKURSIF DENGAN BASE CASE YANG JELAS
def hitung_total_nilai_rekursif(matriks, indeks):
    # BASE CASE
    if indeks >= len(matriks):
        return 0.0
    jumlah_barang = matriks[indeks][2]
    harga_barang = matriks[indeks][3]
    nilai_satu_baris = jumlah_barang * harga_barang
    return nilai_satu_baris + hitung_total_nilai_rekursif(matriks, indeks + 1)

# MODUL 13 : LINEAR SEARCH
def linear_search_data(matriks, kata_kunci):
    for i in range(len(matriks)):
        nama = matriks[i][1].lower()
        if kata_kunci.lower() in nama:
            return i
    return -1

# MODUL 13 : BUBBLE SORT
def bubble_sort_berdasarkan_nama(matriks):
    panjang_data = len(matriks)
    for i in range(panjang_data - 1):
        ada_tukar = False
        for j in range(panjang_data - i - 1):
            if matriks[j][1] > matriks[j + 1][1]:
                matriks[j], matriks[j + 1] = matriks[j + 1], matriks[j]
                ada_tukar = True
        if not ada_tukar:
            break
    return matriks

# MODUL 13 : SELECTION SORT
def selection_sort_berdasarkan_harga(matriks):
    panjang_data = len(matriks)
    for i in range(panjang_data - 1):
        indeks_minimum = i
        for j in range(i + 1, panjang_data):
            if matriks[j][3] < matriks[indeks_minimum][3]:
                indeks_minimum = j
        matriks[i], matriks[indeks_minimum] = matriks[indeks_minimum], matriks[i]
    return matriks

# MODUL 9 : NESTED LOOP
# MODUL 12 : FORMAT I/O LANJUTAN
def cetak_tabel_inventaris(matriks):
    print("\n" + "=" * 95)
    print(f"{'KODE':<6} | {'NAMA BARANG':<20} | {'JUMLAH':<8} | {'HARGA SATUAN':<15} | {'STATUS':<15} | {'KATEGORI'}")
    print("=" * 95)
    for baris in range(len(matriks)):
        for kolom in range(len(matriks[baris])):
            pass
        status_flag = matriks[baris][4]
        # MODUL 10 : OPERASI BITWISE
        if status_flag & 1:
            status_teks = "BARANG RUSAK"
        elif status_flag & 2:
            status_teks = "STOK HABIS"
        else:
            status_teks = "BARANG TERSEDIA"
        index_kat = matriks[baris][5]
        nama_kategori = kategori_barang[index_kat]
        print(f"{matriks[baris][0]:<6} | {matriks[baris][1]:<20} | {matriks[baris][2]:<8} | Rp {matriks[baris][3]:<13,.2f} | {status_teks:<15} | {nama_kategori}")
    print("=" * 95)

# MODUL 10 : CEK BATAS OVERFLOW + TYPE CASTING
def cek_batas_stok(jumlah_input):
    MAKS_STOK = 32767
    jumlah_simpan = int(jumlah_input)
    if jumlah_simpan > MAKS_STOK:
        print(f"PERINGATAN !! Nilai melebihi batas maksimal stok ({MAKS_STOK})")
        return False
    return True

# MODUL 12 : MANIPULASI STRING
def ubah_nama_barang_ke_besar(teks):
    return teks.upper()

# MODUL 11 : SIMULASI GOTO (keluar nested loop saat error kritis)
def cek_data_kritis(matriks):
    keluar_semua_loop = False
    for i in range(len(matriks)):
        for j in range(len(matriks[i])):
            if matriks[i][3] < 0:
                print(f"DATA KRITIS DITEMUKAN di baris {i}! Harga negatif!")
                keluar_semua_loop = True
                break
        if keluar_semua_loop:
            break
    print("Pengecekan data selesai")
    return keluar_semua_loop

# MODUL 14 : MAIN PROGRAM
def main():
    print("=" * 55)
    print("     SISTEM INVENTARIS BARANG SEKOLAH")
    print("=" * 55)
    # MODUL 9 : SIMULASI DO WHILE
    while True:
        print("\n========== DAFTAR MENU PROGRAM ==========")
        print("1. Menampilkan Semua Data Inventaris (Modul 9 + Modul 12 + Modul15)")
        print("2. Mencari Data Barang (Linear Search) (Modul 13)")
        print("3. Urutkan Data Berdasarkan Nama (Bubble Sort) (Modul 13)")
        print("4. Urutkan Data Berdasarkan Harga (Selection Sort) (Modul 13)")
        print("5. Hitung Total Nilai Keseluruhan Stok (Rekursif) (Modul 15)")
        print("6. Cek Data Kritis (Simulasi Goto Keluar Nested Loop) (Modul 11)")
        print("7. Ubah Nama Barang Menjadi Huruf Kapital (Manipulasi String + Type Casting) (Modul 10 + Modul 12)")
        print("9. Keluar Dari Program")

        try:
            pilihan_menu = int(input("\nMasukkan nomor pilihan menu anda : "))
        except ValueError:
            print("Input harus berupa angka saja !!")
            continue

        if pilihan_menu == 1:
            cetak_tabel_inventaris(data_inventaris)

        elif pilihan_menu == 2:
            kata_cari = input("Masukkan nama barang yang ingin dicari : ")
            hasil_cari = linear_search_data(data_inventaris, kata_cari)
            if hasil_cari != -1:
                print(f"Barang berhasil ditemukan pada indeks ke : {hasil_cari}")
                cetak_tabel_inventaris([data_inventaris[hasil_cari]])
            else:
                print("Barang yang anda cari TIDAK ADA di dalam daftar inventaris")

        elif pilihan_menu == 3:
            bubble_sort_berdasarkan_nama(data_inventaris)
            print("\n Data sudah diurutkan berdasarkan nama barang !")
            cetak_tabel_inventaris(data_inventaris)

        elif pilihan_menu == 4:
            selection_sort_berdasarkan_harga(data_inventaris)
            print("\n Data sudah diurutkan berdasarkan harga barang !")
            cetak_tabel_inventaris(data_inventaris)

        elif pilihan_menu == 5:
            total_nilai = hitung_total_nilai_rekursif(data_inventaris, 0)
            print(f"\n TOTAL NILAI SELURUH INVENTARIS = Rp {total_nilai:,.2f}")

        elif pilihan_menu == 6:
            cek_data_kritis(data_inventaris)

        elif pilihan_menu ==7:
            nama_input = input("Masukkan nama barang : ")
            hasil_ubah = ubah_nama_barang_ke_besar(nama_input)
            print(f"Hasil ubah nama menjadi kapital : {hasil_ubah}")

        elif pilihan_menu == 9:
            print("\n Terima Kasih Sudah Menggunakan Program Inventaris !")
            break

        else:
            print("Nomor menu yang anda pilih tidak tersedia !")


if __name__ == "__main__":
    main()