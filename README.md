# mining-research

Compares 18 listed mining companies over their last 5 reported financial years, using figures taken from their own filings. Every number has a link and a PDF page. Anything not published is left blank, never estimated.

## Companies

| Folder | Company | Folder | Company |
|---|---|---|---|
| ABX | Barrick Mining | LUN | Lundin Mining |
| AEM | Agnico Eagle Mines | MIN | Mineral Resources |
| ANTO | Antofagasta | NEM | Newmont |
| BHP | BHP | NST | Northern Star Resources |
| CIA | Champion Iron | RIO | Rio Tinto |
| EVN | Evolution Mining | S32 | South32 |
| FCX | Freeport-McMoRan | SCCO | Southern Copper |
| FMG | Fortescue | SFR | Sandfire Resources |
| KIO | Kumba Iron Ore | VALE | Vale |

## What each company folder holds

In `companies/<ticker>/`:

- `profile.md`: what it mines, where, what it sells, main risks and how it defines unit cost.
- `data.csv`: one row per number, in the currency and units reported. `SCHEMA.md` defines the columns and metrics.
- `issues.md`: what is missing, what doesn't fit the schema and judgement calls. SFR doesn't have one.
- `pdfs/`: the downloaded filings. Git ignores these, so they are not in the repository.

## Running the scripts

Run these from the top folder. They need Python 3 and nothing else.

```
python3 scripts/validate.py          # check every company against SCHEMA.md
python3 scripts/validate.py BHP RIO  # check only these
python3 scripts/compare.py           # rebuild comparable.csv
python3 scripts/test_validate.py     # tests
python3 scripts/test_compare.py
```

`compare.py` puts all the companies in `comparable.csv` on common units and adds four ratios. It leaves out any company that fails validation. It never converts currencies.

## Before you compare companies

**The same unit doesn't mean the same measure.** Check these columns in `comparable.csv` first:

- `cost_basis`: which cost measure it is (such as C1 or AISC), and whether by-product credits are taken off. Only compare costs with the same basis.
- `basis`: whether tonnes are wet or dry, whether metal is contained, payable or recoverable, and whether net debt includes leases.
- `ratio_warning`: why a ratio's two inputs may not match, for example when EBITDA includes a joint venture that revenue leaves out.

These columns are worked out from the wording in the notes, so a blank warning doesn't prove a ratio is safe. Also check `currency`, `flag` and `notes`, and the company's `issues.md`. Year-ends differ too: see `period_end`.
