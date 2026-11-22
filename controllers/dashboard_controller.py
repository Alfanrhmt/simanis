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