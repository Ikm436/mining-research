# Issues: ANTO

- **No contained metal in reserves.** The ore reserve statement gives tonnes and grade only. `reserves` is blank for all metals and years, with tonnes and copper grade in the notes, because SCHEMA.md does not allow backing out a number.
- **Production is payable, not contained.** Antofagasta does not publish contained production. The unit column says `payable`.
- **Revenue share stops after 2023.** The annual reports for 2024 and 2025 have no percentage chart. Dollar revenue by metal is in the notes.
- **Head grades are from the Q4 production reports** and are unaudited. Centinela has one grade for concentrates and one for cathodes, with no combined figure.
- **Los Pelambres 2024 unit cost differs by source.** The annual report says 1.26 and the Q4 production report says 1.27. The annual report figure is used.
- **2021 capex differs by source.** The cash flow statement says 1,773.0 and the financial review says 1,777.5. The cash flow statement is used.
- **EBIT is slightly overstated.** EBITDA includes the share of associates and joint ventures, but the depreciation published covers subsidiaries only.
- **Net debt here is higher than the company's own.** The company takes off its liquid investments as well as its cash (2,193.3 in 2025). `net_debt_calculated` takes off cash only.
- **The undrawn loans are understated for 2024 and 2025.** Only the 500 million USD bank facility is counted. The amounts left on the Centinela project loan and the November 2025 Los Pelambres loan are not published.
- **The debt limits are not published.** The 2025 annual report (p226) names three limits but gives no numbers.
