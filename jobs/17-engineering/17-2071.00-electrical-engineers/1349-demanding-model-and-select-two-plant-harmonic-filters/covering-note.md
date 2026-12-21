Julie,

Order two identical filters, one per bus. Each has five PL-796-300 capacitor units per phase behind one set of FR-544 reactors, on an F6 frame. With spares that is 33 capacitor units, 3 reactor sets and 2 frames. All of it is in our December stock, but it is not reserved until you release the order.

You can't have everything on your list:

| You asked for | Answer |
|---|---|
| 0.95 power factor every month | **No.** On last year's loads it would fall to 0.917 in August. The yearly adjustment drops from $475,000 to about $26,000. |
| Drive distortion inside limits | **Yes, with both filters in.** The margin is thin with T2 out: the 11th harmonic is 3.44% against a 3.5% limit. |
| Nothing the utility can act on | **Yes, if each filter opens when its mill stops.** Left in with both mills down, the filters would send back about 8,500 kvar against a 1,500 limit. |
| Same filter on both buses | **Yes.** |
| Re-use your capacitor units | **No.** They would run over their voltage limits. Our stock list has no prices, so I can't say what the new units cost you. |
| Full load with T2 out | **Yes, with both filters in.** If one trips, bring both mills down to 65% drive load. |

This is the only stock combination that works both normally and with T2 out. A bigger filter would save about $18,000 a year more. It would also hold both mills to 72% drive load for the three weeks in February.

**What I need from you**
1. Release the order.
2. Have a mill-stopped trip wired to 52-CA and 52-CB during the shutdown. Your relay engineer also needs to provide a relay or meter on each filter that reads the 5th harmonic; it doesn't come with the frame.
3. Ask Hassan to hold the delivery voltage at or below 72.5 kV. The filters will raise it. If it behaves as it did in September, your buses will go over the drive builder's 105% for 7 to 9% of running time.
4. Record both mains and both filters for two full-load weeks in January and send me the files. I'll check them before February 8.

**Keep this one off Hassan's copy until you've looked at it.** Your September bill uses 16,224 kW as the highest 30-minute average. Your recorders show that level for only one 10-minute interval. Their highest half hour between September 13 and 26 is about 15,820 kW. The billed peak was on September 24, so ask how the meter averages. If the recorders are right, September was overbilled by roughly $6,000.

I haven't planned the installation work or checked that it fits in your nine days. Even harmonics weren't recorded, so they aren't studied. The report's prepared and checked lines are blank, for signature before release.

The model runs on free software (Python with NumPy).

Samir

Files are in output/:
- Harlem_Bend_filter_report.pdf
- Harlem_Bend_filter_study_cases.xlsx
- harlem_bend_model.py
