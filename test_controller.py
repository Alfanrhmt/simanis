from controllers import (
    CategoryController,
    SupplierController,
    ProductController,
    UserController,
    TransactionController,
    ReportController
)

print("=== PENGUJIAN CONTROLLER SIMANIS ===")

# Kategori
category = CategoryController()
result = category.get_all_categories()
print("\nKategori:", result["success"], result["message"])

# Supplier
supplier = SupplierController()
result = supplier.get_all_suppliers()
print("\nSupplier:", result["success"], result["message"])

# Produk
product = ProductController()
result = product.get_all_products()
print("\nProduk:", result["success"], result["message"])

# Pengguna
user = UserController()
result = user.get_all_users()
print("\nPengguna:", result["success"], result["message"])

# Transaksi
transaction = TransactionController()
result = transaction.get_all_transactions()
print("\nTransaksi:", result["success"], result["message"])

# Laporan
report = ReportController()
result = report.get_inventory_report()
print("\nLaporan Inventaris:", result["success"], result["message"])

result = report.get_transaction_report()
print("Laporan Transaksi:", result["success"], result["message"])

print("\n=== PENGUJIAN CONTROLLER SELESAI ===")