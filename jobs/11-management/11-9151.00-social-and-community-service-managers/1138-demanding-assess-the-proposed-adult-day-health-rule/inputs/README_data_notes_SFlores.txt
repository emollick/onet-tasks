ADULT DAY HEALTH EXTRACTS - NOTES
Sean Flores, Quality and Data, Eastern Branch Senior Services
Pulled Monday August 17, 2026, 9:15 am

1. participant_census_2026-08-14.csv   412 rows, one per person enrolled on 8/14
   client_id          our number
   center             BRK Brookland, FTD Fort Dupont, CGH Congress Heights,
                      PET Petworth, SHW Shaw
   payer              who pays for the day
   last_assessed      date of the assessment the scores come from
   func, skilled, cog_beh, total
                      domain scores and their sum. Everyone is scored,
                      including private pay and VA (our own nurse does those).
   acuity             level now in force; blank where the payer does not use it
   dementia_dx        Y = diagnosis documented in the chart
   auth_days_wk       days per week in the plan of care
   next_reassess_due  twelve months after last_assessed. Some are past due,
                      we are waiting on the contractor.
   can_stay_later     family survey, June. Y = could leave up to an hour later.

2. attendance_2026-07-06_to_2026-08-14.csv   one row per person per day attended
   30 operating days. An ordinary six weeks: no closures, and census and
   attendance are in line with the year to date.
   time_in, time_out  Brookland, Petworth and Shaw: front-desk kiosk, for
                      everyone. Fort Dupont and Congress Heights: front-desk
                      kiosk for people who come with family or MetroAccess;
                      for van riders, the attendant's tablet, which stamps
                      boarding in the morning and drop-off in the afternoon.
   van_run            FTD and CGH van riders only. Links to the van log.
   blank time_out     missed punch
   claim_status       as of this morning
                        PAID       paid by DHCF
                        SUBMITTED  sent, not yet paid
                        READY      cleared, goes in Wednesday's batch
                        HOLD       missed punch, waiting for proof
                        NB         not billed, under four hours
                        N/A        not a Medicaid day
   Billing tests the four hours on time_in and time_out as they stand.

3. van_log_FTD_CGH_2026-07-06_to_2026-08-14.csv   one row per run per direction
   IN  rows: first pick-up, then arrival at the center
   OUT rows: departure from the center, then last drop-off
   Nobody at either center gets in or out of the building more than a minute or
   two either side of the van times.

For annual figures we use 30 days x 250/30, same as Luis does.
