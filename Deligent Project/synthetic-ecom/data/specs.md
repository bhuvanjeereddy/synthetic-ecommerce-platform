# Data Specifications

## CSV Files and Schemas

### 1. customers.csv
- `customer_id` (INTEGER, PRIMARY KEY)
- `first_name` (TEXT)
- `last_name` (TEXT)
- `email` (TEXT, UNIQUE)
- `phone` (TEXT)
- `address` (TEXT)
- `city` (TEXT)
- `state` (TEXT)
- `zip_code` (TEXT)
- `country` (TEXT)
- `created_at` (TIMESTAMP)
- **Expected Row Count**: 10,000

### 2. products.csv
- `product_id` (INTEGER, PRIMARY KEY)
- `product_name` (TEXT)
- `category` (TEXT)
- `subcategory` (TEXT)
- `price` (DECIMAL)
- `cost` (DECIMAL)
- `stock_quantity` (INTEGER)
- `description` (TEXT)
- `created_at` (TIMESTAMP)
- **Expected Row Count**: 5,000

### 3. orders.csv
- `order_id` (INTEGER, PRIMARY KEY)
- `customer_id` (INTEGER, FOREIGN KEY)
- `order_date` (TIMESTAMP)
- `status` (TEXT)
- `total_amount` (DECIMAL)
- `shipping_address` (TEXT)
- `payment_method` (TEXT)
- **Expected Row Count**: 50,000

### 4. order_items.csv
- `order_item_id` (INTEGER, PRIMARY KEY)
- `order_id` (INTEGER, FOREIGN KEY)
- `product_id` (INTEGER, FOREIGN KEY)
- `quantity` (INTEGER)
- `unit_price` (DECIMAL)
- `subtotal` (DECIMAL)
- **Expected Row Count**: 150,000

### 5. transactions.csv
- `transaction_id` (INTEGER, PRIMARY KEY)
- `order_id` (INTEGER, FOREIGN KEY)
- `transaction_date` (TIMESTAMP)
- `amount` (DECIMAL)
- `payment_status` (TEXT)
- `payment_gateway` (TEXT)
- `transaction_reference` (TEXT, UNIQUE)
- **Expected Row Count**: 50,000

