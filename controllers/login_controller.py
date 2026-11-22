from services import UserService


class LoginController:
    def __init__(self):
        self.user_service = UserService()

    def login(self, username, password):
        try:
            user = self.user_service.login(username, password)

            if not user:
                return {
                    "success": False,
                    "message": "Username atau password salah.",
                    "user": None
                }

            return {
                "success": True,
                "message": "Login berhasil.",
                "user": user
            }

        except Exception as error:
            return {
                "success": False,
                "message": str(error),
                "user": None
            }