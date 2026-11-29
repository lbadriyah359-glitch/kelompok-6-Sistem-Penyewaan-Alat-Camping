# =============================================
#          CAMPING ADVENTURE
#      SISTEM PENYEWAAN ALAT CAMPING
# =============================================

# ---------- DATA ALAT CAMPING ----------
alat_camping = {
    1: {"nama": "Tenda Dome 2 Orang", "kategori": "Tenda", "harga": 40000, "stok": 6},
    2: {"nama": "Tenda Dome 4 Orang", "kategori": "Tenda", "harga": 60000, "stok": 5},
    3: {"nama": "Tenda Dome 6 Orang", "kategori": "Tenda", "harga": 85000, "stok": 3},
    4: {"nama": "Sleeping Bag", "kategori": "Perlengkapan Tidur", "harga": 15000, "stok": 15},
    5: {"nama": "Matras", "kategori": "Perlengkapan Tidur", "harga": 10000, "stok": 20},
    6: {"nama": "Kompor Portable", "kategori": "Peralatan Masak", "harga": 25000, "stok": 8},
    7: {"nama": "Kompor Tungku", "kategori": "Peralatan Masak", "harga": 20000, "stok": 5},
    8: {"nama": "Nesting (Panci Lipat)", "kategori": "Peralatan Masak", "harga": 15000, "stok": 8},
    9: {"nama": "Carrier 10 Liter", "kategori": "Tas & Carrier", "harga": 15000, "stok": 10},
    10: {"nama": "Carrier 20 Liter", "kategori": "Tas & Carrier", "harga": 20000, "stok": 8},
    11: {"nama": "Carrier 30 Liter", "kategori": "Tas & Carrier", "harga": 25000, "stok": 6},
    12: {"nama": "Karabiner", "kategori": "Perlengkapan Pendukung", "harga": 5000, "stok": 30},
    13: {"nama": "Headlamp", "kategori": "Perlengkapan Pendukung", "harga": 10000, "stok": 12},
    14: {"nama": "Tali Webbing 10 m", "kategori": "Perlengkapan Pendukung", "harga": 8000, "stok": 10}
}

# ---------- DATA TRANSAKSI ----------
data_penyewaan = []

DENDA_PER_HARI = 10000
pendapatan_sewa = 0
pendapatan_denda = 0


# =============================================
#             FUNGSI BANTUAN
# =============================================

def garis():
    print("=" * 55)


def input_angka(pesan):
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("Input harus berupa angka!")


def tunggu_kembali():
    while input("\nKetik 0 untuk kembali: ") != "0":
        print("Ketik 0 untuk kembali ke menu.")


# Mengambil kategori secara otomatis
def daftar_kategori():
    hasil = []

    for data in alat_camping.values():
        if data["kategori"] not in hasil:
            hasil.append(data["kategori"])

    return hasil


# Memilih kategori
def pilih_kategori():
    kategori = daftar_kategori()

    if len(kategori) == 0:
        print("Belum ada kategori atau alat!")
        return None

    print("\nPILIH KATEGORI")
    garis()

    for i, nama in enumerate(kategori, 1):
        print(f"{i}. {nama}")

    print("0. Kembali")
    garis()

    while True:
        pilih = input_angka("Pilih kategori: ")

        if pilih == 0:
            return None

        if 1 <= pilih <= len(kategori):
            return kategori[pilih - 1]

        print("Kategori tidak ditemukan!")


# Menampilkan daftar alat
def tampilkan_alat(kategori=None):
    print("\nDAFTAR ALAT CAMPING")
    garis()

    if len(alat_camping) == 0:
        print("Belum ada alat camping!")
        garis()
        return

    for kat in daftar_kategori():

        if kategori is not None and kat != kategori:
            continue

        print(f"\n[{kat}]")

        for kode, data in alat_camping.items():
            if data["kategori"] == kat:
                print(
                    f"{kode}. {data['nama']} | "
                    f"Rp{data['harga']}/hari | "
                    f"Stok: {data['stok']}"
                )

    garis()


# Memeriksa alat yang masih disewa
def sedang_disewa(kode):
    for t in data_penyewaan:
        if t["kode"] == kode and t["status"] == "Disewa":
            return True

    return False


# Menyusun ulang kode alat supaya selalu urut 1, 2, 3, ...
def susun_ulang_kode():
    urutan_kategori = daftar_kategori()

    # Urutkan per kategori dulu, baru per kode lama
    kode_lama = sorted(
        alat_camping.keys(),
        key=lambda k: (urutan_kategori.index(alat_camping[k]["kategori"]), k)
    )

    # Peta: kode lama -> kode baru
    peta = {}
    for kode_baru, lama in enumerate(kode_lama, 1):
        peta[lama] = kode_baru

    # Bangun ulang data alat dengan kode baru
    data_baru = {}
    for lama in kode_lama:
        data_baru[peta[lama]] = alat_camping[lama]

    alat_camping.clear()
    alat_camping.update(data_baru)

    # Update kode di riwayat transaksi agar tidak salah alat
    for t in data_penyewaan:
        if t["kode"] in peta:
            t["kode"] = peta[t["kode"]]
        else:
            t["kode"] = None   # alat sudah dihapus


# Pembayaran
def terima_pembayaran(total):
    while True:
        bayar = input_angka("Uang pembayaran (0 = batal): Rp")

        if bayar == 0:
            print("Pembayaran dibatalkan!")
            return None

        if bayar < total:
            print("Uang pembayaran kurang!")
            print("Silakan masukkan uang kembali.")
            continue

        return bayar


# =============================================
#             MENU 1: DAFTAR ALAT
# =============================================

def menu_daftar_alat():
    tampilkan_alat()
    tunggu_kembali()


# =============================================
#             MENU 2: PENYEWAAN
# =============================================

def sewa_alat():
    global pendapatan_sewa

    kategori = pilih_kategori()

    if kategori is None:
        return

    tampilkan_alat(kategori)

    while True:
        kode = input_angka("Pilih kode alat (0 = kembali): ")

        if kode == 0:
            return

        if kode in alat_camping and alat_camping[kode]["kategori"] == kategori:
            break

        print("Kode alat tidak ada di kategori ini!")

    alat = alat_camping[kode]

    if alat["stok"] == 0:
        print("Maaf, stok", alat["nama"], "sedang habis!")
        return

    nama_penyewa = input("Nama penyewa: ")

    # Meminta jumlah sampai stok mencukupi
    while True:
        jumlah = input_angka("Jumlah alat yang disewa: ")

        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
            continue

        if jumlah > alat["stok"]:
            print("\nSTOK TIDAK CUKUP!")
            print("Stok tersedia:", alat["stok"])
            print("Silakan masukkan jumlah lagi.")
            continue

        break

    while True:
        lama_sewa = input_angka("Lama sewa (hari): ")

        if lama_sewa > 0:
            break

        print("Lama sewa harus lebih dari 0!")

    total = alat["harga"] * jumlah * lama_sewa

    # Menampilkan struk
    print("\nSTRUK PENYEWAAN")
    garis()
    print("Nama penyewa   :", nama_penyewa)
    print("Kategori       :", kategori)
    print("Nama alat      :", alat["nama"])
    print("Jumlah         :", jumlah)
    print("Lama sewa      :", lama_sewa, "hari")
    print("Harga per hari : Rp", alat["harga"])
    print("Total bayar    : Rp", total)
    print("Denda telat    : Rp", DENDA_PER_HARI, "/alat/hari")
    garis()

    bayar = terima_pembayaran(total)

    if bayar is None:
        return

    # Mengurangi stok setelah pembayaran berhasil
    alat["stok"] -= jumlah
    pendapatan_sewa += total

    # Menyimpan transaksi
    data_penyewaan.append({
        "penyewa": nama_penyewa,
        "kode": kode,
        "nama": alat["nama"],
        "jumlah": jumlah,
        "lama": lama_sewa,
        "total": total,
        "denda": 0,
        "status": "Disewa"
    })

    print("Kembalian: Rp", bayar - total)
    print("Penyewaan berhasil!")


# =============================================
#          MENU 3: PENGEMBALIAN
# =============================================

def pengembalian_alat():
    global pendapatan_denda

    belum_kembali = [
        t for t in data_penyewaan
        if t["status"] == "Disewa"
    ]

    if len(belum_kembali) == 0:
        print("Tidak ada alat yang sedang disewa!")
        return

    print("\nALAT YANG SEDANG DISEWA")
    garis()

    for nomor, t in enumerate(data_penyewaan, 1):
        if t["status"] == "Disewa":
            print(
                f"{nomor}. {t['penyewa']} - "
                f"{t['nama']} x{t['jumlah']} "
                f"({t['lama']} hari)"
            )

    garis()

    while True:
        nomor = input_angka("Pilih nomor transaksi (0 = kembali): ")

        if nomor == 0:
            return

        if (
            1 <= nomor <= len(data_penyewaan)
            and data_penyewaan[nomor - 1]["status"] == "Disewa"
        ):
            break

        print("Nomor tidak valid atau sudah dikembalikan!")

    t = data_penyewaan[nomor - 1]

    while True:
        hari_pakai = input_angka("Alat dipakai berapa hari? ")

        if hari_pakai > 0:
            break

        print("Jumlah hari harus lebih dari 0!")

    telat = hari_pakai - t["lama"]

    if telat > 0:
        denda = telat * DENDA_PER_HARI * t["jumlah"]

        print("\nTERLAMBAT", telat, "HARI!")
        print("Denda: Rp", denda)

        bayar = terima_pembayaran(denda)

        if bayar is None:
            print("Pengembalian dibatalkan!")
            return

        print("Kembalian: Rp", bayar - denda)

        t["denda"] = denda
        pendapatan_denda += denda

    else:
        print("Dikembalikan tepat waktu, tidak ada denda!")

    # Mengembalikan stok alat
    if t["kode"] in alat_camping:
        alat_camping[t["kode"]]["stok"] += t["jumlah"]

    t["status"] = "Dikembalikan"

    print("Alat berhasil dikembalikan!")


# =============================================
#           MENU 4: RIWAYAT PENYEWAAN
# =============================================

def lihat_transaksi():
    print("\nRIWAYAT PENYEWAAN")
    garis()

    if len(data_penyewaan) == 0:
        print("Belum ada transaksi!")

    for nomor, t in enumerate(data_penyewaan, 1):
        print("\nTransaksi ke-", nomor)
        print("Nama       :", t["penyewa"])
        print("Alat       :", t["nama"])
        print("Jumlah     :", t["jumlah"])
        print("Lama sewa  :", t["lama"], "hari")
        print("Total      : Rp", t["total"])

        if t["denda"] > 0:
            print("Denda      : Rp", t["denda"])

        print("Status     :", t["status"])

    garis()
    tunggu_kembali()


# =============================================
#           MENU 5: LAPORAN PENDAPATAN
# =============================================

def laporan_pendapatan():
    disewa = len([
        t for t in data_penyewaan
        if t["status"] == "Disewa"
    ])

    print("\nLAPORAN PENDAPATAN")
    garis()

    print("Jumlah transaksi  :", len(data_penyewaan))
    print("Masih disewa      :", disewa)
    print("Pendapatan sewa   : Rp", pendapatan_sewa)
    print("Pendapatan denda  : Rp", pendapatan_denda)
    print("TOTAL PENDAPATAN  : Rp", pendapatan_sewa + pendapatan_denda)

    garis()
    tunggu_kembali()


# =============================================
#           MENU 6: TAMBAH ALAT
# =============================================

def tambah_alat():
    kategori = daftar_kategori()

    print("\nPILIH KATEGORI ALAT BARU")
    garis()

    for i, nama in enumerate(kategori, 1):
        print(f"{i}. {nama}")

    print(f"{len(kategori) + 1}. + Kategori baru")
    print("0. Kembali")

    pilih = input_angka("Pilih: ")

    if pilih == 0:
        return

    if 1 <= pilih <= len(kategori):
        kat = kategori[pilih - 1]

    elif pilih == len(kategori) + 1:
        kat = input("Nama kategori baru: ").strip()

        if kat == "":
            print("Nama kategori tidak boleh kosong!")
            return

    else:
        print("Pilihan tidak tersedia!")
        return

    nama = input("Nama alat: ").strip()
    harga = input_angka("Harga sewa per hari: ")
    stok = input_angka("Jumlah stok: ")

    if nama == "" or harga <= 0 or stok <= 0:
        print("Nama wajib diisi, harga dan stok harus lebih dari 0!")
        return

    kode = max(alat_camping.keys()) + 1 if alat_camping else 1

    alat_baru = {
        "nama": nama,
        "kategori": kat,
        "harga": harga,
        "stok": stok
    }

    alat_camping[kode] = alat_baru

    susun_ulang_kode()              # nomor alat dirapikan lagi

    # Cari nomor baru milik alat yang barusan ditambahkan
    for k, data in alat_camping.items():
        if data is alat_baru:
            kode = k

    print("Alat berhasil ditambahkan!")
    print("Kode alat:", kode)


# =============================================
#           MENU 7: UPDATE STOK
# =============================================

def update_stok():
    tampilkan_alat()

    kode = input_angka("Kode alat yang mau di-update (0 = kembali): ")

    if kode == 0:
        return

    if kode not in alat_camping:
        print("Kode alat tidak ditemukan!")
        return

    print("Stok sekarang:", alat_camping[kode]["stok"])

    stok_baru = input_angka("Stok baru: ")

    if stok_baru < 0:
        print("Stok tidak boleh minus!")
        return

    alat_camping[kode]["stok"] = stok_baru

    print("Stok berhasil di-update!")


# =============================================
#           MENU 8: HAPUS ALAT
# =============================================

def hapus_alat():
    tampilkan_alat()

    kode = input_angka("Kode alat yang mau dihapus (0 = kembali): ")

    if kode == 0:
        return

    if kode not in alat_camping:
        print("Kode alat tidak ditemukan!")
        return

    if sedang_disewa(kode):
        print("Tidak bisa dihapus, alat ini masih disewa!")
        return

    yakin = input(
        f"Yakin hapus {alat_camping[kode]['nama']}? (y/n): "
    )

    if yakin.lower() == "y":
        del alat_camping[kode]
        susun_ulang_kode()          # nomor alat dirapikan lagi
        print("Alat berhasil dihapus!")

    else:
        print("Batal menghapus.")


# =============================================
#           MENU 9: HAPUS KATEGORI
# =============================================

def hapus_kategori():
    kat = pilih_kategori()

    if kat is None:
        return

    kode_di_kategori = [
        k for k, d in alat_camping.items()
        if d["kategori"] == kat
    ]

    for kode in kode_di_kategori:
        if sedang_disewa(kode):
            print("Tidak bisa dihapus!")
            print("Ada alat di kategori ini yang masih disewa.")
            return

    print(
        f"Kategori '{kat}' berisi "
        f"{len(kode_di_kategori)} alat."
    )

    print("Semua alat dalam kategori ini akan ikut terhapus.")

    yakin = input("Yakin hapus kategori? (y/n): ")

    if yakin.lower() == "y":

        for kode in kode_di_kategori:
            del alat_camping[kode]

        susun_ulang_kode()          # nomor alat dirapikan lagi

        print("Kategori berhasil dihapus!")

        print("\nDAFTAR KATEGORI TERBARU")
        garis()

        # Nomor kategori otomatis dimulai kembali dari 1
        for nomor, nama in enumerate(daftar_kategori(), 1):
            print(f"{nomor}. {nama}")

        garis()

    else:
        print("Batal menghapus kategori.")


# =============================================
#           MENU KELOLA ALAT
# =============================================

def kelola_alat():
    while True:
        print("\nKELOLA ALAT")
        garis()

        print("1. Tambah Alat")
        print("2. Update Stok")
        print("3. Hapus Alat")
        print("4. Hapus Kategori")
        print("0. Kembali")

        garis()

        pilih = input_angka("Pilih menu: ")

        if pilih == 1:
            tambah_alat()

        elif pilih == 2:
            update_stok()

        elif pilih == 3:
            hapus_alat()

        elif pilih == 4:
            hapus_kategori()

        elif pilih == 0:
            return

        else:
            print("Pilihan menu tidak tersedia!")


# =============================================
#               MENU UTAMA
# =============================================

while True:
    print("\n")
    garis()

    print("              CAMPING ADVENTURE")
    print("        SISTEM PENYEWAAN ALAT CAMPING")

    garis()

    print("1. Daftar Alat Camping")
    print("2. Penyewaan Alat")
    print("3. Pengembalian Alat")
    print("4. Riwayat Penyewaan")
    print("5. Laporan Pendapatan")
    print("6. Kelola Alat")
    print("0. Keluar")

    garis()

    pilihan = input_angka("Pilih menu: ")

    if pilihan == 1:
        menu_daftar_alat()

    elif pilihan == 2:
        sewa_alat()

    elif pilihan == 3:
        pengembalian_alat()

    elif pilihan == 4:
        lihat_transaksi()

    elif pilihan == 5:
        laporan_pendapatan()

    elif pilihan == 6:
        kelola_alat()

    elif pilihan == 0:
        print("Terima kasih telah menggunakan program!")
        break

    else:
        print("Pilihan menu tidak tersedia!")