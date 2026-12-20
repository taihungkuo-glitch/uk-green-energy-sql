
# Great Britain Electricity Generation and Carbon Intensity Analysis

**SQL | Python | SQLite | Energy Analytics | Data Quality | Business Intelligence**

## Project Overview

An end-to-end data analytics project investigating electricity generation, renewable energy penetration and carbon intensity in Great Britain during 2024 and 2025.

Using publicly available data from the National Energy System Operator (NESO), the project examines changes in electricity source composition, seasonal generation patterns and their relationships with carbon intensity.

The workflow demonstrates data acquisition, database development, SQL analysis, data validation, automation and business-oriented interpretation.

## Key Insights

![Renewable electricity share and carbon intensity](visuals/renewable_share_carbon_intensity.png)

Higher renewable electricity shares were consistently associated with lower average carbon intensity. In 2025, observations in the highest renewable share category had approximately 74.5% lower average carbon intensity than observations in the lowest category.

However, annual average carbon intensity increased despite renewable electricity growth, highlighting the importance of considering the entire electricity mix.

### Key Performance Indicators

| Indicator | 2024 | 2025 | Change |
|---|---:|---:|---:|
| Half-hourly observations | 17,568 | 17,520 | — |
| Renewable electricity share | 36.37% | 37.75% | +1.38 pp |
| Wind generation (GWh) | 82,653.73 | 85,845.68 | +3.9% |
| Solar generation (GWh) | 14,064.03 | 18,660.75 | +32.7% |
| Gas generation (GWh) | 72,618.33 | 77,306.15 | +6.5% |
| Nuclear generation (GWh) | 38,365.50 | 34,153.29 | −11.0% |
| Average carbon intensity (gCO₂/kWh) | 124.00 | 126.85 | +2.3% |

## Research Questions

1. How did electricity generation change between 2024 and 2025?
2. How does renewable electricity generation vary across seasons?
3. How did individual electricity sources contribute to the changing electricity mix?
4. What is the relationship between renewable electricity share and carbon intensity?
5. Which months experienced the largest year-on-year changes?
6. How do generation and carbon intensity vary throughout the day?

## Electricity Mix Comparison

![Electricity mix comparison](visuals/energy_mix_comparison.png)

Wind remained the largest individual source in the recorded electricity mix during both years.

Reported solar generation increased by approximately 33%. However, gas generation also increased by approximately 6.5%, while nuclear generation declined by approximately 11%.

These changes provide a plausible explanation for the increase in annual average carbon intensity, although the descriptive analysis alone cannot establish causation.

## Seasonal Renewable Generation

![Monthly wind and solar generation](visuals/monthly_generation_trends.png)

Solar electricity generation exhibited clear seasonal patterns, with substantially higher output during spring and summer.

Wind generation generally contributed more electricity during colder months, although considerable monthly variation was observed.

Reported solar generation in 2025 exceeded the corresponding 2024 monthly values in 11 out of 12 months.

## Year-on-Year Analysis

The SQL LAG() window function was used to compare corresponding months across 2024 and 2025.

| Indicator | April | August | November |
|---|---:|---:|---:|
| Wind generation change | −39.03% | −17.01% | +49.39% |
| Solar generation change | +58.29% | +20.25% | +43.54% |
| Renewable share change | −9.09 pp | −4.49 pp | +12.46 pp |
| Gas share change | +9.12 pp | +6.74 pp | −10.53 pp |
| Carbon intensity change | +38.66% | +38.01% | −21.41% |

In April and August 2025, declining wind generation and increasing gas contributions coincided with higher carbon intensity.

In November 2025, increased renewable generation and lower gas dependency coincided with reduced carbon intensity.

Wind and solar year-on-year comparisons in this table use average power to account for differences in month length.

## Dataset

- **Source:** National Energy System Operator (NESO)
- **Dataset:** Historic GB Generation Mix
- **Period:** January 2024 to December 2025
- **Frequency:** Half-hourly
- **Total observations:** 35,088

The dataset includes electricity generation by source,
renewable and fossil fuel totals, electricity imports
and carbon intensity.

[Historic Generation Mix and Carbon Intensity](https://www.neso.energy/data-portal/historic-generation-mix)

**Data version:** The analytical outputs included in this
repository were first published on 20 December 2026.
NESO may revise historical measurements, so regenerated
outputs may differ from the published snapshot.

## Data Quality Assessment

| Validation check | Result |
|---|---|
| Expected observation counts | Passed |
| Duplicate timestamps | 0 |
| Invalid timestamps | 0 |
| Irregular time intervals | 0 |
| Missing total generation values | 0 |
| Missing renewable generation values | 0 |
| Missing carbon intensity values | 0 |
| Non-positive total generation values | 0 |

The selected dataset contained complete half-hourly timestamp coverage across both years.

These checks establish data completeness and structural consistency but do not independently verify the accuracy of the source measurements.

## Technical Skills

| Technology | Application |
|---|---|
| SQL | Data aggregation, transformation and exploratory analysis |
| SQLite | Database creation and query execution |
| Python | Data acquisition and workflow automation |
| Pandas | Preparing SQL outputs for visualisation |
| NumPy | Numerical operations and plotting positions |
| Matplotlib | Data visualisation and analytical reporting |
| Git and GitHub | Version control and documentation |

### SQL Techniques Demonstrated

- Common Table Expressions (CTEs)
- Aggregate functions
- Conditional logic using CASE WHEN
- UNION ALL transformations
- Date and time processing
- NULLIF for safe division
- LAG() for year-on-year comparisons
- DENSE_RANK() for hourly carbon intensity ranking
- Data completeness and consistency checks

## Analysis Workflow

| SQL script | Purpose |
|---|---|
| 01_annual_generation.sql | Annual electricity generation and renewable share |
| 02_data_quality.sql | Timestamp and measurement validation |
| 03_monthly_generation.sql | Seasonal renewable generation trends |
| 04_energy_mix.sql | Electricity source composition |
| 05_carbon_intensity.sql | Renewable share and carbon intensity comparison |
| 06_year_on_year.sql | Monthly year-on-year changes |
| 07_hourly_patterns.sql | Hourly generation and carbon intensity patterns |

Python scripts automate database creation, SQL execution, CSV export and visualisation.

## Project Structure

```text
uk-green-energy-sql/
├── scripts/
│   ├── inspect_neso.py
│   ├── build_database.py
│   ├── run_query.py
│   ├── run_all_queries.py
│   └── visualise_results.py
├── sql/
│   ├── 01_annual_generation.sql
│   ├── 02_data_quality.sql
│   ├── 03_monthly_generation.sql
│   ├── 04_energy_mix.sql
│   ├── 05_carbon_intensity.sql
│   ├── 06_year_on_year.sql
│   └── 07_hourly_patterns.sql
├── results/
│   └── Seven analytical CSV files
├── visuals/
│   ├── energy_mix_comparison.png
│   ├── monthly_generation_trends.png
│   └── renewable_share_carbon_intensity.png
├── requirements.txt
├── README.md
└── .gitignore
```

Raw source data and local SQLite database files are excluded from Git tracking and can be recreated using the supplied scripts.

## Reproducing the Analysis

The workflow was developed and tested using Python 3.14
on macOS. The primary Python dependency versions are
specified in `requirements.txt` to support reproducibility.

### 1. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Build the SQLite database

```bash
python scripts/build_database.py
```

### 3. Execute all SQL queries

```bash
python scripts/run_all_queries.py
```

The batch workflow executes all seven analytical queries
and validates their expected output sizes.

Automated data-quality checks verify annual observation
counts, timestamp coverage, duplicate records, irregular
intervals, missing measurements and invalid generation values.

The workflow stops if validation fails.

### 4. Generate visualisations

```bash
python scripts/visualise_results.py
```

Alternatively, individual SQL queries can be executed using:

```bash
python scripts/run_query.py sql/01_annual_generation.sql
```

Generated analytical CSV files are saved in results/, and figures are saved in visuals/.

## Limitations

- The two-year analysis period does not establish long-term electricity market trends.
- Statistical associations do not establish causation.
- Carbon intensity averages are time-weighted rather than generation-weighted.
- Electricity imports and storage are supply components rather than primary generation technologies.
- Generation categories follow the source dataset's definitions.
- Some solar and battery contributions may be included in the provider's Other category.
- Hourly comparisons use UTC rather than UK local time.
- Historical hourly patterns do not guarantee future carbon intensity levels.
- Historical data may be revised by NESO, so reproduced numerical results may differ.

## Data Attribution

Supported by National Energy SO Open Data

Source: National Energy System Operator (NESO).

The source dataset is available under the [NESO Open Data Licence](https://www.neso.energy/data-portal/neso-open-licence).

This is an independent portfolio project and is not affiliated with or endorsed by NESO.

## Future Development

- Interactive Power BI dashboard for electricity generation and carbon intensity.
- Electricity demand forecasting using machine learning.
- Extended historical analysis and renewable energy trend assessment.

## Author

Tai Hung Kuo

MSc Materials Chemistry, University of Edinburgh

Independent data analytics portfolio project combining SQL, Python, scientific analytical skills and an interest in the energy transition.
