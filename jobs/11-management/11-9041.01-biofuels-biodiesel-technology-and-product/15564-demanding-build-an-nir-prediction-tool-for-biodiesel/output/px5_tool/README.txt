PX-5 RESULTS TOOL
Huron Ester Works pilot plant, PX-5 serial PX5-2217

WHAT IT DOES
Reads a PX-5 scan export and the sample log, and writes a results workbook in the layout of
results_template.xlsx: total glycerin, methanol and water with 95 % uncertainty, one disposition
code per sample, and the reason. Free glycerin is always NR, because NIR does not measure it here.

INSTALL
Copy the whole px5_tool folder to the analyzer PC, for example to C:\px5_tool. It needs Python 3.11
with numpy, scipy, pandas and openpyxl, which are on that PC already. No network is needed.

RUN
1. Scan CS-2 twice on Monday morning and after any work on the analyzer.
2. Fill in the sample log: stage, feed and sequence (DF or SF) are needed for every sample.
3. Export the scans, open a command prompt, and type:

      cd C:\px5_tool
      python px5_predict.py SCANS.csv SAMPLE_LOG.xlsx RESULTS.xlsx

   Put file names with spaces in quotes. If you leave out RESULTS.xlsx, the file is named after the
   scan file. An existing results file of the same name is overwritten.
   If the export holds no CS-2 scan, add one from another export of the same analyzer state:

      python px5_predict.py SCANS.csv SAMPLE_LOG.xlsx RESULTS.xlsx --cs2 LAST_MONDAY.csv

CODES
NIR-PASS     R2 only. Total glycerin is below the limit at 95 % confidence.
NIR-FAIL     Outside a limit at 95 % confidence. R2: boost again. FP: rework, then a new FP sample.
NIR-REPORT   R1 only. Put the figure in the run record.
GC           Send the vial to Delray. The reason says why.
RESCAN       Bubbles, no scan, or wrong cell temperature. Warm the vial to 40 C, refill, scan twice.
             If it happens again, send the vial to GC.

MESSAGES THAT STOP THE RUN
"No CS-2 scan in the file"        Scan CS-2, or use --cs2.
"CS-2 scans ... cannot be matched" Check the cell for bubbles and the ampoule, then scan CS-2 again.
                                  If it repeats, have the analyzer checked. No results are written.
"On the sample log more than once" Correct the sample log.
"cannot write ..."                Close the results workbook in Excel and run again.

WHEN TO CALL DELRAY
- A new feed (F-07, F-08, F-09 or a new code). The tool sends these to GC until they are calibrated.
- A change of process sequence. The free glycerin allowance is only known for DF and SF.
- NIR and GC total glycerin on an FP sample differ by more than 0.055. Stop using NIR-PASS and
  NIR-FAIL until it is explained.
- Service on the analyzer, or a new lot of CS-2. A new lot needs to be scanned next to the old one,
  and the reference in px5_models.json replaced.

FILES
px5_predict.py          the tool
px5_core.py             routines shared by the tool and the model builder
px5_models.json         the fitted models, the CS-2 reference, the error figures and the limits
results_template.xlsx   the empty workbook the tool fills in
build_models.py         the script that built px5_models.json

REBUILDING THE MODELS (not for daily use; also needs scikit-learn)
      python build_models.py INPUT_FOLDER --report CHECK
INPUT_FOLDER holds bench_library_spectra.csv, bench_library_reference.xlsx,
atline_scans_aug-nov_2026.csv and px5_sample_log.xlsx. It overwrites px5_models.json and writes two
CHECK_..._held_out.csv files with every held-out prediction next to its GC result. It takes under a
minute. To add runs with new GC results, put the scans into the August to November scan file and the
GC figures into the sample log, then rebuild.

TESTED WITH
Python 3.11, numpy 1.26, scipy 1.11, pandas 2.1, scikit-learn 1.3, openpyxl 3.1, on Linux.
Not yet run on the analyzer PC itself. First run there: use the 30 November to 4 December files and
compare with the workbook sent with this tool. The screen should say: NIR-PASS 5, NIR-FAIL 9,
NIR-REPORT 9, GC 26, RESCAN 1.
