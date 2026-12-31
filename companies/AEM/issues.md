# Agnico Eagle: things that don't fit cleanly

1. **Four sources are SEC web pages without page numbers** (22 rows). For these, `page` in `data.csv` is the page of the PDF saved by hand in `pdfs/`. Saving the web page again could give different page numbers.
   - `SEC2022_AIF.pdf` (174 pages): FY2022 information form, used for the nine FY2022 mine grades
   - `SEC2023_MDA.pdf` (125 pages): FY2023 management discussion, used for FY2021 adjusted EBITDA, the blank FY2022 group grade and the blank FY2021 to FY2023 revenue shares
   - `F2022.pdf` and `F2023.pdf`: the full FY2022 and FY2023 filings. The links are to the accounts inside them, used for the dates debt was due and the undrawn bank facility
2. **FY2022 production is printed two ways.** AR2024 p17 says 3,155,007 oz; every other table says 3,135,007, which is used.
3. **FY2021 rows don't all cover the same mines.** Production includes Hope Bay (56,229 oz); AISC excludes it. Reserves are before the Kirkland Lake merger.
4. **Canadian Malartic grades for FY2021 and FY2022 are for the whole mine,** although the company owned half.
5. **Revenue share is blank in every year.** No percentage is published for gold alone, only for gold and silver together (99.0% to 99.6%).
6. **`partial_year` could not be shown on some FY2021 rows,** because `restated` takes priority. The notes explain both.
7. **No revenue by customer location is published.** The geographic table (annual report 2025, p140) is by where the mines are. `customer_locations.csv` has no rows and `markets` in `about.csv` is blank.
8. **The debt limits are not published.** The 2025 annual report (p124) names two limits, on net debt to capitalization and net debt to EBITDA, but gives no numbers.

## Gold production by mine

- **The mines add up to the company total in every year.**
- **La India has no 2025 row.** It made 4,539 oz from old leach pads, which the company left out of its own total (AR2025 p66).
- **Detour Lake, Macassa and Fosterville start in February 2022,** when they were bought. What they made before that isn't Agnico's.

## Mines left out of the map

`mining_data/mines.csv` has up to 8 mines per company, the biggest by production. These also produce, but are smaller (AR2025 p84-88):

| Mine | Share | 2025 production |
|---|---|---|
| Goldex, Quebec | 100% | 125,501 oz of gold |
| Pinos Altos, Mexico | 100% | 81,734 oz of gold |

- **The last place wasn't close.** Fosterville made 160,522 oz, 28% more than Goldex. So Mexico isn't on the map.
