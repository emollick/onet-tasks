DIG TICKET SCREENING ROUTINE (DP-14)
====================================

TO RUN IT
1. Put these files in one folder:
     water_transmission_mains.json, sewer_interceptors.json, structures.json
     CIP_asbuilt_posting_log.xlsx   (this week's copy, from Mr. Myers)
     the week's ticket file, for example tickets_2026-08-17_2026-08-21.csv
2. Open a command window in the screening_routine folder and type:

     python screen_tickets.py C:\tickets\tickets_2026-08-17_2026-08-21.csv --facilities C:\tickets --out C:\tickets\results

It takes a few seconds and writes three files to the --out folder:
     screening_results_<week>.csv   one row per live ticket
     desk_map_<week>.html           the map page. Open it in Edge or Chrome.
     run_log_<week>.txt             what was read and what to check

If something is missing or cannot be trusted, the run says STOPPED and writes nothing.
It needs shapely 2.0 or later, pandas, openpyxl and pyproj. It does not use the internet.

BEFORE CLEAR TICKETS ARE ANSWERED, READ THE RUN LOG
  - "Built but not posted" lists new pipe that is in the ground but not in GIS, and how
    much of it was screened. For a project under construction the laid stations come from
    the Notes column of the posting log, so that note must be current. Hubbell (CIP-1431)
    restarts after Labor Day and Ryan Rd (CIP-1444) mobilizes September 14.
  - The last part lists CLEAR tickets with a remark the routine does not know.

TO CHANGE A DISTANCE
Open settings.ini in Notepad, change the number, save, run again. The distances are DP-14
distances and need Field Operations' approval. Try a change on last year's tickets first:

     python backtest.py C:\tickets\ticket_history_2025-08_2026-07.csv --facilities C:\tickets --damage C:\tickets\damage_log_2025-08_2026-07.xlsx

TICKETS RE-DATED FROM AN EARLIER WEEK
A date change comes without a drawing. If the drawing was sent in an earlier week, add that
week's file and the routine will find it. Without it the ticket is marked REVIEW.

     ... --earlier C:\tickets\tickets_2026-08-10_2026-08-14.csv

HOW IT DECIDES
  1. Keeps the latest revision of each ticket, whatever order the rows are in. Drops
     repeats and cancelled tickets.
  2. Measures in ground feet from the outside face of each pipe or structure to the work
     area. Pipe widths, strip widths and point radii are all allowed for.
  3. LOCATE if any facility is within the distance for the way its position was recorded.
  4. Otherwise REVIEW if the position of a nearby pipe is not known; the caller says the
     digging goes beyond the drawing; the drawing and the address disagree; the drawing or
     ticket is faulty; or it is an emergency.
  5. Otherwise CLEAR.
DISTANCE_FT is to the facility that decided the ticket, or to the nearest one if none did.
It is 0.0 when the facility touches the work area. FACILITY_ID is a CIP number for pipe
that is not in GIS yet.

THE MAP PAGE
Desk decisions are kept in the browser on that computer. Save decisions writes them to a
file that opens in Excel. Load decisions adds the other technician's file. The page does
not answer the excavator. That still goes out from the ticket system.
