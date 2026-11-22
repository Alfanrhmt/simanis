
from dataclasses import dataclass
from typing import Optional

from utils.security import verify_password


@dataclass
class User:
    user_id: Optional[int] = None
    username: str = ""
    password_hash: str = ""
    full_name: str = ""
    role: str = "STAFF"

    def login(self, password):
        return verify_password(password, self.password_hash)

    def logout(self):
        return True

    def changePassword(self, new_password):
        from utils.security import hash_password

        if len(new_password) < 8:
            raise ValueError(
                "Password minimal harus 8 karakter."
            )

        self.password_hash = hash_password(new_password)

    def get_info(self):
        return {
            "user_id": self.user_id,
            "username": self.username,
            "full_name": self.full_name,
            "role": self.role
        }
