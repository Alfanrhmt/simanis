
from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QFormLayout, QLineEdit,
    QComboBox, QSpinBox, QDoubleSpinBox,
    QTextEdit, QTableWidget, QTableWidgetItem,
    QMessageBox, QHeaderView, QGroupBox,
    QTabWidget, QDateEdit, QScrollArea,
    QSizePolicy
)

from PySide6.QtCore import (
    Qt, QDate, QPropertyAnimation, QEasingCurve
)

from controllers import TransactionController
from dao import ProductDAO


# ==========================================
# SMOOTH SCROLL AREA
# ==========================================

from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QFormLayout, QLineEdit,
    QComboBox, QSpinBox, QDoubleSpinBox,
    QTextEdit, QTableWidget, QTableWidgetItem,
    QMessageBox, QHeaderView, QGroupBox,
    QTabWidget, QDateEdit, QScrollArea,
    QSizePolicy
)

from PySide6.QtCore import (
    Qt, QDate, QPropertyAnimation, QEasingCurve
)

from controllers import TransactionController
from dao import ProductDAO


class SmoothScrollArea(QScrollArea):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWidgetResizable(True)
        self.setFrameShape(QScrollArea.Shape.NoFrame)

        self.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )

        self.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )

        self.scroll_animation = QPropertyAnimation(
            self.verticalScrollBar(),
            b"value",
            self
        )

        self.scroll_animation.setDuration(240)
        self.scroll_animation.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

    def wheelEvent(self, event):
        scrollbar = self.verticalScrollBar()

        pixel_delta = event.pixelDelta().y()
        angle_delta = event.angleDelta().y()

        if pixel_delta:
            distance = pixel_delta
        elif angle_delta:
            distance = (angle_delta / 120) * 100
        else:
            super().wheelEvent(event)
            return

        current = scrollbar.value()

        target = current - distance
        target = max(
            scrollbar.minimum(),
            min(scrollbar.maximum(), int(target))
        )

        if target == current:
            event.accept()
            return

        self.scroll_animation.stop()
        self.scroll_animation.setStartValue(current)
        self.scroll_animation.setEndValue(target)
        self.scroll_animation.start()

        event.accept()


class TransactionPage(QWidget):
    def __init__(self, user):
        super().__init__()

        self.user = user
        self.controller = TransactionController()
        self.product_dao = ProductDAO()

        self.products = []
        self.transaction_details = []

        self.header_height = 100
        self.header_animation = None
        self.header_collapsed = False

        self.setStyleSheet("""
            QWidget {
                background-color: #f4f6f9;
                color: #1e293b;
                font-family: Segoe UI;
                font-size: 13px;
            }

            QLabel {
                color: #1e293b;
                background-color: transparent;
            }

            QLabel#pageTitle {
                font-size: 25px;
                font-weight: bold;
                color: #1e293b;
                padding-top: 3px;
                padding-bottom: 3px;
            }

            QGroupBox {
                background-color: white;
                color: #1e293b;
                border: 1px solid #cbd5e1;
                border-radius: 7px;
                margin-top: 12px;
                padding: 12px;
                font-weight: bold;
            }

            QGroupBox::title {
                color: #1e293b;
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 5px;
            }

            QLineEdit, QTextEdit, QComboBox,
            QSpinBox, QDoubleSpinBox, QDateEdit {
                background-color: white;
                color: #1e293b;
                border: 1px solid #cbd5e1;
                border-radius: 5px;
                padding: 7px;
                selection-background-color: #bfdbfe;
                selection-color: #1e3a8a;
            }

            QLineEdit::placeholder {
                color: #94a3b8;
            }

            QComboBox QAbstractItemView {
                background-color: white;
                color: #1e293b;
                selection-background-color: #bfdbfe;
                selection-color: #1e3a8a;
            }

            QTableWidget {
                background-color: white;
                color: #1e293b;
                border: 1px solid #cbd5e1;
                border-radius: 7px;
                gridline-color: #e2e8f0;
                selection-background-color: #bfdbfe;
                selection-color: #1e3a8a;
                outline: none;
            }

            QTableWidget::item {
                color: #1e293b;
                padding: 8px;
                border: none;
            }

            QTableWidget::item:selected {
                background-color: #bfdbfe;
                color: #1e3a8a;
                font-weight: bold;
            }

            QHeaderView::section {
                background-color: #e2e8f0;
                color: #334155;
                padding: 10px;
                border: none;
                font-weight: bold;
            }

            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 9px 15px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }

            QPushButton:disabled {
                background-color: #94a3b8;
                color: #e2e8f0;
            }

            QMessageBox {
                background-color: white;
                color: #1e293b;
            }

            QMessageBox QLabel {
                color: #1e293b;
                background-color: transparent;
            }

            QMessageBox QPushButton {
                min-width: 75px;
            }

            QTabWidget {
                background-color: #f4f6f9;
                border: none;
            }

            QTabWidget::pane {
                background-color: #f4f6f9;
                border: none;
                top: 0;
            }

            QTabBar {
                background-color: transparent;
                border: none;
            }

            QTabBar::tab {
                background-color: #e2e8f0;
                color: #334155;
                padding: 11px 22px;
                margin-right: 5px;
                border: none;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
                font-weight: bold;
            }

            QTabBar::tab:selected {
                background-color: #2563eb;
                color: white;
            }

            QTabBar::tab:hover:!selected {
                background-color: #bfdbfe;
                color: #1e3a8a;
            }

            QScrollArea {
                border: none;
                background-color: #f4f6f9;
            }

            QScrollBar:vertical {
                background-color: #e2e8f0;
                width: 9px;
                margin: 0;
                border-radius: 4px;
            }

            QScrollBar::handle:vertical {
                background-color: #94a3b8;
                min-height: 30px;
                border-radius: 4px;
            }

            QScrollBar::handle:vertical:hover {
                background-color: #64748b;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0;
            }
        """)

        self.setup_ui()
        self.load_products()
        self.load_transactions()

    # ==========================================
    # HEADER
    # ==========================================
    def create_page_header(self):
        header = QWidget()

        layout = QVBoxLayout(header)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(6)

        title = QLabel("Manajemen Transaksi")
        title.setObjectName("pageTitle")

        # Pastikan tinggi judul cukup untuk font 25px.
        title.setMinimumHeight(45)
        title.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        description = QLabel(
            "Kelola transaksi barang masuk dan barang keluar."
        )

        description.setMinimumHeight(22)
        description.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        description.setStyleSheet(
            "color: #64748b;"
        )

        layout.addWidget(title)
        layout.addWidget(description)

        header.ensurePolished()
        layout.activate()

        # Ukuran dihitung setelah layout dan stylesheet aktif.
        required_height = (
            title.sizeHint().height()
            + description.sizeHint().height()
            + layout.contentsMargins().top()
            + layout.contentsMargins().bottom()
            + layout.spacing()
            + 8
        )

        header.setMinimumHeight(required_height)
        header.setMaximumHeight(required_height)

        return header, required_height

    # ==========================================
    # ANIMASI HEADER
    # ==========================================
    def animate_header(self, collapse):
        if self.header_collapsed == collapse:
            return

        self.header_collapsed = collapse

        if self.header_animation is not None:
            self.header_animation.stop()

        current_height = self.page_header.maximumHeight()

        target_height = (
            0 if collapse else self.header_height
        )

        self.header_animation = QPropertyAnimation(
            self.page_header,
            b"maximumHeight",
            self
        )

        self.header_animation.setDuration(280)

        self.header_animation.setStartValue(
            current_height
        )

        self.header_animation.setEndValue(
            target_height
        )

        self.header_animation.setEasingCurve(
            QEasingCurve.Type.InOutCubic
        )

        self.header_animation.start()

    def handle_scroll_changed(self, source, value):
        if source is not self.get_current_scroll_area():
            return

        self.animate_header(value > 2)

    def handle_tab_changed(self, index):
        current_scroll = self.get_current_scroll_area()

        if current_scroll is None:
            self.animate_header(False)
            return

        value = current_scroll.verticalScrollBar().value()

        self.animate_header(value > 2)

    def get_current_scroll_area(self):
        if self.tabs.currentIndex() == 0:
            return self.input_scroll

        return self.history_scroll

    def create_scroll_area(self, content_widget):
        return SmoothScrollAreaWithWidget(content_widget)


class SmoothScrollAreaWithWidget(SmoothScrollArea):
    def __init__(self, content_widget):
        super().__init__()
        self.setWidget(content_widget)




class TransactionPage(QWidget):
    def __init__(self, user):
        super().__init__()

        self.user = user

        self.controller = TransactionController()
        self.product_dao = ProductDAO()

        self.products = []
        self.transaction_details = []

        self.header_height = 0
        self.header_animation = None
        self.header_collapsed = False

        self.setStyleSheet("""
            QWidget {
                background-color: #f4f6f9;
                color: #1e293b;
                font-family: Segoe UI;
                font-size: 13px;
            }

            QLabel {
                color: #1e293b;
                background-color: transparent;
            }

            QLabel#pageTitle {
                font-size: 25px;
                font-weight: bold;
                color: #1e293b;
            }

            QGroupBox {
                background-color: white;
                color: #1e293b;
                border: 1px solid #cbd5e1;
                border-radius: 7px;
                margin-top: 12px;
                padding: 12px;
                font-weight: bold;
            }

            QGroupBox::title {
                color: #1e293b;
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 5px;
            }

            QLineEdit, QTextEdit, QComboBox,
            QSpinBox, QDoubleSpinBox, QDateEdit {
                background-color: white;
                color: #1e293b;
                border: 1px solid #cbd5e1;
                border-radius: 5px;
                padding: 7px;
                selection-background-color: #bfdbfe;
                selection-color: #1e3a8a;
            }

            QLineEdit::placeholder {
                color: #94a3b8;
            }

            QComboBox QAbstractItemView {
                background-color: white;
                color: #1e293b;
                selection-background-color: #bfdbfe;
                selection-color: #1e3a8a;
            }

            QTableWidget {
                background-color: white;
                color: #1e293b;
                border: 1px solid #cbd5e1;
                border-radius: 7px;
                gridline-color: #e2e8f0;
                selection-background-color: #bfdbfe;
                selection-color: #1e3a8a;
                outline: none;
            }

            QTableWidget::item {
                color: #1e293b;
                padding: 8px;
                border: none;
            }

            QTableWidget::item:selected {
                background-color: #bfdbfe;
                color: #1e3a8a;
                font-weight: bold;
            }

            QHeaderView::section {
                background-color: #e2e8f0;
                color: #334155;
                padding: 10px;
                border: none;
                font-weight: bold;
            }

            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 9px 15px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }

            QPushButton:disabled {
                background-color: #94a3b8;
                color: #e2e8f0;
            }

            QMessageBox {
                background-color: white;
                color: #1e293b;
            }

            QMessageBox QLabel {
                color: #1e293b;
                background-color: transparent;
            }

            QMessageBox QPushButton {
                min-width: 75px;
            }

            QTabWidget {
                background-color: #f4f6f9;
                border: none;
            }

            QTabWidget::pane {
                background-color: #f4f6f9;
                border: none;
                top: 0;
            }

            QTabBar {
                background-color: transparent;
                border: none;
            }

            QTabBar::tab {
                background-color: #e2e8f0;
                color: #334155;
                padding: 11px 22px;
                margin-right: 5px;
                border: none;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
                font-weight: bold;
            }

            QTabBar::tab:selected {
                background-color: #2563eb;
                color: white;
            }

            QTabBar::tab:hover:!selected {
                background-color: #bfdbfe;
                color: #1e3a8a;
            }

            QScrollArea {
                border: none;
                background-color: #f4f6f9;
            }

            QScrollBar:vertical {
                background-color: #e2e8f0;
                width: 9px;
                margin: 0;
                border-radius: 4px;
            }

            QScrollBar::handle:vertical {
                background-color: #94a3b8;
                min-height: 30px;
                border-radius: 4px;
            }

            QScrollBar::handle:vertical:hover {
                background-color: #64748b;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0;
            }
        """)

        self.setup_ui()
        self.load_products()
        self.load_transactions()

    # ==========================================
    # HEADER HALAMAN
    # ==========================================
    def create_page_header(self):
        header = QWidget()

        header.setMinimumHeight(0)

        header.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        layout = QVBoxLayout(header)

        layout.setContentsMargins(
            15, 15, 15, 10
        )

        layout.setSpacing(6)

        title = QLabel("Manajemen Transaksi")
        title.setObjectName("pageTitle")

        description = QLabel(
            "Kelola transaksi barang masuk dan barang keluar."
        )

        description.setStyleSheet(
            "color: #64748b;"
        )

        layout.addWidget(title)
        layout.addWidget(description)

        header.ensurePolished()

        return header

    # ==========================================
    # ANIMASI HEADER
    # ==========================================
    def animate_header(self, collapse):
        if self.header_collapsed == collapse:
            return

        self.header_collapsed = collapse

        if self.header_animation is not None:
            self.header_animation.stop()

        current_height = self.page_header.maximumHeight()

        if collapse:
            target_height = 0
        else:
            target_height = self.header_height

        self.header_animation = QPropertyAnimation(
            self.page_header,
            b"maximumHeight",
            self
        )

        self.header_animation.setDuration(260)

        self.header_animation.setStartValue(
            current_height
        )

        self.header_animation.setEndValue(
            target_height
        )

        self.header_animation.setEasingCurve(
            QEasingCurve.Type.InOutCubic
        )

        self.header_animation.start()

    def handle_scroll_changed(self, source, value):
        # Hanya scroll area tab aktif yang mengendalikan header.
        if source is not self.get_current_scroll_area():
            return

        # Sedikit toleransi untuk menghindari header
        # tertutup karena perubahan scroll yang sangat kecil.
        self.animate_header(value > 2)

    def handle_tab_changed(self, index):
        current_scroll = self.get_current_scroll_area()

        if current_scroll is None:
            self.animate_header(False)
            return

        scroll_value = current_scroll.verticalScrollBar().value()

        self.animate_header(scroll_value > 2)

    def get_current_scroll_area(self):
        if self.tabs.currentIndex() == 0:
            return self.input_scroll

        return self.history_scroll

    # ==========================================
    # MEMBUAT SCROLL AREA
    # ==========================================
    def create_scroll_area(self, content_widget):
        scroll = SmoothScrollArea()

        scroll.setWidget(content_widget)

        return scroll

    # ==========================================
    # SETUP UI
    # ==========================================
    def setup_ui(self):
        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            25, 15, 25, 15
        )

        main_layout.setSpacing(0)

        # ======================================
        # HEADER DI ATAS TAB
        # ======================================
        self.page_header = self.create_page_header()

        self.header_height = (
            self.page_header.sizeHint().height()
        )

        self.page_header.setMinimumHeight(0)

        self.page_header.setMaximumHeight(
            self.header_height
        )

        main_layout.addWidget(
            self.page_header
        )

        # ======================================
        # TAB
        # ======================================
        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)

        # ======================================
        # TAB 1: INPUT TRANSAKSI
        # ======================================
        input_tab = QWidget()

        input_tab_layout = QVBoxLayout(input_tab)

        input_tab_layout.setContentsMargins(
            0, 0, 0, 0
        )

        input_content = QWidget()

        input_layout = QVBoxLayout(input_content)

        input_layout.setContentsMargins(
            0, 0, 0, 15
        )

        input_layout.setSpacing(12)

        form_group = QGroupBox("Input Transaksi")

        form_layout = QVBoxLayout(form_group)

        form = QFormLayout()

        self.code_input = QLineEdit()
        self.code_input.setReadOnly(True)

        self.code_input.setPlaceholderText(
            "Kode dibuat otomatis"
        )

        self.type_input = QComboBox()

        self.type_input.addItems([
            "MASUK",
            "KELUAR"
        ])

        self.date_input = QDateEdit()

        self.date_input.setCalendarPopup(True)

        self.date_input.setDisplayFormat(
            "dd-MM-yyyy"
        )

        self.date_input.setMinimumDate(
            QDate(2026, 1, 1)
        )

        self.date_input.setDate(
            QDate(2026, 1, 1)
        )

        self.date_input.setSpecialValueText(
            "Pilih tanggal"
        )

        self.product_input = QComboBox()

        self.quantity_input = QSpinBox()

        self.quantity_input.setMinimum(1)
        self.quantity_input.setMaximum(999999)

        self.price_input = QDoubleSpinBox()

        self.price_input.setMaximum(999999999)
        self.price_input.setDecimals(2)
        self.price_input.setPrefix("Rp ")

        self.notes_input = QTextEdit()

        self.notes_input.setMaximumHeight(65)

        self.notes_input.setPlaceholderText(
            "Masukkan catatan transaksi (opsional)"
        )

        form.addRow(
            "Kode Transaksi:",
            self.code_input
        )

        form.addRow(
            "Jenis Transaksi:",
            self.type_input
        )

        form.addRow(
            "Tanggal Transaksi:",
            self.date_input
        )

        form.addRow(
            "Produk:",
            self.product_input
        )

        form.addRow(
            "Jumlah:",
            self.quantity_input
        )

        form.addRow(
            "Harga Satuan:",
            self.price_input
        )

        form.addRow(
            "Catatan:",
            self.notes_input
        )

        form_layout.addLayout(form)

        self.type_input.currentTextChanged.connect(
            self.update_price
        )

        self.product_input.currentIndexChanged.connect(
            self.update_price
        )

        add_detail_button = QPushButton("Tambah Produk")

        add_detail_button.clicked.connect(
            self.add_detail
        )

        form_layout.addWidget(add_detail_button)

        # ======================================
        # TABEL DETAIL PRODUK
        # ======================================
        self.detail_table = QTableWidget()

        self.detail_table.setColumnCount(5)

        self.detail_table.setHorizontalHeaderLabels([
            "ID Produk",
            "Nama Produk",
            "Jumlah",
            "Harga Satuan",
            "Subtotal"
        ])

        self.detail_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.detail_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.detail_table.verticalHeader().setVisible(False)

        self.detail_table.verticalHeader().setDefaultSectionSize(
            36
        )

        self.detail_table.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )

        self.detail_table.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )

        table_height = (
            self.detail_table.horizontalHeader().height()
            + (5 * 36)
            + 4
        )

        self.detail_table.setFixedHeight(
            table_height
        )

        form_layout.addWidget(
            self.detail_table
        )

        # ======================================
        # TOTAL
        # ======================================
        self.total_label = QLabel("Total: Rp 0")

        self.total_label.setStyleSheet(
            "font-size: 16px; "
            "font-weight: bold; "
            "color: #1e293b;"
        )

        form_layout.addWidget(
            self.total_label
        )

        # ======================================
        # TOMBOL INPUT
        # ======================================
        button_layout = QHBoxLayout()

        remove_button = QPushButton(
            "Hapus Produk Terpilih"
        )

        remove_button.clicked.connect(
            self.remove_detail
        )

        save_button = QPushButton(
            "Simpan Transaksi"
        )

        save_button.clicked.connect(
            self.save_transaction
        )

        button_layout.addWidget(remove_button)
        button_layout.addStretch()
        button_layout.addWidget(save_button)

        form_layout.addLayout(button_layout)

        input_layout.addWidget(form_group)
        input_layout.addStretch()

        self.input_scroll = self.create_scroll_area(
            input_content
        )

        input_tab_layout.addWidget(
            self.input_scroll
        )

        # ======================================
        # TAB 2: RIWAYAT TRANSAKSI
        # ======================================
        history_tab = QWidget()

        history_tab_layout = QVBoxLayout(history_tab)

        history_tab_layout.setContentsMargins(
            0, 0, 0, 0
        )

        history_content = QWidget()

        history_layout = QVBoxLayout(history_content)

        history_layout.setContentsMargins(
            0, 0, 0, 15
        )

        history_layout.setSpacing(12)

        history_title = QLabel("Riwayat Transaksi")

        history_title.setStyleSheet(
            "font-size: 18px; "
            "font-weight: bold; "
            "color: #1e293b;"
        )

        history_title.setContentsMargins(
            15, 15, 15, 0
        )

        history_description = QLabel(
            "Daftar seluruh aktivitas transaksi barang masuk dan keluar."
        )

        history_description.setStyleSheet(
            "color: #64748b;"
        )

        history_description.setContentsMargins(
            15, 0, 15, 5
        )

        history_layout.addWidget(history_title)
        history_layout.addWidget(history_description)

        # ======================================
        # TABEL RIWAYAT
        # ======================================
        self.history_table = QTableWidget()

        self.history_table.setColumnCount(6)

        self.history_table.setHorizontalHeaderLabels([
            "ID",
            "Kode Transaksi",
            "Jenis",
            "Tanggal",
            "Pengguna",
            "Total"
        ])

        self.history_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.history_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.history_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.history_table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )

        self.history_table.verticalHeader().setVisible(False)

        self.history_table.setMinimumHeight(350)

        history_layout.addWidget(
            self.history_table
        )

        # ======================================
        # TOMBOL RIWAYAT
        # ======================================
        history_button_layout = QHBoxLayout()

        self.delete_transaction_button = QPushButton(
            "Hapus Transaksi"
        )

        self.delete_transaction_button.setStyleSheet("""
            QPushButton {
                background-color: #dc2626;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 9px 15px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #b91c1c;
            }

            QPushButton:disabled {
                background-color: #94a3b8;
                color: #e2e8f0;
            }
        """)

        self.delete_transaction_button.setEnabled(False)

        self.delete_transaction_button.clicked.connect(
            self.delete_transaction
        )

        detail_button = QPushButton(
            "Lihat Detail Transaksi"
        )

        detail_button.clicked.connect(
            self.show_transaction_details
        )

        history_button_layout.addWidget(
            self.delete_transaction_button
        )

        history_button_layout.addStretch()

        history_button_layout.addWidget(
            detail_button
        )

        history_layout.addLayout(
            history_button_layout
        )

        history_layout.addStretch()

        self.history_table.itemSelectionChanged.connect(
            self.update_history_buttons
        )

        self.history_scroll = self.create_scroll_area(
            history_content
        )

        history_tab_layout.addWidget(
            self.history_scroll
        )

        # ======================================
        # MASUKKAN TAB
        # ======================================
        self.tabs.addTab(
            input_tab,
            "Input Data Transaksi"
        )

        self.tabs.addTab(
            history_tab,
            "Riwayat Transaksi"
        )

        main_layout.addWidget(self.tabs)

        # ======================================
        # HUBUNGKAN SCROLL DENGAN HEADER
        # ======================================
        self.input_scroll.verticalScrollBar().valueChanged.connect(
            lambda value: self.handle_scroll_changed(
                self.input_scroll, value
            )
        )

        self.history_scroll.verticalScrollBar().valueChanged.connect(
            lambda value: self.handle_scroll_changed(
                self.history_scroll, value
            )
        )

        self.tabs.currentChanged.connect(
            self.handle_tab_changed
        )

    # ==========================================
    # DATA PRODUK
    # ==========================================
    def load_products(self):
        try:
            self.products = self.product_dao.get_all()

            self.product_input.clear()

            for product in self.products:
                self.product_input.addItem(
                    f"{product.name} | Stok: {product.stock}",
                    product.product_id
                )

            self.update_price()

        except Exception as error:
            QMessageBox.warning(
                self,
                "Gagal",
                f"Gagal memuat produk: {error}"
            )

    def update_price(self):
        product_id = self.product_input.currentData()

        if product_id is None:
            return

        product = next(
            (
                item for item in self.products
                if item.product_id == product_id
            ),
            None
        )

        if product is None:
            return

        if self.type_input.currentText() == "MASUK":
            price = product.purchase_price
        else:
            price = product.selling_price

        self.price_input.setValue(price)

    # ==========================================
    # DETAIL TRANSAKSI
    # ==========================================
    def add_detail(self):
        product_id = self.product_input.currentData()

        if product_id is None:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Belum ada produk yang tersedia."
            )
            return

        product = next(
            (
                item for item in self.products
                if item.product_id == product_id
            ),
            None
        )

        if product is None:
            return

        quantity = self.quantity_input.value()
        price = self.price_input.value()

        if (
            self.type_input.currentText() == "KELUAR"
            and quantity > product.stock
        ):
            QMessageBox.warning(
                self,
                "Stok Tidak Cukup",
                f"Stok {product.name} tersedia: {product.stock}"
            )
            return

        existing = next(
            (
                item for item in self.transaction_details
                if item["product_id"] == product_id
            ),
            None
        )

        if existing:
            new_quantity = existing["quantity"] + quantity

            if (
                self.type_input.currentText() == "KELUAR"
                and new_quantity > product.stock
            ):
                QMessageBox.warning(
                    self,
                    "Stok Tidak Cukup",
                    f"Stok {product.name} tersedia: {product.stock}"
                )
                return

            existing["quantity"] = new_quantity
            existing["unit_price"] = price

        else:
            self.transaction_details.append({
                "product_id": product.product_id,
                "product_name": product.name,
                "quantity": quantity,
                "unit_price": price
            })

        self.refresh_detail_table()

    def refresh_detail_table(self):
        self.detail_table.setRowCount(0)

        total = 0

        for detail in self.transaction_details:
            subtotal = (
                detail["quantity"] * detail["unit_price"]
            )

            total += subtotal

            row = self.detail_table.rowCount()

            self.detail_table.insertRow(row)

            values = [
                detail["product_id"],
                detail["product_name"],
                detail["quantity"],
                f"Rp {detail['unit_price']:,.2f}",
                f"Rp {subtotal:,.2f}"
            ]

            for column, value in enumerate(values):
                self.detail_table.setItem(
                    row,
                    column,
                    QTableWidgetItem(str(value))
                )

        self.total_label.setText(
            f"Total: Rp {total:,.2f}"
        )

    def remove_detail(self):
        row = self.detail_table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Pilih produk yang ingin dihapus."
            )
            return

        self.transaction_details.pop(row)

        self.refresh_detail_table()

    # ==========================================
    # SIMPAN TRANSAKSI
    # ==========================================
    def save_transaction(self):
        if not self.transaction_details:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Tambahkan produk terlebih dahulu."
            )
            return

        if self.date_input.date() == QDate(2000, 1, 1):
            QMessageBox.warning(
                self,
                "Peringatan",
                "Silakan pilih tanggal transaksi terlebih dahulu."
            )
            return

        transaction_date = self.date_input.date().toString(
            "yyyy-MM-dd"
        )

        result = self.controller.create_transaction(
            self.code_input.text(),
            self.type_input.currentText(),
            self.user.user_id,
            self.transaction_details,
            self.notes_input.toPlainText(),
            transaction_date
        )

        if result["success"]:
            QMessageBox.information(
                self,
                "Berhasil",
                result["message"]
            )

            self.reset_form()
            self.load_transactions()
            self.load_products()

        else:
            QMessageBox.warning(
                self,
                "Gagal",
                result["message"]
            )

    def reset_form(self):
        self.code_input.clear()
        self.notes_input.clear()

        self.transaction_details.clear()

        self.detail_table.setRowCount(0)

        self.total_label.setText("Total: Rp 0")

        self.quantity_input.setValue(1)

        self.date_input.setDate(
            QDate(2000, 1, 1)
        )

    # ==========================================
    # RIWAYAT TRANSAKSI
    # ==========================================
    def load_transactions(self):
        result = self.controller.get_all_transactions()

        if not result["success"]:
            QMessageBox.warning(
                self,
                "Gagal",
                result["message"]
            )
            return

        transactions = result["data"]

        next_code = self.generate_transaction_code(
            transactions
        )

        self.code_input.setText(next_code)

        self.history_table.setRowCount(0)

        for transaction in transactions:
            row = self.history_table.rowCount()

            self.history_table.insertRow(row)

            values = [
                transaction["transaction_id"],
                transaction["transaction_code"],
                transaction["transaction_type"],
                transaction["transaction_date"],
                transaction["full_name"],
                f"Rp {transaction['total']:,.2f}"
            ]

            for column, value in enumerate(values):
                item = QTableWidgetItem(str(value))

                if column == 0:
                    item.setData(
                        Qt.ItemDataRole.UserRole,
                        transaction["transaction_id"]
                    )

                self.history_table.setItem(
                    row,
                    column,
                    item
                )

        self.history_table.clearSelection()

        self.delete_transaction_button.setEnabled(False)

    def generate_transaction_code(self, transactions):
        max_number = 0

        for transaction in transactions:
            code = transaction.get(
                "transaction_code",
                ""
            )

            if code.startswith("TRX-"):
                number = code.replace("TRX-", "")

                if number.isdigit():
                    max_number = max(
                        max_number,
                        int(number)
                    )

        return f"TRX-{max_number + 1:03d}"

    # ==========================================
    # LIHAT DETAIL TRANSAKSI
    # ==========================================
    def show_transaction_details(self):
        row = self.history_table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Pilih transaksi terlebih dahulu."
            )
            return

        transaction_id = self.history_table.item(
            row, 0
        ).data(Qt.ItemDataRole.UserRole)

        result = self.controller.get_transaction_details(
            transaction_id
        )

        if not result["success"]:
            QMessageBox.warning(
                self,
                "Gagal",
                result["message"]
            )
            return

        details = result["data"]

        message = ""

        for detail in details:
            message += (
                f"Produk: {detail['product_name']}\n"
                f"SKU: {detail['sku']}\n"
                f"Jumlah: {detail['quantity']}\n"
                f"Harga: Rp {detail['unit_price']:,.2f}\n"
                f"Subtotal: Rp {detail['subtotal']:,.2f}\n"
                "-------------------------\n"
            )

        QMessageBox.information(
            self,
            "Detail Transaksi",
            message
        )

    # ==========================================
    # TOMBOL RIWAYAT
    # ==========================================
    def update_history_buttons(self):
        has_selection = (
            self.history_table.currentRow() >= 0
        )

        self.delete_transaction_button.setEnabled(
            has_selection
        )

    # ==========================================
    # HAPUS TRANSAKSI
    # ==========================================
    def delete_transaction(self):
        row = self.history_table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Pilih transaksi yang ingin dihapus terlebih dahulu."
            )
            return

        transaction_id = self.history_table.item(
            row, 0
        ).data(Qt.ItemDataRole.UserRole)

        transaction_code = self.history_table.item(
            row, 1
        ).text()

        transaction_type = self.history_table.item(
            row, 2
        ).text()

        confirmation = QMessageBox.question(
            self,
            "Konfirmasi Hapus Transaksi",
            (
                f"Apakah Anda yakin ingin menghapus transaksi "
                f"{transaction_code}?\n\n"
                f"Jenis transaksi: {transaction_type}\n\n"
                "Stok produk akan disesuaikan kembali sesuai "
                "transaksi yang dihapus."
            ),
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if confirmation != QMessageBox.StandardButton.Yes:
            return

        result = self.controller.delete_transaction(
            transaction_id
        )

        if result["success"]:
            QMessageBox.information(
                self,
                "Berhasil",
                result["message"]
            )

            self.load_transactions()
            self.load_products()

        else:
            QMessageBox.warning(
                self,
                "Gagal Menghapus Transaksi",
                result["message"]
            )
