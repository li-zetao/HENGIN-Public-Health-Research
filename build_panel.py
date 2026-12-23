"""Assemble a research panel from harmonized base rows and two local inputs."""
import argparse
import json
from pathlib import Path

import pandas as pd

from hengin import KEY, SALT, check_keys, sodium


def assemble(base, snapshot, ages):
    check_keys(base)
    if not base.year.between(2010, 2019).all() or {"obesity_pct", SALT} & set(base):
        raise ValueError("Expected unextended annual rows")
    if snapshot.get("@odata.nextLink"):
        raise ValueError("Download all WHO pages before merging")
    fields = ["IndicatorCode", "SpatialDimType", "TimeDimType", "Dim1", "Dim2", "Dim3"]
    selection = ["NCD_BMI_30A", "COUNTRY", "YEAR", "SEX_BTSX", "AGEGROUP_YEARS18-PLUS", None]
    rows = [(v["SpatialDim"], int(v["TimeDim"]), v["NumericValue"])
            for v in snapshot["value"] if [v[k] for k in fields] == selection
            and 2010 <= int(v["TimeDim"]) <= 2019]
    if not rows:
        raise ValueError("No eligible WHO obesity records")
    obesity = pd.DataFrame(rows, columns=KEY + ["obesity_pct"])
    check_keys(obesity)
    result = base.merge(obesity, on=KEY, how="left", validate="one_to_one")
    return result.merge(sodium(ages), on=KEY, how="left", validate="one_to_one")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ["base", "obesity", "ages", "output"]:
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    panel = assemble(pd.read_csv(args.base), json.loads(args.obesity.read_bytes()),
                     pd.read_csv(args.ages, low_memory=False))
    panel.to_csv(args.output, index=False, mode="x")
    print(panel[["obesity_pct", SALT]].count().to_dict())
