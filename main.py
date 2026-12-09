from akun import registrasi, login, profil, logout
from kategori import lihat_kategori, tambah_kategori, ubah_kategori, hapus_kategori
from transaksi import menu_transaksi
from RiwayatTransaksi import tampilkan_riwayat
from wallet import kelola_wallet
from tabungan import menu_tabungan


def menu_awal():
    while True:
        print("\n" + "=" * 45)
        print("       CASHFLOW - KEUANGAN PRIBADI")
        print("=" * 45)
        print("Selamat datang di aplikasi CashFlow!")
        print("Aplikasi untuk mengelola keuangan pribadi.")
        print("\nSilakan pilih menu:")
        print("1. Registrasi")
        print("2. Login     ")
        print("0. Keluar    ")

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
            print("\nPilihan tidak tersedia! Silakan pilih 1, 2, atau 0.")


def menu_kategori(user):
    while True:
        print("\n" + "=" * 45)
        print("             KELOLA KATEGORI")
        print("=" * 45)
        print("Menu ini digunakan untuk mengatur kategori")
        print("pemasukan dan pengeluaran keuangan.")
        print("\n1. Lihat Kategori - Melihat semua kategori")
        print("2. Tambah Kategori - Membuat kategori baru")
        print("3. Ubah Kategori - Mengedit kategori")
        print("4. Hapus Kategori - Menghapus kategori")
        print("5. Kembali - Kembali ke menu utama")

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
            print("\nPilihan tidak tersedia!")


def menu_riwayat(user):
    while True:
        print("\n" + "=" * 45)
        print("            RIWAYAT TRANSAKSI")
        print("=" * 45)
        print("Menu ini digunakan untuk melihat catatan")
        print("pemasukan dan pengeluaran yang telah dibuat.")
        print("\n1. Semua Transaksi")
        print("   Menampilkan seluruh riwayat transaksi.\n")
        print("2. Riwayat Pemasukan")
        print("   Menampilkan transaksi pemasukan saja.\n")
        print("3. Riwayat Pengeluaran")
        print("   Menampilkan transaksi pengeluaran saja.\n")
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
            print("\nPilihan tidak tersedia!")


def menu_utama(user):
    print("\n" + "=" * 45)
    print("       SELAMAT DATANG DI CASHFLOW!")
    print("=" * 45)
    print(f"\nHalo, {user['nama_user']}!")
    print("Kelola keuanganmu dengan lebih mudah.")
    print("Gunakan menu berikut untuk melanjutkan.")

    while True:
        print("\n" + "=" * 45)
        print("                MENU UTAMA")
        print("=" * 45)
        print("1. Profil")
        print("   Melihat dan mengubah informasi akun.\n")
        print("2. Kelola Kategori")
        print("   Mengatur kategori pemasukan dan pengeluaran.\n")
        print("3. Transaksi")
        print("   Mencatat pemasukan dan pengeluaran.\n")
        print("4. Riwayat Transaksi")
        print("   Melihat catatan transaksi sebelumnya.\n")
        print("5. Wallet / Saldo Utama")
        print("   Melihat jumlah saldo dari seluruh transaksi.\n")
        print("6. Tabungan")
        print("   Membuat dan mengelola target tabungan.\n")
        print("7. Logout")
        print("   Keluar dari akun dan kembali ke menu awal.")

        pilihan = input("\nPilih menu (1-7): ").strip()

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
            print("\nPilihan tidak tersedia! Silakan pilih angka 1-7.")


if __name__ == "__main__":
    menu_awal()