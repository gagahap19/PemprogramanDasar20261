#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <limits.h>
#include <float.h>
#include <math.h>

#define MAX_BUKU 50
#define PANJANG_JUDUL 60
#define JUMLAH_KATEGORI 3
#define JUMLAH_PERIODE 2

/* Flag bitwise untuk status buku */
#define TERSEDIA 1
#define FAVORIT  2
#define BARU     4

/* Matriks: jumlah peminjaman per kategori dan periode */
int riwayatPinjam[JUMLAH_KATEGORI][JUMLAH_PERIODE] = {{0, 0}, {0, 0}, {0, 0}};
const char *namaKategori[JUMLAH_KATEGORI] = {"Pemrograman", "Teknologi", "Umum"};
int bacaInteger(const char *pesan, int minimum, int maksimum) {
    char buffer[100];
    char *akhir;
    long nilai;
    ulang_input:
    printf("%s", pesan);
    if (fgets(buffer, sizeof(buffer), stdin) == NULL) return minimum;
    nilai = strtol(buffer, &akhir, 10);
    if (akhir == buffer || (*akhir != '\n' && *akhir != '\0') || nilai < minimum || nilai > maksimum) {
        printf("Input tidak valid. Masukkan angka %d sampai %d.\n", minimum, maksimum);
        goto ulang_input; /* goto terkendali untuk mengulang input */
    }
    return (int)nilai;
}

double bacaHarga(const char *pesan) {
    char buffer[100];
    char *akhir;
    double nilai;
    while (1) {
        printf("%s", pesan);
        if (fgets(buffer, sizeof(buffer), stdin) == NULL) return 0.0;
        nilai = strtod(buffer, &akhir);
        if (akhir != buffer && (*akhir == '\n' || *akhir == '\0') && nilai >= 0.0 && nilai <= 1000000000.0) {
            return nilai;
        }
        printf("Harga tidak valid. Masukkan angka 0 sampai 1.000.000.000.\n");
    }
}

void tampilkanHeader(void) {
    printf("\n===============================================================\n");
    printf("                 APLIKASI PERPUSTAKAAN MINI                   \n");
    printf("===============================================================\n");
}

void tampilkanBuku(int kode[], char judul[][PANJANG_JUDUL], int stok[], double harga[], unsigned int status[], int jumlah) {
    int i;
    printf("\n+------+--------------------------------+--------+---------------+------------------+\n");
    printf("| Kode | Judul                          | Stok   | Harga (Rp)    | Status           |\n");
    printf("+------+--------------------------------+--------+---------------+------------------+\n");
    for (i = 0; i < jumlah; i++) {
        char teksStatus[20] = "";
        if (status[i] & TERSEDIA) strcat(teksStatus, "Ada ");
        else strcat(teksStatus, "Habis ");
        if (status[i] & FAVORIT) strcat(teksStatus, "Favorit ");
        if (status[i] & BARU) strcat(teksStatus, "Baru");
        printf("| %-4d | %-30.30s | %-6d | %13.2f | %-16.16s |\n", kode[i], judul[i], stok[i], harga[i], teksStatus);
    }
    printf("+------+--------------------------------+--------+---------------+------------------+\n");
    if (jumlah == 0) printf("Belum ada data buku.\n");
}

int cariBuku(int kode[], int jumlah, int target) {
    int i;
    for (i = 0; i < jumlah; i++) {
        if (kode[i] == target) return i; /* Linear Search */
    }
    return -1;
}

void tukarData(int kode[], char judul[][PANJANG_JUDUL], int stok[], double harga[], unsigned int status[], int a, int b) {
    int tempKode = kode[a], tempStok = stok[a];
    double tempHarga = harga[a];
    unsigned int tempStatus = status[a];
    char tempJudul[PANJANG_JUDUL];
    strcpy(tempJudul, judul[a]);
    kode[a] = kode[b]; kode[b] = tempKode;
    stok[a] = stok[b]; stok[b] = tempStok;
    harga[a] = harga[b]; harga[b] = tempHarga;
    status[a] = status[b]; status[b] = tempStatus;
    strcpy(judul[a], judul[b]);
    strcpy(judul[b], tempJudul);
}

void bubbleSortStok(int kode[], char judul[][PANJANG_JUDUL], int stok[], double harga[], unsigned int status[], int jumlah) {
    int i, j;
    for (i = 0; i < jumlah - 1; i++) {
        for (j = 0; j < jumlah - i - 1; j++) { /* nested loop */
            if (stok[j] > stok[j + 1]) tukarData(kode, judul, stok, harga, status, j, j + 1);
        }
    }
    printf("Data berhasil diurutkan berdasarkan stok (Bubble Sort).\n");
}

void selectionSortKode(int kode[], char judul[][PANJANG_JUDUL], int stok[], double harga[], unsigned int status[], int jumlah) {
    int i, j, indeksMin;
    for (i = 0; i < jumlah - 1; i++) {
        indeksMin = i;
        for (j = i + 1; j < jumlah; j++) {
            if (kode[j] < kode[indeksMin]) indeksMin = j;
        }
        if (indeksMin != i) tukarData(kode, judul, stok, harga, status, i, indeksMin);
    }
    printf("Data berhasil diurutkan berdasarkan kode (Selection Sort).\n");
}

long long hitungTotalStokRekursif(int stok[], int jumlah) {
    if (jumlah <= 0) return 0; /* base case */
    return stok[jumlah - 1] + hitungTotalStokRekursif(stok, jumlah - 1);
}

void tampilkanMatriks(void) {
    int i, j;
    printf("\nRIWAYAT PEMINJAMAN BUKU\n");
    printf("+----------------+------------+------------+\n");
    printf("| Kategori       | Periode 1  | Periode 2  |\n");
    printf("+----------------+------------+------------+\n");
    for (i = 0; i < JUMLAH_KATEGORI; i++) {
        printf("| %-14s |", namaKategori[i]);
        for (j = 0; j < JUMLAH_PERIODE; j++) {
            printf(" %10d |", riwayatPinjam[i][j]);
        }
        printf("\n");
    }
    printf("+----------------+------------+------------+\n");
}

void tampilkanBatasTipe(void) {
    printf("\nBATAS TIPE DATA PADA SISTEM INI\n");
    printf("char       : %d sampai %d\n", CHAR_MIN, CHAR_MAX);
    printf("short      : %d sampai %d\n", SHRT_MIN, SHRT_MAX);
    printf("int        : %d sampai %d\n", INT_MIN, INT_MAX);
    printf("unsigned   : 0 sampai %u\n", UINT_MAX);
    printf("float      : presisi sekitar %d digit desimal\n", FLT_DIG);
    printf("double     : presisi sekitar %d digit desimal\n", DBL_DIG);
    printf("Pengecekan kapasitas: jumlah data maksimum = %d buku.\n", MAX_BUKU);
}

int main(void) {
    int kode[MAX_BUKU] = {101, 102, 103};
    char judul[MAX_BUKU][PANJANG_JUDUL] = {"Dasar Pemrograman C", "Internet of Things", "Teknologi Informasi"};
    int stok[MAX_BUKU] = {5, 8, 3};
    double harga[MAX_BUKU] = {75000.0, 90000.0, 65000.0};
    unsigned int status[MAX_BUKU] = {TERSEDIA | FAVORIT, TERSEDIA | BARU, TERSEDIA};
    int jumlah = 3;
    int pilihan, i, posisi, kodeCari, kategori, periode, jumlahPinjam;
    long long stokSementara;
    double totalHarga, konversiStok;
    char inputJudul[PANJANG_JUDUL];

    do {
        tampilkanHeader();
        printf("1. Lihat semua buku\n");
        printf("2. Tambah buku\n");
        printf("3. Cari buku (Linear Search)\n");
        printf("4. Urutkan stok (Bubble Sort)\n");
        printf("5. Urutkan kode (Selection Sort)\n");
        printf("6. Pinjam buku\n");
        printf("7. Lihat matriks riwayat peminjaman\n");
        printf("8. Lihat total stok dan demonstrasi tipe data\n");
        printf("0. Keluar\n");
        pilihan = bacaInteger("Pilih menu: ", 0, 8);

        switch (pilihan) {
            case 1:
                tampilkanBuku(kode, judul, stok, harga, status, jumlah);
                break;
            case 2:
                if (jumlah >= MAX_BUKU) {
                    printf("Kapasitas penuh! Maksimal %d buku.\n", MAX_BUKU);
                    break;
                }
                kode[jumlah] = bacaInteger("Masukkan kode buku: ", 1, INT_MAX);
                if (cariBuku(kode, jumlah, kode[jumlah]) != -1) {
                    printf("Kode sudah digunakan. Data tidak ditambahkan.\n");
                    break;
                }
                printf("Masukkan judul buku: ");
                if (fgets(inputJudul, sizeof(inputJudul), stdin) == NULL) inputJudul[0] = '\0';
                inputJudul[strcspn(inputJudul, "\n")] = '\0'; /* manipulasi string */
                if (strlen(inputJudul) == 0) strcpy(inputJudul, "Tanpa Judul");
                strcpy(judul[jumlah], inputJudul);
                stok[jumlah] = bacaInteger("Masukkan stok: ", 0, INT_MAX);
                harga[jumlah] = bacaHarga("Masukkan harga (Rp): ");
                status[jumlah] = (stok[jumlah] > 0) ? TERSEDIA : 0;
                if (stok[jumlah] > 0) status[jumlah] |= BARU;
                jumlah++; /* perubahan nilai variabel saat program berjalan */
                printf("Buku berhasil ditambahkan. Jumlah data sekarang: %d\n", jumlah);
                break;
            case 3:
                kodeCari = bacaInteger("Masukkan kode yang dicari: ", 1, INT_MAX);
                posisi = cariBuku(kode, jumlah, kodeCari);
                if (posisi >= 0) {
                    printf("Buku ditemukan: %s | Stok: %d | Harga: Rp%.2f\n", judul[posisi], stok[posisi], harga[posisi]);
                } else printf("Buku dengan kode %d tidak ditemukan.\n", kodeCari);
                break;
            case 4:
                bubbleSortStok(kode, judul, stok, harga, status, jumlah);
                tampilkanBuku(kode, judul, stok, harga, status, jumlah);
                break;
            case 5:
                selectionSortKode(kode, judul, stok, harga, status, jumlah);
                tampilkanBuku(kode, judul, stok, harga, status, jumlah);
                break;
            case 6:
                kodeCari = bacaInteger("Masukkan kode buku: ", 1, INT_MAX);
                posisi = cariBuku(kode, jumlah, kodeCari);
                if (posisi == -1) {
                    printf("Buku tidak ditemukan.\n");
                    break;
                }
                jumlahPinjam = bacaInteger("Jumlah yang dipinjam: ", 1, INT_MAX);
                if (jumlahPinjam > stok[posisi] || !(status[posisi] & TERSEDIA)) {
                    printf("Stok tidak mencukupi atau buku tidak tersedia.\n");
                    break;
                }
                kategori = bacaInteger("Kategori (1 Pemrograman, 2 Teknologi, 3 Umum): ", 1, 3) - 1;
                periode = bacaInteger("Periode (1 atau 2): ", 1, 2) - 1;
                /* Cek agar penambahan tidak melewati batas int */
                if (riwayatPinjam[kategori][periode] > INT_MAX - jumlahPinjam) {
                    printf("Riwayat peminjaman mencapai batas kapasitas int.\n");
                    break;
                }
                stok[posisi] -= jumlahPinjam;
                riwayatPinjam[kategori][periode] += jumlahPinjam;
                if (stok[posisi] == 0) status[posisi] &= ~TERSEDIA;
                printf("Peminjaman berhasil. Sisa stok: %d\n", stok[posisi]);
                break;
            case 7:
                tampilkanMatriks();
                break;
            case 8:
                /* Cast eksplisit int ke double; konversi implisit saat int ditambahkan ke double */
                stokSementara = hitungTotalStokRekursif(stok, jumlah);
                konversiStok = (double)stokSementara; /* cast eksplisit long long ke double */
                totalHarga = 0.0;
                for (i = 0; i < jumlah; i++) totalHarga += stok[i] * harga[i]; /* int dikonversi implisit ke double */
                printf("Total seluruh stok: %lld buku\n", hitungTotalStokRekursif(stok, jumlah));
                printf("Perkiraan nilai persediaan: Rp%.2f\n", totalHarga);
                printf("Contoh variabel dinamis: stokSementara = %lld, setelah ditambah 2 menjadi %lld.\n", stokSementara, stokSementara + 2);
                printf("Hasil cast eksplisit total stok ke double: %.1f\n", konversiStok);
                printf("Contoh presisi floating-point: 0.1 + 0.2 = %.17f\n", 0.1 + 0.2);
                printf("Selisih dari 0.3 = %.17g (karena representasi biner floating-point).\n", fabs((0.1 + 0.2) - 0.3));
                tampilkanBatasTipe();
                break;
            case 0:
                printf("Terima kasih. Program selesai.\n");
                break;
        }
        if (pilihan != 0) {
            printf("\nTekan Enter untuk kembali ke menu...");
            { char jeda[8]; fgets(jeda, sizeof(jeda), stdin); }
        }
    } while (pilihan != 0); /* do-while */

    return 0;
}
