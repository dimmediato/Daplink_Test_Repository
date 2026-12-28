# Data notes

All data in `CSVs/` is invented. No figure was copied, scaled or adapted from a real practice.
`Build_Demo_Data.ipynb` rebuilds it exactly (seed 20260101), and this file is written by that notebook.

## How normalized earnings are calculated

Net income + P&L add-backs + tax add-backs

| Year | Net income | P&L add-backs | Tax add-backs | Normalized earnings |
| --- | ---: | ---: | ---: | ---: |
| 2022 | 12,418.36 | 22,738.90 | 13,100.00 | 48,257.26 |
| 2023 | -51,906.72 | 18,743.02 | 10,005.00 | -23,158.70 |
| 2024 | -97,340.15 | 8,578.53 | 6,160.00 | -82,601.62 |
| 2025 | -58,274.91 | 1,514.29 | none | -56,760.62 |

2025 covers 120 days and has no tax return.

## Where each input comes from

**Owner excess compensation.** Wage minus market rate, never below zero. The market rate is an
invented 180,000 per full-time dentist, multiplied by each owner's FTE
(Grant Testwell 1.0, Nora Mockridge 0.4) and by 120/365 for 2025.

| Year | Grant Testwell: wage | Nora Mockridge: wage | Grant Testwell: market rate | Nora Mockridge: market rate | Grant Testwell: excess | Nora Mockridge: excess |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2022 | 191,250.00 | 74,600.00 | 180,000.00 | 72,000.00 | 11,250.00 | 2,600.00 |
| 2023 | 187,400.00 | 70,900.00 | 180,000.00 | 72,000.00 | 7,400.00 | 0.00 |
| 2024 | 176,450.00 | 66,300.00 | 180,000.00 | 72,000.00 | 0.00 | 0.00 |
| 2025 | 56,200.00 | 21,900.00 | 59,178.08 | 23,671.23 | 0.00 | 0.00 |

**Automobile.** The personal share is 25% of the full expense. That share is a convention.

| Year | Full expense | Personal 25% |
| --- | ---: | ---: |
| 2022 | 14,200.00 | 3,550.00 |
| 2023 | 13,360.00 | 3,340.00 |
| 2024 | 12,940.00 | 3,235.00 |
| 2025 | 3,180.00 | 795.00 |

**Production and collections.** Production is the sum of the procedures file. Collections are
production times an assumed rate. Credit is collections plus other income, and Debit is
Credit minus Net.

| Year | Production | Collections | Rate % | Other income | Credit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2022 | 1,819,722.00 | 1,699,620.35 | 93.40 | 3,120.44 | 1,702,740.79 |
| 2023 | 1,857,741.99 | 1,692,402.95 | 91.10 | 2,874.10 | 1,695,277.05 |
| 2024 | 1,863,339.46 | 1,643,465.40 | 88.20 | 3,391.27 | 1,646,856.67 |
| 2025 | 635,166.69 | 546,878.52 | 86.10 | 846.05 | 547,724.57 |

**Everything else.** Net income, contributions, legal, miscellaneous, travel, depreciation and
Section 179 are typed in directly in cell 3 of the notebook.

## Deliberate quirks

| Quirk | Why it is there |
| --- | --- |
| Tara Fauxley, RDH, 2023: visits have a digit missing | The productivity audit should flag exactly this row |
| `IC`, `Unassigned Hygiene` and `Demo Dental Practice` rows | Tests that non-individual records are kept out of headcounts |
| Hygienists show zero collections | Tests that no per-provider collection rate is reported |
| `none`/`NA` in 2025 | Tests that a missing line is not treated as zero |
| About 10% of procedure labels are noisy | Gives the SQL and regex cleaning something to clean |
| Losses from 2023 on | Tests that a multiple is refused on negative earnings |
