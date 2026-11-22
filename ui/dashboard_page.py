
from PySide6.QtWidgets import (
    QWidget, QLabel, QVBoxLayout,
    QHBoxLayout, QGridLayout, QFrame,
    QPushButton, QMessageBox
)
from PySide6.QtCore import Qt

from controllers import DashboardController


class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()

        self.controller = DashboardController()

        self.setStyleSheet("""
            QWidget {
                background-color: #f4f6f9;
                font-family: Segoe UI;
            }

            QLabel#pageTitle {
                font-size: 25px;
                font-weight: bold;
                color: #1e293b;
            }

            QFrame#statCard {
                background-color: white;
                border-radius: 10px;
                border: 1px solid #e2e8f0;
            }

            QLabel#cardTitle {
                color: #64748b;
                font-size: 13px;
            }

            QLabel#cardValue {
                color: #1e293b;
                font-size: 25px;
                font-weight: bold;
            }

            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                padding: 9px 15px;
                border-radius: 5px;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }
        """)

        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(20)

        header = QHBoxLayout()

        title = QLabel("Dashboard")
        title.setObjectName("pageTitle")

        refresh_button = QPushButton("Refresh Data")
        refresh_button.clicked.connect(self.load_data)

        header.addWidget(title)
        header.addStretch()
        header.addWidget(refresh_button)

        main_layout.addLayout(header)

        self.grid = QGridLayout()
        self.grid.setSpacing(15)

        self.cards = {}

        card_data = [
            ("total_products", "Total Produk"),
            ("total_categories", "Total Kategori"),
            ("total_suppliers", "Total Supplier"),
            ("total_users", "Total Pengguna"),
            ("total_stock", "Total Stok"),
            ("total_transactions", "Total Transaksi"),
            ("low_stock", "Produk Stok Rendah")
        ]

        for index, (key, label) in enumerate(card_data):
            card, value_label = self.create_card(label)

            row = index // 3
            column = index % 3

            self.grid.addWidget(card, row, column)
            self.cards[key] = value_label

        main_layout.addLayout(self.grid)
        main_layout.addStretch()

    def create_card(self, title):
        card = QFrame()
        card.setObjectName("statCard")
        card.setMinimumHeight(115)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 15, 18, 15)

        title_label = QLabel(title)
        title_label.setObjectName("cardTitle")

        value_label = QLabel("0")
        value_label.setObjectName("cardValue")

        layout.addWidget(title_label)
        layout.addWidget(value_label)
        layout.addStretch()

        return card, value_label

    def load_data(self):
        result = self.controller.get_summary()

        if not result["success"]:
            QMessageBox.warning(
                self,
                "Gagal Memuat Data",
                result["message"]
            )
            return

        data = result["data"]

        for key, label in self.cards.items():
            label.setText(str(data.get(key, 0)))
