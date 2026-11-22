
from models import (
    Category,
    Supplier,
    Product,
    User,
    Transaction
)

from utils.security import hash_password


print("=== PENGUJIAN CLASS SIMANIS ===")

# 1. Category
kategori = Category(
    category_id=1,
    name="Elektronik",
    description="Peralatan elektronik"
)

print("\nKategori:", kategori.get_info())


# 2. Supplier
supplier = Supplier(
    supplier_id=1,
    name="PT Sinar Dunia",
    phone="08123456789",
    email="supplier@gmail.com",
    address="Bandung"
)

print("\nSupplier:", supplier.get_info())


# 3. Product
produk = Product(
    product_id=1,
    name="Laptop ASUS",
    sku="LPT001",
    purchase_price=7000000,
    selling_price=8000000,
    stock=10,
    min_stock=5,
    category_id=1,
    supplier_id=1
)

produk.updateStock(5, "MASUK")

print("\nProduk:", produk.getProductInfo())
print("Stok minimum:", produk.isLowStock())


# 4. User
user = User(
    user_id=1,
    username="admin",
    password_hash=hash_password("admin12345"),
    full_name="Administrator",
    role="ADMIN"
)

print("\nLogin:", user.login("admin12345"))
print("Informasi User:", user.get_info())


# 5. Transaction
transaksi = Transaction(
    transaction_code="TRX001",
    transaction_type="MASUK",
    user_id=1,
    notes="Pembelian barang"
)

transaksi.addDetail(produk, 5, 7000000)

print("\nRingkasan Transaksi:")
print(transaksi.getSummary())

print("\n=== SEMUA PENGUJIAN SELESAI ===")
