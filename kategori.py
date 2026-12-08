from utils import baca_data, simpan_data

FILE_KATEGORI = "data/kategori.csv"
FILE_TRANSAKSI = "data/transaksi.csv"

FIELDNAMES_KATEGORI = ["id_kategori", "id_user", "nama_kategori", "jenis_kategori"]


def buat_id_baru(data):
    if not data:
        return 1
    id_terbesar = max(int(item["id_kategori"]) for item in data)
    return id_terbesar + 1


def kategori_dipakai(id_kategori, id_user):
    transaksi = baca_data(FILE_TRANSAKSI)

    for t in transaksi:
        if int(t["id_kategori"]) == int(id_kategori) and int(t["id_user"]) == int(
            id_user
        ):
            return True

    return False


def lihat_kategori(user):
    semua = baca_data(FILE_KATEGORI)
    milik_user = [k for k in semua if int(k["id_user"]) == int(user["id_user"])]

    if not milik_user:
        print("Belum ada kategori.")
        return

    print("\n=== DAFTAR KATEGORI ===")
    for k in milik_user:
        print(f"[{k['id_kategori']}] {k['nama_kategori']} ({k['jenis_kategori']})")


def tambah_kategori(user):
    semua = baca_data(FILE_KATEGORI)
    nama = input("Nama kategori: ").strip()
    jenis = input("Jenis kategori (pemasukan/pengeluaran): ").strip().lower()

    if not nama or jenis not in ("pemasukan", "pengeluaran"):
        print("Input tidak valid!")
        return

    # Cegah duplikat saat menambah kategori
    for k in semua:
        if (
            int(k["id_user"]) == int(user["id_user"])
            and k["nama_kategori"].lower() == nama.lower()
            and k["jenis_kategori"] == jenis
        ):
            print("Kategori tersebut sudah ada!")
            return

    kategori_baru = {
        "id_kategori": buat_id_baru(semua),
        "id_user": int(user["id_user"]),
        "nama_kategori": nama,
        "jenis_kategori": jenis,
    }
    semua.append(kategori_baru)
    simpan_data(FILE_KATEGORI, semua, FIELDNAMES_KATEGORI)
    print("Kategori berhasil ditambahkan!")


def ubah_kategori(user):
    lihat_kategori(user)
    semua = baca_data(FILE_KATEGORI)

    try:
        id_ubah = int(input("Masukkan ID kategori yang ingin diubah: "))
    except ValueError:
        print("ID harus berupa angka!")
        return

    for k in semua:
        if int(k["id_kategori"]) == id_ubah and int(k["id_user"]) == int(
            user["id_user"]
        ):
            nama_baru = input("Masukkan nama kategori baru: ").strip()
            if not nama_baru:
                print("Nama kategori tidak boleh kosong!")
                return

            # Validasi nama duplikat saat mengubah kategori
            for kategori in semua:
                if (
                    int(kategori["id_user"]) == int(user["id_user"])
                    and int(kategori["id_kategori"]) != id_ubah
                    and kategori["nama_kategori"].lower() == nama_baru.lower()
                    and kategori["jenis_kategori"] == k["jenis_kategori"]
                ):
                    print("Kategori tersebut sudah ada!")
                    return

            k["nama_kategori"] = nama_baru
            simpan_data(FILE_KATEGORI, semua, FIELDNAMES_KATEGORI)
            print("Kategori berhasil diubah!")
            return

    print("Kategori tidak ditemukan!")


def hapus_kategori(user):
    lihat_kategori(user)
    semua = baca_data(FILE_KATEGORI)

    try:
        id_hapus = int(input("Masukkan ID kategori yang ingin dihapus: "))
    except ValueError:
        print("ID harus berupa angka!")
        return

    for i, k in enumerate(semua):
        if int(k["id_kategori"]) == id_hapus and int(k["id_user"]) == int(
            user["id_user"]
        ):
            if kategori_dipakai(id_hapus, user["id_user"]):
                print(
                    "Kategori tidak dapat dihapus karena sudah digunakan dalam transaksi!"
                )
                return

            semua.pop(i)
            simpan_data(FILE_KATEGORI, semua, FIELDNAMES_KATEGORI)
            print("Kategori berhasil dihapus!")
            return

    print("Kategori tidak ditemukan!")
