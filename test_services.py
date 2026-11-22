
from uuid import uuid4

from services import (
    CategoryService,
    SupplierService,
    ProductService,
    UserService,
    TransactionService,
    ReportService
)


test_id = uuid4().hex[:8]

print("=== PENGUJIAN SERVICE SIMANIS ===")


# 1. CATEGORY SERVICE
category_service = CategoryService()

category = category_service.add_category(
    f"Peralatan-{test_id}",
    "Kategori pengujian"
)

print("Kategori:", category.name)


# 2. SUPPLIER SERVICE
supplier_service = SupplierService()

supplier = supplier_service.add_supplier(
    f"Supplier-{test_id}",
    "08123456789",
    "supplier@gmail.com",
    "Bandung"
)

print("Supplier:", supplier.name)


# 3. PRODUCT SERVICE
product_service = ProductService()

product = product_service.add_product(
    name=f"Mouse-{test_id}",
    sku=f"MOU-{test_id}",
    purchase_price=100000,
    selling_price=150000,
    stock=10,
    min_stock=3,
    category_id=category.category_id,
    supplier_id=supplier.supplier_id
)

print("Produk:", product.name)


# 4. USER SERVICE
user_service = UserService()

user = user_service.register_user(
    username=f"admin_{test_id}",
    password="admin12345",
    full_name="Administrator",
    role="ADMIN"
)

login = user_service.login(
    user.username,
    "admin12345"
)

print("Login:", login is not None)


# 5. TRANSACTION SERVICE
transaction_service = TransactionService()

transaction = transaction_service.create_transaction(
    transaction_code=f"TRX-{test_id}",
    transaction_type="KELUAR",
    user_id=user.user_id,
    details=[
        {
            "product_id": product.product_id,
            "quantity": 2,
            "unit_price": 150000
        }
    ],
    notes="Pengujian barang keluar"
)

print("Transaksi:", transaction.transaction_code)
print("Total:", transaction.total)


# 6. VERIFIKASI STOK
updated_product = product_service.get_product(
    product.product_id
)

print("Stok awal: 10")
print("Stok akhir:", updated_product.stock)


# 7. REPORT SERVICE
report_service = ReportService()

summary = report_service.get_dashboard_summary()

print("\nRingkasan Dashboard:")
print(summary)

inventory = report_service.get_inventory_report()

print("Jumlah data inventaris:", len(inventory))

transactions = report_service.get_transaction_report("KELUAR")

print("Jumlah transaksi keluar:", len(transactions))


print("\n=== SEMUA PENGUJIAN SERVICE SELESAI ===")
