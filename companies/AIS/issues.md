# Issues: where Aeris doesn't fit the schema

- **Unit cost and price are by mine only.** The group figure is per pound of copper equivalent, which mixes gold into copper. So the group rows are blank and the mine rows have the numbers.
- **The unit cost is AISC, not C1**, so it looks higher than for companies that publish C1.
- **Net debt includes leases.** Most companies here leave them out.
- **Operating cash flow is after interest**, because Aeris counts interest paid there.
- **Reserves are from two different dates.** For 2023 to 2025 they are as at the December before the year-end. For 2022 and 2026 they are as at June.
- **2022 and 2026 reserves include mines bought one day after year-end** (Round Oak on 1 July 2022, Peel Mining on 1 July 2026). The company includes them in its totals. For 2022, the mines it already owned are in the notes. For 2026 that split isn't given.
- **Most reserves are at Stockman**, a project that isn't built.
- **2026 reserves are rounded** to two digits by the company, so totals that add Cracow look more exact than they are.
- **No percentage of revenue by metal is published**, so `revenue_share` is blank. `commodity_revenue` is by mine: concentrate sales include the gold and silver in it.
- **Jaguar's sales aren't split** between zinc and copper, so zinc has no `commodity_revenue`. It was 166,007 thousand in 2023 and 23,379 thousand in 2024.
- **Silver output for 2022 isn't published.** By mine, it is in the quarterly reports but not in `data.csv`.
- **`undrawn_facilities` leaves out bank guarantees**, which back mine clean-up bonds and can't be drawn as cash.
- **Money owed for past purchases is left out of debt** (19,598 thousand at June 2026).
- **Loan limits:** the 2026 annual report names the tests on the old guarantee deal but gives no numbers. The November 2026 announcement doesn't mention any for the new one.
- **The guarantee deal changed after the June 2026 year-end.** On 23 November 2026 Aeris announced a two-year A$50M facility with Swiss Re, to replace the A$60M one with Washington H. Soul Pattinson. About A$20M of restricted cash is to be released, planned for December 2026. Restricted cash was 17,679 thousand at 30 June 2026.
- **Not confirmed:** that the new facility has started and the cash was released. ASX lists "Drawdown of guarantee facility" on 8 December 2026, but we couldn't open it.
- **The June 2025 quarterly report came from minedocs.com**, a copy of the company's filing.

## Mines on the map

Tritton and Cracow are shown. Not shown: Jaguar (shut), Mt Colin (sold), and Stockman, Constellation, Mallee Bull and Wirlong (projects).
