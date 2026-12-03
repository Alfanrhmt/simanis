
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
            # Ambil seluruh produk dan stok saat ini
            products = connection.execute("""
                SELECT
                    product_id,
                    name,
                    stock
                FROM products
                ORDER BY name ASC
            """).fetchall()

            # Ambil pergerakan stok setiap produk berdasarkan tanggal
            rows = connection.execute("""
                SELECT
                    td.product_id,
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

                GROUP BY
                    td.product_id,
                    DATE(t.transaction_date)

                ORDER BY transaction_day ASC
            """).fetchall()

            if not rows:
                return []

            # Kumpulan seluruh tanggal transaksi
            dates = sorted(set(
                row["transaction_day"]
                for row in rows
            ))

            # Tambahkan satu tanggal sebelum transaksi pertama
            first_date = date.fromisoformat(dates[0])
            previous_date = (
                first_date - timedelta(days=1)
            ).isoformat()

            all_dates = [previous_date] + dates

            # Kelompokkan transaksi berdasarkan produk dan tanggal
            movements = {}

            for row in rows:
                product_id = row["product_id"]
                transaction_day = row["transaction_day"]

                if product_id not in movements:
                    movements[product_id] = {}

                movements[product_id][transaction_day] = {
                    "masuk": row["total_masuk"] or 0,
                    "keluar": row["total_keluar"] or 0
                }

            result = []

            for product in products:
                product_id = product["product_id"]
                current_stock = product["stock"]

                product_movements = movements.get(
                    product_id, {}
                )

                # Hitung stok awal sebelum transaksi pertama
                total_masuk = sum(
                    item["masuk"]
                    for item in product_movements.values()
                )

                total_keluar = sum(
                    item["keluar"]
                    for item in product_movements.values()
                )

                opening_stock = (
                    current_stock - total_masuk + total_keluar
                )

                running_stock = opening_stock
                points = []

                # Titik stok sebelum transaksi pertama
                points.append({
                    "date": previous_date,
                    "stock": running_stock
                })

                # Hitung stok pada setiap tanggal
                for transaction_day in dates:
                    movement = product_movements.get(
                        transaction_day,
                        {"masuk": 0, "keluar": 0}
                    )

                    running_stock += movement["masuk"]
                    running_stock -= movement["keluar"]

                    points.append({
                        "date": transaction_day,
                        "stock": running_stock
                    })

                result.append({
                    "product_id": product_id,
                    "name": product["name"],
                    "points": points
                })

            return {
                "dates": all_dates,
                "products": result
            }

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