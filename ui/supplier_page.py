
from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QTableWidget, QTableWidgetItem,
    QMessageBox, QHeaderView, QDialog, QFormLayout,
    QLineEdit, QTextEdit, QDialogButtonBox
)
from PySide6.QtCore import Qt

from controllers import SupplierController


class SupplierForm(QDialog):
    def __init__(self, parent=None, supplier=None):
        super().__init__(parent)

        self.setWindowTitle(
            "Ubah Supplier" if supplier else "Tambah Supplier"
        )
        self.setMinimumWidth(420)

        self.setStyleSheet("""
            QDialog {
                background-color: white;
                color: #1e293b;
            }

            QLabel {
                color: #1e293b;
                background-color: transparent;
            }

            QLineEdit, QTextEdit {
                background-color: white;
                color: #1e293b;
                border: 1px solid #cbd5e1;
                border-radius: 5px;
                padding: 7px;
            }

            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 8px 15px;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }
        """)

        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.name_input = QLineEdit()
        self.phone_input = QLineEdit()
        self.email_input = QLineEdit()
        self.address_input = QTextEdit()
        self.address_input.setFixedHeight(90)

        form.addRow("Nama Supplier:", self.name_input)
        form.addRow("Nomor Telepon:", self.phone_input)
        form.addRow("Email:", self.email_input)
        form.addRow("Alamat:", self.address_input)

        layout.addLayout(form)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save |
            QDialogButtonBox.StandardButton.Cancel
        )

        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        layout.addWidget(buttons)

        if supplier:
            self.name_input.setText(supplier.name)
            self.phone_input.setText(supplier.phone or "")
            self.email_input.setText(supplier.email or "")
            self.address_input.setPlainText(
                supplier.address or ""
            )

    def get_data(self):
        return {
            "name": self.name_input.text().strip(),
            "phone": self.phone_input.text().strip(),
            "email": self.email_input.text().strip(),
            "address": self.address_input.toPlainText().strip()
        }


class SupplierPage(QWidget):
    def __init__(self):
        super().__init__()

        self.controller = SupplierController()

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
                color: white;
            }

            QPushButton#deleteButton:hover {
                background-color: #b91c1c;
            }

            QPushButton#deleteButton:disabled {
                background-color: #94a3b8;
                color: #e2e8f0;
            }

            QLineEdit, QTextEdit {
                background-color: white;
                color: #1e293b;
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
        """)

        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(18)

        title = QLabel("Manajemen Supplier")
        title.setObjectName("pageTitle")

        description = QLabel(
            "Kelola informasi pemasok barang inventaris."
        )
        description.setStyleSheet("color: #64748b;")

        layout.addWidget(title)
        layout.addWidget(description)

        button_layout = QHBoxLayout()

        self.add_button = QPushButton("+ Tambah Supplier")
        self.edit_button = QPushButton("Ubah Supplier")
        self.delete_button = QPushButton("Hapus Supplier")
        self.delete_button.setObjectName("deleteButton")
        self.refresh_button = QPushButton("Refresh")

        self.edit_button.setEnabled(False)
        self.delete_button.setEnabled(False)

        self.add_button.clicked.connect(self.add_supplier)
        self.edit_button.clicked.connect(self.edit_supplier)
        self.delete_button.clicked.connect(self.delete_supplier)
        self.refresh_button.clicked.connect(self.load_data)

        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.edit_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addStretch()
        button_layout.addWidget(self.refresh_button)

        layout.addLayout(button_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels([
            "ID Supplier",
            "Nama Supplier",
            "Telepon",
            "Email",
            "Alamat"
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
            QHeaderView.ResizeMode.Stretch
        )

        self.table.itemSelectionChanged.connect(
            self.on_selection_changed
        )

        layout.addWidget(self.table)

        self.total_label = QLabel("Total supplier: 0")
        self.total_label.setStyleSheet("color: #64748b;")
        layout.addWidget(self.total_label)

    def on_selection_changed(self):
        selected = self.table.currentRow() >= 0
        self.edit_button.setEnabled(selected)
        self.delete_button.setEnabled(selected)

    def load_data(self):
        result = self.controller.get_all_suppliers()

        if not result["success"]:
            QMessageBox.warning(
                self, "Gagal", result["message"]
            )
            return

        suppliers = result["data"]
        self.table.setRowCount(0)

        for supplier in suppliers:
            row = self.table.rowCount()
            self.table.insertRow(row)

            id_item = QTableWidgetItem(
                str(supplier.supplier_id)
            )
            id_item.setData(
                Qt.ItemDataRole.UserRole,
                supplier.supplier_id
            )

            self.table.setItem(row, 0, id_item)
            self.table.setItem(
                row, 1, QTableWidgetItem(supplier.name)
            )
            self.table.setItem(
                row, 2, QTableWidgetItem(supplier.phone or "")
            )
            self.table.setItem(
                row, 3, QTableWidgetItem(supplier.email or "")
            )
            self.table.setItem(
                row, 4, QTableWidgetItem(supplier.address or "")
            )

        self.total_label.setText(
            f"Total supplier: {len(suppliers)}"
        )

    def get_selected_supplier(self):
        row = self.table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self, "Peringatan",
                "Pilih supplier terlebih dahulu."
            )
            return None

        supplier_id = self.table.item(
            row, 0
        ).data(Qt.ItemDataRole.UserRole)

        return supplier_id

    def add_supplier(self):
        dialog = SupplierForm(self)

        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        data = dialog.get_data()

        result = self.controller.add_supplier(
            data["name"],
            data["phone"],
            data["email"],
            data["address"]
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

    def edit_supplier(self):
        supplier_id = self.get_selected_supplier()

        if supplier_id is None:
            return

        row = self.table.currentRow()

        # Ambil data dari tabel untuk mengisi formulir
        from models import Supplier

        supplier = Supplier(
            supplier_id=supplier_id,
            name=self.table.item(row, 1).text(),
            phone=self.table.item(row, 2).text(),
            email=self.table.item(row, 3).text(),
            address=self.table.item(row, 4).text()
        )

        dialog = SupplierForm(self, supplier)

        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        data = dialog.get_data()

        result = self.controller.update_supplier(
            supplier_id,
            data["name"],
            data["phone"],
            data["email"],
            data["address"]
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

    def delete_supplier(self):
        supplier_id = self.get_selected_supplier()

        if supplier_id is None:
            return

        row = self.table.currentRow()
        name = self.table.item(row, 1).text()

        answer = QMessageBox.question(
            self,
            "Konfirmasi Hapus",
            f"Yakin ingin menghapus supplier '{name}'?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        result = self.controller.delete_supplier(supplier_id)

        if result["success"]:
            QMessageBox.information(
                self, "Berhasil", result["message"]
            )
            self.load_data()
        else:
            QMessageBox.warning(
                self, "Gagal", result["message"]
            )
