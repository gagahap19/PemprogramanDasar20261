import os
import time
from prettytable import PrettyTable

# tipe data sekaligus array
data = [
    {"nomor": 1, "buah": "apel", "stok": 30, "ada": True},
    {"nomor": 4, "buah": "jeruk", "stok": 0, "ada": False},
    {"nomor": 5, "buah": "mangga", "stok": 45, "ada": True},
    {"nomor": 2, "buah": "pisang", "stok": 27, "ada": True},
    {"nomor": 3, "buah": "anggur", "stok": 0, "ada": False}
]

# clear
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# percabangan (ngecek status buah)
def status_buah(ada):
    if ada == True:
        return "Tersedia"
    else:
        return "Tidak Tersedia"

# rekursif (menghitung total stok buah)
def total_buah(data, index=0):
    if index == len(data):
        return 0
    else:
        return data[index]["stok"] + total_buah(data, index + 1)

# sorting (mengurutkan data buah berdasarkan nomor)
def urutan_buah(data):
    n = len(data)
    for i in range(n):
        for j in range(0, n-i-1):
            if data[j]["nomor"] > data[j+1]["nomor"]:
                data[j], data[j+1] = data[j+1], data[j]
    return data

def tabel_buah(data):
    tabel = PrettyTable()
    tabel.field_names = ["Nomor", "Buah", "Stok", "Status"]

    for item in data:
        tabel.add_row([
            item["nomor"],
            item["buah"],
            item["stok"],
            status_buah(item["ada"])
        ])

    return tabel

# pencarian (mencari data buah berdasarkan nama)
def cari_buah(data, nama_buah):
    for item in data:
        if item["buah"].lower() == nama_buah.lower():
            return item
    return None

# main program
def main():
    clear_screen()
    print("=== Data Buah ===")
    print(tabel_buah(urutan_buah(data)))
    time.sleep(3)  # delay selama 3 detik sebelum menampilkan total stok
    clear_screen()
    print(f"\nTotal Stok Buah: {total_buah(data)}\n")
    time.sleep(3)
    clear_screen()
    nama_buah = input("Masukkan nama buah yang ingin dicari: ")
    hasil_cari = cari_buah(data, nama_buah)

    if hasil_cari:
        print("\nHasil Pencarian:")
        print(f"Nomor: {hasil_cari['nomor']}")
        print(f"Buah: {hasil_cari['buah']}")
        print(f"Stok: {hasil_cari['stok']}")
        print(f"Status: {status_buah(hasil_cari['ada'])}")
    else:
        print("\nBuah tidak ditemukan.")
    time.sleep(3)
    clear_screen()
    print("Terimakasih")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram dihentikan oleh pengguna.")