from services import ProductService


class ProductController:
    def __init__(self):
        self.service = ProductService()

    def add_product(self, name, sku, purchase_price, selling_price,
                    stock, min_stock, category_id, supplier_id):
        try:
            product = self.service.add_product(
                name, sku, purchase_price, selling_price,
                stock, min_stock, category_id, supplier_id
            )
            return {"success": True, "message": "Produk berhasil ditambahkan.", "data": product}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def get_all_products(self):
        try:
            data = self.service.get_all_products()
            return {"success": True, "message": "Data produk berhasil diambil.", "data": data}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def get_product(self, product_id):
        try:
            data = self.service.get_product(product_id)
            return {"success": True, "message": "Data produk berhasil diambil.", "data": data}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def update_product(self, product_id, **kwargs):
        try:
            product = self.service.get_product(product_id)

            allowed_fields = {
                "name",
                "sku",
                "purchase_price",
                "selling_price",
                "stock",
                "min_stock",
                "category_id",
                "supplier_id"
            }

            unknown_fields = set(kwargs) - allowed_fields

            if unknown_fields:
                raise ValueError(
                    f"Field tidak dikenal: {unknown_fields}"
                )

            for field, value in kwargs.items():
                setattr(product, field, value)

            updated = self.service.update_product(product)

            return {
                "success": True,
                "message": "Produk berhasil diperbarui.",
                "data": updated
            }

        except Exception as error:
            return {
                "success": False,
                "message": str(error),
                "data": None
            }
        
    def delete_product(self, product_id):
        try:
            self.service.delete_product(product_id)
            return {"success": True, "message": "Produk berhasil dihapus.", "data": None}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def search_product(self, keyword):
        try:
            data = self.service.search_product(keyword)
            return {"success": True, "message": "Pencarian selesai.", "data": data}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def get_low_stock_products(self):
        try:
            data = self.service.get_low_stock_products()
            return {"success": True, "message": "Data stok rendah berhasil diambil.", "data": data}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}