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
