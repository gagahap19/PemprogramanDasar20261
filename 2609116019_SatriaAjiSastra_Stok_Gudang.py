MAX_DATA = 50
BATAS_SHORT = 32767
TOLERANSI = 1e-9

# status bitwise
AKTIF = 1 << 0
DISKON = 1 << 1
PRIORITAS = 1 << 2

class StopCek(Exception):
    pass

def format_nama(teks, kategori):
    # ubah huruf kecil ke kapital manual pakai ASCII + penanda akhir string
    huruf = list(teks.strip()) + ['\0']
    hasil = ""
    i = 0
    while huruf[i] != '\0':
        c = huruf[i]
        if 'a' <= c <= 'z':
            hasil += chr(ord(c) - 32)
        else:
            hasil += c
        i += 1
    return hasil + " [" + kategori.strip().upper() + "]"

def hitung_aset(stok, harga, flag):
    total = stok * harga
    if (flag & DISKON) and stok > 0:
        return total * 0.9
    return total

def cari_barang(list_nama, target):
    target = target.strip().upper()
    for i in range(len(list_nama)):
        if list_nama[i] == target:
            return i
    return -1

def tukar_data(i, j, kode, nama, matriks, flags):
    kode[i], kode[j] = kode[j], kode[i]
    nama[i], nama[j] = nama[j], nama[i]
    matriks[i], matriks[j] = matriks[j], matriks[i]
    flags[i], flags[j] = flags[j], flags[i]

def urut_stok_bubble(kode, nama, matriks, flags):
    n = len(kode)
    for i in range(n - 1):
        ada_tukar = False
        for j in range(n - i - 1):
            if matriks[j][0] < matriks[j + 1][0]:
                tukar_data(j, j + 1, kode, nama, matriks, flags)
                ada_tukar = True
        if not ada_tukar:
            break

def urut_nama_selection(kode, nama, matriks, flags):
    n = len(kode)
    for i in range(n - 1):
        idx_min = i
        for j in range(i + 1, n):
            if nama[j] < nama[idx_min]:
                idx_min = j
        if idx_min != i:
            tukar_data(i, idx_min, kode, nama, matriks, flags)

def total_aset_rekursif(matriks, n):
    if n <= 0:
        return 0.0
    subtotal = matriks[n - 1][0] * matriks[n - 1][2]
    return subtotal + total_aset_rekursif(matriks, n - 1)

def tes_memori(angka, daftar):
    angka = 999
    daftar.append(999)
    print(f"Di dalam fungsi -> id angka: {id(angka)}, id list: {id(daftar)}")

def cek_minus_matriks(matriks):
    try:
        for i in range(len(matriks)):
            for j in range(len(matriks[i])):
                if matriks[i][j] < 0:
                    raise StopCek(f"Ditemukan angka minus di baris {i}, kolom {j}")
        print("Matriks aman, nggak ada nilai minus.")
    except StopCek as err:
        print("Pengecekan berhenti:", err)

def tampilkan_data(kode, nama, matriks, flags):
    print("\n" + "=" * 75)
    print(f"{'KODE':<6} {'NAMA BARANG':<22} {'STOK':>5} {'JUAL':>5} {'HARGA':>12} {'ASET':>12}  STATUS")
    print("=" * 75)
    for i in range(len(kode)):
        stok = int(matriks[i][0])
        jual = int(matriks[i][1])
        aset = hitung_aset(stok, matriks[i][2], flags[i])
        
        label_status = []
        if flags[i] & AKTIF:
            label_status.append("AKTIF")
        if flags[i] & DISKON:
            label_status.append("DSC")
        if flags[i] & PRIORITAS:
            label_status.append("PRI")
            
        print(f"{kode[i]:04d}   {nama[i]:<22} {stok:>5} {jual:>5} {matriks[i][2]:>12,.2f} {aset:>12,.2f}  {','.join(label_status)}")
    print("=" * 75)

def main():
    kode_brg = [101, 102, 103]
    nama_brg = ["MODEM WIFI [NET]", "KABEL FO 10M [ACC]", "SPLITTER 8 PORT [NET]"]
    status_brg = [AKTIF | PRIORITAS, AKTIF | DISKON, AKTIF]
    matriks_brg = [
        [25.0, 10.0, 150000.50],
        [12.0, 30.0, 85000.75],
        [40.0, 5.0, 320000.00]
    ]
    status_program = True

    while True:
        print("\n--- MENU GUDANG ---")
        print("1. Tambah Barang")
        print("2. Lihat Daftar Barang")
        print("3. Cari Barang")
        print("4. Urutkan Data")
        print("5. Audit & Cek Memori")
        print("0. Keluar")
        menu = input("Pilih menu: ").strip()

        if menu == "1":
            if len(kode_brg) >= MAX_DATA:
                print("Kapasitas gudang penuh!")
                continue
            try:
                nm = input("Nama barang: ")
                kt = input("Kategori (3 huruf): ")
                while True:
                    stk = int(input(f"Jumlah stok (0-{BATAS_SHORT}): "))
                    if 0 <= stk <= BATAS_SHORT:
                        break
                    print("Angka stok di luar batas!")
                
                hrg = float(input("Harga satuan: "))
                if hrg < 0:
                    print("Harga nggak boleh minus.")
                    continue
                
                flag = AKTIF
                if input("Kasih diskon 10%? (y/n): ").lower() == "y":
                    flag |= DISKON
                if input("Barang prioritas? (y/n): ").lower() == "y":
                    flag |= PRIORITAS
                    
                kode_brg.append(kode_brg[-1] + 1)
                nama_brg.append(format_nama(nm, kt))
                matriks_brg.append([float(stk), 0.0, hrg])
                status_brg.append(flag)
                print("Data berhasil disimpan.")
            except ValueError:
                print("Error: Stok dan harga harus berupa angka!")

        elif menu == "2":
            tampilkan_data(kode_brg, nama_brg, matriks_brg, status_brg)

        elif menu == "3":
            kata_kunci = input("Masukkan nama persis (contoh: MODEM WIFI [NET]): ")
            idx = cari_barang(nama_brg, kata_kunci)
            if idx != -1:
                print(f"Ketemu -> Kode: {kode_brg[idx]:04d} | Nama: {nama_brg[idx]} | Stok: {int(matriks_brg[idx][0])}")
            else:
                print("Barang nggak ditemukan.")

        elif menu == "4":
            opsi = input("Urutkan berdasarkan (1. Stok Terbanyak / 2. Nama A-Z): ").strip()
            if opsi == "1":
                urut_stok_bubble(kode_brg, nama_brg, matriks_brg, status_brg)
                print("Berhasil diurutkan berdasarkan stok.")
            elif opsi == "2":
                urut_nama_selection(kode_brg, nama_brg, matriks_brg, status_brg)
                print("Berhasil diurutkan berdasarkan nama.")
            else:
                print("Pilihan nggak valid.")

        elif menu == "5":
            total = total_aset_rekursif(matriks_brg, len(matriks_brg))
            print(f"Total seluruh aset: Rp{total:,.2f}")
            
            if abs(total - 20000000.0) < TOLERANSI:
                ket_target = "Pas 20 juta"
            elif total > 20000000.0:
                ket_target = "Di atas 20 juta"
            else:
                ket_target = "Di bawah 20 juta"
            print("Status target:", ket_target)
            
            cek_minus_matriks(matriks_brg)

            # demo tipe data dinamis & referensi memori
            x = 100
            print(f"Tipe awal x: {x} ({type(x).__name__})")
            x = "Seratus"
            print(f"Tipe baru x: {x} ({type(x).__name__})")
            
            a = 50
            b = [10, 20]
            tes_memori(a, b)
            print(f"Di luar fungsi -> a={a}, b={b}")

        elif menu == "0":
            status_program = "keluar"
            print("Program selesai.")

        if status_program == "keluar":
            break

if __name__ == "__main__":
    main()