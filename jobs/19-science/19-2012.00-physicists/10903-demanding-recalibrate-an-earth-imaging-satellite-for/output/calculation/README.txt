SR-2 CPF v2.0 CALCULATION (IQ-2291)

Run
  python3 sr2_calibrate.py <inputs folder> <output folder>
  python3 check_outputs.py <inputs folder> <output folder> 2.0 2026-12-31T23:59:59Z
Python 3 with numpy, pandas, scipy, matplotlib, openpyxl. Takes about a minute.

Files
  sr2_calibrate.py      dark fit, matchup gains, fit over time, CPF, reissue list, figure
  check_outputs.py      checks the CPF against the ICD and recomputes the reissue list with separate code
  fit_summary.txt       every number quoted in the memo: dark terms, fit, alternatives, hindcast, uncertainty
  matchup_gains.csv     one row per matchup and band: correction factors, K, residual, used True/False
  orders_all_bands.csv  change in every delivered band, split into gain part and dark part
  gain_history.png      memo figure

Method, one line each
  Dark      straight line in stages x line time, cold (-20 C) and warm (-8 C) separately, Sun zenith 105 deg or more
  Reference L9: (mult*DN + add) / sin(sun elevation).  S2B: (DN - 1000) / 10000 (baseline 05.11 carries the offset)
  Spectral  band ratio SR-2/reference per site from toa_profiles, at the water vapour of the day
  Angles    RossThick / LiSparse-R ratio between the two Sun-view geometries
  Gain      K = (Q - dark) / (stages x line time x predicted radiance), averaged per SR-2 scene
  Time      k(t) = k0 * exp(-a * layer(t)) * F(warm).  Layer saturates with one time constant and restarts at the bake-out

Next quarter
  1. Drop in the new extracts. Read the ops log and the fpa_temp sheet for any change of focal plane state.
  2. In SETTINGS, change CPF_VERSION, ISSUED, T_END and EPOCHS, and WARM if the state changed.
     v2.0 uses 7 of the 8 epochs the ICD allows. Adding one for Q1 2027 fills the file, so merge E1 and E2 after that
     (blue then departs from the fitted curve by a few tenths of a percent) or ask for an ICD change.
  3. A second bake-out needs a second restart in Model.layer. The script handles one.
  4. The reissue test compares with v1.2. For orders already reissued on v2.0, compare with v2.0 instead.
