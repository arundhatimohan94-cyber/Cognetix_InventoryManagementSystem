# Inventory Management System

## Features

- Add Product
- View Products
- Update Product
- Delete Product
- Low Stock Report
- Product Count
- Bulk Update
- Data Validation

## Technologies Used

- Python
- MySQL
- mysql-connector-python
- Tabulate

## Installation

1. Install dependencies:

pip install -r requirements.txt

2. Create database using database.sql.

3. Update MySQL password in inventory_system.py.

4. Run:

python inventory_system.py

## Database Schema

products(
    product_id VARCHAR(20) PRIMARY KEY,
    product_name VARCHAR(100),
    quantity INT,
    price DECIMAL(10,2),
    category VARCHAR(50)
)