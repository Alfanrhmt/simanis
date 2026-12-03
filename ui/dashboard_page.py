
from PySide6.QtWidgets import (
    QWidget, QLabel, QVBoxLayout,
    QHBoxLayout, QFrame, QPushButton,
    QMessageBox
)
from PySide6.QtCore import Qt, QPointF, QRectF
from PySide6.QtGui import (
    QPainter, QPen, QColor, QFont, QPainterPath
)

from controllers import DashboardController


class StockMovementChart(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.data = []
        self.setMinimumHeight(400)

    def set_data(self, data):
        self.data = data
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.fillRect(self.rect(), QColor("#ffffff"))

        if not self.data:
            painter.setPen(QColor("#64748b"))
            painter.drawText(
                self.rect(),
                Qt.AlignCenter,
                "Belum ada riwayat transaksi."
            )
            return

        width = self.width()
        height = self.height()

        left = 75
        right = width - 30
        top = 45
        bottom = height - 65

        chart_width = right - left
        chart_height = bottom - top

        values = [item["stock"] for item in self.data]

        minimum = min(values)
        maximum = max(values)

        padding = (
            (maximum - minimum) * 0.15
            if maximum != minimum
            else max(1, abs(maximum) * 0.1)
        )

        minimum -= padding
        maximum += padding

        painter.setPen(QColor("#475569"))
        painter.setFont(QFont("Segoe UI", 9))
        painter.drawText(10, 22, "Total Stok (unit)")

        # Garis dan angka sumbu Y
        for i in range(6):
            value = maximum - (
                (maximum - minimum) * i / 5
            )

            y = top + chart_height * i / 5

            painter.setPen(QPen(QColor("#e2e8f0"), 1))
            painter.drawLine(
                int(left), int(y),
                int(right), int(y)
            )

            painter.setPen(QColor("#64748b"))
            painter.drawText(
                QRectF(5, y - 10, 60, 20),
                Qt.AlignRight | Qt.AlignVCenter,
                str(round(value))
            )

        # Posisi titik grafik
        points = []
        count = len(self.data)

        for index, item in enumerate(self.data):

            x = (
                left + chart_width / 2
                if count == 1
                else left + chart_width * index / (count - 1)
            )

            y = bottom - (
                (item["stock"] - minimum)
                / (maximum - minimum)
                * chart_height
            )

            points.append(QPointF(x, y))

        # Garis grafik
        if len(points) > 1:
            path = QPainterPath()
            path.moveTo(points[0])

            for point in points[1:]:
                path.lineTo(point)

            painter.setPen(
                QPen(
                    QColor("#2563eb"),
                    3,
                    Qt.SolidLine,
                    Qt.RoundCap,
                    Qt.RoundJoin
                )
            )
            painter.drawPath(path)

        # Titik dan nilai stok
        for index, point in enumerate(points):
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor("#2563eb"))
            painter.drawEllipse(point, 5, 5)

            painter.setPen(QColor("#1e293b"))
            painter.setFont(QFont("Segoe UI", 8))
            painter.drawText(
                QRectF(
                    point.x() - 25,
                    point.y() - 25,
                    50,
                    18
                ),
                Qt.AlignCenter,
                str(self.data[index]["stock"])
            )

        # Label tanggal
        label_count = min(count, 6)

        painter.setPen(QColor("#64748b"))
        painter.setFont(QFont("Segoe UI", 8))

        for i in range(label_count):
            index = (
                0 if label_count == 1
                else round(i * (count - 1) / (label_count - 1))
            )

            x = points[index].x()
            transaction_date = self.data[index]["date"]

            try:
                parts = transaction_date.split("-")
                date_label = f"{parts[2]}/{parts[1]}"
            except (IndexError, AttributeError):
                date_label = transaction_date

            painter.drawText(
                QRectF(x - 35, bottom + 12, 70, 25),
                Qt.AlignCenter,
                date_label
            )

        painter.setPen(QColor("#475569"))
        painter.drawText(
            QRectF(left, height - 25, chart_width, 20),
            Qt.AlignCenter,
            "Tanggal Transaksi"
        )


class DashboardPage(QWidget):

    def __init__(self):
        super().__init__()

        self.controller = DashboardController()

        self.setStyleSheet("""
            QWidget {
                background-color: #f4f6f9;
                color: #1e293b;
                font-family: Segoe UI;
            }

            QLabel#pageTitle {
                font-size: 25px;
                font-weight: bold;
                color: #1e293b;
            }

            QFrame#chartCard {
                background-color: white;
                border: 1px solid #e2e8f0;
                border-radius: 10px;
            }

            QLabel#chartTitle {
                color: #1e293b;
                font-size: 18px;
                font-weight: bold;
            }

            QLabel#chartSubtitle {
                color: #64748b;
                font-size: 12px;
            }

            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                padding: 9px 15px;
                border-radius: 5px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }
        """)

        self.setup_ui()
        self.load_data()

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(20)

        # Header
        header = QHBoxLayout()

        title = QLabel("Dashboard")
        title.setObjectName("pageTitle")

        refresh_button = QPushButton("Refresh Data")
        refresh_button.clicked.connect(self.load_data)

        header.addWidget(title)
        header.addStretch()
        header.addWidget(refresh_button)

        main_layout.addLayout(header)

        # Grafik
        chart_card = QFrame()
        chart_card.setObjectName("chartCard")

        chart_layout = QVBoxLayout(chart_card)
        chart_layout.setContentsMargins(20, 20, 20, 15)
        chart_layout.setSpacing(10)

        chart_title = QLabel("Grafik Pergerakan Total Stok")
        chart_title.setObjectName("chartTitle")

        chart_subtitle = QLabel(
            "Perubahan stok masuk dan keluar berdasarkan tanggal transaksi"
        )
        chart_subtitle.setObjectName("chartSubtitle")

        self.stock_chart = StockMovementChart()

        chart_layout.addWidget(chart_title)
        chart_layout.addWidget(chart_subtitle)
        chart_layout.addWidget(self.stock_chart)

        main_layout.addWidget(chart_card)

        main_layout.addStretch()

    def load_data(self):

        result = self.controller.get_stock_movement_history()

        if not result["success"]:
            QMessageBox.warning(
                self,
                "Gagal Memuat Grafik",
                result["message"]
            )
            return

        self.stock_chart.set_data(result["data"])
