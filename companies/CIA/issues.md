# Issues: where Champion Iron doesn't fit the schema

- **Net debt is not published.** The value is blank. `net_debt_calculated` works it out from the debt, leases and cash in the filings.
- **Part of the leases is easy to miss.** The balance sheet's lease line leaves out the part due within a year, which is inside accounts payable. `lease_liabilities` has both, from the lease note.
- **Debt due dates include future interest.** No table without interest is published, so the three periods add up to more than `total_debt`.
- **The bank loan limits come from the credit agreement of 1 April 2026** (PDF p106). They aren't blacked out. These parts are: the bank loan's repayment amounts (p168), the cap on deal costs added back to EBITDA (p23), and how the end date of the liquidity limit is set (p22).
- **One quarter's limit is unclear.** Net debt to EBITDA can go up to 4.00 for four quarters after Champion owned all of Rana Gruber, on 17 April 2026. The wording doesn't make clear if the June 2027 quarter is included, so that row is blank.
- **No test under the new agreement is published yet.** All covenants were met at 31 March 2026, but under the older agreement.
- **Not found:** limits for the FTQ and Caterpillar loans, and the notes indenture of 2 July 2025. The 2026 annual report (PDF p164) says the notes have no financial covenants to keep to.
- **The debt changed just after the March 2026 year-end.** A new loan of 150 million USD helped to buy Rana Gruber in April 2026. It isn't in `total_debt`.
- **Production is concentrate tonnes, not contained iron.** Contained iron is not published.
- **Reserves are ore tonnes, not contained iron.** From March 2024 the total is my sum of Bloom Lake and Kami, both shown in `notes`. Kami is not yet built.
- **Revenue share is blank.** The company sells one product but doesn't publish a percentage.
- **Capex leaves out advance payments** for rail and port capacity, which are a separate cash flow line. They are in `notes`.
- **Rana Gruber is not included.** It was bought after the March 2026 year-end.
- **No revenue by customer location is published.** The filings only list places it has delivered to, with no amounts or order. `customer_locations.csv` has no rows and `markets` in `about.csv` is blank.

## Mines left out of the map

`mining_data/mines.csv` has every mine that is producing. None were left out. Kami is still a project.

- **Rana Gruber is on the map but not in `data.csv`.** Champion took full ownership on 17 April 2026, after the March 2026 year-end.
- **Rana Gruber's point is less certain.** The filing only says it is based in Mo i Rana. The Norwegian mining authority places its pits at Ørtfjellet, and OpenStreetMap shows unnamed quarries there.
