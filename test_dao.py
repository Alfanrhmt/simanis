
from dao import (
    CategoryDAO,
    SupplierDAO,
    ProductDAO,
    UserDAO,
    TransactionDAO
)

from models import (
    Category,
    Supplier,
    Product,
    User,
    Transaction
)

from uuid import uuid4


# ID unik agar pengujian bisa dijalankan berulang
test_id = uuid4().hex[:8]

print("=== PENGUJIAN DAO SIMANIS ===")


# 1. CATEGORY DAO
category_dao = CategoryDAO()

category = Category(
    name=f"Elektronik-{test_id}",
    description="Kategori elektronik"
)

category_dao.add(category)

print("Kategori berhasil ditambahkan:", category.name)


# 2. SUPPLIER DAO
supplier_dao = SupplierDAO()

supplier = Supplier(
    name=f"Supplier-{test_id}",
    phone="08123456789",
    email="supplier@gmail.com",
    address="Bandung"
)

supplier_dao.add(supplier)

print("Supplier berhasil ditambahkan:", supplier.name)


# 3. PRODUCT DAO
product_dao = ProductDAO()

product = Product(
    name=f"Laptop-{test_id}",
    sku=f"LPT-{test_id}",
    purchase_price=7000000,
    selling_price=8000000,
    stock=10,
    min_stock=5,
    category_id=category.category_id,
    supplier_id=supplier.supplier_id
)

product_dao.add(product)

print("Produk berhasil ditambahkan:", product.name)


# 4. USER DAO
user_dao = UserDAO()

user = User(
    username=f"admin_{test_id}",
    full_name="Administrator",
    role="ADMIN"
)

user_dao.add(user, "admin12345")

login_result = user_dao.authenticate(
    user.username,
    "admin12345"
)

print("Login berhasil:", login_result is not None)


# 5. TRANSACTION DAO
transaction_dao = TransactionDAO()

transaction = Transaction(
    transaction_code=f"TRX-{test_id}",
    transaction_type="MASUK",
    user_id=user.user_id,
    notes="Pengujian barang masuk"
)

transaction.addDetail(
    product,
    5,
    7000000
)

transaction_dao.add(transaction)

print("Transaksi berhasil:", transaction.transaction_code)


# 6. VERIFIKASI STOK
updated_product = product_dao.get_by_id(
    product.product_id
)

print("Stok awal: 10")
print("Stok setelah transaksi:", updated_product.stock)


# 7. PENCARIAN PRODUK
search_result = product_dao.search(test_id)

print("Hasil pencarian:", len(search_result))


# 8. VERIFIKASI DETAIL TRANSAKSI
details = transaction_dao.get_details(
    transaction.transaction_id
)

print("Jumlah detail transaksi:", len(details))


print("\n=== PENGUJIAN DAO SELESAI ===")
