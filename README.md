# Task 7 — Sales Summary (Data Analytics Internship)

## 📌 Project Description
This project creates a sample sales database in SQLite and then analyzes it using Python.  
The analysis calculates product-wise total quantity and revenue, and also visualizes the revenue distribution using a bar chart.

## 📂 Files in this project
- **create_db.py** → Creates `sales_data.db` database and inserts sample sales data.  
- **sales_summary.py** → Connects to the database, runs SQL queries, prints summary, and generates chart.  
- **sales_data.db** → SQLite database file containing the sales table.  
- **sales_revenue_by_product.png** → Bar chart of revenue by product (auto-generated).  
- **README.md** → This file (project explanation and instructions).  

## ⚙️ How to Run
1. Install dependencies (once only):
   ```bash
   pip install pandas matplotlib
