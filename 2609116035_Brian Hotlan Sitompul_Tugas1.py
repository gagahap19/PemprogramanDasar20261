import math

BARIS = 3
KOLOM = 5
TARIF = {
    #tarif jam pertama, tarif jam berikutnya
    "motor": (2000,1000),
    "mobil": (5000,3000)

}

denah = [[None for _ in range(KOLOM)] for _ in range(BARIS)]
riwayat = []
log_transaksi = []

def input_angka(pesan, minimal, maksimal):
    while True:
        try:
            nilai = int(input(pesan))
            if nilai < minimal or nilai > maksimal:
                print(f"Masukkan angka {minimal} - {maksimal}. ")
                continue
            return nilai
        except ValueError:
            print("Masukkan angka yang valid!")

def jam_menit(teks):
    bagian = teks.strip().split(":")
    if len (bagian) != 2:
        return -1
    try:
        jam =  int(bagian[0])
        menit = int(bagian[1])
    except ValueError:
        return -1
    if jam < 0 or jam > 23 or menit < 0 or menit > 59:
        return -1 
    return jam * 60 + menit

def input_jam(pesan):
    while True:
        hasil = jam_menit(input(pesan))
        if hasil != -1:
            return hasil
        print("Format salah! Misal 08:30")

def format_jam(total_menit):
    return f"{total_menit // 60:02d}:{total_menit % 60:02d}"

def kode_slot(baris,kolom):
    return chr(65 + baris) + str(kolom + 1)

def cari_slot():
    for b in range(BARIS):
        for k in range(KOLOM):
            if denah[b][k] is None:
                return (b,k)
    return None

def hitung_slot_kosong():
    kosong = 0
    for baris in denah:
        for slot in baris:
            if slot is None:
                kosong += 1

    return kosong

def plat_sudah_ada(plat):
    for b in range(BARIS):
        for k in range(KOLOM):
            if denah[b][k] is not None and denah[b][k]["plat"] == plat:
                return True         
            
    return False

def hitung_tarif(jenis, durasi_menit):
    jam = math.ceil(durasi_menit / 60)   
    if jam <= 1:
        jam = 1
    pertama, lanjut = TARIF[jenis]
    return pertama + (jam - 1) * lanjut

def total_pendapatan(data, i=0):
    if i >= len(data):
        return 0 
    return data[i] + total_pendapatan(data, i + 1)   

def ambil_semua_kendaraan():
    hasil = []
    for b in range(BARIS):
        for k in range(KOLOM):
            if denah[b][k] is not None:
                data = dict(denah[b][k])
                data["slot"] = kode_slot(b,k)
                hasil.append(data)
    return hasil                        

def bubble_sort(data, kunci):
    n = len(data)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if data[j][kunci] > data[j + 1][kunci]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data

def tampilkan_denah():
    print("\n=== DENAH PARKIR ===  ([  ] kosong, [XX] terisi)")
    print("     " + "".join(f"  {k + 1}  " for k in range(KOLOM)))
    for b in range(BARIS):
        baris_teks = f"  {chr(65 + b)}  "
        for k in range(KOLOM):
            baris_teks += " [XX]" if denah[b][k] is not None else " [  ]"
        print(baris_teks)
    print(f"Slot kosong: {hitung_slot_kosong()} dari {BARIS * KOLOM}")
    input("Enter untuk kembali ke menu utama")

def kendaraan_masuk():
    print("\n=== KENDARAAN MASUK ===")
    posisi = cari_slot()
    if posisi is None:
        print("Maaf, parkiran penuh!")
        return

    plat = input("Plat nomor : ").strip().upper()
    if plat == "":
        print("  [!] Plat tidak boleh kosong.")
        return
    if plat_sudah_ada(plat):
        print("  [!] Kendaraan dengan plat tersebut sudah parkir.")
        return

    print("Jenis: 1. Motor  2. Mobil")
    pilihan = input_angka("Pilih jenis (1/2)     : ", 1, 2)
    jenis = "motor" if pilihan == 1 else "mobil"
    jam_masuk = input_jam("Jam masuk (HH:MM)     : ")

    b, k = posisi
    denah[b][k] = {"plat": plat, "jenis": jenis, "masuk": jam_masuk}
    print(f"-> {plat} ({jenis}) parkir di slot {kode_slot(b, k)} "
        f"pukul {format_jam(jam_masuk)}")
    

def kendaraan_keluar():
    print("\n=== KENDARAAN KELUAR ===")
    plat = input("Plat nomor: ").strip().upper()

    for b in range(BARIS):
        for k in range(KOLOM):
            data = denah[b][k]
            if data is not None and data["plat"] == plat:
                jam_keluar = input_jam("Jam keluar (HH:MM)    : ")
                durasi = jam_keluar - data["masuk"]
                if durasi < 0:
                    print("  [!] Jam keluar lebih awal dari jam masuk "
                        "(dianggap hari yang sama). Dibatalkan.")
                    return
                tarif = hitung_tarif(data["jenis"], durasi)
                cetak_struk(data, b, k, jam_keluar, durasi, tarif)
                riwayat.append(tarif)
                denah[b][k] = None
                return
    print("  [!] Kendaraan tidak ditemukan.")

def cetak_struk(data, b, k, jam_keluar, durasi, tarif):
    struk = (
        "\n" + "=" * 32 + "\n"
        "        STRUK PARKIR\n"
        + "=" * 32 + "\n"
        f"Plat     : {data['plat']}\n"
        f"Jenis    : {data['jenis'].capitalize()}\n"
        f"Slot     : {kode_slot(b, k)}\n"
        f"Masuk    : {format_jam(data['masuk'])}\n"
        f"Keluar   : {format_jam(jam_keluar)}\n"
        f"Durasi   : {durasi // 60} jam {durasi % 60} menit\n"
        f"TARIF    : Rp {tarif:,}\n"
        + "=" * 32
    )
    print(struk)
    log_transaksi.append(f"{data['plat']} | {data['jenis']} | Rp {tarif:,}")


def cari_kendaraan():
    print("\n=== CARI KENDARAAN ===")
    kata = input("Masukkan plat (boleh sebagian): ").strip().upper()
    if kata == "":
        print("  [!] Kata kunci kosong.")
        return
    ditemukan = False
    for item in ambil_semua_kendaraan():
        if kata in item["plat"]:       # operasi string
            print(f"- {item['plat']} | {item['jenis']} | slot {item['slot']} "
                f"| masuk {format_jam(item['masuk'])}")
            ditemukan = True
    if not ditemukan:
        print("Tidak ada kendaraan yang cocok.")

def daftar_kendaraan():
    print("\n=== DAFTAR KENDARAAN PARKIR ===")
    data = ambil_semua_kendaraan()
    if len(data) == 0:
        print("Belum ada kendaraan yang parkir.")
        return
    print("Urutkan berdasarkan: 1. Plat  2. Jam masuk  3. Jenis")
    pilihan = input_angka("Pilih (1-3): ", 1, 3)
    kunci = {1: "plat", 2: "masuk", 3: "jenis"}[pilihan]
    data = bubble_sort(data, kunci)

    print(f"\n{'No':<4}{'Plat':<12}{'Jenis':<8}{'Slot':<6}{'Masuk':<6}")
    print("-" * 36)
    for i, item in enumerate(data, start=1):
        print(f"{i:<4}{item['plat']:<12}{item['jenis']:<8}"
            f"{item['slot']:<6}{format_jam(item['masuk']):<6}")
    input("Enter untuk kembali ke menu utama")

def laporan():
    print("\n=== LAPORAN PENDAPATAN ===")
    if len(log_transaksi) == 0:
        print("Belum ada transaksi.")
        return
    for i, baris in enumerate(log_transaksi, start=1):
        print(f"{i}. {baris}")
    total = total_pendapatan(riwayat)  
    print("-" * 32)
    print(f"Jumlah transaksi : {len(riwayat)}")
    print(f"Total pendapatan : Rp {total:,}")
    print(f"Rata-rata        : Rp {total / len(riwayat):,.0f}")
    input("Enter untuk kembali ke menu utama")

def tampilkan_tarif():
    print("\n=== INFO TARIF ===")
    for jenis, (pertama, lanjut) in TARIF.items():
        print(f"{jenis.capitalize():<6}: Rp {pertama:,} jam pertama, "
            f"Rp {lanjut:,} per jam berikutnya")
    print("Durasi dibulatkan ke atas per jam.")
    input("Enter untuk kembali ke menu utama")

def main():
    while True:
        print("\n" + "=" * 32)
        print("      SISTEM PARKIR")
        print("=" * 32)
        print("1. Kendaraan masuk")
        print("2. Kendaraan keluar")
        print("3. Lihat denah parkir")
        print("4. Cari kendaraan")
        print("5. Daftar kendaraan (urut)")
        print("6. Laporan pendapatan")
        print("7. Info tarif")
        print("0. Keluar")
        pilihan = input_angka("Pilih menu: ", 0, 7)

        if pilihan == 1:
            kendaraan_masuk()
        elif pilihan == 2:
            kendaraan_keluar()
        elif pilihan == 3:
            tampilkan_denah()
        elif pilihan == 4:
            cari_kendaraan()
        elif pilihan == 5:
            daftar_kendaraan()
        elif pilihan == 6:
            laporan()
        elif pilihan == 7:
            tampilkan_tarif()
        else:
            print("Terima kasih. Program selesai.")
            break

main()