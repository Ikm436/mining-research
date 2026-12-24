# Issues: FCX

- **Production and reserves are recoverable, not contained.** Freeport does not publish contained production. The unit column says `recoverable`.
- **Grades, unit costs and some other rows are by region, not mine.** Freeport reports operating data for "U.S. copper mines", "South America" and "Indonesia", so those names are in the `asset` column.
- **Molybdenum counts as a main commodity.** SCHEMA.md makes a commodity main if it has its own unit cost, and the two molybdenum mines do. The group figure is blank because no cost is published for by-product molybdenum.
- **Gold has no `unit_cost` rows.** Freeport publishes a co-product cost per ounce for Indonesia, but it is a cost allocation, and its headline treats gold as a credit to copper.
- **Interest paid is net of capitalized interest.** The gross amount paid is not given in the same line.
- **Net debt for FY2022 and FY2023 is in billions**, to one decimal, because the filings give it that way. Other years are in millions.
- **Leach grades** are for ore placed on stockpiles. They are included next to mill grades because much US copper comes from leaching.
