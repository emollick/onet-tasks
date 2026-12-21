Katherine,

The EV-200 model is ready as one workbook, with plain formulas and no macros. With the tubes as they were in June, EV-200 can't take 21,000 lb/h of the lean fall feed. It needs 18.1 psig in the E-201 chest against the 15 psig limit. With E-203 back at its clean U it can.

| Case | Chest needed at 21,000 lb/h, psig | Most feed at 15 psig, lb/h | Feed glycol lost to condensate, at 21,000 lb/h |
|---|---|---|---|
| 1. Summer normal | 12.3 | 22,600 | 4.5% |
| 2. Lean feed, tubes as in June | **18.1** | 19,660 | 6.5% |
| 3. Lean feed, E-203 clean | 11.9 | 22,670 | 6.3% |
| 4. Poorer vacuum, 4 inHg | **19.3** | 18,740 | 5.1% |
| 5. 85% product | **22.1** | 17,610 | 7.1% |

Bold means over the 15 psig limit. Chest pressure sets the limit in every case; P-201 and E-204 have room.

**Points for Thursday**
- **The August cleaning carries the lean-feed plan.** E-203 was at about 69% of its clean U in June (158 against 230). It needs to come back to about 187 to run 21,000 lb/h of lean feed.
- **Case 3 has limited margin.** It assumes a full return to the 2019 clean U. It also leaves E-201 and E-202 as they were in June, though they will keep fouling. If those two lose another 10%, the most feed falls to about 21,100 lb/h.
- **Lean feed and poor vacuum together don't work.** At 4 inHg, even with E-203 clean, the most is about 19,200 lb/h.
- **Expect less product on lean feed.** At 21,000 lb/h it drops from about 9,530 to 6,890 lb/h.

**How far to trust it**
- **Fit to June:** at the measured chest pressure, the model gives the feed within 1.5% on all four runs. It also reproduces the 2019 commissioning balance on the data sheet.
- **Beyond the test range:** the June runs covered feed at 33 to 42% glycol and product at 78 to 81%. Cases 2, 3 and 5 fall outside that. Case 5 is probably optimistic, because thicker liquor would lower the E-203 U.
- **TR-4:** its feed samples look about 0.5% low in glycol. I kept the run in; dropping it changes each U value by less than 1%.

**Using it:** type in the yellow cells on the What-if page. For the tubes, enter June, Clean or a U value. The Cases page prints on one sheet, and Ebony's condensate numbers are there for both questions. I tested about two dozen what-ifs in LibreOffice but not in Excel itself, so please change one input when you first open it and check that the answers move.

**One question:** do you have any E-203 data from just after the October 2024 cleaning? That would show what a cleaning really recovers, and it would be a better basis for Case 3 than the 2019 value.

The "Prepared by" and "Checked by" lines on the Basis page are blank for you to fill in.

Files are in /work/output:
- EV-200_heat_material_balance_model.xlsx
