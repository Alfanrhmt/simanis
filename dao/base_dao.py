from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class BaseDAO(Generic[T]):
    """
    Base class generik untuk seluruh DAO.

    T adalah tipe model yang ditangani DAO tersebut,
    misalnya Product, Category, Supplier, atau User.
    """

    def _to_object(self, row) -> T:
        raise NotImplementedError(
            "Subclass harus mengimplementasikan _to_object()."
        )

    def _to_list(self, rows) -> list[T]:
        return [self._to_object(row) for row in rows]

    def _to_optional(self, row) -> Optional[T]:
        return self._to_object(row) if row is not None else None
