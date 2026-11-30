#PROGRAM KANTIN KAMPUS 

from prettytable import PrettyTable

PROMO, BARU, FAVORIT = 1, 2, 4
MAKS_INT = 2**31 - 1

nama = ["Nasi Goreng", "Mie Ayam", "Es Teh", "Kopi", "Roti Bakar"]
harga = [15000, 12000, 5000, 8000, 10000]
stok = [10, 8, 20, 15, 6]
flag = [FAVORIT, PROMO, PROMO | FAVORIT, BARU, BARU | PROMO]
jual = [[5, 3, 4], [2, 6, 1], [8, 7, 9], [3, 2, 5], [1, 0, 2]]


def kapital(teks):
    huruf = list(teks)
    for i in range(len(huruf)):
        if "a" <= huruf[i] <= "z":
            huruf[i] = chr(ord(huruf[i]) - 32)
    return "".join(huruf)


def label_flag(f):
    hasil = ""
    if f & PROMO:
        hasil += "[PROMO] "
    if f & BARU:
        hasil += "[BARU] "
    if f & FAVORIT:
        hasil += "[FAVORIT]"
    return hasil


def baca_angka(teks):
    while True:
        s = input(teks)
        if s.isdigit():
            return int(s)
        print("Input harus berupa angka!")


def cetak_tabel(kolom, data):
    tabel = PrettyTable(kolom)
    for baris in data:
        tabel.add_row(baris)
    print(tabel)


def tampil_menu():
    data = []
    for i in range(len(nama)):
        data.append([i + 1, nama[i], harga[i], stok[i], label_flag(flag[i]).strip()])
    cetak_tabel(["No", "Menu", "Harga", "Stok", "Status"], data)


def linear_search(data, cari):
    for i in range(len(data)):
        if kapital(data[i]) == kapital(cari):
            return i
    return -1


def bubble_sort(data):
    data = data[:]
    for i in range(len(data) - 1):
        for j in range(len(data) - 1 - i):
            if data[j][0] > data[j + 1][0]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


def selection_sort(data):
    data = data[:]
    for i in range(len(data) - 1):
        maks = i
        for j in range(i + 1, len(data)):
            if data[j][0] > data[maks][0]:
                maks = j
        data[i], data[maks] = data[maks], data[i]
    return data


def jumlah_rekursif(data, n, tingkat=0):
    print("  " * tingkat + f"jumlah_rekursif(n={n}) dipanggil")
    if n == 0:
        print("  " * tingkat + "base case -> return 0")
        return 0
    hasil = data[n - 1] + jumlah_rekursif(data, n - 1, tingkat + 1)
    print("  " * tingkat + f"jumlah_rekursif(n={n}) return {hasil}")
    return hasil


def hitung_penjualan():
    data = []
    subtotal = []
    for i in range(len(jual)):
        sub = 0
        baris = [nama[i]]
        for j in range(len(jual[i])):
            baris.append(jual[i][j])
            sub += jual[i][j] * harga[i]
        baris.append(sub)
        data.append(baris)
        subtotal.append(sub)
    cetak_tabel(["Menu", "H1", "H2", "H3", "Subtotal"], data)
    print("Menjumlahkan semua subtotal (rekursif):")
    total = jumlah_rekursif(subtotal, len(subtotal))
    if total > MAKS_INT:
        print("Total melebihi batas int!")
        return
    diskon = total * 0.1
    bayar = total - total * 0.1 + 5000
    print(f"Total: {total} ({type(total).__name__}) | Diskon 10%: {diskon:.2f} ({type(diskon).__name__})")
    print(f"Bayar (setelah diskon + biaya kemasan 5000): {int(bayar)}")
    naik = harga[1] * 1.1
    print(f"Simulasi {nama[1]} naik 10%: {naik} | sama dengan 13200? {naik == 13200} | round: {round(naik)}")


def main():
    label = "MENU"
    while label != "KELUAR":
        if label == "ERROR":
            print("Pilihan tidak valid!")
            label = "MENU"
            continue
        print("\n=== KANTIN KAMPUS ===")
        print("1.Lihat Menu 2.Cari Menu 3.Urutkan 4.Penjualan 0.Keluar")
        pilih = baca_angka("Pilih: ")
        if pilih == 1:
            tampil_menu()
        elif pilih == 2:
            idx = linear_search(nama, input("Nama menu: "))
            print(f"Ditemukan: {nama[idx]} Rp{harga[idx]}" if idx != -1 else "Tidak ditemukan")
        elif pilih == 3:
            print("Harga termurah (Bubble Sort):")
            cetak_tabel(["Menu", "Harga"], [[n, h] for h, n in bubble_sort(list(zip(harga, nama)))])
            print("Stok terbanyak (Selection Sort):")
            cetak_tabel(["Menu", "Stok"], [[n, t] for t, n in selection_sort(list(zip(stok, nama)))])
        elif pilih == 4:
            hitung_penjualan()
        elif pilih == 0:
            label = "KELUAR"
        else:
            label = "ERROR"
    print("Terima kasih!")


main()