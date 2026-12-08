
from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QFormLayout,
    QLineEdit,
    QPushButton,
    QLabel,
    QMessageBox
)

from services import UserService


class SetupAdminDialog(QDialog):

    def __init__(self, user_service=None):
        super().__init__()

        self.user_service = user_service or UserService()

        self.setWindowTitle("Setup Admin - SIMANIS")
        self.setFixedSize(420, 360)

        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(15)

        title = QLabel("Pembuatan Akun Admin")
        title.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            color: #1e293b;
        """)

        description = QLabel(
            "Selamat datang di SIMANIS.\n"
            "Buat akun administrator untuk memulai."
        )
        description.setStyleSheet("""
            color: #64748b;
            font-size: 12px;
        """)

        form = QFormLayout()
        form.setSpacing(12)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Masukkan username")

        self.full_name_input = QLineEdit()
        self.full_name_input.setPlaceholderText("Masukkan nama lengkap")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Minimal 8 karakter")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setPlaceholderText("Ulangi password")
        self.confirm_password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        form.addRow("Username:", self.username_input)
        form.addRow("Nama lengkap:", self.full_name_input)
        form.addRow("Password:", self.password_input)
        form.addRow("Konfirmasi:", self.confirm_password_input)

        self.create_button = QPushButton("Buat Akun Admin")
        self.create_button.setCursor(
            __import__("PySide6.QtCore", fromlist=["Qt"]).Qt.CursorShape.PointingHandCursor
        )
        self.create_button.setStyleSheet("""
            QPushButton {
                background-color: #2563eb;
                color: white;
                padding: 10px;
                border: none;
                border-radius: 6px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }
        """)

        self.create_button.clicked.connect(self.create_admin)

        layout.addWidget(title)
        layout.addWidget(description)
        layout.addLayout(form)
        layout.addStretch()
        layout.addWidget(self.create_button)

    def create_admin(self):
        username = self.username_input.text().strip()
        full_name = self.full_name_input.text().strip()
        password = self.password_input.text()
        confirm_password = self.confirm_password_input.text()

        if password != confirm_password:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Password dan konfirmasi password tidak sama."
            )
            return

        try:
            self.user_service.register_user(
                username=username,
                password=password,
                full_name=full_name,
                role="ADMIN"
            )

            QMessageBox.information(
                self,
                "Berhasil",
                "Akun administrator berhasil dibuat.\n"
                "Silakan login menggunakan akun tersebut."
            )

            self.accept()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Gagal Membuat Admin",
                str(error)
            )
