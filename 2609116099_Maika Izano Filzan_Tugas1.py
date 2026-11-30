"""
============================================================================
 SISTEM INVENTARIS TOKO KECIL  
============================================================================
 Jalankan : python inventaris_toko.py
"""
import struct
import sys
from decimal import Decimal

MAKS_BARANG = 20
PANJANG_NAMA = 24
JUMLAH_GUDANG = 3

# Flag status barang: satu bit = satu fitur/status (bitwise encoding)
FLAG_AKTIF = 1 << 0    # 0001 : barang dijual
FLAG_DISKON = 1 << 1   # 0010 : diskon 10%
FLAG_IMPOR = 1 << 2    # 0100 : barang impor
FLAG_RAPUH = 1 << 3    # 1000 : butuh penanganan khusus
JUMLAH_FLAG = 4

INT_MAX = 2 ** 31 - 1          # batas int 32-bit (seperti bahasa C)
INT_MIN = -2 ** 31
LLONG_MAX = 2 ** 63 - 1        # batas int 64-bit

NAMA_GUDANG = ["Pusat", "Cab-A", "Cab-B"]
HURUF_FLAG = ["A", "D", "I", "R"]


# ================================ UTILITAS ================================

def ke_char_array(teks, panjang=PANJANG_NAMA):
    """String -> char array (list karakter), dipotong dan diakhiri '\\0'."""
    larik = ["\0"] * panjang
    for k in range(min(len(teks), panjang - 1)):
        larik[k] = teks[k]
    return larik


def dari_char_array(larik):
    """Char array -> string, berhenti di '\\0'."""
    hasil = ""
    k = 0
    while k < len(larik) and larik[k] != "\0":
        hasil += larik[k]
        k += 1
    return hasil


def huruf_kecil(c):
    """Ubah satu huruf ke huruf kecil lewat kode ASCII (manipulasi karakter)."""
    return chr(ord(c) + 32) if "A" <= c <= "Z" else c


def sama_tanpa_kapital(a, b):
    """Bandingkan dua char array tanpa membedakan huruf besar/kecil."""
    k = 0
    while True:
        ca = a[k] if k < len(a) else "\0"
        cb = b[k] if k < len(b) else "\0"
        if ca == "\0" or cb == "\0":
            return ca == cb
        if huruf_kecil(ca) != huruf_kecil(cb):
            return False
        k += 1


def baca_int(prompt, minimum, maksimum):
    """Baca bilangan bulat dalam rentang. 'goto' ditiru dengan variabel label."""
    label = "ULANG"
    nilai = minimum
    while True:
        if label == "ULANG":
            try:
                teks = input(f"{prompt} [{minimum}-{maksimum}]: ")
            except EOFError:
                return minimum
            try:
                nilai = int(teks)                     # cast eksplisit str -> int
            except ValueError:
                print("  ! Bukan bilangan bulat, ulangi.")
                continue                              # goto ULANG
            label = "VALIDASI"
        elif label == "VALIDASI":
            if nilai < minimum or nilai > maksimum:   # cek batas kapasitas
                print(f"  ! Di luar rentang ({minimum}..{maksimum}), ulangi.")
                label = "ULANG"                       # goto ULANG
            else:
                label = "SELESAI"
        else:                                         # label == "SELESAI"
            return nilai


def baca_float(prompt, minimum, maksimum):
    label = "ULANG"
    nilai = minimum
    while True:
        if label == "ULANG":
            try:
                teks = input(f"{prompt} [{minimum:.0f}-{maksimum:.0f}]: ")
            except EOFError:
                return float(minimum)
            try:
                nilai = float(teks)                   # cast eksplisit str -> float
            except ValueError:
                print("  ! Bukan bilangan, ulangi.")
                continue
            label = "VALIDASI"
        elif label == "VALIDASI":
            if nilai < minimum or nilai > maksimum:
                print("  ! Di luar rentang, ulangi.")
                label = "ULANG"
            else:
                return nilai


def flag_ke_teks(flag):
    """Ubah bit flag menjadi 4 huruf, mis. 'A-I-' (A=aktif, D=diskon, ...)."""
    teks = ""
    for k in range(JUMLAH_FLAG):
        teks += HURUF_FLAG[k] if (flag & (1 << k)) else "-"
    return teks


def biner8(nilai):
    teks = ""
    for k in range(7, -1, -1):
        teks += "1" if (nilai >> k) & 1 else "0"
    return teks


# ================================== DATA ==================================

def buat_inventori():
    return {"kode": [], "nama": [], "harga": [], "flag": [], "stok": []}


def jumlah_barang(inv):
    return len(inv["kode"])


def isi_data_awal(inv):
    kode_awal = [101, 102, 103, 104, 105]
    nama_awal = ["Beras 5kg", "Minyak Goreng 2L", "Gula Pasir 1kg",
                 "Sabun Cuci", "Kopi Bubuk"]
    harga_awal = [68000.0, 38500.5, 17500.0, 12250.75, 25000.0]
    flag_awal = [FLAG_AKTIF,
                 FLAG_AKTIF | FLAG_DISKON,
                 FLAG_AKTIF,
                 FLAG_AKTIF | FLAG_RAPUH,
                 FLAG_AKTIF | FLAG_IMPOR | FLAG_DISKON]
    stok_awal = [[120, 40, 35], [80, 25, 30], [200, 60, 55],
                 [15, 10, 12], [45, 20, 18]]

    if len(kode_awal) > MAKS_BARANG:                  # cek kapasitas
        return False
    for i in range(len(kode_awal)):
        inv["kode"].append(kode_awal[i])
        inv["nama"].append(ke_char_array(nama_awal[i]))
        inv["harga"].append(harga_awal[i])
        inv["flag"].append(flag_awal[i])
        baris = []
        for g in range(JUMLAH_GUDANG):                # nested loop isi matriks
            baris.append(stok_awal[i][g])
        inv["stok"].append(baris)
    return True


def tukar(inv, i, j):
    """Tukar seluruh data dua baris barang (semua array paralel ikut bertukar)."""
    for kolom in ("kode", "nama", "harga", "flag", "stok"):
        inv[kolom][i], inv[kolom][j] = inv[kolom][j], inv[kolom][i]


def total_stok(inv, i):
    total = 0
    for g in range(JUMLAH_GUDANG):
        total += inv["stok"][i][g]
    return total


def tampil_menu():
    print("\n+==============================================+")
    print("|       SISTEM INVENTARIS TOKO KECIL           |")
    print("+==============================================+")
    print("| 1. Tampilkan data barang                     |")
    print("| 2. Tambah barang                             |")
    print("| 3. Cari barang (Linear Search)               |")
    print("| 4. Urutkan harga (Bubble Sort)               |")
    print("| 5. Urutkan total stok (Selection Sort)       |")
    print("| 6. Hitung nilai inventaris (cek overflow)    |")
    print("| 7. Demo flag bitwise & operator precedence   |")
    print("| 8. Demo rekursi & call stack                 |")
    print("| 9. Demo tipe data, casting & presisi float   |")
    print("| 10. Demo variabel dinamis, scope, parameter  |")
    print("| 0. Keluar                                    |")
    print("+==============================================+")


def tampil_tabel(inv):
    lebar = PANJANG_NAMA - 1
    judul = f"\n{'No':<3} {'Kode':<5} {'Nama':<{lebar}} {'Harga (Rp)':>12} |"
    for g in range(JUMLAH_GUDANG):
        judul += f" {NAMA_GUDANG[g]:>6}"
    judul += f" | {'Total':>6} | {'Flag':<4}"
    print(judul)
    print("-" * (len(judul) - 1))

    for i in range(jumlah_barang(inv)):               # nested loop
        baris = (f"{i + 1:<3} {inv['kode'][i]:<5} "
                 f"{dari_char_array(inv['nama'][i]):<{lebar}} "
                 f"{inv['harga'][i]:>12.2f} |")
        for g in range(JUMLAH_GUDANG):
            baris += f" {inv['stok'][i][g]:>6}"
        baris += f" | {total_stok(inv, i):>6} | {flag_ke_teks(inv['flag'][i]):<4}"
        print(baris)
    print(f"Flag: A=Aktif D=Diskon I=Impor R=Rapuh | "
          f"Jumlah barang: {jumlah_barang(inv)}/{MAKS_BARANG}")


def tambah_barang(inv):
    n = jumlah_barang(inv)
    if n >= MAKS_BARANG:
        print(f"  ! Kapasitas penuh ({MAKS_BARANG} barang).")
        return

    while True:
        kode = baca_int("Kode barang", 1, 99999)
        indeks, _ = cari_linear_kode(inv, kode)
        if indeks >= 0:
            print("  ! Kode sudah dipakai.")
        else:
            break

    teks = ""
    while len(teks.strip()) == 0:
        try:
            teks = input("Nama barang: ")
        except EOFError:
            teks = "Tanpa Nama"
        if len(teks.strip()) == 0:
            print("  ! Nama tidak boleh kosong.")
    teks = teks.strip()
    nama = ke_char_array(teks)
    if len(teks) >= PANJANG_NAMA:
        print(f'  (nama dipotong menjadi "{dari_char_array(nama)}")')

    harga = baca_float("Harga (Rp)", 1.0, 1.0e9)
    baris_stok = []
    for g in range(JUMLAH_GUDANG):
        baris_stok.append(baca_int(f"Stok gudang {NAMA_GUDANG[g]}", 0, 1000000))

    flag = FLAG_AKTIF
    for k in range(1, JUMLAH_FLAG):                   # bit 0 (aktif) otomatis
        if baca_int(f"Flag {HURUF_FLAG[k]}? (1=ya, 0=tidak)", 0, 1):
            flag |= (1 << k)

    inv["kode"].append(kode)
    inv["nama"].append(nama)
    inv["harga"].append(harga)
    inv["flag"].append(flag)
    inv["stok"].append(baris_stok)
    print("  Barang berhasil ditambahkan.")


# ========================== PENCARIAN & PENGURUTAN ========================

def cari_linear_kode(inv, kode):
    """Linear Search: periksa elemen satu per satu. Return (indeks, perbandingan)."""
    banding = 0
    for i in range(jumlah_barang(inv)):
        banding += 1
        if inv["kode"][i] == kode:
            return i, banding
    return -1, banding


def cari_linear_nama(inv, nama_cari):
    banding = 0
    i = 0
    while i < jumlah_barang(inv):
        banding += 1
        if sama_tanpa_kapital(inv["nama"][i], nama_cari):
            return i, banding
        i += 1
    return -1, banding


def menu_cari(inv):
    mode = baca_int("Cari berdasarkan 1=Kode, 2=Nama", 1, 2)
    if mode == 1:
        idx, banding = cari_linear_kode(inv, baca_int("Kode dicari", 1, 99999))
    else:
        try:
            teks = input("Nama dicari (persis, tanpa beda huruf): ")
        except EOFError:
            teks = ""
        idx, banding = cari_linear_nama(inv, ke_char_array(teks.strip(), 64))

    if idx < 0:
        print(f"  Tidak ditemukan ({banding} perbandingan).")
    else:
        print(f"  Ditemukan di indeks {idx} setelah {banding} perbandingan:")
        print(f"  [{inv['kode'][idx]}] {dari_char_array(inv['nama'][idx])} | "
              f"Rp {inv['harga'][idx]:.2f} | stok total {total_stok(inv, idx)} | "
              f"flag {flag_ke_teks(inv['flag'][idx])}")


def bubble_sort_harga(inv, naik):
    """Bubble Sort: bandingkan pasangan berdekatan; berhenti dini jika tak ada tukar.
    Return (putaran, jumlah_tukar)."""
    n = jumlah_barang(inv)
    putaran = 0
    jumlah_tukar = 0
    while True:                                       # do-while
        ada_tukar = False
        for j in range(n - 1 - putaran):
            if naik:
                perlu = inv["harga"][j] > inv["harga"][j + 1]
            else:
                perlu = inv["harga"][j] < inv["harga"][j + 1]
            if perlu:
                tukar(inv, j, j + 1)
                ada_tukar = True
                jumlah_tukar += 1
        putaran += 1
        if not (ada_tukar and putaran < n - 1):       # kondisi do-while
            break
    return putaran, jumlah_tukar


def selection_sort_stok(inv):
    """Selection Sort: pilih stok total terbesar, taruh di depan (menurun)."""
    n = jumlah_barang(inv)
    banding = 0
    for i in range(n - 1):
        maks = i
        for j in range(i + 1, n):
            banding += 1
            if total_stok(inv, j) > total_stok(inv, maks):
                maks = j
        if maks != i:
            tukar(inv, i, maks)
    return banding


# ============================ LOGIKA & DEMO ===============================

def kali_aman(a, b):
    """Kali dengan cek batas int 32-bit. Return (berhasil, hasil)."""
    hasil = a * b
    if hasil > INT_MAX or hasil < INT_MIN:
        return False, 0
    return True, hasil


def hitung_nilai_inventaris(inv):
    """Total nilai = sum(harga efektif x total stok); diskon 10% jika FLAG_DISKON.
    Return (berhasil, total)."""
    total = 0
    lebar = PANJANG_NAMA - 1
    print(f"\n{'Nama':<{lebar}} {'Harga efektif':>14} {'Stok':>8} {'Subtotal (Rp)':>18}")
    for i in range(jumlah_barang(inv)):
        if not (inv["flag"][i] & FLAG_AKTIF):         # lewati nonaktif
            continue
        efektif = inv["harga"][i] * (0.90 if (inv["flag"][i] & FLAG_DISKON) else 1.0)
        harga_bulat = int(efektif + 0.5)              # cast eksplisit + pembulatan
        stok = total_stok(inv, i)
        subtotal = harga_bulat * stok
        if subtotal > LLONG_MAX or total + subtotal > LLONG_MAX:
            print("  ! Overflow melebihi batas 64-bit.")
            return False, total
        total += subtotal
        print(f"{dari_char_array(inv['nama'][i]):<{lebar}} {harga_bulat:>14} "
              f"{stok:>8} {subtotal:>18}")
    return True, total


def ke_float32(x):
    """Bulatkan nilai ke presisi float 32-bit (seperti 'float' di C)."""
    return struct.unpack("f", struct.pack("f", x))[0]


def demo_tipe_data():
    print("\n--- Batas tipe data (meniru tipe C) ---")
    print(f"INT_MAX = {INT_MAX} | INT_MIN = {INT_MIN}")
    print(f"LLONG_MAX = {LLONG_MAX}")
    print(f"Python int tidak punya batas: 2**100 = {2 ** 100}")

    print("\n--- Cek overflow dengan kali_aman() ---")
    ok, hasil = kali_aman(50000, 50000)
    print(f"50000 x 50000 = {hasil}" if ok else "50000 x 50000 melebihi INT_MAX -> ditolak")
    ok, hasil = kali_aman(1000, 2000)
    if ok:
        print(f"1000 x 2000 = {hasil} (aman)")

    print("\n--- Wraparound (dengan masking bitwise) ---")
    print(f"unsigned char 255 + 1 = {(255 + 1) & 0xFF}")
    bungkus = ((INT_MAX + 1 + 2 ** 31) % 2 ** 32) - 2 ** 31
    print(f"int32 INT_MAX + 1     = {bungkus}")

    print("\n--- Casting implisit vs eksplisit ---")
    a, b = 7, 2
    print(f"7 // 2         = {a // b}    (pembagian bulat)")
    print(f"7 / 2          = {a / b}  (Python: hasil selalu float)")
    print(f"7 / 2.0        = {a / 2.0}  (implisit int -> float)")
    print(f"float(7) / 2   = {float(a) / b}  (eksplisit)")
    print(f"float(7 // 2)  = {float(a // b)}  (cast SETELAH bagi bulat)")
    print(f"True + 1       = {True + 1}  (implisit bool -> int)")
    print(f"ord('A') + 1   = {ord('A') + 1} -> chr: {chr(ord('A') + 1)}")
    print(f"int(3.99)      = {int(3.99)}  (dipotong, bukan dibulatkan)")
    print(f"int('12') + 3  = {int('12') + 3}  (str -> int)")

    print("\n--- Presisi floating-point ---")
    d1 = 0.1 + 0.2
    print(f"0.1 + 0.2 = {d1!r}")
    print(f"float32(0.1 + 0.2) = {ke_float32(d1):.10f}")
    print(f"d1 == 0.3 ?  {'SAMA' if d1 == 0.3 else 'TIDAK SAMA'}")
    selisih = d1 - 0.3
    if selisih < 0:
        selisih = -selisih
    print(f"|d1 - 0.3| < 1e-9 ?  {'SAMA' if selisih < 1e-9 else 'TIDAK SAMA'} "
          f"(bandingkan dengan toleransi)")
    print(f"Decimal('0.1') + Decimal('0.2') = {Decimal('0.1') + Decimal('0.2')} (eksak)")
    print(f"epsilon float64 = {sys.float_info.epsilon}")
    print(f"float32: 16777216.0 + 1.0 = {ke_float32(16777216.0 + 1.0):.1f} "
          f"(kehilangan angka!)")


def demo_flag(inv):
    indeks, _ = cari_linear_kode(inv, baca_int("Kode barang", 1, 99999))
    if indeks < 0:
        print("  ! Kode tidak ditemukan.")
        return

    print("Operasi: 1=SET (|)  2=CLEAR (& ~)  3=TOGGLE (^)  4=TEST (&)")
    op = baca_int("Pilih operasi", 1, 4)
    print("Bit: 1=Aktif 2=Diskon 3=Impor 4=Rapuh")
    bit = baca_int("Pilih bit", 1, JUMLAH_FLAG) - 1

    f = inv["flag"][indeks]
    sebelum = biner8(f)
    if op == 1:
        f |= (1 << bit)
    elif op == 2:
        f &= ~(1 << bit) & 0xFF                       # ~ menghasilkan negatif -> mask 8 bit
    elif op == 3:
        f ^= (1 << bit)
    else:
        print(f"  Bit {HURUF_FLAG[bit]} aktif? {'YA' if (f >> bit) & 1 else 'TIDAK'}")
    inv["flag"][indeks] = f
    print(f"  Sebelum: {sebelum} | Sesudah: {biner8(f)} | Flag: {flag_ke_teks(f)}")

    print("\n--- Operator precedence (hierarki operator) di Python ---")
    print(f"2 + 3 << 1          = {2 + 3 << 1}   (+ lebih tinggi dari <<: (2+3)<<1)")
    print(f"2 + (3 << 1)        = {2 + (3 << 1)}")
    print(f"2 ** 3 ** 2         = {2 ** 3 ** 2}  (** asosiatif kanan: 2**(3**2))")
    print(f"-2 ** 2             = {-2 ** 2}  (** lebih tinggi dari minus unary)")
    print(f"flag & DISKON == 0  -> {f & FLAG_DISKON == 0}"
          f"  (di Python & lebih tinggi dari ==, BEDA dengan C)")
    print(f"(flag & DISKON) == 0 -> {(f & FLAG_DISKON) == 0}")
    print(f"1 or 0 and 0        = {1 or 0 and 0}  (and lebih tinggi dari or)")
    print(f"(1 or 0) and 0      = {(1 or 0) and 0}")


def tukar_nilai(a, b):
    a, b = b, a                                       # hanya mengubah salinan lokal
    return a, b


def tukar_isi_list(larik):
    larik[0], larik[1] = larik[1], larik[0]           # objek mutable ikut berubah


def hitung_panggilan():
    lokal = 0                                         # dibuat ulang tiap panggilan (stack frame)
    lokal += 1
    hitung_panggilan.statis += 1                      # atribut fungsi = tahan antar panggilan
    print(f"  lokal = {lokal} (id {hex(id(lokal))}) | "
          f"statis = {hitung_panggilan.statis}")
    return hitung_panggilan.statis


hitung_panggilan.statis = 0


def demo_variabel():
    print("\n--- Tipe variabel berubah saat runtime (dynamic typing) ---")
    v = 5
    print(f"v = {v!r:<8} tipe: {type(v).__name__}")
    v = v / 2
    print(f"v = {v!r:<8} tipe: {type(v).__name__}")
    v = "lima"
    print(f"v = {v!r:<8} tipe: {type(v).__name__}")

    print("\n--- Variabel lokal vs 'static' (3 kali panggilan) ---")
    for _ in range(3):
        hitung_panggilan()

    print("\n--- Parameter aktual vs formal ---")
    p, q = 10, 20
    tukar_nilai(p, q)
    print(f"Setelah tukar_nilai(p, q)      : p={p} q={q} (tidak berubah)")
    p, q = tukar_nilai(p, q)
    print(f"Setelah p, q = tukar_nilai(...) : p={p} q={q} (pakai nilai balik)")
    daftar = [1, 2]
    tukar_isi_list(daftar)
    print(f"Setelah tukar_isi_list([1, 2])  : {daftar} (list mutable berubah)")

    print("\n--- Scope: variabel lokal vs luar fungsi (shadowing) ---")
    x = 5

    def dalam():
        x = 99                                        # variabel lokal baru (shadowing)
        print(f"x dalam fungsi  = {x} (id {hex(id(x))})")

    dalam()
    print(f"x luar          = {x} (id {hex(id(x))}) <- tidak berubah")


def faktorial(n, kedalaman):
    """Rekursi n! dengan base case n <= 1. Tiap panggilan = satu stack frame baru."""
    indent = " " * (kedalaman * 2)
    frame = hex(id(sys._getframe()))
    print(f"{indent}-> masuk  faktorial({n})  [frame {frame}]")
    if n <= 1:                                        # BASE CASE
        print(f"{indent}<= base case, return 1")
        return 1
    hasil = n * faktorial(n - 1, kedalaman + 1)       # RECURSIVE CASE
    print(f"{indent}<- keluar faktorial({n}) = {hasil}")
    return hasil


def jumlah_rekursif(larik, n):
    """Jumlah isi list secara rekursif; base case: n == 0."""
    if n == 0:
        return 0
    return larik[n - 1] + jumlah_rekursif(larik, n - 1)


def demo_rekursi(inv):
    n = baca_int("Hitung n! untuk n (maks 25)", 0, 25)
    print(f"\n--- Call stack faktorial (batas rekursi Python: "
          f"{sys.getrecursionlimit()}) ---")
    hasil = faktorial(n, 0)
    print(f"Hasil akhir: {n}! = {hasil}")
    if hasil > LLONG_MAX:
        print("  (catatan: di C hasil ini sudah melebihi batas long long)")

    if jumlah_barang(inv) > 0:
        idx, _ = cari_linear_kode(
            inv, baca_int("\nKode barang untuk jumlah stok rekursif", 1, 99999))
        if idx >= 0:
            nama = dari_char_array(inv["nama"][idx])
            print(f"Total stok [{nama}] via rekursi = "
                  f"{jumlah_rekursif(inv['stok'][idx], JUMLAH_GUDANG)}")
            print(f"Total stok [{nama}] via iterasi = {total_stok(inv, idx)}")
        else:
            print("  ! Kode tidak ditemukan.")


# ================================== MAIN ==================================

def main():
    inv = buat_inventori()
    label = "MULAI"                                   # 'goto' terkendali (mesin status)
    while label != "SELESAI":
        if label == "MULAI":
            if isi_data_awal(inv):
                label = "MENU"
            else:
                print("Gagal memuat data awal.")
                label = "BERSIH"                      # goto BERSIH
        elif label == "MENU":
            while True:                               # do-while menu utama
                tampil_menu()
                pilihan = baca_int("Pilih menu", 0, 10)
                if pilihan == 1:
                    tampil_tabel(inv)
                elif pilihan == 2:
                    tambah_barang(inv)
                elif pilihan == 3:
                    menu_cari(inv)
                elif pilihan == 4:
                    naik = baca_int("Urutan harga 1=Naik, 2=Turun", 1, 2) == 1
                    putar, jml = bubble_sort_harga(inv, naik)
                    print(f"  Bubble Sort selesai: {putar} putaran, {jml} pertukaran.")
                    tampil_tabel(inv)
                elif pilihan == 5:
                    banding = selection_sort_stok(inv)
                    print(f"  Selection Sort (stok terbanyak di atas): {banding} perbandingan.")
                    tampil_tabel(inv)
                elif pilihan == 6:
                    ok, total = hitung_nilai_inventaris(inv)
                    if ok:
                        print(f"TOTAL NILAI INVENTARIS: Rp {total}")
                elif pilihan == 7:
                    demo_flag(inv)
                elif pilihan == 8:
                    demo_rekursi(inv)
                elif pilihan == 9:
                    demo_tipe_data()
                elif pilihan == 10:
                    demo_variabel()
                else:
                    print("Keluar dari program...")
                if pilihan == 0:                      # kondisi do-while
                    break
            label = "BERSIH"
        elif label == "BERSIH":
            print("Terima kasih telah menggunakan Sistem Inventaris Toko Kecil.")
            label = "SELESAI"


if __name__ == "__main__":
    main()