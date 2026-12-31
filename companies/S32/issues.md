# S32: issues

Page numbers are PDF pages. "AR" is the annual report for that year.

## Not found in the filings here

- **Cerro Matoso, FY2026 (July to November 2025):** price, unit cost and grade. The December 2025 quarterly or half-year report may have them. Production (15.0 kt) is in the FY2026 results release.
- **Illawarra coal, FY2025 (July and August 2024):** production, price and unit cost. The September 2024 quarterly may have them.
- south32.net blocks automated downloads, so the PDFs were downloaded by hand. `source_url` uses the address each file was downloaded from. The links were not re-tested.

## Where South32 does not fit the schema

- **Revenue share is blank except copper in FY2026.** Other years give shares of EBITDA only. The FY2026 report gives 15% for copper, 68% for alumina and aluminium together, and 11% for zinc, lead and silver together (AR2026 p97). Revenue by operation is in `notes`.
- **`commodity_revenue` is left out, so there is no calculated revenue share.** South32's sales by operation include its share of equity accounted mines, such as Sierra Gorda and the manganese mines. Its statutory revenue leaves those out, so the sales don't match it and a share would be wrong.
- **Unit costs are by operation.** Group rows are filled only where one operation is the whole commodity: copper, nickel and coal.
- **Sierra Gorda and Cannington costs are per tonne of ore**, for all their metals together. Cannington's is listed under silver as a mine row; that is a choice, not a silver cost.
- **Reserves of copper, nickel, silver and lead are blank.** South32 publishes ore tonnes and grade, not contained metal. Both are in `notes`.
- **Reserves of manganese, bauxite and coal are tonnes of ore or product**, not contained metal.
- **Manganese production is wet tonnes of ore.** Contained manganese is not published.
- **Head grade is blank for manganese, alumina, aluminium and coal.** For manganese only the grade of ore sold is given; it is in `notes`.
- **Aluminium is smelted, not mined.** It is included because it is the largest source of revenue.

## Judgement calls to check

- **Lead is kept as "KEEP: major producer"** because South32 calls Cannington one of the world's largest producers of silver and lead (AR2026 p18). Lead sales volume times price is about 2% of underlying revenue.
- **Silver is kept** because Cannington's sales volume times price is about 7% of underlying revenue in FY2026. South32 does not publish this figure.
- **Zinc is left out.** Volume times price is about 1% to 2% of underlying revenue each year. South32 says only that its Taylor project "has the potential to be" one of the largest zinc producers (AR2024 p11). Add it if Taylor matters to the comparison.
- **Molybdenum, gold and energy coal are left out.** Volume times price is under 2% each. South32 puts gold at 0.8% of revenue over FY2024 to FY2026 (AR2026 p106).
- **"Steelmaking coal"** is used to match BHP. South32 says metallurgical coal.
- **`partial_year`** is set for Sierra Gorda in FY2022, Mozal's change in ownership in FY2022, Illawarra in FY2025 and Cerro Matoso in FY2026.

## Figures that changed between filings

- **Revenue FY2023:** 7,429 first, now 5,646, to exclude Illawarra.
- **Revenue FY2024:** 5,479 first, now 4,923, to exclude Cerro Matoso.
- **Revenue FY2022 was never restated**, so it still includes both.
- **Sierra Gorda reserves at 30 June 2026** (627 Mt plus stockpile) were replaced on 25 August 2026 by an estimate about 61% higher, roughly 1,100 Mt (AR2026 p25, p243).

## Mines left out of the map

`mining_data/mines.csv` has every mine that is producing. None were left out.

- **The order is partly a judgement.** South32 doesn't publish output for Mamatwan and Wessels separately, and doesn't sell its bauxite, so bauxite has no published value and comes last.

## Debt

- **Part of the cash belongs to part-owned mines.** South32 holds it for them and owes it back, so the same amount is in `cash` and `total_debt` (379 million in FY2026). Net debt isn't affected.
- **Businesses sold later are in some balances but not in EBITDA.** FY2023 debt and leases include Illawarra coal, while FY2023 EBITDA was restated to leave it out. FY2024 balances still include Cerro Matoso.
- **FY2025 `net_debt_calculated` differs from `net_debt`** by the 80 million of cash in Cerro Matoso, which was held for sale.
