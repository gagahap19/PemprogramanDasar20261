import os

INT_MIN = -2 ** 31
INT_MAX = 2 ** 31 - 1

# Flag status buku (1 bit per flag)
FLAG_DIPINJAM = 0b001
FLAG_RUSAK = 0b010
FLAG_REFERENSI = 0b100

# Indeks kolom matriks: [kode, tahun, halaman, status]
KODE, TAHUN, HALAMAN, STATUS = 0, 1, 2, 3

TARIF_DENDA = 500.0
BATAS_HARI = 7
DISKON = 0.10


# FUNGSI UTILITAS
def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")

def konfir():
    input("\nTekan enter untuk melanjutkan...")

def cek_batas_int32(nilai):
    """Python tidak punya batas int, jadi dicek manual seperti int 32-bit di C."""
    return INT_MIN <= nilai <= INT_MAX

def input_int(pesan, minimum, maksimum):
    """Bentuk do-while: input diminta minimal sekali, ulang sampai valid."""
    while True:
        nilai = input(pesan).strip()       # nilai bertipe str
        try:
            nilai = int(nilai)             # variabel sama, tipe berubah jadi int (casting eksplisit)
        except ValueError:
            print("Input harus berupa angka bulat!")
            continue
        if not cek_batas_int32(nilai):
            print("Angka di luar batas int 32-bit!")
        elif nilai < minimum or nilai > maksimum:
            print(f"Input harus {minimum}-{maksimum}.")
        else:
            return nilai


# DATA AWAL
def data_awal():
    judul = ["Laskar Pelangi", "Bumi Manusia", "Filosofi Kopi",
             "Atomic Habits", "Kamus Besar Bahasa Indonesia", "Pulang"]
    matriks = [
        [101, 2005, 529, 0],
        [102, 1980, 535, 0],
        [103, 2006, 140, FLAG_DIPINJAM],
        [104, 2018, 352, FLAG_RUSAK],
        [105, 2008, 1500, FLAG_REFERENSI],
        [106, 2015, 400, 0],
    ]
    return judul, matriks


# CHAR ARRAY (string dipecah per karakter)
def ke_char(teks):
    return list(teks)              # "Abc" -> ['A', 'b', 'c']

def ke_teks(chars):
    return "".join(chars)          # ['A', 'b', 'c'] -> "Abc"

def huruf_kecil(teks):
    hasil = [chr(ord(c) + 32) if "A" <= c <= "Z" else c for c in ke_char(teks)]
    return ke_teks(hasil)          # selisih ASCII huruf besar-kecil = 32

def huruf_besar(teks):
    hasil = [chr(ord(c) - 32) if "a" <= c <= "z" else c for c in ke_char(teks)]
    return ke_teks(hasil)


# FLAG STATUS (BITWISE)
def set_flag(status, flag):
    return status | flag           # OR : nyalakan bit

def hapus_flag(status, flag):
    return status & ~flag          # AND NOT : matikan bit

def punya_flag(status, flag):
    return (status & flag) != 0    # AND : cek bit (kurung karena & dan != beda hierarki)

def bisa_dipinjam(status):
    return (status & (FLAG_DIPINJAM | FLAG_RUSAK | FLAG_REFERENSI)) == 0

def status_teks(status):
    nama = ((FLAG_DIPINJAM, "Dipinjam"), (FLAG_RUSAK, "Rusak"), (FLAG_REFERENSI, "Referensi"))
    daftar = [teks for flag, teks in nama if punya_flag(status, flag)]
    return ", ".join(daftar) if daftar else "Tersedia"


# TAMPILAN
def tampilkan_buku(judul, matriks):         # judul & matriks = parameter formal
    print("=" * 74)
    print(f"{'No':<4}{'Judul':<30}{'Kode':>6}{'Tahun':>7}{'Hal.':>7}  Status")
    print("-" * 74)
    for i in range(len(judul)):                    # loop luar: tiap buku
        print(f"{i + 1:<4}{judul[i]:<30}", end="")
        for kolom in (KODE, TAHUN, HALAMAN):       # loop dalam: tiap kolom angka
            print(f"{matriks[i][kolom]:>{6 if kolom == KODE else 7}}", end="")
        print(f"  {status_teks(matriks[i][STATUS])}")
    print("=" * 74)

def ringkasan(matriks):
    dipinjam = 0
    for baris in matriks:
        dipinjam += punya_flag(baris[STATUS], FLAG_DIPINJAM)   # implisit: bool -> int
    persen = float(dipinjam) / len(matriks) * 100              # eksplisit: int -> float
    print(f"Total {len(matriks)} buku | Dipinjam {dipinjam} ({persen:.1f}%)")


# PENCARIAN (LINEAR SEARCH)
def cari_judul(judul, kata):
    """Periksa satu per satu dari awal. Return list indeks yang cocok."""
    hasil = []
    for i in range(len(judul)):
        if huruf_kecil(kata) in huruf_kecil(judul[i]):
            hasil.append(i)
    return hasil

def cari_kode(matriks, kode):
    """Return indeks buku, atau -1 kalau tidak ketemu."""
    for i in range(len(matriks)):
        if matriks[i][KODE] == kode:
            return i
    return -1


# PENGURUTAN
def tukar(judul, matriks, i, j):
    judul[i], judul[j] = judul[j], judul[i]
    matriks[i], matriks[j] = matriks[j], matriks[i]

def bubble_sort_judul(judul, matriks):
    """Bandingkan tetangga, tukar kalau terbalik."""
    n = len(judul)
    for putaran in range(n - 1):
        for j in range(n - 1 - putaran):
            if huruf_kecil(judul[j]) > huruf_kecil(judul[j + 1]):
                tukar(judul, matriks, j, j + 1)

def selection_sort_tahun(judul, matriks):
    """Cari tahun terkecil dari sisa data, taruh di depan."""
    n = len(judul)
    for i in range(n - 1):
        terkecil = i
        for j in range(i + 1, n):
            if matriks[j][TAHUN] < matriks[terkecil][TAHUN]:
                terkecil = j
        if terkecil != i:
            tukar(judul, matriks, i, terkecil)


# DENDA (REKURSIF)
def hitung_denda(hari, kedalaman=0, tampil=False):
    """Denda = tarif hari ke-n + denda (n-1) hari. Tarif naik 10% tiap 7 hari.
    Tiap pemanggilan membuat frame baru di call stack, dilepas saat return."""
    spasi = "  " * kedalaman
    if tampil:
        print(f"{spasi}masuk denda({hari})")
    if hari <= 0:                  # BASE CASE: rekursi berhenti
        if tampil:
            print(f"{spasi}base case, return 0.0")
        return 0.0
    tarif = TARIF_DENDA * (1 + 0.1 * (hari // 7))   # urutan: // dulu, lalu *, lalu +, lalu *
    hasil = tarif + hitung_denda(hari - 1, kedalaman + 1, tampil)   # panggil diri sendiri
    if tampil:
        print(f"{spasi}keluar denda({hari}) = {hasil}")
    return hasil


# TRANSAKSI
def proses_pinjam(judul, matriks):
    """Simulasi goto/label: mengubah `label` = pindah ke label lain."""
    percobaan = 0
    indeks = -1
    label = "MINTA_KODE"
    while label != "SELESAI":
        if label == "MINTA_KODE":
            percobaan += 1
            kode = input_int("Kode buku (0 = batal): ", 0, 99999)
            if kode == 0 or percobaan > 3:
                label = "SELESAI"                  # goto SELESAI
            else:
                indeks = cari_kode(matriks, kode)
                label = "VALIDASI"                 # goto VALIDASI
        elif label == "VALIDASI":
            if indeks == -1:
                print("[!] Kode tidak ditemukan.")
                label = "MINTA_KODE"               # goto MINTA_KODE
            elif not bisa_dipinjam(matriks[indeks][STATUS]):
                print(f"[!] Tidak bisa dipinjam: {status_teks(matriks[indeks][STATUS])}")
                label = "MINTA_KODE"               # goto MINTA_KODE
            else:
                label = "PROSES"                   # goto PROSES
        elif label == "PROSES":
            matriks[indeks][STATUS] = set_flag(matriks[indeks][STATUS], FLAG_DIPINJAM)
            print(f"[✓] '{judul[indeks]}' berhasil dipinjam (maks {BATAS_HARI} hari).")
            label = "SELESAI"                      # goto SELESAI

def proses_kembali(judul, matriks):
    indeks = cari_kode(matriks, input_int("Kode buku: ", 0, 99999))
    if indeks == -1:
        print("[!] Kode tidak ditemukan.")
        return
    if not punya_flag(matriks[indeks][STATUS], FLAG_DIPINJAM):
        print("[!] Buku ini tidak sedang dipinjam.")
        return

    lama = input_int("Lama dipinjam (hari): ", 1, 365)
    terlambat = lama - BATAS_HARI              # int - int = int
    denda = 0.0
    if terlambat > 0:
        rincian = input("Tampilkan rincian perhitungan denda? (y/n): ").strip().lower() == "y"
        denda = hitung_denda(terlambat, tampil=rincian)   # argumen aktual -> parameter formal
        if input("Anggota perpustakaan? (y/n): ").strip().lower() == "y":
            denda = denda * (1 - DISKON)       # float * float
        denda = round(denda, 2)                # float tidak selalu presisi, jadi dibulatkan

    matriks[indeks][STATUS] = hapus_flag(matriks[indeks][STATUS], FLAG_DIPINJAM)
    print(f"[✓] '{judul[indeks]}' dikembalikan. Terlambat {max(terlambat, 0)} hari, denda Rp {denda:,.2f}")


# MENU
def menu_lihat(judul, matriks):
    print("Urutkan berdasarkan:")
    print("1. Kode (bawaan)")
    print("2. Judul A-Z (Bubble Sort)")
    print("3. Tahun terbit (Selection Sort)")
    pilihan = input_int("Pilih nomor 1-3: ", 1, 3)

    judul_tampil = list(judul)                          # salinan, data asli tidak berubah
    matriks_tampil = [baris[:] for baris in matriks]
    if pilihan == 2:
        bubble_sort_judul(judul_tampil, matriks_tampil)
    elif pilihan == 3:
        selection_sort_tahun(judul_tampil, matriks_tampil)
    tampilkan_buku(judul_tampil, matriks_tampil)
    ringkasan(matriks)

def menu_cari(judul, matriks):
    hasil = cari_judul(judul, input("Kata kunci judul: ").strip())
    if len(hasil) == 0:
        print("Tidak ada buku yang cocok.")
        return
    tampilkan_buku([huruf_besar(judul[i]) for i in hasil], [matriks[i] for i in hasil])

def main():
    judul, matriks = data_awal()
    while True:                    # do-while: menu tampil minimal sekali
        bersihkan_layar()
        print("=== PERPUSTAKAAN MINI ===")
        print("1. Lihat daftar buku")
        print("2. Cari buku")
        print("3. Pinjam buku")
        print("4. Kembalikan buku")
        print("0. Keluar")
        pilihan = input_int("Pilih nomor 0-4: ", 0, 4)

        bersihkan_layar()
        if pilihan == 1:
            menu_lihat(judul, matriks)
        elif pilihan == 2:
            menu_cari(judul, matriks)
        elif pilihan == 3:
            proses_pinjam(judul, matriks)
        elif pilihan == 4:
            proses_kembali(judul, matriks)
        else:
            print("Terima kasih telah menggunakan program ini!")
            break                  # kondisi keluar do-while
        konfir()

if __name__ == "__main__":
    main()
