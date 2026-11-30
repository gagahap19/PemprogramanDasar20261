import math
import sys

MAX_JADWAL = 15
HARI_PER_PEKAN = 5  # Sen - Jum
EPSILON = 1e-6

INT_32_MIN = -(2**31)
INT_32_MAX = (2**31) - 1
FLOAT_MAX = sys.float_info.max

# Flag bitwise status jadwal
FLAG_WAJIB = 0x01
FLAG_PRAKTIKUM = 0x02
FLAG_DARING = 0x04
FLAG_PRIORITAS = 0x08

# Variabel dinamis selama eksekusi
total_aksi_sesi = 0

# Array 1D & matriks 2D pendukung pemrosesan data
daftar_sks = [2] * MAX_JADWAL
daftar_jam = [2.0] * MAX_JADWAL
daftar_flag = [0] * MAX_JADWAL
matriks_slot = [[0 for _ in range(HARI_PER_PEKAN)] for _ in range(MAX_JADWAL)]
jumlah_data_memori = 0


class _GotoKeluar(Exception):
    pass


class _GotoBatal(Exception):
    pass


def cek_batas_int(nilai):
    return INT_32_MIN <= nilai <= INT_32_MAX


def cek_batas_float(nilai):
    if math.isnan(nilai) or math.isinf(nilai):
        return False
    return -FLOAT_MAX <= nilai <= FLOAT_MAX


def baca_data_dari_file():
    """Membaca baris dari jadwal_kuliah.txt dan menyelaraskan panjang data."""
    global jumlah_data_memori
    try:
        with open("jadwal_kuliah.txt", "r") as file:
            jadwal = file.readlines()
    except FileNotFoundError:
        jadwal = []

    jumlah_data_memori = min(len(jadwal), MAX_JADWAL)
    for i in range(jumlah_data_memori):
        if daftar_sks[i] <= 0:
            daftar_sks[i] = 2
        if daftar_jam[i] <= 0.0:
            daftar_jam[i] = 2.0
    return jadwal


def format_flag(flag):
    label = []
    if flag & FLAG_WAJIB:
        label.append("WAJIB")
    if flag & FLAG_PRAKTIKUM:
        label.append("PRAKTIKUM")
    if flag & FLAG_DARING:
        label.append("DARING")
    if flag & FLAG_PRIORITAS:
        label.append("PRIORITAS")
    return "[" + "|".join(label) + "]" if label else "[BIASA]"


def tambah_jadwal():
    global total_aksi_sesi, jumlah_data_memori
    print("=== Tambah Jadwal Kuliah ===")

    try:
        mata_pelajaran = input("Masukkan mata kuliah: ").strip()
        if len(mata_pelajaran) == 0:
            print("Mata kuliah tidak boleh kosong.")
            raise _GotoBatal()

        hari = input("Masukkan hari (misal: Senin, Selasa, Rabu): ").strip()
        waktu = input("Masukkan waktu (misal: 08:00-10:00): ").strip()

        raw_sks = input("Masukkan jumlah SKS (angka bulat): ").strip()
        try:
            sks = int(raw_sks)
        except ValueError:
            print("SKS harus angka bulat.")
            raise _GotoBatal()

        if not cek_batas_int(sks) or sks <= 0:
            print("SKS di luar batas kapasitas atau <= 0.")
            raise _GotoBatal()

        raw_jam = input("Masukkan durasi jam per pertemuan (misal 2.0 atau 2.5): ").strip()
        try:
            jam = float(raw_jam)
        except ValueError:
            print("Durasi jam harus berupa angka.")
            raise _GotoBatal()

        if not cek_batas_float(jam) or jam < 0.0:
            print("Durasi jam di luar batas float atau negatif.")
            raise _GotoBatal()

        flag_item = 0
        if input("Mata kuliah wajib? (y/n): ").strip().lower() == "y":
            flag_item |= FLAG_WAJIB
        if input("Ada praktikum? (y/n): ").strip().lower() == "y":
            flag_item |= FLAG_PRAKTIKUM
        if input("Kelas daring? (y/n): ").strip().lower() == "y":
            flag_item |= FLAG_DARING
        if input("Prioritas? (y/n): ").strip().lower() == "y":
            flag_item |= FLAG_PRIORITAS

        idx = jumlah_data_memori
        if idx < MAX_JADWAL:
            daftar_sks[idx] = int(sks)
            daftar_jam[idx] = float(jam)
            daftar_flag[idx] = int(flag_item)

            # Perulangan while untuk mengisi slot harian (Sen-Jum) ke matriks 2D
            h = 0
            while h < HARI_PER_PEKAN:
                try:
                    slot = int(input(f"  Slot kelas hari ke-{h + 1} (Sen-Jum): ").strip())
                    matriks_slot[idx][h] = slot if slot >= 0 else 0
                except ValueError:
                    matriks_slot[idx][h] = 0
                h += 1

        with open("jadwal_kuliah.txt", "a") as file:
            file.write(f"{mata_pelajaran} - {hari} {waktu}\n")

        jumlah_data_memori = min(jumlah_data_memori + 1, MAX_JADWAL)
        total_aksi_sesi += 1
        print(f"Jadwal kuliah berhasil ditambahkan. (Total aksi sesi: {total_aksi_sesi})")

    except _GotoBatal:
        print("Penambahan jadwal dibatalkan.")


def lihat_jadwal():
    print("=== Lihat Jadwal Kuliah ===")
    jadwal = baca_data_dari_file()
    if not jadwal:
        print("Belum ada jadwal kuliah yang tersimpan.")
        return

    for index, item in enumerate(jadwal, start=1):
        i = index - 1
        sks_val = daftar_sks[i] if i < MAX_JADWAL else 2
        jam_val = daftar_jam[i] if i < MAX_JADWAL else 2.0
        flg_val = daftar_flag[i] if i < MAX_JADWAL else 0
        estimasi_jam = float(sks_val) * jam_val
        print(
            f"{index}. {item.strip()} | SKS: {sks_val} | Jam: {jam_val:.1f} "
            f"| Est: {estimasi_jam:.1f}j | {format_flag(flg_val)}"
        )


def hapus_jadwal():
    global total_aksi_sesi
    print("=== Hapus Jadwal Kuliah ===")
    try:
        with open("jadwal_kuliah.txt", "r") as file:
            jadwal = file.readlines()
            if not jadwal:
                print("Belum ada jadwal kuliah yang tersimpan.")
                return

            for index, item in enumerate(jadwal, start=1):
                print(f"{index}. {item.strip()}")

            try:
                pilihan = int(input("Masukkan nomor jadwal yang ingin dihapus: ").strip())
            except ValueError:
                print("Nomor jadwal harus berupa angka.")
                return

            if 1 <= pilihan <= len(jadwal):
                pos = pilihan - 1
                del jadwal[pos]

                for k in range(pos, MAX_JADWAL - 1):
                    daftar_sks[k] = daftar_sks[k + 1]
                    daftar_jam[k] = daftar_jam[k + 1]
                    daftar_flag[k] = daftar_flag[k + 1]
                    for h in range(HARI_PER_PEKAN):
                        matriks_slot[k][h] = matriks_slot[k + 1][h]

                with open("jadwal_kuliah.txt", "w") as file:
                    file.writelines(jadwal)

                total_aksi_sesi += 1
                print(f"Jadwal kuliah berhasil dihapus. (Total aksi sesi: {total_aksi_sesi})")
            else:
                print("Nomor jadwal tidak valid.")
    except FileNotFoundError:
        print("Belum ada jadwal kuliah yang tersimpan.")


def lihat_matriks_dan_audit():
    print("=== Matriks 2D Slot Harian & Audit Logika ===")
    jadwal = baca_data_dari_file()
    if not jadwal:
        print("Belum ada data jadwal.")
        return

    hari_label = ["Sen", "Sel", "Rab", "Kam", "Jum"]
    header = f"{'No':<3} | {'Mata Kuliah':<20} |"
    for h in hari_label:
        header += f" {h:>3} |"
    print(header)
    print("-" * 55)

    for i in range(min(len(jadwal), MAX_JADWAL)):
        nama_singkat = jadwal[i].split(" - ")[0].strip()[:20]
        baris = f"{i + 1:<3} | {nama_singkat:<20} |"
        total_slot_baris = 0
        for j in range(HARI_PER_PEKAN):
            slot = matriks_slot[i][j]
            total_slot_baris += slot
            baris += f" {slot:>3} |"
            if slot >= 2 and (daftar_flag[i] & FLAG_PRIORITAS):
                print(f"  [INFO] Baris {i + 1} hari ke-{j + 1} padat ({slot} slot) & PRIORITAS.")
        print(baris)

        if total_slot_baris > 3 and (daftar_flag[i] & FLAG_PRAKTIKUM):
            print(f"  [CATATAN] Jadwal ke-{i + 1} memiliki {total_slot_baris} slot & PRAKTIKUM.")


def cari_jadwal_linear():
    print("=== Cari Jadwal (Linear Search) ===")
    jadwal = baca_data_dari_file()
    if not jadwal:
        print("Belum ada jadwal tersimpan.")
        return

    kunci = input("Masukkan kata kunci mata kuliah/hari: ").strip().lower()
    idx = 0
    ditemukan = 0
    while idx < len(jadwal):
        if kunci in jadwal[idx].lower():
            print(f"  -> #{idx + 1}: {jadwal[idx].strip()}")
            ditemukan += 1
        idx += 1
    print(f"Total ditemukan: {ditemukan} data.")


def urutkan_bubble_jam():
    global total_aksi_sesi
    print("=== Urutkan Durasi Jam (Bubble Sort) ===")
    n = min(len(baca_data_dari_file()), MAX_JADWAL)
    if n < 2:
        print("Data kurang dari 2, tidak perlu diurutkan.")
        return

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if daftar_jam[j] > daftar_jam[j + 1]:
                daftar_jam[j], daftar_jam[j + 1] = daftar_jam[j + 1], daftar_jam[j]
                daftar_sks[j], daftar_sks[j + 1] = daftar_sks[j + 1], daftar_sks[j]
                daftar_flag[j], daftar_flag[j + 1] = daftar_flag[j + 1], daftar_flag[j]
                matriks_slot[j], matriks_slot[j + 1] = matriks_slot[j + 1], matriks_slot[j]

    total_aksi_sesi += 1
    print("Urutan durasi jam (kecil ke besar) diperbarui.")
    lihat_jadwal()


def urutkan_selection_sks():
    global total_aksi_sesi
    print("=== Urutkan SKS (Selection Sort) ===")
    n = min(len(baca_data_dari_file()), MAX_JADWAL)
    if n < 2:
        print("Data kurang dari 2, tidak perlu diurutkan.")
        return

    for i in range(n - 1):
        idx_min = i
        for j in range(i + 1, n):
            if daftar_sks[j] < daftar_sks[idx_min]:
                idx_min = j
        if idx_min != i:
            daftar_sks[i], daftar_sks[idx_min] = daftar_sks[idx_min], daftar_sks[i]
            daftar_jam[i], daftar_jam[idx_min] = daftar_jam[idx_min], daftar_jam[i]
            daftar_flag[i], daftar_flag[idx_min] = daftar_flag[idx_min], daftar_flag[i]
            matriks_slot[i], matriks_slot[idx_min] = matriks_slot[idx_min], matriks_slot[i]

    total_aksi_sesi += 1
    print("Urutan SKS (kecil ke besar) diperbarui.")
    lihat_jadwal()


def hitung_total_jam_rekursif(n, idx=0, depth=1):
    if idx >= n:
        print(f"  [Call Stack depth {depth}] Base case (idx={idx} >= {n}) -> 0.0")
        return 0.0

    nilai_item = float(daftar_sks[idx]) * daftar_jam[idx]
    print(f"  [Call Stack depth {depth}] Item #{idx + 1}: {daftar_sks[idx]} x {daftar_jam[idx]:.1f} = {nilai_item:.1f}")
    return nilai_item + hitung_total_jam_rekursif(n, idx + 1, depth + 1)


def uji_presisi_dan_precedence():
    print("=== Uji Presisi Floating-Point, Operator Precedence & Casting ===")
    a = 0.1
    b = 0.2
    jumlah = a + b
    target = 0.3
    selisih = abs(jumlah - target)

    hasil_a = 10 + 5 * 2
    hasil_b = (10 + 5) * 2

    print(f"0.1 + 0.2 = {jumlah:.17f} | target = {target:.17f}")
    print(f"Selisih = {selisih:.3e} | Setara dengan EPSILON: {selisih < EPSILON}")
    print(f"Precedence: 10 + 5 * 2 = {hasil_a} | (10 + 5) * 2 = {hasil_b}")
    print(f"Casting: 7 // 2 = {7 // 2} | float(7) / 2 = {float(7) / 2:.1f}")


def submenu_kelola_jadwal():
    while True:
        print("\n--- Submenu 1: Kelola Jadwal ---")
        print("1. Tambah Jadwal Kuliah")
        print("2. Lihat Jadwal Kuliah")
        print("3. Hapus Jadwal Kuliah")
        print("4. Kembali ke Menu Utama")

        sub = input("Pilih submenu: ").strip()
        if sub == "1":
            tambah_jadwal()
        elif sub == "2":
            lihat_jadwal()
        elif sub == "3":
            hapus_jadwal()
        elif sub == "4":
            break
        else:
            print("Pilihan tidak valid.")


def submenu_matriks_cari_urut():
    while True:
        print("\n--- Submenu 2: Matriks, Cari & Urut ---")
        print("1. Lihat Matriks 2D & Audit")
        print("2. Cari Jadwal (Linear Search)")
        print("3. Urutkan Jam (Bubble Sort)")
        print("4. Urutkan SKS (Selection Sort)")
        print("5. Kembali ke Menu Utama")

        sub = input("Pilih submenu: ").strip()
        if sub == "1":
            lihat_matriks_dan_audit()
        elif sub == "2":
            cari_jadwal_linear()
        elif sub == "3":
            urutkan_bubble_jam()
        elif sub == "4":
            urutkan_selection_sks()
        elif sub == "5":
            break
        else:
            print("Pilihan tidak valid.")


def submenu_hitung_uji():
    while True:
        print("\n--- Submenu 3: Hitung & Uji Teknis ---")
        print("1. Hitung Total Jam (Rekursif)")
        print("2. Uji Presisi, Precedence & Casting")
        print("3. Kembali ke Menu Utama")

        sub = input("Pilih submenu: ").strip()
        if sub == "1":
            n = min(len(baca_data_dari_file()), MAX_JADWAL)
            total = hitung_total_jam_rekursif(n, 0, 1)
            print(f"Total jam (float): {total:.2f} | Bulat (int cast): {int(total)}")
        elif sub == "2":
            uji_presisi_dan_precedence()
        elif sub == "3":
            break
        else:
            print("Pilihan tidak valid.")


def menu_utama():
    try:
        while True:
            print("\n=== Menu Utama ===")
            print("1. Kelola Jadwal Kuliah")
            print("2. Matriks, Cari & Urut")
            print("3. Hitung & Uji Teknis")
            print("4. Keluar")

            pilihan = input("Pilih menu: ").strip()

            if pilihan == "1":
                submenu_kelola_jadwal()
            elif pilihan == "2":
                submenu_matriks_cari_urut()
            elif pilihan == "3":
                submenu_hitung_uji()
            elif pilihan == "4":
                raise _GotoKeluar()
            else:
                print("Pilihan tidak valid. Silakan coba lagi.")

    except _GotoKeluar:
        print(f"Terima kasih telah menggunakan aplikasi ini. (Total aksi sesi: {total_aksi_sesi})")


menu_utama()