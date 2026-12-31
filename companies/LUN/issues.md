# Issues: LUN

- **Mixed basis in the five-year series.** SCHEMA.md asks for the latest version of restated figures. Lundin restated 2022 once and 2023 twice as mines were sold, but never 2021. Revenue, EBITDA, operating cash flow and capex are therefore on three bases. The notes give the first-reported figures.
- **Interest paid for 2022 and 2023 is on an older basis** than the other financial figures for those years, because only the later cash flow statements restate it.
- **Revenue share for 2023 and 2024 mixes bases.** Zinc (2023) and nickel (2024) come from earlier reports than copper and gold, so the shares do not add up.
- **`commodity_revenue` is left out for 2022 and 2023.** Sales by metal for those years cover more mines than the restated group revenue, so they would add up to more than 100%. Zinc and nickel are included for 2021 only: they are not published for the continuing mines in 2024 or 2025.
- **Zinc and nickel stop.** Once the mines became discontinued operations, revenue share and realised price were no longer published. Those rows are blank.
- **No consolidated copper cash cost before 2024.** Mine rows are given instead. The 2024 and 2025 figures leave out Neves-Corvo and Eagle.
- **2021 reserves are dated 30 June 2021**, not year-end, and are flagged `stale`. There is no 31 December 2021 statement.
- **Reserve totals differ in scope.** 2024 copper excludes 491 kt at two mines then held for sale, while 2024 zinc includes them. 2022 to 2024 include undeveloped projects.
- **2021 copper, 2021 gold and 2022 gold reserves are sums** of the mine lines. The company published only its attributable totals for those.
- **Units change.** Gold production is in thousand ounces to 2023 and in ounces from 2024. Interest paid is in thousands to 2023 and in millions from 2024.
- **Unit cost is per pound sold**, not produced.
- **Debt for 2022 and 2023 covers more mines than EBITDA.** The debt, leases and cash of the mines sold later were never shown separately for those years, so they are included. EBITDA leaves those mines out.
- **The debt limits are not published.** The 2025 report (p55) says the bank facility has financial tests but does not name them.

## Mines left out of the map

`mining_data/mines.csv` has every mine the company still owns that is producing.

- **Sold, so left out:** Eagle (United States, sold in January 2026), Neves-Corvo (Portugal) and Zinkgruvan (Sweden).
