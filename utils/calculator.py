# utils/calculator.py
import re
from utils.specs_loader import get_machine_specs


def calculate_cost(skus, config):
    """
    Calculates the monthly cost for a given machine type and region,
    using SKUs from the Cloud Billing Catalog API and local machine specs.
    """

    region = config["region"]
    machine_type = config["machine_type"]
    hours = config["hours_per_month"]

    # Get vCPUs and memory (GB)
    vcpus, mem_gb = get_machine_specs(machine_type)

    # Family (e.g., n1, e2, n2)
    family = machine_type.split("-")[0].upper()

    core_price = ram_price = 0.0

    # Prepare flexible match patterns
    family_pattern = re.compile(rf"\b{family}\b", re.IGNORECASE)
    core_pattern = re.compile(r"core", re.IGNORECASE)
    ram_pattern = re.compile(r"ram", re.IGNORECASE)

    # Simplify region to detect in strings (e.g., "us", "europe", etc.)
    region_hint = region.split("-")[0].lower()

    matches = []

    for sku in skus:
        desc = sku.description.lower()

        # Only look at SKUs that mention our region somehow
        if region_hint not in desc and not any(region_hint in r.lower() for r in sku.service_regions):
            continue

        # Must contain our VM family (n1, e2, etc.)
        if not family_pattern.search(desc):
            continue

        # Determine if it's core or RAM
        try:
            price = sku.pricing_info[0].pricing_expression.tiered_rates[0].unit_price.nanos / 1e9
        except Exception:
            continue

        if core_pattern.search(desc):
            core_price = price
            matches.append(("core", desc))
        elif ram_pattern.search(desc):
            ram_price = price
            matches.append(("ram", desc))

    # Debugging info
    if not core_price or not ram_price:
        print("\n[DEBUG] Found these SKUs for", family, "in", region, ":")
        for kind, m in matches:
            print(f"   • {kind.upper()}: {m}")
        raise ValueError(f"Could not find core/ram SKUs for {family} in {region}")

    # Compute cost
    total = (core_price * vcpus + ram_price * mem_gb) * hours
    avg_unit = total / hours

    return round(total, 4), round(avg_unit, 6)
