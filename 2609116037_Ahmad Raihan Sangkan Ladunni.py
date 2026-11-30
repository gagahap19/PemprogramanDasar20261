import random

PILIHAN = ["Batu", "Gunting", "Kertas"]
ATURAN = [[0, 1, 2], [2, 0, 1], [1, 2, 0]]  # 0=Seri, 1=Menang, 2=Kalah
LABEL_HASIL = ["SERI", "MENANG", "KALAH"]
FLAG_MAIN, FLAG_MENANG = 1, 2
flag_status = 0
riwayat_2d = []  # [ronde, pemain, bot, hasil_idx, skor]


def ke_char_array(teks, maks=8):
    buf = ["\0"] * maks
    for i in range(min(len(teks), maks - 1)):
        buf[i] = teks[i]
    return buf


def dari_char_array(buf):
    out = ""
    for c in buf:
        if c == "\0":
            break
        out += c
    return out


def cek_tipe_presisi(n, f):
    aman_int = -(2**31) <= n <= 2**31 - 1
    f_bulat = round(f * 100) / 100.0
    return aman_int, f_bulat


def rekursi_poin(n):
    if n <= 0:
        return 0.0
    return (n * 0.5) + rekursi_poin(n - 1)


def linear_search(data, target_hasil):
    return [i for i in range(len(data)) if LABEL_HASIL[data[i][3]] == target_hasil.upper()]


def bubble_sort_ronde(data):
    arr = [r[:] for r in data]
    for i in range(len(arr)):
        for j in range(len(arr) - i - 1):
            if arr[j][0] > arr[j + 1][0]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def selection_sort_skor(data):
    arr = [r[:] for r in data]
    for i in range(len(arr)):
        idx_max = i
        for j in range(i + 1, len(arr)):
            if arr[j][4] > arr[idx_max][4]:
                idx_max = j
        arr[i], arr[idx_max] = arr[idx_max], arr[i]
    return arr


def tampil_tabel(judul, data):
    lebar = [6, 9, 9, 8, 6]
    print(f"\n=== {judul} ===")
    print(f"{'Ronde':<6} {'Pemain':<9} {'Bot':<9} {'Hasil':<8} {'Skor':<6}")
    for r in data:  # nested loop: loop luar baris, loop dalam format tiap kolom
        sel = [str(r[0]), PILIHAN[r[1]], PILIHAN[r[2]], LABEL_HASIL[r[3]], f"{r[4]:.2f}"]
        baris_teks = ""
        for idx_kol, isi in enumerate(sel):
            baris_teks += f"{isi:<{lebar[idx_kol]}} "
        print(baris_teks.rstrip())


def main_ronde(no):
    global flag_status
    while True:  # simulasi do-while
        raw = input("Pilih (1=Batu, 2=Gunting, 3=Kertas): ").strip()
        if raw in ("1", "2", "3"):
            p = int(raw) - 1
            break
        print("Input harus 1-3.")

    b = random.randint(0, 2)
    h = ATURAN[p][b]
    skor_dasar = 1.0 if h == 1 else (0.5 if h == 0 else 0.0)
    # precedence: perkalian dulu sebelum penjumlahan/pengurangan
    _, skor = cek_tipe_presisi(no, skor_dasar + no * 0.1 - 0.05)

    flag_status |= FLAG_MAIN
    if h == 1:
        flag_status |= FLAG_MENANG

    riwayat_2d.append([no, p, b, h, skor])
    print(f"Ronde {no}: {PILIHAN[p]} vs {PILIHAN[b]} -> {LABEL_HASIL[h]} (Skor: {skor:.2f})")


def jalankan():
    label = "MENU"
    while label != "KELUAR":
        if label == "MENU":
            print("\n1.Main  2.Tabel  3.Cari  4.Urut  5.Info  6.Keluar")
            peta = {"1": "MAIN", "2": "TABEL", "3": "CARI", "4": "URUT", "5": "INFO", "6": "KELUAR"}
            label = peta.get(input("Menu: ").strip(), "MENU")
        elif label == "MAIN":
            n_str = input("Jumlah ronde: ").strip()
            if n_str.isdigit() and int(n_str) > 0:
                for _ in range(int(n_str)):
                    main_ronde(len(riwayat_2d) + 1)
            else:
                print("Masukkan angka bulat positif.")
            label = "MENU"
        elif label == "TABEL":
            tampil_tabel("RIWAYAT RONDE", riwayat_2d)
            label = "MENU"
        elif label == "CARI":
            cari = input("Cari hasil (MENANG/SERI/KALAH): ").strip()
            print("Indeks cocok:", linear_search(riwayat_2d, cari))
            label = "MENU"
        elif label == "URUT":
            tampil_tabel("BUBBLE SORT (RONDE)", bubble_sort_ronde(riwayat_2d))
            tampil_tabel("SELECTION SORT (SKOR)", selection_sort_skor(riwayat_2d))
            label = "MENU"
        elif label == "INFO":
            buf = ke_char_array("GuntingKertas", 8)
            ok_int, f_cek = cek_tipe_presisi(len(riwayat_2d) + 1, 0.1 + 0.2)
            var_dinamis = 5
            tipe_1 = type(var_dinamis).__name__
            var_dinamis = var_dinamis + 1.5  # konversi implisit int + float -> float
            tipe_2 = type(var_dinamis).__name__
            var_dinamis = str(var_dinamis)   # casting eksplisit ke str
            print(f"Int32={ok_int} | Float={f_cek:.2f} | Flag={flag_status:02b} | Rekursi={rekursi_poin(max(1, len(riwayat_2d))):.2f}")
            print(f"CharArr={buf} -> '{dari_char_array(buf)}'")
            print(f"Dinamis: {tipe_1} -> {tipe_2} -> {type(var_dinamis).__name__} ('{var_dinamis}')")
            label = "MENU"


if __name__ == "__main__":
    jalankan()