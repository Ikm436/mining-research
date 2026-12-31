# Issues: SCCO

- **All filings come from the company's website.** They replaced third-party copies on 24 December 2026. Every cited annual report and 10-K page carries the same numbers in both versions, and the results releases show the same EBITDA. sec.gov still refuses automated downloads, so nothing was compared with EDGAR.
- **Two versions of the 2025 10-K are on the company's website.** `data.csv` uses the one its SEC filings page links to (April 2026). The February 2026 version has the same numbers.
- **Net debt is published in dollars only for 2021** (2021 10-K, page 114). For 2022 to 2025 `net_debt` is blank, with debt, cash and short-term investments in the notes.
- **No realised prices.** Only average market prices are published. They are in the notes.
- **EBITDA is not in the 10-K.** It comes from annual reports and results releases. The 2022 figure was revised from 5,365.3 to 5,349.2, so 2021 may be on a slightly older basis.
- **Mine copper grades are listed under ore mined**, not ore milled. The tonnages are close, but it is not strictly a head grade.
- **Silver grade covers only IMMSA**, and silver reserves cover only El Arco. Neither matches group silver production.
- **No bank facility, so `undrawn_facilities` is blank.** All the debt is bonds, and the 10-Ks describe no loan it could still draw. Short-term investments (604.6 at the end of 2025) are left out of `cash` and named in its notes.
- **Two interest rates for the 2032 notes.** The 2025 10-K says 5.625% on p123 and 5.250% on p151. Nothing in `data.csv` uses either.

## Mines left out of the map

`mining_data/mines.csv` has every mine that is producing.

- **Not producing, so left out:** Santa Eulalia has been flooded since 2020 and Taxco on strike since 2007 (2025 10-K p37).
- **The main metal at Santa Barbara, San Martin and Charcas is a judgement.** The company publishes their output only as a total (the IMMSA unit). The metal chosen is the one worth most in each mine's resources, using the recovery rates in the 10-K (p84-90) and 2025 prices. They are ordered by ore milled within each metal.
- **Shares:** the company owns 99.998% of Minera Mexico, which holds the Mexican mines (p4). They are shown as 100.
