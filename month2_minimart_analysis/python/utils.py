# Utility functions for data conversion and filtering
import pandas as pd

def load_data():
    """Load customers, products, and orders CSVs from sql folder."""
    customers = pd.read_csv("../sql/customers_data.csv")
    products = pd.read_csv("../sql/products_data.csv")
    orders = pd.read_csv("../sql/orders_data.csv")
    return customers, products, orders

def apply_discount(price, threshold=50, discount=0.1):
    """Apply discount if price exceeds threshold."""
    return price * (1 - discount) if price > threshold else price

def convert_currency(price, rate=150):
    """Convert product price to another currency (e.g., USD→KES)."""
    return price * rate

def flag_large_order(total, threshold=100):
    """Flag orders exceeding a given total threshold."""
    return total > threshold
