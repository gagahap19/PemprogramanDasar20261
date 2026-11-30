# SISTEM PEMESANAN TIKET BIOSKOP
from prettytable import PrettyTable

BATAS_INT32 = 2147483647
VIP, TERISI = 1, 2                  
BARIS, KOLOM = 2, 5                 
HARGA_VIP = 15000
DISKON_MEMBER = 0.10


judul = [list("Back to the Future"), list("Laskar Pelangi"), list("Coco"), list("No Country for Old Men")]
harga = [50000, 35000, 40000, 45000]
pendapatan = [0, 0, 0, 0]

kursi = [[VIP] * KOLOM + [0] * KOLOM for _ in range(4)]
kursi[0][1] |= TERISI               
kursi[2][7] |= TERISI               


def nama(f):
    return "".join(judul[f])


def sisa_kursi(f):
    n = 0
    for k in range(len(kursi[f])):
        if not (kursi[f][k] & TERISI):        
            n += 1
    return n


def tabel_film(urutan):
    t = PrettyTable()
    t.field_names = ["No", "Judul", "Harga", "Sisa Kursi"]
    t.align["Judul"] = "l"
    no = 1
    for f in urutan:                          
        t.add_row([no, nama(f), f"{harga[f]:,}", sisa_kursi(f)])
        no += 1
    print(t)


def denah(f):
    t = PrettyTable()
    t.field_names = [" "] + [str(c + 1) for c in range(KOLOM)]
    for b in range(BARIS):                    
        baris = [chr(65 + b)]
        for c in range(KOLOM):                
            s = kursi[f][b * KOLOM + c]
            if s & TERISI:
                baris.append("[X]")
            elif s & VIP:
                baris.append("VIP")
            else:
                baris.append("Reg")
        t.add_row(baris)
    print(f"Denah kursi: {nama(f)}")
    print(t)
    print("[X] = terisi | VIP = +Rp 15.000 | Reg = reguler")


def linear_search(kunci):
    kunci = kunci.lower()
    for i in range(len(judul)):
        if nama(i).lower() == kunci:
            return i
    return -1


def bubble_sort():                            
    u = list(range(len(harga)))
    for i in range(len(u) - 1):
        for j in range(len(u) - 1 - i):
            if harga[u[j]] > harga[u[j + 1]]:
                u[j], u[j + 1] = u[j + 1], u[j]
    return u


def selection_sort():                         
    u = list(range(len(harga)))
    for i in range(len(u) - 1):
        maks = i
        for j in range(i + 1, len(u)):
            if sisa_kursi(u[j]) > sisa_kursi(u[maks]):
                maks = j
        u[i], u[maks] = u[maks], u[i]
    return u


def hitung_total(f, k, member):
    dasar = harga[f]
    if kursi[f][k] & VIP:
        dasar += HARGA_VIP
    if member:
        total = dasar * (1 - DISKON_MEMBER)   
    else:
        total = float(dasar)                  
    return int(round(total))                  


def pesan_tiket(f, kode, member):
    """Return total bayar, atau 0 jika gagal."""
    if len(kode) < 2 or not kode[1:].isdigit():
        print("Format kursi salah (contoh: A3)")
        return 0
    b = ord(kode[0].upper()) - 65             
    c = int(kode[1:]) - 1                     
    if not (0 <= b < BARIS and 0 <= c < KOLOM):   
        print("Kursi tidak ada!")
        return 0
    k = b * KOLOM + c
    if kursi[f][k] & TERISI:
        print("Kursi sudah terisi!")
        return 0
    total = hitung_total(f, k, member)
    if pendapatan[f] + total > BATAS_INT32:   
        print("Melebihi batas int32!")
        return 0
    kursi[f][k] |= TERISI                     
    pendapatan[f] += total
    return total


def total_rekursif(data, n):                  
    if n == 0:                                
        return 0
    print(f"  push n={n}")
    hasil = data[n - 1] + total_rekursif(data, n - 1)
    print(f"  pop  n={n} -> {hasil}")
    return hasil


def demo():
    c = 5 * 2.5                               
    print("Casting   :", c, int(c), float(5), int("12") + 8)
    print("Overflow  :", BATAS_INT32 + 1 > BATAS_INT32, "(melebihi int32)")
    print("Float     :", 0.1 + 0.2 == 0.3, "| pakai selisih:", abs(0.1 + 0.2 - 0.3) < 1e-9)
    f = VIP | TERISI
    print("Bitwise   :", f"{f:02b}", f & VIP, f ^ VIP, f << 1, f >> 1)
    print("Presedensi:", 2 + 3 * 4, (2 + 3) * 4, True or False and False)
    v = 10
    print("Dinamis   :", type(v).__name__, end=" -> ")
    v = "sepuluh"
    print(type(v).__name__)


def baca_angka(pesan):                        
    while True:
        s = input(pesan)
        if s.isdigit():
            return int(s)
        print("Harus angka!")


def pilih_film():
    tabel_film(list(range(len(judul))))
    n = baca_angka("Nomor film: ")
    if 1 <= n <= len(judul):
        return n - 1
    print("Film tidak ada!")
    return -1


def main():
    semua = list(range(len(judul)))
    label = "MENU"                            
    while label != "SELESAI":
        if label == "MENU":
            print("\n===== SISTEM PEMESANAN TIKET BIOSKOP =====")
            print("1. Daftar film")
            print("2. Cari film (Linear Search)")
            print("3. Urutkan harga termurah (Bubble Sort)")
            print("4. Urutkan sisa kursi terbanyak (Selection Sort)")
            print("5. Denah kursi")
            print("6. Pesan tiket")
            print("7. Total pendapatan (Rekursif)")
            print("8. Demo konsep (casting, bitwise, dll)")
            print("0. Keluar")
            p = baca_angka("Pilih menu: ")
            if p == 0:
                label = "SELESAI"             
            elif p <= 8:
                label = "PROSES"              
            else:
                print("Menu tidak ada!")      
        else:                                 
            if p == 1:
                tabel_film(semua)
            elif p == 2:
                i = linear_search(input("Judul film: "))
                if i == -1:
                    print("Film tidak ditemukan")
                else:
                    tabel_film([i])
            elif p == 3:
                tabel_film(bubble_sort())
            elif p == 4:
                tabel_film(selection_sort())
            elif p == 5:
                f = pilih_film()
                if f != -1:
                    denah(f)
            elif p == 6:
                f = pilih_film()
                if f != -1:
                    denah(f)
                    kode = input("Kursi (contoh A3): ")
                    member = input("Member? (y/n): ").lower() == "y"
                    total = pesan_tiket(f, kode, member)
                    if total > 0:
                        print(f"Berhasil! Total bayar: Rp {total:,}")
            elif p == 7:
                print("Pendapatan per film:", pendapatan)
                print("TOTAL = Rp", f"{total_rekursif(pendapatan, len(pendapatan)):,}")
            elif p == 8:
                demo()
            label = "MENU"
    print("Terima kasih!")


main()