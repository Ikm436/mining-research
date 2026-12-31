# mining-research

Compares 25 listed mining companies over their last 5 reported financial years, using figures taken from their own filings. Every number has a link and a PDF page. Anything not published is left blank, never estimated.

## Companies

| Folder | Company | Folder | Company |
|---|---|---|---|
| 29M | 29Metals | LUN | Lundin Mining |
| ABX | Barrick Mining | MIN | Mineral Resources |
| AEM | Agnico Eagle Mines | MMI | Metro Mining |
| AIS | Aeris | NEM | Newmont |
| ANTO | Antofagasta | NIC | Nickel Industries |
| BHP | BHP | NST | Northern Star Resources |
| CIA | Champion Iron | RIO | Rio Tinto |
| EVN | Evolution Mining | RMS | Ramelius |
| FCX | Freeport-McMoRan | S32 | South32 |
| FM | First Quantum Minerals | SCCO | Southern Copper |
| FMG | Fortescue | SFR | Sandfire Resources |
| GMD | Genesis | VALE | Vale |
| KIO | Kumba Iron Ore |  |  |

### Mining contractors

These dig, build or rent equipment for miners. They sell no metal, so they are kept apart from the miners, in `services/<ticker>/`.

| Folder | Company |
|---|---|
| NWH | NRW Holdings |
| PRN | Perenti |
| MAH | Macmahon |
| EHL | Emeco |

## What each company folder holds

In `companies/<ticker>/`:

- `profile.md`: what it mines, where, what it sells, main risks and how it defines unit cost.
- `data.csv`: one row per number, in the currency and units reported. `SCHEMA.md` defines the columns and metrics.
- `issues.md`: what is missing, what doesn't fit the schema and judgement calls.
- `pdfs/`: the downloaded filings. Git ignores these, so they are not in the repository.

The contractors' folders hold the same files, with fewer columns and other metrics. See the end of `SCHEMA.md`.

## How the data is captured

No script reads the PDFs. Each number is found in a filing and entered in `data.csv`, one company at a time. The scripts then check it and calculate from it.

1. **Get the filings.** Download the company's own annual reports, results, production reports and reserve statements for the last 5 reported years into `pdfs/`. Some company websites block automated downloads, so those files are downloaded by hand.
2. **Find each number.** `SCHEMA.md` lists the metrics needed and what each one means.
3. **Enter it as one row in `data.csv`**, in the currency and units reported, with the link to the filing and its PDF page. For example, BHP's 2025 depreciation:

   | metric | value | unit | currency | page |
   |---|---|---|---|---|
   | depreciation | 5540 | million | USD | 78 |

4. **Explain anything unusual in `notes`.** If a number isn't published, leave `value` blank and say why. If the company later restated it, use the latest version and set `flag` to `restated`.
5. **Write up the company.** `profile.md` covers the business and how it defines unit cost. `issues.md` lists gaps and judgement calls.
6. **Check it.** `validate.py` looks for missing years, missing sources, duplicates, badly formatted values and commodity sales that add up to more than total revenue. It can't tell whether a number matches the filing, so check that against the cited page.
7. **Build the finished file.** `compare.py` puts every company on common units, runs the formulas and saves `mining_data/comparable.csv`.

Company descriptions, lending terms and mines are entered by hand in `mining_data/about.csv`, `mining_data/customer_locations.csv`, `mining_data/lending_terms.csv`, `mining_data/covenant_limits.csv` and `mining_data/mines.csv`. World output and prices for 7 metals are in `mining_data/markets.csv`, from USGS and the World Bank, because company filings don't give them. `validate.py` checks all of these every time it runs.

To correct a number, change it in the company's `data.csv` and repeat steps 6 and 7. Never edit `comparable.csv`, because `compare.py` overwrites it.

## Using the data in another project

Install it from GitHub. It needs Python 3.9 or later and nothing else:

```
python3 -m pip install git+https://github.com/Ikm436/mining-research.git
```

```python
from mining_data import about, covenant_limits, customer_locations, formulas, get, lending_terms, load, load_services, markets, mines

get("BHP", "ebit", 2025)  # one number for one company

rows = load(ticker=["BHP", "RIO"], metric="ebit", fiscal_year=2025)
rows[0]["std_value"], rows[0]["std_unit"], rows[0]["ratio_warning"]

formulas.ebit(ebitda=1000, depreciation=400)  # the same formula on your own numbers

about("BHP")["headquarters"]  # "Melbourne, Australia"
customer_locations("BHP")  # revenue by customer country, one dict per location
lending_terms("CIA")["security"]  # "Bank loans secured on Bloom Lake's owner; notes unsecured"
covenant_limits("NEM")[0]["limit"]  # 0.625, one dict per limit, with its unit
mines("BHP")[0]["latitude"]  # -24.27, one dict per mine
markets()[0]["value"]  # world output x price in USD billion, one dict per metal, biggest first
load_services(ticker="NWH", metric="work_in_hand")  # NRW's contracts still to do, one dict per year
```

- `get()` returns only the number (`std_value`). Use `load()` when you also need its currency, notes or warning, or many figures at once: each call reads the whole file.
- `load()` returns every row as a dict. Filter on any column, by one value or a list.
- `value` and `unit` are as reported. `std_value` and `std_unit` are on common units; calculated rows have only these.
- A number that isn't published is `None`, not 0. If `value` is there but `std_value` is `None`, `std_note` says why.
- `about()` gives a short text for each of `customers`, `revenue_model`, `headquarters`, `markets` and `leadership`. Whether each is stated or inferred, and its page, are in `mining_data/about.csv`. A text is `""` if the filing doesn't say. Leaders are as of the filing date in `as_of`, so check older ones.
- `customer_locations()` covers the newest year only. It returns an empty list if the company doesn't publish it: Aeris, Agnico, Barrick, Champion, Evolution, Genesis, Northern Star, Ramelius and Sandfire.
- `lending_terms()` gives a short text for each of `covenants`, `security`, `hedging` and `refinancing`, for the newest year. Details and pages are in `mining_data/lending_terms.csv`.
- `covenant_limits()` gives the limits lenders set, as numbers. `unit` is `ratio`, or money such as `USD million`. The `notes` say how the company defines the measure, if it's published, because the same ratio can be worked out differently. It returns an empty list for the 15 companies that don't publish a number. For the limit on a given date, take the row for that `measure` with the latest `applies_from` up to that date, and treat a blank `applies_from` as the oldest. Two loans can each have a row for the same measure, so check `applies_to`. `limit` is `None` if it changes and the filing doesn't make clear to what: First Quantum's from October 2026 to June 2027, and Champion's from April to June 2027.
- `mines()` gives each company's main mines, up to 8, with `share`, `latitude` and `longitude` as numbers. They are for a map, not a full list: mines left out are in each company's `issues.md`. Ownership and status are as of the filing in `source_url`.
- `markets()` gives world output, price and `value` for gold, copper, iron ore, aluminium, nickel, zinc and silver. `value` is a year of output x one month's average price, so use it for the rough size of each market. These figures are from USGS and the World Bank, not company filings.
- `load_services()` works like `load()`, for the mining contractors. Work in hand isn't fully comparable: some companies count repeat business or optional extensions. The `notes` say what each one counts.
- For pandas: `pd.DataFrame(load())`.
- Read [Before you compare companies](#before-you-compare-companies) first.

### Formulas

All are in `mining_data/formulas.py`. These are already worked out, so load them like any other metric:

| Metric | Formula |
|---|---|
| ebit | EBITDA - depreciation and amortisation (both are in the `depreciation` metric) |
| free_cash_flow | operating cash flow - capex |
| net_debt_calculated | total debt + lease liabilities - cash |
| ebitda_margin, ebit_margin, net_profit_margin, free_cash_flow_margin | each / revenue, % |
| cash_conversion | operating cash flow / EBITDA, % |
| net_debt_to_ebitda | net debt / EBITDA |
| net_debt_calculated_to_ebitda | net_debt_calculated / EBITDA. Better for comparing companies |
| ebitda_to_interest_paid, ebit_to_interest_paid | each / interest paid |
| capex_to_operating_cash_flow | capex / operating cash flow |
| revenue_share_calculated | commodity_revenue / revenue, %, for each commodity |
| unit_margin | realised price - unit cost, per lb, oz or tonne |
| unit_margin_percent | unit margin / realised price, % |

`growth(current, previous)` and `reserves_to_production_ratio(reserves, production)` are functions only. Whether they are fair depends on the notes of the two rows: a mine may have been sold between the years, and reserves are often at 100% while production is the company's share.

`net_debt` is the figure a company published itself, and is sometimes blank. `net_debt_calculated` is worked out the same way for every company, so the two can differ. `net_debt_to_ebitda` uses the company's own `net_debt`. If a company doesn't publish its leases, `net_debt_calculated` is worked out without them and `ratio_warning` says so.

`revenue_share` is the % a company published itself, and is often blank. `revenue_share_calculated` is worked out from its sales in money (`commodity_revenue`), so it covers more companies and years. South32 has none, and BHP, Evolution, Freeport, Lundin and Rio Tinto have gaps: see their `issues.md`. Sandfire has none either, because it publishes its sales by metal only as percentages. The commodities rarely reach 100%, because small by-products, freight and services aren't listed.

EBIT follows each company's headline EBITDA, so it is usually underlying, before impairments. It can differ from the EBIT a company publishes.

After the data changes, run `compare.py`, commit and push. Then run the install again with `--force-reinstall` in the other project.

## Running the scripts

Run these from the top folder. They need Python 3 and nothing else.

```
python3 scripts/validate.py          # check every company against SCHEMA.md
python3 scripts/validate.py BHP RIO  # check only these
python3 scripts/compare.py           # rebuild mining_data/comparable.csv
python3 scripts/validate_services.py  # check the mining contractors
python3 scripts/combine_services.py  # rebuild mining_data/services.csv
python3 scripts/test_validate.py     # tests
python3 scripts/test_compare.py
python3 scripts/test_load.py
python3 scripts/test_services.py
```

`compare.py` puts all the companies in `mining_data/comparable.csv` on common units and adds the formulas. It leaves out any company that fails validation. It never converts currencies.

## Before you compare companies

**The same unit doesn't mean the same measure.** Check these columns in `comparable.csv` first:

- `cost_basis`: which cost measure it is (such as C1 or AISC), and whether by-product credits are taken off. Only compare costs with the same basis.
- `basis`: whether tonnes are wet or dry, whether metal is contained, payable, recovered, poured or recoverable, and whether net debt includes leases.
- `ratio_warning`: why a calculated row's inputs may not match, for example when EBITDA includes a joint venture that revenue leaves out.

These columns are worked out from the wording in the notes, so a blank warning doesn't prove a ratio is safe. Also check `currency`, `flag` and `notes`, and the company's `issues.md`. Year-ends differ too: see `period_end`.
