# Northern Star: things that don't fit cleanly

1. **Revenue share is blank in every year.** No percentage for gold was found in the filings.
2. **FY2026 net cash is rounded.** It was found only as A$0.38 billion, so it is less exact than other years.
3. **Net cash leaves out leases and equipment finance.** Including them, FY2026 is net debt of A$0.49 billion.
4. **No revenue by customer location is published.** Revenue is split by mine only. `customer_locations.csv` has no rows and `markets` in `about.csv` is blank.
5. **The leaders in `about.csv` come from a newer source than the FY2026 report.** The annual meeting addresses of 18 November 2026 confirm the new CEO, from 5 October, and the new Chair, from the end of that meeting. The report had planned the meeting for 27 November.
6. **`net_debt_calculated` is higher than the company's own figure.** It adds equipment finance and leases, and leaves out gold bars waiting to be sold. FY2025 also had 105.1 million in term deposits, which aren't in `cash`.

## Gold production by mine

- **The mines add up to the company total,** to within 2 oz.
- **Two rows cover more than one mine:** Kalgoorlie Operations (Kanowna Belle and South Kalgoorlie), and Thunderbox and Bronzewing. The company doesn't split them.

## Mines left out of the map

`mining_data/mines.csv` has every mine that is producing. None were left out. Hemi is still a project, and the share of Central Tanami was sold in February 2026.

- **The order is partly a judgement.** Northern Star reports Thunderbox with Bronzewing (234 koz) and Kanowna Belle with South Kalgoorlie (155 koz), with no split. Each pair was placed by its total, with the mine that has the plant first. Bronzewing is last because its ore goes to Thunderbox.
