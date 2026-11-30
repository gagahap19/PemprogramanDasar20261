from prettytable import PrettyTable

# ==========================================
# STUDENT DAILY HABIT TRACKER
# ==========================================

# ARRAY 1 DIMENSI
hari = [
    "Senin", "Selasa", "Rabu", "Kamis",
    "Jumat", "Sabtu", "Minggu"
]

habit = ["Belajar", "Tidur", "Stres", "Mood"]

# KODE STATUS BITWISE
HADIR = 1
TUGAS = 2
PRIORITAS = 4

# MATRIKS 2 DIMENSI
# Kolom: Belajar, Tidur, Stres, Mood
data = []
status = []

# ==========================================
# FUNGSI INPUT ANGKA
# ==========================================

def input_angka(pesan, minimum, maksimum):

    while True:
        try:
            angka = int(input(pesan))

            if minimum <= angka <= maksimum:
                return angka

            print(f"Masukkan angka {minimum}-{maksimum}!")

        except ValueError:
            print("Input harus berupa angka!")

# ==========================================
# MANIPULASI STRING
# ==========================================

def rapikan_string(teks):

    teks = teks.strip()
    teks = teks.lower()
    teks = teks.title()

    return teks

# ==========================================
# INPUT DATA HARIAN
# ==========================================

def input_data():

    global data, status

    data = []
    status = []

    print("\n===== INPUT DATA HARIAN =====")

    for i in range(7):

        print(f"\nHari: {hari[i]}")

        belajar = input_angka("Jam belajar (0-24): ", 0, 24)
        tidur = input_angka("Jam tidur (0-24): ", 0, 24)
        stres = input_angka("Tingkat stres (1-10): ", 1, 10)
        mood = input_angka("Skor mood (1-10): ", 1, 10)

        # Menyimpan ke matriks
        data.append([belajar, tidur, stres, mood])

        print("\nStatus Kehadiran")
        print("1. Hadir")
        print("0. Tidak hadir")
        hadir = input_angka("Pilih: ", 0, 1)

        print("\nStatus Tugas")
        print("1. Selesai")
        print("0. Belum selesai")
        tugas = input_angka("Pilih: ", 0, 1)

        print("\nPrioritas")
        print("1. Tinggi")
        print("0. Biasa")
        prioritas = input_angka("Pilih: ", 0, 1)

        # BITWISE OR
        kode = 0

        if hadir == 1:
            kode = kode | HADIR

        if tugas == 1:
            kode = kode | TUGAS

        if prioritas == 1:
            kode = kode | PRIORITAS

        status.append(kode)

    print("\nData berhasil disimpan!")

# ==========================================
# FUNGSI MEMBUAT TABEL REKAP
# ==========================================

def tampil_data():

    if len(data) == 0:
        print("\nBelum ada data!")
        return

    tabel = PrettyTable()

    tabel.title = "REKAP DATA HARIAN MAHASISWA"

    tabel.field_names = [
        "Hari",
        "Belajar",
        "Tidur",
        "Stres",
        "Mood",
        "Kehadiran",
        "Tugas",
        "Prioritas"
    ]

    # NESTED LOOP
    for i in range(len(data)):

        nilai = []

        for j in range(len(data[i])):
            nilai.append(data[i][j])

        hadir = "Hadir" if status[i] & HADIR else "Absen"
        tugas = "Selesai" if status[i] & TUGAS else "Belum"
        prioritas = "Tinggi" if status[i] & PRIORITAS else "Biasa"

        tabel.add_row([
            hari[i],
            nilai[0],
            nilai[1],
            nilai[2],
            nilai[3],
            hadir,
            tugas,
            prioritas
        ])

    tabel.align = "c"
    print(tabel)

# ==========================================
# LINEAR SEARCH
# ==========================================

def cari_data():

    if len(data) == 0:
        print("\nBelum ada data!")
        return

    nama = input("\nMasukkan nama hari: ")
    nama = rapikan_string(nama)

    ditemukan = -1

    for i in range(len(hari)):

        if nama == hari[i]:
            ditemukan = i
            break

    if ditemukan != -1:

        tabel = PrettyTable()

        tabel.title = "HASIL PENCARIAN DATA"

        tabel.field_names = [
            "Hari", "Belajar", "Tidur",
            "Stres", "Mood", "Kehadiran",
            "Tugas", "Prioritas"
        ]

        i = ditemukan

        hadir = "Hadir" if status[i] & HADIR else "Absen"
        tugas = "Selesai" if status[i] & TUGAS else "Belum"
        prioritas = "Tinggi" if status[i] & PRIORITAS else "Biasa"

        tabel.add_row([
            hari[i],
            data[i][0],
            data[i][1],
            data[i][2],
            data[i][3],
            hadir,
            tugas,
            prioritas
        ])

        tabel.align = "c"
        print(tabel)

    else:
        print("\nData tidak ditemukan!")

# ==========================================
# BUBBLE SORT
# Mengurutkan jam belajar terbesar
# ==========================================

def bubble_sort():

    if len(data) == 0:
        print("\nBelum ada data!")
        return

    urutan = []

    for i in range(len(data)):
        urutan.append(i)

    for i in range(len(urutan) - 1):

        for j in range(len(urutan) - i - 1):

            if data[urutan[j]][0] < data[urutan[j + 1]][0]:

                urutan[j], urutan[j + 1] = (
                    urutan[j + 1], urutan[j]
                )

    tabel = PrettyTable()

    tabel.title = "URUTAN JAM BELAJAR TERBANYAK"
    tabel.field_names = ["Peringkat", "Hari", "Jam Belajar"]

    for i in range(len(urutan)):

        indeks = urutan[i]

        tabel.add_row([
            i + 1,
            hari[indeks],
            str(data[indeks][0]) + " jam"
        ])

    tabel.align = "c"
    print(tabel)

# ==========================================
# SELECTION SORT
# Mengurutkan skor mood terbesar
# ==========================================

def selection_sort():

    if len(data) == 0:
        print("\nBelum ada data!")
        return

    urutan = []

    for i in range(len(data)):
        urutan.append(i)

    for i in range(len(urutan) - 1):

        posisi = i

        for j in range(i + 1, len(urutan)):

            if data[urutan[j]][3] > data[urutan[posisi]][3]:
                posisi = j

        urutan[i], urutan[posisi] = (
            urutan[posisi], urutan[i]
        )

    tabel = PrettyTable()

    tabel.title = "URUTAN SKOR MOOD TERTINGGI"
    tabel.field_names = ["Peringkat", "Hari", "Skor Mood"]

    for i in range(len(urutan)):

        indeks = urutan[i]

        tabel.add_row([
            i + 1,
            hari[indeks],
            data[indeks][3]
        ])

    tabel.align = "c"
    print(tabel)

# ==========================================
# FUNGSI REKURSIF
# Menghitung total jam belajar
# ==========================================

def total_belajar(indeks):

    # BASE CASE
    if indeks >= len(data):
        return 0

    # RECURSIVE CALL
    return data[indeks][0] + total_belajar(indeks + 1)

# ==========================================
# STATISTIK MINGGUAN
# ==========================================

def statistik():

    if len(data) == 0:
        print("\nBelum ada data!")
        return

    total_tidur = 0

    for i in range(len(data)):
        total_tidur += data[i][1]

    total = total_belajar(0)

    # TYPE CASTING
    rata_belajar = float(total) / len(data)
    rata_tidur = float(total_tidur) / len(data)

    tabel = PrettyTable()

    tabel.title = "STATISTIK MINGGUAN MAHASISWA"
    tabel.field_names = ["Keterangan", "Hasil"]

    tabel.add_row(["Total Jam Belajar", f"{total} jam"])
    tabel.add_row(["Total Jam Tidur", f"{total_tidur} jam"])
    tabel.add_row(["Rata-rata Belajar", f"{rata_belajar:.2f} jam"])
    tabel.add_row(["Rata-rata Tidur", f"{rata_tidur:.2f} jam"])

    tabel.align = "c"
    print(tabel)

# ==========================================
# CEK KAPASITAS DATA
# ==========================================

def cek_batas_data():

    kapasitas = 7
    jumlah = len(data)

    tabel = PrettyTable()

    tabel.title = "PENGECEKAN KAPASITAS DATA"
    tabel.field_names = ["Keterangan", "Jumlah"]

    tabel.add_row(["Kapasitas Maksimum", kapasitas])
    tabel.add_row(["Data Tersimpan", jumlah])

    tabel.add_row([
        "Status",
        "Aman" if jumlah <= kapasitas else "Melebihi Batas"
    ])

    tabel.align = "c"
    print(tabel)

# ==========================================
# MENU UTAMA
# ==========================================

def menu():

    while True:

        print("\n")
        tabel = PrettyTable()

        tabel.title = "STUDENT DAILY HABIT TRACKER"
        tabel.field_names = ["Nomor", "Menu Program"]

        tabel.add_rows([
            [1, "Input Data Harian"],
            [2, "Tampilkan Rekap Data"],
            [3, "Cari Data Hari"],
            [4, "Urutkan Jam Belajar"],
            [5, "Urutkan Skor Mood"],
            [6, "Statistik Mingguan"],
            [7, "Cek Kapasitas Data"],
            [0, "Keluar"]
        ])

        tabel.align = "l"
        print(tabel)

        pilihan = input_angka("\nPilih menu: ", 0, 7)

        if pilihan == 1:
            input_data()

        elif pilihan == 2:
            tampil_data()

        elif pilihan == 3:
            cari_data()

        elif pilihan == 4:
            bubble_sort()

        elif pilihan == 5:
            selection_sort()

        elif pilihan == 6:
            statistik()

        elif pilihan == 7:
            cek_batas_data()

        elif pilihan == 0:
            print("\nTerima kasih telah menggunakan program!")
            break

# ==========================================
# PROGRAM UTAMA
# ==========================================

def main():

    print("\n======================================")
    print("  PROGRAM PENCATAT KEBIASAAN MAHASISWA")
    print("======================================")

    menu()

if __name__ == "__main__":
    main()
