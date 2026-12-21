WICKHAM STREET EARLY LEARNING, INC. - HR OPERATIONS
Payroll and benefits extracts for the HB-7 review
Prepared by Otis Lane, HR Operations (olane@wickhamstreetlearning.com), 13 July 2026, job ref HRO-2607-118

1. census_2026-07-13.csv
   One row per active employee. Regular and executive staff are listed once they
   have finished their waiting period. Flex and part-time staff are listed from
   date of hire. Names are removed.

   entity             WSEL = Wickham Street Early Learning, Inc.
                      CRS  = Cobble Row Schools LLC
   site, state        center code and work state; NY-HQ is 88 Fulton Street
   region             NYC / LI-WEST (Nassau, Suffolk, Westchester) / UPSTATE /
                      NJ / CT / PA
   staff_class        REG  = regular full-time, scheduled 30 hours or more
                      FLEX = variable hours, no set schedule (sched_hours = 0)
                      PT   = regular part-time, scheduled under 30 hours
                      EXEC = Level E executives
   pay_basis          H hourly / S salaried. For salaried staff the hourly
                      equivalent is annual_salary / 2,080.
   benefit_status     ELIG         offered coverage under HB-7 4.1
                      ELIG-EEONLY  offered coverage under HB-7 4.2
                      ELIG-EXEC    offered coverage under HB-7 4.4
                      NOT ELIG     not offered coverage
                      FLEX status is from the measurement run of 13 July 2026.
                      It gave the same list as last year's run.
   plan, tier         2025-26 election. WAIVED = offered and declined.
   wellness_credit, tobacco_surcharge, spouse_surcharge
                      Y if applied to this month's deduction
   monthly_deduction  what the employee pays per month, all credits and
                      surcharges applied
   waiver_reason      from the waiver form, not verified. NOT STATED = box left
                      blank; we chased these in May and got no reply.
   waiver_credit      monthly amount paid

2. flex_pt_hours_2025-07-14_to_2026-07-12.csv
   26 biweekly pay periods for every FLEX and PT employee. Anyone hired after
   14 July 2025 has rows from their first pay period only and is still in an
   initial measurement period.

   hours_worked       hours on the clock
   paid_leave_hours   vacation, holiday, safe/sick and other paid time off
   unpaid_leave_code  FMLA = approved leave under the federal Family and Medical
                             Leave Act, unpaid by us, whole pay period
                      PERS = personal leave granted by the center, unpaid, whole
                             pay period
                      blank = active in the period

   Regular full-time and executive staff are paid to schedule and are not in
   this file. Centers run 52 weeks a year.
