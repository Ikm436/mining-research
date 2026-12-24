# Issues: SCCO

- **Filings come from other hosts.** The company's website and sec.gov both refused automated downloads, so `data.csv` links to copies on AnnualReports.com, MineDocs and Boardroom Alpha. These were not compared with the originals.
- **2021 10-K not found.** 2021 figures come from the 2021 annual report and the prior-year columns of the 2022 and 2023 10-Ks.
- **No dollar net debt.** The company defines net debt but publishes only a ratio, and only in some years. `net_debt` is blank, with debt, cash and short-term investments in the notes. For 2021 those parts do not reproduce the published 27.1% ratio.
- **No realised prices.** Only average market prices are published. They are in the notes.
- **EBITDA is not in the 10-K.** It comes from annual reports and results releases. The 2022 figure was revised from 5,365.3 to 5,349.2, so 2021 may be on a slightly older basis.
- **Results releases are web pages.** They have no PDF pages, so `page` is 1.
- **Mine copper grades are listed under ore mined**, not ore milled. The tonnages are close, but it is not strictly a head grade.
- **Silver grade covers only IMMSA**, and silver reserves cover only El Arco. Neither matches group silver production.
- **2021 copper reserves use a different unit** (thousand tons; later years are million lb). Not converted.
- **2021 molybdenum reserves are a sum** of five mine figures shown as prior-year numbers in the 2022 10-K.
