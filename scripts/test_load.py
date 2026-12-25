"""Run: python3 scripts/test_load.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from mining_data import formulas, load

rows = load()
assert len({r["ticker"] for r in rows}) == 18
assert all(isinstance(r["fiscal_year"], int) for r in rows)

[bhp] = load(ticker="BHP", metric="revenue", fiscal_year=2026)
assert (bhp["value"], bhp["std_unit"]) == (58760.0, "USD million")
assert {r["ticker"] for r in load(ticker=["BHP", "RIO"], metric="ebitda")} == {"BHP", "RIO"}
[blank] = load(ticker="BHP", commodity="copper", asset="group", metric="unit_cost", fiscal_year=2026)
assert blank["value"] is None and blank["std_value"] is None  # never 0

[ebit] = load(ticker="S32", metric="ebit", fiscal_year=2026)
assert ebit["std_value"] == formulas.ebit(2462, 745) == 1717  # South32 publishes 1,717 itself
assert round(formulas.growth(110, 100), 9) == 10 and formulas.growth(5, -5) is None
assert formulas.reserve_life(100, 20) == 5 and formulas.reserve_life(100, 0) is None

for typo in ({"ticker": "BPH"}, {"tickers": "BHP"}, {"fiscal_year": "2026"}):
    try:
        load(**typo)
    except ValueError:
        continue
    raise AssertionError(f"{typo} should be refused")
print("all load tests passed")
