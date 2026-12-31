# Barrick: things that don't fit cleanly

1. **The headline EBITDA changed.** FY2021 and FY2022 reports led with adjusted EBITDA, including partners' share. Since 2023 the headline is attributable EBITDA, without it. `data.csv` uses attributable for all 5 years (flagged `restated` for the first two). `SCHEMA.md` asks for the headline figure, but the adjusted one in `notes` compares better with other companies.
2. **Revenue share is blank in every year.** No percentage is published. Gold and copper sales in dollars are in `notes`.
3. **Group grades are blank in every year.** Mine rows cover the main mines only.
4. **Barrick and Newmont share mines.** Nevada Gold Mines (61.5% / 38.5%) and Pueblo Viejo (60% / 40%) appear in both companies. Attributable production and reserves don't overlap, but Barrick's revenue, cash flow and capex include Newmont's share.
5. **Capex includes capitalised interest** (15 to 55 million a year). It is inside the published cash flow line, so it is not taken out.
6. **EBIT is understated.** Depreciation is published only at 100% of the mines, while the headline EBITDA leaves out partners' share. For a matching pair, use the adjusted EBITDA including partners in the `ebitda` notes.
7. **No revenue by customer location is published.** The geographic table (annual report 2025, p103) is by where the mines are. `customer_locations.csv` has no rows and `markets` in `about.csv` is blank.

## Gold production by mine

- **All figures are Barrick's share.** They add up to the company total in every year.
- **Nevada Gold Mines is split into its mines here.** Newmont, which owns the other 38.5%, reports it only as a whole.

## Mines left out of the map

`mining_data/mines.csv` has up to 8 mines per company, the biggest by rough value of output. These also produce, but are smaller (2025 Annual Information Form p23, p24):

| Mine | Share | 2025 production, Barrick share |
|---|---|---|
| Bulyanhulu, Tanzania | 84% | 153 koz of gold |
| Phoenix, Nevada | 61.5% | 109 koz of gold |
| Porgera, Papua New Guinea | 24.5% | 92 koz of gold |
| Zaldívar, Chile | 50% | 37 kt of copper |
| Jabal Sayid, Saudi Arabia | 50% | 32 kt of copper |
| Loulo-Gounkoto, Mali | 80% | 29 koz of gold |

- **Loulo-Gounkoto would normally be on the list.** It was suspended for most of 2025. Barrick expects 260 to 290 koz in 2026, which would put it ahead of Veladero.
- **The last place wasn't close.** Veladero made 230 koz and the next gold mine 153 koz.
- **Barrick's record for Goldstrike in the US mine register is in the wrong place,** at Carlin town. The point for Carlin uses El Nino, an underground mine that is part of Goldstrike.
