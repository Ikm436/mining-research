# BHP: issues

Page numbers are PDF pages. "AR" is the annual report for that year.

## Missing sources

- **FY2022 operational review is not in `pdfs/`.** FY2022 grades come from the comparatives in the FY2023 review, so any later correction is already included.
- bhp.com blocks automated downloads. The files were downloaded by hand, and `source_url` uses the bhp.com folder and original file name. The links were not re-tested.

## Where BHP does not fit the schema

- **Reserves of copper, gold and uranium are blank.** BHP publishes ore tonnes and grade for each deposit and ore type, but no contained metal. Tonnes times grade would be a calculated figure, which SCHEMA.md does not clearly allow. The pages are cited, so it can be worked out if the rule changes.
- **Iron ore and coal reserves are in tonnes of product, not contained metal.** Iron ore is wet tonnes of ore. Coal is marketable coal.
- **Head grade does not apply to coal**, and BHP publishes none for iron ore. Those rows are blank.
- **Revenue share, FY2024 and FY2025, is blank.** BHP published revenue by commodity in dollars but no percentages. The dollar figures are in `notes`.
- **Revenue share, FY2026, is by mine, not by metal.** The copper figure (44) adds three mines and includes their gold, uranium and silver.
- **`commodity_revenue` has no gold, and no uranium for FY2025 or FY2026.** BHP groups them with other copper by-products. Copper for FY2022 was never reclassified, so it is on an older basis than FY2023 onwards.
- **Unit costs exist only by mine.** Group rows are filled only where one business is the whole commodity: BMA from FY2023 and NSWEC in FY2023.
- **Gold and uranium realised prices are not published.**
- **BHP sold Antamina's future silver for US$4.3 billion in the 2026 year.** The 4,273 owed on it at June 2026 (AR2026 p172) is not in `total_debt`, because it is repaid as silver is mined. BHP leaves it out of its net debt too.
- **Our net debt is higher than BHP's.** BHP takes off the value of its currency and interest rate swaps and leaves out some freight leases.

## Judgement calls to check

- **Gold and uranium are kept as "KEEP: major producer"** because BHP describes itself that way (AR2023 p10, AR2024 p12, AR2025 p10). Uranium was 0.3% and 0.7% of revenue in FY2022 and FY2023.
- **Nickel is left out.** It was 1,926 of 65,098 million in FY2022, 2,009 of 53,817 in FY2023, 1,473 of 55,658 in FY2024 and less after that, so under 5% every year (AR2024 p143, AR2026 p138).
- **Silver, zinc and molybdenum are left out.** All by-products other than uranium were 1.6% and 1.9% of revenue in FY2022 and FY2023 (AR2023 p55). For FY2025 and FY2026 only a combined figure is published, including gold and uranium: 3,130 of 51,262 million and 4,546 of 58,760 million. The split is not given, so "under 5%" is inferred for those two years.
- **FY2022 operating cash flow and net profit include discontinued Petroleum**, following the schema wording. Revenue, EBITDA, capex and interest are continuing operations only.
- **`partial_year` is set for FY2026** because Carajás was sold in April 2026, although it is very small (6.8 kt of copper).

## Figures that differ between filings

- Copper FY2024: 1,865.2 kt first, now 1,865.0. Gold FY2024: 570,338 oz first, now 570,083.
- Iron ore FY2025: 262,981 kt first, now 262,853, because Samarco was restated.
- Uranium grade FY2023: 0.58 kg/t first, now 0.57.
- Copper South Australia production is lower in the annual reports (322.0 kt FY2024, 315.9 kt FY2025, 320.7 kt FY2026) than its total in the operational reviews (334.6, 327.9 and 330.6). The annual report figure adds up to the group total and is used here. The filings read did not explain the gap.
- Copper revenue was reclassified in AR2025: FY2023 from 14,902 to 14,226 million and FY2024 from 17,229 to 16,107 million, with more shown as by-products.

## Mines left out of the map

`mining_data/mines.csv` has up to 8 mines per company, the biggest by rough value of output. These also produce, but are smaller (AR2026 p214, and p9 of the FY2026 operational review):

| Mine | Share | FY2026 production, BHP share |
|---|---|---|
| Carrapateena, South Australia | 100% | 64.8 kt of copper |
| Peak Downs, Queensland | 50% | 4.8 Mt of coal |
| Saraji, Queensland | 50% | 4.0 Mt of coal |
| Caval Ridge, Queensland | 50% | 3.6 Mt of coal |
| Prominent Hill, South Australia | 100% | 44.5 kt of copper |

- **The last place was a close call.** Carrapateena's output was worth roughly US$1,100 million, Samarco's 1,050 and Peak Downs' 1,000. They are within about 10% of each other, so Samarco was chosen because Brazil wasn't on the list. These are rough figures used only to choose the mines. Samarco's uses Vale's pellet price, because BHP doesn't publish one.
- **Broadmeadow, Queensland**, has no row because BHP counts its coal under Goonyella Riverside.
- **Not producing, so not counted:** Cerro Colorado, Saraji South and the Western Australia Nickel mines are suspended, and Jansen is still being built.
