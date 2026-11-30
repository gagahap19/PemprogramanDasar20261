import sys
import math
import inspect
from decimal import Decimal, getcontext

# ----------------------------------------------------------------------
# KONSTANTA
# ----------------------------------------------------------------------
KAPASITAS = 10          # jumlah maksimum barang (ukuran array tetap)
JUMLAH_BULAN = 4        # kolom matriks penjualan
PANJANG_NAMA = 15       # ukuran maksimum char array nama

# Flag status (pengkodean fitur memakai bit)
FLAG_AKTIF = 0b0001     # bit 0
FLAG_DISKON = 0b0010    # bit 1
FLAG_IMPOR = 0b0100     # bit 2
FLAG_RAPUH = 0b1000     # bit 3
MASK_FLAG = 0b1111      # hanya 4 bit yang valid
DAFTAR_FLAG = [
    (FLAG_AKTIF, "AKTIF"),
    (FLAG_DISKON, "DISKON"),
    (FLAG_IMPOR, "IMPOR"),
    (FLAG_RAPUH, "RAPUH"),
]

BATAS_STOK_UINT16 = 65535   # stok disimpan seperti tipe unsigned 16-bit

# ----------------------------------------------------------------------
# DATA (array paralel 1D + matriks 2D)
# ----------------------------------------------------------------------
kode_brg = [0] * KAPASITAS
nama_brg = [[] for _ in range(KAPASITAS)]   # tiap elemen = char array (list of str 1 huruf)
stok_brg = [0] * KAPASITAS
harga_brg = [0.0] * KAPASITAS
flag_brg = [0] * KAPASITAS
penjualan = [[0] * JUMLAH_BULAN for _ in range(KAPASITAS)]  # matriks KAPASITAS x JUMLAH_BULAN
jumlah_brg = 0


# ======================================================================
# 1. CHAR ARRAY & MANIPULASI STRING
# ======================================================================
def teks_ke_chararray(teks, panjang_maks=PANJANG_NAMA):
    """Ubah string menjadi char array (dipotong sesuai kapasitas)."""
    hasil = []
    for ch in teks:
        if len(hasil) >= panjang_maks:
            break
        hasil.append(ch)
    return hasil


def chararray_ke_teks(arr):
    """Gabungkan char array menjadi string."""
    teks = ""
    for ch in arr:
        teks += ch
    return teks


def huruf_besar(arr):
    """Kapital manual lewat kode ASCII: 'a'(97)..'z'(122) dikurangi 32."""
    hasil = []
    for ch in arr:
        if 'a' <= ch <= 'z':
            hasil.append(chr(ord(ch) - 32))
        else:
            hasil.append(ch)
    return hasil


def huruf_kecil(arr):
    hasil = []
    for ch in arr:
        if 'A' <= ch <= 'Z':
            hasil.append(chr(ord(ch) + 32))
        else:
            hasil.append(ch)
    return hasil


def balik_chararray(arr):
    """Membalik char array di tempat dengan teknik dua penunjuk (two pointer)."""
    kiri, kanan = 0, len(arr) - 1
    while kiri < kanan:
        arr[kiri], arr[kanan] = arr[kanan], arr[kiri]
        kiri += 1
        kanan -= 1
    return arr


def hitung_vokal(arr):
    jumlah = 0
    for ch in huruf_kecil(arr):
        if ch in "aiueo":
            jumlah += 1
    return jumlah


def sama_abaikan_kapital(a, b):
    """Bandingkan dua char array tanpa memperhatikan huruf besar/kecil."""
    if len(a) != len(b):
        return False
    a2, b2 = huruf_kecil(a), huruf_kecil(b)
    for i in range(len(a2)):
        if a2[i] != b2[i]:
            return False
    return True


def lebih_kecil(a, b):
    """Urutan leksikografis dua char array (a < b ?)."""
    a2, b2 = huruf_kecil(a), huruf_kecil(b)
    panjang = min(len(a2), len(b2))
    for i in range(panjang):
        if a2[i] != b2[i]:
            return ord(a2[i]) < ord(b2[i])
    return len(a2) < len(b2)


def menu_manipulasi_string():
    print("\n--- MANIPULASI STRING (CHAR ARRAY) ---")
    if jumlah_brg == 0:
        print("Belum ada data.")
        return
    for i in range(jumlah_brg):
        asli = nama_brg[i]
        print(f"[{i + 1}] asli   : {chararray_ke_teks(asli)}")
        print(f"    BESAR  : {chararray_ke_teks(huruf_besar(asli))}")
        print(f"    dibalik: {chararray_ke_teks(balik_chararray(asli[:]))}")  # [:] = salinan
        print(f"    vokal  : {hitung_vokal(asli)} dari {len(asli)} karakter")


# ======================================================================
# 2. BATAS TIPE PRIMITIF, TYPE CASTING, OPERATOR
# ======================================================================
def cek_batas(nilai, bit, bertanda=True):
    """True bila nilai muat dalam integer 'bit' bit (meniru tipe primitif C/Java)."""
    if bertanda:
        minimum, maksimum = -(1 << (bit - 1)), (1 << (bit - 1)) - 1
    else:
        minimum, maksimum = 0, (1 << bit) - 1
    return minimum <= nilai <= maksimum


def wrap_int(nilai, bit):
    """Simulasi overflow integer bertanda 'bit' bit (nilai 'berputar')."""
    rentang = 1 << bit
    batas = 1 << (bit - 1)
    return ((nilai + batas) % rentang) - batas


def demo_tipe_data():
    print("\n--- BATAS TIPE DATA & TYPE CASTING ---")
    print("Batas integer (bertanda):")
    for bit in (8, 16, 32, 64):
        print(f"  int{bit:<2} : {-(1 << (bit - 1)):>25,} s/d {(1 << (bit - 1)) - 1:>25,}")
    print("Cek kapasitas:")
    for nilai, bit, tanda in [(200, 8, True), (200, 8, False), (70000, 16, False), (2**31, 32, True)]:
        jenis = "signed" if tanda else "unsigned"
        status = "MUAT" if cek_batas(nilai, bit, tanda) else "OVERFLOW"
        print(f"  {nilai:>12,} dalam {jenis} {bit}-bit -> {status}")
    print(f"Simulasi wrap-around: int8 127+1 = {wrap_int(127 + 1, 8)} | uint-like 255+1 -> {(255 + 1) % 256}")

    print("\nType casting IMPLISIT (otomatis oleh Python):")
    a, b = 5, 2.5
    print(f"  int + float : {a} + {b} = {a + b} -> {type(a + b).__name__}")
    print(f"  bool + int  : True + 1 = {True + 1} -> {type(True + 1).__name__}")
    print(f"  int / int   : 7 / 2 = {7 / 2} -> {type(7 / 2).__name__}  (// = {7 // 2})")

    print("Type casting EKSPLISIT (dipaksa programmer):")
    print(f"  int(3.99)       = {int(3.99)}   (dipotong, bukan dibulatkan)")
    print(f"  round(3.99)     = {round(3.99)}")
    print(f"  float('2.50')   = {float('2.50')}")
    print(f"  int('1011', 2)  = {int('1011', 2)}  (biner -> desimal)")
    print(f"  str(123)+'0'   = {str(123) + '0'}")
    print(f"  chr(65)/ord('A')= {chr(65)} / {ord('A')}")
    print(f"  bool('') / bool('x') = {bool('')} / {bool('x')}")


def demo_operator():
    print("\n--- ARITMETIKA, LOGIKA, BITWISE & PRESEDENSI ---")
    a, b, c = 6, 3, 2
    print(f"a={a} b={b} c={c}")
    print(f"  a + b * c        = {a + b * c}      (* lebih dulu dari +)")
    print(f"  (a + b) * c      = {(a + b) * c}")
    print(f"  a ** c ** 2      = {a ** c ** 2}   (** asosiatif kanan: 6**(2**2))")
    print(f"  -a ** 2          = {-a ** 2}     (** lebih dulu dari minus unary)")
    print(f"  a // b % c       = {a // b % c}      ((6//3) % 2)")
    print(f"  1 + 2 << 3       = {1 + 2 << 3}     (+ lebih dulu dari <<: (1+2)<<3)")
    print(f"  a & b | c        = {a & b | c}      (& lebih dulu dari |: (6&3)|2)")
    print(f"  a | b ^ c & 1    = {a | b ^ c & 1}      (& > ^ > |)")
    print(f"  a & 2 == 2       = {a & 2 == 2}   (di Python: (a&2)==2; di bahasa C beda!)")
    print(f"  not a > b and c  = {not a > b and c}  (not > and > or)")
    print(f"  a > b or c < 1 and False = {a > b or c < 1 and False}")
    print("Bitwise dasar pada 0b0110 (6) dan 0b0011 (3):")
    print(f"  AND  : {format(a & b, '04b')} | OR : {format(a | b, '04b')} | XOR: {format(a ^ b, '04b')}")
    print(f"  NOT 6 & 0xF: {format(~a & 0xF, '04b')} | <<1: {format(a << 1, '05b')} | >>1: {format(a >> 1, '04b')}")


# ======================================================================
# 3. FLOATING-POINT
# ======================================================================
def hitung_harga_akhir(harga, diskon_persen, ppn_persen):
    """Harga setelah diskon lalu PPN. Dibulatkan 2 digit agar akurasi tampilan terjaga."""
    nilai = harga * (1 - diskon_persen / 100) * (1 + ppn_persen / 100)
    return round(nilai, 2)


def hitung_harga_akhir_presisi(harga, diskon_persen, ppn_persen):
    """Versi Decimal (presisi desimal tepat) sebagai pembanding."""
    getcontext().prec = 28
    h = Decimal(str(harga))
    return h * (1 - Decimal(str(diskon_persen)) / 100) * (1 + Decimal(str(ppn_persen)) / 100)


def demo_float():
    print("\n--- AKURASI PRESISI FLOATING-POINT ---")
    x = 0.1 + 0.2
    print(f"0.1 + 0.2            = {x!r}")
    print(f"0.1 + 0.2 == 0.3 ?   {x == 0.3}   <- jebakan biner")
    print(f"abs(x-0.3) < 1e-9 ?  {abs(x - 0.3) < 1e-9}")
    print(f"math.isclose(x, 0.3) {math.isclose(x, 0.3)}")
    print(f"Decimal('0.1')+Decimal('0.2') == Decimal('0.3') ? "
          f"{Decimal('0.1') + Decimal('0.2') == Decimal('0.3')}")
    total = 0.0
    for _ in range(10):          # akumulasi galat
        total += 0.1
    print(f"10 x 0.1 (loop)      = {total!r}  (sum==1.0 ? {total == 1.0})")
    print(f"round(2.675, 2)      = {round(2.675, 2)}  (bukan 2.68 karena representasi biner)")
    if jumlah_brg > 0:
        idx = 0
        h = harga_brg[idx]
        print(f"\nBarang '{chararray_ke_teks(nama_brg[idx])}' harga {h:,.2f}, diskon 12.5%, PPN 11%:")
        print(f"  float   : {hitung_harga_akhir(h, 12.5, 11):,.2f}")
        print(f"  Decimal : {hitung_harga_akhir_presisi(h, 12.5, 11):,.4f}")


# ======================================================================
# 4. FUNGSI, MEMORI, VARIABEL DINAMIS
# ======================================================================
def ubah_parameter(angka, daftar, teks):
    """angka/teks IMUTABLE (salinan referensi baru bila diubah), daftar MUTABLE (objek sama)."""
    print(f"   [dalam fungsi] id awal  angka={id(angka)} daftar={id(daftar)}")
    angka += 100            # membuat objek int baru
    daftar.append(999)      # mengubah objek asli milik pemanggil
    teks = teks + "!"       # membuat string baru
    print(f"   [dalam fungsi] id akhir angka={id(angka)} daftar={id(daftar)}")
    return angka, teks      # return value (tuple)


def demo_memori_fungsi():
    print("\n--- ALOKASI MEMORI SAAT FUNGSI DIEKSEKUSI ---")
    n = 5                    # parameter AKTUAL
    lst = [1, 2, 3]
    s = "stok"
    print(f"Sebelum: n={n}, lst={lst}, s='{s}'")
    print(f"   id aktual  n={id(n)} lst={id(lst)}")
    n2, s2 = ubah_parameter(n, lst, s)     # n,lst,s = aktual ; angka,daftar,teks = formal
    print(f"Sesudah: n={n} (tetap), lst={lst} (berubah!), s='{s}' (tetap)")
    print(f"Nilai balik: n2={n2}, s2='{s2}'")
    print("Setiap pemanggilan fungsi membuat 'stack frame' baru berisi variabel lokal;")
    print("frame dilepas begitu fungsi return.")
    print(f"Kedalaman stack saat ini (di dalam demo): {len(inspect.stack())} frame")


def demo_variabel_dinamis():
    print("\n--- PERILAKU VARIABEL DINAMIS ---")
    v = 10
    print(f"v = {v!r:<12} tipe={type(v).__name__:<6} id={id(v)}")
    v = v * 1.5
    print(f"v = {v!r:<12} tipe={type(v).__name__:<6} id={id(v)}  (int -> float)")
    v = "sepuluh"
    print(f"v = {v!r:<12} tipe={type(v).__name__:<6} id={id(v)}  (float -> str)")
    v = [1, 2]
    print(f"v = {v!r:<12} tipe={type(v).__name__:<6} id={id(v)}  (str -> list)")
    w = v                    # alias, bukan salinan
    w.append(3)
    print(f"w = v lalu w.append(3): v={v}, v is w -> {v is w}")
    w = v[:]                 # salinan
    w.append(4)
    print(f"w = v[:] lalu w.append(4): v={v}, w={w}, v is w -> {v is w}")
    print(f"sys.getsizeof(int)={sys.getsizeof(1)} byte, list kosong={sys.getsizeof([])} byte")


# ======================================================================
# 5. PENCARIAN & PENGURUTAN
# ======================================================================
def cari_linear_kode(kode_cari):
    """Linear Search berdasarkan kode. Return (indeks atau -1, jumlah perbandingan)."""
    banding = 0
    for i in range(jumlah_brg):
        banding += 1
        if kode_brg[i] == kode_cari:
            return i, banding
    return -1, banding


def cari_linear_nama(nama_cari):
    """Linear Search nama (char array) - mengembalikan semua indeks yang cocok sebagian."""
    hasil = []
    kunci = huruf_kecil(teks_ke_chararray(nama_cari))
    for i in range(jumlah_brg):
        nama = huruf_kecil(nama_brg[i])
        # pencocokan substring manual (nested loop)
        for mulai in range(len(nama) - len(kunci) + 1):
            cocok = True
            for k in range(len(kunci)):
                if nama[mulai + k] != kunci[k]:
                    cocok = False
                    break
            if cocok:
                hasil.append(i)
                break
    return hasil


def tukar(i, j):
    """Menukar seluruh data dua barang (array paralel + baris matriks)."""
    kode_brg[i], kode_brg[j] = kode_brg[j], kode_brg[i]
    nama_brg[i], nama_brg[j] = nama_brg[j], nama_brg[i]
    stok_brg[i], stok_brg[j] = stok_brg[j], stok_brg[i]
    harga_brg[i], harga_brg[j] = harga_brg[j], harga_brg[i]
    flag_brg[i], flag_brg[j] = flag_brg[j], flag_brg[i]
    penjualan[i], penjualan[j] = penjualan[j], penjualan[i]


def kunci_urut(i, kunci):
    if kunci == "harga":
        return harga_brg[i]
    if kunci == "stok":
        return stok_brg[i]
    return kode_brg[i]


def bubble_sort(kunci="harga", naik=True):
    """Bubble Sort dengan optimasi 'swapped'. Return (jumlah banding, jumlah tukar)."""
    banding = tukar_n = 0
    n = jumlah_brg
    for lewat in range(n - 1):
        ada_tukar = False
        for j in range(n - 1 - lewat):          # nested loop
            banding += 1
            a, b = kunci_urut(j, kunci), kunci_urut(j + 1, kunci)
            if (a > b) if naik else (a < b):
                tukar(j, j + 1)
                tukar_n += 1
                ada_tukar = True
        if not ada_tukar:
            break
    return banding, tukar_n


def selection_sort_nama():
    """Selection Sort berdasarkan nama (char array), A-Z."""
    banding = tukar_n = 0
    n = jumlah_brg
    for i in range(n - 1):
        terkecil = i
        for j in range(i + 1, n):
            banding += 1
            if lebih_kecil(nama_brg[j], nama_brg[terkecil]):
                terkecil = j
        if terkecil != i:
            tukar(i, terkecil)
            tukar_n += 1
    return banding, tukar_n


# ======================================================================
# 6. REKURSI + CALL STACK
# ======================================================================
def jumlah_rekursif(daftar, n, kedalaman=0, jejak=True):
    """Menjumlahkan n elemen pertama 'daftar' secara rekursif.
    Base case : n == 0 -> 0
    Rekursi   : daftar[n-1] + jumlah_rekursif(daftar, n-1)"""
    spasi = "  " * kedalaman
    if jejak:
        print(f"{spasi}-> jumlah_rekursif(n={n})  [frame ke-{kedalaman + 1}]")
    if n == 0:                                   # BASE CASE
        if jejak:
            print(f"{spasi}<- base case, return 0")
        return 0
    hasil = daftar[n - 1] + jumlah_rekursif(daftar, n - 1, kedalaman + 1, jejak)
    if jejak:
        print(f"{spasi}<- return {hasil}  (= {daftar[n - 1]} + sisa)")
    return hasil


def proyeksi_harga(harga, inflasi_persen, tahun, kedalaman=0):
    """Harga setelah 'tahun' tahun dengan inflasi. Base case: tahun == 0."""
    spasi = "  " * kedalaman
    print(f"{spasi}-> proyeksi_harga(harga={harga:,.2f}, tahun={tahun})")
    if tahun == 0:                               # BASE CASE
        print(f"{spasi}<- base case, return {harga:,.2f}")
        return harga
    hasil = proyeksi_harga(harga * (1 + inflasi_persen / 100), inflasi_persen, tahun - 1, kedalaman + 1)
    print(f"{spasi}<- return {hasil:,.2f}")
    return hasil


# ======================================================================
# 7. INPUT AMAN
# ======================================================================
def baca_int(pesan, minimum, maksimum):
    """Perulangan do-while: ulangi sampai input valid dan di dalam rentang."""
    while True:
        mentah = input(pesan).strip()
        try:
            nilai = int(mentah)                   # casting eksplisit
        except ValueError:
            print("  ! Harus berupa bilangan bulat.")
            continue
        if cek_batas(nilai, 64) and minimum <= nilai <= maksimum:
            return nilai
        print(f"  ! Nilai harus {minimum}..{maksimum}.")


def baca_float(pesan, minimum):
    while True:
        try:
            nilai = float(input(pesan).strip().replace(",", "."))
        except ValueError:
            print("  ! Harus berupa angka.")
            continue
        if math.isfinite(nilai) and nilai >= minimum:
            return nilai
        print(f"  ! Nilai minimal {minimum}.")


def baca_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("  ! Tidak boleh kosong.")


# ======================================================================
# 8. TAMPILAN (I/O berformat)
# ======================================================================
def nama_flag(nilai):
    daftar = [label for bit, label in DAFTAR_FLAG if nilai & bit]
    return ",".join(daftar) if daftar else "-"


def garis(panjang=78, ch="="):
    print(ch * panjang)


def tampil_tabel():
    print("\n" + " DAFTAR BARANG ".center(78, "="))
    if jumlah_brg == 0:
        print("(kosong)")
        return
    print(f"{'No':<3}|{'Kode':>5}|{'Nama':<15}|{'Stok':>6}|{'Harga (Rp)':>14}|{'Flag':<4}|{'Status':<18}")
    garis(78, "-")
    for i in range(jumlah_brg):
        print(f"{i + 1:<3}|{kode_brg[i]:>5}|{chararray_ke_teks(nama_brg[i]):<15}|{stok_brg[i]:>6}|"
              f"{harga_brg[i]:>14,.2f}|{format(flag_brg[i], '04b'):<4}|{nama_flag(flag_brg[i]):<18}")
    garis(78, "-")
    print(f"Terisi {jumlah_brg}/{KAPASITAS} slot ({jumlah_brg * 100 / KAPASITAS:.0f}%)")


def tampil_matriks():
    print("\n" + " MATRIKS PENJUALAN (unit/bulan) ".center(78, "="))
    if jumlah_brg == 0:
        print("(kosong)")
        return
    judul = f"{'Barang':<15}"
    for b in range(JUMLAH_BULAN):
        judul += f"{'Bln ' + str(b + 1):>9}"
    judul += f"{'Total':>9}"
    print(judul)
    garis(len(judul), "-")
    total_kolom = [0] * JUMLAH_BULAN
    for i in range(jumlah_brg):                   # nested loop baris x kolom
        baris = f"{chararray_ke_teks(nama_brg[i]):<15}"
        total_baris = 0
        for b in range(JUMLAH_BULAN):
            baris += f"{penjualan[i][b]:>9}"
            total_baris += penjualan[i][b]
            total_kolom[b] += penjualan[i][b]
        print(baris + f"{total_baris:>9}")
    garis(len(judul), "-")
    akhir = f"{'TOTAL':<15}"
    for b in range(JUMLAH_BULAN):
        akhir += f"{total_kolom[b]:>9}"
    print(akhir + f"{sum(total_kolom):>9}")


# ======================================================================
# 9. OPERASI DATA
# ======================================================================
def tambah_barang(kode, nama, stok, harga, flag=FLAG_AKTIF, jual=None):
    """Return True bila berhasil. Validasi kapasitas & batas tipe."""
    global jumlah_brg
    if jumlah_brg >= KAPASITAS:
        print("  ! Kapasitas penuh.")
        return False
    if not cek_batas(stok, 16, bertanda=False):
        print(f"  ! Stok {stok} melebihi batas uint16 (0..{BATAS_STOK_UINT16}).")
        return False
    if cari_linear_kode(kode)[0] != -1:
        print("  ! Kode sudah dipakai.")
        return False
    kode_brg[jumlah_brg] = kode
    nama_brg[jumlah_brg] = teks_ke_chararray(nama)
    stok_brg[jumlah_brg] = stok
    harga_brg[jumlah_brg] = float(harga)          # casting eksplisit ke float
    flag_brg[jumlah_brg] = flag & MASK_FLAG       # masker bit
    penjualan[jumlah_brg] = list(jual) if jual else [0] * JUMLAH_BULAN
    jumlah_brg += 1
    return True


def menu_tambah():
    print("\n--- TAMBAH BARANG ---")
    kode = baca_int("Kode (1-9999)      : ", 1, 9999)
    nama = baca_teks(f"Nama (maks {PANJANG_NAMA} huruf): ")
    stok = baca_int("Stok               : ", 0, 10**9)   # sengaja longgar agar cek uint16 terlihat
    harga = baca_float("Harga (Rp)         : ", 0)
    if tambah_barang(kode, nama, stok, harga):
        print("  Barang berhasil ditambahkan.")


def menu_cari():
    print("\n--- CARI BARANG (LINEAR SEARCH) ---")
    print("1. Berdasarkan kode\n2. Berdasarkan nama (sebagian)")
    pilihan = baca_int("Pilih: ", 1, 2)
    if pilihan == 1:
        kode = baca_int("Kode: ", 1, 9999)
        idx, banding = cari_linear_kode(kode)
        if idx == -1:
            print(f"  Tidak ditemukan ({banding} perbandingan).")
        else:
            print(f"  Ditemukan di indeks {idx} setelah {banding} perbandingan: "
                  f"{chararray_ke_teks(nama_brg[idx])}, stok {stok_brg[idx]}, Rp {harga_brg[idx]:,.2f}")
    else:
        kunci = baca_teks("Kata kunci: ")
        hasil = cari_linear_nama(kunci)
        if not hasil:
            print("  Tidak ada yang cocok.")
        for i in hasil:
            print(f"  - [{kode_brg[i]}] {chararray_ke_teks(nama_brg[i])} (stok {stok_brg[i]})")


def menu_urut():
    print("\n--- URUTKAN DATA ---")
    print("1. Bubble Sort  - harga\n2. Bubble Sort  - stok (besar ke kecil)\n3. Selection Sort - nama (A-Z)")
    pilihan = baca_int("Pilih: ", 1, 3)
    if pilihan == 1:
        banding, tukar_n = bubble_sort("harga", True)
    elif pilihan == 2:
        banding, tukar_n = bubble_sort("stok", False)
    else:
        banding, tukar_n = selection_sort_nama()
    print(f"  Selesai: {banding} perbandingan, {tukar_n} pertukaran.")
    tampil_tabel()


def menu_matriks():
    tampil_matriks()
    if jumlah_brg == 0:
        return
    print("\nHitung total penjualan barang tertentu secara REKURSIF (lihat call stack):")
    tampil_tabel()
    no = baca_int("Nomor barang: ", 1, jumlah_brg)
    print()
    total = jumlah_rekursif(penjualan[no - 1], JUMLAH_BULAN)
    print(f"\nTotal penjualan {chararray_ke_teks(nama_brg[no - 1])} = {total} unit")


def menu_flag():
    print("\n--- KELOLA FLAG (BITWISE) ---")
    tampil_tabel()
    if jumlah_brg == 0:
        return
    no = baca_int("Nomor barang: ", 1, jumlah_brg) - 1
    print(f"Flag sekarang: {format(flag_brg[no], '04b')} = {nama_flag(flag_brg[no])}")
    for k, (bit, label) in enumerate(DAFTAR_FLAG, start=1):
        print(f"  {k}. {label:<7} (bit {bit.bit_length() - 1}, nilai {bit})")
    k = baca_int("Bit yang diubah: ", 1, len(DAFTAR_FLAG))
    bit = 1 << (k - 1)                              # geser kiri untuk membuat mask
    print("  1. Nyalakan (OR)  2. Matikan (AND NOT)  3. Balik (XOR)")
    aksi = baca_int("Aksi: ", 1, 3)
    if aksi == 1:
        flag_brg[no] |= bit
    elif aksi == 2:
        flag_brg[no] &= ~bit & MASK_FLAG
    else:
        flag_brg[no] ^= bit
    print(f"Flag baru    : {format(flag_brg[no], '04b')} = {nama_flag(flag_brg[no])}")
    print(f"  Diskon aktif? {bool(flag_brg[no] & FLAG_DISKON)} | Impor & rapuh? "
          f"{(flag_brg[no] & (FLAG_IMPOR | FLAG_RAPUH)) == (FLAG_IMPOR | FLAG_RAPUH)}")


def menu_harga():
    print("\n--- HARGA AKHIR (DISKON & PPN) ---")
    tampil_tabel()
    if jumlah_brg == 0:
        return
    no = baca_int("Nomor barang: ", 1, jumlah_brg) - 1
    diskon = baca_float("Diskon (%): ", 0)
    ppn = baca_float("PPN (%)   : ", 0)
    if diskon > 100:
        print("  ! Diskon tidak boleh > 100%.")
        return
    h = harga_brg[no]
    print(f"  Harga dasar      : Rp {h:>14,.2f}")
    print(f"  Akhir (float)    : Rp {hitung_harga_akhir(h, diskon, ppn):>14,.2f}")
    print(f"  Akhir (Decimal)  : Rp {hitung_harga_akhir_presisi(h, diskon, ppn):>14,.4f}")
    if flag_brg[no] & FLAG_DISKON:
        print("  (barang ini bertanda DISKON)")


def menu_proyeksi():
    print("\n--- PROYEKSI HARGA (REKURSIF) ---")
    tampil_tabel()
    if jumlah_brg == 0:
        return
    no = baca_int("Nomor barang: ", 1, jumlah_brg) - 1
    inflasi = baca_float("Inflasi per tahun (%): ", 0)
    tahun = baca_int("Jumlah tahun (0-10): ", 0, 10)
    print()
    hasil = proyeksi_harga(harga_brg[no], inflasi, tahun)
    print(f"\nHarga setelah {tahun} tahun: Rp {hasil:,.2f}")


def nilai_aset_total():
    """Total nilai stok = jumlah(stok*harga). Contoh nilai balik & casting."""
    total = 0.0
    for i in range(jumlah_brg):
        total += stok_brg[i] * harga_brg[i]       # int * float -> float (implisit)
    return total


# ======================================================================
# 10. DEBUGGING
# ======================================================================
def self_test():
    """Uji otomatis agar bebas kesalahan logika (dijalankan saat program mulai)."""
    try:
        assert cek_batas(127, 8) and not cek_batas(128, 8)
        assert cek_batas(255, 8, False) and not cek_batas(256, 8, False)
        assert wrap_int(127 + 1, 8) == -128
        assert chararray_ke_teks(huruf_besar(list("abc-1"))) == "ABC-1"
        assert chararray_ke_teks(balik_chararray(list("roti"))) == "itor"
        assert hitung_vokal(list("Minyak")) == 2
        assert lebih_kecil(list("Beras"), list("gula"))
        assert jumlah_rekursif([1, 2, 3, 4], 4, jejak=False) == 10
        assert jumlah_rekursif([], 0, jejak=False) == 0
        assert math.isclose(0.1 + 0.2, 0.3)
        assert (FLAG_AKTIF | FLAG_RAPUH) & FLAG_RAPUH == FLAG_RAPUH
        assert (0b1111 & ~FLAG_DISKON & MASK_FLAG) == 0b1101
        return True
    except AssertionError:
        print("SELF-TEST GAGAL pada:")
        import traceback
        traceback.print_exc()
        return False


def isi_data_awal():
    tambah_barang(101, "Beras 5kg", 40, 68500, FLAG_AKTIF, [12, 15, 9, 20])
    tambah_barang(102, "Minyak Goreng", 25, 17900.5, FLAG_AKTIF | FLAG_DISKON, [30, 28, 35, 31])
    tambah_barang(103, "Telur Ayam", 60, 2400, FLAG_AKTIF | FLAG_RAPUH, [100, 90, 110, 95])
    tambah_barang(104, "Susu Impor", 18, 32000, FLAG_AKTIF | FLAG_IMPOR, [8, 6, 10, 7])


# ======================================================================
# 11. PROGRAM UTAMA - alur menu dengan label (goto terkendali) & do-while
# ======================================================================
def cetak_menu():
    print("\n" + "=" * 46)
    print(" SISTEM INVENTARIS TOKO KELONTONG".center(46))
    print("=" * 46)
    daftar = [
        "1  Tampilkan daftar barang", "2  Tambah barang",
        "3  Cari barang (Linear Search)", "4  Urutkan (Bubble/Selection Sort)",
        "5  Matriks penjualan + rekursi", "6  Kelola flag (bitwise)",
        "7  Hitung harga akhir", "8  Proyeksi harga (rekursif)",
        "9  Manipulasi string (char array)", "10 Demo tipe data & casting",
        "11 Demo operator & presedensi", "12 Demo floating-point",
        "13 Demo memori fungsi & variabel dinamis",
        "0  Keluar",
    ]
    for baris in daftar:
        print(" " + baris)
    print(f" Nilai aset total: Rp {nilai_aset_total():,.2f}")


def main():
    """
    Python tidak punya 'goto'. Di sini goto dimodelkan lewat variabel 'label'
    pada mesin status: 'lompat' = mengisi label, lalu loop menuju blok label itu.
    Penggunaan dibatasi pada 4 label sehingga alur tetap terkendali:
        MENU -> PROSES -> MENU
        MENU -> KONFIRMASI -> (MENU | SELESAI)
    """
    if not self_test():
        print("Program dihentikan karena self-test gagal.")
        return
    isi_data_awal()

    aksi = {
        1: tampil_tabel, 2: menu_tambah, 3: menu_cari, 4: menu_urut,
        5: menu_matriks, 6: menu_flag, 7: menu_harga, 8: menu_proyeksi,
        9: menu_manipulasi_string, 10: demo_tipe_data, 11: demo_operator,
        12: demo_float, 13: lambda: (demo_memori_fungsi(), demo_variabel_dinamis()),
    }

    label = "MENU"
    pilihan = -1
    while label != "SELESAI":                     # do-while sejati dikerjakan di baca_int / blok MENU
        if label == "MENU":
            cetak_menu()
            pilihan = baca_int("Pilih menu (0-13): ", 0, 13)
            label = "KONFIRMASI" if pilihan == 0 else "PROSES"      # goto
        elif label == "PROSES":
            aksi[pilihan]()
            input("\n[Enter] untuk kembali ke menu...")
            label = "MENU"                                           # goto MENU
        elif label == "KONFIRMASI":
            jawab = input("Yakin keluar? (y/n): ").strip().lower()
            label = "SELESAI" if jawab == "y" else "MENU"            # goto
    print("Terima kasih. Program selesai.")


if __name__ == "__main__":
    main()