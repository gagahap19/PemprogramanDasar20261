from datetime import datetime
from decimal import Decimal
import math

# Array 1D digunakan untuk menyimpan data wilayah berdasarkan indeks.
PROVINSI = ["Kalimantan Timur", "Kalimantan Tengah", "Kalimantan Barat",
            "Kalimantan Selatan", "Kalimantan Utara"]
# Dictionary digunakan untuk mengelompokkan nama kabupaten dan provinsi dalam satu record.
WILAYAH = [
    {"kabupaten": "Kutai Kartanegara", "provinsi": PROVINSI[0]},
    {"kabupaten": "Paser", "provinsi": PROVINSI[0]},
    {"kabupaten": "Pulang Pisau", "provinsi": PROVINSI[1]},
    {"kabupaten": "Palangka Raya", "provinsi": PROVINSI[1]},
    {"kabupaten": "Ketapang", "provinsi": PROVINSI[2]},
    {"kabupaten": "Kubu Raya", "provinsi": PROVINSI[2]},
    {"kabupaten": "Banjar", "provinsi": PROVINSI[3]},
    {"kabupaten": "Tanah Laut", "provinsi": PROVINSI[3]},
    {"kabupaten": "Bulungan", "provinsi": PROVINSI[4]},
    {"kabupaten": "Nunukan", "provinsi": PROVINSI[4]},
]

# Bitwise LEFT SHIFT (<<) digunakan untuk membentuk mask flag status insiden.
FLAG_AKTIF, FLAG_KRITIS, FLAG_SELESAI = 1 << 0, 1 << 1, 1 << 2
# Array 1D digunakan untuk menyimpan record insiden dengan atribut yang dikelompokkan dalam dictionary.
INSIDEN = [
    {"id": "INC-0001", "wilayah": "Kutai Kartanegara", "provinsi": PROVINSI[0],
     "kategori": "Hutan", "keparahan": "Tinggi", "luas": 42.5, "status": "Aktif",
     "waktu": "2026-11-28 09:15", "flags": FLAG_AKTIF, "catatan": "Vegetasi kering terbakar."},
    {"id": "INC-0002", "wilayah": "Pulang Pisau", "provinsi": PROVINSI[1],
     "kategori": "Gambut", "keparahan": "Kritis", "luas": 75.0, "status": "Aktif",
     "waktu": "2026-11-28 11:40", "flags": FLAG_AKTIF | FLAG_KRITIS,
     "catatan": "Titik api dekat lahan gambut."},
    {"id": "INC-0003", "wilayah": "Ketapang", "provinsi": PROVINSI[2],
     "kategori": "Lahan", "keparahan": "Sedang", "luas": 18.75, "status": "Selesai",
     "waktu": "2026-11-27 14:05", "flags": FLAG_SELESAI,
     "catatan": "Pemadaman telah dilakukan."},
]
# Matriks 2D digunakan untuk menyimpan kondisi wilayah berdasarkan indeks baris dan kolom.
PETA_AWAL = [
    ["F", "F", "V", "V", "L", "W", "F", "F"],
    ["F", "G", "G", "V", "L", "L", "F", "P"],
    ["V", "G", "X", "V", "F", "F", "V", "V"],
    ["L", "L", "V", "F", "F", "G", "G", "V"],
    ["P", "F", "F", "F", "V", "G", "G", "W"],
    [".", "L", "V", "F", "F", "V", "L", "L"],
]
PETA = [baris[:] for baris in PETA_AWAL]

# Char Array digunakan untuk menyimpan setiap karakter teks dan penanda akhir string \0.
def keCharArray(teks):
    return list(teks) + ["\0"]

# String digunakan untuk mengolah catatan dan identitas insiden.
# Rekonstruksi String digunakan untuk menggabungkan karakter sampai penanda \0 ditemukan.
def dariCharArray(karakter):
    hasil = []
    for huruf in karakter:
        if huruf == "\0":
            break
        hasil.append(huruf)
    return "".join(hasil)

# Signed Integer digunakan untuk membatasi nilai positif dan negatif sesuai kapasitas bit.
def rentangSigned(nilai, bit=32):
    return -(2 ** (bit - 1)) <= nilai <= 2 ** (bit - 1) - 1

# Unsigned Integer digunakan untuk membatasi nilai nonnegatif sesuai kapasitas bit.
def rentangUnsigned(nilai, bit=8):
    return 0 <= nilai <= 2 ** bit - 1

# Decimal digunakan untuk menjaga tampilan luas kebakaran tetap dua angka desimal.
def formatLuas(nilai):
    return f"{Decimal(str(nilai)).quantize(Decimal('0.01'))} ha"

# Linear Search digunakan untuk menemukan ID atau wilayah dengan memeriksa record secara berurutan.
def cariLinear(data, kunci, target):
    for i in range(len(data)):
        if data[i].get(kunci) == target:
            return i
    return -1

# Bubble Sort digunakan untuk mengurutkan luas insiden dengan membandingkan elemen bersebelahan.
def urutBubble(data, kunci, turun=False):
    hasil = data[:]
    for i in range(len(hasil) - 1):
        tukar = False
        for j in range(len(hasil) - i - 1):
            salah_urut = hasil[j][kunci] < hasil[j + 1][kunci] if turun else hasil[j][kunci] > hasil[j + 1][kunci]
            if salah_urut:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                tukar = True
        if not tukar:
            break
    return hasil

# Selection Sort digunakan untuk memilih elemen minimum atau maksimum pada setiap posisi.
def urutSelection(data, kunci, turun=False):
    hasil = data[:]
    for i in range(len(hasil) - 1):
        pilihan = i
        for j in range(i + 1, len(hasil)):
            lebih_besar = hasil[j][kunci] > hasil[pilihan][kunci] if turun else hasil[j][kunci] < hasil[pilihan][kunci]
            if lebih_besar:
                pilihan = j
        hasil[i], hasil[pilihan] = hasil[pilihan], hasil[i]
    return hasil

# Bubble Sort Stabil digunakan untuk mempertahankan urutan data yang memiliki kunci sama.
# Selection Sort Tidak Stabil dapat mengubah urutan relatif data dengan kunci sama.
# Sorting In-Place digunakan untuk menukar elemen pada salinan kerja tanpa membuat array hasil per iterasi.

# Rekursi digunakan untuk memproses sel api berikutnya sampai base case menghentikan pemanggilan.
def perluasApi(matriks, daftar_sel, indeks=0, diperiksa=None):
    if diperiksa is None:
        diperiksa = set()
    if indeks >= len(daftar_sel):
        return []
    r, c = daftar_sel[indeks]
    baru = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(matriks) and 0 <= nc < len(matriks[0]):
            if matriks[nr][nc] in ("F", "V", "G", "L") and (nr, nc) not in diperiksa:
                diperiksa.add((nr, nc))
                matriks[nr][nc] = "#"
                baru.append((nr, nc))
    return baru + perluasApi(matriks, daftar_sel, indeks + 1, diperiksa)

# Rekursi Faktorial digunakan untuk menghitung hasil perkalian dengan base case n <= 1.
def faktorial(n):
    if n < 0:
        raise ValueError("Faktorial tidak menerima bilangan negatif.")
    if n <= 1:
        return 1
    return n * faktorial(n - 1)

# Rekursi Fibonacci digunakan untuk menghitung deret dengan dua base case dan memoization.
CACHE_FIB = {}
def fibonacci(n):
    if n < 0:
        raise ValueError("Fibonacci tidak menerima bilangan negatif.")
    if n <= 1:
        return n
    if n not in CACHE_FIB:
        CACHE_FIB[n] = fibonacci(n - 1) + fibonacci(n - 2)
    return CACHE_FIB[n]

# Rekursi List Bersarang digunakan untuk menjumlahkan elemen pada setiap tingkat kedalaman list.
def jumlahBertingkat(data):
    return sum(jumlahBertingkat(x) if isinstance(x, list) else x for x in data)

# Validasi Matriks digunakan untuk memastikan setiap baris memiliki jumlah kolom yang sama.
def validasiMatriks(m):
    if not isinstance(m, list) or not m or not all(isinstance(row, list) for row in m):
        raise ValueError("Matriks harus berupa list dua dimensi yang tidak kosong.")
    if not m[0] or any(len(row) != len(m[0]) for row in m):
        raise ValueError("Setiap baris matriks harus memiliki jumlah kolom yang sama.")
    return len(m), len(m[0])

# Penjumlahan Matriks digunakan untuk menjumlahkan elemen pada posisi baris dan kolom yang sama.
def tambahMatriks(a, b):
    baris_a, kolom_a = validasiMatriks(a)
    baris_b, kolom_b = validasiMatriks(b)
    if (baris_a, kolom_a) != (baris_b, kolom_b):
        raise ValueError("Ukuran matriks harus sama.")
    return [[a[i][j] + b[i][j] for j in range(kolom_a)] for i in range(baris_a)]

# Transpose Matriks digunakan untuk menukar indeks baris menjadi kolom.
def transpose(m):
    baris, kolom = validasiMatriks(m)
    return [[m[i][j] for i in range(baris)] for j in range(kolom)]

# Perkalian Matriks menggunakan tiga nested loop untuk menghitung setiap elemen hasil kali.
def kaliMatriks(a, b):
    baris_a, kolom_a = validasiMatriks(a)
    baris_b, kolom_b = validasiMatriks(b)
    if kolom_a != baris_b:
        raise ValueError("Ordo matriks tidak sesuai untuk perkalian.")
    hasil = [[0] * kolom_b for _ in range(baris_a)]
    for i in range(baris_a):
        for j in range(kolom_b):
            for k in range(baris_b):
                hasil[i][j] += a[i][k] * b[k][j]
    return hasil

# While Loop digunakan untuk mengulang input sampai valid dan menangani interupsi pengguna.
def baca(prompt):
    while True:
        try:
            return input(prompt).strip()
        except KeyboardInterrupt:
            print("\n⚠️ CTRL+C tidak diperbolehkan. Ulangi input.")
        except EOFError:
            print("\n📴 Input berakhir. BORFIRE akan ditutup dengan aman.")
            raise

# Do-While digunakan sebagai while True agar validasi input berjalan minimal satu kali.
def inputTeks(prompt):
    while True:
        nilai = baca(prompt)
        if nilai:
            return nilai
        print("⚠️ Input tidak boleh kosong. Silakan coba lagi.")

# Type Casting digunakan untuk mengubah teks input menjadi int atau float sesuai kebutuhan.
def inputAngka(prompt, minimum=0, maksimum=1000000, desimal=False):
    while True:
        try:
            nilai = float(baca(prompt)) if desimal else int(baca(prompt))
            if not math.isfinite(float(nilai)) or not minimum <= nilai <= maksimum:
                raise ValueError
            if not desimal and not rentangSigned(nilai):
                raise OverflowError("Melebihi kapasitas signed 32-bit.")
            return nilai
        except ValueError:
            print(f"Masukkan angka antara {minimum} dan {maksimum}.")
        except OverflowError as error:
            print(error)

def pilih(prompt, opsi):
    while True:
        nilai = baca(prompt)
        if nilai in opsi:
            return nilai
        print("⚠️ Pilihan tidak tersedia. Silakan pilih menu yang ditampilkan.")

def idBaru():
    nomor = max((int(x["id"].split("-")[1]) for x in INSIDEN), default=0) + 1
    return f"INC-{nomor:04d}"

# Formatted I/O digunakan untuk menyajikan data insiden dalam kolom yang mudah dibaca.
def tabel(data, kolom):
    if not data:
        print("📭 Belum ada data.")
        return
    lebar = [max(len(j), *(len(str(x.get(k, "-"))) for x in data)) for k, j in kolom]
    garis_atas = "┌" + "┬".join("─" * (w + 2) for w in lebar) + "┐"
    garis_tengah = "├" + "┼".join("─" * (w + 2) for w in lebar) + "┤"
    garis_bawah = "└" + "┴".join("─" * (w + 2) for w in lebar) + "┘"
    kepala = "│" + "│".join(f" {j.center(lebar[i])} " for i, (_, j) in enumerate(kolom)) + "│"
    print(garis_atas)
    print(kepala)
    print(garis_tengah)
    for item in data:
        print("│" + "│".join(f" {str(item.get(k, '-')).ljust(lebar[i])} " for i, (k, _) in enumerate(kolom)) + "│")
    print(garis_bawah)

def dashboard():
    aktif = [x for x in INSIDEN if x["status"] == "Aktif"]
    kritis = [x for x in aktif if x["keparahan"] == "Kritis"]
    print("\n🌲 === BORFIRE | DASHBOARD === 📊")
    tabel([
        {"indikator": "Cakupan wilayah", "nilai": "Pulau Kalimantan"},
        {"indikator": "Total insiden", "nilai": len(INSIDEN)},
        {"indikator": "Insiden aktif", "nilai": len(aktif)},
        {"indikator": "Insiden kritis", "nilai": len(kritis)},
        {"indikator": "Insiden selesai", "nilai": len(INSIDEN) - len(aktif)},
        {"indikator": "Luas terdampak", "nilai": formatLuas(sum(x["luas"] for x in INSIDEN))},
    ], [("indikator", "INDIKATOR"), ("nilai", "RINGKASAN")])
    if kritis:
        print("🚨 PERINGATAN:", ", ".join(x["id"] for x in kritis))

# Array 1D digunakan untuk menelusuri setiap record insiden sebelum ditampilkan.
def lihatInsiden():
    tabel(INSIDEN, [("id", "ID"), ("wilayah", "Wilayah"), ("provinsi", "Provinsi"),
                    ("kategori", "Kategori"), ("keparahan", "Keparahan"),
                    ("luas", "Luas ha"), ("status", "Status")])
    
def tambahInsiden():
    print("\n📍 PILIH WILAYAH KEBAKARAN:")
    for i, w in enumerate(WILAYAH, 1):
        print(f"{i}. {w['kabupaten']} — {w['provinsi']}")
    w = WILAYAH[inputAngka("Nomor wilayah: ", 1, len(WILAYAH)) - 1]
    kategori = inputTeks("Kategori (Hutan/Gambut/Lahan): ").title()
    while kategori not in ("Hutan", "Gambut", "Lahan"):
        print("⚠️ Kategori tidak valid. Pilih Hutan, Gambut, atau Lahan.")
        kategori = inputTeks("Kategori: ").title()
    tingkat = inputTeks("Keparahan (Rendah/Sedang/Tinggi/Kritis): ").title()
    while tingkat not in ("Rendah", "Sedang", "Tinggi", "Kritis"):
        print("⚠️ Keparahan tidak valid. Pilih Rendah, Sedang, Tinggi, atau Kritis.")
        tingkat = inputTeks("Keparahan: ").title()
    luas = inputAngka("Luas terbakar (ha): ", 0.01, 1000000, True)
    catatan = dariCharArray(keCharArray(inputTeks("Catatan: ")))
    flags = FLAG_AKTIF | (FLAG_KRITIS if tingkat == "Kritis" else 0)
    INSIDEN.append({"id": idBaru(), "wilayah": w["kabupaten"], "provinsi": w["provinsi"],
                    "kategori": kategori, "keparahan": tingkat, "luas": luas,
                    "status": "Aktif", "waktu": datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "flags": flags, "catatan": catatan})
    print("✅ Insiden berhasil ditambahkan!")

# Bitwise OR dan AND NOT digunakan untuk mengaktifkan serta menghapus flag status insiden.
def ubahStatus():
    identitas = inputTeks("🆔 ID insiden: ").upper()
    indeks = cariLinear(INSIDEN, "id", identitas)
    if indeks == -1:
        print("🔎 Insiden tidak ditemukan.")
        return
    status = pilih("Status (1 Aktif, 2 Selesai): ", {"1", "2"})
    INSIDEN[indeks]["status"] = "Aktif" if status == "1" else "Selesai"
    if status == "1":
        INSIDEN[indeks]["flags"] = (INSIDEN[indeks]["flags"] | FLAG_AKTIF) & ~FLAG_SELESAI
    else:
        INSIDEN[indeks]["flags"] = (INSIDEN[indeks]["flags"] | FLAG_SELESAI) & ~FLAG_AKTIF
    print("🔄 Status insiden berhasil diperbarui!")

# Array 1D digunakan untuk menghapus record berdasarkan indeks hasil Linear Search.
def hapusInsiden():
    identitas = inputTeks("🆔 ID yang dihapus: ").upper()
    indeks = cariLinear(INSIDEN, "id", identitas)
    if indeks == -1:
        print("🔎 Insiden tidak ditemukan.")
    else:
        del INSIDEN[indeks]
        print("🗑️ Insiden berhasil dihapus!")

def menuInsiden():
    while True:
        print("\n🗂️ === MANAJEMEN INSIDEN ===\n1. 📋 Lihat\n2. ➕ Tambah\n3. 🔄 Ubah status\n4. 🗑️ Hapus\n0. ↩️ Kembali")
        p = pilih("➡️ Pilihan: ", {"0", "1", "2", "3", "4"})
        if p == "0":
            break
        elif p == "1":
            lihatInsiden()
        elif p == "2":
            tambahInsiden()
        elif p == "3":
            ubahStatus()
        elif p == "4":
            hapusInsiden()

def tampilkanPeta(matriks=PETA):
    print("\n🗺️ PETA WILAYAH KEBAKARAN\n   " + " ".join(str(i) for i in range(len(matriks[0]))))
    for i, baris in enumerate(matriks):
        print(f"{i}: " + "  ".join(baris))
    print("Legenda: F hutan | V vegetasi | G gambut | L lahan | W air | P permukiman | # terbakar")

# Matriks 2D digunakan untuk memproses dan menampilkan hasil simulasi kebakaran.
def simulasiApi():
    tampilkanPeta()
    r = inputAngka("Baris titik api: ", 0, len(PETA)-1)
    c = inputAngka("Kolom titik api: ", 0, len(PETA[0])-1)
    putaran = inputAngka("Jumlah putaran (1-10): ", 1, 10)
    hasil = [baris[:] for baris in PETA]
    if hasil[r][c] not in ("F", "V", "G", "L", "X"):
        print("⚠️ Titik tersebut tidak dapat terbakar. Pilih area hutan, vegetasi, gambut, atau lahan.")
        return
    hasil[r][c] = "#"
    aktif, total = [(r, c)], 1
    # For Loop digunakan untuk membatasi putaran simulasi dan break menghentikan proses tanpa sel baru.
    for _ in range(putaran):
        if not aktif:
            break
        aktif = perluasApi(hasil, aktif, 0, {(r, c)})
        total += len(aktif)
    tampilkanPeta(hasil)
    print(f"🔥 Simulasi selesai! Total sel terbakar: {total}.")

def menuCariUrut():
    print("\n🔍 === PENCARIAN & PENGURUTAN ===\n1. Cari ID\n2. Cari wilayah\n3. 📈 Urut luas (Bubble Sort)\n4. 📊 Urut keparahan (Selection Sort)\n0. ↩️ Kembali")
    p = pilih("➡️ Pilihan: ", {"0", "1", "2", "3", "4"})
    if p in ("1", "2"):
        kunci, target = ("id", inputTeks("🆔 ID: ").upper()) if p == "1" else ("wilayah", inputTeks("📍 Wilayah: ").title())
        idx = cariLinear(INSIDEN, kunci, target)
        if idx >= 0:
            tabel([INSIDEN[idx]], [("id", "ID"), ("wilayah", "Wilayah"),
                  ("provinsi", "Provinsi"), ("kategori", "Kategori"),
                  ("keparahan", "Keparahan"), ("luas", "Luas ha"),
                  ("status", "Status"), ("waktu", "Waktu")])
        else:
            print("🔎 Data tidak ditemukan.")
    elif p == "3":
        turun = pilih("1. Ascending  2. Descending: ", {"1", "2"}) == "2"
        tabel(urutBubble(INSIDEN, "luas", turun), [("id", "ID"), ("wilayah", "Wilayah"), ("luas", "Luas ha")])
    elif p == "4":
        bobot = {"Rendah": 1, "Sedang": 2, "Tinggi": 3, "Kritis": 4}
        salinan = [dict(x, skor=bobot[x["keparahan"]]) for x in INSIDEN]
        turun = pilih("1. Ascending  2. Descending: ", {"1", "2"}) == "2"
        tabel(urutSelection(salinan, "skor", turun), [("id", "ID"), ("wilayah", "Wilayah"), ("keparahan", "Keparahan")])

def laporan():
    total = sum(x["luas"] for x in INSIDEN)
    aktif = [x for x in INSIDEN if x["status"] == "Aktif"]
    print("\n📋 === LAPORAN OPERASIONAL ===")
    ringkasan = [
        {"indikator": "Total insiden", "nilai": len(INSIDEN)},
        {"indikator": "Insiden aktif", "nilai": len(aktif)},
        {"indikator": "Total luas terdampak", "nilai": formatLuas(total)},
        {"indikator": "Rata-rata luas per insiden", "nilai": formatLuas(total / len(INSIDEN)) if INSIDEN else "0 ha"},
    ]
    for prov in PROVINSI:
        jumlah = sum(1 for x in INSIDEN if x["provinsi"] == prov)
        ringkasan.append({"indikator": prov, "nilai": f"{jumlah} insiden"})
    tabel(ringkasan, [("indikator", "INDIKATOR"), ("nilai", "HASIL")])
# Integer digunakan untuk menyimpan bilangan bulat dan Float untuk menyimpan bilangan pecahan.
# Character digunakan untuk merepresentasikan satu karakter dan Boolean untuk menyimpan nilai logika.
# Signed dan Unsigned digunakan untuk membandingkan kapasitas bilangan berdasarkan lebar bit.
# Overflow dan Underflow digunakan untuk memperlihatkan hasil yang melewati batas tipe integer.
# Type Casting digunakan untuk memperagakan konversi implisit dan eksplisit.
# Operator Aritmetika digunakan untuk menghitung tambah, kurang, kali, bagi, modulo, dan pangkat.
# Operator Logika digunakan untuk mengevaluasi AND, OR, NOT, serta short-circuit.
# Bitwise AND digunakan untuk memeriksa bit yang aktif pada kedua operand.
# Bitwise OR digunakan untuk menggabungkan beberapa flag status.
# Bitwise XOR digunakan untuk menguji bit yang berbeda pada kedua operand.
# Bitwise NOT digunakan untuk membalik bit pada representasi integer komplemen dua.
# Bit Shift digunakan untuk menggeser bit ke kiri dan ke kanan.
# Operator Precedence digunakan untuk menentukan prioritas evaluasi ekspresi.
# Associativity digunakan untuk menentukan arah pengelompokan operator berprioritas sama.
# Floating-Point digunakan untuk memperlihatkan galat representasi bilangan pecahan.
# Epsilon dan Decimal digunakan untuk membandingkan toleransi serta presisi perhitungan.

def demoTipeData():
    print("\n🧮 === TIPE DATA & OPERASI ===")
    angka, desimal, teks, aktif = 25, 12.5, "BORFIRE", True
    print("int/float/string/bool:", type(angka).__name__, type(desimal).__name__, type(teks).__name__, type(aktif).__name__)
    print("Batas byte signed:", -(2**7), "s.d.", 2**7-1, "| unsigned:", 0, "s.d.", 2**8-1)
    batas = {"byte": 8, "short": 16, "int": 32, "long": 64}
    print("Batas signed byte/short/int/long:", {k: (-(2**(v-1)), 2**(v-1)-1) for k, v in batas.items()})
    print("Batas unsigned byte/short/int/long:", {k: (0, 2**v-1) for k, v in batas.items()})
    # Implicit Casting digunakan saat Python mengubah hasil operasi int dan float menjadi float.
    # Explicit Casting digunakan saat int() mengubah nilai float menjadi integer.
    print("Konversi implicit int+float:", angka + desimal, "| explicit float->int:", int(desimal))
    # Operator Aritmetika digunakan untuk menguji pembagian bulat dan operasi numerik lainnya.
    print("Aritmetika + - * / // % **:", (7+2, 7-2, 7*2, 7/2, 7//2, 7%2, 2**3))
    # Short-Circuit digunakan agar operand kedua dilewati ketika hasil logika sudah dapat ditentukan.
    print("Logika AND OR NOT dan short-circuit:", (True and False, True or False, not False, False and (1/0)))
    # Operator Bitwise digunakan untuk menguji AND, OR, XOR, dan NOT pada bilangan integer.
    print("Bitwise AND (&), OR (|), XOR (^), NOT (~):", (5 & 3, 5 | 3, 5 ^ 3, ~5))
    # Bit Shift digunakan untuk menggeser bit dan mensimulasikan unsigned right shift dengan mask.
    print("Shift kiri (<<), kanan signed (>>), kanan unsigned (>>> equivalent):", (5 << 2, -8 >> 1, (-8 & 255) >> 1))
    kiri = (10-3)-2
    a = b = c = 5
    # Precedence digunakan untuk menunjukkan prioritas operator dan Associativity untuk arah evaluasinya.
    print("Precedence dan asosiatif kiri:", 2+3*4, kiri, "| assignment kanan:", (a, b, c))
    print("Overflow/underflow signed 8-bit:", ((127+1+128) % 256)-128, ((-128-1+128) % 256)-128)
    # Floating-Point Precision digunakan untuk membandingkan galat float, epsilon, dan Decimal.
    print("IEEE-754:", 0.1+0.2, "| epsilon:", abs((0.1+0.2)-0.3) < 1e-9,
          "| Decimal:", Decimal("0.1") + Decimal("0.2"))
    print("Char dan encoding:", "A", ord("A"), chr(65), "| Boolean:", bool(angka))
    print("Python float memakai presisi double IEEE-754 64-bit.")
    print("Rentang signed/unsigned 8-bit:", rentangSigned(127, 8), rentangSigned(128, 8),
          rentangUnsigned(255), rentangUnsigned(256))
    
# Variabel Dinamis digunakan untuk mengubah tipe nilai yang dirujuk selama runtime.
def demoDinamis():
    nilai = 10
    tipe = type(nilai).__name__
    nilai = "sepuluh"
    daftar = ["api"]
    alias = daftar
    alias.append("hutan")
    kosong = None
    print("\n🧠 === VARIABEL DINAMIS & MEMORI ===")
    print("Perubahan tipe:", tipe, "->", type(nilai).__name__, "| alias:", daftar, "| None:", kosong)
    # Stack digunakan untuk menyimpan frame fungsi selama pemanggilan berlangsung.
    # Heap digunakan untuk menampung objek dinamis yang dikelola Python.
    # Reference digunakan untuk mengakses objek dan alias menunjukkan beberapa nama pada objek yang sama.
    # None digunakan sebagai penanda ketiadaan referensi yang menyerupai NULL.
    # Memory Leak digunakan untuk menjelaskan objek yang tertahan akibat referensi yang tidak dilepas.
    # Dangling Pointer digunakan untuk menjelaskan risiko pointer yang menunjuk memori yang sudah dilepas.
    # Segmen Stack, Heap, Data, dan Code/Text digunakan untuk menjelaskan pembagian memori program.
    print("Stack menyimpan frame pemanggilan, sedangkan objek dikelola pada heap.")
    print("Python memakai reference dan garbage collector, bukan pointer mentah atau new/delete manual.")
    print("Memory leak: objek terus direferensikan. Dangling pointer: referensi ke memori yang sudah dilepas.")
    print("None menjadi padanan NULL, sedangkan garbage collector dan del mengelola referensi objek.")
    with open(__file__, encoding="utf-8") as sumber:
        baris_awal = sumber.readline().strip()
    print("Context manager with menutup resource otomatis sebagai padanan RAII:", bool(baris_awal))
    print("Reference dan garbage collector menjadi padanan pengelolaan smart pointer secara otomatis.")
    # Array Dinamis digunakan untuk menambah dan menghapus elemen list selama runtime.
    print("Array dinamis bertambah melalui append dan berkurang melalui del saat runtime.")
    del alias[0]
    print("Setelah del, objek list:", daftar, "| None sebagai NULL:", kosong is None)
    print("Padanan goto menggunakan dispatcher label fungsi. break/continue menjaga alur tetap terstruktur.")
    print("Debugging: reproduksi, isolasi, breakpoint(), step over/into/out, watch, call stack, perbaiki, uji regresi.")
    try:
        1 / 0
    except ZeroDivisionError as error:
        print("Runtime error tertangani:", type(error).__name__, "| inspeksi:", error)
    # Debugging digunakan untuk memeriksa sintaks dan menelusuri kesalahan melalui traceback.
    try:
        compile("nilai = 1", "<debug-check>", "exec")
        print("Syntax check: berhasil.")
    except SyntaxError as error:
        print("Syntax error:", error)
    # Syntax Error digunakan untuk menandai kesalahan aturan bahasa sebelum eksekusi.
    # Runtime Error digunakan untuk menandai kegagalan yang muncul saat program berjalan.
    # Logic Error digunakan untuk menandai hasil yang salah meskipun program tetap berjalan.
    print("Breakpoint, step, watch, dan call stack dapat diperiksa melalui breakpoint() atau pdb.")

# Parameter Formal digunakan untuk menerima nilai dari argumen aktual saat fungsi dipanggil.
# Return Value digunakan untuk mengirim hasil pemrosesan kembali kepada pemanggil.
# Stack Frame digunakan untuk menyimpan parameter, variabel lokal, dan titik kembali fungsi.
# def digunakan untuk mendeklarasikan sekaligus mendefinisikan fungsi dalam Python.
def demoFungsi(parameter_formal, list_formal):
    parameter_formal += 1
    lokal = parameter_formal * 2
    list_formal.append("objek-mutabel")
    return lokal, len(list_formal)

# Array 2D digunakan untuk menyimpan data dalam baris dan kolom.
# Array 3D digunakan untuk mengakses data berdasarkan lapisan, baris, dan kolom.
# Operasi Matriks digunakan untuk menghitung jumlah baris, jumlah kolom, diagonal, transpose, dan perkalian.
# Base Case digunakan untuk menghentikan rekursi sebelum pemanggilan berlanjut tanpa batas.
def demoMatriks():
    a, b = [[1, 2], [3, 4]], [[5, 6], [7, 8]]
    m3d = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
    cari = next(((i, j) for i, baris in enumerate(a) for j, x in enumerate(baris) if x == 4), None)
    print("\n🧩 === MATRIKS & REKURSI ===")
    print("Traversal 2D:", [x for baris in a for x in baris], "| koordinat nilai 4:", cari)
    print("A+B:", tambahMatriks(a, b), "| transpose:", transpose(a), "| A*B:", kaliMatriks(a, b))
    print("Jumlah baris:", [sum(x) for x in a], "| jumlah kolom:", [sum(x) for x in transpose(a)])
    print("Diagonal utama:", sum(a[i][i] for i in range(len(a))))
    print("Array 3D [lapisan][baris][kolom]:", m3d[1][0][1])
    print("Faktorial 5:", faktorial(5), "| Fibonacci 10 (memoization):", fibonacci(10))
    print("Jumlah list bersarang:", jumlahBertingkat([1, [2, 3], [[4]]]))
    print("Base case faktorial 0:", faktorial(0), "| kedalaman rekursi dibatasi agar tidak stack overflow.")

# For Loop digunakan untuk memproses data berurutan.
# Continue digunakan untuk melewati iterasi saat kondisi tertentu terpenuhi.
# Break digunakan untuk menghentikan perulangan sebelum seluruh iterasi selesai.
def demoLoop():
    print("\n🔁 === CONTROL FLOW ===")
    hasil = []
    for i in range(5):
        if i == 1:
            continue
        if i == 4:
            break
        hasil.append(i)
    matriks = [[r*c for c in range(1, 4)] for r in range(1, 3)]
    print("For, continue, break:", hasil, "| nested loop matrix:", matriks)
    putaran = 0
    while putaran < 2:
        putaran += 1
    print("While dengan kondisi berhenti:", putaran)
    # Array 1D digunakan untuk traversal dan menghitung minimum, maksimum, jumlah, serta rata-rata.
    angka = [12, 25, 18, 40]
    print("Array 1D traversal/min/max/average:", angka, max(angka), min(angka), sum(angka)/len(angka))
    print("For init-condition-update dan counted loop:", list(range(2, 8, 2)), "| decrement:", list(range(6, 0, -2)))
    print("Nested loop multiplication table:", [[i*j for j in range(1, 4)] for i in range(1, 4)])
    # Nested Loop digunakan untuk memproses baris dan kolom pada struktur bertingkat.
    pola = []
    for i in range(1, 4):
        baris, j = [], 1
        while j <= i:
            baris.append("*")
            j += 1
        pola.append("".join(baris))
    print("Nested for-while star pattern:", pola)
    # Char Array dan String digunakan untuk mengubah, menggabungkan, serta membandingkan teks.
    teks = "Borneo Fire"
    chars = keCharArray(teks)
    kapasitas = 50
    if len(chars) > kapasitas:
        raise ValueError("Char array melebihi kapasitas termasuk null terminator.")
    salin = chars[:]
    salin[0] = "b"
    salin.insert(len(salin) - 1, "!")
    gabung = dariCharArray(salin) + " Emergency"
    print("Char array + null terminator:", chars, "| strlen:", len(dariCharArray(chars)))
    print("strcpy/strcat equivalent:", gabung, "| strcmp equivalent:", "api" == "api")
    print("toupper/tolower equivalent:", gabung.upper(), gabung.lower())
    # Formatted I/O digunakan untuk mengatur lebar kolom dan presisi angka desimal.
    print("Formatted I/O setw/setprecision equivalent:")
    print(f"{'ID':<8}{'Luas':>10}\n{'INC-01':<8}{12.5:>10.2f}")
    print("Input teks membaca spasi satu baris penuh; input() mengonsumsi newline.")

# Argumen Aktual digunakan untuk menguji pengiriman objek mutable dan immutable ke fungsi.
def demoParameter():
    angka, daftar = 12, ["awal"]
    hasil = demoFungsi(angka, daftar)
    print("\n⚙️ === FUNGSI & PARAMETER ===")
    print("Argumen aktual:", angka, daftar, "| hasil return:", hasil)
    print("Frame fungsi dibuat saat pemanggilan dan dilepas saat return dengan urutan call stack LIFO.")
    print("Python mengikat parameter formal ke objek argumen aktual melalui object reference.")
    print("Nilai int aktual tetap 12, sedangkan list mutable berubah. Fungsi tanpa return menghasilkan None.")
    print("def sekaligus definisi dan pengenal fungsi di Python, sehingga prototype terpisah tidak diperlukan.")
    print("Stack frame memuat parameter, variabel lokal, dan titik kembali. Segmen lain: heap, data, code/text.")

# Label digunakan sebagai nama tujuan alur yang dipetakan ke fungsi menu.
# Dispatcher digunakan sebagai padanan goto untuk mengarahkan eksekusi ke label fungsi tanpa lompatan bebas.
# Analisis Algoritma digunakan untuk menguji stabilitas, urutan, dan kompleksitas pencarian serta sorting.
def demoAlgoritma():
    data = [{"nama": "A", "nilai": 2}, {"nama": "B", "nilai": 2},
            {"nama": "C", "nilai": 1}]
    bubble = urutBubble(data, "nilai")
    selection = urutSelection(data, "nilai")
    print("\n🔬 === ANALISIS ALGORITMA ===")
    print("Linear Search: terbaik O(1), terburuk O(N), ruang O(1).")
    print("Bubble Sort: terbaik O(N) dengan early-stop, rata-rata/terburuk O(N²).")
    print("Selection Sort: terbaik/rata-rata/terburuk O(N²) dengan ruang kerja O(N).")
    print("Urutan data berkunci sama:", [x["nama"] for x in bubble], "(Bubble stabil)")
    print("Urutan Selection:", [x["nama"] for x in selection], "(dapat berubah karena tidak stabil)")
    print("Data sumber tetap:", [x["nama"] for x in data], "| salinan kerja diurutkan secara in-place.")
    print("Linear Search cocok untuk data kecil/tidak terurut; sorting membantu pencarian dan penyajian data.")


# Debugging dan Uji Regresi digunakan untuk memeriksa hasil fungsi inti sebelum demonstrasi selesai.
def ujiRegresi():
    contoh = [{"id": "A", "wilayah": "A", "luas": 3},
              {"id": "B", "wilayah": "B", "luas": 1},
              {"id": "C", "wilayah": "C", "luas": 2}]
    assert cariLinear(contoh, "id", "B") == 1
    assert cariLinear(contoh, "id", "Z") == -1
    assert [x["luas"] for x in urutBubble(contoh, "luas")] == [1, 2, 3]
    assert [x["luas"] for x in urutSelection(contoh, "luas", True)] == [3, 2, 1]
    assert faktorial(5) == 120 and fibonacci(10) == 55
    assert tambahMatriks([[1, 2]], [[3, 4]]) == [[4, 6]]
    assert transpose([[1, 2], [3, 4]]) == [[1, 3], [2, 4]]
    assert kaliMatriks([[1, 2]], [[3], [4]]) == [[11]]
    assert dariCharArray(keCharArray("BORFIRE")) == "BORFIRE"
    assert jumlahBertingkat([1, [2, 3], [[4]]]) == 10
    assert rentangSigned(127, 8) and not rentangSigned(128, 8)
    assert rentangUnsigned(255, 8) and not rentangUnsigned(256, 8)
    print("\n🧪 UJI REGRESI: 12 pemeriksaan fungsi inti berhasil.")


def diagnostik():
    ujiRegresi()
    demoLoop()
    demoAlgoritma()
    demoTipeData()
    demoDinamis()
    demoParameter()
    demoMatriks()
    print("\nKompleksitas Linear Search O(N), Bubble Sort O(N²), Selection Sort O(N²).")

# While Loop digunakan untuk mempertahankan menu utama sampai pengguna memilih keluar.
# Break digunakan untuk mengakhiri siklus menu utama secara terkendali.
def menuUtama():
    while True:
        print("\n╭──────────────────────────────────────────────╮")
        print("│             🌲 BORFIRE EMERGENCY 🔥           ")
        print("│ Borneo Forest and Land Fire Management       ")
        print("├──────────────────────────────────────────────┤")
        print("│ 1. 📊 Dashboard                              ")
        print("│ 2. 🗂️ Manajemen Insiden                      ")
        print("│ 3. 🗺️ Peta dan Simulasi Kebakaran             ")
        print("│ 4. 🔍 Pencarian dan Pengurutan                ")
        print("│ 5. 📋 Laporan Operasional                    ")
        print("│ 6. 🎓 Demonstrasi Materi Pemrograman        ")
        print("│ 0. 🚪 Keluar                                 │")
        print("╰──────────────────────────────────────────────╯")
        pilihan = pilih("➡️ Pilihan: ", {"0", "1", "2", "3", "4", "5", "6"})
        # Dispatcher digunakan untuk menghubungkan pilihan menu dengan fungsi tujuan.
        tujuan = {"1": dashboard, "2": menuInsiden, "3": simulasiApi,
                  "4": menuCariUrut, "5": laporan, "6": diagnostik, "0": None}
        fungsi = tujuan[pilihan]
        if fungsi is None:
            print("\n🌳 Terima kasih telah menggunakan BORFIRE. Jaga hutan Kalimantan! 💚")
            break
        try:
            fungsi()
        except (ValueError, IndexError, KeyError, TypeError, OverflowError) as error:
            print(f"⚠️ Operasi tidak dapat diselesaikan: {error}")
            print("🛡️ Data utama tetap dipertahankan. Silakan lanjutkan dari menu.")
        except Exception as error:
            print(f"🚨 Kesalahan tak terduga ({type(error).__name__}): {error}")
            print("↩️ Program kembali ke menu utama tanpa menghentikan sesi.")

# Error Handling digunakan untuk menangani EOFError dan KeyboardInterrupt pada titik masuk.
def main():
    try:
        menuUtama()
    except EOFError:
        print("📴 BORFIRE ditutup karena input telah berakhir.")
    except KeyboardInterrupt:
        print("\n🛑 BORFIRE dihentikan oleh pengguna.")
if __name__ == "__main__":
    main()