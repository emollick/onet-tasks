Data pull for DUR mid-year round
Raul Tucker, Analytics    8/11/2026

claims_panel_20250801-20260731.csv
  Corvane claims for the 584 panel members, fill dates 8/1/25-7/31/26.
  status  P = paid   X = rejected at the pharmacy (nothing dispensed)
          R = reversal. Same claim_no as the paid line it backs out, negative qty/days.
  I dropped NDC and dollars other than member_paid to keep the size down.
  days_supply is what the pharmacy typed.

HealthCenter_Dispensing_Log_2026.xlsx
  Straight from the three dispensing cabinets, one tab per center. Through 7/31/26.
  They log by badge and person code, not member ID. Crosswalk is in members_panel.csv.
  No days supply field in that system.

members_panel.csv          one row per member. home_site is where the team member works.
prescriber_directory.csv   everyone who wrote a claim in the pull, plus Health Center providers.
Clinical_Extract_2026-08.xlsx
  Labs, vitals, encounters, diagnoses. Labs are whatever came through the two
  reference labs and the hospital feed, so not everybody has them.
NurseLine_Counter_Notes_Feb-Jul2026.pdf
  Printed from the log, also by badge and person code.

Call me if a file won't open.   x4417
