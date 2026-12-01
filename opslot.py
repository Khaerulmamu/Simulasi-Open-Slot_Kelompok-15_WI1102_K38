# Program OpenSlotAsrama_v3
# Simulasi papan informasi dan pemesanan open slot (opslot) makanan/minuman
# di asrama. Program berjalan dalam dua tahap:
#   TAHAP 1 - Buka open slot : pengguna (pembuka open slot) memasukkan menu yang
#             akan dibuka beserta jenis, harga, jumlah slot, ongkos kirim, dan
#             estimasi tiba, serta tempat pengambilan pesanan. Data ini mengisi array menu (tidak ditentukan di
#             dalam kode).
#   TAHAP 2 - Pemesanan      : katalog ditampilkan, lalu pemesan memilih menu
#             sesuai flowchart:
#               pilih menu -> jumlah porsi -> nama dan kamar -> hitung total ->
#               kurangi sisa slot -> status penuh -> tagihan dan estimasi tiba ->
#               ada pesanan lain? (diulang selama masih ada slot)
#
# Ongkir patungan per porsi = ongkos kirim total / jumlah slot yang dibuka
# (dibulatkan ke bawah), sehingga makin banyak slot makin murah per porsi.
# Total bayar = (harga satuan + ongkir patungan) * jumlah porsi.

# KAMUS
# N : int                            : banyak menu (diinput di Tahap 1)
# tempat_ambil : string               : tempat pengambilan pesanan
# ongkir_total, jam_tiba, pilihan_jenis : int
# menu, jenis : array [0..N-1] of string
# tempat, estimasi : array [0..N-1] of string
# harga : array [0..N-1] of int      : harga satuan per porsi (Rp)
# ongkir : array [0..N-1] of int     : ongkir patungan per porsi (Rp)
# sisa_slot : array [0..N-1] of int   : sisa slot tiap menu
# status : array [0..N-1] of string  : "tersedia" atau "penuh"
# nomor, kode, m, jumlah, total : int
# nama, kamar : string
# lanjut : bool                      : True jika masih ada pesanan lain

# Definisi dan Realisasi Fungsi slot_ada
def slot_ada(sisa_slot, N):
    # Menghasilkan True jika masih ada menu yang sisa slotnya > 0

    # KAMUS LOKAL
    # i : int
    # found : bool

    # ALGORITMA
    i = 0
    found = False
    while (i < N and found == False):
        if (sisa_slot[i] > 0):
            found = True
        else:
            i = i + 1
    # i = N atau found = True
    return found

# Definisi dan Realisasi Prosedur tampil_katalog
def tampil_katalog(N, menu, jenis, harga, ongkir, sisa_slot, status, estimasi, tempat):
    # Menampilkan semua menu open slot beserta harga, sisa slot, dan statusnya

    # KAMUS LOKAL
    # i : int

    # ALGORITMA
    print("")
    print("KATALOG OPEN SLOT")
    for i in range(0, N):
        print("(" + str(i+1) + ") " + menu[i] + " (" + jenis[i] + ")")
        print("    Harga satuan      : Rp" + str(harga[i]))
        print("    Ongkir patungan   : Rp" + str(ongkir[i]) + " per porsi")
        print("    Sisa slot         : " + str(sisa_slot[i]) + " (" + status[i] + ")")
        print("    Estimasi tiba     : pukul " + estimasi[i] + " di " + tempat[i])
    return

# Definisi dan Realisasi Fungsi cek_menu
def cek_menu(nomor, N, sisa_slot):
    # Memeriksa nomor menu yang dipilih.
    # Menghasilkan 0 jika valid dan belum penuh, 1 jika nomor tidak valid,
    # 2 jika menu valid tetapi slotnya penuh

    # KAMUS LOKAL

    # ALGORITMA
    if (nomor < 1 or nomor > N):
        return 1
    elif (sisa_slot[nomor-1] == 0):
        return 2
    else:
        return 0

# Definisi dan Realisasi Fungsi baca_jumlah
def baca_jumlah(sisa):
    # Membaca jumlah porsi: bilangan bulat positif dan <= sisa slot.
    # Mengulang pembacaan jika tidak memenuhi

    # KAMUS LOKAL
    # j : int

    # ALGORITMA
    while True:
        j = int(input("Jumlah porsi (1 s.d. " + str(sisa) + "): "))
        if (j >= 1 and j <= sisa):
            break
        print("Jumlah pesanan salah! Harus bilangan bulat positif dan tidak melebihi sisa slot.")
    return j

# Definisi dan Realisasi Fungsi baca_teks
def baca_teks(pesan):
    # Membaca teks yang tidak boleh kosong

    # KAMUS LOKAL
    # t : string

    # ALGORITMA
    while True:
        t = input(pesan)
        if (t != ''):
            break
        print("Masukan tidak boleh kosong, coba lagi!")
    return t

# Definisi dan Realisasi Fungsi ya_tidak
def ya_tidak(pesan):
    # Membaca jawaban y/t. Menghasilkan True untuk y dan False untuk t

    # KAMUS LOKAL
    # j : string
    # hasil : bool

    # ALGORITMA
    while True:
        j = input(pesan + " (y/t): ")
        if (j == 'y' or j == 'Y'):
            hasil = True
            break
        elif (j == 't' or j == 'T'):
            hasil = False
            break
        print("Jawab dengan y atau t, coba lagi!")
    return hasil

# Definisi dan Realisasi Fungsi hitung_total
def hitung_total(harga, ongkir, jumlah):
    # Menghasilkan total bayar = (harga satuan + ongkir patungan) * jumlah pesanan

    # KAMUS LOKAL

    # ALGORITMA
    return (harga + ongkir) * jumlah

# Definisi dan Realisasi Prosedur tampil_tagihan
def tampil_tagihan(nama, kamar, namaMenu, jumlah, harga, ongkir, total, estimasi, tempat):
    # Menampilkan tagihan beserta estimasi tiba dan tempat pengambilan

    # KAMUS LOKAL

    # ALGORITMA
    print("")
    print("TAGIHAN")
    print("Pemesan         : " + nama + " (kamar " + kamar + ")")
    print("Pesanan         : " + namaMenu + " x" + str(jumlah))
    print("Harga per porsi : Rp" + str(harga) + " + ongkir patungan Rp" + str(ongkir) + " = Rp" + str(harga + ongkir))
    print("Total bayar     : Rp" + str(total))
    print("Estimasi tiba   : pukul " + estimasi + " di " + tempat)
    return

# Definisi dan Realisasi Fungsi baca_pilihan
def baca_pilihan(pesan, bawah, atas):
    # Membaca bilangan bulat antara bawah dan atas, mengulang jika di luar batas

    # KAMUS LOKAL
    # x : int

    # ALGORITMA
    while True:
        x = int(input(pesan))
        if (x >= bawah and x <= atas):
            break
        print("Masukan harus antara " + str(bawah) + " dan " + str(atas) + ", coba lagi!")
    return x

# Definisi dan Realisasi Fungsi baca_jam
def baca_jam(pesan):
    # Membaca jam dan menit, menghasilkan menit sejak pukul 00:00

    # KAMUS LOKAL
    # jam, mnt : int

    # ALGORITMA
    jam = baca_pilihan(pesan + " - jam (0-23): ", 0, 23)
    mnt = baca_pilihan(pesan + " - menit (0-59): ", 0, 59)
    return jam * 60 + mnt

# Definisi dan Realisasi Fungsi format_jam
def format_jam(menit):
    # Menghasilkan teks jam "JJ:MM" dari menit sejak pukul 00:00

    # KAMUS LOKAL
    # jam, mnt : int
    # hasil : string

    # ALGORITMA
    jam = int(menit / 60)
    mnt = menit % 60
    hasil = ""
    if (jam < 10):
        hasil = "0"
    hasil = hasil + str(jam) + ":"
    if (mnt < 10):
        hasil = hasil + "0"
    hasil = hasil + str(mnt)
    return hasil

# Definisi dan Realisasi Fungsi hitung_ongkir_patungan
def hitung_ongkir_patungan(ongkir_total, slot):
    # Menghasilkan ongkir per porsi jika ongkir total dibagi rata ke semua slot

    # KAMUS LOKAL

    # ALGORITMA
    return int(ongkir_total / slot)

# ALGORITMA PROGRAM UTAMA

# TAHAP 1: BUKA OPEN SLOT (menu diinput pengguna)
print("OPEN SLOT ASRAMA")
print("")
print("TAHAP 1: BUKA OPEN SLOT")
tempat_ambil = baca_teks("Tempat pengambilan pesanan di asrama: ")
N = baca_pilihan("Banyak menu yang akan dibuka (1 s.d. 10): ", 1, 10)

# Siapkan array (satu array per atribut, elemen ke-i milik menu ke-i)
menu = ['' for i in range(N)]
jenis = ['' for i in range(N)]
tempat = ['' for i in range(N)]
estimasi = ['' for i in range(N)]
status = ['' for i in range(N)]
harga = [0 for i in range(N)]
ongkir = [0 for i in range(N)]
sisa_slot = [0 for i in range(N)]

# Isi array dengan data open slot dari masukan pengguna
for i in range(0, N):
    print("")
    print("- Menu ke-" + str(i+1) + " dari " + str(N) + " -")
    menu[i] = baca_teks("Nama menu: ")
    pilihan_jenis = baca_pilihan("Jenis (1 = Makanan, 2 = Minuman): ", 1, 2)
    if (pilihan_jenis == 1):
        jenis[i] = "Makanan"
    else:  # pilihan_jenis = 2
        jenis[i] = "Minuman"
    harga[i] = baca_pilihan("Harga satuan per porsi (Rp): ", 1, 1000000)
    sisa_slot[i] = baca_pilihan("Jumlah slot yang dibuka (2 s.d. 20): ", 2, 20)
    ongkir_total = baca_pilihan("Total ongkos kirim untuk menu ini (Rp): ", 0, 1000000)
    ongkir[i] = hitung_ongkir_patungan(ongkir_total, sisa_slot[i])
    jam_tiba = baca_jam("Estimasi tiba pesanan")
    estimasi[i] = format_jam(jam_tiba)
    tempat[i] = tempat_ambil
    status[i] = "tersedia"
    print("Ongkir patungan Rp" + str(ongkir[i]) + " per porsi -> harga patungan Rp" + str(harga[i] + ongkir[i]) + " per porsi")

# TAHAP 2: PEMESANAN
print("")
print("Open slot berhasil dibuka! Pemesanan dimulai.")
lanjut = True
while (slot_ada(sisa_slot, N) == True and lanjut == True):
    # Tampilkan katalog, input nomor menu, ulangi jika tidak valid atau penuh
    while True:
        tampil_katalog(N, menu, jenis, harga, ongkir, sisa_slot, status, estimasi, tempat)
        nomor = int(input("Nomor menu yang dipesan: "))
        kode = cek_menu(nomor, N, sisa_slot)
        if (kode == 0):
            break
        elif (kode == 1):
            print("Nomor menu salah! Pilih nomor yang ada di katalog.")
        else:  # kode = 2
            print("Maaf, slot menu tersebut sudah penuh! Pilih menu lain.")
    m = nomor - 1

    # Input jumlah porsi (bilangan bulat positif dan <= sisa slot)
    jumlah = baca_jumlah(sisa_slot[m])

    # Input nama dan nomor kamar
    nama = baca_teks("Nama pemesan: ")
    kamar = baca_teks("Nomor kamar: ")

    # Hitung total bayar dan kurangi sisa slot
    total = hitung_total(harga[m], ongkir[m], jumlah)
    sisa_slot[m] = sisa_slot[m] - jumlah

    # Jika sisa slot = 0, status menjadi penuh
    if (sisa_slot[m] == 0):
        status[m] = "penuh"

    # Tampilkan tagihan dan estimasi tiba
    tampil_tagihan(nama, kamar, menu[m], jumlah, harga[m], ongkir[m], total, estimasi[m], tempat[m])
    print("Sisa slot " + menu[m] + ": " + str(sisa_slot[m]) + " (" + status[m] + ")")

    # Apakah ada pesanan lain?
    print("")
    if (slot_ada(sisa_slot, N) == True):
        lanjut = ya_tidak("Ada pesanan lain?")
# Semua slot penuh atau tidak ada pesanan lain

if (slot_ada(sisa_slot, N) == False):
    print("")
    print("Semua open slot sudah penuh.")
print("Terima kasih!")