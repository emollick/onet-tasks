DELIVERY PROGRAM - HOW TO RUN IT AND WHAT TO CHANGE
===================================================

EVERY MONTH
-----------
1. Make a folder for the month and put these in it. The names only have to
   start and end the way they do now.

     baselink_export_2026-08.log     radio file. Export it AFTER 2:00 a.m. on
                                     the 1st, from midnight on the 1st through
                                     2:00 a.m. on the 1st of the next month
     Zanjero_Gate_Log_August_2026.xlsx
     water_orders_2026-08.csv
     Accounts_2026.xlsx              needs a column headed
                                     "August base allotment (AF)"
     Station_Register.xlsx           only to check it against the settings

   If a run was still open at midnight on the last day of the month before, put
   that month's radio file, gate log and orders in the folder too. It does no
   harm to put them in every time. Nothing is billed twice: a run is billed in
   the month it ends.

2. Close any old copy of the workbook, then type, from this folder:

     python deliveries.py --month 2026-08 --in C:\water\2026-08 --out C:\water\2026-08\out

3. Read what it prints. Anything under LOOK AT THESE BEFORE MAILING is also
   yellow at the top of the Exceptions sheet. Fix the gate log or the list it
   names and run again, as many times as needed.

4. When the statements have been mailed, run the same line again with --post on
   the end. That locks the billed numbers for the month. After that the program
   keeps the posted number whatever else changes, and says so in Exceptions if
   the files would now give a different one.

It needs Python 3.11 or later with openpyxl. It does not use the internet.


WHAT TO CHANGE, AND WHERE (the settings folder; nobody needs to touch the program)
----------------------------------------------------------------------------------
settings.ini         Water charges, the 5 and 10 percent rules, limits for the
                     checks. Each January add that year's two charges.

stations.csv         Flume widths and sensor depths, with the date each took
                     effect. When something changes, ADD a line with the new
                     date. Do not change the old line, or old months will change.

adjustments.csv      When Bobby phones about a station. One line each:
                       station,from,to,what,value,reason,asked_by,entered_on
                       2,2026-08-10 06:00,2026-08-12 18:00,HA_OFFSET,-0.05,moved in well,B. Chapman,2026-08-12
                     "what" is one of
                       HA_OFFSET, HB_OFFSET  feet to add to the logger level
                       FLOW_CFS              use this flow for those hours
                                             (marked ESTIMATED)
                       NO_GAUGE_CHECK        ignore the painted gauge for those
                                             hours (value 0)
                     The painted gauge is still checked after an offset. If it
                     disagrees with your offset, the gauge wins.

gate_log_fixes.csv   A gate time that is wrong and cannot be fixed in the log:
                       work_order,event,correct_time,reason,asked_by,entered_on
                       26-4300,OFF,2026-08-14 06:00,book says the 14th,G. Kennedy,2026-09-02

posted_changes.csv   To let a posted number change:
                       month,work_order,reason,approved_by,approved_on

submergence.csv      The flume company's Table 3.


HOW IT DECIDES
--------------
Reading the radio file
  Lines that fail the check code are thrown out, then second copies. Each logger
  message is read by the rules for the version number inside it (owner's manual
  for 3.xx, bulletin TB-31 for 4.0x): order of readings, feet or millimetres,
  sensor depth keyed in or not, daylight time or not.
  Time comes from the logger's own clock, checked against the receiver. If the
  clock is more than 3 minutes off, every reading is moved by the difference.
  Arrival time is never used on its own, because messages held while the
  repeater is down arrive hours late.

MEASURED    The logger's own reading, turned into depth over the crest by
            Tessel's rules and our sensor depths.
CORRECTED   The logger was working but its clock, or its level, was shown to be
            wrong. A level is corrected when two steady painted gauge readings
            in a row differ from it by more than 0.02 ft. The difference is
            taken off, sliding from one visit to the next. Counts as a valid
            measurement.
ESTIMATED   No valid measurement. Filled from the first of these there is:
              1. a current meter reading in the gate log (flume under water)
              2. painted gauge readings in the gate log
              3. a straight line between good readings on either side
              4. the ordered rate, as the last resort, labelled as an order
            With no run open and nothing to go by: no flow.

Flow      4 x W x Ha^n, n = 1.522 x W^0.026, none below 0.10 ft, worked out
          every quarter hour. Cut by Table 3 where Hb is over 70% of Ha. Above
          95% the flume is not measuring, so the quarter hour is ESTIMATED.
Runs      From ON to OFF in the gate log. Last revision of the order. Rounded to
          0.01 AF, then Rules 7.4 (within 5%) and 7.5 (over 10% of the hours
          without a valid measurement) are applied to the rounded figures.
Miner's inches   40 to the cubic foot a second (Arizona).

A run that closes at exactly midnight on the 1st belongs to the new month, by
the date in the gate log. A quarter hour that ends at midnight belongs to the
day before.


THE READINGS FILE
-----------------
raw_ha_ft, raw_hb_ft    the level as sent, put in feet, nothing taken off
ha_used_ft, hb_used_ft  depth over the crest that the flow was worked out from
sent_a, sent_b, sent_unit   the number exactly as sent, and its unit
radio_file, radio_line      the line of the radio file it came from


IF IT STOPS
-----------
It says why in one line. If it says something is in a shape it has not met, it
leaves program_error.txt in the output folder; send that to IT with the input
files. "python -m unittest discover tests", run from this folder, checks the
program against Tessel's printed examples and the flume company's table.
