#Nama : Shella Nazeela Saputra
#NIM : 2609116018
#Kelas : Sistem Informasi A'26

from prettytable import PrettyTable

Data_buku = [
    ["B1", "Pemrograman Python", "Shelly", 2020, 5, "Ilmiah"],
    ["B2", "Data Science dengan Python", "Najel", 2021, 3, "Komik"],
    ["B3", "Cara jadi usahawan sampai miliader", "ngimpi", 2027, 8, "Biografi"],
    ["B4", "cara cepat belajar kebut semalam buat uas","mahasiswa abadi",2040, 10, "Sejarah"],
    ["B5", "Keluar dari wni dengan dana seadanya", "oke gas", 2025, 2, "Novel"]
]

kode_Buku = ["B1", "B2", "B3", "B4", "B5"]

Tersedia = 1
Favorit = 2
Batas_MIN, Batas_MAX = 0, 100

def input_teks(pesan):
    while True:
        teks = input(pesan)
        if teks.strip():
            return teks
        print("Input tyidak boleh kosong!")

def input_angka(pesan):
    while True:
        try:
            angka = int(input(pesan))
            if angka >= 0:
                return angka
            print("Masukkan angka positif!")
        except ValueError:
            print("Input harus berupa angka!")

def tampilkan_buku(data):
    tabel = PrettyTable()
    tabel.field_names = ["Kode", "Judul", "Penulis", "Tahun", "Stok", "Kategori"]
    for buku in data:
        tabel.add_row(buku)
    print(tabel)

def cari_buku():
    kunci = input_teks("Masukkan kode atau judul: ").lower()
    hasil = []

    for i in range(len(kode_Buku)):
        if kunci in kode_Buku[i].lower() or kunci in Data_buku[i][1].lower():
            hasil.append(Data_buku[i])

    if hasil:
        tampilkan_buku(hasil)
    else:
        print("Buku tidak ditemukan.")

def bubble_sort():
    data = Data_buku.copy()

    for i in range(len(data) - 1):
        for j in range(len(data) - i - 1):
            if data[j][1].lower() > data[j + 1][1].lower():
                data[j], data[j + 1] = data[j + 1], data[j]

    tampilkan_buku(data)

def selection_sort():
    data = Data_buku.copy()

    for i in range(len(data)):
        min_index = i
        for j in range(i + 1, len(data)):
            if data[j][3] < data[min_index][3]:
                min_index = j
        data[i], data[min_index] = data[min_index], data[i]

    tampilkan_buku(data)

def hitung_stok(data,indeks=0):
    if indeks >= len(data):
        return 0
    return data[indeks][4] + hitung_stok(data, indeks + 1)

def demo_rekursi(indeks=0):
    if indeks == len(Data_buku):
        print("Base case tercapai.")
        return
    print("Memanggil indeks:", indeks)
    demo_rekursi(indeks + 1)
    print("Kembali dari indeks:", indeks)

def histori_kategir ():
    kategori =["Novel", "Komik", "Biografi", "Ilmiah", "Sejarah"]
    matriks = []

    for nama in kategori:
        jumlah,stok = 0,0
        for buku in Data_buku:
            if buku[5] == nama:
                jumlah += 1
                stok += buku[4]
        matriks.append((nama, jumlah, stok))

    tabel = PrettyTable(["Kategori", "Jumlah Buku", "Total Stok"])
    for kategori, jumlah, stok in matriks:
        tabel.add_row([kategori, jumlah, stok])
    print(tabel)

def status_buku():
    for buku in Data_buku:
        status = Tersedia if buku[4] > 0 else 0

        if buku[0] == "B1":
            status |= Favorit

        print("\n", buku[1])
        print("Tersedia:", bool(status & Tersedia))
        print("Favorit:", bool(status & Favorit))

def manipulasi_string():
    teks = "perpustakaan"
    karakter = list (teks)
    karakter[0] = "P"
    hasil= "".join(karakter)

    print("String awal:", teks)
    print("Array karakter:", karakter)
    print("Hasil:", hasil)
    print("Kapital:", hasil.upper())
    print("Jumlah karakter:", len(hasil))

def demonstrasi_Materi():
    print ("======= Batas Tipe Data =======")
    angka = 120 
    print ("Dalam batas 8-bit:", Batas_MIN <= angka <= Batas_MAX)

    print("=== Type Casting ===")
    a, b = 10, 3.5
    print("Konversi implisit:", a + b, type(a + b))
    print("Konversi eksplisit:", int(b))

    print ("=== Operasi hitung hitung ajaib ===")
    print("Penjumlahan:", a + 5)
    print("Pengurangan:", a - 5)
    print("Perkalian:", a * 5)
    print("Pembagian:", a / 5)
    print("Modulus:", a % 3)
    print("Pangkat:", a ** 2)
    print("================================")
    print("Logika:", a < 5 and b < 5, a > 5 or b > 5, not (a < b))
    print("Bitwise:", a & 3, a | 3, a ^ 3, ~a, a << 1, a >> 1)
    print("Precedence:", a + 3 * 2)
    print("========= FLOATING POINT ===========")
    print ("Hasil :", 0.1 + 0.2)
    print ("Pembulatan :", round(0.1 + 0.2, 2))
    print("========= Variabel Dinamis ===========")
    nilai = 100
    print(nilai, type(nilai))
    nilai = "Perpustakaan"
    print(nilai, type(nilai))
    print("====== Manipulasi String ========")
    manipulasi_string()
    print ("====== Call stack ====== ")
    demo_rekursi()

def simulasi_goto():
    label = "MULAI"
    while label != "SELESAI":
        if label == "MULAI":
            print("Program dimulai.")
            label = "Lanjut"
        elif label == "Lanjut":
            print("Proses sedang berjalan.")
            label = "SELESAI"
    print("Program selesai.")

def debugging(data):
    if not data:
        print("Data kosong!")
        return

    Kode_buku = []
    for buku in data:
        if len(buku) !=6 or buku[3] < 0 or buku[4] < 0:
            print("Data buku tidak valid:", buku)
            return
        if buku[0] in Kode_buku:
            print("Kode buku duplikat:", buku[0])
            return
        Kode_buku.append(buku[0])

    print("Data berhasil dicek")
    print("Jumlah jenis buku:", len(data))

def menu_utama():
    while True:
        print("""
            ===== SISTEM PENGATURAN BUKU =====
            1. Tampilkan Buku
            2. Cari Buku (Linear Search)
            3. Urutkan Judul (Bubble Sort)
            4. Urutkan Tahun (Selection Sort)
            5. Hitung Total Stok (Rekursif)
            6. Rekap Kategori (Matriks)
            7. Status Buku (Bitwise)
            8. Demonstrasi Materi
            9. Simulasi Label dan Goto
            10. Debugging Data
            11. Keluar
            """)

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tampilkan_buku(Data_buku)
        elif pilihan == "2":
            cari_buku()
        elif pilihan == "3":
            bubble_sort()
        elif pilihan == "4":
            selection_sort()
        elif pilihan == "5":
            total = hitung_stok(Data_buku)
            print("Total stok buku:", total)
        elif pilihan == "6":
            histori_kategir()
        elif pilihan == "7":
            status_buku()
        elif pilihan == "8":
            demonstrasi_Materi()
        elif pilihan == "9":
            simulasi_goto()
        elif pilihan == "10":
            debugging(Data_buku)
        elif pilihan == "11":
            print ("makasih! oh iya note: untuk beberaoa fitur masih kurang karena beberapa seperti goto tidak bisa digunakan dipython, hanya bisa di c++")
            break
        else :
            print ("Pilihan gak valid")

if __name__ == "__main__":
    menu_utama()

