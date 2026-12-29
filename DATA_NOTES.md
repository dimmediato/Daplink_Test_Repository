# Data notes

All data in `CSVs/` is invented. No figure was copied, scaled or adapted from a real practice.
`Build_Demo_Data.ipynb` rebuilds it exactly (seed 20260101), and this file is written by that notebook.

## From net income to SDE

| Line | 2022 | 2023 | 2024 | 2025 |
| --- | ---: | ---: | ---: | ---: |
| Net income | 103,455.15 | 35,204.62 | -64,887.28 | -25,231.75 |
| Interest expense | 18,640.22 | 16,210.94 | 13,652.38 | 3,891.07 |
| Interest income | -3,120.44 | -2,874.10 | -3,391.27 | -846.05 |
| Depreciation | 31,500.00 | 29,800.00 | 27,400.00 | 8,600.00 |
| Amortization | 12,000.00 | 12,000.00 | 12,000.00 | 3,945.21 |
| Personal expenses | 7,546.00 | 8,215.00 | 7,058.40 | 0.00 |
| One-time items, net | 0.00 | 2,600.00 | 6,400.00 | 0.00 |
| Rent to market | -18,000.00 | -18,000.00 | -18,000.00 | -5,479.45 |
| Owner pay to market | 28,612.02 | 21,923.15 | 7,162.47 | 787.37 |
| Adjusted EBITDA | 180,632.95 | 105,079.61 | -12,605.30 | -14,333.60 |
| Market cost of lead owner | 191,724.00 | 192,542.40 | 193,063.20 | 63,705.20 |
| SDE | 372,356.95 | 297,622.01 | 180,457.90 | 49,371.60 |

2025 covers 120 days. The rules behind each line are in `RAG/Method_Standards.md`.

## Owner pay

Market cost is an invented wage of 180,000 for a full-time dentist, times each owner's share of
full time (Grant Testwell 1.0, Nora Mockridge 0.4), plus employer payroll tax. For 2025 it is
multiplied by 120/365. Payroll tax is Social Security up to the yearly cap plus Medicare.
Unemployment tax is left out to keep the example short. Market cost includes no benefits for a
replacement dentist, so Adjusted EBITDA would be lower if they were expected.

| Year and owner | Wage | Employer tax | Health | Package | Market cost | Adjustment |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2022 Grant Testwell | 191,250.00 | 11,887.12 | 14,400.00 | 217,537.12 | 191,724.00 | 25,813.12 |
| 2022 Nora Mockridge | 74,600.00 | 5,706.90 | 0.00 | 80,306.90 | 77,508.00 | 2,798.90 |
| 2023 Grant Testwell | 187,400.00 | 12,649.70 | 15,600.00 | 215,649.70 | 192,542.40 | 23,107.30 |
| 2023 Nora Mockridge | 70,900.00 | 5,423.85 | 0.00 | 76,323.85 | 77,508.00 | -1,184.15 |
| 2024 Grant Testwell | 176,450.00 | 13,011.72 | 16,900.00 | 206,361.72 | 193,063.20 | 13,298.52 |
| 2024 Nora Mockridge | 66,300.00 | 5,071.95 | 0.00 | 71,371.95 | 77,508.00 | -6,136.05 |
| 2025 Grant Testwell | 56,200.00 | 4,299.30 | 5,900.00 | 66,399.30 | 63,705.20 | 2,694.10 |
| 2025 Nora Mockridge | 21,900.00 | 1,675.35 | 0.00 | 23,575.35 | 25,482.08 | -1,906.73 |

## Every adjustment considered

| Year | Item | Amount | Status | Evidence |
| --- | ---: | ---: | ---: | ---: |
| 2022 | Rent to market | -18,000.00 | accepted | Broker rent opinion |
| 2022 | Personal use of vehicle | 5,396.00 | accepted | Mileage log: 38% personal miles |
| 2022 | Owner's chosen donations | 2,150.00 | accepted | Donation receipts |
| 2022 | Routine legal work | 940.00 | rejected | Recurs every year |
| 2022 | Miscellaneous | 412.18 | rejected | No itemized detail |
| 2022 | Continuing education travel | 1,836.72 | rejected | Required training is a business cost |
| 2023 | Rent to market | -18,000.00 | accepted | Broker rent opinion |
| 2023 | Personal use of vehicle | 5,477.60 | accepted | Mileage log: 41% personal miles |
| 2023 | Owner's chosen donations | 1,825.00 | accepted | Donation receipts |
| 2023 | Lease dispute | 2,600.00 | accepted | Law firm invoice, matter closed |
| 2023 | Miscellaneous | 688.47 | rejected | No itemized detail |
| 2023 | Family trip | 912.40 | accepted | Card statement and itinerary |
| 2024 | Insurance payment for burst pipe | -12,000.00 | accepted | Insurer remittance |
| 2024 | Rent to market | -18,000.00 | accepted | Broker rent opinion |
| 2024 | Personal use of vehicle | 4,658.40 | accepted | Mileage log: 36% personal miles |
| 2024 | Owner's chosen donations | 2,400.00 | accepted | Donation receipts |
| 2024 | Routine legal work | 1,180.00 | rejected | Recurs every year |
| 2024 | Miscellaneous | 295.63 | rejected | No itemized detail |
| 2024 | Burst pipe repair | 18,400.00 | accepted | Contractor invoice and claim file |
| 2025 | Rent to market | -5,479.45 | accepted | Broker rent opinion |
| 2025 | Personal use of vehicle | 1,192.50 | rejected | No mileage log for 2025 |

Vehicle amounts are the account total times the personal share in the log. The 2025 amount was
rejected, and shows what 37.5% would have been. Rent is the amount paid minus an invented market
rent of 114,000 a year.

## Production and collections

Production is the sum of the procedures file. Collections are production times an assumed rate.

| Year | Production | Rate % | Collections |
| --- | ---: | ---: | ---: |
| 2022 | 1,819,722.00 | 93.40 | 1,699,620.35 |
| 2023 | 1,857,741.99 | 91.10 | 1,692,402.95 |
| 2024 | 1,863,339.46 | 88.20 | 1,643,465.40 |
| 2025 | 635,166.69 | 86.10 | 546,878.52 |

## Typed in directly

The other P&L amounts, tax depreciation and Section 179 are set by hand in the assumption cells.
Associate pay is 32% of Sampleton's production and 40% of contractor production. Ordinary
income on the return is worked out from the books, so the two tie.

## Deliberate quirks

| Quirk | Why it is there |
| --- | --- |
| Tara Fauxley, RDH, 2023: visits have a digit missing | The productivity audit should flag exactly this row |
| `IC`, `Unassigned Hygiene` and `Demo Dental Practice` rows | Tests that non-individual records are kept out of headcounts |
| Hygienists show zero collections | Tests that no per-provider collection rate is reported |
| Rent and some owner pay are below market | Tests that adjustments can lower earnings |
| A repair with a matching insurance payment | Tests that one-time income comes out too |
| Adjusted EBITDA is negative in 2024 | Tests that a multiple is refused |
| Section 179 on the return | Tests that it is never added back |
| About 10% of procedure labels are noisy | Something for text cleaning to handle |

## Sample documents

`Sample_Documents/` holds invented PDFs with the same figures as the CSVs. The tax pages are plain
summaries, not tax forms.
