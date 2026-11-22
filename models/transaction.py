
from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime


@dataclass
class Transaction:
    transaction_id: Optional[int] = None
    transaction_code: str = ""
    transaction_type: str = "MASUK"
    transaction_date: str = field(
        default_factory=lambda: datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    )
    user_id: Optional[int] = None
    notes: str = ""
    total: float = 0.0

    details: list = field(default_factory=list)

    def addDetail(self, product, quantity, unit_price):
        if quantity <= 0:
            raise ValueError("Jumlah barang harus lebih dari 0.")

        if unit_price < 0:
            raise ValueError("Harga tidak boleh negatif.")

        subtotal = quantity * unit_price

        detail = {
            "product_id": product.product_id,
            "product_name": product.name,
            "quantity": quantity,
            "unit_price": unit_price,
            "subtotal": subtotal
        }

        self.details.append(detail)

        self.calculateTotal()

    def calculateTotal(self):
        self.total = sum(
            detail["subtotal"]
            for detail in self.details
        )

        return self.total

    def getSummary(self):
        return {
            "transaction_id": self.transaction_id,
            "transaction_code": self.transaction_code,
            "transaction_type": self.transaction_type,
            "transaction_date": self.transaction_date,
            "user_id": self.user_id,
            "notes": self.notes,
            "total": self.calculateTotal(),
            "details": self.details
        }
