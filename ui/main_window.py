
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout,
    QVBoxLayout, QLabel, QPushButton,
    QStackedWidget, QMessageBox
)

from ui.dashboard_page import DashboardPage
from ui.category_page import CategoryPage
from ui.supplier_page import SupplierPage
from ui.product_page import ProductPage
from ui.transaction_page import TransactionPage

class MainWindow(QMainWindow):
    def __init__(self, user):
        super().__init__()

        self.user = user

        self.setWindowTitle("SIMANIS - Sistem Manajemen Inventaris")
        self.resize(1100, 700)

        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # =========================
        # SIDEBAR
        # =========================
        sidebar = QWidget()
        sidebar.setFixedWidth(220)

        sidebar.setStyleSheet("""
            QWidget {
                background-color: #1e293b;
                color: white;
            }

            QLabel {
                color: white;
            }

            QPushButton {
                background-color: transparent;
                color: white;
                text-align: left;
                padding: 12px;
                border: none;
                border-radius: 5px;
            }

            QPushButton:hover {
                background-color: #334155;
            }
        """)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(15, 20, 15, 20)

        app_title = QLabel("SIMANIS")
        app_title.setStyleSheet(
            "font-size: 23px; font-weight: bold;"
        )

        app_subtitle = QLabel("Manajemen Inventaris")
        app_subtitle.setStyleSheet(
            "color: #cbd5e1; font-size: 11px;"
        )

        sidebar_layout.addWidget(app_title)
        sidebar_layout.addWidget(app_subtitle)
        sidebar_layout.addSpacing(25)

        # =========================
        # MENU NAVIGASI
        # =========================
        dashboard_button = QPushButton("📊  Dashboard")
        product_button = QPushButton("📦  Produk")
        category_button = QPushButton("🏷️  Kategori")
        supplier_button = QPushButton("🚚  Supplier")
        transaction_button = QPushButton("🧾  Transaksi")
        
        sidebar_layout.addWidget(dashboard_button)
        sidebar_layout.addWidget(product_button)
        sidebar_layout.addWidget(category_button)
        sidebar_layout.addWidget(supplier_button)
        sidebar_layout.addWidget(transaction_button)
        sidebar_layout.addStretch()

        logout_button = QPushButton("Keluar")
        logout_button.setStyleSheet("""
            QPushButton {
                background-color: #dc2626;
                color: white;
                text-align: left;
                padding: 12px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #b91c1c;
            }

            QPushButton:pressed {
                background-color: #991b1b;
            }
        """)

        sidebar_layout.addWidget(logout_button)

        # =========================
        # KONTEN UTAMA
        # =========================
        content = QWidget()
        content.setStyleSheet(
            "background-color: #f4f6f9;"
        )

        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        # Topbar
        topbar = QWidget()
        topbar.setFixedHeight(65)
        topbar.setStyleSheet("""
            background-color: white;
            border-bottom: 1px solid #e2e8f0;
        """)

        topbar_layout = QHBoxLayout(topbar)
        topbar_layout.setContentsMargins(20, 0, 20, 0)

        user_label = QLabel(
            f"{self.user.full_name} ({self.user.role})"
        )
        user_label.setStyleSheet(
            "color: #1e293b; font-weight: bold;"
        )

        topbar_layout.addStretch()
        topbar_layout.addWidget(user_label)

        # =========================
        # HALAMAN
        # =========================
        self.pages = QStackedWidget()

        self.dashboard_page = DashboardPage()
        self.product_page = ProductPage()
        self.category_page = CategoryPage()
        self.supplier_page = SupplierPage()
        self.transaction_page = TransactionPage(self.user)

        self.pages.addWidget(self.dashboard_page)
        self.pages.addWidget(self.product_page)
        self.pages.addWidget(self.category_page)
        self.pages.addWidget(self.supplier_page)
        self.pages.addWidget(self.transaction_page)

        # Navigasi halaman
        dashboard_button.clicked.connect(
            lambda: self.pages.setCurrentIndex(0)
        )

        product_button.clicked.connect(
            lambda: self.pages.setCurrentIndex(1)
        )

        category_button.clicked.connect(
            lambda: self.pages.setCurrentIndex(2)
        )

        supplier_button.clicked.connect(
           lambda: self.pages.setCurrentWidget(self.supplier_page)
        )
        
        transaction_button.clicked.connect(
            self.show_transaction_page
        )

        logout_button.clicked.connect(self.logout)

        content_layout.addWidget(topbar)
        content_layout.addWidget(self.pages)

        main_layout.addWidget(sidebar)
        main_layout.addWidget(content)

    def show_transaction_page(self):
            self.transaction_page.load_products()
            self.transaction_page.load_transactions()
    
            self.pages.setCurrentWidget(self.transaction_page)

    def logout(self):
        answer = QMessageBox.question(
            self,
            "Konfirmasi Keluar",
            "Apakah Anda yakin ingin keluar?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if answer == QMessageBox.StandardButton.Yes:
            self.close()
