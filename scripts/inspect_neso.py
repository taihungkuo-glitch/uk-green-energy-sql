import csv
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_FILE = PROJECT_ROOT / "data/raw/neso_sample.csv"

API_URL = "https://api.neso.energy/api/3/action/datastore_search"

RESOURCE_ID = "f93d1835-75bc-43e5-84ad-12472b180a98"

query = urlencode({
    "resource_id": RESOURCE_ID,
    "limit": 5,
})

request = Request(
    f"{API_URL}?{query}",
    headers={"User-Agent": "GreenEnergySQLPortfolio/1.0"},
)

with urlopen(request, timeout=30) as response:
    data = json.load(response)

if not data.get("success"):
    raise RuntimeError("NESO API returned an unsuccessful response.")

records = data["result"]["records"]

if not records:
    raise RuntimeError("No records returned.")

columns = [
    column for column in records[0]
    if column != "_id"
]

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()

    for record in records:
        writer.writerow({
            column: record.get(column)
            for column in columns
        })

print("\nNESO DATA INSPECTION")
print("=" * 50)

print(f"Downloaded records: {len(records)}")
print(f"Number of columns: {len(columns)}")

print("\nCOLUMN NAMES:")
for column in columns:
    print(f"  {column}")

print("\nFIRST RECORD:")
for column in columns:
    print(f"  {column}: {records[0].get(column)}")

print(f"\nCSV saved to: {OUTPUT_FILE}")
