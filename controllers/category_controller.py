from services import CategoryService


class CategoryController:
    def __init__(self):
        self.service = CategoryService()

    def add_category(self, name, description=""):
        try:
            category = self.service.add_category(name, description)
            return {"success": True, "message": "Kategori berhasil ditambahkan.", "data": category}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def get_all_categories(self):
        try:
            data = self.service.get_all_categories()
            return {"success": True, "message": "Data kategori berhasil diambil.", "data": data}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def update_category(self, category_id, name, description=""):
        try:
            self.service.update_category(category_id, name, description)
            return {"success": True, "message": "Kategori berhasil diperbarui.", "data": None}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def delete_category(self, category_id):
        try:
            self.service.delete_category(category_id)
            return {"success": True, "message": "Kategori berhasil dihapus.", "data": None}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}