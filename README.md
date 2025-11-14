# E-Commerce Synthetic Data Project

Generate synthetic e-commerce data, ingest into SQLite, and query with SQL.

## Installation

pip install faker pandas## Usage

1. **Generate CSV files:**
   python e-com_pythoncode.py
      Creates 5 CSV files in `data/` folder (1000 users, 200 products, 5000 orders, 8000 order items, 5000 payments)

2. **Ingest into SQLite:**
   python ingest_to_sqlite.py
      Creates `ecom.db` with all tables and foreign key constraints

3. **Query the database:**
 
   sqlite3 ecom.db < join_query.sql
   ## Files

- `e-com_pythoncode.py` - Generates synthetic CSV data
- `ingest_to_sqlite.py` - Loads CSV into SQLite database
- `join_query.sql` - Example SQL join query
- `data/` - Generated CSV files
- `ecom.db` - SQLite database




- `users` → `orders` → `order_items` → `products`
- `orders` → `payments`
