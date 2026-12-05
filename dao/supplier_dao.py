
from typing import Optional

from dao.base_dao import BaseDAO
from database.connection import get_connection
from models import Supplier


class SupplierDAO(BaseDAO[Supplier]):

    def _to_object(self, row) -> Supplier:
        return Supplier(
            supplier_id=row["supplier_id"],
            name=row["name"],
            phone=row["phone"] or "",
            email=row["email"] or "",
            address=row["address"] or ""
        )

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

    def get_all(self) -> list[Supplier]:
        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT * FROM suppliers
                ORDER BY name
            """).fetchall()

            return self._to_list(rows)

        finally:
            connection.close()

    def get_by_id(self, supplier_id: int) -> Optional[Supplier]:
        connection = get_connection()

        try:
            row = connection.execute("""
                SELECT * FROM suppliers
                WHERE supplier_id = ?
            """, (supplier_id,)).fetchone()

            return self._to_optional(row)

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
