import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("sales_data.db")

# 1) Product-level summary
query = """
SELECT product,
       SUM(quantity) AS total_qty,
       SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;
"""
df = pd.read_sql_query(query, conn)

print("Product-level summary:")
print(df.to_string(index=False))

# 2) Overall totals
total_qty = df['total_qty'].sum()
total_revenue = df['revenue'].sum()
print(f"\nTotal quantity sold: {int(total_qty)}")
print(f"Total revenue: {total_revenue:.2f}")

# 3) Bar chart
ax = df.plot(kind='bar', x='product', y='revenue', legend=False)
ax.set_title("Revenue by product")
ax.set_ylabel("Revenue")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig("sales_revenue_by_product.png")
plt.show()

conn.close()

