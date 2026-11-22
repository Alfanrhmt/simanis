
from dao import SupplierDAO
from models import Supplier
import sqlite3


class SupplierService:

    def __init__(self):
        self.dao = SupplierDAO()

    def add_supplier(self, name, phone="", email="", address=""):
        name = name.strip()

        if not name:
            raise ValueError("Nama supplier wajib diisi.")

        supplier = Supplier(
            name=name,
            phone=phone.strip(),
            email=email.strip(),
            address=address.strip()
        )

        return self.dao.add(supplier)

    def get_all_suppliers(self):
        return self.dao.get_all()

    def update_supplier(
        self, supplier_id, name, phone="", email="", address=""
    ):
        if not name.strip():
            raise ValueError("Nama supplier wajib diisi.")

        supplier = self.dao.get_by_id(supplier_id)

        if supplier is None:
            raise ValueError("Supplier tidak ditemukan.")

        supplier.updateSupplier(
            name, phone, email, address
        )

        return self.dao.update(supplier)

    def delete_supplier(self, supplier_id):
        if self.dao.get_by_id(supplier_id) is None:
            raise ValueError("Supplier tidak ditemukan.")

        try:
            return self.dao.delete(supplier_id)
        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Supplier tidak dapat dihapus karena masih digunakan produk."
            ) from error
