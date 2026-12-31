# Issues: where Vale doesn't fit the schema

- **Reserves are ore tonnes, not contained metal**, for iron ore, nickel and copper. Vale publishes tonnes and grade only. Multiplying them would be a calculated figure, so the grade is in `notes`.
- **Iron ore production is ore tonnes**, not contained iron.
- **Iron ore head grade is not published.**
- **Copper head grade is missing for the main mines.** Salobo and Sossego publish the grade of ore mined, which the schema excludes. The figures are in `notes`. Mine rows cover the Canadian nickel mines only.
- **Nickel and copper overlap.** Copper from the nickel mines is in copper production but its revenue is in the nickel share. Copper cost and price cover Salobo and Sossego only.
- **`commodity_revenue` has the same overlap.** Copper from the nickel mines is counted in nickel, so the calculated share looks high for nickel and low for copper. The total is right.
- **Capex includes intangible assets.** The cash flow statement does not split them out.
- **Interest paid covers loans only.** Payments on participative debentures are in `notes`, because the 2025 figure mixes interest with a partial repurchase.
- **EBITDA for 2021 is on an older definition.** No restated figure was found.
- **Production in 2024 and 2025 still counts nickel from PTVI ore at 100%**, although Vale holds only a minority stake.
- **EBIT is slightly overstated from 2022.** EBITDA includes associates and joint ventures, but the depreciation published leaves them out.

## Debt

- **Debt due in 1 to 5 years and after 5 years is only filled in for 2022.** In the other years Vale groups the years so that they don't split at 5 (for example "from 2030 to 2032"). What it does print is in the notes. Nothing was estimated.
- **2022's split links to a web page, not to the PDF.** It comes from Vale's own 2022 financial statements, but no direct link to that file was found.
- **Subordinated notes (745 in 2025) are counted as debt.** Vale's own net debt leaves them out.
- **Participative debentures are left out of debt** (2,254 in 2025, financial statements p57). They date from the 1997 privatisation and pay holders a share of what some mines earn.
- **Brumadinho and Samarco dam payments are not debt here.** Vale adds them in its "expanded net debt" (15,579 in 2025).

## Mines left out of the map

`mining_data/mines.csv` has up to 8 mines per company, the biggest by rough value of output. These also produce, but are smaller (2025 20-F p40, p63, p74, p85):

| Mine | Share | 2025 production, at 100% |
|---|---|---|
| Paraopeba, Minas Gerais | 100% | 15.0 Mt of iron ore |
| Serra Leste, Pará | 100% | 6.0 Mt of iron ore |
| Samarco, Minas Gerais | 50% | 15.1 Mt of iron ore pellets |
| Sossego, Pará | 90% | 74.4 kt of copper |
| Voisey's Bay, Canada | 90% | 33.1 kt of nickel and 18.6 kt of copper |
| Onça Puma, Pará | 90% | 26.1 kt of nickel |
| Thompson, Canada | 90% | 12.0 kt of nickel |
| Sorowako, Indonesia | 30.5% | 54.7 kt of nickel |

- **The last place was a close call.** Vale's share of Sudbury's output was worth roughly US$1,370 million, and Paraopeba's 1,380. They are within about 10%, so Sudbury was chosen because Canada wasn't on the list. These are rough figures used only to choose the mines, at prices from the 20-F (p67, p117).
- **Sudbury is one row for six mines.** Vale publishes ore and grades for each, but finished metal only for Sudbury as a whole. Paraopeba is also a group, of five mines, so the two were compared as groups.
- **The USGS dataset has a record called "Serra Norte Mine" that sits at Serra Sul.** It isn't used. Serra Norte uses the "Carajas Mine" record instead.
