# RIO: issues

Page numbers are PDF pages. "AR" is the annual report for that year.

## Not found in the filings here

- **2021 copper reserves as metal.** They would be in the full 2021 annual report, which is missing. AR2022 p291 gives only ore tonnes and grade for 2021 (8,673 Mt at 0.61%).
- **Rio Tinto's share of 2021 iron ore and bauxite reserves**, for the same reason. The 100% figures are filled in from AR2022 p287 and p289.
- The other 2021 figures come from the 2021 results release, the 2021 fourth quarter review and comparatives in the 2022 and 2023 annual reports.
- riotinto.com blocks automated downloads, so the PDFs were downloaded by hand. The links in `source_url` were not re-tested.

## Never published, so left blank

- **Head grades** for iron ore and bauxite.
- **Prices** for alumina and bauxite.
- **Unit costs** for Iron Ore Company of Canada and for aluminium, alumina and bauxite.
- **Copper C1 cost by mine**, and the size of the by-product credit.
- **Revenue share as a percentage**, except copper in 2024 (9%, AR2025 p85). Revenue in US dollars is in `notes`.
- **Aluminium, alumina and bauxite sales for 2021 and 2022, one by one.** Only the three together are published (12,439 and 13,790 million, AR2023 p185), so `commodity_revenue` starts in 2023 for them.
- **Aluminium, alumina and bauxite revenue separately for 2021 and 2022.** Only the combined figure is given.

## Where Rio Tinto does not fit the schema

- **Interest paid is net of interest received.** The gross figure is not in the cash flow statement, so this looks low next to companies that report gross.
- **Capex includes intangible assets**, which are not split out.
- **Iron ore cost and price are in mine rows.** The Pilbara and Canada are published separately, so the group rows are blank. BHP's price is in its group row; compare it with Rio Tinto's Pilbara row.
- **Iron ore and bauxite reserves are tonnes of product**, not contained metal. Copper reserves are recoverable metal, not contained.
- **Aluminium is smelted, not mined.** It is included because it is the second-largest source of revenue.

## Judgement calls to check

- **Borates and titanium dioxide are left out on purpose.** The project owner confirmed they are out of scope. Each was also under 5% of revenue every year (at most about 1.5% and 4.3%, using segmental revenue in AR2023 p288, AR2024 p268 and AR2025 p269).
- **Bauxite is kept as "KEEP: major producer"**, although its outside sales were under 5% of revenue. That is my judgement, based on 62.4 million tonnes in 2025.
- **Alumina is kept** because its 2022 share can't be shown to be under 5%: segmental revenue was 5.8% of group revenue, but includes sales to its own smelters.
- **Lithium is left out.** It was 1.6% of revenue in 2025, its first year. Expect to add it as it grows.
- **Gold is left out.** It was at most 3.3% of revenue (2025). BHP's gold is kept because BHP calls itself a major producer.
- **Salt, diamonds, silver and molybdenum are left out** as small.
- **Copper production uses mined copper, Rio Tinto share**, because it is the only basis available for all five years.
- **`partial_year`** is set for 2025 group flows (Arcadium Lithium), 2024 aluminium (larger stakes in Boyne and Tiwai Point), 2023 bauxite (larger stake in Porto Trombetas) and 2025 Simandou output.

## Figures that changed between filings

- **Net profit 2021:** 22,575 first, now 22,597. **2022:** 13,076 first, now 13,048. Both for a change to the tax accounting rules (AR2023 p170).
- **Pilbara unit cost 2022:** 21.3 without COVID-19 costs. AR2023 p35 compares 2023 with a figure that seems to include them.
- **Product groups were reorganised in 2025.** Iron Ore Company of Canada moved into Iron Ore, so segment totals differ between reports. Group figures are not affected.

## Mines left out of the map

`mining_data/mines.csv` has up to 8 mines per company, the biggest by rough value of output. These also produce, but are smaller (Q4 2025 production report p25, p30):

| Mine | Share | 2025 production, Rio Tinto share |
|---|---|---|
| Pannawonica (Mesas A and J), Pilbara | 53% | 15.2 Mt of iron ore |
| Sangaredi, Guinea | 22.95%, but takes 45% of output | 17.0 Mt of bauxite |
| Gove, Australia | 100% | 12.7 Mt of bauxite |
| Porto Trombetas, Brazil | 22% | 2.5 Mt of bauxite |
| Simandou, Guinea | 45% | 1.0 Mt of iron ore, just starting |

- **The last place was a close call.** Pannawonica's output was worth roughly US$1,260 million and Rio's share of Iron Ore Company of Canada's 1,210. They are within about 10%, so Iron Ore Company of Canada was chosen because Canada wasn't on the list. Sangaredi came to about 1,060. These are rough figures used only to choose the mines.
- **Hamersley is one row for 12 mines.** Rio publishes output for the group and for only one mine in it, Yandicoogina (42.8 Mt).
- **Not considered:** borates, titanium, lithium brines, salt and diamonds. They aren't commodities in `data.csv`.

## Debt

- **Undrawn loans in 2024 are unusually high.** 7,000 of the 15,238 is a bridge loan that could only be used to buy Arcadium Lithium. It was drawn and repaid in March 2025.
- **`net_debt_calculated` is higher than `net_debt`.** Rio subtracts easily sold investments and counts the value of currency and interest rate swaps. The project's rule leaves both out.
- **Oyu Tolgoi's project loans are counted in full**, though Rio owns 66% of the mine. Its EBITDA is also counted in full.
