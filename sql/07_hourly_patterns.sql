-- Average hourly electricity generation patterns

WITH hourly_summary AS (

    SELECT
        SUBSTR(datetime_utc, 1, 4) AS year,

        SUBSTR(datetime_utc, 12, 2) AS hour_utc,

        COUNT(*) AS observations,

        AVG(total_mix_mw) AS avg_total_mix_mw,

        AVG(wind_mw + embedded_wind_mw)
            AS avg_wind_mw,

        AVG(solar_mw) AS avg_solar_mw,

        AVG(gas_mw) AS avg_gas_mw,

        100.0 * SUM(renewable_mw)
            / NULLIF(SUM(total_mix_mw), 0)
            AS renewable_share_pct,

        100.0 * SUM(gas_mw)
            / NULLIF(SUM(total_mix_mw), 0)
            AS gas_share_pct,

        AVG(carbon_intensity_gco2_kwh)
            AS avg_carbon_intensity

    FROM generation_mix

    GROUP BY
        SUBSTR(datetime_utc, 1, 4),
        SUBSTR(datetime_utc, 12, 2)

)

SELECT
    year,

    hour_utc,

    observations,

    ROUND(avg_total_mix_mw, 2)
        AS avg_total_mix_mw,

    ROUND(avg_wind_mw, 2)
        AS avg_wind_mw,

    ROUND(avg_solar_mw, 2)
        AS avg_solar_mw,

    ROUND(avg_gas_mw, 2)
        AS avg_gas_mw,

    ROUND(renewable_share_pct, 2)
        AS renewable_share_pct,

    ROUND(gas_share_pct, 2)
        AS gas_share_pct,

    ROUND(avg_carbon_intensity, 2)
        AS avg_carbon_intensity,

    DENSE_RANK() OVER (
        PARTITION BY year
        ORDER BY avg_carbon_intensity ASC
    ) AS low_carbon_rank

FROM hourly_summary

ORDER BY
    year,
    hour_utc;