# Issues: FCX

- **Production and reserves are recoverable, not contained.** Freeport does not publish contained production. The unit column says `recoverable`.
- **Grades, unit costs and some other rows are by region, not mine.** Freeport reports operating data for "U.S. copper mines", "South America" and "Indonesia", so those names are in the `asset` column.
- **Molybdenum counts as a main commodity.** SCHEMA.md makes a commodity main if it has its own unit cost, and the two molybdenum mines do. The group figure is blank because no cost is published for by-product molybdenum.
- **Gold has no `unit_cost` rows.** Freeport publishes a co-product cost per ounce for Indonesia, but it is a cost allocation, and its headline treats gold as a credit to copper.
- **Interest paid is net of capitalized interest.** The gross amount paid is not given in the same line.
- **Net debt for FY2022 and FY2023 is in billions**, to one decimal, because the filings give it that way. Other years are in millions.
- **Leach grades** are for ore placed on stockpiles. They are included next to mill grades because much US copper comes from leaching.
- **`commodity_revenue` is left out for 2022, 2023 and 2024.** Freeport publishes sales by product before treatment charges, royalties and export duties, but group revenue is after them. Copper, gold and molybdenum would add up to 104.4%, 101.9% and 101.4% of revenue. 2021 and 2025 are included because they stay under 100%, but their shares are high for the same reason. The sales, in USD million:

  | Year | Copper | Gold | Molybdenum | Source |
  |---|---|---|---|---|
  | 2022 | 18,964 | 3,397 | 1,416 | 2024 10-K p170 |
  | 2023 | 17,831 | 3,472 | 1,991 | 2025 10-K p172 |
  | 2024 | 19,586 | 4,446 | 1,786 | 2025 10-K p172 |

- **Freeport's copper sales include copper it buys** and resells through its rod and refining business.
- **The debt limits are not published.** The 2025 10-K (p143, p144) names limits on total leverage and interest cover but gives no numbers.
- **Restricted cash is not counted in `cash`.** It was 1,208 in 2023 and 888 in 2024. Freeport's own net debt takes off part of it in those years, so ours is higher.

## Mines left out of the map

`mining_data/mines.csv` has up to 8 mines per company, the biggest by rough value of output. These also produce, but are smaller (2025 10-K p36):

| Mine | Share | 2025 production |
|---|---|---|
| Climax, Colorado | 100% | 24 million lb of molybdenum |
| Tyrone, New Mexico | 100% | 32 million lb of copper |
| Henderson, Colorado | 100% | 13 million lb of molybdenum |
| Miami, Arizona | 100% | 9 million lb of copper |

- **The last place was a close call.** Climax's output was worth roughly US$543 million and Freeport's share of El Abra's 487. They are about 10% apart, so El Abra was chosen because Chile wasn't on the list. These are rough figures used only to choose the mines.
- **Grasberg is only partly running.** See its note in `mines.csv`.
