# ARRAY 1 DIMENSI
nama_teman = []

# ARRAY 2 DIMENSI
data_teman = []

kapasitas = 100
kode_normal = 1
kode_kurus = 2 
kode_gemuk = 3

# ---------------------------
# FUNGSI INPUT DATA
# ---------------------------

def input_data():
    print("\n=== TAMBAH DATA TEMAN ====")

    if len(nama_teman) >= kapasitas:
        print("Kapasitas data sudah penuh!")
        return
    nama = input("Masukkan nama teman: ").strip()

    if nama == "":
        print("Nama tidak boleh kosong!")
        return

    try:
        tinggi = float(input("Masukkan tinggi badan (cm): "))
        berat = float(input("Masukkan berat badan (kg): "))

        if tinggi <= 0 or berat <= 0:
            print("Tinggi dan berat harus lebih dari 0!")
            return

        if tinggi > 300 or berat > 500:
            print("Data tinggi atau berat melebihi batas!")
            return

# MENGHITUNG BMI
        tinggi_meter = tinggi / 100
        bmi = berat / (tinggi_meter ** 2)
        bmi = round(bmi,2)

# PERCABANGAN STATUS
        if bmi < 18.5:
            status = "Kurus"
            kode = kode_normal

        elif bmi < 25:
            status = "Normal"
            kode = kode_normal

        else:
            status = "Gemuk"
            kode = kode_gemuk

# MANIPULASI STRING / CHAR ARRAY
        karakter_nama = list(nama)

# MENYIMPAN DATA
        nama_teman.append(karakter_nama)

        data_teman.append([
            tinggi,
            berat,
            status,
            bmi,
            kode
        ])

        print("\nData berhasil ditambahkan!")
        print("Nama:", "".join(karakter_nama))
        print("BMI:", bmi)
        print("status:", status)

    except ValueError:
        print("Input harus berupa angka!")

# --------------------------
# FUNGSI MENAMPILKAN DATA
# --------------------------

def tampil_data():

    print("\n" + "=" * 75)
    print("                   DATA TINGGI DAN BERAT BADAN TEMAN")
    print("=" * 75)

    if len(nama_teman) == 0:
        print("Belum ada data!")
        return

    print(
        f"{'No':<5}"
        f"{'Nama':<20}"
        f"{'Tinggi':<12}"
        f"{'Berat':<12}"
        f"{'BMI':<10}"
        F"{'Status':<12}"
    )

    print("-" * 75)

# PERULANGAN FOR
    for i in range(len(nama_teman)):

        nama = "".join(nama_teman[i])

        print(
            f"{i+1:<5}"
            f"{nama:<20}"
            f"{data_teman[i][0]:<12.2f}"
            f"{data_teman[i][1]:<12.2f}"
            f"{data_teman[i][3]:<10.2f}"
            f"{data_teman[i][2]:<12}"
        )
    print("=" * 75)

# ---------------------------------
# FUNGSI PENCARIAN LINEAR SEARCH
# ---------------------------------

def cari_data():

    print("\n=== PENCARIAN DATA TEMAN ===")

    if len(nama_teman) == 0:
        print("Data masih kosong!")
        return

    cari = input("Masukkan nama yang dicari: ").strip().lower()

    ditemukan = False

# LINEAR SEARCH
    for i in range(len(nama_teman)):

        nama = "".join(nama_teman[i]).lower()

        if nama == cari:

            print("\nData ditemukan!")
            print("Nama   :", "".join(nama_teman[i]))
            print("Tinggi :", data_teman[i][0], "cm")
            print("Berat  :", data_teman[i][1], "kg")
            print("BMI    :", data_teman[i][3])
            print("Status :", data_teman[i][2])

            ditemukan = True
            break

    if not ditemukan:
        print("Data tidak ditemukan!")


# --------------------------------------
# BUBBLE SORT BERDASARKAN TINGGI BADAN
# --------------------------------------

def bubble_sort():

    n = len(nama_teman)

    if n == 0:
        print("Belum ada data!")
        return

    # PERULANGAN BERSARANG
    for i in range(n - 1):

        for j in range(n - i - 1):

            if data_teman[j][0] > data_teman[j + 1][0]:

                # MENUKAR DATA
                data_teman[j], data_teman[j + 1] = (
                    data_teman[j + 1],
                    data_teman[j]
                )

                nama_teman[j], nama_teman[j + 1] = (
                    nama_teman[j + 1],
                    nama_teman[j]
                )

    print("Data berhasil diurutkan berdasarkan tinggi badan!")


# -----------------------------------------
# SELECTION SORT BERDASARKAN BERAT BADAN
# ------------------------------------------

def selection_sort():

    n = len(data_teman)

    if n == 0:
        print("Belum ada data!")
        return

    for i in range(n):

        indeks_minimum = i

        for j in range(i + 1, n):

            if data_teman[j][1] < data_teman[indeks_minimum][1]:
                indeks_minimum = j

# MENUKAR DATA
        data_teman[i], data_teman[indeks_minimum] = (
            data_teman[indeks_minimum],
            data_teman[i]
        )

        nama_teman[i], nama_teman[indeks_minimum] = (
            nama_teman[indeks_minimum],
            nama_teman[i]
        )

    print("Data berhasil diurutkan berdasarkan berat badan!")


# ------------------------------
# FUNGSI REKURSIF
# MENGHITUNG TOTAL BERAT BADAN
# -------------------------------

def total_berat(n):

# BASE CASE
    if n == 0:
        return 0.0

# RECURSIVE CASE
    return data_teman[n - 1][1] + total_berat(n - 1)


# -------------------------------------------
# FUNGSI MENGHITUNG RATA-RATA BERAT BADAN
# -------------------------------------------

def rata_rata():

    jumlah = len(data_teman)

    if jumlah == 0:
        print("Belum ada data!")
        return

    total = total_berat(jumlah)

    rata = total / jumlah

    print("\n=== STATISTIK BERAT BADAN ===")
    print("Jumlah teman :", jumlah)
    print("Total berat  :", round(total, 2), "kg")
    print("Rata-rata    :", round(rata, 2), "kg")


# ----------------------------------------
# FUNGSI PENGECEKAN KODE STATUS (BITWISE)
# ----------------------------------------

def cek_kode_status():

    print("\n=== PENGECEKAN KODE STATUS ===")

    if len(data_teman) == 0:
        print("Belum ada data!")
        return

    for i in range(len(data_teman)):

        kode = data_teman[i][4]

        if kode & kode_normal:
            hasil = "NORMAL"

        elif kode & kode_kurus:
            hasil = "KURUS"

        elif kode & kode_gemuk:
            hasil = "GEMUK"

        else:
            hasil = "TIDAK DIKETAHUI"

        print("".join(nama_teman[i]), ":", hasil)

# -----------------------
# FUNGSI MENU UTAMA
# -----------------------

def menu():

    pilihan = ""

# PERULANGAN WHILE
    while pilihan != "9":

        print("\n====================================")
        print(" PROGRAM PENDATAAN TEMAN")
        print(" TINGGI DAN BERAT BADAN")
        print("====================================")

        print("1. Tambah Data Teman")
        print("2. Tampilkan Semua Data")
        print("3. Cari Data Teman")
        print("4. Urutkan Tinggi (Bubble Sort)")
        print("5. Urutkan Berat (Selection Sort)")
        print("6. Hitung Rata-rata Berat (Rekursif)")
        print("7. Cek Kode Status (Bitwise)")
        print("8. keluar")

        pilihan = input("Masukkan pilihan: ")

# PERCABANGAN
        if pilihan == "1":
            input_data()

        elif pilihan == "2":
            tampil_data()

        elif pilihan == "3":
            cari_data()

        elif pilihan == "4":
            bubble_sort()
            tampil_data()

        elif pilihan == "5":
            selection_sort()
            tampil_data()

        elif pilihan == "6":
            rata_rata()

        elif pilihan == "7":
            cek_kode_status()

        elif pilihan == "8":
            print("Terima kasih telah menggunakan program!")

        else:
            print("Pilihan tidak valid!")


# -------------------
# PROGRAM UTAMA
# -------------------

if __name__ == "__main__":
    menu()

        
