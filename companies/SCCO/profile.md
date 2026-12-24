# Southern Copper Corporation (NYSE: SCCO)

Year-end 31 December. Reports in US dollars under US GAAP. Covers FY2021 to FY2025.

Page numbers are PDF pages of the copies linked in `data.csv`. "10-K" is the annual filing for that year, "AR" is the designed annual report.

## What it mines and where

Grupo Mexico owns 88.9% of the company (10-K 2025 p4). The Peruvian mines are held directly through a branch and the Mexican mines through Minera Mexico, 99.998% owned (10-K 2025 p4).

| Operation | Where | What it is |
|---|---|---|
| Buenavista | Sonora, Mexico | Open pit. Copper and molybdenum concentrate, copper cathode, plus a zinc concentrator. 913.8M lb of copper in 2025 (10-K 2025 p36, p64, p101) |
| Toquepala | Southern Peru | Open pit. Copper and molybdenum concentrate, copper cathode. 547.6M lb (10-K 2025 p36, p49, p101) |
| Cuajone | Southern Peru | Open pit. Copper and molybdenum concentrate. 358.8M lb (10-K 2025 p36, p45, p101) |
| La Caridad | Sonora, Mexico | Open pit. Copper and molybdenum concentrate, copper cathode. 265.4M lb (10-K 2025 p36, p71, p101) |
| IMMSA | Several states in Mexico | Underground mines: Charcas, Santa Barbara and San Martin are active. Zinc, lead, copper and silver. 22.5M lb of copper (10-K 2025 p36, p84, p101) |

It also runs its own smelters and refineries at Ilo in Peru and La Caridad in Mexico (10-K 2025 p36). Undeveloped projects with reserves are Tia Maria, La Tapada, El Arco and El Pilar (10-K 2025 p42).

## What it sells

Refined copper, copper rod and concentrates, with molybdenum, silver and zinc as the main by-products. In 2025 sales were copper 74.8%, molybdenum 10.5%, silver 7.3%, zinc 3.9% and other 3.5% (10-K 2025 p114).

Generally 80% to 90% of metal production is sold under annual or longer contracts (10-K 2025 p134).

## How it defines unit cost

Headline measure: **operating cash cost, in US dollars per pound of copper produced, net of by-product revenues.**

- **Included:** cost of sales, selling and administrative costs, and treatment and refining charges net of sales premiums (10-K 2025 p102).
- **Credited:** revenue from all by-products, plus the net result on metal bought from third parties (10-K 2025 p102).
- **Not included:** depreciation, exploration, workers' participation (profit sharing), mining royalties, purchased concentrate and one-off items (10-K 2025 p102). Sustaining capital is not in the definition, so it is not an all-in sustaining cost.
- Pounds are the company's own mine output, net of metallurgical losses (10-K 2025 p102, p103).

| USD/lb copper produced | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|---|
| Before credits | 1.64 | 2.02 | 2.19 | 2.13 | 2.17 |
| By-product credit | (0.97) | (1.24) | (1.16) | (1.25) | (1.59) |
| Net | 0.67 | 0.78 | 1.03 | 0.89 | 0.58 |

Sources: 10-K 2023 p97, 10-K 2024 p101, 10-K 2025 p103. The 2025 fall in net cost came from by-product credits. Cost before credits rose slightly.

## Main risks

- **Metal prices.** Results depend heavily on copper and by-product prices (10-K 2025 p16).
- **Community opposition.** Tia Maria was delayed by community issues, and protests cut off Cuajone's rail line and water in 2022 (10-K 2025 p21, p22).
- **Labour.** 64.4% of employees are covered by collective agreements. Taxco has been on strike since 2007 (10-K 2025 p8, p12).
- **Concessions.** Mineral rights belong to the state in both countries, and renewal is uncertain (10-K 2025 p26).
- **Pit slopes.** Deeper pits raise the risk of slope failure, which could cut reserves (10-K 2025 p21).
- **Environment.** The 2014 leach solution spill at Buenavista is still in legal proceedings (10-K 2025 p165, p166).
- **Security in Mexico.** Drug-related violence is listed as a risk (10-K 2025 p27).

## Reading the numbers

- Everything is on a 100% basis. Minority interests are very small.
- Production is **mined** copper. The pounds used for unit cost are about 3% to 4% lower, after metallurgical losses.
- The company publishes market prices, not realised prices, so `realised_price` is blank.
- Reserves jumped in 2024, mainly at Buenavista (10-K 2023 p41, 10-K 2024 p40).
- Silver reserves cover only the undeveloped El Arco project.
- Zinc is left out of `data.csv`: under 5% of sales in all five years (10-K 2023 p109, 10-K 2025 p114).
