from utils import baca_data

FILE_TRANSAKSI = "data/transaksi.csv"
FILE_KATEGORI = "data/kategori.csv"


def format_rupiah(angka):
    return f"Rp {int(angka):,}".replace(",", ".")


def cari_nama_kategori(id_kategori, id_user):
    semua = baca_data(FILE_KATEGORI)

    for k in semua:
        if int(k["id_kategori"]) == int(id_kategori) and int(k["id_user"]) == int(
            id_user
        ):
            return k["nama_kategori"]

    return "-"


def tampilkan_riwayat(user, filter_jenis=None):
    user_id = int(user["id_user"])
    semua_transaksi = baca_data(FILE_TRANSAKSI)

    # Mengambil transaksi milik pengguna
    transaksi_user = [t for t in semua_transaksi if int(t["id_user"]) == user_id]

    # Menghitung total pemasukan dan pengeluaran
    total_pemasukan = 0
    total_pengeluaran = 0

    for t in transaksi_user:
        nominal = int(t["nominal"])

        if t["jenis_transaksi"] == "pemasukan":
            total_pemasukan += nominal
        elif t["jenis_transaksi"] == "pengeluaran":
            total_pengeluaran += nominal

    saldo_akhir = total_pemasukan - total_pengeluaran

    # Memfilter transaksi yang ingin ditampilkan
    transaksi_tampil = [
        t
        for t in transaksi_user
        if filter_jenis is None or t["jenis_transaksi"] == filter_jenis
    ]

    judul = (
        "SEMUA RIWAYAT TRANSAKSI"
        if not filter_jenis
        else f"RIWAYAT {filter_jenis.upper()}"
    )

    print(f"\n=== {judul} ===")

    if not transaksi_tampil:
        print("Belum ada data transaksi.")
    else:
        for t in transaksi_tampil:
            nominal = int(t["nominal"])
            nama_kat = cari_nama_kategori(t["id_kategori"], user_id)

            print(
                f"[{t['tanggal_transaksi']}] "
                f"{t['jenis_transaksi'].capitalize()} | "
                f"Kategori: {nama_kat} | "
                f"{format_rupiah(nominal)} | "
                f"Ket: {t['keterangan']}"
            )

    print("-" * 50)
    print(f"Total Pemasukan   : {format_rupiah(total_pemasukan)}")
    print(f"Total Pengeluaran : {format_rupiah(total_pengeluaran)}")
    print(f"Saldo Akhir       : {format_rupiah(saldo_akhir)}")
