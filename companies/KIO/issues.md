# Issues: where Kumba doesn't fit the schema

- **C1 is not defined** in the reports I read. The figure is the company's headline, but what it includes is unconfirmed.
- **C1 is published only as a whole number**, so small year-to-year changes can't be seen.
- **Head grade was not found.** The reserve report's "feed grade" is the average of the whole reserve, not of ore processed in the year.
- **Production is finished ore tonnes, not contained iron.** Reserves are ore tonnes too.
- **Capex differs from the company's headline.** The value is cash paid. The headline is on an incurred basis and is in `notes`.
- **Revenue share is blank.** Iron ore is the only commodity, but revenue also includes shipping and pricing gains or losses, and no percentage is published.
- **The calculated share moves with price adjustments, not only with sales.** `commodity_revenue` is the "sale of iron ore" line. Group revenue also includes shipping and gains or losses on pricing, so the share runs from 84.8% to 97.5% although iron ore is the only product.
- **2021 uses the results booklet** and later comparatives. The full 2021 financial statements and integrated report did not download.
