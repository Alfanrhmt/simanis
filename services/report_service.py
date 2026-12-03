
from database.connection import get_connection
from datetime import date, timedelta

class ReportService:

    def get_dashboard_summary(self):
        connection = get_connection()

        try:
            total_products = connection.execute("""
                SELECT COUNT(*) FROM products
            """).fetchone()[0]

            total_categories = connection.execute("""
                SELECT COUNT(*) FROM categories
            """).fetchone()[0]

            total_suppliers = connection.execute("""
                SELECT COUNT(*) FROM suppliers
            """).fetchone()[0]

            total_users = connection.execute("""
                SELECT COUNT(*) FROM users
            """).fetchone()[0]

            total_stock = connection.execute("""
                SELECT COALESCE(SUM(stock), 0)
                FROM products
            """).fetchone()[0]

            total_transactions = connection.execute("""
                SELECT COUNT(*) FROM transactions
            """).fetchone()[0]

            low_stock = connection.execute("""
                SELECT COUNT(*) FROM products
                WHERE stock <= min_stock
            """).fetchone()[0]

            return {
                "total_products": total_products,
                "total_categories": total_categories,
                "total_suppliers": total_suppliers,
                "total_users": total_users,
                "total_stock": total_stock,
                "total_transactions": total_transactions,
                "low_stock": low_stock
            }

        finally:
            connection.close()

    def get_inventory_report(self):
        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT
                    p.product_id,
                    p.name,
                    p.sku,
                    c.name AS category_name,
                    s.name AS supplier_name,
                    p.stock,
                    p.min_stock,
                    CASE
                        WHEN p.stock <= p.min_stock
                        THEN 'Stok Rendah'
                        ELSE 'Stok Aman'
                    END AS stock_status
                FROM products p
                JOIN categories c
                    ON p.category_id = c.category_id
                JOIN suppliers s
                    ON p.supplier_id = s.supplier_id
                ORDER BY p.name
            """).fetchall()

            return [dict(row) for row in rows]

        finally:
            connection.close()

    def get_low_stock_report(self):
        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT
                    p.name,
                    p.sku,
                    p.stock,
                    p.min_stock,
                    c.name AS category_name
                FROM products p
                JOIN categories c
                    ON p.category_id = c.category_id
                WHERE p.stock <= p.min_stock
                ORDER BY p.stock ASC
            """).fetchall()

            return [dict(row) for row in rows]

        finally:
            connection.close()

    def get_transaction_report(self, transaction_type=None):
        connection = get_connection()

        try:
            query = """
                SELECT
                    t.transaction_code,
                    t.transaction_type,
                    t.transaction_date,
                    u.full_name,
                    t.notes,
                    t.total
                FROM transactions t
                JOIN users u ON t.user_id = u.user_id
            """

            parameters = ()

            if transaction_type is not None:
                if transaction_type not in ("MASUK", "KELUAR"):
                    raise ValueError("Jenis transaksi tidak valid.")

                query += " WHERE t.transaction_type = ?"
                parameters = (transaction_type,)

            query += " ORDER BY t.transaction_date DESC"

            rows = connection.execute(
                query, parameters
            ).fetchall()

            return [dict(row) for row in rows]

        finally:
            connection.close()

    def get_stock_movement_history(self):
        connection = get_connection()

        try:
            # Mengambil total stok saat ini
            current_stock = connection.execute("""
                SELECT COALESCE(SUM(stock), 0)
                FROM products
            """).fetchone()[0]

            # Mengambil jumlah barang masuk dan keluar per tanggal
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

            movements = []

            total_masuk = sum(
                row["total_masuk"] or 0 for row in rows
            )

            total_keluar = sum(
                row["total_keluar"] or 0 for row in rows
            )

            # Menghitung stok sebelum transaksi pertama
            opening_stock = (
                current_stock - total_masuk + total_keluar
            )

            if rows:
                first_date = date.fromisoformat(
                    rows[0]["transaction_day"]
                )

                previous_date = (
                    first_date - timedelta(days=1)
                )

                movements.append({
                    "date": previous_date.isoformat(),
                    "stock": opening_stock,
                    "masuk": 0,
                    "keluar": 0
                })

            running_stock = opening_stock

            # Menghitung perubahan stok setiap tanggal
            for row in rows:
                masuk = row["total_masuk"] or 0
                keluar = row["total_keluar"] or 0

                running_stock += masuk
                running_stock -= keluar

                movements.append({
                    "date": row["transaction_day"],
                    "stock": running_stock,
                    "masuk": masuk,
                    "keluar": keluar
                })

            return movements

        finally:
            connection.close()
    
    def get_monthly_transaction_report(self):
        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT
                    strftime('%Y-%m', t.transaction_date) AS month,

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

                WHERE date(t.transaction_date) >=
                    date('now', 'start of month', '-5 months')

                GROUP BY strftime('%Y-%m', t.transaction_date)
                ORDER BY month ASC
            """).fetchall()

            return [dict(row) for row in rows]

        finally:
            connection.close()