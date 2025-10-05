# Code to generate dictionary summary reports
def generate_report(customers, products, orders):
    """Generate a dictionary report with key metrics."""

    # Merge orders with products
    orders_with_prices = orders.merge(products, on="product_id")
    orders_with_prices["revenue"] = orders_with_prices["price"] * orders_with_prices["quantity"]

    # ✅ Total products sold
    total_products_sold = int(orders["quantity"].sum())

    # ✅ Most popular product
    popular_product_id = orders.groupby("product_id")["quantity"].sum().idxmax()
    popular_product = products.loc[products["product_id"] == popular_product_id, "product_name"].values[0]

    # ✅ Revenue per customer
    revenue_per_customer = (
        orders_with_prices.groupby("customer_id")["revenue"].sum().to_dict()
    )

    report = {
        "total_products_sold": total_products_sold,
        "most_popular_product": popular_product,
        "revenue_per_customer": revenue_per_customer
    }
    return report
