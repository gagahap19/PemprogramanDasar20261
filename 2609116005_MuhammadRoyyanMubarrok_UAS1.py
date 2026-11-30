from decimal import Decimal

# DATA HOTEL
nama_hotel = list("HOTEL AIDA")       # simulasi char array
nama_kamar = ["Standard", "Deluxe", "Suite"]
stok = [5, 3, 2]
harga = [                                  # matriks 2D
    [Decimal("250000"), Decimal("300000")],
    [Decimal("400000"), Decimal("450000")],
    [Decimal("600000"), Decimal("700000")]
]

# ARRAY 1D untuk menyimpan reservasi
nama = []
kamar = []
malam = []
total = []

TERSEDIA = 1
VIP = 2
status = [TERSEDIA, TERSEDIA | VIP, TERSEDIA | VIP]


def garis():
    print("-" * 55)


def tampilkan_kamar():
    garis()
    print("NO  JENIS KAMAR       HARI BIASA      AKHIR PEKAN  STOK")
    for i in range(3):
        print(f"{i+1:<4}{nama_kamar[i]:<17}{harga[i][0]:>12,.0f}{harga[i][1]:>15,.0f}{stok[i]:>5}")
    garis()


def input_angka(pesan, minimum, maksimum):
    while True:
        try:
            angka = int(input(pesan))
            if minimum <= angka <= maksimum:
                return angka
            print(f"Masukkan angka {minimum}-{maksimum}.")
        except ValueError:
            print("Input harus angka!")


def hitung_total(harga_per_malam, jumlah_malam):
    # Rekursif: kondisi berhenti (base case)
    if jumlah_malam == 0:
        return Decimal("0")
    return harga_per_malam + hitung_total(harga_per_malam, jumlah_malam - 1)


def reservasi():
    if len(nama) >= 50:
        print("Data reservasi penuh!")
        return

    tampilkan_kamar()
    p = input_angka("Pilih kamar (1-3): ", 1, 3) - 1
    if stok[p] == 0 or not (status[p] & TERSEDIA):
        print("Kamar tidak tersedia.")
        return

    pelanggan = input("Nama pelanggan: ").strip()
    if pelanggan == "":
        print("Nama tidak boleh kosong.")
        return

    n = input_angka("Lama menginap (1-30 malam): ", 1, 30)
    jenis_hari = input_angka("Tarif (1=biasa, 2=akhir pekan): ", 1, 2) - 1

    # Casting dan operasi hitung
    n_float = float(n)
    n = int(n_float)
    subtotal = hitung_total(harga[p][jenis_hari], n)
    biaya = subtotal * Decimal("0.05")
    pembayaran = subtotal + biaya

    nama.append("".join(list(pelanggan)))  # list karakter sebagai char array
    kamar.append(p)
    malam.append(n)
    total.append(pembayaran)
    stok[p] -= 1

    if stok[p] == 0:
        status[p] &= ~TERSEDIA             # operasi bitwise

    print("Reservasi berhasil!")
    print("Nama       :", pelanggan)
    print("Kamar      :", nama_kamar[p])
    print("Total bayar: Rp", format(pembayaran, ",.2f"))
    if p > 0 and (status[p] & VIP):       # operator logika dan bitwise
        print("Fasilitas VIP tersedia.")


def cari_reservasi():
    dicari = input("Nama yang dicari: ").lower()
    for i in range(len(nama)):             # Linear Search
        if nama[i].lower() == dicari:
            print(f"Ditemukan: {nama[i]}, {nama_kamar[kamar[i]]}, Rp{total[i]:,.2f}")
            return
    print("Data tidak ditemukan.")


def bubble_sort():
    for i in range(len(nama) - 1):
        for j in range(len(nama) - 1 - i):
            if nama[j].lower() > nama[j+1].lower():
                for data in (nama, kamar, malam, total):
                    data[j], data[j+1] = data[j+1], data[j]


def selection_sort():
    for i in range(len(total) - 1):
        terkecil = i
        for j in range(i+1, len(total)):
            if total[j] < total[terkecil]:
                terkecil = j
        for data in (nama, kamar, malam, total):
            data[i], data[terkecil] = data[terkecil], data[i]


def laporan():
    garis()
    print("DAFTAR RESERVASI")
    pendapatan = Decimal("0")
    for i in range(len(nama)):
        print(f"{i+1}. {nama[i]} | {nama_kamar[kamar[i]]} | {malam[i]} malam | Rp{total[i]:,.2f}")
        pendapatan += total[i]
    print("Total pendapatan: Rp", format(pendapatan, ",.2f"))
    garis()


def menu():
    while True:                            # pengganti do-while dan goto
        print("\n", "".join(nama_hotel))
        print("1. Lihat kamar\n2. Reservasi\n3. Cari reservasi")
        print("4. Urutkan nama\n5. Urutkan pembayaran\n6. Laporan\n7. Keluar")
        pilih = input_angka("Pilih menu: ", 1, 7)

        if pilih == 1:
            tampilkan_kamar()
        elif pilih == 2:
            reservasi()
        elif pilih == 3:
            cari_reservasi()
        elif pilih == 4:
            bubble_sort()
            print("Data diurutkan berdasarkan nama.")
        elif pilih == 5:
            selection_sort()
            print("Data diurutkan berdasarkan pembayaran.")
        elif pilih == 6:
            laporan()
        else:
            print("Terima kasih!")
            break

        input("Tekan Enter untuk kembali...")


menu()
