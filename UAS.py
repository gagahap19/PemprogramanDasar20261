"""Sistem Pendataan Barang Bersejarah Museum (aplikasi konsol satu file)."""

from datetime import datetime
from decimal import Decimal, InvalidOperation
import sys


KAPASITAS_MAKS = 50
INT32_MIN = -(2**31)
INT32_MAX = 2**31 - 1

# Setiap status memakai angka bit yang berbeda: 1, 2, dan 4.
FLAG_DIPAMERKAN = 1 << 0
FLAG_RESTORASI = 1 << 1
FLAG_DIDIGITALISASI = 1 << 2


def buat_barang(kode, nama, tahun, asal, bahan, nilai, flags=0):
    """Membuat satu record barang dan mengembalikannya ke pemanggil."""
    return {
        "kode": kode,
        "nama": nama,
        "tahun": tahun,
        "asal": asal,
        "bahan": bahan,
        "nilai": nilai,
        "flags": flags,
    }


def data_awal():
    """Daftar barang awal: satu dictionary untuk satu barang."""
    return [
        buat_barang(
            "M-001", "Keris Majapahit", 1350, "Jawa Timur", "Besi dan pamor",
            Decimal("12500000.00"), FLAG_DIPAMERKAN | FLAG_DIDIGITALISASI,
        ),
        buat_barang(
            "M-002", "Naskah Babad", 1780, "Yogyakarta", "Kertas daluang",
            Decimal("8200000.00"), FLAG_RESTORASI,
        ),
        buat_barang(
            "M-003", "Nekara Perunggu", 900, "Nusa Tenggara", "Perunggu",
            Decimal("17850000.00"), FLAG_DIPAMERKAN,
        ),
    ]


def manipulasi_teks(teks):
    """Contoh manipulasi string sebagai list karakter."""
    karakter = list(teks.strip())
    for indeks in range(len(karakter)):
        if karakter[indeks].isspace():
            karakter[indeks] = " "
    return "".join(karakter).strip()


def baca_teks(pesan, batas):
    while True:
        teks = manipulasi_teks(input(pesan))
        if teks and len(teks) <= batas:
            return teks
        print("Input tidak boleh kosong dan maksimal", batas, "karakter.")


def baca_bilangan_bulat(pesan, minimum, maksimum):
    while True:
        try:
            nilai = int(input(pesan))
        except ValueError:
            print("Masukkan bilangan bulat yang valid.")
            continue
        if minimum <= nilai <= maksimum:
            return nilai
        print("Nilai harus berada dalam rentang", minimum, "sampai", maksimum)


def baca_nilai(pesan):
    # Decimal menjaga angka uang tetap akurat, tidak seperti float.
    while True:
        try:
            nilai = Decimal(input(pesan).strip())
        except (InvalidOperation, ValueError):
            print("Masukkan angka yang valid, misalnya 1250000.50.")
            continue
        if nilai.is_finite() and 0 < nilai <= INT32_MAX:
            return nilai
        print("Nilai harus minimal Rp 0.01 dan maksimal Rp {:,}.".format(INT32_MAX))


def format_rupiah(nilai):
    return "Rp {:,.2f}".format(nilai)


def nama_flags(flags):
    # Operator & memeriksa apakah bit status tertentu sedang aktif.
    status = []
    if flags & FLAG_DIPAMERKAN:
        status.append("Dipamerkan")
    if flags & FLAG_RESTORASI:
        status.append("Restorasi")
    if flags & FLAG_DIDIGITALISASI:
        status.append("Digital")
    return ", ".join(status) if status else "Belum ditandai"


def tampilkan_matriks(judul, matriks):
    """Mencetak matriks dua dimensi dengan lebar kolom yang rapi."""
    if not matriks:
        print("Belum ada data.")
        return

    # Loop bersarang mencari lebar terbesar untuk setiap kolom.
    lebar_kolom = [0] * len(matriks[0])
    for baris in matriks:
        for kolom in range(len(baris)):
            if len(str(baris[kolom])) > lebar_kolom[kolom]:
                lebar_kolom[kolom] = len(str(baris[kolom]))

    print("\n" + judul)
    for nomor_baris in range(len(matriks)):
        teks_baris = []
        for kolom in range(len(matriks[nomor_baris])):
            teks_baris.append(
                str(matriks[nomor_baris][kolom]).ljust(lebar_kolom[kolom])
            )
        print(" | ".join(teks_baris))
        if nomor_baris == 0:
            garis = "-+-".join("-" * ukuran for ukuran in lebar_kolom)
            print(garis)


def tampilkan_barang(items):
    if not items:
        print("Belum ada barang yang tercatat.")
        return

    matriks = [["Kode", "Nama barang", "Tahun", "Asal", "Bahan", "Nilai", "Status"]]
    for barang in items:
        matriks.append([
            barang["kode"],
            barang["nama"],
            str(barang["tahun"]),
            barang["asal"],
            barang["bahan"],
            format_rupiah(barang["nilai"]),
            nama_flags(barang["flags"]),
        ])
    tampilkan_matriks("DAFTAR KOLEKSI MUSEUM", matriks)


def cari_linear(items, kata_kunci):
    """Linear Search: mencari barang satu per satu dari awal."""
    target = kata_kunci.lower()
    for barang in items:
        if target in barang["kode"].lower():
            return barang
        if target in barang["nama"].lower():
            return barang
        if target in barang["asal"].lower():
            return barang
        if target in barang["bahan"].lower():
            return barang
    return None


def bubble_sort(items, kunci):
    """Bubble Sort: tukar dua barang bersebelahan jika urutannya salah."""
    for akhir in range(len(items) - 1, 0, -1):
        ada_perubahan = False
        for indeks in range(akhir):
            if items[indeks][kunci] > items[indeks + 1][kunci]:
                items[indeks], items[indeks + 1] = items[indeks + 1], items[indeks]
                ada_perubahan = True
        if not ada_perubahan:
            break
    return items


def selection_sort(items, kunci):
    """Selection Sort: pilih barang terkecil untuk setiap posisi."""
    for awal in range(len(items) - 1):
        indeks_terkecil = awal
        for indeks in range(awal + 1, len(items)):
            if items[indeks][kunci] < items[indeks_terkecil][kunci]:
                indeks_terkecil = indeks
        items[awal], items[indeks_terkecil] = items[indeks_terkecil], items[awal]
    return items


def total_nilai_rekursif(items, indeks=0):
    """Base case menghentikan rekursi saat semua barang sudah dijumlahkan."""
    if indeks >= len(items):
        return Decimal("0")
    return items[indeks]["nilai"] + total_nilai_rekursif(items, indeks + 1)


def menu():
    print(
        "\n=== SISTEM PENDATAAN BARANG BERSEJARAH ===\n"
        "1. Tampilkan semua barang\n"
        "2. Tambah barang\n"
        "3. Cari barang (Linear Search)\n"
        "4. Urutkan barang\n"
        "5. Ringkasan dan total nilai (rekursif)\n"
        "6. Ubah flag status barang\n"
        "7. Demo konsep tipe data dan operator\n"
        "0. Keluar"
    )
    # while True lalu break meniru do-while: input selalu diminta minimal sekali.
    while True:
        pilihan = input("Pilih menu: ").strip()
        if pilihan in ("0", "1", "2", "3", "4", "5", "6", "7"):
            return pilihan
        print("Pilihan tidak tersedia.")


def tambah_barang(items):
    if len(items) >= KAPASITAS_MAKS:
        print("Kapasitas penuh:", KAPASITAS_MAKS, "barang.")
        return

    kode = baca_teks("Kode barang: ", 12).upper()
    for barang in items:
        if barang["kode"].lower() == kode.lower():
            print("Kode sudah digunakan.")
            return

    nama = baca_teks("Nama barang: ", 60)
    tahun = baca_bilangan_bulat("Perkiraan tahun pembuatan: ", 1, datetime.now().year)
    asal = baca_teks("Asal/daerah: ", 40)
    bahan = baca_teks("Bahan: ", 40)
    nilai = baca_nilai("Estimasi nilai (Rp): ")
    items.append(buat_barang(kode, nama, tahun, asal, bahan, nilai))
    print("Barang berhasil ditambahkan.")


def cari_barang(items):
    kata_kunci = baca_teks("Masukkan kode, nama, asal, atau bahan: ", 60)
    barang = cari_linear(items, kata_kunci)
    if barang is None:
        print("Barang tidak ditemukan.")
    else:
        tampilkan_barang([barang])


def urutkan_barang(items):
    if not items:
        print("Belum ada data untuk diurutkan.")
        return

    print("Urut berdasarkan: 1) Nama  2) Tahun  3) Nilai")
    pilihan = baca_bilangan_bulat("Pilihan: ", 1, 3)
    if pilihan == 1:
        kunci = "nama"
        bubble_sort(items, kunci)
        algoritma = "Bubble Sort"
    elif pilihan == 2:
        kunci = "tahun"
        selection_sort(items, kunci)
        algoritma = "Selection Sort"
    else:
        kunci = "nilai"
        selection_sort(items, kunci)
        algoritma = "Selection Sort"
    print("Data diurutkan dengan", algoritma + ".")
    tampilkan_barang(items)


def ringkasan(items):
    total = total_nilai_rekursif(items)
    rerata = total / len(items) if items else Decimal("0")
    print("\nJumlah barang:", len(items), "/", KAPASITAS_MAKS)
    print("Total estimasi nilai:", format_rupiah(total))
    print("Rata-rata nilai:", format_rupiah(rerata))


def ubah_flag(items):
    if not items:
        print("Belum ada barang.")
        return
    tampilkan_barang(items)
    kode = baca_teks("Kode barang yang akan diubah: ", 12)
    barang = None
    for item in items:
        if item["kode"].lower() == kode.lower():
            barang = item
            break
    if barang is None:
        print("Kode tidak ditemukan.")
        return

    print("1) Dipamerkan  2) Perlu restorasi  3) Sudah didigitalisasi")
    bit = baca_bilangan_bulat("Pilih flag: ", 1, 3)
    if bit == 1:
        mask = FLAG_DIPAMERKAN
    elif bit == 2:
        mask = FLAG_RESTORASI
    else:
        mask = FLAG_DIDIGITALISASI
    if barang["flags"] & mask:
        barang["flags"] &= ~mask
        aksi = "dihapus"
    else:
        barang["flags"] |= mask
        aksi = "diaktifkan"
    print("Flag berhasil", aksi + ".", nama_flags(barang["flags"]))


def demo_konsep():
    bilangan = 7
    pecahan = 2.5
    hasil_implisit = bilangan + pecahan
    hasil_eksplisit = int(pecahan)
    dinamis = 25
    tipe_awal = type(dinamis).__name__
    dinamis = "dua puluh lima"
    kondisi = ((bilangan + 3) * 2 > 10) and ((FLAG_DIPAMERKAN & 1) != 0)
    hasil_float = 0.1 + 0.2

    print("\nDEMO TIPE DATA, KONVERSI, DAN OPERATOR")
    print("Konversi implisit int + float:", hasil_implisit, type(hasil_implisit).__name__)
    print("Konversi eksplisit int(2.5):", hasil_eksplisit)
    print("Variabel dinamis:", tipe_awal, "->", type(dinamis).__name__, "=", dinamis)
    print("Urutan operasi dengan tanda kurung:", kondisi)
    print("Flag bitwise dipamerkan (1 & 1):", FLAG_DIPAMERKAN & 1)
    print("Float 0.1 + 0.2:", repr(hasil_float), "(tidak selalu tepat desimal)")
    print("Decimal 0.1 + 0.2:", Decimal("0.1") + Decimal("0.2"))
    print("Rentang int32 konvensional:", INT32_MIN, "sampai", INT32_MAX)
    print("sys.maxsize pada interpreter ini:", sys.maxsize)
    print("Float maksimum:", sys.float_info.max)
    print("Python int tidak dibatasi int32; aplikasi memeriksa batas kapasitasnya sendiri.")
    print("Dispatcher menu memakai label teks, sebagai simulasi goto yang terkendali.")
    print("Parameter fungsi menjadi variabel lokal; return mengirim hasil kembali.")


def jalankan():
    items = data_awal()
    label = "MENU"

    # Python tidak punya goto. Variabel label dipakai untuk berpindah ke bagian program.
    while label != "KELUAR":
        if label == "MENU":
            pilihan = menu()
            if pilihan == "0":
                label = "KELUAR"
            elif pilihan == "1":
                label = "TAMPIL"
            elif pilihan == "2":
                label = "TAMBAH"
            elif pilihan == "3":
                label = "CARI"
            elif pilihan == "4":
                label = "URUT"
            elif pilihan == "5":
                label = "RINGKAS"
            elif pilihan == "6":
                label = "FLAG"
            else:
                label = "DEMO"
        elif label == "TAMPIL":
            tampilkan_barang(items)
            label = "MENU"
        elif label == "TAMBAH":
            tambah_barang(items)
            label = "MENU"
        elif label == "CARI":
            cari_barang(items)
            label = "MENU"
        elif label == "URUT":
            urutkan_barang(items)
            label = "MENU"
        elif label == "RINGKAS":
            ringkasan(items)
            label = "MENU"
        elif label == "FLAG":
            ubah_flag(items)
            label = "MENU"
        elif label == "DEMO":
            demo_konsep()
            label = "MENU"
        else:
            print("Label alur tidak dikenal; kembali ke menu.")
            label = "MENU"

    print("Terima kasih telah menggunakan sistem museum.")


if __name__ == "__main__":
    jalankan()