# Issues: where First Quantum doesn't fit the schema

- **Reserves are blank for 2021 and 2022.** The company gives a total for contained copper and nickel from 2023 only. Before that it gives tonnes and grade for each mine, and we don't multiply them.
- **Gold reserves are blank for all years** for the same reason.
- **No percentage of revenue by metal is published**, so `revenue_share` is blank. `commodity_revenue` has the dollar figures.
- **Grades are by mine.** Kansanshi gives a grade for each type of ore and no average, so its rows are blank and the grades are in the notes. Ravensthorpe's nickel grade is measured after a first clean-up step, so it is left out. Guelb Moghrein and the smaller mines aren't entered.
- **Guelb Moghrein's 2022 unit cost was restated.** The 2022 report prints C1 of 2.47 and AISC of 2.00. The 2023 report prints them the other way round, and that is used.
- **Prices are net prices.** They are after treatment, refining and freight charges. The copper price before those charges is in the notes.
- **Bank overdrafts are in `total_debt`** (198, 31 and 72 for 2023 to 2025), as the company counts them in net debt. The table of due dates doesn't include them, so `debt_due_1y` doesn't either.
- **Loans from partners are left out of debt**, as the company does. They were US$1,162M for Cobre Panamá and US$233M for Ravensthorpe at the end of 2025 (FS 2025 p49).
- **`undrawn_facilities` is the main bank facility only.** Undrawn trading loans are in the notes, because lenders haven't committed to them.
- **Sales by location add up to more than revenue.** The filing shows a US$41M hedge loss on its own line.
- **Small metals are left out.** Silver, zinc and cobalt were each under 1% of sales or not listed.
- **Three information forms came from minedocs.com** (2021, 2022 and 2023), because the company's site no longer has them. Only the 2023 one has figures in `data.csv`.

## Mines on the map

Kansanshi, Sentinel, Enterprise and Guelb Moghrein are shown. These are not:

- Cobre Panamá is shut. In 2026 it began processing stored ore under a government permit, but mining hasn't restarted.
- Ravensthorpe is suspended.
- Çayeli and Las Cruces were sold in 2026, and Pyhäsalmi stopped in 2022.
- Taca Taca, Haquira and La Granja are projects.

Enterprise's position is the only unnamed quarry on OpenStreetMap at the right distance (12 km) from Sentinel.
