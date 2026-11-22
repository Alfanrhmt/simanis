
from PySide6.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QMessageBox,
    QFrame
)
from PySide6.QtCore import Qt, Signal

from controllers import LoginController


class LoginWindow(QWidget):
    login_success = Signal(object)

    def __init__(self):
        super().__init__()

        self.controller = LoginController()

        self.setWindowTitle("SIMANIS - Login")
        self.setFixedSize(420, 380)

        self.setStyleSheet("""
            QWidget {
                background-color: #f4f6f9;
                font-family: Segoe UI;
            }

            QFrame#loginCard {
                background-color: white;
                border-radius: 12px;
            }

            QLabel#title {
                font-size: 26px;
                font-weight: bold;
                color: #1e293b;
            }

            QLabel#subtitle {
                color: #64748b;
                font-size: 12px;
            }

            QLineEdit {
                padding: 11px;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                background-color: white;
                color: #1e293b;
            }

            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 12px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }
        """)

        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        card = QFrame()
        card.setObjectName("loginCard")
        card.setFixedWidth(340)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(14)

        title = QLabel("SIMANIS")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("Sistem Manajemen Inventaris")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.login_button = QPushButton("LOGIN")
        self.login_button.clicked.connect(self.handle_login)

        self.password_input.returnPressed.connect(
            self.handle_login
        )

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(15)
        layout.addWidget(self.username_input)
        layout.addWidget(self.password_input)
        layout.addSpacing(8)
        layout.addWidget(self.login_button)

        main_layout.addWidget(card)

    def handle_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()

        if not username or not password:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Username dan password harus diisi."
            )
            return

        result = self.controller.login(username, password)

        if result["success"]:
            self.login_success.emit(result["user"])
            self.close()
        else:
            QMessageBox.warning(
                self,
                "Login Gagal",
                result["message"]
            )
