import math
from decimal import Decimal

DEBUG = True # ubah ke False untuk mematikan print debugging

# BATAS KAPASITAS TIPE DATA

INT32_MIN = -2 ** 31         
INT32_MAX = 2 ** 31 - 1       
UMUR_MAX = 100
BERAT_MAX = 250.0

# Indeks kolom tuple atlet
NAMA, UMUR, JK, BERAT, KELAS, KLUB, STATUS = 0, 1, 2, 3, 4, 5, 6

# FLAG STATUS 

STATUS_AKTIF = 1 << 0       # 0001
STATUS_CEDERA = 1 << 1      # 0010
STATUS_JUARA = 1 << 2       # 0100
STATUS_SKORSING = 1 << 3    # 1000
DAFTAR_STATUS = [
    ("AKTIF", STATUS_AKTIF),
    ("CEDERA", STATUS_CEDERA),
    ("JUARA", STATUS_JUARA),
    ("SKORSING", STATUS_SKORSING),
]

LEBAR = 100

data_atlet = []
total_operasi = 0   

def catat_operasi():
    """Mengubah variabel global memakai kata kunci 'global'."""
    global total_operasi
    total_operasi += 1

# FUNGSI STRING (char array)

def adalah_huruf(c):
    return ("A" <= c <= "Z") or ("a" <= c <= "z")

def validasi_nama(nama):
    """Memeriksa tiap karakter pada char array: hanya huruf dan spasi."""
    karakter = list(nama)
    for c in karakter:
        if not (adalah_huruf(c) or c == " "):
            return False
    return True

def kapitalisasi_manual(teks):
    """Huruf awal tiap kata dibuat kapital lewat kode ASCII (ord/chr)."""
    k = list(teks.lower())
    awal_kata = True
    for i in range(len(k)):
        if k[i] == " ":
            awal_kata = True
        elif awal_kata:
            if "a" <= k[i] <= "z":
                k[i] = chr(ord(k[i]) - 32)   
            awal_kata = False
    return "".join(k)

def buat_inisial(nama):
    inisial = ""
    for kata in nama.split():
        inisial += kata[0].upper()
    return inisial

def hitung_vokal(nama):
    jumlah = 0
    for c in nama.lower():
        if c in "aiueo":
            jumlah += 1
    return jumlah

def balik_string(teks):
    """Membalik char array dengan teknik dua penunjuk (tukar ujung-ujung)."""
    k = list(teks)
    kiri, kanan = 0, len(k) - 1
    while kiri < kanan:
        k[kiri], k[kanan] = k[kanan], k[kiri]
        kiri += 1
        kanan -= 1
    return "".join(k)

# FUNGSI STATUS 

def nama_status(status):
    daftar = []
    for nama, flag in DAFTAR_STATUS:
        if status & flag:           
            daftar.append(nama)
    return ", ".join(daftar) if daftar else "-"

def layak_bertanding(status):
    """& lebih tinggi dari 'and' dan 'not', jadi tidak perlu kurung ekstra
    pada status & AKTIF; kurung pada (CEDERA | SKORSING) tetap ditulis
    agar maksudnya jelas."""
    return bool(status & STATUS_AKTIF) and not (status & (STATUS_CEDERA | STATUS_SKORSING))

# FUNGSI INPUT 

def input_nama(label):
    """Loop while sampai nama tidak kosong dan hanya berisi huruf/spasi."""
    while True:
        teks = " ".join(input(f"{label:<20}: ").split())
        if teks == "":
            print(f"{label} tidak boleh kosong.")
        elif not validasi_nama(teks):
            print(f"{label} hanya boleh berisi huruf dan spasi.")
        else:
            return kapitalisasi_manual(teks)

def input_teks(label):
    """Loop while sampai input tidak kosong."""
    while True:
        teks = input(f"{label:<20}: ").strip()
        if teks != "":
            return teks
        print(f"{label} tidak boleh kosong.")

def input_angka(label, tipe, maks):
    """tipe = int atau float (type casting eksplisit).
    Memeriksa kapasitas int 32-bit dan batas 0 < nilai <= maks."""
    while True:
        try:
            nilai = tipe(input(f"{label:<20}: "))
            if tipe is int and not (INT32_MIN <= nilai <= INT32_MAX):
                print(f"{label} melebihi kapasitas int 32-bit.")
            elif not (0 < nilai <= maks):   # nan/inf juga ditolak di sini
                print(f"{label} harus lebih dari 0 dan maksimal {maks}.")
            else:
                return nilai
        except ValueError:
            print(f"{label} harus berupa angka.")

def input_jenis_kelamin():
    while True:
        jk = input(f"{'Jenis Kelamin (L/P)':<20}: ").strip().upper()
        if jk in ("L", "P"):
            return jk
        print("Jenis kelamin hanya boleh L atau P.")

def input_data_atlet():
    """Satu fungsi dipakai ulang oleh tambah & ubah (reduksi redundansi).
    Mengembalikan 6 elemen; status ditambahkan oleh pemanggil."""
    nama = input_nama("Nama")
    umur = input_angka("Umur", int, UMUR_MAX)
    jk = input_jenis_kelamin()
    berat = round(input_angka("Berat Badan (kg)", float, BERAT_MAX), 1)
    kelas = input_teks("Kelas Pertandingan")
    klub = input_teks("Asal Klub")
    return (nama, umur, jk, berat, kelas, klub)

def input_nomor(pesan, jumlah):
    """Mengembalikan indeks (nomor - 1) yang valid."""
    while True:
        try:
            nomor = int(input(pesan))
            if 1 <= nomor <= jumlah:
                return nomor - 1
            print("Nomor atlet tidak tersedia.")
        except ValueError:
            print("Input harus berupa angka.")

# TAMPILAN

def tampilkan_data(daftar):
    print("\n" + "=" * LEBAR)
    print("DATA ATLET JUDO".center(LEBAR))
    print("=" * LEBAR)
    if len(daftar) == 0:
        print("Belum ada data atlet.")
    else:
        print(f"{'No':<4}{'Nama':<18}{'Umur':<6}{'JK':<4}"
            f"{'Berat':<8}{'Kelas':<12}{'Klub':<16}{'Status'}")
        print("-" * LEBAR)
        for i, a in enumerate(daftar, start=1):
            print(f"{i:<4}{a[NAMA][:17]:<18}{a[UMUR]:<6}{a[JK]:<4}"
                f"{a[BERAT]:<8.1f}{a[KELAS][:11]:<12}{a[KLUB][:15]:<16}"
                f"{nama_status(a[STATUS])}")
    print("=" * LEBAR)

def tampilkan_ringkasan(a):
    print("\nRingkasan data yang akan disimpan:")
    print(f"  Nama     : {a[NAMA]}")
    print(f"  Umur     : {a[UMUR]}")
    print(f"  JK       : {a[JK]}")
    print(f"  Berat    : {a[BERAT]:.1f} kg")
    print(f"  Kelas    : {a[KELAS]}")
    print(f"  Klub     : {a[KLUB]}")
    print(f"  Status   : {nama_status(a[STATUS])}")

# CRUD

def tambah_data():
    """Alur memakai LABEL + GOTO terkendali (state machine).
    Python tidak punya goto, jadi 'lompat ke label' = mengubah variabel label.
    Alur: INPUT -> KONFIRMASI -> (SIMPAN | goto INPUT | BATAL) -> SELESAI"""
    print("\n========== TAMBAH DATA ATLET ==========")
    label = "INPUT"
    atlet = None
    while label != "SELESAI":
        if DEBUG:
            print(f"[DEBUG] label sekarang = {label}")

        if label == "INPUT":
            atlet = input_data_atlet() + (STATUS_AKTIF,)   
            label = "KONFIRMASI"                            

        elif label == "KONFIRMASI":
            tampilkan_ringkasan(atlet)
            pilih = input("Simpan (S) / Isi ulang (U) / Batal (B): ").strip().upper()
            if pilih == "S":
                label = "SIMPAN"                            
            elif pilih == "U":
                print("\nMengisi ulang data:")
                label = "INPUT"                             
            elif pilih == "B":
                label = "BATAL"                             
            else:
                print("Masukkan S, U, atau B.")             

        elif label == "SIMPAN":
            data_atlet.append(atlet)
            catat_operasi()
            print(f"\nData atlet '{atlet[NAMA]}' berhasil ditambahkan!")
            label = "SELESAI"

        elif label == "BATAL":
            print("\nPenambahan data dibatalkan.")
            label = "SELESAI"

def ubah_data():
    print("\n========== UBAH DATA ATLET ==========")
    if len(data_atlet) == 0:
        print("Belum ada data atlet.")
        return
    tampilkan_data(data_atlet)
    index = input_nomor("Pilih nomor atlet yang ingin diubah: ", len(data_atlet))
    print("\nMasukkan data baru:")
    status_lama = data_atlet[index][STATUS]           
    data_atlet[index] = input_data_atlet() + (status_lama,)
    catat_operasi()
    print("\nData atlet berhasil diubah!")

def hapus_data():
    print("\n========== HAPUS DATA ATLET ==========")
    if len(data_atlet) == 0:
        print("Belum ada data atlet.")
        return
    tampilkan_data(data_atlet)
    index = input_nomor("Pilih nomor atlet yang ingin dihapus: ", len(data_atlet))
    print(f"\nData yang akan dihapus: {data_atlet[index][NAMA]}")

    while True:  # perulangan validasi Y/N
        konfirmasi = input("Yakin ingin menghapus? (Y/N): ").strip().upper()
        if konfirmasi == "Y":
            data_atlet.pop(index)
            catat_operasi()
            print("Data atlet berhasil dihapus!")
            break
        elif konfirmasi == "N":
            print("Penghapusan dibatalkan.")
            break
        print("Masukkan Y atau N.")

def kelola_status():
    """Mengubah flag status memakai operator bitwise |, & ~, ^."""
    print("\n========== KELOLA STATUS ATLET (BITWISE) ==========")
    if len(data_atlet) == 0:
        print("Belum ada data atlet.")
        return
    tampilkan_data(data_atlet)
    index = input_nomor("Pilih nomor atlet: ", len(data_atlet))
    atlet = data_atlet[index]
    status = atlet[STATUS]

    print(f"\nStatus {atlet[NAMA]}: {nama_status(status)} (biner {status:04b})")
    print("Flag: 1. AKTIF  2. CEDERA  3. JUARA  4. SKORSING")
    while True:
        p = input("Pilih flag (1-4): ").strip()
        if p in ("1", "2", "3", "4"):
            break
        print("Pilihan tidak valid.")
    flag = DAFTAR_STATUS[int(p) - 1][1]

    while True:
        aksi = input("Aksi (T=Nyalakan, H=Matikan, U=Balik): ").strip().upper()
        if aksi in ("T", "H", "U"):
            break
        print("Masukkan T, H, atau U.")

    sebelum = status
    if aksi == "T":
        status |= flag         
    elif aksi == "H":
        status &= ~flag        
    else:
        status ^= flag          
    if status & STATUS_SKORSING and status & STATUS_AKTIF:
        status &= ~STATUS_AKTIF
        print("Catatan: atlet yang diskors otomatis tidak aktif.")

    data_atlet[index] = atlet[:STATUS] + (status,)
    catat_operasi()
    print(f"\nSebelum : {sebelum:04b} -> {nama_status(sebelum)}")
    print(f"Sesudah : {status:04b} -> {nama_status(status)}")
    print("Layak bertanding:", "YA" if layak_bertanding(status) else "TIDAK")

# LINEAR SEARCH  -> return indeks, atau -1 jika tidak ditemukan

def linear_search(daftar, kunci, mulai=0):
    kunci = kunci.lower()
    for i in range(mulai, len(daftar)):
        if kunci in daftar[i][NAMA].lower():
            return i
    return -1

def cari_data():
    print("\n========== CARI ATLET (LINEAR SEARCH) ==========")
    if len(data_atlet) == 0:
        print("Belum ada data atlet.")
        return
    kunci = input_teks("Nama yang dicari")

    hasil = []
    posisi = linear_search(data_atlet, kunci)
    while posisi != -1:  # cari semua yang cocok
        hasil.append(data_atlet[posisi])
        posisi = linear_search(data_atlet, kunci, posisi + 1)

    if DEBUG:
        print(f"[DEBUG] kunci='{kunci}', jumlah cocok={len(hasil)}")
    if len(hasil) == 0:
        print(f"Atlet dengan nama '{kunci}' tidak ditemukan.")
    else:
        tampilkan_data(hasil)

# SORTING (in-place: list asli langsung berubah, seperti array pada fungsi)

def bubble_sort(daftar, kolom, naik=True):
    """Bubble sort + flag swapped (berhenti lebih awal jika sudah terurut)."""
    n = len(daftar)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            kiri, kanan = daftar[j][kolom], daftar[j + 1][kolom]
            if isinstance(kiri, str):
                kiri, kanan = kiri.lower(), kanan.lower()
            tukar = kiri > kanan if naik else kiri < kanan
            if tukar:
                daftar[j], daftar[j + 1] = daftar[j + 1], daftar[j]
                swapped = True
        if DEBUG:
            print(f"[DEBUG] pass {i + 1}, swapped={swapped}")
        if not swapped:
            break

def selection_sort(daftar, kolom, naik=True):
    n = len(daftar)
    for i in range(n - 1):
        idx = i
        for j in range(i + 1, n):
            a, b = daftar[j][kolom], daftar[idx][kolom]
            if isinstance(a, str):
                a, b = a.lower(), b.lower()
            if (a < b) if naik else (a > b):
                idx = j
        if DEBUG:
            print(f"[DEBUG] putaran {i + 1}, indeks terpilih={idx}")
        daftar[i], daftar[idx] = daftar[idx], daftar[i]


def urutkan_data():
    print("\n========== URUTKAN DATA ATLET ==========")
    if len(data_atlet) < 2:
        print("Minimal 2 data atlet untuk diurutkan.")
        return

    print("Urutkan berdasarkan: 1. Nama  2. Umur  3. Berat Badan")
    kolom = {"1": NAMA, "2": UMUR, "3": BERAT}
    while True:
        p = input("Pilih (1-3): ").strip()
        if p in kolom:
            break
        print("Pilihan tidak valid.")

    while True:
        arah = input("Urutan (A=Naik / D=Turun): ").strip().upper()
        if arah in ("A", "D"):
            break
        print("Masukkan A atau D.")

    while True:
        algo = input("Algoritma (1=Bubble Sort, 2=Selection Sort): ").strip()
        if algo in ("1", "2"):
            break
        print("Pilihan tidak valid.")

    naik = (arah == "A")
    if algo == "1":
        bubble_sort(data_atlet, kolom[p], naik)
    else:
        selection_sort(data_atlet, kolom[p], naik)

    print("\nData berhasil diurutkan!")
    tampilkan_data(data_atlet)

# REKURSI & ARRAY 2D

def total_berat_rekursif(daftar, i=0):
    """Basis kasus: i sudah di luar data. Kasus rekursif: berat[i] + sisa.
    Saat DEBUG aktif, tiap pemanggilan (frame call stack) dicetak."""
    jejak = "  " * i
    if DEBUG:
        print(f"[STACK] {jejak}masuk  i={i} (kedalaman {i + 1})")
    if i >= len(daftar):                      
        if DEBUG:
            print(f"[STACK] {jejak}BASE CASE i={i} -> return 0")
        return 0
    sisa = total_berat_rekursif(daftar, i + 1) 
    hasil = daftar[i][BERAT] + sisa
    if DEBUG:
        print(f"[STACK] {jejak}keluar i={i} -> {daftar[i][BERAT]:.1f} + {sisa:.1f} = {hasil:.1f}")
    return hasil


def buat_matriks_rekap(daftar):
    """Matriks 2D: baris = jenis kelamin (L, P), kolom = kelompok umur."""
    matriks = [[0] * 3 for _ in range(2)] 
    for a in daftar:
        baris = 0 if a[JK] == "L" else 1
        if a[UMUR] <= 17:
            kolom = 0
        elif a[UMUR] <= 25:
            kolom = 1
        else:
            kolom = 2
        matriks[baris][kolom] += 1
    return matriks


def tampilkan_statistik():
    print("\n========== STATISTIK ATLET ==========")
    if len(data_atlet) == 0:
        print("Belum ada data atlet.")
        return

    jumlah = len(data_atlet)
    total = total_berat_rekursif(data_atlet)
    total_akurat = math.fsum(a[BERAT] for a in data_atlet) 
    rata = total / jumlah                      
    total_desimal = sum(Decimal(str(a[BERAT])) for a in data_atlet) 

    terberat = terringan = data_atlet[0]      
    if DEBUG:
        print(f"[DEBUG] awal : terberat is terringan -> {terberat is terringan}")
    for a in data_atlet[1:]:
        if a[BERAT] > terberat[BERAT]:
            terberat = a
        if a[BERAT] < terringan[BERAT]:
            terringan = a

    if DEBUG:
        print(f"[DEBUG] akhir: terberat is terringan -> {terberat is terringan}")
        print(f"[DEBUG] casting implisit : jumlah={type(jumlah).__name__}, total={type(total).__name__} -> rata={type(rata).__name__}")
        print(f"[DEBUG] casting eksplisit: int(rata)={int(rata)}, float(jumlah)={float(jumlah)}")

    seberat_terberat = 0
    layak = juara = 0
    for a in data_atlet:
        if math.isclose(a[BERAT], terberat[BERAT], abs_tol=1e-9):
            seberat_terberat += 1
        if layak_bertanding(a[STATUS]):
            layak += 1
        if a[STATUS] & STATUS_JUARA:
            juara += 1

    print(f"Jumlah atlet     : {jumlah}")
    print(f"Total berat      : {total:.1f} kg")
    print(f"Total (Decimal)  : {total_desimal} kg")
    print(f"Selisih presisi  : {abs(total - total_akurat):.2e} (rekursi vs math.fsum)")
    print(f"Rata-rata berat  : {round(rata, 2):.2f} kg")
    print(f"Atlet terberat   : {terberat[NAMA]} ({terberat[BERAT]:.1f} kg), "
        f"{seberat_terberat} atlet dengan berat sama")
    print(f"Atlet teringan   : {terringan[NAMA]} ({terringan[BERAT]:.1f} kg)")
    print(f"Layak bertanding : {layak} atlet")
    print(f"Berstatus JUARA  : {juara} atlet")
    print(f"Total operasi    : {total_operasi} (tambah/ubah/hapus/status)")

    print("\nRekap Jenis Kelamin x Kelompok Umur")
    print(f"{'':<6}{'<=17':>7}{'18-25':>8}{'>25':>7}{'Total':>8}")
    matriks = buat_matriks_rekap(data_atlet)
    label = ["L", "P"]
    for i in range(len(matriks)):            
        total_baris = 0
        print(f"{label[i]:<6}", end="")
        for j in range(len(matriks[i])):
            print(f"{matriks[i][j]:>{(7, 8, 7)[j]}}", end="")
            total_baris += matriks[i][j]
        print(f"{total_baris:>8}")

# MENU UTAMA

def tampilkan_menu():
    print("\n==================================================")
    print("   SISTEM PENDATAAN ATLET JUDO FROM PAIJAH  ")
    print("==================================================")
    print(" 1. Tambah Data Atlet")
    print(" 2. Lihat Seluruh Data")
    print(" 3. Ubah Data Atlet")
    print(" 4. Hapus Data Atlet")
    print(" 5. Cari Atlet")
    print(" 6. Urutkan Data")
    print(" 7. Statistik & Rekap")
    print(" 8. Kelola Status Atlet")
    print(" 9. Keluar")
    print("========================================")

def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-9): ").strip()

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            tampilkan_data(data_atlet)
        elif pilihan == "3":
            ubah_data()
        elif pilihan == "4":
            hapus_data()
        elif pilihan == "5":
            cari_data()
        elif pilihan == "6":
            urutkan_data()
        elif pilihan == "7":
            tampilkan_statistik()
        elif pilihan == "8":
            kelola_status()
        elif pilihan == "9":
            print("\nTerima kasih Sudah Menngunakan Program Paijah")
        else:
            print("\nPilihan tidak tersedia. Silakan pilih menu 1-9.")

        if pilihan == "9":   
            break

main()