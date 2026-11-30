def smart_locker():
    # Inisialisasi PIN awal dan status locker (Terkunci / Terbuka)
    saved_pin = "1234"
    is_unlocked = False

    print("=== SELAMAT DATANG DI SISTEM SMART LOCKER ===")

    while True:
        print("\n--- Menu Utama ---")
        print("1. Buka Locker (Unlock)")
        print("2. Kunci Kembali Locker (Lock)")
        print("3. Ubah PIN")
        print("4. Cek Status Locker")
        print("5. Keluar")
        
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            if is_unlocked:
                print("Locker sudah dalam kondisi terbuka.")
            else:
                pin_input = input("Masukkan 4 digit PIN: ")
                if pin_input == saved_pin:
                    is_unlocked = True
                    print(">>> Akses Diterima! Locker berhasil DIBUKA. <<<")
                else:
                    print(">>> PIN Salah! Akses ditolak. <<<")

        elif pilihan == "2":
            if not is_unlocked:
                print("Locker memang sudah terkunci.")
            else:
                is_unlocked = False
                print(">>> Locker berhasil DIKUNCI kembali. <<<")

        elif pilihan == "3":
            if not is_unlocked:
                print("Peringatan: Anda harus membuka locker terlebih dahulu untuk mengubah PIN!")
            else:
                pin_lama = input("Masukkan PIN lama: ")
                if pin_lama == saved_pin:
                    pin_baru = input("Masukkan PIN baru (4 digit angka): ")
                    if len(pin_baru) == 4 and pin_baru.isdigit():
                        saved_pin = pin_baru
                        print(">>> PIN berhasil diubah! <<<")
                    else:
                        print(">>> Gagal: PIN baru harus terdiri dari tepat 4 digit angka. <<<")
                else:
                    print(">>> PIN lama salah! <<<")

        elif pilihan == "4":
            status = "TERBUKA (Unlocked)" if is_unlocked else "TERKUNCI (Locked)"
            print(f"Status Locker saat ini: {status}")
































        elif pilihan == "5":
            print("Terima kasih telah menggunakan Smart Locker. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid. Silakan masukkan angka 1 sampai 5.")

# Menjalankan program
if __name__ == "__main__":
    smart_locker()