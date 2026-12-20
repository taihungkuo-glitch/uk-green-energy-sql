-- Year-on-year electricity market comparison

WITH monthly_summary AS (

    SELECT
        SUBSTR(datetime_utc, 1, 4) AS year,

        SUBSTR(datetime_utc, 6, 2) AS month,

        AVG(wind_mw + embedded_wind_mw)
            AS avg_wind_mw,

        AVG(solar_mw)
            AS avg_solar_mw,

        100.0 * SUM(renewable_mw)
            / NULLIF(SUM(total_mix_mw), 0)
            AS renewable_share,

        100.0 * SUM(gas_mw)
            / NULLIF(SUM(total_mix_mw), 0)
            AS gas_share,

        100.0 * SUM(nuclear_mw)
            / NULLIF(SUM(total_mix_mw), 0)
            AS nuclear_share,

        AVG(carbon_intensity_gco2_kwh)
            AS carbon_intensity

    FROM generation_mix

    GROUP BY
        SUBSTR(datetime_utc, 1, 4),
        SUBSTR(datetime_utc, 6, 2)

),

previous_year AS (

    SELECT
        *,

        LAG(avg_wind_mw) OVER (
            PARTITION BY month
            ORDER BY year
        ) AS previous_wind,

        LAG(avg_solar_mw) OVER (
            PARTITION BY month
            ORDER BY year
        ) AS previous_solar,

        LAG(renewable_share) OVER (
            PARTITION BY month
            ORDER BY year
        ) AS previous_renewable_share,

        LAG(gas_share) OVER (
            PARTITION BY month
            ORDER BY year
        ) AS previous_gas_share,

        LAG(nuclear_share) OVER (
            PARTITION BY month
            ORDER BY year
        ) AS previous_nuclear_share,

        LAG(carbon_intensity) OVER (
            PARTITION BY month
            ORDER BY year
        ) AS previous_carbon

    FROM monthly_summary

)

SELECT
    year,

    month,

    ROUND(
        100.0 * (avg_wind_mw - previous_wind)
        / NULLIF(previous_wind, 0),
        2
    ) AS wind_yoy_pct,

    ROUND(
        100.0 * (avg_solar_mw - previous_solar)
        / NULLIF(previous_solar, 0),
        2
    ) AS solar_yoy_pct,

    ROUND(
        renewable_share - previous_renewable_share,
        2
    ) AS renewable_share_change_pp,

    ROUND(
        gas_share - previous_gas_share,
        2
    ) AS gas_share_change_pp,

    ROUND(
        nuclear_share - previous_nuclear_share,
        2
    ) AS nuclear_share_change_pp,

    ROUND(previous_carbon, 2)
        AS carbon_intensity_2024,

    ROUND(carbon_intensity, 2)
        AS carbon_intensity_2025,

    ROUND(
        100.0 * (carbon_intensity - previous_carbon)
        / NULLIF(previous_carbon, 0),
        2
    ) AS carbon_intensity_yoy_pct

FROM previous_year

WHERE year = '2025'

ORDER BY month;