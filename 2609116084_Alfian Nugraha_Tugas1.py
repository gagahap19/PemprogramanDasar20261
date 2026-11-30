import random, os, time
from prettytable import PrettyTable

judul = ["Avengers", "Frozen", "Interstellar"]
harga = [50000, 35000, 45000]
kursi = [["O"] * 5 for _ in range(4)]
pesanan = []
MAX_INT = 2 ** 31 - 1
MEMBER, FITUR_3D = 1, 2

def input_angka(teks):
    s = input(teks)
    while not s.isdigit():
        s = input("Harus angka! " + teks)
    return int(s)  # casting eksplisit

def cek_batas(nilai):
    return nilai <= MAX_INT

def lihat_film(j, h):
    t = PrettyTable(["No", "Judul", "Harga"])
    for i in range(len(j)):
        t.add_row([i + 1, j[i], "{:,}".format(h[i])])
    print(t)

def lihat_kursi():
    print("   1 2 3 4 5")
    for i in range(4):  # nested loop
        print(chr(65 + i), "", " ".join(kursi[i]))

def hitung_total(tarif, flag):  # parameter formal
    if flag & FITUR_3D:
        tarif += 10000
    if flag & MEMBER:
        tarif *= 0.9  # casting implisit int -> float
    return int(round(tarif, 2))

def pesan_tiket():
    lihat_film(judul, harga)
    no = input_angka("Pilih film (nomor): ")
    lihat_kursi()
    baris = input("Baris (A-D): ").upper()
    kolom = input_angka("Kolom (1-5): ")
    b = ord(baris) - 65 if len(baris) == 1 else -1
    if no < 1 or no > len(judul) or b < 0 or b > 3 or kolom < 1 or kolom > 5:
        return print("Data tidak valid!")
    if kursi[b][kolom - 1] == "X":
        return print("Kursi sudah terisi!")
    nama = input("Nama: ").title()
    flag = 0
    if input("Member? (y/t): ").lower() == "y":
        flag |= MEMBER
    if input("Film 3D? (y/t): ").lower() == "y":
        flag |= FITUR_3D
    total = hitung_total(harga[no - 1], flag)  # parameter aktual
    if not cek_batas(total):
        return print("Total melebihi batas int!")
    kode = "BK" + nama[:2].upper() + str(random.randint(10, 99))
    kursi[b][kolom - 1] = "X"
    pesanan.append([kode, nama, judul[no - 1], baris + str(kolom), total, flag])
    print("Kode:", kode, "| Film:", judul[no - 1], "| Total: Rp {:,}".format(total))

def cari_pesanan():  # linear search
    kode = input("Kode booking: ").upper()
    for p in pesanan:
        if p[0] == kode:
            return print("Nama:", p[1], "| Film:", p[2], "| Kursi:", p[3])
    print("Pesanan tidak ditemukan!")

def bubble_sort(j, h):  # urut harga termurah
    j, h = j.copy(), h.copy()
    for i in range(len(h) - 1):
        for k in range(len(h) - i - 1):
            if h[k] > h[k + 1]:
                h[k], h[k + 1] = h[k + 1], h[k]
                j[k], j[k + 1] = j[k + 1], j[k]
    return j, h

def selection_sort(j, h):  # urut judul A-Z
    j, h = j.copy(), h.copy()
    for i in range(len(j) - 1):
        m = i
        for k in range(i + 1, len(j)):
            if j[k] < j[m]:
                m = k
        j[i], j[m] = j[m], j[i]
        h[i], h[m] = h[m], h[i]
    return j, h

def urutkan_film():
    urut = bubble_sort if input_angka("1. Harga termurah  2. Judul A-Z : ") == 1 else selection_sort
    lihat_film(*urut(judul, harga))

def total_rekursif(data, n):
    if n == 0:  # base case
        return 0
    return data[n - 1][4] + total_rekursif(data, n - 1)

def lihat_pendapatan():
    if not pesanan:
        return print("Belum ada pesanan.")
    t = PrettyTable(["Kode", "Nama", "Film", "Kursi", "Total", "Flag"])
    for p in pesanan:
        t.add_row(p[:5] + [bin(p[5])])
    print(t)
    total = total_rekursif(pesanan, len(pesanan))
    print("Pendapatan: Rp {:,}".format(total), "(aman)" if cek_batas(total) else "(overflow!)")
    print("Rata-rata : Rp {:,.2f}".format(total / len(pesanan)))

def demo_teknis():
    x = 5
    print("1. Variabel dinamis:", x, type(x))
    x = "lima"
    print("   Tipe berubah    :", x, type(x))
    print("2. Casting: 5 + 2.5 =", 5 + 2.5, "(implisit) | int(7.9) =", int(7.9), "(eksplisit)")
    print("3. Float: 0.1 + 0.2 == 0.3 ?", 0.1 + 0.2 == 0.3, "| selisih < 1e-9 ?", abs(0.1 + 0.2 - 0.3) < 1e-9)
    print("4. Bitwise: 1 | 2 & 0 =", 1 | 2 & 0, "| (1 | 2) & 0 =", (1 | 2) & 0)
    for f in range(4):
        print("   flag", format(f, "02b"), "-> Rp {:,}".format(hitung_total(50000, f)))
    print("5. Batas int 32-bit:", "{:,}".format(MAX_INT), "| MAX_INT + 1 aman?", cek_batas(MAX_INT + 1))
    print("6. Rekursi 1+2+3 =", total_rekursif([[0, 0, 0, 0, i] for i in (1, 2, 3)], 3))
    print("7. Bubble (harga):", bubble_sort(judul, harga)[1], "| Selection (judul):", selection_sort(judul, harga)[0])
    print("8. Nested loop:")
    for i in range(3):
        print("  ", *[i * 3 + j + 1 for j in range(3)])

# ===== MENU UTAMA (alur berlabel) =====
daftar = {"1": "film", "2": "kursi", "3": "pesan", "4": "cari",
    "5": "urut", "6": "uang", "7": "demo", "0": "selesai"}
label = "menu"
while label != "selesai":
    if label == "menu":
        os.system("cls" if os.name == "nt" else "clear")
        print("=== RESERVASI BIOSKOP ===")
        print("1. Lihat Film\n2. Lihat Kursi\n3. Pesan Tiket\n4. Cari Pesanan")
        print("5. Urutkan Film\n6. Pendapatan\n7. Demo Teknis\n0. Keluar")
        pilih = input("Pilih menu: ")
        if pilih in daftar:
            label = daftar[pilih]
            os.system("cls" if os.name == "nt" else "clear")
        else:
            print("Pilihan tidak valid!")
            time.sleep(1)
    else:
        if label == "film":
            lihat_film(judul, harga)
        elif label == "kursi":
            lihat_kursi()
        elif label == "pesan":
            while True:  # do-while
                pesan_tiket()
                if input("Pesan lagi? (y/t): ").lower() != "y":
                    break
        elif label == "cari":
            cari_pesanan()
        elif label == "urut":
            urutkan_film()
        elif label == "uang":
            lihat_pendapatan()
        elif label == "demo":
            demo_teknis()
        input("\nTekan Enter...")
        label = "menu"

print("terima kasih telah menggunakan sistem ndut")