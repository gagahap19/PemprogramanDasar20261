# Program Stok Warung

import ctypes
import math

MAKS = 10
MINGGU = 4
STOK_MIN = 5

AKTIF = 1       # 0001
DISKON = 2      # 0010
IMPOR = 4       # 0100
MENIPIS = 8     # 1000

kode = []
nama = []       
harga = []
stok = []
flag = []

jual = [[0] * MINGGU for _ in range(MAKS)]



def input_angka(teks, lo, hi):
    while True:
        s = input(teks)
        try:
            x = int(s)
        except ValueError:
            print("  harus berupa angka")
            continue
        if lo <= x <= hi:
            break
        print(f"  harus antara {lo} sampai {hi}")
    return x


def input_ya_tidak(teks):
    while True:
        j = input(teks + " (y/n): ").strip().lower()
        if j == "y" or j == "n":
            break
    return j == "y"



def kapital(huruf):
    hasil = []
    awal = True
    for c in huruf:
        if awal and 'a' <= c <= 'z':
            c = chr(ord(c) - 32)
        elif not awal and 'A' <= c <= 'Z':
            c = chr(ord(c) + 32)
        hasil.append(c)
        awal = (c == ' ')
    return hasil


def jadi_teks(huruf):
    s = ""
    for c in huruf:
        s += c
    return s


def kecil(c):
    if 'A' <= c <= 'Z':
        return chr(ord(c) + 32)
    return c


def ada(huruf, kata):
    n = len(huruf)
    m = len(kata)
    if m == 0:
        return False
    for i in range(n - m + 1):
        cocok = True
        for j in range(m):
            if kecil(huruf[i + j]) != kecil(kata[j]):
                cocok = False
                break
        if cocok:
            return True
    return False


def teks_status(f):
    s = ""
    if f & AKTIF:
        s += "AKTIF "
    if f & DISKON:
        s += "DISKON "
    if f & IMPOR:
        s += "IMPOR "
    if f & MENIPIS:
        s += "MENIPIS "
    return s


# data barang

def cek_menipis(i):
    if stok[i] <= STOK_MIN:
        flag[i] |= MENIPIS
    else:
        flag[i] &= ~MENIPIS


def tambah_data(nm, hg, st, fl):
    if len(kode) >= MAKS:
        return -1
    kode.append(101 if len(kode) == 0 else kode[-1] + 1)
    nama.append(kapital(list(nm)[:20]))
    harga.append(hg)
    stok.append(st)
    flag.append(fl)
    i = len(kode) - 1
    cek_menipis(i)
    return i


def data_awal():
    tambah_data("beras 5kg", 68000, 40, AKTIF)
    tambah_data("minyak goreng", 17500, 3, AKTIF | DISKON)
    tambah_data("gula pasir", 16000, 25, AKTIF)
    tambah_data("susu impor", 42000, 12, AKTIF | IMPOR)
    tambah_data("kopi bubuk", 9500, 60, AKTIF | DISKON)
    tambah_data("mie instan", 3200, 120, AKTIF)
    awal = [[10, 12, 8, 15], [4, 6, 5, 9], [7, 3, 9, 6],
            [2, 5, 4, 3], [20, 18, 25, 22], [60, 55, 70, 64]]
    for i in range(len(awal)):
        for j in range(MINGGU):
            jual[i][j] = awal[i][j]


def tampil(urut):
    if len(urut) == 0:
        print("(data kosong)")
        return
    print()
    print(f"{'Kode':<5} {'Nama':<20} {'Harga':>10} {'Stok':>6}  {'Flag':<5} Status")
    print("-" * 68)
    for i in urut:
        print(f"{kode[i]:<5} {jadi_teks(nama[i]):<20} {harga[i]:>10} {stok[i]:>6}  "
              f"{flag[i]:04b}  {teks_status(flag[i])}")


def tampil_semua():
    tampil(list(range(len(kode))))


def tambah():
    if len(kode) >= MAKS:
        print("Kapasitas penuh.")
        return
    nm = input("Nama barang : ").strip()
    if nm == "":
        print("Nama tidak boleh kosong.")
        return
    hg = input_angka("Harga       : ", 0, 10 ** 12)
    if hg > 2147483647:
        print("Harga melewati batas int 32 bit (2147483647).")
        print("Kalau di C, nilainya akan jadi", ctypes.c_int32(hg).value)
        return
    st = input_angka("Stok        : ", 0, 10 ** 7)
    if st > 32767:
        print("Stok melewati batas short 16 bit (32767).")
        print("Kalau di C, nilainya akan jadi", ctypes.c_int16(st).value)
        return
    fl = AKTIF
    if input_ya_tidak("Diskon"):
        fl |= DISKON
    if input_ya_tidak("Impor"):
        fl |= IMPOR
    i = tambah_data(nm, hg, st, fl)
    print("Tersimpan dengan kode", kode[i])


def cari_kode(k):
    for i in range(len(kode)):
        if kode[i] == k:
            return i
    return -1


def catat_jual():
    if len(kode) == 0:
        return
    tampil_semua()
    k = input_angka("Kode barang : ", 0, 99999)
    idx = cari_kode(k)
    if idx == -1:
        print("Kode tidak ditemukan.")
        return
    mg = input_angka("Minggu (1-4) : ", 1, MINGGU)
    jml = input_angka("Jumlah terjual : ", 1, 100000)
    if jml > stok[idx]:
        print("Stok tidak cukup, sisa", stok[idx])
        return
    baru = jual[idx][mg - 1] + jml
    if baru > 255:
        print(f"Total jadi {baru}, melewati batas unsigned char (255).")
        return
    jual[idx][mg - 1] = baru
    stok[idx] -= jml
    cek_menipis(idx)
    print(f"Berhasil, sisa stok {jadi_teks(nama[idx])} = {stok[idx]}")
    if flag[idx] & MENIPIS:
        print("** stok menipis **")


def tampil_jual():
    print()
    print(f"{'Barang':<20}", end="")
    for j in range(1, MINGGU + 1):
        print(f"{'M' + str(j):>5}", end="")
    print(f"{'Total':>7}{'Rata2':>7}{'Omzet':>11}")
    print("-" * 68)
    tot_kolom = [0] * MINGGU
    tot_omzet = 0
    for i in range(len(kode)):
        tot = 0
        print(f"{jadi_teks(nama[i]):<20}", end="")
        for j in range(MINGGU):
            print(f"{jual[i][j]:>5}", end="")
            tot += jual[i][j]
            tot_kolom[j] += jual[i][j]
        rata = tot / MINGGU         
        omzet = tot * harga[i]
        tot_omzet += omzet
        print(f"{tot:>7}{rata:>7.2f}{omzet:>11}")
    print("-" * 68)
    print(f"{'Total':<20}", end="")
    for j in range(MINGGU):
        print(f"{tot_kolom[j]:>5}", end="")
    print(f"{'':>14}{tot_omzet:>11}")



def cari():
    print("1. cari kode\n2. cari nama")
    p = input_angka("Pilih: ", 1, 2)
    hasil = []
    if p == 1:
        k = input_angka("Kode: ", 0, 99999)
        for i in range(len(kode)):
            if kode[i] == k:
                hasil.append(i)
    else:
        kata = input("Kata kunci: ").strip()
        for i in range(len(kode)):
            if ada(nama[i], kata):
                hasil.append(i)
    if len(hasil) == 0:
        print("Tidak ditemukan.")
    else:
        tampil(hasil)


def bubble_sort(kunci, naik):
    n = len(kunci)
    urut = list(range(n))
    banding = 0
    tukar = 0
    for i in range(n - 1):
        for j in range(n - 1 - i):
            banding += 1
            if naik:
                salah = kunci[urut[j]] > kunci[urut[j + 1]]
            else:
                salah = kunci[urut[j]] < kunci[urut[j + 1]]
            if salah:
                urut[j], urut[j + 1] = urut[j + 1], urut[j]
                tukar += 1
    return urut, banding, tukar


def selection_sort(kunci, naik):
    n = len(kunci)
    urut = list(range(n))
    banding = 0
    tukar = 0
    for i in range(n - 1):
        p = i
        for j in range(i + 1, n):
            banding += 1
            if naik:
                lebih = kunci[urut[j]] < kunci[urut[p]]
            else:
                lebih = kunci[urut[j]] > kunci[urut[p]]
            if lebih:
                p = j
        if p != i:
            urut[i], urut[p] = urut[p], urut[i]
            tukar += 1
    return urut, banding, tukar


def urutkan():
    if len(kode) < 2:
        return
    print("1. Bubble Sort (harga)\n2. Selection Sort (stok)")
    p = input_angka("Pilih: ", 1, 2)
    naik = input_angka("1 = naik, 2 = turun: ", 1, 2) == 1
    if p == 1:
        urut, b, t = bubble_sort(harga, naik)
    else:
        urut, b, t = selection_sort(stok, naik)
    tampil(urut)
    print(f"{b} perbandingan, {t} pertukaran")


# rekursi

def total_rek(v, k, level):
    spasi = "  " * level
    print(f"{spasi}[{level}] total({k})")
    if k == 0:                      
        print(f"{spasi}[{level}] base case, return 0")
        return 0
    hasil = total_rek(v, k - 1, level + 1) + v[k - 1]
    print(f"{spasi}[{level}] return {hasil}")
    return hasil


def laporan():
    if len(kode) == 0:
        return
    nilai = []
    for i in range(len(kode)):
        nilai.append(harga[i] * stok[i])
        print(f"{jadi_teks(nama[i]):<20} {harga[i]:>8} x {stok[i]:<4} = {nilai[i]}")
    print("\nJejak pemanggilan rekursif:")
    total = total_rek(nilai, len(nilai), 0)
    print("\nTotal nilai stok =", total)

    harga_diskon = harga[0] * 0.9 * 0.9 * 0.9      
    print(f"Harga {jadi_teks(nama[0])} setelah diskon 3x: {harga_diskon:.2f} "
          f"(dibulatkan {round(harga_diskon)}, dipotong {int(harga_diskon)})")



hitungan = 0


def hitung():
    global hitungan         
    hitungan += 1
    return hitungan


def tukar_angka(a, b):
    a, b = b, a             


def tukar_isi(daftar):
    daftar[0], daftar[1] = daftar[1], daftar[0]    


def demo():
    print("\n[casting]")
    a, b = 7, 2
    print(f"7/2 = {a / b}, 7//2 = {a // b}, float(a)/b = {float(a) / b}, int(9.99) = {int(9.99)}")

    print("\n[batas tipe]")
    print("short :", -32768, "sampai", 32767)
    print("int   :", -2147483648, "sampai", 2147483647)
    print("short 40000 di C jadi", ctypes.c_int16(40000).value)
    print("unsigned char 300 di C jadi", ctypes.c_uint8(300).value)
    print("python tidak overflow, 2**70 =", 2 ** 70)

    print("\n[precedence]")
    f = DISKON | IMPOR
    print("2 + 3 * 4 % 5 - 1 =", 2 + 3 * 4 % 5 - 1)
    print("5 | 3 & 6 ^ 1     =", 5 | 3 & 6 ^ 1, "(dibaca 5 | ((3 & 6) ^ 1))")
    print("not True or True and False =", not True or True and False)
    print("f & DISKON == DISKON ->", f & DISKON == DISKON, "(di python & dihitung dulu, beda dengan C++)")

    print("\n[floating point]")
    x = 0.1 + 0.2
    print("0.1 + 0.2 =", x)
    print("x == 0.3 ?", x == 0.3, "| math.isclose ?", math.isclose(x, 0.3))

    print("\n[variabel]")
    print("hitung():", hitung(), hitung(), hitung())
    v = 10
    print("v =", v, type(v).__name__, "id", id(v))
    v = v / 4
    print("v =", v, type(v).__name__, "id", id(v))
    v = "sepuluh"
    print("v =", v, type(v).__name__, "id", id(v))
    p, q = 3, 9
    tukar_angka(p, q)
    print("tukar_angka  -> p, q =", p, q, "(tidak berubah)")
    d = [3, 9]
    tukar_isi(d)
    print("tukar_isi    -> d    =", d, "(berubah)")



def menu():
    print("\n=== WARUNG MAJU JAYA ===")
    print("1. Lihat barang")
    print("2. Tambah barang")
    print("3. Catat penjualan")
    print("4. Matriks penjualan")
    print("5. Cari barang")
    print("6. Urutkan barang")
    print("7. Laporan nilai stok")
    print("8. Demo tipe data")
    print("0. Keluar")
    return input_angka("Pilihan: ", 0, 8)


def main():
    data_awal()

    
    label = "menu"
    while label != "selesai":
        if label == "menu":
            pilih = menu()
            if pilih == 0:
                label = "selesai"       
            else:
                label = "proses" + str(pilih)   
        else:
            if label == "proses1":
                tampil_semua()
            elif label == "proses2":
                tambah()
            elif label == "proses3":
                catat_jual()
            elif label == "proses4":
                tampil_jual()
            elif label == "proses5":
                cari()
            elif label == "proses6":
                urutkan()
            elif label == "proses7":
                laporan()
            elif label == "proses8":
                demo()
            label = "menu"              

    print("Selesai.")


try:
    main()
except (EOFError, KeyboardInterrupt):
    print("\nProgram dihentikan.")