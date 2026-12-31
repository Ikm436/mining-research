"""Run: python3 scripts/test_validate.py"""
import csv
import tempfile
from pathlib import Path

from validate import (ABOUT_COLUMNS, COLUMNS, DEBT, FIELDS, FINANCIAL, GAP, LENDING_FIELDS, LIMIT_COLUMNS, LOCATION_COLUMNS,
                      MARKET_COLUMNS, MARKET_UNITS, MINE_COLUMNS, MONEY, OPERATING, validate, validate_about, validate_lending,
                      validate_limits, validate_markets, validate_mines)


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

# debt figures: a company can leave out all 7, as good_rows() does, but not just some of them
def add_debt(rows):
    rows.extend(row("group", "group", y, m) for m in DEBT for y in range(2022, 2027))


check(add_debt, None)
check(lambda r: r.append(row("group", "group", 2026, "total_debt")), "missing years: group / group / cash")
check(lambda r: (add_debt(r), drop(r, "group", "undrawn_facilities")), "missing years: group / group / undrawn_facilities")
check(lambda r: (add_debt(r), edit(r, "group", "undrawn_facilities", value="")), "blank value needs")
check(lambda r: (add_debt(r), edit(r, "group", "undrawn_facilities", value="", notes="Not published.")), None)
check(lambda r: (add_debt(r), edit(r, "group", "cash", currency="")), "currency is required")
check(lambda r: (add_debt(r), r.append(row("copper", "group", 2026, "cash"))), "'cash' not allowed for commodity 'copper'")
check(lambda r: (add_debt(r), r.append(row("group", "Mine A", 2026, "cash"))), "only allowed for asset 'group'")

# flag
for flag in ("stale", "partial_year", "restated"):
    check(lambda r: r[0].update(flag=flag), None)
check(lambda r: r[0].update(flag="old"), "unknown flag")


# company descriptions: company X has revenue of 100 million, and customers in 4 countries and a region
def write(path, columns, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, columns)
        w.writeheader()
        w.writerows(rows)


def check_about(change, expected):
    about = {f: dict(zip(ABOUT_COLUMNS, ["X", f, "Text", "stated", "2026-08-18", "https://e.com/a.pdf", "1", ""]))
             for f in FIELDS}
    about["markets"]["text"] = "China, Japan, India"
    places = {name: dict(zip(LOCATION_COLUMNS, ["X", "2026", name, value, "million", "USD", "https://e.com/a.pdf", "1"]))
              for name, value in (("Chile", "5"), ("India", "10"), ("Rest of Asia", "30"), ("Japan", "15"), ("China", "40"))}
    change(about, places)
    data = good_rows()
    edit(data, "group", "revenue", value="100", unit="million")
    with tempfile.TemporaryDirectory() as d:
        folder = Path(d)
        (folder / "companies" / "X").mkdir(parents=True)
        write(folder / "companies" / "X" / "data.csv", COLUMNS, data)
        write(folder / "about.csv", ABOUT_COLUMNS, about.values())
        write(folder / "customer_locations.csv", LOCATION_COLUMNS, places.values())
        errors = validate_about(folder, folder / "companies")
    ok = any(expected in e for e in errors) if expected else not errors
    assert ok, f"expected {expected!r}, got {errors}"


check_about(lambda a, p: None, None)  # Rest of Asia is second biggest, but it's a region, so markets skips it
check_about(lambda a, p: p.clear(), None)  # locations not published
check_about(lambda a, p: (p["China"].update(value="55"), p["Japan"].update(value="0"),
                          a["markets"].update(text="China, India, Chile")), None)  # no sales in Japan, so it isn't a market
check_about(lambda a, p: (p.pop("Chile"), p.pop("India"), p["China"].update(value="70"), p["Japan"].update(value="0"),
                          a["markets"].update(text="China, Japan")), "top three locations are 'China'")
check_about(lambda a, p: a["customers"].update(ticker="Y"), "Y / customers: unknown ticker")
check_about(lambda a, p: a.update(extra=a["customers"] | {"field": "ceo"}), "unknown field")
check_about(lambda a, p: a.update(extra=a["customers"]), "X / customers: duplicate")
check_about(lambda a, p: a.pop("customers"), "X: missing customers")
check_about(lambda a, p: a.clear(), "missing customers")  # locations but no description
check_about(lambda a, p: a["customers"].update(source_url=""), "no source_url or page")
check_about(lambda a, p: a["customers"].update(page=""), "no source_url or page")
check_about(lambda a, p: a["customers"].update(as_of="18 August 2026"), "is not YYYY-MM-DD")
check_about(lambda a, p: a["customers"].update(basis="guess"), "basis must be")
check_about(lambda a, p: a["customers"].update(basis="inferred"), "needs an explanation")
check_about(lambda a, p: a["customers"].update(basis="inferred", notes="It sells concentrate."), None)
check_about(lambda a, p: a["customers"].update(text="", basis="", page=""), "needs an explanation")
check_about(lambda a, p: a["customers"].update(text="", basis="", page="", notes="Not published."), None)

check_about(lambda a, p: p["China"].update(ticker="Y"), "Y / China: unknown ticker")
check_about(lambda a, p: p["China"].update(page=""), "X / China: no source_url or page")
check_about(lambda a, p: p["China"].update(value="4,0"), "needs a location, a plain number")
check_about(lambda a, p: p["China"].update(unit="t"), "needs a location, a plain number")
check_about(lambda a, p: p["Chile"].update(location="China"), "X / China: duplicate")
check_about(lambda a, p: p["China"].update(currency="AUD"), "not in USD")
check_about(lambda a, p: p["China"].update(fiscal_year="2025"), "newest year, 2026")
check_about(lambda a, p: p["China"].update(value="50"), "+10.0 million from revenue")
check_about(lambda a, p: p["China"].update(value="41"), None)  # 5 rounded numbers can be 2.5 out
check_about(lambda a, p: (p["China"].update(value="50"), a["markets"].update(notes=GAP + " includes freight.")), None)
check_about(lambda a, p: (p["China"].update(value="40000", unit="thousand")), None)  # units can differ
check_about(lambda a, p: a["markets"].update(text="China, Rest of Asia, Japan"), "top three locations are 'China, Japan, India'")
check_about(lambda a, p: (a["markets"].update(text="Asia, Europe"), p.clear(),
                          p.update(a=dict(zip(LOCATION_COLUMNS, ["X", "2026", "Europe", "40", "million", "USD", "https://e.com", "1"])),
                                   b=dict(zip(LOCATION_COLUMNS, ["X", "2026", "Asia", "60", "million", "USD", "https://e.com", "1"])))),
            None)  # only regions published, so markets uses them


# lending terms: the same checks as about.csv, with 4 other fields
def check_lending(change, expected):
    terms = {f: dict(zip(ABOUT_COLUMNS, ["X", f, "Text", "stated", "2026-08-18", "https://e.com/a.pdf", "1", ""]))
             for f in LENDING_FIELDS}
    change(terms)
    with tempfile.TemporaryDirectory() as d:
        folder = Path(d)
        (folder / "companies" / "X").mkdir(parents=True)
        write(folder / "lending_terms.csv", ABOUT_COLUMNS, terms.values())
        errors = validate_lending(folder, folder / "companies")
    ok = any(expected in e for e in errors) if expected else not errors
    assert ok, f"expected {expected!r}, got {errors}"


check_lending(lambda t: None, None)
check_lending(lambda t: t.pop("security"), "X: missing security in lending_terms.csv")
check_lending(lambda t: t["security"].update(field="customers"), "unknown field")
check_lending(lambda t: t["security"].update(ticker="Y"), "Y / security: unknown ticker")
check_lending(lambda t: t["security"].update(page=""), "no source_url or page")
check_lending(lambda t: t["security"].update(text="", basis=""), "needs an explanation")
check_lending(lambda t: t["security"].update(text="", basis="", notes="Not published."), None)


# covenant limits: company X has one limit that falls, so 2 rows
def check_limits(change, expected):
    rows = [dict(zip(LIMIT_COLUMNS, ["X", "net debt to EBITDA", limit, "ratio", "max", start, "Bank loan", "met", "https://e.com/a.pdf", "1", ""]))
            for limit, start in (("4.75", "2026-04"), ("3.5", "2027-07-01"))]
    change(rows)
    with tempfile.TemporaryDirectory() as d:
        folder = Path(d)
        (folder / "companies" / "X").mkdir(parents=True)
        write(folder / "covenant_limits.csv", LIMIT_COLUMNS, rows)
        errors = validate_limits(folder, folder / "companies")
    ok = any(expected in e for e in errors) if expected else not errors
    assert ok, f"expected {expected!r}, got {errors}"


check_limits(lambda r: None, None)
check_limits(lambda r: r[0].update(applies_from=""), None)  # no start date published
check_limits(lambda r: r[0].update(limit="", notes="Not published."), None)
check_limits(lambda r: r[0].update(limit=""), "blank limit needs an explanation")
check_limits(lambda r: r[0].update(limit="4.75x"), "not a plain number")
check_limits(lambda r: r[0].update(unit="USD million"), None)
check_limits(lambda r: r[0].update(unit="million"), "unit must be")  # which currency?
check_limits(lambda r: r[0].update(unit=""), "unit must be")
check_limits(lambda r: r[0].update(ticker="Y"), "unknown ticker")
check_limits(lambda r: r[0].update(applies_to=""), "needs a measure and what it applies to")
check_limits(lambda r: r[0].update(direction="maximum"), "direction must be")
check_limits(lambda r: r[0].update(status="Met"), "status must be")
check_limits(lambda r: r[0].update(applies_from="2026-13"), "applies_from is not")
check_limits(lambda r: r[0].update(applies_from="April 2026"), "applies_from is not")
check_limits(lambda r: r[0].update(page=""), "no source_url or page")
check_limits(lambda r: r[1].update(applies_from="2026-04"), "duplicate")


# mines: company X has 2 mines
def check_mines(change, expected):
    rows = [dict(zip(MINE_COLUMNS, ["X", mine, "", "Chile", commodity, "57.5", "-24.27", "-69.07",
                                    "https://e.com/map", "https://e.com/a.pdf", "1", ""]))
            for mine, commodity in (("A", "copper"), ("B", "silver"))]
    change(rows)
    with tempfile.TemporaryDirectory() as d:
        folder = Path(d)
        (folder / "companies" / "X").mkdir(parents=True)
        write(folder / "companies" / "X" / "data.csv", COLUMNS, good_rows())
        write(folder / "mines.csv", MINE_COLUMNS, rows)
        errors = validate_mines(folder, folder / "companies")
    ok = any(expected in e for e in errors) if expected else not errors
    assert ok, f"expected {expected!r}, got {errors}"


def more(rows, total):
    """Add mines until there are this many."""
    rows.extend(rows[0] | {"mine": f"M{n}"} for n in range(total - len(rows)))


check_mines(lambda r: None, None)
check_mines(lambda r: r.clear(), "X: no mines")
check_mines(lambda r: more(r, 8), None)
check_mines(lambda r: more(r, 9), "X: 9 mines, more than 8")
check_mines(lambda r: r[1].update(mine="A"), "X / A: duplicate")
check_mines(lambda r: r[0].update(ticker="Y"), "Y / A: unknown ticker")
check_mines(lambda r: r[0].update(country=""), "needs a mine and a country")
check_mines(lambda r: r[0].update(commodity="cooper"), "commodity 'cooper' isn't in any")
check_mines(lambda r: r[0].update(commodity="group"), "commodity 'group' isn't in any")
for share in ("0", "-5", "100.1", "57%", ""):
    check_mines(lambda r: r[0].update(share=share), "must be above 0 and up to 100")
check_mines(lambda r: r[0].update(share="100"), None)
for latitude in ("90.01", "-90.01", "24S", ""):
    check_mines(lambda r: r[0].update(latitude=latitude), "must be between -90 and 90")
for longitude in ("180.01", "-180.01", ""):
    check_mines(lambda r: r[0].update(longitude=longitude), "must be between -180 and 180")
check_mines(lambda r: r[0].update(latitude="-90", longitude="180"), None)
check_mines(lambda r: r[0].update(coordinate_source=""), "no coordinate_source")
check_mines(lambda r: r[0].update(source_url=""), "no source_url or page")
check_mines(lambda r: r[0].update(page=""), "no source_url or page")
blank = dict(latitude="", longitude="", coordinate_source="")
check_mines(lambda r: r[0].update(blank), "blank coordinates need an explanation")
check_mines(lambda r: r[0].update(blank, notes="No source gives them."), None)


# markets: the 7 metals. Gold is first
def check_markets(change, expected):
    rows = [dict(zip(MARKET_COLUMNS, [metal, "2025", "100", output_unit, "5.5", price_unit, "2026-11",
                                      "https://e.com/a.pdf", "2", "https://e.com/b.pdf", ""]))
            for metal, (output_unit, price_unit) in MARKET_UNITS.items()]
    change(rows)
    with tempfile.TemporaryDirectory() as d:
        write(Path(d) / "markets.csv", MARKET_COLUMNS, rows)
        errors = validate_markets(Path(d))
    ok = any(expected in e for e in errors) if expected else not errors
    assert ok, f"expected {expected!r}, got {errors}"


check_markets(lambda r: None, None)
check_markets(lambda r: r.pop(), "needs one row each")
check_markets(lambda r: r.append(r[0]), "needs one row each")
check_markets(lambda r: r[0].update(commodity="Gold"), "needs one row each")
check_markets(lambda r: r[0].update(output_unit="Moz"), "units must be koz and USD per oz")
check_markets(lambda r: r[0].update(price_unit="USD per t"), "units must be koz and USD per oz")
check_markets(lambda r: r[0].update(price_month="2026-10"), "must be the same in every row")
check_markets(lambda r: [row.update(price_month="2026-13") for row in r], "price_month YYYY-MM")
check_markets(lambda r: [row.update(year="25") for row in r], "year must be YYYY")
for column in ("output", "price"):
    for wrong in ("3,300", "0", "-5"):
        check_markets(lambda r: r[0].update({column: wrong}), "must be a plain number above 0")
    check_markets(lambda r: r[0].update({column: ""}), f"blank {column} needs an explanation")
    check_markets(lambda r: r[0].update({column: "", f"{column}_source_url": "", "notes": "Not published."}), None)
    check_markets(lambda r: r[0].update({f"{column}_source_url": ""}), f"no {column}_source_url")
check_markets(lambda r: r[0].update(output_page=""), "no output_page")
print("all tests passed")
