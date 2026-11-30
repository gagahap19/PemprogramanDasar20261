import math
import os
import sys

KAPASITAS = 20
PANJANG_JUDUL = 60
BATAS_INT = 2**31 - 1

FLAG_TERSEDIA = 1 << 0
FLAG_BESTSELLER = 1 << 1

# Matriks buku: [stok, jumlah terjual, rating x 10]
judul = [""] * KAPASITAS
matriks_buku = [[0, 0, 0] for _ in range(KAPASITAS)]
harga = [0.0] * KAPASITAS
status = [0] * KAPASITAS
jumlah_buku = 2

# Data contoh awal
judul[0] = "Laskar Pelangi"
matriks_buku[0] = [12, 35, 90]
harga[0] = 85000.0
status[0] = FLAG_TERSEDIA | FLAG_BESTSELLER

judul[1] = "Bumi"
matriks_buku[1] = [8, 20, 85]
harga[1] = 92000.0
status[1] = FLAG_TERSEDIA


def bersihkan_layar():
    """Membersihkan layar Windows atau macOS/Linux."""
    perintah = "cls" if os.name == "nt" else "clear"
    os.system(perintah)


def jeda():
    input("\nTekan Enter untuk kembali ke menu...")


def baca_bilangan_bulat(pesan):
    while True:
        try:
            nilai = int(input(pesan))
            if -(2**31) <= nilai <= BATAS_INT:
                return nilai
            print(f"Angka harus antara {-2**31} dan {BATAS_INT}.")
        except ValueError:
            print("Masukkan bilangan bulat yang benar.")


def baca_rating():
    while True:
        try:
            nilai = float(input("Rating (0-10, boleh desimal): "))
            if math.isfinite(nilai) and 0 <= nilai <= 10:
                return nilai
            print("Rating harus antara 0 dan 10.")
        except ValueError:
            print("Masukkan angka rating yang benar.")


def baca_harga(pesan):
    while True:
        try:
            nilai = float(input(pesan))
            if math.isfinite(nilai) and 0 <= nilai <= sys.float_info.max:
                return nilai
            print("Harga harus berupa angka terbatas dan tidak negatif.")
        except ValueError:
            print("Masukkan angka yang benar, misalnya 85000.50.")


def format_rupiah(nilai):
    return f"Rp{nilai:,.2f}"


def tampilkan_buku():
    if jumlah_buku == 0:
        print("Katalog masih kosong.")
        return

    print("DAFTAR BUKU")
    print(
        f"{'No':<4}{'Judul':<30}{'Stok':>7}"
        f"{'Terjual':>10}{'Rating':>10}{'Harga':>18}  Status"
    )
    print("-" * 95)

    # for menelusuri buku; nested loop menelusuri kolom matriks.
    for i in range(jumlah_buku):
        nilai_kolom = []

        for kolom in range(3):
            nilai_kolom.append(matriks_buku[i][kolom])

        stok_buku, terjual, rating_x10 = nilai_kolom
        rating = float(rating_x10) / 10.0

        label_status = (
            "Tersedia" if status[i] & FLAG_TERSEDIA else "Habis"
        )
        if status[i] & FLAG_BESTSELLER:
            label_status += ", Bestseller"

        print(
            f"{i + 1:<4}{judul[i]:<30}{stok_buku:>7}{terjual:>10}"
            f"{rating:>9.1f}/10{format_rupiah(harga[i]):>18}  "
            f"{label_status}"
        )


def tambah_buku():
    global jumlah_buku

    if jumlah_buku >= KAPASITAS:
        print(f"Katalog penuh. Kapasitas maksimal {KAPASITAS} buku.")
        return

    nama = input("Judul buku: ").strip()[:PANJANG_JUDUL - 1]
    if not nama:
        print("Judul tidak boleh kosong.")
        return

    stok_buku = baca_bilangan_bulat("Stok: ")
    terjual = baca_bilangan_bulat("Jumlah terjual: ")
    rating_asli = baca_rating()
    harga_buku = baca_harga("Harga: Rp")

    if stok_buku < 0 or terjual < 0:
        print("Stok dan jumlah terjual tidak boleh negatif.")
        return

    if stok_buku > BATAS_INT - terjual:
        print("Jumlah stok dan terjual melewati batas integer.")
        return

    judul[jumlah_buku] = nama
    matriks_buku[jumlah_buku] = [
        stok_buku,
        terjual,
        int(rating_asli * 10),
    ]
    harga[jumlah_buku] = float(harga_buku)

    status[jumlah_buku] = 0
    if stok_buku > 0:
        status[jumlah_buku] |= FLAG_TERSEDIA

    jawaban = input("Bestseller? (y/n): ").strip().lower()
    if jawaban == "y":
        status[jumlah_buku] |= FLAG_BESTSELLER

    jumlah_buku += 1
    print("Buku berhasil ditambahkan.")


def linear_search(kata_kunci):
    # Linear Search: memeriksa judul satu per satu.
    for i in range(jumlah_buku):
        if judul[i].casefold() == kata_kunci.strip().casefold():
            return i
    return -1


def cari_buku():
    kata_kunci = input("Judul yang dicari: ").strip()
    indeks = linear_search(kata_kunci)

    if indeks == -1:
        print("Buku tidak ditemukan.")
    else:
        print(f"Buku ditemukan: {judul[indeks]}")
        print(f"Stok: {matriks_buku[indeks][0]}")
        print(f"Harga: {format_rupiah(harga[indeks])}")


def tukar_buku(indeks_a, indeks_b):
    # Tukar semua data agar tetap cocok dengan judul bukunya.
    judul[indeks_a], judul[indeks_b] = judul[indeks_b], judul[indeks_a]
    matriks_buku[indeks_a], matriks_buku[indeks_b] = (
        matriks_buku[indeks_b],
        matriks_buku[indeks_a],
    )
    harga[indeks_a], harga[indeks_b] = harga[indeks_b], harga[indeks_a]
    status[indeks_a], status[indeks_b] = status[indeks_b], status[indeks_a]


def bubble_sort_judul():
    # Bubble Sort untuk mengurutkan judul A-Z.
    for i in range(jumlah_buku - 1):
        for j in range(jumlah_buku - 1 - i):
            if judul[j].casefold() > judul[j + 1].casefold():
                tukar_buku(j, j + 1)


def selection_sort_stok():
    # Selection Sort untuk mengurutkan stok terbesar ke terkecil.
    for i in range(jumlah_buku - 1):
        indeks_terbesar = i

        for j in range(i + 1, jumlah_buku):
            if matriks_buku[j][0] > matriks_buku[indeks_terbesar][0]:
                indeks_terbesar = j

        if indeks_terbesar != i:
            tukar_buku(i, indeks_terbesar)


def total_stok_rekursif(indeks=0):
    # Base case menghentikan rekursi.
    if indeks >= jumlah_buku:
        return 0

    return matriks_buku[indeks][0] + total_stok_rekursif(indeks + 1)


def hitung_rata_rata_harga():
    if jumlah_buku == 0:
        return 0.0

    total = 0.0
    for i in range(jumlah_buku):
        total += harga[i]

    return total / jumlah_buku


def menu():
    # while True menampilkan menu dahulu, lalu memeriksa pilihan keluar.
    while True:
        bersihkan_layar()

        print("=== KATALOG TOKO BUKU ===")
        print("1. Tampilkan buku")
        print("2. Tambah buku")
        print("3. Cari buku (Linear Search)")
        print("4. Urutkan judul (Bubble Sort)")
        print("5. Urutkan stok (Selection Sort)")
        print("6. Hitung total stok (rekursif)")
        print("7. Hitung rata-rata harga")
        print("0. Keluar")

        pilihan = input("\nPilihan: ").strip()

        if pilihan == "1":
            bersihkan_layar()
            tampilkan_buku()
            jeda()

        elif pilihan == "2":
            bersihkan_layar()
            tambah_buku()
            jeda()

        elif pilihan == "3":
            bersihkan_layar()
            cari_buku()
            jeda()

        elif pilihan == "4":
            bersihkan_layar()
            bubble_sort_judul()
            print("Pengurutan judul selesai.\n")
            tampilkan_buku()
            jeda()

        elif pilihan == "5":
            bersihkan_layar()
            selection_sort_stok()
            print("Pengurutan stok selesai.\n")
            tampilkan_buku()
            jeda()

        elif pilihan == "6":
            bersihkan_layar()
            print(f"Total stok: {total_stok_rekursif()} buku.")
            jeda()

        elif pilihan == "7":
            bersihkan_layar()
            rata_rata = hitung_rata_rata_harga()
            print(f"Rata-rata harga: {format_rupiah(rata_rata)}")
            jeda()

        elif pilihan == "0":
            bersihkan_layar()
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid.")
            jeda()


def main():
    menu()


if __name__ == "__main__":
    main()