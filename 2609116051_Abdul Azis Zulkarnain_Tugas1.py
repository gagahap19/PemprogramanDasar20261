# ==================================================
# SISTEM MANAJEMEN JADWAL PENDAMPINGAN DELTA FORCE
# ==================================================

import sys
from decimal import Decimal

# ===== 1. ARRAY DAN BATAS TIPE DATA =====
MAX = 5
nama = [""] * MAX
jadwal = [""] * MAX
durasi = [0] * MAX
matriks = [[0, 0] for _ in range(MAX)]
jumlah = 0

print("Batas integer:", sys.maxsize)
angka = 10
print("Casting implisit:", angka / 3)
print("Casting eksplisit:", int(3.9))
print("Presisi:", Decimal("0.1") + Decimal("0.2"))

# ===== 2. FUNGSI INPUT DATA =====
def tambah():
    global jumlah
    if jumlah >= MAX:
        print("Data penuh!")
        return

    nama[jumlah] = input("Nama: ")[:20]
    jadwal[jumlah] = input("Jam: ")
    durasi[jumlah] = int(input("Durasi menit: "))
    matriks[jumlah] = [jumlah + 1, durasi[jumlah]]
    jumlah += 1
    print("Data ditambahkan.")

# ===== 3. FOR DAN NESTED LOOP =====
def tampil():
    for i in range(jumlah):
        print(f"{nama[i]} | {jadwal[i]} | {durasi[i]} menit")
        for j in matriks[i]:
            print(j, end=" ")
        print()

# ===== 4. WHILE DAN LINEAR SEARCH =====
def cari():
    target = input("Cari nama: ")
    i = 0
    while i < jumlah:
        if nama[i] == target:
            print("Ditemukan:", jadwal[i])
            return
        i += 1
    print("Tidak ditemukan.")

# ===== 5. BUBBLE SORT =====
def bubble():
    for i in range(jumlah):
        for j in range(jumlah - 1 - i):
            if durasi[j] > durasi[j+1]:
                durasi[j], durasi[j+1] = durasi[j+1], durasi[j]
                nama[j], nama[j+1] = nama[j+1], nama[j]
                jadwal[j], jadwal[j+1] = jadwal[j+1], jadwal[j]
    print("Bubble Sort selesai.")

# ===== 6. SELECTION SORT =====
def selection():
    for i in range(jumlah):
        m = i
        for j in range(i+1, jumlah):
            if nama[j] < nama[m]:
                m = j
        nama[i], nama[m] = nama[m], nama[i]
        jadwal[i], jadwal[m] = jadwal[m], jadwal[i]
        durasi[i], durasi[m] = durasi[m], durasi[i]
    print("Selection Sort selesai.")

# ===== 7. REKURSI =====
def sesi(n):
    if n <= 1:
        return n
    return n + sesi(n-1)

# ===== 8. STRING, BITWISE DAN LOGIKA =====
def fitur():
    teks = list("Delta Force")
    teks[0] = "d"
    flag = 1 | 2
    print("String:", "".join(teks))
    print("Flag:", flag)
    print("Logika:", jumlah > 0 and jumlah <= MAX)

# ===== 9. ARITMETIKA =====
def hitung():
    total = sum(durasi[:jumlah])
    rata = total / jumlah if jumlah > 0 else 0
    print("Total durasi:", total)
    print("Rata-rata:", rata)
    print("Jumlah sesi rekursif:", sesi(jumlah))

# ===== 10. MENU, PERULANGAN DAN KONTROL ALUR =====
while True:  # while
    print("\n=== DELTA FORCE ===")
    print("1. Tambah")
    print("2. Tampilkan")
    print("3. Cari")
    print("4. Bubble Sort")
    print("5. Selection Sort")
    print("6. Hitung")
    print("7. String & Flag")
    print("0. Keluar")

    # Simulasi do-while
    while True:
        pilih = input("Pilih: ")
        if pilih in "01234567" and len(pilih) == 1:
            break
        print("Pilihan salah.")

    # Dispatcher sebagai kontrol alur terarah
    menu = {
        "1": tambah, "2": tampil, "3": cari,
        "4": bubble, "5": selection,
        "6": hitung, "7": fitur
    }

    if pilih == "0":
        break
    elif pilih in menu:
        menu[pilih]()
    else:
        print("Pilihan salah.")

# ===== 11. PROGRAM SELESAI =====
print("Program selesai.")