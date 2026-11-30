from datetime import datetime
import getpass

users = {
    "admin": {"password": "admin26", "role": "admin"},
    "user": {"password": "user26", "role": "user"}
}

data_tugas = []

BELUM = 0b01
SELESAI = 0b10
BATAS_ID = 2147483647


def input_teks(pesan):
    while True:
        nilai = input(pesan).strip()
        if nilai:
            return nilai
        print("Input tidak boleh kosong!")


def input_tanggal():
    while True:
        tanggal = input("Deadline (DD-MM-YYYY): ").strip()
        try:
            datetime.strptime(tanggal, "%d-%m-%Y")
            return tanggal
        except ValueError:
            print("Tanggal tidak valid!")


def input_status():
    while True:
        status = input("Status (Belum/Selesai): ").strip().lower()
        if status in ("belum", "selesai"):
            return status.capitalize()
        print("Status tidak valid!")


def input_id():
    try:
        nilai = int(input("Masukkan ID tugas: "))
        if nilai > 0:
            return nilai
    except ValueError:
        pass

    print("ID harus berupa angka positif!")
    return None


def demonstrasi_tipe_data():
    total = len(data_tugas)
    selesai = sum(t["status"] == "Selesai" for t in data_tugas)

    print("\n========== DEMONSTRASI PEMROGRAMAN ==========")

    print("Tipe ID:", int)
    print("Tipe nama tugas:", str)
    print("Casting eksplisit:", str(total))
    print("Casting implisit:", int("10") + 2.5)

    data = 100
    print("Variabel awal:", data, type(data))
    data = "Seratus"
    print("Variabel berubah:", data, type(data))

    print("Total tugas:", total)
    print("Total dikali 2:", total * 2)
    print("Contoh precedence:", 10 + 5 * 2)
    print("Ada tugas:", total > 0)
    print("Semua selesai:", total > 0 and selesai == total)

    if data_tugas:
        nama = data_tugas[0]["nama_tugas"]
        print("Nama tugas:", nama)
        print("Huruf kapital:", nama.upper())
        print("Jumlah karakter:", len(nama))
        print("Karakter pertama:", nama[0])

    nilai = 0.1 + 0.2
    print("Floating-point:", nilai)
    print("Pembulatan:", round(nilai, 2))


# OPERASI BITWISE
def cek_status_bitwise():
    if not data_tugas:
        print("Belum ada tugas!")
        return

    for tugas in data_tugas:
        kode = BELUM if tugas["status"] == "Belum" else SELESAI

        print("\nNama tugas:", tugas["nama_tugas"])
        print("Kode biner:", format(kode, "02b"))

        if kode & BELUM:
            print("Tugas belum selesai.")
        else:
            print("Tugas sudah selesai.")


def simulasi_do_while():
    while True:
        print("Perulangan dijalankan minimal satu kali.")
        ulang = input("Ulangi? (Y/T): ").strip().upper()

        if ulang == "T":
            break
        if ulang != "Y":
            print("Pilihan tidak valid!")


def cari_id(id_tugas):
    for tugas in data_tugas:
        if tugas["id"] == id_tugas:
            return tugas
    return None


# RECURSIVE SEARCH
def cari_rekursif(kata, indeks=0):
    if indeks >= len(data_tugas):
        return []

    tugas = data_tugas[indeks]

    if (kata.lower() in tugas["mata_kuliah"].lower()
            or kata.lower() in tugas["nama_tugas"].lower()):
        return [tugas] + cari_rekursif(kata, indeks + 1)

    return cari_rekursif(kata, indeks + 1)


def cari_tugas():
    kata = input_teks("Masukkan nama tugas/mata kuliah: ")
    hasil = cari_rekursif(kata)

    if hasil:
        lihat_tugas(hasil)
    else:
        print("Tugas tidak ditemukan!")


def tambah_tugas():
    id_baru = max((t["id"] for t in data_tugas), default=0) + 1

    if id_baru > BATAS_ID:
        print("Batas ID tercapai!")
        return

    data_tugas.append({
        "id": id_baru,
        "mata_kuliah": input_teks("Mata Kuliah: "),
        "nama_tugas": input_teks("Nama Tugas: "),
        "deadline": input_tanggal(),
        "status": input_status()
    })

    print("Tugas berhasil ditambahkan!")


def lihat_tugas(daftar=None):
    if daftar is None:
        daftar = data_tugas

    if not daftar:
        print("Belum ada tugas!")
        return

    print("\n================ DAFTAR TUGAS KULIAH ================")
    print("-" * 78)
    print(f"{'ID':<5}{'MATA KULIAH':<20}"
          f"{'NAMA TUGAS':<23}{'DEADLINE':<15}{'STATUS'}")
    print("-" * 78)

    for tugas in daftar:
        print(f"{tugas['id']:<5}{tugas['mata_kuliah']:<20}"
              f"{tugas['nama_tugas']:<23}"
              f"{tugas['deadline']:<15}{tugas['status']}")

    print("-" * 78)


def tampilkan_matriks():
    if not data_tugas:
        print("Belum ada tugas!")
        return

    matriks = [["ID", "Mata Kuliah", "Nama Tugas", "Status"]]

    for t in data_tugas:
        matriks.append([t["id"], t["mata_kuliah"],
                        t["nama_tugas"], t["status"]])

    print("\n========== MATRIKS DATA TUGAS ==========")
    for baris in matriks:
        for kolom in baris:
            print(f"{str(kolom):<20}", end="")
        print()


def ubah_tugas():
    lihat_tugas()
    id_tugas = input_id()
    tugas = cari_id(id_tugas) if id_tugas else None

    if tugas is None:
        print("Tugas tidak ditemukan!")
        return

    print("1. Mata Kuliah")
    print("2. Nama Tugas")
    print("3. Deadline")
    print("4. Status")

    pilihan = input("Pilih data yang diubah: ").strip()

    if pilihan == "1":
        tugas["mata_kuliah"] = input_teks("Mata Kuliah baru: ")
    elif pilihan == "2":
        tugas["nama_tugas"] = input_teks("Nama Tugas baru: ")
    elif pilihan == "3":
        tugas["deadline"] = input_tanggal()
    elif pilihan == "4":
        tugas["status"] = input_status()
    else:
        print("Pilihan tidak valid!")
        return

    print("Tugas berhasil diubah!")


def hapus_tugas():
    lihat_tugas()
    id_tugas = input_id()
    tugas = cari_id(id_tugas) if id_tugas else None

    if tugas is None:
        print("Tugas tidak ditemukan!")
    elif input("Yakin hapus? (Y/T): ").strip().upper() == "Y":
        data_tugas.remove(tugas)
        print("Tugas berhasil dihapus!")
    else:
        print("Penghapusan dibatalkan!")


# BUBBLE SORT
def bubble_sort():
    if not data_tugas:
        print("Belum ada tugas!")
        return

    for i in range(len(data_tugas) - 1):
        for j in range(len(data_tugas) - i - 1):
            tgl1 = datetime.strptime(data_tugas[j]["deadline"], "%d-%m-%Y")
            tgl2 = datetime.strptime(data_tugas[j + 1]["deadline"], "%d-%m-%Y")

            if tgl1 > tgl2:
                data_tugas[j], data_tugas[j + 1] = data_tugas[j + 1], data_tugas[j]

    print("Berhasil diurutkan berdasarkan deadline!")
    lihat_tugas()


# SELECTION SORT
def selection_sort():
    if not data_tugas:
        print("Belum ada tugas!")
        return

    for i in range(len(data_tugas) - 1):
        indeks_min = i

        for j in range(i + 1, len(data_tugas)):
            if data_tugas[j]["mata_kuliah"].lower() < data_tugas[indeks_min]["mata_kuliah"].lower():
                indeks_min = j

        data_tugas[i], data_tugas[indeks_min] = data_tugas[indeks_min], data_tugas[i]

    print("Berhasil diurutkan berdasarkan mata kuliah!")
    lihat_tugas()


# STATISTIK
def statistik_tugas():
    total = len(data_tugas)
    selesai = sum(t["status"] == "Selesai" for t in data_tugas)

    print("\n========== STATISTIK TUGAS ==========")
    print("Total tugas:", total)
    print("Tugas belum selesai:", total - selesai)
    print("Tugas selesai:", selesai)

    if total:
        print("Persentase selesai:", round(selesai / total * 100, 2), "%")
    else:
        print("Belum ada data untuk dihitung.")


def login():
    for sisa in range(3, 0, -1):
        username = input("Username: ").strip()
        password = getpass.getpass("Password: ")

        if username in users and users[username]["password"] == password:
            print("Login berhasil!")
            return users[username]["role"]

        print("Username atau password salah!")
        print("Sisa percobaan:", sisa - 1)

    return None


def menu_admin():
    while True:
        print("\n========== MENU ADMIN ==========")
        print("1. Tambah Tugas")
        print("2. Lihat Tugas")
        print("3. Ubah Tugas")
        print("4. Hapus Tugas")
        print("5. Cari Tugas")
        print("6. Urutkan Tugas")
        print("7. Tampilkan Matriks")
        print("8. Statistik dan Demonstrasi")
        print("9. Operasi Bitwise")
        print("10. Logout")

        pilihan = input("Pilih menu (1-10): ").strip()

        if pilihan == "1":
            tambah_tugas()
        elif pilihan == "2":
            lihat_tugas()
        elif pilihan == "3":
            ubah_tugas()
        elif pilihan == "4":
            hapus_tugas()
        elif pilihan == "5":
            cari_tugas()
        elif pilihan == "6":
            metode = input("Urutkan berdasarkan (1. Deadline / 2. Mata Kuliah): ")

            if metode == "1":
                bubble_sort()
            elif metode == "2":
                selection_sort()
            else:
                print("Pilihan tidak valid!")
        elif pilihan == "7":
            tampilkan_matriks()
        elif pilihan == "8":
            statistik_tugas()
            demonstrasi_tipe_data()
            simulasi_do_while()
        elif pilihan == "9":
            cek_status_bitwise()
        elif pilihan == "10":
            print("Logout berhasil!")
            break
        else:
            print("Pilihan tidak valid!")


def menu_user():
    while True:
        print("\n========== MENU USER ==========")
        print("1. Lihat Tugas")
        print("2. Cari Tugas")
        print("3. Urutkan Deadline")
        print("4. Logout")

        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            lihat_tugas()
        elif pilihan == "2":
            cari_tugas()
        elif pilihan == "3":
            bubble_sort()
        elif pilihan == "4":
            print("Logout berhasil!")
            break
        else:
            print("Pilihan tidak valid!")


def main():
    while True:
        print("\n=== SISTEM MANAJEMEN TUGAS KULIAH ===")
        role = login()

        if role == "admin":
            menu_admin()
        elif role == "user":
            menu_user()
        else:
            print("Login gagal. Program selesai!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan dengan aman!")
