
from dataclasses import dataclass
from typing import Optional


@dataclass
class Supplier:
    supplier_id: Optional[int] = None
    name: str = ""
    phone: str = ""
    email: str = ""
    address: str = ""

    def get_info(self):
        return {
            "supplier_id": self.supplier_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "address": self.address
        }

    def updateSupplier(self, name, phone, email, address):
        if not name.strip():
            raise ValueError("Nama supplier tidak boleh kosong.")

        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()
        self.address = address.strip()
