import json

def baca_json(nama_file):
    try:
        with open(nama_file, "r") as file:
            return json.load(file)
    except:
        return []


def simpan_json(nama_file, data):
    with open(nama_file, "w") as file:
        json.dump(data, file, indent=4)


def hitung_saldo(user_id):
    semua_transaksi = baca_json("data/transaksi.json")
    semua_wallet = baca_json("data/wallet.json")

    pemasukan = 0
    pengeluaran = 0

    # Hitung total pemasukan dan pengeluaran milik user
    for t in semua_transaksi:
        if t["user_id"] == user_id:
            if t["tipe"] == "pemasukan":
                pemasukan += t["nominal"]
            elif t["tipe"] == "pengeluaran":
                pengeluaran += t["nominal"]

    saldo = pemasukan - pengeluaran

    # Update saldo di data/wallet.json
    ada = False
    for w in semua_wallet:
        if w["user_id"] == user_id:
            w["saldo"] = saldo
            w["pemasukan"] = pemasukan
            w["pengeluaran"] = pengeluaran
            ada = True

    # Jika user belum punya data di wallet.json, buat baru
    if not ada:
        semua_wallet.append({
            "user_id": user_id,
            "saldo": saldo,
            "pemasukan": pemasukan,
            "pengeluaran": pengeluaran
        })

    simpan_json("data/wallet.json", semua_wallet)
    return saldo, pemasukan, pengeluaran


def menu_wallet(user_id):
    while True:
        saldo, pemasukan, pengeluaran = hitung_saldo(user_id)

        print("\n========== WALLET / SALDO ==========")
        print(f"Pemasukan   : Rp{pemasukan:,}".replace(",", "."))
        print(f"Pengeluaran : Rp{pengeluaran:,}".replace(",", "."))
        print("------------------------------------")
        print(f"Saldo       : Rp{saldo:,}".replace(",", "."))
        print("====================================")
        print("1. Refresh Saldo")
        print("2. Kembali")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            print("Saldo berhasil diperbarui!")
        elif pilih == "2":
            break
        else:
            print("Pilihan salah, coba lagi.")


# Untuk testing langsung file ini saja
if __name__ == "__main__":
    menu_wallet("U001")