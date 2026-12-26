"""Figures for listed mining companies, taken from their own filings. See README.md for the columns."""
import csv
from pathlib import Path

# The 3 columns to turn from text into numbers. int makes whole numbers, float makes decimals
NUMBERS = {"fiscal_year": int, "value": float, "std_value": float}


def load(**filters):  # ** collects what you type into a dictionary, e.g. {"ticker": "BHP", "fiscal_year": 2025}
    """Rows of comparable.csv as dicts. Unpublished numbers are None, other blanks are "".

    Filter on any column, by one value or several:
        load(ticker=["BHP", "RIO"], metric="revenue", fiscal_year=2025)
    A column or value that isn't in the data raises ValueError, so a typo can't look like missing data.
    """
    # Open the data file that sits next to this one
    with open(Path(__file__).with_name("comparable.csv"), newline="", encoding="utf-8") as f:  # f is the open file
        rows = list(csv.DictReader(f))  # a list with one dictionary per CSV line: [{2021 line}, {2022 line}, ...]
    # Turn number columns into real numbers; empty cells become None
    for row in rows:  # row is one whole dictionary (one CSV line)
        for column, convert in NUMBERS.items():  # column = "fiscal_year", convert = int, then the next pair
            if row[column]:  # the cell has something in it
                row[column] = convert(row[column])  # e.g. int("2025") gives 2025
            else:  # the cell is empty
                row[column] = None  # not published, which isn't the same as 0
    found = rows  # start with every row; found shrinks with each filter, rows always stays full
    for column, wanted in filters.items():  # one filter at a time: column = "ticker", wanted = "BHP"
        if column not in rows[0]:  # not a real column name; every row has the same ones, so check the first
            raise ValueError(f"no column {column!r}; columns are {', '.join(rows[0])}")  # stop and list the real column names
        if isinstance(wanted, (list, tuple, set)):  # several values: turn them into a set
            wanted = set(wanted)
        else:  # one value: put it in a set by itself
            wanted = {wanted}
        real_values = {row[column] for row in rows}  # every value in this column, e.g. all 18 tickers
        unknown = wanted - real_values  # what you asked for minus what's real; anything left is a mistake
        if unknown:  # true only if something is left over
            raise ValueError(f"no {column} {', '.join(map(repr, unknown))} in the data")  # stop and list the values that don't exist
        matches = []  # empty again for each filter
        for row in found:  # take one dictionary (one CSV line) at a time
            if row[column] in wanted:  # is its value in this column, e.g. its ticker, one you asked for?
                matches.append(row)  # yes: keep the whole dictionary
        found = matches  # the next filter only looks through these. Can do found = [row for row in found if row[column] in wanted]
    return found  # after the last filter


def get(ticker, metric, fiscal_year, commodity="group", asset="group"):  # "group" = whole company, used if you leave it out
    """One number for one company, e.g. get("BHP", "ebit", 2025). None if it wasn't published.

    For a product, add the commodity: get("ABX", "unit_margin", 2025, commodity="gold")
    You only get the number. Its currency, notes and any warning are on the row: use load() to see them.
    """
    rows = load(  # find the row that matches everything you typed
        ticker=ticker,  # left: the column to filter on. right: what you typed, e.g. "BHP"
        metric=metric,
        fiscal_year=fiscal_year,
        commodity=commodity,
        asset=asset,
    )
    if not rows:  # each name is real, but not together, e.g. copper for Kumba
        raise ValueError(f"no {metric} for {ticker} in {fiscal_year} (commodity {commodity!r}, asset {asset!r})")  # just the error message: stop and say what wasn't found
    row = rows[0]  # load() always gives a list, even for one match, so [0] picks the dictionary out of it
    return row["std_value"]  # just its number, on common units (compare.py already worked it out)
