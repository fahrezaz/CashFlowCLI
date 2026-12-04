from utils import baca_data, simpan_data

FILE_TABUNGAN = "data/tabungan.csv"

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
    tabungan_user = [t for t in semua_data if str(t.get("id_user")) == str(id_user)]

    print("\n==========Tabungan==========")
    if not tabungan_user:
        print("Belum ada target terisi.")
        return []

    for i, t in enumerate(tabungan_user, 1):
        terkumpul = int(t["terkumpul"])
        target = int(t["target_nominal"])
        persen = min(int((terkumpul/target) * 100), 100)
        tenggat = t.get("tenggat_waktu", "-")

        print(f"{i}. {t['nama_target']} (Tenggat: {tenggat})")
        print(f"Terkumpul Rp {terkumpul:,} dari Rp {target:,} [{persen}%]\n")

    return tabungan_user

def tambah_target(id_user):
    print("\n======Tambah Target Tabungan======")
    nama = input("Nama Target Tabungan: ")
    if not nama:
        print("Nama target belum ada.")
        return

    target = input_angka("Target Nominal: ")
    terkumpul = input_angka("Sudah terkumpul (lewat jika 0): ", bisa_kosong=True)
    tenggat = input("Tenggat waktu (Contoh: 30 Jun 2027): ").strip() or "-"

    if input("\nSimpan Target? (y/n): ").lower() != "y":
        print("Dibatalkan.")
        return

    semua_data = baca_data(FILE_TABUNGAN) or []
    semua_data.append({
        "id_tabungan": len(semua_data) + 1,
        "id_user": id_user,
        "nama_target": nama,
        "target_nominal": target,
        "terkumpul": terkumpul,
        "tenggat_waktu": tenggat
    })

    simpan_data(FILE_TABUNGAN, semua_data)
    print(f"Target '{nama}' berhasil disimpan!")

def perbarui_tabungan(id_user):
    tabungan_user = lihat_tabungan(id_user)
    if not tabungan_user:
        return

    nama_cari = input("Ketik nama target yang ingin diperbarui: ").strip().lower()
    target_dipilih = next((t for t in tabungan_user if t["nama_target"].lower() == nama_cari), None)

    if not target_dipilih:
        print("Nama target tidak ditemukan.")
        return
    
    print(f"\n--- PERBARUI: {target_dipilih['nama_target'].upper()} ---")
    
    aksi = input("Pilih aksi (1. Tambah / 2. Kurangi): ").strip()
    if aksi not in ["1", "2"]:
        print("Pilihan tidak valid.")
        return

    nominal = input_angka("Nominal (Rp): ")
    if aksi == "2" and nominal > int(target_dipilih["terkumpul"]):
        print("Gagal! Nominal pengurangan melebihi saldo terkumpul.")
        return

    wallet = input("Pilih wallet (1. Dompet Tunai / 2. Rekening Bank / 3. E-Wallet): ").strip()
    if wallet not in ["1", "2", "3"]:
        print("Pilihan wallet tidak valid.")
        return

    if input("\nSimpan Pembaruan? (y/n): ").lower() != "y":
        print("Dibatalkan.")
        return

    semua_data = baca_data(FILE_TABUNGAN) or []
    for t in semua_data:
        if str(t["id_tabungan"]) == str(target_dipilih["id_tabungan"]):
            saldo_lama = int(t["terkumpul"])
            t["terkumpul"] = saldo_lama + nominal if aksi == "1" else saldo_lama - nominal
            break

    simpan_data(FILE_TABUNGAN, semua_data)
    print("Pembaruan tabungan berhasil disimpan!")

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
