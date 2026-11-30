# --- 1. TIPE DATA & ARRAY ---
# Array (list) berisi tipe data dictionary dengan komponen str, float, dan bool
daftar_mahasiswa = [
    {"nim": "2609116006", "nama": "Tisha Ayu", "nilai": 85.5, "lulus": True},
    {"nim": "2609116007", "nama": "Faizah Nabil", "nilai": 82.0, "lulus": True},
    {"nim": "2609116008", "nama": "Nazwa Dwi", "nilai": 84.0, "lulus": True},
]


# --- 2. FUNCTION & PERCABANGAN ---
def tentukan_predikat(nilai: float) -> str:
    """Menentukan huruf mutu berdasarkan nilai angka (Percabangan)."""
    if nilai >= 85:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 55:
        return "C"
    elif nilai >= 40:
        return "D"
    else:
        return "E"


def tambah_mahasiswa(data: list):
    """Menambahkan data baru ke dalam array."""
    nim = input("Masukkan NIM   : ").strip()
    nama = input("Masukkan Nama  : ").strip()
    nilai = float(input("Masukkan Nilai : "))

    # Tipe data boolean untuk status kelulusan (batas lulus >= 55)
    status_lulus = nilai >= 55

    mahasiswa_baru = {
        "nim": nim,
        "nama": nama,
        "nilai": nilai,
        "lulus": status_lulus,
    }
    data.append(mahasiswa_baru)
    print(f"Data {nama} berhasil ditambahkan!\n")


# --- 3. PENGULANGAN (FOR) ---
def tampilkan_data(data: list):
    """Menampilkan seluruh data mahasiswa dalam format tabel."""
    if not data:
        print("Belum ada data mahasiswa.\n")
        return

    print("\n" + "=" * 62)
    print(f"{'NIM':<10} | {'NAMA':<20} | {'NILAI':<7} | {'GRADE':<5} | {'STATUS'}")
    print("-" * 62)

    for mhs in data:
        grade = tentukan_predikat(mhs["nilai"])
        status = "Lulus" if mhs["lulus"] else "Tidak Lulus"
        print(
            f"{mhs['nim']:<10} | {mhs['nama']:<20} | {mhs['nilai']:<7.1f} | {grade:<5} | {status}"
        )

    print("=" * 62 + "\n")


# --- 4. PENCARIAN (LINEAR SEARCH) ---
def cari_mahasiswa(data: list, target_nim: str):
    """Mencari mahasiswa berdasarkan NIM menggunakan Linear Search."""
    for mhs in data:
        if mhs["nim"] == target_nim:
            status = "Lulus" if mhs["lulus"] else "Tidak Lulus"
            print(
                f"\nDitemukan: {mhs['nama']} | Nilai: {mhs['nilai']} ({tentukan_predikat(mhs['nilai'])}) | {status}\n"
            )
            return
    print(f"\nMahasiswa dengan NIM '{target_nim}' tidak ditemukan.\n")


# --- 5. PENGURUTAN (BUBBLE SORT) ---
def urutkan_nilai_descending(data: list):
    """Mengurutkan data dari nilai tertinggi ke terendah (Bubble Sort)."""
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j]["nilai"] < data[j + 1]["nilai"]:
                # Tukar posisi elemen array
                data[j], data[j + 1] = data[j + 1], data[j]
    print("\nData berhasil diurutkan berdasarkan nilai tertinggi!")
    tampilkan_data(data)


# --- 6. REKURSIF ---
def hitung_total_rekursif(data: list, index: int = 0) -> float:
    """Menjumlahkan total nilai seluruh mahasiswa secara rekursif."""
    # Base case: jika indeks sudah mencapai akhir array
    if index >= len(data):
        return 0.0
    # Recursive step: nilai saat ini + hasil pemanggilan indeks berikutnya
    return data[index]["nilai"] + hitung_total_rekursif(data, index + 1)


def tampilkan_rata_rata(data: list):
    """Menghitung rata-rata kelas memanfaatkan fungsi rekursif."""
    if not data:
        print("\nData kosong, rata-rata tidak dapat dihitung.\n")
        return
    total = hitung_total_rekursif(data)
    rata_rata = total / len(data)
    print(f"\nTotal Nilai Kelas : {total:.2f}")
    print(f"Rata-rata Kelas   : {rata_rata:.2f}\n")


# --- PROGRAM UTAMA (PENGULANGAN WHILE & PERCABANGAN MENU) ---
def main():
    while True:
        print("=== SISTEM MANAJEMEN NILAI MAHASISWA ===")
        print("1. Tampilkan Semua Data")
        print("2. Tambah Data Mahasiswa")
        print("3. Cari Mahasiswa (by NIM)")
        print("4. Urutkan Nilai (Tertinggi -> Terendah)")
        print("5. Hitung Rata-rata Kelas (Rekursif)")
        print("0. Keluar")

        pilihan = input("Pilih menu (0-5): ").strip()

        if pilihan == "1":
            tampilkan_data(daftar_mahasiswa)
        elif pilihan == "2":
            tambah_mahasiswa(daftar_mahasiswa)
        elif pilihan == "3":
            nim_cari = input("Masukkan NIM yang dicari: ").strip()
            cari_mahasiswa(daftar_mahasiswa, nim_cari)
        elif pilihan == "4":
            urutkan_nilai_descending(daftar_mahasiswa)
        elif pilihan == "5":
            tampilkan_rata_rata(daftar_mahasiswa)
        elif pilihan == "0":
            print("Program selesai. Terima kasih!")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.\n")


if __name__ == "__main__":
    main()