from services import ReportService


class DashboardController:

    def __init__(self):
        self.report_service = ReportService()

    def get_summary(self):
        try:
            summary = self.report_service.get_dashboard_summary()

            return {
                "success": True,
                "message": "Data dashboard berhasil diambil.",
                "data": summary
            }

        except Exception as error:
            return {
                "success": False,
                "message": str(error),
                "data": None
            }

    def get_stock_movement_history(self):
        try:
            data = self.report_service.get_stock_movement_history()

            return {
                "success": True,
                "message": "Riwayat pergerakan stok berhasil diambil.",
                "data": data
            }

        except Exception as error:
            return {
                "success": False,
                "message": str(error),
                "data": None
            }
    def get_monthly_transaction_report(self):
        try:
            data = self.report_service.get_monthly_transaction_report()

            return {
                "success": True,
                "message": "Data transaksi bulanan berhasil diambil.",
                "data": data
            }

        except Exception as error:
            return {
                "success": False,
                "message": str(error),
                "data": None
            }