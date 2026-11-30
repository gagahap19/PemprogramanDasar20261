# Sistem Manajemen Kasir (Aplikasi Konsol)

Nama : Muhammad Indra Pratama<br>
NIM : 2609116083<br>
Kelas : C 26'<br>

Aplikasi konsol berbasis teks untuk mengelola produk dan transaksi kasir toko kecil. Seluruh kode ada dalam satu file: `kasir_sederhana.py` (Python 3).

## Cara Menjalankan

Syarat: Python 3.6 atau lebih baru. Tidak perlu menginstal library tambahan.

```bash
python kasir_sederhana.py
```

## Menu

| No | Menu | Keterangan |
|----|------|------------|
| 1 | Daftar produk | Menampilkan semua produk dalam tabel |
| 2 | Tambah produk | Input nama, harga, stok, dan flag (PPN, promo) |
| 3 | Transaksi kasir | Pilih barang, hitung diskon dan PPN, bayar, kembalian |
| 4 | Cari produk | Pencarian nama dengan Linear Search |
| 5 | Urutkan produk | Bubble Sort atau Selection Sort, berdasarkan nama atau harga |
| 6 | Laporan penjualan mingguan | Matriks produk × hari beserta total dan rata-rata |
| 7 | Demo konsep | Batas tipe data, casting, presisi float, operator, variabel dinamis, rekursi |
| 0 | Keluar | |

Program dimulai dengan 5 produk contoh dan data penjualan 7 hari contoh agar laporan tidak kosong.

## Aturan Transaksi

- Produk nonaktif tidak bisa dibeli, dan jumlah beli tidak boleh melebihi stok.
- Produk **promo** mendapat diskon 10%.
- **Member** mendapat diskon 5% untuk produk yang tidak promo.
- Produk berflag **PPN** dikenai pajak 11% dari harga setelah diskon.
- Total dibulatkan ke atas ke kelipatan Rp100.
- Jika uang kurang, input pembayaran diulang. Memasukkan 0 membatalkan transaksi.
- Kembalian dirinci per pecahan (Rp100.000 sampai Rp100).
- Setelah lunas, stok berkurang dan penjualan dicatat pada kolom hari ini di matriks laporan.

## Flag Status Produk

Status produk disimpan sebagai bitmask dalam satu angka:

| Flag | Nilai | Biner | Arti |
|------|-------|-------|------|
| `F_AKTIF` | 1 | `001` | Produk aktif dijual |
| `F_PPN` | 2 | `010` | Kena PPN 11% |
| `F_PROMO` | 4 | `100` | Sedang promo |

Contoh: `flag = 5` (`101`) berarti produk aktif dan sedang promo.

## Batasan

- Maksimal 10 produk (`MAKS`).
- Nama produk maksimal 19 karakter.
- Stok maksimal 32.767 (`MAKS_STOK`).
- Harga, subtotal, dan total dibatasi sampai 2.147.483.647 (`INT_MAX`, batas int32).

## Struktur Data

| Variabel | Jenis | Isi |
|----------|-------|-----|
| `nama` | array 1D berisi char array | nama produk (satu karakter per elemen) |
| `harga`, `stok`, `flag` | array 1D integer | harga, stok, bitmask status |
| `jual` | matriks 2D | `jual[produk][hari]`, unit terjual per hari |
| `keranjang` | matriks 2D | `[indeks produk, qty, subtotal]` per baris |

## Pemetaan ke Materi

| Materi | Lokasi di kode |
|--------|----------------|
| Perulangan `for`, `while`, do-while | seluruh program; do-while ditiru dengan `while True` + `break` (`baca_angka`, input barang di `transaksi`) |
| Nested loop | `mengandung`, `bubble_sort`, `selection_sort`, `laporan` |
| Array 1D dan char array | `nama`, `harga`, `stok`, `flag`, `ke_char`, `ke_str`, `banding`, `mengandung` |
| Matriks 2D dan output rapi | `jual`, `keranjang`, `tampil`, `laporan` (format f-string dengan lebar kolom) |
| Batas kapasitas tipe data | `INT_MAX`, `MAKS_STOK`, pengecekan di `baca_angka` dan `transaksi`, demo overflow di `demo` |
| Type casting implisit dan eksplisit | `int(...)` saat membaca input dan membulatkan, `int * float`, `total / 7` |
| Operator aritmetika, logika, bitwise | flag `\|`, `&`, `~`, `^`; `huruf_besar` (`& ~32`); presedensi di `demo` |
| Presisi floating-point | `EPS`, `int(x + 0.5 + EPS)`, demo `0.1 + 0.2` |
| Variabel dinamis | bagian `[5]` di `demo` (tipe dan `id` berubah) |
| Label dan goto | variabel `label` di bagian bayar pada `transaksi` |
| Fungsi, parameter formal/aktual, return value | `tambah_seratus`, `ubah_pertama` di `demo`; fungsi lain mengembalikan nilai (`banding`, `bubble_sort`, `hitung_lembar`) |
| Linear Search | `cari` |
| Bubble Sort dan Selection Sort | `bubble_sort`, `selection_sort` (menu 5) |
| Rekursi dan call stack | `jumlah_rekursif` (dengan mode trace di menu 7) dan `hitung_lembar`, masing-masing dengan base case |

## Penyesuaian karena Python

Beberapa fitur bahasa C tidak ada di Python, jadi ditiru:

- **char array**: list berisi satu karakter per elemen.
- **do-while**: `while True:` lalu `break` bila kondisi berhenti terpenuhi.
- **goto dan label**: variabel `label` dalam loop `while`. `label = "BAYAR"` berperan seperti `goto BAYAR` untuk mengulang input pembayaran.
- **Batas tipe data**: integer Python tidak overflow, sehingga batas int32 disimulasikan dengan konstanta `INT_MAX`.
