# PemprogramanDasar20261

- NAMA : SEPTIYA MAHARANI
- KELAS: C
- NIM  : 2609116101

# PENJELASAN PROGRAM

## 1. Import Library

> <img width="228" height="29" alt="1" src="https://github.com/user-attachments/assets/b63ec8ea-ecfb-410e-822f-0ff787e9d45d" />

Bagian ini digunakan untuk mengambil fungsi `datetime` dari library `datetime`.

Fungsinya untuk:
- Memeriksa format tanggal reservasi.
- Memeriksa format jam reservasi.
- Memastikan tanggal dan waktu reservasi tidak berada di masa lalu.

## 2. Data dan Konstanta

><img width="233" height="139" alt="2" src="https://github.com/user-attachments/assets/f15065df-40cd-4e47-832e-886fa47c4730" />

Bagian ini digunakan untuk menyiapkan tempat penyimpanan data dan nilai yang akan digunakan selama program berjalan.

Penjelasannya:
- `data_pasien = []` merupakan list kosong yang digunakan untuk menyimpan seluruh data pasien.
- `AKTIF = 1` merupakan konstanta untuk menandai status pasien aktif.
- `TERKONFIRMASI = 2` merupakan konstanta untuk menandai reservasi yang sudah dikonfirmasi.
- `nomor_pasien = 1` digunakan sebagai nomor awal untuk membuat kode pasien secara otomatis.

Kode pasien akan dibuat seperti P001, P002, P003, dan seterusnya.

## 3. Fungsi input_teks()

><img width="287" height="196" alt="3" src="https://github.com/user-attachments/assets/572190d2-4bf6-4bfb-9cc9-11536bc658fb" />

Fungsi ini digunakan untuk menerima input berupa teks dari pengguna dan memastikan input tidak kosong.

Penjelasannya:
- `def input_teks(pesan):` membuat fungsi dengan parameter `pesan` sebagai teks yang ditampilkan saat meminta input.
- `while True:` membuat perulangan agar pengguna dapat memasukkan data kembali jika input tidak sesuai.
- `input(pesan)` digunakan untuk menerima masukan dari pengguna.
- `.strip()` digunakan untuk menghapus spasi di awal dan akhir teks.
- `if nilai:` memeriksa apakah input tidak kosong.
- `return nilai` mengembalikan nilai jika input sudah benar.
- `else:` dijalankan jika input kosong.
- `print()` menampilkan pesan bahwa input tidak boleh kosong.

## 4. Fungsi input_angka()

><img width="449" height="206" alt="4" src="https://github.com/user-attachments/assets/00dc0b5c-8bcc-4b6c-988f-2741eeeda54f" />


Fungsi ini digunakan untuk menerima input berupa angka dari pengguna, seperti umur pasien.

Penjelasannya:
- `def input_angka(pesan, minimum, maksimum):` membuat fungsi dengan parameter pesan, batas minimum, dan batas maksimum.
- `while True:` mengulang proses input sampai pengguna memasukkan angka yang valid.
- `try:` digunakan untuk mencoba menjalankan proses konversi input.
- `int()` mengubah input menjadi tipe data integer atau bilangan bulat.
- `except ValueError:` menangani kesalahan jika pengguna memasukkan data yang bukan angka bulat.
- `if minimum <= nilai <= maksimum:` memeriksa apakah angka berada dalam rentang yang ditentukan.
- `return nilai` mengembalikan angka jika memenuhi ketentuan.
- `print()` menampilkan pesan kesalahan jika input tidak sesuai.

## 5. Fungsi input_telepon()

<img width="410" height="147" alt="5" src="https://github.com/user-attachments/assets/0d7d7901-e1fd-43e7-83a9-7b47dc8addf9" />

Fungsi ini digunakan untuk menerima dan memvalidasi nomor telepon pasien.

Penjelasannya:
- Fungsi menerima input nomor telepon dari pengguna.
- `.strip()` menghapus spasi di awal dan akhir input.
- `.isdigit()` memeriksa apakah seluruh karakter merupakan angka.
- `len()` menghitung jumlah digit nomor telepon.
- Program memastikan nomor telepon terdiri dari 10 sampai 13 digit.
- `return` mengembalikan nomor telepon jika sudah sesuai.
- Jika tidak sesuai, program menampilkan pesan kesalahan dan meminta input kembali.

## 6. Fungsi input_tanggal()

><img width="464" height="301" alt="6" src="https://github.com/user-attachments/assets/f7d60ba8-b9f3-47ec-b03d-a923860f2607" />


Fungsi ini digunakan untuk menerima dan memvalidasi tanggal reservasi pasien.

Penjelasannya:
- Fungsi menerima tanggal yang dimasukkan pengguna.
- `datetime.strptime()` mengubah teks tanggal menjadi objek tanggal berdasarkan format yang ditentukan.
- `try` dan `except ValueError` digunakan untuk menangani kesalahan format tanggal.
- Program memeriksa agar tanggal reservasi tidak berada sebelum tanggal hari ini.
- `return` mengembalikan tanggal jika sudah sesuai.

## 7. Fungsi input_jam()

><img width="442" height="272" alt="7" src="https://github.com/user-attachments/assets/974a84f8-3e66-4e33-9009-51cb5275e4d8" />

Fungsi ini digunakan untuk menerima dan memvalidasi jam reservasi pasien.

Penjelasannya:
- Fungsi menerima jam reservasi dari pengguna.
- `datetime.strptime()` digunakan untuk memeriksa kesesuaian format jam.
- `try` dan `except ValueError` digunakan untuk menangani kesalahan format jam.
- Program memeriksa agar waktu reservasi tidak berada di masa lalu.
- `return` mengembalikan jam jika sudah sesuai.

## 8. Fungsi cari_pasien()

><img width="275" height="200" alt="8" src="https://github.com/user-attachments/assets/e051f0bd-a569-469d-afca-33a4f4553163" />

Fungsi ini digunakan untuk mencari data pasien berdasarkan kode pasien menggunakan metode Linear Search.

Penjelasannya:
- Fungsi menerima kode pasien sebagai parameter.
- `for` digunakan untuk memeriksa data pasien satu per satu.
- `enumerate()` digunakan untuk mendapatkan indeks dan isi data pasien.
- `.upper()` mengubah kode pasien menjadi huruf kapital agar pencarian tidak membedakan huruf besar dan kecil.
- `if` memeriksa apakah kode pasien ditemukan.
- `return indeks` mengembalikan posisi data jika ditemukan.
- `return -1` menunjukkan bahwa kode pasien tidak ditemukan.

## 9. Fungsi cek_jadwal()

><img width="372" height="296" alt="9" src="https://github.com/user-attachments/assets/6cfdaae0-87c0-4109-ba4b-8a59e1f0ea2c" />

Fungsi ini digunakan untuk memeriksa ketersediaan tanggal dan jam reservasi agar tidak terjadi jadwal yang sama.

Penjelasannya:
- Fungsi menerima tanggal, jam, dan indeks pasien yang dikecualikan.
- `for` digunakan untuk memeriksa seluruh data pasien.
- Operator `&` digunakan untuk memeriksa apakah status pasien aktif.
- `if` membandingkan tanggal dan jam reservasi.
- Jika ditemukan jadwal yang sama, fungsi mengembalikan `False`.
- Jika tidak ditemukan jadwal yang bentrok, fungsi mengembalikan `True`.

## 10. Fungsi tambah_pasien()

><img width="418" height="398" alt="10" src="https://github.com/user-attachments/assets/ce072a6b-42f0-4d57-9a3c-269998f30154" /><br>
><img width="302" height="132" alt="11" src="https://github.com/user-attachments/assets/1f9bdbbf-a8a6-4fc3-a20e-62d39bd34a2a" />

Fungsi ini digunakan untuk menambahkan reservasi pasien baru.

Penjelasannya:
- Fungsi meminta pengguna memasukkan data pasien.
- Fungsi input digunakan untuk memvalidasi setiap data yang dimasukkan.
- Program memeriksa ketersediaan jadwal menggunakan `cek_jadwal()`.
- Kode pasien dibuat secara otomatis berdasarkan nomor pasien.
- Operator `|` digunakan untuk menggabungkan status aktif dan terkonfirmasi.
- `append()` digunakan untuk menambahkan data pasien ke dalam list.
- Nomor pasien bertambah untuk reservasi berikutnya.

## 11. Fungsi bubble_sort_tanggal()

><img width="379" height="212" alt="12" src="https://github.com/user-attachments/assets/53f06eed-77ef-40cf-a741-fb0dc7e9cb2d" />

Fungsi ini digunakan untuk mengurutkan data pasien berdasarkan tanggal reservasi menggunakan algoritma Bubble Sort.

Penjelasannya:
- `for` digunakan untuk melakukan perulangan pengurutan.
- Program membandingkan tanggal reservasi yang berdekatan.
- Jika urutannya tidak sesuai, posisi data akan ditukar.
- Proses dilakukan sampai tanggal reservasi tersusun secara berurutan.

## 12. Fungsi selection_sort_jam()

><img width="350" height="200" alt="13" src="https://github.com/user-attachments/assets/624113bf-7988-4bb4-83fe-0c7b888470cc" />


Fungsi ini digunakan untuk mengurutkan jam reservasi menggunakan algoritma Selection Sort.

Penjelasannya:
- Program mencari jam reservasi paling awal pada bagian data yang belum terurut.
- Variabel indeks digunakan untuk menyimpan posisi jam paling awal.
- Data ditukar jika ditemukan jam yang lebih awal.
- Proses diulang sampai jam reservasi tersusun secara berurutan.

## 13. Fungsi urutkan_jadwal()

><img width="428" height="235" alt="14" src="https://github.com/user-attachments/assets/c339ddaa-7b25-425b-a0d9-7e1faa476649" />

Fungsi ini digunakan untuk menggabungkan proses pengurutan tanggal dan jam reservasi.

Penjelasannya:
- Fungsi memanggil `bubble_sort_tanggal()` untuk mengurutkan tanggal.
- Fungsi memanggil `selection_sort_jam()` untuk mengurutkan jam.
- Hasilnya, jadwal pasien tersusun berdasarkan tanggal dan jam reservasi.

## 14. Fungsi hitung_pasien()

><img width="299" height="158" alt="15" src="https://github.com/user-attachments/assets/2ec6cc13-e083-4947-8a75-c99f153403da" />

Fungsi ini digunakan untuk menghitung jumlah seluruh pasien menggunakan konsep rekursi.

Penjelasannya:
- Fungsi menerima parameter `indeks` sebagai posisi data yang sedang dihitung.
- `if` digunakan untuk memeriksa kondisi berhenti atau base case.
- Jika indeks sudah mencapai jumlah data pasien, fungsi mengembalikan nilai `0`.
- Jika belum, fungsi menambahkan `1` dan memanggil dirinya sendiri dengan indeks berikutnya.
- Proses berhenti ketika seluruh data pasien sudah dihitung.

## 15. Fungsi persentase_keluhan()

><img width="357" height="345" alt="16" src="https://github.com/user-attachments/assets/0de9286d-45e6-4a52-81a5-598c6e9b6655" />

><img width="386" height="217" alt="17" src="https://github.com/user-attachments/assets/ef130bb9-89ab-4017-a369-be8a8507a724" />

Fungsi ini digunakan untuk menghitung persentase reservasi berdasarkan jenis keluhan pasien.

Penjelasannya:
- Program memeriksa apakah terdapat data pasien.
- Keluhan pasien dikumpulkan berdasarkan jenis keluhan yang berbeda.
- `.lower()` mengubah teks menjadi huruf kecil agar perbedaan huruf kapital tidak memengaruhi pengelompokan.
- `.strip()` menghapus spasi di awal dan akhir teks.
- Perulangan digunakan untuk menghitung jumlah pasien pada setiap jenis keluhan.
- Persentase dihitung dengan membagi jumlah pasien berdasarkan keluhan dengan total pasien, kemudian dikalikan 100.
- Hasil ditampilkan dengan dua angka di belakang koma.

## 16. Fungsi tampil_pasien()

><img width="311" height="375" alt="18" src="https://github.com/user-attachments/assets/2ba322a2-cc60-4b85-b43c-5d7fc2e66d00" />

><img width="377" height="293" alt="19" src="https://github.com/user-attachments/assets/3f40e2e8-71a6-4f1e-8d55-bcd08dc65a1c" />


Fungsi ini digunakan untuk menampilkan seluruh data pasien yang sudah tersimpan.

Penjelasannya:
- Program memeriksa apakah data pasien tersedia.
- `.copy()` digunakan untuk menyalin list data pasien agar pengurutan tidak mengubah urutan data asli.
- Fungsi `urutkan_jadwal()` digunakan untuk mengurutkan jadwal pasien.
- List dua dimensi digunakan untuk menyusun data pasien dalam bentuk tabel.
- Perulangan digunakan untuk menampilkan setiap baris data.
- Fungsi `hitung_pasien()` digunakan untuk menghitung jumlah seluruh pasien.
- Fungsi `persentase_keluhan()` digunakan untuk menampilkan persentase reservasi berdasarkan keluhan.

## 17. Fungsi ubah_pasien()

><img width="404" height="400" alt="20" src="https://github.com/user-attachments/assets/71018491-fcdf-4495-9cfc-facc9a5905d9" />

><img width="287" height="154" alt="21" src="https://github.com/user-attachments/assets/19a7b3b7-47b4-4805-aba1-934906a9db7f" />

Fungsi ini digunakan untuk mengubah data pasien yang sudah tersimpan.

Penjelasannya:
- Pengguna memasukkan kode pasien yang ingin diubah.
- Fungsi `cari_pasien()` digunakan untuk mencari data berdasarkan kode pasien.
- Jika kode ditemukan, program meminta pengguna memasukkan data baru.
- Program memeriksa kembali ketersediaan jadwal menggunakan `cek_jadwal()`.
- Jika data baru valid dan jadwal tersedia, data pasien diperbarui.
- Jika kode tidak ditemukan atau jadwal bentrok, program menampilkan pesan kesalahan.

## 18. Fungsi hapus_pasien()

><img width="361" height="366" alt="22" src="https://github.com/user-attachments/assets/a2cc483e-5808-4578-87ed-7c8477ecb476" />

Fungsi ini digunakan untuk menghapus data pasien berdasarkan kode pasien.

Penjelasannya:
- Pengguna memasukkan kode pasien yang ingin dihapus.
- Fungsi `cari_pasien()` digunakan untuk mencari data pasien.
- Jika kode ditemukan, program meminta konfirmasi penghapusan.
- Jika pengguna menyetujui, `pop()` digunakan untuk menghapus data dari list.
- Jika pengguna membatalkan, data pasien tetap tersimpan.

## 19. Fungsi menu()

><img width="326" height="202" alt="23" src="https://github.com/user-attachments/assets/cf1f97b5-589c-452d-9071-9e71c85cbe3f" />

Fungsi ini digunakan untuk menampilkan pilihan menu utama program.

Menu yang tersedia:
1. Tambah reservasi pasien.
2. Tampilkan data pasien.
3. Ubah data pasien.
4. Hapus data pasien.
5. Keluar.

Fungsi ini membantu pengguna memilih fitur yang ingin dijalankan.

## 20. Program Utama

><img width="403" height="372" alt="24" src="https://github.com/user-attachments/assets/195c834d-1212-4489-9702-dee3246fb156" />

Bagian ini merupakan bagian yang mengatur jalannya seluruh program.

Penjelasannya:
- `while True:` digunakan agar menu terus ditampilkan selama program belum dihentikan.
- `menu()` digunakan untuk menampilkan pilihan menu.
- `input()` menerima pilihan pengguna.
- `if`, `elif`, dan `else` digunakan untuk menentukan fungsi yang dijalankan berdasarkan pilihan pengguna.
- Jika pengguna memilih menu 1 sampai 4, program menjalankan fungsi sesuai pilihan.
- Jika pengguna memilih menu 5, `break` digunakan untuk menghentikan perulangan dan mengakhiri program.
- Jika pilihan tidak sesuai, program menampilkan pesan bahwa pilihan tidak valid.

# HASIL

1.Tampilan utama

><img width="292" height="197" alt="25" src="https://github.com/user-attachments/assets/32fd5a73-df56-406a-962d-33ea79913d3e" />

2.Jika memilih Pilihan 1.Tambah Reservasi Pasien

><img width="325" height="413" alt="26" src="https://github.com/user-attachments/assets/32481a9f-3bcd-4d48-81e1-a76a66aba23a" />

3.Jika memilih Pilihan 2.Tampilkan Data Pasien

><img width="644" height="265" alt="27" src="https://github.com/user-attachments/assets/e7182e81-a61f-447c-a8de-a4a1318fb944" />

4.Jika memilih 3.Ubah data pasien

><img width="311" height="303" alt="28" src="https://github.com/user-attachments/assets/ae1443cb-624b-4b50-90c0-43da15d0532a" />

5.Jika memilih 3.Hapus data pasien

><img width="308" height="232" alt="29" src="https://github.com/user-attachments/assets/11bf4eb4-a696-4e6c-8f5c-a80d7c3be7d5" />

6.Jika gagal keluar dari program

><img width="291" height="179" alt="30" src="https://github.com/user-attachments/assets/4c96829b-388b-4f52-8233-8927dbce0f82" />

7.Berhasil keluar dari program

><img width="310" height="217" alt="31" src="https://github.com/user-attachments/assets/125d2a53-7534-4db5-a08c-e90fe6865148" />






