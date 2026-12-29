"""Run: python3 scripts/test_validate.py"""
import csv
import tempfile
from pathlib import Path

from validate import COLUMNS, FINANCIAL, OPERATING, MONEY, validate


def good_rows():
    """Copper is the main commodity; silver is a by-product with no unit cost."""
    pairs = ([("group", m) for m in FINANCIAL] + [("copper", m) for m in OPERATING]
             + [("silver", m) for m in OPERATING - {"unit_cost"}])
    return [row(c, "group", y, m, "80" if c == "copper" else "20")
            for c, m in pairs for y in range(2022, 2027)]


def row(commodity, asset, year, metric, value="1"):
    return dict(zip(COLUMNS, ["X", commodity, asset, str(year), f"{year}-06-30", metric, value, "t",
                              "USD" if metric in MONEY else "", "https://e.com/a.pdf", "1", "", ""]))


def edit(rows, commodity, metric, year=None, **changes):
    """Change the group rows for a commodity and metric, in one year or all."""
    for r in rows:
        if (r["commodity"], r["metric"]) == (commodity, metric) and year in (None, int(r["fiscal_year"])):
            r.update(changes)


def drop(rows, commodity, metric):
    rows[:] = [r for r in rows if (r["commodity"], r["metric"]) != (commodity, metric)]


def check(change, expected, columns=COLUMNS):
    rows = good_rows()
    change(rows)
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "data.csv"
        with open(path, "w", newline="") as f:
            w = csv.DictWriter(f, columns, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        errors = validate(path, "X")
    ok = any(expected in e for e in errors) if expected else not errors
    assert ok, f"expected {expected!r}, got {errors}"


check(lambda r: None, None)
check(lambda r: None, "columns are", COLUMNS[:-1])
check(lambda r: r[0].update(metric="sales"), "unknown metric")
check(lambda r: r.append(dict(r[0])), "duplicate")
check(lambda r: r.pop(0), "missing years")
check(lambda r: r[0].update(source_url=""), "no source_url")
check(lambda r: r[0].update(page=""), "no source_url or page")
check(lambda r: r[0].update(value=""), "blank value needs")
check(lambda r: r[0].update(value="", notes="not published", source_url="", page=""), None)
check(lambda r: r[0].update(value="1,000"), "not a plain number")
check(lambda r: r[0].update(value="nan"), "not a plain number")
check(lambda r: r[0].update(period_end="2021-06-30"), "does not match period_end")

# asset
check(lambda r: r[0].update(asset=""), "asset '' must be")
check(lambda r: r[0].update(asset="Group"), "asset 'Group' must be")
check(lambda r: r.append(row("group", "Mine A", 2026, "revenue")), "only allowed for asset 'group'")
check(lambda r: r.append(row("copper", "Mine A", 2026, "grade")), None)
check(lambda r: r.extend([row("copper", "Mine A", 2026, "grade")] * 2), "duplicate")
check(lambda r: (drop(r, "copper", "grade"), r.append(row("copper", "Mine A", 2026, "grade"))),
      "missing years: copper / group / grade")

# a blank group grade or unit_cost for a main commodity needs mine rows for that year, or a note
for metric in ("grade", "unit_cost"):
    blank = dict(value="", notes="see mine rows")
    check(lambda r: edit(r, "copper", metric, 2026, **blank), "add mine rows")
    check(lambda r: (edit(r, "copper", metric, 2026, **blank),
                     r.append(row("copper", "Mine A", 2025, metric))), "add mine rows")
    check(lambda r: (edit(r, "copper", metric, 2026, **blank),
                     r.append(row("copper", "Mine A", 2026, metric))), None)
    check(lambda r: edit(r, "copper", metric, 2026, value="", notes="No mine figures published."), None)
check(lambda r: edit(r, "silver", "grade", value="", notes="not published"), None)

# unit_cost: required for the main commodity, not for by-products
check(lambda r: drop(r, "copper", "unit_cost"), "missing years: copper / group / unit_cost")
check(lambda r: drop(r, "silver", "grade"), "missing years: silver / group / grade")

# small commodities: out only if under 5% in all 5 years
check(lambda r: edit(r, "silver", "revenue_share", value="4.9"), "silver: under 5%")
check(lambda r: (edit(r, "silver", "revenue_share", value="4.9"),
                 edit(r, "silver", "revenue_share", 2022, value="5")), None)
check(lambda r: edit(r, "silver", "revenue_share", value="4.9", notes="KEEP: major producer"), None)
check(lambda r: (edit(r, "silver", "revenue_share", value="4.9"),
                 edit(r, "silver", "grade", notes="KEEP: major producer")), "silver: under 5%")

# commodity_revenue: optional, needs a currency, and one year can't add up to more than total revenue
def sales(copper, silver, unit="million"):
    """Revenue of 100 million every year, plus one year of copper and silver sales."""
    def change(rows):
        edit(rows, "group", "revenue", value="100", unit="million")
        for commodity, value in (("copper", copper), ("silver", silver)):
            rows.append(row(commodity, "group", 2026, "commodity_revenue", value) | {"unit": unit})
    return change


check(sales("80", "20"), None)  # exactly 100%, and the other 4 years aren't required
check(sales("80", "20.04"), None)  # 100.04 is only rounding
check(sales("80", "21"), "commodity_revenue / 2026: shares add up to 101.0%")
check(sales("80000", "20000", "thousand"), None)  # different units are put on the same one first
check(sales("80000", "21000", "thousand"), "shares add up to 101.0%")
check(sales("80", "20", "t"), "must be in thousand, million or billion")
check(lambda r: (sales("80", "20")(r), edit(r, "copper", "commodity_revenue", currency="")), "currency is required")
check(lambda r: r.append(row("group", "group", 2026, "commodity_revenue")), "not allowed for commodity 'group'")
check(lambda r: r.append(row("copper", "Mine A", 2026, "commodity_revenue")), "only allowed for asset 'group'")

# flag
for flag in ("stale", "partial_year", "restated"):
    check(lambda r: r[0].update(flag=flag), None)
check(lambda r: r[0].update(flag="old"), "unknown flag")
print("all tests passed")
