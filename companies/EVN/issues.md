# Evolution Mining: things that don't fit cleanly

1. **Capex, FY2022 and FY2026 include exploration.** `SCHEMA.md` says to exclude it, but those cash flow statements have no separate line, and backing the number out is not allowed. The published totals are used and the notes start with "INCLUDES EXPLORATION". For scale, exploration was 28,224 thousand in FY2023 and 40,028 thousand in FY2025.
2. **FY2023 underlying EBITDA is published twice, with different values.** The FY2024 annual report shows 898,641 in note 1(c) (PDF p177) and 903,794 in the results table (PDF p136). The accounts note is used.
3. **AISC changes scope.** FY2025 (restated) and FY2026 leave out Mt Rawdon; earlier years include every mine. Gold production includes Mt Rawdon in all years.
4. **The June 2022 quarterly was blocked for download,** so the FY2022 by-product credit per ounce is not recorded.
5. **The FY2023 by-product credit (931 per oz)** in the notes comes from a copy of the company's June 2023 quarterly on minedocs.com. No `value` uses that copy.
6. **Six filings are linked through yourir.info,** the service behind Evolution's own investor page: the FY2022, FY2023 and FY2024 annual reports and the June 2024, 2025 and 2026 quarterlies. That site does not allow automated downloads, so the files were downloaded by hand and the links were not tested.
7. **`commodity_revenue` is left out for FY2023, FY2024 and FY2025.** Evolution publishes sales by metal before treatment, refining and freight deductions, but group revenue is after them. Gold and copper alone would add up to 101.8%, 101.6% and 100.6% of revenue. The sales, in AUD thousand:

   | Year | Gold | Copper | Source |
   |---|---|---|---|
   | FY2023 | 1,679,669 | 588,121 | AR2023 p116 |
   | FY2024 | 2,325,443 | 942,574 | AR2024 p178 |
   | FY2025 | 3,283,865 | 1,095,533 | AR2025 p73 |

   FY2026 is included because it stays under 100%, but its shares are slightly high for the same reason. FY2022 had no deductions.
8. **No revenue by customer location is published.** Revenue is split by metal and by mine only. `customer_locations.csv` has no rows and `markets` in `about.csv` is blank.

## Gold production by mine

- **The mines add up to the company total,** to within 1 oz. In FY2026 the gap is 67 oz, because Mt Rawdon is published only as 22 koz.
- **When debt falls due: FY2024 is on a newer basis than FY2022 and FY2023.** The FY2025 report revised how the table counts repayments and interest, but only back to FY2024.
- **US dollar notes are at the year-end exchange rate** in `total_debt`. Currency swaps fix the cost in Australian dollars at about 1,329 million, against 1,383 million on the balance sheet at the end of FY2026 (AR2026 p97).

## Mines left out of the map

`mining_data/mines.csv` has every mine that is still being mined.

- **Mt Rawdon, Queensland, is left out.** It stopped mining in FY2025 and is only processing its last stockpiles (AR2026 p13).
