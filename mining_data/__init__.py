"""Figures for listed mining companies, taken from their own filings. See README.md for the columns."""
import csv
from pathlib import Path

# Columns to turn from text into numbers, and the type for each
NUMBERS = {"fiscal_year": int, "value": float, "std_value": float}


def load(**filters):
    """Rows of comparable.csv as dicts. Unpublished numbers are None, other blanks are "".

    Filter on any column, by one value or several:
        load(ticker=["BHP", "RIO"], metric="revenue", fiscal_year=2025)
    A column or value that isn't in the data raises ValueError, so a typo can't look like missing data.
    """
    # Open the data file that sits next to this one
    with open(Path(__file__).with_name("comparable.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))  # each line becomes a dict: {column: text}
    # Turn number columns into real numbers; empty cells become None
    for row in rows:
        for column, number in NUMBERS.items():
            row[column] = number(row[column]) if row[column] else None
    found = rows  # start with everything, then narrow down one filter at a time
    for column, wanted in filters.items():
        if column not in rows[0]:  # misspelt column name
            raise ValueError(f"no column {column!r}; columns are {', '.join(rows[0])}")
        # Accept one value or several
        wanted = set(wanted) if isinstance(wanted, (list, tuple, set)) else {wanted}
        # Stop if a value, such as a ticker, is nowhere in the data
        if unknown := wanted - {row[column] for row in rows}:
            raise ValueError(f"no {column} {', '.join(map(repr, unknown))} in the data")
        # Keep only the matching rows
        found = [row for row in found if row[column] in wanted]
    return found
