# 衡因 · HENGIN

**Can a cardiovascular mortality model generalize to countries it has never seen?** HENGIN studies this question with country–year data on cardiovascular mortality, environmental exposure, smoking, metabolic risk and health systems.

The annual benchmark covers 187 countries and territories with complete data. Ridge remains the reference model. XGBoost reduced the estimated error by 0.56 deaths per 100,000, with uncertainty spanning both improvement and deterioration.

## From NeiwaiZhixi to HENGIN

The original **内外之隙 (NeiwaiZhixi)** team explored how external exposures and metabolic factors relate to cardiovascular disease. That work established the research question and the initial presentation. Its reported scores belong to the original study.

Independent reproduction rebuilt the source panels, tracked definitions and missingness, and compared two smoking series. Later iterations added obesity and population-weighted sodium, separated between-country from within-country associations, and tested prediction on unseen countries. A second audit traced the figures back to inputs and fold-specific models. HENGIN brings this work together as a research toolkit.

This edition provides a compact implementation of the annual benchmark, checks for invalid joins and age weights, and two ways to summarize held-out TreeSHAP contributions. The original team materials and data remain with their respective owners.

## Coverage and exploratory analysis

Both panels use the same WHO cardiovascular outcome. The panel label identifies the **smoking source**. Locations include territories.

| Smoking series | Years | Locations | Potential rows | Complete on eight core fields | Physicians missing |
|---|---|---:|---:|---:|---:|
| WHO GHO | 2010, 2015, 2020 | 230 | 690 | 361 (52.3%) | 43.6% |
| GBD 2019 | 2010–2019 | 231 | 2,310 | 1,272 (55.1%) | 44.1% |

Across 167 matched locations per year, the smoking series correlated at 0.940 in 2010 and 0.950 in 2015. Mean absolute differences were 2.45 and 2.23 percentage points. Correlation alone cannot establish interchangeability.

The annual panel loses another ten rows when obesity and sodium are required. See the [statistical notes](docs/methodology.md) for sample selection, fixed effects and interactions.

## Prediction on unseen countries

| Model | Country-balanced out-of-fold MAE per 100,000 |
|---|---:|
| Training mean | 102.42 |
| Ridge | 72.58 |
| XGBoost | 72.02 |

Five outer folds hold out entire locations. Four inner folds select hyperparameters using training locations alone. The historical paired bootstrap gave a 95% interval of **−5.48 to +4.47** for XGBoost minus Ridge. XGBoost also missed the prespecified MAE threshold of 68.95. See the [validation protocol](docs/validation_protocol.md).

These are contemporary ecological estimates. They do not establish individual risk, intervention effects or prospective forecast accuracy.

## Run the benchmark

Use Python 3.12 in an isolated environment. From the repository root run

```sh
python -m venv .venv
# Activate .venv in your shell, then run
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Tests use generated data. For research runs, follow the [local input guide](data/README.md) and [data dictionary](docs/data_dictionary.md).

```sh
python build_panel.py data/base.csv data/obesity.json data/ages.csv data/annual.csv
python hengin.py data/annual.csv
python hengin.py data/annual.csv --trees
```

The first command preserves the base rows and adds two exposures. The second fits the mean and Ridge models. The third adds nested XGBoost tuning and TreeSHAP. Metrics and input fingerprints go to standard output. No data are downloaded by these commands.

## Project status and credit

[Project status](PROJECT_STATUS.md) · [Change history](CHANGELOG.md) · [Sources, access and attribution](docs/data_sources.md)

The research code runs locally. The website simulation and English storyboard describe a possible interface. AI question answering, live feeds and a hosted interactive platform remain proposals.

Credit goes to the original NeiwaiZhixi collaborators and to WHO, Our World in Data, the World Bank, IHME and GBD collaborators, and the UN Population Division for the underlying sources. No institutional endorsement is implied.
