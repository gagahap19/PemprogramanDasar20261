import ctypes

MINGGU = 4
FLAG_PROMO, FLAG_PAJAK, FLAG_IMPOR = 1 << 0, 1 << 1, 1 << 2  
PPN, DISKON = 0.11, 0.10

nama = [list("beras"), list("gula"), list("kopi"), list("susu")]   
kode = [101, 102, 103, 104]
stok = [40, 60, 15, 48]
harga = [68500.0, 17500.0, 52000.0, 18750.0]
flag = [FLAG_PAJAK, 0, FLAG_IMPOR | FLAG_PAJAK, FLAG_PROMO]
penjualan = [[3, 5, 2, 4], [6, 1, 7, 2], [2, 2, 3, 1], [5, 4, 6, 3]]

def teks(chars):
    s = ""
    for i in range(len(chars)):
        s += chars[i].upper() if i == 0 else chars[i]
    return s

def harga_akhir(i):
    h = harga[i]
    if flag[i] & FLAG_PROMO:
        h *= 1 - DISKON
    if flag[i] & FLAG_IMPOR:
        h += h * 0.05
    if flag[i] & FLAG_PAJAK:
        h *= 1 + PPN
    return int(h + 0.5)                     

def baca_int(prompt, lo, hi):
    while True:                              
        try:
            v = int(input(prompt))
            if lo <= v <= hi:
                return v
            print(f"  Harus {lo}-{hi}.")
        except ValueError:
            print("  Input harus angka.")

def tampil(urut):
    print(f"\n{'No':<3}{'Kode':<6}{'Nama':<10}{'Stok':>5}{'Harga':>10}{'Akhir':>10}  Flag")
    for no, i in enumerate(urut, 1):
        f = ("P" if flag[i] & FLAG_PROMO else "-") + ("T" if flag[i] & FLAG_PAJAK else "-") \
            + ("I" if flag[i] & FLAG_IMPOR else "-")
        print(f"{no:<3}{kode[i]:<6}{teks(nama[i]):<10}{stok[i]:>5}{harga[i]:>10.0f}{harga_akhir(i):>10}  {f}")

def tambah():
    n = input("Nama: ").strip()
    if not n:
        print("  Nama kosong.")
        return
    k = baca_int("Kode (100-999): ", 100, 999)
    if cari_kode(k) != -1:
        print("  Kode sudah ada.")
        return
    nama.append(list(n.lower()))
    kode.append(k)
    stok.append(baca_int("Stok: ", 0, 100000))
    harga.append(float(baca_int("Harga: ", 1, 100000000)))
    f = 0
    if baca_int("Promo? (1/0): ", 0, 1): f |= FLAG_PROMO
    if baca_int("Kena PPN? (1/0): ", 0, 1): f |= FLAG_PAJAK
    if baca_int("Impor? (1/0): ", 0, 1): f |= FLAG_IMPOR
    flag.append(f)
    penjualan.append([0] * MINGGU)

def cari_kode(k):
    for i in range(len(kode)):
        if kode[i] == k:
            return i
    return -1

def bubble_sort(urut):
    n = len(urut)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if harga[urut[j]] > harga[urut[j + 1]]:
                urut[j], urut[j + 1] = urut[j + 1], urut[j]

def selection_sort(urut):
    n = len(urut)
    for i in range(n - 1):
        maks = i
        for j in range(i + 1, n):
            if stok[urut[j]] > stok[urut[maks]]:
                maks = j
        urut[i], urut[maks] = urut[maks], urut[i]

def total_stok(i=0):
    if i == len(stok):
        return 0
    return stok[i] + total_stok(i + 1)

def faktorial(n, depth=0):
    print("  " * depth + f"-> faktorial({n})")
    hasil = 1 if n <= 1 else n * faktorial(n - 1, depth + 1)
    print("  " * depth + f"<- {hasil}")
    return hasil

def matriks():
    print(f"\n{'Barang':<10}" + "".join(f"{'M' + str(m + 1):>5}" for m in range(MINGGU)) + f"{'Total':>7}")
    for i in range(len(nama)):            
        total = 0
        baris = f"{teks(nama[i]):<10}"
        for m in range(MINGGU):
            baris += f"{penjualan[i][m]:>5}"
            total += penjualan[i][m]
        print(baris + f"{total:>7}")

def demo():
    print("\nBatas tipe: int32 =", ctypes.c_int32(2**31 - 1).value, "| uint8 maks = 255")
    print("255 + 1 di uint8 =", ctypes.c_uint8(255 + 1).value, "(overflow wrap)")
    print("int32 maks + 1   =", ctypes.c_int32(2**31).value, "(overflow wrap)")
    print("7 // 2 =", 7 // 2, "| 7 / 2 =", 7 / 2, "| float(7)/2 =", float(7) / 2, "| int(3.99) =", int(3.99))
    s = 0.0
    for _ in range(10):
        s += 0.1
    print("0.1 x10 == 1.0 ?", s == 1.0, "| selisih < 1e-9 ?", abs(s - 1.0) < 1e-9)
    print("2 + 3 * 4 =", 2 + 3 * 4, "| (2 + 3) * 4 =", (2 + 3) * 4)
    f = FLAG_PROMO | FLAG_IMPOR
    print(f"flag {f:03b} | ada IMPOR? {bool(f & FLAG_IMPOR)} | matikan PROMO: {f & ~FLAG_PROMO:03b}"
            f" | toggle PAJAK: {f ^ FLAG_PAJAK:03b}")
    print("Total stok (rekursi):", total_stok())
    faktorial(baca_int("Faktorial n (1-15): ", 1, 15))

while True:                             
    print("\n== INVENTARIS TOKO ==\n1.Tampil 2.Tambah 3.Cari 4.Bubble(harga) "
        "5.Selection(stok) 6.Matriks 7.Demo 0.Keluar")
    p = baca_int("Pilih: ", 0, 7)
    if p == 0:
        break
    elif p == 1:
        tampil(list(range(len(nama))))
    elif p == 2:
        tambah()
    elif p == 3:
        i = cari_kode(baca_int("Kode: ", 100, 999))
        tampil([i]) if i != -1 else print("  Tidak ditemukan.")
    elif p == 4:
        u = list(range(len(nama)))
        bubble_sort(u)
        tampil(u)
    elif p == 5:
        u = list(range(len(nama)))
        selection_sort(u)
        tampil(u)
    elif p == 6:
        matriks()
    elif p == 7:
        demo()
print("Selesai.")
