# -*- coding: utf-8 -*-
# =============================================================================
#  PROGRAM : SISTEM REKAP NILAI MAHASISWA (aplikasi konsol / text mode)
#  TUGAS   : Pemrograman Dasar 2026/1 - Tugas 1
#  NAMA    : Athallah Rafif        NIM : 2609116096
#  BAHASA  : Python 3 (satu file kode sumber)
# -----------------------------------------------------------------------------
#  PEMETAAN: loop -> baca_int/bubble_sort | array 1D/2D & char array -> nim[], nilai[][], nama[]
#  tipe/casting/bitwise/presisi -> demo_tipe() | memori & parameter -> demo_memori()
#  goto label -> main(), tambah_mahasiswa() | Linear Search -> cari_nim/cari_nama
#  Bubble & Selection Sort -> bubble_sort/selection_sort | rekursi -> jumlah_rek/maks_rek
# =============================================================================
import math
import sys

# ----------------------------- KONSTANTA -------------------------------------
MAKS_MHS = 10                       # kapasitas array statis
PANJANG_NAMA = 20                   # 19 huruf + 1 terminator NUL
JUM_KOMP = 4
NAMA_KOMP = ["Tugas", "UTS", "UAS", "Prak"]
BOBOT = [0.20, 0.25, 0.35, 0.20]    # total 100%
EPS = 1e-9                          # toleransi pembanding float
NUL = "\0"

# Flag status = bit mask pada satu integer
F_AKTIF, F_LULUS, F_BEASISWA, F_PERHATIAN = 1 << 0, 1 << 1, 1 << 2, 1 << 3
NAMA_FLAG = ["AKTIF", "LULUS", "BEASISWA", "PERHATIAN"]

# Kapasitas tipe integer bertanda (two's complement)
BIT = {"int8": 8, "int16": 16, "int32": 32, "int64": 64}

# ----------------------------- DATA GLOBAL -----------------------------------
nim = [0] * MAKS_MHS
nama = [[NUL] * PANJANG_NAMA for _ in range(MAKS_MHS)]     # array of char array
nilai = [[0] * JUM_KOMP for _ in range(MAKS_MHS)]          # matriks 2D
total = [0] * MAKS_MHS
akhir = [0.0] * MAKS_MHS
flag = [0] * MAKS_MHS
jumlah_mhs = 0
jumlah_aksi = 0

def judul(teks):
    print("\n" + "=" * 64 + "\n  " + teks + "\n" + "=" * 64)

def garis(lebar):
    print("+" + "+".join("-" * (w + 2) for w in lebar) + "+")

def baris(sel, lebar, rata):
    print("|" + "|".join(" " + format(str(s), r + str(w)) + " "
                         for s, w, r in zip(sel, lebar, rata)) + "|")

def baca_int(pesan, bawah, atas):
    while True:                                   # do {
        try:
            x = int(input(pesan).strip())         # casting eksplisit str -> int
            if bawah <= x <= atas:
                return x
            print(f"  ! Harus antara {bawah} dan {atas}.")
        except ValueError:
            print("  ! Masukkan bilangan bulat.")  # } while (!valid)

def baca_teks(pesan, maks):
    while True:
        t = input(pesan).strip()
        ok = 0 < len(t) <= maks
        for c in t:                               # validasi tiap karakter
            if not (c == " " or "a" <= c <= "z" or "A" <= c <= "Z"):
                ok = False
                break
        if ok:
            return t
        print(f"  ! Hanya huruf/spasi, 1-{maks} karakter.")

def cek_batas(x, tipe):
    b = BIT[tipe]
    return -(1 << (b - 1)) <= x <= (1 << (b - 1)) - 1

def wrap(x, tipe):
    b = BIT[tipe]
    return (x + (1 << (b - 1))) % (1 << b) - (1 << (b - 1))

def ke_array(teks, ukuran):
    arr = [NUL] * ukuran
    i = 0
    while i < len(teks) and i < ukuran - 1:
        arr[i] = teks[i]
        i += 1
    return arr

def panjang(arr):                                 # seperti strlen()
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
        else:
            if awal and "a" <= h[i] <= "z":
                h[i] = chr(ord(h[i]) - 32)        # casting eksplisit int -> char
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
    for i in range(n - m + 1):                    # loop luar: posisi awal
        j = 0
        while j < m and arr[i + j].lower() == kunci[j].lower():   # loop dalam
            j += 1
        if j == m and m > 0:
            return True
    return False

def jumlah_rek(arr, n, trace=False, d=0):
    """Jumlah n elemen pertama. Base case: n == 0 -> 0."""
    sp = "    " * d
    if trace:
        print(f"  {sp}PUSH jumlah_rek(n={n})")
    if n == 0:                                    # BASE CASE
        if trace:
            print(f"  {sp}POP  base case -> 0")
        return 0
    hasil = arr[n - 1] + jumlah_rek(arr, n - 1, trace, d + 1)
    if trace:
        print(f"  {sp}POP  n={n}: {arr[n - 1]} + sisa = {hasil}")
    return hasil

def maks_rek(arr, n, trace=False, d=0):
    """Nilai terbesar dari n elemen. Base case: n == 1 -> arr[0]."""
    sp = "    " * d
    if trace:
        print(f"  {sp}PUSH maks_rek(n={n})")
    if n == 1:                                    # BASE CASE
        if trace:
            print(f"  {sp}POP  base case -> {arr[0]}")
        return arr[0]
    sisa = maks_rek(arr, n - 1, trace, d + 1)
    hasil = arr[n - 1] if arr[n - 1] > sisa else sisa
    if trace:
        print(f"  {sp}POP  n={n}: max({arr[n - 1]}, {sisa}) = {hasil}")
    return hasil

def nilai_akhir(b):
    skor = 0.0
    for k in range(JUM_KOMP):
        skor += b[k] * BOBOT[k]                   # int * float -> float (implisit)
    return skor

def grade(s):
    # toleransi EPS agar tidak terkecoh error presisi float
    for batas, g in ((85, "A"), (75, "B"), (65, "C"), (55, "D")):
        if s >= batas - EPS:
            return g
    return "E"

def hitung_flag(skor, b):
    st = F_AKTIF
    minimum = min(b)
    if skor >= 65 - EPS:
        st |= F_LULUS
    if skor >= 85 - EPS and minimum >= 70:        # beasiswa
        st |= F_BEASISWA
    if (st & F_LULUS) == 0 or minimum < 50:       # kurung eksplisit (precedence)
        st |= F_PERHATIAN
    return st

def teks_status(st):
    daftar = [NAMA_FLAG[k] for k in range(1, 4) if (st & (1 << k)) != 0]
    return "+".join(daftar) if daftar else "-"

def proses(i):
    total[i] = jumlah_rek(nilai[i], JUM_KOMP)
    if not cek_batas(total[i], "int16"):
        print("  ! Peringatan: total melebihi int16.")
    akhir[i] = nilai_akhir(nilai[i])
    flag[i] = hitung_flag(akhir[i], nilai[i])

def simpan(n, nm, nl):
    global jumlah_mhs
    i = jumlah_mhs
    nim[i], nama[i] = n, kapital(ke_array(nm, PANJANG_NAMA))
    for k in range(JUM_KOMP):
        nilai[i][k] = nl[k]
    proses(i)
    jumlah_mhs += 1

def catat_aksi():
    global jumlah_aksi; jumlah_aksi += 1          # ubah variabel GLOBAL

def tampil_matriks(urut):
    lebar = [2, 10, 19, 5, 3, 3, 4, 5]
    rata = [">", "<", "<", ">", ">", ">", ">", ">"]
    garis(lebar)
    baris(["No", "NIM", "Nama"] + NAMA_KOMP + ["Total"], lebar, ["^"] * 8)
    garis(lebar)
    for pos in range(len(urut)):                  # loop luar: baris matriks
        i = urut[pos]
        sel = [pos + 1, nim[i], ke_str(nama[i])]
        for k in range(JUM_KOMP):                 # loop dalam: kolom matriks
            sel.append(nilai[i][k])
        baris(sel + [total[i]], lebar, rata)
    garis(lebar)

def tampil_rekap(urut):
    lebar = [2, 19, 6, 5, 4, 24]
    rata = [">", "<", ">", "^", "^", "<"]
    garis(lebar)
    baris(["No", "Nama", "Akhir", "Grade", "Flag", "Status"], lebar, ["^"] * 6)
    garis(lebar)
    for pos, i in enumerate(urut):
        baris([pos + 1, ke_str(nama[i]), f"{akhir[i]:.2f}", grade(akhir[i]),
               format(flag[i], "04b"), teks_status(flag[i])], lebar, rata)
    garis(lebar)

def cari_nim(target):
    """Linear Search. Return (indeks atau -1, jumlah elemen diperiksa)."""
    for i in range(jumlah_mhs):
        if nim[i] == target:
            return i, i + 1
    return -1, jumlah_mhs

def cari_nama(kunci):
    """Linear Search versi while: kumpulkan semua indeks yang cocok."""
    hasil, i = [], 0
    while i < jumlah_mhs:
        if mengandung(nama[i], kunci):
            hasil.append(i)
        i += 1
    return hasil

def lebih_awal(a, b, naik):
    return a < b if naik else a > b

def tampil_pass(idx, kunci, label):
    isi = ", ".join(f"{kunci[j]:.2f}" if isinstance(kunci[j], float) else str(kunci[j])
                    for j in idx)
    print(f"    {label}: [{isi}]")

def bubble_sort(idx, kunci, naik):
    """Bubble Sort (flag swapped) pada array indeks. Return (banding, tukar)."""
    n, banding, tukar = len(idx), 0, 0
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):                # nested loop
            banding += 1
            if lebih_awal(kunci[idx[j + 1]], kunci[idx[j]], naik):
                idx[j], idx[j + 1] = idx[j + 1], idx[j]
                tukar += 1
                swapped = True
        tampil_pass(idx, kunci, f"Pass {i + 1}")
        if not swapped:
            break
    return banding, tukar

def selection_sort(idx, kunci, naik):
    """Selection Sort pada array indeks. Return (banding, tukar)."""
    n, banding, tukar = len(idx), 0, 0
    for i in range(n - 1):
        p = i
        for j in range(i + 1, n):                 # cari elemen terkecil/terbesar
            banding += 1
            if lebih_awal(kunci[idx[j]], kunci[idx[p]], naik):
                p = j
        if p != i:
            idx[i], idx[p] = idx[p], idx[i]
            tukar += 1
        tampil_pass(idx, kunci, f"Pass {i + 1}")
    return banding, tukar

def kosong():
    if jumlah_mhs == 0:
        print("  Belum ada data.")
    return jumlah_mhs == 0

def pilih_mhs():
    for i in range(jumlah_mhs):
        print(f"   {i + 1}. {ke_str(nama[i])}")
    return baca_int("Pilih nomor: ", 1, jumlah_mhs) - 1

def tambah_mahasiswa():
    judul("TAMBAH DATA MAHASISWA")
    sisa = MAKS_MHS - jumlah_mhs
    if sisa == 0: return print(f"  Kapasitas array penuh ({MAKS_MHS}).")
    banyak = baca_int(f"Jumlah mahasiswa [1-{sisa}]: ", 1, sisa)
    label, ditambah = "LANJUT", 0
    for ke in range(banyak):                      # LOOP LUAR: tiap mahasiswa
        print(f"\n--- Mahasiswa ke-{ke + 1} ---")
        while True:                               # do-while: NIM unik
            n = baca_int("NIM (10 digit): ", 1000000000, 9999999999)
            if cari_nim(n)[0] == -1:
                break
            print("  ! NIM sudah terdaftar.")
        nm = baca_teks("Nama (maks 19 huruf): ", PANJANG_NAMA - 1)
        nl = [0] * JUM_KOMP
        for k in range(JUM_KOMP):                 # LOOP DALAM: tiap komponen
            nl[k] = baca_int(f"Nilai {NAMA_KOMP[k]} [0-100, -1=batal]: ", -1, 100)
            if nl[k] == -1:
                label = "BATAL"                   # goto BATAL (keluar nested loop)
                break
        if label == "BATAL":
            break
        simpan(n, nm, nl)
        ditambah += 1
    # ---- label BATAL / SELESAI ----
    if label == "BATAL":
        print("  Input dibatalkan, data yang belum lengkap tidak disimpan.")
    print(f"  Ditambahkan: {ditambah}. Data sekarang: {jumlah_mhs}/{MAKS_MHS}.")

def menu_matriks():
    judul("MATRIKS NILAI (array 2 dimensi)")
    if not kosong():
        tampil_matriks(list(range(jumlah_mhs)))

def menu_rekap():
    judul("REKAP HASIL & FLAG STATUS")
    if kosong(): return
    tampil_rekap(list(range(jumlah_mhs)))
    rata = sum(akhir[:jumlah_mhs]) / jumlah_mhs   # pembagian float
    lulus = sum(1 for i in range(jumlah_mhs) if (flag[i] & F_LULUS) != 0)
    print(f"  Rata-rata: {rata:.2f} (dibulatkan {int(rata + 0.5)}) | "
          f"Tertinggi: {max(akhir[:jumlah_mhs]):.2f} | Terendah: {min(akhir[:jumlah_mhs]):.2f}")
    print(f"  Lulus: {lulus}/{jumlah_mhs} ({lulus * 100.0 / jumlah_mhs:.1f}%)")

def menu_cari():
    judul("CARI MAHASISWA (LINEAR SEARCH)")
    if kosong(): return
    if baca_int("1. Berdasarkan NIM  2. Berdasarkan nama [1-2]: ", 1, 2) == 1:
        i, langkah = cari_nim(baca_int("NIM: ", 1, 9999999999))
        print(f"  Elemen diperiksa: {langkah}/{jumlah_mhs}")
        hasil = [i] if i != -1 else []
    else:
        hasil = cari_nama(baca_teks("Kata kunci: ", PANJANG_NAMA - 1))
    if hasil:
        tampil_rekap(hasil)
    else:
        print("  Tidak ditemukan.")

def menu_urut():
    judul("URUTKAN DATA (BUBBLE / SELECTION SORT)")
    if jumlah_mhs < 2: return print("  Minimal 2 data.")
    kunci = [akhir, total, nim][baca_int("Kunci: 1.Nilai akhir 2.Total 3.NIM [1-3]: ", 1, 3) - 1]
    naik = baca_int("1. Naik  2. Turun [1-2]: ", 1, 2) == 1
    algo = baca_int("1. Bubble  2. Selection  3. Keduanya [1-3]: ", 1, 3)
    idx = list(range(jumlah_mhs))                 # sort indeks, data asli utuh
    for nm, fungsi, aktif in (("Bubble Sort", bubble_sort, algo in (1, 3)),
                              ("Selection Sort", selection_sort, algo in (2, 3))):
        if aktif:
            idx = list(range(jumlah_mhs))
            print(f"\n  {nm}:")
            tampil_pass(idx, kunci, "Awal  ")
            b, t = fungsi(idx, kunci, naik)
            print(f"  -> perbandingan = {b}, penukaran = {t}")
    tampil_rekap(idx)

def menu_nama():
    judul("MANIPULASI NAMA (CHAR ARRAY)")
    if kosong(): return
    arr = nama[pilih_mhs()]
    n = panjang(arr)
    print("  Indeks: " + "".join(f"{i:>5}" for i in range(n + 1)))
    print("  Isi    : " + "".join(f"{repr(arr[i]) if arr[i] != NUL else chr(39) + '0' + chr(39):>5}"
                                  for i in range(n + 1)))
    print(f"  strlen: {n} | Besar: {ke_str(arr).upper()} | Balik: {ke_str(balik(arr))}")

def menu_flag():
    judul("KELOLA FLAG STATUS (BITWISE)")
    if kosong(): return
    i = pilih_mhs()
    print(f"  Flag sekarang: {flag[i]:04b} ({teks_status(flag[i])})")
    print("  " + " | ".join(f"{k + 1}.{NAMA_FLAG[k]} {1 << k:04b}" for k in range(4)))
    op = baca_int("1.SET(|=) 2.CLEAR(&=~) 3.TOGGLE(^=) [1-3]: ", 1, 3)
    mask = 1 << (baca_int("Flag [1-4]: ", 1, 4) - 1)
    sebelum = flag[i]
    if op == 1:
        flag[i] |= mask
    elif op == 2:
        flag[i] &= ~mask
    else:
        flag[i] ^= mask
    print(f"  sebelum {sebelum:04b} -> sesudah {flag[i]:04b} ({teks_status(flag[i])})")
    gab = F_AKTIF | F_LULUS          # uji beberapa flag sekaligus
    print(f"  AKTIF & LULUS? {(flag[i] & gab) == gab}")

def ekspr(teks, hasil):
    print(f"   {teks:<26} = {hasil!r:<10} ({type(hasil).__name__})")

def demo_tipe():
    judul("TIPE DATA, CASTING, PRESISI, OPERATOR & BITWISE")
    print("[A] Batas kapasitas integer")
    for t in BIT:
        print(f"   {t:<6} {-(1 << (BIT[t] - 1)):>26,} s/d {(1 << (BIT[t] - 1)) - 1:>25,}")
    print(f"   Overflow int32: 2147483647+1 -> {wrap(2147483647 + 1, 'int32')} | "
          f"Underflow int8: -128-1 -> {wrap(-128 - 1, 'int8')}")
    for i in range(jumlah_mhs):
        print(f"   Total {ke_str(nama[i]):<15}{total[i]:>4} muat int8? "
              f"{cek_batas(total[i], 'int8')} | dipaksa int8 = {wrap(total[i], 'int8')}")
    print("\n[B] Type casting")
    ekspr("5 + 2.5 (implisit)", 5 + 2.5)
    ekspr("int(-9.99) (eksplisit)", int(-9.99))
    ekspr("chr(ord('A') + 1)", chr(ord("A") + 1))
    print("\n[C] Presisi floating-point")
    a, b = 0.1, 0.2
    print(f"   0.1 + 0.2 = {a + b!r} | == 0.3? {a + b == 0.3} | "
          f"abs(selisih) < EPS? {abs(a + b - 0.3) < EPS} | isclose? {math.isclose(a + b, 0.3)}")
    s = sum([0.1] * 10)
    print(f"   0.1 dijumlah 10x = {s!r} (== 1.0? {s == 1.0})")
    print("\n[D] Precedence & bitwise")
    ekspr("2 + 3 * 4", 2 + 3 * 4)
    ekspr("5 | 2 & 3 vs (5|2)&3", (5 | 2 & 3, (5 | 2) & 3))
    x, y = 12, 10
    print(f"   12 & 10 = {x & y:04b} | 12 | 10 = {x | y:04b} | 12 ^ 10 = {x ^ y:04b} | "
          f"~12 = {~x} | 12 << 2 = {x << 2} | 12 >> 2 = {x >> 2}")

def ubah_angka(formal):                           # parameter FORMAL (int immutable)
    formal += 100
    return formal                                 # nilai balik

def ubah_daftar(formal):                          # list mutable -> ikut berubah
    formal.append(99)

def lokal():
    jumlah_aksi = -1                              # LOKAL, menyembunyikan global
    return jumlah_aksi

def demo_memori():
    judul("VARIABEL DINAMIS, MEMORI FUNGSI & PARAMETER")
    print("[A] Tipe variabel berubah saat runtime")
    x = 10
    print(f"   x = 10          -> {x!r} {type(x).__name__}")
    x = x * 2.5
    print(f"   x = x * 2.5     -> {x!r} {type(x).__name__}")
    x = str(int(x)) + " poin"
    print(f"   x = str(int(x)) -> {x!r} {type(x).__name__}")
    print(f"\n[B] Scope: global={jumlah_aksi}, lokal()={lokal()}, global tetap={jumlah_aksi}")
    print("\n[C] Parameter aktual vs formal")
    angka, daftar = 10, [1, 2, 3]
    hasil = ubah_angka(angka)
    ubah_daftar(daftar)
    print(f"   angka tetap {angka}, return {hasil} | daftar jadi {daftar}")

def demo_rekursi():
    judul("REKURSI & CALL STACK")
    if kosong(): return
    i = pilih_mhs()
    print(f"\n  Nilai: {nilai[i]}\n  [A] Total (jumlah_rek):")
    print(f"  Hasil = {jumlah_rek(nilai[i], JUM_KOMP, True)}\n  [B] Maksimum (maks_rek):")
    print(f"  Hasil = {maks_rek(nilai[i], JUM_KOMP, True)}")
    print(f"  (batas call stack Python = {sys.getrecursionlimit()}; tanpa base case -> RecursionError)")

MENU = {"TAMBAH": tambah_mahasiswa, "MATRIKS": menu_matriks, "REKAP": menu_rekap,
        "CARI": menu_cari, "URUT": menu_urut, "NAMA": menu_nama, "FLAG": menu_flag,
        "TIPE": demo_tipe, "MEMORI": demo_memori, "REKURSI": demo_rekursi}
LABEL = ["KELUAR", "TAMBAH", "MATRIKS", "REKAP", "CARI", "URUT", "NAMA",
         "FLAG", "TIPE", "MEMORI", "REKURSI"]

def main():
    for d in [(2609115001, "budi santoso", [80, 75, 85, 90]),
              (2609115002, "siti rahma", [95, 88, 92, 90]),
              (2609115003, "andi pratama", [60, 45, 55, 70]),
              (2609115004, "dewi lestari", [85, 85, 85, 85])]:
        simpan(*d)
    label = "MENU"                                # label awal
    while label != "SELESAI":
        if label == "MENU":
            judul("SISTEM REKAP NILAI MAHASISWA")
            print(f"  Data: {jumlah_mhs}/{MAKS_MHS} | Aksi: {jumlah_aksi}")
            print("  1.Tambah 2.Matriks 3.Rekap 4.Cari 5.Urut 6.Nama 7.Flag")
            print("  8.Tipe data/presisi/bitwise 9.Memori & parameter 10.Rekursi 0.Keluar")
            label = LABEL[baca_int("Pilih [0-10]: ", 0, 10)]      # goto <label>
        elif label == "JEDA":
            input("\nTekan Enter untuk kembali ke menu...")
            label = "MENU"                                        # goto MENU
        elif label == "KELUAR":
            label = "SELESAI" if input("Yakin keluar? (y/t): ").strip().lower() == "y" else "MENU"
        else:
            MENU[label]()
            catat_aksi()
            label = "JEDA"                                        # goto JEDA
    print("\nTerima kasih. Sampai jumpa!")

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram dihentikan oleh pengguna.")
