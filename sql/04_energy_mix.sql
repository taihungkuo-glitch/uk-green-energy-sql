-- Annual electricity mix by energy source

WITH annual_generation AS (

    SELECT
        SUBSTR(datetime_utc, 1, 4) AS year,

        SUM(total_mix_mw) AS total_mix,

        CASE WHEN COUNT(gas_mw) = COUNT(*)
            THEN SUM(gas_mw) END AS gas,

        CASE WHEN COUNT(coal_mw) = COUNT(*)
            THEN SUM(coal_mw) END AS coal,

        CASE WHEN COUNT(nuclear_mw) = COUNT(*)
            THEN SUM(nuclear_mw) END AS nuclear,

        CASE WHEN COUNT(wind_mw + embedded_wind_mw) = COUNT(*)
            THEN SUM(wind_mw + embedded_wind_mw) END AS wind,

        CASE WHEN COUNT(solar_mw) = COUNT(*)
            THEN SUM(solar_mw) END AS solar,

        CASE WHEN COUNT(hydro_mw) = COUNT(*)
            THEN SUM(hydro_mw) END AS hydro,

        CASE WHEN COUNT(biomass_mw) = COUNT(*)
            THEN SUM(biomass_mw) END AS biomass,

        CASE WHEN COUNT(imports_mw) = COUNT(*)
            THEN SUM(imports_mw) END AS imports,

        CASE WHEN COUNT(storage_mw) = COUNT(*)
            THEN SUM(storage_mw) END AS storage,

        CASE WHEN COUNT(other_mw) = COUNT(*)
            THEN SUM(other_mw) END AS other

    FROM generation_mix

    GROUP BY SUBSTR(datetime_utc, 1, 4)

),

energy_sources AS (

    SELECT year, 'Gas' AS energy_source,
           gas AS source_total, total_mix
    FROM annual_generation

    UNION ALL

    SELECT year, 'Coal', coal, total_mix
    FROM annual_generation

    UNION ALL

    SELECT year, 'Nuclear', nuclear, total_mix
    FROM annual_generation

    UNION ALL

    SELECT year, 'Wind', wind, total_mix
    FROM annual_generation

    UNION ALL

    SELECT year, 'Solar', solar, total_mix
    FROM annual_generation

    UNION ALL

    SELECT year, 'Hydro', hydro, total_mix
    FROM annual_generation

    UNION ALL

    SELECT year, 'Biomass', biomass, total_mix
    FROM annual_generation

    UNION ALL

    SELECT year, 'Imports', imports, total_mix
    FROM annual_generation

    UNION ALL

    SELECT year, 'Storage', storage, total_mix
    FROM annual_generation

    UNION ALL

    SELECT year, 'Other', other, total_mix
    FROM annual_generation

)

SELECT
    year,

    energy_source,

    ROUND(
        source_total * 0.5 / 1000,
        2
    ) AS electricity_gwh,

    ROUND(
        100.0 * source_total
        / NULLIF(total_mix, 0),
        2
    ) AS share_pct

FROM energy_sources

ORDER BY
    year,
    electricity_gwh DESC;