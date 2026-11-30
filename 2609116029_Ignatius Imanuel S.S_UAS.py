import os
LULUS = 1
BEASISWA = 2
REMEDIAL = 4

nim = [101, 102, 103, 104]
nama = ["Budi", "Siti", "Andi", "Rina"]
nilai = [[80, 75, 90], [95, 92, 94], [50, 45, 55], [70, 88, 79]]
rata = [0.0, 0.0, 0.0, 0.0]
status = [0, 0, 0, 0]


def ratarata(tugas, uts, uas):
    hasil = tugas * 0.3 + uts * 0.3 + uas * 0.4
    return round(hasil, 2)


def hitung_status(r):
    s = 0
    if r >= 60:
        s = s | LULUS
    else:
        s = s | REMEDIAL
    if r >= 85:
        s = s | BEASISWA
    return s


def proses_data():
    for i in range(len(nim)):
        rata[i] = ratarata(nilai[i][0], nilai[i][1], nilai[i][2])
        status[i] = hitung_status(rata[i])


def tampil_data():
    print("-" * 50)
    print("NIM   Nama   Tugas  UTS  UAS   Rata   Status")
    print("-" * 50)
    for i in range(len(nim)):
        print(nim[i], " ", nama[i], end="   ")
        for j in range(3):
            print(nilai[i][j], end="    ")
        print(rata[i], "  ", status[i])
    print("-" * 50)


def tukar(a, b):
    nim[a], nim[b] = nim[b], nim[a]
    nama[a], nama[b] = nama[b], nama[a]
    nilai[a], nilai[b] = nilai[b], nilai[a]
    rata[a], rata[b] = rata[b], rata[a]
    status[a], status[b] = status[b], status[a]


def cari_nim(cari):
    for i in range(len(nim)):
        if nim[i] == cari:
            return i
    return -1


def bubble_sort():
    n = len(rata)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if rata[j] < rata[j + 1]:
                tukar(j, j + 1)


def selection_sort():
    n = len(nama)
    for i in range(n - 1):
        kecil = i
        for j in range(i + 1, n):
            if nama[j] < nama[kecil]:
                kecil = j
        tukar(i, kecil)


def jumlah_rata(n):
    print("masuk jumlah_rata(", n, ")")
    if n == 0:
        print("n = 0, berhenti, return 0")
        return 0
    hasil = rata[n - 1] + jumlah_rata(n - 1)
    print("keluar jumlah_rata(", n, ") =", round(hasil, 2))
    return hasil


def ubah_huruf():
    for kata in nama:
        huruf = list(kata)
        print(huruf, "->", "".join(huruf).upper(), "| panjang:", len(huruf))


def demodata():
    print("--- Batas Tipe Data ---")
    angka = 2147483648
    if angka > 2147483647:
        print(angka, "melebihi batas int 32 bit")
    print("--- Type Casting ---")
    print("Implisit :", 5 + 2.5)
    print("Eksplisit:", int(9.99), float(7), int("25"), str(100) + "!")
    print("--- Floating Point ---")
    print("0.1 + 0.2 =", 0.1 + 0.2)
    print("Sama dengan 0.3?", 0.1 + 0.2 == 0.3)
    print("Setelah round :", round(0.1 + 0.2, 2) == 0.3)
    print("--- Urutan Operator ---")
    print("5 + 3 * 2   =", 5 + 3 * 2)
    print("(5 + 3) * 2 =", (5 + 3) * 2)
    print("--- Flag Bitwise ---")
    f = LULUS | BEASISWA
    print("LULUS | BEASISWA =", f, "biner", bin(f))
    print("Punya BEASISWA?", (f & BEASISWA) != 0)
    print("Hapus LULUS    =", f & ~LULUS)
    print("--- Variabel Dinamis ---")
    x = 10
    print(x, type(x))
    x = "sepuluh"
    print(x, type(x))
    x = 3.5
    print(x, type(x))


def bacaaangka(pesan):
    while True:
        teks = input(pesan)
        if teks.isdigit():
            return int(teks)
        print("Harus angka!")


def menus():
    print("=== NILAI MAHASISWA ===")
    print("1. Tampil data")
    print("2. Cari NIM")
    print("3. Urutkan nilai (Bubble Sort)")
    print("4. Urutkan nama (Selection Sort)")
    print("5. Total rata-rata (Rekursif)")
    print("6. Demo tipe data")
    print("7. Ubah nama ke huruf")
    print("0. Keluar")

def cleans():
    os.system("cls" if os.name == "nt" else "clear")

def enters():
    input("\nTekan Enter untuk kembali ke menu...")

def main():
    proses_data()
    while True:
        cleans()
        menus()
        pilih = bacaaangka("Pilih: ")

        if pilih == 0:
            break

        cleans()
        if pilih == 1:
            tampil_data()
        elif pilih == 2:
            hasil = cari_nim(bacaaangka("Masukkan NIM: "))
            if hasil == -1:
                print("Tidak ditemukan")
            else:
                print("Ditemukan:", nama[hasil], "rata-rata", rata[hasil])
        elif pilih == 3:
            bubble_sort()
            tampil_data()
        elif pilih == 4:
            selection_sort()
            tampil_data()
        elif pilih == 5:
            total = jumlah_rata(len(rata))
            print("Total:", round(total, 2))
            print("Rata-rata kelas:", round(total / len(rata), 2))
        elif pilih == 6:
            demodata()
        elif pilih == 7:
            ubah_huruf()
        else:
            print("Menu tidak ada!")
        enters()
    print("Selesai")


main()