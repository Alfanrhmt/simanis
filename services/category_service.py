
from dao import CategoryDAO
import sqlite3


class CategoryService:

    def __init__(self):
        self.dao = CategoryDAO()

    def add_category(self, name, description=""):
        name = name.strip()

        if not name:
            raise ValueError("Nama kategori wajib diisi.")

        category = self.dao.get_all()

        if any(c.name.lower() == name.lower() for c in category):
            raise ValueError("Kategori sudah terdaftar.")

        from models import Category

        new_category = Category(
            name=name,
            description=description.strip()
        )

        try:
            return self.dao.add(new_category)
        except sqlite3.IntegrityError as error:
            raise ValueError("Kategori sudah digunakan.") from error

    def get_all_categories(self):
        return self.dao.get_all()

    def update_category(self, category_id, name, description=""):
        name = name.strip()

        if not name:
            raise ValueError("Nama kategori wajib diisi.")

        category = self.dao.get_by_id(category_id)

        if category is None:
            raise ValueError("Kategori tidak ditemukan.")

        existing = self.dao.get_all()

        if any(
            c.category_id != category_id
            and c.name.lower() == name.lower()
            for c in existing
        ):
            raise ValueError("Nama kategori sudah digunakan.")

        category.updateCategory(name, description)

        try:
            return self.dao.update(category)
        except sqlite3.IntegrityError as error:
            raise ValueError("Kategori sudah digunakan.") from error

    def delete_category(self, category_id):
        if self.dao.get_by_id(category_id) is None:
            raise ValueError("Kategori tidak ditemukan.")

        try:
            return self.dao.delete(category_id)
        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Kategori tidak dapat dihapus karena masih digunakan produk."
            ) from error
