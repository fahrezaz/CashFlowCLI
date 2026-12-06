from utils import baca_data, simpan_data

FILE_TRANSAKSI = "data/transaksi.csv"
FILE_WALLET = "data/wallet.csv"

FIELDNAMES_WALLET = [
    "id_wallet",
    "id_user",
    "nama_wallet",
    "saldo"
]


def buat_id_wallet_baru(data_wallet):
    if not data_wallet:
        return 1
    return max(int(w["id_wallet"]) for w in data_wallet) + 1


def format_rupiah(angka):
    return f"Rp {int(angka):,}".replace(",", ".")


def kelola_wallet(user):
    user_id = int(user["id_user"])
    semua_transaksi = baca_data(FILE_TRANSAKSI)
    semua_wallet = baca_data(FILE_WALLET)

    pemasukan = 0
    pengeluaran = 0

    for t in semua_transaksi:
        if int(t["id_user"]) == user_id:
            if t["jenis_transaksi"] == "pemasukan":
                pemasukan += int(t["nominal"])
            elif t["jenis_transaksi"] == "pengeluaran":
                pengeluaran += int(t["nominal"])

    saldo = pemasukan - pengeluaran

    # Cek apakah user sudah memiliki entri wallet
    wallet_ditemukan = False
    for w in semua_wallet:
        if int(w["id_user"]) == user_id:
            w["saldo"] = saldo
            wallet_ditemukan = True
            break

    # Jika belum ada, buat baru dengan ID wallet unik
    if not wallet_ditemukan:
        semua_wallet.append({
            "id_wallet": buat_id_wallet_baru(semua_wallet),
            "id_user": user_id,
            "nama_wallet": "Saldo Utama",
            "saldo": saldo
        })

    simpan_data(FILE_WALLET, semua_wallet, FIELDNAMES_WALLET)

    print("\n=== INFORMASI WALLET ===")
    print(f"Nama Wallet       : Saldo Utama")
    print(f"Total Pemasukan   : {format_rupiah(pemasukan)}")
    print(f"Total Pengeluaran : {format_rupiah(pengeluaran)}")
    print(f"Saldo Saat Ini    : {format_rupiah(saldo)}")