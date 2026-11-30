
import sys
import struct

MAKS_KAMAR = 20

# Batas tipe data integer 32-bit
INT_MIN = -(2 ** 31)
INT_MAX = (2 ** 31) - 1

# Batas floating-point
FLOAT_MAX = sys.float_info.max

# Konstanta bitwise
FLAG_TERSEDIA = 1
FLAG_DITEMPATI = 2
FLAG_DIBERSIHKAN = 4

nomor_kamar = []
tipe_kamar = []
nama_tamu = []

data_kamar = []

riwayat_pendapatan = []

total_reservasi = 0
total_checkin = 0
total_checkout = 0

def input_angka(pesan):
    while True:
        try:
            nilai = int(input(pesan))

            if nilai < INT_MIN or nilai > INT_MAX:
                print("Angka melebihi batas integer 32-bit!")
                continue

            return nilai

        except ValueError:
            print("Input harus berupa bilangan bulat!")


def input_teks(pesan, kapasitas):
    while True:
        teks = input(pesan).strip()

        if teks == "":
            print("Input tidak boleh kosong!")

        elif len(teks) >= kapasitas:
            print("Maksimal", kapasitas - 1, "karakter!")

        else:
            return manipulasi_string(teks)

def manipulasi_string(teks):
    # Mengubah string menjadi array karakter
    karakter = list(teks)

    # Menghapus spasi berlebih pada bagian tepi
    hasil = "".join(karakter)

    return hasil.strip()

def input_harga(pesan):
    while True:
        try:
            nilai = float(input(pesan))

            if nilai < 0 or nilai > FLOAT_MAX:
                print("Harga tidak valid!")
                continue

            if not sys.float_info.min <= abs(nilai) <= FLOAT_MAX and nilai != 0:
                print("Nilai floating-point di luar batas!")
                continue

            return nilai

        except ValueError:
            print("Masukkan harga dalam bentuk angka!")

def format_rupiah(nilai):
    return "Rp" + format(nilai, ",.0f").replace(",", ".")

def perbarui_status(indeks):
    status = 0

    if nama_tamu[indeks] == "":
        status = status | FLAG_TERSEDIA
        status = status | FLAG_DIBERSIHKAN

    else:
        status = status | FLAG_DITEMPATI

    data_kamar[indeks][1] = status


def cek_status(indeks):
    status = data_kamar[indeks][1]

    if (status & FLAG_DITEMPATI) != 0:
        return "Ditempati"

    elif (status & FLAG_TERSEDIA) != 0:
        return "Tersedia"

    return "Tidak diketahui"

def data_awal():
    data = [
        [101, "Standard", 250000],
        [102, "Standard", 250000],
        [103, "Standard", 250000],
        [201, "Deluxe", 400000],
        [202, "Deluxe", 400000],
        [203, "Deluxe", 400000],
        [301, "Suite", 650000],
        [302, "Suite", 650000]
    ]

    for i in range(len(data)):
        nomor_kamar.append(data[i][0])
        tipe_kamar.append(data[i][1])
        nama_tamu.append("")

        data_kamar.append([
            data[i][2],
            0,
            0,
            0
        ])

        perbarui_status(i)

def tampilkan_kamar():
    if len(nomor_kamar) == 0:
        print("\nData kamar kosong!")
        return

    print("\n" + "=" * 95)

    print(
        f"{'NOMOR':<10}"
        f"{'TIPE':<15}"
        f"{'HARGA/MALAM':<20}"
        f"{'STATUS':<18}"
        f"{'NAMA TAMU':<22}"
    )

    print("-" * 95)

    # Nested loop untuk memproses matriks
    for i in range(len(data_kamar)):

        for j in range(len(data_kamar[i])):

            if j == 0:
                harga = data_kamar[i][j]

            elif j == 1:
                status = cek_status(i)

            elif j == 2:
                lama = data_kamar[i][j]

            elif j == 3:
                pembayaran = data_kamar[i][j]

        print(
            f"{nomor_kamar[i]:<10}"
            f"{tipe_kamar[i]:<15}"
            f"{format_rupiah(harga):<20}"
            f"{status:<18}"
            f"{nama_tamu[i]:<22}"
        )

    print("=" * 95)

def tambah_kamar():
    if len(nomor_kamar) >= MAKS_KAMAR:
        print("Kapasitas kamar hotel sudah penuh!")
        return

    print("\n======= TAMBAH KAMAR =======")

    nomor = input_angka("Nomor kamar : ")

    if nomor <= 0:
        print("Nomor kamar harus positif!")
        return

    for i in range(len(nomor_kamar)):
        if nomor_kamar[i] == nomor:
            print("Nomor kamar sudah digunakan!")
            return

    tipe = input_teks("Tipe kamar  : ", 30)
    harga = input_harga("Harga/malam : ")

    nomor_kamar.append(nomor)
    tipe_kamar.append(tipe)
    nama_tamu.append("")

    data_kamar.append([
        harga,
        0,
        0,
        0
    ])

    perbarui_status(len(nomor_kamar) - 1)

    print("Kamar berhasil ditambahkan!")

def edit_kamar():
    tampilkan_kamar()

    nomor = input_angka("Nomor kamar yang diubah: ")

    indeks = linear_search(nomor)

    if indeks == -1:
        print("Kamar tidak ditemukan!")
        return

    if nama_tamu[indeks] != "":
        print("Kamar sedang ditempati dan tidak dapat diedit!")
        return

    print("\n======= EDIT KAMAR =======")

    tipe_kamar[indeks] = input_teks(
        "Tipe kamar baru: ", 30
    )

    data_kamar[indeks][0] = input_harga(
        "Harga baru/malam: "
    )

    print("Data kamar berhasil diperbarui!")

def hapus_kamar():
    tampilkan_kamar()

    nomor = input_angka("Nomor kamar yang dihapus: ")

    indeks = linear_search(nomor)

    if indeks == -1:
        print("Kamar tidak ditemukan!")
        return

    if nama_tamu[indeks] != "":
        print("Kamar sedang ditempati!")
        return

    del nomor_kamar[indeks]
    del tipe_kamar[indeks]
    del nama_tamu[indeks]
    del data_kamar[indeks]

    print("Data kamar berhasil dihapus!")

def linear_search(nomor):
    for i in range(len(nomor_kamar)):

        if nomor_kamar[i] == nomor:
            return i

    return -1


def cari_kamar():
    nomor = input_angka("Masukkan nomor kamar: ")

    hasil = linear_search(nomor)

    if hasil != -1:
        print("\nKamar ditemukan!")
        print("Nomor kamar :", nomor_kamar[hasil])
        print("Tipe kamar  :", tipe_kamar[hasil])
        print("Harga       :", format_rupiah(data_kamar[hasil][0]))
        print("Status      :", cek_status(hasil))

    else:
        print("Kamar tidak ditemukan!")

def tukar_data(a, b):
    nomor_kamar[a], nomor_kamar[b] = (
        nomor_kamar[b], nomor_kamar[a]
    )

    tipe_kamar[a], tipe_kamar[b] = (
        tipe_kamar[b], tipe_kamar[a]
    )

    nama_tamu[a], nama_tamu[b] = (
        nama_tamu[b], nama_tamu[a]
    )

    data_kamar[a], data_kamar[b] = (
        data_kamar[b], data_kamar[a]
    )

def bubble_sort():
    n = len(data_kamar)

    for i in range(n - 1):

        for j in range(n - i - 1):

            if data_kamar[j][0] > data_kamar[j + 1][0]:
                tukar_data(j, j + 1)

    print("Kamar berhasil diurutkan berdasarkan harga!")

def selection_sort():
    n = len(nomor_kamar)

    for i in range(n - 1):

        posisi_min = i

        for j in range(i + 1, n):

            if nomor_kamar[j] < nomor_kamar[posisi_min]:
                posisi_min = j

        if posisi_min != i:
            tukar_data(i, posisi_min)

    print("Kamar berhasil diurutkan berdasarkan nomor!")

def hitung_pendapatan_rekursif(indeks):

    # Base case
    if indeks >= len(riwayat_pendapatan):
        return 0

    # Recursive case
    return (
        riwayat_pendapatan[indeks]
        + hitung_pendapatan_rekursif(indeks + 1)
    )

def reservasi_kamar():
    global total_reservasi
    global total_checkin

    tampilkan_kamar()

    nomor = input_angka("Pilih nomor kamar: ")

    indeks = linear_search(nomor)

    if indeks == -1:
        print("Kamar tidak ditemukan!")
        return

    if (data_kamar[indeks][1] & FLAG_DITEMPATI) != 0:
        print("Kamar sedang ditempati!")
        return

    print("\n======= FORM RESERVASI =======")

    tamu = input_teks("Nama tamu       : ", 50)
    lama = input_angka("Lama menginap   : ")

    if lama <= 0:
        print("Lama menginap harus lebih dari nol!")
        return

    if lama > INT_MAX // int(data_kamar[indeks][0]):
        print("Total biaya melebihi batas integer!")
        return

    # Type casting eksplisit
    harga = int(data_kamar[indeks][0])

    # Operasi aritmetika
    total = harga * lama

    # Penyimpanan reservasi
    nama_tamu[indeks] = tamu
    data_kamar[indeks][2] = lama
    data_kamar[indeks][3] = total

    perbarui_status(indeks)

    total_reservasi += 1
    total_checkin += 1

    print("\nReservasi dan check-in berhasil!")
    print("Nama tamu   :", tamu)
    print("Nomor kamar :", nomor)
    print("Tipe kamar  :", tipe_kamar[indeks])
    print("Lama inap   :", lama, "malam")
    print("Total biaya :", format_rupiah(total))

def checkout_kamar():
    global total_checkout

    nomor = input_angka("Nomor kamar check-out: ")

    indeks = linear_search(nomor)

    if indeks == -1:
        print("Kamar tidak ditemukan!")
        return

    if (data_kamar[indeks][1] & FLAG_DITEMPATI) == 0:
        print("Kamar tidak sedang ditempati!")
        return

    nama = nama_tamu[indeks]
    lama = data_kamar[indeks][2]
    total = data_kamar[indeks][3]

    print("\n======= INVOICE HOTEL =======")
    print("Nama tamu   :", nama)
    print("Nomor kamar :", nomor)
    print("Tipe kamar  :", tipe_kamar[indeks])
    print("Lama inap   :", lama, "malam")
    print("Harga/malam :", format_rupiah(data_kamar[indeks][0]))
    print("Total bayar :", format_rupiah(total))
    print("=============================")

    # Menyimpan transaksi
    riwayat_pendapatan.append(total)

    # Mengosongkan kamar
    nama_tamu[indeks] = ""
    data_kamar[indeks][2] = 0
    data_kamar[indeks][3] = 0

    perbarui_status(indeks)

    total_checkout += 1

    print("Check-out berhasil!")
    print("Kamar sekarang tersedia kembali.")

def laporan_hotel():
    jumlah_kamar = len(nomor_kamar)

    kamar_tersedia = 0
    kamar_ditempati = 0

    for i in range(jumlah_kamar):

        if (data_kamar[i][1] & FLAG_TERSEDIA) != 0:
            kamar_tersedia += 1

        elif (data_kamar[i][1] & FLAG_DITEMPATI) != 0:
            kamar_ditempati += 1

    # Menggunakan fungsi rekursif
    pendapatan = hitung_pendapatan_rekursif(0)

    # Type casting eksplisit
    rata_rata = float(pendapatan) / max(1, len(riwayat_pendapatan))

    print("\n======= LAPORAN HOTEL =======")
    print("Jumlah seluruh kamar :", jumlah_kamar)
    print("Kamar tersedia       :", kamar_tersedia)
    print("Kamar ditempati      :", kamar_ditempati)
    print("Total reservasi      :", total_reservasi)
    print("Total check-in       :", total_checkin)
    print("Total check-out      :", total_checkout)
    print("Jumlah transaksi     :", len(riwayat_pendapatan))
    print("Total pendapatan     :", format_rupiah(pendapatan))
    print("Rata-rata transaksi  :", format_rupiah(rata_rata))
    print("============================")

def demonstrasi_tipe_data():

    print("\n======= DEMONSTRASI TIPE DATA =======")

    # Konversi implisit integer menjadi float
    angka = 10
    hasil = angka + 2.5

    print("Konversi implisit :", hasil)
    print("Tipe hasil        :", type(hasil).__name__)

    # Konversi eksplisit
    angka_float = 25.75
    angka_integer = int(angka_float)

    print("Float             :", angka_float)
    print("Konversi eksplisit:", angka_integer)

    # Variabel dinamis
    status = 1
    print("Status awal       :", status, type(status).__name__)

    status = "Hotel beroperasi"
    print("Status berikutnya :", status, type(status).__name__)

    status = True
    print("Status terakhir   :", status, type(status).__name__)

    # Presisi floating-point
    nilai = 0.1 + 0.2

    print("0.1 + 0.2         :", nilai)

    if abs(nilai - 0.3) < 0.000001:
        print("Hasil sesuai toleransi presisi!")

    print("=====================================")

def menu_pengurutan():

    while True:

        print("\n======= MENU PENGURUTAN =======")
        print("1. Bubble Sort (Harga)")
        print("2. Selection Sort (Nomor)")
        print("3. Kembali")

        pilihan = input_angka("Pilih menu: ")

        if pilihan == 1:
            bubble_sort()
            tampilkan_kamar()

        elif pilihan == 2:
            selection_sort()
            tampilkan_kamar()

        elif pilihan == 3:
            break

        else:
            print("Pilihan tidak tersedia!")

def main():
    data_awal()

    percobaan = 0

    # Simulasi label menggunakan dictionary
    daftar_label = {
        "MENU_UTAMA": 1,
        "KELUAR": 0
    }

    label = "MENU_UTAMA"

    while daftar_label[label] != 0:

        if label == "MENU_UTAMA":

            print("\n==========================================")
            print("       APLIKASI MANAJEMEN HOTEL")
            print("==========================================")

            print("1. Tampilkan Data Kamar")
            print("2. Tambah Kamar")
            print("3. Edit Data Kamar")
            print("4. Hapus Kamar")
            print("5. Cari Kamar (Linear Search)")
            print("6. Pengurutan Data")
            print("7. Reservasi dan Check-in")
            print("8. Check-out")
            print("9. Laporan Hotel")
            print("10. Demonstrasi Tipe Data")
            print("11. Keluar")

            percobaan += 1

            print("Percobaan menu ke-", percobaan)

            pilihan = input_angka("\nMasukkan pilihan: ")

            # Simulasi goto menuju label menu utama
            if pilihan < 1 or pilihan > 11:
                print("Pilihan tidak valid!")
                label = "MENU_UTAMA"
                continue

            if pilihan == 1:
                tampilkan_kamar()

            elif pilihan == 2:
                tambah_kamar()

            elif pilihan == 3:
                edit_kamar()

            elif pilihan == 4:
                hapus_kamar()

            elif pilihan == 5:
                cari_kamar()

            elif pilihan == 6:
                menu_pengurutan()

            elif pilihan == 7:
                reservasi_kamar()

            elif pilihan == 8:
                checkout_kamar()

            elif pilihan == 9:
                laporan_hotel()

            elif pilihan == 10:
                demonstrasi_tipe_data()

            elif pilihan == 11:
                label = "KELUAR"

    print("\nTerima kasih telah menggunakan aplikasi hotel!")
    print("Program selesai.")

if __name__ == "__main__":
    main()
