from utils import baca_data, simpan_data

FILE_TABUNGAN = "data/tabungan.csv"

FIELDNAMES_TABUNGAN = [
    "id_tabungan",
    "id_user",
    "nama_target",
    "target_nominal",
    "terkumpul",
]


def input_angka(pesan, bisa_kosong=False):
    while True:
        teks = input(pesan).strip()

        if bisa_kosong and teks == "":
            return 0

        if teks.isdigit() and int(teks) > 0:
            return int(teks)

        print("Input tidak valid, mohon masukkan angka yang benar!")


def lihat_tabungan(id_user):
    semua_data = baca_data(FILE_TABUNGAN) or []

    tabungan_user = [t for t in semua_data if str(t["id_user"]) == str(id_user)]

    print("\n========== TABUNGAN ==========")

    if not tabungan_user:
        print("Belum ada target terisi.")
        return []

    for i, t in enumerate(tabungan_user, 1):
        terkumpul = int(t["terkumpul"])
        target = int(t["target_nominal"])
        persen = min(int((terkumpul / target) * 100), 100)

        print(f"{i}. {t['nama_target']}")
        print(f"Terkumpul Rp {terkumpul:,} " f"dari Rp {target:,} [{persen}%]\n")

    return tabungan_user


def tambah_target(id_user):
    print("\n====== TAMBAH TARGET TABUNGAN ======")

    nama = input("Nama Target Tabungan: ").strip()

    if not nama:
        print("Nama target belum ada.")
        return

    semua_data = baca_data(FILE_TABUNGAN) or []

    for t in semua_data:
        if (
            str(t["id_user"]) == str(id_user)
            and t["nama_target"].lower() == nama.lower()
        ):
            print("Nama target sudah digunakan!")
            return

    target = input_angka("Target Nominal: ")
    terkumpul = input_angka("Sudah terkumpul (lewat jika 0): ", bisa_kosong=True)

    if input("\nSimpan Target? (y/n): ").strip().lower() != "y":
        print("Dibatalkan.")
        return

    if not semua_data:
        id_tabungan = 1
    else:
        id_tabungan = max(int(t["id_tabungan"]) for t in semua_data) + 1

    semua_data.append(
        {
            "id_tabungan": id_tabungan,
            "id_user": id_user,
            "nama_target": nama,
            "target_nominal": target,
            "terkumpul": terkumpul,
        }
    )

    simpan_data(FILE_TABUNGAN, semua_data, FIELDNAMES_TABUNGAN)

    print(f"Target '{nama}' berhasil disimpan!")


def perbarui_tabungan(id_user):
    tabungan_user = lihat_tabungan(id_user)

    if not tabungan_user:
        return

    nama_cari = input("Ketik nama target yang ingin diperbarui: ").strip().lower()

    target_dipilih = next(
        (t for t in tabungan_user if t["nama_target"].lower() == nama_cari), None
    )

    if not target_dipilih:
        print("Nama target tidak ditemukan.")
        return

    print(f"\n--- PERBARUI: {target_dipilih['nama_target'].upper()} ---")

    aksi = input("Pilih aksi (1. Tambah / 2. Kurangi): ").strip()

    if aksi not in ["1", "2"]:
        print("Pilihan tidak valid.")
        return

    nominal = input_angka("Nominal (Rp): ")

    saldo_lama = int(target_dipilih["terkumpul"])

    if aksi == "2" and nominal > saldo_lama:
        print("Gagal! Nominal pengurangan melebihi saldo terkumpul.")
        return

    if input("\nSimpan Pembaruan? (y/n): ").strip().lower() != "y":
        print("Dibatalkan.")
        return

    semua_data = baca_data(FILE_TABUNGAN) or []

    for t in semua_data:
        if str(t["id_tabungan"]) == str(target_dipilih["id_tabungan"]) and str(
            t["id_user"]
        ) == str(id_user):
            if aksi == "1":
                t["terkumpul"] = saldo_lama + nominal
            else:
                t["terkumpul"] = saldo_lama - nominal

            break

    simpan_data(FILE_TABUNGAN, semua_data, FIELDNAMES_TABUNGAN)

    print("Jumlah tabungan berhasil diperbarui!")


def menu_tabungan(id_user):
    while True:
        lihat_tabungan(id_user)

        print("1. + Tambah Target")
        print("2. Perbarui Jumlah")
        print("3. Kembali")

        menu = input("Pilih menu: ").strip()

        if menu == "1":
            tambah_target(id_user)

        elif menu == "2":
            perbarui_tabungan(id_user)

        elif menu == "3":
            break

        else:
            print("Pilihan salah! Masukkan 1, 2, atau 3.")
