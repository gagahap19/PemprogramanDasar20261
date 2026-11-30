# ---------------- SISTEM PARKIR KAMPUS ----------------

import sys

# ---------------- DATA PROGRAM ----------------

KAPASITAS = 8
JUMLAH_LANTAI = 2
SLOT_PER_LANTAI = 4

TARIF_AWAL = [2000, 4000]       # Motor, Mobil
TARIF_LANJUT = [1000, 2000]
JENIS_KENDARAAN = ["Motor", "Mobil"]

# Bit untuk menyimpan status khusus kendaraan
MEMBER = 1
VIP = 2
BERMALAM = 4
LISTRIK = 8

nama_status = [
    (MEMBER, "Member"),
    (VIP, "VIP"),
    (BERMALAM, "Bermalam"),
    (LISTRIK, "Kendaraan listrik")
]

DEBUG = False

# ---------------- INPUT ----------------

def input_teks(pesan):
    return input(pesan).strip()

def input_angka(pesan, minimum, maksimum):
    while True:
        try:
            angka = int(input(pesan))
            if angka < minimum or angka > maksimum:
                print("Input harus antara", minimum, "sampai", maksimum)
            else:
                return angka
        except ValueError:
            print("Masukkan angka yang benar.")

def input_jam(keterangan):
    print(keterangan)
    jam = input_angka("Jam (0-23): ", 0, 23)
    menit = input_angka("Menit (0-59): ", 0, 59)
    return jam * 60 + menit

def input_ya_tidak(pesan):
    while True:
        jawaban = input(pesan).lower().strip()
        if jawaban == "y":
            return True
        elif jawaban == "t":
            return False
        else:
            print("Masukkan y atau t.")

# ---------------- FUNGSI STRING PLAT ----------------

def buat_plat(teks):
    # Array karakter dengan tanda akhir seperti C-string.
    hasil = ["\0"] * 10
    teks = teks.upper()

    for i in range(min(len(teks), 9)):
        hasil[i] = teks[i]

    return hasil

def plat_ke_teks(plat):
    teks = ""
    for huruf in plat:
        if huruf == "\0":
            break
        teks += huruf
    return teks

def bandingkan_plat(a, b):
    # Membandingkan dua array karakter.
    teks_a = plat_ke_teks(a)
    teks_b = plat_ke_teks(b)

    if teks_a == teks_b:
        return 0
    elif teks_a > teks_b:
        return 1
    else:
        return -1

# ---------------- DATA KENDARAAN ----------------

def buat_data():
    data = {
        "jumlah": 0,
        "pendapatan": 0,
        "plat": [],
        "jenis": [],
        "waktu_masuk": [],
        "status": [],
        "lantai": [],
        "slot": [],
        "denah": [[0 for j in range(SLOT_PER_LANTAI)]
                for i in range(JUMLAH_LANTAI)]
    }
    return data

def cari_slot_kosong(denah):
    # Perulangan bersarang untuk mencari tempat kosong.
    for lantai in range(JUMLAH_LANTAI):
        for slot in range(SLOT_PER_LANTAI):
            if denah[lantai][slot] == 0:
                return lantai, slot
    return None

def kendaraan_masuk(data):
    if data["jumlah"] >= KAPASITAS:
        print("Parkiran sudah penuh.")
        return

    plat = buat_plat(input_teks("Masukkan plat nomor: "))
    jenis = input_angka("Jenis (0 Motor, 1 Mobil): ", 0, 1)
    waktu = input_jam("Waktu kendaraan masuk")

    status = 0
    for bit, nama in nama_status:
        if input_ya_tidak(nama + "? (y/t): "):
            status = status | bit

    posisi = cari_slot_kosong(data["denah"])

    if posisi is not None:
        lantai, slot = posisi
        data["plat"].append(plat)
        data["jenis"].append(jenis)
        data["waktu_masuk"].append(waktu)
        data["status"].append(status)
        data["lantai"].append(lantai)
        data["slot"].append(slot)

        data["denah"][lantai][slot] = 1
        data["jumlah"] += 1

        print("Kendaraan berhasil masuk.")
        print("Lokasi: Lantai", lantai + 1, "Slot", slot + 1)

def tampil_status(status):
    daftar = []
    for bit, nama in nama_status:
        if status & bit:
            daftar.append(nama)

    if len(daftar) == 0:
        return "-"
    return ", ".join(daftar)

def tampil_data(data):
    if data["jumlah"] == 0:
        print("Belum ada kendaraan.")
    else:
        print("\nDAFTAR KENDARAAN")
        print("-" * 70)
        print("No  Plat       Jenis    Masuk   Lokasi       Status")

        for i in range(data["jumlah"]):
            jam = data["waktu_masuk"][i] // 60
            menit = data["waktu_masuk"][i] % 60
            waktu = str(jam).zfill(2) + ":" + str(menit).zfill(2)

            print(i + 1, plat_ke_teks(data["plat"][i]),
                JENIS_KENDARAAN[data["jenis"][i]],
                waktu,
                "Lantai", data["lantai"][i] + 1,
                "Slot", data["slot"][i] + 1,
                tampil_status(data["status"][i]))

    print("\nDenah parkir:")
    for i in range(JUMLAH_LANTAI):
        print("Lantai", i + 1, end=": ")
        for j in range(SLOT_PER_LANTAI):
            if data["denah"][i][j] == 1:
                print("[X]", end=" ")
            else:
                print("[ ]", end=" ")
        print()

    print("Jumlah kendaraan:", data["jumlah"], "/", KAPASITAS)
    print("Pendapatan: Rp", format(data["pendapatan"], ","))

# ---------------- TARIF DAN REKURSI ----------------

def hitung_tarif(jam, tarif_awal, tarif_lanjut):
    # Rekursi: fungsi memanggil dirinya sendiri.
    if jam <= 0:
        return 0
    elif jam == 1:
        return tarif_awal
    else:
        return tarif_lanjut + hitung_tarif(
            jam - 1, tarif_awal, tarif_lanjut
        )

def hitung_pembayaran(jenis, status, durasi):
    # Pembulatan ke atas: 61 menit dihitung 2 jam.
    jam = (durasi + 59) // 60
    if jam < 1:
        jam = 1

    tarif = hitung_tarif(
        jam, TARIF_AWAL[jenis], TARIF_LANJUT[jenis]
    )

    if status & BERMALAM:
        tarif += 5000

    diskon = 0
    if status & VIP:
        diskon = 25
    elif status & LISTRIK:
        diskon = 15
    elif status & MEMBER:
        diskon = 10

    total = round(tarif * (1 - diskon / 100))
    return jam, tarif, diskon, total

# ---------------- SEARCHING ----------------

def cari_kendaraan(data, plat_dicari):
    # Linear search: memeriksa data satu per satu.
    for i in range(data["jumlah"]):
        if bandingkan_plat(data["plat"][i], plat_dicari) == 0:
            return i
    return -1

def menu_cari(data):
    plat = buat_plat(input_teks("Plat yang dicari: "))
    posisi = cari_kendaraan(data, plat)

    if posisi == -1:
        print("Kendaraan tidak ditemukan.")
    else:
        print("Kendaraan ditemukan.")
        print("Jenis:", JENIS_KENDARAAN[data["jenis"][posisi]])
        print("Lantai:", data["lantai"][posisi] + 1)
        print("Slot:", data["slot"][posisi] + 1)

# ---------------- SORTING ----------------

def bubble_sort(data):
    # Mengurutkan plat secara alfabetis.
    n = data["jumlah"]
    for i in range(n - 1):
        for j in range(n - i - 1):
            if bandingkan_plat(data["plat"][j],
                            data["plat"][j + 1]) > 0:
                for nama in ["plat", "jenis", "waktu_masuk",
                            "status", "lantai", "slot"]:
                    data[nama][j], data[nama][j + 1] = (
                        data[nama][j + 1], data[nama][j]
                    )
    print("Data berhasil diurutkan berdasarkan plat.")

def selection_sort(data):
    # Mengurutkan berdasarkan waktu masuk.
    n = data["jumlah"]
    for i in range(n - 1):
        indeks_minimum = i
        for j in range(i + 1, n):
            if data["waktu_masuk"][j] < data["waktu_masuk"][indeks_minimum]:
                indeks_minimum = j

        if indeks_minimum != i:
            for nama in ["plat", "jenis", "waktu_masuk",
                        "status", "lantai", "slot"]:
                data[nama][i], data[nama][indeks_minimum] = (
                    data[nama][indeks_minimum], data[nama][i]
                )
    print("Data berhasil diurutkan berdasarkan waktu masuk.")

# ---------------- KENDARAAN KELUAR ----------------

def kendaraan_keluar(data):
    plat = buat_plat(input_teks("Plat kendaraan yang keluar: "))
    indeks = cari_kendaraan(data, plat)

    if indeks == -1:
        print("Plat nomor tidak terdaftar.")
        return

    waktu_keluar = input_jam("Waktu kendaraan keluar")
    waktu_masuk = data["waktu_masuk"][indeks]

    # Modulo digunakan jika kendaraan keluar setelah tengah malam.
    durasi = (waktu_keluar - waktu_masuk) % 1440

    jam, tarif, diskon, total = hitung_pembayaran(
        data["jenis"][indeks], data["status"][indeks], durasi
    )

    print("\nRINCIAN PEMBAYARAN")
    print("Durasi:", durasi, "menit")
    print("Dihitung:", jam, "jam")
    print("Tarif awal:", "Rp", format(tarif, ","))
    print("Diskon:", diskon, "%")
    print("Total bayar: Rp", format(total, ","))

    uang = input_angka("Uang pembayaran (0 untuk batal): ", 0, 100000000)

    if uang == 0:
        print("Pembayaran dibatalkan.")
    elif uang < total:
        print("Uang belum cukup. Kendaraan belum dikeluarkan.")
    else:
        print("Pembayaran berhasil.")
        print("Kembalian: Rp", format(uang - total, ","))

        lantai = data["lantai"][indeks]
        slot = data["slot"][indeks]
        data["denah"][lantai][slot] = 0
        data["pendapatan"] += total

        # Menghapus data dengan menggeser isi list ke kiri.
        daftar = ["plat", "jenis", "waktu_masuk",
                "status", "lantai", "slot"]
        for nama in daftar:
            del data[nama][indeks]

        data["jumlah"] -= 1

# ---------------- BITWISE ----------------

def ubah_status(data):
    if data["jumlah"] == 0:
        print("Belum ada kendaraan.")
        return

    tampil_data(data)
    nomor = input_angka("Pilih nomor kendaraan: ", 1, data["jumlah"])
    indeks = nomor - 1

    print("1. Tambah status")
    print("2. Hapus status")
    print("3. Balik status")
    pilihan = input_angka("Pilih: ", 1, 3)

    print("1.Member 2.VIP 3.Bermalam 4.Kendaraan listrik")
    bit = 1 << (input_angka("Pilih status: ", 1, 4) - 1)

    if pilihan == 1:
        data["status"][indeks] = data["status"][indeks] | bit
    elif pilihan == 2:
        data["status"][indeks] = data["status"][indeks] & ~bit
    else:
        data["status"][indeks] = data["status"][indeks] ^ bit

    print("Status berhasil diperbarui.")

# ---------------- TIPE DATA DAN OPERATOR ----------------

def demo_konsep():
    print("\nDEMO TIPE DATA DAN OPERATOR")

    angka = 10
    desimal = 2.5
    tulisan = "Parkir"
    print("Integer:", angka, type(angka))
    print("Float:", desimal, type(desimal))
    print("String:", tulisan, type(tulisan))

    print("\nOperator aritmatika:")
    print("10 + 3 =", angka + 3)
    print("10 - 3 =", angka - 3)
    print("10 * 3 =", angka * 3)
    print("10 / 3 =", angka / 3)
    print("10 // 3 =", angka // 3)
    print("10 % 3 =", angka % 3)

    print("\nOperator perbandingan:")
    print("10 > 3:", angka > 3)
    print("10 == 3:", angka == 3)

    print("\nKonversi tipe data:")
    print("int(5.8) =", int(5.8))
    print("str(10) =", str(10))

    # Simulasi batas bilangan 8 bit.
    hasil = (255 + 1) % 256
    print("Simulasi uint8 255 + 1 =", hasil)

    # Array dinamis dan indeks.
    ukuran = input_angka("Jumlah elemen array (1-5): ", 1, 5)
    angka_array = []
    for i in range(ukuran):
        nilai = input_angka("Masukkan angka: ", 0, 100)
        angka_array.append(nilai)

    print("Isi array:", angka_array)
    print("Ukuran array:", sys.getsizeof(angka_array), "byte")

    try:
        print(angka_array[ukuran])
    except IndexError:
        print("Indeks di luar batas berhasil ditangani.")

# ---------------- REKURSI TAMBAHAN ----------------

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def jumlah_matriks(matriks, baris=0, kolom=0):
    # Menjumlahkan isi matriks menggunakan rekursi.
    if baris == len(matriks):
        return 0

    if kolom == len(matriks[baris]):
        return jumlah_matriks(matriks, baris + 1, 0)

    return matriks[baris][kolom] + jumlah_matriks(
        matriks, baris, kolom + 1
    )

def demo_rekursi(data):
    n = input_angka("Masukkan angka Fibonacci (0-10): ", 0, 10)
    print("Fibonacci ke-", n, "=", fibonacci(n))
    print("Jumlah slot terisi:", jumlah_matriks(data["denah"]))

# ---------------- DEBUGGING DAN ALUR KONTROL ----------------

def demo_debug():
    global DEBUG

    print("Contoh perulangan FOR:")
    for i in range(1, 6):
        print(i, end=" ")
    print()

    print("Contoh WHILE:")
    angka = 1
    while angka <= 3:
        print(angka, end=" ")
        angka += 1
    print()

    print("Contoh CONTINUE dan BREAK:")
    for i in range(1, 8):
        if i == 3:
            continue
        if i == 6:
            break
        print(i, end=" ")
    print()

    DEBUG = input_ya_tidak("Aktifkan debug? (y/t): ")
    if DEBUG:
        print("[DEBUG] Mode debug aktif.")
    else:
        print("[DEBUG] Mode debug tidak aktif.")

def catat_debug(pesan):
    if DEBUG:
        print("[DEBUG]", pesan)

# ---------------- PROGRAM UTAMA ----------------

def main():
    data = buat_data()

    while True:
        print("\n========== PARKIR KAMPUS ==========")
        print("1. Kendaraan masuk")
        print("2. Kendaraan keluar dan bayar")
        print("3. Tampilkan data dan denah")
        print("4. Cari kendaraan")
        print("5. Urutkan plat (Bubble Sort)")
        print("6. Urutkan waktu (Selection Sort)")
        print("7. Ubah status kendaraan (Bitwise)")
        print("8. Demo tipe data dan operator")
        print("9. Demo rekursi")
        print("10. Demo perulangan dan debug")
        print("0. Keluar")

        pilihan = input_angka("Pilih menu: ", 0, 10)

        if pilihan == 1:
            kendaraan_masuk(data)
            catat_debug("Menu kendaraan masuk dijalankan.")
        elif pilihan == 2:
            kendaraan_keluar(data)
        elif pilihan == 3:
            tampil_data(data)
        elif pilihan == 4:
            menu_cari(data)
        elif pilihan == 5:
            bubble_sort(data)
        elif pilihan == 6:
            selection_sort(data)
        elif pilihan == 7:
            ubah_status(data)
        elif pilihan == 8:
            demo_konsep()
        elif pilihan == 9:
            demo_rekursi(data)
        elif pilihan == 10:
            demo_debug()
        elif pilihan == 0:
            print("Terima kasih. Program selesai.")
            break

if __name__ == "__main__":
    main()
