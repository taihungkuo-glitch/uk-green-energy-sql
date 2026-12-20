-- Relationship between renewable share and carbon intensity

WITH generation_metrics AS (

    SELECT
        SUBSTR(datetime_utc, 1, 4) AS year,

        datetime_utc,

        100.0 * renewable_mw
            / NULLIF(total_mix_mw, 0)
            AS renewable_share,

        100.0 * gas_mw
            / NULLIF(total_mix_mw, 0)
            AS gas_share,

        100.0 * nuclear_mw
            / NULLIF(total_mix_mw, 0)
            AS nuclear_share,

        carbon_intensity_gco2_kwh

    FROM generation_mix

),

renewable_categories AS (

    SELECT
        *,

        CASE
            WHEN renewable_share IS NULL
                OR renewable_share < 0
                OR renewable_share > 100
                THEN 'Invalid or missing'

            WHEN renewable_share < 20
                THEN '0-20%'

            WHEN renewable_share < 40
                THEN '20-40%'

            WHEN renewable_share < 60
                THEN '40-60%'

            ELSE '60-100%'

        END AS renewable_category

    FROM generation_metrics

)

SELECT
    year,

    renewable_category,

    COUNT(*) AS observations,

    ROUND(
        AVG(renewable_share),
        2
    ) AS avg_renewable_share_pct,

    ROUND(
        AVG(gas_share),
        2
    ) AS avg_gas_share_pct,

    ROUND(
        AVG(nuclear_share),
        2
    ) AS avg_nuclear_share_pct,

    ROUND(
        AVG(carbon_intensity_gco2_kwh),
        2
    ) AS avg_carbon_intensity,

    ROUND(
        MIN(carbon_intensity_gco2_kwh),
        2
    ) AS min_carbon_intensity,

    ROUND(
        MAX(carbon_intensity_gco2_kwh),
        2
    ) AS max_carbon_intensity

FROM renewable_categories

GROUP BY
    year,
    renewable_category

ORDER BY
    year,
    renewable_category;