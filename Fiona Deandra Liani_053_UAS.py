BATAS_INT = 2147483647   # batas int 32-bit.
STOK_MAKS = 999          # stok maksimal per barang
PPN = 0.11

PROMO = 1      # 001
MAKANAN = 2    # 010
VIP = 4        # 100

def teks(huruf):
    return "".join(huruf)

def huruf_kecil(c):
    if c >= "A" and c <= "Z":
        return chr(ord(c) + 32)
    return c

def sama(a, b):
    #cek dua char array sama atau tidak, besar/kecil huruf dianggap sama
    if len(a) != len(b):
        return False
    for i in range(len(a)):
        if huruf_kecil(a[i]) != huruf_kecil(b[i]):
            return False
    return True

def baca_angka(pesan):
    while True:
        try:
            x = int(input(pesan))    
        except ValueError:
            print("Harus berupa angka!")
            continue
        if x > BATAS_INT:
            print("Angka terlalu besar!")
        else:
            return x

def tampil_barang(nama, harga, stok, flag):
    print()
    print(f"{'No':<4}{'Nama':<16}{'Harga':>10}{'Stok':>6}  Keterangan")
    for i in range(len(nama)):
        ket = ""
        if flag[i] & PROMO:
            ket = ket + "Promo "
        if flag[i] & MAKANAN:
            ket = ket + "Makanan "
        if flag[i] & VIP:
            ket = ket + "VIP"
        print(f"{i + 1:<4}{teks(nama[i]):<16}{harga[i]:>10}{stok[i]:>6}  {ket}")

def pilih_barang(jumlah_barang):
    #hasilnya indeks barang, atau -1 kalau dibatalkan
    while True:
        no = baca_angka("Pilih nomor barang (0 = batal): ")
        if no >= 0 and no <= jumlah_barang:
            return no - 1
        print("Nomor salah!")

def cari_barang(nama, target):
    #Linear Search: cek satu per satu dari depan
    for i in range(len(nama)):
        if sama(nama[i], target):
            return i
    return -1

def tukar(nama, harga, a, b):
    nama[a], nama[b] = nama[b], nama[a]
    harga[a], harga[b] = harga[b], harga[a]

def bubble_sort(nama, harga):
    #urut harga dari termurah
    n = len(harga)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if harga[j] > harga[j + 1]:
                tukar(nama, harga, j, j + 1)

def selection_sort(nama, harga):
    #urut nama dari A sampai Z
    n = len(nama)
    for i in range(n - 1):
        terkecil = i
        for j in range(i + 1, n):
            if teks(nama[j]) < teks(nama[terkecil]):
                terkecil = j
        if terkecil != i:
            tukar(nama, harga, i, terkecil)

def tampil_urut(nama, harga):
    for i in range(len(nama)):
        print(f"{i + 1}. {teks(nama[i]):<15} Rp{harga[i]}")

def diskon(total, tingkat):
    print(f"masuk diskon, tingkat = {tingkat}, total = {total:.2f}")
    if tingkat == 0:    # base case
        print("tingkat 0, berhenti")
        return total
    hasil = diskon(total * 0.95, tingkat - 1)
    print(f"keluar diskon, tingkat = {tingkat}, hasil = {hasil:.2f}")
    return hasil

def jual(nama, harga, stok, flag, rekap_data, kas, baris, kolom):
    tampil_barang(nama, harga, stok, flag)

    while True:
        no = pilih_barang(len(nama))
        if no == -1:
            break
        if stok[no] == 0:
            print("Stok habis.")
            continue

        while True:
            jumlah = baca_angka("Jumlah beli: ")
            if jumlah >= 1 and jumlah <= stok[no]:
                break
            print(f"Jumlah harus 1 sampai {stok[no]}")

        member = input("Member VIP? (y/n): ").lower() == "y"
        if (flag[no] & VIP) and not member:
            print("Barang ini khusus member VIP.")
            continue

        subtotal = harga[no] * jumlah
        if subtotal > BATAS_INT:
            print("Total melebihi batas int.")
            continue

        tingkat = 0
        if member:
            tingkat = tingkat + 2
        if flag[no] & PROMO:
            tingkat = tingkat + 1

        print("\nProses diskon:")
        setelah_diskon = diskon(float(subtotal), tingkat)
        total_desimal = setelah_diskon * (1 + PPN) 
        total = int(total_desimal + 0.5)          

        print(f"\nSubtotal       : Rp{subtotal}")
        print(f"Setelah diskon : Rp{setelah_diskon:.2f}")
        print(f"Total + PPN 11%: Rp{total}")
        if abs(total_desimal - total) > 0.000001:   
            print("(total dibulatkan)")

        bayar = baca_angka("Uang bayar: Rp")
        while bayar < total:
            print(f"Uang kurang Rp{total - bayar}")
            bayar = baca_angka("Uang bayar: Rp")
        print(f"Kembalian: Rp{bayar - total}")

        if kas + total > BATAS_INT or rekap_data[baris][kolom] + total > BATAS_INT:
            print("Kas atau rekap melebihi batas int, transaksi dibatalkan.")
        else:
            kas_lama = kas
            kas = kas + total
            rekap_data[baris][kolom] = rekap_data[baris][kolom] + total
            stok[no] = stok[no] - jumlah
            print(f"Transaksi selesai. Kas: Rp{kas_lama} -> Rp{kas}")
        break

    return kas

def beli(nama, harga, stok, flag, kas):
    tampil_barang(nama, harga, stok, flag)
    no = pilih_barang(len(nama))
    if no == -1:
        return kas

    modal = int(harga[no] * 0.8)    
    print(f"Harga beli Rp{modal} per unit, kas Rp{kas}")
    jumlah = baca_angka("Jumlah beli: ")
    biaya = modal * jumlah

    if jumlah < 1:
        print("Jumlah minimal 1.")
    elif stok[no] + jumlah > STOK_MAKS:
        print(f"Rak penuh, maksimal {STOK_MAKS} per barang.")
    elif biaya > kas:
        print(f"Kas kurang Rp{biaya - kas}.")
    else:
        stok[no] = stok[no] + jumlah
        kas = kas - biaya
        if input("Jadikan barang promo? (y/n): ").lower() == "y":
            flag[no] = flag[no] | PROMO      
        else:
            flag[no] = flag[no] & ~PROMO     
        print(f"Stok bertambah jadi {stok[no]}, kas sekarang Rp{kas}")
    return kas

def tampil_rekap(rekap_data, kas):
    nama_cabang = ["Cabang A", "Cabang B"]
    total_hari = [0, 0, 0]

    print()
    print(f"{'Cabang':<10}{'Hari 1':>10}{'Hari 2':>10}{'Hari 3':>10}{'Total':>10}")
    for i in range(2):
        total_cabang = 0
        print(f"{nama_cabang[i]:<10}", end="")
        for j in range(3):
            print(f"{rekap_data[i][j]:>10}", end="")
            total_cabang = total_cabang + rekap_data[i][j]
            total_hari[j] = total_hari[j] + rekap_data[i][j]
        print(f"{total_cabang:>10}")
    print(f"{'Total':<10}{total_hari[0]:>10}{total_hari[1]:>10}{total_hari[2]:>10}{sum(total_hari):>10}")
    print(f"\nKas toko: Rp{kas}")

def main():
    nama = [list("Beras"), list("Minyak"), list("Gula"), list("Telur"), list("Beras Premium")]
    harga = [60000, 25000, 15000, 30000, 120000]
    stok = [20, 15, 30, 25, 5]
    flag = [MAKANAN, MAKANAN | PROMO, MAKANAN, MAKANAN | PROMO, MAKANAN | VIP]
    rekap_data = [[150000, 200000, 175000],
                  [100000, 180000, 120000]]
    kas = 1000000

    print("=== TOKO HAMDALAH ===")
    kasir = input("Nama kasir: ")
    cabang = 0
    while cabang < 1 or cabang > 2:
        cabang = baca_angka("Cabang (1-2): ")
    hari = 0
    while hari < 1 or hari > 3:
        hari = baca_angka("Hari ke (1-3): ")

    pilihan = -1
    while pilihan != 0:
        print(f"\n=== MENU | Kasir: {kasir} | Kas: Rp{kas} ===")
        print("1. Lihat daftar barang")
        print("2. Cari barang (Linear Search)")
        print("3. Urut harga termurah (Bubble Sort)")
        print("4. Urut nama A-Z (Selection Sort)")
        print("5. Jual ke pelanggan")
        print("6. Beli stok dari supplier")
        print("7. Laporan kas dan rekap penjualan")
        print("0. Keluar")
        pilihan = baca_angka("Pilih menu: ")

        if pilihan == 1:
            tampil_barang(nama, harga, stok, flag)
            input("\ntekan enter untuk kembali ke menu")
        elif pilihan == 2:
            dicari = list(input("Nama barang yang dicari: "))
            idx = cari_barang(nama, dicari)
            if idx != -1:
                print(f"Ketemu: {teks(nama[idx])}, Rp{harga[idx]}, stok {stok[idx]}")
            else:
                print("Barang tidak ada.")
            input("\ntekan enter untuk kembali ke menu") 
        elif pilihan == 3:
            nama2 = nama[:]     
            harga2 = harga[:]
            bubble_sort(nama2, harga2)
            tampil_urut(nama2, harga2)
            input("\ntekan enter untuk kembali ke menu")
        elif pilihan == 4:
            nama2 = nama[:]
            harga2 = harga[:]
            selection_sort(nama2, harga2)
            tampil_urut(nama2, harga2)
            input("\ntekan enter untuk kembali ke menu")
        elif pilihan == 5:
            kas = jual(nama, harga, stok, flag, rekap_data, kas, cabang - 1, hari - 1)
            input("\ntekan enter untuk kembali ke menu")
        elif pilihan == 6:
            kas = beli(nama, harga, stok, flag, kas)
            input("\ntekan enter untuk kembali ke menu")
        elif pilihan == 7:
            tampil_rekap(rekap_data, kas)
            input("\ntekan enter untuk kembali ke menu")
        elif pilihan == 8:
            print("Terima kasih!")
        else:
            print("Menu tidak ada.")


main()