from datetime import datetime
from utils import baca_data, simpan_data
from keuangan import hitung_ringkasan_keuangan

FILE_TRANSAKSI = "data/transaksi.csv"
FILE_KATEGORI = "data/kategori.csv"

FIELDNAMES_TRANSAKSI = [
    "id_transaksi",
    "id_user",
    "id_kategori",
    "jenis_transaksi",
    "nominal",
    "keterangan",
    "tanggal_transaksi",
]


def hitung_saldo_user(id_user):
    ringkasan = hitung_ringkasan_keuangan(id_user)
    return ringkasan["saldo_wallet"]


def tambah_transaksi(id_user, jenis_transaksi):
    print("\n" + "=" * 45)
    print(f"       TAMBAH {jenis_transaksi.upper()}")
    print("=" * 45)

    print(f"Menu ini digunakan untuk mencatat {jenis_transaksi}.")
    print("Masukkan nominal dalam angka tanpa titik atau koma.")
    print("Contoh: 50000 untuk Rp50.000.\n")

    while True:
        try:
            nominal_input = input("Masukkan nominal uang: ").strip()

            if not nominal_input:
                print("Nominal tidak boleh kosong!")
                continue

            nominal = int(nominal_input)

            if nominal <= 0:
                print("Nominal harus lebih dari 0!")
                continue

            break

        except ValueError:
            print("Input tidak valid! Masukkan angka saja.")

    # Memeriksa saldo sebelum pengeluaran
    if jenis_transaksi == "pengeluaran":
        saldo_sekarang = hitung_saldo_user(id_user)

        print(f"\nSaldo saat ini: Rp {saldo_sekarang:,}")

        if nominal > saldo_sekarang:
            print("Saldo tidak mencukupi!")
            print("Transaksi pengeluaran tidak dapat dilanjutkan.")
            return

    # Mengambil kategori milik pengguna
    kategori_data = baca_data(FILE_KATEGORI)

    kategori_user = [
        k
        for k in kategori_data
        if str(k["id_user"]) == str(id_user)
        and k["jenis_kategori"].lower() == jenis_transaksi.lower()
    ]

    if not kategori_user:
        print(f"\nKategori {jenis_transaksi} belum tersedia!")
        print("Silakan buat kategori terlebih dahulu melalui menu Kelola Kategori.")
        return

    print("\nPilih kategori transaksi:")
    print("Pilih nomor sesuai kategori yang ingin digunakan.\n")

    for i, k in enumerate(kategori_user, 1):
        print(f"{i}. {k['nama_kategori']}")

    while True:
        try:
            pilih_input = input("\nPilih nomor kategori: ").strip()

            if not pilih_input:
                print("Pilihan kategori tidak boleh kosong!")
                continue

            pilih_kat = int(pilih_input)

            if 1 <= pilih_kat <= len(kategori_user):
                kategori_dipilih = kategori_user[pilih_kat - 1]
                break

            print("Nomor kategori tidak tersedia!")

        except ValueError:
            print("Input harus berupa angka!")

    print("\nMasukkan keterangan transaksi.")
    print("Contoh: Gaji bulanan, makan siang, atau membeli buku.")

    keterangan = input("Keterangan: ").strip()

    if not keterangan:
        keterangan = "-"

    tanggal_sekarang = datetime.now().strftime("%Y-%m-%d")

    daftar_transaksi = baca_data(FILE_TRANSAKSI)

    if len(daftar_transaksi) == 0:
        id_transaksi = 1
    else:
        id_transaksi = max(int(t["id_transaksi"]) for t in daftar_transaksi) + 1

    transaksi_baru = {
        "id_transaksi": id_transaksi,
        "id_user": id_user,
        "id_kategori": kategori_dipilih["id_kategori"],
        "jenis_transaksi": jenis_transaksi,
        "nominal": nominal,
        "keterangan": keterangan,
        "tanggal_transaksi": tanggal_sekarang,
    }

    daftar_transaksi.append(transaksi_baru)

    simpan_data(FILE_TRANSAKSI, daftar_transaksi, FIELDNAMES_TRANSAKSI)

    print("\n" + "=" * 45)
    print(f"Berhasil mencatat {jenis_transaksi} baru!")
    print(f"Nominal    : Rp {nominal:,}")
    print(f"Kategori   : {kategori_dipilih['nama_kategori']}")
    print(f"Keterangan : {keterangan}")
    print(f"Tanggal    : {tanggal_sekarang}")
    print("=" * 45)


def menu_transaksi(id_user):
    while True:
        print("\n" + "=" * 45)
        print("               MENU TRANSAKSI")
        print("=" * 45)
        print("Menu ini digunakan untuk mencatat seluruh")
        print("pemasukan dan pengeluaran keuangan.")
        print("\n1. Tambah Pemasukan Uang")
        print("   Mencatat uang yang diterima.\n")
        print("2. Tambah Pengeluaran Uang")
        print("   Mencatat uang yang digunakan.\n")
        print("3. Kembali")
        print("   Kembali ke menu utama.")

        pilihan = input("\nSilakan pilih (1-3): ").strip()

        if pilihan == "1":
            tambah_transaksi(id_user, "pemasukan")

        elif pilihan == "2":
            tambah_transaksi(id_user, "pengeluaran")

        elif pilihan == "3":
            print("\nKembali ke menu utama.")
            break

        else:
            print("\nPilihan tidak valid! Silakan pilih 1, 2, atau 3.")
