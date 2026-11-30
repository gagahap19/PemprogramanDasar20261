from prettytable import PrettyTable

alat = [
    {"nama": "Kajon", "tarif": 35000, "stok": 3, "tersedia": True},
    {"nama": "HT", "tarif": 20000, "stok": 10, "tersedia": True},
    {"nama": "TOA", "tarif": 30000, "stok": 4, "tersedia": True},
    {"nama": "Meja", "tarif": 25000, "stok": 6, "tersedia": True},
]

def tabel_sewa(data_alat):
    tabel = PrettyTable()
    tabel.field_names = ["Alat", "Tarif/Hari", "Stok", "Status"]
    for a in data_alat:
        st = "Tersedia" if a["tersedia"] and a["stok"] > 0 else "Habis"
        tabel.add_row([a["nama"], f"Rp{a['tarif']}", a["stok"], st])
    print(tabel)
def hitung_tagihan(daftar_biaya, i=0):
    if i >= len(daftar_biaya):
        return 0
    return daftar_biaya[i] + hitung_tagihan(daftar_biaya, i + 1)
def cek_alat(kata):
    for item in alat:
        if kata.lower() in item["nama"].lower():
            return item
    return None
def urutan_harga():
    salinan = alat.copy()
    for i in range(len(salinan)):
        for j in range(len(salinan) - i - 1):
            if salinan[j]["tarif"] > salinan[j + 1]["tarif"]:
                salinan[j], salinan[j + 1] = salinan[j + 1], salinan[j]
    return salinan

tagihan = []
item_disewa = []

while True:
    print("\n=== INSTORE (INFORSA STORE) ===")
    print("Selamat datang di Inforsa Store, tempat penyewaan alat alat yang mungkin kamu butuhkan!")
    print("1. Daftar Alat")
    print("2. Cari Alat")
    print("3. Urut Tarif")
    print("4. Sewa Alat")
    print("0. Keluar")
    pilih = input("Pilih: ")
    if pilih == "1":
        tabel_sewa(alat)
    elif pilih == "2":
        ketemu = cek_alat(input("Cari nama alat: "))
        if ketemu:
            tabel_sewa([ketemu])
        else:
            print("Alat tidak ditemukan")
    elif pilih == "3":
        tabel_sewa(urutan_harga())
    elif pilih == "4":
        penyewa = input("Nama penyewa: ").strip()
        alamat = input("Alamat pengantaran : ")
        if penyewa == "":
            print("Nama penyewa tidak boleh kosong")
            continue
        try:
            hari = int(input("Sewa berapa hari: "))
            if hari <= 0:
                print("Jumlah hari harus lebih dari 0")
                continue
            while True:
                nama = input("Nama alat (ketik 'selesai'): ")
                if nama.lower() == "selesai":
                    break
                item = cek_alat(nama)
                if item and item["tersedia"] and item["stok"] > 0:
                    item["stok"] -= 1
                    item["tersedia"] = item["stok"] > 0
                    biaya = item["tarif"] * hari
                    tagihan.append(biaya)
                    item_disewa.append(f"{item['nama']} (Rp{biaya})")
                    print(f"{item['nama']} ({hari} hari) masuk tagihan")
                else:
                    print("Alat tidak tersedia")
            total = hitung_tagihan(tagihan)
            print("\n--- RINGKASAN SEWA INSTORE ---")
            print("Penyewa :", penyewa)
            print("Alamat  :", alamat)
            print("Lama    :", f"{hari} hari")
            print("Alat    :", ", ".join(item_disewa) if item_disewa else "-")
            print("Total   :", f"Rp{total}")
            print("Silahkan lakukan pembayaran secara transfer ke rekening BCA 1234567890 a.n. Inforsa Store")
            print("Terima kasih telah menggunakan layanan kami! Silahkan tunggu paket anda")
            tagihan.clear()
            item_disewa.clear()
        except ValueError:
            print("Jumlah hari harus angka")
    elif pilih == "0":
        break
    else:
        print("Pilihan salah")