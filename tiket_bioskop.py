# ==========================================================
#        SISTEM DATA PENJUALAN TIKET BIOSKOP
#        Aplikasi konsol berbasis text mode (Python)
# ==========================================================

# ---------------- KONSTANTA ----------------
MAKS_TRANSAKSI = 20            # kapasitas maksimal array transaksi
JUMLAH_KURSI   = 10            # jumlah kursi per film
BATAS_BYTE     = 255           # batas tipe data 1 byte (unsigned)
BATAS_INT32    = 2147483647    # batas tipe data int 32-bit
DEBUG          = False         # mode debugging (bisa dinyalakan di menu)

# Flag promo (bitwise) -> setiap promo memakai 1 bit
MEMBER  = 1    # 0b001 -> diskon 10%
PELAJAR = 2    # 0b010 -> potongan Rp5.000 per tiket
SNACK   = 4    # 0b100 -> tambah paket snack Rp25.000

# ---------------- DATA FILM (array 1 dimensi) ----------------
film  = ["AVENGERS", "FROZEN", "PENGABDI SETAN"]
harga = [50000, 40000, 45000]

# ---------------- DATA KURSI (matriks 2 dimensi) ----------------
# baris = film, kolom = nomor kursi, 0 = kosong, 1 = terisi
kursi = [
    [1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
]

# ---------------- DATA TRANSAKSI (array 1 dimensi sejajar) ----------------
pembeli  = ["RINA", "BUDI", "AGUS"]
t_film   = [0, 1, 2]                # indeks film
t_jumlah = [2, 1, 2]                # jumlah tiket
t_kursi  = ["1,2", "4", "9,10"]     # nomor kursi
t_promo  = [MEMBER, PELAJAR, 0]     # flag promo
t_total  = [90000, 35000, 90000]    # total bayar


# ==========================================================
#   FUNGSI BANTU
# ==========================================================
def huruf_besar(teks):
    # manipulasi string sebagai char array: a-z diubah jadi A-Z
    huruf = list(teks.strip())              # string -> array karakter
    for i in range(len(huruf)):
        kode = ord(huruf[i])                # karakter -> kode ASCII
        if kode >= 97 and kode <= 122:
            huruf[i] = chr(kode - 32)       # selisih huruf kecil & besar = 32
    return "".join(huruf)                   # array karakter -> string


def singkatan(judul):
    # mengambil huruf pertama setiap kata, contoh: PENGABDI SETAN -> PS
    hasil = ""
    for i in range(len(judul)):
        if i == 0 or judul[i - 1] == " ":
            hasil = hasil + judul[i]
    return hasil


def rupiah(angka):
    # format angka menjadi Rp50.000
    return "Rp" + f"{int(angka):,}".replace(",", ".")


def input_angka(pesan, minimal, maksimal):
    # do-while: input diminta minimal 1 kali, diulang sampai benar
    while True:
        x = input(pesan)                    # x bertipe str
        tipe_awal = type(x).__name__
        try:
            x = int(x)                      # casting eksplisit str -> int
        except ValueError:
            print("  [!] Harus angka bulat!")
            continue
        if DEBUG:
            print(f"  [debug] tipe x berubah: {tipe_awal} -> {type(x).__name__}")
        if x < minimal or x > maksimal:
            print(f"  [!] Masukkan angka {minimal} - {maksimal}!")
            continue
        return x


# ==========================================================
#   FUNGSI PERHITUNGAN
# ==========================================================
def harga_rekursif(harga_satuan, n, tampil=False):
    # FUNGSI REKURSIF: total harga n tiket = harga + total harga (n-1) tiket
    jarak = "  " * (5 - n) if n <= 5 else ""
    if tampil:
        print(f"{jarak}masuk  harga_rekursif(n={n})")
    if n == 0:                               # BASE CASE
        if tampil:
            print(f"{jarak}base case -> return 0")
        return 0
    hasil = harga_satuan + harga_rekursif(harga_satuan, n - 1, tampil)
    if tampil:
        print(f"{jarak}keluar harga_rekursif(n={n}) -> return {hasil}")
    return hasil


def hitung_total(harga_satuan, jumlah, promo):
    # parameter formal: harga_satuan, jumlah, promo
    total = harga_rekursif(harga_satuan, jumlah, jumlah <= 5)   # nilai int
    if DEBUG:
        print("  [debug] total =", total, "tipe", type(total).__name__)

    if promo & PELAJAR:                       # cek bit PELAJAR
        total = total - 5000 * jumlah         # * dikerjakan dulu, baru -
    if promo & MEMBER:                        # cek bit MEMBER
        total = total * 0.9                   # casting implisit: int * float -> float
        if DEBUG:
            print("  [debug] total =", total, "tipe", type(total).__name__)
    if promo & SNACK:                         # cek bit SNACK
        total = total + 25000

    total = int(round(total))                 # casting eksplisit float -> int
    if DEBUG:
        print("  [debug] total =", total, "tipe", type(total).__name__)
    return total                              # return value


def teks_promo(promo):
    # membaca setiap bit flag promo
    hasil = ""
    if promo & MEMBER:
        hasil = hasil + "Member "
    if promo & PELAJAR:
        hasil = hasil + "Pelajar "
    if promo & SNACK:
        hasil = hasil + "Snack "
    if hasil == "":
        hasil = "-"
    return hasil.strip()


def sisa_kursi(idx_film):
    # menghitung kursi kosong pada satu baris matriks
    kosong = 0
    for j in range(JUMLAH_KURSI):
        if kursi[idx_film][j] == 0:
            kosong = kosong + 1
    return kosong


# ==========================================================
#   FUNGSI PENCARIAN & PENGURUTAN
# ==========================================================
def linear_search(arr, cari):
    # mencari dari indeks 0 sampai akhir satu per satu
    for i in range(len(arr)):
        if arr[i] == cari:
            return i
    return -1


def bubble_sort(urutan):
    # urutkan total bayar dari terbesar (yang diurutkan hanya indeksnya)
    n = len(urutan)
    for i in range(n - 1):
        tukar = False
        for j in range(n - i - 1):
            if t_total[urutan[j]] < t_total[urutan[j + 1]]:
                urutan[j], urutan[j + 1] = urutan[j + 1], urutan[j]
                tukar = True
        if DEBUG:
            print("  [debug] putaran", i + 1, ":", urutan)
        if not tukar:                         # sudah urut, berhenti lebih cepat
            break
    return urutan


def selection_sort(urutan):
    # urutkan nama pembeli A-Z
    n = len(urutan)
    for i in range(n - 1):
        idx_min = i
        for j in range(i + 1, n):
            if pembeli[urutan[j]] < pembeli[urutan[idx_min]]:
                idx_min = j
        urutan[i], urutan[idx_min] = urutan[idx_min], urutan[i]
        if DEBUG:
            print("  [debug] putaran", i + 1, ":", urutan)
    return urutan


# ==========================================================
#   FUNGSI MENU
# ==========================================================
def tampil_kursi():
    print("=" * 62)
    print("DENAH KURSI   ( [ ] = kosong , [X] = terisi )")
    print("=" * 62)
    print(f"{'Film':<16}", end="")
    for j in range(JUMLAH_KURSI):
        print(f"{j + 1:^4}", end="")
    print()
    print("-" * 62)
    # nested loop: baris = film, kolom = kursi
    for i in range(len(film)):
        print(f"{film[i]:<16}", end="")
        for j in range(JUMLAH_KURSI):
            if kursi[i][j] == 1:
                print("[X] ", end="")
            else:
                print("[ ] ", end="")
        print()
    print("=" * 62)


def tampil_film():
    print("=" * 50)
    print(f"{'No':<4}{'Kode':<6}{'Judul Film':<18}{'Harga':>10}{'Sisa':>8}")
    print("-" * 50)
    for i in range(len(film)):
        print(f"{i + 1:<4}{singkatan(film[i]):<6}{film[i]:<18}"
              f"{rupiah(harga[i]):>10}{sisa_kursi(i):>8}")
    print("=" * 50)


def tampil_transaksi(urutan):
    if len(urutan) == 0:
        print("Belum ada transaksi.")
        return
    print("=" * 80)
    print(f"{'No':<4}{'Pembeli':<12}{'Film':<16}{'Tiket':>6}  {'Kursi':<8}"
          f"{'Promo':<22}{'Total':>12}")
    print("-" * 80)
    for i in range(len(urutan)):
        k = urutan[i]
        print(f"{i + 1:<4}{pembeli[k][:11]:<12}{film[t_film[k]]:<16}{t_jumlah[k]:>6}  "
              f"{t_kursi[k]:<8}{teks_promo(t_promo[k]):<22}{rupiah(t_total[k]):>12}")
    print("=" * 80)


def beli_tiket():
    if len(pembeli) >= MAKS_TRANSAKSI:
        print("Kapasitas transaksi penuh!")
        return

    # simulasi LABEL & GOTO: variabel label menentukan langkah berikutnya
    label = "PILIH_FILM"
    while True:
        if label == "PILIH_FILM":
            tampil_film()
            f = input_angka("Pilih film (0 = batal): ", 0, len(film)) - 1
            if f == -1:
                print("Pembelian dibatalkan.")
                return
            if sisa_kursi(f) == 0:
                print("Kursi film ini sudah penuh!")
                continue                       # goto PILIH_FILM
            label = "INPUT_NAMA"               # goto INPUT_NAMA

        elif label == "INPUT_NAMA":
            nm = huruf_besar(input("Nama pembeli: "))
            if nm == "":
                print("Nama tidak boleh kosong!")
                continue                       # goto INPUT_NAMA
            label = "PILIH_KURSI"

        elif label == "PILIH_KURSI":
            # jumlah tiket juga dicek terhadap batas 1 byte
            jml = input_angka("Jumlah tiket: ", 1, BATAS_BYTE)
            if jml > sisa_kursi(f):
                print(f"Kursi tersisa hanya {sisa_kursi(f)}!")
                continue                       # goto PILIH_KURSI
            tampil_kursi()
            dipilih = []
            for t in range(jml):               # perulangan for (luar)
                while True:                    # perulangan while (dalam) -> nested loop
                    no = input_angka(f"  Kursi tiket ke-{t + 1}: ", 1, JUMLAH_KURSI)
                    if kursi[f][no - 1] == 1 or linear_search(dipilih, no) != -1:
                        print("  Kursi sudah terisi, pilih yang lain!")
                    else:
                        dipilih.append(no)
                        break
            label = "PROMO"

        elif label == "PROMO":
            promo = 0
            if huruf_besar(input("Punya kartu member? (y/n): ")) == "Y":
                promo = promo | MEMBER         # nyalakan bit MEMBER
            if huruf_besar(input("Pelajar? (y/n): ")) == "Y":
                promo = promo | PELAJAR        # nyalakan bit PELAJAR
            if huruf_besar(input("Tambah paket snack? (y/n): ")) == "Y":
                promo = promo | SNACK          # nyalakan bit SNACK
            print(f"Flag promo = {promo} (biner {promo:03b})")
            print("Proses call stack menghitung harga tiket:")
            total = hitung_total(harga[f], jml, promo)   # parameter aktual
            if total > BATAS_INT32:
                print("Total melebihi batas int 32-bit!")
                return
            print(f"Total bayar: {rupiah(total)}")
            label = "BAYAR"

        elif label == "BAYAR":
            uang = input_angka("Uang bayar: ", 0, BATAS_INT32)
            if uang < total:
                print("Uang kurang!")
                continue                       # goto BAYAR
            label = "SIMPAN"

        elif label == "SIMPAN":
            teks_kursi = ""
            for i in range(len(dipilih)):
                kursi[f][dipilih[i] - 1] = 1   # tandai kursi terisi di matriks
                teks_kursi = teks_kursi + str(dipilih[i])   # casting int -> str
                if i < len(dipilih) - 1:
                    teks_kursi = teks_kursi + ","
            pembeli.append(nm)
            t_film.append(f)
            t_jumlah.append(jml)
            t_kursi.append(teks_kursi)
            t_promo.append(promo)
            t_total.append(total)

            print("\n" + "=" * 36)
            print(f"{'STRUK TIKET BIOSKOP':^36}")
            print("-" * 36)
            print(f"{'Kode Tiket':<12}: {singkatan(film[f])}-{len(pembeli):03d}")
            print(f"{'Pembeli':<12}: {nm}")
            print(f"{'Film':<12}: {film[f]}")
            print(f"{'Kursi':<12}: {teks_kursi}")
            print(f"{'Promo':<12}: {teks_promo(promo)}")
            print(f"{'Total':<12}: {rupiah(total)}")
            print(f"{'Bayar':<12}: {rupiah(uang)}")
            print(f"{'Kembali':<12}: {rupiah(uang - total)}")
            print("=" * 36)
            break


def cari_transaksi():
    cari = huruf_besar(input("Nama pembeli yang dicari: "))
    idx = linear_search(pembeli, cari)
    if idx == -1:
        print("Data tidak ditemukan.")
    else:
        print("Data ditemukan di indeks", idx)
        tampil_transaksi([idx])


def laporan():
    print("=" * 56)
    print(f"{'Film':<16}{'Tiket':>7}{'Pendapatan':>15}{'Rata/Tiket':>15}")
    print("-" * 56)
    total_semua = 0
    for i in range(len(film)):                    # loop luar: setiap film
        tiket = 0
        uang = 0
        for k in range(len(pembeli)):             # loop dalam: setiap transaksi
            if t_film[k] == i:
                tiket = tiket + t_jumlah[k]
                uang = uang + t_total[k]
        if tiket > 0:
            rata = uang / tiket                   # casting implisit -> float
        else:
            rata = 0.0
        print(f"{film[i]:<16}{tiket:>7}{rupiah(uang):>15}{rata:>15.2f}")
        total_semua = total_semua + uang
    print("-" * 56)
    print(f"{'TOTAL PENDAPATAN':<23}{rupiah(total_semua):>15}")
    print("=" * 56)

    # demo presisi floating-point
    a = 0.1 + 0.2
    print(f"\nCatatan presisi float: 0.1 + 0.2 = {a}")
    print(f"0.1 + 0.2 == 0.3          -> {a == 0.3}")
    print(f"abs(a - 0.3) < 1e-9       -> {abs(a - 0.3) < 1e-9}  (cara aman)")
    print("Karena itu total bayar selalu dibulatkan dengan round().")


def main():
    global DEBUG
    # do-while: menu tampil minimal 1 kali, berhenti saat pilih 0
    while True:
        print("\n=== SISTEM PENJUALAN TIKET BIOSKOP ===")
        print("1. Lihat film & denah kursi")
        print("2. Beli tiket")
        print("3. Lihat semua transaksi")
        print("4. Cari transaksi (Linear Search)")
        print("5. Urut total bayar terbesar (Bubble Sort)")
        print("6. Urut nama pembeli A-Z (Selection Sort)")
        print("7. Laporan pendapatan")
        print(f"8. Mode debug [{'ON' if DEBUG else 'OFF'}]")
        print("0. Keluar")
        pilih = input("Pilih: ")

        if pilih == "1":
            tampil_film()
            tampil_kursi()
        elif pilih == "2":
            beli_tiket()
        elif pilih == "3":
            tampil_transaksi(list(range(len(pembeli))))
        elif pilih == "4":
            cari_transaksi()
        elif pilih == "5":
            tampil_transaksi(bubble_sort(list(range(len(pembeli)))))
        elif pilih == "6":
            tampil_transaksi(selection_sort(list(range(len(pembeli)))))
        elif pilih == "7":
            laporan()
        elif pilih == "8":
            DEBUG = not DEBUG                    # nilai variabel berubah saat program berjalan
            print("Mode debug:", "ON" if DEBUG else "OFF")
        elif pilih != "0":
            print("Pilihan tidak ada!")

        if pilih == "0":                         # kondisi do-while dicek di akhir
            break
    print("Terima kasih, program selesai.")


main()
