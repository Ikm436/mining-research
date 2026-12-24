# Newmont Corporation (NYSE: NEM)

Year-end 31 December. Reports in US dollars. Covers FY2021 to FY2025.

Page numbers are PDF pages. "10-K" is the annual filing for that year, "AR" the annual report that contains it; links are in `data.csv`.

## What it mines and where

Consolidated FY2025 gold production, in thousand ounces (2025 10-K p65), plus the other metals each mine sells:

| Operation | Where | Share | Gold (koz) | Also sells |
|---|---|---|---|---|
| Nevada Gold Mines | United States | 38.5%, run by Barrick | 999 | |
| Ahafo South | Ghana | 100% | 664 | |
| Lihir | Papua New Guinea | 100% | 585 | |
| Boddington | Australia | 100% | 565 | Copper |
| Yanacocha | Peru | 100% | 515 | |
| Peñasquito | Mexico | 100% | 415 | Silver, zinc, lead |
| Tanami | Australia | 100% | 391 | |
| Cadia | Australia | 100% | 385 | Copper |
| Merian | Suriname | 75% | 237 (100% basis) | |
| Brucejack | Canada | 100% | 231 | |
| Cerro Negro | Argentina | 100% | 202 | |
| Ahafo North | Ghana | 100% | 70 | |
| Red Chris | Canada | 70% | 62 | Copper |

It also has 40% of Pueblo Viejo (Dominican Republic, run by Barrick) and 32% of Lundin Gold, which owns Fruta del Norte. These are equity-accounted (2025 10-K p9).

**Bought and sold:** Newcrest was acquired on 6 November 2023, bringing Lihir, Cadia, Brucejack, Red Chris and Telfer. Telfer was sold in late 2024. CC&V, Musselwhite, Éléonore, Porcupine and Akyem were sold in the first half of 2025 (2025 10-K p8).

## What it sells

FY2025 sales: gold 85%, copper 6%, silver 5%, zinc 3%, lead 1% (2025 10-K p9, p10). Lead was never above 2%, so it is left out of `data.csv`. Silver and zinc are kept because each reached 5% in at least one year.

## How it defines unit cost

Measure used here: **all-in sustaining cost (AISC), in US dollars per ounce sold, on a co-product basis.**

- **Included:** costs applicable to sales (with royalties), reclamation, sustaining exploration and studies, general and administration, treatment and refining, and sustaining capital and leases (2025 10-K p113).
- **By-product credits: mostly not taken off.** Costs are shared between gold and the other metals by relative sales value. Only small amounts, such as silver from gold mines, are credited: US$44/oz in FY2025.
- **This makes Newmont's AISC look higher than peers that credit copper and silver revenue.** It now also publishes a by-product version, and uses it as the headline for 2026 guidance (Q4 2025 results p3, p5).
- Copper, silver and zinc have AISC of their own from FY2023. Before that they were only reported together, per gold equivalent ounce.

| US$/oz gold sold | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|---|
| AISC, co-product (used) | 1,062 | 1,211 | 1,444 | 1,516 | 1,609 |
| AISC, by-product | not found | not found | not found | 1,408 | 1,358 |

## Main risks

- **Metal prices.** The company does not hedge its metal sales (2025 10-K p19).
- **Rising operating and capital costs** (2025 10-K p22).
- **Countries.** It lists political, tax and permit risks in Peru, Suriname, Ghana, Argentina, Papua New Guinea, Canada and Mexico (2025 10-K p42-47).
- **Labour.** A strike stopped Peñasquito from June 2023 into the fourth quarter, which cut 2023 silver, zinc and gold output (AR2023 p106).
- **Joint ventures it does not run,** mainly Nevada Gold Mines (2025 10-K p25).
- **Tailings and permits.** Boddington's tailings facility is expected to reach its permitted capacity in 2026 (2025 10-K p30).
- **Silver stream.** 25% of Peñasquito's silver must be sold to Wheaton (2025 10-K p158).

## Reading the numbers

- **Two production bases.** `production` is attributable, the company headline, and includes Pueblo Viejo and Fruta del Norte. Revenue, grade and AISC are consolidated and leave those out. Consolidated ounces are in `notes`.
- **FY2023, FY2024 and FY2025 are all flagged `partial_year`** because of the purchases and sales above.
- **Net debt includes leases.**
- **Interest paid leaves out capitalised interest,** so it understates the total cash interest bill.
- **Reserves change unit.** Copper and zinc are in pounds to FY2023 and tonnes after that.
- **Gold grade is for milled ore only.** Leach grades are in `notes`.
- **No mine rows,** except Boddington copper costs for FY2021 and FY2022, because group figures exist for everything else.
