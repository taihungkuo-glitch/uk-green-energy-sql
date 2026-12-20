
-- Compare electricity generation in 2024 and 2025

SELECT
    substr(datetime_utc, 1, 4) AS year,

    COUNT(*) AS records,

    ROUND(AVG(total_mix_mw), 2) AS avg_total_mix_mw,

    ROUND(
        AVG(wind_mw + embedded_wind_mw), 2
    ) AS avg_wind_mw,

    ROUND(AVG(solar_mw), 2) AS avg_solar_mw,

    ROUND(
        100.0 * SUM(renewable_mw)
        / NULLIF(SUM(total_mix_mw), 0),
        2
    ) AS renewable_share_pct,

    ROUND(
        AVG(carbon_intensity_gco2_kwh), 2
    ) AS avg_carbon_intensity_gco2_kwh

FROM generation_mix

GROUP BY substr(datetime_utc, 1, 4)

ORDER BY year;
