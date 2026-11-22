
from dataclasses import dataclass
from typing import Optional


@dataclass
class Category:
    category_id: Optional[int] = None
    name: str = ""
    description: str = ""

    def get_info(self):
        return {
            "category_id": self.category_id,
            "name": self.name,
            "description": self.description
        }

    def updateCategory(self, name, description):
        if not name.strip():
            raise ValueError("Nama kategori tidak boleh kosong.")

        self.name = name.strip()
        self.description = description.strip()
