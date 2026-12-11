# Nashville State Grant Awards - Where the Recorded Dollars Sit, FY 2016 - FY 2024 (Machine Readable brief, 2026-12-11)

Analysis of Metro Nashville's Schedule of State Grant Awards 2015-Present (734 grant award lines, fiscal years FY 16 through FY 24 as recorded, pulled 2026-12-11): how recorded expenditures concentrate by fiscal year, program title, and recorded grantor and department name strings, how much is recorded as passed through to subrecipients, and how the state schedule compares with the federal schedule published 2026-12-10. All expenditure figures use the per-line Expenditures_Distributions as their basis. Grantor and department rankings are by recorded name string exactly as published, with no merging of spelling variants; the pass-through field is a text field in the service and is parsed as documented in the audit.

## Contents
- brief-draft.md - the brief
- stats.json - every figure in the brief
- sources.md - per-figure source audit
- verification.md - pre-flight audit record, methods checklist, verification ledger, story gate
- reviewer-notes.md - thesis (recorded before analysis) and challenge list
- charts/ - four data charts (matplotlib)
- hero.png - generated illustration with composited headline (composited by the parent run from hero-headline.txt)
- code/ - pull_data.py, audit.py, build_stats.py, charts.py, verify_independent.py, hero_composite.py
- data/ - state_grants_raw.csv and state_grants_raw.csv.gz (734 rows), audit_output.txt, pull_log.json, verify_independent_output.json

## Dependencies (matches code imports, sync gate section 10.3)
- pull_data.py: requests (plus standard library json, time, csv, os)
- audit.py: pandas, numpy (plus standard library json, collections, re)
- build_stats.py: pandas, numpy (plus standard library json, collections)
- charts.py: matplotlib (plus standard library json, textwrap)
- verify_independent.py: standard library only (csv, json, collections, statistics)

## Reproduce
python3 code/pull_data.py && python3 code/audit.py && python3 code/build_stats.py && python3 code/verify_independent.py && python3 code/charts.py

## License
Brief text and derived data products: CC BY 4.0 (see LICENSE). Underlying records are Metro Nashville government open data.

## Reuse and citation
Please cite: Machine Readable, "Nashville state grant awards: one $65 million line is 17.65 percent of the $368.2 million schedule" (2026-12-11)

Part of Machine Readable: https://adowlen.github.io/machine-readable/
