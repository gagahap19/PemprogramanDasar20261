# SISTEM MANAJEMEN KASIR (aplikasi konsol, Python)
# MUHAMMAD INDRA PRATAMA
# 2609116083
import datetime

MAKS = 10                                   # kapasitas array produk
HARI = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]
INT_MAX = 2147483647                        # batas int32
MAKS_STOK = 32767                           # batas stok (setara int16)
PPN = 0.11
EPS = 1e-9                                  # toleransi perbandingan float
PECAHAN = [100000, 50000, 20000, 10000, 5000, 2000, 1000, 500, 200, 100]

# flag status produk (bitmask)
F_AKTIF = 1     # 001
F_PPN = 2       # 010
F_PROMO = 4     # 100

nama = []       # array 1D berisi char array
harga = []      # array 1D int
stok = []       # array 1D int
flag = []       # array 1D int (bitmask)
jual = []       # matriks 2D: jual[produk][hari]

# ---------------- string / char array ----------------
def ke_char(teks):
    arr = []
    for c in teks:
        arr.append(c)
    return arr

def ke_str(arr):
    teks = ""
    for c in arr:
        teks += c
    return teks

def huruf_besar(c):
    if 'a' <= c <= 'z':
        return chr(ord(c) & ~32)            # bitwise: matikan bit ke-5
    return c

def banding(a, b):
    """Seperti strcmp, tidak peka huruf besar/kecil."""
    i = 0
    while i < len(a) and i < len(b):
        if huruf_besar(a[i]) != huruf_besar(b[i]):
            return ord(huruf_besar(a[i])) - ord(huruf_besar(b[i]))
        i += 1
    return len(a) - len(b)

def mengandung(arr, kata):
    for i in range(len(arr) - len(kata) + 1):
        cocok = True
        for j in range(len(kata)):
            if huruf_besar(arr[i + j]) != huruf_besar(kata[j]):
                cocok = False
                break
        if cocok:
            return True
    return False

# ---------------- input & tampilan ----------------
def baca_angka(pesan, minimal, maksimal):
    while True:                             # do-while: tanya minimal sekali
        teks = input(pesan).strip()
        if teks.isdigit():
            x = int(teks)                   # casting eksplisit str -> int
            if minimal <= x <= maksimal and x <= INT_MAX:
                return x
        print(f"  ! Masukkan angka {minimal} - {maksimal}")

def baca_ya(pesan):
    while True:
        j = input(pesan).strip().lower()
        if j == "y":
            return True
        if j == "n":
            return False

def status(f):
    teks = ""
    if f & F_AKTIF:
        teks += "Aktif "
    if f & F_PPN:
        teks += "PPN "
    if f & F_PROMO:
        teks += "Promo"
    return teks

def tampil(daftar):
    print(f"\n{'No':<4}{'Nama':<20}{'Harga':>12}{'Stok':>7}  {'Flag':<6}Status")
    print("-" * 60)
    for i in daftar:
        print(f"{i + 1:<4}{ke_str(nama[i]):<20}{harga[i]:>12,}{stok[i]:>7}  "
              f"{flag[i]:03b}   {status(flag[i])}")

# ---------------- data produk ----------------
def tambah_data(teks, h, s, f):
    nama.append(ke_char(teks))
    harga.append(h)
    stok.append(s)
    flag.append(f)
    jual.append([0] * 7)

def tambah():
    if len(nama) >= MAKS:
        print("Kapasitas produk penuh.")
        return
    teks = input("Nama barang: ").strip()
    if teks == "" or len(teks) > 19:
        print("Nama harus 1-19 karakter.")
        return
    h = baca_angka("Harga: ", 1, INT_MAX)
    s = baca_angka("Stok: ", 0, MAKS_STOK)
    f = F_AKTIF
    if baca_ya("Kena PPN? (y/n): "):
        f |= F_PPN
    if baca_ya("Sedang promo? (y/n): "):
        f |= F_PROMO
    tambah_data(teks, h, s, f)
    print("Produk ditambahkan.")

def cari():
    kata = ke_char(input("Kata kunci nama: ").strip())
    ketemu = []
    for i in range(len(nama)):              # LINEAR SEARCH
        if mengandung(nama[i], kata):
            ketemu.append(i)
    if len(ketemu) == 0:
        print("Tidak ditemukan.")
    else:
        tampil(ketemu)

def lebih_besar(i, j, kunci):
    if kunci == 1:
        return banding(nama[i], nama[j]) > 0
    return harga[i] > harga[j]

def tukar(a, b):
    nama[a], nama[b] = nama[b], nama[a]
    harga[a], harga[b] = harga[b], harga[a]
    stok[a], stok[b] = stok[b], stok[a]
    flag[a], flag[b] = flag[b], flag[a]
    jual[a], jual[b] = jual[b], jual[a]

def bubble_sort(kunci):
    n = len(nama)
    jumlah_tukar = 0
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if lebih_besar(j, j + 1, kunci):
                tukar(j, j + 1)
                jumlah_tukar += 1
    return jumlah_tukar

def selection_sort(kunci):
    n = len(nama)
    jumlah_tukar = 0
    for i in range(n - 1):
        terkecil = i
        for j in range(i + 1, n):
            if lebih_besar(terkecil, j, kunci):
                terkecil = j
        if terkecil != i:
            tukar(i, terkecil)
            jumlah_tukar += 1
    return jumlah_tukar

def urut():
    print("1. Bubble Sort   2. Selection Sort")
    algo = baca_angka("Algoritma: ", 1, 2)
    print("1. Nama (A-Z)    2. Harga (murah ke mahal)")
    kunci = baca_angka("Urut berdasarkan: ", 1, 2)
    if algo == 1:
        t = bubble_sort(kunci)
    else:
        t = selection_sort(kunci)
    tampil(range(len(nama)))
    print(f"Selesai, {t} kali pertukaran.")

# ---------------- rekursi ----------------
def jumlah_rekursif(data, n, dalam=0, trace=False):
    """Jumlah n elemen pertama. Base case: n == 0."""
    spasi = "  " * dalam
    if trace:
        print(f"{spasi}masuk  jumlah(n={n})")
    if n == 0:
        if trace:
            print(f"{spasi}BASE CASE -> 0")
        return 0
    hasil = data[n - 1] + jumlah_rekursif(data, n - 1, dalam + 1, trace)
    if trace:
        print(f"{spasi}keluar jumlah(n={n}) = {hasil}")
    return hasil

def hitung_lembar(sisa, i):
    """Jumlah lembar/koin kembalian. Base case: sisa habis atau pecahan habis."""
    if sisa == 0 or i == len(PECAHAN):
        return 0
    return sisa // PECAHAN[i] + hitung_lembar(sisa % PECAHAN[i], i + 1)

# ---------------- transaksi ----------------
def transaksi():
    keranjang = []                          # matriks: [indeks, qty, subtotal]
    hari = datetime.date.today().weekday()  # 0 = Senin

    # 1. pilih barang
    tampil(range(len(nama)))
    while True:                             # do-while input barang
        no = baca_angka("\nNomor barang (0 = selesai): ", 0, len(nama))
        if no == 0:
            break
        i = no - 1
        if (flag[i] & F_AKTIF) == 0:
            print("  ! Produk nonaktif.")
            continue
        terpakai = 0
        for baris in keranjang:
            if baris[0] == i:
                terpakai += baris[1]
        sisa = stok[i] - terpakai
        if sisa <= 0:
            print("  ! Stok habis.")
            continue
        qty = baca_angka(f"Jumlah (maks {sisa}): ", 1, sisa)
        sub = qty * harga[i]
        if sub > INT_MAX:
            print("  ! Melebihi batas int32.")
            continue
        keranjang.append([i, qty, sub])
    if len(keranjang) == 0:
        print("Keranjang kosong, transaksi dibatalkan.")
        return

    # 2. hitung total
    member = baca_ya("Pelanggan member? (y/n): ")
    semua_sub = [baris[2] for baris in keranjang]
    subtotal = jumlah_rekursif(semua_sub, len(semua_sub))
    diskon = 0.0
    pajak = 0.0
    for baris in keranjang:
        i = baris[0]
        potongan = 0.0
        if flag[i] & F_PROMO:
            potongan = baris[2] * 0.10                  # int * float -> float
        elif member and (flag[i] & F_PROMO) == 0:
            potongan = baris[2] * 0.05                  # diskon member
        diskon += potongan
        if flag[i] & F_PPN:
            pajak += (baris[2] - potongan) * PPN
    d = int(diskon + 0.5 + EPS)                         # casting eksplisit
    p = int(pajak + 0.5 + EPS)
    neto = subtotal - d + p
    total = (neto + 99) // 100 * 100                    # bulat ke atas Rp100
    if total > INT_MAX:
        print("  ! Total melebihi batas int32, transaksi dibatalkan.")
        return
    print("\nKERANJANG")
    for baris in keranjang:
        print(f"{ke_str(nama[baris[0]]):<20}{baris[1]:>4} x "
              f"{harga[baris[0]]:>9,} = {baris[2]:>10,}")
    print(f"Subtotal   : {subtotal:>10,}")
    print(f"Diskon     : {-d:>10,}")
    print(f"PPN 11%    : {p:>10,}")
    print(f"Pembulatan : {total - neto:>10,}")
    print(f"TOTAL      : {total:>10,}")

    # 3. bayar -- di sini label dipakai sebagai pengganti goto
    label = "BAYAR"
    while label == "BAYAR":
        uang = baca_angka("\nUang dibayar (0 = batal): ", 0, INT_MAX)
        if uang == 0:
            label = "BATAL"
        elif uang < total:
            print(f"  ! Uang kurang {total - uang:,}")
            label = "BAYAR"                             # seperti "goto BAYAR"
        else:
            label = "LUNAS"
    if label == "BATAL":
        print("Transaksi dibatalkan.")
        return

    # 4. selesai: potong stok, catat ke matriks, hitung kembalian
    for baris in keranjang:
        stok[baris[0]] -= baris[1]
        jual[baris[0]][hari] += baris[1]
    kembali = uang - total
    print(f"\nBayar {uang:,} | Kembali {kembali:,}")
    sisa = kembali
    for pc in PECAHAN:
        if sisa >= pc:
            print(f"  {pc:>8,} x {sisa // pc}")
            sisa %= pc
    print(f"  Total {hitung_lembar(kembali, 0)} lembar/koin")

# ---------------- laporan (matriks) ----------------
def laporan():
    print(f"\n{'Barang':<20}" + "".join(f"{h:>5}" for h in HARI) + f"{'Total':>7}")
    print("-" * 62)
    total_hari = [0] * 7
    total_semua = 0
    for i in range(len(nama)):              # nested loop pada matriks
        total_baris = 0
        teks = f"{ke_str(nama[i]):<20}"
        for h in range(7):
            teks += f"{jual[i][h]:>5}"
            total_baris += jual[i][h]
            total_hari[h] += jual[i][h]
        total_semua += total_baris
        print(teks + f"{total_baris:>7}")
    print("-" * 62)
    print(f"{'TOTAL':<20}" + "".join(f"{t:>5}" for t in total_hari) + f"{total_semua:>7}")
    print(f"Rata-rata per hari: {total_semua / 7:.2f} unit")   # int / int -> float

# ---------------- demo konsep ----------------
def tambah_seratus(angka):                  # parameter formal: salinan nilai
    angka += 100
    return angka

def ubah_pertama(arr):                      # list dikirim sebagai referensi
    arr[0] = 999

def demo():
    print("\n[1] Batas tipe data (int32)")
    x = INT_MAX + 1
    print("INT_MAX + 1 =", x, "| muat int32?", x <= INT_MAX)
    wrap = x & 0xFFFFFFFF
    if wrap >= 2 ** 31:
        wrap -= 2 ** 32
    print("Jika wrap-around seperti C:", wrap)

    print("\n[2] Type casting")
    print("7 / 2 =", 7 / 2, "| 7 // 2 =", 7 // 2, "| 7 + 2.5 =", 7 + 2.5)
    print("int(3.99) =", int(3.99), "| float(5) =", float(5), "| int('42') + 1 =", int('42') + 1)

    print("\n[3] Presisi floating-point")
    y = 0.1 + 0.2
    print(f"0.1 + 0.2 = {y:.20f}")
    print("y == 0.3 :", y == 0.3, "| abs(y - 0.3) < EPS :", abs(y - 0.3) < EPS)

    print("\n[4] Operator & presedensi")
    print("2 + 3 * 4 ** 2 =", 2 + 3 * 4 ** 2, "| (2 + 3) * 4 ** 2 =", (2 + 3) * 4 ** 2)
    print("1 << 2 + 1 =", 1 << 2 + 1, "| (1 << 2) + 1 =", (1 << 2) + 1)
    f = F_AKTIF | F_PROMO
    print(f"flag = {f:03b}")
    f |= F_PPN
    print(f"set PPN     : {f:03b}")
    f &= ~F_PROMO
    print(f"clear promo : {f:03b}")
    f ^= F_AKTIF
    print(f"toggle aktif: {f:03b}")

    print("\n[5] Variabel dinamis")
    v = 10
    print(v, type(v).__name__, id(v))
    v = v * 1.5
    print(v, type(v).__name__, id(v))
    v = "Rp" + str(int(v))
    print(v, type(v).__name__, id(v))

    print("\n[6] Parameter formal vs aktual")
    a = 50
    hasil = tambah_seratus(a)
    print("a =", a, "(tetap) | nilai balik =", hasil)
    b = [1, 2, 3]
    ubah_pertama(b)
    print("b =", b, "(berubah)")

    print("\n[7] Rekursi & call stack")
    jumlah_rekursif([15000, 8000, 22500], 3, 0, True)

# ---------------- program utama ----------------
def main():
    tambah_data("Beras 5kg", 68000, 40, F_AKTIF | F_PROMO)
    tambah_data("Minyak Goreng 2L", 38500, 25, F_AKTIF | F_PPN)
    tambah_data("Gula Pasir 1kg", 17500, 60, F_AKTIF)
    tambah_data("Kopi Sachet", 2500, 200, F_AKTIF | F_PPN | F_PROMO)
    tambah_data("Mie Instan", 3200, 150, F_AKTIF | F_PROMO)
    for i in range(len(nama)):              # data contoh penjualan 7 hari
        for h in range(7):
            jual[i][h] = (i * 3 + h * 2) % 9

    menu = ["Daftar produk", "Tambah produk", "Transaksi kasir", "Cari produk",
            "Urutkan produk", "Laporan penjualan mingguan", "Demo konsep"]
    pilih = -1
    while pilih != 0:
        print("\n===== SISTEM KASIR =====")
        for n in range(len(menu)):
            print(f"{n + 1}. {menu[n]}")
        print("0. Keluar")
        pilih = baca_angka("Pilih: ", 0, 7)
        if pilih == 1:
            tampil(range(len(nama)))
        elif pilih == 2:
            tambah()
        elif pilih == 3:
            transaksi()
        elif pilih == 4:
            cari()
        elif pilih == 5:
            urut()
        elif pilih == 6:
            laporan()
        elif pilih == 7:
            demo()
    print("Terima kasih.")

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram dihentikan.")