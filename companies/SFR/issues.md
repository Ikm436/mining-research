# Sandfire: things that don't fit cleanly

1. **No revenue by customer location is published in money.** The FY2026 report (p196) gives percentages of production only: all of MATSA's is sold in Huelva, Spain, and 91% of Motheo's went to China. They aren't turned into money, so `customer_locations.csv` has no rows. `markets` in `about.csv` uses them, marked `inferred`.
