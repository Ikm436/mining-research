# Issues: where 29Metals doesn't fit the schema

- **2021 is a part year.** The audited figures include Capricorn Copper for July to December only. Rows it affects are flagged `partial_year`. The company also publishes unaudited figures with 12 months of both mines, such as revenue of A$709.6M against A$600.8M. They are in notes only.
- **Sales by metal are by concentrate.** The accounts split sales by copper, zinc and lead concentrate, each with gold and silver inside. Quarterly reports split sales by metal, but unaudited and before treatment charges, so they add up to more than `revenue`. That is why gold and silver have no `commodity_revenue`.
- **Copper has two shares.** `revenue_share` is copper metal only (59% in 2025). Copper concentrate divided by revenue is higher (78%), because it holds gold and silver.
- **Lead is left out.** Lead metal was at most 2.2% of sales in any year (2023: A$11.1M of A$506.1M, December 2023 quarterly, PDF p8).
- **Group unit cost is blank for 2021, 2024 and 2025.** For 2021 only an unaudited 12-month figure exists. From 2024 only Golden Grove reports one. See the mine rows.
- **Grades are by mine.** Golden Grove mills copper ore and zinc ore in turn, and its grade is the average of both.
- **No price it achieved is published**, only average market prices.
- **Capricorn Copper's 2021 unit cost was restated** from US$2.44 to US$2.20 per lb. The 2022 report doesn't say why.
- **Silver in 2022** is 1,555 koz in the 2022 results and 1,565 in later summary tables. The two mines add up to 1,555, so that is used.
- **Undrawn loans in 2025 are in US dollars.** The report gives no Australian dollar figure. Other years are in Australian dollars.
- **The debt tables include interest.** No table without it is published.
- **Two loan limits were waived for December 2025 and June 2026**, so `covenant_limits.csv` has two rows for each: one waived, and one from the 31 December 2026 test. That test's result isn't published yet.
- **The bank guarantee facility was due on 29 October 2026.** The half-year 2026 report (27 August 2026, PDF p20) says the company was in talks to renew it. No filing we have says if it was.
- **Newer figures than `data.csv`:** at 30 June 2026, cash was A$187.6M and loans A$165.9M (half-year report, PDF p11). At 30 September 2026, unaudited, cash was A$128M, loans US$110M and net debt A$31M (September 2026 quarterly report, PDF p7).

## Mines on the map

Only Golden Grove is shown. Capricorn Copper is suspended, and Redhill is a project being sold.
