Anita,

The deploy and rollback scripts for KEDW-0042 are ready for Cynthia to run on the test server Monday.

**What it adds**
- **Dimensions:** unit, route, fault, ticket profile, ticket text and time of day. The existing date, branch, customer, building, contract, employee and pay type dimensions are reused.
- **Facts:** tickets, labor lines, faults listed on tickets, and units under contract at each month end.
- **Views:** 14 new `rpt` views. Contract review reads the existing invoice lines alongside the new tables.

The load rules are in the script comments. The header lists which tables feed each report.

**How I tested it**
- I ran it on an empty PostgreSQL 16 copy built from your baseline, then loaded the June files with throwaway load code that isn't in the scripts.
- All ten reports ran as `kedw_reader`. I checked callbacks, response time, time out of service, repeats, faults and hours against a separate calculation from the files, and they matched.
- Deploying twice, or without 0041, stops with a clear message. Rollback returned the copy to exactly where it started.
- The accounting and payroll dimensions held stand-in rows, so matching to real customers, contracts and employees is untested.

**History LiftLog can't give us**

LiftLog keeps only current values, so please ask Samuel for these before Cynthia loads the old tickets:
- **Routes:** who was mechanic and superintendent on each route since January 2024. Without it, old calls show today's people.
- **Modernized units:** what was there before. 64 units have a modernization year of 2024 or 2025, and their earlier calls would show the new equipment.
- **Month-end unit lists, July 2025 on:** the callback rate needs them, and there is no landing table for them.

**Questions for Samuel and Aisha**
1. If a second call comes in while the first is still open, is it a repeat? I assumed not, unless an earlier callback on that unit closed within the past 30 days. Four June calls came in this way.
2. Do voided PM tickets count as visits due? I assumed not, since LiftLog voids only duplicates and mistakes.
3. Should calls on out-of-contract units count in the callback rate? Their definition includes them, so I kept them. June's files have 11. They have no contract, so in the contract type breakdown they have no units to divide by.
4. Do PM tickets from the old board have scheduled dates? The three old-board tickets in the sample, all repairs, don't. If the PMs don't either, PM completion can only start in March 2025.

The first two answers change only the repeat-callback load rule or one column definition.

After go-live, save the unit, route and month-end tables before any rollback, because that history can't be reloaded.

Files are in output/:
- KEDW-0042_service_deploy.sql
- KEDW-0042_service_rollback.sql
