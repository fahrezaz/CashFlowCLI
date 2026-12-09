from utils import baca_data, simpan_data
import hashlib
import secrets
import hmac
import getpass
import msvcrt

FILE_USERS = "data/users.csv"

FIELDNAMES_USERS = ["id_user", "nama_user", "username", "password", "email"]

ITERATIONS = 300000


# ==============================
# FUNGSI BANTUAN
# ==============================


def input_wajib(pesan):
    while True:
        nilai = input(pesan).strip()

        if nilai:
            return nilai

        print("Data yang diisi tidak boleh kosong!")
        print("Silakan isi kembali.\n")


def input_password(pesan):
    while True:
        print(pesan, end="", flush=True)
        password = ""

        while True:
            karakter = msvcrt.getwch()

            # Enter untuk menyelesaikan input
            if karakter in ("\r", "\n"):
                print()
                break

            # Backspace untuk menghapus karakter
            elif karakter == "\b":
                if password:
                    password = password[:-1]
                    print("\b \b", end="", flush=True)

            # Abaikan tombol khusus seperti panah dan function keys
            elif karakter in ("\x00", "\xe0"):
                msvcrt.getwch()

            # Masukkan karakter biasa
            else:
                password += karakter
                print("*", end="", flush=True)

        if password.strip():
            return password.strip()

        print("Password tidak boleh kosong!")
        print("Silakan masukkan password kembali.\n")

    while True:
        nilai = getpass.getpass(pesan).strip()

        if nilai:
            return nilai

        print("Password tidak boleh kosong!")
        print("Silakan masukkan password kembali.\n")


def hash_password(password):
    salt = secrets.token_hex(16)

    hasil_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), bytes.fromhex(salt), ITERATIONS
    )

    return f"pbkdf2_sha256${ITERATIONS}${salt}${hasil_hash.hex()}"


def cek_password(password, password_tersimpan):
    # Memeriksa password yang sudah menggunakan hash
    if password_tersimpan.startswith("pbkdf2_sha256$"):
        try:
            _, iterasi, salt, hash_lama = password_tersimpan.split("$")

            hasil_hash = hashlib.pbkdf2_hmac(
                "sha256", password.encode("utf-8"), bytes.fromhex(salt), int(iterasi)
            ).hex()

            return hmac.compare_digest(hasil_hash, hash_lama)

        except (ValueError, TypeError):
            return False

    # Mendukung password lama yang masih berbentuk teks biasa
    return hmac.compare_digest(password, password_tersimpan)


def simpan_users(users):
    simpan_data(FILE_USERS, users, FIELDNAMES_USERS)


# ==============================
# REGISTRASI
# ==============================


def registrasi():
    users = baca_data(FILE_USERS)

    print("\n" + "=" * 40)
    print("              REGISTRASI")
    print("=" * 40)
    print("Silakan isi seluruh data untuk membuat akun.")
    print("Pastikan username belum digunakan.\n")

    nama = input_wajib("Nama lengkap : ")

    while True:
        username = input_wajib("Username     : ")

        username_ada = any(
            user["username"].lower() == username.lower() for user in users
        )

        if username_ada:
            print("Username sudah digunakan!")
            print("Silakan gunakan username lainnya.\n")
        else:
            break

    while True:
        password = input_password("Password     : ")

        if len(password) < 8:
            print("Password minimal harus 8 karakter!")
            continue

        konfirmasi = input_password("Konfirmasi password: ")

        if password != konfirmasi:
            print("Konfirmasi password tidak cocok!")
            print("Silakan ulangi pengisian password.\n")
            continue

        break

    email = input_wajib("Email        : ")

    if len(users) == 0:
        id_user = 1
    else:
        id_user = max(int(user["id_user"]) for user in users) + 1

    user_baru = {
        "id_user": id_user,
        "nama_user": nama,
        "username": username,
        "password": hash_password(password),
        "email": email,
    }

    users.append(user_baru)
    simpan_users(users)

    print("\nRegistrasi berhasil!")
    print("Akun Anda berhasil dibuat.")
    print("Silakan login menggunakan akun tersebut.")


# ==============================
# LOGIN
# ==============================


def login():
    users = baca_data(FILE_USERS)

    print("\n" + "=" * 40)
    print("                LOGIN")
    print("=" * 40)
    print("Masukkan username dan password akun Anda.\n")

    username = input_wajib("Username : ")
    password = input_password("Password : ")

    for user in users:
        if user["username"].lower() == username.lower() and cek_password(
            password, user["password"]
        ):
            # Mengubah password lama menjadi hash
            if not user["password"].startswith("pbkdf2_sha256$"):
                user["password"] = hash_password(password)
                simpan_users(users)

            print(f"\nLogin berhasil. Selamat datang, " f"{user['nama_user']}!")

            return user

    print("\nUsername atau password salah!")
    print("Silakan periksa kembali data login Anda.")

    return None


# ==============================
# TAMPILKAN PROFIL
# ==============================


def tampilkan_profil(user):
    print("\n" + "=" * 40)
    print("             PROFIL PENGGUNA")
    print("=" * 40)
    print(f"ID User  : {user['id_user']}")
    print(f"Nama     : {user['nama_user']}")
    print(f"Username : {user['username']}")
    print(f"Email    : {user['email']}")


# ==============================
# EDIT PROFIL
# ==============================


def edit_profil(user):
    users = baca_data(FILE_USERS)

    print("\n" + "=" * 40)
    print("              EDIT PROFIL")
    print("=" * 40)
    print("Petunjuk:")
    print("- Isi bagian yang ingin diubah.")
    print("- Tekan Enter jika tidak ingin mengubahnya.\n")

    nama_baru = input("Nama baru     : ").strip()
    username_baru = input("Username baru : ").strip()
    email_baru = input("Email baru    : ").strip()

    if not nama_baru and not username_baru and not email_baru:
        print("\nTidak ada data yang diubah.")
        return

    if username_baru:
        for data in users:
            if data["username"].lower() == username_baru.lower() and str(
                data["id_user"]
            ) != str(user["id_user"]):
                print("\nUsername sudah digunakan pengguna lain!")
                print("Perubahan profil dibatalkan.")
                return

    konfirmasi = input("\nSimpan perubahan profil? (y/n): ").strip().lower()

    if konfirmasi != "y":
        print("Perubahan profil dibatalkan.")
        return

    for data in users:
        if str(data["id_user"]) == str(user["id_user"]):
            if nama_baru:
                data["nama_user"] = nama_baru

            if username_baru:
                data["username"] = username_baru

            if email_baru:
                data["email"] = email_baru

            user.update(data)
            break

    simpan_users(users)

    print("\nProfil berhasil diperbarui!")


# ==============================
# UBAH PASSWORD
# ==============================


def ubah_password(user):
    users = baca_data(FILE_USERS)

    print("\n" + "=" * 40)
    print("             UBAH PASSWORD")
    print("=" * 40)
    print("Gunakan password baru yang sulit ditebak.")
    print("Password minimal 8 karakter.\n")

    password_lama = input_password("Password lama       : ")

    data_user = None

    for data in users:
        if str(data["id_user"]) == str(user["id_user"]):
            data_user = data
            break

    if not data_user or not cek_password(password_lama, data_user["password"]):
        print("\nPassword lama tidak sesuai!")
        return

    password_baru = input_password("Password baru       : ")

    if len(password_baru) < 8:
        print("Password baru minimal 8 karakter!")
        return

    konfirmasi = input_password("Konfirmasi password : ")

    if password_baru != konfirmasi:
        print("Konfirmasi password tidak cocok!")
        return

    if password_baru == password_lama:
        print("Password baru harus berbeda dari password lama!")
        return

    data_user["password"] = hash_password(password_baru)
    user["password"] = data_user["password"]

    simpan_users(users)

    print("\nPassword berhasil diperbarui!")


# ==============================
# MENU PROFIL
# ==============================


def profil(user):
    while True:
        tampilkan_profil(user)

        print("\n1. Edit Profil")
        print("   Ubah nama, username, atau email.")
        print()
        print("2. Ubah Password")
        print("   Ganti password untuk keamanan akun.")
        print()
        print("3. Kembali")
        print("   Kembali ke menu utama.")

        pilihan = input("\nPilih menu (1-3): ").strip()

        if pilihan == "1":
            edit_profil(user)

        elif pilihan == "2":
            ubah_password(user)

        elif pilihan == "3":
            break

        else:
            print("\nPilihan tidak valid!")
            print("Silakan masukkan angka 1 sampai 3.")


# ==============================
# LOGOUT
# ==============================


def logout():
    print("\nLogout berhasil.")
    print("Anda telah keluar dari akun.")
