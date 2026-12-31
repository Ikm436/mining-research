# Sandfire: things that don't fit cleanly

1. **No revenue by customer location is published in money.** The FY2026 report (p196) gives percentages of production only: all of MATSA's is sold in Huelva, Spain, and 91% of Motheo's went to China. They aren't turned into money, so `customer_locations.csv` has no rows. `markets` in `about.csv` uses them, marked `inferred`.
2. **When the FY2022 loans fall due comes from the FY2023 report.** It shows the amount borrowed without interest. The FY2022 report's own table has higher figures and doesn't say what they include.
3. **Short-term credit lines are left out of `undrawn_facilities`,** because the reports don't say if the banks must lend the money. They are named in the notes.

## Mines left out of the map

`mining_data/mines.csv` has every mine that is producing. None were left out. Sandfire reports its output as two hubs, so each has one row. DeGrussa is closed. Black Butte and Kalkaroo are projects.
