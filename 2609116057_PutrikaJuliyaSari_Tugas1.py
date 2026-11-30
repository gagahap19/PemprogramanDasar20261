from array import array
from decimal import Decimal, ROUND_HALF_UP

FLAG_AKTIF, FLAG_KRITIS, FLAG_RESEP = 1, 2, 4
MAX_INT32, MIN_INT32 = 2147483647, -2147483648


def to_char_array(teks: str) -> array:
    arr = array("u", teks.upper()[:16])
    while len(arr) < 16:
        arr.append(" ")
    return arr


def char_array_to_str(arr: array) -> str:
    return "".join(arr).strip()


def hitung_total_rekursif(matriks: list, idx: int) -> Decimal:
    if idx >= len(matriks):
        return Decimal("0.00")
    stok = Decimal(str(matriks[idx][1]))
    harga = Decimal(str(matriks[idx][2]))
    return (stok * harga) + hitung_total_rekursif(matriks, idx + 1)


def linear_search(matriks: list, target_nama: str) -> int:
    target = target_nama.strip().upper()
    for i in range(len(matriks)):
        if char_array_to_str(matriks[i][0]) == target:
            return i
    return -1


def bubble_sort_stok(matriks: list) -> None:
    n = len(matriks)
    for i in range(n - 1):
        for j in range(0, n - i - 1):  # Nested loop
            if matriks[j][1] > matriks[j + 1][1]:
                matriks[j], matriks[j + 1] = matriks[j + 1], matriks[j]


def selection_sort_harga(matriks: list) -> None:
    n = len(matriks)
    for i in range(n):
        idx_min = i
        for j in range(i + 1, n):  # Nested loop
            if matriks[j][2] < matriks[idx_min][2]:
                idx_min = j
        matriks[i], matriks[idx_min] = matriks[idx_min], matriks[i]


def sinkron_flag(matriks: list, batas_kritis: int) -> None:
    for i in range(len(matriks)):
        stok_int = int(matriks[i][1])
        if stok_int > MAX_INT32 or stok_int < MIN_INT32:
            stok_int = max(MIN_INT32, min(MAX_INT32, stok_int))
        flag_lama = int(matriks[i][3])
        resep_bit = flag_lama & FLAG_RESEP 
        if (stok_int <= batas_kritis and stok_int >= 0) or (stok_int == 0):
            flag_baru = FLAG_AKTIF | FLAG_KRITIS | resep_bit  # Bitwise OR
        else:
            flag_baru = FLAG_AKTIF | resep_bit
        matriks[i][1] = stok_int
        matriks[i][3] = flag_baru


def tampilkan_matriks(matriks: list, label_tahap: str) -> None:
    """Format tabel I/O rapi untuk matriks 2D [char_array, stok, harga_str, flag]."""
    print(f"\n[LABEL TAHAP: {label_tahap}]")
    print(f"{'No':<3} | {'Nama Obat':<16} | {'Stok':>6} | {'Harga (Rp)':>12} | {'Flag':>4} | Status")
    print("-" * 64)
    for idx, baris in enumerate(matriks, start=1):
        nama = char_array_to_str(baris[0])
        stok = baris[1]
        harga_dec = Decimal(str(baris[2])).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        flag = baris[3]
        status = []
        if flag & FLAG_AKTIF:
            status.append("AKTIF")
        if (flag & FLAG_KRITIS) != 0 and not (stok < 0):
            status.append("KRITIS")
        if flag & FLAG_RESEP:
            status.append("RESEP")
        print(f"{idx:<3} | {nama:<16} | {stok:>6} | {harga_dec:>12} | {flag:>4} | {','.join(status)}")


def menu_1_lihat_dan_urutkan(matriks: list) -> None:
    label = "MENU_1_MULAI"
    sinkron_flag(matriks, batas_kritis=25)
    tampilkan_matriks(matriks, label)
    contoh_implicit = matriks[0][1] * 1.05
    total_presisi = hitung_total_rekursif(matriks, 0).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    print(f"Estimasi implicit cast (int*float) baris 1: {contoh_implicit:.2f}")
    print(f"Total nilai seluruh stok (rekursif & Decimal): Rp {total_presisi}")
    print("1. Urutkan Stok (Bubble Sort) | 2. Urutkan Harga (Selection Sort) | 0. Kembali")
    sub = input("Pilih aksi: ").strip()
    if sub == "1":
        label = "MENU_1_BUBBLE_SORT"
        bubble_sort_stok(matriks)
        tampilkan_matriks(matriks, label)
    elif sub == "2":
        label = "MENU_1_SELECTION_SORT"
        selection_sort_harga(matriks)
        tampilkan_matriks(matriks, label)


def menu_2_tambah_atau_update(matriks: list) -> None:
    label = "MENU_2_INPUT_OBAT"
    while True:
        nama_in = input("Nama obat (atau 'BATAL'): ").strip()
        if nama_in.upper() == "BATAL":
            break
        if len(nama_in) == 0:
            print("Nama tidak boleh kosong. Ulangi.")
            continue
        try:
            tambah_stok = int(input("Perubahan stok (+/- unit, rentang int32): ").strip())
            harga_in = input("Harga satuan (contoh 12500.50): ").strip()
            harga_dec = Decimal(harga_in)
            wajib_resep = input("Wajib resep dokter? (y/n): ").strip().lower() == "y"
        except Exception:
            print("Input tidak valid. Coba lagi.")
            continue
        if tambah_stok > MAX_INT32 or tambah_stok < MIN_INT32 or harga_dec < Decimal("0"):
            print("Nilai di luar batas tipe data/valid.")
            continue
        idx = linear_search(matriks, nama_in)
        if idx != -1:
            stok_lama = matriks[idx][1]
            matriks[idx][1] = stok_lama + tambah_stok
            matriks[idx][2] = str(harga_dec)
            if wajib_resep:
                matriks[idx][3] |= FLAG_RESEP
            else:
                matriks[idx][3] &= ~FLAG_RESEP
            print(f"Update {nama_in.upper()}: stok {stok_lama} -> {matriks[idx][1]}")
        else:
            flag_awal = FLAG_AKTIF | (FLAG_RESEP if wajib_resep else 0)
            matriks.append([to_char_array(nama_in), max(0, tambah_stok), str(harga_dec), flag_awal])
            print(f"Obat baru {nama_in.upper()} ditambahkan.")
        sinkron_flag(matriks, batas_kritis=25)
        tampilkan_matriks(matriks, label)
        if input("Input obat lagi? (y/n): ").strip().lower() != "y":
            break


def menu_3_cari_dan_laporan(matriks: list) -> None:
    label = "MENU_3_CARI_LAPORAN"
    cari = input("Masukkan nama obat yang dicari: ").strip()
    pos = linear_search(matriks, cari)
    if pos != -1:
        b = matriks[pos]
        print(f"Ditemukan di indeks {pos}: {char_array_to_str(b[0])} | Stok={b[1]} | Harga=Rp{b[2]} | Flag={b[3]}")
    else:
        print(f"Obat '{cari.upper()}' tidak ditemukan.")
    print(f"\n[LABEL TAHAP: {label}] Rekap Sel Matriks (Baris x Kolom):")
    for r in range(len(matriks)):
        ringkasan = []
        for c in range(len(matriks[r])):
            val = char_array_to_str(matriks[r][c]) if isinstance(matriks[r][c], array) else matriks[r][c]
            ringkasan.append(f"K{c}={val}")
        print(f"  B{r}: " + " | ".join(ringkasan))


def main() -> None:
    matriks_obat = [
        [to_char_array("Paracetamol"), 40, "8500.00", FLAG_AKTIF],
        [to_char_array("Amoxicillin"), 15, "14250.50", FLAG_AKTIF | FLAG_RESEP],
        [to_char_array("Cetirizine"), 65, "11000.00", FLAG_AKTIF],
        [to_char_array("Omeprazole"), 10, "19750.75", FLAG_AKTIF | FLAG_RESEP],
    ]
    aktif = True
    while aktif:
        print("\n=== SISTEM PENGELOLAAN STOK OBAT ===")
        print("1. Lihat Stok, Type Check & Urutkan (Bubble/Selection)")
        print("2. Tambah / Update Stok Obat")
        print("3. Cari Obat (Linear Search) & Rekap Matriks")
        print("0. Keluar")
        pilih = input("Pilih menu [0-3]: ").strip()
        if pilih == "1":
            menu_1_lihat_dan_urutkan(matriks_obat)
        elif pilih == "2":
            menu_2_tambah_atau_update(matriks_obat)
        elif pilih == "3":
            menu_3_cari_dan_laporan(matriks_obat)
        elif pilih == "0":
            aktif = False
            print("Program selesai.")
        else:
            print("Pilihan menu tidak dikenal.")

main()