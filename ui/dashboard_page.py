from PySide6.QtWidgets import (
    QWidget, QLabel, QVBoxLayout,
    QHBoxLayout, QFrame, QPushButton,
    QMessageBox, QGridLayout, QStackedWidget,
    QScrollArea, QToolTip
)

from PySide6.QtCore import Qt, QPointF, QRectF

from PySide6.QtGui import (
    QPainter, QPen, QColor, QFont, QPainterPath
)

from controllers import DashboardController



class StockMovementChart(QWidget):

    COLORS = [
        QColor("#2563eb"),
        QColor("#16a34a"),
        QColor("#dc2626"),
        QColor("#9333ea"),
        QColor("#ea580c"),
        QColor("#0891b2"),
        QColor("#c026d3"),
        QColor("#65a30d"),
        QColor("#d97706"),
        QColor("#475569")
    ]

    def __init__(self, parent=None):
        super().__init__(parent)

        self.data = {}
        self.chart_points = []

        self.setMinimumHeight(350)
        self.setMaximumHeight(500)
        self.setMouseTracking(True)

    def set_data(self, data):
        self.data = data if data else {}
        self.chart_points = []
        self.update()

    def paintEvent(self, event):

        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.fillRect(self.rect(), QColor("#ffffff"))

        products = self.data.get("products", [])
        dates = self.data.get("dates", [])

        if not products or not dates:
            painter.setPen(QColor("#64748b"))
            painter.drawText(
                self.rect(),
                Qt.AlignCenter,
                "Belum ada riwayat transaksi stok."
            )
            return

        width = self.width()
        height = self.height()

        left = 75
        right = width - 30
        top = 45
        bottom = height - 105

        chart_width = right - left
        chart_height = bottom - top

        all_values = [
            point["stock"]
            for product in products
            for point in product["points"]
        ]

        minimum = min(all_values)
        maximum = max(all_values)

        padding = (
            (maximum - minimum) * 0.12
            if maximum != minimum
            else max(1, abs(maximum) * 0.1)
        )

        minimum -= padding
        maximum += padding

        # Judul sumbu Y
        painter.setPen(QColor("#475569"))
        painter.setFont(QFont("Segoe UI", 9))
        painter.drawText(10, 22, "Stok Produk (unit)")

        # Garis horizontal dan angka sumbu Y
        for i in range(6):

            value = maximum - (
                (maximum - minimum) * i / 5
            )

            y = top + chart_height * i / 5

            painter.setPen(
                QPen(QColor("#e2e8f0"), 1)
            )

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

        # Gambar garis untuk setiap produk
        self.chart_points = []

        for product_index, product in enumerate(products):

            product_data = product["points"]

            color = self.COLORS[
                product_index % len(self.COLORS)
            ]

            points = []

            for index, item in enumerate(product_data):

                x = (
                    left + chart_width / 2
                    if len(dates) == 1
                    else left + chart_width * index / (len(dates) - 1)
                )

                y = bottom - (
                    (item["stock"] - minimum)
                    / (maximum - minimum)
                    * chart_height
                )

                points.append({
                    "position": QPointF(x, y),
                    "date": item["date"],
                    "stock": item["stock"]
                })

            # Gambar garis produk
            if len(points) > 1:

                path = QPainterPath()
                path.moveTo(points[0]["position"])

                for point in points[1:]:
                    path.lineTo(point["position"])

                painter.setPen(
                    QPen(
                        color,
                        2.5,
                        Qt.SolidLine,
                        Qt.RoundCap,
                        Qt.RoundJoin
                    )
                )
                painter.setBrush(Qt.NoBrush)
                painter.drawPath(path)

            # Gambar titik pada garis
            for point in points:

                painter.setPen(Qt.NoPen)
                painter.setBrush(color)

                painter.drawEllipse(
                    point["position"],
                    3.5,
                    3.5
                )

            self.chart_points.append({
                "name": product["name"],
                "color": color,
                "points": points
            })

        # Label tanggal pada sumbu X
        label_count = min(len(dates), 7)

        painter.setPen(QColor("#64748b"))
        painter.setFont(QFont("Segoe UI", 8))

        for i in range(label_count):

            index = (
                0 if label_count == 1
                else round(
                    i * (len(dates) - 1) / (label_count - 1)
                )
            )

            x = (
                left + chart_width / 2
                if len(dates) == 1
                else left + chart_width * index / (len(dates) - 1)
            )

            transaction_date = dates[index]

            try:
                parts = transaction_date.split("-")
                date_label = f"{parts[2]}/{parts[1]}"
            except (IndexError, AttributeError):
                date_label = transaction_date

            painter.drawText(
                QRectF(x - 35, bottom + 10, 70, 20),
                Qt.AlignCenter,
                date_label
            )

        # Legenda nama produk
        legend_y = height - 55
        legend_x = 25
        column_width = max(150, (width - 50) // 3)

        painter.setFont(QFont("Segoe UI", 8))

        for index, product in enumerate(self.chart_points):

            row = index // 3
            column = index % 3

            x = legend_x + column * column_width
            y = legend_y + row * 23

            painter.setPen(
                QPen(product["color"], 3)
            )

            painter.drawLine(
                x, y + 6,
                x + 20, y + 6
            )

            painter.setPen(QColor("#475569"))

            painter.drawText(
                QRectF(x + 27, y - 3, column_width - 30, 18),
                Qt.AlignLeft | Qt.AlignVCenter,
                painter.fontMetrics().elidedText(
                    product["name"],
                    Qt.ElideRight,
                    column_width - 35
                )
            )

        painter.setPen(QColor("#475569"))
        painter.drawText(
            QRectF(left, height - 20, chart_width, 18),
            Qt.AlignCenter,
            "Tanggal Transaksi"
        )

    def mouseMoveEvent(self, event):

        mouse_x = event.position().x()
        mouse_y = event.position().y()

        nearest_distance = float("inf")
        nearest_info = None

        # Periksa jarak kursor terhadap setiap garis produk
        for product in self.chart_points:

            points = product["points"]

            if len(points) == 1:
                segments = [
                    (points[0], points[0])
                ]
            else:
                segments = zip(
                    points[:-1],
                    points[1:]
                )

            for start, end in segments:

                p1 = start["position"]
                p2 = end["position"]

                dx = p2.x() - p1.x()
                dy = p2.y() - p1.y()

                length_squared = dx * dx + dy * dy

                if length_squared == 0:
                    ratio = 0
                else:
                    ratio = (
                        (mouse_x - p1.x()) * dx
                        + (mouse_y - p1.y()) * dy
                    ) / length_squared

                    ratio = max(0, min(1, ratio))

                closest_x = p1.x() + ratio * dx
                closest_y = p1.y() + ratio * dy

                distance = (
                    (mouse_x - closest_x) ** 2
                    + (mouse_y - closest_y) ** 2
                ) ** 0.5

                if distance < nearest_distance:
                    nearest_distance = distance

                    # Gunakan titik terdekat untuk informasi tooltip
                    selected = (
                        start if ratio < 0.5 else end
                    )

                    nearest_info = {
                        "name": product["name"],
                        "date": selected["date"],
                        "stock": selected["stock"]
                    }

        # Tampilkan tooltip jika kursor dekat dengan garis
        if nearest_info and nearest_distance <= 9:

            tooltip = (
                f"Produk: {nearest_info['name']}\n"
                f"Tanggal: {nearest_info['date']}\n"
                f"Stok: {nearest_info['stock']} unit"
            )

            QToolTip.showText(
                event.globalPosition().toPoint(),
                tooltip,
                self
            )

        else:
            QToolTip.hideText()

        super().mouseMoveEvent(event)

    def leaveEvent(self, event):
        QToolTip.hideText()
        super().leaveEvent(event)



class MonthlyTransactionChart(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.data = []
        self.bar_regions = []

        self.setMinimumHeight(300)
        self.setMaximumHeight(400)
        self.setMouseTracking(True)

    def set_data(self, data):
        self.data = data if data else []
        self.bar_regions = []
        self.update()

    def paintEvent(self, event):

        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.fillRect(self.rect(), QColor("#ffffff"))

        self.bar_regions = []

        if not self.data:
            painter.setPen(QColor("#64748b"))
            painter.drawText(
                self.rect(),
                Qt.AlignCenter,
                "Belum ada transaksi bulanan."
            )
            return

        width = self.width()
        height = self.height()

        left = 65
        right = width - 25
        top = 45
        bottom = height - 75

        chart_width = right - left
        chart_height = bottom - top

        maximum = max(
            max(item["total_masuk"], item["total_keluar"])
            for item in self.data
        )

        maximum = max(maximum * 1.2, 1)

        painter.setFont(QFont("Segoe UI", 9))

        # Garis horizontal dan sumbu Y
        for i in range(6):

            value = maximum * (5 - i) / 5
            y = top + chart_height * i / 5

            painter.setPen(QPen(QColor("#e2e8f0"), 1))
            painter.drawLine(
                int(left), int(y),
                int(right), int(y)
            )

            painter.setPen(QColor("#64748b"))
            painter.drawText(
                QRectF(5, y - 10, 50, 20),
                Qt.AlignRight | Qt.AlignVCenter,
                str(round(value))
            )

        group_width = chart_width / len(self.data)
        bar_width = min(25, group_width * 0.25)

        for index, item in enumerate(self.data):

            center_x = left + group_width * (index + 0.5)

            masuk_height = (
                item["total_masuk"] / maximum
            ) * chart_height

            keluar_height = (
                item["total_keluar"] / maximum
            ) * chart_height

            # Grafik barang masuk
            masuk_x = center_x - bar_width - 2
            masuk_y = bottom - masuk_height

            masuk_rect = QRectF(
                masuk_x,
                masuk_y,
                bar_width,
                masuk_height
            )

            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor("#16a34a"))
            painter.drawRoundedRect(masuk_rect, 3, 3)

            # Simpan area batang barang masuk
            self.bar_regions.append({
                "rect": masuk_rect,
                "month": item["month"],
                "type": "Barang Masuk",
                "total_masuk": item["total_masuk"],
                "total_keluar": item["total_keluar"]
            })

            # Grafik barang keluar
            keluar_x = center_x + 2
            keluar_y = bottom - keluar_height

            keluar_rect = QRectF(
                keluar_x,
                keluar_y,
                bar_width,
                keluar_height
            )

            painter.setBrush(QColor("#dc2626"))
            painter.drawRoundedRect(keluar_rect, 3, 3)

            # Simpan area batang barang keluar
            self.bar_regions.append({
                "rect": keluar_rect,
                "month": item["month"],
                "type": "Barang Keluar",
                "total_masuk": item["total_masuk"],
                "total_keluar": item["total_keluar"]
            })

            # Label bulan
            painter.setPen(QColor("#64748b"))

            painter.drawText(
                QRectF(
                    center_x - group_width / 2,
                    bottom + 12,
                    group_width,
                    25
                ),
                Qt.AlignCenter,
                item["month"]
            )

        # Legenda
        legend_y = height - 25

        painter.setBrush(QColor("#16a34a"))
        painter.drawRect(190, legend_y, 12, 12)

        painter.setPen(QColor("#475569"))
        painter.drawText(
            208, legend_y + 11, "Barang Masuk"
        )

        painter.setBrush(QColor("#dc2626"))
        painter.drawRect(310, legend_y, 12, 12)

        painter.setPen(QColor("#475569"))
        painter.drawText(
            328, legend_y + 11, "Barang Keluar"
        )

    def mouseMoveEvent(self, event):

        mouse_position = event.position()

        selected_bar = None

        # Periksa apakah kursor berada di atas batang grafik
        for bar in self.bar_regions:

            if bar["rect"].contains(mouse_position):
                selected_bar = bar
                break

        if selected_bar:

            tooltip = (
                f"Bulan: {selected_bar['month']}\n"
                f"{selected_bar['type']}\n"
                f"Barang Masuk: {selected_bar['total_masuk']} unit\n"
                f"Barang Keluar: {selected_bar['total_keluar']} unit"
            )

            QToolTip.showText(
                event.globalPosition().toPoint(),
                tooltip,
                self
            )

        else:
            QToolTip.hideText()

        super().mouseMoveEvent(event)

    def leaveEvent(self, event):
        QToolTip.hideText()
        super().leaveEvent(event)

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

            QFrame#chartCard, QFrame#statCard {
                background-color: white;
                border: 1px solid #e2e8f0;
                border-radius: 10px;
            }

            QLabel#chartTitle {
                color: #1e293b;
                font-size: 18px;
                font-weight: bold;
                background-color: transparent;
            }

            QLabel#chartSubtitle {
                color: #64748b;
                font-size: 12px;
                background-color: transparent;
            }

            QLabel#statTitle {
                color: #64748b;
                font-size: 13px;
                background-color: transparent;
            }

            QLabel#statValue {
                color: #1e293b;
                font-size: 27px;
                font-weight: bold;
                background-color: transparent;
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

            QPushButton:pressed {
                background-color: #1e40af;
            }

            QPushButton#chartSwitch {
                background-color: #e2e8f0;
                color: #475569;
            }

            QPushButton#chartSwitch:hover {
                background-color: #cbd5e1;
            }

            QPushButton#chartSwitch:checked {
                background-color: #2563eb;
                color: white;
            }

            QScrollArea {
                border: none;
                background-color: #f4f6f9;
            }

            QScrollBar:vertical {
                background-color: #e2e8f0;
                width: 9px;
                margin: 0px;
                border-radius: 4px;
            }

            QScrollBar::handle:vertical {
                background-color: #94a3b8;
                min-height: 30px;
                border-radius: 4px;
            }

            QScrollBar::handle:vertical:hover {
                background-color: #64748b;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)

        self.setup_ui()
        self.load_data()

    def create_stat_card(self, title, color):

        card = QFrame()
        card.setObjectName("statCard")
        card.setMinimumHeight(115)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 15, 18, 15)

        title_label = QLabel(title)
        title_label.setObjectName("statTitle")

        value_label = QLabel("0")
        value_label.setObjectName("statValue")
        value_label.setStyleSheet(f"color: {color};")

        layout.addWidget(title_label)
        layout.addWidget(value_label)
        layout.addStretch()

        return card, value_label

    def setup_ui(self):

        # Layout utama halaman
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Scroll area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarAlwaysOff
        )

        scroll_area.setVerticalScrollBarPolicy(
            Qt.ScrollBarAsNeeded
        )

        scroll_area.setFrameShape(QFrame.NoFrame)

        # Widget penampung konten
        content_widget = QWidget()

        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(25, 25, 25, 25)
        content_layout.setSpacing(20)

        # Header
        header = QHBoxLayout()

        title = QLabel("Dashboard")
        title.setObjectName("pageTitle")

        refresh_button = QPushButton("Refresh Data")
        refresh_button.clicked.connect(self.load_data)

        header.addWidget(title)
        header.addStretch()
        header.addWidget(refresh_button)

        content_layout.addLayout(header)

        # Statistik
        stats_layout = QGridLayout()
        stats_layout.setSpacing(15)

        product_card, self.total_products_label = (
            self.create_stat_card("📦   Total Produk", "#2563eb")
        )

        supplier_card, self.total_suppliers_label = (
            self.create_stat_card("🚚   Total Supplier", "#16a34a")
        )

        low_stock_card, self.low_stock_label = (
            self.create_stat_card("⚠️   Stok Menipis", "#dc2626")
        )

        stats_layout.addWidget(product_card, 0, 0)
        stats_layout.addWidget(supplier_card, 0, 1)
        stats_layout.addWidget(low_stock_card, 0, 2)

        content_layout.addLayout(stats_layout)

        # Grafik
        chart_card = QFrame()
        chart_card.setObjectName("chartCard")

        chart_layout = QVBoxLayout(chart_card)
        chart_layout.setContentsMargins(20, 15, 20, 15)
        chart_layout.setSpacing(10)

        chart_header = QHBoxLayout()

        self.chart_title = QLabel(
        "Grafik Pergerakan Stok per Produk"
        )

        self.chart_title.setObjectName("chartTitle")

        chart_header.addWidget(self.chart_title)
        chart_header.addStretch()

        # Tombol pergantian grafik
        self.stock_button = QPushButton("Stok per Produk")
        self.stock_button.setObjectName("chartSwitch")
        self.stock_button.setCheckable(True)
        self.stock_button.setChecked(True)

        self.monthly_button = QPushButton("Transaksi Bulanan")
        self.monthly_button.setObjectName("chartSwitch")
        self.monthly_button.setCheckable(True)

        self.stock_button.clicked.connect(
            lambda: self.change_chart(0)
        )

        self.monthly_button.clicked.connect(
            lambda: self.change_chart(1)
        )

        chart_header.addWidget(self.stock_button)
        chart_header.addWidget(self.monthly_button)

        chart_layout.addLayout(chart_header)

        self.chart_subtitle = QLabel(
            "Perubahan stok berdasarkan tanggal transaksi"
        )

        self.chart_subtitle.setObjectName("chartSubtitle")

        chart_layout.addWidget(self.chart_subtitle)

        # Stack dua grafik
        self.chart_stack = QStackedWidget()

        self.stock_chart = StockMovementChart()
        self.monthly_chart = MonthlyTransactionChart()

        self.chart_stack.addWidget(self.stock_chart)
        self.chart_stack.addWidget(self.monthly_chart)

        chart_layout.addWidget(self.chart_stack)

        content_layout.addWidget(chart_card)
        content_layout.addStretch()

        # Masukkan konten ke scroll area
        scroll_area.setWidget(content_widget)

        main_layout.addWidget(scroll_area)


    def change_chart(self, index):

        self.chart_stack.setCurrentIndex(index)

        self.stock_button.setChecked(index == 0)
        self.monthly_button.setChecked(index == 1)

        if index == 0:

            self.chart_title.setText(
                "Grafik Pergerakan Stok per Produk"
            )

            self.chart_subtitle.setText(
                "Setiap garis mewakili satu produk. Arahkan kursor ke garis untuk melihat detail stok."
            )

        else:

            self.chart_title.setText(
                "Grafik Transaksi Bulanan"
            )

            self.chart_subtitle.setText(
                "Perbandingan kuantitas barang masuk dan keluar per bulan"
            )

    def load_data(self):

        # Statistik dashboard
        summary = self.controller.get_summary()

        if not summary["success"]:

            QMessageBox.warning(
                self,
                "Gagal Memuat Statistik",
                summary["message"]
            )

            return

        data = summary["data"]

        self.total_products_label.setText(
            str(data["total_products"])
        )

        self.total_suppliers_label.setText(
            str(data["total_suppliers"])
        )

        self.low_stock_label.setText(
            str(data["low_stock"])
        )

        # Grafik total stok
        stock_result = (
            self.controller.get_stock_movement_history()
        )

        if not stock_result["success"]:

            QMessageBox.warning(
                self,
                "Gagal Memuat Grafik Stok",
                stock_result["message"]
            )

            return

        self.stock_chart.set_data(stock_result["data"])

        # Grafik transaksi bulanan
        monthly_result = (
            self.controller.get_monthly_transaction_report()
        )

        if not monthly_result["success"]:

            QMessageBox.warning(
                self,
                "Gagal Memuat Grafik Bulanan",
                monthly_result["message"]
            )

            return

        self.monthly_chart.set_data(monthly_result["data"])
