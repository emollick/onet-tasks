Corvane trial - what's in the folder
Samir Lynch, 11/13/2026

bidwanted_log_2026-05-04_to_10-30.csv
  Every Texas bid-wanted we looked at on Harborline during the trial, 250 bonds
  and under. Items that did not trade are already taken out.
    bw_id                  Harborline item number
    bid_date, due_time     day and time the bid was due (Central)
    par_m                  par in $000 (25 = 25 bonds)
    days_since_last_trade  calendar days since the last print in that CUSIP
    halden_eval            Halden evaluation from the prior close, the one Zach
                           has on screen when he bids
    corvane_px             Corvane price for that CUSIP at our par amount
    corvane_time           when my script pulled it, always before the bid went in
    corvane_conf           Corvane's confidence score, 5 = highest
    our_bid                what Zach bid. Blank where he passed
    best_other_bid         the best bid that wasn't ours. Where we bought it's the
                           cover; otherwise it's the price the bonds traded at
    result                 BOUGHT / AWAY / PASSED
    trade_out_px           first dealer sale in that CUSIP after the bid date in
                           about the same size, off the tape. Where we bought,
                           it's our own sale. Pulled 11/13; blank means nothing
                           had printed by then
    trade_out_date         date of that sale

corvane_validation_trades_MarApr2026.csv
  The trade file behind Corvane's validation report. Adam sent it over when I
  asked. Texas issuers, 3/2 to 4/30.
    side                   MSRB convention: P = dealer bought from customer,
                           S = dealer sold to customer, D = inter-dealer
    exec_time              time of execution (Central)
    corvane_px             the Corvane price the trade was scored against
    corvane_px_time        time stamp on that Corvane price
    legacy_eval            Halden prior-close evaluation (we gave them these)

security_master_TX.xlsx
  Descriptive data for every CUSIP in both files. initial_offering_price is off
  the cover of the official statement. All calls are at par.

inventory_2026-10-30.xlsx
  Joyce's October month-end.

All prices are dollar prices, per 100.
