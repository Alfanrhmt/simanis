
from database.connection import get_connection
from models import Supplier


class SupplierDAO:

    def add(self, supplier):
        connection = get_connection()

        try:
            cursor = connection.execute("""
                INSERT INTO suppliers
                (name, phone, email, address)
                VALUES (?, ?, ?, ?)
            """, (
                supplier.name,
                supplier.phone,
                supplier.email,
                supplier.address
            ))

            connection.commit()
            supplier.supplier_id = cursor.lastrowid

            return supplier

        finally:
            connection.close()

    def get_all(self):
        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT * FROM suppliers
                ORDER BY name
            """).fetchall()

            return [
                Supplier(
                    supplier_id=row["supplier_id"],
                    name=row["name"],
                    phone=row["phone"] or "",
                    email=row["email"] or "",
                    address=row["address"] or ""
                )
                for row in rows
            ]

        finally:
            connection.close()

    def get_by_id(self, supplier_id):
        connection = get_connection()

        try:
            row = connection.execute("""
                SELECT * FROM suppliers
                WHERE supplier_id = ?
            """, (supplier_id,)).fetchone()

            if row is None:
                return None

            return Supplier(
                supplier_id=row["supplier_id"],
                name=row["name"],
                phone=row["phone"] or "",
                email=row["email"] or "",
                address=row["address"] or ""
            )

        finally:
            connection.close()

    def update(self, supplier):
        connection = get_connection()

        try:
            cursor = connection.execute("""
                UPDATE suppliers
                SET name = ?, phone = ?, email = ?, address = ?
                WHERE supplier_id = ?
            """, (
                supplier.name,
                supplier.phone,
                supplier.email,
                supplier.address,
                supplier.supplier_id
            ))

            connection.commit()
            return cursor.rowcount > 0

        finally:
            connection.close()

    def delete(self, supplier_id):
        connection = get_connection()

        try:
            cursor = connection.execute("""
                DELETE FROM suppliers
                WHERE supplier_id = ?
            """, (supplier_id,))

            connection.commit()
            return cursor.rowcount > 0

        finally:
            connection.close()
