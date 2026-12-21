Seasonal line model: how to rerun it

Needs Python 3 with numpy, pandas, scipy and openpyxl. Put the eight input files in one folder. Keep the trailing slash on the inputs folder.

  python run_all.py        inputs/ work 100000     full simulation, about 25 minutes; writes results.json and smile_fit.csv
  python scenarios.py      inputs/ work            the three severe scenarios
  python make_sample.py    inputs/ work            the 500 paths held in the workbook, and a check against the full run
  python build_workbook.py inputs/ work model.xlsx writes the workbook (open and save it once in Excel so the results are stored)

price_model.py   how prices move: fits to the October 16 options, draws the paths
liquidity.py     the credit agreement: loans, Borrowing Base, Options A, B and C, our own steps, Excess Availability by day
run_all.py       the list of packages (STRUCT) and the what-if runs. Add a line to STRUCT to test another package.

The results folder holds the output of the run used in the memo.
The seeds are fixed, so the same inputs give the same numbers.
A new plan: change the two plan files, rerun all four. A few constants are typed in liquidity.py (price deck, margin rates,
average price of new-crop contracts already written) and need updating with a new settlement date. An optional last argument to build_workbook.py (live.json)
fills in the workbook column of the comparison on the Checks sheet; leave it off and that column is blank.
