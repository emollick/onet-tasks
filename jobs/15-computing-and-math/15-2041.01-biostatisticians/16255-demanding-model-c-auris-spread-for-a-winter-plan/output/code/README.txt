C. auris transmission model: how to rerun it
============================================

What you need
  Python 3.10 or later with numpy, scipy, pandas, openpyxl. Nothing else. No internet.

To reproduce the October 2026 results
  1. Put these three files in one folder, names as they came:
       ADT_export_MBC_<start>-<end>.csv        (the end date in the name is used as "today")
       Harborline_LIS_Cauris_PCR_MBC.csv
       MBC_Cauris_tracker.xlsx                 (Case log and Precautions log tabs)
  2. In this folder run:
       python run_all.py <input folder> <results folder>
     About 25 minutes on one processor. Add --quick for a rough 2-minute test.
     Add --reuse-fit to skip the fitting step and only rerun the projections.
  3. Open MBC_Cauris_model_workbook.xlsx in the results folder.

To rerun after the January 26 survey
  1. Export the same three files again, starting from October 1, 2025, and put them in a NEW folder.
     Wait until the January 26 results have posted (about four days). The census file name must end in its
     last date, like 20270201.csv. New tracker rows go below the old ones, same columns. Dates must be dates.
     Keep logging every sign up and sign down, including residents put back on the list by the rule change.
  2. In config.py set
       PLAN_LIVE_FROM = D('2026-11-16')
       IN_PLACE = ['team']            (add 'clean' if upgraded cleaning is running)
  3. Run run_all.py as above.
  4. Read "Where carriers came from" in the new workbook, row "Change in spread since the winter plan started".
     1.00 means no change beyond ordinary gowns and gloves. A working team should bring it to about 0.5 to 0.7.
     Expect a wide range: ten weeks is a short time.
  After a rerun, projected pickups and precaution-day costs cover only the days after the new export.
  We tested these steps on a made-up set of files running to February 1, 2027.

The files
  config.py     dates, prices, effect sizes, the October headcount. Change things here.
  data.py       reads and cleans the exports
  model.py      the transmission model and the fitting (Gibbs sampler with Metropolis steps)
  project.py    runs the building forward bed by bed; costs
  facts.py      plain counts for the "What the data say" sheet
  workbook.py   writes the Excel workbook
  run_all.py    runs everything in order
  checks.py     optional stress tests (back-test, recovery of known answers, alternative fits).
                Its October 2026 results are saved in checks.json and shown in the workbook.

The model in brief, for a statistician
  Individual-level, daily, two wings, no mixing between wings. Susceptible -> carrier, no clearance.
  Hazard on wing w, day t:  beta_w * phi^(t >= Jun 8) * [C_off + (1 - e) C_on] / N
  (C_on / C_off = carriers on / off contact precautions, N = residents present; frequency dependent per SEWLIC note 3).
  Importation probability by admission source; separate acquisition probability per hospital trip;
  initial prevalence by wing. Swab sensitivity estimated, specificity fixed at 1.
  Acquisition route and date are latent and updated by exact full-conditional Gibbs draws.
  Priors: log beta ~ N(log 0.03, 1.5), log phi ~ N(0, 0.5), e ~ Beta(18.9, 23.1) (SEWLIC 45%, 30-60%),
  per-trip pickup ~ Beta(1, 9), other proportions uniform.
  Projections draw jointly from the posterior, the SEWLIC effect distributions and the length-of-stay rates.

Keep the exports out of shared folders. They contain resident-level data. Nothing in this folder does, but the
fit.pkl file that run_all.py writes to your results folder holds resident-level model output, so treat it the same way.
