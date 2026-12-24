# Evolution Mining Ltd (ASX: EVN)

Year-end 30 June. Reports in Australian dollars. Covers FY2022 to FY2026.

Page numbers are PDF pages. "AR" is the annual report for that year, "Q4" the June quarterly; links are in `data.csv`.

## What it mines and where

| Operation | Where | Share | What it is |
|---|---|---|---|
| Cowal | New South Wales | 100% | Open pit and underground gold mine, the largest producer: 297 koz in FY2026 (AR2026 p12, p36) |
| Ernest Henry | Cloncurry, Queensland | 100% | Underground copper-gold mine: 38 kt copper and 55 koz gold in FY2026. Fully owned from 1 January 2022, an economic interest before that (AR2026 p36, AR2022 p76) |
| Northparkes | Parkes, New South Wales | 80% | Underground and open pit copper-gold mine: 28 kt copper and 27 koz gold in FY2026. Acquired 16 December 2023; Sumitomo owns 20% (AR2026 p12, AR2024 p46) |
| Mungari | Western Australia | 100% | Open pit and underground gold: 186 koz in FY2026 (Q4 FY26 p12) |
| Red Lake | Ontario, Canada | 100% | High-grade underground gold: 127 koz in FY2026 (Q4 FY26 p12) |
| Mt Rawdon | Queensland | 100% | Stopped mining in FY2025; processing the last stockpiles (AR2026 p7, p13) |
| Marsden | New South Wales | not found in the filings read | Undeveloped copper-gold deposit, included in reserves (AR2026 p26, p27) |

Mt Carlton was sold, effective 1 October 2021 (AR2022 p77).

## What it sells

Gold, and copper concentrate containing gold and silver. FY2026 revenue by commodity: gold 78%, copper 22% (AR2026 p12). Silver sales were A$78.9M of A$5,558.8M in FY2026 (AR2026 p83) and under 5% every year, so silver is left out of `data.csv`.

## How it defines unit cost

Headline measure: **AISC, in Australian dollars per ounce of gold sold, net of by-product credits** (Q4 FY26 p12).

- **Included:** C1 cash cost, royalties, sustaining capital, reclamation, and corporate general and administration costs. The company says it follows World Gold Council guidelines (AR2026 p12).
- **Credited:** copper and silver revenue. **Copper is about a fifth to a third of the business, so the credit is very large:** A$1,867 per ounce produced in FY2026.
- **Not included:** major capital and discovery. These are in the separate "all-in cost", A$3,048/oz in FY2026.
- There is no copper unit cost. Ernest Henry and Northparkes report negative AISC because copper pays for more than all their costs.
- AISC is unaudited.

| A$/oz sold | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---|---|---|---|---|
| Group AISC, net | 1,259 | 1,450 | 1,477 | 1,572 | 1,717 |
| By-product credit (per oz produced) | not stated | (931) | (1,430) | (1,590) | (1,867) |
| Cowal | 1,245 | 1,138 | 1,338 | 1,752 | 2,253 |
| Ernest Henry | (1,680) | (2,334) | (2,124) | (2,376) | (2,975) |
| Northparkes | - | - | (2,726) | (2,514) | (8,314) |

FY2025 and FY2026 leave out Mt Rawdon. With it, FY2025 was 1,653.

## Main risks

- **Metal prices and currency.** Revenue moves with gold, copper and silver prices, and AISC moves with the copper credit (AR2026 p68). The last gold hedges were delivered in FY2026, so gold is now sold unhedged (AR2026 p30).
- **Reserve estimates.** Reserves are estimates and may need re-estimating if prices or costs change (AR2026 p68).
- **Production and cost estimates.** Grades, mine sequence, labour, weather and inflation can all cause misses (AR2026 p69).
- **Weather at Ernest Henry.** Heavy rain suspended underground production in FY2026 and flooding hit FY2023, costing about A$160M in revenue (AR2026 p36, AR2023 p97).
- **Permits and regulation,** including environment, water and cultural heritage (AR2026 p69, p70).
- **Metal stream at Northparkes.** Evolution must deliver 54% of payable gold and 80% of payable silver from Northparkes to Triple Flag until set volumes are reached (AR2026 p106).

## Reading the numbers

- **Portfolio changes.** FY2022 has a part-year of full Ernest Henry ownership and 3 months of Mt Carlton. FY2024 has about half a year of Northparkes. Both are flagged `partial_year`.
- **Capex is not on one basis.** FY2022 and FY2026 include exploration, because those cash flow statements do not split it out. FY2023 to FY2025 leave it out. See `issues.md`.
- **Net debt includes leases**, unlike Northern Star's. The company's own FY2026 headline is net cash of A$18.8M, without leases (AR2026 p89).
- **FY2023 EBITDA** uses the later "underlying" figure (898,641), not the 844,513 first reported.
- **FY2023 reserves** leave out the June 2023 doubling at Ernest Henry and are flagged `stale`.
- **Group gold grade is low** because it averages in the copper mines, where gold is about 0.2 to 0.5 g/t.
