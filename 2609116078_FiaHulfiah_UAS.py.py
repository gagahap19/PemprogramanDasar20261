import math
import os

hari = 7
int32_max = 2147483647
int32_min = -2147483648
favorite, diputar = 1, 2

judul = []
durasi = []
status = []
putar = []

def kapital(teks):
    """Manupulasi char array: huruf pertama tiap kata menjadi kapital"""
    arr = list(teks)
    awal = True
    for i in range(len(arr)):
        arr [i] = arr[i].upper() if awal else arr[i].lower()
        awal = arr[i] == ' '
    return arr

def muat_int32(n):
    return int32_min <= n <= int32_max

def baca_angka(pesan, tipe, bawah):

    while True:
        try:
            nilai = tipe(input(pesan))
        except ValueError:
            print("harus angka ya")
            continue
        if bawah <= nilai <= int32_max:
            return nilai
        print(f" Minimal {bawah}.")

def tambah_lagu(nama, menit, fav):
    judul.append(kapital(nama)) 
    durasi.append(menit)
    status.append(favorite if fav else 0)
    putar.append([0] * hari)

def total_putar(i):
    total = 0
    for h in range(hari):
        total += putar[i][h]
    return total

def catat_putar(i, hari, jumlah):
    if not muat_int32(total_putar(i) + jumlah):
        return False
    putar[i][hari] += jumlah
    status[i] = status[i] | diputar
    return True

def tampil():
    nama_hari = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]
    print("=" * 81)
    print(f"{'No':<4}{'Judul':<30}{'Menit':>7}", end="")
    for nama in nama_hari:
        print(f"{nama:>5}", end="")
    print(f"{'Fav':>5}")
    print("-" * 81)
    for i in range(len(judul)):                    
        print(f"{i + 1:<4}{''.join(judul[i])[:28]:<30}{durasi[i]:>7.2f}", end="")
        for jumlah in putar[i]:                    
            print(f"{jumlah:>5}", end="")
        print(f"{'*' if (status[i] & favorite) != 0 else '':>5}")
    print("=" * 81)

def tukar (i, j):
    """Tukar dua lagu di semua array supaya datanya tetap sejajar."""
    for arr in (judul, durasi, status, putar):
        arr[i], arr[j] = arr[j], arr[i]

def linear_search(kata):
    for i in range(len(judul)):
        if kata.lower() in "".join(judul[i]).lower():
            return i
    return -1

def bubble_sort_durasi():
    n = len(judul)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if durasi[j] > durasi[j + 1]:
                tukar(j, j + 1)


def selection_sort_putar():
    n = len(judul)
    for i in range(n - 1):
        maks = i
        for j in range(i + 1, n):
            if total_putar(j) > total_putar(maks):
                maks = j
        tukar(i, maks)


def total_durasi(n, dalam=0, jejak=False):
    if jejak:
        print(" " * dalam + f"panggilan n={n}")
    if n == 0:
        if jejak:
            print(" " * dalam + "base case -> 0.0")
        return 0.0
    hasil = durasi[n - 1] + total_durasi(n - 1, dalam + 1, jejak)
    if jejak:
        print(" " * dalam + f"n={n} return {hasil:.2f}")
    return hasil

def demo():
    print("--- Rekursif & call stack ---")
    print(f"Total: {total_durasi(len(judul), 0, True):.2f} menit")
    print("--- Casting, tipe dinamis, float, bitwise ---")
    a, b, = 7, 2.5
    print(f"implisit : 7 + 2.5 = {a + b}")
    print(f"eksplisit : int(2.5) = {int(b)}, 7 // 2 = {7 // 2}, a // 2 = {a // 2}")
    x = 10
    x = "sepuluh"

    print(f"x sekarang bertipe {type(x).__name__}")
    print(f"0.1 + 0.2 == 0.3 ? {0.1 + 0.2 == 0.3} isclose:", math.isclose(0.1 + 0.2, 0.3))
    print("1 | 2 & 0 =", 1 | 2 & 0, "| (1 | 2) & 0 =", (1 | 2) & 0) 
    print("1 << 3 =", 1 << 3, "| flag favorit| diputar =", favorite | diputar, "| favorit & diputar =", favorite & diputar)
    print("int32_max + 1 muat?", muat_int32(int32_max + 1))

tambah_lagu("langit melepas hujan", 3.32, True)
tambah_lagu("expectations", 3.34, False)
tambah_lagu("besok kita pergi makan", 3.28, False)
catat_putar(0, 0, 12)
catat_putar(1, 2, 20)

def konfirmasi_lagu():
    while True:
        pilihan = input("Tambah lagu lagi? (y/n): ").strip().lower()

        if pilihan == "y" or pilihan == "n":
            return pilihan

        print("Pilihan hanya y atau n.")

label = "menu"
while True:
    if label == "menu":
        print("\n" + "=" * 54)
        print(f"{'playlist musik' :^54}")
        print("=" * 54)
        print(" 1. lihat playlist")
        print(" 2. tambah lagu")
        print(" 3. catat pemutaran")
        print(" 4. cari lagu")
        print(" 5. urutkan lagu")
        print(" 6. demo konsep (rekursif, casting, bitwise)")
        print(" 0. keluar")
        print("-" * 54)
        label = {"1": "lihat", "2": "tambah", "3": "catat", "4": "cari",
                "5": "urut", "6": "demo", "0": "keluar"}.get(
                input("Pilih: ").strip(), "menu")
        
    elif label == "lihat":
        tampil()
        label = "menu"

    elif label == "tambah":
        ulang = "y"
        nama = input("judul lagu: ").strip()
        menit = baca_angka("durasi (menit): ", float, 0.01)
        fav = input("favorit? (y/n): ").strip().lower() == "y"

        if nama != "" and len(judul) < 10:
            tambah_lagu(nama, menit, fav)
            print("ditambahkan. ")
        else:
            print("gagal: judul kosong atau playlist penuh (maks 10).")

        if konfirmasi_lagu() == "y":
            label = "tambah"
        else:
            label = "menu"

    elif label == "catat":
        tampil()
        i = baca_angka("pilih lagu (1-10): ", int, 1) - 1
        h = baca_angka("hari (0=senin, 6=minggu): ", int, 0)
        n = baca_angka("jumlah putar: ", int, 1)
        if i < len(judul) and h < hari and catat_putar(i, h, n):
            print("berhasil dicatat.")
        else:
            print("gagal: nomor/hari salah atau melebihi batas int 32-bit.")
        label = "menu"

    elif label == "cari":
        idx = linear_search(input("kata kunci: "))
        print("tidak ketemu." if idx == -1 else f"ketemu di nomor {idx + 1}: {''.join(judul[idx])}")
        label = "menu"

    elif label == "urut":
        print("1. durasi terpendek (bubble sort)")
        print("2. paling sering diputar (selection sort)")
        pilih = input("urutkan berdasarkan: ").strip()
        if pilih == "1":
            bubble_sort_durasi(); tampil()
        elif pilih == "2":
            selection_sort_putar(); tampil()
        else:
            print("pilihan tidak ada.")
        label = "menu"

    elif label == "demo":
        demo(); label = "menu"

    elif label == "keluar":
        print("sampai jumpa!")
        break