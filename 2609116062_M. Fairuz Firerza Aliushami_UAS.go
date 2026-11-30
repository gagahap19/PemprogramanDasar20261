package main

import (
	"bufio"
	"fmt"
	"math"
	"os"
	"strconv"
	"strings"
)

const (
	MaxBarang   = 20
	PanjangNama = 32
	Epsilon     = 1e-9
	TarifPPN    = 0.11 // konstanta untyped, bisa dikonversi implisit ke float64

	// Bitmask status barang (uint8)
	FlagTersedia  uint8 = 1 << 0 // 0001
	FlagDiskon    uint8 = 1 << 1 // 0010
	FlagPrioritas uint8 = 1 << 2 // 0100
	FlagFragile   uint8 = 1 << 3 // 1000
)

// Variabel state global untuk melacak perubahan dinamis selama program berjalan
var (
	jumlahData      int
	totalTransaksi  int
	totalPendapatan float64
)

// Deklarasi tipe fungsi untuk menunjukkan deklarasi/kontrak fungsi secara modular
type FungsiHitung func(int, *[MaxBarang][4]float64) float64

// --- Fungsi Utilitas Char Array (Manipulasi String Berbasis Array 1 Dimensi) ---

func salinKeCharArray(teks string) [PanjangNama]byte {
	var hasil [PanjangNama]byte
	bersih := strings.TrimSpace(teks)
	batas := len(bersih)
	if batas >= PanjangNama {
		batas = PanjangNama - 1
	}
	for i := 0; i < batas; i++ {
		hasil[i] = bersih[i]
	}
	hasil[batas] = 0 // null terminator
	return hasil
}

func ubahHurufBesar(arr *[PanjangNama]byte) {
	for i := 0; i < PanjangNama; i++ {
		if arr[i] == 0 {
			break
		}
		if arr[i] >= 'a' && arr[i] <= 'z' {
			arr[i] = arr[i] - ('a' - 'A')
		}
	}
}

func charArrayKeString(arr [PanjangNama]byte) string {
	panjang := 0
	for panjang < PanjangNama && arr[panjang] != 0 {
		panjang++
	}
	return string(arr[:panjang])
}

// --- Fungsi Validasi Tipe Data, Bitwise, dan Presisi Floating-Point ---

func cekBatasTambahInt32(a int, b int) (int, bool) {
	if a > math.MaxInt32-b || a < math.MinInt32-b {
		return 0, false
	}
	hasil := int32(a) + int32(b) // explicit type casting ke int32
	return int(hasil), true
}

func bulatkanDuaDesimal(nilai float64) float64 {
	return math.Round(nilai*100) / 100
}

func bandingFloatSama(a float64, b float64) bool {
	return math.Abs(a-b) < Epsilon
}

func hitungHargaAkhir(harga float64, diskonPersen float64, flag uint8) float64 {
	// Kombinasi operasi bitwise, logika, dan aritmetika sesuai hierarki operator
	kenaDiskon := (flag&FlagDiskon) != 0 && diskonPersen > 0
	var potongan float64
	if kenaDiskon {
		potongan = harga * (diskonPersen / 100.0)
	}
	// TarifPPN (untyped const) dikonversi secara implisit saat dikalikan float64
	hargaSetelahDiskon := harga - potongan
	total := hargaSetelahDiskon + hargaSetelahDiskon*TarifPPN
	return bulatkanDuaDesimal(total)
}

func formatStatusFlag(flag uint8) string {
	var ket [4]byte
	if (flag & FlagTersedia) != 0 {
		ket[0] = 'T'
	} else {
		ket[0] = '-'
	}
	if (flag & FlagDiskon) != 0 {
		ket[1] = 'D'
	} else {
		ket[1] = '-'
	}
	if (flag & FlagPrioritas) != 0 {
		ket[2] = 'P'
	} else {
		ket[2] = '-'
	}
	if (flag & FlagFragile) != 0 {
		ket[3] = 'F'
	} else {
		ket[3] = '-'
	}
	return string(ket[:])
}

// --- Fungsi Input Terkendali ---

func bacaBaris(reader *bufio.Reader, prompt string) string {
	fmt.Print(prompt)
	teks, _ := reader.ReadString('\n')
	return strings.TrimSpace(teks)
}

func bacaIntRentang(reader *bufio.Reader, prompt string, minVal int, maxVal int) int {
	// Pola perulangan while: terus berjalan selama input belum valid
	valid := false
	var nilai int
	for !valid {
		input := bacaBaris(reader, prompt)
		angka, err := strconv.Atoi(input)
		if err != nil || angka < minVal || angka > maxVal {
			fmt.Printf("Input tidak valid. Masukkan angka antara %d dan %d.\n", minVal, maxVal)
			continue
		}
		nilai = angka
		valid = true
	}
	return nilai
}

func bacaFloatRentang(reader *bufio.Reader, prompt string, minVal float64, maxVal float64) float64 {
	for {
		input := bacaBaris(reader, prompt)
		angka, err := strconv.ParseFloat(input, 64)
		if err != nil || math.IsNaN(angka) || angka < minVal || angka > maxVal {
			fmt.Printf("Input tidak valid. Masukkan angka antara %.2f dan %.2f.\n", minVal, maxVal)
			continue
		}
		return bulatkanDuaDesimal(angka)
	}
}

// --- Fungsi Inisialisasi & Tampilan Tabel ---

func isiDataAwal(
	kode *[MaxBarang]int,
	nama *[MaxBarang][PanjangNama]byte,
	flag *[MaxBarang]uint8,
	matriks *[MaxBarang][4]float64,
) {
	// Kolom matriks 2D: [0]=stok, [1]=terjual, [2]=harga satuan, [3]=diskon (%)
	kode[0] = 103
	nama[0] = salinKeCharArray("Keyboard Mechanical")
	ubahHurufBesar(&nama[0])
	flag[0] = FlagTersedia | FlagPrioritas
	matriks[0] = [4]float64{15, 4, 450000, 0}

	kode[1] = 101
	nama[1] = salinKeCharArray("Mouse Wireless")
	ubahHurufBesar(&nama[1])
	flag[1] = FlagTersedia | FlagDiskon
	matriks[1] = [4]float64{25, 12, 175000, 10}

	kode[2] = 105
	nama[2] = salinKeCharArray("Monitor LED 24 Inch")
	ubahHurufBesar(&nama[2])
	flag[2] = FlagTersedia | FlagDiskon | FlagFragile
	matriks[2] = [4]float64{8, 3, 1850000, 5}

	kode[3] = 102
	nama[3] = salinKeCharArray("SSD NVMe 512GB")
	ubahHurufBesar(&nama[3])
	flag[3] = FlagTersedia | FlagPrioritas | FlagFragile
	matriks[3] = [4]float64{12, 9, 680000, 0}

	jumlahData = 4
}

func tampilkanTabel(
	kode [MaxBarang]int,
	nama [MaxBarang][PanjangNama]byte,
	flag [MaxBarang]uint8,
	matriks [MaxBarang][4]float64,
) {
	if jumlahData == 0 {
		fmt.Println("Belum ada data barang tersimpan.")
		return
	}

	fmt.Println("\n+------+----------------------+--------+---------+--------------+---------+--------+----------------+")
	fmt.Println("| Kode | Nama Barang          |  Stok  | Terjual | Harga Satuan | Diskon% | Status | Harga+PPN 11%  |")
	fmt.Println("+------+----------------------+--------+---------+--------------+---------+--------+----------------+")

	// Nested loop: baris luar membaca data barang, loop dalam memformat ringkasan kolom matriks
	for i := 0; i < jumlahData; i++ {
		stok := int(matriks[i][0])    // explicit casting float64 -> int
		terjual := int(matriks[i][1]) // explicit casting float64 -> int
		harga := matriks[i][2]
		diskon := matriks[i][3]
		hargaFinal := hitungHargaAkhir(harga, diskon, flag[i])
		namaStr := charArrayKeString(nama[i])

		// Loop bersarang untuk memverifikasi apakah ada nilai matriks negatif sebelum cetak
		for k := 0; k < 4; k++ {
			if matriks[i][k] < 0 {
				matriks[i][k] = 0
			}
		}

		fmt.Printf("| %-4d | %-20s | %6d | %7d | %12.2f | %6.1f%% | %-6s | %14.2f |\n",
			kode[i], namaStr, stok, terjual, harga, diskon, formatStatusFlag(flag[i]), hargaFinal)
	}
	fmt.Println("+------+----------------------+--------+---------+--------------+---------+--------+----------------+")
	fmt.Println("Keterangan Status: T=Tersedia, D=Diskon, P=Prioritas, F=Fragile")
}

// --- Algoritma Pencarian (Linear Search) ---

func cariBarangLinear(kode [MaxBarang]int, targetKode int) int {
	for i := 0; i < jumlahData; i++ {
		if kode[i] == targetKode {
			return i
		}
	}
	return -1
}

// --- Algoritma Pengurutan (Bubble Sort & Selection Sort) ---

func tukarDataBarang(
	i int,
	j int,
	kode *[MaxBarang]int,
	nama *[MaxBarang][PanjangNama]byte,
	flag *[MaxBarang]uint8,
	matriks *[MaxBarang][4]float64,
) {
	kode[i], kode[j] = kode[j], kode[i]
	nama[i], nama[j] = nama[j], nama[i]
	flag[i], flag[j] = flag[j], flag[i]
	matriks[i], matriks[j] = matriks[j], matriks[i]
}

func urutBubbleSortHarga(
	kode *[MaxBarang]int,
	nama *[MaxBarang][PanjangNama]byte,
	flag *[MaxBarang]uint8,
	matriks *[MaxBarang][4]float64,
) {
	// Nested loop Bubble Sort berdasarkan harga satuan (kolom indeks 2) menaik
	for i := 0; i < jumlahData-1; i++ {
		adaTukar := false
		for j := 0; j < jumlahData-1-i; j++ {
			if matriks[j][2] > matriks[j+1][2] {
				tukarDataBarang(j, j+1, kode, nama, flag, matriks)
				adaTukar = true
			}
		}
		if !adaTukar {
			break
		}
	}
}

func urutSelectionSortKode(
	kode *[MaxBarang]int,
	nama *[MaxBarang][PanjangNama]byte,
	flag *[MaxBarang]uint8,
	matriks *[MaxBarang][4]float64,
) {
	// Nested loop Selection Sort berdasarkan kode barang menaik
	for i := 0; i < jumlahData-1; i++ {
		indeksMin := i
		for j := i + 1; j < jumlahData; j++ {
			if kode[j] < kode[indeksMin] {
				indeksMin = j
			}
		}
		if indeksMin != i {
			tukarDataBarang(i, indeksMin, kode, nama, flag, matriks)
		}
	}
}

// --- Fungsi Rekursif (Demonstrasi Call Stack) ---

func hitungTotalAsetRekursif(indeks int, matriks *[MaxBarang][4]float64, kedalaman int) float64 {
	// Base case: berhenti saat indeks mencapai jumlahData
	if indeks >= jumlahData {
		fmt.Printf("  [Stack Depth %d] Base case tercapai (indeks=%d), kembali nilai 0.00\n", kedalaman, indeks)
		return 0.0
	}

	nilaiItem := bulatkanDuaDesimal(matriks[indeks][0] * matriks[indeks][2])
	fmt.Printf("  [Stack Depth %d] Push frame indeks=%d -> nilai aset item = %.2f\n", kedalaman, indeks, nilaiItem)

	sisa := hitungTotalAsetRekursif(indeks+1, matriks, kedalaman+1)
	akumulasi := bulatkanDuaDesimal(nilaiItem + sisa)

	fmt.Printf("  [Stack Depth %d] Pop frame indeks=%d -> akumulasi = %.2f\n", kedalaman, indeks, akumulasi)
	return akumulasi
}

// --- Fitur Tambah Data & Transaksi ---

func tambahBarang(
	reader *bufio.Reader,
	kode *[MaxBarang]int,
	nama *[MaxBarang][PanjangNama]byte,
	flag *[MaxBarang]uint8,
	matriks *[MaxBarang][4]float64,
) {
	if jumlahData >= MaxBarang {
		fmt.Printf("Kapasitas array penuh (maksimal %d barang).\n", MaxBarang)
		return
	}

	kodeBaru := bacaIntRentang(reader, "Masukkan Kode Barang (100-999): ", 100, 999)
	if cariBarangLinear(*kode, kodeBaru) != -1 {
		fmt.Println("Kode barang sudah terdaftar.")
		return
	}

	teksNama := bacaBaris(reader, "Masukkan Nama Barang: ")
	if len(teksNama) == 0 {
		fmt.Println("Nama barang tidak boleh kosong.")
		return
	}

	stokBaru := bacaIntRentang(reader, "Masukkan Stok Awal (0-100000): ", 0, 100000)
	hargaBaru := bacaFloatRentang(reader, "Masukkan Harga Satuan (Rp): ", 1, 1000000000)
	diskonBaru := bacaFloatRentang(reader, "Masukkan Diskon (0-90 %): ", 0, 90)

	var flagBaru uint8
	if stokBaru > 0 {
		flagBaru |= FlagTersedia
	}
	if diskonBaru > 0 {
		flagBaru |= FlagDiskon
	}
	if bacaIntRentang(reader, "Barang Prioritas? (1=Ya, 0=Tidak): ", 0, 1) == 1 {
		flagBaru |= FlagPrioritas
	}
	if bacaIntRentang(reader, "Barang Fragile? (1=Ya, 0=Tidak): ", 0, 1) == 1 {
		flagBaru |= FlagFragile
	}

	idx := jumlahData
	kode[idx] = kodeBaru
	nama[idx] = salinKeCharArray(teksNama)
	ubahHurufBesar(&nama[idx])
	flag[idx] = flagBaru
	matriks[idx][0] = float64(stokBaru) // explicit type casting int -> float64
	matriks[idx][1] = 0
	matriks[idx][2] = hargaBaru
	matriks[idx][3] = diskonBaru

	jumlahData++
	fmt.Println("Barang berhasil ditambahkan.")
}

func prosesTransaksi(
	reader *bufio.Reader,
	kode *[MaxBarang]int,
	nama *[MaxBarang][PanjangNama]byte,
	flag *[MaxBarang]uint8,
	matriks *[MaxBarang][4]float64,
) {
	// Pola do-while: minimal satu kali transaksi dijalankan sebelum cek kondisi lanjut
	for {
		var (
			target           int
			idx              int
			stokSaatIni      int
			jumlahBeli       int
			terjualBaru      int
			aman             bool
			hargaSatuanFinal float64
			totalBayar       float64
			uangBayar        float64
			kembalian        float64
		)

		tampilkanTabel(*kode, *nama, *flag, *matriks)
		target = bacaIntRentang(reader, "Masukkan Kode Barang yang dibeli: ", 100, 999)
		idx = cariBarangLinear(*kode, target)

		if idx == -1 {
			fmt.Println("Barang tidak ditemukan.")
			goto tanyaUlang
		}

		stokSaatIni = int(matriks[idx][0])
		if (flag[idx]&FlagTersedia) == 0 || stokSaatIni <= 0 {
			fmt.Println("Stok barang sedang kosong.")
			goto tanyaUlang
		}

		jumlahBeli = bacaIntRentang(reader, fmt.Sprintf("Jumlah beli (maks %d): ", stokSaatIni), 1, stokSaatIni)

		// Cek batas tipe data int32 sebelum menambah jumlah terjual
		terjualBaru, aman = cekBatasTambahInt32(int(matriks[idx][1]), jumlahBeli)
		if !aman {
			fmt.Println("Error: Melebihi batas kapasitas tipe data int32.")
			goto tanyaUlang
		}

		hargaSatuanFinal = hitungHargaAkhir(matriks[idx][2], matriks[idx][3], flag[idx])
		totalBayar = bulatkanDuaDesimal(hargaSatuanFinal * float64(jumlahBeli))

		fmt.Printf("Total tagihan (termasuk PPN 11%%): Rp %.2f\n", totalBayar)
		uangBayar = bacaFloatRentang(reader, "Masukkan nominal pembayaran (Rp): ", 0, math.MaxFloat64/2)

		if uangBayar < totalBayar && !bandingFloatSama(uangBayar, totalBayar) {
			fmt.Printf("Pembayaran kurang sebesar Rp %.2f. Transaksi dibatalkan.\n", bulatkanDuaDesimal(totalBayar-uangBayar))
			goto tanyaUlang
		}

		kembalian = bulatkanDuaDesimal(uangBayar - totalBayar)
		if bandingFloatSama(kembalian, 0.0) {
			kembalian = 0.0
		}

		// Perbarui matriks 2D dan flag status
		matriks[idx][0] = float64(stokSaatIni - jumlahBeli)
		matriks[idx][1] = float64(terjualBaru)
		if int(matriks[idx][0]) == 0 {
			flag[idx] &^= FlagTersedia // hapus bit FlagTersedia
		}

		// Perbarui variabel dinamis global
		totalTransaksi++
		totalPendapatan = bulatkanDuaDesimal(totalPendapatan + totalBayar)

		fmt.Printf("Transaksi berhasil. Kembalian: Rp %.2f\n", kembalian)

	tanyaUlang:
		lagi := bacaIntRentang(reader, "Lakukan transaksi lagi? (1=Ya, 0=Kembali ke Menu): ", 0, 1)
		if lagi == 0 {
			break
		}
	}
}

func main() {
	reader := bufio.NewReader(os.Stdin)

	// Array 1 dimensi dan matriks 2 dimensi dialokasikan di stack main
	var kodeBarang [MaxBarang]int
	var namaBarang [MaxBarang][PanjangNama]byte
	var statusFlag [MaxBarang]uint8
	var matriksData [MaxBarang][4]float64

	isiDataAwal(&kodeBarang, &namaBarang, &statusFlag, &matriksData)

	// Contoh penggunaan kontrak fungsi (FungsiHitung)
	var hitungRekursif FungsiHitung = func(awal int, m *[MaxBarang][4]float64) float64 {
		return hitungTotalAsetRekursif(awal, m, 1)
	}

menuUtama:
	fmt.Println("\n==============================================")
	fmt.Println("   SISTEM INVENTARIS & KASIR TOKO ELEKTRONIK  ")
	fmt.Println("==============================================")
	fmt.Printf("Data Terdaftar: %d/%d | Transaksi Sesi Ini: %d | Pendapatan: Rp %.2f\n",
		jumlahData, MaxBarang, totalTransaksi, totalPendapatan)
	fmt.Println("1. Tampilkan Daftar Barang")
	fmt.Println("2. Tambah Barang Baru")
	fmt.Println("3. Cari Barang (Linear Search)")
	fmt.Println("4. Urutkan Harga Termurah (Bubble Sort)")
	fmt.Println("5. Urutkan Kode Barang (Selection Sort)")
	fmt.Println("6. Proses Transaksi Kasir")
	fmt.Println("7. Hitung Total Nilai Aset (Rekursif & Call Stack)")
	fmt.Println("8. Cek Batas Kapasitas Tipe Data Primitif")
	fmt.Println("0. Keluar")

	pilihan := bacaIntRentang(reader, "Pilih menu (0-8): ", 0, 8)

	switch pilihan {
	case 1:
		tampilkanTabel(kodeBarang, namaBarang, statusFlag, matriksData)
	case 2:
		tambahBarang(reader, &kodeBarang, &namaBarang, &statusFlag, &matriksData)
	case 3:
		cari := bacaIntRentang(reader, "Masukkan Kode Barang yang dicari: ", 100, 999)
		idx := cariBarangLinear(kodeBarang, cari)
		if idx == -1 {
			fmt.Printf("Barang dengan kode %d tidak ditemukan.\n", cari)
		} else {
			fmt.Printf("Ditemukan pada indeks [%d]: %s | Stok: %d | Harga: Rp %.2f | Flag: %s\n",
				idx, charArrayKeString(namaBarang[idx]), int(matriksData[idx][0]), matriksData[idx][2], formatStatusFlag(statusFlag[idx]))
		}
	case 4:
		urutBubbleSortHarga(&kodeBarang, &namaBarang, &statusFlag, &matriksData)
		fmt.Println("Data berhasil diurutkan berdasarkan harga (Bubble Sort).")
		tampilkanTabel(kodeBarang, namaBarang, statusFlag, matriksData)
	case 5:
		urutSelectionSortKode(&kodeBarang, &namaBarang, &statusFlag, &matriksData)
		fmt.Println("Data berhasil diurutkan berdasarkan kode (Selection Sort).")
		tampilkanTabel(kodeBarang, namaBarang, statusFlag, matriksData)
	case 6:
		prosesTransaksi(reader, &kodeBarang, &namaBarang, &statusFlag, &matriksData)
	case 7:
		fmt.Println("\n--- Simulasi Call Stack Perhitungan Total Aset ---")
		totalAset := hitungRekursif(0, &matriksData)
		fmt.Printf("Total Nilai Aset Gudang: Rp %.2f\n", totalAset)
	case 8:
		fmt.Println("\n--- Informasi Batas Kapasitas Tipe Data Primitif ---")
		fmt.Printf("uint8  (Bitmask Flag): 0 s.d. %d\n", math.MaxUint8)
		fmt.Printf("int32  (Stok/Terjual): %d s.d. %d\n", math.MinInt32, math.MaxInt32)
		fmt.Printf("float64 (Harga/Total): maks %.4e\n", math.MaxFloat64)
	case 0:
		fmt.Println("Program selesai. Terima kasih.")
		return
	}

	// Kontrol alur berbasis label dan goto secara terkendali kembali ke menu utama
	goto menuUtama
}
