# Newmont: things that don't fit cleanly

1. **Copper, silver and zinc unit costs are blank for FY2021 and FY2022.** The company only published them combined, per gold equivalent ounce. Copper has Boddington mine rows instead, in that unit, so they can't be compared with the later per-tonne figures.
2. **Production and unit cost are on different bases.** Attributable production includes equity-accounted mines; AISC does not. `SCHEMA.md` does not say which production basis to use, so the company headline is used and the consolidated figure is in `notes`.
3. **The amended 2021 annual filing (10-K/A, July 2022) was not read.** The SEC site refused the download. FY2021 values come from the FY2022 and FY2023 annual reports, which are later, so they should already include any change. Whether they differ from the first-published 2021 figures was not checked, so none are flagged `restated`.
4. **The FY2021 annual report PDF can't be searched** (its text is garbled). It is used only for the 2021 due dates, leases and unused bank loans, read by eye on p175 and p178. No later report prints them.

## Gold production by mine

- **The mines add up to more than the company total,** by 59 to 238 koz a year. Merian (75% owned) and Yanacocha (51.35% owned until 2022) are at 100%, and the total counts only Newmont's share. The gap is exactly the other owners' part. Newmont's own share is in the notes where it is published.
- **Nevada Gold Mines is one row.** Newmont doesn't split it by mine. Barrick does, for its own 61.5%.

## Mines left out of the map

`mining_data/mines.csv` has up to 8 mines per company, the biggest by rough value of output. These also produce, but are smaller (2025 10-K p55-62, p65):

| Mine | Share | 2025 production, Newmont share |
|---|---|---|
| Pueblo Viejo, Dominican Republic | 40% | 253 koz of gold |
| Brucejack, Canada | 100% | 231 koz of gold |
| Cerro Negro, Argentina | 100% | 202 koz of gold |
| Merian, Suriname | 75% | 178 koz of gold |
| Fruta del Norte, Ecuador | 32%, through Lundin Gold | 165 koz of gold |
| Ahafo North, Ghana | 100% | 70 koz of gold |
| Red Chris, Canada | 70% | 62 koz of gold and 63 million lb of copper |
| Cortez, Turquoise Ridge and Phoenix, Nevada | 38.5% | See below |

- **Newmont reports Nevada Gold Mines only as a whole:** 999 koz. Its mines were ranked using Barrick's figures for its own 61.5%. That gives Newmont about 430 koz from Carlin and 284 from Cortez.
- **The last place wasn't close.** Tanami made 391 koz. The next was Cortez.
