from services import ReportService


class ReportController:
    def __init__(self):
        self.service = ReportService()

    def get_dashboard_summary(self):
        try:
            data = self.service.get_dashboard_summary()
            return {"success": True, "message": "Ringkasan berhasil diambil.", "data": data}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def get_inventory_report(self):
        try:
            data = self.service.get_inventory_report()
            return {"success": True, "message": "Laporan inventaris berhasil diambil.", "data": data}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def get_low_stock_report(self):
        try:
            data = self.service.get_low_stock_report()
            return {"success": True, "message": "Laporan stok rendah berhasil diambil.", "data": data}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}

    def get_transaction_report(self, transaction_type=None):
        try:
            data = self.service.get_transaction_report(transaction_type)
            return {"success": True, "message": "Laporan transaksi berhasil diambil.", "data": data}
        except Exception as error:
            return {"success": False, "message": str(error), "data": None}