from pathlib import Path
import sqlite3
import argparse
import csv


# STEP 1: Define project paths
project_folder = Path(__file__).resolve().parents[1]

database_file = (
    project_folder
    / "data/processed/gb_electricity_2024_2025.sqlite"
)

results_folder = project_folder / "results"


# STEP 2: Accept a SQL filename from the terminal
parser = argparse.ArgumentParser(
    description="Execute a green energy SQL query"
)

parser.add_argument(
    "sql_file",
    help="Path to the SQL query file"
)

args = parser.parse_args()

sql_file = project_folder / args.sql_file


# STEP 3: Validate input files
if not database_file.is_file():
    raise FileNotFoundError(
        f"Database not found: {database_file}"
    )

if not sql_file.is_file():
    raise FileNotFoundError(
        f"SQL file not found: {sql_file}"
    )


# STEP 4: Read and execute SQL
query = sql_file.read_text(encoding="utf-8")

connection = sqlite3.connect(
    database_file.as_uri() + "?mode=ro",
    uri=True
)

try:
    cursor = connection.execute(query)

    columns = [
        column[0] for column in cursor.description
    ]

    rows = cursor.fetchall()

finally:
    connection.close()


# STEP 5: Display results
print(f"\nQuery: {sql_file.name}\n")

print(" | ".join(columns))

for row in rows:
    print(" | ".join(str(value) for value in row))

print(f"\nNumber of result rows: {len(rows)}")


# STEP 6: Export results as CSV
results_folder.mkdir(parents=True, exist_ok=True)

output_file = results_folder / f"{sql_file.stem}.csv"

with open(
    output_file,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file, lineterminator="\n")
    writer.writerow(columns)
    writer.writerows(rows)

print(f"\nResults saved to: {output_file}")