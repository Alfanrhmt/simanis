
from database.connection import get_connection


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
