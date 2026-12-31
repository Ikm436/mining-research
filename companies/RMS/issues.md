# Issues: where Ramelius doesn't fit the schema

- **2025 includes Edna May, although the 2026 report took it out.** The 2026 report shows 2025 revenue both ways: 1,203,369 thousand with Edna May and 1,018,201 thousand without. `data.csv` uses the full figure because EBITDA, cash flow, production and unit cost all include it. The other figure is in the notes.
- **EBITDA is "underlying"**, before one-off items. The figure before those adjustments is in the notes for each year except 2025.
- **2025 EBITDA was changed** from 818.6 million to 825.6 million in the 2026 report. One page of that report says 825.9 (AR2026 p109).
- **Net debt includes leases**, by the company's own definition. Most companies here leave them out. It is negative in every year, which means more cash than debt.
- **`total_debt` is 0** because there were no loans. Leases are in `lease_liabilities`.
- **`interest_paid` is mostly fees for the unused bank facility.** Interest on leases is paid with the leases and isn't shown separately.
- **2026 `total_debt` leaves out 135,179 thousand of future royalties** on Dalgaranga, which came with Spartan.
- **2023 operating cash flow was restated**, to count mine clean-up. 2022 wasn't restated, but the difference is only 674 thousand.
- **Production is gold poured into bars, not gold recovered in the mill.** It is the same gold, counted one step later, so it can be compared with companies that report recovered gold. The reports give both. The group's yearly figures differ by up to 1.4%, but over 2022 to 2026 they add up to almost the same: 1,286,500 oz poured and 1,286,394 oz recovered.
- **Production, grade and unit cost are by hub, not by mine**, because ore from several mines goes through each mill.
- **Reserves are rounded** to two digits by the company.
- **Loan limits aren't published**, and the filings don't say if the bank facility is secured.

## Mines on the map

Mt Magnet, Cue, Penny and Dalgaranga are shown. Not shown: Edna May, Tampia, Marda and Symes (shut or sold), Vivien (shut in 2023) and Rebecca-Roe (a project).

**Dalgaranga isn't in Geoscience Australia's list.** Its position was worked out from the map grid position of a drill hole at the mine, in the company's own filing.
