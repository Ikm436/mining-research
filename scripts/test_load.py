"""Run: python3 scripts/test_load.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import mining_data
from mining_data import about, covenant_limits, customer_locations, formulas, get, lending_terms, load, load_services, markets, mines

rows = load()
assert len({r["ticker"] for r in rows}) == 25
assert all(isinstance(r["fiscal_year"], int) for r in rows)

[bhp] = load(ticker="BHP", metric="revenue", fiscal_year=2026)
assert (bhp["value"], bhp["std_unit"]) == (58760.0, "USD million")
assert {r["ticker"] for r in load(ticker=["BHP", "RIO"], metric="ebitda")} == {"BHP", "RIO"}
[blank] = load(ticker="BHP", commodity="copper", asset="group", metric="unit_cost", fiscal_year=2026)
assert blank["value"] is None and blank["std_value"] is None  # never 0

[ebit] = load(ticker="S32", metric="ebit", fiscal_year=2026)
assert ebit["std_value"] == formulas.ebit(2462, 745) == 1717  # South32 publishes 1,717 itself
assert round(formulas.growth(110, 100), 9) == 10 and formulas.growth(5, -5) is None
assert formulas.reserves_to_production_ratio(100, 20) == 5 and formulas.reserves_to_production_ratio(100, 0) is None

assert get("S32", "ebit", 2026) == 1717
assert get("ABX", "unit_margin", 2025, commodity="gold") == 3501 - 1637
assert get("SCCO", "revenue_share_calculated", 2025, commodity="copper") == 74.7675  # Southern Copper publishes 74.8
assert get("CIA", "net_debt", 2026) is None  # not published
assert round(get("CIA", "net_debt_calculated", 2026), 3) == round(962.763 + 117.761 - 296.788, 3)  # so it is worked out
keys = [(r["ticker"], r["metric"], r["fiscal_year"], r["commodity"], r["asset"]) for r in rows]
assert len(keys) == len(set(keys))  # get() relies on one row per combination
try:
    get("KIO", "production", 2025, commodity="copper")
except ValueError:
    pass
else:
    raise AssertionError("get() should refuse a combination that isn't there")

assert about("BHP")["headquarters"] == "Melbourne, Australia"
for ticker in {r["ticker"] for r in rows}:
    assert set(about(ticker)) == {"customers", "revenue_model", "headquarters", "markets", "leadership"}, ticker
assert about("CIA")["markets"] == "" and customer_locations("CIA") == []  # Champion doesn't publish where its customers are
places = customer_locations("BHP")
assert (places[0]["location"], places[0]["value"], places[0]["fiscal_year"]) == ("China", 34206.0, 2026)
assert sum(p["value"] for p in places) == get("BHP", "revenue", 2026)
assert set(lending_terms("CIA")) == {"covenants", "security", "hedging", "refinancing"}
falling = [(r["applies_from"], r["limit"]) for r in covenant_limits("FM")]  # First Quantum's limit falls over time
assert falling == [("2025-07-01", 5.0), ("2026-02-10", 4.75), ("2026-10-01", None), ("2027-07-01", 3.5)]  # None: not published
assert [(r["limit"], r["unit"]) for r in covenant_limits("CIA") if r["measure"] == "liquidity"] == [(25.0, "USD million")]
assert covenant_limits("BHP") == []  # no number published
[escondida] = [m for m in mines("BHP") if m["mine"] == "Escondida"]
assert (escondida["share"], escondida["latitude"], escondida["longitude"]) == (57.5, -24.27, -69.07)  # numbers, not text
assert all(1 <= len(mines(ticker)) <= 8 for ticker in {r["ticker"] for r in rows})
real_read = mining_data._read
mining_data._read = lambda name: [row | {"latitude": "", "longitude": ""} for row in real_read(name)]
assert mines("BHP")[0]["latitude"] is None and mines("BHP")[0]["longitude"] is None  # blank is None, never 0
mining_data._read = real_read
metals = markets()
assert len(metals) == 7
assert [m["value"] for m in metals] == sorted((m["value"] for m in metals), reverse=True)  # biggest first
known = {"commodity": "x", "year": "2025"}  # easy sums, one per output unit
mining_data._read = lambda name: [known | {"output": "", "output_unit": "kt", "price": "9"}, known | {"output": "2", "output_unit": "koz", "price": "4000"},
                                  known | {"output": "3", "output_unit": "Moz", "price": "50"}, known | {"output": "4", "output_unit": "kt", "price": "10000"},
                                  known | {"output": "5", "output_unit": "Mt", "price": "100"}]
assert [m["value"] for m in markets()] == [0.5, 0.15, 0.04, 0.008, None]  # USD billion; blank is None and goes last
assert markets()[4]["output"] is None and markets()[4]["price"] == 9.0 and markets()[4]["year"] == 2025
mining_data._read = real_read
for function in (about, covenant_limits, customer_locations, lending_terms, mines):
    try:
        function("BPH")
    except ValueError:
        continue
    raise AssertionError(f"{function.__name__} should refuse a ticker that isn't there")

for typo in ({"ticker": "BPH"}, {"tickers": "BHP"}, {"fiscal_year": "2026"}):
    try:
        load(**typo)
    except ValueError:
        continue
    raise AssertionError(f"{typo} should be refused")

# mining contractors
[nwh] = load_services(ticker="NWH", metric="work_in_hand", fiscal_year=2026)
assert (nwh["value"], nwh["unit"], nwh["std_value"], nwh["std_unit"]) == (7.5, "billion", 7500.0, "AUD million")
[owed] = load_services(ticker="NWH", metric="net_debt_calculated", fiscal_year=2026)
assert owed["std_value"] == 265.828  # the same as NRW's own net debt
[blank] = load_services(ticker="NWH", metric="biggest_customer_share", fiscal_year=2022)
assert blank["value"] is None and blank["notes"]
try:
    load_services(ticker="BHP")  # a miner, so it isn't in services.csv
except ValueError:
    pass
else:
    raise AssertionError("load_services should refuse a miner")
print("all load tests passed")
