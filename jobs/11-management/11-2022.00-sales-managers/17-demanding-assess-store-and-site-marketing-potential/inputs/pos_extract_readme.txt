POS SALES EXTRACT - README
Stillwater Boot & Workwear, Inc.   Ethan Rahman, Retail Systems   2026-02-03
File: pos_sales_by_zip_2022_2025.csv     Run ID: RX-20260203-02

One row = one store, one customer ZIP, one channel, one calendar quarter.

fiscal_year     2022 to 2025. Same as the calendar year.
quarter         1 to 4
store_no        See the store list. Store 109 opened 2022-01-03, 110 on
                2024-04-01, 111 on 2024-10-01.
customer_zip    Five digits. Required field. The register will not close a
                sale without one.
                  WALK-IN   asked and keyed by the associate at the register
                  VOUCHER   home ZIP, filled in from the employer's roster when
                            the voucher is scanned
                  TRUCK     ZIP of the work site visited
channel         WALK-IN, VOUCHER, TRUCK
transactions    Count of receipts
net_sales       Dollars after returns, discounts and coupons, before tax

Online orders are not in this file. They ship from the distribution center and
came to 4% of company sales in 2025.
Totals for 2025 agree with the store results from Finance.
Drive times in drive_times_minutes.csv are one way, weekday midday, from the
population center of each ZIP. They came from the mapping service on 2026-01-19.
