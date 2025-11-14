import sqlite3
import pandas as pd
import os

# Database name
DB_NAME = 'ecom.db'

# CSV files directory
DATA_DIR = 'data'

# CSV file names
CSV_FILES = {
    'users': 'users.csv',
    'products': 'products.csv',
    'orders': 'orders.csv',
    'order_items': 'order_items.csv',
    'payments': 'payments.csv'
}


def create_tables(conn):
    """Create tables with proper schema and foreign key constraints"""
    cursor = conn.cursor()
    
    # Enable foreign key constraints
    cursor.execute("PRAGMA foreign_keys = ON")
    
    # Drop existing tables if they exist (for clean re-runs)
    tables = ['payments', 'order_items', 'orders', 'products', 'users']
    for table in tables:
        cursor.execute(f"DROP TABLE IF EXISTS {table}")
    
    # Create users table
    cursor.execute("""
        CREATE TABLE users (
            user_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            signup_date DATE NOT NULL,
            country TEXT NOT NULL
        )
    """)
    
    # Create products table
    cursor.execute("""
        CREATE TABLE products (
            product_id INTEGER PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)
    
    # Create orders table
    cursor.execute("""
        CREATE TABLE orders (
            order_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            order_date DATE NOT NULL,
            total_amount REAL NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        )
    """)
    
    # Create order_items table
    cursor.execute("""
        CREATE TABLE order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            line_total REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    """)
    
    # Create payments table
    cursor.execute("""
        CREATE TABLE payments (
            payment_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            payment_method TEXT NOT NULL,
            payment_status TEXT NOT NULL,
            payment_date DATE NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
        )
    """)
    
    conn.commit()
    print("✓ Tables created with foreign key constraints")


def ingest_csv_to_table(conn, table_name, csv_file):
    """Ingest a CSV file into a SQLite table using pandas"""
    csv_path = os.path.join(DATA_DIR, csv_file)
    
    if not os.path.exists(csv_path):
        print(f"⚠ Warning: {csv_path} not found. Skipping {table_name}.")
        return 0
    
    # Read CSV into pandas DataFrame
    df = pd.read_csv(csv_path)
    
    # Convert date columns to datetime if they exist
    date_columns = {
        'users': ['signup_date'],
        'orders': ['order_date'],
        'payments': ['payment_date']
    }
    
    if table_name in date_columns:
        for col in date_columns[table_name]:
            if col in df.columns:
                df[col] = pd.to_datetime(df[col])
    
    # Insert data into SQLite using pandas to_sql
    df.to_sql(
        name=table_name,
        con=conn,
        if_exists='append',
        index=False,
        method='multi'  # More efficient for bulk inserts
    )
    
    row_count = len(df)
    print(f"✓ Ingested {row_count:,} rows into {table_name} table")
    return row_count


def get_table_row_count(conn, table_name):
    """Get the number of rows in a table"""
    cursor = conn.cursor()
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    return cursor.fetchone()[0]


def main():
    """Main function to ingest all CSV files into SQLite"""
    print("=" * 60)
    print("Ingesting CSV Files into SQLite Database")
    print("=" * 60)
    print()
    
    # Check if data directory exists
    if not os.path.exists(DATA_DIR):
        print(f"❌ Error: {DATA_DIR} directory not found!")
        print("Please run the CSV generation script first.")
        return
    
    # Connect to SQLite database (creates if doesn't exist)
    conn = sqlite3.connect(DB_NAME)
    
    try:
        # Create tables with schema
        print("Creating database schema...")
        create_tables(conn)
        print()
        
        # Ingest data in order to maintain referential integrity
        print("Ingesting CSV files...")
        print()
        
        # Ingest in dependency order: users and products first, then orders, then order_items and payments
        ingest_csv_to_table(conn, 'users', CSV_FILES['users'])
        ingest_csv_to_table(conn, 'products', CSV_FILES['products'])
        ingest_csv_to_table(conn, 'orders', CSV_FILES['orders'])
        ingest_csv_to_table(conn, 'order_items', CSV_FILES['order_items'])
        ingest_csv_to_table(conn, 'payments', CSV_FILES['payments'])
        
        print()
        print("=" * 60)
        print("Row Counts After Ingestion:")
        print("=" * 60)
        
        # Print row counts for each table
        for table_name in CSV_FILES.keys():
            count = get_table_row_count(conn, table_name)
            print(f"  {table_name:15} : {count:,} rows")
        
        print()
        print("=" * 60)
        print(f"✓ Successfully ingested all CSV files into {DB_NAME}")
        print("=" * 60)
        
    except Exception as e:
        print(f"❌ Error during ingestion: {e}")
        conn.rollback()
        raise
    
    finally:
        conn.close()


if __name__ == '__main__':
    main()