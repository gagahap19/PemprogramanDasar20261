# 🎬 Sistem Data Penjualan Tiket Bioskop

Aplikasi konsol berbasis **text mode** yang dibuat dengan **Python** dalam satu file (`tiket_bioskop.py`).
Program ini meniru proses penjualan tiket di loket bioskop: memilih film, memilih kursi, memakai promo, membayar, lalu mencetak struk. Semua transaksi dicatat sehingga bisa dilihat, dicari, diurutkan, dan dibuat laporannya.

---

## 📋 Daftar Isi
- [Tujuan](#-tujuan)
- [Fitur](#-fitur)
- [Cara Menjalankan](#-cara-menjalankan)
- [Cara Penggunaan](#-cara-penggunaan)
- [Struktur Data](#-struktur-data)
- [Daftar Fungsi](#-daftar-fungsi)
- [Penerapan Materi](#-penerapan-materi)
- [Contoh Tampilan](#-contoh-tampilan)
- [Kelebihan & Kekurangan](#-kelebihan--kekurangan)
- [Pengembangan Selanjutnya](#-pengembangan-selanjutnya)

---

## 🎯 Tujuan
1. Mempermudah pencatatan penjualan tiket dan pengecekan kursi yang tersedia.
2. Menghitung total bayar secara otomatis termasuk potongan promo.
3. Menerapkan materi dasar pemrograman (perulangan, array, matriks, fungsi, rekursi, searching, dan sorting) dalam satu studi kasus.

---

## ✨ Fitur

| No | Menu | Keterangan |
|----|------|------------|
| 1 | Lihat film & denah kursi | Daftar film, harga, sisa kursi, dan denah kursi `[ ]` / `[X]` |
| 2 | Beli tiket | Pilih film → nama → kursi → promo → bayar → cetak struk |
| 3 | Lihat semua transaksi | Menampilkan seluruh data penjualan dalam tabel |
| 4 | Cari transaksi | Mencari nama pembeli dengan **Linear Search** |
| 5 | Urut total bayar terbesar | Pengurutan dengan **Bubble Sort** |
| 6 | Urut nama pembeli A-Z | Pengurutan dengan **Selection Sort** |
| 7 | Laporan pendapatan | Tiket terjual, pendapatan, dan rata-rata per film |
| 8 | Mode debug | Menampilkan perubahan tipe data & proses tiap putaran sorting |
| 0 | Keluar | Menutup program |

### Daftar Promo
| Promo | Flag (bit) | Keuntungan |
|-------|-----------|------------|
| Member | `1` (`001`) | Diskon 10% |
| Pelajar | `2` (`010`) | Potongan Rp5.000 per tiket |
| Snack | `4` (`100`) | Tambahan paket snack Rp25.000 |

Promo bisa digabung. Contoh: Member + Pelajar + Snack = `7` (`111`).

---

## ▶️ Cara Menjalankan

**Kebutuhan:** Python 3.6 atau lebih baru (tidak perlu library tambahan).

```bash
python tiket_bioskop.py
```

> Saat dijalankan, program sudah berisi **3 transaksi contoh** sehingga menu cari dan urut bisa langsung dicoba.

---

## 🧭 Cara Penggunaan

**Membeli tiket (menu 2):**
1. Pilih nomor film (ketik `0` untuk batal).
2. Masukkan nama pembeli.
3. Masukkan jumlah tiket, lalu pilih nomor kursi satu per satu (kursi yang sudah terisi akan ditolak).
4. Jawab pertanyaan promo dengan `y` atau `n`.
5. Program menampilkan proses perhitungan rekursif dan total bayar.
6. Masukkan uang bayar, lalu struk dan kembalian ditampilkan.

**Tips presentasi:** nyalakan **menu 8 (Mode debug)** terlebih dahulu agar perubahan tipe data variabel (`str → int → float → int`) dan setiap putaran sorting terlihat.

---

## 🗂️ Struktur Data

| Variabel | Jenis | Isi |
|----------|-------|-----|
| `film`, `harga` | Array 1 dimensi | Judul dan harga tiket |
| `kursi` | Matriks 2 dimensi | Baris = film, kolom = nomor kursi (`0` kosong, `1` terisi) |
| `pembeli`, `t_film`, `t_jumlah`, `t_kursi`, `t_promo`, `t_total` | Array 1 dimensi (sejajar) | Data setiap transaksi |

Konstanta batas:

| Konstanta | Nilai | Fungsi |
|-----------|-------|--------|
| `MAKS_TRANSAKSI` | 20 | Kapasitas maksimal transaksi |
| `JUMLAH_KURSI` | 10 | Jumlah kursi per film |
| `BATAS_BYTE` | 255 | Batas tipe data 1 byte (jumlah tiket) |
| `BATAS_INT32` | 2.147.483.647 | Batas tipe data int 32-bit (uang) |

---

## 🧩 Daftar Fungsi

| Fungsi | Kegunaan | Return |
|--------|----------|--------|
| `huruf_besar(teks)` | Mengubah huruf kecil jadi kapital dengan `ord`/`chr` | `str` |
| `singkatan(judul)` | Membuat kode film dari huruf awal tiap kata | `str` |
| `rupiah(angka)` | Format angka menjadi `Rp50.000` | `str` |
| `input_angka(pesan, min, max)` | Input angka dengan validasi (do-while) | `int` |
| `harga_rekursif(harga, n)` | **Rekursif**: total harga n tiket | `int` |
| `hitung_total(harga, jumlah, promo)` | Menghitung total bayar + promo | `int` |
| `teks_promo(promo)` | Membaca flag promo menjadi teks | `str` |
| `sisa_kursi(idx_film)` | Menghitung kursi kosong | `int` |
| `linear_search(arr, cari)` | Mencari data, `-1` jika tidak ada | `int` |
| `bubble_sort(urutan)` | Urut total bayar terbesar | `list` |
| `selection_sort(urutan)` | Urut nama pembeli A-Z | `list` |
| `tampil_kursi()`, `tampil_film()`, `tampil_transaksi()` | Menampilkan data dalam tabel | - |
| `beli_tiket()`, `cari_transaksi()`, `laporan()` | Proses menu | - |
| `main()` | Menu utama | - |

---

## 📚 Penerapan Materi

| Materi | Penerapan di Program |
|--------|----------------------|
| Perulangan `for` | Menampilkan tabel, membaca array |
| Perulangan `while` | Validasi input |
| `do-while` | `main()` dan `input_angka()` dengan `while True` + `break` (simulasi) |
| Nested loop | Denah kursi, pemilihan kursi, laporan, sorting |
| Array 1D & char array | Data film/transaksi, `huruf_besar()`, `singkatan()` |
| Matriks 2D | Data kursi `kursi[film][kursi]` |
| Batas tipe data | Cek `BATAS_BYTE`, `BATAS_INT32`, `MAKS_TRANSAKSI` |
| Casting implisit | `int * 0.9 → float`, `uang / tiket → float` |
| Casting eksplisit | `int(input())`, `int(round(total))`, `str(nomor_kursi)` |
| Operator aritmetika, logika, bitwise | Perhitungan harga, `and`/`or`, flag promo `\|` dan `&` |
| Operator precedence | `total - 5000 * jumlah` (perkalian dikerjakan lebih dulu) |
| Presisi floating-point | `round()` pada total, demo `0.1 + 0.2` di laporan |
| Perilaku dinamis variabel | Tipe `total` dan `x` berubah saat program berjalan (lihat mode debug) |
| Label & goto | Simulasi dengan variabel `label` di `beli_tiket()` |
| Debugging | Flag `DEBUG` di menu 8 |
| Fungsi, parameter, return | Seluruh program dipecah menjadi fungsi |
| Rekursi & call stack | `harga_rekursif()` dengan base case `n == 0` |
| Searching & sorting | Linear Search, Bubble Sort, Selection Sort |

---

## 🖥️ Contoh Tampilan

```
==============================================================
DENAH KURSI   ( [ ] = kosong , [X] = terisi )
==============================================================
Film             1   2   3   4   5   6   7   8   9   10
--------------------------------------------------------------
AVENGERS        [X] [X] [ ] [ ] [ ] [ ] [ ] [ ] [ ] [ ]
FROZEN          [ ] [ ] [ ] [X] [ ] [ ] [ ] [ ] [ ] [ ]
PENGABDI SETAN  [ ] [ ] [ ] [ ] [ ] [ ] [ ] [ ] [X] [X]
==============================================================
```

```
Proses call stack menghitung harga tiket:
    masuk  harga_rekursif(n=3)
      masuk  harga_rekursif(n=2)
        masuk  harga_rekursif(n=1)
          masuk  harga_rekursif(n=0)
          base case -> return 0
        keluar harga_rekursif(n=1) -> return 50000
      keluar harga_rekursif(n=2) -> return 100000
    keluar harga_rekursif(n=3) -> return 150000
Total bayar: Rp146.500
```

```
====================================
        STRUK TIKET BIOSKOP
------------------------------------
Kode Tiket  : A-004
Pembeli     : DEWI
Film        : AVENGERS
Kursi       : 3,4,5
Promo       : Member Pelajar Snack
Total       : Rp146.500
Bayar       : Rp200.000
Kembali     : Rp53.500
====================================
```

---

## ⚖️ Kelebihan & Kekurangan

### Kelebihan
- Tampilan rapi dalam bentuk tabel dan denah kursi.
- Input divalidasi: huruf, angka di luar batas, kursi terisi, dan uang kurang tidak membuat program error.
- Total bayar dan kembalian dihitung otomatis.
- Ada mode debug untuk menunjukkan proses di dalam program.

### Kekurangan
- Data **tidak tersimpan permanen**; transaksi hilang saat program ditutup.
- Setiap film hanya punya **10 kursi dan satu jam tayang**.
- Data film dan harga **ditulis langsung di kode**, tidak bisa diubah lewat menu.
- Belum ada fitur **batal, edit, atau hapus transaksi**.
- Pencarian harus memakai **nama lengkap** dan hanya menemukan data pertama jika ada nama sama.
- Belum ada **login** kasir/admin.
- `goto` dan `do-while` hanya **simulasi** karena tidak tersedia secara bawaan di Python.

---

## 🚀 Pengembangan Selanjutnya
- Menyimpan data ke file (misalnya JSON).
- Menambah pilihan jam tayang dan studio.
- Menambah fitur pembatalan tiket.
- Menambah login untuk kasir dan admin.
