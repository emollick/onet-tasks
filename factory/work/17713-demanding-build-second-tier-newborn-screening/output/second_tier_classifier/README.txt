SECOND-TIER CLASSIFIERS, WORK ORDER SV-26-1187

To rerun
  python second_tier.py --inputs <folder with the release files> --out <folder for results>
  Needs Python 3.10 or later with numpy, pandas and openpyxl. Takes under a minute.
  The same inputs always give the same output. Do not rename the release files.

What it writes
  dispositions_2026.csv    disposition file, GBNSC-P-052 section 5
  validation_report.txt    source of the performance figures in the memorandum
  operating_points.json    coefficients and operating points, for change control
  development_scores.csv   cross-validated score of each infant used in training

What it does
  1. Takes the latest follow-up status for each referral. C1 is a case; N1 and N2 are
     not. C2, M1, U1 and U2 are not used for training. First specimens only.
  2. Removes Case Exchange records that are Consortium cases (38, sites X04 and X07).
  3. Puts every result on one scale: divides by the laboratory's own median for that kit
     and quarter, then converts DER to NON with the Denver paired specimens. C5DC and
     C3DC are converted with a slope and an intercept, because the NON kit measures a
     second compound in those channels.
  4. Sets aside cases that would not be referred under the 2027 cutoffs.
  5. Fits a penalized logistic regression on 5 to 8 markers and ratios per panel.
  6. Sets the operating point at half the odds of the lowest-scoring known case. No known
     case can fall below a point set this way, so sensitivity is judged by re-setting the
     point without the cases it is tried on, over 100 random splits (validation_report.txt).
     On C3 the known cases are first altered as if they were on parenteral nutrition
     (setting POINT_SET_ON_TPN), because only infants receiving it can be given REPEAT.
     The size of that effect is estimated three ways. The maternal-B12 estimate sets the
     point; all three are used to test it. The report compares four possible points.
  7. Gives REPEAT only on C3 and C5, and only to an infant who scores below the operating
     point, was on parenteral nutrition at collection (NICU_TPN = Y; setting
     REPEAT_NEEDS_TPN) and is recorded as not transfused (TRANSFUSED = N; setting
     REPEAT_NEEDS_NO_TRANSFUSION). C14:1 and C5DC are always RETAIN (setting
     REPEAT_ALLOWED). A row that cannot be scored is RETAIN.

Points to know
  - SCORE is a ranking from 0 to 1, not the probability of disease. Do not compare scores
    between panels.
  - Staff must check hospital status before acting on a REPEAT. The referral file does not
    record it, and NICU_TPN shows parenteral nutrition only at the time of collection.
  - Use in service: each referral needs a population median for its laboratory, quarter and
    kit. While the quarter of collection is still open the script uses that laboratory's
    median for the quarter before, and says so in the report. It stops if that is missing.
    The Data Manager therefore needs to add each quarter's medians to
    population_medians.csv as it closes. For a start on February 1, 2027 that means the
    complete October to December 2026 medians; the 2026Q4 rows in the November 20 release
    were extracted before the quarter ended and should be replaced.
    Scoring the 2026 file with the quarter before changed 2 of 358 dispositions.
  - A change of kit, cutoff or method needs revalidation before use.
  - Transfused infants are always RETAIN on C3 and C5, as are infants whose transfusion
    status is blank. The training set has 8 transfused unaffected infants and no case
    recorded as transfused, so neither the score nor the repeat has been tested there. In
    2026 this applies to GB26-0173, -0214, -0225, -0320 and -0358.
  - The site match shows that Case Exchange codes can be traced to a laboratory. The
    Data Manager may wish to tell the Exchange. No attempt was made to identify others.
