# Barrick Mining Corporation (TSX: ABX, NYSE: B)

Year-end 31 December. Reports in US dollars. Covers FY2021 to FY2025. Called Barrick Gold until May 2025.

Page numbers are PDF pages. "AR" is the annual report for that year; "AIF" the 2025 annual information form (`https://s25.q4cdn.com/322814910/files/doc_downloads/agm/2026/Barrick_AIF_2025.pdf`). Other links are in `data.csv`.

## What it mines and where

Barrick's share of FY2025 production (AR2025 p16):

| Operation | Where | Share | FY2025 |
|---|---|---|---|
| Nevada Gold Mines (Carlin, Cortez, Turquoise Ridge, Phoenix) | United States | 61.5%, operator; Newmont has the rest | 1,591 koz gold |
| Pueblo Viejo | Dominican Republic | 60%, operator; Newmont has the rest | 379 koz gold |
| Kibali | DR Congo | 45% | 303 koz gold |
| North Mara | Tanzania | 84% | 249 koz gold |
| Veladero | Argentina | 50% | 230 koz gold |
| Bulyanhulu | Tanzania | 84% | 153 koz gold |
| Porgera | Papua New Guinea | 24.5% | 92 koz gold |
| Loulo-Gounkoto | Mali | 80% | 29 koz gold (578 koz in FY2024) |
| Lumwana | Zambia | 100% | 151 kt copper |
| Zaldívar | Chile | 50% | 37 kt copper |
| Jabal Sayid | Saudi Arabia | 50% | 32 kt copper |

**Being developed:** Reko Diq, a large copper-gold project in Pakistan (50%), in reserves from FY2024.

**Changes:** Hemlo and Tongon were sold in Q4 2025. Loulo-Gounkoto was suspended on 14 January 2025, placed under an outside administrator on 16 June, and handed back on 16 December (AR2025 p26).

## What it sells

Gold and copper. FY2025 sales: gold US$15,147M, copper US$1,475M, other US$334M, total US$16,956M (AR2025 p104). "Other" is by-products such as silver and is at most 2.4% of revenue in any year, so silver is left out of `data.csv`.

## How it defines unit cost

Gold and copper each have their own **all-in sustaining cost (AISC)**, in US dollars, for Barrick's share only.

- **Gold AISC, per ounce sold, is net of by-product revenue** (copper, silver and energy from the gold mines). It includes cash costs, sustaining capital and leases, general and administration, minesite exploration and site rehabilitation (AR2025 p58, p59).
- **Copper AISC, per pound sold,** covers the three copper mines, net of small credits. It includes royalties, which copper C1 cash cost does not.
- **The gold credit is small,** because revenue from the copper mines is not credited to gold. In FY2024 it was worth US$44/oz: 1,484 with it, 1,528 without (AR2024 p107).

| | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|---|
| Gold AISC, US$/oz | 1,026 | 1,222 | 1,335 | 1,484 | 1,637 |
| Gold AISC without credits, US$/oz | 1,066 | 1,257 | 1,377 | 1,528 | not published |
| Copper AISC, US$/lb | 2.62 | 3.18 | 3.21 | 3.45 | 3.20 |

## Main risks

- **Host governments.** The Mali dispute stopped Loulo-Gounkoto for most of 2025. Barrick also lists operations in DR Congo, Tanzania, Pakistan and Papua New Guinea among its foreign investment risks (AIF p116, p117).
- **Operating costs** (AR2025 p25).
- **Replacing reserves and building projects** on time and budget, including Reko Diq and the Lumwana expansion (AR2025 p26).
- **Gold and copper prices** drive cash flow and access to funding (AR2025 p26).
- **Community, environment, water and tailings** (AR2025 p25).
- **Metal stream.** Part of Pueblo Viejo's gold and silver is sold to Royal Gold at 30% to 60% of the spot price (AIF p82).

## Reading the numbers

- **Two bases.** Production, AISC, prices, reserves and headline EBITDA are Barrick's share. Revenue, cash flow, capex, net debt and net profit are consolidated and include partners' share of the mines it controls.
- **EBITDA is not comparable with Newmont's or Agnico's as shown.** It leaves out the partners' share. The consolidated adjusted figure is in `notes`.
- **FY2025 is flagged `partial_year`** for the Mali disruption and the two sales.
- **No group head grade is published,** so grades are mine by mine for the main mines. Hemlo, Tongon, Porgera, Phoenix, Zaldívar and Jabal Sayid have none; Veladero's was dropped after FY2022 and is not listed.
- **Reserves are rounded to two significant figures,** so small year-to-year moves mean little.
- **Copper changes unit:** production is in pounds for FY2021 and tonnes after; reserves are in pounds to FY2022 and tonnes after.
- **Realised prices are before treatment and refining charges.** Newmont's are after them.
