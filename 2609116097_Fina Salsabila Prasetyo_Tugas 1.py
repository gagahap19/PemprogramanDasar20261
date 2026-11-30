# SISTEM TIKET KONSER
import math
import sys

KAPASITAS_PESANAN = 100
BATAS_INT32_MIN = -(2 ** 31)
BATAS_INT32_MAX = (2 ** 31) - 1

KATEGORI = ["REGULER", "VIP", "VVIP"]
HARGA_TIKET = [150_000, 300_000, 500_000]
STOK_TIKET = [60, 30, 10]

FLAG_LUNAS = 1       
FLAG_VIP = 2         
FLAG_PROMO = 4       

nama_pembeli = []
jenis_tiket = []
jumlah_tiket = []
total_bayar = []
status_pembayaran = []

matriks_penjualan = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]

def garis():
    print("-" * 82)


def judul(teks):
    print("\n" + "=" * 82)
    print(teks.center(82))
    print("=" * 82)


def format_rupiah(nilai):
    """Formatting output; nilai uang disimpan sebagai integer rupiah."""
    return "Rp" + f"{nilai:,.0f}".replace(",", ".")


def input_integer(pesan, minimum=None, maksimum=None):
    """Input terformat dengan validasi dan batas integer 32-bit."""
    while True:
        try:
            nilai = int(input(pesan))
            if not BATAS_INT32_MIN <= nilai <= BATAS_INT32_MAX:
                print("Nilai di luar rentang integer 32-bit.")
                continue
            if minimum is not None and nilai < minimum:
                print(f"Nilai minimal: {minimum}.")
                continue
            if maksimum is not None and nilai > maksimum:
                print(f"Nilai maksimal: {maksimum}.")
                continue
            return nilai
        except ValueError:
            print("Input tidak valid. Masukkan bilangan bulat.")


def input_nama(pesan):
    """Contoh char array dan manipulasi string."""
    while True:
        teks = input(pesan).strip()
        char_array = list(teks)          
        teks = "".join(char_array)       
        teks = " ".join(teks.split())
        if teks and len(teks) <= 40:
            return teks.title()
        print("Nama wajib diisi dan maksimal 40 karakter.")


def cari_indeks(nama):
    """Linear Search: memeriksa elemen dari awal sampai ditemukan."""
    target = nama.strip().casefold()
    for indeks in range(len(nama_pembeli)):
        if nama_pembeli[indeks].casefold() == target:
            return indeks
    return -1


def hitung_diskon(jenis, jumlah):
    """Contoh parameter formal dan return value."""
    diskon = 0
    if (jenis == "VVIP" and jumlah >= 3) or (jenis == "VIP" and jumlah >= 5):
        diskon = 10
    elif jumlah >= 5:
        diskon = 5
    return diskon


def hitung_total(harga, jumlah, diskon_persen):
    """Harga tetap integer rupiah agar perhitungan uang tidak memakai float."""
    subtotal = harga * jumlah
    potongan = subtotal * diskon_persen // 100
    total = subtotal - potongan
    return total


def faktorial_rekursif(n):
    """Rekursi dengan base case; setiap pemanggilan membuat frame fungsi."""
    if n <= 1:                    
        return 1
    return n * faktorial_rekursif(n - 1)


# PEMESANAN

def tampilkan_stok():
    judul("DAFTAR TIKET")
    print(f"{'No':<5}{'Kategori':<18}{'Harga':>22}{'Stok':>12}")
    garis()
    for i in range(len(KATEGORI)):
        print(f"{i + 1:<5}{KATEGORI[i]:<18}{format_rupiah(HARGA_TIKET[i]):>22}{STOK_TIKET[i]:>12}")
    garis()


def pesan_tiket():
    judul("PEMESANAN TIKET KONSER")
    if len(nama_pembeli) >= KAPASITAS_PESANAN:
        print("Kapasitas data pesanan sudah penuh.")
        return

    tampilkan_stok()
    pilihan = input_integer("Pilih kategori (1-3): ", 1, 3)
    indeks = pilihan - 1
    jumlah = input_integer("Jumlah tiket (1-10): ", 1, 10)

    if jumlah > STOK_TIKET[indeks]:
        print("Stok tiket tidak mencukupi.")
        return

    nama = input_nama("Nama pembeli: ")
    diskon = hitung_diskon(KATEGORI[indeks], jumlah)
    total = hitung_total(HARGA_TIKET[indeks], jumlah, diskon)

    print("\nRINGKASAN PEMESANAN")
    print(f"Nama       : {nama}")
    print(f"Kategori   : {KATEGORI[indeks]}")
    print(f"Jumlah     : {jumlah}")
    print(f"Harga awal : {format_rupiah(HARGA_TIKET[indeks] * jumlah)}")
    print(f"Diskon     : {diskon}%")
    print(f"Total      : {format_rupiah(total)}")

    konfirmasi = input("Konfirmasi pembayaran? (y/n): ").strip().lower()
    if konfirmasi != "y":
        print("Pemesanan dibatalkan.")
        return

    hari = input_integer("Hari konser (1-3): ", 1, 3) - 1

    # Simpan data ke array 1D
    nama_pembeli.append(nama)
    jenis_tiket.append(KATEGORI[indeks])
    jumlah_tiket.append(jumlah)
    total_bayar.append(total)

    flag = FLAG_LUNAS
    if KATEGORI[indeks] in ("VIP", "VVIP"):
        flag |= FLAG_VIP
    if diskon > 0:
        flag |= FLAG_PROMO
    status_pembayaran.append(flag)

    STOK_TIKET[indeks] -= jumlah

    # Nested loop untuk mengakses baris dan kolom matriks.
    for baris in range(len(matriks_penjualan)):
        for kolom in range(len(matriks_penjualan[baris])):
            if baris == hari and kolom == indeks:
                matriks_penjualan[baris][kolom] += jumlah

    print("Pemesanan berhasil disimpan.")


def tampilkan_pesanan():
    judul("SELURUH DATA PEMESANAN")
    if not nama_pembeli:
        print("Belum ada pesanan.")
        return

    print(f"{'No':<5}{'Nama':<22}{'Kategori':<13}{'Jumlah':>8}{'Total':>20}{'Status':>12}")
    garis()
    for i in range(len(nama_pembeli)):
        lunas = (status_pembayaran[i] & FLAG_LUNAS) != 0
        status = "LUNAS" if lunas else "BELUM"
        print(f"{i + 1:<5}{nama_pembeli[i]:<22}{jenis_tiket[i]:<13}"
              f"{jumlah_tiket[i]:>8}{format_rupiah(total_bayar[i]):>20}{status:>12}")
    garis()


def cari_pesanan():
    judul("PENCARIAN PESANAN - LINEAR SEARCH")
    if not nama_pembeli:
        print("Belum ada data untuk dicari.")
        return

    nama = input_nama("Masukkan nama pembeli: ")
    posisi = cari_indeks(nama)
    if posisi == -1:
        print("Pesanan tidak ditemukan.")
    else:
        print("Pesanan ditemukan.")
        print("Nama     :", nama_pembeli[posisi])
        print("Kategori :", jenis_tiket[posisi])
        print("Jumlah   :", jumlah_tiket[posisi])
        print("Total    :", format_rupiah(total_bayar[posisi]))

def bubble_sort(data):
    """Bubble Sort ascending; memakai perbandingan elemen bersebelahan."""
    hasil = data.copy()
    n = len(hasil)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if hasil[j] > hasil[j + 1]:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                swapped = True
        if not swapped:
            break
    return hasil


def selection_sort(data):
    """Selection Sort descending; memilih nilai maksimum untuk tiap posisi."""
    hasil = data.copy()
    n = len(hasil)
    for i in range(n):
        indeks_maksimum = i
        for j in range(i + 1, n):
            if hasil[j] > hasil[indeks_maksimum]:
                indeks_maksimum = j
        hasil[i], hasil[indeks_maksimum] = hasil[indeks_maksimum], hasil[i]
    return hasil


def menu_pengurutan():
    judul("PENGURUTAN DATA")
    if not nama_pembeli:
        print("Belum ada data untuk diurutkan.")
        return

    print("1. Bubble Sort - total pembayaran, kecil ke besar")
    print("2. Selection Sort - jumlah tiket, besar ke kecil")
    pilihan = input_integer("Pilih algoritma: ", 1, 2)

    if pilihan == 1:
        hasil = bubble_sort(total_bayar)
        print("\nHasil Bubble Sort:")
        for nomor, nilai in enumerate(hasil, start=1):
            print(f"{nomor}. {format_rupiah(nilai)}")
    else:
        hasil = selection_sort(jumlah_tiket)
        print("\nHasil Selection Sort:")
        for nomor, nilai in enumerate(hasil, start=1):
            print(f"{nomor}. {nilai} tiket")

def tampilkan_matriks():
    judul("MATRIKS PENJUALAN PER HARI")
    print(f"{'Hari':<12}{'REGULER':>14}{'VIP':>14}{'VVIP':>14}")
    garis()
    for i in range(len(matriks_penjualan)):       # outer loop / baris
        print(f"{'Hari ' + str(i + 1):<12}", end="")
        for j in range(len(matriks_penjualan[i])):  # inner loop / kolom
            print(f"{matriks_penjualan[i][j]:>14}", end="")
        print()
    garis()

    total_per_kategori = [0, 0, 0]
    for i in range(len(matriks_penjualan)):
        for j in range(len(matriks_penjualan[i])):
            total_per_kategori[j] += matriks_penjualan[i][j]

    print("Total penjualan:")
    for j in range(len(KATEGORI)):
        print(f"{KATEGORI[j]:<10}: {total_per_kategori[j]} tiket")


# LAPORAN

def laporan():
    judul("LAPORAN PENJUALAN")
    transaksi = len(nama_pembeli)
    tiket_terjual = sum(jumlah_tiket)
    pendapatan = sum(total_bayar)
    rata_rata = pendapatan / transaksi if transaksi > 0 else 0.0

    print(f"Jumlah transaksi : {transaksi}")
    print(f"Tiket terjual    : {tiket_terjual}")
    print(f"Pendapatan       : {format_rupiah(pendapatan)}")
    print(f"Rata-rata        : {format_rupiah(rata_rata)}")

    hasil_float = 0.1 + 0.2
    print("\nFLOATING-POINT")
    print(f"0.1 + 0.2 = {hasil_float:.17f}")
    print("math.isclose ke 0.3:", math.isclose(hasil_float, 0.3, abs_tol=1e-9))

    n = min(transaksi, 10)
    print(f"Faktorial jumlah transaksi ({n}!) = {faktorial_rekursif(n)}")

# MENU

def menu_utama():
    judul("SISTEM MANAJEMEN TIKET KONSER")
    print("1. Pesan tiket")
    print("2. Tampilkan seluruh pesanan")
    print("3. Cari pesanan (Linear Search)")
    print("4. Urutkan data (Bubble Sort / Selection Sort)")
    print("5. Lihat matriks penjualan")
    print("6. Laporan penjualan")
    print("0. Keluar")
    garis()


def jalankan_program():
    label = "MENU_UTAMA"

    while True:
        if label == "MENU_UTAMA":
            menu_utama()
            pilihan = input_integer("Pilih menu: ", 0, 6)
            tujuan = {
                1: "PESAN",
                2: "TAMPIL",
                3: "CARI",
                4: "URUT",
                5: "MATRIKS",
                6: "LAPORAN",
                7: "MATERI",
                0: "KELUAR"
            }
            label = tujuan[pilihan]
            continue

        if label == "PESAN":
            pesan_tiket()
        elif label == "TAMPIL":
            tampilkan_pesanan()
        elif label == "CARI":
            cari_pesanan()
        elif label == "URUT":
            menu_pengurutan()
        elif label == "MATRIKS":
            tampilkan_matriks()
        elif label == "LAPORAN":
            laporan()
        elif label == "KELUAR":
            print("Terima kasih telah menggunakan Sistem Tiket Konser.")
            break

        # Simulasi do-while: pertanyaan dijalankan minimal satu kali.
        while True:
            kembali = input("\nKembali ke menu utama? (y/n): ").strip().lower()
            if kembali in ("y", "n"):
                break
            print("Masukkan y atau n.")

        if kembali == "y":
            label = "MENU_UTAMA"
        else:
            label = "KELUAR"


if __name__ == "__main__":
    try:
        jalankan_program()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan oleh pengguna.")
