# Sistem Manajemen Perpustakaan Sederhana

MAX_BUKU = 25        

judul = [""] * MAX_BUKU                          
data  = [[0, 0, 0] for _ in range(MAX_BUKU)]     
jumlah = 0

def input_buku():
    global jumlah
    if jumlah >= MAX_BUKU:
        print("Kapasitas penuh! Tidak bisa menambah buku lagi.")
        return

    print("\n--- Input Data Buku ---")
    j = input("Judul buku              : ")
    tahun = int(input("Tahun terbit            : "))
    stok  = int(input("Jumlah stok             : "))

    flag = int(input("Status flag (angka)     : "))

    judul[jumlah] = j
    data[jumlah][0] = tahun
    data[jumlah][1] = stok
    data[jumlah][2] = flag
    jumlah += 1
    print("Buku berhasil ditambahkan.")

def tampil_tabel():
    """Nested loop + tampilan rapi"""
    if jumlah == 0:
        print("Belum ada data buku.")
        return

    print("\nNo  | Judul Buku                     | Tahun | Stok | Flag | Status")
    print("-" * 75)
    for i in range(jumlah):                     
        for k in range(1):                      
            flag = data[i][2]
            status = ""
            if flag & 1:                        
                status += "Tersedia "
            if flag & 2:                        
                status += "Referensi "
            if flag & 4:                        
                status += "Rusak"

            if status == "":
                status = "Tidak diketahui"

            print(f"{i+1:2}  | {judul[i]:<30} | {data[i][0]}  | {data[i][1]:4} | {flag:4} | {status}")

def linear_search(cari):
    """Linear Search berdasarkan judul"""
    for i in range(jumlah):
        if judul[i].lower() == cari.lower():
            return i
    return -1

def bubble_sort():
    """Bubble Sort berdasarkan tahun (lama ke baru)"""
    for i in range(jumlah):
        for j in range(0, jumlah - i - 1):
            if data[j][0] > data[j+1][0]:
                # tukar data
                data[j], data[j+1] = data[j+1], data[j]
                # tukar judul
                judul[j], judul[j+1] = judul[j+1], judul[j]
    print("Data berhasil diurutkan (Bubble Sort - tahun).")

def selection_sort():
    """Selection Sort berdasarkan stok (kecil ke besar)"""
    for i in range(jumlah):
        min_idx = i
        for j in range(i+1, jumlah):
            if data[j][1] < data[min_idx][1]:
                min_idx = j
        data[i], data[min_idx] = data[min_idx], data[i]
        judul[i], judul[min_idx] = judul[min_idx], judul[i]
    print("Data berhasil diurutkan (Selection Sort - stok).")

def total_stok_rekursif(idx=0):
    """Fungsi rekursif - total stok semua buku"""
    if idx >= jumlah:               # base case
        return 0
    return data[idx][1] + total_stok_rekursif(idx + 1)

def hitung_rata_stok():
    if jumlah == 0:
        return 0.0
    total = total_stok_rekursif()
    return total / jumlah

def demo_presisi_dan_casting():
    print("\n--- Demo Presisi Floating Point & Casting ---")
    a = 0.1
    b = 0.2
    print("0.1 + 0.2 =", a + b)
    print("Dibulatkan  :", round(a + b, 1))

    x = 15.99
    y = int(x)                      
    print("int(15.99)  =", y)

    hasil = 4 + 2 * 3 ** 2
    print("4 + 2 * 3 ** 2 =", hasil)

def cek_batas():
    print("\n--- Cek Batas Kapasitas ---")
    print("Maksimal buku yang bisa disimpan :", MAX_BUKU)
    print("Jumlah buku saat ini             :", jumlah)

# PROGRAM UTAMA

print("=" * 60)
print("   SISTEM MANAJEMEN PERPUSTAKAAN SEDERHANA")
print("=" * 60)

while True:                                
    print("\n========== MENU PERPUSTAKAAN ==========")
    print("1. Tambah buku")
    print("2. Tampilkan semua buku")
    print("3. Cari buku (Linear Search)")
    print("4. Urutkan berdasarkan tahun (Bubble Sort)")
    print("5. Urutkan berdasarkan stok (Selection Sort)")
    print("6. Hitung total & rata-rata stok (rekursif)")
    print("7. Demo presisi & casting")
    print("8. Cek batas kapasitas")
    print("0. Keluar")

    pilih = input("Pilihan Anda: ")

    if pilih == "1":
        input_buku()
    elif pilih == "2":
        tampil_tabel()
    elif pilih == "3":
        if jumlah == 0:
            print("Data masih kosong.")
        else:
            cari = input("Masukkan judul buku yang dicari: ")
            pos = linear_search(cari)
            if pos != -1:
                print(f"\nDitemukan di indeks {pos}")
                print(f"Judul : {judul[pos]}")
                print(f"Tahun : {data[pos][0]}")
                print(f"Stok  : {data[pos][1]}")
                print(f"Flag  : {data[pos][2]}")
            else:
                print("Buku tidak ditemukan.")
    elif pilih == "4":
        if jumlah > 0:
            bubble_sort()
            tampil_tabel()
        else:
            print("Data kosong.")
    elif pilih == "5":
        if jumlah > 0:
            selection_sort()
            tampil_tabel()
        else:
            print("Data kosong.")
    elif pilih == "6":
        if jumlah == 0:
            print("Belum ada data.")
        else:
            total = total_stok_rekursif()
            rata  = hitung_rata_stok()
            print(f"Total stok seluruh buku : {total}")
            print(f"Rata-rata stok          : {rata:.2f}")
    elif pilih == "7":
        demo_presisi_dan_casting()
    elif pilih == "8":
        cek_batas()
    elif pilih == "0":
        print("Program selesai. Terima kasih.")
        break
    else:
        print("Pilihan tidak valid!")