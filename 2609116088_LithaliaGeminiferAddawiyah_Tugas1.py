# -*- coding: utf-8 -*-
# =============================================================================
#  INVENTARIS TOKO BUKU MULTI-CABANG (konsol / text mode)
#  Pemrograman Dasar 2026/1 - Tugas 1
#  Nama : Lithalia Geminifer Addawiyah        NIM : 2609116088
# =============================================================================
import math
import sys

MAKS_BUKU = 10                       # kapasitas array statis
PJG_JUDUL = 25                       # 24 huruf + 1 terminator NUL
CABANG = ["Pusat", "Timur", "Barat"]
N_CAB = len(CABANG)
DISKON, PPN, EPS, NUL = 0.15, 0.11, 1e-9, "\0"
F_ADA, F_LARIS, F_DISKON, F_LANGKA = 1, 2, 4, 8     # flag = bit mask
NAMA_FLAG = ["ADA", "LARIS", "DISKON", "LANGKA"]
BIT = {"int8": 8, "int16": 16, "int32": 32, "int64": 64}

kode_buku = [0] * MAKS_BUKU                                    # array 1D
judul_buku = [[NUL] * PJG_JUDUL for _ in range(MAKS_BUKU)]     # char array
stok_cabang = [[0] * N_CAB for _ in range(MAKS_BUKU)]          # matriks 2D
harga_buku = [0] * MAKS_BUKU
total_buku = [0] * MAKS_BUKU
flag_buku = [0] * MAKS_BUKU
n_buku = 0
n_aksi = 0

def input_angka(pesan, min_val, max_val):
    while True:                                    # do {
        try:
            nilai = int(input(pesan).strip())      # casting eksplisit str -> int
            if min_val <= nilai <= max_val:
                return nilai
            print(f"  ! Masukkan angka {min_val} sampai {max_val}.")
        except ValueError:
            print("  ! Input harus bilangan bulat.")   # } while (!valid)

def input_judul(pesan):
    while True:
        t = input(pesan).strip()
        if 0 < len(t) < PJG_JUDUL and all(c.isalnum() or c == " " for c in t):
            return t
        print(f"  ! Huruf/angka/spasi saja, 1-{PJG_JUDUL - 1} karakter.")

def garis(lebar):
    print("+" + "+".join("-" * (w + 2) for w in lebar) + "+")

def baris(sel, lebar, rata):
    print("|" + "|".join(" " + format(str(s), r + str(w)) + " "
                         for s, w, r in zip(sel, lebar, rata)) + "|")

def cek_batas(x, tipe):
    b = BIT[tipe]
    return -(1 << (b - 1)) <= x <= (1 << (b - 1)) - 1

def wrap_int(x, tipe):
    b = BIT[tipe]
    return (x + (1 << (b - 1))) % (1 << b) - (1 << (b - 1))

def ke_array(teks, ukuran):
    arr = [NUL] * ukuran
    for i in range(min(len(teks), ukuran - 1)):
        arr[i] = teks[i]
    return arr

def panjang(arr):                                  # seperti strlen()
    n = 0
    while n < len(arr) and arr[n] != NUL:
        n += 1
    return n

def ke_str(arr):
    return "".join(arr[:panjang(arr)])

def kapital(arr):
    h, awal = arr[:], True
    for i in range(panjang(h)):
        if h[i] == " ":
            awal = True
            continue
        if awal and "a" <= h[i] <= "z":
            h[i] = chr(ord(h[i]) - 32)             # casting eksplisit int -> char
        elif not awal and "A" <= h[i] <= "Z":
            h[i] = chr(ord(h[i]) + 32)
        awal = False
    return h

def balik(arr):
    h = arr[:]
    kiri, kanan = 0, panjang(h) - 1
    while kiri < kanan:
        h[kiri], h[kanan] = h[kanan], h[kiri]
        kiri += 1
        kanan -= 1
    return h

def mengandung(arr, kunci):
    n, m = panjang(arr), len(kunci)
    for i in range(n - m + 1):                     # nested loop
        j = 0
        while j < m and arr[i + j].lower() == kunci[j].lower():
            j += 1
        if m > 0 and j == m:
            return True
    return False

def jumlah_rek(arr, n, trace=False, d=0):
    """Jumlah n elemen pertama. Base case: n == 0 -> 0."""
    sp = "    " * d
    if trace:
        print(f"  {sp}PUSH jumlah_rek(n={n})")
    hasil = 0 if n == 0 else arr[n - 1] + jumlah_rek(arr, n - 1, trace, d + 1)   # n==0: BASE CASE
    if trace:
        print(f"  {sp}POP  n={n} -> {hasil}")
    return hasil

def pangkat_rek(basis, n):
    """basis ** n. Base case: n == 0 -> 1.0 (dipakai untuk denda berbunga)."""
    if n == 0:                                     # BASE CASE
        return 1.0
    return basis * pangkat_rek(basis, n - 1)

def hitung_harga_jual(harga, fl):
    faktor = (1.0 - DISKON) if (fl & F_DISKON) != 0 else 1.0
    return harga * faktor * (1.0 + PPN)            # int * float -> float (implisit)

def hitung_flag(tot, harga):
    fl = F_ADA if tot > 0 else 0
    if tot >= 40 and harga <= 100000:
        fl |= F_LARIS
    if tot >= 60 or (tot > 0 and harga >= 150000 and tot >= 20):
        fl |= F_DISKON
    if (fl & F_ADA) != 0 and tot <= 5:
        fl |= F_LANGKA
    return fl

def teks_flag(fl):
    d = [NAMA_FLAG[k] for k in range(4) if (fl & (1 << k)) != 0]
    return "+".join(d) if d else "-"

def proses(i):
    total_buku[i] = jumlah_rek(stok_cabang[i], N_CAB)
    if not cek_batas(total_buku[i], "int16"):
        print("  ! Peringatan: total stok melebihi int16.")
    flag_buku[i] = hitung_flag(total_buku[i], harga_buku[i])

def simpan(kd, jd, hrg, st):
    global n_buku
    i = n_buku
    kode_buku[i], harga_buku[i] = kd, hrg
    judul_buku[i] = kapital(ke_array(jd, PJG_JUDUL))
    stok_cabang[i] = st[:]
    proses(i)
    n_buku += 1

def kosong():
    if n_buku == 0:
        print("  Belum ada data buku.")
    return n_buku == 0

def tampil_data(urutan=None):
    if urutan is None:
        urutan = list(range(n_buku))
    lebar = [2, 5, 24, 5, 5, 5, 5, 11, 6]
    rata = [">", ">", "<", ">", ">", ">", ">", ">", "^"]
    garis(lebar)
    baris(["No", "Kode", "Judul"] + CABANG + ["Total", "Harga akhir", "Flag"], lebar, ["^"] * 9)
    garis(lebar)
    for pos in range(len(urutan)):                 # loop luar: baris matriks
        i = urutan[pos]
        sel = [pos + 1, kode_buku[i], ke_str(judul_buku[i])]
        for c in range(N_CAB):                     # loop dalam: kolom matriks
            sel.append(stok_cabang[i][c])
        sel += [total_buku[i], f"{hitung_harga_jual(harga_buku[i], flag_buku[i]):,.0f}",
                format(flag_buku[i], "04b")]
        baris(sel, lebar, rata)
    garis(lebar)

def cari_kode(target):
    """Linear Search. Return (indeks atau -1, jumlah elemen diperiksa)."""
    for i in range(n_buku):
        if kode_buku[i] == target:
            return i, i + 1
    return -1, n_buku

def cari_judul(kunci):
    """Linear Search (while): kumpulkan semua indeks yang cocok."""
    hasil, i = [], 0
    while i < n_buku:
        if mengandung(judul_buku[i], kunci):
            hasil.append(i)
        i += 1
    return hasil

def lebih_awal(a, b, naik):
    return a < b if naik else a > b

def bubble_sort(idx, kunci, naik):
    """Bubble Sort + flag swapped. Return (banding, tukar)."""
    n, banding, tukar = len(idx), 0, 0
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):                 # nested loop
            banding += 1
            if lebih_awal(kunci[idx[j + 1]], kunci[idx[j]], naik):
                idx[j], idx[j + 1] = idx[j + 1], idx[j]
                tukar += 1
                swapped = True
        if not swapped:
            break
    return banding, tukar

def selection_sort(idx, kunci, naik):
    """Selection Sort. Return (banding, tukar)."""
    n, banding, tukar = len(idx), 0, 0
    for i in range(n - 1):
        p = i
        for j in range(i + 1, n):
            banding += 1
            if lebih_awal(kunci[idx[j]], kunci[idx[p]], naik):
                p = j
        if p != i:
            idx[i], idx[p] = idx[p], idx[i]
            tukar += 1
    return banding, tukar

def tambah_buku():
    sisa = MAKS_BUKU - n_buku
    if sisa == 0:
        print("  Kapasitas data buku sudah penuh.")
        return
    jumlah = input_angka(f"Mau input berapa buku (1-{sisa})? ", 1, sisa)
    label, ditambah = "LANJUT", 0
    for ke in range(jumlah):                       # LOOP LUAR: tiap buku
        print(f"\n-- Data buku ke-{ke + 1} --")
        while True:                                # do-while: kode unik
            kd = input_angka("Kode buku (4 digit): ", 1000, 9999)
            if cari_kode(kd)[0] == -1:
                break
            print("  ! Kode sudah dipakai.")
        jd = input_judul("Judul buku: ")
        hrg = input_angka("Harga (Rp 1000-500000): ", 1000, 500000)
        st = [0] * N_CAB
        for c in range(N_CAB):                     # LOOP DALAM: tiap cabang
            st[c] = input_angka(f"Stok {CABANG[c]} (0-999, -1 batal): ", -1, 999)
            if st[c] == -1:
                label = "BATAL"                    # goto BATAL (keluar nested loop)
                break
        if label == "BATAL":
            break
        simpan(kd, jd, hrg, st)
        ditambah += 1
    # ---- label BATAL / SELESAI ----
    if label == "BATAL":
        print("  Input dibatalkan, data yang belum lengkap tidak disimpan.")
    print(f"  Ditambahkan: {ditambah}. Total buku: {n_buku}/{MAKS_BUKU}.")

def pilih_buku():
    for i in range(n_buku):
        print(f"   {i + 1}. {ke_str(judul_buku[i])}")
    return input_angka("Pilih nomor: ", 1, n_buku) - 1

def cari_buku():
    if kosong():
        return
    if input_angka("Cari berdasarkan 1.Kode 2.Judul: ", 1, 2) == 1:
        i, langkah = cari_kode(input_angka("Kode: ", 1000, 9999))
        print(f"  Elemen diperiksa: {langkah}/{n_buku}")
        hasil = [i] if i != -1 else []
    else:
        hasil = cari_judul(input_judul("Kata kunci judul: "))
    tampil_data(hasil) if hasil else print("  Buku tidak ditemukan.")

def urutkan_buku():
    if n_buku < 2:
        print("  Butuh minimal 2 buku.")
        return
    kunci = [harga_buku, total_buku][input_angka("Urutkan 1.Harga 2.Total stok: ", 1, 2) - 1]
    naik = input_angka("1.Ascending 2.Descending: ", 1, 2) == 1
    algo = input_angka("1.Bubble 2.Selection 3.Keduanya: ", 1, 3)
    idx = list(range(n_buku))                      # urutkan indeks, data asli utuh
    for nama, fn, aktif in (("Bubble Sort", bubble_sort, algo != 2),
                            ("Selection Sort", selection_sort, algo != 1)):
        if aktif:
            idx = list(range(n_buku))
            print(f"\n  {nama}:")
            b, t = fn(idx, kunci, naik)
            print(f"  -> perbandingan = {b}, penukaran = {t}")
    tampil_data(idx)

def jual_buku():
    if kosong():
        return
    i = pilih_buku()
    c = input_angka("Cabang (1.Pusat 2.Timur 3.Barat): ", 1, N_CAB) - 1
    tersedia = stok_cabang[i][c]
    if tersedia == 0:
        print("  Stok di cabang ini habis.")
        return
    jml = input_angka(f"Jumlah terjual (maks {tersedia}): ", 1, tersedia)
    stok_cabang[i][c] -= jml
    print(f"  Terjual {jml}. Total: Rp{jml * hitung_harga_jual(harga_buku[i], flag_buku[i]):,.0f}")
    proses(i)                                      # hitung ulang total & flag

def menu_judul():
    if kosong():
        return
    arr = judul_buku[pilih_buku()]
    print(f"  strlen = {panjang(arr)} | Besar: {ke_str(arr).upper()} | Balik: {ke_str(balik(arr))}")

def ekspr(teks, hasil):
    print(f"   {teks:<30} = {hasil!r:<10} ({type(hasil).__name__})")

def demo_tipe():
    print("[A] Batas kapasitas integer")
    for t in BIT:
        print(f"   {t:<6} {-(1 << (BIT[t] - 1)):>26,} s/d {(1 << (BIT[t] - 1)) - 1:>25,}")
    print(f"   Overflow int32: 2147483647+1 -> {wrap_int(2147483647 + 1, 'int32')} | "
          f"Underflow int8: -128-1 -> {wrap_int(-128 - 1, 'int8')}")
    print(f"   Total stok {total_buku[0]}: muat int8? {cek_batas(total_buku[0], 'int8')} | dipaksa int8 = {wrap_int(total_buku[0], 'int8')}")
    print("[B] Type casting")
    ekspr("100000 * 1.11 (implisit)", 100000 * 1.11)
    ekspr("int(9.99) | chr(ord('a')-32)", (int(9.99), chr(ord("a") - 32)))
    print("[C] Presisi floating-point")
    a = 0.1 + 0.2
    print(f"   0.1+0.2 = {a!r} | == 0.3? {a == 0.3} | selisih < EPS? {abs(a - 0.3) < EPS} | isclose? {math.isclose(a, 0.3)}")
    print("[D] Precedence & bitwise")
    ekspr("2 + 3 * 4 | 2 ** 3 ** 2", (2 + 3 * 4, 2 ** 3 ** 2))
    ekspr("1|2&3 vs (1|2)&3", (1 | 2 & 3, (1 | 2) & 3))
    x, y = 12, 10
    print(f"   12&10={x & y:04b} | 12|10={x | y:04b} | 12^10={x ^ y:04b} | ~12={~x} | "
          f"12<<2={x << 2} | 12>>2={x >> 2}")

def ubah_angka(formal):                            # parameter FORMAL (int immutable)
    formal += 100
    return formal                                  # nilai balik

def ubah_daftar(formal):                           # list mutable -> berubah di pemanggil
    formal.append(99)

def lokal():
    n_aksi = -1                                    # LOKAL, menyembunyikan global
    return n_aksi

def demo_memori():
    x = 7
    print(f"[A] x = 7 -> {type(x).__name__}", end="")
    x = x / 2
    print(f" | x = x/2 -> {type(x).__name__}", end="")
    x = "Rp" + str(int(x * 1000))
    print(f" | x = 'Rp'+str(..) -> {type(x).__name__}: {x}")
    print(f"[B] Scope: global={n_aksi}, lokal()={lokal()}, global tetap={n_aksi}")
    angka, daftar = 10, [1, 2, 3]
    hasil = ubah_angka(angka)
    ubah_daftar(daftar)
    print(f"[C] Aktual vs formal: angka tetap {angka}, return {hasil} | daftar jadi {daftar}")

def demo_rekursi():
    if kosong():
        return
    i = pilih_buku()
    print(f"\n  Stok per cabang: {stok_cabang[i]}\n  [A] Total stok (jumlah_rek) + call stack:")
    print(f"  Hasil = {jumlah_rek(stok_cabang[i], N_CAB, True)}")
    hari = input_angka("  [B] Denda berbunga 5%/hari, telat berapa hari [1-6]: ", 1, 6)
    print(f"  Faktor denda = {pangkat_rek(1.05, hari):.4f}")
    print(f"  (batas call stack Python = {sys.getrecursionlimit()}; tanpa base case -> RecursionError)")

MENU = {"TAMBAH": tambah_buku, "LIHAT": tampil_data, "CARI": cari_buku, "URUT": urutkan_buku,
        "JUAL": jual_buku, "JUDUL": menu_judul, "TIPE": demo_tipe,
        "MEMORI": demo_memori, "REKURSI": demo_rekursi}
LABEL = ["KELUAR", "TAMBAH", "LIHAT", "CARI", "URUT", "JUAL", "JUDUL", "TIPE", "MEMORI", "REKURSI"]

def main():
    global n_aksi
    for d in [(1001, "laskar pelangi", 85000, [30, 20, 15]), (1002, "bumi manusia", 120000, [10, 3, 2]),
              (1003, "atomic habits", 95000, [50, 40, 30]), (1004, "sejarah dunia kuno", 175000, [8, 6, 4])]:
        simpan(*d)
    label = "MENU"                                 # label awal
    while label != "SELESAI":
        if label == "MENU":
            print(f"\n=== INVENTARIS TOKO BUKU === (buku {n_buku}/{MAKS_BUKU}, aksi {n_aksi})")
            print("1.Tambah 2.Lihat 3.Cari 4.Urut 5.Jual 6.Judul 7.Tipe/presisi/bitwise")
            print("8.Memori & parameter 9.Rekursi 0.Keluar")
            label = LABEL[input_angka("Pilih menu: ", 0, 9)]      # goto <label>
        elif label == "JEDA":
            input("\nTekan Enter untuk kembali...")
            label = "MENU"                                         # goto MENU
        elif label == "KELUAR":
            label = "SELESAI" if input("Yakin keluar? (y/t): ").strip().lower() == "y" else "MENU"
        else:
            if label != "LIHAT" or not kosong():
                MENU[label]()
            n_aksi += 1
            label = "JEDA"                                         # goto JEDA
    print("Selesai, terima kasih.")

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram dihentikan oleh pengguna.")
