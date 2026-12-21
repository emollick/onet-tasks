Debra, Hassan: v3 is ready to load. It meets all five limits on the 2025–26 test winter, so no exception is needed.

**Is v2 stale, or is the form wrong?** Both.
- **Wrong form:** v2 adds the same Dth for every degree, but customers use more per degree as it gets colder. It was already 6.4% short on cold days in 2020–21, a winter it was fitted on.
- **Stale:** it has no place for the 878 Brewer-Palmetto meters (June 2024) or the Coonewah cook plant (February 2025). The plant runs in all weather, which is why the mild days went short too.
- **A refit alone would not have fixed it:** v2's form, refitted through October 2025, still ran 14.6% short on cold days last winter.

| | v2 2023–24 | v2 2024–25 | v2 2025–26 | **v3 2025–26** | Limit |
|---|---|---|---|---|---|
| L1 absolute error, all days | 7.1% | 9.1% | 15.5% | **4.2%** | 5.5% |
| L2 bias, all days | −0.8% | −7.6% | −15.3% | **−0.9%** | ±3.0% |
| L3 absolute error, cold days | 9.8% | 11.8% | 16.7% | **3.3%** | 5.0% |
| L4 bias, cold days | −9.8% | −11.8% | −16.7% | **−0.7%** | ±3.0% |
| L5 days outside the band | 20.3% | 33.1% | 71.2% | **7.5%** | 15% |

These leave out estimated and outage days, per section 4. With the five ice-storm days back in, v3's L3 is 5.6%; the record shows both sets.

**Before you sign, Debra**
- **The design day rises from 20,021 to 27,831 Dth.** Treat it as roughly 26,400 to 28,000, because 10 °F is colder than any day in the data. If peak supply was sized on v2's number, look at that before winter.
- The preparer's name, the sign-off dates and the v3 change-log date are blank. `released` in the params file is also empty; the script doesn't read it.

**For Hassan**
- **Stop the hand-adds when v3 loads.** Last winter's cold days split 14 short and 14 long, so adding on top would over-nominate. For Jan 19, v3 gives 20,943 against 20,754 burned.
- **Still cut by hand in a widespread power outage.** v3 ran 2,300 to 5,100 Dth over on January 24–27.
- The command line and columns are unchanged. Last night's file ran clean: 2,900, 4,069, 4,036, 2,175 and 1,881 Dth for May 13–17.
- I also simulated every nightly run through March 31, 2027, and all of them ran clean. That was on Python 3.13, so do one trial run on your 3.9 machine.

**Upkeep:** the params file holds budget meter counts through April 2027 and the plant's shutdown dates through January 1, 2027. Gas Supply should put in actual counts as Billing posts them, and any new shutdown dates. An unlisted weekday shutdown would put the forecast about 980 Dth high.

Files are in output/:
- sendout_model.py
- model_params.json
- model_record_v3.docx
- attachment_A_v3.xlsx
- nightly_forecast.csv (v3's output from last night's file)
