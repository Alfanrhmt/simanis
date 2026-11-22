
from dao import ProductDAO, CategoryDAO, SupplierDAO
from models import Product
import sqlite3


class ProductService:

    def __init__(self):
        self.dao = ProductDAO()
        self.category_dao = CategoryDAO()
        self.supplier_dao = SupplierDAO()

    def validate_product(self, product):
        if not product.name.strip():
            raise ValueError("Nama produk wajib diisi.")

        if not product.sku.strip():
            raise ValueError("SKU produk wajib diisi.")

        if product.purchase_price < 0 or product.selling_price < 0:
            raise ValueError("Harga tidak boleh negatif.")

        if product.stock < 0 or product.min_stock < 0:
            raise ValueError("Stok tidak boleh negatif.")

        if self.category_dao.get_by_id(product.category_id) is None:
            raise ValueError("Kategori tidak ditemukan.")

        if self.supplier_dao.get_by_id(product.supplier_id) is None:
            raise ValueError("Supplier tidak ditemukan.")

    def check_sku(self, sku, exclude_id=None):
        products = self.dao.get_all()

        for product in products:
            if (
                product.sku.lower() == sku.lower()
                and product.product_id != exclude_id
            ):
                raise ValueError("SKU sudah digunakan.")

    def add_product(
        self, name, sku, purchase_price, selling_price,
        stock, min_stock, category_id, supplier_id
    ):
        product = Product(
            name=name.strip(),
            sku=sku.strip(),
            purchase_price=purchase_price,
            selling_price=selling_price,
            stock=stock,
            min_stock=min_stock,
            category_id=category_id,
            supplier_id=supplier_id
        )

        self.validate_product(product)
        self.check_sku(product.sku)

        try:
            return self.dao.add(product)
        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Produk gagal disimpan. Periksa SKU dan relasi data."
            ) from error

    def get_all_products(self):
        return self.dao.get_all()

    def get_product(self, product_id):
        product = self.dao.get_by_id(product_id)

        if product is None:
            raise ValueError("Produk tidak ditemukan.")

        return product

    def update_product(self, product):
        self.get_product(product.product_id)

        self.validate_product(product)
        self.check_sku(product.sku, product.product_id)

        try:
            return self.dao.update(product)
        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Produk gagal diperbarui. Periksa SKU dan relasi data."
            ) from error

    def delete_product(self, product_id):
        self.get_product(product_id)

        try:
            return self.dao.delete(product_id)
        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Produk tidak dapat dihapus karena memiliki riwayat transaksi."
            ) from error

    def search_product(self, keyword):
        return self.dao.search(keyword.strip())

    def get_low_stock_products(self):
        return self.dao.get_low_stock()
