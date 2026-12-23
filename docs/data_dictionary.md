# Data dictionary

Use one row per location and calendar year. Empty numeric cells denote missing values. Keep genuine zeros. The base file contains the keys, target and first seven predictors below. The extension adds the final two.

| Column | Meaning and unit |
|---|---|
| iso3 | Uppercase three-letter location code, grouping only |
| year | Integer year, 2010–2019 in the annual model |
| cvd_asdr | Both-sex age-standardized cardiovascular mortality per 100,000 |
| smoking_pct | Both-sex age-standardized smoking prevalence, ages 15+, percent |
| pm25_ug_m3 | National population-weighted annual ambient PM2.5, µg/m³ |
| pop_65plus_pct | Population aged 65+, percent |
| gdp_pc_current_usd | Positive GDP per person in current US dollars, supplied before log transformation |
| health_exp_gdp_pct | Current health spending as percent of GDP |
| urban_pop_pct | Percent urban under national definitions |
| physicians_per_1000 | Physicians per 1,000 residents |
| obesity_pct | WHO age-standardized prevalence of BMI ≥30 kg/m², both sexes aged 18+, percent |
| sodium_25plus_unwpp2024_g_day | Both-sex sodium intake for ages 25+, grams/day, weighted by local exposure |

The age-detail file requires iso3, year_id, age_group_id, sex_id (3), unit (g/day), val (age-specific intake) and population_exposure. Age IDs 10–20 cover 25–29 through 75–79. IDs 30, 31, 32 and 235 cover 80–84, 85–89, 90–94 and 95+. Use the same exposure units throughout. Never combine all-age rows with age-specific rows.
