# ==========================================
# SISTEM MANAJEMEN INVENTARIS DAN GUDANG
# ==========================================
barang = [
    {
        "id": 1001,
        "nama": "Keyboard",
        "harga": 150000.50,
        "stok": 10,
        "kategori": "E",
        "rak": (0, 2)
    },
    {
        "id": 1002,
        "nama": "Mouse",
        "harga": 75000.75,
        "stok": 15,
        "kategori": "A",
        "rak": (1, 3)
    },
    {
        "id": 1003,
        "nama": "Monitor",
        "harga": 1500000.00,
        "stok": 5,
        "kategori": "E",
        "rak": (3, 3)
    },
    {
        "id": 1004,
        "nama": "Headset",
        "harga": 250000.25,
        "stok": 8,
        "kategori": "A",
        "rak": (2, 0)
    }
]
# RIWAYAT TRANSAKSI DINAMIS
# [Mod 11] Variabel dinamis: list kosong yang ukurannya tumbuh saat runtime
riwayat = []

# ==========================================
# 1. TIPE DATA DAN TYPE CASTING
# ==========================================
# [Mod 14] Fungsi tanpa parameter dan tanpa return value (void)
# [Mod 12] Format I/O: lebar kolom (<, >), pemisah ribuan (,) dan 2 desimal (.2f)
def tampilkan_barang():
    print("\n========== DAFTAR STOK BARANG ==========")
    print("-" * 75)
    print(f"{'ID':<10}{'Nama':<15}{'Harga':>15}"
          f"{'Stok':>10}{'Kategori':>12}")
    print("-" * 75)
    # [Mod 9] Perulangan FOR untuk mencetak daftar stok
    for b in barang:
        print(
            f"{b['id']:<10}"
            f"{b['nama']:<15}"
            f"{b['harga']:>15,.2f}"
            f"{b['stok']:>10}"
            f"{b['kategori']:>12}"
        )
    print("-" * 75)

# ==========================================
# 2. LINEAR SEARCH
# ==========================================
# [Mod 13] Linear Search: periksa elemen satu per satu dari indeks awal
def cari_barang():
    keyword = input("\nMasukkan ID atau nama barang: ").lower()
    ditemukan = False
    # [Mod 13] Linear Search, [Mod 9] for + break
    for b in barang:
        # [Mod 10] Casting eksplisit int -> str untuk membandingkan ID
        if str(b["id"]) == keyword or b["nama"].lower() == keyword:
            print("\nBarang ditemukan!")
            print("ID       :", b["id"])
            print("Nama     :", b["nama"])
            print("Harga    : Rp", format(b["harga"], ",.2f"))
            print("Stok     :", b["stok"])
            print("Kategori :", b["kategori"])
            ditemukan = True
            break  # [Mod 9] break: berhenti setelah ketemu
    if not ditemukan:
        print("Barang tidak ditemukan.")

# ==========================================
# 3. BUBBLE SORT
# ==========================================
# [Mod 13] Bubble Sort, O(N^2)
def urutkan_harga():
    n = len(barang)
    # [Mod 13] Bubble Sort menggunakan flag swapped (optimasi)
    # [Mod 9] Nested loop: for luar = jumlah pass, for dalam = perbandingan
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if barang[j]["harga"] > barang[j + 1]["harga"]:
                barang[j], barang[j + 1] = (
                    barang[j + 1], barang[j]
                )
                swapped = True
        # [Mod 9] break: berhenti jika tidak ada pertukaran (sudah terurut)
        if not swapped:
            break
    print("\nBarang berhasil diurutkan dari harga terendah!")
    tampilkan_barang()  # [Mod 14] fungsi memanggil fungsi (stack frame baru)

# ==========================================
# 4. PASS BY REFERENCE DAN PASS BY VALUE
# ==========================================
# [Mod 14] Parameter formal: data_barang, jumlah
# Mutable dictionary diubah melalui referensinya (perubahan memengaruhi data asli)
def kurangi_stok(data_barang, jumlah):
    data_barang["stok"] -= jumlah
# [Mod 14] Parameter numerik dikirim sebagai salinan nilai (pass by value)
# dan hasilnya dikembalikan menggunakan return
# [Mod 10] Aritmetika float: total * 0.11
def hitung_pajak(total):
    pajak = total * 0.11
    return pajak

# ==========================================
# 5. VALIDASI INPUT HARGA
# ==========================================
# [Mod 9] while True + return = pola do-while (blok jalan minimal 1x)
def validasi_harga():
    while True:
        try:
            # [Mod 10] Casting eksplisit str -> float
            harga = float(input("Masukkan harga barang: Rp "))
            # [Mod 10] Pengecekan batas nilai yang diterima
            if harga <= 0:
                print("Harga harus lebih dari nol!")
                continue  # [Mod 9] continue: ulangi input
            if harga > 10000000:
                print("Harga maksimal Rp10.000.000!")
                continue
            return harga  # [Mod 14] return value
        except ValueError:
            print("Input harus berupa angka!")

# ==========================================
# 6. TRANSAKSI PEMBELIAN
# ==========================================
def transaksi():
    tampilkan_barang()
    try:
        # [Mod 10] Casting eksplisit str -> int
        id_barang = int(input("\nMasukkan ID barang: "))
    except ValueError:
        print("ID harus berupa angka!")
        return
    # [Mod 13] Linear Search berdasarkan ID
    target = None
    for b in barang:
        if b["id"] == id_barang:
            target = b
            break  # [Mod 9]
    if target is None:
        print("Barang tidak ditemukan!")
        return
    # [Mod 9] while True: input diulang sampai valid atau dibatalkan
    while True:
        jumlah_input = input(
            "Masukkan jumlah pembelian (ketik batal untuk kembali): "
        ).lower()
        # [Mod 9] BREAK untuk membatalkan transaksi
        if jumlah_input == "batal":
            print("Transaksi dibatalkan.")
            break
        try:
            jumlah = int(jumlah_input)  # [Mod 10] casting eksplisit
        except ValueError:
            print("Jumlah harus berupa angka!")
            continue
        # [Mod 9] CONTINUE untuk input yang tidak valid
        # [Mod 10] Operator relasional/logika untuk validasi batas
        if jumlah <= 0:
            print("Jumlah harus lebih dari nol!")
            continue
        if jumlah > target["stok"]:
            print("Stok tidak mencukupi!")
            continue

        # [Mod 10] Casting implisit: float * int -> float (widening)
        subtotal = target["harga"] * jumlah

        # [Mod 14] Memanggil fungsi dengan parameter aktual subtotal, menerima return
        pajak = hitung_pajak(subtotal)

        # [Mod 10] Aritmetika: total pembayaran
        total = subtotal + pajak

        # [Mod 10] Narrowing casting: float -> int (bagian desimal dibuang)
        poin = int(subtotal * 0.01)

        # [Mod 14] Pass by reference: stok barang asli ikut berkurang
        kurangi_stok(target, jumlah)

        # [Mod 11] Mencatat transaksi secara dinamis (append menambah ukuran list)
        transaksi_baru = {
            "id": target["id"],
            "nama": target["nama"],
            "jumlah": jumlah,
            "subtotal": subtotal,
            "pajak": pajak,
            "total": total,
            "poin": poin
        }

        riwayat.append(transaksi_baru)

        # [Mod 12] Mencetak struk dengan format rapi
        print("\n========== STRUK TRANSAKSI ==========")
        print(f"Barang       : {target['nama']}")
        print(f"Jumlah       : {jumlah}")
        print(f"Harga        : Rp {target['harga']:,.2f}")
        print(f"Subtotal     : Rp {subtotal:,.2f}")
        print(f"Pajak 11%    : Rp {pajak:,.2f}")
        print(f"Total Bayar  : Rp {total:,.2f}")
        print(f"Poin Hadiah  : {poin}")
        print("=====================================")

        break  # [Mod 9] keluar dari loop setelah transaksi berhasil


# ==========================================
# 7. ARRAY 2D / MATRIKS GUDANG
# ==========================================
# 0 = Jalur kosong
# 1 = Rak / penghalang

# [Mod 15] Array multidimensi: matriks 4x4, akses gudang[baris][kolom]
gudang = [
    [0, 0, 0, 0],
    [0, 1, 1, 0],
    [0, 0, 0, 0],
    [1, 0, 0, 0]
]

def tampilkan_gudang():

    print("\n========== DENAH GUDANG ==========")

    # [Mod 15] Traversal matriks, [Mod 9] nested loop (luar = baris, dalam = kolom)
    for baris in gudang:
        for kolom in baris:
            print(kolom, end=" ")  # [Mod 12] end=" " mengatur format output
        print()

    print("0 = Jalur kosong")
    print("1 = Penghalang")


# ==========================================
# 8. REKURSI (FLOOD FILL)
# ==========================================
# [Mod 15] Fungsi rekursif: memanggil dirinya sendiri ke 4 arah
# [Mod 14] Setiap pemanggilan membuat stack frame baru (LIFO) berisi
#          parameter, variabel lokal (baris, kolom, arah), dan return address
def cari_rute(grid, posisi, tujuan, visited):

    baris, kolom = posisi

    # [Mod 15] BASE CASE 1: tujuan berhasil dicapai
    if posisi == tujuan:
        return 0

    # [Mod 15] BASE CASE 2: di luar batas matriks, penghalang, atau sudah dikunjungi
    # [Mod 10] Operator logika (or) dan relasional digabung dalam satu kondisi
    if (
        baris < 0 or baris >= len(grid)
        or kolom < 0 or kolom >= len(grid[0])
        or grid[baris][kolom] == 1
        or posisi in visited
    ):
        return None

    visited.add(posisi)

    arah = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    jarak_terpendek = float("inf")

    # [Mod 15] KASUS REKURSIF: coba empat arah, [Mod 9] for
    for dx, dy in arah:

        langkah = cari_rute(
            grid,
            (baris + dx, kolom + dy),
            tujuan,
            visited
        )

        if langkah is not None:
            jarak_terpendek = min(
                jarak_terpendek,
                langkah + 1
            )

    # [Mod 15] Backtracking: frame di-pop, posisi dilepas agar jalur lain bisa lewat
    visited.remove(posisi)

    if jarak_terpendek == float("inf"):
        return None

    return jarak_terpendek  # [Mod 14] return value ke pemanggil


def hitung_rute():

    tampilkan_gudang()

    try:
        id_barang = int(input("\nMasukkan ID barang: "))  # [Mod 10] casting
    except ValueError:
        print("ID harus berupa angka!")
        return

    # [Mod 13] Linear Search berdasarkan ID
    target = None

    for b in barang:
        if b["id"] == id_barang:
            target = b
            break

    if target is None:
        print("Barang tidak ditemukan!")
        return

    posisi_awal = (0, 0)
    tujuan = target["rak"]

    # [Mod 14] Parameter aktual: gudang, posisi_awal, tujuan, set() kosong
    jarak = cari_rute(
        gudang,
        posisi_awal,
        tujuan,
        set()
    )

    if jarak is None:
        print("Rute menuju barang tidak ditemukan!")
    else:
        print("\nBarang :", target["nama"])
        print("Posisi rak :", tujuan)
        print("Estimasi jarak :", jarak, "langkah")


# ==========================================
# 9. RIWAYAT TRANSAKSI
# ==========================================
def tampilkan_riwayat():

    print("\n========== RIWAYAT TRANSAKSI ==========")

    if not riwayat:
        print("Belum ada transaksi.")
        return

    # [Mod 9] for + enumerate, [Mod 11] membaca list dinamis
    for i, t in enumerate(riwayat, start=1):

        print(f"\nTransaksi ke-{i}")
        print("Barang    :", t["nama"])
        print("Jumlah    :", t["jumlah"])
        print("Total     : Rp", format(t["total"], ",.2f"))  # [Mod 12] format
        print("Poin      :", t["poin"])

# ==========================================
# 10. MENU UTAMA (SIMULASI DO-WHILE)
# ==========================================
# [Mod 9] while True = simulasi do-while: menu tampil minimal 1x,
#         berhenti hanya lewat break saat memilih "7"
# [Mod 14] Fungsi pengatur alur yang memanggil fungsi-fungsi modular lain
def menu_utama():

    while True:

        print("\n===================================")
        print("   SISTEM MANAJEMEN INVENTARIS")
        print("===================================")
        print("1. Tampilkan Daftar Stok")
        print("2. Cari Barang")
        print("3. Urutkan Harga")
        print("4. Transaksi Pembelian")
        print("5. Denah dan Rute Gudang")
        print("6. Riwayat Transaksi")
        print("7. Keluar")
        print("===================================")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tampilkan_barang()
        elif pilihan == "2":
            cari_barang()  # [Mod 13]
        elif pilihan == "3":
            urutkan_harga()  # [Mod 13]
        elif pilihan == "4":
            transaksi()
        elif pilihan == "5":
            hitung_rute()  # [Mod 15]
        elif pilihan == "6":
            tampilkan_riwayat()
        elif pilihan == "7":
            print("Program selesai.")
            break  # [Mod 9]
        else:
            print("Pilihan tidak valid!")

# MENJALANKAN PROGRAM
menu_utama()