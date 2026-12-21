OUTAGE MESSAGE PATH MODEL

What you need
  Python 3.9 or later with numpy and openpyxl (pip install numpy openpyxl).
  Keep the files in this folder together.

Files
  outage_path_model.py   the model
  model_inputs.json      measured inputs (service times, lock waits, delays), each with its source
  run_review_cases.py    repeats the runs in the report

Run one storm
  python outage_path_model.py --storm planning_storms_2026.xlsx --sheet "Level 4"
      today's settings, all nodes running in Milwaukee

  python outage_path_model.py --storm planning_storms_2026.xlsx --sheet "Level 4" --nodes-out 1
         --workers 12 --key feeder --timeout 480 --rate 120          (type it on one line)
      the recommended settings with one node out

  Option        Meaning                                         Default
  --workers     workers per node (6, 9 or 12)                   6
  --key         substation or feeder                            substation
  --timeout     acknowledgement timeout, 60 to 900 s            120
  --rate        head-end forward rate, 30 to 200 a second       90
  --nodes-out   application nodes out from the start            0
  --site        Milwaukee or Appleton                           Milwaukee
  --seeds       repeats with fresh random draws                 3
  --csv FILE    write the 15-minute windows and substations
  --loss        share of sends lost on the way, e.g. 0.002      0
  --contention  full or diluted, see below                      full
  --relocate N --feeders feeders.csv
                the same storm over other substations, picked at random (shuffle number N)
  --inputs      another inputs file in place of model_inputs.json

  Level 3 takes about 2 seconds a repeat and Level 4 about 5 (longer with today's settings from Appleton).

Run another storm
  Put it in a sheet laid out like the planning storms, with these column names in row 1:
      Start, Restored, Substation, Feeder, Type, Meters affected
  Start and Restored are dates with times. Leave Restored empty for a momentary. Type is Sustained or
  Momentary. Feeder is written as in feeders.csv, e.g. 0746-03. Power returning after midnight of the first
  day is left out. Example, last year's storm on today's settings:
      python outage_path_model.py --storm storm_2025-07-29_operations.xlsx --sheet Incidents

  To check the July 2025 run, use --workers 4: there were 16 workers then.

Repeat the report
  python run_review_cases.py --data FOLDER --out results --seeds 5
      FOLDER holds planning_storms_2026.xlsx and storm_2025-07-29_operations.xlsx. About 20 minutes.
      The same seeds give the same numbers as the workbook.
      To try other settings in every case, add a line to SETS near the top of the script.

Change an input
  Copy model_inputs.json, edit the "value", and pass it with --inputs. post_round_trips is the number of
  trips to the database for each message, which a release that batches its statements would change.
  Add "contention_scale": {"value": 1.5} to raise all lock waits by half.

Lock waits from Appleton
  The load test gives the waits by number of busy workers, with the workers next to the database.
  "full" uses the same waits in Appleton. "diluted" lowers them because workers there spend part of each
  message on the link and not in the database. Nobody has measured it. The report uses "full", which gives
  later messages.

Not in the model
  The 20-minute move to Appleton, a node failing partway through a storm, loss of the database, and other
  work on the database.
