# [Materi 10] Flag status memakai bit: MASUK = bit 0, PENTING = bit 1
MASUK, PENTING = 1, 2

# [Materi 12] Array satu dimensi, indeks yang sama = satu transaksi
nama = ["Gaji", "Makan Siang", "Bensin", "Freelance", "Belanja"]
jumlah = [3000000, 25000, 50000, 500000, 150000]
minggu = [1, 1, 2, 3, 4]
status = [MASUK | PENTING, 0, 0, MASUK, 0]


def rupiah(n):
    return "Rp " + f"{n:,}".replace(",", ".")


# [Materi 9, 10, 11] Loop while, konversi string ke int, penanganan error
def baca_angka(pesan, minimum, maksimum):
    while True:
        try:
            n = int(input(pesan))
        except ValueError:
            print("  Harus berupa angka bulat.")
            continue
        if minimum <= n <= maksimum:
            return n
        print(f"  Harus antara {minimum} dan {maksimum}.")


# [Materi 11] List dinamis lewat append
def tambah():
    judul = " ".join(input("Keterangan: ").split()).title()
    if judul == "":
        print("Keterangan tidak boleh kosong.")
        return
    flag = MASUK if baca_angka("Jenis (1=Masuk, 2=Keluar): ", 1, 2) == 1 else 0
    nominal = baca_angka("Nominal (Rp): ", 1, 10**12)
    mg = baca_angka("Minggu ke- (1-4): ", 1, 4)
    if baca_angka("Penting? (1=Ya, 0=Tidak): ", 0, 1):
        flag |= PENTING   # |= mengaktifkan satu bit tanpa mengubah bit lain
    nama.append(judul)
    jumlah.append(nominal)
    minggu.append(mg)
    status.append(flag)


# [Materi 9] Loop for
def lihat():
    for i in range(len(nama)):
        jenis = "Masuk" if status[i] & MASUK else "Keluar"
        print(f"{i + 1:<3}{nama[i]:<14}{jenis:<8}M{minggu[i]}{rupiah(jumlah[i]):>16}")


def ringkasan():
    masuk = sum(j for j, s in zip(jumlah, status) if s & MASUK)
    keluar = sum(jumlah) - masuk
    persen = keluar / masuk * 100 if masuk else 0.0   # "/" menghasilkan float
    print(f"Pemasukan  : {rupiah(masuk)}\nPengeluaran: {rupiah(keluar)}")
    print(f"Saldo      : {rupiah(masuk - keluar)} (pengeluaran {persen:.2f}%)")


# [Materi 15] Array 2D dan [Materi 9] nested loop
def rekap():
    tabel = [[0, 0] for _ in range(4)]   # baris = minggu, kolom = [masuk, keluar]
    for i in range(len(jumlah)):
        tabel[minggu[i] - 1][0 if status[i] & MASUK else 1] += jumlah[i]
    for i in range(4):
        print(f"Minggu {i + 1}", end="")
        for j in range(2):
            print(f"{rupiah(tabel[i][j]):>18}", end="")
        print()


# [Materi 13] Linear Search, mengembalikan jumlah yang cocok
def cari(kata):
    ketemu = 0
    for i in range(len(nama)):
        if kata.lower() in nama[i].lower():
            print(f"  {nama[i]:<14}{rupiah(jumlah[i]):>16}")
            ketemu += 1
    return ketemu


# [Materi 13] Bubble Sort dan Selection Sort pada daftar indeks
def bubble_sort(idx):
    for i in range(len(idx) - 1):
        for j in range(len(idx) - 1 - i):
            if jumlah[idx[j]] < jumlah[idx[j + 1]]:
                idx[j], idx[j + 1] = idx[j + 1], idx[j]


def selection_sort(idx):
    for i in range(len(idx) - 1):
        kecil = i
        for j in range(i + 1, len(idx)):
            if jumlah[idx[j]] < jumlah[idx[kecil]]:
                kecil = j
        idx[i], idx[kecil] = idx[kecil], idx[i]


def urut(fungsi):
    idx = list(range(len(nama)))
    fungsi(idx)
    for i in idx:
        print(f"  {nama[i]:<14}{rupiah(jumlah[i]):>16}")


# [Materi 15] Rekursi: base case tahun == 0, indentasi menunjukkan call stack
def proyeksi(saldo, bunga, tahun, dalam=0):
    print("  " * dalam + f"-> saldo={saldo}, tahun={tahun}")
    hasil = saldo if tahun == 0 else proyeksi(round(saldo * (1 + bunga / 100)), bunga, tahun - 1, dalam + 1)
    print("  " * dalam + f"<- {hasil}")
    return hasil


def main():
    while True:
        print("\n1 Tambah  2 Lihat  3 Ringkasan  4 Rekap  5 Cari")
        print("6 Bubble Sort  7 Selection Sort  8 Proyeksi  0 Keluar")
        pilih = baca_angka("Pilih: ", 0, 8)
        if pilih == 0:
            break
        elif pilih == 1:
            tambah()
        elif pilih == 2:
            lihat()
        elif pilih == 3:
            ringkasan()
        elif pilih == 4:
            rekap()
        elif pilih == 5:
            if cari(input("Kata kunci: ")) == 0:
                print("  Tidak ditemukan.")
        elif pilih == 6:
            urut(bubble_sort)
        elif pilih == 7:
            urut(selection_sort)
        elif pilih == 8:
            proyeksi(baca_angka("Saldo awal: ", 1, 10**12),
                     baca_angka("Bunga (1-50%): ", 1, 50),
                     baca_angka("Tahun (1-12): ", 1, 12))


main()