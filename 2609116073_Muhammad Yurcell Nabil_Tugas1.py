import random

# ============================================================================
# PROGRAM MINIGAME MUHAMMAD YURCELL NABIL
# ============================================================================

# ============================================================================
# PERULANGAN & NESTED LOOP
# Minigame: "Battle Loop & Arena Bintang"
# ============================================================================
def minigame_looping():
    print("\n======================================================")
    print("   PERULANGAN (LOOPING & NESTED LOOP)")
    print("======================================================")
    print("Simulasi Nyawa Bos & Papan Arena Bintang\n")

    # 1. Perulangan WHILE: Latihan Pukulan Bos
    inp_bos = input("Masukkan jumlah nyawa bos (default 3): ").strip()
    nyawa_bos = int(inp_bos) if inp_bos.isdigit() and int(inp_bos) > 0 else 3

    pukulan = 0
    print("\n--- 1. Loop WHILE (Bertarung Lawan Bos) ---")
    while nyawa_bos > 0:
        pukulan += 1
        nyawa_bos -= 1
        print(f"Pukulan ke-{pukulan}! Nyawa Bos tersisa: {nyawa_bos}")
    print("  Bos berhasil dikalahkan!")

    # 2. Perulangan DO-WHILE (Simulasi): Coba Main Minigame
    print("\n--- 2. Loop DO-WHILE (Minimal Main 1 Kali) ---")
    ronde = 1
    while True:
        print(f"Bermain Minigame Ronde ke-{ronde}...")
        ronde += 1
        if ronde > 3:  # Syarat berhenti
            break

    # 3. NESTED LOOP (Perulangan Bersarang): Render Arena Bintang 2D
    inp_tinggi = input("\nMasukkan tinggi papan bintang (default 4): ").strip()
    tinggi = int(inp_tinggi) if inp_tinggi.isdigit() and int(inp_tinggi) > 0 else 4

    print("\n--- 3. NESTED LOOP (Desain Papan Arena Bintang) ---")
    for baris in range(1, tinggi + 1):           # Outer Loop (Baris)
        for kolom in range(1, baris + 1):        # Inner Loop (Kolom)
            print("⭐ ", end="")
        print()  # Ganti baris


# ============================================================================
# TIPE DATA, OVERFLOW, TYPE CASTING & BITWISE
# Minigame: "Kalkulator Skor & Status Avatar VIP"
# ============================================================================
FLAG_VIP        = 1 << 0  # Bit 0 (0001) = 1
FLAG_DOUBLE_EXP = 1 << 1  # Bit 1 (0010) = 2
FLAG_HARD_MODE  = 1 << 2  # Bit 2 (0100) = 4

def minigame_tipe_data():
    print("\n======================================================")
    print("   TIPE DATA, OVERFLOW, CASTING & BITWISE")
    print("======================================================")
    print("Fitur Status Player & Kalkulator Skor\n")

    inp_skor = input("Masukkan skor pemain (default 95): ").strip()
    skor_pemain = int(inp_skor) if inp_skor.isdigit() else 95

    # 1. Integer Overflow Check (Batas Int32)
    INT32_MAX = 2147483647
    skor_bonus = skor_pemain + 2147483600
    if skor_bonus > INT32_MAX:
        skor_akhir = INT32_MAX
        print(f"1. Warning: Penambahan skor ({skor_bonus}) melebihi Int32_MAX! Dikunci pada: {skor_akhir}")
    else:
        skor_akhir = skor_bonus
        print(f"1. Total Skor setelah bonus: {skor_akhir}")

    # 2. Type Casting (Implisit & Eksplisit)
    jumlah_match = 2
    rata_rata = float(skor_pemain) / jumlah_match  # Explicit int -> float
    print(f"2. Type Casting (Explicit Float): Rata-rata Skor per Match = {rata_rata:.2f}")

    # 3. Operasi Bitwise (Status Avatar Flags)
    status_player = FLAG_VIP | FLAG_DOUBLE_EXP  # Bitwise OR
    is_vip = bool(status_player & FLAG_VIP)      # Bitwise AND
    print(f"3. Bitwise Flags: Status Player = {bin(status_player)} (Status VIP Aktif: {is_vip})")

    # 4. Epsilon Float Precision (Presisi Desimal)
    EPSILON = 1e-7
    val = 0.1 + 0.2
    is_sama = abs(val - 0.3) < EPSILON
    print(f"4. Epsilon Precision Check (|0.1 + 0.2 - 0.3| < 1e-7): {is_sama}")


# ============================================================================
# DYNAMIC MEMORY MANAGEMENT
# Minigame: "Inventory Item Dinamis"
# ============================================================================
def minigame_dynamic_memory():
    print("\n======================================================")
    print("  DYNAMIC MEMORY (STACK VS HEAP)")
    print("======================================================")
    print("Alokasi Loker Inventory Player di Heap Memory\n")

    print("1. Mengalokasikan array/list item baru di Heap Memory...")
    inventory_heap = ["Pedang Kayu", "Tameng Besi", "Ramuan Nyawa"]
    print(f"   Memory Address (ID Heap): {id(inventory_heap)}")
    print(f"   Isi Inventory Player    : {inventory_heap}")

    print("\n2. Menghapus data dan membebaskan memori...")
    del inventory_heap
    print("   Pembebasan Memori (del inventory_heap) berhasil!")


# ============================================================================
# ARRAY 1D, STRING & FORMATTING INPUT/OUTPUT
# Minigame: "Daftar Nama Player & Format Leaderboard"
# ============================================================================
def minigame_array_string():
    print("\n======================================================")
    print("   ARRAY 1D, STRING & FORMATTING I/O")
    print("======================================================")
    print("Tabel Papan Skor Player\n")

    # 1. Array 1D Data Skor & Nama
    nama_player = ["PlayerOne", "ProGamer", "NoobMaster"]
    skor_player = [85, 92, 60]

    # 2. Manipulasi String
    inp_tag = input("Masukkan tag avatar (default 'yurcell_gamer'): ").strip()
    tag_player = inp_tag if inp_tag else "yurcell_gamer"
    print(f"\n1. Manipulasi Tag String (Upper Case): {tag_player.upper()}")

    # 3. Formatting Output (Alignment Rapi)
    print("\n2. Tampilan Tabel Papan Skor :")
    print(f"{'RANK':<6} | {'NAMA AVATAR':<15} | {'SKOR':<8}")
    print("-" * 37)
    for i in range(len(nama_player)):
        print(f"{i+1:<6} | {nama_player[i]:<15} | {skor_player[i]:<8}")


# ============================================================================
# ALGORITMA SEARCHING & SORTING
# Minigame: "Pencarian & Ranking Skor Player"
# ============================================================================
def linear_search(data_list, target):
    """Linear Search sekuensial O(N)"""
    for i in range(len(data_list)):
        if data_list[i]["nama"].lower() == target.lower():
            return i
    return -1

def bubble_sort(data_list):
    """Bubble Sort O(N^2) mengurutkan skor tertinggi ke terendah (Descending)"""
    data = [item.copy() for item in data_list]
    n = len(data)
    for i in range(n - 1):
        swapped = False
        for j in range(0, n - i - 1):
            if data[j]["skor"] < data[j + 1]["skor"]: # Descending
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        if not swapped:
            break
    return data

def selection_sort(data_list):
    """Selection Sort O(N^2) mengurutkan skor terendah ke tertinggi (Ascending)"""
    data = [item.copy() for item in data_list]
    n = len(data)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if data[j]["skor"] < data[min_idx]["skor"]:
                min_idx = j
        data[i], data[min_idx] = data[min_idx], data[i]
    return data

def minigame_search_sort():
    print("\n======================================================")
    print("   SEARCHING & SORTING (LEADERBOARD)")
    print("======================================================")
    print("Cari Avatar & Urutkan Skor Player\n")

    players_data = [
        {"nama": "Alex", "skor": 45},
        {"nama": "Budi", "skor": 90},
        {"nama": "Cici", "skor": 75},
        {"nama": "Deni", "skor": 60}
    ]

    # Linear Search
    target = input("Masukkan nama avatar yang dicari (default 'Cici'): ").strip()
    if not target:
        target = "Cici"

    idx = linear_search(players_data, target)
    if idx != -1:
        print(f"\n1. Linear Search: Avatar '{target}' ditemukan pada Indeks [{idx}] dengan Skor {players_data[idx]['skor']}")
    else:
        print(f"\n1. Linear Search: Avatar '{target}' tidak ditemukan!")

    # Bubble Sort (Pengurutan Skor Tertinggi)
    sorted_desc = bubble_sort(players_data)
    print("\n2. Bubble Sort (Skor Tertinggi -> Terendah):")
    for rank, p in enumerate(sorted_desc, 1):
        print(f"   Rank {rank}: {p['nama']:<10} - {p['skor']} Poin")

    # Selection Sort (Pengurutan Skor Terendah)
    sorted_asc = selection_sort(players_data)
    print("\n3. Selection Sort (Skor Terendah -> Tertinggi):")
    for rank, p in enumerate(sorted_asc, 1):
        print(f"   Rank {rank}: {p['nama']:<10} - {p['skor']} Poin")


# ============================================================================
# FUNGSI, PARAMETER FORMAL/AKTUAL & RETURN VALUE
# Minigame: "Kalkulator EXP & Reward Player"
# ============================================================================
def hitung_exp_player(level, monster_dikalahkan):
    """
    Parameter Formal: level, monster_dikalahkan
    Return Value: total EXP hasil kalkulasi
    """
    exp_base = 50
    return (level * exp_base) + (monster_dikalahkan * 20)

def minigame_fungsi():
    print("\n======================================================")
    print("   FUNGSI, PARAMETER & RETURN VALUE")
    print("======================================================")
    print("Perhitungan Reward EXP Player\n")

    inp_lvl = input("Masukkan Level Player (default 5): ").strip()
    lvl_player = int(inp_lvl) if inp_lvl.isdigit() else 5

    inp_mon = input("Masukkan Jumlah Monster Dikalahkan (default 10): ").strip()
    total_monster = int(inp_mon) if inp_mon.isdigit() else 10

    # Parameter Aktual: lvl_player, total_monster
    print(f"\nParameter Aktual -> Level Player: {lvl_player}, Monster Dikalahkan: {total_monster}")
    exp_hasil = hitung_exp_player(lvl_player, total_monster)
    print(f"  Total Return Value EXP yang didapat: {exp_hasil} EXP")


# ============================================================================
# REKURSI & ARRAY MULTIDIMENSI (MATRIKS 2D)
# Minigame: "Flood Fill Painter & Multiplier Combo"
# ============================================================================
def faktorial_combo(n):
    """Fungsi Rekursif: Base Case & Recursive Step"""
    if n <= 1:
        return 1  # Base Case (Berhenti)
    return n * faktorial_combo(n - 1)  # Recursive Step

ROW, COL = 3, 3

def flood_fill(grid, r, c, warna_baru, warna_lama):
    """Algoritma Rekursif Flood Fill 4-Arah pada Matriks 2D Grid"""
    if r < 0 or r >= ROW or c < 0 or c >= COL:
        return  # Base Case Batas Grid
    if grid[r][c] != warna_lama or grid[r][c] == warna_baru:
        return  # Base Case Warna

    grid[r][c] = warna_baru

    # Pemanggilan Rekursif ke 4 Arah (Bawah, Atas, Kanan, Kiri)
    flood_fill(grid, r + 1, c, warna_baru, warna_lama)
    flood_fill(grid, r - 1, c, warna_baru, warna_lama)
    flood_fill(grid, r, c + 1, warna_baru, warna_lama)
    flood_fill(grid, r, c - 1, warna_baru, warna_lama)

def minigame_rekursi():
    print("\n======================================================")
    print(" 🎮 REKURSI & ARRAY MULTIDIMENSI (MATRIKS 2D)")
    print("======================================================")
    print("Flood Fill Paint & Combo Multiplier Rekursif\n")

    # 1. Rekursi Combo Multiplier
    inp_combo = input("Masukkan tingkat combo (default 4): ").strip()
    combo = int(inp_combo) if inp_combo.isdigit() and 1 <= int(inp_combo) <= 8 else 4
    print(f"1. Rekursi Hitung Multiplier Combo {combo}x! = {faktorial_combo(combo)}")

    # 2. Matriks 2D & Flood Fill Minigame
    print("\n2. Papan Arena Matriks 2D Awal (1 = Cat Merah '#', 0 = Kosong '.'):")
    grid = [
        [1, 1, 0],
        [1, 1, 0],
        [0, 0, 1]
    ]
    for baris in grid:
        print("   " + " ".join("#" if cell == 1 else "." for cell in baris))

    # Pilihan koordinat semprot cat
    try:
        r_in = input("\nMasukkan baris semprot cat (0-2, default 0): ").strip()
        c_in = input("Masukkan kolom semprot cat (0-2, default 0): ").strip()
        r = int(r_in) if r_in.isdigit() and 0 <= int(r_in) < 3 else 0
        c = int(c_in) if c_in.isdigit() and 0 <= int(c_in) < 3 else 0
    except ValueError:
        r, c = 0, 0

    warna_target = grid[r][c]
    if warna_target == 1:
        flood_fill(grid, r, c, 2, 1)
        print(f"\n   Papan Matriks 2D Setelah Cat Disemprotkan di ({r}, {c}) (2 = Cat Biru 'X'):")
        for baris in grid:
            print("   " + " ".join("X" if cell == 2 else ("#" if cell == 1 else ".") for cell in baris))
        print("   🎉 Cat berhasil menyebar secara rekursif!")
    else:
        print(f"\n   Koordinat ({r}, {c}) adalah area kosong (0). Semprot cat dilakukan di (0, 0):")
        flood_fill(grid, 0, 0, 2, 1)
        for baris in grid:
            print("   " + " ".join("X" if cell == 2 else ("#" if cell == 1 else ".") for cell in baris))


# ============================================================================
# MAIN MENU LAUNCHER MINIGAME
# ============================================================================
def main():
    while True:
        print("\n======================================================")
        print("     ROBLOX ARCADE MINIGAME                          ")
        print("======================================================")
        print("1. Battle Loop & Arena Bintang (Looping)")
        print("2. Status Player & Skor (Casting, Bitwise, Overflow)")
        print("3. Loker Inventory Player (Dynamic Memory)")
        print("4. Tabel Skor Avatar Rapi (Array 1D & Formatting)")
        print("5. Cari & Urutkan Skor Player (Search & Sort)")
        print("6. Hitung Reward EXP Player (Fungsi & Parameter)")
        print("7. Flood Fill Paint & Multiplier (Rekursi & Matriks 2D)")
        print("0. Keluar dari Minigame")
        print("------------------------------------------------------")

        try:
            pilihan = input("Pilih Minigame (0-7): ").strip()
        except EOFError:
            pilihan = "0"

        if pilihan == "1":
            minigame_looping()
        elif pilihan == "2":
            minigame_tipe_data()
        elif pilihan == "3":
            minigame_dynamic_memory()
        elif pilihan == "4":
            minigame_array_string()
        elif pilihan == "5":
            minigame_search_sort()
        elif pilihan == "6":
            minigame_fungsi()
        elif pilihan == "7":
            minigame_rekursi()
        elif pilihan == "0":
            print("\nTerima kasih sudah bermain di yurcell minigame!. 👋\n")
            break
        else:
            print("Pilihan tidak valid, pilih angka 0-7 ya!")

        try:
            input("\nTekan ENTER untuk kembali ke menu utama...")
        except EOFError:
            break

if __name__ == "__main__":
    main()