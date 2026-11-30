MAKS_DATA = 50
MAKS_HURUF = 20
MAKS_STOK = 255
MAKS_HARGA = 2147483647
LIMITED = 1
BERWARNA = 2
TTD = 4

daftar_artis = ["Oklou", "Ariana Grande", "Slowdive",
                "Dua Lipa", "Arca"]
daftar_album = ["Galore", "Sweetener", "Souvlaki",
                "Future Nostalgia", "XXXXX"]

matriks = [
    [2025, 12, 650000, 0],
    [2018, 3, 850000, TTD],
    [1991, 7, 520000, 0],
    [2020, 0, 575000, BERWARNA],
    [2026, 5, 600000, LIMITED | BERWARNA],
]

def input_angka(pesan, minimum, maksimum):
    """Meminta angka sampai input benar."""
    while True:
        teks = input(pesan).strip()
        if not teks.isdecimal():
            print("Input harus berupa angka!")
            continue
        angka = int(teks)
        if angka < minimum or angka > maksimum:
            print(f"Angka harus {minimum} sampai {maksimum}!")
            continue
        return angka

def input_teks(pesan):
    """Meminta teks yang tidak kosong dan tidak terlalu panjang."""
    while True:
        teks = input(pesan).strip()
        if teks == "":
            print("Teks tidak boleh kosong!")
        elif len(teks) > MAKS_HURUF:
            print(f"Maksimal {MAKS_HURUF} huruf!")
        else:
            return teks

def nama_fitur(fitur):
    """Mengubah angka fitur menjadi tulisan."""
    hasil = ""
    if fitur & LIMITED:
        hasil += "Limited "
    if fitur & BERWARNA:
        hasil += "Warna "
    if fitur & TTD:
        hasil += "TTD "
    if hasil == "":
        hasil = "-"
    return hasil

def cetak_judul_tabel():
    print("-" * 94)
    print(f"{'No':<4}{'Artis':<22}{'Album':<22}{'Tahun':<7}"
        f"{'Stok':<6}{'Harga':<13}{'Fitur'}")
    print("-" * 94)

def cetak_baris(i):
    tahun, stok, harga, fitur = matriks[i]
    print(f"{i + 1:<4}{daftar_artis[i]:<22}{daftar_album[i]:<22}"
        f"{tahun:<7}{stok:<6}{harga:<13}{nama_fitur(fitur)}")

def tampilkan_data():
    if len(daftar_artis) == 0:
        print("Data masih kosong.")
        return
    cetak_judul_tabel()
    for i in range(len(daftar_artis)):
        cetak_baris(i)
    print("-" * 94)

def pilih_nomor():
    """Menampilkan data, lalu mengembalikan index yang dipilih."""
    tampilkan_data()
    if len(daftar_artis) == 0:
        return -1
    nomor = input_angka("Pilih nomor (0 = batal): ", 0, len(daftar_artis))
    return nomor - 1

def input_fitur():
    """Menggabungkan beberapa fitur menjadi satu angka."""
    fitur = 0
    if input_angka("Limited edition? (1=ya, 0=tidak): ", 0, 1) == 1:
        fitur = fitur | LIMITED
    if input_angka("Vinyl berwarna?  (1=ya, 0=tidak): ", 0, 1) == 1:
        fitur = fitur | BERWARNA
    if input_angka("Bertanda tangan? (1=ya, 0=tidak): ", 0, 1) == 1:
        fitur = fitur | TTD
    return fitur

def tambah_data():
    if len(daftar_artis) >= MAKS_DATA:
        print("Data sudah penuh!")
        return
    artis = input_teks("Nama artis  : ")
    album = input_teks("Judul album : ")
    tahun = input_angka("Tahun rilis : ", 1991, 2026)
    stok = input_angka("Stok        : ", 0, MAKS_STOK)
    harga = input_angka("Harga (Rp)  : ", 1, MAKS_HARGA)
    fitur = input_fitur()

    daftar_artis.append(artis)
    daftar_album.append(album)
    matriks.append([tahun, stok, harga, fitur])
    print("Data berhasil ditambahkan.")

def ubah_stok():
    i = pilih_nomor()
    if i == -1:
        return
    print("1. Tambah stok")
    print("2. Jual vinyl")
    pilihan = input_angka("Pilihan: ", 1, 2)
    jumlah = input_angka("Jumlah : ", 1, MAKS_STOK)
    stok = matriks[i][1]

    if pilihan == 1:
        if stok + jumlah > MAKS_STOK:
            print(f"Gagal, stok maksimal {MAKS_STOK}!")
            return
        matriks[i][1] = stok + jumlah
    else:
        if jumlah > stok:
            print("Gagal, stok tidak cukup!")
            return
        matriks[i][1] = stok - jumlah
        total = jumlah * matriks[i][2]
        print(f"Total bayar: Rp{total}")
    print("Stok berhasil diubah.")

def ubah_fitur():
    i = pilih_nomor()
    if i == -1:
        return
    while True:
        print(f"\nFitur sekarang: {nama_fitur(matriks[i][3])}")
        print("1. Ubah Limited")
        print("2. Ubah Warna")
        print("3. Ubah TTD")
        print("0. Selesai")
        pilihan = input_angka("Pilihan: ", 0, 3)

        if pilihan == 1:
            matriks[i][3] = matriks[i][3] ^ LIMITED
        elif pilihan == 2:
            matriks[i][3] = matriks[i][3] ^ BERWARNA
        elif pilihan == 3:
            matriks[i][3] = matriks[i][3] ^ TTD
        else:
            break

def hapus_data():
    i = pilih_nomor()
    if i == -1:
        return
    daftar_artis.pop(i)
    daftar_album.pop(i)
    matriks.pop(i)
    print("Data berhasil dihapus.")

def cari_data():
    kata = input_teks("Cari nama artis / album: ").lower()
    ditemukan = 0
    for i in range(len(daftar_artis)):
        if kata in daftar_artis[i].lower() or kata in daftar_album[i].lower():
            if ditemukan == 0:
                cetak_judul_tabel()
            cetak_baris(i)
            ditemukan += 1
    if ditemukan == 0:
        print("Data tidak ditemukan.")
    else:
        print(f"Ditemukan {ditemukan} data.")

def tukar(a, b):
    """Menukar posisi dua data di semua list."""
    daftar_artis[a], daftar_artis[b] = daftar_artis[b], daftar_artis[a]
    daftar_album[a], daftar_album[b] = daftar_album[b], daftar_album[a]
    matriks[a], matriks[b] = matriks[b], matriks[a]

def bubble_sort_artis():
    """Mengurutkan nama artis dari A ke Z."""
    n = len(daftar_artis)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if daftar_artis[j].lower() > daftar_artis[j + 1].lower():
                tukar(j, j + 1)

def selection_sort_harga():
    """Mengurutkan harga dari termurah ke termahal."""
    n = len(daftar_artis)
    for i in range(n - 1):
        termurah = i
        for j in range(i + 1, n):
            if matriks[j][2] < matriks[termurah][2]:
                termurah = j
        tukar(i, termurah)

def urutkan_data():
    print("1. Nama artis A-Z   (Bubble Sort)")
    print("2. Harga termurah   (Selection Sort)")
    pilihan = input_angka("Pilihan: ", 1, 2)
    if pilihan == 1:
        bubble_sort_artis()
    else:
        selection_sort_harga()
    tampilkan_data()

def total_nilai(n):
    """Menghitung total (stok x harga) dari n data secara rekursif."""
    if n == 0:
        print("Base case tercapai (n = 0)")
        return 0
    nilai = matriks[n - 1][1] * matriks[n - 1][2]
    print(f"Memanggil total_nilai({n - 1})")
    hasil = nilai + total_nilai(n - 1)
    print(f"total_nilai({n}) mengembalikan {hasil}")
    return hasil

def laporan():
    jumlah = len(matriks)
    if jumlah == 0:
        print("Data masih kosong.")
        return

    print("Proses rekursi:")
    total = total_nilai(jumlah)

    total_stok = 0
    total_harga = 0
    for baris in range(jumlah):
        for kolom in range(4):
            if kolom == 1:
                total_stok += matriks[baris][kolom]
            elif kolom == 2:
                total_harga += matriks[baris][kolom]

    rata = total_harga / jumlah

    print("\n===== LAPORAN =====")
    print(f"Jumlah data     : {jumlah}")
    print(f"Total stok      : {total_stok}")
    print(f"Rata-rata harga : Rp{rata:.2f}")
    print(f"Rata-rata bulat : Rp{int(rata)}")
    print(f"Total nilai     : Rp{total}")
    if total > MAKS_HARGA:
        print("Catatan: total melebihi batas int 32-bit.")

    harga_diskon = rata - rata * 10 / 100
    print(f"Rata-rata setelah diskon 10% : Rp{harga_diskon:.2f}")

def main():
    while True:
        print("\n========================================")
        print("    PENGELOLAAN DATA VINYL ARTIS POP")
        print("========================================")
        print("1. Tampilkan data")
        print("2. Tambah data")
        print("3. Ubah stok")
        print("4. Ubah fitur")
        print("5. Hapus data")
        print("6. Cari data")
        print("7. Urutkan data")
        print("8. Laporan")
        print("0. Keluar")
        pilihan = input_angka("Pilih menu: ", 0, 8)

        if pilihan == 1:
            tampilkan_data()
        elif pilihan == 2:
            tambah_data()
        elif pilihan == 3:
            ubah_stok()
        elif pilihan == 4:
            ubah_fitur()
        elif pilihan == 5:
            hapus_data()
        elif pilihan == 6:
            cari_data()
        elif pilihan == 7:
            urutkan_data()
        elif pilihan == 8:
            laporan()
        else:
            print("Terima kasih!")
            break

main()