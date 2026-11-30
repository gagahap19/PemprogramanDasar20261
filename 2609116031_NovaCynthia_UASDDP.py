import time
from prettytable import PrettyTable

LULUS    = 0b0001
CUMLAUDE = 0b0010
REMEDIAL = 0b0100
BEASISWA = 0b1000

nama = []
nim = []
nilai =[]
waktu_input = []
status = []
matkul = ["Dasar-Dasar Pemograman", "Konsep Sistem Informasi", "Pengantar Teknologi Informasi"]

def rata_rata(nilai_mhs):
    total = 0
    for n in nilai_mhs:
        total += n
    return total / len(nilai_mhs)

def grade(rata):
    if rata >= 90:
        return "A"
    elif rata >= 80:
        return "B"
    elif rata >= 70:
        return "C"
    elif rata >= 60:
        return "D"
    else:
        return "E"

def hitung_flag(rata):
    f = 0                           
    if rata >= 60:
        f |= LULUS                  
    else:
        f |= REMEDIAL                
    if rata >= 90:
        f |= CUMLAUDE
    if rata >= 85:
        f |= BEASISWA
    return f                         

def teks_flag(f):
    hasil = []
    if f & LULUS:                   
        hasil.append("LULUS")
    if f & REMEDIAL:
        hasil.append("REMEDIAL")
    if f & CUMLAUDE:
        hasil.append("CUMLAUDE")
    if f & BEASISWA:
        hasil.append("BEASISWA")
    return ", ".join(hasil)  


def cari(target):
    for i in range(len(nim)):
        if nim[i] == target:
            return i
    return -1

def jumlah_rekursif(data, i=0, kedalaman=0, tampil=False):
    spasi = "  " * kedalaman 
    if tampil:
        print(f"{spasi}MASUK   i={i} (stack ke-{kedalaman + 1})")
    if i == len(data):              
        if tampil:
            print(f"{spasi}BASE CASE, return 0")
        return 0
    hasil = data[i] + jumlah_rekursif(data, i + 1, kedalaman + 1, tampil)
    if tampil:
        print(f"{spasi}KELUAR  i={i}, return {hasil}")
    return hasil

def tukar(a, b):
    nama[a], nama[b] = nama[b], nama[a]
    nim[a], nim[b] = nim[b], nim[a]
    nilai[a], nilai[b] = nilai[b], nilai[a]
    status[a], status[b] = status[b], status[a]
    waktu_input[a], waktu_input[b] = waktu_input[b], waktu_input[a]

def bubble_ranking():                
    n = len(nama)
    for i in range(n - 1):          
        for j in range(n - 1 - i):   
            if rata_rata(nilai[j]) < rata_rata(nilai[j + 1]):
                tukar(j, j + 1)

def selection_nama():                
    n = len(nama)
    for i in range(n - 1):
        idx_min = i                  
        for j in range(i + 1, n):    
            if nama[j].lower() < nama[idx_min].lower():
                idx_min = j          
        if idx_min != i:
            tukar(i, idx_min)

def baca_int(pesan, minimum, maksimum):
    while True:                      
        teks = input(pesan)
        try:
            angka = int(teks)       
        except ValueError:           
            print("Harus angka!")
            continue                 
        if angka < minimum or angka > maksimum:   
            print(f"Harus {minimum}-{maksimum}!")
            continue
        return angka

def input_data():
    jumlah = baca_int("Jumlah mahasiswa: ", 1, 50)
    for i in range(jumlah):          
        print(f"\nMahasiswa ke-{i + 1}")
        nm = input("Nama : ").strip()          
        while True:                  
            n = baca_int("NIM  : ", 1000000000, 9999999999)
            if cari(n) != -1:    
                print("NIM sudah ada!")
                continue
            break                    
        nilai_mhs = []
        for m in matkul:             
            nilai_mhs.append(baca_int(f"Nilai {m}: ", 0, 100))
        nama.append(nm)
        nim.append(n)
        nilai.append(nilai_mhs)
        status.append(hitung_flag(rata_rata(nilai_mhs)))
        waktu_input.append(int(time.time()))   

def tampil_data():
    if len(nama) == 0:               
        print("Belum ada data!")
        return
    header = f"{'No':<4}{'Nama':<14}{'NIM':<12}"   
    for m in matkul:
        header += f"{m:<12}"
    header += f"{'Rata2':<8}{'Grade':<7}Status"
    print(header)
    print("-" * (len(header) + 20)) 
    for i in range(len(nama)):                     
        baris = f"{i + 1:<4}{nama[i]:<14}{nim[i]:<12}"
        for j in range(len(matkul)):               
            baris += f"{nilai[i][j]:<12}"
        rata = rata_rata(nilai[i])
        baris += f"{rata:<8.2f}{grade(rata):<7}{teks_flag(status[i])}"
        print(baris)

def menu_cari():
    target = baca_int("Masukkan NIM: ", 1000000000, 9999999999)
    idx = cari(target)
    if idx == -1:
        print("Data tidak ditemukan!")
        return
    rata = rata_rata(nilai[idx])
    print(f"Nama   : {nama[idx]}")
    print(f"Rata2  : {rata:.2f} ({grade(rata)})")
    print(f"Status : {teks_flag(status[idx])}")
    print("Diinput:", time.strftime("%d-%m-%Y %H:%M:%S",
                                    time.localtime(waktu_input[idx])))

def menu_total_rekursif():
    target = baca_int("Masukkan NIM: ", 1000000000, 9999999999)
    idx = cari(target)
    if idx == -1:
        print("Data tidak ditemukan!")
        return
    print("\n--- Jejak call stack ---")
    total = jumlah_rekursif(nilai[idx], tampil=True)   
    print(f"\nTotal nilai {nama[idx]} = {total}")

def demo_konsep():
    print("=== TYPE CASTING ===")
    a, b = 7, 2
    print("7 / 2        =", a / b, "(implisit: int -> float)")
    print("7 // 2       =", a // b, "(pembagian bulat)")
    print("int(3.9)     =", int(3.9), "(eksplisit, dipotong)")
    print("float(7)     =", float(a))
    print("str(7)+'x'   =", str(a) + "x")
    print("True + True  =", True + True, "(bool -> int implisit)")

    print("\n=== PRESISI FLOATING-POINT ===")
    print("0.1 + 0.2 == 0.3          :", 0.1 + 0.2 == 0.3)       
    print("nilai 0.1 + 0.2           :", 0.1 + 0.2)              
    print("abs(selisih) < 1e-9       :", abs((0.1 + 0.2) - 0.3) < 1e-9)  
    print("round(0.1 + 0.2, 2) == 0.3:", round(0.1 + 0.2, 2) == 0.3)

    print("\n=== OPERATOR PRECEDENCE ===")
    print("2 + 3 * 4       =", 2 + 3 * 4)             
    print("(2 + 3) * 4     =", (2 + 3) * 4)           
    print("2 ** 3 ** 2     =", 2 ** 3 ** 2, "(pangkat dihitung dari kanan)")
    print("not True or True =", not True or True)     
    f = LULUS | BEASISWA
    print("f & LULUS != 0  =", f & LULUS != 0, "(di Python & lebih dulu dari !=)")

    print("\n=== BITWISE ===")
    f = LULUS | CUMLAUDE
    print(f"f = {f:04b}")                    
    f |= BEASISWA
    print(f"set BEASISWA     -> {f:04b}")     
    f &= ~CUMLAUDE
    print(f"cabut CUMLAUDE   -> {f:04b}")     
    f ^= REMEDIAL
    print(f"toggle REMEDIAL  -> {f:04b}")     
    print(f"geser kiri 1 bit -> {f << 1:04b}")

    print("\n=== VARIABEL DINAMIS ===")
    x = 10
    print(x, type(x))                         
    x = "sepuluh"
    print(x, type(x))                         
    x = 10.5
    print(x, type(x))                         
    print("2 ** 100 =", 2 ** 100, "(int Python tanpa batas)")

def main():
    while True:
        print("=" * 56)
        print("|     Sistem Pencatatan Nilai dan Ranking Mahasiswa     |")
        print("=" * 56)
        print("| 1. Input data                                         |")
        print("| 2. Tampilkan data                                     |")
        print("| 3. Cari data (berdasarkan NIM)                        |")
        print("| 4. Ranking mahasiswa (Bubble)                         |")
        print("| 5. Urutkan nama (selection)                           |")
        print("| 6. Total nilai                                        |")
        print("| 7. Demo Konsep                                        |")
        print("| 8. Keluar                                             |")
        print("=" * 56)

        pilih = input("Pilih menu (1-8): ")

        if pilih == "1":
            input_data()
        elif pilih == "2":
            tampil_data()
        elif pilih == "3":
            menu_cari()
        elif pilih == "4":
            bubble_ranking()
            tampil_data()
        elif pilih == "5":
            selection_nama()
            tampil_data()
        elif pilih == "6":
            menu_total_rekursif()
        elif pilih == "7":
            demo_konsep()
        elif pilih == "8":    
            print("Terima Kasih bapak dayat!")
            print("Note: di python tidak ada fitur (do-while, gto/label, char array)")
            break
        else:
            print("Pilihan tidak valid!!")
            continue

main()