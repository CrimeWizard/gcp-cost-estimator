# main.py
from utils.billing_api import fetch_skus
from utils.calculator import calculate_cost
import json


def main():
    # Example configuration (you can later load this from JSON or user input)
    config = {
        "service": "Compute Engine",
        "machine_type": "e2-medium",
        "region": "us-central1",
        "hours_per_month": 730  # roughly one month
    }

    print("Fetching SKUs from Google Cloud Catalog API...")
    skus = fetch_skus(config["service"])

    print("Calculating cost...")
    total_cost, unit_price = calculate_cost(skus, config)

    # Format and print result
    result = {
        "service": config["service"],
        "machine_type": config["machine_type"],
        "region": config["region"],
        "unit_price_usd": unit_price,
        "monthly_hours": config["hours_per_month"],
        "estimated_monthly_cost_usd": total_cost,
    }

    print("\nResult:\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
