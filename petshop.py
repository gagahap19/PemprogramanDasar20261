
from decimal import Decimal

# DATA PRODUK
id_produk = ["P001", "P002", "P003", "P004"]
nama = [list("Whiskas"), list("Pedigree"), list(" pasir kucing"), list("Shampoo")]
harga = [Decimal("15000"), Decimal("20000"), Decimal("25000"), Decimal("18000")]
stok = [[10, 0], [8, 0], [12, 0], [6, 0]]
status = [3, 3, 1, 3]  # 1=aktif, 2=promo

def nama_produk(i):
    return "".join(nama[i]).strip()

def tampil_produk():
    print("\n=== DAFTAR PRODUK MAWMOW ===")
    print("ID\tNama\t\tHarga\tStok")
    for i in range(len(id_produk)):
        if status[i] & 1:
            print(id_produk[i], nama_produk(i), harga[i], stok[i][0], sep="\t")

def cari(kode):
    for i in range(len(id_produk)):
        if id_produk[i] == kode:
            return i
    return -1

def tambah():
    if len(id_produk) >= 50:
        print("Produk sudah mencapai batas.")
        return

    kode = input("ID produk: ")
    if cari(kode) != -1:
        print("ID sudah digunakan.")
        return

    nama_baru = input("Nama produk: ")
    h = Decimal(input("Harga: "))
    s = int(input("Stok: "))

    id_produk.append(kode)
    nama.append(list(nama_baru))
    harga.append(h)
    stok.append([s, 0])
    status.append(1)
    print("Produk berhasil ditambahkan.")

def ubah():
    kode = input("Masukkan ID produk: ")
    i = cari(kode)
    if i == -1:
        print("Produk tidak ditemukan.")
        return

    harga[i] = Decimal(input("Harga baru: "))
    stok[i][0] = int(input("Stok baru: "))
    print("Data berhasil diubah.")

def hapus():
    kode = input("ID produk yang dihapus: ")
    i = cari(kode)
    if i == -1:
        print("Produk tidak ditemukan.")
        return

    id_produk.pop(i)
    nama.pop(i)
    harga.pop(i)
    stok.pop(i)
    status.pop(i)
    print("Produk berhasil dihapus.")

def transaksi():
    total = Decimal("0")
    while True:  
        tampil_produk()
        kode = input("ID produk (0 selesai): ")

        if kode == "0":
            break

        i = cari(kode)
        if i == -1 or stok[i][0] <= 0:
            print("Produk tidak tersedia.")
            continue

        jumlah = int(input("Jumlah beli: "))
        if jumlah <= 0 or jumlah > stok[i][0]:
            print("Jumlah tidak sesuai stok.")
            continue

        subtotal = harga[i] * jumlah
        total += subtotal
        stok[i][0] -= jumlah
        stok[i][1] += jumlah
        print("Subtotal:", subtotal)

    if total > 0:
        print("Total belanja:", total)
        bayar = Decimal(input("Uang pembayaran: "))
        if bayar >= total:
            print("Kembalian:", bayar - total)
            print("Terima kasih sudah berbelanja!")
        else:
            print("Uang kurang. Transaksi dibatalkan.")
            print("Hubungi petugas untuk mengembalikan stok.")

def laporan():
    print("\n=== LAPORAN PENJUALAN ===")
    total_stok = 0
    for i in range(len(nama)):
        print(nama_produk(i), "Terjual:", stok[i][1])
        total_stok += stok[i][0]

    print("Sisa seluruh stok:", total_stok)
    print("Jumlah produk:", len(nama))

def bubble_sort():
    for i in range(len(harga)):
        for j in range(len(harga) - i - 1):
            if harga[j] > harga[j + 1]:
                harga[j], harga[j+1] = harga[j+1], harga[j]
                id_produk[j], id_produk[j+1] = id_produk[j+1], id_produk[j]
                nama[j], nama[j+1] = nama[j+1], nama[j]
                stok[j], stok[j+1] = stok[j+1], stok[j]
                status[j], status[j+1] = status[j+1], status[j]
    print("Produk berhasil diurutkan berdasarkan harga.")

def selection_sort():
    for i in range(len(stok)):
        terkecil = i
        for j in range(i + 1, len(stok)):
            if stok[j][0] < stok[terkecil][0]:
                terkecil = j

        for data in [id_produk, nama, harga, stok, status]:
            data[i], data[terkecil] = data[terkecil], data[i]

    print("Produk berhasil diurutkan berdasarkan stok.")

def hitung_stok(i=0):
    if i == len(stok):
        return 0
    return stok[i][0] + hitung_stok(i + 1)

def demo():
    print("\n=== DEMO MATERI PYTHON ===")
    angka = 10
    desimal = 2.5
    hasil = angka + desimal  
    umur = int("20")        

    print("Hasil int + float:", hasil)
    print("Hasil konversi:", umur)
    print("Contoh presisi float:", 0.1 + 0.2)
    print("Contoh uang Decimal:", Decimal("0.1") + Decimal("0.2"))

    angka = 100
    angka = "seratus"       
    print("Isi variabel:", angka)

    print("Total stok secara rekursif:", hitung_stok())

    # Contoh operator logika dan bitwise
    print("Stok tersedia:", stok[0][0] > 0 and True)
    print("Status aktif:", bool(status[0] & 1))

def menu():
    label = "utama"
    while label != "keluar":  
        if label == "utama":
            print("\n===== MAWMOW PETSHOP =====")
            print("1. Lihat Produk")
            print("2. Tambah Produk")
            print("3. Ubah Produk")
            print("4. Hapus Produk")
            print("5. Transaksi")
            print("6. Laporan")
            print("7. Urutkan Harga")
            print("8. Urutkan Stok")
            print("9. Demo Materi")
            print("0. Keluar")

            pilih = input("Pilih menu: ")

            if pilih == "1":
                tampil_produk()
            elif pilih == "2":
                tambah()
            elif pilih == "3":
                ubah()
            elif pilih == "4":
                hapus()
            elif pilih == "5":
                transaksi()
            elif pilih == "6":
                laporan()
            elif pilih == "7":
                bubble_sort()
            elif pilih == "8":
                selection_sort()
            elif pilih == "9":
                demo()
            elif pilih == "10":
                label = "keluar"
            else:
                print("Pilihan tidak tersedia.")

    print("Program selesai.")

menu()
