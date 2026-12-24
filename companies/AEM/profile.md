# Agnico Eagle Mines Limited (TSX and NYSE: AEM)

Year-end 31 December. Reports in US dollars. Covers FY2021 to FY2025.

Page numbers are PDF pages. "AR" is the annual report for that year; "AIF" the 2025 annual information form (`https://s205.q4cdn.com/243646470/files/doc_financials/2026/AIF-2025.pdf`); "FY2023 AIF" the one for 2023 (link in `data.csv`). The 2021 annual report is `https://s205.q4cdn.com/243646470/files/doc_financials/2021/ar/2021-Agnico-Eagle-Annual-Report.pdf`. Other links are in `data.csv`.

## What it mines and where

Ten producing gold mines (AR2025 p7, p84 to p88), all shown at 100%:

| Mine | Where | FY2025 gold, oz |
|---|---|---|
| Detour Lake | Ontario, Canada | 692,675 |
| Canadian Malartic | Quebec, Canada | 642,612 |
| Meadowbank | Nunavut, Canada | 493,314 |
| Meliadine | Nunavut, Canada | 376,346 |
| LaRonde | Quebec, Canada | 344,555 |
| Macassa | Ontario, Canada | 312,729 |
| Kittila | Finland | 217,379 |
| Fosterville | Victoria, Australia | 160,522 |
| Goldex | Quebec, Canada | 125,501 |
| Pinos Altos | Mexico | 81,734 |

**Not producing:** Hope Bay and Upper Beaver are projects with reserves in Canada. San Nicolás (50%, with Teck) is a copper-zinc deposit in Mexico.

**Changes that affect comparisons:**
- Hope Bay was bought on 2 February 2021; its production was later suspended (AR2021 p32, p41).
- Merged with Kirkland Lake Gold on 8 February 2022, adding Detour Lake, Macassa and Fosterville (FY2023 AIF p11, p13).
- Bought the other half of Canadian Malartic on 31 March 2023 (FY2023 AIF p17, p26).

## What it sells

Almost only gold: US$11,742M of US$11,908M revenue in FY2025. Silver was US$105M, copper US$52M and zinc US$9M (AR2025 p30). None of the three reaches 5% of revenue in any year, so `data.csv` covers gold only.

## How it defines unit cost

**All-in sustaining cost (AISC) per ounce of gold produced, in US dollars, net of by-product revenue.** Silver, zinc and copper revenue is deducted. It adds sustaining capital, general and administration, site rehabilitation and sustaining leases to total cash costs (AR2025 p73).

- **It is per ounce produced.** Barrick and Newmont report per ounce sold.
- **The by-product credit is small:**

| US$/oz | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|---|
| AISC, net of by-products (used) | 1,059 | 1,109 | 1,179 | 1,239 | 1,339 |
| AISC without the credit | 1,118 | 1,141 | 1,207 | 1,276 | 1,395 |

- **The definition changes in 2026.** It will leave out a profit-based royalty at Meadowbank. On that basis FY2025 is 1,313 (AR2025 p73).

## Main risks

- **Gold price.** Almost all revenue is gold, and company policy is not to sell future production forward (AIF p66).
- **A few large mines.** Detour Lake and Canadian Malartic made 39% of FY2025 gold between them (20.09% and 18.64%, AIF p67).
- **Remote Nunavut sites,** which can also be affected by caribou migration (AIF p68).
- **Ground conditions and accidents,** including seismic events at LaRonde (AIF p68).
- **Currency.** Costs are largely in Canadian dollars and revenue in US dollars (AIF p69).
- **Replacing reserves** (AIF p70).

## Reading the numbers

- **Growth is partly bought.** Flows for FY2021 to FY2023 are flagged `partial_year`, or `restated` where that applies too.
- **FY2021 was restated** for an accounting rule on gold sold before a mine opens. Revenue, operating cash flow, capex and net profit use the restated figures; the first versions are in `notes`.
- **FY2023 net profit includes a one-off US$1,543M gain** on Canadian Malartic, partly offset by US$787M of impairments. Adjusted EBITDA leaves both out.
- **Net debt excludes leases.**
- **No group grade is published,** so grades are by mine. Pinos Altos, La India and Hope Bay are left out as small.
