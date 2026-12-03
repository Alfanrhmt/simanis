
from dao import TransactionDAO, ProductDAO, UserDAO
from models import Transaction
from datetime import date
import sqlite3


class TransactionService:

    def __init__(self):
        self.dao = TransactionDAO()
        self.product_dao = ProductDAO()
        self.user_dao = UserDAO()

    def create_transaction(
        self,
        transaction_code,
        transaction_type,
        user_id,
        details,
        notes="",
        transaction_date=""
    ):
        transaction_code = transaction_code.strip()

        if not transaction_code:
            raise ValueError("Kode transaksi wajib diisi.")

        if transaction_type not in ("MASUK", "KELUAR"):
            raise ValueError("Jenis transaksi tidak valid.")

        # Validasi tanggal transaksi
        transaction_date = transaction_date.strip()

        if not transaction_date:
            raise ValueError("Tanggal transaksi wajib dipilih.")

        try:
            date.fromisoformat(transaction_date)
        except ValueError:
            raise ValueError("Format tanggal transaksi tidak valid.")

        if self.user_dao.get_all() == []:
            raise ValueError("Belum ada pengguna terdaftar.")

        if not any(
            user.user_id == user_id
            for user in self.user_dao.get_all()
        ):
            raise ValueError("Pengguna tidak ditemukan.")

        if not details:
            raise ValueError("Transaksi harus memiliki produk.")

        transaction = Transaction(
            transaction_code=transaction_code,
            transaction_type=transaction_type,
            transaction_date=transaction_date,
            user_id=user_id,
            notes=notes.strip()
        )

        for item in details:
            product_id = item["product_id"]
            quantity = item["quantity"]

            if (
                not isinstance(quantity, int)
                or isinstance(quantity, bool)
                or quantity <= 0
            ):
                raise ValueError(
                    "Jumlah barang harus bilangan bulat positif."
                )

            product = self.product_dao.get_by_id(product_id)

            if product is None:
                raise ValueError(
                    f"Produk ID {product_id} tidak ditemukan."
                )

            if (
                transaction_type == "KELUAR"
                and quantity > product.stock
            ):
                raise ValueError(
                    f"Stok {product.name} tidak mencukupi. "
                    f"Stok tersedia: {product.stock}"
                )

            if transaction_type == "MASUK":
                unit_price = item.get(
                    "unit_price", product.purchase_price
                )
            else:
                unit_price = item.get(
                    "unit_price", product.selling_price
                )

            if (
                not isinstance(unit_price, (int, float))
                or isinstance(unit_price, bool)
                or unit_price < 0
            ):
                raise ValueError("Harga transaksi tidak valid.")

            transaction.addDetail(
                product,
                quantity,
                unit_price
            )

        try:
            return self.dao.add(transaction)

        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Transaksi gagal disimpan. "
                "Periksa kode transaksi dan data terkait."
            ) from error

    def get_all_transactions(self):
        return self.dao.get_all()

    def get_transaction_details(self, transaction_id):
        return self.dao.get_details(transaction_id)

    def get_transactions_by_type(self, transaction_type):
        return self.dao.get_by_type(transaction_type)

    def delete_transaction(self, transaction_id):
        if not transaction_id:
            raise ValueError("ID transaksi tidak valid.")

        try:
            result = self.dao.delete(transaction_id)

            if result:
                return True

            raise ValueError("Transaksi gagal dihapus.")

        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Transaksi tidak dapat dihapus karena masih "
                "memiliki keterkaitan dengan data lain."
            ) from error
