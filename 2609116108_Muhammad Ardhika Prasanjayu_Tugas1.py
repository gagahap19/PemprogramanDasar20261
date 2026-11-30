JUMLAH_KATEGORI = 5
JUMLAH_MINGGU = 4

FLAG_AKTIF = 1
FLAG_PRIORITAS = 2
FLAG_BOROS = 4

PIN_BENAR = "1234"

nama_kategori = ["Makan", "Transport", "Internet", "Kuliah", "Hiburan"]
kode_kategori = [""] * JUMLAH_KATEGORI
anggaran = [700000, 250000, 100000, 200000, 300000]
flag_dasar = [
    FLAG_AKTIF | FLAG_PRIORITAS,
    FLAG_AKTIF | FLAG_PRIORITAS,
    FLAG_AKTIF | FLAG_PRIORITAS,
    FLAG_AKTIF | FLAG_PRIORITAS,
    FLAG_AKTIF,
]
total_kat = [0] * JUMLAH_KATEGORI
persen_kat = [0.0] * JUMLAH_KATEGORI
status_flag = [0] * JUMLAH_KATEGORI

data_keluar = [
    [150000, 175000, 160000, 180000],
    [50000, 45000, 60000, 55000],
    [50000, 0, 0, 50000],
    [75000, 20000, 100000, 30000],
    [100000, 120000, 90000, 140000],
]


def garis(panjang=90):
    print("=" * panjang)

def format_rp(angka):
    """Mengubah angka menjadi teks rupiah, contoh 1250000 -> Rp 1.250.000"""
    return "Rp " + f"{angka:,}".replace(",", ".")

def buat_kode(nama):
    """Membuat kode 3 huruf dari nama memakai char array (list huruf)."""
    huruf = list(nama)
    kode = ""
    for i in range(3):
        kode = kode + huruf[i].upper()
    return kode


def cek_batas_int16(nilai):
    """Cek apakah nilai muat di tipe 16-bit (-32768 s.d. 32767)."""
    return -32768 <= nilai <= 32767

def cek_batas_int32(nilai):
    """Cek apakah nilai muat di tipe 32-bit (-2147483648 s.d. 2147483647)."""
    return -2147483648 <= nilai <= 2147483647

def hitung_total(baris):
    """Parameter formal: baris. Mengembalikan jumlah (int)."""
    total = 0
    for nilai in baris:
        total += nilai
    return total

def hitung_sisa(jatah, terpakai):
    """jatah & terpakai = parameter formal; sisa = variabel lokal."""
    sisa = jatah - terpakai
    return sisa

def status_anggaran(persen):
    persen = round(persen, 2)
    if persen <= 80:
        return "Aman"
    elif persen <= 100:
        return "Waspada"
    else:
        return "Boros"

def perbarui_semua():
    """Hitung ulang total, persen, dan flag semua kategori."""
    for i in range(JUMLAH_KATEGORI):
        total_kat[i] = hitung_total(data_keluar[i])
        persen_kat[i] = total_kat[i] / anggaran[i] * 100
        flag = flag_dasar[i]
        if (flag & FLAG_AKTIF) != 0 and total_kat[i] > anggaran[i]:
            flag = flag | FLAG_BOROS
        status_flag[i] = flag

def input_menu():
    """Membaca pilihan menu (int). Mengembalikan -1 jika tidak valid."""
    teks = input("Pilih menu: ")
    try:
        return int(teks)
    except ValueError:
        return -1

def input_rupiah(pesan):
    """Input pengeluaran dengan validasi tipe dan batas."""
    while True:
        teks = input(pesan)
        try:
            nilai = float(teks)
            bulat = int(nilai)
        except (ValueError, OverflowError):
            print("  Input harus berupa angka!")
            continue
        if not cek_batas_int32(bulat):
            print("  Nilai melebihi kapasitas 32-bit!")
            continue
        if bulat < 0 or bulat > 5000000:
            print("  Nilai harus 0 - 5.000.000!")
            continue
        return bulat

def tampil_tabel():
    garis()
    print(f"{'No':<3}{'Kode':<5}{'Kategori':<11}", end="")
    for m in range(JUMLAH_MINGGU):
        print(f"{'Mgg ' + str(m + 1):>9}", end="")
    print(f"{'Total':>10}{'Anggaran':>10}{'Persen':>8}  {'Status':<9}{'Flag'}")
    garis()
    for i in range(JUMLAH_KATEGORI):
        print(f"{i + 1:<3}{kode_kategori[i]:<5}{nama_kategori[i]:<11}", end="")
        for j in range(JUMLAH_MINGGU):
            print(f"{data_keluar[i][j] // 1000:>8}k", end="")
        print(f"{total_kat[i] // 1000:>9}k{anggaran[i] // 1000:>9}k"
              f"{persen_kat[i]:>7.1f}%  {status_anggaran(persen_kat[i]):<9}{status_flag[i]:03b}")
    garis()
    print("(angka dalam ribu rupiah)  Flag: bit0=Aktif, bit1=Prioritas, bit2=Boros")

def linear_search(kode_cari):
    """Mengembalikan indeks kategori, atau -1 jika tidak ketemu."""
    kode_cari = kode_cari.upper()
    for i in range(JUMLAH_KATEGORI):
        if kode_kategori[i] == kode_cari:
            return i
    return -1

def bubble_sort_naik():
    """Urutkan indeks kategori berdasarkan total (kecil -> besar)."""
    urutan = list(range(JUMLAH_KATEGORI))
    for i in range(JUMLAH_KATEGORI - 1):
        for j in range(JUMLAH_KATEGORI - 1 - i):
            if total_kat[urutan[j]] > total_kat[urutan[j + 1]]:
                urutan[j], urutan[j + 1] = urutan[j + 1], urutan[j]
    return urutan

def selection_sort_turun():
    """Urutkan indeks kategori berdasarkan total (besar -> kecil)."""
    urutan = list(range(JUMLAH_KATEGORI))
    for i in range(JUMLAH_KATEGORI - 1):
        idx_maks = i
        for j in range(i + 1, JUMLAH_KATEGORI):
            if total_kat[urutan[j]] > total_kat[urutan[idx_maks]]:
                idx_maks = j
        urutan[i], urutan[idx_maks] = urutan[idx_maks], urutan[i]
    return urutan

def tampil_urutan(judul, urutan):
    print(judul)
    for posisi in range(len(urutan)):
        i = urutan[posisi]
        print(f"  {posisi + 1}. {nama_kategori[i]:<10} {format_rp(total_kat[i]):>14}")


def jumlah_rekursif(data, n):
    """Menjumlahkan n data pertama secara rekursif."""
    tingkat = len(data) - n
    spasi = "  " * tingkat
    print(f"{spasi}-> panggil jumlah_rekursif(n={n})")
    if n == 0:                                   # BASE CASE
        print(f"{spasi}   base case, return 0")
        return 0
    hasil = data[n - 1] + jumlah_rekursif(data, n - 1)
    print(f"{spasi}<- selesai n={n}, return {hasil}")
    return hasil

def demo_flag():
    print("\n--- DEMO OPERASI BITWISE PADA FLAG ---")
    for i in range(JUMLAH_KATEGORI):
        boros = (status_flag[i] & FLAG_BOROS) != 0   # kurung wajib (presedensi)
        print(f"{nama_kategori[i]:<10} flag={status_flag[i]:03b}  boros={boros}")

    flag = status_flag[0]
    print(f"\nContoh pada {nama_kategori[0]}: flag awal = {flag:03b}")
    flag = flag | FLAG_BOROS
    print(f"Setelah OR FLAG_BOROS      = {flag:03b}")
    flag = flag & ~FLAG_BOROS
    print(f"Setelah AND ~FLAG_BOROS    = {flag:03b}")
    flag = flag ^ FLAG_PRIORITAS
    print(f"Setelah XOR FLAG_PRIORITAS = {flag:03b}")
    print(f"Geser kiri (flag << 1)     = {flag << 1:04b}")

def demo_tipe_data():
    print("\n--- DEMO TIPE DATA, CASTING, PRESEDENSI, PRESISI ---")

    persen = total_kat[0] / anggaran[0] * 100
    print(f"Implisit : {total_kat[0]} / {anggaran[0]} * 100 = {persen:.2f} (tipe {type(persen).__name__})")
    print(f"Eksplisit: int(37.9) = {int(37.9)}, float(3) = {float(3)}, int('42') = {int('42')}")

    print(f"Presedensi: 2 + 3 * 4 ** 2 = {2 + 3 * 4 ** 2}   ((2 + 3) * 4) ** 2 = {((2 + 3) * 4) ** 2}")
    print(f"Bitwise   : 1 | 4 & 2 = {1 | 4 & 2}   (1 | 4) & 2 = {(1 | 4) & 2}   (& lebih dulu dari |)")

    print(f"Presisi   : 0.1 + 0.2 = {0.1 + 0.2}")
    print(f"            0.1 + 0.2 == 0.3 ? {0.1 + 0.2 == 0.3}")
    print(f"            abs(selisih) < 1e-9 ? {abs((0.1 + 0.2) - 0.3) < 1e-9}")
    print(f"            round(0.1 + 0.2, 2) = {round(0.1 + 0.2, 2)}")

    hasil16 = 300 * 200
    print(f"Batas 16-bit: 300 * 200 = {hasil16}, muat? {cek_batas_int16(hasil16)}")
    if not cek_batas_int16(hasil16):
        wrap16 = ((hasil16 + 32768) % 65536) - 32768
        print(f"              jika dipaksa 16-bit, meluap menjadi {wrap16}")
    hasil32 = 100000 * 100000
    print(f"Batas 32-bit: 100000 * 100000 = {hasil32}, muat? {cek_batas_int32(hasil32)}")
    if not cek_batas_int32(hasil32):
        wrap32 = ((hasil32 + 2147483648) % 4294967296) - 2147483648
        print(f"              jika dipaksa 32-bit, meluap menjadi {wrap32}")

    x = 1000000
    print(f"Dinamis   : x = {x} ({type(x).__name__})", end="")
    x = x / 3
    print(f" -> x = {x:.2f} ({type(x).__name__})", end="")
    x = "Rp " + str(round(x))
    print(f" -> x = '{x}' ({type(x).__name__})")

    print("Parameter : hitung_sisa(700000, 665000) dipanggil")
    sisa = hitung_sisa(700000, 665000)
    print(f"  nilai kembali = {format_rp(sisa)} (variabel lokal 'sisa' di dalam fungsi sudah hilang)")

def demo_goto():
    """
    Python tidak punya goto. Alur 'label' disimulasikan dengan variabel
    label di dalam while, jadi lompatan tetap terkendali (ada batas percobaan).
    """
    print("\n--- DEMO ALUR LABEL/GOTO: VERIFIKASI PIN ---")
    label = "MULAI"
    percobaan = 0
    while label != "SELESAI":
        if label == "MULAI":
            print("[MULAI] Anda punya 3 kali percobaan. (PIN contoh: 1234)")
            label = "MINTA_PIN"
        elif label == "MINTA_PIN":
            percobaan += 1
            pin = input(f"[MINTA_PIN] Percobaan {percobaan}/3, masukkan PIN: ")
            label = "CEK"
        elif label == "CEK":
            if pin == PIN_BENAR:
                label = "BERHASIL"
            elif percobaan < 3:
                print("[CEK] PIN salah, ulangi.")
                label = "MINTA_PIN"
            else:
                label = "GAGAL"
        elif label == "BERHASIL":
            print("[BERHASIL] PIN benar, akses diberikan.")
            label = "SELESAI"
        elif label == "GAGAL":
            print("[GAGAL] Percobaan habis.")
            label = "SELESAI"


def menu_input_data():
    while True:
        kode = input("\nKode kategori (contoh MAK): ")
        i = linear_search(kode)
        if i == -1:
            print("Kategori tidak ditemukan!")
        else:
            print(f"Input pengeluaran {nama_kategori[i]} (Rp):")
            for j in range(JUMLAH_MINGGU):
                data_keluar[i][j] = input_rupiah(f"  Minggu {j + 1}: ")
            perbarui_semua()
            print("Data berhasil diperbarui.")
        lagi = input("Input kategori lain? (y/t): ")
        if lagi.lower() != "y":
            break

def menu_cari():
    kode = input("\nMasukkan kode kategori: ")
    i = linear_search(kode)
    if i == -1:
        print("Kategori tidak ditemukan.")
    else:
        print(f"Ditemukan: {kode_kategori[i]} - {nama_kategori[i]}")
        print(f"Total    : {format_rp(total_kat[i])} dari anggaran {format_rp(anggaran[i])}")
        print(f"Persen   : {persen_kat[i]:.1f}% ({status_anggaran(persen_kat[i])})")
        print(f"Sisa     : {format_rp(hitung_sisa(anggaran[i], total_kat[i]))}")

def menu_urut():
    print()
    tampil_urutan("Bubble Sort (total pengeluaran naik):", bubble_sort_naik())
    print()
    tampil_urutan("Selection Sort (total pengeluaran turun):", selection_sort_turun())

def menu_rekursif():
    print("\n--- TOTAL PENGELUARAN SEMUA KATEGORI (REKURSIF) ---")
    total = jumlah_rekursif(total_kat, JUMLAH_KATEGORI)
    rata_minggu = total / JUMLAH_MINGGU
    print(f"\nTotal sebulan   : {format_rp(total)}")
    print(f"Rata-rata/minggu: {format_rp(round(rata_minggu))}")

def main():
    for i in range(JUMLAH_KATEGORI):
        kode_kategori[i] = buat_kode(nama_kategori[i])
    perbarui_semua()

    pilihan = -1
    while pilihan != 0:
        print()
        garis(50)
        print("   PENCATAT PENGELUARAN BULANAN MAHASISWA")
        garis(50)
        print("1. Tampilkan data")
        print("2. Input / ubah pengeluaran")
        print("3. Cari kategori (Linear Search)")
        print("4. Urutkan data (Bubble & Selection Sort)")
        print("5. Hitung total sebulan (Rekursif)")
        print("6. Demo flag bitwise")
        print("7. Demo tipe data, casting & presisi")
        print("8. Demo alur label/goto")
        print("0. Keluar")
        pilihan = input_menu()

        if pilihan == 1:
            tampil_tabel()
        elif pilihan == 2:
            menu_input_data()
        elif pilihan == 3:
            menu_cari()
        elif pilihan == 4:
            menu_urut()
        elif pilihan == 5:
            menu_rekursif()
        elif pilihan == 6:
            demo_flag()
        elif pilihan == 7:
            demo_tipe_data()
        elif pilihan == 8:
            demo_goto()
        elif pilihan == 0:
            print("Terima kasih, program selesai.")
        else:
            print("Menu tidak valid!")


main()