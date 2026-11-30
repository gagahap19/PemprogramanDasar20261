import sys

# Harga tiket
HARGA_REGULER = 50000
HARGA_VIP = 100000

# Bitwise status
BELUM_BAYAR = 0
SUDAH_BAYAR = 1

# Array 1 dimensi dan multidimensi
nama = []
tiket = []
total = []
status = []


# Fungsi menghitung total pembayaran
def hitung_total(reguler, vip):
    return reguler * HARGA_REGULER + vip * HARGA_VIP


# Fungsi menukar data
def tukar(i, j):
    nama[i], nama[j] = nama[j], nama[i]
    tiket[i], tiket[j] = tiket[j], tiket[i]
    total[i], total[j] = total[j], total[i]
    status[i], status[j] = status[j], status[i]


# Bubble Sort
def bubble_sort():
    for i in range(len(total)):
        for j in range(0, len(total) - i - 1):
            if total[j] > total[j + 1]:
                tukar(j, j + 1)


# Selection Sort
def selection_sort():
    for i in range(len(total)):
        terkecil = i
        for j in range(i + 1, len(total)):
            if total[j] < total[terkecil]:
                terkecil = j
        tukar(i, terkecil)


# Linear Search
def cari_pembeli(cari):
    for i in range(len(nama)):
        if nama[i].lower() == cari.lower():
            return i
    return -1


# Rekursi menghitung jumlah tiket
def jumlah_tiket(i):
    if i == len(tiket):
        return 0
    return tiket[i][0] + tiket[i][1] + jumlah_tiket(i + 1)


# Menambahkan data pembeli
def tambah_data():
    pembeli = input("Nama pembeli: ").strip().upper()
    if pembeli == "":
        print("Nama tidak boleh kosong!")
        return
    reguler = int(input("Jumlah tiket reguler: "))
    vip = int(input("Jumlah tiket VIP: "))
    if reguler < 0 or vip < 0 or reguler + vip == 0:
        print("Jumlah tiket tidak valid!")
        return

    # Implicit casting dan explicit casting
    pembayaran = hitung_total(reguler, vip)
    rata_rata = float(pembayaran) / (reguler + vip)
    nama.append(pembeli)
    tiket.append([reguler, vip])
    total.append(pembayaran)
    status.append(BELUM_BAYAR)
    print("Data berhasil ditambahkan!")
    print("Rata-rata harga tiket: Rp", rata_rata)


# Menampilkan data
def tampil_data():
    if len(nama) == 0:
        print("Belum ada data.")
        return
    print("\n===== DATA PEMBELI =====")
    for i in range(len(nama)):
        print("\nNama:", nama[i])
        print("Reguler:", tiket[i][0])
        print("VIP:", tiket[i][1])
        print("Total: Rp", format(total[i], ",.2f"))
        print("Status:", "Sudah bayar" if status[i] & SUDAH_BAYAR else "Belum bayar")


# Menu utama
while True:
    print("\n===== TIKET FESTIVAL =====")
    print("1. Tambah data")
    print("2. Tampilkan data")
    print("3. Cari pembeli")
    print("4. Urutkan (Bubble Sort)")
    print("5. Urutkan (Selection Sort)")
    print("6. Tandai sudah bayar")
    print("7. Hitung jumlah tiket dan pendapatan")
    print("8. Informasi tipe data")
    print("9. Keluar")
    pilihan = input("Pilih menu: ")
    if pilihan == "1":
        tambah_data()
    elif pilihan == "2":
        tampil_data()
    elif pilihan == "3":
        cari = input("Masukkan nama: ")
        hasil = cari_pembeli(cari)
        if hasil != -1:
            print("Pembeli ditemukan:", nama[hasil])
        else:
            print("Pembeli tidak ditemukan.")
    elif pilihan == "4":
        bubble_sort()
        print("Data berhasil diurutkan dengan Bubble Sort.")
    elif pilihan == "5":
        selection_sort()
        print("Data berhasil diurutkan dengan Selection Sort.")
    elif pilihan == "6":
        cari = input("Nama pembeli: ")
        hasil = cari_pembeli(cari)
        if hasil != -1:
            status[hasil] |= SUDAH_BAYAR
            print("Status pembayaran berhasil diubah.")
        else:
            print("Pembeli tidak ditemukan.")
    elif pilihan == "7":
        jumlah = jumlah_tiket(0)
        pendapatan = sum(total)
        print("Jumlah seluruh tiket:", jumlah)
        print("Total pendapatan: Rp", format(pendapatan, ",.2f"))
    elif pilihan == "8":
        print("Batas integer (sys.maxsize):", sys.maxsize)
        print("Batas float:", sys.float_info.max)
        print("Contoh operasi bitwise:", 5 & 3)
        print("Contoh operasi logika:", 5 > 3 and 10 > 5)
    elif pilihan == "9":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak tersedia.")