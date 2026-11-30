# PemprogramanDasar20261

- NAMA : SEPTIYA MAHARANI
- KELAS: C
- NIM  : 2609116101

# PENJELASAN PROGRAM

## 1. Import Library

Bagian ini digunakan untuk mengambil fungsi `datetime` dari library `datetime`.

Fungsinya untuk:
- Memeriksa format tanggal reservasi.
- Memeriksa format jam reservasi.
- Memastikan tanggal dan waktu reservasi tidak berada di masa lalu.

<br>

## 2. Data dan Konstanta

Pada bagian ini, program menyiapkan tempat penyimpanan data pasien dan beberapa konstanta yang digunakan untuk mengatur status reservasi.

- `data_pasien = []` digunakan untuk menyimpan data pasien dalam bentuk list.
- `AKTIF = 1` merupakan konstanta yang menandakan bahwa reservasi pasien masih aktif.
- `TERKONFIRMASI = 2` merupakan konstanta yang menandakan bahwa reservasi pasien telah terkonfirmasi.
- `nomor_pasien = 1` digunakan sebagai nomor awal untuk membuat kode pasien secara berurutan.
- `DEBUG = False` digunakan untuk mengatur apakah pesan debugging ditampilkan atau tidak.

Konstanta `AKTIF` dan `TERKONFIRMASI` tidak ditampilkan sebagai output secara langsung, tetapi digunakan dalam proses pengaturan dan pemeriksaan status reservasi pasien.

<br>

## 3. Debugging

Bagian ini berisi fungsi `debug()` yang digunakan untuk menampilkan pesan debugging selama program dijalankan.

Fungsinya untuk:
- Membantu memeriksa proses yang sedang berlangsung.
- Memudahkan pendeteksian kesalahan program.
- Menampilkan pesan debugging ketika variabel `DEBUG` bernilai `True`.

<br>

## 4. Input dan Validasi

Bagian ini berisi beberapa fungsi yang digunakan untuk menerima dan memvalidasi input dari pengguna.

### a. Fungsi `input_teks()`

Digunakan untuk menerima input berupa teks, seperti nama dan keluhan pasien.

Fungsinya untuk memastikan input tidak kosong. Jika pengguna tidak memasukkan teks, program akan meminta input kembali.

### b. Fungsi `input_angka()`

Digunakan untuk menerima input berupa bilangan bulat, seperti umur pasien.

Fungsinya untuk:
- Memastikan input berupa angka bulat.
- Memeriksa batas integer 32-bit.
- Memastikan angka berada dalam rentang yang ditentukan.

### c. Fungsi `input_telepon()`

Digunakan untuk menerima nomor telepon pasien.

Fungsinya untuk memastikan nomor telepon hanya terdiri dari angka dan memiliki panjang 10 sampai 13 digit.

### d. Fungsi `input_tanggal()`

Digunakan untuk menerima tanggal reservasi pasien.

Fungsinya untuk:
- Memeriksa format tanggal `YYYY-MM-DD`.
- Memastikan tanggal reservasi tidak sebelum hari ini.
- Mengubah tanggal menjadi format yang seragam.

### e. Fungsi `input_jam()`

Digunakan untuk menerima jam reservasi pasien.

Fungsinya untuk:
- Memeriksa format jam `HH:MM`.
- Menggabungkan tanggal dan jam reservasi.
- Memastikan waktu reservasi lebih besar dari waktu sekarang.

<br>

## 5. Linear Search

Bagian ini berisi fungsi `cari_pasien()` yang digunakan untuk mencari data pasien berdasarkan kode pasien.

Pencarian dilakukan dengan memeriksa data pasien satu per satu menggunakan perulangan `for`.

Jika kode pasien ditemukan, fungsi mengembalikan indeks data pasien. Jika tidak ditemukan, fungsi mengembalikan nilai `-1`.

<br>

## 6. Cek Jadwal Reservasi

Bagian ini berisi fungsi `cek_jadwal()` yang digunakan untuk memeriksa ketersediaan jadwal reservasi pasien.

Fungsinya untuk:
- Memeriksa tanggal dan jam reservasi.
- Memastikan jadwal tidak digunakan oleh pasien lain.
- Mengabaikan data pasien tertentu ketika jadwal sedang diubah.

Program menggunakan operator bitwise untuk memeriksa apakah status pasien masih aktif.

<br>

## 7. Tambah Pasien

Bagian ini berisi fungsi `tambah_pasien()` yang digunakan untuk menambahkan reservasi pasien baru.

Prosesnya meliputi:
- Memasukkan data pasien.
- Melakukan validasi input.
- Memeriksa ketersediaan jadwal.
- Membuat kode pasien secara otomatis.
- Menyimpan data pasien ke dalam list `data_pasien`.

Data pasien disimpan dalam bentuk list yang berisi kode, nama, umur, nomor telepon, keluhan, tanggal, jam, dan status reservasi.

<br>

## 8. Bubble Sort

Bagian ini berisi fungsi `bubble_sort()` yang digunakan untuk mengurutkan data pasien berdasarkan tanggal reservasi.

Algoritma Bubble Sort membandingkan dua data yang berdekatan dan menukarnya apabila urutannya belum sesuai.

Proses dilakukan berulang hingga data tersusun berdasarkan tanggal reservasi.

<br>

## 9. Selection Sort

Bagian ini berisi fungsi `selection_sort()` yang digunakan untuk mengurutkan data pasien berdasarkan jam reservasi.

Algoritma Selection Sort mencari jam terkecil dari bagian data yang belum terurut, kemudian menempatkannya pada posisi yang sesuai.

<br>

## 10. Urutkan Jadwal

Bagian ini berisi fungsi `urutkan_jadwal()` yang digunakan untuk menggabungkan proses pengurutan tanggal dan jam reservasi.

Prosesnya meliputi:
- Membuat salinan data pasien.
- Mengurutkan data berdasarkan tanggal menggunakan Bubble Sort.
- Mengelompokkan pasien berdasarkan tanggal yang sama.
- Mengurutkan jam reservasi pada setiap kelompok menggunakan Selection Sort.
- Mengembalikan data yang sudah terurut.

<br>

## 11. Rekursi dan Base Case

Bagian ini berisi fungsi `hitung_pasien()` yang digunakan untuk menghitung jumlah pasien menggunakan rekursi.

Fungsi memanggil dirinya sendiri dengan indeks yang bertambah satu hingga mencapai kondisi berhenti atau base case.

Base case terjadi ketika indeks sudah mencapai jumlah data pasien. Pada kondisi tersebut, fungsi mengembalikan nilai `0`.

Parameter `kedalaman` digunakan untuk menunjukkan tingkat pemanggilan rekursi, sedangkan `tampil_stack` digunakan untuk mengatur apakah informasi call stack ditampilkan.

<br>

## 12. Persentase Keluhan

Bagian ini berisi fungsi `persentase_keluhan()` yang digunakan untuk menghitung jumlah dan persentase setiap jenis keluhan pasien.

Fungsinya untuk:
- Mengelompokkan keluhan yang sama.
- Menghitung jumlah pasien pada setiap keluhan.
- Menghitung persentase keluhan berdasarkan total pasien.

Bagian ini menggunakan nested loop atau perulangan bersarang untuk membandingkan keluhan pasien dengan daftar keluhan yang sudah ditemukan.

<br>

## 13. Tampilkan Data Pasien

Bagian ini berisi fungsi `tampil_pasien()` yang digunakan untuk menampilkan seluruh data reservasi pasien.

Data ditampilkan dalam bentuk tabel menggunakan matriks 2D.

Fungsinya untuk:
- Menampilkan data pasien yang sudah tersimpan.
- Menyusun data berdasarkan tanggal dan jam reservasi.
- Menampilkan jumlah seluruh pasien.
- Menampilkan persentase setiap keluhan pasien.

Program menggunakan formatted I/O dengan pengaturan lebar kolom agar data lebih rapi dan mudah dibaca.

<br>

## 14. Ubah Data Pasien

Bagian ini berisi fungsi `ubah_pasien()` yang digunakan untuk mengubah jadwal reservasi pasien.

Pengguna memasukkan kode pasien terlebih dahulu. Program mencari data pasien menggunakan Linear Search.

Jika data ditemukan, pengguna dapat memasukkan tanggal dan jam reservasi baru. Program kemudian memeriksa ketersediaan jadwal sebelum menyimpan perubahan.

<br>

## 15. Hapus Data Pasien

Bagian ini berisi fungsi `hapus_pasien()` yang digunakan untuk menghapus data reservasi pasien.

Prosesnya meliputi:
- Mencari pasien berdasarkan kode pasien.
- Meminta konfirmasi penghapusan.
- Menghapus data menggunakan fungsi `pop()` jika pengguna menyetujui.
- Menampilkan pesan bahwa penghapusan berhasil atau dibatalkan.

<br>

## 16. Demo Materi Pemrograman

Bagian ini berisi fungsi `demo_materi()` yang digunakan untuk menampilkan contoh penerapan materi pemrograman.

Materi yang didemonstrasikan meliputi:
- Explicit casting dan implicit casting.
- Batas integer.
- Presisi floating point.
- Operator aritmatika, logika, dan bitwise.
- Prioritas operator.
- Dynamic variable.
- Array 1D.
- Manipulasi string dan karakter.
- Simulasi pola do-while.
- Rekursi, base case, dan call stack.
- Debugging.

Demo ini digunakan sebagai bagian pembelajaran untuk menunjukkan penerapan konsep pemrograman dalam Python.

<br>

## 17. Menu Utama

Bagian ini berisi fungsi `menu()` yang digunakan untuk menampilkan pilihan menu program.

Menu terdiri dari:
1. Tambah reservasi pasien.
2. Tampilkan data pasien.
3. Ubah jadwal reservasi.
4. Hapus reservasi pasien.
5. Demo materi pemrograman.
6. Keluar.

Program menggunakan perulangan `while` agar menu terus ditampilkan selama pengguna belum memilih keluar.

Variabel `label` digunakan untuk menyimulasikan alur berbasis label. Ketika pengguna memilih menu keluar, nilai `label` berubah menjadi `"SELESAI"` sehingga perulangan berhenti.

<br>

## 18. Program Utama

Bagian ini berisi fungsi `main()` yang digunakan sebagai titik awal program.

Fungsi `main()` memanggil fungsi `menu()` untuk menjalankan program reservasi pasien.

Dengan menggunakan fungsi utama, struktur program menjadi lebih terorganisir dan mudah dijalankan.


#HASIL

1.TAMPILAN AWAL PROGRAM

><img width="252" height="167" alt="32" src="https://github.com/user-attachments/assets/739e310f-2420-4283-9175-b0f9209749a3" />

2.Tambah reservasi pasien

><img width="260" height="278" alt="33" src="https://github.com/user-attachments/assets/29d178d9-6829-44cc-901e-c94b396db452" />

3.Tampilkan data pasien

><img width="494" height="266" alt="34" src="https://github.com/user-attachments/assets/efc2e22a-8bd4-4255-9d7e-38ced399b87a" />

4.Ubah jadwal reservasi

><img width="269" height="265" alt="35" src="https://github.com/user-attachments/assets/1f9f8256-2113-4419-84af-f9b83b3b1e33" />

5.Hapus reservasi pasien

><img width="291" height="215" alt="36" src="https://github.com/user-attachments/assets/bbf3b3cb-5450-4596-b2c2-6c1c75e0c168" />

6.Demo materi pemrograman

><img width="288" height="376" alt="37" src="https://github.com/user-attachments/assets/43edea8d-2fd9-4839-bc87-ca01ac118eca" />

7.Gagal keluar dari program

><img width="291" height="319" alt="38" src="https://github.com/user-attachments/assets/44ec3cd4-17c8-4b9c-9c3e-34b35441ed32" />

8.Keluar dari program

><img width="284" height="179" alt="39" src="https://github.com/user-attachments/assets/431c8a04-3b6f-40c2-ac88-792a05759fce" />









