import sys, math

# ARRAY 1 DIMENSI DAN 2 DIMENSI
nama = ["Melawai", "Lembah Hijau", "Derawan"]
harga = [15000, 25000, 50000]
rating = [4.5, 4.2, 4.8]
matriks = [[4, 5], [3, 4]]
batas = 10

def tampil():
    for i in range(len(nama)):
        print(f"{i+1}. {nama[i]} | Rp{harga[i]:,} | {rating[i]}")

def tambah():
    if len(nama) < batas:
        n = input("Nama: ")
        karakter = list(n) + ['\0']
        h = int(input("Harga: "))
        r = float(input("Rating: "))
        if 0 <= r <= 5:
            nama.append(n); harga.append(h); rating.append(r)
            print("Berhasil ditambah!")
        else:
            print("Rating salah!")
    else:
        print("Data penuh!")

# LINEAR SEARCH
def cari(n):
    for i in range(len(nama)):
        if nama[i].lower() == n.lower():
            return i
    return -1

# BUBBLE SORT
def bubble():
    for i in range(len(harga)):
        for j in range(len(harga)-i-1):
            if harga[j] > harga[j+1]:
                for d in (nama, harga, rating):
                    d[j], d[j+1] = d[j+1], d[j]
    tampil()

# SELECTION SORT
def selection():
    for i in range(len(rating)):
        k = i
        for j in range(i+1, len(rating)):
            if rating[j] > rating[k]:
                k = j
        for d in (nama, harga, rating):
            d[i], d[k] = d[k], d[i]
    tampil()

# REKURSI DAN BASE CASE
def total(i):
    if i == len(rating):
        return 0
    return rating[i] + total(i+1)

def materi():
    a, b, c = 10, 3, 3.5
    print("Tipe:", type(a), type(c))
    print("Casting:", a+c, int("25"))
    print("Aritmatika:", a+b, a-b, a*b, a/b, a%b)
    print("Logika:", a>b and b>0, not(a==b))
    print("Bitwise:", a&b, a|b, a^b)
    print("Prioritas:", 10+5*2, (10+5)*2)
    print("Float:", 0.1+0.2, math.isclose(0.1+0.2, 0.3))
    data = 10; data = "Wisata"
    print("Dinamis:", data)
    print("Batas:", sys.maxsize, sys.float_info.max)

def matriks_tampil():
    for baris in matriks:
        for isi in baris:
            print(isi, end=" ")
        print()

def menu():
    while True:
        print("\n1.Tampil 2.Tambah 3.Cari 4.Bubble")
        print("5.Selection 6.Total 7.Matriks 8.Materi")
        print("9.Do-While 10.Label-Goto 0.Keluar")
        p = input("Pilih: ")

        if p == "1": tampil()
        elif p == "2": tambah()
        elif p == "3":
            hasil = cari(input("Cari nama: "))
            print(nama[hasil] if hasil != -1 else "Tidak ditemukan")
        elif p == "4": bubble()
        elif p == "5": selection()
        elif p == "6": print("Total rating:", total(0))
        elif p == "7": matriks_tampil()
        elif p == "8": materi()
        elif p == "9":
            while True:  # Simulasi do-while
                angka = int(input("Masukkan angka positif: "))
                if angka > 0: break
        elif p == "10":
            label = "MULAI"  # Simulasi label-goto
            while label == "MULAI":
                print("Label MULAI")
                label = "LANJUT"
                print("Pindah ke LANJUT")
        elif p == "0":
            print("Terima kasih!")
            break
        else:
            print("Pilihan salah!")

menu()