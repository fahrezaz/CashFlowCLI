from datetime import datetime
from utils import baca_data, simpan_data
from keuangan import hitung_ringkasan_keuangan

FILE_TABUNGAN = "data/tabungan.csv"
FILE_MUTASI = "data/mutasi_tabungan.csv"
FILE_RIWAYAT = "data/riwayat_tabungan.csv"

FIELDNAMES_TABUNGAN = [
    "id_tabungan",
    "id_user",
    "nama_target",
    "target_nominal",
    "terkumpul",
]

FIELDNAMES_MUTASI = [
    "id_mutasi",
    "id_user",
    "id_tabungan",
    "jenis_mutasi",
    "nominal",
    "tanggal",
    "keterangan",
]

FIELDNAMES_RIWAYAT = [
    "id_riwayat",
    "id_user",
    "nama_target",
    "target_nominal",
    "terkumpul",
    "tanggal_selesai",
]


def format_rupiah(angka):
    return f"Rp {int(angka):,}".replace(",", ".")


def input_angka(pesan):
    while True:
        teks = input(pesan).strip()

        if teks.isdigit() and int(teks) > 0:
            return int(teks)

        print("Input tidak valid! Masukkan angka lebih dari 0.")


def buat_mutasi(id_user, id_tabungan, jenis, nominal, keterangan):
    semua_mutasi = baca_data(FILE_MUTASI)

    if not semua_mutasi:
        id_mutasi = 1
    else:
        id_mutasi = max(int(m["id_mutasi"]) for m in semua_mutasi) + 1

    semua_mutasi.append(
        {
            "id_mutasi": id_mutasi,
            "id_user": id_user,
            "id_tabungan": id_tabungan,
            "jenis_mutasi": jenis,
            "nominal": nominal,
            "tanggal": datetime.now().strftime("%Y-%m-%d"),
            "keterangan": keterangan,
        }
    )

    simpan_data(FILE_MUTASI, semua_mutasi, FIELDNAMES_MUTASI)


def ambil_tabungan_user(id_user):
    semua_data = baca_data(FILE_TABUNGAN)

    return [t for t in semua_data if str(t["id_user"]) == str(id_user)]


def pilih_tabungan(id_user):
    tabungan_user = ambil_tabungan_user(id_user)

    if not tabungan_user:
        print("\nBelum ada tabungan aktif.")
        return None

    print("\n========== PILIH TABUNGAN ==========")

    for i, t in enumerate(tabungan_user, 1):
        print(f"{i}. {t['nama_target']} " f"({format_rupiah(t['terkumpul'])})")

    while True:
        pilihan = input("\nPilih nomor tabungan: ").strip()

        if pilihan.isdigit():
            nomor = int(pilihan)

            if 1 <= nomor <= len(tabungan_user):
                return tabungan_user[nomor - 1]

        print("Pilihan tidak tersedia!")


def lihat_tabungan(id_user):
    tabungan_user = ambil_tabungan_user(id_user)

    print("\n" + "=" * 50)
    print("              TABUNGAN AKTIF")
    print("=" * 50)

    if not tabungan_user:
        print("\nBelum ada target tabungan aktif.")
        return []

    for i, t in enumerate(tabungan_user, 1):
        target = int(t["target_nominal"])
        terkumpul = int(t["terkumpul"])
        persen = min(int(terkumpul / target * 100), 100)

        print(f"\n{i}. {t['nama_target']}")
        print(f"Target       : {format_rupiah(target)}")
        print(f"Terkumpul    : {format_rupiah(terkumpul)}")
        print(f"Perkembangan : {persen}%")

        if terkumpul >= target:
            print("Status       : Target tercapai!")
        else:
            print(f"Kekurangan   : " f"{format_rupiah(target - terkumpul)}")

        print("-" * 50)

    return tabungan_user


def tambah_target(id_user):
    print("\n========== TAMBAH TARGET TABUNGAN ==========")
    print("Buat target yang ingin kamu capai.")
    print("Contoh: Laptop, Liburan, atau Dana Darurat.\n")

    nama = input("Nama target: ").strip()

    if not nama:
        print("Nama target tidak boleh kosong!")
        return

    semua_data = baca_data(FILE_TABUNGAN)

    for t in semua_data:
        if (
            str(t["id_user"]) == str(id_user)
            and t["nama_target"].lower() == nama.lower()
        ):
            print("Nama target sudah digunakan!")
            return

    semua_riwayat = baca_data(FILE_RIWAYAT)

    semua_id = [int(t["id_tabungan"]) for t in semua_data]

    semua_id += [int(t["id_riwayat"]) for t in semua_riwayat]

    id_tabungan = max(semua_id, default=0) + 1

    target = input_angka("Target nominal (Rp): ")

    print("\n========== KONFIRMASI ==========")
    print(f"Nama target : {nama}")
    print(f"Target      : {format_rupiah(target)}")
    print("Terkumpul   : Rp 0")

    konfirmasi = input("\nSimpan target? (y/n): ").strip().lower()

    if konfirmasi != "y":
        print("Pembuatan target dibatalkan.")
        return

    semua_data.append(
        {
            "id_tabungan": id_tabungan,
            "id_user": id_user,
            "nama_target": nama,
            "target_nominal": target,
            "terkumpul": 0,
        }
    )

    simpan_data(FILE_TABUNGAN, semua_data, FIELDNAMES_TABUNGAN)

    print(f"\nTarget '{nama}' berhasil dibuat!")


def tambah_uang_tabungan(id_user):
    target = pilih_tabungan(id_user)

    if not target:
        return

    saldo_wallet = hitung_ringkasan_keuangan(id_user)["saldo_wallet"]

    print("\n========== SETOR TABUNGAN ==========")
    print(f"Target       : {target['nama_target']}")
    print(f"Saldo Wallet : {format_rupiah(saldo_wallet)}")

    target_nominal = int(target["target_nominal"])
    terkumpul = int(target["terkumpul"])
    kekurangan = target_nominal - terkumpul

    if kekurangan <= 0:
        print("\nTarget sudah tercapai!")
        print("Silakan selesaikan target tersebut.")
        return

    print(f"Kekurangan   : {format_rupiah(kekurangan)}")

    nominal = input_angka("\nNominal setoran (Rp): ")

    if nominal > saldo_wallet:
        print("\nSaldo Wallet tidak mencukupi!")
        return

    if nominal > kekurangan:
        print("\nSetoran melebihi sisa target!")
        print(f"Maksimal setoran: {format_rupiah(kekurangan)}")
        return

    saldo_baru = terkumpul + nominal

    print("\n========== KONFIRMASI SETORAN ==========")
    print(f"Setoran          : {format_rupiah(nominal)}")
    print(f"Tabungan sekarang: {format_rupiah(saldo_baru)}")
    print(f"Saldo Wallet baru: " f"{format_rupiah(saldo_wallet - nominal)}")

    konfirmasi = input("\nLanjutkan setoran? (y/n): ").strip().lower()

    if konfirmasi != "y":
        print("Setoran dibatalkan.")
        return

    semua_data = baca_data(FILE_TABUNGAN)

    for t in semua_data:
        if str(t["id_tabungan"]) == str(target["id_tabungan"]) and str(
            t["id_user"]
        ) == str(id_user):
            t["terkumpul"] = saldo_baru
            break

    simpan_data(FILE_TABUNGAN, semua_data, FIELDNAMES_TABUNGAN)

    buat_mutasi(
        id_user,
        target["id_tabungan"],
        "setor",
        nominal,
        "Setoran ke tabungan",
    )

    print("\nSetoran berhasil!")
    print(f"Tabungan sekarang: {format_rupiah(saldo_baru)}")


def kurangi_uang_tabungan(id_user):
    target = pilih_tabungan(id_user)

    if not target:
        return

    terkumpul = int(target["terkumpul"])

    if terkumpul <= 0:
        print("\nTabungan ini belum memiliki uang.")
        return

    print("\n========== TARIK TABUNGAN ==========")
    print(f"Target          : {target['nama_target']}")
    print(f"Jumlah terkumpul: {format_rupiah(terkumpul)}")

    nominal = input_angka("\nNominal penarikan (Rp): ")

    if nominal > terkumpul:
        print("\nPenarikan melebihi jumlah tabungan!")
        return

    saldo_baru = terkumpul - nominal
    saldo_wallet = hitung_ringkasan_keuangan(id_user)["saldo_wallet"]

    print("\n========== KONFIRMASI PENARIKAN ==========")
    print(f"Jumlah penarikan : {format_rupiah(nominal)}")
    print(f"Sisa tabungan    : {format_rupiah(saldo_baru)}")
    print(f"Saldo Wallet baru: " f"{format_rupiah(saldo_wallet + nominal)}")

    konfirmasi = input("\nLanjutkan penarikan? (y/n): ").strip().lower()

    if konfirmasi != "y":
        print("Penarikan dibatalkan.")
        return

    semua_data = baca_data(FILE_TABUNGAN)

    for t in semua_data:
        if str(t["id_tabungan"]) == str(target["id_tabungan"]) and str(
            t["id_user"]
        ) == str(id_user):
            t["terkumpul"] = saldo_baru
            break

    simpan_data(FILE_TABUNGAN, semua_data, FIELDNAMES_TABUNGAN)

    buat_mutasi(
        id_user,
        target["id_tabungan"],
        "tarik",
        nominal,
        "Penarikan dari tabungan ke Wallet",
    )

    print("\nPenarikan berhasil!")
    print(f"Saldo Wallet bertambah {format_rupiah(nominal)}.")


def selesaikan_tabungan(id_user):
    target = pilih_tabungan(id_user)

    if not target:
        return

    terkumpul = int(target["terkumpul"])
    target_nominal = int(target["target_nominal"])

    if terkumpul < target_nominal:
        print("\nTarget belum tercapai!")
        print(f"Masih kurang: " f"{format_rupiah(target_nominal - terkumpul)}")
        return

    print("\n========== SELESAIKAN TABUNGAN ==========")
    print(f"Nama target : {target['nama_target']}")
    print(f"Target      : {format_rupiah(target_nominal)}")
    print(f"Terkumpul   : {format_rupiah(terkumpul)}")

    print("\nUang dianggap sudah digunakan untuk tujuan tersebut.")
    print("Saldo Wallet tidak akan berubah saat penyelesaian.")

    konfirmasi = input("\nSelesaikan target? (y/n): ").strip().lower()

    if konfirmasi != "y":
        print("Penyelesaian dibatalkan.")
        return

    semua_data = baca_data(FILE_TABUNGAN)
    semua_riwayat = baca_data(FILE_RIWAYAT)

    id_riwayat = int(target["id_tabungan"])

    semua_riwayat.append(
        {
            "id_riwayat": id_riwayat,
            "id_user": id_user,
            "nama_target": target["nama_target"],
            "target_nominal": target_nominal,
            "terkumpul": terkumpul,
            "tanggal_selesai": datetime.now().strftime("%Y-%m-%d"),
        }
    )

    semua_data = [
        t
        for t in semua_data
        if not (
            str(t["id_tabungan"]) == str(target["id_tabungan"])
            and str(t["id_user"]) == str(id_user)
        )
    ]

    simpan_data(FILE_TABUNGAN, semua_data, FIELDNAMES_TABUNGAN)
    simpan_data(FILE_RIWAYAT, semua_riwayat, FIELDNAMES_RIWAYAT)

    print("\nTarget berhasil diselesaikan!")
    print("Target sekarang tersimpan di riwayat tabungan.")


def lihat_riwayat_tabungan(id_user):
    semua_riwayat = baca_data(FILE_RIWAYAT)

    riwayat_user = [t for t in semua_riwayat if str(t["id_user"]) == str(id_user)]

    print("\n" + "=" * 50)
    print("              RIWAYAT TABUNGAN")
    print("=" * 50)

    if not riwayat_user:
        print("\nBelum ada tabungan yang diselesaikan.")
        return

    for i, t in enumerate(riwayat_user, 1):
        print(f"\n{i}. {t['nama_target']}")
        print(f"Target          : {format_rupiah(t['target_nominal'])}")
        print(f"Jumlah terkumpul: {format_rupiah(t['terkumpul'])}")
        print(f"Tanggal selesai : {t['tanggal_selesai']}")
        print("-" * 50)


def menu_tabungan(id_user):
    while True:
        print("\n" + "=" * 50)
        print("                 MENU TABUNGAN")
        print("=" * 50)
        print("1. List Tabungan Aktif")
        print("2. Tambah Target Tabungan")
        print("3. Tambah Uang ke Tabungan")
        print("4. Kurangi Uang dari Tabungan")
        print("5. Selesaikan Tabungan")
        print("6. Riwayat Tabungan")
        print("7. Kembali")

        pilihan = input("\nPilih menu (1-7): ").strip()

        if pilihan == "1":
            lihat_tabungan(id_user)
        elif pilihan == "2":
            tambah_target(id_user)
        elif pilihan == "3":
            tambah_uang_tabungan(id_user)
        elif pilihan == "4":
            kurangi_uang_tabungan(id_user)
        elif pilihan == "5":
            selesaikan_tabungan(id_user)
        elif pilihan == "6":
            lihat_riwayat_tabungan(id_user)
        elif pilihan == "7":
            print("\nKembali ke menu utama.")
            break
        else:
            print("Pilihan tidak valid! Masukkan 1-7.")