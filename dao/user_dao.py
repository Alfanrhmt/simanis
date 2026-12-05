
from typing import Optional

from dao.base_dao import BaseDAO
from database.connection import get_connection
from models import User
from utils.security import hash_password


class UserDAO(BaseDAO[User]):

    def _to_object(self, row) -> User:
        return User(
            user_id=row["user_id"],
            username=row["username"],
            password_hash=row["password_hash"],
            full_name=row["full_name"],
            role=row["role"]
        )

    def add(self, user, password):
        connection = get_connection()

        try:
            cursor = connection.execute("""
                INSERT INTO users (
                    username, password_hash, full_name, role
                )
                VALUES (?, ?, ?, ?)
            """, (
                user.username,
                hash_password(password),
                user.full_name,
                user.role
            ))

            connection.commit()
            user.user_id = cursor.lastrowid

            return user

        finally:
            connection.close()

    def get_all(self) -> list[User]:
        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT * FROM users ORDER BY full_name
            """).fetchall()

            return self._to_list(rows)

        finally:
            connection.close()

    def get_by_username(self, username: str) -> Optional[User]:
        connection = get_connection()

        try:
            row = connection.execute("""
                SELECT * FROM users
                WHERE username = ?
            """, (username,)).fetchone()

            return self._to_optional(row)

        finally:
            connection.close()

    def authenticate(self, username, password):
        user = self.get_by_username(username)

        if user and user.login(password):
            return user

        return None

    def update(self, user):
        connection = get_connection()

        try:
            cursor = connection.execute("""
                UPDATE users
                SET username = ?,
                    full_name = ?,
                    role = ?
                WHERE user_id = ?
            """, (
                user.username,
                user.full_name,
                user.role,
                user.user_id
            ))

            connection.commit()
            return cursor.rowcount > 0

        finally:
            connection.close()

    def update_password(self, user_id, new_password):
        if len(new_password) < 8:
            raise ValueError(
                "Password minimal harus 8 karakter."
            )

        connection = get_connection()

        try:
            cursor = connection.execute("""
                UPDATE users
                SET password_hash = ?
                WHERE user_id = ?
            """, (
                hash_password(new_password),
                user_id
            ))

            connection.commit()
            return cursor.rowcount > 0

        finally:
            connection.close()

    def delete(self, user_id):
        connection = get_connection()

        try:
            cursor = connection.execute("""
                DELETE FROM users
                WHERE user_id = ?
            """, (user_id,))

            connection.commit()
            return cursor.rowcount > 0

        finally:
            connection.close()
