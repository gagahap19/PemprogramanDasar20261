MAKS = 10        
NILAI_MAKS = 100   
BATAS_BYTE = 255 
DEBUG = False    

LULUS = 1            
BEASISWA = 2         

nim = ["2301", "2302", "2303", "2304"]
nama = ["BUDI", "SITI", "ANDI", "DEWI"]

nilai = [
    [80, 75, 90],
    [92, 88, 95],
    [55, 70, 65],
    [78, 82, 74],
]

def huruf_besar(teks):
    huruf = list(teks)              
    for i in range(len(huruf)):    
        kode = ord(huruf[i])             
        if kode >= 97 and kode <= 122:  
            huruf[i] = chr(kode - 32)    
    return "".join(huruf)                

def total_nilai(data, n, tampil=False):
    if tampil:
        print("  " * (3 - n) + f"masuk  total_nilai(n={n})")
    if n == 0:                           
        if tampil:
            print("  " * 3 + "base case -> return 0")
        return 0
    hasil = data[n - 1] + total_nilai(data, n - 1, tampil)       
    if tampil:
        print("  " * (3 - n) + f"keluar total_nilai(n={n}) -> return {hasil}")   
    return hasil

def hitung_rata(data):                 
    total = total_nilai(data, len(data))
    rata = total / len(data)             
    return rata                    

def buat_status(rata):
    status = 0
    if rata > 75 or abs(rata - 75) < 1e-9:
        status = status | LULUS      
    if (status & LULUS) and rata >= 85:  
        status = status | BEASISWA
    return status

def teks_status(status):
    if status & BEASISWA:
        return "Lulus + Beasiswa"
    elif status & LULUS:
        return "Lulus"
    else:
        return "Tidak Lulus"

def tampil_data(urutan):
    print("=" * 66)
    print(f"{'No':<4}{'NIM':<7}{'Nama':<14}{'Algo':>6}{'BasDat':>8}{'Mtk':>6}{'Rata':>8}  Status")
    print("-" * 66)
    for i in range(len(urutan)):
        k = urutan[i]
        print(f"{i + 1:<4}{nim[k]:<7}{nama[k][:13]:<14}", end="")
        for j in range(3):             
            lebar = 8 if j == 1 else 6
            print(f"{nilai[k][j]:>{lebar}}", end="")
        rata = hitung_rata(nilai[k])     
        print(f"{rata:>8.2f}  {teks_status(buat_status(rata))}")
    print("=" * 66)

def input_nilai(mapel):
    while True:
        x = input(f"  Nilai {mapel}: ")  
        try:
            x = float(x)             
            x = int(x)                   
        except ValueError:
            print("  Harus angka!")
            continue
        if x < 0 or x > BATAS_BYTE:     
            print(f"  Melebihi kapasitas 1 byte (0 - {BATAS_BYTE})!")
            continue
        if x > NILAI_MAKS:               
            print(f"  Nilai harus 0 - {NILAI_MAKS}!")
            continue
        return x

def tambah_data():
    if len(nama) >= MAKS:
        print("Data penuh!")
        return

    label = "INPUT_NIM"
    while True:
        if label == "INPUT_NIM":
            n = input("NIM (4 digit): ")
            if len(n) != 4 or not n.isdigit():
                print("NIM tidak valid!")
                label = "INPUT_NIM"     
                continue
            if linear_search(nim, n) != -1:
                print("NIM sudah ada!")
                continue
            label = "INPUT_DATA"       

        elif label == "INPUT_DATA":
            nm = huruf_besar(input("Nama: "))
            baris = []
            for mapel in ["Algo", "BasDat", "Mtk"]:
                baris.append(input_nilai(mapel))
            label = "SIMPAN"            

        elif label == "SIMPAN":
            nim.append(n)                
            nama.append(nm)
            nilai.append(baris)
            print("Data berhasil disimpan!")
            break

def linear_search(arr, cari):
    for i in range(len(arr)):
        if arr[i] == cari:
            return i                  
    return -1                           

def bubble_sort(urutan):                 
    n = len(urutan)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if hitung_rata(nilai[urutan[j]]) < hitung_rata(nilai[urutan[j + 1]]):
                urutan[j], urutan[j + 1] = urutan[j + 1], urutan[j]
                swapped = True
        if DEBUG:
            print("  [debug] putaran", i + 1, ":", urutan)
        if not swapped:               
            break
    return urutan

def selection_sort(urutan):            
    n = len(urutan)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if nama[urutan[j]] < nama[urutan[min_idx]]:
                min_idx = j
        urutan[i], urutan[min_idx] = urutan[min_idx], urutan[i]
        if DEBUG:
            print("  [debug] putaran", i + 1, ":", urutan)
    return urutan

def cari_data():
    cari = huruf_besar(input("Masukkan nama: "))
    idx = linear_search(nama, cari)
    if idx == -1:
        print("Data tidak ditemukan.")
    else:
        print("Data ditemukan di indeks", idx)
        tampil_data([idx])

def lihat_total():
    n = input("Masukkan NIM: ")
    idx = linear_search(nim, n)
    if idx == -1:
        print("NIM tidak ditemukan.")
        return
    print("Proses call stack:")
    total = total_nilai(nilai[idx], 3, True)
    print(f"Total nilai {nama[idx]} (rekursif) = {total}")
    a, b, c = nilai[idx]
    salah = a + b + c / 3                
    benar = (a + b + c) / 3              
    print(f"Tanpa kurung: a + b + c / 3   = {salah:.2f}  (salah)")
    print(f"Pakai kurung: (a + b + c) / 3 = {benar:.2f}  (benar)")

def main():
    while True:                          
        print("\n=== PROGRAM DATA NILAI MAHASISWA ===")
        print("1. Tampil data")
        print("2. Tambah data")
        print("3. Cari data (Linear Search)")
        print("4. Ranking rata-rata (Bubble Sort)")
        print("5. Urut nama A-Z (Selection Sort)")
        print("6. Total nilai (Rekursif)")
        print("0. Keluar")
        pilih = input("Pilih: ")

        if pilih == "1":
            tampil_data(list(range(len(nama))))
        elif pilih == "2":
            tambah_data()
        elif pilih == "3":
            cari_data()
        elif pilih == "4":
            tampil_data(bubble_sort(list(range(len(nama)))))
        elif pilih == "5":
            tampil_data(selection_sort(list(range(len(nama)))))
        elif pilih == "6":
            lihat_total()
        elif pilih != "0":
            print("Pilihan tidak ada!")

        if pilih == "0":                
            break
    print("Program selesai.")
main()
