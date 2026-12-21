EP-40 slew axis model

Run            python run_all.py            (about 3 minutes; needs numpy, scipy, matplotlib, openpyxl)
Writes         results/EP40_slew_results.xlsx and four plots in results/
Change inputs  params.py only. Masses, geometry, drive data, limits, concepts and the recommended motion table are all there.
               Close the workbook in Excel before running again.

Change a motion setting      edit the row in RECOMMENDED (rpm, rev/s2, ms, exactly as typed into the drive), run again,
                             read sheets Summary and P7_Recommended.
Change a mass                edit HEAD_ITEMS or the tube masses, run again. If Summary shows a FAIL, search for new rows:
                                 python tune.py
                             and paste what it prints into RECOMMENDED. It takes a minute or two and changes nothing by itself.
Real machine rings lower     measure the first mode, work out the difference from sheet Mode_vs_extension in percent, then e.g.
than the model                   python tune.py --freq -25 --band 5

Files          params.py inputs | slew_model.py physics | analysis.py tests, PS-118 checks | report.py workbook and plots
               run_all.py the one command | tune.py optional search for settings | test_data/ TR-0426 files, unchanged
