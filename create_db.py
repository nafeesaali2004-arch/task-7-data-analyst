import sqlite3

conn = sqlite3.connect("sales_data.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    sale_date TEXT
)
""")

rows = [
    ("T-shirt", 10, 199.0, "2025-09-01"),
    ("Jeans", 5, 799.0, "2025-09-02"),
    ("Cap", 20, 99.0, "2025-09-03"),
    ("T-shirt", 7, 199.0, "2025-09-05"),
    ("Sneakers", 3, 1999.0, "2025-09-06")
]

c.executemany(
    "INSERT INTO sales (product, quantity, price, sale_date) VALUES (?, ?, ?, ?)",
    rows
)
conn.commit()
conn.close()

print("sales_data.db created with sample data.")
