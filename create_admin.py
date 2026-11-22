
from services import UserService

user_service = UserService()

print("=== PEMBUATAN AKUN ADMIN SIMANIS ===")

username = input("Username admin: ").strip()
full_name = input("Nama lengkap: ").strip()
password = input("Password admin (minimal 8 karakter): ")
confirm_password = input("Ulangi password: ")

if password != confirm_password:
    print("Gagal: Password tidak sama.")
else:
    try:
        user = user_service.register_user(
            username=username,
            password=password,
            full_name=full_name,
            role="ADMIN"
        )

        print("\nAkun admin berhasil dibuat!")
        print("Username:", username)
        print("Nama:", full_name)
        print("Role: ADMIN")

        # Verifikasi login
        login_result = user_service.login(username, password)

        print("Verifikasi login:", "Berhasil" if login_result else "Gagal")

    except Exception as error:
        print("\nGagal membuat akun admin:", error)
