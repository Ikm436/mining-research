# data.csv schema

One row per number, in `companies/<ticker>/data.csv`.

## Columns

| Column | Meaning |
|---|---|
| ticker | Same as the folder name, e.g. `SFR` |
| commodity | `group` for financial metrics; otherwise the metal, lower case, e.g. `copper` |
| asset | `group` for company totals; otherwise the mine name, e.g. `MATSA`. If a mine reports a figure only by ore type, add the type: `MATSA (polymetallic ore)` |
| fiscal_year | Year in which the financial year ends, e.g. `2026` |
| period_end | Last day of that financial year, `YYYY-MM-DD` |
| metric | One of the names below |
| value | Plain number: no commas, symbols or brackets. Blank if not published; `0` only if the company reports nil |
| unit | As reported, e.g. `thousand`, `t contained`, `per lb payable copper` |
| currency | ISO code as reported, for money amounts. Blank for physical quantities |
| source_url | Direct link to the filing |
| page | Page of the PDF file, counting the first page as 1 (not the printed page number). Ranges as `22-23` |
| flag | Blank, or one of the flags below |
| notes | Definition differences, restatements, scope, and why a value is blank |

## Which rows are needed

- **Group rows** for 5 consecutive years, blank where not published: all 8 financial metrics, and the operating metrics for each commodity listed, except `commodity_revenue`.
- **Debt metrics are optional**, but a company that has any needs all 7 for all 5 years. If one isn't published, add a blank row and say why.
- **`commodity_revenue` is optional.** Add it for every year the filings give a commodity's sales in money. In any year, a company's commodities can't add up to more than 100% of its `revenue`. If they do because the two are on different bases, leave that year out and explain it in `issues.md`.
- **Main commodities** need `unit_cost`; by-products don't. A commodity is main if it has a unit cost of its own, or is the biggest by revenue. The validator treats any commodity with group `unit_cost` rows as main, so add them for every main commodity.
- **Small commodities** are left out if under 5% of revenue in all 5 years. If a year's share isn't published, leave the commodity out only if the filing still shows it was under 5%. Exception: keep a small commodity if the company is a major producer of it, and put "KEEP: major producer" in the notes of its group `revenue_share` rows.
- **Mine rows** are optional. But if a main commodity's group `grade` or `unit_cost` is blank, add mine rows for that year, or write "no mine figures published" in the group row's notes.
- **Mine rows can't always be added up.** Some are at 100% of the mine and some at the company's share, so say which in `notes`. Also say if the mine was bought, sold or part-owned that year.

## Flags

A row takes one flag. If two apply, use the first in this list and explain the other in `notes`.

| Flag | Meaning |
|---|---|
| restated | The company later changed the figure or its basis; the value is the latest version |
| stale | Includes an estimate known to be out of date at year-end, e.g. reserves since mined out |
| partial_year | Covers, or includes, a mine owned for only part of the year |

## What counts as a published number

- Allowed: adding lines published in the same filing (e.g. two cash flow lines, or reserves by deposit). Show the parts in `notes`, or as mine rows.
- Not allowed: averaging or weighting across mines, reading values off a chart by eye, backing a number out of other numbers, converting units or currency.
- If a figure is published only mine by mine and can't simply be added (grades, unit costs, prices), leave the group row blank and put the mine figures in mine rows, not in `notes`.

## Financial metrics (commodity and asset = `group`)

| Metric | Definition |
|---|---|
| revenue | Statutory sales revenue from the income statement |
| ebitda | The company's headline EBITDA. Usually non-IFRS: say in `notes` if it is underlying/adjusted, and give the statutory-basis figure if published |
| depreciation | Depreciation and amortisation charged in the year, without impairments. Positive. Take it from the company's EBITDA reconciliation if there is one, so that `ebitda` less `depreciation` is EBIT. If EBITDA includes equity accounted businesses and this figure already allows for them, start `notes` with "SAME SCOPE AS EBITDA" |
| operating_cash_flow | Net cash from operating activities, from the cash flow statement |
| capex | Cash paid for property, plant and equipment plus mine properties/development, from the cash flow statement. Positive. Excludes acquisitions and exploration. Give the company's own headline capex in `notes` |
| net_debt | The company's reported net debt at year-end. Positive = net debt, negative = net cash. Say whether leases are included |
| interest_paid | Interest and finance costs paid, from the cash flow statement. Positive |
| net_profit | Statutory profit after tax, including non-controlling interests. Losses negative. Give the owners' share in `notes` |

## Debt metrics (commodity and asset = `group`)

Optional. All are balances at year-end, and positive.

| Metric | Definition |
|---|---|
| total_debt | Loans, bonds and other borrowings on the balance sheet, current + non-current, without leases. Give the face value in `notes` if it differs. If leases can't be taken out, say so |
| lease_liabilities | Current + non-current. The current part is sometimes inside another line, such as accounts payable, so check the lease note |
| cash | Cash and cash equivalents, from the balance sheet. Say in `notes` if it includes deposits or restricted cash, and give any short-term investments or restricted cash shown on other lines |
| debt_due_1y | Debt due within a year, without leases. Use a table without interest if there is one. `notes` must start with `INCLUDES INTEREST` or `PRINCIPAL ONLY` |
| debt_due_1_to_5y | The same, due after 1 year and within 5. Add the periods up if the filing splits them |
| debt_due_after_5y | The same, due after 5 years |
| undrawn_facilities | Loans agreed with lenders but not yet drawn. Say in `notes` if any can no longer be drawn, or if letters of credit have been taken off |

`net_debt` stays the company's own figure. `compare.py` adds `net_debt_calculated` = `total_debt` + `lease_liabilities` - `cash`, so the two can differ. If leases aren't published, leave `lease_liabilities` blank: the sum is then done without them, and `ratio_warning` says so.

## Operating metrics (by commodity)

| Metric | Definition |
|---|---|
| production | Metal produced in the year. State contained or payable in `unit`; prefer contained |
| grade | Average grade of ore processed (head grade), not ore mined or reserve grade |
| unit_cost | The company's headline unit cost for that metal, on its own definition. Give the measure (C1, AISC...), whether it is net of by-product credits, and the credit in `notes`. Not needed for by-products |
| realised_price | Average price achieved on metal sold. Say in `notes` whether hedging is included |
| reserves | Metal contained in total Ore Reserves (proved + probable) in that year's annual statement, as stated: no roll-forward to year-end. Give the statement dates and ownership basis (100% or attributable) in `notes` |
| revenue_share | The commodity's share of revenue, in %, as published. State the basis in `notes`. Leave it blank if no % is published, even if `commodity_revenue` is filled in |
| commodity_revenue | Optional. Sales of the commodity in money, as published, for asset `group` only. Sales to outside customers, on the same basis as `revenue`. Say in `notes` if charges, by-products or price adjustments are treated differently |

# Company descriptions, lending terms and mines

Five files in `mining_data/`, each covering all companies. They come from company filings only, like `data.csv`, except for the coordinates in `mines.csv`.

## about.csv: one row per company per field

| Column | Meaning |
|---|---|
| ticker | Same as the folder name |
| field | One of the fields below. A company needs all 5 |
| text | A short phrase: no full stop, under 60 characters where possible, capitals on the first word and names only. Blank if the filing doesn't say |
| basis | `stated` if the filing says it, `inferred` if it only follows from what the filing says. Blank if `text` is blank |
| as_of | Date of the filing, `YYYY-MM-DD` |
| source_url | Direct link to the filing |
| page | PDF page. Separate several with a semicolon: `4; 12` |
| notes | Needed if the text is inferred or blank |

| Field | What it holds |
|---|---|
| customers | Types of buyer, not company names, biggest first |
| revenue_model | What is sold, then how it is priced |
| headquarters | City, country |
| markets | The top three named countries by revenue, biggest first. Groups such as "Rest of Asia" are skipped. If only regions are published, the top three regions |
| leadership | "Name, CEO; Name, Chair", with the real title if it differs. Check for a later announcement |

## lending_terms.csv: one row per company per field

Set up like `about.csv`, with the same columns and rules. Newest year only. A company needs all 4 fields.

| Field | What it holds |
|---|---|
| covenants | The financial limits lenders set, such as a maximum debt to EBITDA, and whether they were met |
| security | Whether the debt is secured, and on what |
| hedging | What it has fixed in advance: metal prices, currencies or interest rates |
| refinancing | What was refinanced lately, or falls due next. Include changes after year-end, and say in `notes` that they are |

## covenant_limits.csv: one row per limit

The numbers behind `covenants` in `lending_terms.csv`. A limit that changes over time gets one row per step, and so does one that was waived for some tests and then applies again. A company that publishes no number has no rows.

| Column | Meaning |
|---|---|
| ticker | Same as the folder name |
| measure | What is limited, such as `net debt to EBITDA`. Use the same words for the same ratio in every company. If the filing doesn't define its ratio, use the filing's name |
| limit | A plain number. `4.75` means 4.75 times. A percentage is written as a ratio: 62.50% is `0.625`. Blank if the limit changes and the filing doesn't make clear to what |
| unit | `ratio`, or a currency and its size for an amount of money, such as `USD million` |
| direction | `max` if the measure must not go above it, `min` if it must not go below. Say in `notes` if it can't be equal to it either |
| applies_from | The date it starts, `YYYY-MM-DD`, or `YYYY-MM` if the day isn't published. If only the loan's signing date is published, use that and say so. Blank if no date is published |
| applies_to | The loan or bonds it covers |
| status | `met`, `waived` or `not stated`, at the latest test in the filings. A company's forecast that it will comply is `not stated` |
| source_url, page | As in `about.csv` |
| notes | How the company defines the measure, if it's published. When it was tested, and anything unusual. Needed if `limit` is blank. Say if the limit no longer applies |

## customer_locations.csv: one row per location

Revenue by location of customer, for the newest year only, with every location the filing lists. Columns: ticker, fiscal_year, location, value, unit, currency, source_url, page.

- The locations must add up to the company's `revenue` for that year. If they don't, explain why in the notes of its `markets` row, after "GAP TO REVENUE:".
- If a filing doesn't publish this, add no rows and say so in the company's `issues.md`.
- `location` is worded as in the filing, except that the US and UK are always "United States" and "United Kingdom". "Greater China" stays as filed.
- A location the filing lists with no sales is kept as 0. `markets` skips it.
- Some companies go by where the customer is, others by where the product is sent. The notes of the `markets` row say which.
- A new group of countries, such as "Rest of Europe", must be added to `REGIONS` in `validate.py`, so that `markets` skips it.
- If only tonnes or percentages are published, don't turn them into money. Add no rows, but use them for `markets` and say so in its notes.

## mines.csv: one row per mine

The main mines each company owns, for a map. Every company needs 1 to 8.

| Column | Meaning |
|---|---|
| ticker | Same as the folder name |
| mine | A short name people would recognise, under 30 characters |
| region | State or area, such as `Pilbara`. Blank if there isn't a useful one |
| country | Full name, with "United States" and "United Kingdom" |
| commodity | The main one it digs up, named as in `data.csv`. If it digs up several, the one worth the most |
| share | The company's ownership, in %, as a plain number such as `57.5` |
| latitude, longitude | Decimal degrees, 2 decimal places. South and west are negative. Both blank if not found |
| coordinate_source | Link to where the coordinates come from |
| source_url | The filing that gives the ownership and status |
| page | PDF page. Separate several with a semicolon |
| notes | Anything unusual, the name to look up in the coordinate source, and why coordinates are blank |

**Which mines**

- Only mines the company still owns that are producing. Leave out projects, and anything sold, closed or suspended. Smelters, refineries and ports aren't mines.
- Rank them by the rough value of the company's share of their output, because tonnes of different metals can't be compared. If mines are within about 10% of each other for the last place, choose the one in a country not already on the list. Explain it in `issues.md`.
- List any producing mines left out in the company's `issues.md`.
- If a filing groups mines, such as "U.S. copper mines", list the biggest ones separately. If it reports only the group, use one row, placed at its largest mine, and say so in `notes`.
- Order: the company's biggest commodity first, then the biggest mine first.

**Coordinates**

- Use a company filing or technical report if it gives them, then a government source, then another public source such as OpenStreetMap. Never estimate them or fill them in from memory.
- Some links open only a dataset's main page, such as those of the US Geological Survey (USGS) and the US mine register (MSHA). Put the record name in `notes`, so someone can find it.
- `validate.py` can't tell whether a point is in the right country. Check new ones on a map: a missing minus sign puts a mine on the wrong side of the world.

# World markets: markets.csv

One row per metal: gold, copper, iron ore, aluminium, nickel, zinc and silver. This file uses the US Geological Survey (USGS) and the World Bank, because company filings don't give these figures.

| Column | Meaning |
|---|---|
| commodity | Named as in `data.csv` |
| year | The year of the output, such as `2025` |
| output | World mine production, from USGS Mineral Commodity Summaries. Aluminium is smelter production. Iron ore is usable ore, not the iron in it |
| output_unit | The same as `production` in `comparable.csv`: `koz` for gold, `Moz` for silver, `Mt` for iron ore, `kt` for the rest |
| price | Average for one full month, from the World Bank commodity price data (the Pink Sheet). In USD, as published: iron ore's is per dry tonne |
| price_unit | `USD per oz` for gold and silver, `USD per t` for the rest. Company prices in `comparable.csv` are per lb for copper, nickel and zinc |
| price_month | The month of the price, `YYYY-MM`. The same for every metal, and the newest full month when the file was updated |
| output_source_url, output_page | The USGS chapter for that metal, and its PDF page |
| price_source_url | The World Bank price sheet. Its page is in `notes` |
| notes | The figure as USGS gives it and how it was converted, what the price is for, and why a number is blank |

- USGS marks the newest year as an estimate and rounds the world total. That is a published number, so it can be used, but don't add estimates of our own.
- `value` isn't in the file. `markets()` works it out: output x price, in USD billion. It mixes a year of output with one month's price, so it shows the rough size of each market, not what was sold that year.
- To update: take every price from the newest price sheet at once, so the months still match.

# Mining contractors: services/<ticker>/

Companies that dig, build or rent equipment for miners. They sell no metal, so they have their own folder and don't go in `comparable.csv`. Each folder has the same files as a miner's: `data.csv`, `profile.md`, `issues.md` and `pdfs/`.

`data.csv` has the same columns as a miner's, without `commodity` and `asset`. The rules on sources, blanks, flags and published numbers are the same too. `partial_year` also covers a business owned for only part of the year.

A company needs all 11 metrics for 5 consecutive years. If one isn't published, leave `value` blank and say why.

| Metric | Definition |
|---|---|
| revenue | Statutory group revenue from the income statement |
| ebitda | The company's headline EBITDA. Say in `notes` what it calls it, such as underlying or operating |
| capex | Cash paid for property, plant and equipment, before sale proceeds, from the cash flow statement. Positive. Give the sale proceeds in `notes`. Equipment paid for by a lender or through a lease isn't in it |
| interest_paid | From the cash flow statement. Positive |
| net_debt | The company's own figure. Positive = net debt. **It must cover the same businesses as `ebitda`**: if EBITDA includes a business being sold, so must this. Put the other figure in `notes`, and say if leases are included |
| total_debt | Loans, notes and equipment finance, current + non-current, without leases |
| lease_liabilities | Current + non-current |
| cash | Cash and cash equivalents, from the balance sheet |
| work_in_hand | Contracts won but not done yet, also called the order book. Use the headline figure. Say in `notes` what it counts, and give the audited figure (remaining performance obligations) after "AUDITED:" if there is one |
| biggest_customer_share | The biggest customer's share of revenue, in %. If only its dollars are published, divide by `revenue` from the same filing and say "Calculated" in `notes` |
| major_customers_share | All customers above 10% of revenue added together, in %. Use the audited accounts, even if a highlights page differs, and give the other figure in `notes`. The same rule on dollars. `0` if the company says there were none |

If a business is being sold, `total_debt`, `lease_liabilities` and `cash` must cover the same businesses as `ebitda` too. Add its part from the note on businesses held for sale, and show both parts in `notes`.

`combine_services.py` puts every contractor in `mining_data/services.csv`. It adds `std_value` and `std_unit`, with money in millions, and works out `net_debt_calculated` = `total_debt` + `lease_liabilities` - `cash`.
