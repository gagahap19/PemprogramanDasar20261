b_km = 50.0
b_mnt = 600
st_isi = 1
st_hjn = 2

nm_plr = []
j_sesi = ["Sesi 1", "Sesi 2", "Sesi 3"]
m_km = []
m_mnt = []
m_st = []

def rapikan(teks):
    kata = teks.strip().split()
    return ' '.join(kata).title()

def ambil_angka(pesan, min_n, maks_n, pakai_koma=False):
    while True:
        teks = input(pesan).strip().replace(',', '.')
        try:
            if pakai_koma:
                angka = float(teks)
            else:
                angka = int(teks)
        except ValueError:
            print('masukkan angka boi')
            continue
        if angka >= min_n and angka <= maks_n:
            return angka
        print('harus antara', min_n, 'sampai', maks_n)

def catat_lari(idx_p=None):
    if len(nm_plr) == 0:
        print('belum ada pelari')
        return
    if idx_p is None:
        for i in range(len(nm_plr)):
            print(str(i + 1) + ". " + nm_plr[i])
        idx_p = ambil_angka('Pilih pelari: ', 1, len(nm_plr)) - 1
    for j in range(len(j_sesi)):
        print(str(j + 1) + '. ' + j_sesi[j])
    idx_s = ambil_angka('Pilih sesi: ', 1, len(j_sesi)) - 1
    km = ambil_angka('Jarak (km): ', 0.1, b_km, True)
    mnt = ambil_angka('Waktu (menit): ', 1, b_mnt, False)
    hjn = input('Hujan? (iy/tid): ').strip().lower()
    st = st_isi
    if hjng := (hjn == 'iy'):
        st = st | st_hjn
    _ = hjng
    cat = round(km, 2)
    m_km[idx_p][idx_s] = cat
    m_mnt[idx_p][idx_s] = mnt
    m_st[idx_p][idx_s] = st
    cat = str(cat) + ' km / ' + str(mnt) + ' mnt'
    print('tersimpan:', nm_plr[idx_p], "-", cat)

def tmb_plr():
    nm = rapikan(input('nama pelari: '))
    if nm == '':
        print('nama kosong, dibatalkan')
        return
    nm_plr.append(nm)
    m_km.append([0.0, 0.0, 0.0])
    m_mnt.append([0, 0, 0])
    m_st.append([0, 0, 0])
    print('pelari '' + nm + '' masuk')
    if input('langsung catat latihan? (iy/tid): ').strip().lower() == 'iy':
        catat_lari(len(nm_plr) - 1)

def tot_rek(r, n):
    if n == 0:
        return 0.0
    return round(tot_rek(r, n - 1) + r[n - 1], 2)

def rekap():
    if len(nm_plr) == 0:
        print('belum ada data')
        return
    for i in range(len(nm_plr)):
        tot = tot_rek(m_km[i], len(j_sesi))
        print('\n' + nm_plr[i] + ' | Total: ' + str(tot) + ' km')
        for j in range(len(j_sesi)):
            if (m_st[i][j] & st_isi) != 0:
                tnd = ' (Hujan)' if (m_st[i][j] & st_hjn) != 0 else ''
                print('  ' + j_sesi[j] + ': ' + str(m_km[i][j]) + ' km, ' + str(m_mnt[i][j]) + ' mnt' + tnd)
            else:
                print('  ' + j_sesi[j] + ': belum ada catatan')

def cari_plr():
    if len(nm_plr) == 0:
        print('belum ada pelari')
        return
    knc = input('cari nama: ').strip().lower()
    for i in range(len(nm_plr)):  # linear search
        if knc in nm_plr[i].lower():
            tot = tot_rek(m_km[i], len(j_sesi))
            print('ketemu:', nm_plr[i], '| total:', tot, 'km')
            return
    print('nggak ketemu')

def urut_jarak():
    if len(nm_plr) == 0:
        print('belum ada data')
        return
    sal_nm = nm_plr[:]
    sal_tot = []
    for i in range(len(nm_plr)):
        sal_tot.append(tot_rek(m_km[i], len(j_sesi)))
    for i in range(len(sal_tot)):
        for j in range(0, len(sal_tot) - i - 1):
            if sal_tot[j] < sal_tot[j + 1]:
                sal_tot[j], sal_tot[j + 1] = sal_tot[j + 1], sal_tot[j]
                sal_nm[j], sal_nm[j + 1] = sal_nm[j + 1], sal_nm[j]
    print('\n Urutan jarak terjauh:')
    for i in range(len(sal_nm)):
        print(str(i + 1) + ". " + sal_nm[i] + " - " + str(sal_tot[i]) + " km")

def urut_nama():
    if len(nm_plr) == 0:
        print('belum ada data')
        return
    sal_nm = nm_plr[:]
    for i in range(len(sal_nm)):
        kcl = i
        for j in range(i + 1, len(sal_nm)):
            if sal_nm[j].lower() < sal_nm[kcl].lower():
                kcl = j
        sal_nm[i], sal_nm[kcl] = sal_nm[kcl], sal_nm[i]
    print('\n Urutan nama A-Z:')
    for i in range(len(sal_nm)):
        print(str(i + 1) + '. ' + sal_nm[i])

def main():
    l = 'menu'
    while l != 'Keluar':
        if l == 'menu':
            print('Sistem Rekap Latihan')
            print('\n 1.Tambah \n 2.Catat \n 3.Rekap \n 4.Cari \n 5.Urut Jarak \n 6.Urut Nama \n 0.Keluar')
            pil = input('Pilih: ').strip()
            if pil == '1':
                tmb_plr()
            elif pil == '2':
                catat_lari()
            elif pil == '3':
                rekap()
            elif pil == '4':
                cari_plr()
            elif pil == '5':
                urut_jarak()
            elif pil == '6':
                urut_nama()
            elif pil == '0':
                l = 'Keluar'
            else:
                print('nggak ada pilihannya')

main()