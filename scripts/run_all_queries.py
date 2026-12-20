from pathlib import Path
import subprocess
import sys
import csv


# STEP 1: Define project paths
project_folder = Path(__file__).resolve().parents[1]

query_runner = project_folder / "scripts/run_query.py"
results_folder = project_folder / "results"


# STEP 2: Define expected query results
queries = {
    "01_annual_generation.sql": 2,
    "02_data_quality.sql": 2,
    "03_monthly_generation.sql": 24,
    "04_energy_mix.sql": 20,
    "05_carbon_intensity.sql": 8,
    "06_year_on_year.sql": 12,
    "07_hourly_patterns.sql": 48,
}


# STEP 3: Define data-quality validation
def validate_data_quality(rows):

    expected_records = {
        "2024": 17568,
        "2025": 17520,
    }

    error_columns = [
        "duplicate_timestamps",
        "invalid_timestamps",
        "irregular_intervals",
        "missing_generation",
        "missing_renewable",
        "missing_carbon_intensity",
        "invalid_generation",
    ]

    years = [row["year"] for row in rows]

    if sorted(years) != sorted(expected_records):
        raise ValueError("Unexpected years in the dataset.")

    for row in rows:

        year = row["year"]
        expected = expected_records[year]

        if int(row["total_records"]) != expected:
            raise ValueError(
                f"{year}: incorrect observation count."
            )

        if int(row["expected_records"]) != expected:
            raise ValueError(
                f"{year}: incorrect expected count."
            )

        for column in error_columns:

            if int(row[column]) != 0:
                raise ValueError(
                    f"{year}: data-quality failure "
                    f"in {column}"
                )

        if row["first_timestamp"] != f"{year}-01-01 00:00:00":
            raise ValueError(
                f"{year}: incorrect starting timestamp."
            )

        if row["last_timestamp"] != f"{year}-12-31 23:30:00":
            raise ValueError(
                f"{year}: incorrect ending timestamp."
            )

    print("PASSED: All source data-quality checks")


# STEP 4: Execute all analytical queries
print("=" * 60)
print("GB Green Energy SQL Analysis")
print("=" * 60)

for filename, expected_rows in queries.items():

    print(f"\nRunning: {filename}")

    subprocess.run(
        [
            sys.executable,
            str(query_runner),
            f"sql/{filename}",
        ],
        cwd=project_folder,
        check=True,
        stdout=subprocess.DEVNULL,
    )

    output_file = (
        results_folder / f"{Path(filename).stem}.csv"
    )

    with open(
        output_file,
        encoding="utf-8",
    ) as file:

        reader = csv.DictReader(file)
        rows = list(reader)

    actual_rows = len(rows)

    if actual_rows != expected_rows:
        raise ValueError(
            f"{filename}: expected {expected_rows} rows, "
            f"but received {actual_rows}."
        )

    print(f"PASSED: {actual_rows} result rows")

    if filename == "02_data_quality.sql":
        validate_data_quality(rows)


# STEP 5: Report successful completion
print("\n" + "=" * 60)
print("All SQL queries completed successfully.")
print("All implemented data-quality checks passed.")
print(f"Total queries executed: {len(queries)}")
print(f"Results saved to: {results_folder}")
print("=" * 60)