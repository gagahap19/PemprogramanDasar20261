from array import array
from decimal import Decimal, ROUND_HALF_UP
INT32_MIN, INT32_MAX = -2_147_483_648, 2_147_483_647
BYTE_MAX = 255
FLAG_AKTIF = 0b0001   
FLAG_AC    = 0b0010  
FLAG_MAKAN = 0b0100   
FLAG_DISKON= 0b1000 
route_ids = array("i", [101, 102, 103, 104])
route_flags = array("B", [
    FLAG_AKTIF | FLAG_AC | FLAG_MAKAN,
    FLAG_AKTIF | FLAG_AC,
    FLAG_AKTIF | FLAG_DISKON,
    FLAG_AKTIF | FLAG_AC | FLAG_MAKAN | FLAG_DISKON,
])
route_names_raw = bytearray(b"Jak-Sby\x00Jak-Bdg\x00Sby-Mlg\x00Bdg-Ygy\x00")
def get_route_name(idx: int, buf: bytearray) -> str:
    start = idx * 8
    chunk = buf[start:start + 8]
    clean = bytearray()
    for ch in chunk:
        if ch == 0:
            break
        clean.append(ch)
    return clean.decode("ascii", errors="replace")
def set_route_name(idx: int, text: str, buf: bytearray) -> None:
    start = idx * 8
    raw = text[:7].encode("ascii", errors="replace")
    for i in range(8):
        buf[start + i] = raw[i] if i < len(raw) else 0
schedule_matrix: list[list] = [
    [Decimal("250000.00"), 120, Decimal("9.5")],
    [Decimal("150000.00"), 150, Decimal("3.0")],
    [Decimal("120000.00"), 90,  Decimal("2.5")],
    [Decimal("210000.00"), 110, Decimal("7.0")],
]
def cek_kapasitas_int32(nilai: int) -> bool:
    return INT32_MIN <= nilai <= INT32_MAX
def format_flags(flag_val: int) -> str:
    fitur = []
    if flag_val & FLAG_AKTIF:
        fitur.append("AKTIF")
    if flag_val & FLAG_AC:
        fitur.append("AC")
    if flag_val & FLAG_MAKAN:
        fitur.append("MAKAN")
    if flag_val & FLAG_DISKON:
        fitur.append("DISKON")
    return ",".join(fitur) if fitur else "NONAKTIF"
def hitung_tarif_akhir(tarif_dasar: Decimal, flag_val: int, jumlah_tiket: int) -> Decimal:
    qty = Decimal(int(jumlah_tiket))
    diskon_rate = Decimal("0.15") if (flag_val & FLAG_DISKON) else Decimal("0.00")
    biaya_admin = Decimal("5000.00") * qty
    subtotal = tarif_dasar * qty * (Decimal("1.00") - diskon_rate) + biaya_admin
    return subtotal.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
def hitung_diskon_bertingkat(harga_satuan: Decimal, sisa_tiket: int) -> Decimal:
    if sisa_tiket <= 1:
        return Decimal("0.00")
    potongan_tiket_ini = harga_satuan * Decimal("0.02")
    return potongan_tiket_ini + hitung_diskon_bertingkat(harga_satuan, sisa_tiket - 1)
def linear_search_id(ids: array, target_id: int) -> int:
    for i in range(len(ids)):
        if ids[i] == target_id:
            return i
    return -1
def bubble_sort_by_price(ids: array, flags: array, names: bytearray, mat: list[list]) -> None:
    n = len(ids)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if Decimal(mat[j][0]) > Decimal(mat[j + 1][0]):
                ids[j], ids[j + 1] = ids[j + 1], ids[j]
                flags[j], flags[j + 1] = flags[j + 1], flags[j]
                mat[j], mat[j + 1] = mat[j + 1], mat[j]
                name_a = get_route_name(j, names)
                name_b = get_route_name(j + 1, names)
                set_route_name(j, name_b, names)
                set_route_name(j + 1, name_a, names)
                swapped = True
        if not swapped:
            break
def selection_sort_by_seats(ids: array, flags: array, names: bytearray, mat: list[list]) -> None:
    n = len(ids)
    for i in range(n - 1):
        max_idx = i
        for j in range(i + 1, n):
            if int(mat[j][1]) > int(mat[max_idx][1]):
                max_idx = j
        if max_idx != i:
            ids[i], ids[max_idx] = ids[max_idx], ids[i]
            flags[i], flags[max_idx] = flags[max_idx], flags[i]
            mat[i], mat[max_idx] = mat[max_idx], mat[i]
            name_i = get_route_name(i, names)
            name_m = get_route_name(max_idx, names)
            set_route_name(i, name_m, names)
            set_route_name(max_idx, name_i, names)
def tampilkan_jadwal(ids: array, flags: array, names: bytearray, mat: list[list]) -> None:
    print("\n" + "=" * 78)
    print(f"{'NO':<4} {'ID':<6} {'RUTE':<10} {'TARIF (Rp)':<14} {'KURSI':<7} {'JAM':<6} {'FLAG/FITUR'}")
    print("-" * 78)
    for baris in range(len(ids)):
        nama_rute = get_route_name(baris, names)
        kolom_data = []
        for kolom in range(len(mat[baris])):
            val = mat[baris][kolom]
            if kolom == 0:
                kolom_data.append(f"{float(val):12.2f}")
            elif kolom == 1:
                kolom_data.append(f"{int(val):<7d}")
            else:
                kolom_data.append(f"{float(val):<6.1f}")
        print(
            f"{baris + 1:<4d} {ids[baris]:<6d} {nama_rute:<10s} "
            f"{kolom_data[0]:<14s} {kolom_data[1]} {kolom_data[2]} {format_flags(flags[baris])}"
        )
    print("=" * 78)
def jalankan_aplikasi() -> None:
    label = "MENU"
    running = True
    total_transaksi_dinamis = 0
    while running:
        if label == "MENU":
            while True:
                print("\n--- SISTEM JADWAL & TARIF KERETA API ---")
                print("1. Tampilkan Jadwal (Matriks 2D & Flag)")
                print("2. Cari Rute (Linear Search)")
                print("3. Urutkan Tarif Termurah (Bubble Sort)")
                print("4. Urutkan Kursi Terbanyak (Selection Sort)")
                print("5. Hitung Tarif & Diskon Rekursif")
                print("6. Toggle Flag Promo/Diskon (Bitwise)")
                print("0. Keluar")
                pilihan_str = input("Pilih menu: ").strip()
                if pilihan_str.isdigit():
                    pilihan = int(pilihan_str)
                    break
                print("Input harus berupa angka valid.")
            if pilihan == 1:
                label = "TAMPIL"
            elif pilihan == 2:
                label = "CARI"
            elif pilihan == 3:
                label = "SORT_TARIF"
            elif pilihan == 4:
                label = "SORT_KURSI"
            elif pilihan == 5:
                label = "HITUNG_TARIF"
            elif pilihan == 6:
                label = "TOGGLE_FLAG"
            elif pilihan == 0:
                label = "KELUAR"
            else:
                print("Pilihan di luar daftar.")
                label = "MENU"
        elif label == "TAMPIL":
            tampilkan_jadwal(route_ids, route_flags, route_names_raw, schedule_matrix)
            label = "MENU"
        elif label == "CARI":
            raw_id = input("Masukkan ID rute (int32): ")
            try:
                target = int(raw_id)
            except ValueError:
                print("ID harus bilangan bulat.")
                label = "MENU"
                continue
            if not cek_kapasitas_int32(target):
                print("ID melebihi batas kapasitas tipe int32.")
                label = "MENU"
                continue
            idx = linear_search_id(route_ids, target)
            if idx != -1:
                print(
                    f"Ditemukan di indeks {idx}: {get_route_name(idx, route_names_raw)} "
                    f"| Tarif Rp{schedule_matrix[idx][0]} | {format_flags(route_flags[idx])}"
                )
            else:
                print(f"ID {target} tidak ditemukan.")
            label = "MENU"
        elif label == "SORT_TARIF":
            bubble_sort_by_price(route_ids, route_flags, route_names_raw, schedule_matrix)
            print("Jadwal diurutkan berdasarkan tarif dasar (termurah ke termahal).")
            label = "TAMPIL"
        elif label == "SORT_KURSI":
            selection_sort_by_seats(route_ids, route_flags, route_names_raw, schedule_matrix)
            print("Jadwal diurutkan berdasarkan ketersediaan kursi (terbanyak ke tersedikit).")
            label = "TAMPIL"
        elif label == "HITUNG_TARIF":
            try:
                target_id = int(input("Masukkan ID rute: "))
                jumlah = int(input("Jumlah tiket: "))
            except ValueError:
                print("Input harus berupa angka.")
                label = "MENU"
                continue
            if not (cek_kapasitas_int32(target_id) and cek_kapasitas_int32(jumlah)) or jumlah <= 0:
                print("Nilai di luar batas valid/int32.")
                label = "MENU"
                continue
            idx = linear_search_id(route_ids, target_id)
            if idx == -1:
                print("Rute tidak ditemukan.")
                label = "MENU"
                continue
            kursi_tersedia = int(schedule_matrix[idx][1])
            if jumlah > kursi_tersedia:
                print(f"Kursi tidak cukup (tersedia: {kursi_tersedia}).")
                label = "MENU"
                continue
            tarif_dasar = Decimal(schedule_matrix[idx][0])
            total_awal = hitung_tarif_akhir(tarif_dasar, route_flags[idx], jumlah)
            diskon_rekursif = hitung_diskon_bertingkat(tarif_dasar, jumlah)
            total_akhir = (total_awal - diskon_rekursif).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            schedule_matrix[idx][1] = kursi_tersedia - jumlah
            total_transaksi_dinamis += 1
            print(f"Rute            : {get_route_name(idx, route_names_raw)} (ID {target_id})")
            print(f"Total Sebelum   : Rp {total_awal}")
            print(f"Diskon Rekursif : Rp {diskon_rekursif} (untuk {jumlah} tiket)")
            print(f"Total Bayar     : Rp {total_akhir}")
            print(f"Transaksi Ke-   : {total_transaksi_dinamis} | Sisa Kursi: {schedule_matrix[idx][1]}")
            label = "MENU"
        elif label == "TOGGLE_FLAG":
            try:
                target_id = int(input("Masukkan ID rute untuk toggle flag DISKON: "))
            except ValueError:
                print("ID harus bilangan bulat.")
                label = "MENU"
                continue
            idx = linear_search_id(route_ids, target_id)
            if idx == -1:
                print("Rute tidak ditemukan.")
                label = "MENU"
                continue
            new_flag = (route_flags[idx] ^ FLAG_DISKON) & BYTE_MAX
            route_flags[idx] = new_flag
            print(f"Flag baru rute {get_route_name(idx, route_names_raw)}: {format_flags(new_flag)}")
            label = "MENU"
        elif label == "KELUAR":
            print(f"Program selesai. Total transaksi diproses: {total_transaksi_dinamis}.")
            running = False
if __name__ == "__main__":
    jalankan_aplikasi()