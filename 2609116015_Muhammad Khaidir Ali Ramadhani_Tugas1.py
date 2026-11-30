kode = ["T001", "T002"]
nama = ["Rakyat Pass Regular", "Raja Pass Premium"]
harga = [100000, 200000]
stok = [50, 30]
jual = [[0, 0], [0, 0]]

AKTIF = 1
TERJUAL = 2
status = [AKTIF, AKTIF]

def input_angka(pesan):
    while True:
        try:
            angka = int(input(pesan))
            if angka > 0:
                return angka
            print("Masukkan angka lebih dari 0!")
        except ValueError:
            print("Input harus berupa angka!")

def tampilkan():
    for i in range(len(kode)):
        print(f"{kode[i]} | {nama[i]} | Rp{harga[i]:,} | Stok: {stok[i]}")

def cari(k):
    for i in range(len(kode)):
        if kode[i] == k.upper():
            return i
    return -1

def bubble_sort():
    for i in range(len(harga)):
        for j in range(len(harga) - 1 - i):
            if harga[j] > harga[j + 1]:
                tukar(j, j + 1)
    print("Berhasil diurutkan!")

def selection_sort():
    for i in range(len(harga)):
        kecil = i
        for j in range(i + 1, len(harga)):
            if harga[j] < harga[kecil]:
                kecil = j
        tukar(i, kecil)
    print("Berhasil diurutkan!")

def tukar(a, b):
    for data in [kode, nama, harga, stok, status, jual]:
        data[a], data[b] = data[b], data[a]

def total(data, i=0):
    if i == len(data):
        return 0
    return data[i][1] + total(data, i + 1)

def tambah():
    k = input("Kode tiket: ").upper()

    if cari(k) != -1:
        print("Kode sudah digunakan!")
        return

    n = input("Nama tiket: ").strip()
    if n == "":
        print("Nama tidak boleh kosong!")
        return

    h = input_angka("Harga tiket: ")
    s = input_angka("Stok tiket: ")

    kode.append(k)
    nama.append("".join(list(n)))
    harga.append(h)
    stok.append(s)
    status.append(AKTIF)
    jual.append([0, 0])

    print("Tiket berhasil ditambahkan!")

def beli():
    tampilkan()
    k = input("Masukkan kode tiket: ")
    i = cari(k)

    if i == -1:
        print("Tiket tidak ditemukan!")
        return

    jumlah = input_angka("Jumlah tiket: ")

    if jumlah <= stok[i]:
        bayar = harga[i] * jumlah
        stok[i] -= jumlah
        jual[i][0] += jumlah
        jual[i][1] += bayar
        status[i] |= TERJUAL

        print("Total pembayaran: Rp", bayar)
    else:
        print("Stok tidak mencukupi!")

def laporan():
    for i in range(len(kode)):
        print(nama[i], "| Terjual:", jual[i][0],
              "| Pendapatan: Rp", jual[i][1])

    print("Total pendapatan: Rp", total(jual))

while True:
    print("\n===== TIKET FESTIVAL =====")
    print("1. Tampilkan Tiket")
    print("2. Tambah Tiket")
    print("3. Cari Tiket")
    print("4. Beli Tiket")
    print("5. Bubble Sort")
    print("6. Selection Sort")
    print("7. Laporan")
    print("0. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        tampilkan()

    elif pilih == "2":
        tambah()

    elif pilih == "3":
        k = input("Kode tiket: ")
        i = cari(k)
        if i == -1:
            print("Tiket tidak ditemukan!")
        else:
            print(nama[i], "| Rp", harga[i])

    elif pilih == "4":
        beli()

    elif pilih == "5":
        bubble_sort()

    elif pilih == "6":
        selection_sort()

    elif pilih == "7":
        laporan()

    elif pilih == "0":
        print("Terima kasih!")
        break

    else:
        print("Pilihan tidak tersedia!")
