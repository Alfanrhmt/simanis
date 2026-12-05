
from typing import Optional

from dao.base_dao import BaseDAO
from database.connection import get_connection
from models import Category


class CategoryDAO(BaseDAO[Category]):

    def _to_object(self, row) -> Category:
        return Category(
            category_id=row["category_id"],
            name=row["name"],
            description=row["description"] or ""
        )

    def add(self, category):
        connection = get_connection()

        try:
            cursor = connection.execute("""
                INSERT INTO categories (name, description)
                VALUES (?, ?)
            """, (
                category.name,
                category.description
            ))

            connection.commit()
            category.category_id = cursor.lastrowid

            return category

        finally:
            connection.close()

    def get_all(self) -> list[Category]:
        connection = get_connection()

        try:
            rows = connection.execute(
                "SELECT * FROM categories ORDER BY name"
            ).fetchall()

            return self._to_list(rows)

        finally:
            connection.close()

    def get_by_id(self, category_id: int) -> Optional[Category]:
        connection = get_connection()

        try:
            row = connection.execute("""
                SELECT * FROM categories
                WHERE category_id = ?
            """, (category_id,)).fetchone()

            return self._to_optional(row)

        finally:
            connection.close()

    def update(self, category):
        connection = get_connection()

        try:
            cursor = connection.execute("""
                UPDATE categories
                SET name = ?, description = ?
                WHERE category_id = ?
            """, (
                category.name,
                category.description,
                category.category_id
            ))

            connection.commit()
            return cursor.rowcount > 0

        finally:
            connection.close()

    def delete(self, category_id):
        connection = get_connection()

        try:
            cursor = connection.execute("""
                DELETE FROM categories
                WHERE category_id = ?
            """, (category_id,))

            connection.commit()
            return cursor.rowcount > 0

        finally:
            connection.close()
