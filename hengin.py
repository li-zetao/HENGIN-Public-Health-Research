"""Rebuild the annual complete-case benchmark from a harmonized panel."""
import argparse
import hashlib
import json
import random
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

KEY = ["iso3", "year"]
TARGET = "cvd_asdr"
GDP = "gdp_pc_current_usd"
SALT = "sodium_25plus_unwpp2024_g_day"
FEATURES = ["smoking_pct", "pm25_ug_m3", "pop_65plus_pct", GDP,
            "health_exp_gdp_pct", "urban_pop_pct", "physicians_per_1000",
            "obesity_pct", SALT]
SEED = 5101


def check_keys(frame):
    if frame.duplicated(KEY).any() or frame[KEY].isna().any().any():
        raise ValueError("Missing or repeated location-year key")
    if not frame.iso3.astype(str).str.fullmatch("[A-Z]{3}").all():
        raise ValueError("Expected uppercase ISO3 codes")
    if not frame.year.isin(range(2010, 2021)).all():
        raise ValueError("Year outside 2010–2020")


def sodium(detail):
    """Combine 15 age bands using both-sex population exposures."""
    d = detail.rename(columns={"year_id": "year"}).copy()
    keys = KEY + ["age_group_id"]
    check_keys(d[KEY].drop_duplicates())
    ages = set(range(10, 21)) | {30, 31, 32, 235}
    if (d.empty or d.duplicated(keys).any() or not d.age_group_id.isin(ages).all()
            or not d.groupby(KEY).size().eq(len(ages)).all()
            or not d.sex_id.eq(3).all() or not d.unit.eq("g/day").all()):
        raise ValueError("Expected complete both-sex GBD 25+ bands in g/day")
    values = d[["val", "population_exposure"]].to_numpy(float)
    if not np.isfinite(values).all() or (values < 0).any():
        raise ValueError("Invalid exposure or intake")
    d["weighted"] = d.val * d.population_exposure
    totals = d.groupby(KEY)[["weighted", "population_exposure"]].sum()
    if totals.population_exposure.le(0).any():
        raise ValueError("Zero total exposure")
    return (totals.weighted / totals.population_exposure).rename(SALT).reset_index()


def prepare(frame):
    check_keys(frame)
    if not frame.year.between(2010, 2019).all():
        raise ValueError("Expected annual panel for 2010–2019")
    d = frame[KEY + FEATURES + [TARGET]].dropna().sort_values(KEY).reset_index(drop=True)
    if d.iso3.nunique() < 5 or not np.isfinite(d[FEATURES + [TARGET]].to_numpy(float)).all():
        raise ValueError("Need finite values and at least five eligible locations")
    if d[GDP].le(0).any():
        raise ValueError("GDP must be positive before taking logs")
    d[GDP] = np.log(d[GDP])
    return d


def folds(groups, count):
    for train, test in GroupKFold(count).split(groups, groups=groups):
        if set(groups[train]) & set(groups[test]):
            raise RuntimeError("Location leakage")
        yield train, test


def mae(y, pred, groups):
    """Give each location equal weight regardless of its observed years."""
    return float(pd.Series(np.abs(y - pred)).groupby(groups).mean().mean())


def candidates():
    grid = dict(max_depth=[2, 3], learning_rate=[.03, .05],
                n_estimators=list(range(100, 601, 100)), subsample=[.7, .8, .9],
                colsample_bytree=[.7, .8, .9], reg_alpha=[0, .1, .5, 1],
                reg_lambda=[1, 3, 5, 10])
    draws = random.Random(SEED).sample(list(product(*grid.values())), 30)
    return [dict(zip(grid, row)) for row in draws]


def evaluate(frame, trees=False):
    d = prepare(frame)
    x, y, g = d[FEATURES].to_numpy(float), d[TARGET].to_numpy(float), d.iso3.to_numpy()
    models = {"mean": (lambda p: DummyRegressor(), [None]),
              "ridge": (lambda p: make_pipeline(StandardScaler(), Ridge(alpha=p)),
                        [.001, .01, .1, 1, 10, 100])}
    if trees:
        from xgboost import DMatrix, XGBRegressor
        models["xgb"] = (lambda p: XGBRegressor(tree_method="hist", n_jobs=1,
                                               random_state=SEED, **p), candidates())
        contributions = np.empty_like(x)
    predictions = {name: np.full(len(y), np.nan) for name in models}
    for train, test in folds(g, 5):
        inner = list(folds(g[train], 4))
        for name, (factory, params) in models.items():
            data = x.astype(np.float32) if name == "xgb" else x

            def score(param):
                pred = np.empty(len(train))
                for a, b in inner:
                    fitted = factory(param).fit(data[train[a]], y[train[a]])
                    pred[b] = fitted.predict(data[train[b]])
                return mae(y[train], pred, g[train])

            best = min(params, key=score)
            fit = factory(best).fit(data[train], y[train])
            predictions[name][test] = fit.predict(data[test])
            if name == "xgb":
                parts = fit.get_booster().predict(DMatrix(data[test]), pred_contribs=True)
                np.testing.assert_allclose(parts.sum(axis=1), predictions[name][test],
                                           atol=.003, rtol=1e-5)
                contributions[test] = parts[:, :-1]
    result = {"rows": len(d), "locations": d.iso3.nunique(),
              "country_mae": {k: mae(y, v, g) for k, v in predictions.items()}}
    if trees:
        result["row_mean_abs_shap"] = dict(zip(FEATURES, np.abs(contributions).mean(axis=0)))
        by_location = pd.DataFrame(np.abs(contributions), columns=FEATURES).groupby(g).mean()
        result["country_mean_abs_shap"] = by_location.mean().to_dict()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("panel", type=Path)
    parser.add_argument("--trees", action="store_true")
    parser.add_argument("--age-detail", type=Path, help="Join sodium to a panel without sodium")
    args = parser.parse_args()
    frame = pd.read_csv(args.panel)
    if args.age_detail:
        if SALT in frame:
            raise ValueError("Remove existing sodium before joining")
        frame = frame.merge(sodium(pd.read_csv(args.age_detail)), on=KEY,
                            how="left", validate="one_to_one")
    report = evaluate(frame, args.trees)
    for path in [args.panel, args.age_detail]:
        if path:
            report[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
