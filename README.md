# PemprogramanDasar20261

Nama: Nila Amelia Nabilla

NIM : 2609116102

Kelas: C 2026

Tema : Sistem Kasir Kantin

# PENJELASAN PROGRAM
Saya membuat Sistem Kasir Kantin dengan Python. Saya memilih tema ini karena datanya dekat dengan kehidupan sehari-hari: kantin punya daftar menu, harga, dan stok. Statusnya (tersedia, promo, habis) juga cocok disimpan sebagai flag bitwise, dan catatan penjualannya cocok disimpan dalam matriks.
Program ini punya 3 barang awal: Nasi Goreng (Rp15.000, stok 10, promo), Es Teh (Rp5.000, stok 15), dan Air Mineral (Rp4.000, stok 0, habis).

# CARA MENYIMPAN DATA
Saya memakai beberapa array satu dimensi: barang, harga, stok, dan flag_status. Indeks yang sama berarti barang yang sama. Misalnya indeks 0 adalah Nasi Goreng di semua array.

Untuk catatan penjualan, saya memakai matriks 2D bernama transaksi. Barisnya adalah barang, kolom pertama jumlah terjual, dan kolom kedua total pendapatan.

Status barang saya simpan sebagai flag bitwise: TERSEDIA = 1, PROMO = 2, dan HABIS = 4. Dengan begitu satu angka bisa menyimpan beberapa status sekaligus. Nasi Goreng bernilai 1 | 2 = 3, artinya tersedia dan promo.

#  Aturan yang saya terapkan

1. Barang yang habis tidak bisa dibeli.

2. Jumlah beli harus angka bulat dan berada di antara 1 sampai stok. Kalau saya isi huruf, program tidak error, hanya meminta ulang.
   
3. Sebelum menghitung total, saya cek dulu apakah hasil kalinya melebihi batas int 32-bit (2.147.483.647). Kalau melebihi, transaksi dibatalkan.
   
4. Status barang otomatis menyesuaikan stok. Kalau stok jadi 0, status berubah menjadi HABIS.

5.Pencarian nama tidak membedakan huruf besar dan kecil.

# FUNCTION
tampil() mencetak tabel menu dan stok dengan format rapi.

jual() memproses penjualan, mengurangi stok, mengisi matriks transaksi, dan mencetak struk.

cari(nama) memakai Linear Search, yaitu mengecek barang satu per satu dari awal. Hasilnya indeks barang, atau -1 kalau tidak ketemu.

urut_harga() memakai Bubble Sort. Pasangan harga yang bersebelahan saya bandingkan dan tukar kalau urutannya salah, memakai dua perulangan bersarang.

urut_stok() memakai Selection Sort. Di tiap putaran saya cari stok terbesar, lalu saya pindahkan ke depan.

total_rekursif(i) menghitung total pendapatan dengan memanggil dirinya sendiri. Base case-nya adalah saat i sudah sama dengan jumlah barang, lalu fungsi mengembalikan 0. Selama berjalan, setiap pemanggilan membuat frame baru di call stack, dan saya cetak frame_id-nya supaya prosesnya terlihat.

demo() menunjukkan casting implisit (10 + 0.5) dan eksplisit (int(12.9)), urutan operator (2 + 3 * 4), operasi bitwise, pembalikan karakter "KANTIN", perbandingan float dengan math.isclose, dan variabel yang tipenya berubah saat program berjalan.

sinkron_flag(), label_flag(), cek_batas_angka(), minta_angka() adalah fungsi bantu untuk menyelaraskan status, mengubah kode flag jadi tulisan, mengecek batas angka, dan meminta input angka yang valid.

# PERULANGAN DAN GOTO

Saya memakai for untuk menampilkan dan mencari data, while untuk validasi input, dan loop menu utama sebagai pengganti do-while. Menu muncul minimal sekali dan berulang sampai saya pilih 7. Nested loop ada di kedua fungsi sorting.

Python tidak punya goto, jadi saya simulasikan dengan exception khusus bernama _Lompat. Saya hanya membuat dua label supaya terkendali: batal_jual untuk membatalkan transaksi dan selesai untuk keluar dari program.

# OUTPUT

# Menu Utama
<img width="498" height="311" alt="image" src="https://github.com/user-attachments/assets/7d777558-352c-4fe4-83d0-a6ca3a7357fa" />

Saat dijalankan, muncul menu 1 sampai 7 yang terus berulang sampai saya memilih 7.

# MENU 1 Lihat barang & flag
<img width="700" height="300" alt="image" src="https://github.com/user-attachments/assets/26d53154-7f3f-4079-b391-e86a987ac47c" />

Menampilkan tabel

# MENU 2 Jual Barang & Cetak Struk
<img width="665" height="529" alt="image" src="https://github.com/user-attachments/assets/fbd5a6dd-122d-4cd9-bdf2-a81fc91e2443" />

<img width="647" height="362" alt="image" src="https://github.com/user-attachments/assets/a255c3d4-53b2-4fb1-aba3-4dc87caef183" />

saya input beli "es teh" sebanyak 3, lalu keluar struk dengan total Rp15,000 dan stok Es Teh turun jadi 12. Kalau saya coba beli Air Mineral, muncul pesan bahwa barang habis dan transaksi dibatalkan lewat goto.

# MENU 3 Cari Barang
<img width="727" height="349" alt="image" src="https://github.com/user-attachments/assets/c5a49b9c-1f14-40ca-b22f-6c4db2836844" />

Apabila saya mencari "es teh" program menampilkan harga, stok, dan statusnya.

# Menu 4 Urutkan Harga
<img width="654" height="301" alt="image" src="https://github.com/user-attachments/assets/dea7e93b-2a0f-48be-b2a5-5769f620e9c5" />

Mengurutkan dari yang termurah hingga termahal

# Menu 5 Urutkan Stock
<img width="644" height="303" alt="image" src="https://github.com/user-attachments/assets/dda3c996-3b32-4d75-b930-bfa4b0b78bfd" />

Mengurutkan dari stock terbanyak

#  Menu 6 Laporan Rekursi & demo
<img width="575" height="485" alt="image" src="https://github.com/user-attachments/assets/7aa0a0dd-6bb6-452e-8f88-63420b56699c" />

muncul frame rekursi, lalu total pendapatan misalnya Rp15,000, dan terakhir tabel demo tipe data dan operator.

# Menu 7 Keluar
<img width="646" height="347" alt="image" src="https://github.com/user-attachments/assets/1b99ee2b-af92-4705-8666-6e9d7d31ffef" />

program berhenti








