
import sys

from PySide6.QtWidgets import QApplication, QDialog

from database.init_db import initialize_database
from services import UserService
from ui.login_window import LoginWindow
from ui.main_window import MainWindow
from ui.setup_admin_dialog import SetupAdminDialog


class SimanisApp:

    def __init__(self):
        self.app = QApplication(sys.argv)

        # Inisialisasi database dan tabel
        initialize_database()

        self.login_window = None
        self.main_window = None
        self.setup_cancelled = False

        self.user_service = UserService()

        # Periksa apakah akun ADMIN sudah tersedia
        if not self.ensure_admin():
            self.setup_cancelled = True
            return

        # Tampilkan halaman login
        self.login_window = LoginWindow()

        self.login_window.login_success.connect(
            self.open_main_window
        )

    def ensure_admin(self):
        users = self.user_service.get_all_users()

        admin_exists = any(
            user.role == "ADMIN"
            for user in users
        )

        if admin_exists:
            return True

        # Jika belum ada admin, tampilkan form setup
        setup_dialog = SetupAdminDialog(
            self.user_service
        )

        result = setup_dialog.exec()

        return result == QDialog.DialogCode.Accepted

    def open_main_window(self, user):
        self.main_window = MainWindow(user)
        self.main_window.show()

    def run(self):
        if self.setup_cancelled:
            return 0

        self.login_window.show()
        return self.app.exec()


if __name__ == "__main__":
    application = SimanisApp()
    sys.exit(application.run())
