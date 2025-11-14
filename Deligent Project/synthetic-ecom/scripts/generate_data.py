#!/usr/bin/env python3
"""
Generate synthetic e-commerce CSV files with realistic data.
"""

import csv
import uuid
import random
from datetime import datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP
from collections import defaultdict

# Set random seed for reproducibility
random.seed(42)

# Data constants
COUNTRIES = ['United States', 'United Kingdom', 'Canada', 'Australia', 'Germany', 'France', 'Japan', 'India', 'Brazil', 'Mexico']
LOYALTY_TIERS = ['bronze', 'silver', 'gold', 'platinum']
ORDER_STATUSES = ['placed', 'shipped', 'delivered', 'cancelled', 'returned']
PRODUCT_CATEGORIES = ['Electronics', 'Clothing', 'Home & Garden', 'Sports & Outdoors', 'Books', 'Toys & Games', 'Health & Beauty', 'Automotive']

FIRST_NAMES = ['James', 'Mary', 'John', 'Patricia', 'Robert', 'Jennifer', 'Michael', 'Linda', 'William', 'Elizabeth',
               'David', 'Barbara', 'Richard', 'Susan', 'Joseph', 'Jessica', 'Thomas', 'Sarah', 'Charles', 'Karen',
               'Christopher', 'Nancy', 'Daniel', 'Lisa', 'Matthew', 'Betty', 'Anthony', 'Margaret', 'Mark', 'Sandra']

LAST_NAMES = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez',
              'Hernandez', 'Lopez', 'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin', 'Lee']

PRODUCT_NAMES = {
    'Electronics': ['Wireless Headphones', 'Smartphone Case', 'USB-C Cable', 'Bluetooth Speaker', 'Wireless Mouse', 'Keyboard', 'Monitor Stand', 'Webcam'],
    'Clothing': ['Cotton T-Shirt', 'Denim Jeans', 'Hooded Sweatshirt', 'Running Shoes', 'Winter Jacket', 'Baseball Cap', 'Sunglasses', 'Backpack'],
    'Home & Garden': ['Garden Tool Set', 'Plant Pot', 'LED Light Bulbs', 'Kitchen Knife Set', 'Coffee Maker', 'Throw Pillow', 'Wall Clock', 'Desk Lamp'],
    'Sports & Outdoors': ['Yoga Mat', 'Dumbbells', 'Bicycle Helmet', 'Tennis Racket', 'Camping Tent', 'Hiking Boots', 'Water Bottle', 'Fitness Tracker'],
    'Books': ['Fiction Novel', 'Cookbook', 'Biography', 'Self-Help Guide', 'Children\'s Book', 'Mystery Thriller', 'Science Textbook', 'Poetry Collection'],
    'Toys & Games': ['Board Game', 'Puzzle Set', 'Action Figure', 'Building Blocks', 'Card Game', 'Remote Control Car', 'Doll Set', 'Educational Toy'],
    'Health & Beauty': ['Face Moisturizer', 'Shampoo', 'Toothbrush', 'Sunscreen', 'Vitamins', 'Hair Dryer', 'Makeup Brush Set', 'Perfume'],
    'Automotive': ['Car Phone Mount', 'Floor Mats', 'Air Freshener', 'Tire Pressure Gauge', 'Car Charger', 'Steering Wheel Cover', 'Car Organizer', 'Jump Starter']
}

REVIEW_TEXTS = [
    'Great product, highly recommend!',
    'Good value for money.',
    'Not what I expected, but okay.',
    'Excellent quality and fast shipping.',
    'Poor quality, would not buy again.',
    'Amazing product, exceeded expectations!',
    'Decent product for the price.',
    'Fast delivery, good packaging.',
    'Product arrived damaged.',
    'Love it! Will buy again.',
    '',
    '',
    '',
]  # Some empty reviews

def generate_uuid_like():
    """Generate UUID-like string."""
    return str(uuid.uuid4())

def generate_sku():
    """Generate SKU-like product ID."""
    return f"PROD-{random.randint(1000, 9999):04d}"

def random_date(start_date, end_date):
    """Generate random date between start and end."""
    time_between = end_date - start_date
    days_between = time_between.days
    random_days = random.randrange(days_between)
    return start_date + timedelta(days=random_days)

def random_datetime(start_date, end_date):
    """Generate random datetime between start and end."""
    time_between = end_date - start_date
    seconds_between = time_between.total_seconds()
    random_seconds = random.randrange(int(seconds_between))
    return start_date + timedelta(seconds=random_seconds)

def generate_customers(count=1000):
    """Generate customers.csv."""
    customers = []
    emails = set()
    
    start_date = datetime(2020, 1, 1)
    end_date = datetime.now()
    dob_start = datetime(1950, 1, 1)
    dob_end = datetime(2005, 12, 31)
    
    for i in range(count):
        # Ensure unique email
        while True:
            email = f"customer{random.randint(1000, 999999)}@example.com"
            if email not in emails:
                emails.add(email)
                break
        
        first_name = random.choice(FIRST_NAMES)
        last_name = random.choice(LAST_NAMES)
        signup_date = random_date(start_date, end_date)
        country = random.choice(COUNTRIES)
        loyalty_tier = random.choices(LOYALTY_TIERS, weights=[40, 30, 20, 10])[0]
        dob = random_date(dob_start, dob_end)
        is_active = random.choice([True, False]) if random.random() > 0.1 else True  # 90% active
        
        customers.append({
            'customer_id': generate_uuid_like(),
            'first_name': first_name,
            'last_name': last_name,
            'email': email,
            'signup_date': signup_date.strftime('%Y-%m-%d'),
            'country': country,
            'loyalty_tier': loyalty_tier,
            'dob': dob.strftime('%Y-%m-%d'),
            'is_active': str(is_active).lower()
        })
    
    return customers

def generate_products(count=500):
    """Generate products.csv."""
    products = []
    skus = set()
    
    start_date = datetime(2020, 1, 1)
    end_date = datetime.now()
    
    for i in range(count):
        # Ensure unique SKU
        while True:
            sku = generate_sku()
            if sku not in skus:
                skus.add(sku)
                break
        
        category = random.choice(PRODUCT_CATEGORIES)
        name = random.choice(PRODUCT_NAMES[category])
        # Price between $5 and $500
        price = Decimal(random.uniform(5.0, 500.0)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        # Cost is 40-80% of price
        cost = (price * Decimal(random.uniform(0.4, 0.8))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        in_stock = random.randint(0, 1000) if random.random() > 0.15 else 0  # 15% out of stock
        created_at = random_date(start_date, end_date)
        
        products.append({
            'product_id': sku,
            'name': name,
            'category': category,
            'price': str(price),
            'cost': str(cost),
            'in_stock': str(in_stock),
            'created_at': created_at.strftime('%Y-%m-%d')
        })
    
    return products

def generate_orders_and_items(customers, products, order_count=3000):
    """Generate orders.csv and order_items.csv with matching totals."""
    orders = []
    order_items = []
    order_item_id = 1
    
    start_date = datetime(2021, 1, 1)
    end_date = datetime.now()
    
    # Create order totals dictionary
    order_totals = defaultdict(Decimal)
    
    # First pass: generate order_items
    for i in range(order_count):
        order_id = generate_uuid_like()
        customer_id = random.choice(customers)['customer_id']
        order_date = random_datetime(start_date, end_date)
        status = random.choices(ORDER_STATUSES, weights=[10, 15, 60, 10, 5])[0]
        
        # Generate 1-3 items per order
        num_items = random.randint(1, 3)
        order_total = Decimal('0.00')
        
        for j in range(num_items):
            product = random.choice(products)
            quantity = random.randint(1, 5)
            unit_price = Decimal(product['price'])
            line_total = (unit_price * quantity).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            
            order_items.append({
                'order_item_id': str(order_item_id),
                'order_id': order_id,
                'product_id': product['product_id'],
                'quantity': str(quantity),
                'unit_price': str(unit_price),
                'line_total': str(line_total)
            })
            
            order_total += line_total
            order_item_id += 1
        
        # Round total to 2 decimal places
        order_total = order_total.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        
        orders.append({
            'order_id': order_id,
            'customer_id': customer_id,
            'order_date': order_date.strftime('%Y-%m-%d %H:%M:%S'),
            'status': status,
            'total_amount': str(order_total)
        })
    
    return orders, order_items

def generate_reviews(customers, products, count=2000):
    """Generate reviews.csv."""
    reviews = []
    
    start_date = datetime(2021, 1, 1)
    end_date = datetime.now()
    
    for i in range(count):
        customer = random.choice(customers)
        product = random.choice(products)
        rating = random.randint(1, 5)
        review_text = random.choice(REVIEW_TEXTS)
        review_date = random_date(start_date, end_date)
        
        reviews.append({
            'review_id': str(i + 1),
            'product_id': product['product_id'],
            'customer_id': customer['customer_id'],
            'rating': str(rating),
            'review_text': review_text,
            'review_date': review_date.strftime('%Y-%m-%d')
        })
    
    return reviews

def write_csv(filename, data, fieldnames):
    """Write data to CSV file."""
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

def validate_data(customers, products, orders, order_items, reviews):
    """Validate data integrity."""
    print("\n=== VALIDATION REPORT ===\n")
    
    # Row counts
    print(f"Row counts:")
    print(f"  customers.csv: {len(customers)}")
    print(f"  products.csv: {len(products)}")
    print(f"  orders.csv: {len(orders)}")
    print(f"  order_items.csv: {len(order_items)}")
    print(f"  reviews.csv: {len(reviews)}")
    
    # Foreign key checks
    customer_ids = {c['customer_id'] for c in customers}
    product_ids = {p['product_id'] for p in products}
    order_ids = {o['order_id'] for o in orders}
    
    # Check order_items references
    missing_order_refs = sum(1 for item in order_items if item['order_id'] not in order_ids)
    missing_product_refs_items = sum(1 for item in order_items if item['product_id'] not in product_ids)
    
    # Check orders references
    missing_customer_refs = sum(1 for order in orders if order['customer_id'] not in customer_ids)
    
    # Check reviews references
    missing_product_refs_reviews = sum(1 for review in reviews if review['product_id'] not in product_ids)
    missing_customer_refs_reviews = sum(1 for review in reviews if review['customer_id'] not in customer_ids)
    
    # Check order totals
    order_totals_dict = defaultdict(Decimal)
    for item in order_items:
        order_totals_dict[item['order_id']] += Decimal(item['line_total'])
    
    total_mismatches = 0
    for order in orders:
        calculated_total = order_totals_dict[order['order_id']]
        order_total = Decimal(order['total_amount'])
        if abs(calculated_total - order_total) > Decimal('0.01'):
            total_mismatches += 1
    
    print(f"\nForeign key validation:")
    print(f"  Missing customer_id references in orders: {missing_customer_refs}")
    print(f"  Missing order_id references in order_items: {missing_order_refs}")
    print(f"  Missing product_id references in order_items: {missing_product_refs_items}")
    print(f"  Missing product_id references in reviews: {missing_product_refs_reviews}")
    print(f"  Missing customer_id references in reviews: {missing_customer_refs_reviews}")
    print(f"  Order total mismatches (>0.01): {total_mismatches}")
    
    print("\n=== VALIDATION COMPLETE ===\n")

def print_preview(data, filename, num_rows=5):
    """Print preview of CSV data."""
    print(f"\n=== {filename} Preview (first {num_rows} rows) ===")
    if not data:
        print("(empty)")
        return
    
    # Print header
    if data:
        headers = list(data[0].keys())
        print(" | ".join(headers))
        print("-" * 80)
        
        # Print rows
        for row in data[:num_rows]:
            values = [str(row[h])[:20] for h in headers]  # Truncate long values
            print(" | ".join(values))
    print()

def main():
    print("Generating synthetic e-commerce data...")
    
    # Generate data
    print("Generating customers...")
    customers = generate_customers(1000)
    
    print("Generating products...")
    products = generate_products(500)
    
    print("Generating orders and order items...")
    orders, order_items = generate_orders_and_items(customers, products, 3000)
    
    print("Generating reviews...")
    reviews = generate_reviews(customers, products, 2000)
    
    # Write CSV files
    print("\nWriting CSV files...")
    write_csv('data/customers.csv', customers, 
              ['customer_id', 'first_name', 'last_name', 'email', 'signup_date', 'country', 'loyalty_tier', 'dob', 'is_active'])
    write_csv('data/products.csv', products,
              ['product_id', 'name', 'category', 'price', 'cost', 'in_stock', 'created_at'])
    write_csv('data/orders.csv', orders,
              ['order_id', 'customer_id', 'order_date', 'status', 'total_amount'])
    write_csv('data/order_items.csv', order_items,
              ['order_item_id', 'order_id', 'product_id', 'quantity', 'unit_price', 'line_total'])
    write_csv('data/reviews.csv', reviews,
              ['review_id', 'product_id', 'customer_id', 'rating', 'review_text', 'review_date'])
    
    # Validate
    validate_data(customers, products, orders, order_items, reviews)
    
    # Print previews
    print_preview(customers, 'customers.csv')
    print_preview(products, 'products.csv')
    print_preview(orders, 'orders.csv')
    print_preview(order_items, 'order_items.csv')
    print_preview(reviews, 'reviews.csv')
    
    print("DATA_READY")

if __name__ == '__main__':
    main()

