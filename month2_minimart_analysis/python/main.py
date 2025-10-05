# Entry point for the MiniMart data reporting system
from utils import load_data, apply_discount, convert_currency, flag_large_order
from report_generator import generate_report
import pandas as pd
import json

def main():
    # Load base data
    customers, products, orders = load_data()

    # ✅ Simulate new orders using a list of dicts
    new_orders = [
        {"order_id": 6, "customer_id": 2, "product_id": 1, "quantity": 3},
        {"order_id": 7, "customer_id": 3, "product_id": 2, "quantity": 5},
        {"order_id": 8, "customer_id": 1, "product_id": 3, "quantity": 10},
    ]
    new_orders_df = pd.DataFrame(new_orders)

    # Merge new orders into existing ones
    orders = pd.concat([orders, new_orders_df], ignore_index=True)

    # ✅ Apply discounts and currency conversion on products
    products["discounted_price"] = products["price"].apply(apply_discount)
    products["price_in_kes"] = products["discounted_price"].apply(convert_currency)

    # ✅ Flag large orders (> $100 before conversion)
    orders_with_prices = orders.merge(products, on="product_id")
    orders_with_prices["order_total"] = orders_with_prices["discounted_price"] * orders_with_prices["quantity"]
    orders_with_prices["large_order"] = orders_with_prices["order_total"].apply(flag_large_order)

    # Generate report
    report = generate_report(customers, products, orders)

    # Print results
    print("==== MiniMart Report ====")
    for key, value in report.items():
        print(f"{key}: {value}")

    # Save report to JSON
    with open("report.json", "w") as f:
        json.dump(report, f, indent=4)

    print("\n✅ Report saved to report.json")

if __name__ == "__main__":
    main()
