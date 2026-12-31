#!/usr/bin/env python3
"""Check services/<ticker>/data.csv, the mining contractors, against SCHEMA.md.

Usage: python3 scripts/validate_services.py [TICKER ...]   (default: every contractor)
"""
import sys
from collections import Counter
from datetime import date
from pathlib import Path

from validate import FLAGS, NUMBER, SCALE, YEARS, read  # the same rules as the miners, so they are only written once

SERVICES = Path(__file__).resolve().parent.parent / "services"
# The same columns as a miner's data.csv, without commodity and asset: a contractor sells no metal
COLUMNS = ["ticker", "fiscal_year", "period_end", "metric", "value", "unit", "currency", "source_url", "page", "flag", "notes"]
# Amounts of money. work_in_hand is the value of contracts won but not done yet, like NRW's 7.5 billion
MONEY = {"revenue", "ebitda", "capex", "net_debt", "total_debt", "lease_liabilities", "cash", "interest_paid", "work_in_hand"}
SHARES = {"biggest_customer_share", "major_customers_share"}  # % of revenue, like NRW's 16.2


def validate(path, ticker):
    """Return a list of error strings; empty means the file is valid."""
    rows, errors = read(path, COLUMNS)
    if errors:
        return errors
    if not rows:
        return ["no data rows"]

    seen = Counter()  # counts each metric and year, to spot missing ones and ones entered twice
    shares = {}  # the customer shares, like ("biggest_customer_share", "2026"): 16.2
    for n, row in enumerate(rows, 2):  # line 1 is the headers
        def err(msg):
            errors.append(f"row {n}: {msg}")

        metric, year = row["metric"], row["fiscal_year"]
        if row["ticker"] != ticker:
            err(f"ticker {row['ticker']!r} does not match folder {ticker!r}")
        if metric not in MONEY | SHARES:
            err(f"unknown metric {metric!r}")
        if row["flag"] not in FLAGS:
            err(f"unknown flag {row['flag']!r}")
        try:
            if str(date.fromisoformat(row["period_end"]).year) != year:
                err(f"fiscal_year {year!r} does not match period_end {row['period_end']}")
        except ValueError:
            err(f"period_end {row['period_end']!r} is not YYYY-MM-DD")
        seen[metric, year] += 1

        if not row["value"]:
            if not row["notes"]:
                err("blank value needs an explanation in notes")
            continue
        if not row["source_url"].startswith(("https://", "http://")) or not row["page"]:
            err("value has no source_url or page")
        if not NUMBER.fullmatch(row["value"]):
            err(f"value {row['value']!r} is not a plain number")
            continue
        if metric in MONEY and (row["unit"] not in SCALE or not row["unit"] or not row["currency"]):
            err("money needs a currency, and a unit of thousand, million or billion")
        if metric in SHARES:
            shares[metric, year] = float(row["value"])
            if row["unit"] != "%" or row["currency"] or not 0 <= float(row["value"]) <= 100:
                err("a customer share must be 0 to 100, in %, with no currency")

    for (metric, year), count in seen.items():
        if count > 1:
            errors.append(f"duplicate: {metric} / {year} appears {count} times")
    years = {int(y) for _, y in seen if y.isdigit()}
    if years:
        expected = {str(max(years) - i) for i in range(YEARS)}  # 2026 gives 2026, 2025... down to 2022
        if extra := {y for _, y in seen} - expected:
            errors.append(f"years outside the last {YEARS}: {sorted(extra)}")
        for metric in sorted(MONEY | SHARES):
            if missing := sorted(y for y in expected if (metric, y) not in seen):
                errors.append(f"missing years: {metric}: {', '.join(missing)}")
        for year in sorted(expected):  # one customer can't be more than all the big ones together
            if shares.get(("biggest_customer_share", year), 0) > shares.get(("major_customers_share", year), 100):
                errors.append(f"{year}: biggest_customer_share is more than major_customers_share")
    return errors


def main(tickers):
    tickers = tickers or sorted(p.name for p in SERVICES.glob("*") if p.is_dir())
    failed = not tickers
    if failed:
        print("no contractors found")
    for ticker in tickers:
        errors = validate(SERVICES / ticker / "data.csv", ticker)
        for name in ("profile.md", "issues.md"):
            if not (SERVICES / ticker / name).is_file():
                errors.append(f"{name} not found")
        for e in errors:
            print(f"{ticker}: {e}")
        print(f"{ticker}: {'FAIL, ' + str(len(errors)) + ' problem(s)' if errors else 'OK'}")
        failed = failed or bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
