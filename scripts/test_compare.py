"""Run: python3 scripts/test_compare.py"""
import contextlib
import csv
import io
import tempfile
from pathlib import Path

import compare
from test_validate import good_rows
from validate import COLUMNS


def row(metric, value="1", unit="million", commodity="group", notes="", currency="USD", **more):
    return dict.fromkeys(COLUMNS, "") | {
        "ticker": "X", "asset": "group", "fiscal_year": "2025", "period_end": "2025-12-31",
        "metric": metric, "value": value, "unit": unit, "commodity": commodity, "notes": notes,
        "currency": currency} | more


def std(commodity, metric, unit, value="1", currency="", notes=""):
    r = compare.compare([row(metric, value, unit, commodity, notes, currency)])[0]
    return r["std_value"], r["std_unit"], r["basis"], r["std_note"]


def expect(got, *wanted):
    assert got == wanted, f"expected {wanted}, got {got}"


# quantities. Southern Copper publishes both 2,112.5 million lb and 958.2 kt for 2021
expect(std("copper", "production", "million lb contained", "2112.5"), "958.2139", "kt", "contained", "")
expect(std("copper", "production", "t payable", "1500"), "1.5", "kt", "payable", "")
expect(std("copper", "reserves", "billion lb recoverable", "1"), "453.5924", "kt", "recoverable", "")
expect(std("copper", "reserves", "Mt contained", "3"), "3000", "kt", "contained", "")
expect(std("gold", "production", "oz recovered", "2500"), "2.5", "koz", "recovered", "")
expect(std("gold", "production", "oz poured", "2500"), "2.5", "koz", "poured", "")
expect(std("gold", "reserves", "Moz contained", "2.5"), "2500", "koz", "contained", "")
expect(std("silver", "production", "koz payable", "2500"), "2.5", "Moz", "payable", "")
expect(std("silver", "reserves", "thousand oz contained", "2500"), "2.5", "Moz", "contained", "")
expect(std("iron ore", "production", "wmt concentrate", "2500000"), "2.5", "Mt", "concentrate, wet", "")
expect(std("iron ore", "production", "kt", "2500", notes="Wet tonnes."), "2.5", "Mt", "wet", "")
expect(std("iron ore", "production", "kt", "2500", notes="WAIO in wet tonnes. The total mixes wet and dry tonnes."),
       "2.5", "Mt", "mixed wet and dry", "")
expect(std("iron ore", "production", "kt", "2500"), "2.5", "Mt", "wet or dry not stated", "")
expect(std("iron ore", "reserves", "Mt ore (dry)", "7"), "7", "Mt", "ore, dry", "")
expect(std("silver", "grade", "oz per tonne", "1"), "31.1035", "g/t", "", "")

# money: currencies are never converted
expect(std("group", "revenue", "thousand", "2500", "AUD"), "2.5", "AUD million", "", "")
expect(std("group", "capex", "billion", "2.5", "ZAR"), "2500", "ZAR million", "", "")
expect(std("copper", "realised_price", "per t", "2204.6226", "AUD"), "1", "AUD per lb", "not stated", "")
expect(std("copper", "unit_cost", "US cents per lb", "250", "USD"), "2.5", "USD per lb", "not stated", "")
expect(std("copper", "unit_cost", "per lb payable copper", "2", "USD"), "2", "USD per lb", "payable", "")
expect(std("iron ore", "unit_cost", "per wmt sold", "20", "USD"), "20", "USD per t", "sold, wet", "")
expect(std("iron ore", "realised_price", "per dmt", "90", "USD"), "90", "USD per t", "dry", "")

expect(std("group", "total_debt", "thousand", "2500", "CAD"), "2.5", "CAD million", "", "")

# not safe to convert: blank, with a reason
for commodity, metric, unit, reason in [
        ("copper", "reserves", "Mt ore (dry)", "tonnes of ore, not copper"),
        ("alumina", "reserves", "Mt bauxite", "tonnes of bauxite, not alumina"),
        ("copper", "unit_cost", "per t ore processed", "cost per tonne of ore"),
        ("nickel", "unit_cost", "per wmt ore sold", "cost per tonne of ore"),
        ("copper", "unit_cost", "per gold equivalent oz sold", "per gold equivalent ounce"),
        ("copper", "production", "kt copper equivalent", "unknown wording"),
        ("copper", "production", "short tons", "unknown quantity unit"),
        ("manganese", "realised_price", "per t", "can't be turned into"),
        ("tin", "production", "kt", "no standard unit is set for tin"),
        ("group", "revenue", "lakh", "unknown money unit")]:
    value, unit_out, _, note = std(commodity, metric, unit)
    assert value == unit_out == "" and reason in note, (commodity, unit, value, note)
expect(std("copper", "grade", "%", ""), "", "", "", "no value reported")

# each metric's years are together, oldest first, and the metrics stay in the order they first appear
mixed = [row("revenue", fiscal_year="2026"), row("ebitda", fiscal_year="2026"), row("revenue", fiscal_year="2025"), row("ebitda", fiscal_year="2025")]
ordered = [(r["metric"], r["fiscal_year"]) for r in compare.compare(mixed)]
assert ordered[:4] == [("revenue", "2025"), ("revenue", "2026"), ("ebitda", "2025"), ("ebitda", "2026")]
assert [year for metric, year in ordered if metric == "ebitda_margin"] == ["2025", "2026"]  # calculated rows too

# cost basis
for notes, wanted in {
        "AISC per pound, NET of small by-product credits. C1 cash cost: 1.72.": "AISC, net of by-product credits",
        "C1 cash cost, FOB. No by-products, so no credit. AISC 73.1 CAD.": "C1, no by-products",
        "'Unit cost' (not C1 or AISC). No by-product credits.": "company unit cost, no by-product credits",
        "Operating unit cost, so it is neither C1 nor AISC. NOT net of by-products.":
            "operating unit cost, gross of by-product credits",
        "'Cash cost', NET of by-product credits. AISC 2.52.": "cash cost, net of by-product credits",
        "AISC, CO-PRODUCT basis, not net of gold revenue.": "AISC, co-product",
        "C1 unit cost. No by-product credit mentioned.": "C1, net or gross unclear",
        "Sold pounds, all mines.": "unclear"}.items():
    assert compare.cost_basis(notes) == wanted, (notes, compare.cost_basis(notes))


# formulas
def ratios(issues="", **changes):
    """Formula rows for one year; each change is the fields to alter on that metric, or None to drop it."""
    rows = {"revenue": row("revenue", "2000"), "ebitda": row("ebitda", "1000"),
            "net_debt": row("net_debt", "500", notes="INCLUDES leases."),
            "interest_paid": row("interest_paid", "50"), "capex": row("capex", "300"),
            "operating_cash_flow": row("operating_cash_flow", "600"),
            "depreciation": row("depreciation", "400"), "net_profit": row("net_profit", "200")}
    for metric, change in changes.items():
        rows[metric] = rows[metric] | change if change else None
    out = compare.compare([r for r in rows.values() if r], issues)
    return {r["metric"]: r for r in out if r["metric"] in compare.CALCULATED}


MARGIN, DEBT, COVER, CAPEX = ("ebitda_margin", "net_debt_to_ebitda", "ebitda_to_interest_paid",
                              "capex_to_operating_cash_flow")
clean = ratios()
assert {m: r["std_value"] for m, r in clean.items() if not m.startswith("net_debt_calculated")} == {
    "ebit": "600", "free_cash_flow": "300", MARGIN: "50", "ebit_margin": "30", "net_profit_margin": "10",
    "free_cash_flow_margin": "15", "cash_conversion": "60", DEBT: "0.5", COVER: "20",
    "ebit_to_interest_paid": "12", CAPEX: "0.5"}
assert (clean["ebit"]["std_unit"], clean["ebit_margin"]["std_unit"]) == ("USD million", "%")
assert ratios(depreciation=None)["ebit"]["std_note"] == "missing depreciation"
assert ratios(depreciation=None)["ebit_margin"]["std_note"] == "missing EBIT"
assert not any(r["ratio_warning"] for r in clean.values())
assert ratios(ebitda={"value": "1000000", "unit": "thousand"})[MARGIN]["std_value"] == "50"
assert ratios(net_debt={"value": ""})[DEBT]["std_note"] == "missing net debt"
assert ratios(net_debt=None)[DEBT]["std_value"] == ""
assert ratios(revenue={"value": "0"})[MARGIN]["std_note"] == "revenue is zero"
assert ratios(capex={"currency": "AUD"})[CAPEX]["std_note"] == "inputs are in different currencies"


# net debt worked out from the debt figures. The company's own net_debt is never touched, even if it is blank or different
def owed(**changes):
    rows = {"total_debt": row("total_debt", "700000", "thousand"), "lease_liabilities": row("lease_liabilities", "100"),
            "cash": row("cash", "300"), "net_debt": row("net_debt", "450", notes="Not published.")}
    out = compare.compare([r | changes.get(m, {}) for m, r in rows.items()])
    return {r["metric"]: r for r in out}


mine = owed()
assert (mine["net_debt_calculated"]["std_value"], mine["net_debt_calculated"]["std_unit"]) == ("500", "USD million")
assert mine["net_debt_calculated"]["notes"] == ("Calculated: total debt 700 + lease liabilities 100 - cash 300, USD million.")
assert mine["net_debt_calculated"]["basis"] == "leases included"
assert mine["net_debt"]["std_value"] == "450"
assert owed(net_debt={"value": ""})["net_debt"]["std_value"] == ""
assert owed(cash={"value": "900"})["net_debt_calculated"]["std_value"] == "-100"  # more cash than debt
assert owed(cash={"value": ""})["net_debt_calculated"]["std_note"] == "missing cash"
assert owed(cash={"currency": "AUD"})["net_debt_calculated"]["std_note"] == "inputs are in different currencies"
assert clean["net_debt_calculated"]["std_note"] == "missing total debt and lease liabilities and cash"
no_leases = owed(lease_liabilities={"value": ""})["net_debt_calculated"]  # leases not published, like Nickel Industries
assert (no_leases["std_value"], no_leases["basis"]) == ("400", "leases excluded")
assert no_leases["notes"] == "Calculated: total debt 700 - cash 300, USD million."
assert no_leases["ratio_warning"] == compare.NO_LEASES
assert owed(lease_liabilities={"value": ""}, cash={"value": ""})["net_debt_calculated"]["std_note"] == "missing cash"


# the same net debt against EBITDA, with the same warnings as net_debt_to_ebitda
def calculated(ebitda={}, **changes):
    rows = {"total_debt": row("total_debt", "700"), "lease_liabilities": row("lease_liabilities", "100"),
            "cash": row("cash", "300"), "ebitda": row("ebitda", "1000") | ebitda}
    out = compare.compare([r | changes.get(m, {}) for m, r in rows.items()])
    return next(r for r in out if r["metric"] == "net_debt_calculated_to_ebitda")


assert (calculated()["std_value"], calculated()["std_unit"], calculated()["ratio_warning"]) == ("0.5", "x", "")
assert calculated({"value": "-10"})["std_note"] == "EBITDA is zero or negative, so the result would mislead"
assert calculated(cash={"value": ""})["std_note"] == "missing calculated net debt"
assert calculated(lease_liabilities={"value": ""})["ratio_warning"] == compare.NO_LEASES
assert "part of the year" in calculated({"flag": "partial_year"})["ratio_warning"]
assert "share of equity accounted" in calculated({"notes": "Includes the share of associates."})["ratio_warning"]
assert "continuing operations only" in calculated({"notes": "Continuing operations only."})["ratio_warning"]


def warns(ratio, wanted, issues="", **changes):
    r = ratios(issues, **{m: c if isinstance(c, dict) else {"notes": c} for m, c in changes.items()})[ratio]
    assert r["std_value"], "a warning must not stop the ratio being calculated"
    assert (wanted in r["ratio_warning"]) if wanted else not r["ratio_warning"], r["ratio_warning"]


SHARE = "Underlying EBITDA. Includes the company's share of Escondida and other equity accounted units."
warns(MARGIN, "EBITDA includes a share of equity accounted businesses, revenue doesn't", ebitda=SHARE)
warns("ebit", "equity accounted businesses, depreciation doesn't", ebitda=SHARE)
warns("ebit", None, ebitda=SHARE, depreciation="SAME SCOPE AS EBITDA. Includes the share.")
warns("ebit_margin", "revenue doesn't", ebitda=SHARE, depreciation="SAME SCOPE AS EBITDA.")
warns("ebit_to_interest_paid", "net of interest received", interest_paid="Net interest paid.")
warns("free_cash_flow", "capex includes exploration", capex="Includes exploration.")
warns(MARGIN, None, ebitda="OLD: excludes the share of EBITDA from associates.")
warns(MARGIN, "partners' share", ebitda="Attributable, WITHOUT the partners' share.")
warns(MARGIN, "EBITDA includes sold", ebitda="Covers businesses sold.", revenue="Restated to exclude a mine.")
warns(COVER, "net of interest received", interest_paid="NET interest paid (interest paid less interest received).")
warns(COVER, None, interest_paid="Interest paid. Gross of interest received of 12.")
warns(COVER, "capitalised interest", interest_paid="Interest paid, NET of capitalized interest.")
warns(COVER, "different mines", ebitda="Continuing operations: A and B.",
      interest_paid="Continuing operations: A, B and C.")
PETROLEUM = "Total including discontinued Petroleum operations (2889); continuing operations only: 550."
warns(CAPEX, "operating cash flow includes sold or discontinued", operating_cash_flow=PETROLEUM,
      capex="Continuing operations only.")
warns(CAPEX, "the capex notes don't say", operating_cash_flow=PETROLEUM)
warns(CAPEX, None, operating_cash_flow="Total, including discontinued operations. Continuing operations only: 600.")
warns(DEBT, "net debt excludes leases", net_debt="EXCLUDES leases. First reported as 5 including leases.")
warns(DEBT, None, net_debt="Borrowings and lease liabilities less cash, so leases are included.")
warns(DEBT, "don't say if net debt includes leases", net_debt="Debt less cash.")
warns(DEBT, "net debt excludes leases", "- **Net cash leaves out leases.**", net_debt="Debt less cash.")
warns(DEBT, "part of the year", ebitda={"flag": "partial_year"})
warns(DEBT, "published in billions only", net_debt={"value": "0.5", "unit": "billion", "notes": "INCLUDES leases."})


# formulas that return None: the result is blank and the reason that fits the formula is saved
NO_EBITDA = "EBITDA is zero or negative, so the result would mislead"
NO_CASH = "operating cash flow is zero or negative, so the result would mislead"
NO_INTEREST = "no interest was paid, so there is nothing to cover"


def blank(result, reason):
    assert result["std_value"] == "", f"expected a blank, got {result['std_value']}"
    assert result["std_note"] == reason, f"expected {reason!r}, got {result['std_note']!r}"


for number in ("0", "-10"):
    blank(ratios(ebitda={"value": number})[DEBT], NO_EBITDA)
    blank(ratios(ebitda={"value": number})["cash_conversion"], NO_EBITDA)
    blank(ratios(operating_cash_flow={"value": number})[CAPEX], NO_CASH)
blank(ratios(interest_paid={"value": "0"})[COVER], NO_INTEREST)
blank(ratios(interest_paid={"value": "0"})["ebit_to_interest_paid"], NO_INTEREST)

# the real case: MinRes had operating cash flow of -475 in 2025
with open(compare.COMPANIES / "MIN" / "data.csv", newline="", encoding="utf-8") as f:
    minres = {(r["metric"], r["fiscal_year"]): r for r in compare.compare(csv.DictReader(f)) if r["asset"] == "group"}
assert float(minres["operating_cash_flow", "2025"]["value"]) == -475
blank(minres[CAPEX, "2025"], NO_CASH)
assert minres[CAPEX, "2026"]["std_value"]  # a normal year still gets a number


# price less cost, per product
def unit_margins(commodity, price, cost, price_currency="USD", price_notes="", cost_notes="C1 cost."):
    out = compare.compare([row("realised_price", "100", price, commodity, price_notes, currency=price_currency),
                           row("unit_cost", "60", cost, commodity, cost_notes)])
    return [(r["std_value"], r["std_unit"], r["std_note"], r["ratio_warning"]) for r in out[2:]]


assert unit_margins("gold", "per oz", "per oz sold") == [("40", "USD per oz", "", ""), ("40", "%", "", "")]
assert unit_margins("iron ore", "per wmt", "per wmt sold")[0][3] == ""
assert unit_margins("iron ore", "per dmt", "per wmt")[0][3] == "price is per dry tonne, cost is per wet tonne"
assert "don't say" in unit_margins("iron ore", "per t", "per wmt")[0][3]
assert unit_margins("gold", "per oz", "per oz", "AUD")[0][::2] == ("", "inputs are in different currencies")
# the price includes shipping but the cost doesn't, like Metro Mining's bauxite in 2021
freight = "Includes ocean freight.", "LEAVES OUT ocean freight (30.54)."
assert "margin looks high" in unit_margins("bauxite", "per wmt", "per wmt", "USD", *freight)[0][3]
assert unit_margins("bauxite", "per wmt", "per wmt", "USD", freight[0], freight[0])[0][3] == ""
assert len(compare.compare([row("realised_price", "1", "per oz", "gold")])) == 1  # no cost, so no margin


# one commodity's sales as a % of the company's revenue
def share(notes="", revenue_notes="", currency="USD", **revenue):
    out = compare.compare([row("commodity_revenue", "1200000", "thousand", "copper", notes, currency),
                           row("revenue", "2000", notes=revenue_notes) | revenue])
    [r] = [r for r in out if r["metric"] == "revenue_share_calculated"]
    return r["commodity"], r["std_value"], r["std_unit"], r["std_note"], r["ratio_warning"]


expect(std("copper", "commodity_revenue", "thousand", "2500", "AUD"), "2.5", "AUD million", "", "")
expect(share(), "copper", "60", "%", "", "")
assert share(value="")[1:4:2] == ("", "missing revenue")
assert share(value="0")[1:4:2] == ("", "revenue is zero")
assert share(currency="AUD")[1:4:2] == ("", "inputs are in different currencies")
assert share(fiscal_year="2024")[1:4:2] == ("", "missing revenue")  # never another year's revenue
for notes, wanted in {"Gross sales, BEFORE treatment and refining deductions.": "so the share looks high",
                      "LEAVES OUT PRICE ADJUSTMENTS.": "leaves out price adjustments",
                      "INCLUDES BY-PRODUCTS of the nickel mines.": "includes by-products",
                      "EXCLUDES copper from the nickel mines.": "leaves out copper"}.items():
    assert share(notes)[1] == "60" and wanted in share(notes)[4], share(notes)
assert "revenue includes sold" in share("Restated to exclude a mine.", "Covers businesses sold.")[4]


# whole run: picks up a new company, leaves out an unfinished one, never touches the company files
def add_company(folder, ticker, rows):
    (folder / ticker).mkdir()
    with open(folder / ticker / "data.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, COLUMNS)
        writer.writeheader()
        writer.writerows(r | {"ticker": ticker} for r in rows)


def run():
    with contextlib.redirect_stdout(io.StringIO()) as printed:
        code = compare.main()
    with open(compare.OUT, newline="") as f:
        return code, printed.getvalue(), {r["ticker"] for r in csv.DictReader(f)}


with tempfile.TemporaryDirectory() as d:
    folder = Path(d) / "companies"
    folder.mkdir()
    compare.COMPANIES, compare.OUT = folder, Path(d) / "comparable.csv"
    add_company(folder, "AAA", good_rows())
    assert run()[::2] == (0, {"AAA"})
    add_company(folder, "BBB", good_rows())
    add_company(folder, "CCC", good_rows()[1:])
    before = {p: p.read_bytes() for p in folder.rglob("*.*")}
    code, printed, tickers = run()
    assert (code, tickers) == (1, {"AAA", "BBB"}) and "CCC: left out" in printed
    assert "AAA  group revenue, 't'" in printed  # every unit it can't convert is listed
    assert before == {p: p.read_bytes() for p in folder.rglob("*.*")}
print("all compare tests passed")
