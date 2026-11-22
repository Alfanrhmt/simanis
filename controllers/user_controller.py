from services import UserService


class UserController:
    def __init__(self):
        self.service = UserService()

    def register_user(self, username, password, full_name, role):
        try:
            user = self.service.register_user(username, password, full_name, role)
            return {"success": True, "message": "Pengguna berhasil didaftarkan.", "data": user}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def login(self, username, password):
        try:
            user = self.service.login(username, password)

            if not user:
                return {"success": False, "message": "Username atau password salah.", "data": None}

            return {"success": True, "message": "Login berhasil.", "data": user}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def get_all_users(self):
        try:
            data = self.service.get_all_users()
            return {"success": True, "message": "Data pengguna berhasil diambil.", "data": data}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def update_user(self, user_id, **kwargs):
        try:
            self.service.update_user(user_id, **kwargs)
            return {"success": True, "message": "Data pengguna berhasil diperbarui.", "data": None}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def change_password(self, user_id, old_password, new_password):
        try:
            self.service.change_password(user_id, old_password, new_password)
            return {"success": True, "message": "Password berhasil diubah.", "data": None}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def delete_user(self, user_id):
        try:
            self.service.delete_user(user_id)
            return {"success": True, "message": "Pengguna berhasil dihapus.", "data": None}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}