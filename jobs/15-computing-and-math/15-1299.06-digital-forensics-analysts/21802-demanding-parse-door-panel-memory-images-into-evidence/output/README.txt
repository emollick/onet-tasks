PANEL EVENT TABLES - HOW TO RUN THE SCRIPT
Job CPS-26-03318, Drydock Avenue terminal

WHAT YOU NEED
  Python 3.8 or later. Nothing else is installed, and no network is used.
  Two files from this delivery, in one folder:
      panel_events.py
      drydock_settings.json
  The files Reserved Channel supplied, unchanged, in another folder:
      the five panel images (.bin)
      Panel_Image_Collection_Record.xlsx
      Door_Panel_and_Service_Schedule.xlsx
      Badge_Register_2026-07-06.csv

TO RUN IT
  Open a command window in the folder holding the script and type, on one line:

      python3 panel_events.py --inputs "C:\path\to\supplied files" --settings drydock_settings.json --out results

  On Windows, type "py" in place of "python3". It takes a few seconds.
  The folder "results" will then hold events.csv, exceptions.csv,
  cage_schedule.xlsx and run_log.txt. Images are opened for reading only.

TO CONFIRM OUR RESULTS
  Check that the run gives files with these SHA-256 values. (Opening a file in
  Excel and saving it changes its value, so check before opening.)

      events.csv
      27b2931e0208d17cb995aa1720fc23050a412d1200e258d515e645edef2cf939
      exceptions.csv
      42f66b023af0201e758f107585d2646153c1dda7a9f6b55e113957156306faeb
      cage_schedule.xlsx
      76a35d2f2d21eeb6a1f6d5bf15c5f3a3ed04d0678425a9ea8e59e7124c386c69

  run_log.txt sets out each check: image fingerprints, records failing their
  check value, the server clock error, the power cut matches, the service ticket
  comparison, and the counts for 16 June 2026 to set beside the server's last
  daily summary. Any line marked "** CHECK" needs attention. There are none for
  Drydock Avenue.

TO USE IT AT ANOTHER TERMINAL
  1. Read each panel with a true reference time noted against the panel clock,
     and list the images in a workbook laid out like the collection record.
  2. Prepare a door schedule (sheets "Panels" and "Readers") and a badge register
     with the same column headings as those used here. "Supply" matters: panels
     with the same wording there are taken to share a power circuit.
  3. Copy drydock_settings.json and change these entries:
       terminal, collection_record, door_schedule, badge_register
       standard_time_utc_offset_hours   -5 for Boston, -6 for Chicago, and so on
       us_daylight_saving               true or false
       swapped_readers                  readers with crossed data wires, and from
                                        when. Use [] at first. The log tells you if
                                        a reader looks crossed; nothing is turned
                                        back until you list it here.
       service_checks                   optional: jobs timed independently
       daily_count_date                 optional: a day to compare with a summary
       lock_release_s                   seconds the lock stays released
       schedule                         optional: doors and period for a schedule
  4. Read run_log.txt before relying on the tables.

  Where nothing fixes a time, the script leaves it blank (time_basis NONE) and
  says so in the log. A panel that has lost its clock needs either a later fixed
  point or a panel on the same supply that kept its clock.

  It knows firmware 4.x and 5.x records and two card types, H10301 (26-bit) and
  Corporate 1000 (35-bit). It stops if the register names any other type. Panels
  on other firmware must be checked against the maker's bulletin first.
  The tolerances assume panel clocks and a server clock as steady as those at
  Drydock Avenue. Compare the first two sections on clocks in the log.

TIME_BASIS CODES
  HOST     clock being set nightly by the server; server's clock error removed
  COLLECT  between the last server setting and the collection reading(s)
  RATE     carried forward from the last server setting at the panel's own rate
  POWER    panel clock had restarted; fixed by power cuts logged on another panel
  NONE     no time can be supported (no such rows at Drydock Avenue)

Dates and times inside the script are whole seconds, rounded to the nearest.
