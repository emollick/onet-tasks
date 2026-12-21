HARROW CROSSINGS MODEL                                        job 26-0418
=========================================================================

What it does: runs two years of trains through Harrow, works out when every
crossing is shut, and from that how long traffic waits and how long ambulances
take. It does this for today, 2040 with nothing built, and each alternative.

Needs Python 3.11 or newer with numpy, pandas, scipy, networkx and openpyxl.
Nothing to install.


RUN IT
------
Open a command prompt in this folder and type

    python run_model.py

It takes a minute or two. Results land in the results folder:

    results_table.xlsx      the committee's table, filled in. The second sheet
                            shows how much one month or year can vary.
    other_runs_table.xlsx   same layout, for every scenario that is not one of
                            the committee's six
    details.xlsx            everything: all measures, results by south zone,
                            ambulance by hour, and the match to today's data

Close the files in Excel before you run again. For a rough look in a few
seconds, use   python run_model.py --quick


TRY SOMETHING
-------------
You only ever edit scenarios.toml (Notepad is fine). Never the code.
Go to the bottom of the file, find [scenario.my_test], and change
run = false to run = true. Anything you leave out stays as in 2040 no build.
To keep several tests, copy the block and give each its own name, like
[scenario.test2] and [scenario.test2.train_changes].

 More, fewer, longer or shorter trains
    [scenario.my_test.train_changes]
    manifest = { per_day = 18, typical_ft = 9000, low_ft = 7500, high_ft = 10500 }
    per_day is both directions together. 8 in 10 trains fall between low_ft and
    high_ft. If you change typical_ft, change low_ft and high_ft with it.

 A different place for trains to wait
    wait_milepost = 429.66          the signal. Mileposts go UP to the west.
    wait_stop_short_ft = 0          how far short of it the head end stops
    The train stretches EAST from there: 10,400 ft is 1.97 miles.
    Crossings: Airport 431.500, Cedar 430.980, Main 430.660, Laramie 430.218,
    Stockyard 429.707, County Road 29 428.120.

 Crossings open or closed
    closed_crossings = ["Cedar Ave", "Main St"]        [] means all open
    overpass = "laramie"            or "airport" or "none"

 South-side ambulance post
    south_post = true

 Prefer to keep tests in their own file? Make one like this and run
 python run_model.py tests.toml
    base_file = "scenarios.toml"
    [scenario.fewer_coal]
    based_on = "no_build"
    [scenario.fewer_coal.train_changes]
    coal = { per_day = 6 }

If you mistype something the model stops and says which line or setting.


GOOD TO KNOW
------------
- Every scenario sees the same random trains and the same calls, so a
  difference between two runs comes from what you changed. Still, treat
  differences under about 1 minute of gate time, 5 vehicle-hours or half a
  point of the 8-minute share as no difference.
- Trains wait by a rule fitted to the September log. If the railroad changes
  how it runs the single track, that rule (meet_window_min) has to change too.
- Values marked (D) in scenarios.toml come from the data. "python calibrate.py"
  shows each one beside the data. Values marked "assumed" are judgment.
- python run_model.py sensitivity_tests.toml reruns the what-if-we're-wrong
  tests quoted in the note (two to five minutes).
- Streets, trips, counts, train log, gate log and dispatch records are read
  from the data folder. The dispatch file has times and places of real calls,
  so don't post the folder.


WHAT IS WHERE
-------------
scenarios.toml           the input file
sensitivity_tests.toml   the what-if-we're-wrong tests
run_model.py             the one command
calibrate.py             where the fitted values came from
harrow/trains.py         trains, waiting, gates
harrow/streets.py        street network, closures, overpasses
harrow/traffic.py        route choice and lines at the gates
harrow/ambulance.py      how crews run (A. Owens's letter)
harrow/model.py          runs one scenario and collects the measures
harrow/match.py          comparison with what was measured
harrow/report.py         writes the workbooks
