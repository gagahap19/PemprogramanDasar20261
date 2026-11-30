# SISTEM PEMESANAN TIKET BIOSKOP
# ket: sistem ini dibuat untuk 1 role saja yaitu user

from datetime import datetime
import os

# KONSTANTA
JUMLAH_BARIS = 5
JUMLAH_KOLOM = 8
DAFTAR_JAM = ["10:00", "13:00", "16:00", "19:00"]
MAKS_TIKET = 8
BATAS_INT32 = 2 ** 31 - 1

# BITWISE FLAG untuk status pemesanan
STATUS_MEMBER = 1
STATUS_WEEKEND = 2


# FUNGSI UMUM
def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")


def garis():
    print("=" * 58)


def judul(teks):
    garis()
    print(teks.center(58))
    garis()


def input_angka(pesan, minimal, maksimal):
    # while dan try-except untuk validasi input
    while True:
        try:
            angka = int(input(pesan))
            if angka >= minimal and angka <= maksimal:
                return angka
            else:
                print("Angka di luar batas.")
        except ValueError:
            print("Input harus berupa angka.")


def cek_kapasitas(nilai):
    # Pengecekan batas kapasitas
    if nilai > BATAS_INT32:
        return False
    return True


def buat_kursi():
    # Array multidimensi dan nested loop
    kursi = []
    for baris in range(JUMLAH_BARIS):
        isi_baris = []
        for kolom in range(JUMLAH_KOLOM):
            isi_baris.append(0)
        kursi.append(isi_baris)
    return kursi


def buat_data_film():
    # Array satu dimensi berisi dictionary
    film = [
        {"id": 1, "judul": "Agak Laen", "harga": 45000, "durasi": 120},
        {"id": 2, "judul": "Interstellar", "harga": 40000, "durasi": 95},
        {"id": 3, "judul": "Dilan 1990", "harga": 42500, "durasi": 110},
        {"id": 4, "judul": "Frozen II", "harga": 35000, "durasi": 85},
        {"id": 5, "judul": "Siksa Kubur", "harga": 50000, "durasi": 130}
    ]

    for data in film:
        data["kursi"] = []
        for jam in DAFTAR_JAM:
            data["kursi"].append(buat_kursi())

    return film


# TAMPILAN DATA
def tampilkan_film(daftar_film):
    print("\nID  Judul                       Harga          Durasi")
    for data in daftar_film:
        print(f"{data['id']:<4}{data['judul']:<28}Rp{data['harga']:<10}{data['durasi']} menit")


def tampilkan_jadwal():
    print("\nJadwal tayang:")
    for i in range(len(DAFTAR_JAM)):
        print(i + 1, DAFTAR_JAM[i])


def tampilkan_denah(matriks):
    print("\n                 LAYAR")
    print("     " + " ".join(str(i) for i in range(1, JUMLAH_KOLOM + 1)))

    # Nested loop untuk menampilkan matriks kursi
    for baris in range(JUMLAH_BARIS):
        print(chr(65 + baris), end="    ")
        for kolom in range(JUMLAH_KOLOM):
            if matriks[baris][kolom] == 0:
                print("[ ]", end=" ")
            else:
                print("[X]", end=" ")
        print()

    print("[ ] Kosong   [X] Terisi")


# FUNGSI REKURSIF
def hitung_kursi_kosong(matriks, baris=0, kolom=0):
    if baris == JUMLAH_BARIS:
        return 0

    if kolom == JUMLAH_KOLOM:
        return hitung_kursi_kosong(matriks, baris + 1, 0)

    if matriks[baris][kolom] == 0:
        return 1 + hitung_kursi_kosong(matriks, baris, kolom + 1)
    else:
        return hitung_kursi_kosong(matriks, baris, kolom + 1)


def hitung_total_rekursif(daftar_harga, indeks=0):
    if indeks == len(daftar_harga):
        return 0
    return daftar_harga[indeks] + hitung_total_rekursif(daftar_harga, indeks + 1)


# PENCARIAN DATA
def linear_search(daftar_film, id_film):
    # Linear Search
    for data in daftar_film:
        if data["id"] == id_film:
            return data
    return None


def cari_judul(daftar_film):
    kata = input("Masukkan kata pada judul film: ").lower()
    hasil = []

    for data in daftar_film:
        if kata in data["judul"].lower():
            hasil.append(data)

    if len(hasil) > 0:
        tampilkan_film(hasil)
    else:
        print("Film tidak ditemukan.")


# PENGURUTAN DATA
def bubble_sort(daftar_film):
    hasil = daftar_film[:]

    # Bubble Sort menggunakan nested loop
    for i in range(len(hasil) - 1):
        for j in range(len(hasil) - 1 - i):
            if hasil[j]["harga"] > hasil[j + 1]["harga"]:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]

    return hasil


# PROSES HARGA TIKET
def hitung_harga(harga, jumlah, status):
    subtotal = harga * jumlah

    # Bitwise AND untuk memeriksa flag status
    if status & STATUS_MEMBER:
        diskon = 0.10
    else:
        diskon = 0.0

    if status & STATUS_WEEKEND:
        tambahan = 0.05
    else:
        tambahan = 0.0

    # Operasi aritmetika, logika, dan operator precedence
    total = subtotal - (subtotal * diskon) + (subtotal * tambahan)
    total = round(total)

    # Contoh konversi implisit
    contoh_float = subtotal + 0.5
    print("Contoh hasil konversi implisit (int + float):", contoh_float)

    return total


# PEMESANAN TIKET
def pesan_tiket(daftar_film, riwayat):
    judul("PEMESANAN TIKET")

    nama = input("Nama pemesan: ").strip()
    if nama == "":
        print("Nama tidak boleh kosong.")
        return

    tampilkan_film(daftar_film)
    id_film = input_angka("Pilih ID film: ", 1, len(daftar_film))
    film = linear_search(daftar_film, id_film)

    tampilkan_jadwal()
    nomor_jadwal = input_angka("Pilih jadwal: ", 1, len(DAFTAR_JAM))
    indeks_jadwal = nomor_jadwal - 1
    matriks = film["kursi"][indeks_jadwal]

    tampilkan_denah(matriks)
    kursi_kosong = hitung_kursi_kosong(matriks)
    print("Jumlah kursi yang masih kosong:", kursi_kosong)

    if kursi_kosong == 0:
        print("Mohon maaf, kursi sudah tidak tersedia.")
        return

    jumlah = input_angka("Jumlah tiket: ", 1, min(MAKS_TIKET, kursi_kosong))

    pilihan_kursi = []
    while len(pilihan_kursi) < jumlah:
        kode = input("Pilih kursi (contoh A2): ").strip().upper()

        # Manipulasi string untuk mengambil huruf dan angka kursi
        if len(kode) < 2 or not kode[0].isalpha() or not kode[1:].isdigit():
            print("Format kursi salah.")
            continue

        baris = ord(kode[0]) - 65
        kolom = int(kode[1:]) - 1

        if baris < 0 or baris >= JUMLAH_BARIS or kolom < 0 or kolom >= JUMLAH_KOLOM:
            print("Kursi tidak tersedia.")
        elif matriks[baris][kolom] == 1:
            print("Kursi sudah terisi.")
        elif [baris, kolom] in pilihan_kursi:
            print("Kursi sudah kamu pilih.")
        else:
            pilihan_kursi.append([baris, kolom])

    daftar_kode = []
    for posisi in pilihan_kursi:
        kode = chr(65 + posisi[0]) + str(posisi[1] + 1)
        daftar_kode.append(kode)

    member = input("Apakah kamu member? (y/n): ").lower()
    weekend = input("Apakah menonton saat weekend? (y/n): ").lower()

    # Mengatur flag menggunakan bitwise OR
    status = 0
    if member == "y":
        status = status | STATUS_MEMBER
    if weekend == "y":
        status = status | STATUS_WEEKEND

    total = hitung_harga(film["harga"], jumlah, status)

    if not cek_kapasitas(total):
        print("Total pembayaran melewati batas kapasitas.")
        return

    print("\nRINGKASAN PEMESANAN")
    print("Nama   :", nama)
    print("Film   :", film["judul"])
    print("Jadwal :", DAFTAR_JAM[indeks_jadwal])
    print("Kursi  :", ", ".join(daftar_kode))
    print("Jumlah :", jumlah)
    print("Total  : Rp", total)

    konfirmasi = input("Konfirmasi pembayaran? (y/n): ").lower()

    if konfirmasi == "y":
        for posisi in pilihan_kursi:
            matriks[posisi[0]][posisi[1]] = 1

        pesanan = {
            "nama": nama,
            "film": film["judul"],
            "jadwal": DAFTAR_JAM[indeks_jadwal],
            "kursi": ", ".join(daftar_kode),
            "jumlah": jumlah,
            "total": total
        }

        riwayat.append(pesanan)
        print("Pemesanan berhasil!")
        print("Kode booking: BK" + str(len(riwayat)).zfill(4))
    else:
        print("Pemesanan dibatalkan.")


# SIMULASI ALUR MENGGUNAKAN LABEL
def menu_pemesanan(daftar_film, riwayat):
    label = "MULAI"

    while label != "SELESAI":
        if label == "MULAI":
            pesan_tiket(daftar_film, riwayat)
            label = "SELESAI"


# MENU LAIN
def menu_denah(daftar_film):
    tampilkan_film(daftar_film)
    id_film = input_angka("Pilih ID film: ", 1, len(daftar_film))
    film = linear_search(daftar_film, id_film)

    tampilkan_jadwal()
    nomor = input_angka("Pilih jadwal: ", 1, len(DAFTAR_JAM))
    tampilkan_denah(film["kursi"][nomor - 1])


def tampilkan_riwayat(riwayat):
    judul("RIWAYAT PEMESANAN")

    if len(riwayat) == 0:
        print("Belum ada pemesanan.")
    else:
        for nomor, data in enumerate(riwayat, start=1):
            print("\nPesanan ke-", nomor)
            print("Nama   :", data["nama"])
            print("Film   :", data["film"])
            print("Jadwal :", data["jadwal"])
            print("Kursi  :", data["kursi"])
            print("Total  : Rp", data["total"])


def tampilkan_total(riwayat):
    daftar_harga = []
    for data in riwayat:
        daftar_harga.append(data["total"])

    total = hitung_total_rekursif(daftar_harga)
    print("Total seluruh pembayaran adalah: Rp", total)


# MENU UTAMA
def menu_utama():
    daftar_film = buat_data_film()
    riwayat = []

    while True:
        judul("CINEMA TICKET")
        print("1. Lihat daftar film")
        print("2. Lihat jadwal")
        print("3. Pesan tiket")
        print("4. Lihat denah kursi")
        print("5. Cari film")
        print("6. Urutkan film")
        print("7. Riwayat pemesanan")
        print("8. Total pembayaran")
        print("9. Keluar")

        pilihan = input_angka("Pilih menu: ", 1, 9)

        if pilihan == 1:
            tampilkan_film(daftar_film)
        elif pilihan == 2:
            tampilkan_jadwal()
        elif pilihan == 3:
            menu_pemesanan(daftar_film, riwayat)
        elif pilihan == 4:
            menu_denah(daftar_film)
        elif pilihan == 5:
            cari_judul(daftar_film)
        elif pilihan == 6:
            hasil = bubble_sort(daftar_film)
            tampilkan_film(hasil)
        elif pilihan == 7:
            tampilkan_riwayat(riwayat)
        elif pilihan == 8:
            tampilkan_total(riwayat)
        elif pilihan == 9:
            print("Terima kasih sudah menggunakan layanan kami.")
            break

        input("\nTekan Enter untuk kembali!")


if __name__ == "__main__":
    menu_utama()