from datetime import datetime
from utils import baca_data, simpan_data

FILE_TRANSAKSI = "data/transaksi.csv"
FILE_KATEGORI = "data/kategori.csv"
FIELDNAMES_TRANSAKSI = [
    "id_transaksi",
    "id_user",
    "id_kategori",
    "jenis_transaksi",
    "nominal",
    "keterangan",
    "tanggal_transaksi"
]

def hitung_saldo_user(id_user):
    semua_transaksi = baca_data(FILE_TRANSAKSI) or []
    pemasukan = 0
    pengeluaran = 0

    for t in semua_transaksi:
        if str(t.get("id_user")) == str(id_user):
            if t.get("jenis_transaksi") == "pemasukan":
                pemasukan += int(t["nominal"])
            elif t.get("jenis_transaksi") == "pengeluaran":
                pengeluaran += int(t["nominal"])

    return pemasukan - pengeluaran

def tambah_transaksi(id_user, jenis_transaksi):
    print(f"\n--- TAMBAH {jenis_transaksi.upper()} ---")

    while True:
        try:
            nominal = int(input("Masukkan nominal uang: "))
            if nominal <= 0:
                print("Nominal kurang dari 0!")
                continue
            break
        except ValueError:
            print("Input tidak valid!")

    if jenis_transaksi == "pengeluaran":
        saldo_sekarang = hitung_saldo_user(id_user)
        if nominal > saldo_sekarang:
            print(f"Pengeluaran ditolak! Saldo tidak mencukupi (Saldo saat ini: Rp {saldo_sekarang:,}).")

    kategori_data = baca_data(FILE_KATEGORI) or []
    kategori_user = [
        k for k in kategori_data
        if str(k.get("id_user")) == str(id_user)
        and k.get("jenis_kategori", "").lower() == jenis_transaksi.lower()
    ]

    if not kategori_user:
        print(f"Kategori '{jenis_transaksi}' belum tersedia! silahkan buat menu kategori terlebih dahulu.")
        return

    print("\nPilih Kategori:")
    for i, k in enumerate(kategori_user, 1):
        nama_kat = k.get("nama_kategori") or k.get("kategori") or f"Kategori {k['id_kategori']}"
        print(f"{i}. {nama_kat}")

    while True:
        try:
            pilih_kat = int(input("Pilih nomor kategori: "))
            if 1 <= pilih_kat <= len(kategori_user):
                kategori_dipilih = kategori_user[pilih_kat - 1]
                break
            print("Nomor kategori tidak valid!")
        except ValueError:
            print("Input harus berupa angka!")

    keterangan = input("Masukkan keterangan: ").strip()
    tanggal_sekarang = datetime.now().strftime("%Y-%m-%d")

    daftar_transaksi = baca_data(FILE_TRANSAKSI) or []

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
        "tanggal_transaksi": tanggal_sekarang
    }

    daftar_transaksi.append(transaksi_baru)
    simpan_data(FILE_TRANSAKSI, daftar_transaksi, FIELDNAMES_TRANSAKSI)
    print(f"\n Berhasil mencatat {jenis_transaksi} baru.")

def menu_transaksi(id_user):
    while True:
        print("\n======= MENU TRANSAKSI =======")
        print("1. Tambah Pemasukan Uang")
        print("2. Tambah Pengeluaran Uang")
        print("3. Kembali")
        
        pilihan = input("Silahkan pilih 1-3: ").strip()
        
        if pilihan == "1":
            tambah_transaksi(id_user, "pemasukan")
        elif pilihan == "2":
            tambah_transaksi(id_user, "pengeluaran")
        elif pilihan == "3":
            print("Kembali ke menu")
            break
        else:
            print("Pilihan tidak valid, silahkan masukkan pilihan menu dengan benar")

