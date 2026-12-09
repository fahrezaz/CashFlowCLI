from utils import baca_data, simpan_data
from keuangan import hitung_ringkasan_keuangan

FILE_WALLET = "data/wallet.csv"

FIELDNAMES_WALLET = [
    "id_wallet",
    "id_user",
    "nama_wallet",
    "saldo",
]


def buat_id_wallet_baru(data_wallet):
    if not data_wallet:
        return 1

    return max(int(w["id_wallet"]) for w in data_wallet) + 1


def format_rupiah(angka):
    return f"Rp {int(angka):,}".replace(",", ".")


def kelola_wallet(user):
    user_id = int(user["id_user"])

    ringkasan = hitung_ringkasan_keuangan(user_id)

    semua_wallet = baca_data(FILE_WALLET)

    pemasukan = ringkasan["pemasukan"]
    pengeluaran = ringkasan["pengeluaran"]
    tabungan_aktif = ringkasan["tabungan_aktif"]
    tabungan_selesai = ringkasan["tabungan_selesai"]
    saldo = ringkasan["saldo_wallet"]

    print("\n" + "=" * 50)
    print("               WALLET / SALDO UTAMA")
    print("=" * 50)
    print("Wallet menampilkan uang yang masih tersedia.")
    print("Uang yang sudah dialokasikan ke tabungan")
    print("tidak dihitung sebagai saldo yang tersedia.")

    wallet_ditemukan = False

    for w in semua_wallet:
        if int(w["id_user"]) == user_id:
            w["saldo"] = saldo
            wallet_ditemukan = True
            break

    if not wallet_ditemukan:
        semua_wallet.append(
            {
                "id_wallet": buat_id_wallet_baru(semua_wallet),
                "id_user": user_id,
                "nama_wallet": "Saldo Utama",
                "saldo": saldo,
            }
        )

    simpan_data(FILE_WALLET, semua_wallet, FIELDNAMES_WALLET)

    print("\n" + "-" * 50)
    print("             RINGKASAN KEUANGAN")
    print("-" * 50)

    print(f"Total Pemasukan       : {format_rupiah(pemasukan)}")
    print(f"Total Pengeluaran     : {format_rupiah(pengeluaran)}")
    print("-" * 50)
    print(f"Tabungan Aktif        : {format_rupiah(tabungan_aktif)}")
    print(f"Tabungan Selesai      : {format_rupiah(tabungan_selesai)}")
    print("-" * 50)
    print(f"Saldo Wallet Tersedia : {format_rupiah(saldo)}")
    print("=" * 50)

    if ringkasan["jumlah_transaksi"] == 0:
        print("\nBelum ada transaksi pemasukan atau pengeluaran.")

    if tabungan_aktif > 0:
        print("\nKeterangan:")
        print("Sebagian uang kamu sedang dialokasikan ke tabungan.")

    if tabungan_selesai > 0:
        print("Ada uang yang sudah digunakan untuk target tabungan selesai.")