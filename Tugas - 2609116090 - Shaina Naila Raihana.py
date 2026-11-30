import math
import sys

MAX_RESEP = 10
MAX_PORSI = 500
NAMA_BAHAN = ["Tepung", "Gula", "Mentega", "Telur", "Susu"]
HARGA_GRAM = [12.0, 16.0, 110.0, 35.0, 14.0]
JUMLAH_BAHAN = len(NAMA_BAHAN)

FLAG_TELUR = 1
FLAG_SUSU = 2
FLAG_MENTEGA = 4
FLAG_MANIS = 8
FLAG_OVEN_PANAS = 16
FLAG_FAVORIT = 32
NAMA_FLAG = ["Telur", "Susu", "Mentega", "Manis", "OvenPanas", "Favorit"]
MASK_HEWANI = FLAG_TELUR | FLAG_SUSU | FLAG_MENTEGA

nama = ["Roti Tawar", "Brownies Coklat", "Cookies Oat", "Croissant", "Bolu Gulung"]
durasi = [45, 40, 15, 180, 35]
suhu = [180, 175, 160, 200, 170]
porsi = [10, 12, 24, 8, 8]
flag = [0, 0, 0, 0, 0]
bahan = [
    [500, 30, 40, 50, 200],
    [150, 200, 180, 200, 0],
    [200, 120, 0, 0, 0],
    [400, 40, 250, 0, 150],
    [120, 100, 30, 150, 60],
]


def kapital_awal(teks):
    hasil = ""
    awal_kata = True
    for huruf in teks:
        if huruf == " ":
            awal_kata = True
            hasil += huruf
        elif awal_kata:
            hasil += huruf.upper()
            awal_kata = False
        else:
            hasil += huruf.lower()
    return hasil


def mengandung(teks, kata):
    teks = teks.lower()
    kata = kata.lower()
    for i in range(len(teks) - len(kata) + 1):
        cocok = True
        for j in range(len(kata)):
            if teks[i + j] != kata[j]:
                cocok = False
                break
        if cocok:
            return True
    return False


def hitung_flag(row, suhu_oven):
    f = 0
    if row[3] > 0:
        f |= FLAG_TELUR
    if row[4] > 0:
        f |= FLAG_SUSU
    if row[2] > 0:
        f |= FLAG_MENTEGA
    if row[1] >= 100:
        f |= FLAG_MANIS
    if suhu_oven >= 200:
        f |= FLAG_OVEN_PANAS
    return f


def biner(nilai):
    s = ""
    for bit in range(5, -1, -1):
        s += str((nilai >> bit) & 1)
    return s


def daftar_fitur(f):
    hasil = []
    for bit in range(len(NAMA_FLAG)):
        if (f >> bit) & 1:
            hasil.append(NAMA_FLAG[bit])
    return hasil


def baca_angka(pesan, bawah, atas, tipe=int):
    while True:
        teks = input(pesan).strip().replace(",", ".")
        try:
            nilai = tipe(teks)
        except ValueError:
            print(f"  Masukkan angka bertipe {tipe.__name__}.")
            continue
        if bawah <= nilai <= atas:
            return nilai
        print(f"  Nilai harus antara {bawah} dan {atas}.")


def garis(panjang=76, karakter="="):
    print(karakter * panjang)


def judul(teks):
    garis()
    print(f"{teks:^76}")
    garis()


def pilih_resep(n):
    return baca_angka(f"Nomor resep [1-{n}]: ", 1, n) - 1


def tampil_tabel(n):
    judul("DAFTAR RESEP BAKING")
    print(f"{'No':<4}{'Nama Resep':<20}{'Durasi':>8}{'Suhu':>7}{'Porsi':>7}{'Flag':>10}")
    garis(76, "-")
    for i in range(n):
        print(f"{i + 1:<4}{nama[i]:<20}{durasi[i]:>8}{suhu[i]:>7}{porsi[i]:>7}{biner(flag[i]):>10}")
    garis(76, "-")
    print(f"Terisi {n} dari {MAX_RESEP} slot, sisa {MAX_RESEP - n}.")


def tampil_matriks(n):
    judul("MATRIKS KEBUTUHAN BAHAN (gram)")
    kepala = f"{'Resep':<20}"
    for k in range(JUMLAH_BAHAN):
        kepala += f"{NAMA_BAHAN[k]:>9}"
    print(kepala + f"{'Total':>10}")
    garis(76, "-")
    total_kolom = [0] * JUMLAH_BAHAN
    for i in range(n):
        baris = f"{nama[i]:<20}"
        for k in range(JUMLAH_BAHAN):
            baris += f"{bahan[i][k]:>9}"
            total_kolom[k] += bahan[i][k]
        print(baris + f"{sum(bahan[i]):>10}")
    garis(76, "-")
    foot = f"{'Total':<20}"
    for k in range(JUMLAH_BAHAN):
        foot += f"{total_kolom[k]:>9}"
    print(foot + f"{sum(total_kolom):>10}")


def tambah_resep(n):
    if n >= MAX_RESEP:
        print("  Kapasitas penuh, tidak bisa menambah resep.")
        return n
    judul("TAMBAH RESEP BARU")
    while True:
        nama_baru = kapital_awal(input("Nama resep: ").strip())
        if len(nama_baru) == 0:
            print("  Nama tidak boleh kosong.")
        elif cari_nama(n, nama_baru) != -1:
            print("  Nama sudah ada, gunakan nama lain.")
        else:
            break
    row = []
    for k in range(JUMLAH_BAHAN):
        row.append(baca_angka(f"  {NAMA_BAHAN[k]} (gram, 0-5000): ", 0, 5000))
    nama.append(nama_baru)
    durasi.append(baca_angka("Durasi (menit, 1-1000): ", 1, 1000))
    suhu.append(baca_angka("Suhu oven (C, 0-300): ", 0, 300))
    while True:
        por = baca_angka("Jumlah porsi: ", 1, 100000)
        if por <= MAX_PORSI:
            break
        print(f"  Melebihi batas produksi ({MAX_PORSI} porsi).")
    porsi.append(por)
    bahan.append(row)
    flag.append(hitung_flag(row, suhu[n]))
    print(f"  Resep '{nama_baru}' tersimpan. Flag: {biner(flag[n])}")
    return n + 1


def cari_nama(n, kunci):
    for i in range(n):
        if nama[i].lower() == kunci.lower():
            return i
    return -1


def cari_kata(n, kata):
    hasil = []
    for i in range(n):
        if mengandung(nama[i], kata):
            hasil.append(i)
    return hasil


def cari_flag(n, wajib, larang):
    hasil = []
    for i in range(n):
        if (flag[i] & wajib) == wajib and (flag[i] & larang) == 0:
            hasil.append(i)
    return hasil


def menu_cari(n):
    judul("PENCARIAN RESEP (LINEAR SEARCH)")
    print("1. Nama persis\n2. Nama mengandung kata\n3. Tanpa bahan hewani\n4. Resep favorit")
    pilihan = baca_angka("Pilih [1-4]: ", 1, 4)
    if pilihan == 1:
        idx = cari_nama(n, input("Nama: ").strip())
        hasil = [] if idx == -1 else [idx]
    elif pilihan == 2:
        hasil = cari_kata(n, input("Kata kunci: ").strip())
    elif pilihan == 3:
        hasil = cari_flag(n, 0, MASK_HEWANI)
    else:
        hasil = cari_flag(n, FLAG_FAVORIT, 0)
    print(f"  Ditemukan {len(hasil)} resep.")
    for i in hasil:
        print(f"   {i + 1}. {nama[i]:<20}{durasi[i]:>5} mnt{suhu[i]:>6} C{porsi[i]:>5} porsi")


def tukar(i, j):
    nama[i], nama[j] = nama[j], nama[i]
    durasi[i], durasi[j] = durasi[j], durasi[i]
    suhu[i], suhu[j] = suhu[j], suhu[i]
    porsi[i], porsi[j] = porsi[j], porsi[i]
    flag[i], flag[j] = flag[j], flag[i]
    for k in range(JUMLAH_BAHAN):
        sementara = bahan[i][k]
        bahan[i][k] = bahan[j][k]
        bahan[j][k] = sementara


def lebih_besar(i, j, kunci):
    if kunci == "nama":
        return nama[i].lower() > nama[j].lower()
    if kunci == "durasi":
        return durasi[i] > durasi[j]
    return porsi[i] > porsi[j]


def bubble_sort(n, kunci, naik):
    banding = 0
    tukaran = 0
    for putaran in range(n - 1):
        ada_tukar = False
        for j in range(n - 1 - putaran):
            banding += 1
            perlu = lebih_besar(j, j + 1, kunci) if naik else lebih_besar(j + 1, j, kunci)
            if perlu:
                tukar(j, j + 1)
                tukaran += 1
                ada_tukar = True
        if not ada_tukar:
            break
    return banding, tukaran


def selection_sort(n, kunci, naik):
    banding = 0
    tukaran = 0
    for i in range(n - 1):
        pilih = i
        for j in range(i + 1, n):
            banding += 1
            lebih_baik = lebih_besar(pilih, j, kunci) if naik else lebih_besar(j, pilih, kunci)
            if lebih_baik:
                pilih = j
        if pilih != i:
            tukar(i, pilih)
            tukaran += 1
    return banding, tukaran


def menu_urut(n):
    judul("PENGURUTAN RESEP")
    print("1. Bubble Sort    - durasi\n2. Bubble Sort    - porsi")
    print("3. Selection Sort - nama\n4. Selection Sort - durasi")
    pilihan = baca_angka("Pilih [1-4]: ", 1, 4)
    naik = baca_angka("Urutan (1 = naik, 2 = turun): ", 1, 2) == 1
    if pilihan == 1:
        banding, tukaran = bubble_sort(n, "durasi", naik)
    elif pilihan == 2:
        banding, tukaran = bubble_sort(n, "porsi", naik)
    elif pilihan == 3:
        banding, tukaran = selection_sort(n, "nama", naik)
    else:
        banding, tukaran = selection_sort(n, "durasi", naik)
    print(f"  Selesai: {banding} perbandingan, {tukaran} pertukaran.")
    tampil_tabel(n)


def total_biaya(row, k, level):
    jarak = "   " * level
    print(f"{jarak}masuk  total_biaya(k={k})  frame ke-{level + 1}")
    if k == JUMLAH_BAHAN:
        print(f"{jarak}base case, kembalikan 0.0")
        return 0.0
    biaya_ini = row[k] * HARGA_GRAM[k]
    sisa = total_biaya(row, k + 1, level + 1)
    print(f"{jarak}keluar total_biaya(k={k}) = {biaya_ini:,.0f} + {sisa:,.0f}")
    return biaya_ini + sisa


def faktorial(n, level=0, tampil=False):
    jarak = "   " * level
    if tampil:
        print(f"{jarak}masuk  faktorial({n})")
    if n <= 1:
        if tampil:
            print(f"{jarak}base case n={n}, kembalikan 1")
        return 1
    hasil = n * faktorial(n - 1, level + 1, tampil)
    if tampil:
        print(f"{jarak}keluar faktorial({n}) = {hasil}")
    return hasil


def skala_bahan(row, faktor):
    hasil = [0] * JUMLAH_BAHAN
    for k in range(JUMLAH_BAHAN):
        hasil[k] = int(round(row[k] * faktor))
    return hasil


def menu_biaya(n):
    judul("HITUNG BIAYA DAN SKALA RESEP")
    i = pilih_resep(n)
    faktor = baca_angka("Faktor skala (0.1 - 20): ", 0.1, 20.0, float)
    porsi_baru = min(int(round(porsi[i] * faktor)), MAX_PORSI)
    hasil_skala = skala_bahan(bahan[i], faktor)

    print(f"\n  {nama[i]} x {faktor} menjadi {porsi_baru} porsi")
    print(f"  {'Bahan':<10}{'Asli':>8}{'Skala':>8}{'Rp/gram':>10}{'Subtotal':>14}")
    garis(52, "-")
    for k in range(JUMLAH_BAHAN):
        sub = hasil_skala[k] * HARGA_GRAM[k]
        print(f"  {NAMA_BAHAN[k]:<10}{bahan[i][k]:>8}{hasil_skala[k]:>8}{HARGA_GRAM[k]:>10.2f}{sub:>14,.2f}")

    print("\n  Jejak call stack rekursi:")
    total = total_biaya(hasil_skala, 0, 0)
    per_porsi = total / porsi_baru
    margin = baca_angka("\n  Margin keuntungan (%): ", 0, 300)
    harga_jual = per_porsi * (1 + margin / 100)
    dibulatkan = int(math.ceil(harga_jual / 100)) * 100
    print(f"\n  Total biaya bahan : Rp {total:>12,.2f}")
    print(f"  Biaya per porsi   : Rp {per_porsi:>12,.2f}")
    print(f"  Harga jual        : Rp {harga_jual:>12,.2f}")
    print(f"  Dibulatkan Rp100  : Rp {dibulatkan:>12,}")


def menu_flag(n):
    while True:
        judul("ANALISIS FLAG FITUR (BITWISE)")
        print("1. Tampilkan flag\n2. Ubah status favorit (XOR)\n3. Statistik fitur\n4. Kembali")
        pilihan = baca_angka("Pilih [1-4]: ", 1, 4)
        if pilihan == 1:
            for i in range(n):
                print(f"  {nama[i]:<20}{biner(flag[i]):>8}  {', '.join(daftar_fitur(flag[i]))}")
        elif pilihan == 2:
            i = pilih_resep(n)
            flag[i] ^= FLAG_FAVORIT
            status = "aktif" if flag[i] & FLAG_FAVORIT else "nonaktif"
            print(f"  Favorit {nama[i]}: {status} ({biner(flag[i])})")
        elif pilihan == 3:
            for bit in range(len(NAMA_FLAG)):
                cacah = 0
                for i in range(n):
                    cacah += (flag[i] >> bit) & 1
                print(f"  {NAMA_FLAG[bit]:<12}{cacah:>3}  {'*' * cacah}")
        else:
            return


def ubah_angka(angka):
    angka += 100
    return angka


def ubah_daftar(daftar):
    daftar.append(99)


def demo_konsep():
    judul("DEMO KONSEP PEMROGRAMAN")
    print("[Casting]")
    print(f"  7 + 2.5 = {7 + 2.5} ({type(7 + 2.5).__name__}), 7 / 2 = {7 / 2}, 7 // 2 = {7 // 2}")
    print(f"  int(3.99) = {int(3.99)}, round(2.5) = {round(2.5)}, float('12.5') = {float('12.5')}")
    print("\n[Batas tipe data]")
    print(f"  float maksimum = {sys.float_info.max:.3e}, 1e308 * 10 = {1e308 * 10}")
    print(f"  25! = {faktorial(25)}  (integer Python tidak punya batas tetap)")
    print("\n[Presisi floating-point]")
    total = 0.0
    for _ in range(10):
        total += 0.1
    print(f"  0.1 x 10 = {total!r}, == 1.0 ? {total == 1.0}")
    print(f"  math.isclose = {math.isclose(total, 1.0)}, round(total, 2) = {round(total, 2)}")
    print("\n[Hierarki operator]")
    print(f"  1 << 2 + 1 = {1 << 2 + 1},  (1 << 2) + 1 = {(1 << 2) + 1}")
    print(f"  6 & 3 | 8 ^ 1 = {6 & 3 | 8 ^ 1},  True or False and False = {True or False and False}")
    print("\n[Variabel dinamis]")
    x = 10
    print(f"  x = {x!r:<10} tipe {type(x).__name__}")
    x = x * 1.5
    print(f"  x = {x!r:<10} tipe {type(x).__name__}")
    x = str(int(x)) + " gram"
    print(f"  x = {x!r:<10} tipe {type(x).__name__}")
    print("\n[Parameter formal dan aktual]")
    aktual_angka = 5
    aktual_daftar = [1, 2, 3]
    hasil = ubah_angka(aktual_angka)
    ubah_daftar(aktual_daftar)
    print(f"  ubah_angka(5): aktual tetap {aktual_angka}, return {hasil}")
    print(f"  ubah_daftar  : aktual berubah {aktual_daftar}")
    print("\n[Rekursi faktorial(4)]")
    faktorial(4, 0, True)


def tampil_menu(n):
    judul("SISTEM PENGELOLAAN RESEP BAKING")
    print(f"  Data tersimpan: {n} dari {MAX_RESEP}\n")
    print("  1. Tampilkan resep dan matriks bahan")
    print("  2. Tambah resep baru")
    print("  3. Cari resep")
    print("  4. Urutkan resep")
    print("  5. Hitung biaya dan skala resep")
    print("  6. Analisis flag fitur")
    print("  7. Demo konsep pemrograman")
    print("  0. Keluar")
    garis(76, "-")


def main():
    n = len(nama)
    for i in range(n):
        flag[i] = hitung_flag(bahan[i], suhu[i])
    while True:
        tampil_menu(n)
        pilihan = baca_angka("Pilih menu [0-7]: ", 0, 7)
        if pilihan == 0:
            print("Terima kasih. Selamat membuat kue!")
            break
        elif pilihan == 1:
            tampil_tabel(n)
            tampil_matriks(n)
        elif pilihan == 2:
            n = tambah_resep(n)
        elif pilihan == 3:
            menu_cari(n)
        elif pilihan == 4:
            menu_urut(n)
        elif pilihan == 5:
            menu_biaya(n)
        elif pilihan == 6:
            menu_flag(n)
        else:
            demo_konsep()
        input("\nTekan Enter untuk kembali ke menu...")


main()