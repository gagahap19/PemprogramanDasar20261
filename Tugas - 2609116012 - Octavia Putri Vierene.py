nama = []
nilai = []
matriks_mahasiswa = []

# 1. tambah data
def tambah_data():
    input_nama = input("masukkan nama: ")

    while True:
        try:
            tugas = int(input("masukkan nilai tugas: "))
            uas = float(input("masukkan nilai uas: "))

            if not (0 <= tugas <= 255 and 0 <= uas <= 255):
                print("error: nilai melebihi kapasitas maksimal!")
                continue
            if not (0 <= tugas <= 100 and 0 <= uas <= 100):
                print("error: nilai harus di antara 0 sampai 100!")
                continue
            rata_individu = (tugas + uas) / 2
            if abs(rata_individu - 70.0) < 1e-9:
                rata_individu = 70.0

            flag_status = 0
            if rata_individu >= 70.0 and uas >= 60.0:
                flag_status |= 1
            if (int(rata_individu) & 1) == 0:
                flag_status |= 2
            break
        except ValueError:
            print("error: nilai harus berupa angka!")

    nama.append(input_nama)
    nilai.append(rata_individu)
    matriks_mahasiswa.append([input_nama, tugas, uas, rata_individu, flag_status])
    print(f"data '{input_nama}' berhasil ditambahkan!")

# 2. tampil data
def tampil_data():
    if len(matriks_mahasiswa) == 0:
        print("belum ada data.")
        return

    print("\n" + "=" * 71)
    print(f"| {'no':<3} | {'nama mahasiswa':<18} | {'tugas':>5} | {'uas':>5} | {'rata2':>6} | {'status':<16} |")
    print("-" * 71)

    for i in range(len(matriks_mahasiswa)):
        baris = matriks_mahasiswa[i]
        flag = baris[4]
        ket_lulus = "lulus" if (flag & 1) else "remedial"
        ket_genap = "genap" if (flag & 2) else "ganjil"
        status_teks = f"{ket_lulus}/{ket_genap}"
        kolom_rapi = []
        for j in range(len(baris)):
            if j == 0:
                kolom_rapi.append(f"{baris[j]:<18}")
            elif j == 1:
                kolom_rapi.append(f"{baris[j]:>5}")
            elif j == 2:
                kolom_rapi.append(f"{baris[j]:>5.1f}")
            elif j == 3:
                kolom_rapi.append(f"{baris[j]:>6.2f}")
            elif j == 4:
                kolom_rapi.append(f"{status_teks:<16}")

        print(f"| {i + 1:<3} | " + " | ".join(kolom_rapi) + " |")
    print("=" * 71)

# 3. pencarian
def cari_data(target_nama):
    for i in range(len(nama)):
        if nama[i].lower() == target_nama.lower():
            return i
    return -1

# 4. pengurutan
def bubble_sort():
    jumlah = len(nilai)
    if jumlah < 2:
        print("data belum cukup untuk diurutkan.")
        return

    for i in range(jumlah - 1):
        swapped = False
        for j in range(jumlah - i - 1):
            if nilai[j] > nilai[j + 1]:
                nilai[j], nilai[j + 1] = nilai[j + 1], nilai[j]
                nama[j], nama[j + 1] = nama[j + 1], nama[j]
                matriks_mahasiswa[j], matriks_mahasiswa[j + 1] = matriks_mahasiswa[j + 1], matriks_mahasiswa[j]
                swapped = True
        if not swapped:
            break
    print("data berhasil diurutkan dari nilai terendah!")
    tampil_data()

def selection_sort():
    jumlah = len(nilai)
    if jumlah < 2:
        print("data belum cukup untuk diurutkan.")
        return

    for i in range(jumlah - 1):
        max_idx = i
        for j in range(i + 1, jumlah):
            if nilai[j] > nilai[max_idx]:
                max_idx = j
        nilai[i], nilai[max_idx] = nilai[max_idx], nilai[i]
        nama[i], nama[max_idx] = nama[max_idx], nama[i]
        matriks_mahasiswa[i], matriks_mahasiswa[max_idx] = matriks_mahasiswa[max_idx], matriks_mahasiswa[i]
    print("data berhasil diurutkan dari nilai tertinggi!")
    tampil_data()

# 5. rekursif
def total_nilai(index):
    if index == len(nilai):
        return 0.0
    return nilai[index] + total_nilai(index + 1)

# 6. rata-rata
def rata_rata():
    if len(nilai) == 0:
        print("belum ada data.")
    else:
        total = total_nilai(0)
        rata = total / len(nilai)
        print(f"total nilai: {total:.2f} | rata-rata kelas: {rata:.2f}")

# 7. menu utama
def menu():
    while True:
        print("\n=== pengelolaan nilai mahasiswa ===")
        print("1. tambah data")
        print("2. tampilkan matriks nilai")
        print("3. cari mahasiswa")
        print("4. urutkan nilai terendah")
        print("5. urutkan nilai tertinggi")
        print("6. hitung rata-rata")
        print("7. keluar")
        pilih = input("pilih menu: ")
        if pilih == "1":
            tambah_data()
        elif pilih == "2":
            tampil_data()
        elif pilih == "3":
            kata_kunci = input("masukkan nama yang dicari: ")
            hasil_idx = cari_data(kata_kunci)
            if hasil_idx != -1:
                print(f"nama ditemukan: {nama[hasil_idx]} | nilai: {nilai[hasil_idx]:.2f}")
            else:
                print("data tidak ditemukan.")
        elif pilih == "4":
            bubble_sort()
        elif pilih == "5":
            selection_sort()
        elif pilih == "6":
            rata_rata()
        elif pilih == "7":
            print("program selesai.")
            break
        else:
            print("pilihan tidak valid!")
menu()

