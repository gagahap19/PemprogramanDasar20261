import math

MAKS = 10
HARI = 7
nama_hari = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]

PROMO = 1
LARIS = 2
MENIPIS = 4

BATAS_MAX = 32767
BATAS_MIN = -32768

nama = [""] * MAKS
harga = [0] * MAKS
stok = [0] * MAKS
status = [0] * MAKS

jual = [[0] * HARI for i in range(MAKS)]


# fungsi-fungsi bantu

def input_angka(pesan, kecil, besar):
    while True:
        teks = input(pesan)
        try:
            angka = int(teks)
        except ValueError:
            print("  Harus angka bulat ya!")
            continue
        if angka < kecil or angka > besar:
            print(f"  Angka harus antara {kecil} sampai {besar}")
            continue
        return angka


def cek_muat(n):
    return BATAS_MIN <= n <= BATAS_MAX


def overflow(n):
    return (n + 32768) % 65536 - 32768


def rapikan(teks):
    huruf = list(teks.strip())
    awal = True
    for i in range(len(huruf)):
        if huruf[i] == " ":
            awal = True
        elif awal:
            huruf[i] = huruf[i].upper()
            awal = False
        else:
            huruf[i] = huruf[i].lower()
    return "".join(huruf)


def update_status(i):
    if stok[i] <= 5:
        status[i] = status[i] | MENIPIS
    else:
        status[i] = status[i] & ~MENIPIS

    total = 0
    for h in range(HARI):
        total = total + jual[i][h]
    if total >= 20:
        status[i] |= LARIS
    else:
        status[i] &= ~LARIS


def teks_status(flag):
    hasil = ""
    if flag & PROMO:
        hasil += "PROMO "
    if flag & LARIS:
        hasil += "LARIS "
    if flag & MENIPIS:
        hasil += "MENIPIS"
    if hasil == "":
        hasil = "-"
    return hasil


def hitung_diskon(h, persen):
    hasil = h * (100 - persen) / 100
    return round(hasil, 2)


def tambah_barang(jumlah, nama_baru, harga_baru, stok_baru, promo):
    nama[jumlah] = rapikan(nama_baru)
    harga[jumlah] = harga_baru
    stok[jumlah] = stok_baru
    status[jumlah] = PROMO if promo else 0
    update_status(jumlah)
    return jumlah + 1


# tampilan

def tampil_tabel(jumlah):
    print("\n" + "=" * 60)
    print(f"{'No':<4}{'Nama Barang':<20}{'Harga':>10}{'Stok':>6}   Status")
    print("-" * 60)
    for i in range(jumlah):
        print(f"{i + 1:<4}{nama[i]:<20}{harga[i]:>10,}{stok[i]:>6}   {teks_status(status[i])}")
    print("=" * 60)


def tampil_matriks(jumlah):
    print("\nPenjualan per hari")
    print(f"{'Barang':<16}", end="")
    for h in range(HARI):
        print(f"{nama_hari[h]:>5}", end="")
    print(f"{'Total':>7}")
    print("-" * 58)
    for i in range(jumlah):
        print(f"{nama[i]:<16}", end="")
        total = 0
        for h in range(HARI):
            print(f"{jual[i][h]:>5}", end="")
            total += jual[i][h]
        print(f"{total:>7}")


# searching, sorting, rekursif

def linear_search(jumlah, kunci):
    kunci = kunci.strip().lower()
    for i in range(jumlah):
        if nama[i].lower() == kunci:
            return i
    return -1


def tukar(a, b):
    nama[a], nama[b] = nama[b], nama[a]
    harga[a], harga[b] = harga[b], harga[a]
    stok[a], stok[b] = stok[b], stok[a]
    status[a], status[b] = status[b], status[a]
    jual[a], jual[b] = jual[b], jual[a]


def bubble_sort(jumlah):
    for putaran in range(jumlah - 1):
        for j in range(jumlah - 1 - putaran):
            if harga[j] > harga[j + 1]:
                tukar(j, j + 1)


def selection_sort(jumlah):
    for i in range(jumlah - 1):
        kecil = i
        for j in range(i + 1, jumlah):
            if stok[j] < stok[kecil]:
                kecil = j
        if kecil != i:
            tukar(i, kecil)


def total_stok(n, dalam=0):
    spasi = "    " * dalam
    if n == 0:
        print(f"{spasi}n = 0, berhenti, return 0")
        return 0
    print(f"{spasi}hitung n = {n}, stok = {stok[n - 1]}")
    hasil = stok[n - 1] + total_stok(n - 1, dalam + 1)
    print(f"{spasi}balik dari n = {n}, hasil = {hasil}")
    return hasil


# demo konsep & debugging

def ubah(angka, daftar):
    lokal = 100
    print("  masuk fungsi   -> id(angka) =", id(angka), "| id(daftar) =", id(daftar))
    angka = angka + 1
    daftar.append(lokal)
    print("  setelah diubah -> id(angka) =", id(angka), "| id(daftar) =", id(daftar))
    print("  di dalam fungsi -> angka =", angka, "| daftar =", daftar)
    return angka


def demo():
    print("\n--- Floating point ---")
    a = 0.1 + 0.2
    print("0.1 + 0.2 =", a)
    print("a == 0.3 ?", a == 0.3)
    print("isclose  ?", math.isclose(a, 0.3))
    print("round    =", round(a, 2))

    print("\n--- Type casting ---")
    print("5 + 2.5 =", 5 + 2.5, "(implisit jadi float)")
    print("int(7.9) =", int(7.9), "(eksplisit, desimal dibuang)")
    print("str(25) + '0' =", str(25) + "0")

    print("\n--- Batas tipe data (short 16 bit) ---")
    x = 32767
    print(x, "muat?", cek_muat(x))
    print(x + 1, "muat?", cek_muat(x + 1), "-> kalau overflow jadi", overflow(x + 1))

    print("\n--- Bitwise & operator precedence ---")
    s = PROMO | MENIPIS
    print(f"PROMO | MENIPIS = {s:03b}")
    print("ada flag MENIPIS?", (s & MENIPIS) != 0)
    print("ada flag LARIS?  ", (s & LARIS) != 0)
    print("2 + 3 << 1   =", 2 + 3 << 1, "(tambah dulu, baru geser)")
    print("2 + (3 << 1) =", 2 + (3 << 1))

    print("\n--- Variabel & memori ---")
    angka = 5
    daftar = [1, 2]
    print("sebelum  -> angka =", angka, "| daftar =", daftar, "| id(angka) =", id(angka))
    hasil = ubah(angka, daftar)
    print("sesudah  -> angka =", angka, "| daftar =", daftar, "| return =", hasil)
    angka = "sekarang jadi teks"
    print("angka sekarang bertipe:", type(angka).__name__)


def debug():
    print("\nCek otomatis:")
    assert rapikan("  sABun MANDI ") == "Sabun Mandi"
    assert hitung_diskon(10000, 15) == 8500.0
    assert cek_muat(32767) and not cek_muat(32768)
    assert overflow(32768) == -32768
    print("semua cek lolos")
    h, p = 12500, 15
    print(f"trace diskon: h={h}, p={p} -> h*(100-p)={h * (100 - p)} -> dibagi 100 = {h * (100 - p) / 100}")


# program utama

def main():
    jumlah = 0
    posisi = "MENU"

    print("=== PROGRAM STOK WARUNG DAENG ===")

    while posisi != "SELESAI":

        if posisi == "MENU":
            print("\n[MENU]")
            print("1. Tambah barang")
            print("2. Lihat daftar barang")
            print("3. Cari barang")
            print("4. Catat penjualan")
            print("5. Lihat matriks penjualan")
            print("6. Urutkan barang")
            print("7. Total stok (rekursif)")
            print("8. Demo konsep")
            print("9. Cek debug")
            print("0. Keluar")
            pilih = input_angka("Pilih: ", 0, 9)
            tujuan = ["SELESAI", "TAMBAH", "LIHAT", "CARI", "JUAL",
                      "MATRIKS", "URUT", "REKURSIF", "DEMO", "DEBUG"]
            posisi = tujuan[pilih]

        elif posisi == "TAMBAH":
            while True:
                if jumlah >= MAKS:
                    print("Gudang penuh!")
                    break
                n = input("Nama barang  : ")
                if n.strip() == "":
                    print("  Nama jangan kosong")
                    continue
                h = input_angka("Harga (Rp)   : ", 1, 10000000)
                s = input_angka("Stok awal     : ", 0, 40000)
                if not cek_muat(s):
                    print("  Stok melebihi batas short, dipotong jadi", BATAS_MAX)
                    s = BATAS_MAX
                promo = input("Promo? (y/n)  : ").lower() == "y"
                jumlah = tambah_barang(jumlah, n, h, s, promo)
                print("  Tersimpan.")
                if input("Tambah lagi? (y/n): ").lower() != "y":
                    break
            posisi = "MENU"

        elif posisi == "LIHAT":
            if jumlah == 0:
                print("Belum ada barang.")
            else:
                tampil_tabel(jumlah)
            posisi = "MENU"

        elif posisi == "CARI":
            if jumlah == 0:
                print("Belum ada barang.")
            else:
                idx = linear_search(jumlah, input("Cari nama barang: "))
                if idx == -1:
                    print("Barang tidak ada.")
                else:
                    print(f"Ketemu: {nama[idx]}, Rp {harga[idx]:,}, stok {stok[idx]}")
                    print(f"Harga kalau diskon 15%: Rp {hitung_diskon(harga[idx], 15):,.2f}")
            posisi = "MENU"

        elif posisi == "JUAL":
            if jumlah == 0:
                print("Belum ada barang.")
            else:
                tampil_tabel(jumlah)
                i = input_angka("Nomor barang    : ", 1, jumlah) - 1
                hari = input_angka("Hari (1=Senin)  : ", 1, HARI) - 1
                qty = input_angka("Jumlah terjual  : ", 1, 40000)
                if qty > stok[i]:
                    print("  Stok tidak cukup, sisa", stok[i])
                elif not cek_muat(jual[i][hari] + qty):
                    print("  Total penjualan melebihi batas tipe data")
                else:
                    jual[i][hari] += qty
                    stok[i] -= qty
                    update_status(i)
                    print("  Penjualan dicatat.")
            posisi = "MENU"

        elif posisi == "MATRIKS":
            if jumlah == 0:
                print("Belum ada barang.")
            else:
                tampil_matriks(jumlah)
            posisi = "MENU"

        elif posisi == "URUT":
            if jumlah == 0:
                print("Belum ada barang.")
            else:
                print("1. Bubble Sort (harga termurah)")
                print("2. Selection Sort (stok tersedikit)")
                if input_angka("Pilih: ", 1, 2) == 1:
                    bubble_sort(jumlah)
                else:
                    selection_sort(jumlah)
                tampil_tabel(jumlah)
            posisi = "MENU"

        elif posisi == "REKURSIF":
            if jumlah == 0:
                print("Belum ada barang.")
            else:
                print("Proses rekursi (call stack):")
                print("Total stok =", total_stok(jumlah))
            posisi = "MENU"

        elif posisi == "DEMO":
            demo()
            posisi = "MENU"

        elif posisi == "DEBUG":
            debug()
            posisi = "MENU"

    print("\nSampai jumpa!")


main()
