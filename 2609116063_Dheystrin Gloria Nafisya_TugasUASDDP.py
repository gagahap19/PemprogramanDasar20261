"""
PROGRAM TOKO BUKU MOONKNIGHT
"""

# ============================== KONSTANTA ====================================
KAPASITAS = 8            # jumlah maksimum buku
PANJANG_JUDUL = 28       # panjang char array judul
MAKS_KERANJANG = 5       # baris matriks keranjang
MAKS_RIWAYAT = 10        # baris matriks riwayat
MAKS_QTY = 50
INT32_MAKS = 2 ** 31 - 1
LEBAR = 70

# Flag status buku (bitwise: 1 bit = 1 fitur)
FLAG_BESTSELLER = 0b0001
FLAG_DISKON = 0b0010
FLAG_EBOOK = 0b0100
FLAG_HABIS = 0b1000
NAMA_FLAG = ["BEST", "DISKON", "EBOOK", "HABIS"]

PERSEN_DISKON = 10
PERSEN_PPN = 11

# ======================= CHAR ARRAY (MANIPULASI STRING) ======================
def ke_char_array(teks):
    """String -> char array berukuran tetap (diisi spasi)."""
    arr = [' '] * PANJANG_JUDUL
    for i in range(min(len(teks), PANJANG_JUDUL)):
        arr[i] = teks[i]
    return arr

def dari_char_array(arr):
    """Char array -> string (spasi pengisi di belakang dibuang)."""
    panjang = len(arr)
    while panjang > 0 and arr[panjang - 1] == ' ':
        panjang -= 1
    hasil = ""
    for i in range(panjang):
        hasil += arr[i]
    return hasil

def huruf_kecil(ch):
    """Huruf besar -> kecil lewat kode ASCII."""
    if 'A' <= ch <= 'Z':
        return chr(ord(ch) + 32)
    return ch

def bandingkan(a, b):
    """Bandingkan dua char array (tanpa beda besar/kecil): -1, 0, 1."""
    for i in range(PANJANG_JUDUL):
        ca, cb = huruf_kecil(a[i]), huruf_kecil(b[i])
        if ca != cb:
            return -1 if ca < cb else 1
    return 0

# ============================ BANTUAN TIPE DATA ==============================
def rupiah_ke_sen(nilai_float):
    """Cast eksplisit float -> int dengan round() agar presisi aman."""
    # Casting IMPLISIT: 100 (int) otomatis dinaikkan menjadi float
    # saat dikali nilai_float, hasilnya bertipe float.
    # Casting EKSPLISIT: int(round(...)) mengubah float menjadi int.
    return int(round(nilai_float * 100))

def format_rupiah(sen):
    bulat = f"{abs(sen) // 100:,}".replace(",", ".")
    tanda = "-" if sen < 0 else ""
    return f"{tanda}Rp {bulat},{abs(sen) % 100:02d}"

def cek_batas_int32(nilai):
    """Cek kapasitas tipe int 32-bit."""
    return -INT32_MAKS - 1 <= nilai <= INT32_MAKS

def flag_ke_teks(flag):
    """Dekode flag bitwise menjadi teks."""
    hasil = ""
    for bit in range(len(NAMA_FLAG)):
        if flag & (1 << bit):
            hasil += ("," if hasil != "" else "") + NAMA_FLAG[bit]
    return hasil if hasil != "" else "-"

def perbarui_flag_stok(flag, stok):
    """Set/clear FLAG_HABIS sesuai stok (OR untuk set, AND-NOT untuk clear)."""
    if stok == 0:
        return flag | FLAG_HABIS
    return flag & ~FLAG_HABIS

# ================================== INPUT ====================================
def baca_int(prompt, minimum, maksimum):
    """Input angka tervalidasi (pola DO-WHILE: minimal dijalankan 1x)."""
    while True:
        valid = False
        try:
            nilai = int(input(prompt).strip())       # type casting eksplisit
            valid = minimum <= nilai <= maksimum
            if not valid:
                print(f"  [!] Harus antara {minimum} dan {maksimum}.")
        except ValueError:
            print("  [!] Masukkan angka bulat.")
        if valid:
            break
    return nilai

# ================================ TAMPILAN ===================================
def garis(ch="-"):
    print(ch * LEBAR)

def tampil_buku(urutan, jumlah, kode, judul, harga, stok, flag):
    print(f"{'No':>3} {'Kode':<5} {'Judul':<{PANJANG_JUDUL}} {'Harga':>16} "f"{'Stok':>5}  Fitur")
    garis()
    for baris in range(jumlah):                      # perulangan for
        i = urutan[baris]
        print(f"{baris + 1:>3} {kode[i]:<5} {dari_char_array(judul[i]):<{PANJANG_JUDUL}} "f"{format_rupiah(rupiah_ke_sen(harga[i])):>16} {stok[i]:>5}  "f"{flag_ke_teks(flag[i])}")
    garis()

def tampil_keranjang(keranjang, jml, kode, judul):
    print(f"{'No':>3} {'Kode':<5} {'Judul':<{PANJANG_JUDUL}} {'Qty':>4} {'Subtotal':>17}")
    garis()
    for r in range(jml):
        i = keranjang[r][0]
        print(f"{r + 1:>3} {kode[i]:<5} {dari_char_array(judul[i]):<{PANJANG_JUDUL}} "f"{keranjang[r][1]:>4} {format_rupiah(keranjang[r][2]):>17}")
    garis()


# ========================= SEARCHING DAN SORTING =============================
def linear_search_kode(kode, jumlah, target):
    """Linear Search: return indeks buku atau -1."""
    for i in range(jumlah):
        if kode[i] == target:
            return i
    return -1

def bubble_sort_harga(urutan, jumlah, harga):
    """Bubble Sort indeks berdasarkan harga (termurah dulu)."""
    for i in range(jumlah - 1):
        tukar = False
        for j in range(jumlah - 1 - i):              # nested loop
            if harga[urutan[j]] > harga[urutan[j + 1]]:
                urutan[j], urutan[j + 1] = urutan[j + 1], urutan[j]
                tukar = True
        if not tukar:
            break

def selection_sort_judul(urutan, jumlah, judul):
    """Selection Sort indeks berdasarkan judul A-Z."""
    for i in range(jumlah - 1):
        terkecil = i
        for j in range(i + 1, jumlah):               # nested loop
            if bandingkan(judul[urutan[j]], judul[urutan[terkecil]]) < 0:
                terkecil = j
        urutan[i], urutan[terkecil] = urutan[terkecil], urutan[i]


# ================================= REKURSI ===================================
def total_rekursif(keranjang, i, n, kedalaman=0, jejak=False):
    """
    Jumlahkan subtotal keranjang secara rekursif.
    BASE CASE: i >= n -> return 0. Tiap panggilan = 1 stack frame baru.
    """
    spasi = "  " * kedalaman
    if i >= n:                                       # base case
        if jejak:
            print(f"{spasi}[PUSH #{kedalaman}] i={i} -> BASE CASE, return 0")
        return 0
    if jejak:
        print(f"{spasi}[PUSH #{kedalaman}] i={i} -> panggil i={i + 1}")
    sisa = total_rekursif(keranjang, i + 1, n, kedalaman + 1, jejak)
    hasil = keranjang[i][2] + sisa
    if jejak:
        print(f"{spasi}[POP  #{kedalaman}] i={i} -> {format_rupiah(hasil)}")
    return hasil


# ============================== LOGIKA TOKO ==================================
def pilih_buku(keranjang, jml, kode, harga, stok, flag, jumlah):
    """Tambah buku ke keranjang. Return jumlah baris keranjang terbaru."""
    target = input("Kode buku (kosong = batal): ").strip().upper()
    if target == "":
        return jml
    idx = linear_search_kode(kode, jumlah, target)
    if idx == -1:
        print("  [!] Kode tidak ditemukan.")
        return jml
    if flag[idx] & FLAG_HABIS:                       # cek bit status
        print("  [!] Stok buku habis.")
        return jml

    qty = baca_int(f"Jumlah (1-{MAKS_QTY}): ", 1, MAKS_QTY)

    baris = -1                                       # sudah ada di keranjang?
    for r in range(jml):
        if keranjang[r][0] == idx:
            baris = r
    qty_total = qty + (keranjang[baris][1] if baris != -1 else 0)

    if qty_total > stok[idx]:
        print(f"  [!] Melebihi stok (tersisa {stok[idx]}).")
        return jml
    if baris == -1 and jml >= MAKS_KERANJANG:
        print("  [!] Keranjang penuh.")
        return jml

    # int * int; diskon dihitung dengan pembagian bulat (//)
    kotor = rupiah_ke_sen(harga[idx]) * qty_total
    diskon = kotor * PERSEN_DISKON // 100 if (flag[idx] & FLAG_DISKON) else 0
    subtotal = kotor - diskon
    if not cek_batas_int32(subtotal):
        print("  [!] Nilai melewati batas int32, ditolak.")
        return jml

    if baris == -1:
        baris = jml
        jml += 1
    keranjang[baris][0] = idx
    keranjang[baris][1] = qty_total
    keranjang[baris][2] = subtotal
    print("  [OK] Ditambahkan ke keranjang.")
    return jml

def hapus_keranjang(keranjang, jml, kode, judul):
    """Hapus 1 item (geser baris matriks) atau kosongkan semua. Return jml."""
    if jml == 0:
        print("  Keranjang masih kosong.")
        return 0
    tampil_keranjang(keranjang, jml, kode, judul)
    pilih = baca_int("Nomor item yang dihapus (0 = kosongkan semua, -1 = batal): ", -1, jml)
    if pilih == -1:
        return jml
    if pilih == 0:
        for r in range(jml):                         # reset isi matriks
            for k in range(3):
                keranjang[r][k] = 0
        print("  Keranjang dikosongkan.")
        return 0
    for r in range(pilih - 1, jml - 1):              # geser baris ke atas
        for k in range(3):
            keranjang[r][k] = keranjang[r + 1][k]
    print("  Item dihapus.")
    return jml - 1


def bayar(keranjang, jml, kode, judul, stok, flag, riwayat, jml_riwayat):
    """Proses pembayaran. Return (jml_keranjang, jml_riwayat) terbaru."""
    if jml == 0:
        print("  [!] Keranjang kosong.")
        return jml, jml_riwayat
    if jml_riwayat >= MAKS_RIWAYAT:
        print("  [!] Riwayat penuh, tidak bisa menyimpan transaksi baru.")
        return jml, jml_riwayat

    tampil_keranjang(keranjang, jml, kode, judul)
    print("Hitung total (REKURSI):")
    total = total_rekursif(keranjang, 0, jml, 0, True)
    ppn = total * PERSEN_PPN // 100
    grand = total + ppn                              # * // dahulu, baru +
    print(f"\n{'Total':<20}{format_rupiah(total):>20}")
    print(f"{'PPN ' + str(PERSEN_PPN) + '%':<20}{format_rupiah(ppn):>20}")
    print(f"{'TOTAL BAYAR':<20}{format_rupiah(grand):>20}")
    garis()

    while True:                                      # pengganti do-while pembayaran
        uang = baca_int("Uang dibayar (Rp, 0 = batal): ", 0, 10 ** 12)
        if uang == 0:
            print("  Pembayaran dibatalkan.")
            return jml, jml_riwayat
        if uang * 100 >= grand:
            break
        print("  [!] Uang kurang.")

    print(f"  Kembalian: {format_rupiah(uang * 100 - grand)}")
    jumlah_barang = 0
    for r in range(jml):                             # kurangi stok & update flag
        i = keranjang[r][0]
        stok[i] -= keranjang[r][1]
        flag[i] = perbarui_flag_stok(flag[i], stok[i])
        jumlah_barang += keranjang[r][1]

    riwayat[jml_riwayat][0] = jml_riwayat + 1        # no transaksi
    riwayat[jml_riwayat][1] = jumlah_barang
    riwayat[jml_riwayat][2] = grand
    riwayat[jml_riwayat][3] = uang * 100
    print("  Pembayaran berhasil. Terima kasih!")
    return 0, jml_riwayat + 1

def tampil_riwayat(riwayat, jml_riwayat):
    if jml_riwayat == 0:
        print("  Belum ada transaksi.")
        return
    print(f"{'No':>3} {'Jml Buku':>9} {'Total Bayar':>20} {'Uang Dibayar':>20}")
    garis()
    jumlah_total = 0
    for r in range(jml_riwayat):
        print(f"{riwayat[r][0]:>3} {riwayat[r][1]:>9} "f"{format_rupiah(riwayat[r][2]):>20} {format_rupiah(riwayat[r][3]):>20}")
        jumlah_total += riwayat[r][2]
    garis()
    print(f"{'Total pendapatan':<13}{format_rupiah(jumlah_total):>40}")

def isi_data_awal(kode, judul, harga, stok, flag):
    data = [
        ("Laskar Pelangi", 85000.00, 20, FLAG_BESTSELLER),
        ("Bumi Manusia", 99500.50, 12, FLAG_BESTSELLER | FLAG_DISKON),
        ("Atomic Habits", 110000.00, 15, 0),
        ("Filosofi Teras", 98000.75, 18, FLAG_DISKON),
        ("Dasar Pemrograman Python", 125000.00, 10, 0),
        ("Algoritma dan Struktur Data", 150000.00, 8, 0),
        ("Clean Code", 275000.00, 5, 0),
        ("Panduan Python (E-Book)", 49999.99, 99, FLAG_EBOOK | FLAG_DISKON),
    ]
    for i in range(len(data)):
        kode[i] = "B" + f"{i + 1:03d}"
        judul[i] = ke_char_array(data[i][0])
        harga[i] = data[i][1]
        stok[i] = data[i][2]
        flag[i] = perbarui_flag_stok(data[i][3], data[i][2])
    return len(data)


def tampil_menu(jml):
    garis("=")
    print(f"{'TOKO BUKU MOONKNIGHT':^{LEBAR}}")
    garis("=")
    menu = ["Lihat daftar buku", "Pilih buku yang dibeli",
            f"Lihat keranjang ({jml} item)", "Hapus keranjang",
            "Bayar", "Riwayat transaksi", "Keluar"]
    for i in range(len(menu)):
        print(f"  {i + 1}. {menu[i]}")
    garis()


# ================================ PROGRAM UTAMA ==============================
def main():
    # array 1 dimensi (paralel)
    kode = [""] * KAPASITAS
    harga = [0.0] * KAPASITAS
    stok = [0] * KAPASITAS
    flag = [0] * KAPASITAS
    judul = [[' '] * PANJANG_JUDUL for _ in range(KAPASITAS)]   # char array
    # matriks 2 dimensi
    keranjang = [[0, 0, 0] for _ in range(MAKS_KERANJANG)]  # idx, qty, subtotal
    riwayat = [[0, 0, 0, 0] for _ in range(MAKS_RIWAYAT)]   # no, jml, total, bayar

    jumlah = isi_data_awal(kode, judul, harga, stok, flag)
    urutan = list(range(jumlah))
    jml = 0
    jml_riwayat = 0

    label = "MENU"      # pengganti goto/label: `label` menentukan "lompatan" ke blok berikutnya
    while label != "SELESAI":
        if label == "MENU":
            tampil_menu(jml)
            pilihan = baca_int("Pilih menu [1-7]: ", 0, 99)
            peta = {1: "DAFTAR", 2: "PILIH", 3: "KERANJANG", 4: "HAPUS",
                    5: "BAYAR", 6: "RIWAYAT", 7: "KELUAR"}
            label = peta.get(pilihan, "ERROR")

        elif label == "ERROR":
            print("  [!] Menu tidak tersedia.")
            label = "MENU"

        elif label == "DAFTAR":
            print("Urutkan: 1) Awal  2) Harga termurah (Bubble Sort)  ""3) Judul A-Z (Selection Sort)")
            mode = baca_int("Pilih [1-3]: ", 1, 3)
            urutan = list(range(jumlah))
            if mode == 2:
                bubble_sort_harga(urutan, jumlah, harga)
            elif mode == 3:
                selection_sort_judul(urutan, jumlah, judul)
            tampil_buku(urutan, jumlah, kode, judul, harga, stok, flag)
            print("Fitur: BEST=Best Seller, DISKON=Diskon 10%, EBOOK, HABIS=Stok habis")
            label = "MENU"

        elif label == "PILIH":
            tampil_buku(urutan, jumlah, kode, judul, harga, stok, flag)
            jml = pilih_buku(keranjang, jml, kode, harga, stok, flag, jumlah)
            label = "MENU"

        elif label == "KERANJANG":
            if jml == 0:
                print("  Keranjang masih kosong.")
            else:
                tampil_keranjang(keranjang, jml, kode, judul)
                total = total_rekursif(keranjang, 0, jml)
                print(f"{'Total sementara':<48}{format_rupiah(total):>17}")
            label = "MENU"

        elif label == "HAPUS":
            jml = hapus_keranjang(keranjang, jml, kode, judul)
            label = "MENU"

        elif label == "BAYAR":
            jml, jml_riwayat = bayar(keranjang, jml, kode, judul, stok, flag,riwayat, jml_riwayat)
            label = "MENU"

        elif label == "RIWAYAT":
            tampil_riwayat(riwayat, jml_riwayat)
            label = "MENU"

        elif label == "KELUAR":
            label = "SELESAI"

    print("\nTerima kasih telah berbelanja di Toko Buku MOONKNIGHT. Sampai jumpa!")

if __name__ == "__main__":
    main()
