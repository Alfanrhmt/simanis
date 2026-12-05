
from typing import Optional

from dao.base_dao import BaseDAO
from database.connection import get_connection
from models import Product


class ProductDAO(BaseDAO[Product]):

    def add(self, product):
        connection = get_connection()

        try:
            cursor = connection.execute("""
                INSERT INTO products (
                    name, sku, purchase_price, selling_price,
                    stock, min_stock, category_id, supplier_id
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                product.name,
                product.sku,
                product.purchase_price,
                product.selling_price,
                product.stock,
                product.min_stock,
                product.category_id,
                product.supplier_id
            ))

            connection.commit()
            product.product_id = cursor.lastrowid

            return product

        finally:
            connection.close()

    def get_all(self) -> list[Product]:
        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT * FROM products
                ORDER BY name
            """).fetchall()

            return self._to_list(rows)

        finally:
            connection.close()

    def _to_object(self, row) -> Product:
        return Product(
            product_id=row["product_id"],
            name=row["name"],
            sku=row["sku"],
            purchase_price=row["purchase_price"],
            selling_price=row["selling_price"],
            stock=row["stock"],
            min_stock=row["min_stock"],
            category_id=row["category_id"],
            supplier_id=row["supplier_id"]
        )

    def get_by_id(self, product_id: int) -> Optional[Product]:
        connection = get_connection()

        try:
            row = connection.execute("""
                SELECT * FROM products
                WHERE product_id = ?
            """, (product_id,)).fetchone()

            return self._to_optional(row)

        finally:
            connection.close()

    def update(self, product):
        connection = get_connection()

        try:
            cursor = connection.execute("""
                UPDATE products
                SET name = ?,
                    sku = ?,
                    purchase_price = ?,
                    selling_price = ?,
                    stock = ?,
                    min_stock = ?,
                    category_id = ?,
                    supplier_id = ?
                WHERE product_id = ?
            """, (
                product.name,
                product.sku,
                product.purchase_price,
                product.selling_price,
                product.stock,
                product.min_stock,
                product.category_id,
                product.supplier_id,
                product.product_id
            ))

            connection.commit()
            return cursor.rowcount > 0

        finally:
            connection.close()

    def delete(self, product_id):
        connection = get_connection()

        try:
            cursor = connection.execute("""
                DELETE FROM products
                WHERE product_id = ?
            """, (product_id,))

            connection.commit()
            return cursor.rowcount > 0

        finally:
            connection.close()

    def search(self, keyword: str) -> list[Product]:
        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT * FROM products
                WHERE name LIKE ? OR sku LIKE ?
                ORDER BY name
            """, (
                f"%{keyword}%",
                f"%{keyword}%"
            )).fetchall()

            return self._to_list(rows)

        finally:
            connection.close()

    def get_low_stock(self) -> list[Product]:
        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT * FROM products
                WHERE stock <= min_stock
                ORDER BY stock ASC
            """).fetchall()

            return self._to_list(rows)

        finally:
            connection.close()
