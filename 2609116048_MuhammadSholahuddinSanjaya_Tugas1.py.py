import sys
import math

# =====================================================================
# KONSTANTA & BITWISE FLAGS (Pengkodean Status Laga)
# =====================================================================
BATAS_SKOR_MAKS = 100
FLAG_SELESAI    = 1 << 0  # Biner 001 (1) : Pertandingan sudah selesai
FLAG_BIG_MATCH  = 1 << 1  # Biner 010 (2) : Pertandingan besar / Derby
FLAG_LIVE_TV    = 1 << 2  # Biner 100 (4) : Disiarkan di TV


# =====================================================================
# 1. MANIPULASI CHAR ARRAY (Array 1D Karakter)
# =====================================================================
def buat_char_array(teks: str) -> list:
    """Mengubah string menjadi array 1D berisi karakter, contoh: ['P','e','r','s','i','b']"""
    return list(teks)


def baca_char_array(char_arr: list) -> str:
    """Menggabungkan kembali array karakter menjadi string utuh"""
    return "".join(char_arr)


def kapital_char_array(char_arr: list) -> None:
    """Manipulasi elemen char array: mengubah huruf pertama menjadi kapital"""
    if len(char_arr) > 0:
        char_arr[0] = char_arr[0].upper()


# =====================================================================
# 2. TAMPILAN MATRIKS 2D, BITWISE & TYPE CASTING
# =====================================================================
def tampilkan_jadwal(daftar_tim: list, matriks_jadwal: list) -> None:
    print("\n" + "=" * 78)
    print(f"{'JADWAL & HASIL PERTANDINGAN SEPAK BOLA':^78}")
    print("=" * 78)
    print(f"{'No':<4}{'Tim Kandang':<18}{'Skor':^9}{'Tim Tandang':<18}{'Status & Fitur (Bitwise)':<29}")
    print("-" * 78)

    total_gol_selesai = 0
    jumlah_laga_selesai = 0

    # Perulangan FOR untuk membaca setiap baris matriks 2D
    for i in range(len(matriks_jadwal)):
        # Nested loop (for di dalam for) untuk membaca kolom dalam satu baris jadwal
        baris = []
        for j in range(5):
            baris.append(matriks_jadwal[i][j])

        id_home, id_away, gol_h, gol_a, flag = baris[0], baris[1], baris[2], baris[3], baris[4]
        nama_home = baca_char_array(daftar_tim[id_home])
        nama_away = baca_char_array(daftar_tim[id_away])

        # Operasi Bitwise AND (&) untuk mengecek status laga
        if flag & FLAG_SELESAI:
            skor_teks = f"{gol_h} - {gol_a}"
            status_teks = "[SELESAI]"
            total_gol_selesai += (gol_h + gol_a)
            jumlah_laga_selesai += 1
        else:
            skor_teks = "vs"
            status_teks = "[JADWAL]"

        if flag & FLAG_BIG_MATCH:
            status_teks += " [BIG MATCH]"
        if flag & FLAG_LIVE_TV:
            status_teks += " [TV]"

        print(f"{i + 1:<4}{nama_home:<18}{skor_teks:^9}{nama_away:<18}{status_teks:<29}")

    print("=" * 78)

    # Type Casting Eksplisit & Implisit untuk rata-rata gol
    if jumlah_laga_selesai > 0:
        # float(...) adalah explicit casting; pembagian dengan int menghasilkan float (implicit)
        rata_gol = float(total_gol_selesai) / jumlah_laga_selesai
        print(f"Rata-rata gol per pertandingan selesai: {rata_gol:.2f} gol\n")


# =====================================================================
# 3. INPUT DATA, VALIDASI BATAS TIPE DATA & OPERATOR PRECEDENCE
# =====================================================================
def tambah_jadwal(daftar_tim: list, matriks_jadwal: list) -> None:
    print("\n--- DAFTAR TIM ---")
    for i in range(len(daftar_tim)):
        print(f"{i + 1}. {baca_char_array(daftar_tim[i])}")

    # Perulangan WHILE untuk validasi input tim
    while True:
        try:
            home = int(input("Pilih nomor Tim Kandang (1-4): ")) - 1
            away = int(input("Pilih nomor Tim Tandang (1-4): ")) - 1

            # Operasi logika (and, !=) dengan tanda kurung untuk operator precedence
            if (0 <= home < len(daftar_tim)) and (0 <= away < len(daftar_tim)) and (home != away):
                break
            print("[Error] Pilihan tim tidak valid atau tim sama!")
        except ValueError:
            print("[Error] Masukkan angka!")

    sudah_main = input("Apakah laga sudah selesai dimainkan? (y/n): ").strip().lower()
    gol_h, gol_a = 0, 0
    flag_baru = FLAG_LIVE_TV  # Default disiarkan di TV

    if sudah_main == "y":
        while True:
            try:
                gol_h = int(input(f"Gol {baca_char_array(daftar_tim[home])}: "))
                gol_a = int(input(f"Gol {baca_char_array(daftar_tim[away])}: "))

                # Pengecekan batas kapasitas tipe data primitif
                if (0 <= gol_h <= BATAS_SKOR_MAKS) and (gol_h < sys.maxsize) and (0 <= gol_a <= BATAS_SKOR_MAKS):
                    break
                print(f"[Error] Skor harus antara 0 sampai {BATAS_SKOR_MAKS}!")
            except ValueError:
                print("[Error] Skor harus berupa angka bulat!")

        # Bitwise OR (|=) untuk menggabungkan flag SELESAI
        flag_baru |= FLAG_SELESAI

        # Operator precedence: penjumlahan dievaluasi sebelum perbandingan >=
        if gol_h + gol_a >= 4:
            flag_baru |= FLAG_BIG_MATCH

    # Tambahkan baris baru ke matriks 2D
    matriks_jadwal.append([home, away, gol_h, gol_a, flag_baru])
    print("[Sukses] Jadwal pertandingan baru berhasil ditambahkan!")


# =====================================================================
# 4. LINEAR SEARCH, BUBBLE SORT & SELECTION SORT
# =====================================================================
def linear_search_tim(daftar_tim: list, target_char: list) -> int:
    """Mencari indeks tim secara berurutan (Linear Search). Mengembalikan -1 jika tidak ketemu."""
    target_str = baca_char_array(target_char).lower()
    for i in range(len(daftar_tim)):
        if baca_char_array(daftar_tim[i]).lower() == target_str:
            return i
    return -1


def bubble_sort_skor(matriks_jadwal: list) -> None:
    """Mengurutkan matriks jadwal berdasarkan total gol tertinggi (Bubble Sort)."""
    n = len(matriks_jadwal)
    for i in range(n - 1):
        for j in range(n - i - 1):
            total_kiri = matriks_jadwal[j][2] + matriks_jadwal[j][3]
            total_kanan = matriks_jadwal[j + 1][2] + matriks_jadwal[j + 1][3]
            if total_kiri < total_kanan:
                matriks_jadwal[j], matriks_jadwal[j + 1] = matriks_jadwal[j + 1], matriks_jadwal[j]


def selection_sort_tim(daftar_tim: list) -> list:
    """Mengurutkan salinan daftar nama tim A-Z (Selection Sort)."""
    hasil_urut = [tim.copy() for tim in daftar_tim]
    n = len(hasil_urut)
    for i in range(n - 1):
        idx_min = i
        for j in range(i + 1, n):
            if baca_char_array(hasil_urut[j]).lower() < baca_char_array(hasil_urut[idx_min]).lower():
                idx_min = j
        hasil_urut[i], hasil_urut[idx_min] = hasil_urut[idx_min], hasil_urut[i]
    return hasil_urut


# =====================================================================
# 5. FUNGSI REKURSIF & DEMONSTRASI CALL STACK
# =====================================================================
def hitung_total_gol_rekursif(matriks_jadwal: list, index: int, level: int = 1) -> int:
    """Menghitung total seluruh gol secara rekursif dan mencetak alur Call Stack."""
    print(f"  [PUSH Stack #{level}] Cek indeks={index} | Alamat memori lokal={hex(id(index))}")

    # BASE CASE: Berhenti jika indeks sudah kurang dari 0
    if index < 0:
        print("  --> Base Case tercapai! Mengembalikan 0.")
        return 0

    # RECURSIVE CASE: Gol laga saat ini + hasil rekursi indeks sebelumnya
    gol_laga = matriks_jadwal[index][2] + matriks_jadwal[index][3]
    hasil_sebelumnya = hitung_total_gol_rekursif(matriks_jadwal, index - 1, level + 1)
    total = gol_laga + hasil_sebelumnya

    print(f"  <-- [POP Stack #{level}] {gol_laga} + {hasil_sebelumnya} = {total}")
    return total


# =====================================================================
# 6. DEMONSTRASI PRESISI FLOAT, BATAS TIPE DATA & VARIABEL DINAMIS
# =====================================================================
def demo_tipe_dan_presisi() -> None:
    print("\n--- DEMO PRESISI FLOATING-POINT & VARIABEL DINAMIS ---")

    # 1. Batas kapasitas integer sistem
    print(f"1. Batas maksimum integer (sys.maxsize): {sys.maxsize}")

    # 2. Penanganan akurasi presisi floating-point
    angka_a = 0.1 + 0.2
    angka_b = 0.3
    print(f"2. Hasil 0.1 + 0.2 di komputer : {angka_a:.17f}")
    print(f"   Perbandingan biasa (==)     : {angka_a == angka_b}")
    print(f"   Perbandingan math.isclose() : {math.isclose(angka_a, angka_b)} (Akurat!)")

    # 3. Perilaku dinamis variabel selama eksekusi (berubah tipe & alamat memori)
    variabel = 10
    print(f"3. Variabel awal   : {variabel} | Tipe: {type(variabel).__name__} | Alamat: {hex(id(variabel))}")
    variabel = float(variabel) + 2.5
    print(f"   Variabel diubah : {variabel} | Tipe: {type(variabel).__name__} | Alamat: {hex(id(variabel))}")
    variabel = "Liga 1"
    print(f"   Variabel diubah : {variabel} | Tipe: {type(variabel).__name__} | Alamat: {hex(id(variabel))}")


# =====================================================================
# FUNGSI UTAMA (Simulasi DO-WHILE & Kontrol Alur Label/GOTO)
# =====================================================================
def main() -> None:
    # Array 1D berisi char array untuk nama tim
    daftar_tim = [
        buat_char_array("Borneo FC"),
        buat_char_array("Persib"),
        buat_char_array("Persija"),
        buat_char_array("Persebaya"),
    ]

    # Matriks 2D: [id_home, id_away, gol_home, gol_away, bitwise_flag]
    matriks_jadwal = [
        [0, 1, 2, 1, FLAG_SELESAI | FLAG_BIG_MATCH | FLAG_LIVE_TV],
        [2, 3, 3, 2, FLAG_SELESAI | FLAG_BIG_MATCH],
        [1, 2, 0, 0, FLAG_LIVE_TV],
        [3, 0, 0, 0, FLAG_LIVE_TV],
    ]

    label = "MENU_UTAMA"
    pilihan = -1

    # Simulasi perulangan DO-WHILE (dijalankan minimal 1x sebelum cek kondisi keluar)
    while True:
        # Kontrol alur berbasis label & goto terkendali
        if label == "ERROR_INPUT":
            print("\n[GOTO -> MENU_UTAMA] Input harus berupa angka! Mengulang menu...")
            label = "MENU_UTAMA"

        if label == "MENU_UTAMA":
            print("\n=== MENU SISTEM JADWAL SEPAK BOLA ===")
            print("1. Lihat Matriks Jadwal Pertandingan")
            print("2. Tambah Jadwal / Input Skor Baru")
            print("3. Cari Jadwal Tim (Linear Search)")
            print("4. Urutkan Jadwal Gol Terbanyak (Bubble Sort)")
            print("5. Urutkan Nama Tim A-Z (Selection Sort)")
            print("6. Hitung Total Gol (Fungsi Rekursif & Call Stack)")
            print("7. Demo Presisi Float & Variabel Dinamis")
            print("0. Keluar")

            try:
                pilihan = int(input("Pilih menu [0-7]: "))
            except ValueError:
                label = "ERROR_INPUT"  # Lompat ke label ERROR_INPUT
                continue

            if pilihan == 1:
                tampilkan_jadwal(daftar_tim, matriks_jadwal)
            elif pilihan == 2:
                tambah_jadwal(daftar_tim, matriks_jadwal)
            elif pilihan == 3:
                cari_teks = input("Masukkan nama tim: ").strip()
                cari_char = buat_char_array(cari_teks)
                kapital_char_array(cari_char)

                idx = linear_search_tim(daftar_tim, cari_char)
                if idx != -1:
                    print(f"\nTim '{baca_char_array(cari_char)}' ditemukan! Jadwalnya:")
                    for row in matriks_jadwal:
                        if row[0] == idx or row[1] == idx:
                            print(f"- {baca_char_array(daftar_tim[row[0]])} ({row[2]}) vs ({row[3]}) {baca_char_array(daftar_tim[row[1]])}")
                else:
                    print(f"\nTim '{baca_char_array(cari_char)}' tidak ditemukan.")
            elif pilihan == 4:
                bubble_sort_skor(matriks_jadwal)
                print("\n[Sukses] Jadwal diurutkan berdasarkan total gol terbanyak (Bubble Sort).")
                tampilkan_jadwal(daftar_tim, matriks_jadwal)
            elif pilihan == 5:
                tim_urut = selection_sort_tim(daftar_tim)
                print("\n--- DAFTAR TIM URUT ABJAD A-Z (SELECTION SORT) ---")
                for i in range(len(tim_urut)):
                    print(f"{i + 1}. {baca_char_array(tim_urut[i])}")
            elif pilihan == 6:
                print("\n--- VISUALISASI CALL STACK REKURSI ---")
                total = hitung_total_gol_rekursif(matriks_jadwal, len(matriks_jadwal) - 1)
                print(f"Total keseluruhan gol: {total} gol")
            elif pilihan == 7:
                demo_tipe_dan_presisi()
            elif pilihan == 0:
                print("Program selesai. Terima kasih!")
            else:
                print("Pilihan tidak tersedia.")

        # Kondisi berhenti DO-WHILE di akhir blok
        if pilihan == 0:
            break


if __name__ == "__main__":
    main()