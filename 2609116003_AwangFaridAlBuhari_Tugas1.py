import os

daftar_hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
daftar_suhu = [28.5, 31.0, 29.5, 33.2, 30.0, 27.8, 32.4]

LEBAR = 46
SUHU_DASAR = 20

def clear_screen():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

def garis(simbol):
    print(simbol * LEBAR)


def judul(teks):
    print()
    garis("=")
    print(teks.center(LEBAR))
    garis("=")

def sukses(pesan):
    print("[OK]    ", pesan)

def gagal(pesan):
    print("[GAGAL] ", pesan)

def info(pesan):
    print("[INFO]  ", pesan)

def jeda():
    input("\nTekan Enter untuk kembali ke menu...")
    clear_screen()

def kotak(daftar_baris):
    lebar_isi = 34
    print("+" + "-" * (lebar_isi + 2) + "+")
    for baris in daftar_baris:
        print("| " + baris.ljust(lebar_isi) + " |")
    print("+" + "-" * (lebar_isi + 2) + "+")

def baca_desimal(pesan):
    while True:
        try:
            teks = input(pesan)
            if teks == "":
                return ""
            teks = teks.replace(",", ".")
            return float(teks)
        except ValueError:
            gagal("Input harus berupa angka! Coba lagi.")

def baca_bulat(pesan):
    while True:
        try:
            teks = input(pesan)
            if teks == "":
                return ""
            return int(teks)
        except ValueError:
            gagal("Input harus berupa bilangan bulat! Coba lagi.")

def kategori_suhu(suhu):
    if suhu < 27:
        return "Sejuk"
    elif suhu < 31:
        return "Hangat"
    elif suhu < 35:
        return "Panas"
    else:
        return "Sangat Panas"

def saran_cuaca(kategori):
    if kategori == "Sejuk":
        return "Bawa jaket kalau keluar rumah."
    elif kategori == "Hangat":
        return "Cuaca nyaman untuk beraktivitas."
    elif kategori == "Panas":
        return "Perbanyak minum air putih."
    else:
        return "Hindari aktivitas di luar saat siang."

def garis_tabel():
    print("+-----+------------+-----------+--------------+")

def cetak_tabel():
    garis_tabel()
    print(f"| {'No':<3} | {'Hari':<10} | {'Suhu (C)':<9} | {'Kategori':<12} |")
    garis_tabel()
    for i in range(len(daftar_hari)):
        kategori = kategori_suhu(daftar_suhu[i])
        print(f"| {i + 1:<3} | {daftar_hari[i]:<10} | {daftar_suhu[i]:<9} | {kategori:<12} |")
    garis_tabel()
    print("Total:", len(daftar_hari), "data")

def tampilkan_data():
    judul("DATA SUHU HARIAN")
    if len(daftar_hari) == 0:
        info("Data masih kosong.")
    else:
        cetak_tabel()

def tampilkan_grafik():
    judul("GRAFIK SUHU HARIAN")
    if len(daftar_hari) == 0:
        info("Data masih kosong.")
        return

    for i in range(len(daftar_hari)):
        panjang = int((daftar_suhu[i] - SUHU_DASAR) * 2)
        if panjang < 0:
            panjang = 0
        batang = "#" * panjang
        print(f"{daftar_hari[i]:<10}| {batang} {daftar_suhu[i]}")

    print()
    print("Keterangan: 1 tanda # = 0.5 C (mulai dari 20 C)")

def ubah_data():
    judul("UBAH SUHU HARIAN")
    cetak_tabel()
    nomor = baca_bulat("Masukkan nomor hari yang diubah : ")

    if nomor == "":
        info("Dibatalkan, tidak ada data yang diubah.")
        return

    try:
        if nomor < 1 or nomor > len(daftar_hari):
            raise IndexError("nomor " + str(nomor) + " tidak ada dalam data")

        hari = daftar_hari[nomor - 1]
        suhu_lama = daftar_suhu[nomor - 1]
        print("Hari terpilih :", hari, "(suhu saat ini", suhu_lama, "C)")
        suhu_baru = baca_desimal("Masukkan suhu baru (C) [Enter = batal] : ")

        if suhu_baru == "":
            info("Dibatalkan, suhu " + hari + " tetap " + str(suhu_lama) + " C.")
        elif suhu_baru < -10 or suhu_baru > 50:
            gagal("Suhu harus antara -10 sampai 50 C!")
        else:
            suhu_baru = round(suhu_baru, 1)
            daftar_suhu[nomor - 1] = suhu_baru
            sukses(f"Suhu {hari} diubah dari {suhu_lama} C menjadi {suhu_baru} C ({kategori_suhu(suhu_baru)}).")
    except IndexError as pesan:
        gagal("Gagal mengubah, " + str(pesan) + ".")
    finally:
        print("(proses ubah data selesai)")

def cari_hari(hari_dicari):
    for i in range(len(daftar_hari)):
        if daftar_hari[i].lower() == hari_dicari.lower():
            return i
    return -1

def menu_pencarian():
    judul("CARI DATA HARI")
    hari_dicari = input("Masukkan hari yang dicari : ").strip()
    posisi = cari_hari(hari_dicari)

    if posisi == -1:
        gagal("Data " + hari_dicari + " tidak ditemukan.")
    else:
        sukses("Data ditemukan pada urutan ke-" + str(posisi + 1))
        suhu = daftar_suhu[posisi]
        kotak([
            "Hari     : " + daftar_hari[posisi],
            "Suhu     : " + str(suhu) + " C",
            "Kategori : " + kategori_suhu(suhu),
        ])

def urutkan_data(urutan):
    n = len(daftar_suhu)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if urutan == "naik":
                perlu_tukar = daftar_suhu[j] > daftar_suhu[j + 1]
            else:
                perlu_tukar = daftar_suhu[j] < daftar_suhu[j + 1]

            if perlu_tukar:
                temp = daftar_suhu[j]
                daftar_suhu[j] = daftar_suhu[j + 1]
                daftar_suhu[j + 1] = temp
                temp = daftar_hari[j]
                daftar_hari[j] = daftar_hari[j + 1]
                daftar_hari[j + 1] = temp

def menu_pengurutan():
    judul("URUTKAN DATA BERDASARKAN SUHU")
    print("  [1] Dari terdingin ke terpanas")
    print("  [2] Dari terpanas ke terdingin")
    garis("-")
    pilihan = input("Pilih (1/2) : ")

    if pilihan == "1":
        urutkan_data("naik")
        sukses("Data berhasil diurutkan dari terdingin ke terpanas.")
        tampilkan_data()
    elif pilihan == "2":
        urutkan_data("turun")
        sukses("Data berhasil diurutkan dari terpanas ke terdingin.")
        tampilkan_data()
    else:
        gagal("Pilihan tidak valid!")

def hitung_statistik():
    judul("STATISTIK DAN KESIMPULAN")
    try:
        total = 0
        for suhu in daftar_suhu:
            total = total + suhu

        rata_rata = total / len(daftar_suhu)

        pos_tertinggi = 0
        pos_terendah = 0
        for i in range(len(daftar_suhu)):
            if daftar_suhu[i] > daftar_suhu[pos_tertinggi]:
                pos_tertinggi = i
            if daftar_suhu[i] < daftar_suhu[pos_terendah]:
                pos_terendah = i

        jml_sejuk = 0
        jml_hangat = 0
        jml_panas = 0
        jml_sangat_panas = 0
        for suhu in daftar_suhu:
            kategori = kategori_suhu(suhu)
            if kategori == "Sejuk":
                jml_sejuk = jml_sejuk + 1
            elif kategori == "Hangat":
                jml_hangat = jml_hangat + 1
            elif kategori == "Panas":
                jml_panas = jml_panas + 1
            else:
                jml_sangat_panas = jml_sangat_panas + 1
    except ZeroDivisionError:
        gagal("Data masih kosong, tambahkan data dulu.")
    else:
        tertinggi = daftar_suhu[pos_tertinggi]
        terendah = daftar_suhu[pos_terendah]
        kategori_rata = kategori_suhu(rata_rata)

        print("Jumlah data      :", len(daftar_suhu), "hari")
        print("Rata-rata        :", round(rata_rata, 2), "C")
        print("Suhu tertinggi   :", tertinggi, "C (" + daftar_hari[pos_tertinggi] + ")")
        print("Suhu terendah    :", terendah, "C (" + daftar_hari[pos_terendah] + ")")
        print("Selisih          :", round(tertinggi - terendah, 1), "C")
        garis("-")
        print("Sebaran kategori :")
        print("  Sejuk          :", jml_sejuk, "hari")
        print("  Hangat         :", jml_hangat, "hari")
        print("  Panas          :", jml_panas, "hari")
        print("  Sangat Panas   :", jml_sangat_panas, "hari")
        garis("-")
        print("Kesimpulan       : Suhu rata-rata tergolong", kategori_rata.upper())
        print("Saran            :", saran_cuaca(kategori_rata))

def jumlah_rekursif(data, n):
    if n == 0:
        return 0
    return data[n - 1] + jumlah_rekursif(data, n - 1)

def tertinggi_rekursif(data, n):
    if n == 1:
        return data[0]
    sisa = tertinggi_rekursif(data, n - 1)
    if data[n - 1] > sisa:
        return data[n - 1]
    else:
        return sisa

def menu_rekursif():
    judul("HITUNG REKURSIF")
    n = len(daftar_suhu)

    if n == 0:
        info("Data masih kosong.")
    else:
        total = jumlah_rekursif(daftar_suhu, n)
        tertinggi = tertinggi_rekursif(daftar_suhu, n)
        rata_rata = total / n
        kotak([
            "Total semua suhu : " + str(round(total, 1)) + " C",
            "Suhu tertinggi   : " + str(tertinggi) + " C",
            "Rata-rata        : " + str(round(rata_rata, 2)) + " C",
        ])
        print("(dihitung memakai fungsi rekursif)")

def baris_tipe(nama_variabel, nilai):
    print(f"{nama_variabel:<14}{str(nilai):<24}{type(nilai)}")

def tampilkan_tipe_data():
    kota = "Jakarta"              
    jumlah_hari = 7                   
    suhu_rata = 30.2                 
    sensor_aktif = True               
    contoh_suhu = [28.5, 31.0, 29.5]

    judul("CONTOH TIPE DATA")
    print(f"{'Variabel':<14}{'Nilai':<24}{'Tipe'}")
    garis("-")
    baris_tipe("kota", kota)
    baris_tipe("jumlah_hari", jumlah_hari)
    baris_tipe("suhu_rata", suhu_rata)
    baris_tipe("sensor_aktif", sensor_aktif)
    baris_tipe("contoh_suhu", contoh_suhu)

def tampilkan_menu():
    print()
    garis("=")
    print("PENCATAT SUHU HARIAN".center(LEBAR))
    print(("Data tersimpan: " + str(len(daftar_hari)) + " hari").center(LEBAR))
    garis("=")
    print("  [1] Tampilkan data suhu (tabel)")
    print("  [2] Tampilkan grafik suhu")
    print("  [3] Ubah suhu harian")
    print("  [4] Cari data hari")
    print("  [5] Urutkan data")
    print("  [6] Statistik dan kesimpulan")
    print("  [7] Hitung rekursif")
    print("  [8] Contoh tipe data")
    print("  [0] Keluar")
    garis("-")

def main():
    judul("SELAMAT DATANG")
    print("Program Pencatat Suhu Harian".center(LEBAR))
    print("UAS Dasar Pemrograman".center(LEBAR))

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (0-8) : ")

        if pilihan == "1":
            tampilkan_data()
        elif pilihan == "2":
            tampilkan_grafik()
        elif pilihan == "3":
            ubah_data()
        elif pilihan == "4":
            menu_pencarian()
        elif pilihan == "5":
            menu_pengurutan()
        elif pilihan == "6":
            hitung_statistik()
        elif pilihan == "7":
            menu_rekursif()
        elif pilihan == "8":
            tampilkan_tipe_data()
        elif pilihan == "0":
            judul("TERIMA KASIH")
            print("Program selesai. Sampai jumpa!".center(LEBAR))
            break
        else:
            gagal("Pilihan tidak valid, pilih angka 0-8!")
            continue

        jeda()

while True:
    try:
        main()
        break 
    except (KeyboardInterrupt, EOFError):
        clear_screen()
        info("Dibatalkan, kembali ke awal.")

