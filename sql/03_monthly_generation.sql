-- Monthly electricity generation and carbon intensity

SELECT
    SUBSTR(datetime_utc, 1, 7) AS month,

    COUNT(*) AS records,

    ROUND(
        SUM(total_mix_mw) * 0.5 / 1000,
        2
    ) AS total_mix_gwh,

    ROUND(
        SUM(renewable_mw) * 0.5 / 1000,
        2
    ) AS renewable_generation_gwh,

    CASE
        WHEN COUNT(wind_mw + embedded_wind_mw) = COUNT(*)
        THEN ROUND(
            SUM(wind_mw + embedded_wind_mw)
            * 0.5 / 1000,
            2
        )
    END AS wind_generation_gwh,

    CASE
        WHEN COUNT(solar_mw) = COUNT(*)
        THEN ROUND(
            SUM(solar_mw) * 0.5 / 1000,
            2
        )
    END AS solar_generation_gwh,

    ROUND(
        100.0 * SUM(renewable_mw)
        / NULLIF(SUM(total_mix_mw), 0),
        2
    ) AS renewable_share_pct,

    ROUND(
        AVG(carbon_intensity_gco2_kwh),
        2
    ) AS avg_carbon_intensity

FROM generation_mix

GROUP BY SUBSTR(datetime_utc, 1, 7)

ORDER BY month;