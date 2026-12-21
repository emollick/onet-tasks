HF60 winter simulation

To run:     python hf60_sim.py              (5 to 20 minutes depending on the PC; add --quick for a rough answer in a minute or two)
Then:       python make_workbook.py         (rebuilds the Excel workbook and the chart in the results folder)

Needs Python 3.9 or later with pandas, numpy, openpyxl and matplotlib:  pip install pandas numpy openpyxl matplotlib

To try one mix on the spot - units, agency techs, Saturdays, extra van (last two 1 or 0):
            python hf60_sim.py --try 15 1 0 0
To re-run the what-ifs as well (up to an hour in all):
            python hf60_sim.py --stress

To change the bench, prices, dates, Edgecombe or the budget, edit settings.ini. Each line says what it is.

Next year:
 1. Put the new exports in the inputs folder and change the file names at the top of settings.ini.
 2. Change export_date, first_day, last_day, demand_winters, and every date under [fleet], [agency_tech],
    [saturday_bench] and [van].
 3. Under [new_member] set starting_units = 0. Edgecombe will be in the order history by then. A winter from before
    they joined will be about 8 requests a month light, so use winters from 2026 on if you can.
 4. If a member is new to the turndown log, add the name to the CUST list near the top of hf60_sim.py.
 The program reads callbacks from the notes ("2nd call", "same need", "callback from..."), so keep writing them that way.
