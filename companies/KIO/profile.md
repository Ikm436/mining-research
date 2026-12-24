# Kumba Iron Ore Limited (JSE: KIO)

Year-end 31 December. Reports in South African rand, with prices and C1 cost in US dollars. Covers 2021 to 2025, the last five reported years.

Page numbers are PDF pages. "AFS" is the annual financial statements, "RES" the annual results booklet, "IR" the integrated report and "ORMR" the reserves report for that year. Links are in `data.csv`.

## What it mines and where

Both mines are in the Northern Cape, South Africa. Kumba owns 75.4% of them through Sishen Iron Ore Company (76.3% in 2021). Anglo American owns 69.7% of Kumba (ORMR 2025 p23, ORMR 2021 p17).

| Mine | 2025 output | Reserves at December 2025 |
|---|---|---|
| Sishen | 25.3 Mt | 679.6 Mt at 53.8% Fe |
| Kolomela | 10.8 Mt | 122.1 Mt at 62.4% Fe |

Sources: AFS 2025 p11, ORMR 2025 p18. Reserves for both mines last until 2041 (ORMR 2025 p10).

## What it sells

Iron ore only: 24.9 Mt of lump and 12.2 Mt of fines in 2025 (AFS 2025 p11). Lump is larger pieces that earn a premium. It also charges customers for shipping.

China took 56% of sales in 2025 (IR 2025 p35). The rest goes mostly to other parts of Asia and Europe (AFS 2025 p69).

## How it defines unit cost

The headline is **C1 unit cost in US dollars per wet tonne**. The reports I read don't list what C1 includes. No by-product credit is mentioned.

| | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|
| C1, US$/wmt | 39 | 40 | 41 | 39 | 40 |
| Sishen cash cost, rand/t | 432 | 479 | 589 | 531 | 530 |
| Kolomela cash cost, rand/t | 324 | 490 | 482 | 404 | 374 |

Sources: RES 2021 p12, p19; RES 2022 p3, p25; AFS 2023 p6; AFS 2024 p14; AFS 2025 p6, p13. Mine cash costs are rounded, are per dry tonne where the basis is stated, and cover on-mine costs only.

## Main risks

- **Competitive position.** The company says it is in the fourth quartile of the global cost curve, because of high waste stripping and transport costs (IR 2025 p48).
- **Rail and port.** All exports use one line and port run by state-owned Transnet. Ageing infrastructure has held back sales, and the contract ends in 2027 (IR 2025 p48).
- **Iron ore price and currency.** Demand depends heavily on China, and a stronger rand raises dollar costs (IR 2025 p49, p63).
- **Two mines in one region.** Everything comes from Sishen and Kolomela (AFS 2025 p11).
- **Safety and local politics** are also in its top risks (IR 2025 p49, p50).

## Reading the numbers

- Kumba has **net cash**, so `net_debt` is negative.
- Production, reserves and most financials are at 100%. Outside shareholders' part of the profit is in `notes`.
- Production, price and C1 are per wet tonne, about 1.5% moisture (AFS 2025 p2).
- Revenue moves with gains and losses on provisional pricing, which swung from a R7,180M gain in 2023 to a R6,471M loss in 2024 (AFS 2023 p74, AFS 2025 p69).
- 2025 EBITDA includes R942M of penalty income from Transnet (AFS 2025 p69).
