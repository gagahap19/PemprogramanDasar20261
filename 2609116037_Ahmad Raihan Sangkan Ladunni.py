import random

# pilihan utama (array 1D) & tabel aturan [pemain][komputer] (matriks 2D)
# 0 = seri, 1 = menang, 2 = kalah
pilihan_main = ["Batu", "Gunting", "Kertas"]
tabel_aturan = [
    [0, 1, 2],
    [2, 0, 1],
    [1, 2, 0],
]
teks_hasil = ["SERI", "MENANG", "KALAH"]

# flag bitmask buat nyatet status permainan
FLAG_SUDAH_MAIN = 1
FLAG_PERNAH_MENANG = 2
status_flag = 0

# nyimpen data tiap ronde: [ronde, pilihan_pemain, pilihan_bot, kode_hasil, skor]
data_ronde = []


def buat_char_array(teks, panjang=8):
    # bikin array karakter dengan penanda akhir '\0'
    wadah = ["\0"] * panjang
    batas = min(len(teks), panjang - 1)
    for i in range(batas):
        wadah[i] = teks[i]
    return wadah


def baca_char_array(wadah):
    hasil = ""
    for huruf in wadah:
        if huruf == "\0":
            break
        hasil += huruf
    return hasil


def cek_batas_dan_float(angka_bulat, angka_pecahan):
    # cek batas int 32-bit dan rapikan presisi angka desimal
    aman_int32 = -2147483648 <= angka_bulat <= 2147483647
    pecahan_rapi = round(angka_pecahan * 100) / 100.0
    return aman_int32, pecahan_rapi


def hitung_bonus_rekursif(ronde_ke):
    # base case: berhenti kalau ronde sudah 0 atau kurang
    if ronde_ke <= 0:
        return 0.0
    return (ronde_ke * 0.5) + hitung_bonus_rekursif(ronde_ke - 1)


def cari_hasil_ronde(kumpulan_data, target):
    # linear search: cek satu per satu dari awal sampai akhir
    cocok = []
    for idx in range(len(kumpulan_data)):
        kode = kumpulan_data[idx][3]
        if teks_hasil[kode] == target.upper():
            cocok.append(idx)
    return cocok


def urut_ronde_bubble(kumpulan_data):
    # salin dulu biar data asli nggak ikut berubah
    salinan = [baris[:] for baris in kumpulan_data]
    n = len(salinan)
    for i in range(n):
        for j in range(0, n - i - 1):
            if salinan[j][0] > salinan[j + 1][0]:
                salinan[j], salinan[j + 1] = salinan[j + 1], salinan[j]
    return salinan


def urut_skor_selection(kumpulan_data):
    salinan = [baris[:] for baris in kumpulan_data]
    n = len(salinan)
    for i in range(n):
        posisi_terbesar = i
        for j in range(i + 1, n):
            if salinan[j][4] > salinan[posisi_terbesar][4]:
                posisi_terbesar = j
        salinan[i], salinan[posisi_terbesar] = salinan[posisi_terbesar], salinan[i]
    return salinan


def cetak_tabel(judul, kumpulan_data):
    lebar_kolom = [6, 9, 9, 8, 6]
    print(f"\n--- {judul} ---")
    print(f"{'Ronde':<6} {'Pemain':<9} {'Bot':<9} {'Hasil':<8} {'Skor':<6}")
    # loop luar untuk baris, loop dalam untuk menyusun kolom
    for baris in kumpulan_data:
        isi_baris = [
            str(baris[0]),
            pilihan_main[baris[1]],
            pilihan_main[baris[2]],
            teks_hasil[baris[3]],
            f"{baris[4]:.2f}",
        ]
        teks_baris = ""
        for kolom_idx, nilai_kolom in enumerate(isi_baris):
            teks_baris += f"{nilai_kolom:<{lebar_kolom[kolom_idx]}} "
        print(teks_baris.rstrip())


def main_satu_ronde(nomor_ronde):
    global status_flag

    # pola mirip do-while: minimal tanya sekali, ulang kalau salah input
    while True:
        input_user = input("Pilih (1=Batu, 2=Gunting, 3=Kertas): ").strip()
        if input_user in ("1", "2", "3"):
            pilihan_p = int(input_user) - 1
            break
        print("Pilihan harus 1, 2, atau 3 ya.")

    pilihan_b = random.randint(0, 2)
    kode_hasil = tabel_aturan[pilihan_p][pilihan_b]

    if kode_hasil == 1:
        poin_awal = 1.0
    elif kode_hasil == 0:
        poin_awal = 0.5
    else:
        poin_awal = 0.0

    # perkalian jalan duluan sebelum penjumlahan/pengurangan
    _, skor_akhir = cek_batas_dan_float(nomor_ronde, poin_awal + nomor_ronde * 0.1 - 0.05)

    status_flag = status_flag | FLAG_SUDAH_MAIN
    if kode_hasil == 1:
        status_flag = status_flag | FLAG_PERNAH_MENANG

    data_ronde.append([nomor_ronde, pilihan_p, pilihan_b, kode_hasil, skor_akhir])
    print(
        f"Ronde {nomor_ronde}: {pilihan_main[pilihan_p]} vs {pilihan_main[pilihan_b]} "
        f"-> {teks_hasil[kode_hasil]} (Skor: {skor_akhir:.2f})"
    )


def jalankan_program():
    # label sederhana buat ngatur alur menu seperti goto terkontrol
    label_aktif = "MENU"
    while label_aktif != "SELESAI":
        if label_aktif == "MENU":
            print("\n1.Main  2.Tabel  3.Cari  4.Urut  5.Info  6.Keluar")
            pilih_menu = input("Pilih menu: ").strip()
            if pilih_menu == "1":
                label_aktif = "MAIN"
            elif pilih_menu == "2":
                label_aktif = "TABEL"
            elif pilih_menu == "3":
                label_aktif = "CARI"
            elif pilih_menu == "4":
                label_aktif = "URUT"
            elif pilih_menu == "5":
                label_aktif = "INFO"
            elif pilih_menu == "6":
                label_aktif = "SELESAI"
            else:
                print("Menu nggak ada, coba lagi.")
                label_aktif = "MENU"

        elif label_aktif == "MAIN":
            banyak_ronde = input("Mau main berapa ronde? ").strip()
            if banyak_ronde.isdigit() and int(banyak_ronde) > 0:
                for _ in range(int(banyak_ronde)):
                    ronde_sekarang = len(data_ronde) + 1
                    main_satu_ronde(ronde_sekarang)
            else:
                print("Masukkan angka bulat lebih dari 0.")
            label_aktif = "MENU"

        elif label_aktif == "TABEL":
            cetak_tabel("RIWAYAT PERMAINAN", data_ronde)
            label_aktif = "MENU"

        elif label_aktif == "CARI":
            kata_cari = input("Cari hasil (MENANG/SERI/KALAH): ").strip()
            hasil_cari = cari_hasil_ronde(data_ronde, kata_cari)
            print("Indeks yang cocok:", hasil_cari)
            label_aktif = "MENU"

        elif label_aktif == "URUT":
            cetak_tabel("URUT RONDE (BUBBLE SORT)", urut_ronde_bubble(data_ronde))
            cetak_tabel("URUT SKOR (SELECTION SORT)", urut_skor_selection(data_ronde))
            label_aktif = "MENU"

        elif label_aktif == "INFO":
            arr_karakter = buat_char_array("BatuKertas", 8)
            cek_int, cek_float = cek_batas_dan_float(len(data_ronde) + 1, 0.1 + 0.2)

            # contoh perubahan tipe variabel secara dinamis + casting
            variabel_uji = 10
            tipe_awal = type(variabel_uji).__name__
            variabel_uji = variabel_uji + 2.5
            tipe_kedua = type(variabel_uji).__name__
            variabel_uji = str(variabel_uji)
            tipe_ketiga = type(variabel_uji).__name__

            ronde_hitung = max(1, len(data_ronde))
            bonus = hitung_bonus_rekursif(ronde_hitung)

            print(
                f"Int32 aman={cek_int} | Float rapi={cek_float:.2f} | "
                f"Flag={status_flag:02b} | Bonus rekursif={bonus:.2f}"
            )
            print(f"Char array={arr_karakter} -> '{baca_char_array(arr_karakter)}'")
            print(f"Tipe dinamis: {tipe_awal} -> {tipe_kedua} -> {tipe_ketiga} ('{variabel_uji}')")
            label_aktif = "MENU"


if __name__ == "__main__":
    jalankan_program()
