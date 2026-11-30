#pengelolaan nilai murid

#materi 9 : tipe data dan konversi
nama = []
nilai =[]
data_kelas = []

#materi 14 : fungsi parameter
def tambah_data(nama,nilai):
    data_kelas.append([nama,nilai])
    print("data nilai berhasil ditambah")

def tampil_data():
    print("\n=== data murid ===")
    if len(data_kelas)==0:
        print("data kososng")
    else:
        for i, data in enumerate(data_kelas):
            print(i+1, data[0], "-", data[1])

#materi 13 algoritma pencarian
def cari_data():
    cari = input("masukan nama yang dicari ").lower()
    ditemukan = False

    for data in data_kelas:
        if data[0].lower()== cari:
            print("data ditemukan:", data)
            ditemukan = True

    if not ditemukan:
        print("data tidak ditemukan")

#materi 13 algoritma pengurutan
def urut_data():
    data_kelas.sort(key=lambda x: x[1], reverse=True)
    print("data berhasil diurutkan sesuai nilai")

#materi 14 return value
def hitung_rata():
    if len(data_kelas)==0:
        return 0
    total = sum(data[1] for data in data_kelas)
    return total/len(data_kelas)

#materi 15 fungsi rekursif
def hitung_jumlah(n):
    if n == 0:
        return 0
    return 1 + hitung_jumlah(n-1)

#materi 15 array multidimensi
def tampil_matriks():
    matriks = [
        [80,85,90],
        [75,80,85],
        [90,95,80]
    ]
    print("\n=== bentuk matriks ===")
    for baris in matriks :
        print(baris)

#materi 11 Variabel Dinamis dan Control Flow
# Python menggunakan if, while, dan break sebagai
# pengatur alur program, bukan goto langsung.

#materi 12 string dan fungsi io
def menu():
    while True:
        print("\n=== menu utama ====")
        print("1. tambah data")
        print("2. tampilkan data")
        print("3. cari data ")
        print("4. urutkan nilai")
        print("5. hitung rata rata")
        print("6. hitung jumlah data")
        print("7. tampilkan matriks")
        print("8. keluar")
#materi 9 conditional dan konversi 
        pilih = input("pilih menu ")
        if pilih == "1":
            nama_murid = input("masukan nama : ")
            
            try:
                nilai_murid = int(input("masukkan nilai : "))
                if 0 <= nilai_murid <=100:
                    tambah_data(nama_murid, nilai_murid)
                else:
                    print("nilai harus 0 - 100")
            except ValueError:
                print("input harus berupa angka")

        elif pilih == "2":
            tampil_data()

        elif pilih == "3":
            cari_data()

        elif pilih == "4":
            urut_data()
            tampil_data()

        elif pilih == "5":
            print("rata rata:", hitung_rata())

        elif pilih == "6":
            print("jumlah data :", hitung_jumlah(len(data_kelas)))

        elif pilih == "7":
            tampil_matriks()

        elif pilih == "8":
            print("program selesai")
            break

        else:
            print("pilihan tidak ada")

menu()

        
