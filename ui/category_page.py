
from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QTableWidget, QTableWidgetItem,
    QMessageBox, QInputDialog, QHeaderView
)
from PySide6.QtCore import Qt

from controllers import CategoryController


class CategoryPage(QWidget):
    def __init__(self):
        super().__init__()

        self.controller = CategoryController()

        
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
        border: 1px solid #e2e8f0;
        border-radius: 7px;
        gridline-color: #e2e8f0;
        selection-background-color: #dbeafe;
        selection-color: #1e293b;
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

    QTableWidget::item:focus {
        background-color: #bfdbfe;
        color: #1e3a8a;
    }

    QTableWidget::item:hover {
        background-color: #eff6ff;
        color: #1e293b;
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

    QPushButton#deleteButton {
        background-color: #dc2626;
        color: white;
    }

    QPushButton#deleteButton:hover {
        background-color: #b91c1c;
    }

    QLineEdit, QTextEdit, QPlainTextEdit {
        background-color: white;
        color: #1e293b;
        border: 1px solid #cbd5e1;
        border-radius: 5px;
        padding: 7px;
        selection-background-color: #2563eb;
        selection-color: white;
    }

    QInputDialog, QMessageBox {
        background-color: #ffffff;
        color: #1e293b;
    }

    QInputDialog QLabel, QMessageBox QLabel {
        color: #1e293b;
        background-color: transparent;
    }

    QInputDialog QLineEdit, QInputDialog QTextEdit {
        background-color: white;
        color: #1e293b;
        border: 1px solid #cbd5e1;
        padding: 7px;
    }

    QInputDialog QPushButton, QMessageBox QPushButton {
        background-color: #2563eb;
        color: white;
        min-width: 75px;
        padding: 7px 12px;
        border-radius: 5px;
    }

    QInputDialog QPushButton:hover,
    QMessageBox QPushButton:hover {
        background-color: #1d4ed8;
    }
""")

        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(18)

        title = QLabel("Manajemen Kategori")
        title.setObjectName("pageTitle")

        description = QLabel(
            "Kelola kategori barang inventaris SIMANIS."
        )
        description.setStyleSheet("color: #64748b;")

        layout.addWidget(title)
        layout.addWidget(description)

        # Tombol operasi
        button_layout = QHBoxLayout()

        self.add_button = QPushButton("+ Tambah Kategori")
        self.edit_button = QPushButton("Ubah Kategori")
        self.delete_button = QPushButton("Hapus Kategori")
        self.delete_button.setObjectName("deleteButton")
        self.refresh_button = QPushButton("Refresh")

        self.add_button.clicked.connect(self.add_category)
        self.edit_button.clicked.connect(self.edit_category)
        self.delete_button.clicked.connect(self.delete_category)
        self.refresh_button.clicked.connect(self.load_data)

        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.edit_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addStretch()
        button_layout.addWidget(self.refresh_button)

        layout.addLayout(button_layout)

        # Tabel kategori
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels([
            "ID Kategori",
            "Nama Kategori",
            "Deskripsi"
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
        self.table.itemSelectionChanged.connect(
           self.on_selection_changed
        )

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.table.verticalHeader().setVisible(False)

        layout.addWidget(self.table)

        self.total_label = QLabel("Total kategori: 0")
        self.total_label.setStyleSheet("color: #64748b;")

        layout.addWidget(self.total_label)

    def load_data(self):
        result = self.controller.get_all_categories()

        if not result["success"]:
            QMessageBox.warning(
                self,
                "Gagal",
                result["message"]
            )
            return

        categories = result["data"]

        self.table.setRowCount(0)

        for category in categories:
            row = self.table.rowCount()
            self.table.insertRow(row)

            id_item = QTableWidgetItem(
                str(category.category_id)
            )
            id_item.setData(
                Qt.ItemDataRole.UserRole,
                category.category_id
            )

            self.table.setItem(row, 0, id_item)
            self.table.setItem(
                row, 1,
                QTableWidgetItem(category.name)
            )
            self.table.setItem(
                row, 2,
                QTableWidgetItem(category.description or "")
            )

        self.total_label.setText(
            f"Total kategori: {len(categories)}"
        )

    def get_selected_category(self):
        row = self.table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Pilih kategori terlebih dahulu."
            )
            return None

        category_id = self.table.item(0, 0)

        # Ambil ID dari baris yang dipilih
        category_id = self.table.item(row, 0).data(
            Qt.ItemDataRole.UserRole
        )

        name = self.table.item(row, 1).text()
        description = self.table.item(row, 2).text()

        return category_id, name, description

    

    def add_category(self):
        name, ok = QInputDialog.getText(
            self,
            "Tambah Kategori",
            "Nama kategori:"
        )

        if not ok:
            return

        description, ok = QInputDialog.getMultiLineText(
            self,
            "Tambah Kategori",
            "Deskripsi kategori:"
        )

        if not ok:
            return

        result = self.controller.add_category(
            name, description
        )

        if result["success"]:
            QMessageBox.information(
                self,
                "Berhasil",
                result["message"]
            )
            self.load_data()
        else:
            QMessageBox.warning(
                self,
                "Gagal",
                result["message"]
            )

    def edit_category(self):
        selected = self.get_selected_category()

        if selected is None:
            return

        category_id, old_name, old_description = selected

        name, ok = QInputDialog.getText(
            self,
            "Ubah Kategori",
            "Nama kategori:",
            text=old_name
        )

        if not ok:
            return

        description, ok = QInputDialog.getMultiLineText(
            self,
            "Ubah Kategori",
            "Deskripsi kategori:",
            old_description
        )

        if not ok:
            return

        result = self.controller.update_category(
            category_id,
            name,
            description
        )

        if result["success"]:
            QMessageBox.information(
                self,
                "Berhasil",
                result["message"]
            )
            self.load_data()
        else:
            QMessageBox.warning(
                self,
                "Gagal",
                result["message"]
            )

    def delete_category(self):
        selected = self.get_selected_category()

        if selected is None:
            return

        category_id, name, _ = selected

        answer = QMessageBox.question(
            self,
            "Konfirmasi Hapus",
            f"Apakah Anda yakin ingin menghapus kategori '{name}'?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        result = self.controller.delete_category(category_id)

        if result["success"]:
            QMessageBox.information(
                self,
                "Berhasil",
                result["message"]
            )
            self.load_data()
        else:
            QMessageBox.warning(
                self,
                "Gagal",
                result["message"]
            )

    def on_selection_changed(self):
        row = self.table.currentRow()

        if row >= 0:
            self.edit_button.setEnabled(True)
            self.delete_button.setEnabled(True)
        else:
            self.edit_button.setEnabled(False)
            self.delete_button.setEnabled(False)