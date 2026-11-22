
from dao import UserDAO
from models import User


class UserService:

    def __init__(self):
        self.dao = UserDAO()

    def register_user(
        self, username, password, full_name, role="STAFF"
    ):
        username = username.strip()
        full_name = full_name.strip()

        if not username:
            raise ValueError("Username wajib diisi.")

        if not full_name:
            raise ValueError("Nama lengkap wajib diisi.")

        if len(password) < 8:
            raise ValueError("Password minimal 8 karakter.")

        if role not in ("ADMIN", "STAFF"):
            raise ValueError("Role pengguna tidak valid.")

        if self.dao.get_by_username(username):
            raise ValueError("Username sudah digunakan.")

        user = User(
            username=username,
            full_name=full_name,
            role=role
        )

        return self.dao.add(user, password)

    def login(self, username, password):
        if not username.strip() or not password:
            raise ValueError("Username dan password wajib diisi.")

        user = self.dao.authenticate(username.strip(), password)

        if user is None:
            raise ValueError("Username atau password salah.")

        return user

    def get_all_users(self):
        return self.dao.get_all()

    def update_user(self, user):
        if not user.username.strip():
            raise ValueError("Username wajib diisi.")

        if not user.full_name.strip():
            raise ValueError("Nama lengkap wajib diisi.")

        if user.role not in ("ADMIN", "STAFF"):
            raise ValueError("Role pengguna tidak valid.")

        existing = self.dao.get_by_username(user.username)

        if existing and existing.user_id != user.user_id:
            raise ValueError("Username sudah digunakan.")

        return self.dao.update(user)

    def change_password(self, user_id, new_password):
        return self.dao.update_password(
            user_id, new_password
        )

    def delete_user(self, user_id):
        if not any(
            user.user_id == user_id
            for user in self.dao.get_all()
        ):
            raise ValueError("Pengguna tidak ditemukan.")

        return self.dao.delete(user_id)
