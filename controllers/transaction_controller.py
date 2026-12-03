
from services import TransactionService


class TransactionController:
    def __init__(self):
        self.service = TransactionService()

    def create_transaction(
        self,
        transaction_code,
        transaction_type,
        user_id,
        details,
        notes="",
        transaction_date=""
    ):
        try:
            transaction = self.service.create_transaction(
                transaction_code,
                transaction_type,
                user_id,
                details,
                notes,
                transaction_date
            )

            return {
                "success": True,
                "message": "Transaksi berhasil dibuat.",
                "data": transaction
            }

        except Exception as error:
            return {
                "success": False,
                "message": str(error),
                "data": None
            }

    def get_all_transactions(self):
        try:
            data = self.service.get_all_transactions()

            return {
                "success": True,
                "message": "Data transaksi berhasil diambil.",
                "data": data
            }

        except Exception as error:
            return {
                "success": False,
                "message": str(error),
                "data": None
            }

    def get_transaction_details(self, transaction_id):
        try:
            data = self.service.get_transaction_details(
                transaction_id
            )

            return {
                "success": True,
                "message": "Detail transaksi berhasil diambil.",
                "data": data
            }

        except Exception as error:
            return {
                "success": False,
                "message": str(error),
                "data": None
            }


    def delete_transaction(self, transaction_id):
        try:
            self.service.delete_transaction(transaction_id)

            return {
                "success": True,
                "message": "Transaksi berhasil dihapus dan stok telah diperbarui.",
                "data": True
            }

        except Exception as error:
            return {
                "success": False,
                "message": str(error),
                "data": None
            }
