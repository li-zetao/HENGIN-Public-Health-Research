import unittest

import numpy as np
import pandas as pd

import hengin as h
from build_panel import assemble


def sample():
    return pd.DataFrame([dict(iso3="ZZ" + chr(65+i), year=2010+j,
                              cvd_asdr=100+i+j, **{f: i+1 for f in h.FEATURES})
                         for i in range(10) for j in range(2)])


def bands():
    return pd.DataFrame(dict(iso3="ZZA", year_id=2010, unit="g/day", sex_id=3,
                             age_group_id=list(range(10, 21))+[30, 31, 32, 235],
                             population_exposure=[14]+[1]*14, val=[3]+[1]*14))


class Checks(unittest.TestCase):
    def test_nested(self):
        g = sample().iso3.to_numpy()
        held = []
        for a, b in h.folds(g, 5):
            held.extend(b)
            for c, d in h.folds(g[a], 4):
                self.assertFalse(set(g[a[c]]) & set(g[a[d]]))
                self.assertFalse(set(g[a[d]]) & set(g[b]))
        self.assertEqual(sorted(held), list(range(len(g))))

    def test_weight(self):
        self.assertEqual(h.sodium(bands())[h.SALT].item(), 2)
        self.assertEqual(h.mae(np.zeros(3), np.array([0, 0, 6]), np.array([1, 1, 2])), 3)

    def test_bad_bands(self):
        for bad in [bands()[:-1], bands().assign(unit="mg"), bands().assign(sex_id=1),
                    bands().assign(population_exposure=0)]:
            with self.assertRaises(ValueError):
                h.sodium(bad)

    def test_key_and_gdp(self):
        for bad in [pd.concat([sample(), sample()]), sample().assign(gdp_pc_current_usd=0)]:
            with self.assertRaises(ValueError):
                h.prepare(bad)

    def test_missing(self):
        d = sample()
        d.loc[0, "smoking_pct"] = np.nan
        self.assertEqual(h.evaluate(d)["rows"], 19)

    def test_merge(self):
        row = dict(IndicatorCode="NCD_BMI_30A", SpatialDimType="COUNTRY",
                   TimeDimType="YEAR", Dim1="SEX_BTSX", Dim2="AGEGROUP_YEARS18-PLUS",
                   Dim3=None, SpatialDim="ZZA", TimeDim=2010, NumericValue=12)
        base = sample().drop(columns=[h.SALT, "obesity_pct"])
        merged = assemble(base, {"value": [row]}, bands())
        self.assertEqual(len(merged), len(base))
        self.assertEqual(merged.obesity_pct.count(), 1)
        self.assertEqual(merged[h.SALT].count(), 1)

    def test_tree_search(self):
        self.assertEqual(len(h.candidates()), 30)
        self.assertEqual(h.candidates()[0]["n_estimators"], 400)
