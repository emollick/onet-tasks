# Rate Quote & Pickup regression: changes for 26.9

Against the local build (26.9.0-b412): **89 passed, 1 skipped** (RQ-2240). Before: 45 failed, 2 passed, 3 skipped.
Not yet run against QA.

## Updated

| Ticket | What changed in the suite |
|---|---|
| RQ-2101, RQ-2102 | Quote calls go to `/v3/quotes` with a bearer token, renewed before it expires. Pickups keep the X-API-Key. |
| RQ-2115 | Requests use the v3 field names and send no class. In the CSV, `class` is replaced by `exp_class`; `exp_break` and `exp_deficit` are new. |
| RQ-2120, RQ-2121 | All 25 remaining priced cases and both two-class tests re-priced on 500-L, $109.00 minimum, 28.50% fuel. |
| RQ-2126 | Q-019 (100 in) and Q-025 (96 in) now carry OVL $125.00. Q-020 (150 in) goes to $240.00. |
| RQ-2131 | `test_over_maximum_weight` now refuses exactly 10,000 lb. |
| RQ-2134 | Amounts checked as strings, charge by charge (`exp_accessorial` lists each one). New quote number format. `..._30_days` is now `..._15_days`. |
| RQ-2140 | Quote refusals checked as 422 (401 for sign-in) and by error code, not wording. |
| RQ-2147 | Pickup window tests moved from 60/59 to 120/119 minutes and renamed `..._two_hours`. |
| RQ-2188 (fixed) | Q-003 and Q-017 are off hold. $109.00 x 28.50% = $31.065, so both still land on the half cent. |
| No ticket | Dates are worked out from today in `conftest.py`. Nothing to bump. Weekends only, as QA carries no holidays. |

## Retired

| Ticket | Test | Why |
|---|---|---|
| RQ-2120, RQ-2131 | Q-014, M10M break, 12,400 lb | The break is gone and the weight is refused. Number not reused. |
| RQ-2115 | `test_class_required`, `test_class_not_in_nmfc_list` | Class can no longer be sent. |

## Added

| Ticket | Test |
|---|---|
| RQ-2101 | v2 quotes return 410, create and retrieve |
| RQ-2102 | Token issued for 900 seconds; wrong secret, bad token, no token on retrieve, and API key on v3 all refused |
| RQ-2115 | All 12 density steps, at and just under; Q-027 and Q-028 price classes 65 and 85; class refused; dimensions required on every line |
| RQ-2126 | Q-029 to Q-032: 95, 143 and 144 in, and height as the longest side; OVL charged once per shipment |
| RQ-2120, RQ-2131 | Q-033 prices 9,999 lb; 10,000 lb split across two lines is refused |
| RQ-2134 | Order of the charges list |
| RQ-2140 | Required fields, unknown account, unknown quote number, weekend ship date |

## On hold

| Ticket | Test | Until |
|---|---|---|
| RQ-2240 | `test_cancel_twice_refused` | 26.11. The local build still returns 200 on the second cancel. |

## For the review

- **Prices** were calculated from Ann's workbook, separately from the service, then compared with it. They agree.
- **The freight is unchanged** in the 25 cases kept. Density moves 14 of them to a different class, e.g. Q-001 from 70 to 92.5, so some descriptions changed.
- **Rate coverage:** the suite prices about 30 of the 260 lane/class/break rates, so a wrong rate elsewhere would not turn the nightly red. I checked all 260 once on the local build and they match the workbook.
- **Not covered:** a token expiring (needs a 15-minute wait); RQ-2203 (portal) and RQ-2251 (printout), which this API suite cannot see.
- **Possible defect, no ticket yet:** a v3 quote with `origin` or `destination` present but no `postalCode` returns LANE_NOT_SERVED. The notes and spec point to FIELD_REQUIRED. No test added until Elijah confirms which is right.
- **Nightly job:** if it overrides `RATEQUOTE_API_KEY`, it may also need `RATEQUOTE_CLIENT_ID` and `RATEQUOTE_CLIENT_SECRET`. The defaults are the sign-in from the release notes, for QA and local.
