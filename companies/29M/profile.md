# 29Metals Limited (ASX: 29M)

Year-end 31 December. Reports in Australian dollars. Covers 2021 to 2025, the last five reported. It listed in July 2021.

Page numbers are PDF pages. "FR" is the financial report (Appendix 4E), "AR" the annual report and "Q" a quarterly report. Links are in `data.csv`.

## What it mines and where

Copper, with zinc, gold and silver. It owns two underground mines in Australia, and only one is working.

| Mine | Where | Share | What it is |
|---|---|---|---|
| Golden Grove | Western Australia | 100% | Copper, zinc, gold and silver from the Gossan Hill and Scuddles mines, which feed one plant. Made 22.3 kt of copper and 34.7 kt of zinc in 2025 (FR 2025 p16) |
| Capricorn Copper | Queensland | 100% | Copper and some silver. Flooded in March 2023, part restarted that August, and stopped on 26 March 2024 (FR 2025 p61, p62) |

At Golden Grove, the high-grade Xantho Extended area was closed from late 2025 after seismic activity (FR 2025 p16). Mining there started again in October 2026 (Q3 2026 p1). A new area, Gossan Valley, is due to give its first ore by the end of 2026 (Q3 2026 p1).

A restart study for Capricorn Copper is due by the end of 2026 and still needs approval for a tailings dam (Q3 2026 p1). An agreement to sell Redhill, a project in Chile, was reached in September 2026 (Q3 2026 p6).

## What it sells

Metal concentrates, powders that smelters turn into metal.

| 2025 sales (FR 2025 p58) | A$M |
|---|---|
| Copper concentrate | 440.4 |
| Zinc concentrate | 96.9 |
| Lead concentrate | 17.4 |
| Shipping | 11.6 |
| Price adjustments after shipment | 0.3 |

The gold and silver are inside these concentrates. Copper metal alone was 59% of revenue (FR 2025 p18). Two customers made up nearly all sales (FR 2025 p57), and 85% was delivered to China.

## How it defines unit cost

Two measures, both in US dollars per pound of payable copper sold (FR 2025 p20). `data.csv` uses C1.

- **C1** is mining, processing, site, transport and treatment costs, adjusted for stockpiles, **less by-product credits**: all sales of zinc, gold, silver and lead.
- **AISC** is C1 plus royalties, corporate costs, sustaining capital and mine development. It leaves out growth projects and exploration.

| US$/lb | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|
| Golden Grove C1 | 1.10 | 1.62 | 3.18 | 2.56 | 2.49 |
| Golden Grove AISC | 2.95 | 3.05 | 4.12 | 3.70 | 3.66 |
| Capricorn Copper C1 | 2.20 (6 months) | 3.00 | 4.76 | – | – |
| Capricorn Copper AISC | 2.79 (6 months) | 3.71 | 5.80 | – | – |

- **The credits are large**, so C1 moves with the price and volume of zinc and gold as well as with costs.
- **Flood and shutdown costs are left out** of both measures: A$41.8M in 2025 (FR 2025 p16).

## Main risks

- **One working mine.** Everything depends on Golden Grove, where ground movement closed the best area in 2025 (FR 2025 p16).
- **Debt limits.** Lenders waived two of its three limits for December 2025 and June 2026 (FR 2025 p84). It raised A$150M from shareholders in early 2026 (FR 2025 p104).
- **Restarting Capricorn Copper** needs regulator approval and funding (Q3 2026 p6).
- **Extreme weather** caused the 2023 flood and the 2024 stop (FR 2025 p61, p62).
- **Metal prices and the exchange rate.** It sells in US dollars and pays most costs in Australian dollars (FR 2025 p21).
- **Few customers**, and most sales go to China (FR 2025 p24, p57).

## Reading the numbers

- 2021 has Golden Grove for 12 months but Capricorn Copper for only six, so it is flagged `partial_year`. A full-year figure exists but was not audited.
- EBITDA in 2024 and 2025 includes insurance money for the flood: A$37.0M with gas sales in 2024 and A$54.0M in 2025.
- The company's net debt leaves out leases. `net_debt_calculated` includes them.
