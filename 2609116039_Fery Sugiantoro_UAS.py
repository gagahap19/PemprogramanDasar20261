import os
import time
import pwinput

koleksi_game = []

akun = {
    "lelouch": {
        "password": "admin",
        "role": "admin"
    },
    "player01": {
        "password": "player",
        "role": "user"
    }
}

SINGLE_PLAYER = 1
MULTI_PLAYER = 2
ONLINE = 4
OFFLINE = 8



def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")


def input_teks(pesan):
    while True:
        teks = input(pesan).strip()

        if teks != "":
            return teks

        print("Input tidak boleh kosong!")


def input_angka(pesan, minimum, maksimum):
    while True:
        try:
            angka = int(input(pesan))

            if minimum <= angka <= maksimum:
                return angka
            else:
                print("Angka harus antara", minimum, "sampai", maksimum)

        except ValueError:
            print("Input harus berupa angka!")



def input_detail_game():
    print("\n=== INPUT DETAIL GAME ===")

    nama = input_teks("Nama game: ")
    genre = input_teks("Genre game: ")
    platform = input_teks("Platform: ")

    tahun = input_angka("Tahun rilis (1970-2100): ", 1970, 2100)

    while True:
        try:
            rating = float(input("Rating game (0-10): "))

            if 0 <= rating <= 10:
                rating = round(rating, 2)
                break
            else:
                print("Rating harus antara 0 sampai 10!")

        except ValueError:
            print("Rating harus berupa angka!")

    print("\nStatus Game:")
    print("1. Belum dimainkan")
    print("2. Sedang dimainkan")
    print("3. Sudah tamat")

    pilihan = input_angka("Pilih status (1-3): ", 1, 3)

    if pilihan == 1:
        status = "Belum dimainkan"
    elif pilihan == 2:
        status = "Sedang dimainkan"
    else:
        status = "Sudah tamat"

    fitur = 0

    print("\nFitur Game (jawab y/n):")

    if input("Single Player? ").lower() == "y":
        fitur = fitur | SINGLE_PLAYER

    if input("Multi Player? ").lower() == "y":
        fitur = fitur | MULTI_PLAYER

    if input("Online? ").lower() == "y":
        fitur = fitur | ONLINE

    if input("Offline? ").lower() == "y":
        fitur = fitur | OFFLINE

    data = {
        "nama": nama,
        "genre": genre,
        "platform": platform,
        "tahun": tahun,
        "rating": rating,
        "status": status,
        "fitur": fitur
    }

    return data


def tampilkan_fitur(fitur):
    daftar = []

    if fitur & SINGLE_PLAYER:
        daftar.append("Single Player")

    if fitur & MULTI_PLAYER:
        daftar.append("Multi Player")

    if fitur & ONLINE:
        daftar.append("Online")

    if fitur & OFFLINE:
        daftar.append("Offline")

    if len(daftar) == 0:
        return "Tidak ada fitur"

    return ", ".join(daftar)



def login():
    print("\n===== LOGIN SISTEM KOLEKSI GAME =====")

    salah = 0

    while True:
        username = input("Username: ")
        password = pwinput.pwinput("Password: ")

        if username in akun and akun[username]["password"] == password:
            role = akun[username]["role"]

            print("\nLogin berhasil!")
            print("Selamat datang,", username)
            print("Role:", role)

            time.sleep(1)
            return role

        else:
            salah += 1

            print("\nUsername atau password salah!")
            print("Percobaan salah:", salah)

            if salah == 3:
                print("\nTerlalu banyak percobaan.")
                print("Tunggu 10 detik.")

                for i in range(10, 0, -1):
                    print("Coba lagi dalam", i, "detik...")
                    time.sleep(1)

                salah = 0



def tambah_game():
    print("\n=== TAMBAH DATA GAME ===")

    data = input_detail_game()
    koleksi_game.append(data)

    print("\nData game berhasil ditambahkan!")


def ubah_game():
    print("\n=== UBAH DATA GAME ===")

    if len(koleksi_game) == 0:
        print("Belum ada data game.")
        return

    for i in range(len(koleksi_game)):
        print(i + 1, ".", koleksi_game[i]["nama"])

    nomor = input_angka(
        "Pilih nomor game yang ingin diubah: ",
        1,
        len(koleksi_game)
    )

    index = nomor - 1

    print("\nMasukkan data baru:")
    data_baru = input_detail_game()

    koleksi_game[index] = data_baru

    print("\nData game berhasil diubah!")


def hapus_game():
    print("\n=== HAPUS DATA GAME ===")

    if len(koleksi_game) == 0:
        print("Belum ada data game.")
        return

    for i in range(len(koleksi_game)):
        print(i + 1, ".", koleksi_game[i]["nama"])

    nomor = input_angka(
        "Pilih nomor game yang ingin dihapus: ",
        1,
        len(koleksi_game)
    )

    index = nomor - 1

    print("Game dipilih:", koleksi_game[index]["nama"])

    konfirmasi = input("Yakin ingin menghapus? (y/n): ")

    if konfirmasi.lower() == "y":
        koleksi_game.pop(index)
        print("Data game berhasil dihapus!")
    else:
        print("Penghapusan dibatalkan.")



def buat_array_multidimensi(data):
    matriks = []

    for game in data:
        baris = [
            game["nama"],
            game["genre"],
            game["platform"],
            game["tahun"],
            game["rating"],
            game["status"],
            tampilkan_fitur(game["fitur"])
        ]

        matriks.append(baris)

    return matriks


def tampilkan_game():
    print("\n=== DATA KOLEKSI GAME ===")

    if len(koleksi_game) == 0:
        print("Belum ada data game.")
        return

    matriks = buat_array_multidimensi(koleksi_game)

    print("-" * 100)

    print("{:<4} {:<20} {:<13} {:<12} {:<8} {:<8}".format(
        "No", "Nama Game", "Genre", "Platform", "Tahun", "Rating"
    ))

    print("-" * 100)

    for i in range(len(matriks)):
        print("{:<4} {:<20} {:<13} {:<12} {:<8} {:<8}".format(
            i + 1,
            matriks[i][0][:19],
            matriks[i][1][:12],
            matriks[i][2][:11],
            matriks[i][3],
            matriks[i][4]
        ))

        print("     Status :", matriks[i][5])
        print("     Fitur  :", matriks[i][6])

    print("-" * 100)



def linear_search(data, kata_kunci):
    hasil = []

    for i in range(len(data)):
        if kata_kunci.lower() in data[i]["nama"].lower():
            hasil.append(data[i])

    return hasil


def cari_game_rekursif(data, kata_kunci, index):
    # Base case
    if index >= len(data):
        return []

    if kata_kunci.lower() in data[index]["nama"].lower():
        return [data[index]] + cari_game_rekursif(
            data, kata_kunci, index + 1
        )

    return cari_game_rekursif(
        data, kata_kunci, index + 1
    )


def cari_game():
    print("\n=== CARI DATA GAME ===")

    if len(koleksi_game) == 0:
        print("Belum ada data game.")
        return

    kata_kunci = input("Masukkan nama game: ")

    print("\nMetode Pencarian:")
    print("1. Linear Search")
    print("2. Rekursif")

    pilihan = input_angka("Pilih metode: ", 1, 2)

    if pilihan == 1:
        hasil = linear_search(koleksi_game, kata_kunci)
    else:
        hasil = cari_game_rekursif(
            koleksi_game, kata_kunci, 0
        )

    if len(hasil) > 0:
        print("\nGame ditemukan!")

        for game in hasil:
            print("\nNama Game :", game["nama"])
            print("Genre     :", game["genre"])
            print("Platform  :", game["platform"])
            print("Tahun     :", game["tahun"])
            print("Rating    :", game["rating"])
            print("Status    :", game["status"])
            print("Fitur     :", tampilkan_fitur(game["fitur"]))

    else:
        print("Game tidak ditemukan.")



def bubble_sort(data):
    hasil = data.copy()
    jumlah = len(hasil)

    for i in range(jumlah - 1):
        for j in range(jumlah - i - 1):

            if hasil[j]["nama"].lower() > hasil[j + 1]["nama"].lower():
                hasil[j], hasil[j + 1] = (
                    hasil[j + 1],
                    hasil[j]
                )

    return hasil


def selection_sort(data):
    hasil = data.copy()
    jumlah = len(hasil)

    for i in range(jumlah - 1):
        index_minimum = i

        for j in range(i + 1, jumlah):
            if hasil[j]["tahun"] < hasil[index_minimum]["tahun"]:
                index_minimum = j

        hasil[i], hasil[index_minimum] = (
            hasil[index_minimum],
            hasil[i]
        )

    return hasil


def tampilkan_hasil_urut(data):
    print("\n=== HASIL PENGURUTAN ===")

    for i in range(len(data)):
        print("\nData ke-", i + 1)
        print("Nama Game :", data[i]["nama"])
        print("Genre     :", data[i]["genre"])
        print("Tahun     :", data[i]["tahun"])
        print("Rating    :", data[i]["rating"])


def menu_pengurutan():
    print("\n=== PENGURUTAN DATA GAME ===")

    if len(koleksi_game) == 0:
        print("Belum ada data game.")
        return

    print("1. Bubble Sort (Nama A-Z)")
    print("2. Selection Sort (Tahun Terlama)")

    pilihan = input_angka("Pilih metode: ", 1, 2)

    if pilihan == 1:
        hasil = bubble_sort(koleksi_game)
    else:
        hasil = selection_sort(koleksi_game)

    tampilkan_hasil_urut(hasil)



def hitung_jumlah_rekursif(data, index):
    # Base case
    if index >= len(data):
        return 0

    return 1 + hitung_jumlah_rekursif(data, index + 1)


def hitung_rata_rata(data):
    if len(data) == 0:
        return 0.0

    total = 0

    for game in data:
        total = total + game["rating"]

    rata_rata = total / len(data)

    return round(rata_rata, 2)


def statistik_game():
    print("\n=== STATISTIK KOLEKSI GAME ===")

    jumlah = hitung_jumlah_rekursif(koleksi_game, 0)
    rata_rata = hitung_rata_rata(koleksi_game)

    print("Jumlah Koleksi Game :", jumlah)
    print("Rata-rata Rating    :", rata_rata)



def menu_admin():
    while True:
        print("\n===== SISTEM KOLEKSI GAME FERY KUMAR =====")
        print("ROLE: ADMIN")
        print("1. Tambah Data Game")
        print("2. Tampilkan Data Game")
        print("3. Ubah Data Game")
        print("4. Hapus Data Game")
        print("5. Cari Data Game")
        print("6. Urutkan Data Game")
        print("7. Statistik Koleksi")
        print("8. Logout")
        print("==========================================")

        pilihan = input_angka("Pilih menu (1-8): ", 1, 8)

        if pilihan == 1:
            tambah_game()
        elif pilihan == 2:
            tampilkan_game()
        elif pilihan == 3:
            ubah_game()
        elif pilihan == 4:
            hapus_game()
        elif pilihan == 5:
            cari_game()
        elif pilihan == 6:
            menu_pengurutan()
        elif pilihan == 7:
            statistik_game()
        elif pilihan == 8:
            print("Berhasil logout.")
            time.sleep(1)
            break



def menu_user():
    while True:
        print("\n===== SISTEM KOLEKSI GAME FERY KUMAR =====")
        print("ROLE: USER")
        print("1. Tampilkan Data Game")
        print("2. Cari Data Game")
        print("3. Statistik Koleksi")
        print("4. Logout")
        print("==========================================")

        pilihan = input_angka("Pilih menu (1-4): ", 1, 4)

        if pilihan == 1:
            tampilkan_game()
        elif pilihan == 2:
            cari_game()
        elif pilihan == 3:
            statistik_game()
        elif pilihan == 4:
            print("Berhasil logout.")
            time.sleep(1)
            break



def program_utama():
    label = "MENU_UTAMA"

    while label != "KELUAR":

        if label == "MENU_UTAMA":
            bersihkan_layar()

            print("==========================================")
            print("   SISTEM KOLEKSI GAME FERY KUMAR")
            print("==========================================")
            print("1. Login")
            print("2. Keluar")

            pilihan = input_angka("Pilih menu (1-2): ", 1, 2)

            if pilihan == 1:
                label = "PROSES_LOGIN"
            else:
                label = "KELUAR"

        elif label == "PROSES_LOGIN":
            role = login()

            if role == "admin":
                label = "MENU_ADMIN"
            elif role == "user":
                label = "MENU_USER"
            else:
                label = "MENU_UTAMA"

        elif label == "MENU_ADMIN":
            menu_admin()
            label = "MENU_UTAMA"

        elif label == "MENU_USER":
            menu_user()
            label = "MENU_UTAMA"

    print("\nTerima kasih telah menggunakan sistem.")


program_utama()