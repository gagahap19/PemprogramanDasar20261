import sys
import math
from decimal import Decimal

lapangan = ["Futsal", "Badminton", "Basket"]
harga = [100000, 50000, 80000]
jam_buka = ["08:00", "09:00", "10:00", "11:00"]
jadwal = [[0] * len(lapangan) for _ in range(len(jam_buka))]
riwayat = []

LAMPU = 1 << 0
AC = 1 << 1
KANTIN = 1 << 2
SHOWER = 1 << 3
NAMA_FASILITAS = ["Lampu", "AC", "Kantin", "Shower"]
fasilitas = [LAMPU | KANTIN | SHOWER,
            LAMPU | AC | SHOWER,
            LAMPU | KANTIN]

STATUS_LUNAS = 1 << 0
STATUS_MEMBER = 1 << 1
STATUS_PROMO = 1 << 2
NAMA_STATUS = ["LUNAS", "MEMBER", "PROMO"]
INT32_MIN = -2 ** 31
INT32_MAX = 2 ** 31 - 1
MAKS_NAMA = 10

def dalam_batas_int32(nilai):
    return INT32_MIN <= nilai <= INT32_MAX

def simulasi_overflow_int32(nilai):
    return ((nilai + 2 ** 31) % 2 ** 32) - 2 ** 31

def minta_angka(pesan):
    while True:
        try:
            angka = int(input(pesan))
        except ValueError:
            print("Input harus berupa angka, coba lagi.")
            continue
        if not dalam_batas_int32(angka):
            print("Angka di luar batas int 32-bit, coba lagi.")
            continue
        return angka

def ke_array_char(teks):
    arr = []
    for ch in teks:
        arr.append(ch)
    return arr

def kapital_manual(arr):
    hasil = []
    awal_kata = True
    for ch in arr:
        if ch == " ":
            hasil.append(ch)
            awal_kata = True
        elif awal_kata and "a" <= ch <= "z":
            hasil.append(chr(ord(ch) - 32))
            awal_kata = False
        elif not awal_kata and "A" <= ch <= "Z":
            hasil.append(chr(ord(ch) + 32))
            awal_kata = False
        else:
            hasil.append(ch)
            awal_kata = False
    return hasil

def nama_valid(arr):
    huruf = 0
    for ch in arr:
        if ch.isalpha():
            huruf += 1
        elif ch != " ":
            return False
    return huruf > 0 and len(arr) <= MAKS_NAMA

def buat_kode(arr_nama, idx, nomor_jam, urut):
    huruf = [c for c in arr_nama if c != " "]
    inisial = huruf[0] + (huruf[1] if len(huruf) > 1 else "X")
    return f"{inisial.upper()}{lapangan[idx][:3].upper()}{nomor_jam + 1}{urut:02d}"

def flag_ke_teks(flag, daftar_nama):
    hasil = []
    for bit in range(len(daftar_nama)):
        if flag & (1 << bit):
            hasil.append(daftar_nama[bit])
    return ", ".join(hasil) if hasil else "-"

def tampil_lapangan():
    print("=" * 60)
    print(f"{'DAFTAR LAPANGAN':^60}")
    print("=" * 60)
    print(f"{'No':<4}{'Lapangan':<12}{'Harga':>12}  Fasilitas")
    for i in range(len(lapangan)):
        print(f"{i + 1:<4}{lapangan[i]:<12}{'Rp' + format(harga[i], ','):>12}  "
            f"{flag_ke_teks(fasilitas[i], NAMA_FASILITAS)}")

def tampil_jadwal():
    print("=" * 60)
    print(f"{'JADWAL RESERVASI (X = terisi)':^60}")
    print("=" * 60)
    print(f"{'Jam':<8}", end="")
    for nama in lapangan:
        print(f"{nama:<12}", end="")
    print()
    for i in range(len(jam_buka)):
        print(f"{jam_buka[i]:<8}", end="")
        for j in range(len(lapangan)):
            tanda = "X" if jadwal[i][j] == 1 else "."
            print(f"{tanda:<12}", end="")
        print()

def tampil_tabel(data, judul):
    print("=" * 60)
    print(f"{judul:^60}")
    print("=" * 60)
    print(f"{'Kode':<10}{'Nama':<12}{'Lapangan':<11}{'Jam':<7}{'Total':>11}  Status")
    for r in data:
        print(f"{r[0]:<10}{r[1]:<12}{r[2]:<11}{r[3]:<7}"
            f"{'Rp' + format(r[4], ','):>11}  {flag_ke_teks(r[5], NAMA_STATUS)}")

def hitung_total(harga_dasar, nomor_jam, status):
    total = harga_dasar                              # int
    if nomor_jam == 0:
        total = total - total * 10 // 100
    if (status & STATUS_MEMBER) != 0:
        total_float = total * (1 - 0.075)
        total = int(round(total_float))
    return total

def cari_lapangan(nama):
    for i in range(len(lapangan)):
        if lapangan[i].lower() == nama.lower():
            return i
    return -1

def cari_riwayat(data, kode):
    for i in range(len(data)):
        if data[i][0] == kode:
            return i
    return -1

def bubble_sort(data, kolom):
    arr = [r[:] for r in data]
    n = len(arr)
    for i in range(n - 1):
        tukar = False
        for j in range(n - i - 1):
            if arr[j][kolom] > arr[j + 1][kolom]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                tukar = True
        if not tukar:
            break
    return arr

def selection_sort(data, kolom):
    arr = [r[:] for r in data]
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j][kolom] < arr[min_idx][kolom]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

def jumlah_pendapatan(data, i=0, trace=False):
    if trace:
        print("  " * i + f"-> panggil jumlah_pendapatan(i={i})")
    if i == len(data):
        if trace:
            print("  " * i + "<- base case, return 0")
        return 0
    sisa = jumlah_pendapatan(data, i + 1, trace)
    hasil = data[i][4] + sisa
    if trace:
        print("  " * i + f"<- return {hasil}")
    return hasil

def reservasi():
    arr_nama = kapital_manual(ke_array_char(input("Nama pemesan (maks 10 huruf): ").strip()))
    if not nama_valid(arr_nama):
        print("Nama tidak valid (harus huruf, tidak kosong, maks 10 karakter).")
        return False
    nama = "".join(arr_nama)

    tampil_lapangan()
    idx = cari_lapangan(input("Ketik nama lapangan: ").strip())
    if idx == -1:
        print("Lapangan tidak ditemukan.")
        return False

    tampil_jadwal()
    nomor_jam = minta_angka(f"Pilih jam (1-{len(jam_buka)}): ") - 1
    jam_valid = 0 <= nomor_jam < len(jam_buka)
    if not jam_valid:
        print("Nomor jam tidak valid.")
        return False
    if jadwal[nomor_jam][idx] == 1:
        print("Maaf, jadwal itu sudah dipesan.")
        return False

    status = 0
    if input("Member? (y/n): ").strip().lower() == "y":
        status |= STATUS_MEMBER
    if nomor_jam == 0:
        status |= STATUS_PROMO

    total = hitung_total(harga[idx], nomor_jam, status)
    if not dalam_batas_int32(total):
        print("Total melebihi batas int 32-bit, pesanan dibatalkan.")
        return False

    status |= STATUS_LUNAS
    jadwal[nomor_jam][idx] = 1
    kode = buat_kode(arr_nama, idx, nomor_jam, len(riwayat) + 1)
    riwayat.append([kode, nama, lapangan[idx], jam_buka[nomor_jam], total, status])
    print(f"Berhasil! Kode booking {kode}: {nama} memesan {lapangan[idx]} jam {jam_buka[nomor_jam]}.")
    print(f"Total bayar: Rp{total:,}  [{flag_ke_teks(status, NAMA_STATUS)}]")
    return True

def reservasi_berulang():
    while True:
        reservasi()
        lagi = input("Pesan lagi? (y/n): ").strip().lower()
        if lagi != "y":
            break

def menu_riwayat():
    if len(riwayat) == 0:
        print("Belum ada pemesanan.")
        return
    print("1. Urutan pemesanan  2. Urut total (Bubble Sort)  3. Urut nama (Selection Sort)")
    pilih = minta_angka("Pilih (1-3): ")
    if pilih == 2:
        tampil_tabel(bubble_sort(riwayat, 4), "RIWAYAT (BUBBLE SORT: TOTAL)")
    elif pilih == 3:
        tampil_tabel(selection_sort(riwayat, 1), "RIWAYAT (SELECTION SORT: NAMA)")
    else:
        tampil_tabel(riwayat, "RIWAYAT (URUTAN PEMESANAN)")
    pendapatan = jumlah_pendapatan(riwayat)
    print(f"Total pendapatan: Rp{pendapatan:,}")
    if not dalam_batas_int32(pendapatan):
        print("Peringatan: pendapatan melewati batas int 32-bit.")

def menu_cari():
    kode = input("Masukkan kode booking: ").strip().upper()
    i = cari_riwayat(riwayat, kode)
    if i == -1:
        print("Kode tidak ditemukan.")
    else:
        tampil_tabel([riwayat[i]], "HASIL PENCARIAN")

def demo_variabel_dinamis():
    print("--- Variabel dinamis (tipe berubah saat runtime) ---")
    x = 5
    print(f"x = {x!r:<8} tipe {type(x).__name__:<6} id {id(x)}")
    x = 2.5
    print(f"x = {x!r:<8} tipe {type(x).__name__:<6} id {id(x)}")
    x = "lima"
    print(f"x = {x!r:<8} tipe {type(x).__name__:<6} id {id(x)}")
    a = [1, 2]
    b = a
    c = a[:]
    b.append(3)
    print(f"a={a} b={b} c={c}  (a is b: {a is b}, a is c: {a is c})")


def demo_casting():
    print("--- Type casting ---")
    print(f"Implisit : 5 + 2.0 = {5 + 2.0} ({type(5 + 2.0).__name__}), "
          f"True + True = {True + True}, 7 / 2 = {7 / 2}")
    print(f"Eksplisit: int(3.99) = {int(3.99)}, float('2.5') = {float('2.5')}, "
          f"int('12') + 1 = {int('12') + 1}, str(10) + 'x' = {str(10) + 'x'}")


def demo_float():
    print("--- Presisi floating-point ---")
    a = 0.1 + 0.2
    print(f"0.1 + 0.2           = {a!r}")
    print(f"0.1 + 0.2 == 0.3    : {a == 0.3}")
    print(f"math.isclose        : {math.isclose(a, 0.3)}")
    print(f"round(a, 2) == 0.3  : {round(a, 2) == 0.3}")
    print(f"Decimal 0.1 + 0.2   : {Decimal('0.1') + Decimal('0.2') == Decimal('0.3')}")

def demo_batas():
    print("--- Batas tipe data ---")
    print(f"int 32-bit          : {INT32_MIN:,} s/d {INT32_MAX:,}")
    print(f"INT32_MAX + 1 (C)   : {simulasi_overflow_int32(INT32_MAX + 1):,} (wrap-around)")
    print(f"sys.maxsize (64-bit): {sys.maxsize:,}")
    print(f"float terbesar      : {sys.float_info.max}")

def demo_operator():
    print("--- Hierarki operator ---")
    print(f"2 + 3 * 4 ** 2            = {2 + 3 * 4 ** 2}   (** > * > +)")
    print(f"(2 + 3) * 4 ** 2          = {(2 + 3) * 4 ** 2}   (kurung diutamakan)")
    print(f"True or False and False   = {True or False and False}   (and > or)")
    print(f"(True or False) and False = {(True or False) and False}")
    print(f"5 | 3 & 1                 = {5 | 3 & 1}   (& > |)")
    print(f"(5 | 3) & 1               = {(5 | 3) & 1}")
    print(f"5 ^ 3 = {5 ^ 3}, 5 << 1 = {5 << 1}, ~5 = {~5}")

def demo_call_stack():
    print("--- Call stack rekursi jumlah_pendapatan ---")
    contoh = riwayat if len(riwayat) > 0 else [
        ["AAA101", "Contoh A", "Futsal", "08:00", 90000, 0],
        ["BBB201", "Contoh B", "Basket", "09:00", 80000, 0],
        ["CCC301", "Contoh C", "Badminton", "10:00", 50000, 0],
    ]
    print(f"Hasil akhir: Rp{jumlah_pendapatan(contoh, trace=True):,}")

def menu_demo():
    demo_variabel_dinamis()
    demo_casting()
    demo_float()
    demo_batas()
    demo_operator()
    demo_call_stack()

def tampil_menu():
    print("=" * 60)
    print(f"{'MENU UTAMA':^60}")
    print("=" * 60)
    print("1. Lihat lapangan")
    print("2. Lihat jadwal reservasi")
    print("3. Pesan lapangan")
    print("4. Lihat riwayat (sorting)")
    print("5. Cari pemesanan (linear search)")
    print("6. Demo teknis (tipe data, float, bitwise, call stack)")
    print("0. Keluar")

def main():
    label = "MENU"
    while label != "SELESAI":
        if label == "MENU":
            tampil_menu()
            menu = minta_angka("Pilih menu (0-6): ")
            if menu == 1:
                label = "LAPANGAN"
            elif menu == 2:
                label = "JADWAL"
            elif menu == 3:
                label = "PESAN"
            elif menu == 4:
                label = "RIWAYAT"
            elif menu == 5:
                label = "CARI"
            elif menu == 6:
                label = "DEMO"
            elif menu == 0:
                label = "SELESAI"
            else:
                print("Menu tidak ada, coba lagi.")
        elif label == "LAPANGAN":
            tampil_lapangan()
            label = "MENU"
        elif label == "JADWAL":
            tampil_jadwal()
            label = "MENU"
        elif label == "PESAN":
            reservasi_berulang()
            label = "MENU"
        elif label == "RIWAYAT":
            menu_riwayat()
            label = "MENU"
        elif label == "CARI":
            menu_cari()
            label = "MENU"
        elif label == "DEMO":
            menu_demo()
            label = "MENU"
    print("Terima kasih!")

if __name__ == "__main__":
    main()