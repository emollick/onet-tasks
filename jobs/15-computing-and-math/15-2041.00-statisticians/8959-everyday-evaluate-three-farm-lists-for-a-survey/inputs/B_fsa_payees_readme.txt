B_fsa_payees_2023-2024.csv
Linh Tidwell, Quartzite Ag Surveys, 11/24/2025 (link_id added 1/2/2026)

WHAT IT IS
USDA Farm Service Agency farm program payments, calendar years 2023 and 2024,
from the public payment files. Payees whose FSA county is Lake, Lincoln,
McCook, Minnehaha, Moody or Turner. I added up the payments so there is one
row per payee name and address. 4,496 rows. No charge and no limits on use.

COLUMNS
payee_no       ours, for tracking
county_fips    state + county of the FSA office that keeps the farm records
county_name
payee_name     person or entity that was paid, as FSA has it
address, city, state, zip    where the payment was mailed
arc_plc_usd    Agriculture Risk Coverage / Price Loss Coverage, 2 years
crp_rent_usd   Conservation Reserve Program annual rent, 2 years
disaster_usd   disaster and emergency programs (ERP, LFP, ELAP etc.), 2 years
link_id        operation link, see study sheet

THINGS TO KNOW
- A payee is not a farm. Husband and wife, an LLC and a trust can each be paid
  on the same ground. Where I could tell, they share a link_id.
- Landlords on crop-share leases get their share of ARC/PLC. CRP rent goes to
  whoever holds the contract, often an owner who does not farm.
- Someone who did not sign up, or whose farms did not trigger a payment in
  either year, is not in here.
- FSA does not give out phone numbers, and there are no acres in the file.
- 2025 payments were not posted yet when I pulled this.
