/*
 * UAS Pemrograman Dasar
 * Studi kasus : Pencatatan Hasil Panen Kebun (konsol, text mode)
 * Nama        : Keyrani Alexa Putri
 * NIM         : 2609116093
 * Bahasa      : C++
 * Kompilasi   : g++ 2609116093_keyrani_alexa_putri.cpp -o panen
 *
 * Catatan: tanda [M9]..[M15] menunjuk ke materi pertemuan terkait.
 */
#include <iostream>
#include <iomanip>
#include <cstring>
#include <cctype>
#include <limits>
using namespace std;

// ---------- Variabel global (segmen Data) [M14] ----------
int MAKS = 10;            // kapasitas data (sama dengan ukuran array di bawah)
int PJG = 16;             // panjang komoditas komoditas: 15 huruf + '\0'
int JML = 3;              // banyak panen per komoditas: Panen 1, 2, 3
double EPSILON = 1e-9;    // toleransi floating-point [M10]
bool DEBUG_MODE = false;  // true = print debugging [M11]

// Flag kondisi (bitwise) [M10]
int FLAG_AKTIF    = 1;    // 0001
int FLAG_PRODUKTIF    = 2;    // 0010
int FLAG_UNGGUL = 4;    // 0100
int FLAG_RAWAT   = 8;    // 1000

// Data utama
char   komoditas[10][16];      // array 2D char = kumpulan string [M12]
int    kode[10];           // array 1D [M12]
double panen[10][3];      // matriks 2D: baris = komoditas, kolom = hasil panen (kg) [M15]
double indeks[10];
int    kondisi[10];
int    banyak = 0;

double BOBOT[3] = {0.2, 0.3, 0.5};   // panen terakhir paling berpengaruh
char   KOLOM[3][8] = {"Panen 1", "Panen 2", "Panen 3"};

// ---------- Prototype fungsi [M14] ----------
int    bacaInt();
double bacaDouble();
double mutlak(double x);
double hitungIndeks(double n[], int len);
int    tentukanKondisi(double indeksPanen);
void   hitungUlang();
void   isiAwal();
void   catatPanen();
void   tampilLaporan();
void   tampilRingkasan();
void   tampilGrafik();
void   tampilKondisi();
void   cetakBiner(int v);
bool   adaPanenTidakValid();
int    linearSearch(int arr[], int n, int key);
void   tukarInt(int *a, int *b);
void   tukarDouble(double *a, double *b);
void   tukarData(int i, int j);
void   bubbleSort();
void   selectionSort();
double totalRekursif(double a[], int n, int kedalaman, bool trace);
void   demoTipeData();
void   demoMemori();
void   ubahBerat(int x);
void   ubahAlamat(int *x);
void   tampilMenu();

// ---------- Input helper [M12] ----------
// Jika input bukan angka, cin error -> direset lalu buffer dibersihkan
int bacaInt() {
    int x;
    cin >> x;
    while (cin.fail()) {
        cin.clear();
        cin.ignore(numeric_limits<streamsize>::max(), '\n');
        cout << "Input harus berupa angka, ulangi: ";
        cin >> x;
    }
    cin.ignore(numeric_limits<streamsize>::max(), '\n');   // buang '\n' sisa
    return x;
}

double bacaDouble() {
    double x;
    cin >> x;
    while (cin.fail()) {
        cin.clear();
        cin.ignore(numeric_limits<streamsize>::max(), '\n');
        cout << "Input harus berupa angka, ulangi: ";
        cin >> x;
    }
    cin.ignore(numeric_limits<streamsize>::max(), '\n');
    return x;
}

double mutlak(double x) {
    if (x < 0) return -x;
    return x;
}

// ---------- Perhitungan ----------
double hitungIndeks(double n[], int len) {
    double total = 0.0;
    for (int i = 0; i < len; i++) {
        total += n[i] * BOBOT[i];            // * didahulukan sebelum += [M10]
    }
    return total;
}

int tentukanKondisi(double indeksPanen) {
    int s = FLAG_AKTIF;
    if (indeksPanen >= 60.0) s = s | FLAG_PRODUKTIF;
    else                    s = s | FLAG_RAWAT;
    if (indeksPanen >= 85.0 && (s & FLAG_PRODUKTIF)) s = s | FLAG_UNGGUL;
    return s;
}

void hitungUlang() {
    for (int i = 0; i < banyak; i++) {
        indeks[i]  = hitungIndeks(panen[i], JML);
        kondisi[i] = tentukanKondisi(indeks[i]);
        if (DEBUG_MODE) {
            cout << "[DEBUG] i=" << i << " indeks=" << indeks[i] << " kondisi=" << kondisi[i] << endl;
        }
    }
}

void isiAwal() {
    char n[5][10] = {"Padi", "Jagung", "Cabai", "Tomat", "Kacang"};
    int id[5] = {4203, 4201, 4205, 4202, 4204};
    double v[5][3] = {{80, 75, 90}, {60, 50, 55}, {95, 90, 88},
                      {70, 65, 80}, {40, 55, 45}};
    for (int i = 0; i < 5; i++) {
        strcpy(komoditas[i], n[i]);
        kode[i] = id[i];
        for (int j = 0; j < JML; j++) {
            panen[i][j] = v[i][j];
        }
    }
    banyak = 5;
    hitungUlang();
}

// ---------- Tambah data: goto terkendali untuk ulang input [M11] ----------
void catatPanen() {
    if (banyak >= MAKS) {
        cout << "Kapasitas penuh (" << MAKS << " data)!\n";
        return;
    }
    int id;

ulang_kode:
    cout << "Kode kebun (angka) : ";
    id = bacaInt();
    if (id <= 0) {
        cout << "Kode harus lebih dari 0.\n";
        goto ulang_kode;
    }
    if (linearSearch(kode, banyak, id) != -1) {
        cout << "Kode sudah terdaftar.\n";
        goto ulang_kode;
    }

    cout << "Komoditas (maks " << PJG - 1 << " huruf): ";
    cin.getline(komoditas[banyak], PJG);
    if (cin.fail()) {                        // komoditas terlalu panjang -> bersihkan buffer
        cin.clear();
        cin.ignore(numeric_limits<streamsize>::max(), '\n');
    }
    if (strlen(komoditas[banyak]) == 0) {
        strcpy(komoditas[banyak], "Tanpa Nama");
    }
    komoditas[banyak][0] = toupper(komoditas[banyak][0]);   // huruf pertama kapital [M12]
    kode[banyak] = id;

    for (int j = 0; j < JML; j++) {
        double v;
ulang_hasil:
        cout << "Hasil " << KOLOM[j] << " (0-100 kg) : ";
        v = bacaDouble();
        if (v < 0 || v > 100) {
            cout << "Hasil harus 0-100 kg.\n";
            goto ulang_hasil;
        }
        panen[banyak][j] = v;
    }
    banyak++;
    hitungUlang();
    cout << "Data berhasil ditambahkan.\n";
}

// ---------- Tampilan dengan formatting I/O [M12] ----------
void tampilLaporan() {
    if (banyak == 0) {
        cout << "Data kosong.\n";
        return;
    }
    cout << "\n" << left << setw(4) << "No" << setw(8) << "Kode" << setw(16) << "Komoditas";
    for (int j = 0; j < JML; j++) {
        cout << right << setw(8) << KOLOM[j];
    }
    cout << setw(9) << "Indeks" << "  Kondisi\n";
    cout << setfill('-') << setw(66) << "" << setfill(' ') << endl;

    cout << fixed << setprecision(2);
    for (int i = 0; i < banyak; i++) {
        cout << left << setw(4) << i + 1 << setw(8) << kode[i] << setw(16) << komoditas[i];
        cout << right;
        for (int j = 0; j < JML; j++) {
            cout << setw(8) << panen[i][j];
        }
        cout << setw(9) << indeks[i] << "  ";
        if (kondisi[i] & FLAG_PRODUKTIF)    cout << "PRODUKTIF ";
        if (kondisi[i] & FLAG_RAWAT)   cout << "PERLU RAWAT ";
        if (kondisi[i] & FLAG_UNGGUL) cout << "UNGGUL";
        cout << endl;
    }
}

// Nested loop: for luar + while dalam [M9]
void tampilGrafik() {
    cout << "\nGrafik indeks panen (1 bintang = 10 poin)\n";
    for (int i = 0; i < banyak; i++) {
        int bintang = (int)(indeks[i] / 10);        // casting eksplisit: pecahan dipotong [M10]
        int b = 0;
        cout << left << setw(10) << komoditas[i] << "| ";
        while (b < bintang) {
            cout << '*';
            b++;
        }
        cout << " " << indeks[i] << endl;
    }
}

// Total per kolom (nested loop), rata-rata via rekursi, validasi dengan goto
void tampilRingkasan() {
    if (banyak == 0) {
        cout << "Data kosong.\n";
        return;
    }
    cout << fixed << setprecision(2);
    cout << "\nRata-rata per panen:\n";
    for (int j = 0; j < JML; j++) {
        double total = 0.0;
        for (int i = 0; i < banyak; i++) {
            total += panen[i][j];
        }
        cout << "  " << left << setw(6) << KOLOM[j] << ": " << total / banyak << endl;  // double / int -> implisit
    }

    double jml = totalRekursif(indeks, banyak, 0, false);
    cout << "Rata-rata indeks seluruh kebun: " << jml / banyak << endl;

    cout << "\nCall stack totalRekursif (maks 4 data pertama):\n";
    int n = banyak;
    if (n > 4) n = 4;
    totalRekursif(indeks, n, 0, true);

    if (adaPanenTidakValid()) cout << "\nPERINGATAN: ada hasil panen di luar 0-100 kg!\n";
    else                      cout << "\nValidasi: semua hasil panen berada pada rentang 0-100 kg.\n";
}

// goto untuk keluar instan dari nested loop [M11]
bool adaPanenTidakValid() {
    bool ada = false;
    for (int i = 0; i < banyak; i++) {
        for (int j = 0; j < JML; j++) {
            if (panen[i][j] < 0 || panen[i][j] > 100) {
                ada = true;
                goto selesai;
            }
        }
    }
selesai:
    return ada;
}

// ---------- Bitwise [M10] ----------
void cetakBiner(int v) {
    for (int bit = 3; bit >= 0; bit--) {
        cout << ((v >> bit) & 1);
    }
}

void tampilKondisi() {
    cout << "\nFlag kondisi (bit: RAWAT UNGGUL PRODUKTIF AKTIF)\n";
    for (int i = 0; i < banyak; i++) {
        cout << left << setw(10) << komoditas[i] << ": ";
        cetakBiner(kondisi[i]);
        cout << endl;
    }
    if (banyak > 0) {
        int s = kondisi[0];
        s = s ^ FLAG_UNGGUL;        // toggle
        s = s & ~FLAG_AKTIF;          // clear
        cout << "Contoh toggle UNGGUL + clear AKTIF pada " << komoditas[0] << ": ";
        cetakBiner(s);
        cout << endl;
    }
}

// ---------- Linear Search [M13] ----------
int linearSearch(int arr[], int n, int key) {
    for (int i = 0; i < n; i++) {
        if (arr[i] == key) {
            return i;               // ditemukan
        }
    }
    return -1;                      // tidak ditemukan
}

// ---------- Sorting [M13] ----------
void tukarInt(int *a, int *b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

void tukarDouble(double *a, double *b) {
    double temp = *a;
    *a = *b;
    *b = temp;
}

// Tukar satu baris data lengkap (semua array paralel ikut pindah)
void tukarData(int i, int j) {
    char tmp[16];
    strcpy(tmp, komoditas[i]);
    strcpy(komoditas[i], komoditas[j]);
    strcpy(komoditas[j], tmp);
    tukarInt(&kode[i], &kode[j]);
    tukarInt(&kondisi[i], &kondisi[j]);
    tukarDouble(&indeks[i], &indeks[j]);
    for (int k = 0; k < JML; k++) {
        tukarDouble(&panen[i][k], &panen[j][k]);
    }
}

// Bubble Sort + flag swapped, urut panen indeks MENURUN
void bubbleSort() {
    bool swapped;
    for (int i = 0; i < banyak - 1; i++) {
        swapped = false;
        for (int j = 0; j < banyak - i - 1; j++) {
            if (indeks[j] < indeks[j + 1]) {   // '<' = menurun
                tukarData(j, j + 1);
                swapped = true;
            }
        }
        if (!swapped) break;                 // sudah terurut
    }
}

// Selection Sort, urut kode kebun MENAIK
void selectionSort() {
    for (int i = 0; i < banyak - 1; i++) {
        int min_idx = i;
        for (int j = i + 1; j < banyak; j++) {
            if (kode[j] < kode[min_idx]) {
                min_idx = j;
            }
        }
        if (min_idx != i) tukarData(i, min_idx);
    }
}

// ---------- Rekursi + call stack [M15] ----------
// Base case: n == 0. Mencetak jejak call stack lewat indentasi.
double totalRekursif(double a[], int n, int kedalaman, bool trace) {
    if (trace) {
        cout << setw(kedalaman * 2) << "" << "total(n=" << n << ") dipanggil" << endl;
    }
    double hasil;
    if (n == 0) {
        hasil = 0.0;                                           // basis kasus
    } else {
        hasil = a[n - 1] + totalRekursif(a, n - 1, kedalaman + 1, trace);  // kasus rekursif
    }
    if (trace) {
        cout << setw(kedalaman * 2) << "" << "total(n=" << n << ") return " << hasil << endl;
    }
    return hasil;
}

// ---------- Demo tipe data, casting, presisi, precedence [M10] ----------
void demoTipeData() {
    cout << "\n=== Demo Tipe Data ===\n";

    // 1. Batas kapasitas int: cek DULU sebelum menjumlah agar tidak overflow
    int maxInt = 2147483647;
    int tambahan = 1;
    cout << "Rentang int: -2147483648 s.d. " << maxInt << endl;
    if (maxInt > 2147483647 - tambahan) {
        cout << "maxInt + 1 akan overflow, penjumlahan dibatalkan.\n";
    } else {
        cout << "maxInt + 1 = " << maxInt + tambahan << endl;
    }

    // 2. Casting implisit vs eksplisit
    int x = 7, y = 2;
    double implisit  = x / y;           // int/int = 3, baru dikonversi ke double
    double eksplisit = (double)x / y;   // 3.5
    cout << "7/2 = " << implisit << " | (double)7/2 = " << eksplisit
         << " | (int)9.99 = " << (int)9.99 << " | -7 % 2 = " << -7 % 2 << endl;
    char huruf = 'A';
    cout << "'A' + 1 = " << huruf + 1 << " (kode angka)\n";

    // 3. Presisi floating-point
    double a = 0.1, b = 0.2;
    cout << setprecision(17);
    cout << "0.1 + 0.2 = " << a + b << endl;
    cout << fixed << setprecision(2);
    if (a + b == 0.3) cout << "== 0.3 ? ya\n";
    else              cout << "== 0.3 ? TIDAK (error presisi)\n";
    if (mutlak(a + b - 0.3) < EPSILON) cout << "Dengan epsilon, dianggap sama.\n";

    // 4. Short-circuit & precedence
    int pembagi = 0;
    if (pembagi != 0 && 10 / pembagi > 1) cout << "tidak akan tercetak\n";
    else cout << "Short-circuit: 10/0 tidak dievaluasi (aman).\n";
    cout << "2+3*4 = " << 2 + 3 * 4 << " | (2+3)*4 = " << (2 + 3) * 4
         << " | (1+2)<<3 = " << ((1 + 2) << 3) << " | 1+(2<<3) = " << (1 + (2 << 3)) << endl;

    // 5. Operasi bitwise pada 5 (0101) dan 3 (0011)
    int p = 5, q = 3;
    cout << "5 & 3 = " << (p & q) << ", 5 | 3 = " << (p | q) << ", 5 ^ 3 = " << (p ^ q)
         << ", ~5 = " << ~p << ", 5 << 2 = " << (p << 2) << ", 5 >> 1 = " << (p >> 1) << endl;
}

// ---------- Demo memori dinamis & parameter [M11, M14] ----------
void ubahBerat(int x) {       // pass by value: x = salinan
    x = 99;
    cout << "Di dalam ubahBerat   : x = " << x << endl;
}

void ubahAlamat(int *x) {     // pass by reference lewat pointer
    *x = 99;
}

void demoMemori() {
    cout << "\n=== Demo Parameter ===\n";
    int a = 10;
    ubahBerat(a);
    cout << "Setelah ubahBerat(a)   : a = " << a << " (tetap, hanya salinan)\n";
    ubahAlamat(&a);
    cout << "Setelah ubahAlamat(&a) : a = " << a << " (berubah)\n";

    cout << "\n=== Demo Variabel Dinamis (new / delete) ===\n";
    if (banyak == 0) {
        cout << "Data kosong.\n";
        return;
    }
    int *peringkat = new int[banyak];          // ukuran baru diketahui saat runtime
    for (int i = 0; i < banyak; i++) {
        peringkat[i] = 1;
        for (int j = 0; j < banyak; j++) {
            if (indeks[j] > indeks[i]) peringkat[i]++;
        }
    }
    cout << fixed << setprecision(2);
    for (int i = 0; i < banyak; i++) {
        cout << "Peringkat " << peringkat[i] << " : " << left << setw(10) << komoditas[i]
             << indeks[i] << endl;
    }
    delete[] peringkat;                        // wajib, cegah memory leak
    peringkat = nullptr;                       // cegah dangling pointer

    int *cacah = new int;
    *cacah = banyak;
    cout << "Jumlah data (variabel dinamis tunggal): " << *cacah << endl;
    delete cacah;
    cacah = nullptr;
}

// ---------- Menu ----------
void tampilMenu() {
    cout << "\n===== PENCATATAN HASIL PANEN KEBUN =====\n";
    cout << "1. Tampil data\n";
    cout << "2. Catat panen baru\n";
    cout << "3. Cari kode kebun (Linear Search)\n";
    cout << "4. Urut indeks panen (Bubble Sort)\n";
    cout << "5. Urut kode kebun (Selection Sort)\n";
    cout << "6. Statistik (matriks + rekursi)\n";
    cout << "7. Grafik & flag kondisi (bitwise)\n";
    cout << "8. Demo tipe data & operator\n";
    cout << "9. Demo memori dinamis & parameter\n";
    cout << "0. Keluar\n";
}

int main() {
    isiAwal();
    int pilih;
    do {
        tampilMenu();
        cout << "Pilih: ";
        pilih = bacaInt();

        if (pilih == 1) {
            tampilLaporan();
        } else if (pilih == 2) {
            catatPanen();
        } else if (pilih == 3) {
            cout << "Kode dicari: ";
            int id = bacaInt();
            int idx = linearSearch(kode, banyak, id);
            cout << fixed << setprecision(2);
            if (idx >= 0) cout << "Ditemukan: " << komoditas[idx] << ", indeks panen " << indeks[idx] << endl;
            else          cout << "Kode " << id << " tidak ditemukan.\n";
        } else if (pilih == 4) {
            bubbleSort();
            tampilLaporan();
        } else if (pilih == 5) {
            selectionSort();
            tampilLaporan();
        } else if (pilih == 6) {
            tampilRingkasan();
        } else if (pilih == 7) {
            tampilGrafik();
            tampilKondisi();
        } else if (pilih == 8) {
            demoTipeData();
        } else if (pilih == 9) {
            demoMemori();
        } else if (pilih != 0) {
            cout << "Menu tidak valid.\n";
        }
    } while (pilih != 0);

    int hitung = 3;
    cout << "Menutup program";
    while (hitung-- > 0) {
        cout << ".";
    }
    cout << "\nTerima kasih!\n";
    return 0;
}
