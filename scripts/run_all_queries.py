from pathlib import Path
import subprocess
import sys
import csv


# STEP 1: Define project paths
project_folder = Path(__file__).resolve().parents[1]

query_runner = project_folder / "scripts/run_query.py"
results_folder = project_folder / "results"


# STEP 2: Define SQL queries and expected output rows
queries = {
    "01_annual_generation.sql": 2,
    "02_data_quality.sql": 2,
    "03_monthly_generation.sql": 24,
    "04_energy_mix.sql": 20,
    "05_carbon_intensity.sql": 8,
    "06_year_on_year.sql": 12,
    "07_hourly_patterns.sql": 48,
}


# STEP 3: Execute each SQL query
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

    # STEP 4: Validate generated output
    output_file = (
        results_folder / f"{Path(filename).stem}.csv"
    )

    with open(output_file, encoding="utf-8") as file:

        reader = csv.DictReader(file)
        rows = list(reader)

    actual_rows = len(rows)

    if actual_rows != expected_rows:
        raise ValueError(
            f"{filename}: expected {expected_rows} rows, "
            f"but received {actual_rows}."
        )

    print(f"PASSED: {actual_rows} result rows")


# STEP 5: Report successful completion
print("\n" + "=" * 60)
print("All SQL queries completed successfully.")
print(f"Total queries executed: {len(queries)}")
print(f"Results saved to: {results_folder}")
print("=" * 60)