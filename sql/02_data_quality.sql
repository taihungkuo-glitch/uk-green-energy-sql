-- Annual electricity data-quality assessment

WITH time_check AS (
    SELECT
        *,
        SUBSTR(datetime_utc, 1, 4) AS year,

        CAST(
            STRFTIME('%s', datetime_utc) AS INTEGER
        ) AS timestamp_seconds

    FROM generation_mix
),

interval_check AS (
    SELECT
        *,
        timestamp_seconds - LAG(timestamp_seconds)
        OVER (
            PARTITION BY year
            ORDER BY timestamp_seconds
        ) AS interval_seconds

    FROM time_check
)

SELECT
    year,

    COUNT(*) AS total_records,

    CASE
        WHEN year = '2024' THEN 17568
        WHEN year = '2025' THEN 17520
    END AS expected_records,

    COUNT(timestamp_seconds)
        - COUNT(DISTINCT timestamp_seconds)
        AS duplicate_timestamps,

    SUM(
        CASE
            WHEN timestamp_seconds IS NULL THEN 1
            ELSE 0
        END
    ) AS invalid_timestamps,

    SUM(
        CASE
            WHEN interval_seconds != 1800 THEN 1
            ELSE 0
        END
    ) AS irregular_intervals,

    SUM(
        CASE
            WHEN total_mix_mw IS NULL THEN 1
            ELSE 0
        END
    ) AS missing_generation,

    SUM(
        CASE
            WHEN renewable_mw IS NULL THEN 1
            ELSE 0
        END
    ) AS missing_renewable,

    SUM(
        CASE
            WHEN carbon_intensity_gco2_kwh IS NULL THEN 1
            ELSE 0
        END
    ) AS missing_carbon_intensity,

    SUM(
        CASE
            WHEN total_mix_mw <= 0 THEN 1
            ELSE 0
        END
    ) AS invalid_generation,

    DATETIME(MIN(timestamp_seconds), 'unixepoch')
        AS first_timestamp,

    DATETIME(MAX(timestamp_seconds), 'unixepoch')
        AS last_timestamp

FROM interval_check

GROUP BY year

ORDER BY year;