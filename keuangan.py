from utils import baca_data

FILE_TRANSAKSI = "data/transaksi.csv"
FILE_TABUNGAN = "data/tabungan.csv"
FILE_RIWAYAT_TABUNGAN = "data/riwayat_tabungan.csv"


def hitung_ringkasan_keuangan(id_user):
    semua_transaksi = baca_data(FILE_TRANSAKSI)
    semua_tabungan = baca_data(FILE_TABUNGAN)
    semua_riwayat = baca_data(FILE_RIWAYAT_TABUNGAN)

    pemasukan = 0
    pengeluaran = 0
    jumlah_transaksi = 0

    for t in semua_transaksi:
        if str(t["id_user"]) == str(id_user):
            jumlah_transaksi += 1

            if t["jenis_transaksi"] == "pemasukan":
                pemasukan += int(t["nominal"])
            elif t["jenis_transaksi"] == "pengeluaran":
                pengeluaran += int(t["nominal"])

    tabungan_aktif = sum(
        int(t["terkumpul"]) for t in semua_tabungan if str(t["id_user"]) == str(id_user)
    )

    tabungan_selesai = sum(
        int(t["terkumpul"]) for t in semua_riwayat if str(t["id_user"]) == str(id_user)
    )

    saldo_wallet = pemasukan - pengeluaran - tabungan_aktif - tabungan_selesai

    return {
        "pemasukan": pemasukan,
        "pengeluaran": pengeluaran,
        "tabungan_aktif": tabungan_aktif,
        "tabungan_selesai": tabungan_selesai,
        "jumlah_transaksi": jumlah_transaksi,
        "saldo_wallet": saldo_wallet,
    }
