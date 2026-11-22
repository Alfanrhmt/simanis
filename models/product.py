
from dataclasses import dataclass
from typing import Optional


@dataclass
class Product:
    product_id: Optional[int] = None
    name: str = ""
    sku: str = ""
    purchase_price: float = 0.0
    selling_price: float = 0.0
    stock: int = 0
    min_stock: int = 0
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None

    def updateStock(self, quantity, transaction_type):
        if quantity <= 0:
            raise ValueError("Jumlah stok harus lebih dari 0.")

        if transaction_type == "MASUK":
            self.stock += quantity

        elif transaction_type == "KELUAR":
            if quantity > self.stock:
                raise ValueError("Stok barang tidak mencukupi.")

            self.stock -= quantity

        else:
            raise ValueError("Jenis transaksi tidak valid.")

    def isLowStock(self):
        return self.stock <= self.min_stock

    def getProductInfo(self):
        return {
            "product_id": self.product_id,
            "name": self.name,
            "sku": self.sku,
            "purchase_price": self.purchase_price,
            "selling_price": self.selling_price,
            "stock": self.stock,
            "min_stock": self.min_stock,
            "category_id": self.category_id,
            "supplier_id": self.supplier_id
        }
