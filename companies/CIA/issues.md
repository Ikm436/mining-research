# Issues: where Champion Iron doesn't fit the schema

- **Net debt is not published.** The value is blank and `notes` lists cash, debt and leases from the balance sheet. Working it out would be a calculated figure.
- **Production is concentrate tonnes, not contained iron.** Contained iron is not published.
- **Reserves are ore tonnes, not contained iron.** From March 2024 the total is my sum of Bloom Lake and Kami, both shown in `notes`. Kami is not yet built.
- **Revenue share is blank.** The company sells one product but doesn't publish a percentage.
- **Capex leaves out advance payments** for rail and port capacity, which are a separate cash flow line. They are in `notes`.
- **Rana Gruber is not included.** It was bought after the March 2026 year-end.
- **No revenue by customer location is published.** The filings only list places it has delivered to, with no amounts or order. `customer_locations.csv` has no rows and `markets` in `about.csv` is blank.
