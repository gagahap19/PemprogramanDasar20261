INT_MIN = -2 ** 31
INT_MAX = 2 ** 31 - 1
EPS = 1e-9
MAKS_MHS = 40
LEBAR = 90
KOMPONEN = ("Tugas", "Kuis", "UTS", "UAS")
BOBOT = (0.20, 0.15, 0.30, 0.35)
FLAG_LULUS = 1 << 0
FLAG_CUMLAUDE = 1 << 1
FLAG_PERINGATAN = 1 << 2


nim = []
nama = []
nilai = []
akhir = []
status = []
urut = []


def ke_teks(arr):
    """Char array -> string."""
    return "".join(arr)


def semua_digit(arr):
    """True bila arr tidak kosong dan semua karakternya '0'-'9'."""
    if len(arr) == 0:
        return False
    for c in arr:
        if c < "0" or c > "9":
            return False
    return True


def semua_huruf_spasi(arr):
    for c in arr:
        if not ("a" <= c <= "z" or "A" <= c <= "Z" or c == " "):
            return False
    return True


def rapikan_nama(teks):
    """Membentuk char array: spasi ganda dibuang, tiap awal kata kapital.
    Konversi huruf memakai kode ASCII (selisih 32 antara 'a' dan 'A')."""
    hasil = []
    awal_kata = True
    for c in teks.strip():
        if c == " ":
            if not awal_kata:
                hasil.append(c)
                awal_kata = True
            continue
        if awal_kata and "a" <= c <= "z":
            c = chr(ord(c) - 32)
        elif not awal_kata and "A" <= c <= "Z":
            c = chr(ord(c) + 32)
        hasil.append(c)
        awal_kata = False
    return hasil


def inisial(arr):
    hasil = []
    awal_kata = True
    for c in arr:
        if c == " ":
            awal_kata = True
        elif awal_kata:
            hasil.append(c)
            awal_kata = False
    return ke_teks(hasil)


def hitung_akhir(baris):
    total = 0.0
    for k in range(len(KOMPONEN)):
        total += baris[k] * BOBOT[k]
    return int(total * 100 + 0.5 + EPS) / 100


def hitung_status(nilai_akhir, baris):
    s = 0
    for n in baris:
        if n < 40:
            s |= FLAG_PERINGATAN
            break
    if nilai_akhir >= 55 - EPS:
        s |= FLAG_LULUS
    if (nilai_akhir >= 85 - EPS) and not (s & FLAG_PERINGATAN):
        s |= FLAG_CUMLAUDE
    return s


def huruf_mutu(a):
    if a >= 85 - EPS:
        return "A"
    if a >= 70 - EPS:
        return "B"
    if a >= 55 - EPS:
        return "C"
    if a >= 40 - EPS:
        return "D"
    return "E"


def teks_status(s):
    ket = "LULUS" if s & FLAG_LULUS else "ULANG"
    if s & FLAG_CUMLAUDE:
        ket += " CL"
    if s & FLAG_PERINGATAN:
        ket += " PR"
    return ket


def tambah_int32(a, b):
    """Penjumlahan dengan cek kapasitas int 32-bit. None bila overflow."""
    hasil = a + b
    if hasil > INT_MAX or hasil < INT_MIN:
        return None
    return hasil


def tambah_data(n, nm, nl):
    """Menambah mahasiswa; mengembalikan indeksnya."""
    nim.append(n)
    nama.append(nm)
    nilai.append(nl)
    a = hitung_akhir(nl)
    akhir.append(a)
    status.append(hitung_status(a, nl))
    urut.append(len(nim) - 1)
    return len(nim) - 1


def hitung_ulang(i):
    akhir[i] = hitung_akhir(nilai[i])
    status[i] = hitung_status(akhir[i], nilai[i])


def kolom(k):
    """Mengambil kolom ke-k dari matriks nilai (1D)."""
    hasil = []
    for baris in nilai:
        hasil.append(baris[k])
    return hasil


def baca_angka(pesan, minimum, maksimum, boleh_batal=True):
    """Mengembalikan angka valid, atau None bila pengguna mengetik 'b'."""
    while True:
        teks = input(pesan).strip()
        if boleh_batal and teks.lower() == "b":
            return None
        digit = teks[1:] if teks[:1] == "-" else teks
        if not semua_digit(list(digit)):
            print("  [!] Input harus angka bulat!")
            continue
        if len(digit) > 15:
            print("  [!] Angka melebihi kapasitas int!")
            continue
        x = int(teks)
        if x < INT_MIN or x > INT_MAX:
            print("  [!] Angka melebihi kapasitas int 32-bit!")
        elif x < minimum or x > maksimum:
            print(f"  [!] Nilai harus {minimum}-{maksimum}!")
        else:
            return x


def cetak_tabel(daftar):
    if len(daftar) == 0:
        print("  Data kosong.")
        return
    print("-" * LEBAR)
    judul = f"{'No':<4}{'NIM':<13}{'Nama':<22}"
    for k in KOMPONEN:
        judul += f"{k:>6}"
    print(judul + f"{'Akhir':>8}  {'Mutu':<5}Status")
    print("-" * LEBAR)
    for no, i in enumerate(daftar, 1):
        baris = f"{no:<4}{nim[i]:<13}{ke_teks(nama[i]):<22}"
        for k in range(len(KOMPONEN)):
            baris += f"{nilai[i][k]:>6}"
        baris += f"{akhir[i]:>8.2f}  {huruf_mutu(akhir[i]):<5}{teks_status(status[i])}"
        print(baris)
    print("-" * LEBAR)
    print("  CL = Cum Laude | PR = Peringatan (ada komponen < 40)")


def peta_nilai():
    print("\n--- PETA NILAI (matriks mahasiswa x komponen) ---")
    if len(nim) == 0:
        print("  Data kosong.")
        return
    print("Tiap sel: nilai[mutu komponen]\n")
    judul = f"{'Inisial':<9}{'NIM':<13}"
    for k in KOMPONEN:
        judul += f"{k:>9}"
    print(judul)
    for i in urut:
        baris = f"{inisial(nama[i]):<9}{nim[i]:<13}"
        for k in range(len(KOMPONEN)):
            baris += f"{nilai[i][k]:>6}[{huruf_mutu(nilai[i][k])}]"
        print(baris)
    baris = f"{'Rata-rata':<22}"
    for k in range(len(KOMPONEN)):
        kol = kolom(k)
        baris += f"{jumlah_rekursif(kol, len(kol)) / len(kol):>9.2f}"
    print(baris)


def cari_nim(x):
    """Linear Search: mengembalikan indeks atau -1."""
    for i in range(len(nim)):
        if nim[i] == x:
            return i
    return -1


def cari_nama(kata):
    """Linear Search: semua indeks yang namanya memuat 'kata'."""
    hasil = []
    for i in range(len(nama)):
        if kata in ke_teks(nama[i]).lower():
            hasil.append(i)
    return hasil


def bubble_sort(arr, kunci, naik):
    """arr = array indeks (berubah di tempat), kunci = nilai pembanding.
    Mengembalikan (jumlah pertukaran, jumlah perbandingan)."""
    tukar = 0
    banding = 0
    ada_tukar = True
    batas = len(arr) - 1
    while ada_tukar and batas > 0:
        ada_tukar = False
        for j in range(batas):
            banding += 1
            a, b = kunci[arr[j]], kunci[arr[j + 1]]
            if (a > b) if naik else (a < b):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                tukar += 1
                ada_tukar = True
        batas -= 1
    return tukar, banding


def selection_sort(arr, kunci, naik):
    tukar = 0
    banding = 0
    for i in range(len(arr) - 1):
        pilih = i
        for j in range(i + 1, len(arr)):
            banding += 1
            a, b = kunci[arr[j]], kunci[arr[pilih]]
            if (a < b) if naik else (a > b):
                pilih = j
        if pilih != i:
            arr[i], arr[pilih] = arr[pilih], arr[i]
            tukar += 1
    return tukar, banding


def jumlah_rekursif(arr, n, depth=0, trace=False):
    """Jumlah n elemen pertama. Base case: n == 0."""
    if trace:
        print("  " * depth + f"masuk  n={n}")
    if n == 0:
        hasil = 0.0
    else:
        hasil = jumlah_rekursif(arr, n - 1, depth + 1, trace) + arr[n - 1]
    if trace:
        print("  " * depth + f"keluar n={n} -> {hasil:.2f}")
    return hasil


def tambah_mahasiswa():
    """Label ditiru dengan variabel: 'label = X' berarti 'goto X'."""
    print("\n--- TAMBAH MAHASISWA ---")
    if len(nim) >= MAKS_MHS:
        print(f"  [!] Kapasitas penuh ({MAKS_MHS} mahasiswa)!")
        return
    label, n, nm, nl = "NIM", "", [], []
    while True:
        if label == "NIM":
            x = input("NIM (8-12 digit, b = batal): ").strip()
            if x.lower() == "b":
                label = "BATAL"
            elif not (semua_digit(list(x)) and 8 <= len(x) <= 12):
                print("  [!] NIM harus 8-12 digit angka!")
            elif cari_nim(x) != -1:
                print("  [!] NIM sudah terdaftar!")
            else:
                n, label = x, "NAMA"
        elif label == "NAMA":
            x = input("Nama (maks 20 karakter, b = batal): ").strip()
            if x.lower() == "b":
                label = "BATAL"
                continue
            calon = rapikan_nama(x)
            if not semua_huruf_spasi(list(x)) or not (0 < len(calon) <= 20):
                print("  [!] Nama harus huruf/spasi, 1-20 karakter!")
            else:
                nm, label = calon, "NILAI"
        elif label == "NILAI":
            nl = []
            for k in KOMPONEN:
                v = baca_angka(f"Nilai {k} (0-100, b = batal): ", 0, 100)
                if v is None:
                    label = "BATAL"
                    break
                nl.append(v)
            else:
                label = "SIMPAN"
        elif label == "SIMPAN":
            i = tambah_data(n, nm, nl)
            print(f"  Berhasil! {ke_teks(nm)} | Nilai akhir {akhir[i]:.2f} "
                f"({huruf_mutu(akhir[i])}) | {teks_status(status[i])}")
            return
        else:
            print("  Dibatalkan.")
            return


def ubah_nilai():
    print("\n--- UBAH NILAI ---")
    i = cari_nim(input("NIM: ").strip())
    if i == -1:
        print("  [!] NIM tidak ditemukan.")
        return
    cetak_tabel([i])
    for no, k in enumerate(KOMPONEN, 1):
        print(f"  [{no}] {k}")
    p = baca_angka("Komponen yang diubah: ", 1, len(KOMPONEN))
    if p is None:
        print("  Dibatalkan.")
        return
    baru = baca_angka(f"Nilai {KOMPONEN[p - 1]} baru (0-100, b = batal): ", 0, 100)
    if baru is None:
        print("  Dibatalkan.")
        return
    lama_akhir = akhir[i]
    nilai[i][p - 1] = baru
    hitung_ulang(i)
    print(f"  Berhasil. Nilai akhir {lama_akhir:.2f} -> {akhir[i]:.2f} "
        f"({huruf_mutu(akhir[i])}) | {teks_status(status[i])}")


def hapus_mahasiswa():
    print("\n--- HAPUS MAHASISWA ---")
    i = cari_nim(input("NIM: ").strip())
    if i == -1:
        print("  [!] NIM tidak ditemukan.")
        return
    cetak_tabel([i])
    if input(f"Hapus {ke_teks(nama[i])}? (y/n): ").strip().lower() != "y":
        print("  Dibatalkan.")
        return
    for arr in (nim, nama, nilai, akhir, status):
        arr.pop(i)
    baru = []
    for j in urut:
        if j != i:
            baru.append(j - 1 if j > i else j)
    urut[:] = baru
    print("  Data dihapus.")


def menu_cari():
    print("\n--- CARI DATA (Linear Search) ---")
    print("[1] Berdasarkan NIM (persis)")
    print("[2] Berdasarkan nama (sebagian)")
    p = baca_angka("Pilih: ", 1, 2)
    if p is None:
        return
    if p == 1:
        i = cari_nim(input("NIM yang dicari: ").strip())
        if i == -1:
            print("  Tidak ditemukan.")
        else:
            print(f"  Ditemukan di indeks {i} setelah {i + 1} perbandingan.")
            cetak_tabel([i])
    else:
        kata = input("Nama yang dicari: ").strip().lower()
        hasil = cari_nama(kata) if kata != "" else []
        if len(hasil) == 0:
            print("  Tidak ditemukan.")
        else:
            cetak_tabel(hasil)


def menu_urut():
    print("\n--- URUTKAN DATA ---")
    print("[1] Nilai akhir  (Bubble Sort)")
    print("[2] Nama         (Selection Sort)")
    print("[3] Kembali ke urutan input")
    p = baca_angka("Pilih: ", 1, 3)
    if p is None:
        return
    if p == 3:
        urut[:] = range(len(nim))
    else:
        print("[1] Naik (kecil ke besar / A-Z)   [2] Turun (besar ke kecil / Z-A)")
        arah = baca_angka("Pilih: ", 1, 2)
        if arah is None:
            return
        naik = (arah == 1)
        if p == 1:
            tukar, banding = bubble_sort(urut, akhir, naik)
        else:
            kunci = []
            for arr in nama:
                kunci.append(ke_teks(arr).lower())
            tukar, banding = selection_sort(urut, kunci, naik)
        print(f"  Pertukaran: {tukar} | Perbandingan: {banding}")
    cetak_tabel(urut)


def laporan_akademik():
    print("\n--- LAPORAN AKADEMIK ---")
    n = len(nim)
    if n == 0:
        print("  Data kosong.")
        return
    total = jumlah_rekursif(akhir, n)
    lulus = 0
    for s in status:
        if s & FLAG_LULUS:
            lulus += 1
    print(f"Jumlah mahasiswa       : {n} (kapasitas {MAKS_MHS})")
    print(f"Rata-rata nilai akhir  : {total / n:.2f}")
    print(f"Tertinggi / Terendah   : {max(akhir):.2f} / {min(akhir):.2f}")
    print(f"Lulus                  : {lulus}/{n} ({100.0 * lulus / n:.1f}%)")

    poin = 0
    for i in range(n):
        for k in range(len(KOMPONEN)):
            poin = tambah_int32(poin, nilai[i][k])
            if poin is None:
                break
        if poin is None:
            break
    print("Total seluruh poin     : " + ("OVERFLOW int32" if poin is None else str(poin)))

    print("\nRata-rata per komponen:")
    for k in range(len(KOMPONEN)):
        kol = kolom(k)
        print(f"  {KOMPONEN[k]:<6}: {jumlah_rekursif(kol, n) / n:6.2f}")

    print("\nDistribusi mutu:")
    for g in "ABCDE":
        jml = 0
        for a in akhir:
            if huruf_mutu(a) == g:
                jml += 1
        print(f"  {g} | " + "#" * jml + f" {jml}")

    print()
    for i in range(n):
        if status[i] & FLAG_CUMLAUDE:
            print(f"  [*] Cum Laude: {ke_teks(nama[i])} ({akhir[i]:.2f})")
        if status[i] & FLAG_PERINGATAN:
            print(f"  [!] Peringatan: {ke_teks(nama[i])} (ada komponen < 40)")


def ubah(angka, daftar):
    """Parameter formal: angka (int, tidak berubah di pemanggil),
    daftar (list, ikut berubah). Frame fungsi ini dialokasikan di call stack."""
    print(f"    awal   : id(angka)={id(angka)} id(daftar)={id(daftar)}")
    angka += 100
    daftar[0] += 100
    print(f"    sesudah: id(angka)={id(angka)} (berbeda) | id(daftar) tetap")
    return angka


def demo_konsep():
    print("\n[1] Batas tipe data")
    print(f"  int C 32-bit: {INT_MIN} s.d. {INT_MAX} | int Python tak terbatas: 2**100 = {2 ** 100}")
    print(f"  INT_MAX + 1 aman? {tambah_int32(INT_MAX, 1) is not None} (overflow terdeteksi)")
    b = 250
    print("  unsigned char dari 250:", end=" ")
    for _ in range(8):
        b = (b + 1) & 0xFF
        print(b, end=" ")
    print("\n[2] Type casting")
    print(f"  7/2 = {7 / 2} | 7//2 = {7 // 2} | 1+2.5 = {1 + 2.5} (implisit) | "
        f"int(3.99) = {int(3.99)} | float(7)/2 = {float(7) / 2} (eksplisit)")
    print("[3] Operator precedence, logika, bitwise")
    print(f"  2+3*4 = {2 + 3 * 4} | (2+3)*4 = {(2 + 3) * 4} | 1<<2+1 = {1 << 2 + 1} | "
        f"True or False and False = {True or False and False}")
    s = FLAG_LULUS | FLAG_CUMLAUDE
    print(f"  status = {s:03b} | (s & PERINGATAN) == 0 -> {(s & FLAG_PERINGATAN) == 0}")
    s ^= FLAG_CUMLAUDE                          # toggle
    s &= ~FLAG_LULUS                            # clear
    print(f"  setelah toggle CUMLAUDE & clear LULUS = {s:03b}")
    print("[4] Presisi floating-point")
    print(f"  0.1+0.2 = {0.1 + 0.2:.17f} | == 0.3? {0.1 + 0.2 == 0.3} | "
        f"abs(selisih) < EPS? {abs(0.1 + 0.2 - 0.3) < EPS}")
    print("[5] Variabel dinamis & parameter")
    x = 1
    for i in range(1, 4):
        x = x * 2 + i
        print(f"  iterasi {i}: x = {x}", end=";")
    x = "kini string"
    print(f"\n  x -> {x!r} bertipe {type(x).__name__}")
    a, lst = 1, [2]                             # a, lst = parameter aktual
    print(f"  sebelum ubah(): a={a}, lst={lst} | id(a)={id(a)} id(lst)={id(lst)}")
    c = ubah(a, lst)
    print(f"  setelah ubah(): a={a} (tetap), lst={lst} (berubah), return={c}")
    print("[6] Rekursi & call stack (maks. 3 nilai akhir pertama)")
    if len(akhir) == 0:
        print("  Data kosong.")
    else:
        jumlah_rekursif(akhir, min(3, len(akhir)), trace=True)


def menu_data():
    while True:
        print("\n== DATA MAHASISWA ==")
        print("1. Tampilkan data   (Read)")
        print("2. Tambah mahasiswa (Create)")
        print("3. Ubah nilai       (Update)")
        print("4. Hapus mahasiswa  (Delete)")
        print("0. Kembali")
        pilih = baca_angka("Pilih: ", 0, 4, False)
        if pilih == 1:
            cetak_tabel(urut)
        elif pilih == 2:
            tambah_mahasiswa()
        elif pilih == 3:
            ubah_nilai()
        elif pilih == 4:
            hapus_mahasiswa()
        else:
            break


def menu_utama():
    while True:
        print("\n" + "=" * 42)
        print("   SISTEM NILAI AKADEMIK MAHASISWA")
        print("=" * 42)
        print("1. Data Mahasiswa")
        print("2. Peta Nilai      (matriks 2D)")
        print("3. Cari Data       (Linear Search)")
        print("4. Urutkan Data    (Bubble/Selection)")
        print("5. Laporan Akademik")
        print("6. Demo Konsep & Call Stack")
        print("0. Keluar")
        pilih = baca_angka("Pilih menu: ", 0, 6, False)
        if pilih == 1:
            menu_data()
        elif pilih == 2:
            peta_nilai()
        elif pilih == 3:
            menu_cari()
        elif pilih == 4:
            menu_urut()
        elif pilih == 5:
            laporan_akademik()
        elif pilih == 6:
            demo_konsep()
        else:
            print("Terima kasih.")
            break


def main():
    contoh = (("2409106001", "budi  santoso", [85, 80, 78, 82]),
            ("2409106002", "SITI AMINAH", [92, 95, 90, 94]),
            ("2409106003", "andi pratama", [60, 55, 50, 58]),
            ("2409106004", "Dewi Lestari", [75, 70, 80, 72]),
            ("2409106005", "Rizky Ramadhan", [40, 35, 30, 45]))
    for n, nm, nl in contoh:
        tambah_data(n, rapikan_nama(nm), nl)
    menu_utama()


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram dihentikan.")
