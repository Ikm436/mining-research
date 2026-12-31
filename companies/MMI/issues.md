# Issues: where Metro Mining doesn't fit the schema

- **Unit cost is blank for 2022 to 2025.** Metro gives site cost by quarter, and no figure for the year. We don't average quarters. The quarterly figures are in the notes.
- **Average price is blank for 2024 and 2025** for the same reason.
- **The 2021 margin is too high.** The price includes ocean freight and the unit cost doesn't. The calculated margin carries a warning.
- **Tonnes are wet tonnes of bauxite.** The aluminium or alumina inside isn't published. The alumina grade of the reserves is in the notes.
- **`revenue_share` is blank.** No percentage is published, but bauxite is the only product.
- **2021 debt has two sizes.** Metro had borrowed 42,258 thousand and uses that for its own net debt. The balance sheet shows 35,763 thousand after changes to the loan terms. `total_debt` uses the balance sheet, so `net_debt_calculated` is lower than the company's figure would be with leases added.
- **2022 net debt was restated** from 25,976 to 26,375 thousand.
- **Debt due dates say they include interest**, but the amounts are almost the same as the balance sheet. Future interest looks to be left out in practice.
- **`undrawn_facilities` for 2024 is in US dollars** (thousand). The filing gives no Australian dollar figure.
- **No loan limits are published** for the Nebari loan, so `covenants` is blank in `lending_terms.csv`.
- **Reserves at the end of 2021** come from an announcement of June 2022. The 2021 annual report shows an older estimate of 98.7 Mt.
- **Other financial liabilities are left out of debt** (20,825 thousand in 2025). They are mostly royalties owed and insurance paid in instalments.
