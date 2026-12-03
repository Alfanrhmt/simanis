
from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QFormLayout, QLineEdit,
    QComboBox, QSpinBox, QDoubleSpinBox,
    QTextEdit, QTableWidget, QTableWidgetItem,
    QMessageBox, QHeaderView, QGroupBox
)
from PySide6.QtCore import Qt

from controllers import TransactionController
from dao import ProductDAO


class TransactionPage(QWidget):
    def __init__(self, user):
        super().__init__()

        self.user = user
        self.controller = TransactionController()
        self.product_dao = ProductDAO()

        self.products = []
        self.transaction_details = []

        self.setup_ui()
        self.load_products()
        self.load_transactions()

    def setup_ui(self):
        layout = QVBoxLayout(self)

        title = QLabel("Manajemen Transaksi")
        title.setObjectName("pageTitle")
        layout.addWidget(title)

        # =========================
        # FORM TRANSAKSI
        # =========================
        form_group = QGroupBox("Input Transaksi")
        form_layout = QVBoxLayout(form_group)

        form = QFormLayout()

        self.code_input = QLineEdit()
        self.code_input.setPlaceholderText("Contoh: TRX-001")

        self.type_input = QComboBox()
        self.type_input.addItems(["MASUK", "KELUAR"])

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

        form.addRow("Kode Transaksi:", self.code_input)
        form.addRow("Jenis Transaksi:", self.type_input)
        form.addRow("Produk:", self.product_input)
        form.addRow("Jumlah:", self.quantity_input)
        form.addRow("Harga Satuan:", self.price_input)
        form.addRow("Catatan:", self.notes_input)

        form_layout.addLayout(form)

        self.type_input.currentTextChanged.connect(
            self.update_price
        )

        self.product_input.currentIndexChanged.connect(
            self.update_price
        )

        add_detail_button = QPushButton("Tambah Produk")
        add_detail_button.clicked.connect(self.add_detail)

        form_layout.addWidget(add_detail_button)

        # =========================
        # TABEL DETAIL
        # =========================
        self.detail_table = QTableWidget()
        self.detail_table.setColumnCount(5)
        self.detail_table.setHorizontalHeaderLabels([
            "ID Produk", "Nama Produk", "Jumlah",
            "Harga Satuan", "Subtotal"
        ])

        self.detail_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.detail_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        form_layout.addWidget(self.detail_table)

        self.total_label = QLabel("Total: Rp 0")
        self.total_label.setStyleSheet(
            "font-size: 16px; font-weight: bold;"
        )

        form_layout.addWidget(self.total_label)

        remove_button = QPushButton("Hapus Produk Terpilih")
        remove_button.clicked.connect(self.remove_detail)

        save_button = QPushButton("Simpan Transaksi")
        save_button.clicked.connect(self.save_transaction)

        button_layout = QHBoxLayout()
        button_layout.addWidget(remove_button)
        button_layout.addWidget(save_button)

        form_layout.addLayout(button_layout)

        layout.addWidget(form_group)

        # =========================
        # RIWAYAT TRANSAKSI
        # =========================
        history_title = QLabel("Riwayat Transaksi")
        history_title.setStyleSheet(
            "font-size: 18px; font-weight: bold;"
        )

        layout.addWidget(history_title)

        self.history_table = QTableWidget()
        self.history_table.setColumnCount(6)
        self.history_table.setHorizontalHeaderLabels([
            "ID", "Kode Transaksi", "Jenis",
            "Tanggal", "Pengguna", "Total"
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

        layout.addWidget(self.history_table)

        detail_button = QPushButton("Lihat Detail Transaksi")
        detail_button.clicked.connect(self.show_transaction_details)

        layout.addWidget(detail_button)

    # =========================
    # DATA PRODUK
    # =========================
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

    # =========================
    # DETAIL TRANSAKSI
    # =========================
    def add_detail(self):
        product_id = self.product_input.currentData()

        if product_id is None:
            QMessageBox.warning(
                self, "Peringatan",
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
                self, "Stok Tidak Cukup",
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
                    self, "Stok Tidak Cukup",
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
                self, "Peringatan",
                "Pilih produk yang ingin dihapus."
            )
            return

        self.transaction_details.pop(row)
        self.refresh_detail_table()

    # =========================
    # SIMPAN TRANSAKSI
    # =========================
    def save_transaction(self):
        if not self.transaction_details:
            QMessageBox.warning(
                self, "Peringatan",
                "Tambahkan minimal satu produk."
            )
            return

        result = self.controller.create_transaction(
            self.code_input.text(),
            self.type_input.currentText(),
            self.user.user_id,
            self.transaction_details,
            self.notes_input.toPlainText()
        )

        if result["success"]:
            QMessageBox.information(
                self, "Berhasil",
                result["message"]
            )

            self.reset_form()
            self.load_products()
            self.load_transactions()

        else:
            QMessageBox.warning(
                self, "Gagal",
                result["message"]
            )

    def reset_form(self):
        self.code_input.clear()
        self.notes_input.clear()
        self.transaction_details.clear()
        self.detail_table.setRowCount(0)
        self.total_label.setText("Total: Rp 0")
        self.quantity_input.setValue(1)

    # =========================
    # RIWAYAT TRANSAKSI
    # =========================
    def load_transactions(self):
        result = self.controller.get_all_transactions()

        if not result["success"]:
            QMessageBox.warning(
                self, "Gagal",
                result["message"]
            )
            return

        self.history_table.setRowCount(0)

        for transaction in result["data"]:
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
                    row, column, item
                )

    def show_transaction_details(self):
        row = self.history_table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self, "Peringatan",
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
                self, "Gagal",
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
