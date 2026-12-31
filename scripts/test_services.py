"""Run: python3 scripts/test_services.py"""
import csv
import tempfile
from pathlib import Path

from combine_services import combine
from validate_services import COLUMNS, MONEY, SHARES, validate


def good_rows():
    return [dict(zip(COLUMNS, ["X", str(y), f"{y}-06-30", m, "10", "%" if m in SHARES else "thousand",
                               "" if m in SHARES else "AUD", "https://e.com/a.pdf", "1", "", ""]))
            for m in sorted(MONEY | SHARES) for y in range(2022, 2027)]


def edit(rows, which, **changes):  # changes the 2026 row
    for r in rows:
        if r["metric"] == which and r["fiscal_year"] == "2026":
            r.update(changes)


def check(change, expected):
    rows = good_rows()
    change(rows)
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "data.csv"
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, COLUMNS)
            writer.writeheader()
            writer.writerows(rows)
        errors = validate(path, "X")
    ok = any(expected in e for e in errors) if expected else not errors
    assert ok, f"expected {expected!r}, got {errors}"


check(lambda r: None, None)
check(lambda r: r.clear(), "no data rows")
check(lambda r: edit(r, "cash", ticker="Y"), "does not match folder")
check(lambda r: edit(r, "cash", metric="csh"), "unknown metric 'csh'")
check(lambda r: r.pop(0), "missing years")
check(lambda r: r.append(dict(r[0])), "duplicate")
check(lambda r: edit(r, "cash", period_end="2025-06-30"), "does not match period_end")
check(lambda r: edit(r, "cash", value=""), "blank value needs")
check(lambda r: edit(r, "cash", value="", notes="Not published."), None)
check(lambda r: edit(r, "cash", value="1,000"), "not a plain number")
check(lambda r: edit(r, "cash", page=""), "no source_url or page")
check(lambda r: edit(r, "cash", unit="t"), "money needs a currency")
check(lambda r: edit(r, "cash", currency=""), "money needs a currency")
check(lambda r: edit(r, "cash", flag="new"), "unknown flag")
check(lambda r: edit(r, "major_customers_share", value="101"), "customer share must be")
check(lambda r: edit(r, "biggest_customer_share", value="11"), "more than major_customers_share")


def combined(**changes):  # the 2026 rows, by metric
    rows = good_rows()
    for metric, change in changes.items():
        edit(rows, metric, **change)
    return {r["metric"]: r for r in combine(rows) if r["fiscal_year"] == "2026"}


out = combined(total_debt={"value": "700000"}, lease_liabilities={"value": "0.1", "unit": "billion"}, cash={"value": "300", "unit": "million"})
assert (out["net_debt_calculated"]["std_value"], out["net_debt_calculated"]["std_unit"]) == ("500", "AUD million")
assert out["net_debt_calculated"]["notes"] == "Calculated: total debt 700 + lease liabilities 100 - cash 300, AUD million."
assert out["net_debt"]["std_value"] == "0.01"  # the company's own figure is never touched
assert (out["biggest_customer_share"]["std_value"], out["biggest_customer_share"]["std_unit"]) == ("10", "%")
out = combined(cash={"value": "", "notes": "Not published."})
assert out["net_debt_calculated"]["std_value"] == "" and "missing cash" in out["net_debt_calculated"]["notes"]
assert "different currencies" in combined(cash={"currency": "USD"})["net_debt_calculated"]["notes"]
print("all services tests passed")
