
import sys

from PySide6.QtWidgets import QApplication

from database.init_db import initialize_database
from ui.login_window import LoginWindow
from ui.main_window import MainWindow


class SimanisApp:
    def __init__(self):
        # Buat database dan tabel jika belum tersedia
        initialize_database()

        self.app = QApplication(sys.argv)

        self.login_window = LoginWindow()
        self.main_window = None

        self.login_window.login_success.connect(
            self.open_main_window
        )

    def open_main_window(self, user):
        self.main_window = MainWindow(user)
        self.main_window.show()

    def run(self):
        self.login_window.show()
        return self.app.exec()


if __name__ == "__main__":
    application = SimanisApp()
    sys.exit(application.run())
