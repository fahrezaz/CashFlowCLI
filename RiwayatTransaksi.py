from utils import baca_data

FILE_TRANSAKSI = "data/transaksi.csv"
FILE_KATEGORI = "data/kategori.csv"


def format_rupiah(angka):
    return f"Rp {int(angka):,}".replace(",", ".")


def cari_nama_kategori(id_kategori):
    semua = baca_data(FILE_KATEGORI)
    for k in semua:
        if int(k["id_kategori"]) == int(id_kategori):
            return k["nama_kategori"]
    return "-"


def tampilkan_riwayat(user, filter_jenis=None):
    user_id = int(user["id_user"])
    semua_transaksi = baca_data(FILE_TRANSAKSI)

    transaksi_user = [
        t for t in semua_transaksi
        if int(t["id_user"]) == user_id
        and (filter_jenis is None or t["jenis_transaksi"] == filter_jenis)
    ]

    judul = "SEMUA RIWAYAT TRANSAKSI" if not filter_jenis else f"RIWAYAT {filter_jenis.upper()}"
    print(f"\n=== {judul} ===")

    if not transaksi_user:
        print("Belum ada data transaksi.")
        return

    total = 0
    for t in transaksi_user:
        nominal = int(t["nominal"])
        total += nominal
        nama_kat = cari_nama_kategori(t["id_kategori"])

        print(
            f"[{t['tanggal_transaksi']}] "
            f"{t['jenis_transaksi'].capitalize()} | "
            f"Kategori: {nama_kat} | "
            f"{format_rupiah(nominal)} | "
            f"Ket: {t['keterangan']}"
        )

    print("-" * 50)
    print(f"Total Nominal: {format_rupiah(total)}")