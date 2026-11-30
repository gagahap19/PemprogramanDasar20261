#include <iostream>
#include <iomanip>
#include <cstring>
#include <limits>
#include <cmath>
#include <cctype>

using namespace std;

// ============================================================
// ============================================================

const int KAPASITAS = 100;
const int JUMLAH_KUARTAL = 3;

// Bit flag untuk menyimpan beberapa status dalam satu variabel.
const unsigned int FLAG_TERSEDIA = 1u << 0;
const unsigned int FLAG_POPULER  = 1u << 1;
const unsigned int FLAG_DISKON   = 1u << 2;

struct Game {
    char nama[50];
    char platform[30];
    char tanggalRilis[20];
    long long harga;
    int stok;
    unsigned int status;
};

// PROTOTIPE / DEKLARASI FUNGSI
int bacaInt(const char* pesan, int minimum, int maksimum);
long long bacaLongLong(const char* pesan, long long minimum, long long maksimum);
void bacaTeks(const char* pesan, char teks[], int kapasitas);
void tampilkanMenu();
void tambahGame(Game data[], int rekap[][JUMLAH_KUARTAL], int& jumlah);
void tampilkanGame(const Game data[], int jumlah);
int cariGameLinear(const Game data[], int jumlah, const char kataKunci[]);
void cariGame(const Game data[], int jumlah);
void tukarGame(Game& a, Game& b, int rekap[][JUMLAH_KUARTAL], int indeksA, int indeksB);
void bubbleSortNama(Game data[], int rekap[][JUMLAH_KUARTAL], int jumlah);
void selectionSortStok(Game data[], int rekap[][JUMLAH_KUARTAL], int jumlah);
void catatPenjualan(Game data[], int rekap[][JUMLAH_KUARTAL], int jumlah);
void tampilkanMatriksPenjualan(const Game data[], int rekap[][JUMLAH_KUARTAL], int jumlah);
int totalStokRekursif(const Game data[], int jumlah, int indeks);
void tampilkanRingkasan(const Game data[], int jumlah, int rekap[][JUMLAH_KUARTAL]);
void tampilkanInfoTipeData();
void tampilkanStatus(unsigned int status);
bool teksSamaTanpaHurufBesar(const char a[], const char b[]);

int main() {
    Game daftarGame[KAPASITAS];              // Array satu dimensi berisi data game.
    int rekapPenjualan[KAPASITAS][JUMLAH_KUARTAL] = {}; // Matriks 2D: game x kuartal.
    int jumlahGame = 0;
    int pilihan;

    cout << "==============================================================\n";
    cout << "             APLIKASI PENDATAAN GAME\n";
    cout << "==============================================================\n";

    // DO-WHILE: menu terus ditampilkan sampai pengguna memilih 0.
    do {
        tampilkanMenu();
        pilihan = bacaInt("Pilih menu [0-9]: ", 0, 9);

        switch (pilihan) {
            case 1:
                tambahGame(daftarGame, rekapPenjualan, jumlahGame);
                break;
            case 2:
                tampilkanGame(daftarGame, jumlahGame);
                break;
            case 3:
                cariGame(daftarGame, jumlahGame);
                break;
            case 4:
                bubbleSortNama(daftarGame, rekapPenjualan, jumlahGame);
                break;
            case 5:
                selectionSortStok(daftarGame, rekapPenjualan, jumlahGame);
                break;
            case 6:
                catatPenjualan(daftarGame, rekapPenjualan, jumlahGame);
                break;
            case 7:
                tampilkanMatriksPenjualan(daftarGame, rekapPenjualan, jumlahGame);
                break;
            case 8:
                tampilkanRingkasan(daftarGame, jumlahGame, rekapPenjualan);
                break;
            case 9:
                tampilkanInfoTipeData();
                break;
            case 0:
                cout << "\nTerima kasih. Program selesai.\n";
                break;
        }
    } while (pilihan != 0);

    return 0;
}

// WHILE + LABEL/GOTO TERKENDALI: mengulang hanya saat input angka salah.
int bacaInt(const char* pesan, int minimum, int maksimum) {
    int nilai;

ulangi_input_int:
    cout << pesan;
    if (!(cin >> nilai)) {
        cin.clear();
        cin.ignore(numeric_limits<streamsize>::max(), '\n');
        cout << "Input harus berupa bilangan bulat. Coba lagi.\n";
        goto ulangi_input_int;
    }
    cin.ignore(numeric_limits<streamsize>::max(), '\n');

    if (nilai < minimum || nilai > maksimum) {
        cout << "Nilai harus berada di antara " << minimum << " dan " << maksimum << ".\n";
        goto ulangi_input_int;
    }
    return nilai;
}

long long bacaLongLong(const char* pesan, long long minimum, long long maksimum) {
    long long nilai;

    while (true) { // WHILE: validasi input harga.
        cout << pesan;
        if (cin >> nilai) {
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
            if (nilai >= minimum && nilai <= maksimum) {
                return nilai;
            }
            cout << "Nilai harus berada di antara " << minimum << " dan " << maksimum << ".\n";
        } else {
            cin.clear();
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
            cout << "Input harus berupa angka. Coba lagi.\n";
        }
    }
}

void bacaTeks(const char* pesan, char teks[], int kapasitas) {
    while (true) { // WHILE: memastikan teks tidak kosong dan tidak melebihi kapasitas.
        cout << pesan;
        cin.getline(teks, kapasitas);
        if (!cin.fail()) {
            if (strlen(teks) > 0) {
                return;
            }
            cout << "Teks tidak boleh kosong.\n";
        } else {
            cin.clear();
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
            cout << "Teks terlalu panjang. Maksimal " << kapasitas - 1 << " karakter.\n";
        }
    }
}

void tampilkanMenu() {
    cout << "\n---------------------- MENU UTAMA ----------------------\n";
    cout << "1. Tambah data game\n";
    cout << "2. Tampilkan semua game\n";
    cout << "3. Cari game (Linear Search)\n";
    cout << "4. Urutkan nama (Bubble Sort)\n";
    cout << "5. Urutkan stok (Selection Sort)\n";
    cout << "6. Catat penjualan game\n";
    cout << "7. Lihat matriks penjualan per kuartal\n";
    cout << "8. Ringkasan dan total stok (rekursif)\n";
    cout << "9. Informasi tipe data, casting, dan presisi\n";
    cout << "0. Keluar\n";
    cout << "--------------------------------------------------------\n";
}

void tambahGame(Game data[], int rekap[][JUMLAH_KUARTAL], int& jumlah) {
    if (jumlah >= KAPASITAS) {
        cout << "Kapasitas penuh. Tidak dapat menambah data.\n";
        return;
    }

    cout << "\n--- TAMBAH DATA GAME ---\n";
    bacaTeks("Nama game       : ", data[jumlah].nama, 50);
    bacaTeks("Platform        : ", data[jumlah].platform, 30);
    bacaTeks("Tanggal rilis   : ", data[jumlah].tanggalRilis, 20);
    data[jumlah].harga = bacaLongLong("Harga (Rp)      : ", 0, 1000000000LL);
    data[jumlah].stok = bacaInt("Stok            : ", 0, 99999);

    // Bitwise OR untuk memasang flag status awal.
    data[jumlah].status = 0;
    if (data[jumlah].stok > 0) {
        data[jumlah].status |= FLAG_TERSEDIA;
    }
    if (bacaInt("Game populer? (1=Ya, 0=Tidak): ", 0, 1) == 1) {
        data[jumlah].status |= FLAG_POPULER;
    }
    if (bacaInt("Sedang diskon? (1=Ya, 0=Tidak): ", 0, 1) == 1) {
        data[jumlah].status |= FLAG_DISKON;
    }

    // Baris matriks untuk game baru dimulai dari nol.
    for (int k = 0; k < JUMLAH_KUARTAL; k++) {
        rekap[jumlah][k] = 0;
    }

    jumlah++; // Nilai variabel jumlah berubah selama program berjalan.
    cout << "Data game berhasil ditambahkan. Total data sekarang: " << jumlah << "\n";
}

void tampilkanGame(const Game data[], int jumlah) {
    if (jumlah == 0) {
        cout << "Belum ada data game.\n";
        return;
    }

    cout << "\n" << left
         << setw(4) << "No" << " | "
         << setw(25) << "Nama Game" << " | "
         << setw(16) << "Platform" << " | "
         << setw(16) << "Tanggal Rilis" << " | "
         << right << setw(14) << "Harga (Rp)" << " | "
         << setw(6) << "Stok" << " | Status\n";
    cout << setfill('-') << setw(112) << "" << setfill(' ') << "\n";

    for (int i = 0; i < jumlah; i++) {
        cout << left << setw(4) << i + 1 << " | "
             << setw(25) << data[i].nama << " | "
             << setw(16) << data[i].platform << " | "
             << setw(16) << data[i].tanggalRilis << " | "
             << right << setw(14) << data[i].harga << " | "
             << setw(6) << data[i].stok << " | ";
        tampilkanStatus(data[i].status);
        cout << "\n";
    }
    cout << setfill('-') << setw(112) << "" << setfill(' ') << "\n";
}

void tampilkanStatus(unsigned int status) {
    bool adaStatus = false;
    if (status & FLAG_TERSEDIA) {
        cout << "Tersedia";
        adaStatus = true;
    }
    if (status & FLAG_POPULER) {
        cout << (adaStatus ? ", " : "") << "Populer";
        adaStatus = true;
    }
    if (status & FLAG_DISKON) {
        cout << (adaStatus ? ", " : "") << "Diskon";
        adaStatus = true;
    }
    if (!adaStatus) {
        cout << "-";
    }
}

bool teksSamaTanpaHurufBesar(const char a[], const char b[]) {
    int i = 0;
    while (a[i] != '\0' && b[i] != '\0') {
        if (tolower(static_cast<unsigned char>(a[i])) !=
            tolower(static_cast<unsigned char>(b[i]))) {
            return false;
        }
        i++;
    }
    return a[i] == '\0' && b[i] == '\0';
}

// LINEAR SEARCH: memeriksa elemen satu per satu dari indeks awal.
int cariGameLinear(const Game data[], int jumlah, const char kataKunci[]) {
    for (int i = 0; i < jumlah; i++) {
        if (teksSamaTanpaHurufBesar(data[i].nama, kataKunci)) {
            return i;
        }
    }
    return -1;
}

void cariGame(const Game data[], int jumlah) {
    if (jumlah == 0) {
        cout << "Belum ada data untuk dicari.\n";
        return;
    }

    char kataKunci[50];
    bacaTeks("Masukkan nama game yang dicari: ", kataKunci, 50);
    int indeks = cariGameLinear(data, jumlah, kataKunci);

    if (indeks == -1) {
        cout << "Game tidak ditemukan.\n";
    } else {
        cout << "\nGame ditemukan pada data nomor " << indeks + 1 << ":\n";
        cout << "Nama       : " << data[indeks].nama << "\n";
        cout << "Platform   : " << data[indeks].platform << "\n";
        cout << "Tanggal    : " << data[indeks].tanggalRilis << "\n";
        cout << "Harga      : Rp " << data[indeks].harga << "\n";
        cout << "Stok       : " << data[indeks].stok << "\n";
        cout << "Status     : ";
        tampilkanStatus(data[indeks].status);
        cout << "\n";
    }
}

// Menukar data game sekaligus baris matriks agar data tetap cocok.
void tukarGame(Game& a, Game& b, int rekap[][JUMLAH_KUARTAL], int indeksA, int indeksB) {
    Game sementara = a; // Variabel lokal berada pada ruang kerja pemanggilan fungsi.
    a = b;
    b = sementara;

    for (int k = 0; k < JUMLAH_KUARTAL; k++) {
        int temp = rekap[indeksA][k];
        rekap[indeksA][k] = rekap[indeksB][k];
        rekap[indeksB][k] = temp;
    }
}

// BUBBLE SORT: membandingkan elemen berdekatan dan menukarnya bila perlu.
void bubbleSortNama(Game data[], int rekap[][JUMLAH_KUARTAL], int jumlah) {
    if (jumlah < 2) {
        cout << "Minimal perlu dua data untuk diurutkan.\n";
        return;
    }

    for (int i = 0; i < jumlah - 1; i++) {
        for (int j = 0; j < jumlah - i - 1; j++) { // NESTED LOOP.
            if (strcmp(data[j].nama, data[j + 1].nama) > 0) {
                tukarGame(data[j], data[j + 1], rekap, j, j + 1);
            }
        }
    }
    cout << "Data berhasil diurutkan berdasarkan nama (A-Z) dengan Bubble Sort.\n";
}

// SELECTION SORT: memilih indeks stok terkecil pada bagian yang belum terurut.
void selectionSortStok(Game data[], int rekap[][JUMLAH_KUARTAL], int jumlah) {
    if (jumlah < 2) {
        cout << "Minimal perlu dua data untuk diurutkan.\n";
        return;
    }

    for (int i = 0; i < jumlah - 1; i++) {
        int indeksMinimum = i;
        for (int j = i + 1; j < jumlah; j++) {
            if (data[j].stok < data[indeksMinimum].stok) {
                indeksMinimum = j;
            }
        }
        if (indeksMinimum != i) {
            tukarGame(data[i], data[indeksMinimum], rekap, i, indeksMinimum);
        }
    }
    cout << "Data berhasil diurutkan berdasarkan stok (terkecil) dengan Selection Sort.\n";
}

void catatPenjualan(Game data[], int rekap[][JUMLAH_KUARTAL], int jumlah) {
    if (jumlah == 0) {
        cout << "Belum ada data game.\n";
        return;
    }

    tampilkanGame(data, jumlah);
    int nomor = bacaInt("Pilih nomor game: ", 1, jumlah);
    int indeks = nomor - 1;
    int kuartal = bacaInt("Pilih kuartal (1-3): ", 1, JUMLAH_KUARTAL);
    int jumlahTerjual = bacaInt("Jumlah terjual: ", 1, 99999);

    if (jumlahTerjual > data[indeks].stok) {
        cout << "Penjualan gagal. Jumlah melebihi stok yang tersedia.\n";
        return;
    }

    // Pengecekan batas kapasitas int sebelum penjumlahan matriks.
    if (jumlahTerjual > numeric_limits<int>::max() - rekap[indeks][kuartal - 1]) {
        cout << "Penjualan gagal. Batas kapasitas tipe int akan terlampaui.\n";
        return;
    }

    // Pengecekan overflow sebelum perkalian harga x jumlah.
    if (jumlahTerjual != 0 && data[indeks].harga >
        numeric_limits<long long>::max() / jumlahTerjual) {
        cout << "Transaksi gagal. Nilai transaksi melewati batas long long.\n";
        return;
    }

    int stokSebelum = data[indeks].stok;
    data[indeks].stok -= jumlahTerjual; // Nilai variabel stok berubah saat program berjalan.
    rekap[indeks][kuartal - 1] += jumlahTerjual;
    if (data[indeks].stok == 0) {
        data[indeks].status &= ~FLAG_TERSEDIA; // Bitwise AND + NOT untuk menghapus flag.
    }

    long long totalHarga = data[indeks].harga * jumlahTerjual;
    cout << "\nPenjualan berhasil dicatat.\n";
    cout << "Stok sebelum transaksi : " << stokSebelum << "\n";
    cout << "Stok setelah transaksi : " << data[indeks].stok << "\n";
    cout << "Total transaksi        : Rp " << totalHarga << "\n";
}

void tampilkanMatriksPenjualan(const Game data[], int rekap[][JUMLAH_KUARTAL], int jumlah) {
    if (jumlah == 0) {
        cout << "Belum ada data penjualan.\n";
        return;
    }

    cout << "\n---------------- MATRIKS PENJUALAN ----------------\n";
    cout << left << setw(25) << "Nama Game"
         << right << setw(12) << "Kuartal 1"
         << setw(12) << "Kuartal 2"
         << setw(12) << "Kuartal 3" << "\n";
    cout << setfill('-') << setw(61) << "" << setfill(' ') << "\n";

    // NESTED LOOP: loop luar untuk game, loop dalam untuk kolom kuartal.
    for (int i = 0; i < jumlah; i++) {
        cout << left << setw(25) << data[i].nama;
        for (int j = 0; j < JUMLAH_KUARTAL; j++) {
            cout << right << setw(12) << rekap[i][j];
        }
        cout << "\n";
    }
    cout << setfill('-') << setw(61) << "" << setfill(' ') << "\n";
}

// REKURSI: base case indeks == jumlah menghentikan pemanggilan berikutnya.
int totalStokRekursif(const Game data[], int jumlah, int indeks) {
    if (indeks >= jumlah) {
        return 0; // BASE CASE.
    }
    return data[indeks].stok + totalStokRekursif(data, jumlah, indeks + 1);
}

void tampilkanRingkasan(const Game data[], int jumlah, int rekap[][JUMLAH_KUARTAL]) {
    (void)rekap; // Parameter tetap diterima untuk konsistensi modul ringkasan.
    if (jumlah == 0) {
        cout << "Belum ada data untuk diringkas.\n";
        return;
    }

    long long totalHargaKatalog = 0;
    int totalStok = totalStokRekursif(data, jumlah, 0);
    for (int i = 0; i < jumlah; i++) {
        totalHargaKatalog += data[i].harga;
    }

    // Konversi eksplisit dari integer ke double untuk memperoleh rata-rata.
    double rataRataHarga = static_cast<double>(totalHargaKatalog) / jumlah;
    cout << "\n---------------- RINGKASAN DATA ----------------\n";
    cout << "Jumlah game          : " << jumlah << "\n";
    cout << "Total seluruh stok   : " << totalStok << " (dihitung secara rekursif)\n";
    cout << "Total harga katalog : Rp " << totalHargaKatalog << "\n";
    cout << fixed << setprecision(2);
    cout << "Rata-rata harga      : Rp " << rataRataHarga << "\n";
    cout << defaultfloat;
}

void tampilkanInfoTipeData() {
    cout << "\n---------- BATAS TIPE DATA DAN CASTING ----------\n";
    cout << "Batas int minimum       : " << numeric_limits<int>::min() << "\n";
    cout << "Batas int maksimum      : " << numeric_limits<int>::max() << "\n";
    cout << "Batas char minimum      : " << static_cast<int>(numeric_limits<char>::min()) << "\n";
    cout << "Batas char maksimum     : " << static_cast<int>(numeric_limits<char>::max()) << "\n";
    cout << "Batas float maksimum    : " << numeric_limits<float>::max() << "\n";
    cout << "Batas double maksimum   : " << numeric_limits<double>::max() << "\n";
    cout << "Epsilon double          : " << numeric_limits<double>::epsilon() << "\n";

    // Contoh hierarki operator: bitwise AND diperiksa lebih dahulu dalam tanda kurung,
    // kemudian hasilnya dibandingkan, lalu digabungkan dengan operator logika AND.
    unsigned int contohStatus = FLAG_POPULER | FLAG_DISKON;
    bool duaFiturAktif = ((contohStatus & FLAG_POPULER) != 0) &&
                         ((contohStatus & FLAG_DISKON) != 0);
    cout << "Dua flag aktif sekaligus : " << (duaFiturAktif ? "Ya" : "Tidak") << "\n";

    int bilanganBulat = 10;
    double konversiImplisit = bilanganBulat + 0.5; // int dikonversi ke double secara implisit.
    double konversiEksplisit = static_cast<double>(bilanganBulat) / 3; // Casting eksplisit.

    cout << setprecision(17);
    cout << "\nContoh konversi implisit : 10 + 0.5 = " << konversiImplisit << "\n";
    cout << "Contoh konversi eksplisit: (double)10 / 3 = " << konversiEksplisit << "\n";

    // 0.1 + 0.2 tidak selalu tersimpan persis sebagai 0.3 dalam floating-point.
    double a = 0.1;
    double b = 0.2;
    double c = 0.3;
    double hasil = a + b;
    cout << "\nUji presisi floating-point:\n";
    cout << "0.1 + 0.2 = " << hasil << "\n";
    cout << "Selisih dari 0.3 = " << fabs(hasil - c) << "\n";
    if (fabs(hasil - c) < 1e-12) {
        cout << "Hasil dianggap mendekati 0.3 menggunakan toleransi 1e-12.\n";
    } else {
        cout << "Hasil berbeda dari 0.3 melebihi toleransi.\n";
    }
    cout << defaultfloat << "-------------------------------------------------\n";
}
