# Sources and access

Retrieve each release from the provider. Record retrieval date, version, filters and SHA-256 before conversion. A current response can differ from the historical snapshot.

| Source | Selection |
|---|---|
| [WHO GHE via OWID](https://ourworldindata.org/grapher/death-rate-from-cardiovascular-disease-age-standardized-ghe) | GHE 2021 series published in 2024, OWID 970779. Keep distinct from the GHE 2023 scenario exercise. |
| [WHO smoking](https://ghoapi.azureedge.net/api/M_Est_smk_curr_std) and [ambient air](https://ghoapi.azureedge.net/api/SDGPM25) | Both-sex standardized tobacco smoking for the three-year comparison panel and national annual population-weighted PM2.5 for both panels |
| [GBD 2019 smoking](https://doi.org/10.6069/FVQE-GR75) | Annual prevalence, age group 29 and sex 3. Convert fractions to percentages once. |
| [World Development Indicators](https://databank.worldbank.org/source/world-development-indicators) | Export NY.GDP.PCAP.CD, SP.POP.65UP.TO.ZS, SH.XPD.CHEX.GD.ZS, SP.URB.TOTL.IN.ZS and SH.MED.PHYS.ZS for individual economies. |
| [WHO obesity](https://ghoapi.azureedge.net/api/NCD_BMI_30A) | Save the complete OData response. The builder selects both sexes aged 18+. |
| [GBD 2021 dietary risks](https://ghdx.healthdata.org/record/ihme-data/gbd-2021-dietary-risk-exposure-estimates-1990-2021) and [UN WPP 2024](https://population.un.org/wpp/downloads) | Match sodium to medium-series population exposure by five-year age group, both sexes, 2010–2020. |

## Redistribution review

[WHO terms](https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions) and [World Bank terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) describe attribution requirements and exceptions. Check the credited producer and individual series before reuse. OWID processing does not displace upstream rights.

Review the [IHME non-commercial agreement](https://www.healthdata.org/about/ihme-free-charge-non-commercial-user-agreement) and release-specific access terms separately for each GBD product. Check WPP attribution and permissions for the exact export. No permission to redistribute the combined data is assumed. This repository provides no datasets, model binaries or row-level predictions.
