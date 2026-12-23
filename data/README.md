# Local input guide

Only this guide belongs in version control under data/. See the [source register](../docs/data_sources.md) and [schema](../docs/data_dictionary.md). Obtain authorized inputs separately.

1. Build data/base.csv from the annual sources. Map GBD location IDs to verified ISO3 codes, exclude aggregates and retain territories separately. Reconcile names and geographic coverage manually where definitions differ. Create the union of locations with any core measurement and cross it with 2010–2019. Left join each series on unique keys. Preserve gaps.
2. Save the complete WHO obesity JSON as data/obesity.json. Retain original dimension names. Merge paginated responses before use.
3. Prepare data/ages.csv by matching dietary intake to UN population exposure on location, year and age. Sum exposure for 95–99 and 100+ into 95+. Verify sex, units and geographic crosswalks before joining. The builder calculates the sum of intake times exposure divided by total exposure for each location-year.
4. Run the commands in the [README](../README.md). The panel builder refuses to overwrite its output. Alternatively supply a harmonized annual CSV directly to hengin.py. The annual estimator uses neither year nor identifiers as features.

## Frozen input checks

Use PowerShell `Get-FileHash data/base.csv -Algorithm SHA256` or an equivalent SHA-256 tool. Exact historical fingerprints follow. Re-exporting or changing line endings can change these hashes.

| Local name | Historical SHA-256 |
|---|---|
| base.csv | `896d3af07f1259afda388f0f9b4a56f9d5dc886c08b8b5048ac125c29d4bdd31` |
| obesity.json | `1ce4af9d5869d866e78742480ff28ddcd4e9b9e0083ff19e9edf1a7d6aa62b15` |
| ages.csv | `b03938b4c91f61dcf0eba8849109e1f0fbf23ec20e351dbc2eb57bed3bb12b13` |

With those inputs expect 2,310 rows, 1,990 obesity observations and 2,040 sodium observations. Investigate discrepancies before comparing scores. The exact historical base and age-detail files require upstream harmonization. This release starts at that boundary.
