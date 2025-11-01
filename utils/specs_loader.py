# utils/specs_loader.py
import json
import os

LOCAL_DATA = os.path.join(os.path.dirname(__file__), "machine_specs_data.json")


def get_machine_specs(machine_type):
    """
    Loads vCPUs and memory (GB) for a given machine type from a local JSON file.
    This avoids all network calls and works with no billing.
    """
    if not os.path.exists(LOCAL_DATA):
        raise FileNotFoundError(f"Local specs file not found: {LOCAL_DATA}")

    with open(LOCAL_DATA, "r") as f:
        data = json.load(f)

    if machine_type not in data:
        raise ValueError(f"Machine type '{machine_type}' not found in local specs.")

    info = data[machine_type]
    return info["vcpus"], info["memory_gb"]
