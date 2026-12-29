# Client Record — Demo Dental Practice
**Client-specific. Never shared with another client.**

This practice, its people and its figures are invented for demonstration. Written by
`Build_Demo_Data.ipynb`.

---

## 1. Purpose

The owners asked what the practice earns, seen two ways: by a dentist who buys it and works in it, and
by a group that would hire a dentist to run it. The first is SDE and the second is Adjusted EBITDA
(method §1). Every figure in this record names its measure.

## 2. Sources used

Profit and loss detail and productivity reports for FY2022 to FY2025, tax return figures for FY2022 to
FY2024, and the documents named beside each adjustment. There is no FY2025 return yet, so FY2025 has not
been checked against one. FY2025 covers 120 days.

## 3. Results

| Year | Net income | Adjusted EBITDA | SDE |
|---|---|---|---|
| FY2022 | 103,455.15 | 180,632.95 | 372,356.95 |
| FY2023 | 35,204.62 | 105,079.61 | 297,622.01 |
| FY2024 | -64,887.28 | -12,605.30 | 180,457.90 |
| FY2025 | -25,231.75 | -14,333.60 | 49,371.60 |

A working owner-dentist still gets a positive result every year, but it is shrinking: SDE fell from
372,356.95 in FY2022 to 180,457.90 in FY2024. Adjusted EBITDA fell from 180,632.95 to
-12,605.30 over the same years. Once every dentist is paid at market, nothing was left in FY2024.

## 4. Owner compensation

Grant Testwell, DDS is the lead owner and works full time. Nora Mockridge, DDS works 0.4 of full time. SDE adds back
Testwell's whole package and moves Mockridge to market. Adjusted EBITDA moves both to market
(method §5.2). A negative adjustment means the owner was paid less than market.

### FY2022

Grant Testwell, DDS: package 217,537.12, market cost 191,724.00, adjustment 25,813.12.
Nora Mockridge, DDS: package 80,306.90, market cost 77,508.00, adjustment 2,798.90.

The FY2022 owner compensation adjustment, across both owners, is 28,612.02.

### FY2023

Grant Testwell, DDS: package 215,649.70, market cost 192,542.40, adjustment 23,107.30.
Nora Mockridge, DDS: package 76,323.85, market cost 77,508.00, adjustment -1,184.15.

The FY2023 owner compensation adjustment, across both owners, is 21,923.15.

### FY2024

Grant Testwell, DDS: package 206,361.72, market cost 193,063.20, adjustment 13,298.52.
Nora Mockridge, DDS: package 71,371.95, market cost 77,508.00, adjustment -6,136.05.

The FY2024 owner compensation adjustment, across both owners, is 7,162.47.

### FY2025

Grant Testwell, DDS: package 66,399.30, market cost 63,705.20, adjustment 2,694.10.
Nora Mockridge, DDS: package 23,575.35, market cost 25,482.08, adjustment -1,906.73.

The FY2025 owner compensation adjustment, across both owners, is 787.37.

## 5. Accepted adjustments

- FY2022 Personal use of vehicle, 5,396.00. Mileage log: 38% personal miles.
- FY2022 Owner's chosen donations, 2,150.00. Donation receipts.
- FY2023 Personal use of vehicle, 5,477.60. Mileage log: 41% personal miles.
- FY2023 Owner's chosen donations, 1,825.00. Donation receipts.
- FY2023 Lease dispute, 2,600.00. Law firm invoice, matter closed.
- FY2023 Family trip, 912.40. Card statement and itinerary.
- FY2024 Insurance payment for burst pipe, -12,000.00. Insurer remittance.
- FY2024 Personal use of vehicle, 4,658.40. Mileage log: 36% personal miles.
- FY2024 Owner's chosen donations, 2,400.00. Donation receipts.
- FY2024 Burst pipe repair, 18,400.00. Contractor invoice and claim file.

## 6. Rejected adjustments

These were considered and left out (method §4).

- FY2022 Routine legal work, 940.00. Recurs every year.
- FY2022 Miscellaneous, 412.18. No itemized detail.
- FY2022 Continuing education travel, 1,836.72. Required training is a business cost.
- FY2023 Miscellaneous, 688.47. No itemized detail.
- FY2024 Routine legal work, 1,180.00. Recurs every year.
- FY2024 Miscellaneous, 295.63. No itemized detail.
- FY2025 Personal use of vehicle, 1,192.50. No mileage log for 2025.

## 7. Rent

Testwell owns the building and charges the practice less than market. Moving rent to market lowers
earnings by 18,000.00 in each full year and 5,479.45 in FY2025 (method §5.5).

## 8. Check against the tax return

Book net income ties to ordinary business income on the return for FY2022, FY2023 and FY2024, to the
nearest dollar. The return's depreciation differs from the books and was not used as an add-back. The
return also lists Section 179 amounts, which were not added back either (method §2).

## 9. Open items

These could change the figures if better records arrive.

### 9.1 FY2025 mileage log

Without a log, no personal vehicle use was accepted for FY2025. A log would support a small add-back.

### 9.2 Dependence on the associate

Ines Sampleton, DMD, is not an owner. Her share of dentist production rose from 31.0% in FY2022 to
39.3% in FY2024. Associate and contractor pay was 192,094.42 in FY2024. Her contract was not
supplied, so its notice and non-compete terms are unknown (method §8).

### 9.3 FY2023 visit count

Tara Fauxley, RDH shows 139 visits in FY2023. That does not agree with her own production and average
fee, so a digit was probably lost. It is reported, not repaired, and does not affect earnings.

### 9.4 Provider record types

Three names in the productivity export are not individual clinicians: Demo Dental Practice is the practice
itself, IC is independent contractor work, and Unassigned Hygiene is production not credited to anyone.
They count in practice totals but not in headcounts or per-provider averages (method §7).
