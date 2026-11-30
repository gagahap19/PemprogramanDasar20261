# PemprogramanDasar2026

# 🎓 Program Data Nilai Mahasiswa
---
## 📋 Daftar Isi
- [Tujuan](#-tujuan)
- [Fitur](#-fitur)
- [Cara Menjalankan](#️-cara-menjalankan)
- [Cara Penggunaan](#-cara-penggunaan)
- [Struktur Data](#️-struktur-data)
- [Daftar Fungsi](#-daftar-fungsi)
- [Penerapan Materi](#-penerapan-materi)
- [Contoh Tampilan](#️-contoh-tampilan)
- [Kelebihan & Kekurangan](#️-kelebihan--kekurangan)
- [Pengembangan Selanjutnya](#-pengembangan-selanjutnya)

---

## 🎯 Tujuan
1. Mempermudah pencatatan nilai mahasiswa dan perhitungan rata-rata.
2. Menentukan status **Lulus**, **Lulus + Beasiswa**, atau **Tidak Lulus** secara otomatis.
3. Menerapkan materi dasar pemrograman (perulangan, array, matriks, fungsi, rekursi, searching, dan sorting) dalam satu studi kasus.

---

## ✨ Fitur

| No | Menu | Keterangan |
|----|------|------------|
| 1 | Tampil data | Menampilkan NIM, nama, 3 nilai, rata-rata, dan status dalam tabel |
| 2 | Tambah data | Input NIM → nama → nilai Algo, BasDat, Mtk |
| 3 | Cari data | Mencari mahasiswa berdasarkan nama dengan **Linear Search** |
| 4 | Ranking rata-rata | Urut rata-rata tertinggi dengan **Bubble Sort** |
| 5 | Urut nama A-Z | Urut nama mahasiswa dengan **Selection Sort** |
| 6 | Total nilai | Menjumlahkan nilai dengan **fungsi rekursif** + proses call stack + contoh operator precedence |
| 0 | Keluar | Menutup program |

### Aturan Status
| Status | Flag (bit) | Syarat |
|--------|-----------|--------|
| Lulus | `1` (`01`) | Rata-rata ≥ 75 |
| Beasiswa | `2` (`10`) | Sudah lulus **dan** rata-rata ≥ 85 |

Status bisa digabung. Contoh: Lulus + Beasiswa = `3` (`11`).
Jika rata-rata di bawah 75, status bernilai `0` (`00`) → **Tidak Lulus**.

---

## ▶️ Cara Menjalankan

**Kebutuhan:** Python 3.6 atau lebih baru (tidak perlu library tambahan).

```bash
python nilai_mahasiswa.py
```

> Saat dijalankan, program sudah berisi **4 data mahasiswa contoh** sehingga menu cari, urut, dan total nilai bisa langsung dicoba.

---

## 🧭 Cara Penggunaan

**Menambah data (menu 2):**
1. Masukkan NIM 4 digit angka (NIM yang salah atau sudah terdaftar akan diminta ulang).
2. Masukkan nama mahasiswa (otomatis diubah menjadi huruf kapital).
3. Masukkan nilai Algo, BasDat, dan Mtk (0–100).
   - Input huruf → ditolak *"Harus angka!"*
   - Input di atas 255 → ditolak *"Melebihi kapasitas 1 byte"*
   - Input 101–255 → ditolak *"Nilai harus 0 - 100!"*
   - Input desimal (misal `88.6`) → otomatis dibulatkan ke bawah menjadi `88`
4. Data tersimpan dan langsung muncul di menu 1.

**Melihat total nilai (menu 6):**
1. Masukkan NIM mahasiswa.
2. Program menampilkan proses rekursif (masuk/keluar call stack) dan total nilai.
3. Program juga menampilkan perbedaan hasil perhitungan rata-rata **tanpa kurung** dan **pakai kurung**.

**Tips presentasi:** ubah baris `DEBUG = False` menjadi `DEBUG = True` di awal kode, lalu jalankan menu 4 atau 5 agar isi data pada setiap putaran sorting terlihat.

---

## 🗂️ Struktur Data

| Variabel | Jenis | Isi |
|----------|-------|-----|
| `nim`, `nama` | Array 1 dimensi (sejajar) | NIM dan nama mahasiswa |
| `nilai` | Matriks 2 dimensi | Baris = mahasiswa, kolom = nilai Algo, BasDat, Mtk |
| `urutan` | Array 1 dimensi | Daftar indeks data yang dipakai saat menampilkan dan mengurutkan |

Contoh akses matriks:

```python
nilai[1][2]   # baris 1 (SITI), kolom 2 (Mtk) -> 95
```

Konstanta:

| Konstanta | Nilai | Fungsi |
|-----------|-------|--------|
| `MAKS` | 10 | Kapasitas maksimal data mahasiswa |
| `NILAI_MAKS` | 100 | Batas nilai tertinggi |
| `BATAS_BYTE` | 255 | Batas tipe data 1 byte (unsigned char) |
| `DEBUG` | `False` | Menyalakan/mematikan tampilan debugging |
| `LULUS` | 1 | Flag bit status lulus |
| `BEASISWA` | 2 | Flag bit status beasiswa |

---

## 🧩 Daftar Fungsi

| Fungsi | Kegunaan | Return |
|--------|----------|--------|
| `huruf_besar(teks)` | Mengubah huruf kecil jadi kapital dengan `ord`/`chr` (char array) | `str` |
| `total_nilai(data, n, tampil)` | **Rekursif**: menjumlahkan n nilai | `int` |
| `hitung_rata(data)` | Menghitung rata-rata nilai | `float` |
| `buat_status(rata)` | Menentukan flag status dengan bitwise | `int` |
| `teks_status(status)` | Membaca flag status menjadi teks | `str` |
| `tampil_data(urutan)` | Menampilkan data dalam tabel | - |
| `input_nilai(mapel)` | Input nilai dengan validasi batas | `int` |
| `tambah_data()` | Menambah mahasiswa baru (simulasi goto) | - |
| `linear_search(arr, cari)` | Mencari data, `-1` jika tidak ada | `int` |
| `bubble_sort(urutan)` | Urut rata-rata tertinggi | `list` |
| `selection_sort(urutan)` | Urut nama A-Z | `list` |
| `cari_data()`, `lihat_total()` | Proses menu | - |
| `main()` | Menu utama (simulasi do-while) | - |

---

## 📚 Penerapan Materi

| Materi | Penerapan di Program |
|--------|----------------------|
| Perulangan `for` | Menampilkan tabel, membaca array, `huruf_besar()`, `linear_search()` |
| Perulangan `while` | Validasi input di `input_nilai()` |
| `do-while` | `main()` dengan `while True` + `break` di akhir (simulasi) |
| Nested loop | Tabel (baris × kolom matriks), Bubble Sort, Selection Sort |
| Array 1D & char array | `nim`, `nama`, `huruf_besar()` memecah teks dengan `list(teks)` |
| Matriks 2D | Data nilai `nilai[mahasiswa][mata_kuliah]` |
| Batas tipe data | Cek `BATAS_BYTE`, `NILAI_MAKS`, `MAKS` |
| Casting implisit | `total / len(data)` → hasil `int / int` menjadi `float` |
| Casting eksplisit | `float(x)`, `int(x)`, `ord()`, `chr()` |
| Operator aritmetika, logika, bitwise | Perhitungan rata-rata, `and`/`or`/`not`, flag status `\|` dan `&` |
| Operator precedence | `a + b + c / 3` vs `(a + b + c) / 3` di menu 6 |
| Presisi floating-point | `abs(rata - 75) < 1e-9` (tidak memakai `==`), format `.2f` |
| Perilaku dinamis variabel | `x` berubah tipe `str → float → int`; array bertambah dengan `append()` |
| Label & goto | Simulasi dengan variabel `label` di `tambah_data()` (`INPUT_NIM → INPUT_DATA → SIMPAN`) |
| Debugging | Flag `DEBUG` menampilkan proses tiap putaran sorting |
| Fungsi, parameter, return | Seluruh program dipecah menjadi fungsi; `data` = parameter formal, `nilai[k]` = parameter aktual |
| Rekursi & call stack | `total_nilai()` dengan base case `n == 0` |
| Searching & sorting | Linear Search, Bubble Sort (dengan `swapped`), Selection Sort |

> **Catatan:** Python tidak memiliki `goto` dan `do-while` bawaan seperti C/C++, sehingga keduanya disimulasikan.
> `do-while` ditiru dengan `while True` + `break`, sedangkan `goto label;` ditiru dengan mengubah variabel `label` lalu `continue`.

---

## 🖥️ Contoh Tampilan

```
=== PROGRAM DATA NILAI MAHASISWA ===
1. Tampil data
2. Tambah data
3. Cari data (Linear Search)
4. Ranking rata-rata (Bubble Sort)
5. Urut nama A-Z (Selection Sort)
6. Total nilai (Rekursif)
0. Keluar
Pilih: 1
==================================================================
No  NIM    Nama            Algo  BasDat   Mtk    Rata  Status
------------------------------------------------------------------
1   2301   BUDI              80      75    90   81.67  Lulus
2   2302   SITI              92      88    95   91.67  Lulus + Beasiswa
3   2303   ANDI              55      70    65   63.33  Tidak Lulus
4   2304   DEWI              78      82    74   78.00  Lulus
==================================================================
```

```
Pilih: 2
NIM (4 digit): 23
NIM tidak valid!
NIM (4 digit): 2305
Nama: rina
  Nilai Algo: 300
  Melebihi kapasitas 1 byte (0 - 255)!
  Nilai Algo: 150
  Nilai harus 0 - 100!
  Nilai Algo: 88
  Nilai BasDat: 90
  Nilai Mtk: 86
Data berhasil disimpan!
```

```
Pilih: 6
Masukkan NIM: 2302
Proses call stack:
masuk  total_nilai(n=3)
  masuk  total_nilai(n=2)
    masuk  total_nilai(n=1)
      masuk  total_nilai(n=0)
      base case -> return 0
    keluar total_nilai(n=1) -> return 92
  keluar total_nilai(n=2) -> return 180
keluar total_nilai(n=3) -> return 275
Total nilai SITI (rekursif) = 275
Tanpa kurung: a + b + c / 3   = 211.67  (salah)
Pakai kurung: (a + b + c) / 3 = 91.67  (benar)
```

```
Pilih: 4
==================================================================
No  NIM    Nama            Algo  BasDat   Mtk    Rata  Status
------------------------------------------------------------------
1   2302   SITI              92      88    95   91.67  Lulus + Beasiswa
2   2305   RINA              88      90    86   88.00  Lulus + Beasiswa
3   2301   BUDI              80      75    90   81.67  Lulus
4   2304   DEWI              78      82    74   78.00  Lulus
5   2303   ANDI              55      70    65   63.33  Tidak Lulus
==================================================================
```

---

## ⚖️ Kelebihan & Kekurangan

### Kelebihan
- Tampilan rapi dalam bentuk tabel.
- Input divalidasi: huruf, nilai di luar batas, dan NIM salah/ganda tidak membuat program error.
- Rata-rata dan status kelulusan dihitung otomatis.
- Proses rekursif (call stack) ditampilkan langkah demi langkah.
- Ada flag debug untuk menunjukkan proses sorting.

### Kekurangan
- Data **tidak tersimpan permanen**; data baru hilang saat program ditutup.
- Jumlah mata kuliah **tetap 3** dan namanya ditulis langsung di kode.
- Kapasitas maksimal hanya **10 mahasiswa**.
- Belum ada fitur **edit atau hapus data**.
- Nama **belum divalidasi** (nama kosong tetap bisa disimpan) dan di tabel hanya tampil 13 karakter.
- Pencarian harus memakai **nama lengkap** dan hanya menemukan data pertama jika ada nama sama.
- Mode debug harus diubah langsung di kode, belum ada di menu.
- `goto` dan `do-while` hanya **simulasi** karena tidak tersedia secara bawaan di Python.

---

## 🚀 Pengembangan Selanjutnya
- Menyimpan data ke file (misalnya JSON atau CSV).
- Menambah fitur edit dan hapus data mahasiswa.
- Jumlah dan nama mata kuliah bisa diatur lewat menu.
- Pencarian sebagian nama dan pencarian berdasarkan NIM.
- Menambah mode debug sebagai pilihan di menu.
