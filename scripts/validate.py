#!/usr/bin/env python3
"""Check companies/<ticker>/data.csv against SCHEMA.md, and the hand-entered files in mining_data/: descriptions, lending terms, mines and markets.

Usage: python3 scripts/validate.py [TICKER ...]   (default: every company)
"""
# These tools all come with Python, so there is nothing to install.
import csv  # reads data.csv and turns each line into a dictionary. Used on lines 49 and 264
import re  # checks text matches a pattern: 12.5 is a number, 2,030 isn't because of the comma. Used on lines 39 and 324
import sys  # reads the tickers typed in the terminal, and tells it pass or fail at the end. Used on line 529
from collections import Counter  # counts things, to spot the same row entered twice. Used on line 57
from datetime import date  # checks a date is real: 2025-02-30 gives an error. Used on lines 87, 337, 361, 362 and 396
from pathlib import Path  # finds files and folders, like companies/ on line 14

COMPANIES = Path(__file__).resolve().parent.parent / "companies"  # from this file: up to scripts, up to mining-research, then down into companies. Used on lines 505, 510, 512 and 518
# The rule: every data.csv must have exactly these columns, in this order. A typo like "tiker" gives an error. Checked on line 50
COLUMNS = ["ticker", "commodity", "asset", "fiscal_year", "period_end", "metric", "value",
           "unit", "currency", "source_url", "page", "flag", "notes"]
# Money figures for the whole company. Every company needs a row for each of these, for all 5 years. Used on lines 30, 78, 82, 84, 142 and 144
FINANCIAL = {"revenue", "ebitda", "depreciation", "operating_cash_flow", "capex", "net_debt",
             "interest_paid", "net_profit"}
# Figures for one commodity, like BHP's copper. Smaller commodities don't need unit_cost. Used on lines 82, 146 and 148
OPERATING = {"production", "grade", "unit_cost", "realised_price", "reserves",
             "revenue_share"}
# Figures a company can have but doesn't need. commodity_revenue is one commodity's sales in money, like BHP's copper: 24485 million. Used on lines 30, 78 and 82
OPTIONAL = {"commodity_revenue"}
# What the whole company owes and when, like Champion's total_debt: 962763 thousand. A company can leave out all 7, but not just some of them. Used on lines 30, 78, 82, 84, 143 and 144
DEBT = {"total_debt", "lease_liabilities", "cash", "debt_due_1y", "debt_due_1_to_5y", "debt_due_after_5y",
        "undrawn_facilities"}
# Metrics that must have a currency: all of FINANCIAL, OPTIONAL and DEBT, plus these two. The rest are tonnes, ounces or %. Checked on line 99
MONEY = FINANCIAL | OPTIONAL | DEBT | {"unit_cost", "realised_price"}
SCALE = {"": 1, "thousand": 1e3, "million": 1e6, "billion": 1e9}  # what the number words mean, like million = 1,000,000. Used on lines 225, 230, 231, 292, 431 to 433 and 444, and in compare.py
# Warning labels for the flag column. It must be one of these 4. They don't change the number. Checked on line 80
FLAGS = {
    "",              # nothing special
    "restated",      # the company changed it later: South32's 2023 revenue was 7429, now 5646
    "stale",         # out of date at year-end: Evolution's 2023 copper reserves were counted in Dec 2022
    "partial_year",  # a mine owned for only part of the year: Barrick sold Hemlo and Tongon in late 2025
}
NUMBER = re.compile(r"-?\d+(\.\d+)?")  # value must be a plain number: 2030, -475 and 12.5 pass, 2,030 and $50 don't. Used on lines 93, 186, 220, 223, 292, 322, 370, 484 and 492
YEARS = 5  # each company needs its last 5 years: if the newest is 2025, that's 2021 to 2025. Used on lines 125, 134, 208 and 209
MIN_SHARE = 5  # % of revenue; a commodity below this in every year is left out, unless marked KEEP. Used on lines 208 and 209
KEEP = "KEEP: major producer"  # typed by hand in the notes in data.csv, to keep a small commodity that still matters, like BHP's gold. Looked for on line 210
NO_MINE_FIGURES = "no mine figures published"  # typed by hand in the notes in data.csv, when grade or unit cost is blank and the mines have none either. Looked for on line 170


def validate(path, ticker):
    """Return a list of error strings; empty means the file is valid."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)  # gets ready to read f, but reads no rows yet
        if reader.fieldnames != COLUMNS:  # reads only the headers: are they exactly the same as COLUMNS?
            return [f"columns are {reader.fieldnames}, expected {COLUMNS}"]  # no: stop here and say what's wrong
        rows = list(reader)  # yes: now read every row, each as a dictionary. Used on lines 60, 116 and 161
    if not rows:  # the headers were right, but there is nothing under them
        return ["no data rows"]  # stop here, there is nothing to check

    errors = []  # every mistake found goes in here. Still empty at the end = the file passes. Handed back on line 174
    seen = Counter()  # counts each row, to spot the same one entered twice. Added to on line 104, checked on line 110
    commodities = {"group"}  # every commodity found, like copper or gold. Starts with "group". Added to on line 105, used on lines 136 and 139
    group = {}  # the company-wide rows, to check no years are missing. Filled on line 107, used on lines 136, 138, 154 and 166
    for n, row in enumerate(rows, 2):  # n is the line number in data.csv: files count from 1, not 0, and line 1 is the headers
        def err(msg):  # a shortcut for the checks: adds the message to errors, with its row number in front. Used on lines 65 to 102
            errors.append(f"row {n}: {msg}")

        if None in row or None in row.values():  # too many columns, or too few. A comma in 2,030 would do it
            err("wrong number of columns")
            continue  # skip the other checks for this row only, because its boxes don't line up. Then on to the next row
        # this row's boxes, under shorter names. They are replaced each time the loop goes to the next row. Used on lines 74 to 107
        commodity = row["commodity"]
        metric = row["metric"]
        year = row["fiscal_year"]
        asset = row["asset"]
        if row["ticker"] != ticker:  # does the ticker match the folder?
            err(f"ticker {row['ticker']!r} does not match folder {ticker!r}")
        if commodity != commodity.strip().lower() or not commodity:  # is it filled in, in small letters, with no extra spaces?
            err(f"commodity {commodity!r} must be lower case and not blank")
        if not asset or asset != asset.strip() or (asset != "group" and asset.lower() == "group"):  # is it filled in, as "group" or a mine name?
            err(f"asset {asset!r} must be 'group' or a mine name")
        if metric in FINANCIAL | OPTIONAL | DEBT and asset != "group":  # is a company figure, like revenue or total copper sales, on a mine's row?
            err(f"metric {metric!r} is only allowed for asset 'group'")
        if row["flag"] not in FLAGS:  # is it one of the 4 flags?
            err(f"unknown flag {row['flag']!r}")
        if metric not in FINANCIAL | OPERATING | OPTIONAL | DEBT:  # is it a metric we know? "revenu" isn't
            err(f"unknown metric {metric!r}")
        elif (metric in FINANCIAL | DEBT) != (commodity == "group"):  # is it on the right kind of row? revenue is for group, production is for copper
            err(f"metric {metric!r} not allowed for commodity {commodity!r}")
        try:  # turning text into a date crashes if Python can't read it, like 31/12/2023 
            if str(date.fromisoformat(row["period_end"]).year) != year:  # does the date's year match fiscal_year?
                err(f"fiscal_year {year!r} does not match period_end {row['period_end']}")
        except ValueError:  # ...and if it crashes, write it down as a mistake and carry on
            err(f"period_end {row['period_end']!r} is not YYYY-MM-DD")

        if row["value"]:  # there is a number, so check everything that goes with it. A good row: ebitda, 3987, million, USD, link, page 62
            if not NUMBER.fullmatch(row["value"]):  # is it a plain number? "3,987" in quotes gets caught here. Without quotes it splits in two, so the column check on line 64 gets it
                err(f"value {row['value']!r} is not a plain number")
            if not row["source_url"].startswith(("https://", "http://")) or not row["page"]:  # does it have a link and a page? "Barrick annual report" isn't a link
                err("value has no source_url or page")
            if not row["unit"]:  # does it have a unit? 3987 of what?
                err("value has no unit")
            if (metric in MONEY) != bool(row["currency"]):  # caught: ebitda with no currency, or gold production (ounces) with USD
                err("currency is required for money amounts and must be blank otherwise")
        elif not row["notes"]:  # no number, so do the notes say why? Caught: value and notes both blank
            err("blank value needs an explanation in notes")
        # Not checks: these keep notes on each row, to use after the loop
        seen[commodity, asset, metric, year] += 1  # count this row. Entered twice = 2, reported as a duplicate on line 110
        commodities.add(commodity)  # remember the commodity, like copper. A set only keeps it once. Used on lines 136 and 139
        if asset == "group":  # company-wide rows only. Mines are skipped, so they don't need all 5 years
            group[commodity, metric, year] = row  # save the row, to look for missing years on line 154, and blank grades or unit costs on line 166

    # The same in one line: errors += [f"duplicate: {' / '.join(k)} appears {c} times" for k, c in seen.items() if c > 1]
    for k, c in seen.items():  # k is the row's details, c is how many times it was seen
        if c > 1:  # entered more than once
            errors.append(f"duplicate: {' / '.join(k)} appears {c} times")  # like: copper / group / production / 2025 appears 2 times

    # The same in one line: years = [int(r["fiscal_year"]) for r in rows if (r["fiscal_year"] or "").isdigit()]
    years = []  # the year from every row, as numbers
    for r in rows:
        text = r["fiscal_year"] or ""  # a row that is too short has None here, so use "" instead
        if text.isdigit():  # only digits, like "2025". A typo like "FY25" is skipped, because int("FY25") would crash
            years.append(int(text))  # "2025" is text, 2025 is a number, so now we can count back from it
    if years:  # at least one year was found. If not, skip to line 174, because max() crashes on an empty list
        
        # The same in one line: expected = {str(max(years) - i) for i in range(YEARS)}
        newest = max(years)  # the latest year in the file, like 2026
        expected = set()  # an empty box for the 5 years there should be. A set, not a list, so line 132 can use - on it
        for i in range(YEARS):  # i goes 0, 1, 2, 3, 4
            expected.add(str(newest - i))  # 2026 - 0 = 2026, 2026 - 1 = 2025... down to 2022
        
        # The same in one line: extra = {str(y) for y in years} - expected
        found_years = set()  # the years in the file. A set only keeps each one once
        for y in years:
            found_years.add(str(y))  # back to text, because the years in expected are text too
        extra = found_years - expected  # in the file, but not one of the 5, like 2020
        if extra:  # something was left over
            errors.append(f"years outside the last {YEARS}: {sorted(extra)}")

        main, share_errors = main_commodities(commodities - {"group"}, group, expected)
        errors += share_errors
        errors += shares_over_100(group, expected)
        for c in sorted(commodities):  # one commodity at a time, like copper. "group" is the whole company
            # The same in one line: required = FINANCIAL if c == "group" else OPERATING if c in main else OPERATING - {"unit_cost"}
            if c == "group":  # the whole company needs all 8, like revenue and capex
                required = FINANCIAL
                if any(m in DEBT for _, m, _ in group):  # it has some debt figures, so it needs all 7. A missing one must be a blank row that says why
                    required = FINANCIAL | DEBT
            elif c in main:  # a main commodity, like BHP's copper, needs all 6
                required = OPERATING
            else:  # a smaller one, like BHP's gold, doesn't need unit_cost
                required = OPERATING - {"unit_cost"}

            for m in sorted(required):  # one metric at a time, like production
                # The same in one line: missing = sorted(y for y in expected if (c, m, y) not in group)
                missing = []  # an empty box for the years with no row
                for y in sorted(expected):  # each of the 5 years
                    if (c, m, y) not in group:  # like copper, production, 2024. A row with a blank value still counts as there
                        missing.append(y)
                if missing:  # like: missing years: copper / group / production: 2024
                    errors.append(f"missing years: {c} / group / {m}: {', '.join(missing)}")
                    
        # The same in one line: mine_values = {(r["commodity"], r["metric"], r["fiscal_year"]) for r in rows if r["asset"] != "group" and r["value"]}
        mine_values = set()  # what the mines have a number for, like copper, grade, 2025
        for r in rows:  # r is one row of the file
            if r["asset"] != "group" and r["value"]:  # it's a mine, and it has a number
                mine_values.add((r["commodity"], r["metric"], r["fiscal_year"]))

        # If a main commodity's grade or unit cost is blank, the mines must have it, or the notes must say they don't
        for (c, m, y), row in sorted(group.items()):  # one company-wide row at a time
            needs_checking = c in main and m in ("grade", "unit_cost")  # True or False: is it a main commodity's grade or unit cost?
            is_blank = not row["value"]  # True if there is no company-wide number
            mines_have_it = (c, m, y) in mine_values  # like BHP's copper: Escondida and the other mines have a grade
            notes_explain = NO_MINE_FIGURES in (row["notes"] or "").lower()  # like BHP's iron ore. lower() so capitals don't matter
            if needs_checking and is_blank and not mines_have_it and not notes_explain:  # blank, and nobody has said why
                errors.append(f"{c} / {m} / {y}: group value is blank, so add mine rows "
                              f"or say '{NO_MINE_FIGURES}' in notes")
    return errors


def main_commodities(commodities, group, years):
    """Main = has unit_cost rows, or is the biggest seller. Also find ones too small to list."""
    # The same in one line: shares = {c: [float(group[c, "revenue_share", y]["value"]) for y in years if (c, "revenue_share", y) in group and NUMBER.fullmatch(group[c, "revenue_share", y]["value"])] for c in commodities}
    shares = {}  # an empty box for each commodity and its shares of revenue, like iron ore: 47.1, 45.9, 40
    for c in commodities:  # like copper
        shares[c] = []  # an empty list for this commodity
        for y in years:  # each of the 5 years
            if (c, "revenue_share", y) in group:  # there is a row for it
                value = group[c, "revenue_share", y]["value"]
                if NUMBER.fullmatch(value):  # and it has a number. Years the company didn't publish are left out
                    shares[c].append(float(value))  # "24.6" is text, 24.6 is a number, so now we can add and compare them

    # Main commodities, rule 1: it has unit_cost rows
    # The same in one line: main = {c for c, m, _ in group if m == "unit_cost"}
    main = set()  # an empty box for the main commodities
    for c, m, y in group:  # each company-wide row: commodity, metric, year
        if m == "unit_cost":
            main.add(c)

    # Main commodities, rule 2: it's the biggest seller, even if someone forgot its unit_cost rows
    # The same in one line: main.add(max(sorted(shares), key=lambda c: sum(shares[c])))
    if any(shares.values()):  # at least one share was published, so we can tell which is biggest
        biggest = ""
        biggest_total = -1  # lower than any real total, so the first one always beats it
        for c in sorted(shares):
            total = sum(shares[c])  # BHP's iron ore: 47.1 + 45.9 + 40 = 133
            if total > biggest_total:  # bigger than the best so far, so remember this one instead
                biggest = c
                biggest_total = total
        main.add(biggest)

    errors = [f"{c}: under {MIN_SHARE}% of revenue in all {YEARS} years, leave it out or note '{KEEP}'"  # too small to include: all 5 years published, even the highest is under 5%, and no KEEP note
              for c, s in sorted(shares.items()) if len(s) == YEARS and max(s) < MIN_SHARE
              and not any(KEEP in group[c, "revenue_share", y]["notes"] for y in years)]
    return main, errors  # the main commodities, and any that are too small. Both go back to line 136


def shares_over_100(group, years):  # catches a wrong commodity_revenue: one part can't be bigger than the whole
    """Find years where the commodities' sales add up to more than the company's revenue."""
    errors = []
    for y in sorted(years):  # one year at a time
        sales = []  # this year's commodity_revenue rows, like BHP's copper, iron ore and coal
        for (c, m, year), row in group.items():
            if m == "commodity_revenue" and year == y and NUMBER.fullmatch(row["value"]):  # skips blank ones
                sales.append(row)
        revenue = group.get(("group", "revenue", y))  # the whole company's row. None if it is missing
        if not sales or not revenue or not NUMBER.fullmatch(revenue["value"]) or float(revenue["value"]) <= 0:
            continue  # nothing to compare this year
        if any(r["unit"] not in SCALE for r in sales + [revenue]):  # a unit we can't read, like t
            errors.append(f"commodity_revenue / {y}: it and revenue must be in thousand, million or billion")
            continue
        total = 0  # all the commodities added up, in plain dollars, because one row can be in thousands and another in millions
        for row in sales:
            total += float(row["value"]) * SCALE[row["unit"]]
        share = total / (float(revenue["value"]) * SCALE[revenue["unit"]]) * 100  # BHP 2026: 53958 million of 58760 million = 91.8%
        if round(share, 1) > 100:  # rounded first, so 100.04 passes: published numbers are rounded too
            errors.append(f"commodity_revenue / {y}: shares add up to {share:.1f}% of revenue, more than 100%")
    return errors  # goes back to line 138


# ---------- company descriptions and lending terms: about.csv, customer_locations.csv, lending_terms.csv and covenant_limits.csv ----------

ABOUT_COLUMNS = ["ticker", "field", "text", "basis", "as_of", "source_url", "page", "notes"]
LOCATION_COLUMNS = ["ticker", "fiscal_year", "location", "value", "unit", "currency", "source_url", "page"]
FIELDS = {"customers", "revenue_model", "headquarters", "markets", "leadership"}  # every company in about.csv needs all 5
LIMIT_COLUMNS = ["ticker", "measure", "limit", "unit", "direction", "applies_from", "applies_to", "status", "source_url", "page", "notes"]
MARKET_COLUMNS = ["commodity", "year", "output", "output_unit", "price", "price_unit", "price_month",
                  "output_source_url", "output_page", "price_source_url", "notes"]
# The 7 metals in markets.csv, and the units for each one's output and price. The price must be per ounce if the output is in ounces
MARKET_UNITS = {"gold": ("koz", "USD per oz"), "silver": ("Moz", "USD per oz"), "iron ore": ("Mt", "USD per t"),
                "copper": ("kt", "USD per t"), "aluminium": ("kt", "USD per t"), "nickel": ("kt", "USD per t"), "zinc": ("kt", "USD per t")}
LENDING_FIELDS = {"covenants", "security", "hedging", "refinancing"}  # every company in lending_terms.csv needs all 4
# Groups of countries, so markets skips them. Add a new one here when a filing uses it
REGIONS = {"Africa", "Asia", "Europe", "Middle East", "North America", "South America", "Other", "Other countries",
           "Rest of Africa", "Rest of Asia", "Rest of Europe", "Rest of Latin America", "Rest of Middle East",
           "Rest of North America", "Rest of Oceania", "Rest of South America", "Rest of Africa and Americas",
           "Other American countries", "Other Asian countries", "Other European countries", "Europe (excluding UK)",
           "Asia (excluding Greater China, Japan and South Korea)", "Asia, except Japan and China",
           "Europe, except Germany", "Asia & Oceania", "Americas, except United States and Brazil", "Middle East, Africa, and Oceania"}
GAP = "GAP TO REVENUE:"  # typed by hand in the notes of the markets row, to explain locations that don't add up to revenue


def read(path, columns):
    """Return a file's rows and any error that stops them being checked."""
    if not path.is_file():
        return [], [f"{path.name} not found"]
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != columns:
            return [], [f"{path.name}: columns are {reader.fieldnames}, expected {columns}"]
        rows = list(reader)
    for n, row in enumerate(rows, 2):
        if None in row or None in row.values():  # a comma that isn't in quotes splits a cell in two
            return [], [f"{path.name}: row {n}: wrong number of columns"]
    return rows, []


def validate_about(folder, companies):
    """Return the mistakes in the two description files in folder. companies is where the data.csv files are."""
    about, errors = read(folder / "about.csv", ABOUT_COLUMNS)
    locations, more = read(folder / "customer_locations.csv", LOCATION_COLUMNS)
    errors += more
    if errors:
        return errors

    tickers = {p.name for p in companies.glob("*") if p.is_dir()}  # the real ones: the folder names
    companies_used = {r["ticker"] for r in about + locations}  # each company in either file
    fields, errors = text_errors("about.csv", about, FIELDS, tickers, companies_used)

    by_company = {}  # each company's locations, like BHP: China, Japan...
    for row in locations:
        name = f"{row['ticker']} / {row['location']}"
        errors += source_errors(name, row)
        if row["ticker"] not in tickers:
            errors.append(f"{name}: unknown ticker")
        elif not row["location"] or not NUMBER.fullmatch(row["value"]) or row["unit"] not in SCALE or not row["unit"]:
            errors.append(f"{name}: needs a location, a plain number, and a unit of thousand, million or billion")
        else:
            by_company.setdefault(row["ticker"], []).append(row)
    for ticker, rows in sorted(by_company.items()):
        errors += location_errors(ticker, rows, fields.get((ticker, "markets")), companies / ticker / "data.csv")
    return errors


def validate_lending(folder, companies):
    """Return the mistakes in lending_terms.csv in folder. It is set up like about.csv, with its own fields."""
    rows, errors = read(folder / "lending_terms.csv", ABOUT_COLUMNS)
    if errors:
        return errors
    tickers = {p.name for p in companies.glob("*") if p.is_dir()}
    return text_errors("lending_terms.csv", rows, LENDING_FIELDS, tickers, {r["ticker"] for r in rows})[1]


def validate_limits(folder, companies):
    """Return the mistakes in covenant_limits.csv in folder. A company with no published limit has no rows."""
    rows, errors = read(folder / "covenant_limits.csv", LIMIT_COLUMNS)
    tickers = {p.name for p in companies.glob("*") if p.is_dir()}
    seen = set()  # each limit so far, to find duplicates
    for row in rows:
        name = f"{row['ticker']} / {row['measure']} / {row['applies_from'] or 'no date'}"
        errors += source_errors(name, row)
        if row["ticker"] not in tickers:
            errors.append(f"{name}: unknown ticker")
        if not row["measure"] or not row["applies_to"]:
            errors.append(f"{name}: needs a measure and what it applies to")
        if row["limit"] and not NUMBER.fullmatch(row["limit"]):  # 0.625 is fine, 62.5% and 4.75x aren't
            errors.append(f"{name}: limit {row['limit']!r} is not a plain number")
        if not re.fullmatch(r"ratio|[A-Z]{3} (thousand|million|billion)", row["unit"]):  # like ratio or USD million
            errors.append(f"{name}: unit must be ratio, or a currency and its size like USD million")
        if not row["limit"] and not row["notes"]:
            errors.append(f"{name}: blank limit needs an explanation in notes")
        if row["direction"] not in ("max", "min"):
            errors.append(f"{name}: direction must be max or min")
        if row["status"] not in ("met", "waived", "not stated"):
            errors.append(f"{name}: status must be met, waived or not stated")
        day = row["applies_from"]
        if len(day) == 7:  # only the month is published, like 2026-04
            day += "-01"  # only to check it's a real month; the file keeps 2026-04
        try:
            if day:
                date.fromisoformat(day)
        except ValueError:
            errors.append(f"{name}: applies_from is not YYYY-MM-DD or YYYY-MM")
        key = (row["ticker"], row["measure"], row["applies_from"], row["applies_to"])
        if key in seen:
            errors.append(f"{name}: duplicate")
        seen.add(key)
    return errors


def validate_markets(folder):
    """Return the mistakes in markets.csv in folder: the world output and price of 7 metals."""
    rows, errors = read(folder / "markets.csv", MARKET_COLUMNS)
    if errors:
        return errors
    if sorted(r["commodity"] for r in rows) != sorted(MARKET_UNITS):
        errors.append(f"markets.csv: needs one row each for {', '.join(MARKET_UNITS)}")
    if len({(r["year"], r["price_month"]) for r in rows}) > 1:  # copper in October next to gold in November isn't a fair comparison
        errors.append("markets.csv: year and price_month must be the same in every row")
    for row in rows:
        name = f"markets.csv / {row['commodity']}"
        if row["commodity"] in MARKET_UNITS and (row["output_unit"], row["price_unit"]) != MARKET_UNITS[row["commodity"]]:
            errors.append(f"{name}: units must be {' and '.join(MARKET_UNITS[row['commodity']])}")
        try:
            date.fromisoformat(f"{row['year']}-01-01")  # only to check they are a real year and month
            date.fromisoformat(f"{row['price_month']}-01")
        except ValueError:
            errors.append(f"{name}: year must be YYYY and price_month YYYY-MM")
        for column in ("output", "price"):
            if not row[column]:
                if not row["notes"]:
                    errors.append(f"{name}: blank {column} needs an explanation in notes")
                continue
            if not NUMBER.fullmatch(row[column]) or float(row[column]) <= 0:
                errors.append(f"{name}: {column} {row[column]!r} must be a plain number above 0")
            if not row[f"{column}_source_url"].startswith(("https://", "http://")):
                errors.append(f"{name}: no {column}_source_url")
        if row["output"] and not row["output_page"]:
            errors.append(f"{name}: no output_page")
    return errors


def text_errors(file, rows, wanted, tickers, companies_used):
    """Check a file with one short text per company per field. Return its rows by company and field, and the mistakes."""
    fields, errors = {}, []  # fields: each row by company and field, like BHP, markets
    for row in rows:
        name = f"{row['ticker']} / {row['field']}"
        if row["ticker"] not in tickers:
            errors.append(f"{name}: unknown ticker")
        if row["field"] not in wanted:
            errors.append(f"{name}: unknown field")
        if (row["ticker"], row["field"]) in fields:
            errors.append(f"{name}: duplicate")
        fields[row["ticker"], row["field"]] = row
        if row["text"]:
            errors += source_errors(name, row)
            if row["basis"] not in ("stated", "inferred"):
                errors.append(f"{name}: basis must be stated or inferred")
            try:
                date.fromisoformat(row["as_of"])
            except ValueError:
                errors.append(f"{name}: as_of {row['as_of']!r} is not YYYY-MM-DD")
        if (not row["text"] or row["basis"] == "inferred") and not row["notes"]:  # why is it blank, or how was it worked out?
            errors.append(f"{name}: blank or inferred text needs an explanation in notes")
    for ticker in sorted(companies_used):
        missing = sorted(f for f in wanted if (ticker, f) not in fields)
        if missing:
            errors.append(f"{ticker}: missing {', '.join(missing)} in {file}")
    return fields, errors


def source_errors(name, row):
    """A link and a page, like the numbers in data.csv."""
    if row["source_url"].startswith(("https://", "http://")) and row["page"]:
        return []
    return [f"{name}: no source_url or page"]


def location_errors(ticker, rows, markets, path):
    """Check one company's locations: no repeats, they add up to its newest revenue, and markets is the top three."""
    errors = []
    names = [r["location"] for r in rows]
    for name in sorted({n for n in names if names.count(n) > 1}):
        errors.append(f"{ticker} / {name}: duplicate")

    # Do they add up to the company's revenue?
    data, problems = read(path, COLUMNS)
    if problems:
        return errors + [f"{ticker}: {p}" for p in problems]
    newest = max((r["fiscal_year"] for r in data), default="")
    revenue = next((r for r in data if r["metric"] == "revenue" and r["fiscal_year"] == newest and r["value"]), None)
    if {r["fiscal_year"] for r in rows} != {newest}:
        errors.append(f"{ticker}: customer locations must all be for the newest year, {newest}")
    elif revenue:
        total = sum(float(r["value"]) * SCALE[r["unit"]] for r in rows)  # BHP: 58760 million
        gap = total - float(revenue["value"]) * SCALE[revenue["unit"]]
        rounding = sum(SCALE[r["unit"]] for r in rows) / 2  # each published number can be half a unit out
        explained = markets and GAP in markets["notes"]
        if {r["currency"] for r in rows} != {revenue["currency"]}:
            errors.append(f"{ticker}: customer locations are not in {revenue['currency']}, like revenue")
        elif abs(gap) > rounding and not explained:
            errors.append(f"{ticker}: customer locations are {gap / 1e6:+.1f} million from revenue, "
                          f"so explain it in the markets notes after '{GAP}'")

    # Is markets the top three countries? If only regions are given, the top three regions
    # A country with no sales can't be a market: Kumba lists South Africa, but sold nothing there in 2025
    countries = [r for r in rows if r["location"] not in REGIONS and float(r["value"]) > 0]
    biggest = sorted(countries or rows, key=lambda r: float(r["value"]) * SCALE[r["unit"]], reverse=True)
    top = ", ".join(r["location"] for r in biggest[:3])  # BHP: China, Japan, India
    if markets and markets["text"] != top:
        errors.append(f"{ticker}: markets is {markets['text']!r}, but the top three locations are {top!r}")
    return errors


# ---------- the map: mines.csv ----------

MINE_COLUMNS = ["ticker", "mine", "region", "country", "commodity", "share", "latitude", "longitude",
                "coordinate_source", "source_url", "page", "notes"]
MAX_MINES = 8  # per company


def validate_mines(folder, companies):
    """Return the mistakes in mines.csv in folder. companies is where the data.csv files are."""
    rows, errors = read(folder / "mines.csv", MINE_COLUMNS)
    if errors:
        return errors

    commodities = set()  # every commodity in use, like copper or iron ore
    for path in companies.glob("*/data.csv"):
        data, problems = read(path, COLUMNS)  # its problems are already reported by validate()
        for row in data:
            commodities.add(row["commodity"])
    commodities.discard("group")  # the whole company, not a commodity

    mines = {p.name: [] for p in companies.glob("*") if p.is_dir()}  # each company's mines, like BHP: Escondida, Olympic Dam...
    for row in rows:
        name = f"{row['ticker']} / {row['mine']}"
        if row["ticker"] not in mines:
            errors.append(f"{name}: unknown ticker")
        else:
            if row["mine"] in mines[row["ticker"]]:
                errors.append(f"{name}: duplicate")
            mines[row["ticker"]].append(row["mine"])
        if not row["mine"] or not row["country"]:
            errors.append(f"{name}: needs a mine and a country")
        if row["commodity"] not in commodities:
            errors.append(f"{name}: commodity {row['commodity']!r} isn't in any data.csv")
        if not NUMBER.fullmatch(row["share"]) or not 0 < float(row["share"]) <= 100:
            errors.append(f"{name}: share {row['share']!r} must be above 0 and up to 100")
        errors += source_errors(name, row)
        if not row["latitude"] and not row["longitude"]:  # not found: say why
            if not row["notes"]:
                errors.append(f"{name}: blank coordinates need an explanation in notes")
            continue
        for column, limit in (("latitude", 90), ("longitude", 180)):
            if not NUMBER.fullmatch(row[column]) or abs(float(row[column])) > limit:
                errors.append(f"{name}: {column} {row[column]!r} must be between -{limit} and {limit}")
        if not row["coordinate_source"].startswith(("https://", "http://")):
            errors.append(f"{name}: no coordinate_source")
    for ticker, names in sorted(mines.items()):
        if not names:
            errors.append(f"{ticker}: no mines in mines.csv")
        elif len(names) > MAX_MINES:
            errors.append(f"{ticker}: {len(names)} mines, more than {MAX_MINES}")
    return errors


def main(tickers):  # starts the script. Nothing to do with the main commodities above, it is just the usual name
    tickers = tickers or sorted(p.name for p in COMPANIES.glob("*") if p.is_dir())  # the ones you typed, like BHP. If you typed none, every folder in companies
    failed = not tickers  # True if there are no companies at all
    if failed:
        print("no companies found")
    for ticker in tickers:  # one company at a time
        path = COMPANIES / ticker / "data.csv"
        errors = validate(path, ticker) if path.is_file() else [f"{path} not found"]  # check its data.csv. If there is no file, that is the error
        if not (COMPANIES / ticker / "profile.md").is_file():  # every company needs a profile.md too
            errors.append("profile.md not found")
        for e in errors:  # print each mistake, like: BHP: row 9: value has no unit
            print(f"{ticker}: {e}")
        print(f"{ticker}: {'FAIL, ' + str(len(errors)) + ' problem(s)' if errors else 'OK'}")  # like: BHP: OK, or BHP: FAIL, 2 problem(s)
        failed = failed or bool(errors)  # once one company fails, this stays True
    folder = COMPANIES.parent / "mining_data"
    errors = validate_about(folder, COMPANIES) + validate_lending(folder, COMPANIES)  # the hand-entered files, for every company
    errors += validate_limits(folder, COMPANIES) + validate_mines(folder, COMPANIES) + validate_markets(folder)
    for e in errors:
        print(f"descriptions, lending terms, mines and markets: {e}")
    print(f"descriptions, lending terms, mines and markets: {'FAIL, ' + str(len(errors)) + ' problem(s)' if errors else 'OK'}")
    failed = failed or bool(errors)
    return 1 if failed else 0  # 0 tells the terminal it all passed, 1 means something failed


if __name__ == "__main__":  # only when run from the terminal, not when compare.py borrows validate from this file
    sys.exit(main(sys.argv[1:]))  # sys.argv is what you typed. [1:] skips the first one, the script's own name
