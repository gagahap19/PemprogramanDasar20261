barang = [
    ["Beras", 25, 72000],
    ["Minyak Goreng", 10, 20000],
    ["Gula", 40, 12000],
]


def total_stok_rekursif(data, i=0):
    if i >= len(data):
        return 0
    return data[i][1] + total_stok_rekursif(data, i + 1)


def lihat_barang(data):
    try:
        print("\n=== LIHAT BARANG ===")
        if len(data) == 0:
            print("Data barang kosong.")
            return

        for i in range(len(data)):
            nama = str(data[i][0]).strip().title()
            stok = int(data[i][1])
            harga = int(data[i][2])
            print(f"{i + 1}. {nama} | Harga: Rp{harga} | Stok: {stok}")

        print("Total stok (rekursif):", total_stok_rekursif(data))
    except Exception:
        print("Gagal menampilkan data.")


def tambah_barang(data):
    print("\n=== TAMBAH BARANG ===")
    while True:
        nama = input("Nama barang : ").strip()
        if nama == "":
            print("Nama tidak boleh kosong, ulangi.")
            continue

        try:
            stok = int(input("Stok barang : "))
            harga = int(input("Harga barang: "))
        except ValueError:
            print("Input harus berupa angka.")
            continue

        if stok < 0 or harga < 0:
            print("Stok dan harga tidak boleh kurang dari 0.")
            continue

        break

    data.append([nama, stok, harga])
    print("Barang berhasil ditambahkan.")


def hapus_barang(data):
    try:
        print("\n=== HAPUS BARANG ===")
        if len(data) == 0:
            print("Data barang kosong, tidak ada yang bisa dihapus.")
            return

        for i in range(len(data)):
            print(f"{i + 1}. {data[i][0]} | Harga: Rp{data[i][2]} | Stok: {data[i][1]}")

        while True:
            try:
                nomor = int(input("Masukkan nomor barang yang dihapus: "))
            except ValueError:
                print("Input harus berupa angka.")
                continue

            if nomor < 1 or nomor > len(data):
                print("Nomor barang tidak ada dalam daftar.")
                continue
            break

        dihapus = data.pop(nomor - 1)
        print(f"Barang '{dihapus[0]}' berhasil dihapus.")
    except Exception:
        print("Gagal menghapus barang.")

def cari_barang(data):
    try:
        print("\n=== CARI BARANG ===")
        if len(data) == 0:
            print("Data barang kosong, tidak bisa mencari.")
            return

        kata = input("Masukkan nama barang yang dicari: ").strip().lower()
        if kata == "":
            print("Kata kunci pencarian tidak boleh kosong.")
            return

        ditemukan = []
        for i in range(len(data)):
            if kata in str(data[i][0]).lower():
                ditemukan.append((i, data[i]))

        if len(ditemukan) > 0:
            print(f"Ditemukan {len(ditemukan)} barang:")
            for i in range(len(ditemukan)):
                idx, item = ditemukan[i]
                print(f"{item[0]} | Harga: Rp{item[2]} | Stok: {item[1]}")
        else:
            print("Barang tidak ditemukan.")
    except Exception:
        print("Gagal mencari barang.")


def urutkan_harga(data):
    try:
        print("\n=== URUTKAN HARGA TERMURAH ===")
        if len(data) == 0:
            print("Data barang kosong, tidak bisa mengurutkan.")
            return

        hasil = []
        for i in range(len(data)):
            hasil.append(data[i][:])

        n = len(hasil)

        for i in range(n):
            for j in range(0, n - i - 1):
                if int(hasil[j][2]) > int(hasil[j + 1][2]):
                    hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]

        for i in range(len(hasil)):
            print(f"{i + 1}. {hasil[i][0]} | Harga: Rp{hasil[i][2]} | Stok: {hasil[i][1]}")
    except Exception:
        print("Gagal mengurutkan data.")


def main():
    while True:
        print("\n=== SISTEM MANAJEMEN TOKO ===")
        print("1. Lihat Barang")
        print("2. Tambah Barang")
        print("3. Cari Barang")
        print("4. Hapus Barang")
        print("5. Urutkan Harga Termurah")
        print("0. Keluar")

        pilih = input("Pilih menu: ").strip()

        if pilih == "1":
            lihat_barang(barang)
        elif pilih == "2":
            tambah_barang(barang)
        elif pilih == "3":
            cari_barang(barang)
        elif pilih == "4":
            hapus_barang(barang)
        elif pilih == "5":
            urutkan_harga(barang)
        elif pilih == "0":
            print("Program selesai.")
            break
        else:
            print("Pilihan menu tidak valid.")

main()