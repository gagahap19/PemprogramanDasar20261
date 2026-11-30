import os
DEBUG_MODE = True

nama_siswa = ["farid", "adnan", "ihsan"]

nilai_siswa = [
    [90, 87, 99],
    [100, 98, 95],
    [80, 85, 90]
]

def clear_screen() :
    if os.name == "nt" :
        os.system("cls")
    else :
        os.system("clear")

def jeda() :
    input("Tekan Enter untuk melanjutkan...")
    clear_screen()

def hitung_total_rekursif(nilai, indeks) :
    if indeks < 0:
        return 0
    return nilai[indeks] + hitung_total_rekursif(nilai, indeks - 1)

def hitung_rata_rata(nilai) :
    total = hitung_total_rekursif(nilai, len(nilai) - 1)
    rata_rata = total / len(nilai)
    return rata_rata

def tentukan_predikat (rata_rata) :
    if rata_rata >= 85:
        return "A"
    elif rata_rata >= 70:
        return "B"
    elif rata_rata >= 60:
        return "C"
    else:
        return "D"

def tampilkan_semua_data (daftar_nama, nilai) :
    print ("=== Daftar Siswa ===")
    for i in range (len(daftar_nama)) :
        rata_rata = hitung_rata_rata(nilai[i])
        predikat = tentukan_predikat(rata_rata)
        print(f"Nama: {daftar_nama[i]}")
        print(f"Nilai PTI: {nilai[i][0]}")
        print(f"Nilai KSI: {nilai[i][1]}")
        print(f"Nilai DP: {nilai[i][2]}")
        print(f"Rata-rata: {rata_rata:.2f}")
        print(f"Predikat: {predikat}")


def tambah_data (daftar_nama, nilai) :
    nama_baru = input("Masukkan nama siswa baru: ")

    try :
        PTI = int(input("Masukkan nilai PTI: "))
        KSI = int(input("Masukkan nilai KSI: "))
        DP = int(input("Masukkan nilai DP: "))
    except ValueError :
        print("Input nilai harus berupa angka. Data tidak ditambahkan.")
        return

    daftar_nama.append(nama_baru)
    nilai.append([PTI, KSI, DP])
    print ("data siswa berhassil ditambahkan.")

def cari_siswa (daftar_nama, nilai) :
    print ("=== Cari Siswa ===")
    keyword = input("Masukkan nama siswa yang dicari: ")
    ditemukan = False

    for i in range (len(daftar_nama)) :
        if daftar_nama[i].lower() == keyword.lower() :
            rata_rata = hitung_rata_rata(nilai[i])
            predikat = tentukan_predikat(rata_rata)
            print(f"Nama: {daftar_nama[i]}")
            print(f"Nilai PTI: {nilai[i][0]}")
            print(f"Nilai KSI: {nilai[i][1]}")
            print(f"Nilai DP: {nilai[i][2]}")
            print(f"Rata-rata: {rata_rata:.2f}")
            print(f"Predikat: {predikat}")
            ditemukan = True
            break

    if not ditemukan:
        print("Siswa tidak ditemukan.")

def urutkan_peringkat (daftar_nama, nilai) :
    jumlah = len(daftar_nama)
    for i in range (jumlah -1) :
        for j in range(jumlah - i - 1):
            rata_sekarang = hitung_rata_rata(nilai[j])
            rata_berikutnya = hitung_rata_rata(nilai[j + 1])

            if rata_sekarang < rata_berikutnya:
                daftar_nama[j], daftar_nama[j + 1] = daftar_nama[j + 1], daftar_nama[j]
                nilai[j], nilai[j + 1] = nilai[j + 1], nilai[j]

    print ("daftar peringkat dari yang tertinggi :")
    tampilkan_semua_data(daftar_nama, nilai)

def main():
    clear_screen ()
    while True :
        if DEBUG_MODE:
            print("=== DEBUG MODE ===")
            print("Daftar Nama Siswa:", nama_siswa)
            print("Daftar Nilai Siswa:", nilai_siswa)
            print("==================")

        print("=== Menu ===")
        print ("1. Tampilkan Semua data Siswa")
        print ("2. Tambah Data Siswa")
        print ("3. Cari Data Siswa")
        print ("4. Urutkan Peringkat Siswa")
        print ("5. Keluar")

        pilihan = input("Masukkan pilihan (1-5): ")
        if pilihan == "1" :
            tampilkan_semua_data(nama_siswa, nilai_siswa)
        elif pilihan == "2" :
            tambah_data(nama_siswa, nilai_siswa)
        elif pilihan == "3" :
            cari_siswa(nama_siswa, nilai_siswa)
        elif pilihan == "4" :
            urutkan_peringkat(nama_siswa, nilai_siswa)
        elif pilihan == "5" :
            print("Terima kasih!")
            break
        else :
            print("Pilihan tidak valid. Silakan masukkan angka 1-5.")
            continue

        jeda()

if __name__ == "__main__":
    main()