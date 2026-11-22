from services import SupplierService


class SupplierController:
    def __init__(self):
        self.service = SupplierService()

    def add_supplier(self, name, phone="", email="", address=""):
        try:
            supplier = self.service.add_supplier(name, phone, email, address)
            return {"success": True, "message": "Supplier berhasil ditambahkan.", "data": supplier}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def get_all_suppliers(self):
        try:
            data = self.service.get_all_suppliers()
            return {"success": True, "message": "Data supplier berhasil diambil.", "data": data}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def update_supplier(self, supplier_id, name, phone="", email="", address=""):
        try:
            self.service.update_supplier(supplier_id, name, phone, email, address)
            return {"success": True, "message": "Supplier berhasil diperbarui.", "data": None}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def delete_supplier(self, supplier_id):
        try:
            self.service.delete_supplier(supplier_id)
            return {"success": True, "message": "Supplier berhasil dihapus.", "data": None}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}