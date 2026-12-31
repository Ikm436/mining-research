#!/usr/bin/env python3
"""Put every contractor's data.csv in one file, mining_data/services.csv, with money in millions.

It adds net_debt_calculated, and leaves out any contractor that fails validate_services.py.

Usage: python3 scripts/combine_services.py
"""
import csv
import sys

from compare import ROOT, formulas, text
from validate import SCALE, read
from validate_services import COLUMNS, MONEY, SERVICES, validate

OUT = ROOT / "mining_data" / "services.csv"


def combine(rows):
    """Return the rows with std_value and std_unit added, then a net_debt_calculated row for each year."""
    result = []
    for row in rows:
        row = row | {"std_value": "", "std_unit": ""}  # stay blank if the number wasn't published
        if row["value"] and row["metric"] in MONEY:
            row["std_value"] = text(float(row["value"]) * SCALE[row["unit"]] / 1e6)  # 7.5 billion gives 7500
            row["std_unit"] = f"{row['currency']} million"
        elif row["value"]:
            row["std_value"], row["std_unit"] = row["value"], row["unit"]  # a % stays as it is
        result.append(row)

    table = {(r["metric"], r["fiscal_year"]): r for r in result}
    for year in sorted({r["fiscal_year"] for r in result}):
        inputs = [table[m, year] for m in ("total_debt", "lease_liabilities", "cash")]
        row = dict.fromkeys(result[0], "") | {k: inputs[0][k] for k in ("ticker", "fiscal_year", "period_end")}
        row["metric"] = "net_debt_calculated"
        missing = [r["metric"] for r in inputs if not r["std_value"]]
        if missing:
            row["notes"] = f"Not calculated: missing {' and '.join(missing)}."
        elif len({r["std_unit"] for r in inputs}) > 1:
            row["notes"] = "Not calculated: inputs are in different currencies."
        else:
            debt, leases, cash = (float(r["std_value"]) for r in inputs)
            row["std_value"] = text(formulas.net_debt_calculated(debt, leases, cash))
            row["std_unit"], row["currency"] = inputs[0]["std_unit"], inputs[0]["currency"]
            row["notes"] = (f"Calculated: total debt {text(debt)} + lease liabilities {text(leases)} - cash {text(cash)}, "
                            f"{row['std_unit']}.")
        result.append(row)
    return result


def main():
    result, skipped = [], []
    for path in sorted(SERVICES.glob("*/data.csv")):
        if errors := validate(path, path.parent.name):
            skipped.append(f"{path.parent.name}: left out, not finished ({len(errors)} validation problems)")
        else:
            result += combine(read(path, COLUMNS)[0])
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, COLUMNS + ["std_value", "std_unit"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(result)
    print(f"{OUT.name}: {len(result)} rows, {len({r['ticker'] for r in result})} contractors", *skipped, sep="\n")
    return 1 if skipped else 0


if __name__ == "__main__":
    sys.exit(main())
