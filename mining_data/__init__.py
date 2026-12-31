"""Figures for listed mining companies, taken from their own filings. See README.md for the columns."""
import csv
from pathlib import Path

# The 3 columns to turn from text into numbers. int makes whole numbers, float makes decimals
NUMBERS = {"fiscal_year": int, "value": float, "std_value": float}
# How many ounces or tonnes are in each output unit, like 1 koz = 1,000 oz. Used by markets
OUTPUT_UNITS = {"koz": 1e3, "Moz": 1e6, "kt": 1e3, "Mt": 1e6}


def _read(name):  # opens one of the data files, like about.csv. Used by _filtered, _texts, covenant_limits, customer_locations, mines and markets. The _ means it's only for this file
    # Open the data file that sits next to this one
    with open(Path(__file__).with_name(name), newline="", encoding="utf-8") as f:  # f is the open file
        return list(csv.DictReader(f))  # a list with one dictionary per CSV line: [{2021 line}, {2022 line}, ...]


def _filtered(name, filters):  # the rows of one data file that match what you typed. Used by load and load_services
    rows = _read(name)  # every line of the data file, each as a dictionary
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
        real_values = {row[column] for row in rows}  # every value in this column, e.g. all 25 tickers
        unknown = wanted - real_values  # what you asked for minus what's real; anything left is a mistake
        if unknown:  # true only if something is left over
            raise ValueError(f"no {column} {', '.join(map(repr, unknown))} in the data")  # stop and list the values that don't exist
        matches = []  # empty again for each filter
        for row in found:  # take one dictionary (one CSV line) at a time
            if row[column] in wanted:  # is its value in this column, e.g. its ticker, one you asked for?
                matches.append(row)  # yes: keep the whole dictionary
        found = matches  # the next filter only looks through these. Can do found = [row for row in found if row[column] in wanted]
    return found  # after the last filter


def load(**filters):  # ** collects what you type into a dictionary, e.g. {"ticker": "BHP", "fiscal_year": 2025}
    """Rows of comparable.csv as dicts. Unpublished numbers are None, other blanks are "".

    Filter on any column, by one value or several:
        load(ticker=["BHP", "RIO"], metric="revenue", fiscal_year=2025)
    A column or value that isn't in the data raises ValueError, so a typo can't look like missing data.
    """
    return _filtered("comparable.csv", filters)


def load_services(**filters):
    """The same as load(), for the mining contractors in services.csv, like NRW (NWH).

        load_services(ticker="NWH", metric="work_in_hand", fiscal_year=2026)
    They sell no metal, so there is no commodity or asset column. Money in std_value is in millions.
    """
    return _filtered("services.csv", filters)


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


def _texts(name, ticker):  # a company's short texts from a file with one line per company per field. Used by about and lending_terms
    found = {}  # an empty box for this company's fields
    for row in _read(name):
        if row["ticker"] == ticker:
            found[row["field"]] = row["text"]  # like found["headquarters"] = "Melbourne, Australia"
    if not found:  # a typo like "BPH", or a company that hasn't been written up yet
        raise ValueError(f"nothing for {ticker!r} in {name}")
    return found


def about(ticker):
    """A company's short description, e.g. about("BHP")["headquarters"]. "" if the filing doesn't say.

    You only get the text. Whether it is stated or inferred, and its source, are in about.csv.
    """
    return _texts("about.csv", ticker)


def lending_terms(ticker):
    """What its lenders ask for, e.g. lending_terms("CIA")["security"]. "" if the filing doesn't say.

    You only get the text. Its source, and what it leaves out, are in lending_terms.csv.
    """
    return _texts("lending_terms.csv", ticker)


def covenant_limits(ticker):
    """The limits its lenders set, one dict per limit, e.g. covenant_limits("NEM")[0]["limit"]. [] if no number is published.

    A limit can change over time, so check applies_from. limit is None if it changes and the filing doesn't make clear to what.
    """
    about(ticker)  # stops here with an error if the ticker is wrong, so a typo can't look like "not published"
    found = []
    for row in _read("covenant_limits.csv"):
        if row["ticker"] == ticker:
            if row["limit"]:
                row["limit"] = float(row["limit"])  # text to a number, like "0.625" to 0.625
            else:
                row["limit"] = None  # not published, which isn't the same as 0
            found.append(row)
    return found


def customer_locations(ticker):
    """Revenue by customer location for the newest year, one dict per location. [] if it isn't published."""
    about(ticker)  # stops here with an error if the ticker is wrong, so a typo can't look like "not published"
    found = []
    for row in _read("customer_locations.csv"):
        if row["ticker"] == ticker:
            row["fiscal_year"] = int(row["fiscal_year"])  # text to numbers, like "34206" to 34206.0
            row["value"] = float(row["value"])
            found.append(row)
    return found


def mines(ticker):
    """A company's main mines, one dict per mine, e.g. mines("BHP")[0]["mine"]. For a map: latitude and longitude."""
    about(ticker)  # stops here with an error if the ticker is wrong
    found = []
    for row in _read("mines.csv"):
        if row["ticker"] == ticker:
            for column in ("share", "latitude", "longitude"):
                if row[column]:
                    row[column] = float(row[column])  # text to numbers, like "-24.27" to -24.27
                else:
                    row[column] = None  # not found, which isn't the same as 0
            found.append(row)
    return found


def markets():
    """The world market for 7 metals, one dict per metal, biggest first, e.g. markets()[0]["commodity"].

    value is a year of world output x one month's average price, in USD billion. None if either isn't published.
    The figures are from USGS and the World Bank, not company filings.
    """
    rows = _read("markets.csv")
    for row in rows:
        row["year"] = int(row["year"])
        for column in ("output", "price"):
            if row[column]:
                row[column] = float(row[column])  # text to a number, like "90.6" to 90.6
            else:
                row[column] = None  # not found, which isn't the same as 0
        if row["output"] is None or row["price"] is None:
            row["value"] = None
        else:
            amount = row["output"] * OUTPUT_UNITS[row["output_unit"]]  # in ounces or tonnes: 2600 Mt is 2,600,000,000 t
            row["value"] = amount * row["price"] / 1e9  # 2,600,000,000 t x 90.6 USD = 235.56 billion
    rows.sort(key=lambda row: row["value"] or 0, reverse=True)  # biggest first; a None counts as 0, so it goes last
    return rows
