import csv
import io
import sqlite3
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DATABASE = ROOT / "data/processed/gb_electricity_2024_2025.sqlite"

SOURCE_URL = (
    "https://api.neso.energy/dataset/"
    "88313ae5-94e4-4ddc-a790-593554d8c6b9/"
    "resource/f93d1835-75bc-43e5-84ad-12472b180a98/"
    "download/df_fuel_ckan.csv"
)

# Source columns mapped to our SQLite column names.
FIELDS = {
    "GAS": "gas_mw",
    "COAL": "coal_mw",
    "NUCLEAR": "nuclear_mw",
    "WIND": "wind_mw",
    "WIND_EMB": "embedded_wind_mw",
    "HYDRO": "hydro_mw",
    "IMPORTS": "imports_mw",
    "BIOMASS": "biomass_mw",
    "OTHER": "other_mw",
    "SOLAR": "solar_mw",
    "STORAGE": "storage_mw",
    "GENERATION": "total_mix_mw",
    "RENEWABLE": "renewable_mw",
    "FOSSIL": "fossil_mw",
    "CARBON_INTENSITY": "carbon_intensity_gco2_kwh",
}

START = "2024-01-01"
END = "2026-01-01"


def main():
    DATABASE.parent.mkdir(parents=True, exist_ok=True)

    # Build a temporary database first so a failed download
    # does not replace an existing completed database.
    temporary_db = DATABASE.with_suffix(".tmp.sqlite")
    temporary_db.unlink(missing_ok=True)

    conn = sqlite3.connect(temporary_db)

    try:
        numeric_columns = list(FIELDS.values())

        definitions = ",\n".join(
            f"{name} REAL" for name in numeric_columns
        )

        conn.execute(
            f"""
            CREATE TABLE generation_mix (
                datetime_utc TEXT PRIMARY KEY,
                {definitions}
            )
            """
        )

        column_names = ["datetime_utc"] + numeric_columns
        placeholders = ", ".join("?" for _ in column_names)

        insert_sql = (
            f"INSERT INTO generation_mix "
            f"({', '.join(column_names)}) "
            f"VALUES ({placeholders})"
        )

        request = Request(
            SOURCE_URL,
            headers={"User-Agent": "GreenEnergySQLPortfolio/1.0"},
        )

        print("Downloading NESO historic generation-mix CSV...")
        print("Selecting records from 2024 and 2025.")

        imported = 0
        batch = []

        with urlopen(request, timeout=120) as response:
            text_stream = io.TextIOWrapper(
                response,
                encoding="utf-8-sig",
                newline="",
            )
            reader = csv.DictReader(text_stream)

            required = {"DATETIME"} | set(FIELDS)
            missing = required - set(reader.fieldnames or [])

            if missing:
                raise ValueError(
                    f"Missing expected columns: {sorted(missing)}"
                )

            for record in reader:
                timestamp = (record["DATETIME"] or "").strip()

                if not START <= timestamp[:10] < END:
                    continue

                values = [timestamp]

                for source_column in FIELDS:
                    raw = (record[source_column] or "").strip()
                    values.append(
                        float(raw) if raw else None
                    )

                batch.append(tuple(values))

                if len(batch) >= 1000:
                    conn.executemany(insert_sql, batch)
                    imported += len(batch)
                    batch.clear()

        if batch:
            conn.executemany(insert_sql, batch)
            imported += len(batch)

        if imported == 0:
            raise ValueError(
                "No records for 2024–2025 were found."
            )

        conn.execute(
            "CREATE INDEX idx_generation_date "
            "ON generation_mix(datetime_utc)"
        )

        conn.commit()

        print("\nDATABASE SUMMARY")
        print("=" * 50)

        rows = conn.execute(
            """
            SELECT
                COUNT(*),
                MIN(datetime_utc),
                MAX(datetime_utc)
            FROM generation_mix
            """
        ).fetchone()

        print(f"Imported records: {rows[0]:,}")
        print(f"Earliest timestamp: {rows[1]}")
        print(f"Latest timestamp: {rows[2]}")

        print("\nRECORDS BY YEAR")

        for year, count in conn.execute(
            """
            SELECT
                substr(datetime_utc, 1, 4) AS year,
                COUNT(*) AS records
            FROM generation_mix
            GROUP BY year
            ORDER BY year
            """
        ):
            print(f"{year}: {count:,} records")

    except Exception:
        conn.rollback()
        conn.close()
        temporary_db.unlink(missing_ok=True)
        raise

    conn.close()
    temporary_db.replace(DATABASE)

    print(f"\nDatabase saved to: {DATABASE}")


if __name__ == "__main__":
    main()
