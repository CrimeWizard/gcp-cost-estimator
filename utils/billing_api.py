# utils/billing_api.py
from google.cloud import billing_v1

def fetch_skus(service_name: str):
    """
    Fetch SKUs for a specific Google Cloud service using the Cloud Billing Catalog API.
    """
    client = billing_v1.CloudCatalogClient()

    # Find the service (like "Compute Engine")
    services = list(client.list_services())
    service = next((s for s in services if service_name.lower() in s.display_name.lower()), None)
    if not service:
        raise ValueError(f"Service '{service_name}' not found in Cloud Catalog.")

    # Fetch SKUs
    skus = list(client.list_skus(parent=service.name))
    return skus
