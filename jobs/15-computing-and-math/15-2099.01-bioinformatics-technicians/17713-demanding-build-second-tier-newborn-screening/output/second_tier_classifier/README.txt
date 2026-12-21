SECOND-TIER CLASSIFIERS, WORK ORDER SV-26-1187

To rerun
  python second_tier.py --inputs <folder with the release files> --out <folder for results>
  Needs Python 3.10 or later with numpy, pandas and openpyxl. Takes a few seconds.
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
  6. Sets the operating point at half the odds of the lowest-scoring known case.
  7. Gives REPEAT only on C3 and C5, below the operating point. C14:1 and C5DC are
     always RETAIN (setting REPEAT_ALLOWED). A row that cannot be scored is RETAIN.

Points to know
  - SCORE is a ranking from 0 to 1, not the probability of disease. Do not compare scores
    between panels.
  - New referrals need a population median for their laboratory, quarter and kit. The
    script stops if one is missing.
  - A change of kit, cutoff or method needs revalidation before use.
  - Five 2026 C3 infants had been transfused. Too few transfused infants are on file to
    test the classifier in them separately.
  - The site match shows that Case Exchange codes can be traced to a laboratory. The
    Data Manager may wish to tell the Exchange. No attempt was made to identify others.
