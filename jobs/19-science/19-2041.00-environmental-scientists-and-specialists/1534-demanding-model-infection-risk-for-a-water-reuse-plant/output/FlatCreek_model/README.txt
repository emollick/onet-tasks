FLAT CREEK AWPF - MICROBIAL RISK MODEL

What is here
  flatcreek_qmra.py    the model
  model_inputs.xlsx    every input you may want to change (yellow cells)
  data\                Train 1 alarm log, Train 1 historian, source water results. Unaltered copies.
  results.xlsx         output of the run used in the memo
  requirements.txt     the four Python packages needed

To run it
  1. Install Python 3.9 or later.
  2. In this folder:   python -m pip install -r requirements.txt
  3. Quick check:      python flatcreek_qmra.py --quick     (about a minute, writes results_quick.xlsx)
  4. Full run:         python flatcreek_qmra.py             (about 5 minutes, overwrites results.xlsx)
  Close results.xlsx first. The model needs no internet and no settings outside this folder.
  The seed is fixed, so an unchanged rerun should reproduce the memo table. Small differences are
  possible with other versions of numpy. Checked on Python 3.13, numpy 2.5, scipy 1.18, pandas 3.0.

To change something
  Parameters sheet         log reductions, credit caps, dose response, timer, tanks, UPS reliability.
  Record overrides sheet   replaces a value the script reads from the record: bus events per year,
                           chance a seal fails, concentrations and so on. Leave blank to use the record.
  Alternatives, Blend      costs and monthly purified share.
  Save the workbook, then rerun.

What results.xlsx holds
  Summary         annual risk for the plant as it stands, A to G alone, and the chosen set
  Hand check      the main risk term worked in live spreadsheet formulas, beside the model result
  All sets        all 128 combinations, with cost and delivery
  Causes          which failure the risk comes from
  Sensitivity     one change at a time
  Delivery        recorded alarms replayed at other settings
  Divert causes   what started each recorded divert
  Drivers         which inputs the answer follows most closely
  Record          what the script read from the data
  "Chlorine raised in cold water" means the residual is raised below 15 C to hold the log reduction
  measured at 15 C. It is an operating setting, so it carries no capital cost.

How one simulated year works
  1. Draw the uncertain inputs: event rates, seal failure chance and size, source concentrations,
     method recovery, UV and chlorine performance, UPS reliability.
  2. Draw the year's events. A bus event hits all four trains at once. Seal failures and the other
     trips fall on each train separately.
  3. Run each event through the divert timer and valve to find the minutes delivered.
  4. Dose = 2 L x purified share x source concentration x 10^-(log reduction in that state), by day.
  5. Combine 365 daily infection probabilities. Repeat for 10,000 years. Report mean and 95th percentile.

Simplifications
  - Independent ozone and UV trips that overlap on one train are left out. At the recorded rates
    they would coincide for about 0.05 minutes a year per train. Bus events give about 80.
  - Source concentration is drawn separately for each day.
  - The dose-response values (Messner 2014, Teunis 2008) and EPA CT values were typed in from the
    published sources without the originals to hand. Check them before relying on the model.
  - Repeats in the alarm log's duplicated hour each November are settled by log order.
