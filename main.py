from akun import registrasi, login, profil, logout
from kategori import lihat_kategori, tambah_kategori, ubah_kategori, hapus_kategori
from transaksi import menu_transaksi
from RiwayatTransaksi import tampilkan_riwayat
from wallet import kelola_wallet
from tabungan import menu_tabungan


def menu_awal():
    while True:
        print("\n===== CASHFLOW =====")
        print("Sistem Pengelolaan Keuangan Pribadi")
        print("\n1. Registrasi")
        print("2. Login")
        print("0. Keluar")

        pilihan = input("\nPilih menu: ").strip()

        if pilihan == "1":
            registrasi()

        elif pilihan == "2":
            user = login()

            if user:
                menu_utama(user)

        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan CashFlow.")
            break

        else:
            print("Pilihan tidak tersedia!")


def menu_kategori(user):
    while True:
        print("\n===== KELOLA KATEGORI =====")
        print("1. Lihat Kategori")
        print("2. Tambah Kategori")
        print("3. Ubah Kategori")
        print("4. Hapus Kategori")
        print("5. Kembali")

        pilihan = input("\nPilih menu: ").strip()

        if pilihan == "1":
            lihat_kategori(user)

        elif pilihan == "2":
            tambah_kategori(user)

        elif pilihan == "3":
            ubah_kategori(user)

        elif pilihan == "4":
            hapus_kategori(user)

        elif pilihan == "5":
            break

        else:
            print("Pilihan tidak tersedia!")


def menu_riwayat(user):
    while True:
        print("\n===== RIWAYAT TRANSAKSI =====")
        print("1. Semua Transaksi")
        print("2. Riwayat Pemasukan")
        print("3. Riwayat Pengeluaran")
        print("4. Kembali")

        pilihan = input("\nPilih menu: ").strip()

        if pilihan == "1":
            tampilkan_riwayat(user)

        elif pilihan == "2":
            tampilkan_riwayat(user, "pemasukan")

        elif pilihan == "3":
            tampilkan_riwayat(user, "pengeluaran")

        elif pilihan == "4":
            break

        else:
            print("Pilihan tidak tersedia!")


def menu_utama(user):
    while True:
        print("\n===== MENU UTAMA =====")
        print(f"Halo, {user['nama_user']}!")
        print("\n1. Profil")
        print("2. Kelola Kategori")
        print("3. Transaksi")
        print("4. Riwayat Transaksi")
        print("5. Wallet / Saldo Utama")
        print("6. Tabungan")
        print("7. Logout")

        pilihan = input("\nPilih menu: ").strip()

        if pilihan == "1":
            profil(user)

        elif pilihan == "2":
            menu_kategori(user)

        elif pilihan == "3":
            menu_transaksi(user["id_user"])

        elif pilihan == "4":
            menu_riwayat(user)

        elif pilihan == "5":
            kelola_wallet(user)

        elif pilihan == "6":
            menu_tabungan(user["id_user"])

        elif pilihan == "7":
            logout()
            break

        else:
            print("Pilihan tidak tersedia!")


if __name__ == "__main__":
    menu_awal()
