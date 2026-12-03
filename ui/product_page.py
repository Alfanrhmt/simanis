
from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QTableWidget, QTableWidgetItem,
    QMessageBox, QHeaderView, QDialog, QFormLayout,
    QLineEdit, QComboBox, QDoubleSpinBox, QSpinBox,
    QDialogButtonBox
)
from PySide6.QtCore import Qt

from controllers import (
    ProductController,
    CategoryController,
    SupplierController
)


class ProductForm(QDialog):
    def __init__(self, parent=None, categories=None,
                 suppliers=None, product=None):
        super().__init__(parent)

        self.setWindowTitle(
            "Ubah Produk" if product else "Tambah Produk"
        )
        self.setMinimumWidth(450)

        self.setStyleSheet("""
            QDialog {
                background-color: white;
                color: #1e293b;
            }

            QLabel {
                color: #1e293b;
                background-color: transparent;
            }

            QLineEdit, QComboBox,
            QDoubleSpinBox, QSpinBox {
                background-color: white;
                color: #1e293b;
                border: 1px solid #cbd5e1;
                border-radius: 5px;
                padding: 7px;
            }

            QLineEdit:focus, QComboBox:focus,
            QDoubleSpinBox:focus, QSpinBox:focus {
                border: 1px solid #2563eb;
            }

            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 8px 15px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }

            QPushButton:pressed {
                background-color: #1e40af;
            }

            QPushButton:disabled {
                background-color: #94a3b8;
                color: #e2e8f0;
            }
        """)

        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.name_input = QLineEdit()
        self.sku_input = QLineEdit()

        self.purchase_price_input = QDoubleSpinBox()
        self.purchase_price_input.setMaximum(999999999999)
        self.purchase_price_input.setDecimals(2)

        self.selling_price_input = QDoubleSpinBox()
        self.selling_price_input.setMaximum(999999999999)
        self.selling_price_input.setDecimals(2)

        self.stock_input = QSpinBox()
        self.stock_input.setMaximum(999999999)

        self.min_stock_input = QSpinBox()
        self.min_stock_input.setMaximum(999999999)

        self.category_input = QComboBox()
        self.supplier_input = QComboBox()

        for category in categories or []:
            self.category_input.addItem(
                category.name,
                category.category_id
            )

        for supplier in suppliers or []:
            self.supplier_input.addItem(
                supplier.name,
                supplier.supplier_id
            )

        form.addRow("Nama Produk:", self.name_input)
        form.addRow("SKU:", self.sku_input)
        form.addRow("Harga Beli:", self.purchase_price_input)
        form.addRow("Harga Jual:", self.selling_price_input)
        form.addRow("Stok:", self.stock_input)
        form.addRow("Stok Minimum:", self.min_stock_input)
        form.addRow("Kategori:", self.category_input)
        form.addRow("Supplier:", self.supplier_input)

        layout.addLayout(form)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save |
            QDialogButtonBox.StandardButton.Cancel
        )

        buttons.accepted.connect(self.validate_form)
        buttons.rejected.connect(self.reject)

        layout.addWidget(buttons)

        if product:
            self.name_input.setText(product.name)
            self.sku_input.setText(product.sku)

            self.purchase_price_input.setValue(
                product.purchase_price
            )
            self.selling_price_input.setValue(
                product.selling_price
            )

            self.stock_input.setValue(product.stock)
            self.min_stock_input.setValue(product.min_stock)

            self.category_input.setCurrentIndex(
                self.category_input.findData(product.category_id)
            )

            self.supplier_input.setCurrentIndex(
                self.supplier_input.findData(product.supplier_id)
            )

    def validate_form(self):
        if not self.name_input.text().strip():
            QMessageBox.warning(
                self, "Peringatan",
                "Nama produk wajib diisi."
            )
            return

        if not self.sku_input.text().strip():
            QMessageBox.warning(
                self, "Peringatan",
                "SKU produk wajib diisi."
            )
            return

        if self.category_input.currentIndex() < 0:
            QMessageBox.warning(
                self, "Peringatan",
                "Pilih kategori produk."
            )
            return

        if self.supplier_input.currentIndex() < 0:
            QMessageBox.warning(
                self, "Peringatan",
                "Pilih supplier produk."
            )
            return

        self.accept()

    def get_data(self):
        return {
            "name": self.name_input.text().strip(),
            "sku": self.sku_input.text().strip(),
            "purchase_price": self.purchase_price_input.value(),
            "selling_price": self.selling_price_input.value(),
            "stock": self.stock_input.value(),
            "min_stock": self.min_stock_input.value(),
            "category_id": self.category_input.currentData(),
            "supplier_id": self.supplier_input.currentData()
        }


class ProductPage(QWidget):
    def __init__(self):
        super().__init__()

        self.controller = ProductController()
        self.category_controller = CategoryController()
        self.supplier_controller = SupplierController()

        self.categories = []
        self.suppliers = []

        self.setStyleSheet("""
            QWidget {
                background-color: #f4f6f9;
                color: #1e293b;
                font-family: Segoe UI;
                font-size: 13px;
            }

            QLabel#pageTitle {
                font-size: 25px;
                font-weight: bold;
                color: #1e293b;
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

            QPushButton#deleteButton {
                background-color: #dc2626;
            }

            QPushButton#deleteButton:hover {
                background-color: #b91c1c;
            }

            QLineEdit {
                background-color: white;
                color: #1e293b;
                border: 1px solid #cbd5e1;
                border-radius: 5px;
                padding: 8px;
            }
        """)

        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(18)

        title = QLabel("Manajemen Produk")
        title.setObjectName("pageTitle")

        description = QLabel(
            "Kelola data produk inventaris SIMANIS."
        )
        description.setStyleSheet("color: #64748b;")

        layout.addWidget(title)
        layout.addWidget(description)

        button_layout = QHBoxLayout()

        self.add_button = QPushButton("+ Tambah Produk")
        self.edit_button = QPushButton("Ubah Produk")
        self.delete_button = QPushButton("Hapus Produk")
        self.delete_button.setObjectName("deleteButton")
        self.refresh_button = QPushButton("Refresh")

        self.edit_button.setEnabled(False)
        self.delete_button.setEnabled(False)

        self.add_button.clicked.connect(self.add_product)
        self.edit_button.clicked.connect(self.edit_product)
        self.delete_button.clicked.connect(self.delete_product)
        self.refresh_button.clicked.connect(self.load_data)

        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.edit_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addStretch()
        button_layout.addWidget(self.refresh_button)

        layout.addLayout(button_layout)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Cari berdasarkan nama produk atau SKU..."
        )
        self.search_input.textChanged.connect(self.search_product)

        layout.addWidget(self.search_input)

        self.table = QTableWidget()
        self.table.setColumnCount(9)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "SKU",
            "Nama Produk",
            "Kategori",
            "Supplier",
            "Harga Beli",
            "Harga Jual",
            "Stok",
            "Stok Minimum"
        ])

        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )

        self.table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.table.setFocusPolicy(
            Qt.FocusPolicy.StrongFocus
        )

        self.table.verticalHeader().setVisible(False)

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )

        self.table.horizontalHeader().setStretchLastSection(True)

        self.table.itemSelectionChanged.connect(
            self.on_selection_changed
        )

        layout.addWidget(self.table)

        self.total_label = QLabel("Total produk: 0")
        self.total_label.setStyleSheet("color: #64748b;")

        layout.addWidget(self.total_label)

    def load_reference_data(self):
        category_result = (
            self.category_controller.get_all_categories()
        )

        supplier_result = (
            self.supplier_controller.get_all_suppliers()
        )

        if not category_result["success"]:
            QMessageBox.warning(
                self, "Gagal",
                category_result["message"]
            )
            return False

        if not supplier_result["success"]:
            QMessageBox.warning(
                self, "Gagal",
                supplier_result["message"]
            )
            return False

        self.categories = category_result["data"]
        self.suppliers = supplier_result["data"]

        return True

    def load_data(self):
        if not self.load_reference_data():
            return

        result = self.controller.get_all_products()

        if not result["success"]:
            QMessageBox.warning(
                self, "Gagal", result["message"]
            )
            return

        self.display_products(result["data"])

    def display_products(self, products):
        category_map = {
            category.category_id: category.name
            for category in self.categories
        }

        supplier_map = {
            supplier.supplier_id: supplier.name
            for supplier in self.suppliers
        }

        self.table.setRowCount(0)

        for product in products:
            row = self.table.rowCount()
            self.table.insertRow(row)

            id_item = QTableWidgetItem(
                str(product.product_id)
            )

            id_item.setData(
                Qt.ItemDataRole.UserRole,
                product.product_id
            )

            values = [
                id_item,
                QTableWidgetItem(product.sku),
                QTableWidgetItem(product.name),
                QTableWidgetItem(
                    category_map.get(product.category_id, "-")
                ),
                QTableWidgetItem(
                    supplier_map.get(product.supplier_id, "-")
                ),
                QTableWidgetItem(
                    f"Rp {product.purchase_price:,.2f}"
                ),
                QTableWidgetItem(
                    f"Rp {product.selling_price:,.2f}"
                ),
                QTableWidgetItem(str(product.stock)),
                QTableWidgetItem(str(product.min_stock))
            ]

            for column, item in enumerate(values):
                self.table.setItem(row, column, item)

            if product.isLowStock():
                for item in values:
                    item.setForeground(Qt.GlobalColor.red)

        self.total_label.setText(
            f"Total produk: {len(products)}"
        )

    def get_selected_product(self):
        row = self.table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self, "Peringatan",
                "Pilih produk terlebih dahulu."
            )
            return None

        return self.table.item(
            row, 0
        ).data(Qt.ItemDataRole.UserRole)

    def on_selection_changed(self):
        selected = self.table.currentRow() >= 0

        self.edit_button.setEnabled(selected)
        self.delete_button.setEnabled(selected)

    def add_product(self):
        if not self.load_reference_data():
            return

        dialog = ProductForm(
            self,
            self.categories,
            self.suppliers
        )

        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        data = dialog.get_data()

        result = self.controller.add_product(
            data["name"],
            data["sku"],
            data["purchase_price"],
            data["selling_price"],
            data["stock"],
            data["min_stock"],
            data["category_id"],
            data["supplier_id"]
        )

        if result["success"]:
            QMessageBox.information(
                self, "Berhasil", result["message"]
            )
            self.load_data()
        else:
            QMessageBox.warning(
                self, "Gagal", result["message"]
            )

    def edit_product(self):
        product_id = self.get_selected_product()

        if product_id is None:
            return

        if not self.load_reference_data():
            return

        result = self.controller.get_product(product_id)

        if not result["success"]:
            QMessageBox.warning(
                self, "Gagal", result["message"]
            )
            return

        dialog = ProductForm(
            self,
            self.categories,
            self.suppliers,
            result["data"]
        )

        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        data = dialog.get_data()

        result = self.controller.update_product(
            product_id,
            **data
        )

        if result["success"]:
            QMessageBox.information(
                self, "Berhasil", result["message"]
            )
            self.load_data()
        else:
            QMessageBox.warning(
                self, "Gagal", result["message"]
            )

    def delete_product(self):
        product_id = self.get_selected_product()

        if product_id is None:
            return

        row = self.table.currentRow()
        name = self.table.item(row, 2).text()

        answer = QMessageBox.question(
            self,
            "Konfirmasi Hapus",
            f"Yakin ingin menghapus produk '{name}'?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        result = self.controller.delete_product(product_id)

        if result["success"]:
            QMessageBox.information(
                self, "Berhasil", result["message"]
            )
            self.load_data()
        else:
            QMessageBox.warning(
                self, "Gagal", result["message"]
            )

    def search_product(self):
        keyword = self.search_input.text().strip()

        result = self.controller.search_product(keyword)

        if not result["success"]:
            QMessageBox.warning(
                self, "Gagal", result["message"]
            )
            return

        self.display_products(result["data"])
