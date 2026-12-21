ZPMI MARKET & RESOURCE MONITORING
Extract notes for the January 2026 Monitor
Elijah Fuller, data manager            run: Sun Jan 18, 2026, 23:40

1. landing_tickets_2017-2026.csv       30,453 lines
   Every ticket line in the database at run time, 2017-18 opener to Jan 18, 2026.
   One line per grade per ticket.

   ticket_no       receiver ticket number
   rev             0 = as first entered, 1 = amended
   status          F = final    S = superseded by a later rev    V = void, reissued under another number
   season          fishing season
   vessel          boat code
   receiver        receiver code (see reference tables)
   ticket_form     E = electronic   P = paper, keyed here when it reaches us
   landing_date    date landed
   date_received   date the ticket entered the database
   grade           SEL / MED / LGE
   lobsters        count
   pounds          round weight, lb
   price_per_lb    dollars paid. 0.00 = not sold (crew / home)

   Use status F only. S and V are kept for the audit trail.

2. trap_logbook_2017-2025.csv          10,002 trips
   One line per trip. Through Dec 31, 2025. January pages come in with the February batch.
   December pages for V122 and V128 have not been turned in.

   log_no, season, vessel, haul_date
   area            fishing area
   traps_hauled    traps pulled on the trip
   nights_soaked   nights since the gear was last hauled. A few are blank on the page.
   legal_kept      legal lobsters kept, count
   shorts_released undersize lobsters put back, count
   ticket_no       landing ticket for the trip. Blank = nothing landed.

3. ballast_point_bottom_temp_daily.csv
   Daily mean bottom temperature, deg C, from the Ballast Point mooring loggers.
   Short gaps are service outages. See the mooring log.

4. monitor_reference_tables.xlsx
   Seasons and deflator, areas, receivers, grades, boats.

Questions to me, x214.
