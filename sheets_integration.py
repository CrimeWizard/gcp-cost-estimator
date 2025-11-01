# sheets_integration.py
import gspread
from google.oauth2.service_account import Credentials
from utils.billing_api import fetch_skus
from utils.calculator import calculate_cost

# --- Google API scopes (required for Sheets + Drive access) ---
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

# --- Authenticate the service account ---
creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPES)
gc = gspread.authorize(creds)

# --- Your spreadsheet name (must match the exact title in Google Drive) ---
SPREADSHEET_NAME = "Google Cloud Pricing"
worksheet = gc.open(SPREADSHEET_NAME).sheet1

# --- Read input values (first row of data) ---
machine_type = worksheet.acell("A2").value
region = worksheet.acell("B2").value
hours = float(worksheet.acell("C2").value)

# --- Build config dictionary ---
config = {
    "service": "Compute Engine",
    "machine_type": machine_type,
    "region": region,
    "hours_per_month": hours
}

print("Fetching pricing info from Google Cloud API...")
skus = fetch_skus("Compute Engine")

print("Calculating estimated cost...")
total_cost, unit_price = calculate_cost(skus, config)

# --- Write headers (safe for re-runs) ---
worksheet.update(values=[["Unit Price (USD/hr)"]], range_name="D1")
worksheet.update(values=[["Estimated Monthly Cost (USD)"]], range_name="E1")

# --- Write results ---
worksheet.update(values=[[round(unit_price, 5)]], range_name="D2")
worksheet.update(values=[[round(total_cost, 2)]], range_name="E2")

print("✅ Pricing updated successfully in Google Sheet!")
