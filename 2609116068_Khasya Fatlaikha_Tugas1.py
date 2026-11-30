#Program Nilai Mahasiswa

BATAS_LULUS = 65
EPSILON = 0.000001             # toleransi float
DEBUG = False

# matriks 2D, tiap baris: [nama, tugas, kuis, uts, flag]
# flag: 1 = Hadir, 2 = Tugas, 4 = UTS
mahasiswa = [
    ["Lara", 80, 78, 82, 0b111],
    ["Eva", 50, 60, 55, 0b011],
    ["Meylee", 90, 88, 92, 0b101],
]


def minta_nilai(pesan):
    while True:
        teks = input(pesan)
        if not teks.isdigit():
            print("Harus angka bulat!")
        elif int(teks) > 2147483647:
            print("Melebihi batas!")
        elif int(teks) > 100:
            print("Maksimal 100!")
        else:
            return int(teks)

def hitung_rata(m):
    return (m[1] + m[2] + m[3]) / 3 

def tambah_data():
    while True:
        huruf = list(input("Masukkan Nama: ").strip())
        if len(huruf) > 0:
            break
    huruf[0] = huruf[0].upper()
    nama = "".join(huruf)

    tugas = minta_nilai("Nilai Tugas: ")
    kuis = minta_nilai("Nilai Kuis: ")
    uts = minta_nilai("Nilai UTS: ")

    flag = 0
    if input("Hadir? (y/n): ") == "y":
        flag = flag | 1
    if input("Tugas dikumpulkan? (y/n): ") == "y":
        flag = flag | 2
    if input("Ikut UTS? (y/n): ") == "y":
        flag = flag | 4

    mahasiswa.append([nama, tugas, kuis, uts, flag])
    print("Data berhasil ditambahkan!")

def tampilkan_data():
    if len(mahasiswa) == 0:
        print("Tidak ada data mahasiswa.")
        return
    print(f"\n{'No':<4}{'Nama':<10}{'Tugas':>7}{'Kuis':>7}{'UTS':>7}{'Rata':>7}{'Hadir':>8}{'Kumpul':>8}{'IkutUTS':>9}")
    for i in range(len(mahasiswa)):
        m = mahasiswa[i]
        hadir = "Tidak"
        kumpul = "Tidak"
        ikut = "Tidak"
        if m[4] & 1:
            hadir = "Ya"
        if m[4] & 2:
            kumpul = "Ya"
        if m[4] & 4:
            ikut = "Ya"
        print(f"{i + 1:<4}{m[0]:<10}{m[1]:>7}{m[2]:>7}{m[3]:>7}{hitung_rata(m):>7.1f}{hadir:>8}{kumpul:>8}{ikut:>9}")

def cari_data(kunci):
    for i in range(len(mahasiswa)):
        if kunci.lower() in mahasiswa[i][0].lower():
            return i
    return -1

def jumlah_rekursif(angka, i):
    spasi = "  " * i
    print(f"{spasi}masuk [{i}]")
    if i == len(angka): 
        print(f"{spasi}base case: 0")
        return 0
    hasil = angka[i] + jumlah_rekursif(angka, i + 1)
    print(f"{spasi}keluar [{i}]: {hasil}")
    return hasil

def pencarian():
    hasil = cari_data(input("Masukkan nama yang dicari: "))
    if hasil == -1:
        print("Data mahasiswa tidak ditemukan.")
        return
    m = mahasiswa[hasil]
    
    layak = (m[4] & 0b111) == 0b111 and hitung_rata(m) >= BATAS_LULUS - EPSILON
    print("Nama:", m[0])
    print("Layak lulus:", layak)
    print("Total nilai:", jumlah_rekursif(m[1:4], 0))

def nilai_tertinggi():
    n = len(mahasiswa)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if hitung_rata(mahasiswa[j]) < hitung_rata(mahasiswa[j + 1]):
                mahasiswa[j], mahasiswa[j + 1] = mahasiswa[j + 1], mahasiswa[j]
    print("Data berhasil diurutkan.")
    tampilkan_data()

def nilai_terendah():
    n = len(mahasiswa)
    for i in range(n - 1):
        kecil = i
        for j in range(i + 1, n):
            if hitung_rata(mahasiswa[j]) < hitung_rata(mahasiswa[kecil]):
                kecil = j
        mahasiswa[i], mahasiswa[kecil] = mahasiswa[kecil], mahasiswa[i]
    print("Data berhasil diurutkan.")
    tampilkan_data()

def menu():
    label = "MENU" 
    while label != "KELUAR":
        if DEBUG:
            print("[DEBUG] label =", label, "| jumlah data =", len(mahasiswa))

        if label == "MENU":
            print(f"\n=== SISTEM PENGELOLAAN NILAI (data: {len(mahasiswa)}) ===")
            print("1. Tambah Data Mahasiswa")
            print("2. Tampilkan Data Mahasiswa")
            print("3. Cari Data Mahasiswa")
            print("4. Nilai Tertinggi")
            print("5. Nilai Terendah")
            print("6. Keluar")
            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                label = "TAMBAH"
            elif pilihan == "2":
                tampilkan_data()
            elif pilihan == "3":
                pencarian()
            elif pilihan == "4":
                nilai_tertinggi()
            elif pilihan == "5":
                nilai_terendah()
            elif pilihan == "6":
                print("Program selesai.")
                label = "KELUAR"
            else:
                print("Pilihan tidak valid.")

        elif label == "TAMBAH":
            tambah_data()
            label = "MENU"


menu()