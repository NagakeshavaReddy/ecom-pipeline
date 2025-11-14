import os
import csv
from faker import Faker
from datetime import datetime, timedelta
import random

# Initialize Faker
fake = Faker()

# Create data directory if it doesn't exist
os.makedirs('data', exist_ok=True)

# Configuration
NUM_USERS = 1000
NUM_PRODUCTS = 200
NUM_ORDERS = 5000
NUM_ORDER_ITEMS = 8000
NUM_PAYMENTS = 5000

# Set seed for reproducibility
random.seed(42)
Faker.seed(42)


def generate_users():
    """Generate users.csv with user_id, name, email, signup_date, country"""
    users = []
    user_ids = []
    
    print(f"Generating {NUM_USERS} users...")
    for i in range(1, NUM_USERS + 1):
        user_id = i
        name = fake.name()
        email = fake.unique.email()
        signup_date = fake.date_between(start_date='-2y', end_date='today').strftime('%Y-%m-%d')
        country = fake.country()
        
        users.append({
            'user_id': user_id,
            'name': name,
            'email': email,
            'signup_date': signup_date,
            'country': country
        })
        user_ids.append(user_id)
    
    # Write to CSV
    with open('data/users.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['user_id', 'name', 'email', 'signup_date', 'country'])
        writer.writeheader()
        writer.writerows(users)
    
    print(f"✓ Created data/users.csv with {len(users)} users")
    return user_ids


def generate_products():
    """Generate products.csv with product_id, product_name, category, price"""
    categories = [
        'Electronics', 'Clothing', 'Home & Garden', 'Books', 'Sports & Outdoors',
        'Toys & Games', 'Health & Beauty', 'Automotive', 'Food & Beverages', 'Pet Supplies'
    ]
    
    products = []
    product_ids = []
    
    print(f"Generating {NUM_PRODUCTS} products...")
    for i in range(1, NUM_PRODUCTS + 1):
        product_id = i
        product_name = fake.catch_phrase()
        category = random.choice(categories)
        price = round(random.uniform(5.99, 999.99), 2)
        
        products.append({
            'product_id': product_id,
            'product_name': product_name,
            'category': category,
            'price': price
        })
        product_ids.append(product_id)
    
    # Write to CSV
    with open('data/products.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['product_id', 'product_name', 'category', 'price'])
        writer.writeheader()
        writer.writerows(products)
    
    print(f"✓ Created data/products.csv with {len(products)} products")
    return product_ids


def generate_orders(user_ids):
    """Generate orders.csv with order_id, user_id, order_date, total_amount"""
    orders = []
    order_ids = []
    
    print(f"Generating {NUM_ORDERS} orders...")
    for i in range(1, NUM_ORDERS + 1):
        order_id = i
        user_id = random.choice(user_ids)
        order_date = fake.date_between(start_date='-1y', end_date='today').strftime('%Y-%m-%d')
        total_amount = round(random.uniform(10.00, 2000.00), 2)
        
        orders.append({
            'order_id': order_id,
            'user_id': user_id,
            'order_date': order_date,
            'total_amount': total_amount
        })
        order_ids.append(order_id)
    
    # Write to CSV
    with open('data/orders.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['order_id', 'user_id', 'order_date', 'total_amount'])
        writer.writeheader()
        writer.writerows(orders)
    
    print(f"✓ Created data/orders.csv with {len(orders)} orders")
    return order_ids


def generate_order_items(order_ids, product_ids):
    """Generate order_items.csv with order_item_id, order_id, product_id, quantity, line_total"""
    # Load product prices for calculating line_total
    product_prices = {}
    with open('data/products.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            product_prices[int(row['product_id'])] = float(row['price'])
    
    order_items = []
    
    print(f"Generating {NUM_ORDER_ITEMS} order items...")
    for i in range(1, NUM_ORDER_ITEMS + 1):
        order_item_id = i
        order_id = random.choice(order_ids)
        product_id = random.choice(product_ids)
        quantity = random.randint(1, 5)
        line_total = round(product_prices[product_id] * quantity, 2)
        
        order_items.append({
            'order_item_id': order_item_id,
            'order_id': order_id,
            'product_id': product_id,
            'quantity': quantity,
            'line_total': line_total
        })
    
    # Write to CSV
    with open('data/order_items.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['order_item_id', 'order_id', 'product_id', 'quantity', 'line_total'])
        writer.writeheader()
        writer.writerows(order_items)
    
    print(f"✓ Created data/order_items.csv with {len(order_items)} order items")
    return order_ids


def generate_payments(order_ids):
    """Generate payments.csv with payment_id, order_id, payment_method, payment_status, payment_date"""
    payment_methods = ['Credit Card', 'Debit Card', 'PayPal', 'Bank Transfer', 'Cash on Delivery']
    payment_statuses = ['Completed', 'Pending', 'Failed', 'Refunded']
    # Weight successful payments more heavily
    status_weights = [0.7, 0.15, 0.1, 0.05]
    
    payments = []
    
    print(f"Generating {NUM_PAYMENTS} payments...")
    for i in range(1, NUM_PAYMENTS + 1):
        payment_id = i
        order_id = random.choice(order_ids)
        payment_method = random.choice(payment_methods)
        payment_status = random.choices(payment_statuses, weights=status_weights)[0]
        payment_date = fake.date_between(start_date='-1y', end_date='today').strftime('%Y-%m-%d')
        
        payments.append({
            'payment_id': payment_id,
            'order_id': order_id,
            'payment_method': payment_method,
            'payment_status': payment_status,
            'payment_date': payment_date
        })
    
    # Write to CSV
    with open('data/payments.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['payment_id', 'order_id', 'payment_method', 'payment_status', 'payment_date'])
        writer.writeheader()
        writer.writerows(payments)
    
    print(f"✓ Created data/payments.csv with {len(payments)} payments")


def main():
    """Main function to generate all CSV files"""
    print("=" * 60)
    print("Generating Synthetic E-Commerce Data")
    print("=" * 60)
    print()
    
    # Generate in order to maintain referential integrity
    user_ids = generate_users()
    product_ids = generate_products()
    order_ids = generate_orders(user_ids)
    generate_order_items(order_ids, product_ids)
    generate_payments(order_ids)
    
    print()
    print("=" * 60)
    print("✓ All CSV files generated successfully in data/ folder")
    print("=" * 60)


if __name__ == '__main__':
    main()