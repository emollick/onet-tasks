# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RM-07\_Independent\_Check\_2026-07-31.xlsx

[Open the file](output/RM-07_Independent_Check_2026-07-31.xlsx) · Excel workbook, 1.6 MB

**Sheet: Summary**

| Independent check of month-end MTM, July 31, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| RM-07 Rev. 4. Check model against ETRM run ME0731-02. Tolt Basin Power Pool, all open deals. |   |   |   |   |   |   |   |
| The ETRM overstates the portfolio by \$137,875. Book the check-model totals, \$5,041,063 in all. |   |   |   |   |   |   |   |
| 22 of 38 deal lines break RM-07 tolerance. Every break is traced, and re-running the check model with the same error brings each one back inside tolerance. |   |   |   |   |   |   |   |
| The errors partly offset. Added up without netting they come to \$805,186, so the net difference understates how much is wrong. |   |   |   |   |   |   |   |
| Finance should book the green column. Once the tickets below are fixed, an ETRM re-run should land on the same totals. |   |   |   |   |   |   |   |
| Book totals to use |   |   |   |   |   |   |   |
| Book | MTM to book (\$)<br>check model | ETRM as reported (\$) | ETRM minus check (\$) | Deal lines | Lines that break | RM-07 result |   |
| LOAD | 619194 | 679895 | 60701 | 17 | 10 | Break |   |
| HYDRO | 757546 | 759540 | 1994.55 | 6 | 4 | Break |   |
| GENGAS | 246921 | 313496 | 66574.6 | 10 | 5 | Break |   |
| CAPACITY | 3,417,401.53 | 3,426,006.71 | 8605.18 | 5 | 3 | Break |   |
| Total | 5,041,063.09 | 5,178,938.45 | 137875 | 38 | 22 | Break |   |
| A deal line is one confirm, or one leg of a collar. A book shows Break if any line in it breaks. |   |   |   |   |   |   |   |
| What the difference is made of (ETRM minus check, \$) |   |   |   |   |   |   |   |
| Cause and fix ticket | Breaks it causes | LOAD | HYDRO | GENGAS | CAPACITY | Net | Gross, no netting |
| T1  2027 NERC holidays missing | 16 | 8825.45 | 2044.38 | 150.315 | 45282.8 | 56302.9 | 138208 |
| T2  Sumas gas vols not updated | 6 | 0 | 0 | -89458.8 | -36516 | -125975 | 458332 |
| T3  Signed amendment not entered | 1 | 0 | 0 | 155965 | 0 | 155965 | 155965 |
| T4  Confirmed deal not in ETRM | 1 | 51962.2 | 0 | 0 | 0 | 51962.2 | 51962.2 |
| T5  Discount factor interpolation | 0 | -86.6683 | -49.8254 | -82.3329 | -161.628 | -380.455 | 718.908 |
| Rounding in the extract |   | 0.0265 | -0.0067 | 0.0246 | 0.0003 | 0.0446 | 0.1863 |
| Total, ties to table above | 22 | 60701 | 1994.55 | 66574.6 | 8605.18 | 137875 | 805186 |
| A line that either of two causes would break alone counts under both and once in the total. Positive means the ETRM is too high. |   |   |   |   |   |   |   |
| In plain terms |   |   |   |   |   |   |   |
| T1: The ETRM calendar has no 2027 holidays, so it values too many on-peak hours and too few off-peak hours in 2027. LOAD and HYDRO are affected most often; the largest dollar effect is on the 2027 heat rate options in CAPACITY. |   |   |   |   |   |   |   |
| T2: The ETRM valued gas and heat rate options with June 30 Sumas volatility. July 31 volatility is higher. |   |   |   |   |   |   |   |
| T3: A June amendment cutting the November and December volume on gas swap TB-26-0015 was never entered, so the ETRM values 183,000 MMBtu too much at a gain. |   |   |   |   |   |   |   |
| T4: TB-26-0062, confirmed July 31, is not in the ETRM. It is worth a loss at July 31 marks and is included in the LOAD total above. |   |   |   |   |   |   |   |
| T5: A small difference in how discount factors are read between curve dates. No deal breaks because of it. |   |   |   |   |   |   |   |
| Open delta position |   |   |   |   |   |   |   |
| Book | Power, check (MWh) | Power, ETRM (MWh) | ETRM minus check | Gas, check (MMBtu) | Gas, ETRM (MMBtu) | ETRM minus check |   |
| LOAD | 521541 | 493230 | -28310.4 | 0 | 0 | 0 |   |
| HYDRO | -155644 | -155647 | -3.0809 | 0 | 0 | 0 |   |
| GENGAS | 0 | 0 | 0 | 5,963,833.02 | 6,099,489.20 | 135656 |   |
| CAPACITY | 114889 | 115432 | 542.975 | -883860 | -893586 | -9726.35 |   |
| Total | 480786 | 453015 | -27770.5 | 5,079,973.38 | 5,205,903.20 | 125930 |   |
| Scope and basis |   |   |   |   |   |   |   |
| Delivery months after 7/31/2026 only. Option months past expiry are excluded. The exercised Aug-26 heat rate month is valued as its own fixed-price deal, TB-26-0061. |   |   |   |   |   |   |   |
| Terms come from the confirmation log with signed amendments. Prices, vols, correlations and SOFR rates come from the July 31 marks sheet. Volumes, discount factors and expiries are worked out here, not taken from the ETRM. |   |   |   |   |   |   |   |
| Values are at mid, discounted, with no credit adjustment. Option premiums are not in MTM. Heat rate options use Kirk, checked against numerical integration (HR\_Check tab). |   |   |   |   |   |   |   |
| Model checks: all 21 pass. With all five causes applied, the check model reproduces every ETRM line to within a cent. |   |   |   |   |   |   |   |

**Sheet: Breaks**

| Break list, July 31, 2026 month end, ETRM run ME0731-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Part 1 has one fix ticket per cause. Part 2 lists every deal line each cause touches, with the dollars and the re-run. All differences are ETRM minus check model, so a positive number means the ETRM is too high. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part 1. Fix tickets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Cause (RM-07 group) |   | What is wrong in the ETRM |   |   |   | Evidence |   |   | Fix requested |   |   | Breaks it causes | Other lines touched | Net dollars |
| T1 | 2027 NERC holidays missing (Volume or calendar) |   | The ETRM calendar has no 2027 NERC holidays: Jan 1, May 31, Jul 5, Sep 6, Nov 25 and Dec 25. Each is treated as a normal day, which moves 16 hours per MW from off-peak to on-peak. It also moves June-27 option expiry one business day later (5/28 instead of 5/27 for power) and the Oct-27 gas payment … |   |   |   | On-peak volume is high by 16 hours per MW in exactly these six months, and off-peak is low by the same amount. 2026 holiday months agree. |   |   | Load the 2027 NERC holidays (and Jan 1, 2028 onward) in the peak-hour calendar and the business-day calendar. Re-value the deals listed under T1. Check whether the June 30 run had the same gap. |   |   | 16 | 3 | 56302.9 |
| T2 | Sumas gas vols not updated (Market data) |   | The Sumas gas vol curve in the ETRM is still the June 30 curve. The July 31 vols are higher in every month. |   |   |   | Re-run with June 30 Sumas vols matches ETRM value and deltas. Prices, power vols and correlations already match July 31. |   |   | Load the July 31 Sumas gas vol curve for all months and find out why that load was missed. Re-value the gas options and heat rate options listed under T2. |   |   | 6 | 2 | -125975 |
| T3 | Signed amendment not entered (Deal terms) |   | TB-26-0015 Amendment 1 (signed 6/24/2026) is not in the ETRM. It still carries 8,000 MMBtu/d for Nov-26 and Dec-26. The amended quantity is 5,000 MMBtu/d. |   |   |   | ETRM volume is 240,000 and 248,000 MMBtu in those months. It should be 150,000 and 155,000. |   |   | Amend deal 102498 to 5,000 MMBtu/d from 11/1/2026. Price is unchanged. |   |   | 1 | 0 | 155965 |
| T4 | Confirmed deal not in ETRM (Missing deal) |   | TB-26-0062 (Whitepine, buy 25 MW Mid-C on-peak, Oct-26 to Dec-26 at \$56.85) has no ETRM deal number and no lines in the extract. |   |   |   | Traded 7/30/2026, signed confirm received 7/31. It was open at the close, so RM-07 section 3 puts it in scope. |   |   | Enter TB-26-0062 from the confirm (LOAD book). |   |   | 1 | 0 | 51962.2 |
| T5 | Discount factor interpolation (Model) |   | The ETRM interpolates straight-line on zero rates between curve points. RM-07 section 4 calls for log-linear on discount factors. |   |   |   | With this change added, the re-run matches every ETRM line to within a cent. |   |   | Set the ETRM curve interpolation to log-linear on discount factors. Low priority: no deal breaks because of it. |   |   | 0 | 37 | -380.455 |
| Rounding |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 0.0446 |
| Total |   |   | A line that either of two causes would break alone counts under both tickets and once in the total. |   |   |   |   |   |   |   |   |   | 22 |   | 137875 |
| Where two causes hit the same line, each is re-run alone and then together, and the small joint effect is shared equally. Dollars from other causes include T5 and rounding. A cause is accepted when the gap left after the re-run is inside RM-07 tolerance. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part 2. Deal lines by ticket. T5 touches every line the ETRM values and breaks none, so it is not listed here (see Split, column W). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | Dollars |   |   |   |   | ETRM minus check |   |
| Ticket | Confirm ref | ETRM deal no. | Leg | Book | Product | Delivery months affected | Status | Test failed | Check MTM | ETRM MTM | ETRM minus check | From this ticket | From other causes | Power delta (MWh) | Gas delta (MMBtu) |
| T1 | TB-25-0055 | 101790 | 1 | HYDRO | Fixed-price forward | May-27 | Break | MTM, Power delta | 265415 | 270770 | 5354.5 | 5372.94 | -18.4487 | -640 | 0 |
| T1 | TB-25-0056 | 101791 | 1 | HYDRO | Fixed-price forward | May-27 | Break | MTM, Power delta | 163366 | 158705 | -4660.79 | -4653.24 | -7.5458 | 640 | 0 |
| T1 | TB-25-0063 | 101854 | 1 | LOAD | Fixed-price forward | Jan-27, May-27, Jul-27, Sep-27, Nov-27, Dec-27 | Break | MTM, Power delta | 70580.3 | 79804.3 | 9224.08 | 9241.19 | -17.1173 | 1920 | 0 |
| T1 | TB-25-0064 | 101855 | 1 | LOAD | Fixed-price forward | Jan-27, May-27, Jul-27, Sep-27, Nov-27, Dec-27 | Break | MTM, Power delta | 163189 | 153256 | -9932.2 | -9897.99 | -34.2082 | -1920 | 0 |
| T1 | TB-25-0083 | 102066 | 1 | HYDRO | Monthly put option | May-27, Jun-27 | Break | MTM | 266532 | 270744 | 4212.15 | 4231.8 | -19.6496 | -222.661 | 0 |
| T1 | TB-25-0101 | 102255 | 1 | LOAD | Fixed-price forward | Jan-27 | Break | Power delta | 52017.1 | 53910.4 | 1893.33 | 1894.4 | -1.0686 | 320 | 0 |
| T1 | TB-25-0102 | 102256 | 1 | LOAD | Fixed-price forward | Jan-27 | Break | Power delta | 58262.9 | 56438.6 | -1824.26 | -1822.26 | -1.999 | -320 | 0 |
| T1 | TB-26-0004 | 102388 | 1 | LOAD | Monthly call option | Jan-27 | Break | MTM | 221487 | 225360 | 3872.46 | 3884.89 | -12.4271 | 205.933 | 0 |
| T1 | TB-26-0004 | 102388 | 2 | LOAD | Monthly put option | Jan-27 | Inside tolerance |   | -120602 | -122042 | -1440 | -1448.03 | 8.0342 | 72.095 | 0 |
| T1 | TB-26-0011 | 102465 | 1 | CAPACITY | Heat rate call option | Jan-27 | Break | MTM, Power delta | 359456 | 307176 | -52279.2 | 4684.59 | -56963.8 | -1011.19 | 2066.63 |
| T1 | TB-26-0019 | 102540 | 1 | GENGAS | Monthly call option | Jun-27, Oct-27 | Break | MTM, Gas delta | 547481 | 465960 | -81521.3 | 145.803 | -81667.1 | 0 | -26958 |
| T1 | TB-26-0022 | 102571 | 1 | HYDRO | Monthly put option | May-27, Jun-27 | Break | MTM | 144431 | 141514 | -2916.48 | -2907.12 | -9.3588 | 219.58 | 0 |
| T1 | TB-26-0031 | 102670 | 1 | LOAD | Fixed-price forward | Jul-27, Sep-27 | Break | MTM, Power delta | -123519 | -132027 | -8508.12 | -8519.99 | 11.8782 | 960 | 0 |
| T1 | TB-26-0034 | 102702 | 1 | LOAD | Monthly call option | Jul-27, Sep-27 | Break | MTM, Power delta | 436570 | 444858 | 8288.32 | 8325.76 | -37.4428 | 371.655 | 0 |
| T1 | TB-26-0037 | 102735 | 1 | CAPACITY | Heat rate call option | Jul-27, Sep-27 | Break | MTM, Power delta, Gas delta | 2,460,210.42 | 2,509,750.60 | 49540.2 | 52301.9 | -2761.72 | 1932.09 | -17270 |
| T1 | TB-26-0041 | 102768 | 1 | GENGAS | Fixed-price swap | Oct-27 | Inside tolerance |   | -15526 | -15527.3 | -1.2789 | 4.5118 | -5.7907 | 0 | 0 |
| T1 | TB-26-0049 | 102850 | 1 | LOAD | Fixed-price forward | Jan-27 | Break | MTM | 75080.2 | 78912.4 | 3832.16 | 3831.93 | 0.2354 | 240 | 0 |
| T1 | TB-26-0055 | 102914 | 1 | CAPACITY | Heat rate call option | Nov-27, Dec-27 | Break | MTM, Gas delta | -488364 | -476894 | 11469.5 | -11703.7 | 23173.2 | -405.627 | 5960.43 |
| T1 | TB-26-0058 | 102939 | 1 | LOAD | Fixed-price forward | Nov-27, Dec-27 | Break | MTM, Power delta | 34530.6 | 37857.5 | 3326.93 | 3335.56 | -8.6303 | 640 | 0 |
| T2 | TB-25-0090 | 102140 | 1 | GENGAS | Monthly call option | Nov-26, Dec-26, Jan-27, Feb-27, Mar-27 | Break | MTM, Gas delta | 871752 | 720777 | -150974 | -150930 | -44.3942 | 0 | -25716.5 |
| T2 | TB-25-0090 | 102140 | 2 | GENGAS | Monthly put option | Nov-26, Dec-26, Jan-27, Feb-27, Mar-27 | Break | MTM | -516397 | -395391 | 121006 | 120973 | 33.3223 | 0 | -7359.53 |
| T2 | TB-25-0096 | 102203 | 1 | CAPACITY | Heat rate call option | Sep-26 | Inside tolerance |   | 383818 | 383705 | -113.225 | -108.917 | -4.3078 | 27.7001 | -483.42 |
| T2 | TB-26-0011 | 102465 | 1 | CAPACITY | Heat rate call option | Dec-26, Jan-27, Feb-27 | Break | MTM, Power delta | 359456 | 307176 | -52279.2 | -56946.1 | 4666.9 | -1011.19 | 2066.63 |
| T2 | TB-26-0019 | 102540 | 1 | GENGAS | Monthly call option | Apr-27, May-27, Jun-27, Jul-27, Aug-27, Sep-27, Oct-27 | Break | MTM, Gas delta | 547481 | 465960 | -81521.3 | -81617.6 | 96.2702 | 0 | -26958 |
| T2 | TB-26-0037 | 102735 | 1 | CAPACITY | Heat rate call option | Jul-27, Aug-27, Sep-27 | Break | MTM, Power delta, Gas delta | 2,460,210.42 | 2,509,750.60 | 49540.2 | -2550.61 | 52090.8 | 1932.09 | -17270 |
| T2 | TB-26-0044 | 102801 | 1 | GENGAS | Monthly put option | Sep-26, Oct-26 | Break | MTM, Gas delta | -180768 | -158650 | 22118.4 | 22115.7 | 2.6929 | 0 | 12690.2 |
| T2 | TB-26-0055 | 102914 | 1 | CAPACITY | Heat rate call option | Oct-27, Nov-27, Dec-27 | Break | MTM, Gas delta | -488364 | -476894 | 11469.5 | 23089.7 | -11620.2 | -405.627 | 5960.43 |
| T3 | TB-26-0015 | 102498 | 1 | GENGAS | Fixed-price swap | Nov-26, Dec-26 | Break | MTM, Gas delta | -973659 | -817675 | 155983 | 155965 | 17.859 | 0 | 183000 |
| T4 | TB-26-0062 | not entered | 1 | LOAD | Fixed-price forward | Oct-26 to Dec-26 | Break | No ETRM value | -51962.2 | none | 51962.2 | 51962.2 | 0 | -30800 | 0 |

… (more columns in the original file)

**Sheet: By\_Deal**

| Check model against ETRM by book and by deal, July 31, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Differences are ETRM minus check model. RM-07 tests each deal line, and each leg of a collar on its own. A book is marked Break if any deal line in it breaks; RM-07 sets no separate book tolerance. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | MTM (\$) |   |   |   |   | Power delta (MWh) |   |   |   |   |
| Book | Deal lines |   | Breaks | MTM failed / delta only / no ETRM value |   | Check | ETRM | Difference |   |   | Check | ETRM | Difference |   |   |
| LOAD | 17 |   | 10 | 7 / 2 / 1 |   | 619194 | 679895 | 60701 |   |   | 521541 | 493230 | -28310.4 |   |   |
| HYDRO | 6 |   | 4 | 4 / 0 / 0 |   | 757546 | 759540 | 1994.55 |   |   | -155644 | -155647 | -3.0809 |   |   |
| GENGAS | 10 |   | 5 | 5 / 0 / 0 |   | 246921 | 313496 | 66574.6 |   |   | 0 | 0 | 0 |   |   |
| CAPACITY | 5 |   | 3 | 3 / 0 / 0 |   | 3,417,401.53 | 3,426,006.71 | 8605.18 |   |   | 114889 | 115432 | 542.975 |   |   |
| Total | 38 |   | 22 | 19 / 2 / 1 |   | 5,041,063.09 | 5,178,938.45 | 137875 |   |   | 480786 | 453015 | -27770.5 |   |   |
|   |   |   |   |   |   | MTM (\$) |   |   |   |   | Power delta (MWh) |   |   |   |   |
| Confirm ref | ETRM deal no. | Leg | Book | Product | Open volume | Check | ETRM | Difference | Tolerance | Test | Check | ETRM | Difference | Tolerance | Test |
| TB-24-0118 | 100874 | 1 | LOAD | Fixed-price forward | 51200 | 72931 | 72931.9 | 0.8819 | 2500 | Pass | 51200 | 51200 | 0 | 512 | Pass |
| TB-25-0009 | 101203 | 1 | LOAD | Fixed-price forward | 30720 | -1814.43 | -1812.9 | 1.5271 | 2500 | Pass | 30720 | 30720 | 0 | 307.2 | Pass |
| TB-25-0017 | 101340 | 1 | HYDRO | Fixed-price forward | 32500 | -48396.8 | -48395.9 | 0.8951 | 2500 | Pass | -32500 | -32500 | 0 | 325 | Pass |
| TB-25-0036 | 101577 | 1 | GENGAS | Fixed-price swap | 1215000 | 59666.7 | 59638.4 | -28.2521 | 2500 | Pass | 0 | 0 | 0 | 0 | n/a |
| TB-25-0042 | 101622 | 1 | LOAD | Fixed-price forward | 24480 | -326757 | -326753 | 4.1327 | 3267.57 | Pass | 24480 | 24480 | 0 | 244.8 | Pass |
| TB-25-0055 | 101790 | 1 | HYDRO | Fixed-price forward | 49280 | 265415 | 270770 | 5354.5 | 2654.15 | Break | -49280 | -49920 | -640 | 492.8 | Break |
| TB-25-0056 | 101791 | 1 | HYDRO | Fixed-price forward | 38080 | 163366 | 158705 | -4660.79 | 2500 | Break | -38080 | -37440 | 640 | 380.8 | Break |
| TB-25-0063 | 101854 | 1 | LOAD | Fixed-price forward | 98240 | 70580.3 | 79804.3 | 9224.08 | 2500 | Break | 98240 | 100160 | 1920 | 982.4 | Break |
| TB-25-0064 | 101855 | 1 | LOAD | Fixed-price forward | 76960 | 163189 | 153256 | -9932.2 | 2500 | Break | 76960 | 75040 | -1920 | 769.6 | Break |
| TB-25-0071 | 101932 | 1 | GENGAS | Fixed-price swap | 604000 | 118432 | 118431 | -1.3781 | 2500 | Pass | 0 | 0 | 0 | 0 | n/a |
| TB-25-0078 | 102011 | 1 | LOAD | Monthly call option | 10000 | 1444 | 1443.98 | -0.0165 | 2500 | Pass | 350.742 | 350.7 | -0.0424 | 100 | Pass |
| TB-25-0083 | 102066 | 1 | HYDRO | Monthly put option | 36960 | 266532 | 270744 | 4212.15 | 2665.32 | Break | -14675 | -14897.7 | -222.661 | 369.6 | Pass |
| TB-25-0090 | 102140 | 1 | GENGAS | Monthly call option | 906000 | 871752 | 720777 | -150974 | 8717.52 | Break | 0 | 0 | 0 | 0 | n/a |
| TB-25-0090 | 102140 | 2 | GENGAS | Monthly put option | 906000 | -516397 | -395391 | 121006 | 5163.97 | Break | 0 | 0 | 0 | 0 | n/a |
| TB-25-0096 | 102203 | 1 | CAPACITY | Heat rate call option | 20000 | 383818 | 383705 | -113.225 | 3838.18 | Pass | 19888.9 | 19916.6 | 27.7001 | 200 | Pass |
| TB-25-0101 | 102255 | 1 | LOAD | Fixed-price forward | 24000 | 52017.1 | 53910.4 | 1893.33 | 2500 | Pass | 24000 | 24320 | 320 | 240 | Break |
| TB-25-0102 | 102256 | 1 | LOAD | Fixed-price forward | 19200 | 58262.9 | 56438.6 | -1824.26 | 2500 | Pass | 19200 | 18880 | -320 | 192 | Break |
| TB-25-0110 | 102317 | 1 | GENGAS | Basis swap | 1510000 | 363612 | 363611 | -1.2422 | 3636.12 | Pass | 0 | 0 | 0 | 0 | n/a |
| TB-26-0004 | 102388 | 1 | LOAD | Monthly call option | 30000 | 221487 | 225360 | 3872.46 | 2500 | Break | 13536 | 13741.9 | 205.933 | 300 | Pass |
| TB-26-0004 | 102388 | 2 | LOAD | Monthly put option | 30000 | -120602 | -122042 | -1440 | 2500 | Pass | 6362.51 | 6434.6 | 72.095 | 300 | Pass |
| TB-26-0007 | 102421 | 1 | LOAD | Fixed-price forward | 18480 | 45358.5 | 45358.3 | -0.1591 | 2500 | Pass | 18480 | 18480 | 0 | 184.8 | Pass |
| TB-26-0011 | 102465 | 1 | CAPACITY | Heat rate call option | 60000 | 359456 | 307176 | -52279.2 | 3594.56 | Break | 26479.9 | 25468.7 | -1011.19 | 600 | Break |
| TB-26-0015 | 102498 | 1 | GENGAS | Fixed-price swap | 1041000 | -973659 | -817675 | 155983 | 9736.59 | Break | 0 | 0 | 0 | 0 | n/a |
| TB-26-0019 | 102540 | 1 | GENGAS | Monthly call option | 1070000 | 547481 | 465960 | -81521.3 | 5474.81 | Break | 0 | 0 | 0 | 0 | n/a |
| TB-26-0022 | 102571 | 1 | HYDRO | Monthly put option | 28560 | 144431 | 141514 | -2916.48 | 2500 | Break | -10309.2 | -10089.6 | 219.58 | 285.6 | Pass |
| TB-26-0028 | 102633 | 1 | HYDRO | Fixed-price forward | 10800 | -33800.9 | -33796.7 | 4.2757 | 2500 | Pass | -10800 | -10800 | 0 | 108 | Pass |
| TB-26-0031 | 102670 | 1 | LOAD | Fixed-price forward | 36960 | -123519 | -132027 | -8508.12 | 2500 | Break | 36960 | 37920 | 960 | 369.6 | Break |
| TB-26-0034 | 102702 | 1 | LOAD | Monthly call option | 30800 | 436570 | 444858 | 8288.32 | 4365.7 | Break | 15931.6 | 16303.3 | 371.655 | 308 | Break |
| TB-26-0037 | 102735 | 1 | CAPACITY | Heat rate call option | 92400 | 2,460,210.42 | 2,509,750.60 | 49540.2 | 24602.1 | Break | 76391.7 | 78323.8 | 1932.09 | 924 | Break |
| TB-26-0041 | 102768 | 1 | GENGAS | Fixed-price swap | 856000 | -15526 | -15527.3 | -1.2789 | 2500 | Pass | 0 | 0 | 0 | 0 | n/a |
| TB-26-0044 | 102801 | 1 | GENGAS | Monthly put option | 457500 | -180768 | -158650 | 22118.4 | 2500 | Break | 0 | 0 | 0 | 0 | n/a |
| TB-26-0046 | 102823 | 1 | LOAD | Fixed-price forward | 12960 | 12399 | 12398.7 | -0.2624 | 2500 | Pass | 12960 | 12960 | 0 | 129.6 | Pass |
| TB-26-0049 | 102850 | 1 | LOAD | Fixed-price forward | 36720 | 75080.2 | 78912.4 | 3832.16 | 2500 | Break | 36720 | 36960 | 240 | 367.2 | Pass |
| TB-26-0052 | 102881 | 1 | GENGAS | Basis swap | 755000 | -27672.1 | -27677.7 | -5.5925 | 2500 | Pass | 0 | 0 | 0 | 0 | n/a |
| TB-26-0055 | 102914 | 1 | CAPACITY | Heat rate call option | 49280 | -488364 | -476894 | 11469.5 | 4883.64 | Break | -28671.5 | -29077.1 | -405.627 | 492.8 | Pass |
| TB-26-0058 | 102939 | 1 | LOAD | Fixed-price forward | 24640 | 34530.6 | 37857.5 | 3326.93 | 2500 | Break | 24640 | 25280 | 640 | 246.4 | Break |
| TB-26-0061 | 102967 | 1 | CAPACITY | Fixed-price forward | 20800 | 702281 | 702269 | -12.0439 | 7022.81 | Pass | 20800 | 20800 | 0 | 208 | Pass |
| TB-26-0062 | none | 1 | LOAD | Fixed-price forward | 30800 | -51962.2 | 0 | 51962.2 | 2500 | No value | 30800 | 0 | -30800 | 308 | No value |

… (more columns in the original file)

**Sheet: By\_Month**

| Check model and ETRM by deal and delivery month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Differences are ETRM minus check model. Volumes, marks and contract terms are compared line by line to show where a difference starts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Total |   |   |   |   |   |   | 5,041,063.09 | 5,178,938.45 | 137875 | 480786 | 453015 |
|   |   |   |   |   | Volume (MWh or MMBtu) |   |   | ETRM input minus source |   |   | MTM (\$) |   |   | Power delta (MWh) |   |
| Confirm ref | Leg | Book | Type | Delivery month | Check | ETRM | Difference | Mark | Contract price | Heat rate / VOM | Check | ETRM | Difference | Check | ETRM |
| TB-24-0118 | 1 | LOAD | FWD | 2026-08-01 | 10400 | 10400 | 0 | 0 | 0 |   | 131393 | 131391 | -2.2496 | 10400 | 10400 |
| TB-24-0118 | 1 | LOAD | FWD | 2026-09-01 | 10000 | 10000 | 0 | 0 | 0 |   | -18648.6 | -18648.3 | 0.2132 | 10000 | 10000 |
| TB-24-0118 | 1 | LOAD | FWD | 2026-10-01 | 10800 | 10800 | 0 | 0 | 0 |   | -105846 | -105843 | 2.8721 | 10800 | 10800 |
| TB-24-0118 | 1 | LOAD | FWD | 2026-11-01 | 9600 | 9600 | 0 | 0 | 0 |   | -50736.1 | -50734.1 | 2.0063 | 9600 | 9600 |
| TB-24-0118 | 1 | LOAD | FWD | 2026-12-01 | 10400 | 10400 | 0 | 0 | 0 |   | 116769 | 116767 | -1.9602 | 10400 | 10400 |
| TB-25-0009 | 1 | LOAD | FWD | 2026-08-01 | 6240 | 6240 | 0 | 0 | 0 |   | 69524.6 | 69523.4 | -1.1924 | 6240 | 6240 |
| TB-25-0009 | 1 | LOAD | FWD | 2026-09-01 | 6000 | 6000 | 0 | 0 | 0 |   | -20116.6 | -20116.4 | 0.2216 | 6000 | 6000 |
| TB-25-0009 | 1 | LOAD | FWD | 2026-10-01 | 6480 | 6480 | 0 | 0 | 0 |   | -73120.3 | -73118.4 | 1.9852 | 6480 | 6480 |
| TB-25-0009 | 1 | LOAD | FWD | 2026-11-01 | 5760 | 5760 | 0 | 0 | 0 |   | -38960.8 | -38959.3 | 1.5338 | 5760 | 5760 |
| TB-25-0009 | 1 | LOAD | FWD | 2026-12-01 | 6240 | 6240 | 0 | 0 | 0 |   | 60858.7 | 60857.7 | -1.021 | 6240 | 6240 |
| TB-25-0017 | 1 | HYDRO | FWD | 2026-08-01 | 6560 | 6560 | 0 | 0 | 0 |   | -2479.84 | -2479.8 | 0.0389 | -6560 | -6560 |
| TB-25-0017 | 1 | HYDRO | FWD | 2026-09-01 | 6400 | 6400 | 0 | 0 | 0 |   | 28060.1 | 28059.8 | -0.316 | -6400 | -6400 |
| TB-25-0017 | 1 | HYDRO | FWD | 2026-10-01 | 6240 | 6240 | 0 | 0 | 0 |   | 30176.7 | 30175.8 | -0.8204 | -6240 | -6240 |
| TB-25-0017 | 1 | HYDRO | FWD | 2026-11-01 | 6740 | 6740 | 0 | 0 | 0 |   | -10699.6 | -10699.2 | 0.4259 | -6740 | -6740 |
| TB-25-0017 | 1 | HYDRO | FWD | 2026-12-01 | 6560 | 6560 | 0 | 0 | 0 |   | -93454.2 | -93452.6 | 1.5668 | -6560 | -6560 |
| TB-25-0036 | 1 | GENGAS | SWAP | 2026-08-01 | 155000 | 155000 | 0 | 0 | 0 |   | -268654 | -268649 | 4.9389 | 0 | 0 |
| TB-25-0036 | 1 | GENGAS | SWAP | 2026-09-01 | 150000 | 150000 | 0 | 0 | 0 |   | -254580 | -254579 | 1.4541 | 0 | 0 |
| TB-25-0036 | 1 | GENGAS | SWAP | 2026-10-01 | 155000 | 155000 | 0 | 0 | 0 |   | -211283 | -211276 | 6.6803 | 0 | 0 |
| TB-25-0036 | 1 | GENGAS | SWAP | 2026-11-01 | 150000 | 150000 | 0 | 0 | 0 |   | 13893.4 | 13892.9 | -0.5192 | 0 | 0 |
| TB-25-0036 | 1 | GENGAS | SWAP | 2026-12-01 | 155000 | 155000 | 0 | 0 | 0 |   | 270059 | 270056 | -2.6339 | 0 | 0 |
| TB-25-0036 | 1 | GENGAS | SWAP | 2027-01-01 | 155000 | 155000 | 0 | 0 | 0 |   | 344308 | 344287 | -21.0623 | 0 | 0 |
| TB-25-0036 | 1 | GENGAS | SWAP | 2027-02-01 | 140000 | 140000 | 0 | 0 | 0 |   | 191147 | 191126 | -20.3423 | 0 | 0 |
| TB-25-0036 | 1 | GENGAS | SWAP | 2027-03-01 | 155000 | 155000 | 0 | 0 | 0 |   | -25223.6 | -25220.4 | 3.2325 | 0 | 0 |
| TB-25-0042 | 1 | LOAD | FWD | 2026-08-01 | 12480 | 12480 | 0 | 0 | 0 |   | -78215.2 | -78213.9 | 1.3402 | 12480 | 12480 |
| TB-25-0042 | 1 | LOAD | FWD | 2026-09-01 | 12000 | 12000 | 0 | 0 | 0 |   | -248542 | -248539 | 2.7925 | 12000 | 12000 |
| TB-25-0055 | 1 | HYDRO | FWD | 2027-04-01 | 16640 | 16640 | 0 | 0 | 0 |   | 23944.9 | 23941.9 | -2.9474 | -16640 | -16640 |
| TB-25-0055 | 1 | HYDRO | FWD | 2027-05-01 | 16000 | 16640 | 640 | 0 | 0 |   | 134324 | 139684 | 5360.59 | -16000 | -16640 |
| TB-25-0055 | 1 | HYDRO | FWD | 2027-06-01 | 16640 | 16640 | 0 | 0 | 0 |   | 107147 | 107144 | -3.1443 | -16640 | -16640 |
| TB-25-0056 | 1 | HYDRO | FWD | 2027-04-01 | 12160 | 12160 | 0 | 0 | 0 |   | -29439.5 | -29435.9 | 3.6204 | -12160 | -12160 |
| TB-25-0056 | 1 | HYDRO | FWD | 2027-05-01 | 13760 | 13120 | -640 | 0 | 0 |   | 100045 | 95383 | -4661.69 | -13760 | -13120 |
| TB-25-0056 | 1 | HYDRO | FWD | 2027-06-01 | 12160 | 12160 | 0 | 0 | 0 |   | 92760.4 | 92757.7 | -2.723 | -12160 | -12160 |
| TB-25-0063 | 1 | LOAD | FWD | 2027-01-01 | 8000 | 8320 | 320 | 0 | 0 |   | 148118 | 154034 | 5916.25 | 8000 | 8320 |
| TB-25-0063 | 1 | LOAD | FWD | 2027-02-01 | 7680 | 7680 | 0 | 0 | 0 |   | 76431.3 | 76423.5 | -7.8506 | 7680 | 7680 |
| TB-25-0063 | 1 | LOAD | FWD | 2027-03-01 | 8640 | 8640 | 0 | 0 | 0 |   | -75730.9 | -75721.4 | 9.5714 | 8640 | 8640 |
| TB-25-0063 | 1 | LOAD | FWD | 2027-04-01 | 8320 | 8320 | 0 | 0 | 0 |   | -160414 | -160395 | 19.7459 | 8320 | 8320 |
| TB-25-0063 | 1 | LOAD | FWD | 2027-05-01 | 8000 | 8320 | 320 | 0 | 0 |   | -209473 | -217833 | -8359.67 | 8000 | 8320 |
| TB-25-0063 | 1 | LOAD | FWD | 2027-06-01 | 8320 | 8320 | 0 | 0 | 0 |   | -201182 | -201176 | 5.9014 | 8320 | 8320 |
| TB-25-0063 | 1 | LOAD | FWD | 2027-07-01 | 8320 | 8640 | 320 | 0 | 0 |   | 93608.2 | 97204.8 | 3596.55 | 8320 | 8640 |
| TB-25-0063 | 1 | LOAD | FWD | 2027-08-01 | 8320 | 8320 | 0 | 0 | 0 |   | 218043 | 218024 | -19.6157 | 8320 | 8320 |
| TB-25-0063 | 1 | LOAD | FWD | 2027-09-01 | 8000 | 8320 | 320 | 0 | 0 |   | 67956.4 | 70665.5 | 2709.12 | 8000 | 8320 |
| TB-25-0063 | 1 | LOAD | FWD | 2027-10-01 | 8320 | 8320 | 0 | 0 | 0 |   | -26244.5 | -26240.3 | 4.2263 | 8320 | 8320 |
| TB-25-0063 | 1 | LOAD | FWD | 2027-11-01 | 8000 | 8320 | 320 | 0 | 0 |   | 8237.72 | 8565.7 | 327.981 | 8000 | 8320 |
| TB-25-0063 | 1 | LOAD | FWD | 2027-12-01 | 8320 | 8640 | 320 | 0 | 0 |   | 131231 | 136253 | 5021.87 | 8320 | 8640 |
| TB-25-0064 | 1 | LOAD | FWD | 2027-01-01 | 6880 | 6560 | -320 | 0 | 0 |   | 149769 | 142795 | -6973.83 | 6880 | 6560 |
| TB-25-0064 | 1 | LOAD | FWD | 2027-02-01 | 5760 | 5760 | 0 | 0 | 0 |   | 87956.1 | 87947 | -9.0311 | 5760 | 5760 |
| TB-25-0064 | 1 | LOAD | FWD | 2027-03-01 | 6220 | 6220 | 0 | 0 | 0 |   | -363.866 | -363.82 | 0.046 | 6220 | 6220 |
| TB-25-0064 | 1 | LOAD | FWD | 2027-04-01 | 6080 | 6080 | 0 | 0 | 0 |   | -63903.8 | -63895.9 | 7.8617 | 6080 | 6080 |
| TB-25-0064 | 1 | LOAD | FWD | 2027-05-01 | 6880 | 6560 | -320 | 0 | 0 |   | -138729 | -132264 | 6464.2 | 6880 | 6560 |
| TB-25-0064 | 1 | LOAD | FWD | 2027-06-01 | 6080 | 6080 | 0 | 0 | 0 |   | -124562 | -124559 | 3.6534 | 6080 | 6080 |
| TB-25-0064 | 1 | LOAD | FWD | 2027-07-01 | 6560 | 6240 | -320 | 0 | 0 |   | -13850.6 | -13174.4 | 676.153 | 6560 | 6240 |
| TB-25-0064 | 1 | LOAD | FWD | 2027-08-01 | 6560 | 6560 | 0 | 0 | 0 |   | 49696.2 | 49691.8 | -4.467 | 6560 | 6560 |
| TB-25-0064 | 1 | LOAD | FWD | 2027-09-01 | 6400 | 6080 | -320 | 0 | 0 |   | 23623.7 | 22439.6 | -1184.08 | 6400 | 6080 |
| TB-25-0064 | 1 | LOAD | FWD | 2027-10-01 | 6560 | 6560 | 0 | 0 | 0 |   | 12666.5 | 12664.5 | -2.0371 | 6560 | 6560 |
| TB-25-0064 | 1 | LOAD | FWD | 2027-11-01 | 6420 | 6100 | -320 | 0 | 0 |   | 51906.8 | 49310.8 | -2596.03 | 6420 | 6100 |
| TB-25-0064 | 1 | LOAD | FWD | 2027-12-01 | 6560 | 6240 | -320 | 0 | 0 |   | 128980 | 122665 | -6314.63 | 6560 | 6240 |

… (205 more rows and more columns in the original file)

**Sheet: Checks**

| Model checks |   |   |   |   |   |
|---|---|---|---|---|---|
| Overall: all checks OK |   |   |   |   |   |
| # | Check | Result | Expected | Status | Why it matters |
| 1 | Valuation date on every ETRM line matches Control (lines that do not) | 0 | 0 | OK | Stops last month's extract being compared |
| 2 | ETRM lines from a different run ID | 0 | 0 | OK | One final run only |
| 3 | Confirm lines the model cannot value (product, hub or profile) | 0 | 0 | OK | A new product type needs new formulas |
| 4 | Deals traded after the valuation date | 0 | 0 | OK | Out of scope if any |
| 5 | Amendments that need reading by hand | 0 | 0 | OK | Only quantity, price and standard payment terms are automatic |
| 6 | ETRM lines with no matching confirm line | 0 | 0 | OK | Catches expired, cancelled or unconfirmed deals still being valued |
| 7 | ETRM lines that repeat a deal, leg and month | 0 | 0 | OK | Double counting |
| 8 | ETRM MTM in By\_Deal less total of the extract (\$) | 0 | 0 | OK | Nothing dropped between the extract and the comparison |
| 9 | Check MTM in By\_Deal less total of the Model tab (\$) | 0 | 0 | OK | Every deal falls in one of the four books |
| 10 | Model lines without a value (missing mark or curve point) | 0 | 0 | OK | Missing mark, or payment date past the last curve point |
| 11 | Option lines at or past expiry | 0 | 0 | OK | Expired months are out of scope |
| 12 | Delivery years with fewer than six NERC holidays loaded | 0 | 0 | OK | The same gap that caused T1 |
| 13 | March and November months in scope with no clock change loaded | 0 | 0 | OK | Off-peak hours would be wrong by one |
| 14 | ETRM lines where a mark differs from the marks sheet | 0 | 0 | OK | Information: prices agree, so no price ticket |
| 15 | ETRM lines where price, heat rate or VOM differs from the confirm | 0 | 0 | OK | Information: contract prices agree |
| 16 | Breaks without an accepted cause | 0 | 0 | OK | RM-07 section 6 |
| 17 | Largest gap between the cause split and the deal difference (\$) | 0 | 0 | OK | The dollars add up deal by deal |
| 18 | Largest gap on any ETRM line, re-run with all five causes (\$) | 0.005 | 0.01 | OK | The five causes explain the whole extract. Allows a cent for rounding |
| 19 | Heat rate deals where Kirk is outside tolerance of the numerical value | 0 | 0 | OK | Confirms Kirk is good enough here |
| 20 | Heat rate option months in the numerical check less those in the model | 0 | 0 | OK | Capacity of HR\_Check is 16 option months |
| 21 | Input rows beyond capacity | 0 | 0 | OK | See capacity note on Control |

**Sheet: Model**

| Check model: value and deltas by deal and delivery month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Confirm terms with all signed amendments, current marks (7/31/2026), full NERC calendar. This is the check value. No ETRM figures are used here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Holidays | Prices | Power vols | Gas vols | Correlation | Amendments | Missing deals | DF interpolation |   |   |   |   |   |   |
|   |   | All | Current | Current | Current | Current | All signed | Keep | Log DF |   |   |   |   |   |   |
| Row | Deal # | Key | Confirm ref | Leg | Book | Type | Hub | Profile | Sign | Delivery month | Month # | Quantity (MW or MMBtu/d) | Hours or days | Volume (MWh or MMBtu) | Fixed price / strike |
| 1 | 1 | TB-24-0118\|1\|2026-08 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 25 | 416 | 10400 | 56.45 |
| 2 | 1 | TB-24-0118\|1\|2026-09 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 25 | 400 | 10000 | 56.45 |
| 3 | 1 | TB-24-0118\|1\|2026-10 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-10-01 | 3 | 25 | 432 | 10800 | 56.45 |
| 4 | 1 | TB-24-0118\|1\|2026-11 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-11-01 | 4 | 25 | 384 | 9600 | 56.45 |
| 5 | 1 | TB-24-0118\|1\|2026-12 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-12-01 | 5 | 25 | 416 | 10400 | 56.45 |
| 6 | 2 | TB-25-0009\|1\|2026-08 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 15 | 416 | 6240 | 57.95 |
| 7 | 2 | TB-25-0009\|1\|2026-09 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 15 | 400 | 6000 | 57.95 |
| 8 | 2 | TB-25-0009\|1\|2026-10 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-10-01 | 3 | 15 | 432 | 6480 | 57.95 |
| 9 | 2 | TB-25-0009\|1\|2026-11 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-11-01 | 4 | 15 | 384 | 5760 | 57.95 |
| 10 | 2 | TB-25-0009\|1\|2026-12 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-12-01 | 5 | 15 | 416 | 6240 | 57.95 |
| 11 | 3 | TB-25-0017\|1\|2026-08 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-08-01 | 1 | 20 | 328 | 6560 | 41.95 |
| 12 | 3 | TB-25-0017\|1\|2026-09 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-09-01 | 2 | 20 | 320 | 6400 | 41.95 |
| 13 | 3 | TB-25-0017\|1\|2026-10 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-10-01 | 3 | 20 | 312 | 6240 | 41.95 |
| 14 | 3 | TB-25-0017\|1\|2026-11 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-11-01 | 4 | 20 | 337 | 6740 | 41.95 |
| 15 | 3 | TB-25-0017\|1\|2026-12 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-12-01 | 5 | 20 | 328 | 6560 | 41.95 |
| 16 | 4 | TB-25-0036\|1\|2026-08 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-08-01 | 1 | 5000 | 31 | 155000 | 4.735 |
| 17 | 4 | TB-25-0036\|1\|2026-09 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-09-01 | 2 | 5000 | 30 | 150000 | 4.735 |
| 18 | 4 | TB-25-0036\|1\|2026-10 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-10-01 | 3 | 5000 | 31 | 155000 | 4.735 |
| 19 | 4 | TB-25-0036\|1\|2026-11 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-11-01 | 4 | 5000 | 30 | 150000 | 4.735 |
| 20 | 4 | TB-25-0036\|1\|2026-12 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-12-01 | 5 | 5000 | 31 | 155000 | 4.735 |
| 21 | 4 | TB-25-0036\|1\|2027-01 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-01-01 | 6 | 5000 | 31 | 155000 | 4.735 |
| 22 | 4 | TB-25-0036\|1\|2027-02 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-02-01 | 7 | 5000 | 28 | 140000 | 4.735 |
| 23 | 4 | TB-25-0036\|1\|2027-03 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-03-01 | 8 | 5000 | 31 | 155000 | 4.735 |
| 24 | 5 | TB-25-0042\|1\|2026-08 | TB-25-0042 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 30 | 416 | 12480 | 75.45 |
| 25 | 5 | TB-25-0042\|1\|2026-09 | TB-25-0042 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 30 | 400 | 12000 | 75.45 |
| 26 | 6 | TB-25-0055\|1\|2027-04 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-04-01 | 9 | 40 | 416 | 16640 | 33.65 |
| 27 | 6 | TB-25-0055\|1\|2027-05 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-05-01 | 10 | 40 | 400 | 16000 | 33.65 |
| 28 | 6 | TB-25-0055\|1\|2027-06 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-06-01 | 11 | 40 | 416 | 16640 | 33.65 |
| 29 | 7 | TB-25-0056\|1\|2027-04 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-04-01 | 9 | 40 | 304 | 12160 | 23.1 |
| 30 | 7 | TB-25-0056\|1\|2027-05 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-05-01 | 10 | 40 | 344 | 13760 | 23.1 |
| 31 | 7 | TB-25-0056\|1\|2027-06 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-06-01 | 11 | 40 | 304 | 12160 | 23.1 |
| 32 | 8 | TB-25-0063\|1\|2027-01 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-01-01 | 6 | 20 | 400 | 8000 | 52 |
| 33 | 8 | TB-25-0063\|1\|2027-02 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-02-01 | 7 | 20 | 384 | 7680 | 52 |
| 34 | 8 | TB-25-0063\|1\|2027-03 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-03-01 | 8 | 20 | 432 | 8640 | 52 |
| 35 | 8 | TB-25-0063\|1\|2027-04 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-04-01 | 9 | 20 | 416 | 8320 | 52 |
| 36 | 8 | TB-25-0063\|1\|2027-05 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-05-01 | 10 | 20 | 400 | 8000 | 52 |
| 37 | 8 | TB-25-0063\|1\|2027-06 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-06-01 | 11 | 20 | 416 | 8320 | 52 |
| 38 | 8 | TB-25-0063\|1\|2027-07 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-07-01 | 12 | 20 | 416 | 8320 | 52 |
| 39 | 8 | TB-25-0063\|1\|2027-08 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-08-01 | 13 | 20 | 416 | 8320 | 52 |
| 40 | 8 | TB-25-0063\|1\|2027-09 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-09-01 | 14 | 20 | 400 | 8000 | 52 |
| 41 | 8 | TB-25-0063\|1\|2027-10 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-10-01 | 15 | 20 | 416 | 8320 | 52 |
| 42 | 8 | TB-25-0063\|1\|2027-11 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-11-01 | 16 | 20 | 400 | 8000 | 52 |
| 43 | 8 | TB-25-0063\|1\|2027-12 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-12-01 | 17 | 20 | 416 | 8320 | 52 |
| 44 | 9 | TB-25-0064\|1\|2027-01 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-01-01 | 6 | 20 | 344 | 6880 | 36.4 |
| 45 | 9 | TB-25-0064\|1\|2027-02 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-02-01 | 7 | 20 | 288 | 5760 | 36.4 |
| 46 | 9 | TB-25-0064\|1\|2027-03 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-03-01 | 8 | 20 | 311 | 6220 | 36.4 |
| 47 | 9 | TB-25-0064\|1\|2027-04 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-04-01 | 9 | 20 | 304 | 6080 | 36.4 |
| 48 | 9 | TB-25-0064\|1\|2027-05 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-05-01 | 10 | 20 | 344 | 6880 | 36.4 |
| 49 | 9 | TB-25-0064\|1\|2027-06 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-06-01 | 11 | 20 | 304 | 6080 | 36.4 |
| 50 | 9 | TB-25-0064\|1\|2027-07 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-07-01 | 12 | 20 | 328 | 6560 | 36.4 |
| 51 | 9 | TB-25-0064\|1\|2027-08 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-08-01 | 13 | 20 | 328 | 6560 | 36.4 |
| 52 | 9 | TB-25-0064\|1\|2027-09 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-09-01 | 14 | 20 | 320 | 6400 | 36.4 |
| 53 | 9 | TB-25-0064\|1\|2027-10 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-10-01 | 15 | 20 | 328 | 6560 | 36.4 |
| 54 | 9 | TB-25-0064\|1\|2027-11 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-11-01 | 16 | 20 | 321 | 6420 | 36.4 |
| 55 | 9 | TB-25-0064\|1\|2027-12 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-12-01 | 17 | 20 | 328 | 6560 | 36.4 |

… (205 more rows and more columns in the original file)

**Sheet: Run\_1\_Calendar**

| Re-run for T1: calendar |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same formulas as Model. Only the settings in row 5 differ. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Holidays | Prices | Power vols | Gas vols | Correlation | Amendments | Missing deals | DF interpolation |   |   |   |   |   |   |
|   |   | Omit year | Current | Current | Current | Current | All signed | Keep | Log DF |   |   |   |   |   |   |
| Row | Deal # | Key | Confirm ref | Leg | Book | Type | Hub | Profile | Sign | Delivery month | Month # | Quantity (MW or MMBtu/d) | Hours or days | Volume (MWh or MMBtu) | Fixed price / strike |
| 1 | 1 | TB-24-0118\|1\|2026-08 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 25 | 416 | 10400 | 56.45 |
| 2 | 1 | TB-24-0118\|1\|2026-09 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 25 | 400 | 10000 | 56.45 |
| 3 | 1 | TB-24-0118\|1\|2026-10 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-10-01 | 3 | 25 | 432 | 10800 | 56.45 |
| 4 | 1 | TB-24-0118\|1\|2026-11 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-11-01 | 4 | 25 | 384 | 9600 | 56.45 |
| 5 | 1 | TB-24-0118\|1\|2026-12 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-12-01 | 5 | 25 | 416 | 10400 | 56.45 |
| 6 | 2 | TB-25-0009\|1\|2026-08 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 15 | 416 | 6240 | 57.95 |
| 7 | 2 | TB-25-0009\|1\|2026-09 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 15 | 400 | 6000 | 57.95 |
| 8 | 2 | TB-25-0009\|1\|2026-10 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-10-01 | 3 | 15 | 432 | 6480 | 57.95 |
| 9 | 2 | TB-25-0009\|1\|2026-11 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-11-01 | 4 | 15 | 384 | 5760 | 57.95 |
| 10 | 2 | TB-25-0009\|1\|2026-12 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-12-01 | 5 | 15 | 416 | 6240 | 57.95 |
| 11 | 3 | TB-25-0017\|1\|2026-08 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-08-01 | 1 | 20 | 328 | 6560 | 41.95 |
| 12 | 3 | TB-25-0017\|1\|2026-09 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-09-01 | 2 | 20 | 320 | 6400 | 41.95 |
| 13 | 3 | TB-25-0017\|1\|2026-10 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-10-01 | 3 | 20 | 312 | 6240 | 41.95 |
| 14 | 3 | TB-25-0017\|1\|2026-11 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-11-01 | 4 | 20 | 337 | 6740 | 41.95 |
| 15 | 3 | TB-25-0017\|1\|2026-12 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-12-01 | 5 | 20 | 328 | 6560 | 41.95 |
| 16 | 4 | TB-25-0036\|1\|2026-08 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-08-01 | 1 | 5000 | 31 | 155000 | 4.735 |
| 17 | 4 | TB-25-0036\|1\|2026-09 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-09-01 | 2 | 5000 | 30 | 150000 | 4.735 |
| 18 | 4 | TB-25-0036\|1\|2026-10 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-10-01 | 3 | 5000 | 31 | 155000 | 4.735 |
| 19 | 4 | TB-25-0036\|1\|2026-11 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-11-01 | 4 | 5000 | 30 | 150000 | 4.735 |
| 20 | 4 | TB-25-0036\|1\|2026-12 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-12-01 | 5 | 5000 | 31 | 155000 | 4.735 |
| 21 | 4 | TB-25-0036\|1\|2027-01 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-01-01 | 6 | 5000 | 31 | 155000 | 4.735 |
| 22 | 4 | TB-25-0036\|1\|2027-02 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-02-01 | 7 | 5000 | 28 | 140000 | 4.735 |
| 23 | 4 | TB-25-0036\|1\|2027-03 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-03-01 | 8 | 5000 | 31 | 155000 | 4.735 |
| 24 | 5 | TB-25-0042\|1\|2026-08 | TB-25-0042 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 30 | 416 | 12480 | 75.45 |
| 25 | 5 | TB-25-0042\|1\|2026-09 | TB-25-0042 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 30 | 400 | 12000 | 75.45 |
| 26 | 6 | TB-25-0055\|1\|2027-04 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-04-01 | 9 | 40 | 416 | 16640 | 33.65 |
| 27 | 6 | TB-25-0055\|1\|2027-05 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-05-01 | 10 | 40 | 416 | 16640 | 33.65 |
| 28 | 6 | TB-25-0055\|1\|2027-06 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-06-01 | 11 | 40 | 416 | 16640 | 33.65 |
| 29 | 7 | TB-25-0056\|1\|2027-04 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-04-01 | 9 | 40 | 304 | 12160 | 23.1 |
| 30 | 7 | TB-25-0056\|1\|2027-05 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-05-01 | 10 | 40 | 328 | 13120 | 23.1 |
| 31 | 7 | TB-25-0056\|1\|2027-06 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-06-01 | 11 | 40 | 304 | 12160 | 23.1 |
| 32 | 8 | TB-25-0063\|1\|2027-01 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-01-01 | 6 | 20 | 416 | 8320 | 52 |
| 33 | 8 | TB-25-0063\|1\|2027-02 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-02-01 | 7 | 20 | 384 | 7680 | 52 |
| 34 | 8 | TB-25-0063\|1\|2027-03 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-03-01 | 8 | 20 | 432 | 8640 | 52 |
| 35 | 8 | TB-25-0063\|1\|2027-04 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-04-01 | 9 | 20 | 416 | 8320 | 52 |
| 36 | 8 | TB-25-0063\|1\|2027-05 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-05-01 | 10 | 20 | 416 | 8320 | 52 |
| 37 | 8 | TB-25-0063\|1\|2027-06 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-06-01 | 11 | 20 | 416 | 8320 | 52 |
| 38 | 8 | TB-25-0063\|1\|2027-07 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-07-01 | 12 | 20 | 432 | 8640 | 52 |
| 39 | 8 | TB-25-0063\|1\|2027-08 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-08-01 | 13 | 20 | 416 | 8320 | 52 |
| 40 | 8 | TB-25-0063\|1\|2027-09 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-09-01 | 14 | 20 | 416 | 8320 | 52 |
| 41 | 8 | TB-25-0063\|1\|2027-10 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-10-01 | 15 | 20 | 416 | 8320 | 52 |
| 42 | 8 | TB-25-0063\|1\|2027-11 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-11-01 | 16 | 20 | 416 | 8320 | 52 |
| 43 | 8 | TB-25-0063\|1\|2027-12 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-12-01 | 17 | 20 | 432 | 8640 | 52 |
| 44 | 9 | TB-25-0064\|1\|2027-01 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-01-01 | 6 | 20 | 328 | 6560 | 36.4 |
| 45 | 9 | TB-25-0064\|1\|2027-02 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-02-01 | 7 | 20 | 288 | 5760 | 36.4 |
| 46 | 9 | TB-25-0064\|1\|2027-03 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-03-01 | 8 | 20 | 311 | 6220 | 36.4 |
| 47 | 9 | TB-25-0064\|1\|2027-04 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-04-01 | 9 | 20 | 304 | 6080 | 36.4 |
| 48 | 9 | TB-25-0064\|1\|2027-05 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-05-01 | 10 | 20 | 328 | 6560 | 36.4 |
| 49 | 9 | TB-25-0064\|1\|2027-06 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-06-01 | 11 | 20 | 304 | 6080 | 36.4 |
| 50 | 9 | TB-25-0064\|1\|2027-07 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-07-01 | 12 | 20 | 312 | 6240 | 36.4 |
| 51 | 9 | TB-25-0064\|1\|2027-08 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-08-01 | 13 | 20 | 328 | 6560 | 36.4 |
| 52 | 9 | TB-25-0064\|1\|2027-09 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-09-01 | 14 | 20 | 304 | 6080 | 36.4 |
| 53 | 9 | TB-25-0064\|1\|2027-10 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-10-01 | 15 | 20 | 328 | 6560 | 36.4 |
| 54 | 9 | TB-25-0064\|1\|2027-11 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-11-01 | 16 | 20 | 305 | 6100 | 36.4 |
| 55 | 9 | TB-25-0064\|1\|2027-12 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-12-01 | 17 | 20 | 312 | 6240 | 36.4 |

… (205 more rows and more columns in the original file)

**Sheet: Run\_2\_GasVol**

| Re-run for T2: Sumas gas vols |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same formulas as Model. Only the settings in row 5 differ. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Holidays | Prices | Power vols | Gas vols | Correlation | Amendments | Missing deals | DF interpolation |   |   |   |   |   |   |
|   |   | All | Current | Current | Prior | Current | All signed | Keep | Log DF |   |   |   |   |   |   |
| Row | Deal # | Key | Confirm ref | Leg | Book | Type | Hub | Profile | Sign | Delivery month | Month # | Quantity (MW or MMBtu/d) | Hours or days | Volume (MWh or MMBtu) | Fixed price / strike |
| 1 | 1 | TB-24-0118\|1\|2026-08 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 25 | 416 | 10400 | 56.45 |
| 2 | 1 | TB-24-0118\|1\|2026-09 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 25 | 400 | 10000 | 56.45 |
| 3 | 1 | TB-24-0118\|1\|2026-10 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-10-01 | 3 | 25 | 432 | 10800 | 56.45 |
| 4 | 1 | TB-24-0118\|1\|2026-11 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-11-01 | 4 | 25 | 384 | 9600 | 56.45 |
| 5 | 1 | TB-24-0118\|1\|2026-12 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-12-01 | 5 | 25 | 416 | 10400 | 56.45 |
| 6 | 2 | TB-25-0009\|1\|2026-08 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 15 | 416 | 6240 | 57.95 |
| 7 | 2 | TB-25-0009\|1\|2026-09 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 15 | 400 | 6000 | 57.95 |
| 8 | 2 | TB-25-0009\|1\|2026-10 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-10-01 | 3 | 15 | 432 | 6480 | 57.95 |
| 9 | 2 | TB-25-0009\|1\|2026-11 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-11-01 | 4 | 15 | 384 | 5760 | 57.95 |
| 10 | 2 | TB-25-0009\|1\|2026-12 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-12-01 | 5 | 15 | 416 | 6240 | 57.95 |
| 11 | 3 | TB-25-0017\|1\|2026-08 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-08-01 | 1 | 20 | 328 | 6560 | 41.95 |
| 12 | 3 | TB-25-0017\|1\|2026-09 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-09-01 | 2 | 20 | 320 | 6400 | 41.95 |
| 13 | 3 | TB-25-0017\|1\|2026-10 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-10-01 | 3 | 20 | 312 | 6240 | 41.95 |
| 14 | 3 | TB-25-0017\|1\|2026-11 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-11-01 | 4 | 20 | 337 | 6740 | 41.95 |
| 15 | 3 | TB-25-0017\|1\|2026-12 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-12-01 | 5 | 20 | 328 | 6560 | 41.95 |
| 16 | 4 | TB-25-0036\|1\|2026-08 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-08-01 | 1 | 5000 | 31 | 155000 | 4.735 |
| 17 | 4 | TB-25-0036\|1\|2026-09 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-09-01 | 2 | 5000 | 30 | 150000 | 4.735 |
| 18 | 4 | TB-25-0036\|1\|2026-10 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-10-01 | 3 | 5000 | 31 | 155000 | 4.735 |
| 19 | 4 | TB-25-0036\|1\|2026-11 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-11-01 | 4 | 5000 | 30 | 150000 | 4.735 |
| 20 | 4 | TB-25-0036\|1\|2026-12 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-12-01 | 5 | 5000 | 31 | 155000 | 4.735 |
| 21 | 4 | TB-25-0036\|1\|2027-01 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-01-01 | 6 | 5000 | 31 | 155000 | 4.735 |
| 22 | 4 | TB-25-0036\|1\|2027-02 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-02-01 | 7 | 5000 | 28 | 140000 | 4.735 |
| 23 | 4 | TB-25-0036\|1\|2027-03 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-03-01 | 8 | 5000 | 31 | 155000 | 4.735 |
| 24 | 5 | TB-25-0042\|1\|2026-08 | TB-25-0042 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 30 | 416 | 12480 | 75.45 |
| 25 | 5 | TB-25-0042\|1\|2026-09 | TB-25-0042 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 30 | 400 | 12000 | 75.45 |
| 26 | 6 | TB-25-0055\|1\|2027-04 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-04-01 | 9 | 40 | 416 | 16640 | 33.65 |
| 27 | 6 | TB-25-0055\|1\|2027-05 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-05-01 | 10 | 40 | 400 | 16000 | 33.65 |
| 28 | 6 | TB-25-0055\|1\|2027-06 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-06-01 | 11 | 40 | 416 | 16640 | 33.65 |
| 29 | 7 | TB-25-0056\|1\|2027-04 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-04-01 | 9 | 40 | 304 | 12160 | 23.1 |
| 30 | 7 | TB-25-0056\|1\|2027-05 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-05-01 | 10 | 40 | 344 | 13760 | 23.1 |
| 31 | 7 | TB-25-0056\|1\|2027-06 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-06-01 | 11 | 40 | 304 | 12160 | 23.1 |
| 32 | 8 | TB-25-0063\|1\|2027-01 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-01-01 | 6 | 20 | 400 | 8000 | 52 |
| 33 | 8 | TB-25-0063\|1\|2027-02 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-02-01 | 7 | 20 | 384 | 7680 | 52 |
| 34 | 8 | TB-25-0063\|1\|2027-03 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-03-01 | 8 | 20 | 432 | 8640 | 52 |
| 35 | 8 | TB-25-0063\|1\|2027-04 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-04-01 | 9 | 20 | 416 | 8320 | 52 |
| 36 | 8 | TB-25-0063\|1\|2027-05 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-05-01 | 10 | 20 | 400 | 8000 | 52 |
| 37 | 8 | TB-25-0063\|1\|2027-06 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-06-01 | 11 | 20 | 416 | 8320 | 52 |
| 38 | 8 | TB-25-0063\|1\|2027-07 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-07-01 | 12 | 20 | 416 | 8320 | 52 |
| 39 | 8 | TB-25-0063\|1\|2027-08 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-08-01 | 13 | 20 | 416 | 8320 | 52 |
| 40 | 8 | TB-25-0063\|1\|2027-09 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-09-01 | 14 | 20 | 400 | 8000 | 52 |
| 41 | 8 | TB-25-0063\|1\|2027-10 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-10-01 | 15 | 20 | 416 | 8320 | 52 |
| 42 | 8 | TB-25-0063\|1\|2027-11 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-11-01 | 16 | 20 | 400 | 8000 | 52 |
| 43 | 8 | TB-25-0063\|1\|2027-12 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-12-01 | 17 | 20 | 416 | 8320 | 52 |
| 44 | 9 | TB-25-0064\|1\|2027-01 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-01-01 | 6 | 20 | 344 | 6880 | 36.4 |
| 45 | 9 | TB-25-0064\|1\|2027-02 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-02-01 | 7 | 20 | 288 | 5760 | 36.4 |
| 46 | 9 | TB-25-0064\|1\|2027-03 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-03-01 | 8 | 20 | 311 | 6220 | 36.4 |
| 47 | 9 | TB-25-0064\|1\|2027-04 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-04-01 | 9 | 20 | 304 | 6080 | 36.4 |
| 48 | 9 | TB-25-0064\|1\|2027-05 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-05-01 | 10 | 20 | 344 | 6880 | 36.4 |
| 49 | 9 | TB-25-0064\|1\|2027-06 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-06-01 | 11 | 20 | 304 | 6080 | 36.4 |
| 50 | 9 | TB-25-0064\|1\|2027-07 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-07-01 | 12 | 20 | 328 | 6560 | 36.4 |
| 51 | 9 | TB-25-0064\|1\|2027-08 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-08-01 | 13 | 20 | 328 | 6560 | 36.4 |
| 52 | 9 | TB-25-0064\|1\|2027-09 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-09-01 | 14 | 20 | 320 | 6400 | 36.4 |
| 53 | 9 | TB-25-0064\|1\|2027-10 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-10-01 | 15 | 20 | 328 | 6560 | 36.4 |
| 54 | 9 | TB-25-0064\|1\|2027-11 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-11-01 | 16 | 20 | 321 | 6420 | 36.4 |
| 55 | 9 | TB-25-0064\|1\|2027-12 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-12-01 | 17 | 20 | 328 | 6560 | 36.4 |

… (205 more rows and more columns in the original file)

**Sheet: Run\_3\_Amendment**

| Re-run for T3: amendment ignored |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same formulas as Model. Only the settings in row 5 differ. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Holidays | Prices | Power vols | Gas vols | Correlation | Amendments | Missing deals | DF interpolation |   |   |   |   |   |   |
|   |   | All | Current | Current | Current | Current | As ETRM | Keep | Log DF |   |   |   |   |   |   |
| Row | Deal # | Key | Confirm ref | Leg | Book | Type | Hub | Profile | Sign | Delivery month | Month # | Quantity (MW or MMBtu/d) | Hours or days | Volume (MWh or MMBtu) | Fixed price / strike |
| 1 | 1 | TB-24-0118\|1\|2026-08 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 25 | 416 | 10400 | 56.45 |
| 2 | 1 | TB-24-0118\|1\|2026-09 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 25 | 400 | 10000 | 56.45 |
| 3 | 1 | TB-24-0118\|1\|2026-10 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-10-01 | 3 | 25 | 432 | 10800 | 56.45 |
| 4 | 1 | TB-24-0118\|1\|2026-11 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-11-01 | 4 | 25 | 384 | 9600 | 56.45 |
| 5 | 1 | TB-24-0118\|1\|2026-12 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-12-01 | 5 | 25 | 416 | 10400 | 56.45 |
| 6 | 2 | TB-25-0009\|1\|2026-08 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 15 | 416 | 6240 | 57.95 |
| 7 | 2 | TB-25-0009\|1\|2026-09 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 15 | 400 | 6000 | 57.95 |
| 8 | 2 | TB-25-0009\|1\|2026-10 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-10-01 | 3 | 15 | 432 | 6480 | 57.95 |
| 9 | 2 | TB-25-0009\|1\|2026-11 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-11-01 | 4 | 15 | 384 | 5760 | 57.95 |
| 10 | 2 | TB-25-0009\|1\|2026-12 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-12-01 | 5 | 15 | 416 | 6240 | 57.95 |
| 11 | 3 | TB-25-0017\|1\|2026-08 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-08-01 | 1 | 20 | 328 | 6560 | 41.95 |
| 12 | 3 | TB-25-0017\|1\|2026-09 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-09-01 | 2 | 20 | 320 | 6400 | 41.95 |
| 13 | 3 | TB-25-0017\|1\|2026-10 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-10-01 | 3 | 20 | 312 | 6240 | 41.95 |
| 14 | 3 | TB-25-0017\|1\|2026-11 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-11-01 | 4 | 20 | 337 | 6740 | 41.95 |
| 15 | 3 | TB-25-0017\|1\|2026-12 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-12-01 | 5 | 20 | 328 | 6560 | 41.95 |
| 16 | 4 | TB-25-0036\|1\|2026-08 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-08-01 | 1 | 5000 | 31 | 155000 | 4.735 |
| 17 | 4 | TB-25-0036\|1\|2026-09 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-09-01 | 2 | 5000 | 30 | 150000 | 4.735 |
| 18 | 4 | TB-25-0036\|1\|2026-10 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-10-01 | 3 | 5000 | 31 | 155000 | 4.735 |
| 19 | 4 | TB-25-0036\|1\|2026-11 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-11-01 | 4 | 5000 | 30 | 150000 | 4.735 |
| 20 | 4 | TB-25-0036\|1\|2026-12 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-12-01 | 5 | 5000 | 31 | 155000 | 4.735 |
| 21 | 4 | TB-25-0036\|1\|2027-01 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-01-01 | 6 | 5000 | 31 | 155000 | 4.735 |
| 22 | 4 | TB-25-0036\|1\|2027-02 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-02-01 | 7 | 5000 | 28 | 140000 | 4.735 |
| 23 | 4 | TB-25-0036\|1\|2027-03 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-03-01 | 8 | 5000 | 31 | 155000 | 4.735 |
| 24 | 5 | TB-25-0042\|1\|2026-08 | TB-25-0042 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 30 | 416 | 12480 | 75.45 |
| 25 | 5 | TB-25-0042\|1\|2026-09 | TB-25-0042 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 30 | 400 | 12000 | 75.45 |
| 26 | 6 | TB-25-0055\|1\|2027-04 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-04-01 | 9 | 40 | 416 | 16640 | 33.65 |
| 27 | 6 | TB-25-0055\|1\|2027-05 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-05-01 | 10 | 40 | 400 | 16000 | 33.65 |
| 28 | 6 | TB-25-0055\|1\|2027-06 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-06-01 | 11 | 40 | 416 | 16640 | 33.65 |
| 29 | 7 | TB-25-0056\|1\|2027-04 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-04-01 | 9 | 40 | 304 | 12160 | 23.1 |
| 30 | 7 | TB-25-0056\|1\|2027-05 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-05-01 | 10 | 40 | 344 | 13760 | 23.1 |
| 31 | 7 | TB-25-0056\|1\|2027-06 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-06-01 | 11 | 40 | 304 | 12160 | 23.1 |
| 32 | 8 | TB-25-0063\|1\|2027-01 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-01-01 | 6 | 20 | 400 | 8000 | 52 |
| 33 | 8 | TB-25-0063\|1\|2027-02 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-02-01 | 7 | 20 | 384 | 7680 | 52 |
| 34 | 8 | TB-25-0063\|1\|2027-03 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-03-01 | 8 | 20 | 432 | 8640 | 52 |
| 35 | 8 | TB-25-0063\|1\|2027-04 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-04-01 | 9 | 20 | 416 | 8320 | 52 |
| 36 | 8 | TB-25-0063\|1\|2027-05 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-05-01 | 10 | 20 | 400 | 8000 | 52 |
| 37 | 8 | TB-25-0063\|1\|2027-06 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-06-01 | 11 | 20 | 416 | 8320 | 52 |
| 38 | 8 | TB-25-0063\|1\|2027-07 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-07-01 | 12 | 20 | 416 | 8320 | 52 |
| 39 | 8 | TB-25-0063\|1\|2027-08 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-08-01 | 13 | 20 | 416 | 8320 | 52 |
| 40 | 8 | TB-25-0063\|1\|2027-09 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-09-01 | 14 | 20 | 400 | 8000 | 52 |
| 41 | 8 | TB-25-0063\|1\|2027-10 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-10-01 | 15 | 20 | 416 | 8320 | 52 |
| 42 | 8 | TB-25-0063\|1\|2027-11 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-11-01 | 16 | 20 | 400 | 8000 | 52 |
| 43 | 8 | TB-25-0063\|1\|2027-12 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-12-01 | 17 | 20 | 416 | 8320 | 52 |
| 44 | 9 | TB-25-0064\|1\|2027-01 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-01-01 | 6 | 20 | 344 | 6880 | 36.4 |
| 45 | 9 | TB-25-0064\|1\|2027-02 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-02-01 | 7 | 20 | 288 | 5760 | 36.4 |
| 46 | 9 | TB-25-0064\|1\|2027-03 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-03-01 | 8 | 20 | 311 | 6220 | 36.4 |
| 47 | 9 | TB-25-0064\|1\|2027-04 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-04-01 | 9 | 20 | 304 | 6080 | 36.4 |
| 48 | 9 | TB-25-0064\|1\|2027-05 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-05-01 | 10 | 20 | 344 | 6880 | 36.4 |
| 49 | 9 | TB-25-0064\|1\|2027-06 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-06-01 | 11 | 20 | 304 | 6080 | 36.4 |
| 50 | 9 | TB-25-0064\|1\|2027-07 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-07-01 | 12 | 20 | 328 | 6560 | 36.4 |
| 51 | 9 | TB-25-0064\|1\|2027-08 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-08-01 | 13 | 20 | 328 | 6560 | 36.4 |
| 52 | 9 | TB-25-0064\|1\|2027-09 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-09-01 | 14 | 20 | 320 | 6400 | 36.4 |
| 53 | 9 | TB-25-0064\|1\|2027-10 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-10-01 | 15 | 20 | 328 | 6560 | 36.4 |
| 54 | 9 | TB-25-0064\|1\|2027-11 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-11-01 | 16 | 20 | 321 | 6420 | 36.4 |
| 55 | 9 | TB-25-0064\|1\|2027-12 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-12-01 | 17 | 20 | 328 | 6560 | 36.4 |

… (205 more rows and more columns in the original file)

**Sheet: Run\_All\_Causes**

| Re-run with T1 to T4 together |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same formulas as Model. This is the re-run used to accept causes on deals that have more than one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Holidays | Prices | Power vols | Gas vols | Correlation | Amendments | Missing deals | DF interpolation |   |   |   |   |   |   |
|   |   | Omit year | Current | Current | Prior | Current | As ETRM | Drop | Log DF |   |   |   |   |   |   |
| Row | Deal # | Key | Confirm ref | Leg | Book | Type | Hub | Profile | Sign | Delivery month | Month # | Quantity (MW or MMBtu/d) | Hours or days | Volume (MWh or MMBtu) | Fixed price / strike |
| 1 | 1 | TB-24-0118\|1\|2026-08 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 25 | 416 | 10400 | 56.45 |
| 2 | 1 | TB-24-0118\|1\|2026-09 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 25 | 400 | 10000 | 56.45 |
| 3 | 1 | TB-24-0118\|1\|2026-10 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-10-01 | 3 | 25 | 432 | 10800 | 56.45 |
| 4 | 1 | TB-24-0118\|1\|2026-11 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-11-01 | 4 | 25 | 384 | 9600 | 56.45 |
| 5 | 1 | TB-24-0118\|1\|2026-12 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-12-01 | 5 | 25 | 416 | 10400 | 56.45 |
| 6 | 2 | TB-25-0009\|1\|2026-08 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 15 | 416 | 6240 | 57.95 |
| 7 | 2 | TB-25-0009\|1\|2026-09 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 15 | 400 | 6000 | 57.95 |
| 8 | 2 | TB-25-0009\|1\|2026-10 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-10-01 | 3 | 15 | 432 | 6480 | 57.95 |
| 9 | 2 | TB-25-0009\|1\|2026-11 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-11-01 | 4 | 15 | 384 | 5760 | 57.95 |
| 10 | 2 | TB-25-0009\|1\|2026-12 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-12-01 | 5 | 15 | 416 | 6240 | 57.95 |
| 11 | 3 | TB-25-0017\|1\|2026-08 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-08-01 | 1 | 20 | 328 | 6560 | 41.95 |
| 12 | 3 | TB-25-0017\|1\|2026-09 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-09-01 | 2 | 20 | 320 | 6400 | 41.95 |
| 13 | 3 | TB-25-0017\|1\|2026-10 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-10-01 | 3 | 20 | 312 | 6240 | 41.95 |
| 14 | 3 | TB-25-0017\|1\|2026-11 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-11-01 | 4 | 20 | 337 | 6740 | 41.95 |
| 15 | 3 | TB-25-0017\|1\|2026-12 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-12-01 | 5 | 20 | 328 | 6560 | 41.95 |
| 16 | 4 | TB-25-0036\|1\|2026-08 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-08-01 | 1 | 5000 | 31 | 155000 | 4.735 |
| 17 | 4 | TB-25-0036\|1\|2026-09 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-09-01 | 2 | 5000 | 30 | 150000 | 4.735 |
| 18 | 4 | TB-25-0036\|1\|2026-10 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-10-01 | 3 | 5000 | 31 | 155000 | 4.735 |
| 19 | 4 | TB-25-0036\|1\|2026-11 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-11-01 | 4 | 5000 | 30 | 150000 | 4.735 |
| 20 | 4 | TB-25-0036\|1\|2026-12 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-12-01 | 5 | 5000 | 31 | 155000 | 4.735 |
| 21 | 4 | TB-25-0036\|1\|2027-01 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-01-01 | 6 | 5000 | 31 | 155000 | 4.735 |
| 22 | 4 | TB-25-0036\|1\|2027-02 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-02-01 | 7 | 5000 | 28 | 140000 | 4.735 |
| 23 | 4 | TB-25-0036\|1\|2027-03 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-03-01 | 8 | 5000 | 31 | 155000 | 4.735 |
| 24 | 5 | TB-25-0042\|1\|2026-08 | TB-25-0042 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 30 | 416 | 12480 | 75.45 |
| 25 | 5 | TB-25-0042\|1\|2026-09 | TB-25-0042 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 30 | 400 | 12000 | 75.45 |
| 26 | 6 | TB-25-0055\|1\|2027-04 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-04-01 | 9 | 40 | 416 | 16640 | 33.65 |
| 27 | 6 | TB-25-0055\|1\|2027-05 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-05-01 | 10 | 40 | 416 | 16640 | 33.65 |
| 28 | 6 | TB-25-0055\|1\|2027-06 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-06-01 | 11 | 40 | 416 | 16640 | 33.65 |
| 29 | 7 | TB-25-0056\|1\|2027-04 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-04-01 | 9 | 40 | 304 | 12160 | 23.1 |
| 30 | 7 | TB-25-0056\|1\|2027-05 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-05-01 | 10 | 40 | 328 | 13120 | 23.1 |
| 31 | 7 | TB-25-0056\|1\|2027-06 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-06-01 | 11 | 40 | 304 | 12160 | 23.1 |
| 32 | 8 | TB-25-0063\|1\|2027-01 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-01-01 | 6 | 20 | 416 | 8320 | 52 |
| 33 | 8 | TB-25-0063\|1\|2027-02 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-02-01 | 7 | 20 | 384 | 7680 | 52 |
| 34 | 8 | TB-25-0063\|1\|2027-03 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-03-01 | 8 | 20 | 432 | 8640 | 52 |
| 35 | 8 | TB-25-0063\|1\|2027-04 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-04-01 | 9 | 20 | 416 | 8320 | 52 |
| 36 | 8 | TB-25-0063\|1\|2027-05 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-05-01 | 10 | 20 | 416 | 8320 | 52 |
| 37 | 8 | TB-25-0063\|1\|2027-06 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-06-01 | 11 | 20 | 416 | 8320 | 52 |
| 38 | 8 | TB-25-0063\|1\|2027-07 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-07-01 | 12 | 20 | 432 | 8640 | 52 |
| 39 | 8 | TB-25-0063\|1\|2027-08 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-08-01 | 13 | 20 | 416 | 8320 | 52 |
| 40 | 8 | TB-25-0063\|1\|2027-09 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-09-01 | 14 | 20 | 416 | 8320 | 52 |
| 41 | 8 | TB-25-0063\|1\|2027-10 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-10-01 | 15 | 20 | 416 | 8320 | 52 |
| 42 | 8 | TB-25-0063\|1\|2027-11 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-11-01 | 16 | 20 | 416 | 8320 | 52 |
| 43 | 8 | TB-25-0063\|1\|2027-12 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-12-01 | 17 | 20 | 432 | 8640 | 52 |
| 44 | 9 | TB-25-0064\|1\|2027-01 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-01-01 | 6 | 20 | 328 | 6560 | 36.4 |
| 45 | 9 | TB-25-0064\|1\|2027-02 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-02-01 | 7 | 20 | 288 | 5760 | 36.4 |
| 46 | 9 | TB-25-0064\|1\|2027-03 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-03-01 | 8 | 20 | 311 | 6220 | 36.4 |
| 47 | 9 | TB-25-0064\|1\|2027-04 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-04-01 | 9 | 20 | 304 | 6080 | 36.4 |
| 48 | 9 | TB-25-0064\|1\|2027-05 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-05-01 | 10 | 20 | 328 | 6560 | 36.4 |
| 49 | 9 | TB-25-0064\|1\|2027-06 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-06-01 | 11 | 20 | 304 | 6080 | 36.4 |
| 50 | 9 | TB-25-0064\|1\|2027-07 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-07-01 | 12 | 20 | 312 | 6240 | 36.4 |
| 51 | 9 | TB-25-0064\|1\|2027-08 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-08-01 | 13 | 20 | 328 | 6560 | 36.4 |
| 52 | 9 | TB-25-0064\|1\|2027-09 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-09-01 | 14 | 20 | 304 | 6080 | 36.4 |
| 53 | 9 | TB-25-0064\|1\|2027-10 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-10-01 | 15 | 20 | 328 | 6560 | 36.4 |
| 54 | 9 | TB-25-0064\|1\|2027-11 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-11-01 | 16 | 20 | 305 | 6100 | 36.4 |
| 55 | 9 | TB-25-0064\|1\|2027-12 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-12-01 | 17 | 20 | 312 | 6240 | 36.4 |

… (205 more rows and more columns in the original file)

**Sheet: Run\_ETRM\_Copy**

| Re-run with T1 to T5 together |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same formulas as Model. Shows that the five causes reproduce the whole ETRM extract. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Holidays | Prices | Power vols | Gas vols | Correlation | Amendments | Missing deals | DF interpolation |   |   |   |   |   |   |
|   |   | Omit year | Current | Current | Prior | Current | As ETRM | Drop | Zero rate |   |   |   |   |   |   |
| Row | Deal # | Key | Confirm ref | Leg | Book | Type | Hub | Profile | Sign | Delivery month | Month # | Quantity (MW or MMBtu/d) | Hours or days | Volume (MWh or MMBtu) | Fixed price / strike |
| 1 | 1 | TB-24-0118\|1\|2026-08 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 25 | 416 | 10400 | 56.45 |
| 2 | 1 | TB-24-0118\|1\|2026-09 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 25 | 400 | 10000 | 56.45 |
| 3 | 1 | TB-24-0118\|1\|2026-10 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-10-01 | 3 | 25 | 432 | 10800 | 56.45 |
| 4 | 1 | TB-24-0118\|1\|2026-11 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-11-01 | 4 | 25 | 384 | 9600 | 56.45 |
| 5 | 1 | TB-24-0118\|1\|2026-12 | TB-24-0118 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-12-01 | 5 | 25 | 416 | 10400 | 56.45 |
| 6 | 2 | TB-25-0009\|1\|2026-08 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 15 | 416 | 6240 | 57.95 |
| 7 | 2 | TB-25-0009\|1\|2026-09 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 15 | 400 | 6000 | 57.95 |
| 8 | 2 | TB-25-0009\|1\|2026-10 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-10-01 | 3 | 15 | 432 | 6480 | 57.95 |
| 9 | 2 | TB-25-0009\|1\|2026-11 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-11-01 | 4 | 15 | 384 | 5760 | 57.95 |
| 10 | 2 | TB-25-0009\|1\|2026-12 | TB-25-0009 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-12-01 | 5 | 15 | 416 | 6240 | 57.95 |
| 11 | 3 | TB-25-0017\|1\|2026-08 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-08-01 | 1 | 20 | 328 | 6560 | 41.95 |
| 12 | 3 | TB-25-0017\|1\|2026-09 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-09-01 | 2 | 20 | 320 | 6400 | 41.95 |
| 13 | 3 | TB-25-0017\|1\|2026-10 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-10-01 | 3 | 20 | 312 | 6240 | 41.95 |
| 14 | 3 | TB-25-0017\|1\|2026-11 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-11-01 | 4 | 20 | 337 | 6740 | 41.95 |
| 15 | 3 | TB-25-0017\|1\|2026-12 | TB-25-0017 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2026-12-01 | 5 | 20 | 328 | 6560 | 41.95 |
| 16 | 4 | TB-25-0036\|1\|2026-08 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-08-01 | 1 | 5000 | 31 | 155000 | 4.735 |
| 17 | 4 | TB-25-0036\|1\|2026-09 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-09-01 | 2 | 5000 | 30 | 150000 | 4.735 |
| 18 | 4 | TB-25-0036\|1\|2026-10 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-10-01 | 3 | 5000 | 31 | 155000 | 4.735 |
| 19 | 4 | TB-25-0036\|1\|2026-11 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-11-01 | 4 | 5000 | 30 | 150000 | 4.735 |
| 20 | 4 | TB-25-0036\|1\|2026-12 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2026-12-01 | 5 | 5000 | 31 | 155000 | 4.735 |
| 21 | 4 | TB-25-0036\|1\|2027-01 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-01-01 | 6 | 5000 | 31 | 155000 | 4.735 |
| 22 | 4 | TB-25-0036\|1\|2027-02 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-02-01 | 7 | 5000 | 28 | 140000 | 4.735 |
| 23 | 4 | TB-25-0036\|1\|2027-03 | TB-25-0036 | 1 | GENGAS | SWAP | Sumas | Baseload | 1 | 2027-03-01 | 8 | 5000 | 31 | 155000 | 4.735 |
| 24 | 5 | TB-25-0042\|1\|2026-08 | TB-25-0042 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-08-01 | 1 | 30 | 416 | 12480 | 75.45 |
| 25 | 5 | TB-25-0042\|1\|2026-09 | TB-25-0042 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2026-09-01 | 2 | 30 | 400 | 12000 | 75.45 |
| 26 | 6 | TB-25-0055\|1\|2027-04 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-04-01 | 9 | 40 | 416 | 16640 | 33.65 |
| 27 | 6 | TB-25-0055\|1\|2027-05 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-05-01 | 10 | 40 | 416 | 16640 | 33.65 |
| 28 | 6 | TB-25-0055\|1\|2027-06 | TB-25-0055 | 1 | HYDRO | FWD | Mid-C | On-peak | -1 | 2027-06-01 | 11 | 40 | 416 | 16640 | 33.65 |
| 29 | 7 | TB-25-0056\|1\|2027-04 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-04-01 | 9 | 40 | 304 | 12160 | 23.1 |
| 30 | 7 | TB-25-0056\|1\|2027-05 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-05-01 | 10 | 40 | 328 | 13120 | 23.1 |
| 31 | 7 | TB-25-0056\|1\|2027-06 | TB-25-0056 | 1 | HYDRO | FWD | Mid-C | Off-peak | -1 | 2027-06-01 | 11 | 40 | 304 | 12160 | 23.1 |
| 32 | 8 | TB-25-0063\|1\|2027-01 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-01-01 | 6 | 20 | 416 | 8320 | 52 |
| 33 | 8 | TB-25-0063\|1\|2027-02 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-02-01 | 7 | 20 | 384 | 7680 | 52 |
| 34 | 8 | TB-25-0063\|1\|2027-03 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-03-01 | 8 | 20 | 432 | 8640 | 52 |
| 35 | 8 | TB-25-0063\|1\|2027-04 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-04-01 | 9 | 20 | 416 | 8320 | 52 |
| 36 | 8 | TB-25-0063\|1\|2027-05 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-05-01 | 10 | 20 | 416 | 8320 | 52 |
| 37 | 8 | TB-25-0063\|1\|2027-06 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-06-01 | 11 | 20 | 416 | 8320 | 52 |
| 38 | 8 | TB-25-0063\|1\|2027-07 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-07-01 | 12 | 20 | 432 | 8640 | 52 |
| 39 | 8 | TB-25-0063\|1\|2027-08 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-08-01 | 13 | 20 | 416 | 8320 | 52 |
| 40 | 8 | TB-25-0063\|1\|2027-09 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-09-01 | 14 | 20 | 416 | 8320 | 52 |
| 41 | 8 | TB-25-0063\|1\|2027-10 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-10-01 | 15 | 20 | 416 | 8320 | 52 |
| 42 | 8 | TB-25-0063\|1\|2027-11 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-11-01 | 16 | 20 | 416 | 8320 | 52 |
| 43 | 8 | TB-25-0063\|1\|2027-12 | TB-25-0063 | 1 | LOAD | FWD | Mid-C | On-peak | 1 | 2027-12-01 | 17 | 20 | 432 | 8640 | 52 |
| 44 | 9 | TB-25-0064\|1\|2027-01 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-01-01 | 6 | 20 | 328 | 6560 | 36.4 |
| 45 | 9 | TB-25-0064\|1\|2027-02 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-02-01 | 7 | 20 | 288 | 5760 | 36.4 |
| 46 | 9 | TB-25-0064\|1\|2027-03 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-03-01 | 8 | 20 | 311 | 6220 | 36.4 |
| 47 | 9 | TB-25-0064\|1\|2027-04 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-04-01 | 9 | 20 | 304 | 6080 | 36.4 |
| 48 | 9 | TB-25-0064\|1\|2027-05 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-05-01 | 10 | 20 | 328 | 6560 | 36.4 |
| 49 | 9 | TB-25-0064\|1\|2027-06 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-06-01 | 11 | 20 | 304 | 6080 | 36.4 |
| 50 | 9 | TB-25-0064\|1\|2027-07 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-07-01 | 12 | 20 | 312 | 6240 | 36.4 |
| 51 | 9 | TB-25-0064\|1\|2027-08 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-08-01 | 13 | 20 | 328 | 6560 | 36.4 |
| 52 | 9 | TB-25-0064\|1\|2027-09 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-09-01 | 14 | 20 | 304 | 6080 | 36.4 |
| 53 | 9 | TB-25-0064\|1\|2027-10 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-10-01 | 15 | 20 | 328 | 6560 | 36.4 |
| 54 | 9 | TB-25-0064\|1\|2027-11 | TB-25-0064 | 1 | LOAD | FWD | Mid-C | Off-peak | 1 | 2027-11-01 | 16 | 20 | 305 | 6100 | 36.4 |

… (the rest is in the original file)
