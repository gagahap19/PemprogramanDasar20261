def tentukan_grade(nilai: float) -> str:
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"

def hitung_nilai_akhir(tugas: float, uts: float, uas: float) -> float:
    return (tugas * 0.3) + (uts * 0.3) + (uas * 0.4)

def hitung_total_rekursif(data: list, indeks: int = 0) -> float:
    if indeks == len(data):
        return 0.0
    mhs = data[indeks]
    nilai_akhir = hitung_nilai_akhir(mhs["tugas"], mhs["uts"], mhs["uas"])
    return nilai_akhir + hitung_total_rekursif(data, indeks + 1)

def urutkan_bubble_sort(data: list) -> list:
    hasil = data.copy()
    n = len(hasil)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            val_j = hitung_nilai_akhir(
                hasil[j]["tugas"], hasil[j]["uts"], hasil[j]["uas"]
            )
            val_next = hitung_nilai_akhir(
                hasil[j + 1]["tugas"], hasil[j + 1]["uts"], hasil[j + 1]["uas"]
            )
            if val_j < val_next:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                swapped = True
        if not swapped:
            break
    return hasil

def urutkan_selection_sort(data: list) -> list:
    hasil = data.copy()
    n = len(hasil)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            val_j = hitung_nilai_akhir(
                hasil[j]["tugas"], hasil[j]["uts"], hasil[j]["uas"]
            )
            val_min = hitung_nilai_akhir(
                hasil[min_idx]["tugas"],
                hasil[min_idx]["uts"],
                hasil[min_idx]["uas"],
            )
            if val_j < val_min:
                min_idx = j
        hasil[i], hasil[min_idx] = hasil[min_idx], hasil[i]
    return hasil

def cari_mahasiswa_nim(data: list, target_nim: str):
    for mhs in data:
        if mhs["nim"] == target_nim:
            return mhs
    return None

def tampilkan_matriks_rekap(data: list):
    print("\n--- REKAPITULASI KOMPONEN NILAI ---")
    print(
        f"{'NIM':<8} | {'Nama':<18} | {'Tugas (30%)':<12} | {'UTS (30%)':<10} | {'UAS (40%)':<10}"
    )
    print("-" * 68)
    for mhs in data:
        print(
            f"{mhs['nim']:<8} | {mhs['nama']:<18} | {mhs['tugas']:<12.1f} | {mhs['uts']:<10.1f} | {mhs['uas']:<10.1f}"
        )
    print("-" * 68)

def tampilkan_tabel(data: list):
    if not data:
        print("\n[!] Data mahasiswa masih kosong.")
        return

    print("\n" + "=" * 66)
    print(
        f"{'NIM':<10} | {'NAMA MAHASISWA':<20} | {'N. AKHIR':<8} | {'GRADE'}"
    )
    print("=" * 66)
    for mhs in data:
        n_akhir = hitung_nilai_akhir(mhs["tugas"], mhs["uts"], mhs["uas"])
        grade = tentukan_grade(n_akhir)
        print(
            f"{mhs['nim']:<10} | {mhs['nama']:<20} | {n_akhir:<8.2f} | {grade}"
        )
    print("=" * 66)

def main():
    data_mahasiswa = [
        {
            "nim": "260101",
            "nama": "Andi Pratama",
            "tugas": 85.0,
            "uts": 80.0,
            "uas": 88.0,
        },
        {
            "nim": "260102",
            "nama": "Siti Aminah",
            "tugas": 90.0,
            "uts": 95.0,
            "uas": 92.0,
        },
    ]

    while True:
        print("\n=== APLIKASI DATA NILAI MAHASISWA ===")
        print("1. Tambah Data Mahasiswa")
        print("2. Tampilkan Semua Data & Nilai Akhir")
        print("3. Urutkan Nilai (Tertinggi ke Terendah)")
        print("4. Urutkan Nilai (Terendah ke Tertinggi)")
        print("5. Cari Mahasiswa (Berdasarkan NIM)")
        print("6. Hitung Rata-Rata Kelas")
        print("7. Tampilkan Matriks Komponen Nilai")
        print("8. Keluar")

        pilihan = input("Pilih menu (1-8): ").strip()

        if pilihan == "1":
            nim = input("Masukkan NIM   : ").strip()
            if cari_mahasiswa_nim(data_mahasiswa, nim):
                print("[!] NIM sudah terdaftar.")
                continue

            nama = input("Masukkan Nama  : ").strip()
            try:
                tugas = float(input("Masukkan Nilai Tugas (0-100): "))
                uts = float(input("Masukkan Nilai UTS   (0-100): "))
                uas = float(input("Masukkan Nilai UAS   (0-100): "))

                if 0 <= tugas <= 100 and 0 <= uts <= 100 and 0 <= uas <= 100:
                    data_baru = {
                        "nim": nim,
                        "nama": nama,
                        "tugas": tugas,
                        "uts": uts,
                        "uas": uas,
                    }
                    data_mahasiswa.append(data_baru)
                    print("Data berhasil ditambahkan!")
                else:
                    print(
                        "[!] Semua komponen nilai harus berada di rentang 0 - 100."
                    )
            except ValueError:
                print("[!] Input nilai tidak valid, masukkan angka.")

        elif pilihan == "2":
            tampilkan_tabel(data_mahasiswa)

        elif pilihan == "3":
            data_terurut = urutkan_bubble_sort(data_mahasiswa)
            print("\n--- Hasil Pengurutan (Bubble Sort Descending) ---")
            tampilkan_tabel(data_terurut)

        elif pilihan == "4":
            data_terurut = urutkan_selection_sort(data_mahasiswa)
            print("\n--- Hasil Pengurutan (Selection Sort Ascending) ---")
            tampilkan_tabel(data_terurut)

        elif pilihan == "5":
            target = input("Masukkan NIM yang dicari: ").strip()
            hasil = cari_mahasiswa_nim(data_mahasiswa, target)
            if hasil:
                n_akhir = hitung_nilai_akhir(
                    hasil["tugas"], hasil["uts"], hasil["uas"]
                )
                grade = tentukan_grade(n_akhir)
                print("\n Mahasiswa Ditemukan:")
                print(
                    f"    NIM: {hasil['nim']} | Nama: {hasil['nama']} | Nilai Akhir: {n_akhir:.2f} ({grade})"
                )
            else:
                print(f"\n[!] Mahasiswa dengan NIM '{target}' tidak ditemukan.")

        elif pilihan == "6":
            if not data_mahasiswa:
                print("\n[!] Belum ada data untuk dihitung.")
            else:
                total = hitung_total_rekursif(data_mahasiswa)
                rata_rata = total / len(data_mahasiswa)
                print(f"\n Total Nilai Akhir Kelas : {total:.2f}")
                print(f" Rata-Rata Nilai Kelas   : {rata_rata:.2f}")

        elif pilihan == "7":
            tampilkan_matriks_rekap(data_mahasiswa)

        elif pilihan == "8":
            print("Program selesai. Terima kasih!")
            break

        else:
            print("[!] Pilihan tidak valid. Silakan pilih angka 1-8.")


if __name__ == "__main__":
    main()