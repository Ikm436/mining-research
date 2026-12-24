# Freeport-McMoRan Inc. (NYSE: FCX)

Year-end 31 December. Reports in US dollars under US GAAP. Covers FY2021 to FY2025.

Page numbers are PDF pages. "10-K" is the annual filing for that year; links are in `data.csv`.

## What it mines and where

| Operation | Where | Share | What it is |
|---|---|---|---|
| U.S. copper mines | Morenci, Bagdad, Safford (including Lone Star), Sierrita and Miami in Arizona; Chino and Tyrone in New Mexico | 100%, except Morenci 72% | Copper, with by-product molybdenum. 39% of 2025 copper production (2025 10-K p4, p5) |
| Cerro Verde | Peru | 55.08% (53.56% before September 2024) | Copper, molybdenum, silver (2025 10-K p4, p36) |
| El Abra | Chile | 51% | Copper cathode. A mill project was added to reserves in 2025 (2025 10-K p36, p39) |
| Grasberg district (PTFI) | Indonesia | About 49%, consolidated | Copper, gold, silver. 30% of 2025 copper and 98% of 2025 gold production (2025 10-K p5, p106) |
| Henderson and Climax | Colorado, USA | 100% | Primary molybdenum mines, 40% of 2025 molybdenum production (2025 10-K p4, p5) |

It also runs smelters and refineries: Miami (Arizona), El Paso (Texas), Atlantic Copper (Spain), and PTFI's own smelter and precious metals refinery, finished in 2025 (2025 10-K p4, p6).

## What it sells

2025 revenue: copper 75%, gold 15%, molybdenum 8% (2025 10-K p6). In 2025, 43% of mined copper was sold in concentrate, 33% as cathode and 24% as rod (2025 10-K p6).

Mitsubishi Materials was the only customer at 10% or more of revenue in 2023 to 2025, and only in 2024 (2025 10-K p6).

## How it defines unit cost

Headline measure: **unit net cash cost, in US dollars per pound of copper sold, net of by-product credits.**

- **Included:** site production and delivery, treatment charges, export duties and royalties (2025 10-K p108).
- **Credited:** gold, molybdenum, silver and other metal revenue at the copper mines (2025 10-K p115).
- **Not included:** depreciation, stock-based compensation, idle facility costs, start-up costs, impairments, unusual charges (2025 10-K p115). It is not an all-in sustaining cost.
- **2025 excludes $0.17/lb** of idle facility and recovery costs from the Grasberg mud rush (2025 10-K p93).
- Freeport also shows a "co-product" version, which splits costs between metals. `data.csv` uses the by-product version.
- The molybdenum mines have their own unit net cash cost per pound of molybdenum.

| USD/lb copper | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|---|
| Group, net | 1.34 | 1.50 | 1.61 | 1.56 | 1.65 |
| U.S. copper mines, net | 1.89 | 2.35 | 2.63 | 3.11 | 3.05 |
| U.S., by-product credit | (0.33) | (0.33) | (0.49) | (0.48) | (0.59) |
| South America, net | 2.05 | 2.34 | 2.38 | 2.46 | 2.43 |
| South America, by-product credit | (0.32) | (0.34) | (0.39) | (0.34) | (0.47) |
| Indonesia, net | 0.19 | 0.09 | 0.10 | (0.28) | (0.55) |
| Indonesia, by-product credit | (1.95) | (2.13) | (2.30) | (2.82) | (3.17) |

The low group figure depends on Grasberg's gold.

## Main risks

- **Grasberg.** A mud rush on 8 September 2025 killed seven people and stopped mining. Restart of the Grasberg Block Cave was expected in the second quarter of 2026 (2025 10-K p25, p32, p106).
- **Indonesian mining rights.** PTFI's licence runs to 2041. Freeport expects to hold about 49% to 2041 and about 37% from 2042 if it is extended (2025 10-K p106).
- **Indonesian export rules.** PTFI's concentrate export licence expired on 16 September 2025. All Grasberg concentrate is now to be processed in Indonesia (2025 10-K p6, p7).
- **Metal prices.** Copper drives revenue, and gold and molybdenum prices drive the reported unit cost (2025 10-K p86).
- **Concentration.** Morenci, Cerro Verde and Grasberg made 70% of 2025 copper production (2025 10-K p5).
- **Legal.** A securities class action and derivative suit followed the mud rush, and US authorities have asked about disclosures on the Indonesian smelter (2025 10-K p56).
- **Water, closure and labour.** Losing water rights could affect mines, US closure guarantees total $2.2 billion, and about 28% of employees are under collective agreements (2025 10-K p31, p55).

## Reading the numbers

- Production and reserves are **recoverable** metal, not contained metal, so they are lower than contained figures from other companies.
- Consolidated figures include 100% of PTFI and Cerro Verde, which Freeport only part-owns.
- `net_debt` is the full figure. Freeport's headline ($2,320M for 2025) leaves out debt for the Indonesian smelter.
- "Silver and other" was about 2% to 4% of revenue each year, so silver is left out of `data.csv` (2025 10-K p172, 2021 10-K p168).
