import inspect
import math

# FLAG STATUS (BITWISE)
TERSEDIA = 1  # 0001
PROMO = 2     # 0010
HABIS = 4     # 0100

# Batas kapasitas angka (mengacu batas int 32-bit bertanda)
BATAS_MAX = 2_147_483_647
BATAS_MIN = -2_147_483_648

barang = ["Nasi Goreng", "Es Teh", "Air Mineral"]
harga = [15000, 5000, 4000]
stok = [10, 15, 0]
flag_status = [TERSEDIA | PROMO, TERSEDIA, HABIS]
transaksi = [[0, 0] for _ in range(len(barang))]  # [terjual, pendapatan]


# Simulasi label & goto terkendali di Python
class _Lompat(Exception):
    def __init__(self, label):
        super().__init__(label)
        self.label = label


def goto(label):
    raise _Lompat(label)


def cek_batas_angka(nilai):
    if nilai < BATAS_MIN or nilai > BATAS_MAX:
        print(f"  [!] Angka di luar batas kapasitas ({BATAS_MIN} s.d. {BATAS_MAX}).")
        return False
    return True


def sinkron_flag(i):
    if stok[i] <= 0:
        stok[i] = 0
        flag_status[i] = (flag_status[i] & ~TERSEDIA) | HABIS
    else:
        flag_status[i] = (flag_status[i] & ~HABIS) | TERSEDIA


def label_flag(f):
    hasil = []
    if f & TERSEDIA:
        hasil.append("TERSEDIA")
    if f & PROMO:
        hasil.append("PROMO")
    if f & HABIS:
        hasil.append("HABIS")
    return ", ".join(hasil) if hasil else "-"


def tampil():
    total_unit = sum(stok)
    print("\n+" + "-" * 64 + "+")
    print("|               DAFTAR MENU & STOK KANTIN SEHAT                 |")
    print(f"| Total Item: {len(barang):<3} | Total Stok Tersedia: {total_unit:<4} unit            |")
    print("+" + "-" * 64 + "+")
    print(f"| {'No':<2} | {'Nama Barang':<16} | {'Harga':>9} | {'Stok':>4} | {'Status Flag':<19} |")
    print("+" + "-" * 64 + "+")
    for i in range(len(barang)):
        sinkron_flag(i)
        print(
            f"| {i + 1:<2} | {barang[i]:<16} | Rp{harga[i]:>7,} | {stok[i]:>4} | {label_flag(flag_status[i]):<19} |"
        )
    print("+" + "-" * 64 + "+")


def cari(nama):  # Linear Search
    target = nama.strip().lower()
    for i in range(len(barang)):
        if barang[i].lower() == target:
            return i
    return -1


def minta_angka(pesan):
    # Simulasi do-while: minta input minimal 1 kali sampai berupa angka bulat
    while True:
        teks = input(pesan).strip()
        try:
            angka = int(teks)
            if cek_batas_angka(angka):
                return angka
        except ValueError:
            print("  [!] Masukkan angka bulat saja.")


def jual():
    tampil()
    nama = input("Masukkan nama barang yang dibeli: ")
    try:
        idx = cari(nama)
        if idx != -1:
            sinkron_flag(idx)

        if idx == -1 or (flag_status[idx] & HABIS):
            print("  [!] Barang tidak ditemukan atau sedang HABIS.")
            goto("batal_jual")

        while True:
            jml = minta_angka(f"Jumlah beli (1 - {stok[idx]}): ")
            if 0 < jml <= stok[idx]:
                break
            print(f"  [!] Jumlah harus di antara 1 sampai {stok[idx]}.")

        if harga[idx] > 0 and jml > BATAS_MAX // harga[idx]:
            print("  [!] Total bayar melebihi batas kapasitas angka!")
            goto("batal_jual")

        total = harga[idx] * jml
        stok[idx] -= jml
        transaksi[idx][0] += jml
        transaksi[idx][1] += total
        sinkron_flag(idx)

        print("\n+" + "-" * 42 + "+")
        print("|             STRUK TRANSAKSI              |")
        print("+" + "-" * 42 + "+")
        print(f"| Barang : {barang[idx]:<31} |")
        print(f"| Harga  : Rp{harga[idx]:>29,} |")
        print(f"| Jumlah : {jml:>31} |")
        print(f"| Total  : Rp{total:>29,} |")
        print("+" + "-" * 42 + "+")
        return

    except _Lompat as lompat:
        if lompat.label == "batal_jual":
            print("  [goto -> batal_jual] Transaksi dibatalkan.")


def urut_harga():  # Bubble Sort (nested loop)
    for i in range(len(harga)):
        for j in range(len(harga) - i - 1):
            if harga[j] > harga[j + 1]:
                harga[j], harga[j + 1] = harga[j + 1], harga[j]
                barang[j], barang[j + 1] = barang[j + 1], barang[j]
                stok[j], stok[j + 1] = stok[j + 1], stok[j]
                flag_status[j], flag_status[j + 1] = flag_status[j + 1], flag_status[j]
                transaksi[j], transaksi[j + 1] = transaksi[j + 1], transaksi[j]
    print("  [OK] Data diurutkan berdasarkan harga (termurah ke termahal).")


def urut_stok():  # Selection Sort (nested loop)
    for i in range(len(stok)):
        maks = i
        for j in range(i + 1, len(stok)):
            if stok[j] > stok[maks]:
                maks = j
        barang[i], barang[maks] = barang[maks], barang[i]
        harga[i], harga[maks] = harga[maks], harga[i]
        stok[i], stok[maks] = stok[maks], stok[i]
        flag_status[i], flag_status[maks] = flag_status[maks], flag_status[i]
        transaksi[i], transaksi[maks] = transaksi[maks], transaksi[i]
    print("  [OK] Data diurutkan berdasarkan stok (terbanyak ke tersedikit).")


def total_rekursif(i=0):  # Rekursi + alokasi frame call stack
    frame = inspect.currentframe()
    frame_id = id(frame) if frame is not None else 0
    del frame
    print(f"  -> Alokasi Frame #{i + 1} | indeks={i} | frame_id={frame_id}")
    if i == len(transaksi):  # Base case (frame dilepas saat return)
        return 0
    return transaksi[i][1] + total_rekursif(i + 1)


def demo():
    implisit = 10 + 0.5
    eksplisit = int(12.9)
    chars = list("KANTIN")
    chars.reverse()

    # Demonstrasi perilaku dinamis variabel (tipe berubah saat jalan)
    var_dinamis = 25
    tipe_awal = type(var_dinamis).__name__
    var_dinamis = f"{var_dinamis} item"
    tipe_akhir = type(var_dinamis).__name__

    print("\n+" + "-" * 58 + "+")
    print("|" + "DEMONSTRASI TIPE DATA & OPERATOR".center(58) + "|")
    print("+" + "-" * 58 + "+")
    print(f"| {'Casting implisit (10 + 0.5)':<28} : {str(implisit):<25} |")
    print(f"| {'Casting eksplisit (int(12.9))':<28} : {str(eksplisit):<25} |")
    print(f"| {'Preseden (2 + 3 * 4)':<28} : {str(2 + 3 * 4):<25} |")
    print(f"| {'Bitwise (1 | 2)':<28} : {str(1 | 2):<25} |")
    print(f"| {'Float 0.1+0.2 ~= 0.3':<28} : {str(math.isclose(0.1 + 0.2, 0.3)):<25} |")
    print(f'| {"Manipulasi char (KANTIN)":<28} : {"".join(chars):<25} |')
    print(f"| {'Batas max int 32-bit':<28} : {str(BATAS_MAX):<25} |")
    print(f"| {f'Var dinamis ({tipe_awal}->{tipe_akhir})':<28} : {var_dinamis:<25} |")
    print("+" + "-" * 58 + "+")

# Loop menu utama (simulasi do-while: jalan minimal 1x sampai pilih 7)
try:
    while True:
        print("\n+" + "=" * 46 + "+")
        print("|           SISTEM KASIR KANTIN                |")
        print("+" + "=" * 46 + "+")
        print("|  [1] Lihat Daftar Barang & Flag              |")
        print("|  [2] Jual Barang & Cetak Struk               |")
        print("|  [3] Cari Barang (Linear Search)             |")
        print("|  [4] Urutkan Harga (Bubble Sort)             |")
        print("|  [5] Urutkan Stok (Selection Sort)           |")
        print("|  [6] Laporan Rekursi (Call Stack) & Demo     |")
        print("|  [7] Keluar                                  |")
        print("+" + "=" * 46 + "+")

        pilih = input("Pilih menu [1-7]: ").strip()

        if pilih == "1":
            tampil()
        elif pilih == "2":
            jual()
        elif pilih == "3":
            idx = cari(input("Masukkan nama barang yang dicari: "))
            if idx != -1:
                sinkron_flag(idx)
                print(
                    f"  [OK] Ditemukan: {barang[idx]} | Harga: Rp{harga[idx]:,} | "
                    f"Stok: {stok[idx]} | Flag: {label_flag(flag_status[idx])}"
                )
            else:
                print("  [!] Barang tidak ditemukan.")
        elif pilih == "4":
            urut_harga()
            tampil()
        elif pilih == "5":
            urut_stok()
            tampil()
        elif pilih == "6":
            print("\nJejak Call Stack Rekursi Total Pendapatan:")
            omzet = total_rekursif()
            print(f"Total Pendapatan: Rp{omzet:,}")
            demo()
        elif pilih == "7":
            goto("selesai")
        else:
            print("  [!] Pilihan tidak tersedia, silakan pilih 1-7.")

except _Lompat as lompat:
    if lompat.label == "selesai":
        print("\n[goto -> selesai] Terima kasih telah menggunakan Sistem Kasir Kantin.")
