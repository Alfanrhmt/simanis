
from database.connection import get_connection
from models import Transaction


class TransactionDAO:

    def add(self, transaction):
        if transaction.transaction_type not in ("MASUK", "KELUAR"):
            raise ValueError("Jenis transaksi tidak valid.")

        if not transaction.details:
            raise ValueError("Transaksi belum memiliki detail produk.")

        if transaction.user_id is None:
            raise ValueError("Pengguna transaksi harus ditentukan.")

        transaction.calculateTotal()

        connection = get_connection()

        try:
            cursor = connection.execute("""
                INSERT INTO transactions (
                    transaction_code,
                    transaction_type,
                    transaction_date,
                    user_id,
                    notes,
                    total
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                transaction.transaction_code,
                transaction.transaction_type,
                transaction.transaction_date,
                transaction.user_id,
                transaction.notes,
                transaction.total
            ))

            transaction_id = cursor.lastrowid

            for detail in transaction.details:

                product_id = detail["product_id"]
                quantity = detail["quantity"]
                unit_price = detail["unit_price"]
                subtotal = detail["subtotal"]

                product = connection.execute("""
                    SELECT stock FROM products
                    WHERE product_id = ?
                """, (product_id,)).fetchone()

                if product is None:
                    raise ValueError(
                        f"Produk ID {product_id} tidak ditemukan."
                    )

                current_stock = product["stock"]

                if transaction.transaction_type == "KELUAR":
                    if current_stock < quantity:
                        raise ValueError(
                            f"Stok produk ID {product_id} tidak mencukupi."
                        )

                    new_stock = current_stock - quantity

                else:
                    new_stock = current_stock + quantity

                connection.execute("""
                    INSERT INTO transaction_details (
                        transaction_id,
                        product_id,
                        quantity,
                        unit_price,
                        subtotal
                    )
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    transaction_id,
                    product_id,
                    quantity,
                    unit_price,
                    subtotal
                ))

                connection.execute("""
                    UPDATE products
                    SET stock = ?
                    WHERE product_id = ?
                """, (new_stock, product_id))

            connection.commit()

            transaction.transaction_id = transaction_id

            return transaction

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_all(self):
        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT
                    t.*,
                    u.full_name
                FROM transactions t
                JOIN users u ON t.user_id = u.user_id
                ORDER BY t.transaction_id DESC
            """).fetchall()

            return [dict(row) for row in rows]

        finally:
            connection.close()

    def get_details(self, transaction_id):
        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT
                    td.*,
                    p.name AS product_name,
                    p.sku
                FROM transaction_details td
                JOIN products p
                    ON td.product_id = p.product_id
                WHERE td.transaction_id = ?
            """, (transaction_id,)).fetchall()

            return [dict(row) for row in rows]

        finally:
            connection.close()

    def get_by_type(self, transaction_type):
        if transaction_type not in ("MASUK", "KELUAR"):
            raise ValueError("Jenis transaksi tidak valid.")

        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT * FROM transactions
                WHERE transaction_type = ?
                ORDER BY transaction_date DESC
            """, (transaction_type,)).fetchall()

            return [dict(row) for row in rows]

        finally:
            connection.close()
    

    def delete(self, transaction_id):
        connection = get_connection()

        try:
            # Ambil transaksi yang akan dihapus
            transaction = connection.execute("""
                SELECT transaction_type
                FROM transactions
                WHERE transaction_id = ?
            """, (transaction_id,)).fetchone()

            if transaction is None:
                raise ValueError("Transaksi tidak ditemukan.")

            transaction_type = transaction["transaction_type"]

            # Ambil semua detail transaksi
            details = connection.execute("""
                SELECT product_id, quantity
                FROM transaction_details
                WHERE transaction_id = ?
            """, (transaction_id,)).fetchall()

            # Kembalikan stok setiap produk
            for detail in details:
                product_id = detail["product_id"]
                quantity = detail["quantity"]

                product = connection.execute("""
                    SELECT stock
                    FROM products
                    WHERE product_id = ?
                """, (product_id,)).fetchone()

                if product is None:
                    raise ValueError(
                        f"Produk ID {product_id} tidak ditemukan."
                    )

                if transaction_type == "MASUK":
                    new_stock = product["stock"] - quantity

                    if new_stock < 0:
                        raise ValueError(
                            "Transaksi tidak dapat dihapus karena "
                            "stok produk tidak mencukupi untuk "
                            "mengembalikan kondisi sebelumnya."
                        )

                else:
                    new_stock = product["stock"] + quantity

                connection.execute("""
                    UPDATE products
                    SET stock = ?
                    WHERE product_id = ?
                """, (new_stock, product_id))

            # Hapus detail transaksi
            connection.execute("""
                DELETE FROM transaction_details
                WHERE transaction_id = ?
            """, (transaction_id,))

            # Hapus transaksi utama
            connection.execute("""
                DELETE FROM transactions
                WHERE transaction_id = ?
            """, (transaction_id,))

            connection.commit()

            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    
    def get_stock_movement_history(self):
        connection = get_connection()

        try:
            # Total stok saat ini dari seluruh produk
            current_stock = connection.execute("""
                SELECT COALESCE(SUM(stock), 0) AS total_stock
                FROM products
            """).fetchone()["total_stock"]

            # Jumlah barang masuk dan keluar per tanggal
            rows = connection.execute("""
                SELECT
                    DATE(t.transaction_date) AS transaction_day,
                    SUM(
                        CASE
                            WHEN t.transaction_type = 'MASUK'
                            THEN td.quantity
                            ELSE 0
                        END
                    ) AS total_masuk,
                    SUM(
                        CASE
                            WHEN t.transaction_type = 'KELUAR'
                            THEN td.quantity
                            ELSE 0
                        END
                    ) AS total_keluar
                FROM transactions t
                JOIN transaction_details td
                    ON t.transaction_id = td.transaction_id
                GROUP BY DATE(t.transaction_date)
                ORDER BY DATE(t.transaction_date) ASC
            """).fetchall()

            movements = [
                {
                    "date": row["transaction_day"],
                    "masuk": row["total_masuk"] or 0,
                    "keluar": row["total_keluar"] or 0
                }
                for row in rows
            ]

            return {
                "current_stock": current_stock,
                "movements": movements
            }

        finally:
            connection.close()