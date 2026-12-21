Rerunning the loss cost comparison

  python loss_cost_comparison.py --inputs <folder holding the HO-26 package> --out rerun

Needs Python 3.10 or later with numpy, pandas, openpyxl and matplotlib. Takes two to five minutes.
Keep the two .py files together.

  loss_cost_comparison.py   all the analysis; the docstring states how each score is converted
  build_scorecard.py        writes the Excel scorecard and the memo figure from the results

Output in the --out folder: results.json, tables/*.csv, fig_memo.png, loss_cost_scorecard.xlsx.
The seed is fixed, so the numbers should match the scorecard exactly.
The inputs are read and never changed. No model is refitted.
