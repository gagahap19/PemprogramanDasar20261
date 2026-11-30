# KONSTANTA

FLAG_BEASISWA = 1 << 0    # 0001  (flag status disimpan dalam satu angka)
FLAG_REMEDIAL = 1 << 1    # 0010
FLAG_CUTI = 1 << 2        # 0100
FLAG_ASISTEN = 1 << 3     # 1000
NAMA_FLAG = ["BEASISWA", "REMEDIAL", "CUTI", "ASISTEN"]

KOL_NIM, KOL_NAMA, KOL_NILAI, KOL_FLAG = range(4)   # kolom data mahasiswa

MATKUL = ["DDP", "PTI", "Matdis"]                # array 1 dimensi
BOBOT = [0.4, 0.3, 0.3]                             # jumlah bobot = 1.0
BATAS_LULUS = 70.0
EPSILON = 1e-9                                      # toleransi perbandingan float
MAKS_MAHASISWA = 20
MAKS_NAMA = 25

total_perubahan = 0                                 # variabel GLOBAL


# ===============================================================
# BAGIAN 1 : CHAR ARRAY (string per karakter) - Pekan 12
# ===============================================================
def buat_cstring(teks):
    return list(teks) + ["\0"]


def array_ke_string(arr):
    hasil = ""
    for ch in arr:
        if ch == "\0":
            break
        hasil += ch
    return hasil


def panjang_cstring(arr):
    n = 0
    while n < len(arr) and arr[n] != "\0":
        n += 1
    return n


def salin_cstring(sumber):
    tujuan = []
    i = 0
    while i < len(sumber):
        tujuan.append(sumber[i])
        if sumber[i] == "\0":
            break
        i += 1
    return tujuan


def gabung_cstring(tujuan, sumber):
    hasil = tujuan[:panjang_cstring(tujuan)]
    hasil.extend(sumber[:panjang_cstring(sumber)])
    hasil.append("\0")
    return hasil


def bandingkan_cstring(a, b):
    i = 0
    while a[i] != "\0" and b[i] != "\0":
        if a[i] != b[i]:
            return ord(a[i]) - ord(b[i])
        i += 1
    return ord(a[i]) - ord(b[i])


def normalisasi_nama(arr):
    hasil = []
    awal_kata = True
    for ch in arr:
        if ch == " ":
            awal_kata = True
            hasil.append(ch)
        elif awal_kata and "a" <= ch <= "z":
            hasil.append(chr(ord(ch) - 32))
            awal_kata = False
        elif (not awal_kata) and "A" <= ch <= "Z":
            hasil.append(chr(ord(ch) + 32))
        else:
            hasil.append(ch)
            awal_kata = False
    return hasil


# ===============================================================
# BAGIAN 2 : TIPE DATA, INPUT, FLAG BITWISE - Pekan 10
# ===============================================================
def cek_kapasitas(nilai, bit, bertanda):
    if bertanda:
        batas_min = -(1 << (bit - 1))
        batas_maks = (1 << (bit - 1)) - 1
    else:
        batas_min = 0
        batas_maks = (1 << bit) - 1
    return batas_min <= nilai <= batas_maks, batas_min, batas_maks


def baca_angka(pesan, bit, bertanda, minimal=0, maksimal=None):
    while True:
        teks = input(pesan).strip()
        if not teks.isdigit():
            print("  [!] Input harus berupa angka bulat positif.")
            continue
        nilai = int(teks)                              # casting EKSPLISIT
        muat, lo, hi = cek_kapasitas(nilai, bit, bertanda)
        if not muat:
            print(f"  [!] Di luar kapasitas tipe ({lo} s/d {hi}).")
            continue
        if nilai < minimal or (maksimal is not None and nilai > maksimal):
            print(f"  [!] Nilai harus antara {minimal} dan {maksimal if maksimal is not None else hi}.")
            continue
        return nilai


def teks_flag(flag):
    nama = []
    for i in range(len(NAMA_FLAG)):
        if flag & (1 << i):            # AND: cek apakah bit ke-i menyala
            nama.append(NAMA_FLAG[i])
    return ",".join(nama) if nama else "-"


def lebih_besar_sama(a, b):
    return a > b or abs(a - b) < EPSILON

# ===============================================================
# BAGIAN 3 : DATA & PERHITUNGAN NILAI - Pekan 14
# ===============================================================
def buat_mahasiswa(nim, nama, nilai, flag):
    return [nim, buat_cstring(normalisasi_nama(list(nama))), nilai, flag]


def data_awal():
    return [
        buat_mahasiswa(2609116001, "Muhammad Irfan Nazir", [80, 85, 90], FLAG_BEASISWA),
        buat_mahasiswa(2609116002, "Rasyiqah Shafa Zati H", [85, 90, 88], FLAG_BEASISWA | FLAG_ASISTEN),
        buat_mahasiswa(2609116003, "Muhammad Naufal Ihsan", [70, 75, 68], FLAG_REMEDIAL),
        buat_mahasiswa(2609116004, "Akhamad Raffi Zakaria", [70, 65, 72], 0),
        buat_mahasiswa(2609116005, "Adnan Rizki Nugroho  ", [40, 50, 45], FLAG_CUTI),
    ]


def hitung_nilai_akhir(baris):
    total = 0.0
    for k in range(len(MATKUL)):
        total += baris[KOL_NILAI][k] * BOBOT[k]
    return total


def lulus(baris):
    bukan_cuti = (baris[KOL_FLAG] & FLAG_CUTI) == 0
    return bukan_cuti and lebih_besar_sama(hitung_nilai_akhir(baris), BATAS_LULUS)


def min_maks(arr):
    kecil = arr[0]
    besar = arr[0]
    for i in range(1, len(arr)):
        if arr[i] < kecil:
            kecil = arr[i]
        if arr[i] > besar:
            besar = arr[i]
    return kecil, besar


def tampil_tabel(data):
    judul = ["No", "NIM", "Nama", MATKUL[0], MATKUL[1], MATKUL[2], "Akhir", "Status"]
    lebar = [3, 10, 25, 6, 6, 6, 7, 22]
    rata = ["^", "^", "<", ">", ">", ">", ">", "<"]

    garis = "+"
    for w in lebar:
        garis += "-" * (w + 2) + "+"
    print(garis)
    teks = "|"
    for k in range(len(judul)):
        teks += f" {judul[k]:^{lebar[k]}} |"
    print(teks)
    print(garis)

    no = 0
    for baris in data:                          # loop luar : baris
        no += 1
        sel = [str(no), str(baris[KOL_NIM]), array_ke_string(baris[KOL_NAMA])]
        for nilai in baris[KOL_NILAI]:
            sel.append(str(nilai))
        sel.append(f"{hitung_nilai_akhir(baris):.2f}")
        sel.append(teks_flag(baris[KOL_FLAG]))
        teks = "|"
        for k in range(len(sel)):               # loop dalam : kolom
            teks += f" {sel[k]:{rata[k]}{lebar[k]}} |"
        print(teks)
    print(garis)
    print(f"Total data: {len(data)} / {MAKS_MAHASISWA}  |  Jumlah perubahan data: {total_perubahan}")


# ===============================================================
# BAGIAN 4 : CRUD, SEARCHING, SORTING
# ===============================================================
def cari_nim_linear(data, nim):
    for i in range(len(data)):
        if data[i][KOL_NIM] == nim:
            return i
    return -1


def minta_indeks(data):
    idx = cari_nim_linear(data, baca_angka("NIM mahasiswa: ", 32, False, 1))
    if idx == -1:
        print("  [!] NIM tidak ditemukan.")
    return idx


def tambah_mahasiswa(data):
    global total_perubahan
    while True:                                  # awal do-while
        if len(data) >= MAKS_MAHASISWA:
            print("  [!] Kapasitas data penuh.")
            break
        nim = baca_angka("NIM 10 digit (uint32): ", 32, False, 1000000000)
        if cari_nim_linear(data, nim) != -1:
            print("  [!] NIM sudah terdaftar.")
            continue                             # ulangi dari awal

        nama = buat_cstring(normalisasi_nama(list(input(f"Nama (maks {MAKS_NAMA} huruf): ").strip())))
        if panjang_cstring(nama) == 0 or panjang_cstring(nama) > MAKS_NAMA:
            print("  [!] Nama tidak boleh kosong / terlalu panjang.")
            continue

        nilai = []                               # list dinamis: add lewat append
        for k in range(len(MATKUL)):
            nilai.append(baca_angka(f"Nilai {MATKUL[k]} (0-100): ", 8, False, 0, 100))
        data.append([nim, nama, nilai, 0])
        total_perubahan += 1
        print(f"  [OK] '{array_ke_string(nama)}' ditambahkan.")

        if input("Tambah lagi? (y/n): ").strip().lower() != "y":   # kondisi akhir do-while
            break


def ubah_nilai(data):
    global total_perubahan
    idx = minta_indeks(data)
    if idx == -1:
        return
    baris = data[idx]
    print(f"Mahasiswa: {array_ke_string(baris[KOL_NAMA])}")
    for k in range(len(MATKUL)):
        print(f"  {k + 1}. {MATKUL[k]:<8} = {baris[KOL_NILAI][k]}")
    pilih = baca_angka("Ubah mata kuliah ke- (1-3): ", 8, False, 1, len(MATKUL))
    baris[KOL_NILAI][pilih - 1] = baca_angka("Nilai baru (0-100): ", 8, False, 0, 100)
    total_perubahan += 1
    print(f"  [OK] Nilai akhir sekarang {hitung_nilai_akhir(baris):.2f}")


def hapus_mahasiswa(data):
    global total_perubahan
    idx = minta_indeks(data)
    if idx == -1:
        return
    if input(f"Hapus '{array_ke_string(data[idx][KOL_NAMA])}'? (y/n): ").strip().lower() == "y":
        del data[idx]                            # list dinamis mengecil
        total_perubahan += 1
        print("  [OK] Data dihapus.")


def kelola_flag(data):
    idx = minta_indeks(data)
    if idx == -1:
        return
    baris = data[idx]
    print(f"Flag: {format(baris[KOL_FLAG], '04b')} -> {teks_flag(baris[KOL_FLAG])}")
    print("1. Toggle CUTI (XOR ^)   2. Set BEASISWA (OR |)   3. Hapus BEASISWA (AND & ~)")
    pilih = baca_angka("Pilih (1-3): ", 8, False, 1, 3)
    if pilih == 1:
        baris[KOL_FLAG] ^= FLAG_CUTI
    elif pilih == 2:
        baris[KOL_FLAG] |= FLAG_BEASISWA
    else:
        baris[KOL_FLAG] &= ~FLAG_BEASISWA
    print(f"Flag baru: {format(baris[KOL_FLAG], '04b')} -> {teks_flag(baris[KOL_FLAG])}")


def bubble_sort_nilai_akhir(data, naik=True):
    hasil = [baris[:] for baris in data]
    n = len(hasil)
    tukar_total = 0
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            a = hitung_nilai_akhir(hasil[j])
            b = hitung_nilai_akhir(hasil[j + 1])
            if (a > b) if naik else (a < b):
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                swapped = True
                tukar_total += 1
        if not swapped:                          # sudah terurut -> berhenti
            break
    return hasil, tukar_total


def selection_sort_nama(data, naik=True):
    hasil = [baris[:] for baris in data]
    n = len(hasil)
    tukar_total = 0
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            banding = bandingkan_cstring(hasil[j][KOL_NAMA], hasil[min_idx][KOL_NAMA])
            if (banding < 0) if naik else (banding > 0):
                min_idx = j
        if min_idx != i:
            hasil[i], hasil[min_idx] = hasil[min_idx], hasil[i]
            tukar_total += 1
    return hasil, tukar_total


# ===============================================================
# BAGIAN 5 : ARRAY 2D / MATRIKS - Pekan 15
# ===============================================================
def ambil_matriks_nilai(data):
    return [baris[KOL_NILAI][:] for baris in data]


def transpos(M):
    T = [[0] * len(M) for _ in range(len(M[0]))]
    for i in range(len(M)):
        for j in range(len(M[0])):
            T[j][i] = M[i][j]
    return T


def kali_matriks(A, B):
    if len(A[0]) != len(B):
        return None
    C = [[0] * len(B[0]) for _ in range(len(A))]
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                C[i][j] += A[i][k] * B[k][j]
    return C


def total_per_baris(M):
    hasil = []
    for baris in M:
        total = 0
        for elemen in baris:
            total += elemen
        hasil.append(total)
    return hasil


def total_per_kolom(M):
    hasil = []
    for j in range(len(M[0])):
        total = 0
        for i in range(len(M)):
            total += M[i][j]
        hasil.append(total)
    return hasil


def cari_elemen(M, target):
    for i in range(len(M)):
        for j in range(len(M[0])):
            if M[i][j] == target:
                return (i, j)
    return None


# ===============================================================
# BAGIAN 6 : REKURSI & CALL STACK - Pekan 15
# ===============================================================
def total_nilai_rekursif(nilai, indeks, kedalaman=0, jejak=False):
    spasi = "   " * kedalaman
    if indeks == len(nilai):                     # BASIS KASUS
        if jejak:
            print(f"{spasi}[BASE] indeks={indeks} -> return 0")
        return 0
    if jejak:
        print(f"{spasi}[PUSH] frame #{kedalaman + 1}: nilai[{indeks}]={nilai[indeks]}")
    sisa = total_nilai_rekursif(nilai, indeks + 1, kedalaman + 1, jejak)
    hasil = nilai[indeks] + sisa                 # KASUS REKURSIF
    if jejak:
        print(f"{spasi}[POP ] frame #{kedalaman + 1}: {nilai[indeks]} + {sisa} = {hasil}")
    return hasil


def jumlah_total(data):
    total = 0
    for item in data:
        total += jumlah_total(item) if isinstance(item, list) else item
    return total


def ratakan(data):
    hasil = []
    for item in data:
        if isinstance(item, list):
            hasil.extend(ratakan(item))
        else:
            hasil.append(item)
    return hasil


# ===============================================================
# BAGIAN 7 : MENU-MENU APLIKASI
# ===============================================================
def menu_cari(data):
    idx = cari_nim_linear(data, baca_angka("NIM: ", 32, False, 1))
    if idx == -1:
        print("  [!] Data tidak ditemukan.")
    else:
        print(f"  Ditemukan pada indeks {idx}")
        tampil_tabel([data[idx]])


def menu_urutkan(data):
    if len(data) < 2:
        print("  [!] Data kurang dari 2, tidak perlu diurutkan.")
        return
    print("1. Bubble Sort (nilai akhir)   2. Selection Sort (nama)")
    metode = baca_angka("Metode (1-2): ", 8, False, 1, 2)
    print("1. Naik   2. Turun")
    naik = baca_angka("Arah (1-2): ", 8, False, 1, 2) == 1
    if metode == 1:
        hasil, tukar = bubble_sort_nilai_akhir(data, naik)
    else:
        hasil, tukar = selection_sort_nama(data, naik)
    tampil_tabel(hasil)
    print(f"Jumlah penukaran: {tukar} (data asli tidak diubah)")


def menu_rekap(data):
    if len(data) == 0:
        print("  [!] Belum ada data.")
        return
    M = ambil_matriks_nilai(data)
    tb = total_per_baris(M)
    tk = total_per_kolom(M)

    print(f"\n{'Nama':<25}" + "".join(f"{m:>8}" for m in MATKUL) + f"{'Total':>8}")
    for i in range(len(M)):                      # nested loop menampilkan matriks
        teks = f"{array_ke_string(data[i][KOL_NAMA]):<25}"
        for j in range(len(M[0])):
            teks += f"{M[i][j]:>8}"
        print(teks + f"{tb[i]:>8}")
    print(f"{'Rata-rata':<27}" + "".join(f"{t / len(M):>8.2f}" for t in tk))   # int/int -> float

    print("\nTranspos (baris = mata kuliah, kolom = mahasiswa):")
    T = transpos(M)
    for j in range(len(T)):
        print(f"  {MATKUL[j]:<8}" + "".join(f"{nilai:>5}" for nilai in T[j]))

    print("\nNilai akhir = matriks nilai x matriks bobot:")
    hasil = kali_matriks(M, [[b] for b in BOBOT])
    for i in range(len(hasil)):
        print(f"  {array_ke_string(data[i][KOL_NAMA]):<25}{hasil[i][0]:>8.2f}")

    target = baca_angka("\nCari nilai tertentu pada matriks (0-100): ", 8, False, 0, 100)
    posisi = cari_elemen(M, target)
    if posisi is None:
        print(f"  Nilai {target} tidak ada.")
    else:
        print(f"  Nilai {target}: {array_ke_string(data[posisi[0]][KOL_NAMA])} pada {MATKUL[posisi[1]]}")


def menu_statistik(data):
    akhir = []
    jumlah_lulus = 0
    for baris in data:
        if baris[KOL_FLAG] & FLAG_CUTI:
            continue                             # mahasiswa cuti dilewati
        akhir.append(hitung_nilai_akhir(baris))
        if lulus(baris):
            jumlah_lulus += 1
    if len(akhir) == 0:
        print("  [!] Tidak ada mahasiswa aktif.")
        return

    terkecil, terbesar = min_maks(akhir)         # nilai balik ganda
    total = 0.0
    for a in akhir:
        total += a
    rata = total / len(akhir)

    print(f"Mahasiswa aktif       : {len(akhir)} dari {len(data)}")
    print(f"Nilai akhir terendah  : {terkecil:.2f}")
    print(f"Nilai akhir tertinggi : {terbesar:.2f}")
    print(f"Rata-rata nilai akhir : {rata:.2f}  | int(): {int(rata)}  | round(): {round(rata)}")
    print("Lulus                 : %d dari %d (%.1f%%)" % (jumlah_lulus, len(akhir), jumlah_lulus * 100 / len(akhir)))

    M = ambil_matriks_nilai(data)
    print(f"Total {len(ratakan(M))} nilai mentah (rekursif): {jumlah_total(M)}")

    if input("Tampilkan jejak call stack rekursi? (y/n): ").strip().lower() == "y":
        print(f"Menjumlah nilai {array_ke_string(data[0][KOL_NAMA])}:")
        print(f"Hasil akhir = {total_nilai_rekursif(data[0][KOL_NILAI], 0, 0, True)}")


# ===============================================================
# BAGIAN 8 : DEBUGGING (uji otomatis dengan assert)
# ===============================================================
def uji_otomatis():
    print("\n=== UJI OTOMATIS (DEBUGGING) ===")
    data = data_awal()

    assert cek_kapasitas(255, 8, False)[0] and not cek_kapasitas(256, 8, False)[0]
    assert cek_kapasitas(2609116070, 32, False)[0]          # NIM muat uint32
    assert not cek_kapasitas(2609116070, 32, True)[0]       # tapi tidak muat int32
    print("[OK] cek_kapasitas")

    assert array_ke_string(normalisasi_nama(list("aNdI  pRaTaMa"))) == "Andi  Pratama"
    assert panjang_cstring(buat_cstring("Andi")) == 4
    assert array_ke_string(gabung_cstring(buat_cstring("Andi "), buat_cstring("P"))) == "Andi P"
    assert array_ke_string(salin_cstring(buat_cstring("abc"))) == "abc"
    assert bandingkan_cstring(buat_cstring("Andi"), buat_cstring("Budi")) < 0
    print("[OK] char array")

    f = FLAG_BEASISWA | FLAG_ASISTEN
    assert f == 9
    f &= ~FLAG_BEASISWA
    assert f == 8
    f ^= FLAG_CUTI
    assert f == 12
    assert teks_flag(0) == "-"
    print("[OK] flag bitwise")

    assert lebih_besar_sama(0.1 + 0.2, 0.3)                 # tanpa epsilon, == salah
    assert lulus(data[0]) and lulus(data[1]) and lulus(data[2])
    assert not lulus(data[3]) and not lulus(data[4]) 
    assert min_maks([4, 2, 7]) == (2, 7)
    print("[OK] nilai akhir & status lulus")

    assert cari_nim_linear(data, 2609116003) == 2 and cari_nim_linear(data, 1) == -1
    nilai = [hitung_nilai_akhir(b) for b in bubble_sort_nilai_akhir(data, True)[0]]
    assert nilai == sorted(nilai)
    nama = [array_ke_string(b[KOL_NAMA]) for b in selection_sort_nama(data, False)[0]]
    assert nama == sorted(nama, reverse=True)
    assert data[0][KOL_NIM] == 2609116001                   # data asli tidak berubah
    print("[OK] searching & sorting")

    M = ambil_matriks_nilai(data)
    assert transpos(M)[0] == [80, 85, 70, 70, 40]
    assert total_per_baris([[1, 2], [3, 4]]) == [3, 7]
    assert total_per_kolom([[1, 2], [3, 4]]) == [4, 6]
    assert cari_elemen(M, 85) == (0, 1) and cari_elemen(M, 100) is None
    assert kali_matriks([[1, 2, 3]], [[1, 2], [3, 4]]) is None
    hasil = kali_matriks(M, [[b] for b in BOBOT])
    assert abs(hasil[0][0] - hitung_nilai_akhir(data[0])) < EPSILON
    print("[OK] matriks")

    assert total_nilai_rekursif([80, 75, 90], 0) == 245 and total_nilai_rekursif([], 0) == 0
    assert jumlah_total(M) == sum(ratakan(M))
    assert ratakan([[1, 2], [3, [4]]]) == [1, 2, 3, 4]
    print("[OK] rekursi")
    print("Semua uji LULUS.")


# ===============================================================
# BAGIAN 9 : MENU UTAMA (alur berbasis LABEL / "goto" terkendali)
# ===============================================================
def tampil_menu():
    print("\n" + "=" * 50)
    print("     SISTEM PENGELOLAAN NILAI MAHASISWA")
    print("=" * 50)
    print(" 1. Lihat data mahasiswa      6. Urutkan data")
    print(" 2. Tambah mahasiswa          7. Rekap nilai (matriks)")
    print(" 3. Ubah nilai                8. Statistik kelas")
    print(" 4. Hapus mahasiswa           9. Kelola status (bitwise)")
    print(" 5. Cari mahasiswa           10. Uji otomatis")
    print(" 0. Keluar")
    print("-" * 50)


def main():
    data = data_awal()
    label = "MENU"
    peta = {"1": "LIHAT", "2": "TAMBAH", "3": "UBAH", "4": "HAPUS",
            "5": "CARI", "6": "URUT", "7": "REKAP", "8": "STATISTIK",
            "9": "FLAG", "10": "UJI", "0": "KONFIRMASI_KELUAR"}

    # State machine: "lompat ke label" = mengganti nilai variabel `label`
    while True:
        if label == "MENU":
            tampil_menu()
            label = peta.get(input("Pilih menu: ").strip(), "SALAH")
        elif label == "LIHAT":
            tampil_tabel(data)
            label = "MENU"
        elif label == "TAMBAH":
            tambah_mahasiswa(data)
            label = "MENU"
        elif label == "UBAH":
            ubah_nilai(data)
            label = "MENU"
        elif label == "HAPUS":
            hapus_mahasiswa(data)
            label = "MENU"
        elif label == "CARI":
            menu_cari(data)
            label = "MENU"
        elif label == "URUT":
            menu_urutkan(data)
            label = "MENU"
        elif label == "REKAP":
            menu_rekap(data)
            label = "MENU"
        elif label == "STATISTIK":
            menu_statistik(data)
            label = "MENU"
        elif label == "FLAG":
            kelola_flag(data)
            label = "MENU"
        elif label == "UJI":
            uji_otomatis()
            label = "MENU"
        elif label == "SALAH":
            print("  [!] Pilihan tidak valid (0-10).")
            label = "MENU"
        elif label == "KONFIRMASI_KELUAR":
            label = "KELUAR" if input("Yakin keluar? (y/n): ").strip().lower() == "y" else "MENU"
        elif label == "KELUAR":
            break

    print("\nTerima kasih. Tetap semangat belajar!")


if __name__ == "__main__":
    main()