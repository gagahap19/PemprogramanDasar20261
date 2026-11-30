# Program Pengelolaan Nilai Mahasiswa 
# Nama: Raihanum Athaya Rana Insyra
# NIM: 2609116014

# 1. Tipe Data & Array (list berisi dictionary)
data_mahasiswa = [
    {"nim": "2609116001", "nama": "Alya Putri", "tugas": 85.0, "uts": 80.0, "uas": 88.0, "akhir": 84.9, "grade": "A"},
    {"nim": "2609116002", "nama": "Bima Pratama", "tugas": 70.0, "uts": 65.0, "uas": 72.0, "akhir": 69.6, "grade": "B"},
    {"nim": "2609116003", "nama": "Citra Lestari", "tugas": 90.0, "uts": 88.0, "uas": 92.0, "akhir": 90.4, "grade": "A"},
]


# 2. Function: menghitung nilai akhir & menentukan grade (Percabangan)
def hitung_nilai_akhir(tugas: float, uts: float, uas: float) -> float:
    return round((0.30 * tugas) + (0.30 * uts) + (0.40 * uas), 2)


def tentukan_grade(nilai_akhir: float) -> str:
    # Percabangan if-elif-else
    if nilai_akhir >= 80:
        return "A"
    elif nilai_akhir >= 70:
        return "B"
    elif nilai_akhir >= 60:
        return "C"
    elif nilai_akhir >= 50:
        return "D"
    else:
        return "E"


# 3. Rekursif: menghitung total nilai akhir seluruh mahasiswa dalam array
def total_nilai_rekursif(daftar: list, indeks: int = 0) -> float:
    # Base case: jika indeks mencapai panjang array
    if indeks >= len(daftar):
        return 0.0
    # Recursive case: nilai saat ini + rekursif ke indeks berikutnya
    return daftar[indeks]["akhir"] + total_nilai_rekursif(daftar, indeks + 1)


# Function tambah data mahasiswa
def tambah_mahasiswa(daftar: list) -> None:
    print("\n--- Tambah Data Mahasiswa ---")
    nim = input("Masukkan NIM: ").strip()
    nama = input("Masukkan Nama: ").strip()

    # Pengulangan validasi input angka
    while True:
        try:
            tugas = float(input("Nilai Tugas (0-100): "))
            uts = float(input("Nilai UTS (0-100): "))
            uas = float(input("Nilai UAS (0-100): "))
            if 0 <= tugas <= 100 and 0 <= uts <= 100 and 0 <= uas <= 100:
                break
            else:
                print("Nilai harus berada di rentang 0 sampai 100.")
        except ValueError:
            print("Input tidak valid! Masukkan angka.")

    akhir = hitung_nilai_akhir(tugas, uts, uas)
    grade = tentukan_grade(akhir)

    mahasiswa_baru = {
        "nim": nim,
        "nama": nama,
        "tugas": tugas,
        "uts": uts,
        "uas": uas,
        "akhir": akhir,
        "grade": grade,
    }
    daftar.append(mahasiswa_baru)
    print("Data berhasil ditambahkan!")


# Function tampilkan semua data (Pengulangan for)
def tampilkan_data(daftar: list) -> None:
    print("\n--- Daftar Nilai Mahasiswa ---")
    if len(daftar) == 0:
        print("Belum ada data mahasiswa.")
        return

    for i, mhs in enumerate(daftar, start=1):
        print(
            f"{i}. [{mhs['nim']}] {mhs['nama']} | "
            f"Tugas: {mhs['tugas']} | UTS: {mhs['uts']} | UAS: {mhs['uas']} | "
            f"Akhir: {mhs['akhir']} | Grade: {mhs['grade']}"
        )

    total = total_nilai_rekursif(daftar)
    rata_rata = round(total / len(daftar), 2)
    print(f"Total Nilai Akhir (Rekursif): {round(total, 2)} | Rata-rata Kelas: {rata_rata}")


# 4. Pencarian (Linear Search berdasarkan NIM atau Nama)
def cari_mahasiswa(daftar: list, kata_kunci: str) -> list:
    hasil = []
    kunci = kata_kunci.lower().strip()
    for mhs in daftar:
        if kunci in mhs["nim"].lower() or kunci in mhs["nama"].lower():
            hasil.append(mhs)
    return hasil


# 5. Pengurutan (Bubble Sort berdasarkan Nilai Akhir)
def urutkan_nilai_akhir(daftar: list, descending: bool = True) -> list:
    salinan = daftar.copy()
    n = len(salinan)

    # Pengulangan bersarang untuk bubble sort
    for i in range(n):
        for j in range(0, n - i - 1):
            if descending:
                kondisi = salinan[j]["akhir"] < salinan[j + 1]["akhir"]
            else:
                kondisi = salinan[j]["akhir"] > salinan[j + 1]["akhir"]

            if kondisi:
                salinan[j], salinan[j + 1] = salinan[j + 1], salinan[j]

    return salinan


# Function menu utama
def main() -> None:
    # Pengulangan menu menggunakan while
    while True:
        print("\n=== SISTEM PENGELOLAAN NILAI MAHASISWA ===")
        print("1. Tampilkan Semua Data & Rata-rata (Rekursif)")
        print("2. Tambah Data Mahasiswa")
        print("3. Cari Mahasiswa (NIM / Nama)")
        print("4. Urutkan Berdasarkan Nilai Akhir")
        print("5. Keluar")

        pilihan = input("Pilih menu (1-5): ").strip()

        # Percabangan pilihan menu
        if pilihan == "1":
            tampilkan_data(data_mahasiswa)
        elif pilihan == "2":
            tambah_mahasiswa(data_mahasiswa)
        elif pilihan == "3":
            keyword = input("Masukkan NIM atau Nama yang dicari: ")
            ditemukan = cari_mahasiswa(data_mahasiswa, keyword)
            if len(ditemukan) > 0:
                print(f"\nDitemukan {len(ditemukan)} data:")
                for mhs in ditemukan:
                    print(f"- {mhs['nim']} | {mhs['nama']} | Akhir: {mhs['akhir']} ({mhs['grade']})")
            else:
                print("Data mahasiswa tidak ditemukan.")
        elif pilihan == "4":
            arah = input("Urutkan dari tertinggi ke terendah? (y/n): ").strip().lower()
            is_desc = True if arah == "y" else False
            terurut = urutkan_nilai_akhir(data_mahasiswa, descending=is_desc)
            tampilkan_data(terurut)
        elif pilihan == "5":
            print("Semangat UAS DDP! Program selesai.")
            break
        else:
            print("Pilihan tidak tersedia, silakan pilih 1-5.")


if __name__ == "__main__":
    main()