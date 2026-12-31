# mining-research

Compares listed mining companies using figures taken from their own filings.

## Rules

- Cover the last 5 reported financial years.
- Use company filings first (annual reports, results, reserve statements).
- Never estimate or fill from memory. If a number can't be found, leave `value` blank and explain in `notes`.
- Keep the reported currency and units. Record the year-end. Don't convert.
- Record how each company defines unit cost, including by-product credits.
- If a figure was restated, use the latest version and note it.
- Finish and save one company before starting the next.
- Write inside `companies/<ticker>/`. Write in `services/` and `mining_data/` only when the task needs it. Don't commit or push unless asked.

## Company folder

- `profile.md`: what it mines, where, what it sells, main risks, how it defines unit cost.
- `data.csv`: one row per number. Columns and metric definitions are in `SCHEMA.md`.
- `pdfs/`: downloaded filings (git-ignored).

A company is finished when `python3 scripts/validate.py <ticker>` passes.
