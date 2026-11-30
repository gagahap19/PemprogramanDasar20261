
#include <iostream>
#include <iomanip>
#include <cstring>
#include <limits>
#include <cmath>
#include <cstdint>
#include <climits>

using namespace std;

// ==========================================
// KONSTANTA DAN BATAS KAPASITAS
// ==========================================

const int MAX_BUKU = 50;
const int JUMLAH_BULAN = 3;

// Bitwise flag
const unsigned int AKTIF = 1;
const unsigned int PROMO = 2;
const unsigned int BEST_SELLER = 4;

// ==========================================
// STRUKTUR DATA
// ==========================================

struct Buku {
    char judul[50];
    char penulis[40];
    int stok;
    double harga;
    unsigned int status;
};

// Array satu dimensi
Buku daftarBuku[MAX_BUKU];

// Matriks dua dimensi: penjualan per bulan
int penjualan[MAX_BUKU][JUMLAH_BULAN] = {0};

// ==========================================
// DEKLARASI FUNGSI
// ==========================================

int bacaInteger(const char* pesan, int min, int max);
double bacaDouble(const char* pesan, double min, double max);

void tambahBuku(Buku data[], int &jumlah);
void tampilkanBuku(const Buku data[], int jumlah);
void cariBuku(const Buku data[], int jumlah);
void bubbleSort(Buku data[], int jumlah);
void selectionSort(Buku data[], int jumlah);
void catatPenjualan(Buku data[], int jumlah);
void tampilkanPenjualan(const Buku data[], int jumlah);
void tampilkanBatasTipeData();
void demonstrasiOperator();
void tampilkanStatus(unsigned int status);

// Fungsi rekursif
int totalStokRekursif(const Buku data[], int jumlah);

// ==========================================
// FUNGSI INPUT INTEGER
// Menggunakan GOTO secara terkendali
// ==========================================

int bacaInteger(const char* pesan, int min, int max) {
    int nilai;

ulang_input:

    cout << pesan;

    if (!(cin >> nilai)) {
        cout << "Input harus berupa angka!\n";

        cin.clear();
        cin.ignore(numeric_limits<streamsize>::max(), '\n');

        goto ulang_input;
    }

    if (nilai < min || nilai > max) {
        cout << "Input harus antara "
             << min << " sampai " << max << "!\n";

        goto ulang_input;
    }

    return nilai;
}

// ==========================================
// FUNGSI INPUT DOUBLE
// ==========================================

double bacaDouble(const char* pesan, double min, double max) {
    double nilai;

    while (true) {
        cout << pesan;

        if (cin >> nilai &&
            isfinite(nilai) &&
            nilai >= min && nilai <= max) {
            return nilai;
        }

        cout << "Input tidak valid!\n";

        cin.clear();
        cin.ignore(numeric_limits<streamsize>::max(), '\n');
    }
}

// ==========================================
// MENAMBAHKAN DATA BUKU
// ==========================================

void tambahBuku(Buku data[], int &jumlah) {

    if (jumlah >= MAX_BUKU) {
        cout << "\nKapasitas penyimpanan buku penuh!\n";
        return;
    }

    Buku bukuBaru;

    cout << "\n=== TAMBAH DATA BUKU ===\n";

    cout << "Judul buku   : ";
    cin >> ws;
    cin.getline(bukuBaru.judul, 50);

    cout << "Nama penulis : ";
    cin.getline(bukuBaru.penulis, 40);

    bukuBaru.stok = bacaInteger(
        "Jumlah stok  : ", 0, 1000000
    );

    bukuBaru.harga = bacaDouble(
        "Harga buku   : ", 0.01, 1000000000.0
    );

    bukuBaru.status = AKTIF;

    int pilihanPromo = bacaInteger(
        "Apakah buku promo? (1=Ya, 0=Tidak): ", 0, 1
    );

    if (pilihanPromo == 1) {
        bukuBaru.status |= PROMO;
    }

    // Manipulasi string dengan char array
    strncpy(data[jumlah].judul, bukuBaru.judul, 49);
    data[jumlah].judul[49] = '\0';

    strncpy(data[jumlah].penulis, bukuBaru.penulis, 39);
    data[jumlah].penulis[39] = '\0';

    data[jumlah].stok = bukuBaru.stok;
    data[jumlah].harga = bukuBaru.harga;
    data[jumlah].status = bukuBaru.status;

    jumlah++;

    cout << "\nBuku berhasil ditambahkan!\n";
}

// ==========================================
// MENAMPILKAN DATA BUKU
// Menggunakan perulangan FOR
// ==========================================

void tampilkanBuku(const Buku data[], int jumlah) {

    cout << "\n================ DAFTAR BUKU ================\n";

    if (jumlah == 0) {
        cout << "Belum ada data buku.\n";
        return;
    }

    cout << left
         << setw(5) << "No"
         << setw(22) << "Judul"
         << setw(18) << "Penulis"
         << setw(10) << "Stok"
         << setw(18) << "Harga"
         << "Status\n";

    cout << string(85, '-') << "\n";

    for (int i = 0; i < jumlah; i++) {

        cout << left
             << setw(5) << i + 1
             << setw(22) << data[i].judul
             << setw(18) << data[i].penulis
             << setw(10) << data[i].stok
             << "Rp " << setw(14) << fixed
             << setprecision(2) << data[i].harga;

        tampilkanStatus(data[i].status);

        cout << "\n";
    }
}

// ==========================================
// MENAMPILKAN STATUS DENGAN BITWISE
// ==========================================

void tampilkanStatus(unsigned int status) {

    if (status & AKTIF) {
        cout << "[AKTIF] ";
    }

    if (status & PROMO) {
        cout << "[PROMO] ";
    }

    if (status & BEST_SELLER) {
        cout << "[BEST SELLER] ";
    }
}

// ==========================================
// LINEAR SEARCH
// ==========================================

void cariBuku(const Buku data[], int jumlah) {

    char kataKunci[50];

    cout << "\n=== PENCARIAN BUKU ===\n";
    cout << "Masukkan judul buku: ";

    cin >> ws;
    cin.getline(kataKunci, 50);

    bool ditemukan = false;

    // Linear Search
    int i = 0;

    while (i < jumlah && !ditemukan) {

        if (strcmp(data[i].judul, kataKunci) == 0) {

            cout << "\nBuku ditemukan!\n";
            cout << "Judul  : " << data[i].judul << "\n";
            cout << "Penulis: " << data[i].penulis << "\n";
            cout << "Stok   : " << data[i].stok << "\n";
            cout << "Harga  : Rp "
                 << fixed << setprecision(2)
                 << data[i].harga << "\n";

            ditemukan = true;
        }

        i++;
    }

    if (!ditemukan) {
        cout << "Buku tidak ditemukan.\n";
    }
}

// ==========================================
// BUBBLE SORT
// Mengurutkan harga dari termurah
// ==========================================

void bubbleSort(Buku data[], int jumlah) {

    for (int i = 0; i < jumlah - 1; i++) {

        for (int j = 0; j < jumlah - i - 1; j++) {

            if (data[j].harga > data[j + 1].harga) {

                Buku sementara = data[j];

                data[j] = data[j + 1];

                data[j + 1] = sementara;
            }
        }
    }

    cout << "\nData berhasil diurutkan berdasarkan harga!\n";
}

// ==========================================
// SELECTION SORT
// Mengurutkan stok dari terbesar
// ==========================================

void selectionSort(Buku data[], int jumlah) {

    for (int i = 0; i < jumlah - 1; i++) {

        int indeksMaks = i;

        for (int j = i + 1; j < jumlah; j++) {

            if (data[j].stok > data[indeksMaks].stok) {
                indeksMaks = j;
            }
        }

        Buku sementara = data[i];

        data[i] = data[indeksMaks];

        data[indeksMaks] = sementara;
    }

    cout << "\nData berhasil diurutkan berdasarkan stok!\n";
}

// ==========================================
// MENCATAT PENJUALAN
// ==========================================

void catatPenjualan(Buku data[], int jumlah) {

    if (jumlah == 0) {
        cout << "\nBelum ada buku yang tersedia.\n";
        return;
    }

    tampilkanBuku(data, jumlah);

    int nomor = bacaInteger(
        "\nPilih nomor buku: ", 1, jumlah
    );

    int indeks = nomor - 1;

    int bulan = bacaInteger(
        "Pilih bulan (1-3): ", 1, JUMLAH_BULAN
    );

    int jumlahJual = bacaInteger(
        "Jumlah buku terjual: ", 1, 1000000
    );

    // Pengecekan kapasitas stok
    if (jumlahJual > data[indeks].stok) {
        cout << "\nStok buku tidak mencukupi!\n";
        return;
    }

    // Variabel dinamis: stok berubah setelah penjualan
    int stokSebelum = data[indeks].stok;

    data[indeks].stok -= jumlahJual;

    int stokSesudah = data[indeks].stok;

    // Matriks dua dimensi
    penjualan[indeks][bulan - 1] += jumlahJual;

    // Konversi implisit int ke double
    double total = jumlahJual * data[indeks].harga;

    // Menjaga ketelitian dua angka desimal
    total = round(total * 100.0) / 100.0;

    // Konversi eksplisit double ke int
    int jumlahBukuTerjual =
        static_cast<int>(jumlahJual);

    cout << "\n=== STRUK PENJUALAN ===\n";

    cout << "Judul buku       : "
         << data[indeks].judul << "\n";

    cout << "Stok sebelumnya : "
         << stokSebelum << "\n";

    cout << "Jumlah terjual   : "
         << jumlahBukuTerjual << "\n";

    cout << "Stok sekarang    : "
         << stokSesudah << "\n";

    cout << "Total pembayaran : Rp "
         << fixed << setprecision(2)
         << total << "\n";

    // Mengubah status best seller
    if (penjualan[indeks][0] +
        penjualan[indeks][1] +
        penjualan[indeks][2] >= 10) {

        data[indeks].status |= BEST_SELLER;
    }

    cout << "\nPenjualan berhasil dicatat!\n";
}

// ==========================================
// MENAMPILKAN MATRIKS PENJUALAN
// Menggunakan NESTED LOOP
// ==========================================

void tampilkanPenjualan(const Buku data[], int jumlah) {

    cout << "\n============= LAPORAN PENJUALAN =============\n";

    if (jumlah == 0) {
        cout << "Belum ada data buku.\n";
        return;
    }

    cout << left << setw(22) << "Judul Buku"
         << setw(12) << "Bulan 1"
         << setw(12) << "Bulan 2"
         << setw(12) << "Bulan 3"
         << "Total\n";

    cout << string(70, '-') << "\n";

    // Nested loop untuk menampilkan matriks
    for (int i = 0; i < jumlah; i++) {

        int total = 0;

        cout << left << setw(22) << data[i].judul;

        for (int j = 0; j < JUMLAH_BULAN; j++) {

            cout << setw(12) << penjualan[i][j];

            total += penjualan[i][j];
        }

        cout << total << "\n";
    }
}

// ==========================================
// FUNGSI REKURSIF
// Menghitung total seluruh stok
// ==========================================

int totalStokRekursif(const Buku data[], int jumlah) {

    // Base case
    if (jumlah <= 0) {
        return 0;
    }

    // Recursive call
    return data[jumlah - 1].stok +
           totalStokRekursif(data, jumlah - 1);
}

// ==========================================
// BATAS KAPASITAS TIPE DATA PRIMITIF
// ==========================================

void tampilkanBatasTipeData() {

    cout << "\n====== BATAS KAPASITAS TIPE DATA ======\n";

    cout << "INT minimum  : " << numeric_limits<int>::min() << "\n";
    cout << "INT maksimum : " << numeric_limits<int>::max() << "\n";

    cout << "CHAR maksimum: "
         << static_cast<int>(numeric_limits<char>::max()) << "\n";

    cout << "FLOAT maksimum: "
         << numeric_limits<float>::max() << "\n";

    cout << "DOUBLE maksimum: "
         << numeric_limits<double>::max() << "\n";

    cout << "Kapasitas array buku: "
         << MAX_BUKU << " data\n";

    cout << "\nPengecekan kapasitas dilakukan sebelum\n";
    cout << "penambahan buku dan pencatatan penjualan.\n";
}

// ==========================================
// DEMONSTRASI OPERATOR
// Aritmetika, logika, bitwise, type casting
// ==========================================

void demonstrasiOperator() {

    cout << "\n====== DEMONSTRASI OPERATOR ======\n";

    int a = 10;
    int b = 3;

    // Aritmetika
    cout << "a + b = " << a + b << "\n";
    cout << "a - b = " << a - b << "\n";
    cout << "a * b = " << a * b << "\n";
    cout << "a / b = " << a / b << "\n";
    cout << "a % b = " << a % b << "\n";

    // Konversi implisit
    double hasilImplisit = a;

    cout << "\nKonversi implisit int ke double: "
         << hasilImplisit << "\n";

    // Konversi eksplisit
    double nilai = 15.75;

    int hasilEksplisit = static_cast<int>(nilai);

    cout << "Konversi eksplisit double ke int: "
         << hasilEksplisit << "\n";

    // Logika dan operator precedence
    bool kondisi = (a > b) && (b > 0);

    cout << "Operator logika AND: "
         << kondisi << "\n";

    cout << "Operator precedence (a+b*2): "
         << a + b * 2 << "\n";

    // Bitwise
    unsigned int fitur = AKTIF | PROMO;

    cout << "Bitwise OR (AKTIF | PROMO): "
         << fitur << "\n";

    cout << "Pengecekan bitwise AND PROMO: "
         << ((fitur & PROMO) != 0) << "\n";

    fitur |= BEST_SELLER;

    cout << "Setelah menambahkan BEST SELLER: "
         << fitur << "\n";

    // Presisi floating-point
    double harga = 12500.555;

    double hargaAkurat = round(harga * 100.0) / 100.0;

    cout << "Harga setelah pembulatan: Rp "
         << fixed << setprecision(2)
         << hargaAkurat << "\n";
}

// ==========================================
// PROGRAM UTAMA
// MENGGUNAKAN DO-WHILE
// ==========================================

int main() {

    int jumlahBuku = 0;
    int pilihan;

    cout << fixed << setprecision(2);

    cout << "============================================\n";
    cout << "       APLIKASI MANAJEMEN TOKO BUKU\n";
    cout << "============================================\n";

    do {

        cout << "\n=============== MENU UTAMA ===============\n";

        cout << "1. Tambah Data Buku\n";
        cout << "2. Tampilkan Data Buku\n";
        cout << "3. Cari Buku (Linear Search)\n";
        cout << "4. Urutkan Harga (Bubble Sort)\n";
        cout << "5. Urutkan Stok (Selection Sort)\n";
        cout << "6. Catat Penjualan\n";
        cout << "7. Laporan Matriks Penjualan\n";
        cout << "8. Hitung Total Stok (Rekursif)\n";
        cout << "9. Batas Kapasitas Tipe Data\n";
        cout << "10. Demonstrasi Operator\n";
        cout << "0. Keluar\n";

        cout << "==========================================\n";

        pilihan = bacaInteger(
            "Masukkan pilihan: ", 0, 10
        );

        switch (pilihan) {

            case 1:
                tambahBuku(daftarBuku, jumlahBuku);
                break;

            case 2:
                tampilkanBuku(daftarBuku, jumlahBuku);
                break;

            case 3:
                cariBuku(daftarBuku, jumlahBuku);
                break;

            case 4:
                bubbleSort(daftarBuku, jumlahBuku);
                tampilkanBuku(daftarBuku, jumlahBuku);
                break;

            case 5:
                selectionSort(daftarBuku, jumlahBuku);
                tampilkanBuku(daftarBuku, jumlahBuku);
                break;

            case 6:
                catatPenjualan(daftarBuku, jumlahBuku);
                break;

            case 7:
                tampilkanPenjualan(daftarBuku, jumlahBuku);
                break;

            case 8:
                cout << "\nTotal seluruh stok buku: "
                     << totalStokRekursif(
                            daftarBuku, jumlahBuku
                        )
                     << " buku\n";
                break;

            case 9:
                tampilkanBatasTipeData();
                break;

            case 10:
                demonstrasiOperator();
                break;

            case 0:
                cout << "\nTerima kasih telah menggunakan program!\n";
                break;
        }

    } while (pilihan != 0);

    return 0;
}

