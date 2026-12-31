# Issues: where Mineral Resources doesn't fit the schema

- **Mining Services is not a commodity**, so it has no operating rows. Its revenue is in the profile and it is a large part of group revenue and EBITDA.
- **Unit cost is only published by hub or mine**, so group rows are blank and mine rows hold the figures.
- **Reserves are ore tonnes, not contained metal**, and are not updated every year. FY2022 iron ore, and FY2024 to FY2026 lithium, have no statement. FY2025 iron ore has two statements at different dates, so they are in mine rows and not added.
- **The FY2023 iron ore reserve covers Ken's Bore only**, a deposit not yet producing then. The working hubs had no published reserve.
- **An older Onslow reserve was not used.** The FY2022 results presentation (PDF p30) quotes 537 Mt at 57.3% Fe as at September 2015. It was replaced by a much smaller first reserve in 2023.
- **Group iron ore production for FY2025 is blank.** Yilgarn's figure is in a different filing from the other two hubs.
- **Production is ore or concentrate tonnes, not contained metal.**
- **Head grade is not published** for either commodity.
- **Lithium prices are not on one basis.** 6% equivalent figures are used from FY2025. The FY2024 group figure on that basis (1,682) is higher than every mine's own figure, so the as-sold price is used instead.
- **Lithium chemicals** made from Wodgina ore (FY2023 and FY2024) are left out of production and price.
- **Revenue share is blank.** Dollar figures are published, percentages are not.
- **Capex for FY2025 was regrouped** in the FY2026 report to include equipment later financed. FY2024 was not, so the two years differ in scope.
- **Sources use Weblink**, the document host that MinRes' own announcements page links to. The links redirect to the filing.
- **Equipment on hire purchase moved.** It counts as leases in FY2022 and FY2023, and as debt from FY2024. So `total_debt` jumps and `lease_liabilities` drops in FY2024, but net debt isn't affected.
- **The FY2022 table of when debt falls due looks incomplete.** The filing says it includes interest, but the figures match the amount borrowed.
- **A customer prepayment is not in debt.** It was 600 in FY2024 and 613 in FY2025, was held in payables, and was repaid in FY2026.

## Mines left out of the map

`mining_data/mines.csv` has every mine that is producing.

- **Wonmunna, Pilbara, is left out.** The Pilbara Hub moved from it to Lamb Creek during FY2026 (AR2026 p21).
- **The order of Iron Valley and Lamb Creek:** MinRes reports only the Pilbara Hub, but says Iron Valley was 74% of what it shipped in the June 2026 quarter (Q4 FY26 p5).
