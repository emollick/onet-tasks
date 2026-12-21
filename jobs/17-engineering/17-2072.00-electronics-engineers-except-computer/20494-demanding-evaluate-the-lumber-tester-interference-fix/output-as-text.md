# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PRJ-2291\_evaluation\_memo.docx

[Open the file](output/PRJ-2291_evaluation_memo.docx) · Word document, 189 KB

**Memo**

**To** Martha Butler, Engineering Manager

**From** Lars Hart

**Cc** Michael Mitchell

**Date** 24 July 2026

**Subject** PRJ-2291: ship the cable kit, limit the Rev D board, withdraw firmware 4.3

#### Decision

**Do not sign the closeout, and do not ship the full package to any site.** The three parts need to go out separately:

- **Cable kit 88-2291: fit it at every site.** It works, and Emeka's visit dates can stand.

- **AFE-220 Rev D board: sites 2, 3 and 9 only.** Elsewhere it adds a fault of its own, or runs out of range on wide lumber.

- **Firmware 4.3: nowhere. Put Riddle and Burnt Ranch back on 4.2 today.** It averages knots away and passes lumber that is below the 1.8E low-point limit: an estimated 36,000 pieces at the two mills so far.

With the parts below, **eight sites close. Sites 4, 6, 10 and 12 improve but do not close.** Riddle and Burnt Ranch are proven by measurement. The other six are calculated and need a check on the day.

| **Site**      | **Cable** | **Board** | **Firm-ware** | **Error as found**\* | **Error left**\* | **Closes?** | **Visit, week of** | **Condition**                                                 |
|---------------|-----------|-----------|---------------|----------------------|------------------|-------------|--------------------|---------------------------------------------------------------|
| 1 Glendale    | 88-2291   | Rev C     | 4.2           | 0.096                | 0.016            | **Yes**     | 24 Aug             | Keep the board now in the machine                             |
| 2 Mapleton    | 88-2291   | Rev D     | 4.2           | 0.162                | 0.015            | **Yes**     | 31 Aug             | Rev D s/n 2605                                                |
| 3 Riddle      | 88-2291   | Rev D     | 4.2           | 0.205                | 0.014            | **Yes**     | Today, by phone    | Firmware only. Rev D s/n 2602 stays                           |
| 4 Toledo      | 88-2291   | Rev C     | 4.2           | 0.228                | 0.055            | **No**      | 17 Aug             | Interim. No closing date yet                                  |
| 5 Yreka       | 88-2291   | Rev C     | 4.2           | 0.174                | 0.015            | **Yes**     | 24 Aug             | Drive must stay at 8 kHz                                      |
| 6 Sweet Home  | 88-2291   | Rev C     | 4.2           | 0.262                | 0.081            | **No**      | 10 Aug             | Interim. Closes with Rev D if the mill bonds frame to cabinet |
| 7 Burnt Ranch | 88-2291   | Rev C     | 4.2           | 0.097                | 0.017            | **Yes**     | Today, then 27 Jul | Firmware today. Then refit Rev C s/n 1902                     |
| 8 Orofino     | 88-2291   | Rev C     | 4.2           | 0.101                | 0.016            | **Yes**     | 14 Sep             | Rev D is out of range on 2x10, 2x12                           |
| 9 Vernonia    | 88-2291   | Rev D     | 4.2           | 0.193                | 0.010            | **Yes**     | 31 Aug             | Rev D s/n 2610                                                |
| 10 Prineville | 88-2291   | Rev C     | 4.2           | 0.147                | 0.037            | **No**      | 17 Aug             | Interim. Closes with Rev D if the mill bonds frame to cabinet |
| 11 Raymond    | 88-2291   | Rev C     | 4.2           | 0.087                | 0.012            | **Yes**     | 14 Sep             | Rev D is out of range on 2x10                                 |
| 12 Superior   | 88-2291   | Rev C     | 4.2           | 0.295                | 0.093            | **No**      | 10 Aug             | Interim. No closing date with the parts we have               |

\*Interference in any one reading, million psi peak, at the narrowest size run. The PRS-048 limit is 0.020.

**Dates that can be given.** Full fix, subject to the check on the day: Glendale and Yreka 24 August, Mapleton and Vernonia 31 August, Orofino and Raymond 14 September.

**Dates that cannot.** Superior (12) and Sweet Home (6) keep the week of 10 August, but for the cable kit only. It takes out about 70% of the interference. I estimate low-point downgrades falling from 11.3% to about 7% at Superior and from 10.4% to about 6% at Sweet Home. Toledo (4) and Prineville (10) get the same on 17 August. None of the four should be promised a full fix yet. Please do not quote the 71%: a tester reading correctly returns a mill to its rate before the new drive, 6.2% at Riddle, not 2.9%.

#### 1. Firmware 4.3 is passing lumber it should drop

Firmware 4.3 averages 32 readings, which is 15.5 in. of board. A knot shorter than that is blended with the clear wood beside it, so the lowest reading comes out too high. The window is set by travel, so this happens at every site and speed.

(picture)

- **Reference pieces.** The static bench puts 22 of the 60 below the limit. Firmware 4.3 dropped 14 and passed the other 8. I took the raw logger file from the same pass and graded it the 4.2 way: it drops exactly the right 22, and all 60 low-points are within 0.025 of the bench. That is kit, Rev D and firmware 4.2, the combination I recommend for Riddle.

- **Production.** Before the new drives, low-point downgrades ran at 6.2% at Riddle and 5.8% at Burnt Ranch. Under 4.3 both fell to 2.9%. To 17 July that is about 24,600 pieces at Riddle and 11,800 at Burnt Ranch passed that the tester would normally have dropped, and about 6,400 more each week.

- **The mill is seeing it.** Ron Howell's graders have been pulling about 40 extra knotty 1.8E pieces a shift since mid-June. He has put it down to the crew. Riddle has shipped all of June and the first week of July.

Both mills need to be told today, and to hold what is still in the yard. They and their grading agencies decide what happens to lumber already shipped. Ron should also expect downgrades to go back to about 6%, and roughly \$14,000 of his \$31,000 a month to go with it.

#### 2. Does the work do what the report says?

Partly. The bench work is sound and the cause is right: interference from the new drives, coming in on the cell cable. The conclusions drawn from the pilots are not.

| **Report says**                                                                 | **What the data show**                                                                                                                                          | **Verdict**                                 |
|---------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| Bench at 4 kHz: 0.235, 0.035, 0.0013. Rev D corner 152 Hz, delay a quarter inch | I get the same figures from the capture file                                                                                                                    | **Right**                                   |
| Average E still accurate (4.4)                                                  | 59 of 60 pieces inside ±0.05, 57 needed                                                                                                                         | **Right**                                   |
| 2 and 8 kHz runs look the same                                                  | Kit with Rev C: 0.071 at 2 kHz, 0.035 at 4 kHz, 0.018 at 8 kHz. The kit is half as good at half the carrier frequency                                           | **Wrong.** Decides sites 2, 4, 5, 6, 10, 12 |
| 160 Hz line has no known source                                                 | It is the drive carrier, folded down by our own sampling: 4,000 − 8 × 480 = 160. The other bench and Burnt Ranch runs land where this predicts                  | **Explained**                               |
| Downgrades down 71% at Riddle                                                   | Removing all the interference is worth 38%. The rest is sub-limit lumber passing                                                                                | **Overstated**                              |
| Low-point accuracy met (4.5): mean error +0.07                                  | The clause is per piece: 35 of 60 inside ±0.06, 57 needed. The sub-limit pieces read 0.12 high on average                                                       | **Not met**                                 |
| 0.054 ripple at Burnt Ranch is feed-roll run-out                                | It is 60 Hz at both speeds run, so it is electrical. It was 0.003 with Rev C the day before. Real run-out is there too, at 0.004, once per roll turn (25.1 in.) | **Wrong.** It is the Rev D board            |
| C14/C15 mismatch does not matter                                                | Board 2603 measures 9.58 and 10.19 nF, inside tolerance. From those values I calculate 0.054. The capture shows 0.054                                           | **Wrong**                                   |
| Full scale met (4.6): 2.6 V of 5 V                                              | True at the pilots, which run nothing wider than 2x6. At 3.2 million psi Rev D needs 5.4 V on 2x10 and 6.5 V on 2x12                                            | **Not met** at 4, 8, 11, 12                 |

#### 3. Is each part sound against PRS-048?

**Cable kit 88-2291: sound.** It lets through 15% of a 4 kHz carrier, on the bench and at Burnt Ranch alike. With Rev C and firmware 4.2 that meets 4.3 at sites 1, 5, 7, 8 and 11. It does nothing for the 60 Hz voltage between machine frame and cabinet, which read 47 mV at Burnt Ranch before and 46 mV after.

**AFE-220 Rev D: sound only where frame and cabinet are bonded and nothing wider than 2x8 is run.** It removes 92 to 98% of the carrier the kit lets through. But its larger, looser capacitors turn frame-to-cabinet 60 Hz into false signal, up to 19 times more than Rev C. The worst board our parts list allows would put 0.19 into the reading at Burnt Ranch and 0.34 at Superior. It therefore fails 4.3 and 4.7 at eight sites. The bench could not show this because everything there shared one ground bar, and the production test has no common-mode check. Choosing a well-matched board for a site is not a way out, because 4.7 rules out selecting. The extra gain is not needed.

**Firmware 4.3: not sound.** It fails 4.5 everywhere. It is not a dependable filter either. At sites 1, 4, 5, 7 and 8 the carrier folds to 0 Hz at a speed the operators use, and averaging then removes none of it. The smaller items in 4.3, such as the shift-total fix, can wait for the next release.

I found no temperature results (4.8) for the kit or the board in the folder. Emeka should confirm them.

#### 4. What it takes to close the other four

No combination of the released cables, boards and firmware meets PRS-048 at these sites. Kit, Rev C and firmware 4.2 is the best interim. What is left mostly drops good pieces rather than passing weak ones. The exception is Toledo at about 1,563 ft/min, where a whole piece can read up to 0.055 high or low. Toledo should stay off that speed.

- **6 Sweet Home and 10 Prineville: bond the frame to the cabinet.** Their frame-to-cabinet voltages are 61 and 33 mV. Strapped or bonded sites read about 2. If the strap brings Sweet Home to 2.5 mV or less, or Prineville to 3.5 mV or less, Roy can fit Rev D (s/n 2608, 2611) on the same visit and the site closes.

- **4 Toledo: cut the drive ripple, or keep 2x10 off the tester.** Grounding is already good. The site closes on Rev C if moving the cable away from the motor leads brings the ripple from 58 to 20 mV. Raymond's moved cable reads 22. If Toledo would rather take 2x10 (one shift in six) off this machine, Rev D s/n 2606 closes it at once.

- **12 Superior: no route with the parts we have.** It would need one-sixth of today's ripple, or a new board. Shielding and re-routing the motor leads, which cross the cell cable twice, is worth doing at the kit visit. I would not give a date.

- **Worth a trial at 4 and 10:** raising the drive carrier to 8 kHz. On paper it closes both, but only if the ripple does not grow with it, which nobody has measured. The drive maker must agree to it.

#### 5. What these numbers rest on

- Interference is the carrier and 60 Hz lines added at full value. Rev D is judged on the worst board the parts list allows, Rev C on the board now in each machine.

- Sites 1 and 7 pass at 0.016 and 0.017 with their present boards. A worst-case spare Rev C would give 0.022 and 0.024, so re-check after any swap.

- The kit's performance away from 4 kHz comes from the bench alone. Sites 2, 4, 5, 6, 9, 10, 11 and 12 depend on it.

- Voltages are with tare removed. At sites 2 and 9, TP7 at rest with Rev D must be under 0.79 V, or 2x8 will clip.

- The piece counts assume the wood is as it was before the drives. Riddle says it is. The estimates of downgrades after the kit are good to about one point.

#### 6. What happens next

| **Who**       | **Action**                                                                                                                                                                             | **By**                    |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| Martha        | Call Riddle and Burnt Ranch. Ask them to reload 4.2, hold lumber graded since 8 June and 16 June, and call their grading agencies                                                      | Today                     |
| Roy           | Talk both mills through reloading 4.2 from the service menu (20 minutes) and running the setup bar. AFE_GAIN stays at 495 for now                                                      | Today                     |
| Martha        | Leave PRJ-2291 open and keep its \$11,400. Limit ECO-1187 to sites 2, 3 and 9, plus 6 and 10 once bonded. Withdraw firmware 4.3                                                        | Today                     |
| Michael       | Correct what Superior and Sweet Home have been told. Keep the 71% out of the dealer letter                                                                                             | 27 July                   |
| Roy           | Burnt Ranch: Rev D 2603 out, Rev C 1902 in, **AFE_GAIN 199.4**, setup bar, logger capture. Until then it errs towards dropping good pieces                                             | 31 July                   |
| Diane         | Ask Sweet Home and Prineville to have a licensed electrician bond the frame to the cabinet before the visit. Ask Toledo about 2x10                                                     | 31 July                   |
| Emeka         | Check the workbook, confirm 4.8, reissue the closeout report                                                                                                                           | 7 August                  |
| Roy           | Ten visits on Emeka's dates with the parts on page 1. Keep the cable clear of motor leads. Record common-mode and TP7, then a setup-bar capture at the slowest, set and fastest speeds | 10 August to 18 September |
| Lars          | Check each capture. A site is closed only at 0.020 or less                                                                                                                             | Each visit                |
| Emeka, Martha | Decide the route for Toledo and Superior from the visit readings. Anything left becomes a requirement for the next board: wide sizes, and 60 Hz                                        | 28 August                 |

## PRJ-2291\_evaluation\_workbook.xlsx

[Open the file](output/PRJ-2291_evaluation_workbook.xlsx) · Excel workbook, 598 KB

**Sheet: Summary**

| PRJ-2291 evaluation: calculations behind the memo to M. Butler |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every number is a live formula back to the source data. Start here, then Sites for the working. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Mill | Cable | Board | AFE\_GAIN | Firmware | Interference now, million psi | Interference left (limit 0.020) | Closes? | Downgrades now, % | Before the drive, % | Estimated after, % | Condition |
| 1 | Glendale | 88-2291 | Rev C | 199.4 | 4.2 | 0.0959 | 0.0161 | Yes | 7.2028 | 5.0567 | 5.3582 | Keep the board now fitted. A worst-tolerance spare would reach 0.022 |
| 2 | Mapleton | 88-2291 | Rev D | 495 | 4.2 | 0.1616 | 0.0147 | Yes | 7.4272 | 4.3322 | 4.6075 | Rev D s/n 2605. Idle voltage at TP7 under 0.79 V before signing off |
| 3 | Riddle | 88-2291 | Rev D | 495 | 4.2 | 0.2046 | 0.0143 | Yes | 10.0062 | 6.1929 | 6.4611 | Rev D s/n 2602 stays. Firmware back to 4.2 now |
| 4 | Toledo | 88-2291 | Rev C | 199.4 | 4.2 | 0.2277 | 0.0554 | NO | 9.6616 | 5.7323 | 6.7711 | Interim. Closes only with ripple cut to 20 mV, or 2x10 kept off the tester and Rev D fitted |
| 5 | Yreka | 88-2291 | Rev C | 199.4 | 4.2 | 0.1737 | 0.0145 | Yes | 9.0969 | 6.6635 | 6.9356 | Drive carrier must stay at 8 kHz. At 4 kHz it would not pass |
| 6 | Sweet Home | 88-2291 | Rev C | 199.4 | 4.2 | 0.2618 | 0.0813 | NO | 10.3807 | 4.737 | 6.2596 | Interim. Closes with Rev D once the frame is bonded to the cabinet and reads 2.5 mV or less |
| 7 | Burnt Ranch | 88-2291 | Rev C | 199.4 | 4.2 | 0.0966 | 0.0169 | Yes | 8.0841 | 5.7827 | 6.0989 | Firmware back to 4.2 now. Refit Rev C s/n 1902, AFE\_GAIN 199.4 |
| 8 | Orofino | 88-2291 | Rev C | 199.4 | 4.2 | 0.1006 | 0.016 | Yes | 8.7736 | 7.2718 | 7.5714 | Keep Rev C. Rev D would clip on 2x10 and 2x12 |
| 9 | Vernonia | 88-2291 | Rev D | 495 | 4.2 | 0.1925 | 0.01 | Yes | 8.1924 | 4.7124 | 4.9007 | Rev D s/n 2610. Idle voltage at TP7 under 0.79 V before signing off |
| 10 | Prineville | 88-2291 | Rev C | 199.4 | 4.2 | 0.1471 | 0.0372 | NO | 8.662 | 6.1915 | 6.8887 | Interim. Closes with Rev D once the frame is bonded to the cabinet and reads 3.5 mV or less |
| 11 | Raymond | 88-2291 | Rev C | 199.4 | 4.2 | 0.0873 | 0.0115 | Yes | 6.4841 | 5.0378 | 5.254 | Keep Rev C. Rev D would clip on 2x10 |
| 12 | Superior | 88-2291 | Rev C | 199.4 | 4.2 | 0.2954 | 0.093 | NO | 11.2943 | 5.5591 | 7.3023 | Interim. No combination of released parts closes it |
| Sites that close |   |   |   |   |   |   |   | 8 |   |   |   |   |
| Checks of the method against measurement |   |   |   |   |   |   |   |   |   |   |   |   |
| Check |   |   |   |   |   | Calculated | Measured | Difference |   |   |   |   |
| Site 7, kit + Rev C + fw 4.2, capture of 15 June |   |   |   |   |   | 0.0169 | 0.0168 | -0 |   |   |   |   |
| Site 7, 60 Hz with Rev D s/n 2603, capture of 16 June |   |   |   |   |   | 0.0541 | 0.0543 | 0.0003 |   |   |   |   |
| Kit share at 4 kHz, bench against site 7 |   |   |   |   |   | 0.1505 | 0.1503 | -0.0003 |   |   |   |   |
| Site 7 carrier as found, survey against capture of 4 June |   |   |   |   |   | 0.0939 | 0.0938 | -0.0001 |   |   |   |   |
| Fw 4.3 low-points rebuilt from the logger, mean error |   |   |   |   |   | 0.0688 | 0.0685 | -0.0003 |   |   |   |   |
| Sheets |   |   |   |   |   |   |   |   |   |   |   |   |
| Inputs |   |   | PRS-048, ECO-1187 values and the kit constant |   |   |   |   |   |   |   |   |   |
| Sites |   |   | The working, one column per site, and the disposition rule |   |   |   |   |   |   |   |   |   |
| Combinations |   |   | All eight part combinations at all twelve sites |   |   |   |   |   |   |   |   |   |
| FW\_speed |   |   | What the firmware 4.3 average does at each site's speeds |   |   |   |   |   |   |   |   |   |
| Open\_sites |   |   | What would close sites 4, 6, 10 and 12 |   |   |   |   |   |   |   |   |   |
| Captures |   |   | Line amplitudes from the bench and site 7 files |   |   |   |   |   |   |   |   |   |
| Ref\_pieces |   |   | The 60 Riddle pieces, firmware 4.3 and 4.2 on the same pass |   |   |   |   |   |   |   |   |   |
| Downgrades |   |   | Weekly totals, before-drive rates and pieces passed under 4.3 |   |   |   |   |   |   |   |   |   |
| Boards |   |   | Rev D capacitor mismatch, calculated against measured |   |   |   |   |   |   |   |   |   |
| Report\_check |   |   | Closeout report claim by claim |   |   |   |   |   |   |   |   |   |
| Data\_ and Calc\_ sheets |   |   | Source data, unaltered, and the 32-reading average |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue = typed from a source file. Black = formula. Names in column E are used in the formulas on the other sheets. |   |   |   |   |
| Quantity | Value | Unit | Source | Name |
| Interference limit, any single reading | 0.02 | million psi pk | PRS-048 4.3 | LIM |
| Low-point accuracy band | 0.06 | million psi | PRS-048 4.5 | LPBAND |
| Share of pieces that must be inside the band | 0.95 |   | PRS-048 4.5 | LPSHARE |
| Average-E accuracy band | 0.05 | million psi | PRS-048 4.4 | AVBAND |
| Highest E to be read without clipping | 3.2 | million psi | PRS-048 4.6 | EMAX |
| ADC full scale | 5 | V | PRS-048 2.3, ECO-1187 | VFS |
| Cell output | 0 | V per lbf | PRS-048 2.2 | CELL |
| Reading interval | 0.5 | in. of travel | PRS-048 2.3 | STEP |
| Low-point limit, 1.8E | 1.48 | million psi | PRS-048 3.2, Riddle sheet | LPLIM |
| Rev C gain | 199.394 | V/V | ECO-1187, R18 = 249 ohm | G\_C |
| Rev D gain | 495 | V/V | ECO-1187, R18 = 100 ohm | G\_D |
| R11, R12 | 4990 | ohm | ECO-1187 | R\_IN |
| R11 to R12 difference, worst case | 0.002 | fraction | ECO-1187, 0.1% each | DR |
| Rev C: C14, C15 nominal | 0 | F | ECO-1187 | CC |
| Rev C: C14, C15 tolerance | 0.05 | +/- | ECO-1187, C0G | TC |
| Rev C: C13 | 0 | F | ECO-1187, not fitted | C13C |
| Rev D: C14, C15 nominal | 0 | F | ECO-1187 | CD |
| Rev D: C14, C15 tolerance | 0.1 | +/- | ECO-1187, X7R | TD |
| Rev D: C13 nominal | 0 | F | ECO-1187 | C13N |
| Rev D: C13 at low tolerance | 0 | F | Worst case for both the filter and the conversion | C13D |
| Mains frequency | 60 | Hz |   | F60 |
| Firmware 4.3 averaging length | 32 | readings | Release notes item 1 | NAVG |
| Derived board constants |   |   |   |   |
| Rev C 60 Hz conversion, worst-case board | 0.0002 | V across pair per V on both lines | C14 and C15 at opposite ends of tolerance, R11/R12 likewise | KCM\_C |
| Rev D 60 Hz conversion, worst-case board | 0.0036 | V across pair per V on both lines | same | KCM\_D |
| Ratio Rev D to Rev C | 18.6485 | times | How much more 60 Hz Rev D lets through, worst case against worst case | RATIO |
| Rev C corner between the lines | 31894.8 | Hz | ECO says 32 kHz. Agrees. | FC\_C |
| Rev D corner between the lines, nominal | 151.88 | Hz | Report says 152 Hz. Agrees. | FC\_Dn |
| Rev D corner, worst case used on Sites sheet | 167.867 | Hz | C13 10% low | FC\_D |
| Force per 1.0 million psi, F = 48 E I d / L^3, d = 0.300 in., L = 48 in. (PRS-048 2.1) |   |   |   |   |
| Size | lbf per million psi | b, in. | t, in. |   |
| 2x4 | 128.174 | 3.5 | 1.5 |   |
| 2x6 | 201.416 | 5.5 | 1.5 |   |
| 2x8 | 265.503 | 7.25 | 1.5 |   |
| 2x10 | 338.745 | 9.25 | 1.5 |   |
| 2x12 | 411.987 | 11.25 | 1.5 |   |
| Cable kit: share of carrier ripple that gets through, from the 19 May bench runs (Captures sheet) |   |   |   |   |
| Carrier, kHz | Kit / old cable, Rev C | Ratio x kHz | Note |   |
| 2 | 0.3033 | 0.6065 |   |   |
| 4 | 0.1488 | 0.595 |   |   |
| 8 | 0.0756 | 0.605 |   |   |
| Constant used: share through = KITK / carrier in kHz | 0.6022 |   | The kit works half as well at half the carrier. Report 5.1 says the 2 and 8 kHz runs look the same as 4 kHz. | KITK |

**Sheet: Sites**

| Site by site: interference, full scale and disposition |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One column per site. Interference is in million psi peak at the narrowest size the site runs (PRS-048 4.3), full scale at the widest (4.6). Lines are added at full value, carrier + 60 Hz. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blue = Roy's survey, June 2026. Black = formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Step | Unit | Site 1 | Site 2 | Site 3 | Site 4 | Site 5 | Site 6 | Site 7 | Site 8 | Site 9 | Site 10 | Site 11 | Site 12 | How it is worked out |
| A. Survey |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 | Mill |   | Glendale | Mapleton | Riddle | Toledo | Yreka | Sweet Home | Burnt Ranch | Orofino | Vernonia | Prineville | Raymond | Superior |   |
| 7 | Sizes run |   | 2x4, 2x6 | 2x4, 2x6, 2x8 | 2x4, 2x6 | 2x4, 2x6, 2x8, 2x10 | 2x4, 2x6 | 2x4, 2x6 | 2x4, 2x6 | 2x6, 2x8, 2x10, 2x12 | 2x4, 2x6, 2x8 | 2x4, 2x6 | 2x4, 2x6, 2x8, 2x10 | 2x4, 2x6, 2x8, 2x10, 2x12 |   |
| 8 | Line speed | ft/min | 1000 | 1500 | 1200 | 1600 | 850 | 1800 | 900 | 1250 | 1400 | 1100 | 1650 | 2000 |   |
| 9 | Speed trim | +/- % | 3 | 3 | 3 | 3 | 4 | 3 | 4 | 2 | 3 | 3 | 3 | 2 |   |
| 10 | Narrowest size |   | 2x4 | 2x4 | 2x4 | 2x4 | 2x4 | 2x4 | 2x4 | 2x6 | 2x4 | 2x4 | 2x4 | 2x4 |   |
| 11 | Widest size |   | 2x6 | 2x8 | 2x6 | 2x10 | 2x6 | 2x6 | 2x6 | 2x12 | 2x8 | 2x6 | 2x10 | 2x12 |   |
| 12 | Board and firmware as found |   | Rev C, 4.2 | Rev C, 4.2 | Rev C, 4.2 | Rev C, 4.2 | Rev C, 4.2 | Rev C, 4.2 | Rev C, 4.2 | Rev C, 4.2 | Rev C, 4.2 | Rev C, 4.2 | Rev C, 4.2 | Rev C, 4.2 |   |
| 13 | Drive carrier | kHz | 4 | 2 | 4 | 2.5 | 8 | 2 | 4 | 4 | 3 | 2.5 | 5 | 2 |   |
| 14 | TP7 ripple at carrier | mV pk | 24 | 41 | 52 | 58 | 44 | 66 | 24 | 40 | 49 | 37 | 22 | 74 |   |
| 15 | TP7 at 60 Hz | mV pk | 0.5 | 0.3 | 0.3 | 0.2 | 0.4 | 0.9 | 0.7 | 0.4 | 0.2 | 0.6 | 0.3 | 1.5 |   |
| 16 | J4 to AGND common-mode, 60 Hz | mV rms | 38 | 2.4 | 3 | 2.1 | 27 | 61 | 47 | 19 | 1.8 | 33 | 12 | 85 | With a strap across the shield, so it stands for the kit. Site 7 read 47 before the kit and 46 after it. |
| B. As found |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 | Force per million psi, narrowest | lbf | 128.174 | 128.174 | 128.174 | 128.174 | 128.174 | 128.174 | 128.174 | 201.416 | 128.174 | 128.174 | 128.174 | 128.174 |   |
| 19 | Force per million psi, widest | lbf | 201.416 | 265.503 | 201.416 | 338.745 | 201.416 | 201.416 | 201.416 | 411.987 | 265.503 | 201.416 | 338.745 | 411.987 |   |
| 20 | TP7 volts per million psi, Rev C | mV | 255.57 | 255.57 | 255.57 | 255.57 | 255.57 | 255.57 | 255.57 | 401.611 | 255.57 | 255.57 | 255.57 | 255.57 | Gain x 10 uV/lbf x force |
| 21 | Carrier | million psi | 0.0939 | 0.1604 | 0.2035 | 0.2269 | 0.1722 | 0.2582 | 0.0939 | 0.0996 | 0.1917 | 0.1448 | 0.0861 | 0.2895 |   |
| 22 | 60 Hz | million psi | 0.002 | 0.0012 | 0.0012 | 0.0008 | 0.0016 | 0.0035 | 0.0027 | 0.001 | 0.0008 | 0.0023 | 0.0012 | 0.0059 | Measured with the Rev C board now in the machine. At site 7 this predicts 0.0027 and the capture with the kit shows 0.0027. |
| 24 | Interference as found | million psi | 0.0959 | 0.1616 | 0.2046 | 0.2277 | 0.1737 | 0.2618 | 0.0966 | 0.1006 | 0.1925 | 0.1471 | 0.0873 | 0.2954 | Every site is over the 0.020 limit today |
| C. Kit + Rev C + firmware 4.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26 | Share of carrier the kit lets through |   | 0.1505 | 0.3011 | 0.1505 | 0.2409 | 0.0753 | 0.3011 | 0.1505 | 0.1505 | 0.2007 | 0.2409 | 0.1204 | 0.3011 | Bench, 19 May: share falls in step with carrier frequency. See Inputs and Captures |
| 27 | Carrier left | million psi | 0.0141 | 0.0483 | 0.0306 | 0.0547 | 0.013 | 0.0778 | 0.0141 | 0.015 | 0.0385 | 0.0349 | 0.0104 | 0.0872 |   |
| 28 | Total with the Rev C board now in the machine | million psi | 0.0161 | 0.0495 | 0.0318 | 0.0554 | 0.0145 | 0.0813 | 0.0169 | 0.016 | 0.0393 | 0.0372 | 0.0115 | 0.093 | 60 Hz carried over unchanged: the kit does not alter it |
| 29 | Meets 4.3? |   | Yes | No | No | No | Yes | No | Yes | Yes | No | No | Yes | No |   |
| 30 | 60 Hz with a worst-tolerance Rev C board | million psi | 0.008 | 0.0005 | 0.0006 | 0.0004 | 0.0057 | 0.0129 | 0.01 | 0.0026 | 0.0004 | 0.007 | 0.0025 | 0.018 | What a spare Rev C could do |
| 31 | Total with a worst-tolerance Rev C board | million psi | 0.0222 | 0.0495 | 0.0318 | 0.0554 | 0.0187 | 0.0907 | 0.0241 | 0.0176 | 0.0393 | 0.0419 | 0.0129 | 0.1052 | Sites 1 and 7 go over with the worst spare. Keep the boards they have, or re-check after a swap |
| 32 | Meets 4.3 with any Rev C board? |   | No | No | No | No | Yes | No | No | Yes | No | No | Yes | No |   |
| D. Kit + Rev D + firmware 4.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 34 | Rev D filter: share of carrier passed, relative to Rev C |   | 0.0423 | 0.0838 | 0.0423 | 0.0672 | 0.0216 | 0.0838 | 0.0423 | 0.0423 | 0.0561 | 0.0672 | 0.034 | 0.0838 |   |
| 35 | Carrier left | million psi | 0.0006 | 0.004 | 0.0013 | 0.0037 | 0.0003 | 0.0065 | 0.0006 | 0.0006 | 0.0022 | 0.0023 | 0.0004 | 0.0073 |   |
| 36 | 60 Hz turned into signal by C14/C15 mismatch, worst board | million psi | 0.15 | 0.0095 | 0.0118 | 0.0083 | 0.1066 | 0.2408 | 0.1856 | 0.0477 | 0.0071 | 0.1303 | 0.0474 | 0.3356 | PRS-048 4.7: any board to the bill of materials, no selecting |
| 37 | Total, worst-tolerance Rev D board | million psi | 0.1526 | 0.0147 | 0.0143 | 0.0127 | 0.1084 | 0.2509 | 0.1889 | 0.0494 | 0.01 | 0.135 | 0.0489 | 0.3488 | As-found 60 Hz line added in full, to be on the safe side |
| 38 | Meets 4.3? |   | No | Yes | Yes | Yes | No | No | No | No | Yes | No | No | No |   |
| E. Full scale at 3.2 million psi, widest size (PRS-048 4.6) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 40 | Rev C | V | 1.2852 | 1.6941 | 1.2852 | 2.1614 | 1.2852 | 1.2852 | 1.2852 | 2.6287 | 1.6941 | 1.2852 | 2.1614 | 2.6287 |   |
| 41 | Rev D | V | 3.1904 | 4.2056 | 3.1904 | 5.3657 | 3.1904 | 3.1904 | 3.1904 | 6.5259 | 4.2056 | 3.1904 | 5.3657 | 6.5259 | Over 5.00 V the ADC clips. Tare is on top of this: check the idle voltage at sites 2 and 9 is under 0.79 V |
| 42 | Rev D inside 5 V? |   | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | No | No |   |
| 43 | Highest E Rev D can read at widest size | million psi | 5.015 | 3.8045 | 5.015 | 2.9819 | 5.015 | 5.015 | 5.015 | 2.4518 | 3.8045 | 5.015 | 2.9819 | 2.4518 |   |
| F. Firmware 4.3, total after averaging, worst speed in the trim range |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 45 | Share of carrier left by the average |   | 1 | 0.0454 | 0.0931 | 1 | 1 | 0.073 | 1 | 1 | 0.0518 | 0.071 | 0.0524 | 0.0316 | 1.00 = no help. Happens at five sites, because the carrier folds to 0 Hz at a speed the operators use |
| 46 | Share of 60 Hz left by the average |   | 0.062 | 0.0793 | 0.0301 | 0.03 | 0.0609 | 0.1195 | 0.0609 | 0.0583 | 0.0931 | 0.0733 | 0.0598 | 0.1296 |   |
| 47 | Kit + Rev C + 4.3 | million psi | 0.0143 | 0.0023 | 0.0029 | 0.0547 | 0.0131 | 0.0061 | 0.0143 | 0.0151 | 0.0021 | 0.0026 | 0.0006 | 0.0035 |   |
| 48 | Kit + Rev D + 4.3 | million psi | 0.01 | 0.001 | 0.0005 | 0.0039 | 0.0069 | 0.0297 | 0.0121 | 0.0035 | 0.0008 | 0.0099 | 0.0029 | 0.0445 |   |
| 49 | Firmware 4.3 meets 4.5 (low-point accuracy)? |   | NO | NO | NO | NO | NO | NO | NO | NO | NO | NO | NO | NO | 35 of 60 pieces inside the band, 57 needed. Window is 15.5 in. of board at every site |
| G. Disposition |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 51 | Board |   | Rev C | Rev D | Rev D | Rev C | Rev C | Rev C | Rev C | Rev C | Rev D | Rev C | Rev C | Rev C | Rule: Rev C if it meets 4.3. If not, Rev D if it meets 4.3 and 4.6. If neither, Rev C as the better interim |
| 52 | Interference with kit + this board + fw 4.2 | million psi | 0.0161 | 0.0147 | 0.0143 | 0.0554 | 0.0145 | 0.0813 | 0.0169 | 0.016 | 0.01 | 0.0372 | 0.0115 | 0.093 |   |
| 53 | Closes the problem? |   | Yes | Yes | Yes | NO | Yes | NO | Yes | Yes | Yes | NO | Yes | NO |   |
| 54 | Interference removed | % | 83.2119 | 90.9051 | 93.0059 | 75.652 | 91.6397 | 68.9508 | 82.5381 | 84.1045 | 94.7801 | 74.7014 | 86.7731 | 68.5025 |   |
| 55 | AFE\_GAIN to enter |   | 199.4 | 495 | 495 | 199.4 | 199.4 | 199.4 | 199.4 | 199.4 | 495 | 199.4 | 199.4 | 199.4 | Release notes item 5 |
| H. Low-point downgrades, % of pieces |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 57 | Before the new drive | % | 5.0567 | 4.3322 | 6.1929 | 5.7323 | 6.6635 | 4.737 | 5.7827 | 7.2718 | 4.7124 | 6.1915 | 5.0378 | 5.5591 |   |
| 58 | After the drive, fw 4.2 | % | 7.2028 | 7.4272 | 10.0062 | 9.6616 | 9.0969 | 10.3807 | 8.0841 | 8.7736 | 8.1924 | 8.662 | 6.4841 | 11.2943 |   |
| 59 | Estimated with this disposition | % | 5.3582 | 4.6075 | 6.4611 | 6.7711 | 6.9356 | 6.2596 | 6.0989 | 7.5714 | 4.9007 | 6.8887 | 5.254 | 7.3023 | Rough: before-drive rate + slope x interference left. See Downgrades |
| I. Old cable, for completeness (fw 4.2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 62 | Old cable + Rev C | million psi | 0.0959 | 0.1616 | 0.2046 | 0.2277 | 0.1737 | 0.2618 | 0.0966 | 0.1006 | 0.1925 | 0.1471 | 0.0873 | 0.2954 |   |

… (1 more rows in the original file)

**Sheet: Combinations**

| All eight combinations at all twelve sites |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Upper table: interference, million psi peak. Lower table: PRS-048 clauses failed. "OK" = meets 4.3, 4.5 and 4.6. |   |   |   |   |   |   |   |   |   |   |
| Site | Mill | Old cable, Rev C, fw 4.2 | Old cable, Rev D, fw 4.2 | Kit cable, Rev C, fw 4.2 | Kit cable, Rev D, fw 4.2 | Old cable, Rev C, fw 4.3 | Old cable, Rev D, fw 4.3 | Kit cable, Rev C, fw 4.3 | Kit cable, Rev D, fw 4.3 |   |
| 1 | Glendale | 0.0959 | 0.156 | 0.0161 | 0.1526 | 0.094 | 0.0134 | 0.0143 | 0.01 |   |
| 2 | Mapleton | 0.1616 | 0.0241 | 0.0495 | 0.0147 | 0.0074 | 0.0015 | 0.0023 | 0.001 |   |
| 3 | Riddle | 0.2046 | 0.0216 | 0.0318 | 0.0143 | 0.019 | 0.0012 | 0.0029 | 0.0005 |   |
| 4 | Toledo | 0.2277 | 0.0243 | 0.0554 | 0.0127 | 0.227 | 0.0155 | 0.0547 | 0.0039 |   |
| 5 | Yreka | 0.1737 | 0.1119 | 0.0145 | 0.1084 | 0.1723 | 0.0103 | 0.0131 | 0.0069 |   |
| 6 | Sweet Home | 0.2618 | 0.266 | 0.0813 | 0.2509 | 0.0193 | 0.0308 | 0.0061 | 0.0297 |   |
| 7 | Burnt Ranch | 0.0966 | 0.1923 | 0.0169 | 0.1889 | 0.0941 | 0.0154 | 0.0143 | 0.0121 |   |
| 8 | Orofino | 0.1006 | 0.0529 | 0.016 | 0.0494 | 0.0997 | 0.007 | 0.0151 | 0.0035 |   |
| 9 | Vernonia | 0.1925 | 0.0186 | 0.0393 | 0.01 | 0.01 | 0.0013 | 0.0021 | 0.0008 |   |
| 10 | Prineville | 0.1471 | 0.1424 | 0.0372 | 0.135 | 0.0105 | 0.0104 | 0.0026 | 0.0099 |   |
| 11 | Raymond | 0.0873 | 0.0515 | 0.0115 | 0.0489 | 0.0046 | 0.0031 | 0.0006 | 0.0029 |   |
| 12 | Superior | 0.2954 | 0.3657 | 0.093 | 0.3488 | 0.0099 | 0.045 | 0.0035 | 0.0445 |   |
| Site | Mill | Old cable, Rev C, fw 4.2 | Old cable, Rev D, fw 4.2 | Kit cable, Rev C, fw 4.2 | Kit cable, Rev D, fw 4.2 | Old cable, Rev C, fw 4.3 | Old cable, Rev D, fw 4.3 | Kit cable, Rev C, fw 4.3 | Kit cable, Rev D, fw 4.3 | Combinations that pass |
| 1 | Glendale | 4.3 | 4.3 | OK | 4.3 | 4.3 4.5 | 4.5 | 4.5 | 4.5 | 1 |
| 2 | Mapleton | 4.3 | 4.3 | 4.3 | OK | 4.5 | 4.5 | 4.5 | 4.5 | 1 |
| 3 | Riddle | 4.3 | 4.3 | 4.3 | OK | 4.5 | 4.5 | 4.5 | 4.5 | 1 |
| 4 | Toledo | 4.3 | 4.3 4.6 | 4.3 | 4.6 | 4.3 4.5 | 4.5 4.6 | 4.3 4.5 | 4.5 4.6 | 0 |
| 5 | Yreka | 4.3 | 4.3 | OK | 4.3 | 4.3 4.5 | 4.5 | 4.5 | 4.5 | 1 |
| 6 | Sweet Home | 4.3 | 4.3 | 4.3 | 4.3 | 4.5 | 4.3 4.5 | 4.5 | 4.3 4.5 | 0 |
| 7 | Burnt Ranch | 4.3 | 4.3 | OK | 4.3 | 4.3 4.5 | 4.5 | 4.5 | 4.5 | 1 |
| 8 | Orofino | 4.3 | 4.3 4.6 | OK | 4.3 4.6 | 4.3 4.5 | 4.5 4.6 | 4.5 | 4.5 4.6 | 1 |
| 9 | Vernonia | 4.3 | OK | 4.3 | OK | 4.5 | 4.5 | 4.5 | 4.5 | 2 |
| 10 | Prineville | 4.3 | 4.3 | 4.3 | 4.3 | 4.5 | 4.5 | 4.5 | 4.5 | 0 |
| 11 | Raymond | 4.3 | 4.3 4.6 | OK | 4.3 4.6 | 4.5 | 4.5 4.6 | 4.5 | 4.5 4.6 | 1 |
| 12 | Superior | 4.3 | 4.3 4.6 | 4.3 | 4.3 4.6 | 4.5 | 4.3 4.5 4.6 | 4.5 | 4.3 4.5 4.6 | 0 |
| Every configuration with Rev D and firmware 4.2 is taken with the worst board the bill of materials allows (4.7). Rev C is taken with the board now in the machine. No site has more than one combination that passes on the kit, and four have none. |   |   |   |   |   |   |   |   |   |   |
| Old cable + Rev D squeezes under the limit at site 9 only. The common-mode was not measured with the old shield connection there, so the kit goes in for margin. |   |   |   |   |   |   |   |   |   |   |

**Sheet: FW\_speed**

| Firmware 4.3: what the 32-reading average does to each line across the speeds the operators use |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Response 1.00 = no reduction. Sample rate = ft/min x 12 / 60 / 0.5. 81 speeds across the trim range. If any speed in the range folds the carrier to 0 Hz the average does nothing. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| Slowest, ft/min | 970 | 1455 | 1164 | 1552 | 816 | 1746 | 864 | 1225 | 1358 | 1067 | 1600.5 | 1960 |
| Fastest, ft/min | 1030 | 1545 | 1236 | 1648 | 884 | 1854 | 936 | 1275 | 1442 | 1133 | 1699.5 | 2040 |
| Carrier, Hz | 4000 | 2000 | 4000 | 2500 | 8000 | 2000 | 4000 | 4000 | 3000 | 2500 | 5000 | 2000 |
| Readings/s, slowest | 388 | 582 | 465.6 | 620.8 | 326.4 | 698.4 | 345.6 | 490 | 543.2 | 426.8 | 640.2 | 784 |
| Readings/s, fastest | 412 | 618 | 494.4 | 659.2 | 353.6 | 741.6 | 374.4 | 510 | 576.8 | 453.2 | 679.8 | 816 |
| Carrier folds to 0 Hz in range? | YES | no | no | YES | YES | no | YES | YES | no | no | no | no |
| Speed where it does, ft/min | 1000 |   |   | 1562.5 | 833.333 |   | 909.091 | 1250 |   |   |   |   |
| Worst response, carrier | 1 | 0.0454 | 0.0931 | 1 | 1 | 0.073 | 1 | 1 | 0.0518 | 0.071 | 0.0524 | 0.0316 |
| Worst response, 60 Hz | 0.062 | 0.0793 | 0.0301 | 0.03 | 0.0609 | 0.1195 | 0.0609 | 0.0583 | 0.0931 | 0.0733 | 0.0598 | 0.1296 |
| Carrier folds to, at set speed, Hz | 0 | 200 | 160 | 60 | 160 | 160 | 40 | 0 | 200 | 140 | 280 | 400 |
| Carrier response, step 0 = slowest, 80 = fastest |   |   |   |   |   |   |   |   |   |   |   |   |
| 0 | 0.012 | 0.0034 | 0.0087 | 0.1504 | 0.0261 | 0.0683 | 0.0295 | 0.0413 | 0.0235 | 0.071 | 0.0135 | 0.0289 |
| 1 | 0.0347 | 0.0117 | 0.0261 | 0.2784 | 0.0313 | 0.0725 | 0.0015 | 0.0184 | 0.0299 | 0.0563 | 0.0407 | 0.0304 |
| 2 | 0.0368 | 0.0191 | 0.0322 | 0.4133 | 0.0264 | 0.073 | 0.0301 | 0.0087 | 0.031 | 0.0313 | 0.0524 | 0.0312 |
| 3 | 0.0163 | 0.0253 | 0.0246 | 0.5483 | 0.0127 | 0.07 | 0.0198 | 0.0357 | 0.0265 | 0.0016 | 0.0453 | 0.0316 |
| 4 | 0.0151 | 0.0296 | 0.0066 | 0.6761 | 0.006 | 0.0638 | 0.0157 | 0.0578 | 0.0172 | 0.0269 | 0.023 | 0.0314 |
| 5 | 0.0385 | 0.0319 | 0.0139 | 0.79 | 0.0237 | 0.0546 | 0.0309 | 0.0709 | 0.0049 | 0.0486 | 0.0062 | 0.0307 |
| 6 | 0.0393 | 0.032 | 0.0285 | 0.8837 | 0.0341 | 0.0431 | 0.0068 | 0.0723 | 0.0083 | 0.0598 | 0.0319 | 0.0295 |
| 7 | 0.0162 | 0.0298 | 0.0309 | 0.9519 | 0.0329 | 0.0299 | 0.0259 | 0.061 | 0.02 | 0.0588 | 0.0456 | 0.0277 |
| 8 | 0.0179 | 0.0256 | 0.0204 | 0.9911 | 0.0192 | 0.0156 | 0.0259 | 0.0384 | 0.0281 | 0.0463 | 0.043 | 0.0255 |
| 9 | 0.0429 | 0.0195 | 0.0014 | 0.999 | 0.0037 | 0.001 | 0.0068 | 0.0077 | 0.0313 | 0.0255 | 0.0259 | 0.0229 |
| 10 | 0.0431 | 0.0122 | 0.018 | 0.9754 | 0.0284 | 0.0133 | 0.0311 | 0.0262 | 0.0289 | 0.0006 | 0.0006 | 0.0199 |
| 11 | 0.0171 | 0.0039 | 0.0299 | 0.9218 | 0.0457 | 0.0266 | 0.0166 | 0.0579 | 0.0215 | 0.0234 | 0.0239 | 0.0166 |
| 12 | 0.0207 | 0.0046 | 0.0293 | 0.8412 | 0.0473 | 0.0383 | 0.019 | 0.0815 | 0.0102 | 0.0418 | 0.0394 | 0.013 |
| 13 | 0.0484 | 0.0129 | 0.0166 | 0.7384 | 0.0286 | 0.0479 | 0.0313 | 0.0927 | 0.0028 | 0.0515 | 0.0411 | 0.0092 |
| 14 | 0.0486 | 0.0203 | 0.0029 | 0.6189 | 0.0083 | 0.055 | 0.0048 | 0.0885 | 0.0153 | 0.0509 | 0.0288 | 0.0053 |
| 15 | 0.0195 | 0.0264 | 0.0212 | 0.4893 | 0.0541 | 0.0594 | 0.0283 | 0.0685 | 0.0252 | 0.0406 | 0.0072 | 0.0012 |
| 16 | 0.0235 | 0.0307 | 0.0308 | 0.3562 | 0.093 | 0.0609 | 0.027 | 0.035 | 0.0308 | 0.0229 | 0.0161 | 0.0028 |
| 17 | 0.0557 | 0.0329 | 0.0278 | 0.2264 | 0.1046 | 0.0595 | 0.0078 | 0.0074 | 0.031 | 0.0015 | 0.0333 | 0.0068 |
| 18 | 0.0569 | 0.0329 | 0.0134 | 0.106 | 0.0635 | 0.0554 | 0.034 | 0.0523 | 0.0259 | 0.0195 | 0.0389 | 0.0106 |
| 19 | 0.024 | 0.0307 | 0.0065 | 0.0003 | 0.0833 | 0.0489 | 0.019 | 0.0922 | 0.0163 | 0.036 | 0.0313 | 0.0143 |
| 20 | 0.0264 | 0.0265 | 0.0238 | 0.0868 | 0.8519 | 0.0403 | 0.02 | 0.1199 | 0.0039 | 0.0452 | 0.0135 | 0.0178 |
| 21 | 0.0657 | 0.0204 | 0.0315 | 0.1524 | 0.6672 | 0.03 | 0.036 | 0.1296 | 0.0092 | 0.0456 | 0.0083 | 0.0209 |
| 22 | 0.0696 | 0.013 | 0.0265 | 0.1953 | 0.1836 | 0.0186 | 0.0085 | 0.1177 | 0.0208 | 0.0374 | 0.0268 | 0.0237 |
| 23 | 0.0321 | 0.0047 | 0.0108 | 0.2157 | 0.0185 | 0.0065 | 0.0307 | 0.0839 | 0.0289 | 0.0224 | 0.036 | 0.0261 |
| 24 | 0.0293 | 0.004 | 0.0093 | 0.2152 | 0.0626 | 0.0055 | 0.0343 | 0.0312 | 0.0322 | 0.0037 | 0.0331 | 0.0281 |
| 25 | 0.0807 | 0.0125 | 0.0259 | 0.1965 | 0.0867 | 0.0171 | 0.0038 | 0.0338 | 0.03 | 0.0152 | 0.0194 | 0.0296 |
| 26 | 0.0904 | 0.0202 | 0.0322 | 0.1633 | 0.0688 | 0.0276 | 0.0396 | 0.1021 | 0.0228 | 0.0307 | 0.0004 | 0.0307 |
| 27 | 0.0468 | 0.0266 | 0.0257 | 0.1199 | 0.0278 | 0.0367 | 0.0294 | 0.1628 | 0.0116 | 0.0401 | 0.0196 | 0.0312 |
| 28 | 0.0323 | 0.0313 | 0.0089 | 0.0707 | 0.0152 | 0.044 | 0.0172 | 0.2047 | 0.0015 | 0.0419 | 0.0321 | 0.0312 |
| 29 | 0.1056 | 0.034 | 0.0116 | 0.0204 | 0.0429 | 0.0491 | 0.0465 | 0.2177 | 0.0145 | 0.0358 | 0.0339 | 0.0308 |
| 30 | 0.1285 | 0.0345 | 0.0278 | 0.027 | 0.0463 | 0.0519 | 0.0216 | 0.1943 | 0.0251 | 0.0233 | 0.0246 | 0.0298 |
| 31 | 0.0769 | 0.0327 | 0.0331 | 0.0679 | 0.0277 | 0.0524 | 0.0317 | 0.1307 | 0.0317 | 0.0068 | 0.0076 | 0.0284 |
| 32 | 0.0354 | 0.0289 | 0.0255 | 0.0996 | 0.0017 | 0.0505 | 0.0515 | 0.0274 | 0.033 | 0.0105 | 0.0116 | 0.0265 |
| 33 | 0.157 | 0.0231 | 0.0078 | 0.1203 | 0.0269 | 0.0465 | 0.0108 | 0.1104 | 0.0289 | 0.0255 | 0.0268 | 0.0241 |
| 34 | 0.2177 | 0.0158 | 0.0133 | 0.1292 | 0.0364 | 0.0404 | 0.0474 | 0.2732 | 0.02 | 0.0356 | 0.0331 | 0.0214 |
| 35 | 0.1587 | 0.0075 | 0.0295 | 0.1266 | 0.0266 | 0.0327 | 0.0549 | 0.4481 | 0.0078 | 0.0389 | 0.0288 | 0.0184 |
| 36 | 0.0385 | 0.0014 | 0.0345 | 0.1135 | 0.0037 | 0.0237 | 0.0034 | 0.6202 | 0.0059 | 0.0351 | 0.0152 | 0.0151 |
| 37 | 0.3387 | 0.0102 | 0.0261 | 0.0918 | 0.0199 | 0.0138 | 0.0658 | 0.7741 | 0.0187 | 0.0251 | 0.003 | 0.0115 |
| 38 | 0.6612 | 0.0185 | 0.0074 | 0.0638 | 0.0318 | 0.0035 | 0.0573 | 0.8955 | 0.0286 | 0.0107 | 0.02 | 0.0078 |
| 39 | 0.9079 | 0.0257 | 0.0145 | 0.0323 | 0.0259 | 0.0068 | 0.0229 | 0.9733 | 0.0339 | 0.0053 | 0.0305 | 0.0039 |
| 40 | 1 | 0.0312 | 0.0312 | 0 | 0.0058 | 0.0166 | 0.09 | 1 | 0.0338 | 0.0201 | 0.0313 | 0 |
| 41 | 0.9081 | 0.0349 | 0.0363 | 0.0303 | 0.0175 | 0.0256 | 0.0595 | 0.9733 | 0.0282 | 0.031 | 0.0221 | 0.0039 |
| 42 | 0.663 | 0.0364 | 0.0275 | 0.0563 | 0.0307 | 0.0332 | 0.0528 | 0.8959 | 0.0181 | 0.0362 | 0.0061 | 0.0078 |
| 43 | 0.3431 | 0.0356 | 0.0079 | 0.0762 | 0.0261 | 0.0394 | 0.129 | 0.7753 | 0.0048 | 0.0348 | 0.0117 | 0.0115 |
| 44 | 0.0447 | 0.0326 | 0.0152 | 0.0886 | 0.0058 | 0.0437 | 0.0634 | 0.6228 | 0.0093 | 0.0273 | 0.0257 | 0.015 |
| 45 | 0.1538 | 0.0276 | 0.0331 | 0.0931 | 0.0187 | 0.0461 | 0.1113 | 0.4525 | 0.0221 | 0.0151 | 0.0315 | 0.0183 |

… (117 more rows in the original file)

**Sheet: Open\_sites**

| The four sites that do not close: what would have to change |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Live: change the blue what-if cells. |   |   |   |   |   |   |
| Step | Unit | Site 4 | Site 6 | Site 10 | Site 12 | Meaning |
| Town |   | Toledo | Sweet Home | Prineville | Superior |   |
| Interim: kit + Rev C + fw 4.2 | million psi | 0.0554 | 0.0813 | 0.0372 | 0.093 | Over 0.020, so not closed |
| Interim downgrades, estimated | % | 6.7711 | 6.2596 | 6.8887 | 7.3023 |   |
| Downgrades now | % | 9.6616 | 10.3807 | 8.662 | 11.2943 |   |
| Downgrades before the drive | % | 5.7323 | 4.737 | 6.1915 | 5.5591 |   |
| Route 1: bond frame to cabinet, then fit Rev D |   |   |   |   |   |   |
| Common-mode now | mV rms | 2.1 | 61 | 33 | 85 | Sites 2, 4 and 9, strapped or bonded, read 1.8 to 2.4 |
| Common-mode at which the worst Rev D board just meets 4.3 | mV rms | 3.937 | 2.5233 | 3.8775 | 1.7286 |   |
| Rev D inside 5 V at the widest size? |   | No | Yes | Yes | No |   |
| Route open? |   | No: clips | Yes, if strap gets below row 13 | Yes, if strap gets below row 13 | No: clips | Sites 6 and 10. Fit Rev D only when the DMM reading is under row 13 and the setup-bar capture is at or under 0.020 |
| Route 2: less ripple reaching the cable, stay on Rev C |   |   |   |   |   |   |
| TP7 ripple now, old cable | mV pk | 58 | 66 | 37 | 74 |   |
| TP7 ripple (old-cable basis) at which kit + Rev C meets 4.3 | mV pk | 20.3901 | 13.9872 | 18.7295 | 11.9945 | Site 11, re-routed clear of the motor leads in April, reads 22 |
| Cut needed | times | 2.8445 | 4.7186 | 1.9755 | 6.1695 |   |
| Route 3: raise the drive carrier (trial only) |   |   |   |   |   |   |
| Trial carrier | kHz | 8 | 8 | 8 | 8 | What-if. Site 5 already runs 8 kHz |
| Kit + Rev C at that carrier, if TP7 ripple stays the same | million psi | 0.0179 | 0.023 | 0.0132 | 0.0277 | Not known whether ripple stays the same: the bench reset it to 60 mV at each carrier. Needs measuring, and the drive maker's agreement on rating |
| Would meet 4.3? |   | Yes | No | Yes | No |   |
| Route 4: site 4 only, keep 2x10 off the tester and fit Rev D |   |   |   |   |   |   |
| Rev D full-scale voltage at 2x8 | V | 4.2056 |   |   |   | Inside 5 V |
| Kit + worst Rev D, 2x4 | million psi | 0.0127 |   |   |   | Meets 4.3. Closes the site if the mill will give up about one shift in six of 2x10 on this machine |
| Firmware 4.3 is not a route at any of the four: it fails 4.5. At site 4 it would not work on the interference either, because the 2.5 kHz carrier folds to 0 Hz at 1,563 ft/min, inside the trim range. |   |   |   |   |   |   |
| Interim at site 4: near 1,563 ft/min the same folding turns the ripple left over into a steady offset, so a whole piece can read high or low by up to row 6. Keep off that speed. |   |   |   |   |   |   |

**Sheet: Captures**

| Captures: size of each line in the bench and site 7 logger files |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Amplitude by direct correlation with the raw counts at the fitted frequency. Frequency (blue) was found by a peak search near the folded value, then typed in. 2,048 readings per run. |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Data column | Configuration (fw 4.2 reading) | Speed, ft/min | Readings per s | Gain | Source of line | True frequency, Hz | Folded frequency expected, Hz | Frequency fitted, Hz | Amplitude, million psi pk | Report figure | Comment |
| Bench, 19 May, 2x4 at 1.800 million psi |   |   |   |   |   |   |   |   |   |   |   |   |
| OLD-C\_2k | Data\_bench, B | Old cable, Rev C | 1200 | 480 | 199.394 | Carrier | 2000 | 80 | 80.35 | 0.2347 |   |   |
| KIT-C\_2k | Data\_bench, C | Kit, Rev C | 1200 | 480 | 199.394 | Carrier | 2000 | 80 | 80.35 | 0.0712 |   | Twice the 4 kHz figure. Over the limit by 3.5 times. |
| OLD-D\_2k | Data\_bench, D | Old cable, Rev D | 1200 | 480 | 495 | Carrier | 2000 | 80 | 80.348 | 0.0176 |   |   |
| KIT-D\_2k | Data\_bench, E | Kit, Rev D | 1200 | 480 | 495 | Carrier | 2000 | 80 | 80.35 | 0.0054 |   |   |
| OLD-C\_4k | Data\_bench, F | Old cable, Rev C | 1200 | 480 | 199.394 | Carrier | 4000 | 160 | 159.5 | 0.2348 | 0.235 | The report's unexplained 160 Hz: 4,000 - 8 x 480 = 160. |
| KIT-C\_4k | Data\_bench, G | Kit, Rev C | 1200 | 480 | 199.394 | Carrier | 4000 | 160 | 159.5 | 0.0349 | 0.035 |   |
| OLD-D\_4k | Data\_bench, H | Old cable, Rev D | 1200 | 480 | 495 | Carrier | 4000 | 160 | 159.499 | 0.0089 |   |   |
| KIT-D\_4k | Data\_bench, I | Kit, Rev D | 1200 | 480 | 495 | Carrier | 4000 | 160 | 159.502 | 0.0013 | 0.0013 |   |
| OLD-C\_8k | Data\_bench, J | Old cable, Rev C | 1200 | 480 | 199.394 | Carrier | 8000 | 160 | 159.1 | 0.2349 |   |   |
| KIT-C\_8k | Data\_bench, K | Kit, Rev C | 1200 | 480 | 199.394 | Carrier | 8000 | 160 | 159.099 | 0.0178 |   | Half the 4 kHz figure. |
| OLD-D\_8k | Data\_bench, L | Old cable, Rev D | 1200 | 480 | 495 | Carrier | 8000 | 160 | 159.103 | 0.0044 |   |   |
| KIT-D\_8k | Data\_bench, M | Kit, Rev D | 1200 | 480 | 495 | Carrier | 8000 | 160 | 159.079 | 0.0004 |   |   |
| Site 7 setup bar, June |   |   |   |   |   |   |   |   |   |   |   |   |
| S0\_900 | Data\_pilot2, B | Old cable, Rev C (4 June) | 900 | 360 | 199.394 | Carrier | 4000 | 40 | 38.875 | 0.0938 |   |   |
| S0\_900 | Data\_pilot2, B | Old cable, Rev C (4 June) | 900 | 360 | 199.394 | 60 Hz mains | 60 | 60 | 60.008 | 0.003 |   |   |
| S0\_900 | Data\_pilot2, B | Old cable, Rev C (4 June) | 900 | 360 | 199.394 | Roll, once per turn | 7.162 | 7.162 | 7.164 | 0.004 |   | This is the real run-out: one cycle per 25.1 in., the turn of an 8.0 in. roll. Mechanical, same with every board. |
| S0\_1050 | Data\_pilot2, C | Old cable, Rev C (4 June) | 1050 | 420 | 199.394 | Carrier | 4000 | 200 | 200.564 | 0.0939 |   |   |
| S0\_1050 | Data\_pilot2, C | Old cable, Rev C (4 June) | 1050 | 420 | 199.394 | 60 Hz mains | 60 | 60 | 59.999 | 0.0025 |   |   |
| S0\_1050 | Data\_pilot2, C | Old cable, Rev C (4 June) | 1050 | 420 | 199.394 | Roll, once per turn | 8.356 | 8.356 | 8.356 | 0.004 |   |   |
| S1\_900 | Data\_pilot2, D | Kit, Rev C s/n 1902 (15 June) | 900 | 360 | 199.394 | Carrier | 4000 | 40 | 39.261 | 0.014 |   |   |
| S1\_900 | Data\_pilot2, D | Kit, Rev C s/n 1902 (15 June) | 900 | 360 | 199.394 | 60 Hz mains | 60 | 60 | 59.999 | 0.0027 |   |   |
| S1\_900 | Data\_pilot2, D | Kit, Rev C s/n 1902 (15 June) | 900 | 360 | 199.394 | Roll, once per turn | 7.162 | 7.162 | 7.162 | 0.004 |   |   |
| S1\_1050 | Data\_pilot2, E | Kit, Rev C s/n 1902 (15 June) | 1050 | 420 | 199.394 | Carrier | 4000 | 200 | 200.839 | 0.0142 |   |   |
| S1\_1050 | Data\_pilot2, E | Kit, Rev C s/n 1902 (15 June) | 1050 | 420 | 199.394 | 60 Hz mains | 60 | 60 | 59.999 | 0.0027 |   |   |
| S1\_1050 | Data\_pilot2, E | Kit, Rev C s/n 1902 (15 June) | 1050 | 420 | 199.394 | Roll, once per turn | 8.356 | 8.356 | 8.354 | 0.004 |   |   |
| S2\_900 | Data\_pilot2, F | Kit, Rev D s/n 2603 (16 June) | 900 | 360 | 495 | 60 Hz mains | 60 | 60 | 60 | 0.0542 | 0.054 | The report calls this roll run-out, repeating every 3.0 in. It is 60 Hz: 180 in/s / 60 = 3.0 in. |
| S2\_900 | Data\_pilot2, F | Kit, Rev D s/n 2603 (16 June) | 900 | 360 | 495 | Roll, once per turn | 7.162 | 7.162 | 7.162 | 0.0041 |   |   |
| S2\_1050 | Data\_pilot2, G | Kit, Rev D s/n 2603 (16 June) | 1050 | 420 | 495 | 60 Hz mains | 60 | 60 | 60 | 0.0543 |   | At 1,050 ft/min the repeat moves to 3.5 in. and stays at 60 Hz. Roll run-out would stay at the same distance. |
| S2\_1050 | Data\_pilot2, G | Kit, Rev D s/n 2603 (16 June) | 1050 | 420 | 495 | Roll, once per turn | 8.356 | 8.356 | 8.353 | 0.0041 |   |   |
| Results taken to other sheets |   |   |   |   |   |   |   |   |   |   |   |   |
| Kit / old cable with Rev C, 2 kHz carrier |   |   |   |   |   |   |   |   |   | 0.3033 |   |   |
| Kit / old cable with Rev C, 4 kHz carrier |   |   |   |   |   |   |   |   |   | 0.1488 |   |   |
| Kit / old cable with Rev C, 8 kHz carrier |   |   |   |   |   |   |   |   |   | 0.0756 |   |   |
| Site 7, kit / old cable, 4 kHz, mean of two speeds |   |   |   |   |   |   |   |   |   | 0.1503 |   | The mill result matches the bench at the same carrier. |
| Site 7, kit + Rev C + fw 4.2, carrier + 60 Hz, larger of two speeds |   |   |   |   |   |   |   |   |   | 0.0168 |   | Measured in the configuration recommended for site 7. Under the 0.020 limit. |
| Site 7, kit + Rev D, 60 Hz, larger of two speeds |   |   |   |   |   |   |   |   |   | 0.0543 |   |   |
| These figures are the line amplitudes, as in the report. Random noise of about 0.0025 million psi rms is also present in every run with either board, so it is not interference and not changed by the kit or the board. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Ref\_pieces**

| Riddle: 60 reference pieces, tester low-point against the static bench |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Firmware 4.2 column = lowest raw reading of the same 10 June pass, so it is the recommended site 3 configuration (kit + Rev D + fw 4.2) on the same wood. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result |   |   |   |   | As found, 5 June | Fw 4.3, 10 June | Same pass, fw 4.2 | PRS-048 |   |   |   |   |   |   |   |
| Mean low-point error, million psi |   |   |   |   | -0.1887 | 0.0685 | -0.0033 |   |   |   |   |   |   |   |   |
| Pieces within +/-0.06 of static low-point |   |   |   |   | 0 | 35 | 60 | 4.5: at least 57 of 60 |   |   |   |   |   |   |   |
| Share within the band |   |   |   |   | 0 | 0.5833 | 1 | 4.5: at least 95% |   |   |   |   |   |   |   |
| Meets 4.5? |   |   |   |   | NO | NO | Yes |   |   |   |   |   |   |   |   |
| Low-point downgrades among the 60 |   |   |   |   | 40 | 14 | 22 | Static bench says: |   | 22 |   |   |   |   |   |
| Good pieces dropped |   |   |   |   | 18 | 0 | 0 |   |   |   |   |   |   |   |   |
| Sub-limit pieces passed |   |   |   |   | 0 | 8 | 0 |   |   |   |   |   |   |   |   |
| Mean error on the pieces that are below the limit |   |   |   |   | -0.1845 | 0.118 | -0.0018 |   |   |   |   |   |   |   |   |
| Largest error, million psi (sign kept) |   |   |   |   | -0.229 | 0.145 | -0.025 |   |   |   |   |   |   |   |   |
| Average E within +/-0.05 of static (4.4), pieces |   |   |   |   |   | 59 | 60 | 4.4: at least 57 of 60 |   |   |   |   |   |   |   |
| Largest gap, rebuilt fw 4.3 against the mill sheet |   |   |   |   |   | 0.0008 |   | Check: rebuild is right |   |   |   |   |   |   |   |
| Why: 32 readings at 0.5 in. is 15.5 in. of board. A knot shorter than that is averaged with the clear wood beside it. The window is set by travel, so the error is the same at every speed and every site. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Piece | Static avg E | Static low-point E | Pass 1 low-point, as found | Pass 2 avg E, fw 4.3 | Pass 2 low-point, fw 4.3 (mill sheet) | Rebuilt fw 4.3 low-point | Same pass, fw 4.2 low-point | Error, pass 1 | Error, fw 4.3 | Error, fw 4.2 | Avg E error, pass 2 | Below limit on static? | Passed by fw 4.3? | Passed by fw 4.2? | Avg E by fw 4.2 |
| RB-01 | 1.86 | 1.56 | 1.419 | 1.857 | 1.619 | 1.6195 | 1.5616 | -0.141 | 0.059 | 0.0016 | -0.003 |   |   |   | 1.8627 |
| RB-02 | 2.08 | 1.89 | 1.69 | 2.095 | 1.93 | 1.9304 | 1.8713 | -0.2 | 0.04 | -0.0187 | 0.015 |   |   |   | 2.0979 |
| RB-03 | 2.08 | 1.78 | 1.578 | 2.054 | 1.823 | 1.8234 | 1.7744 | -0.202 | 0.043 | -0.0056 | -0.026 |   |   |   | 2.0657 |
| RB-04 | 2.09 | 1.33 | 1.157 | 2.075 | 1.446 | 1.4458 | 1.3345 | -0.173 | 0.116 | 0.0045 | -0.015 | below |   |   | 2.0994 |
| RB-05 | 1.95 | 1.32 | 1.161 | 1.937 | 1.42 | 1.4201 | 1.323 | -0.159 | 0.1 | 0.003 | -0.013 | below |   |   | 1.956 |
| RB-06 | 2.04 | 1.32 | 1.132 | 1.995 | 1.42 | 1.4199 | 1.3201 | -0.188 | 0.1 | 0.0001 | -0.045 | below |   |   | 2.0271 |
| RB-07 | 2.09 | 1.35 | 1.158 | 2.092 | 1.495 | 1.495 | 1.3562 | -0.192 | 0.145 | 0.0062 | 0.002 | below | WRONG PASS |   | 2.1052 |
| RB-08 | 1.86 | 1.67 | 1.462 | 1.853 | 1.688 | 1.6884 | 1.6513 | -0.208 | 0.018 | -0.0187 | -0.007 |   |   |   | 1.8704 |
| RB-09 | 2.05 | 1.17 | 0.969 | 2.061 | 1.259 | 1.2592 | 1.1539 | -0.201 | 0.089 | -0.0161 | 0.011 | below |   |   | 2.0579 |
| RB-10 | 1.96 | 1.16 | 0.965 | 1.944 | 1.279 | 1.2796 | 1.1566 | -0.195 | 0.119 | -0.0034 | -0.016 | below |   |   | 1.9679 |
| RB-11 | 1.94 | 1.84 | 1.631 | 1.93 | 1.846 | 1.8464 | 1.8381 | -0.209 | 0.006 | -0.0019 | -0.01 |   |   |   | 1.942 |
| RB-12 | 1.96 | 1.65 | 1.46 | 1.931 | 1.688 | 1.6882 | 1.6542 | -0.19 | 0.038 | 0.0042 | -0.029 |   |   |   | 1.9557 |
| RB-13 | 2.07 | 1.26 | 1.098 | 2.018 | 1.394 | 1.394 | 1.2468 | -0.162 | 0.134 | -0.0132 | -0.052 | below |   |   | 2.069 |
| RB-14 | 2.03 | 1.89 | 1.752 | 2.023 | 1.92 | 1.9203 | 1.8834 | -0.138 | 0.03 | -0.0066 | -0.007 |   |   |   | 2.0356 |
| RB-15 | 1.95 | 1.64 | 1.477 | 1.953 | 1.694 | 1.6942 | 1.6433 | -0.163 | 0.054 | 0.0033 | 0.003 |   |   |   | 1.9517 |
| RB-16 | 2.03 | 1.74 | 1.548 | 2.016 | 1.798 | 1.798 | 1.7403 | -0.192 | 0.058 | 0.0003 | -0.014 |   |   |   | 2.039 |
| RB-17 | 1.9 | 1.66 | 1.467 | 1.895 | 1.71 | 1.7102 | 1.6597 | -0.193 | 0.05 | -0.0003 | -0.005 |   |   |   | 1.8968 |
| RB-18 | 1.89 | 1.63 | 1.437 | 1.862 | 1.676 | 1.6766 | 1.6328 | -0.193 | 0.046 | 0.0028 | -0.028 |   |   |   | 1.8707 |
| RB-19 | 1.92 | 1.89 | 1.681 | 1.917 | 1.89 | 1.8902 | 1.8824 | -0.209 | 0 | -0.0076 | -0.003 |   |   |   | 1.9198 |
| RB-20 | 2.01 | 1.4 | 1.206 | 2.013 | 1.493 | 1.493 | 1.3937 | -0.194 | 0.093 | -0.0063 | 0.003 | below | WRONG PASS |   | 2.0123 |
| RB-21 | 2.12 | 1.37 | 1.183 | 2.108 | 1.511 | 1.5109 | 1.3704 | -0.187 | 0.141 | 0.0004 | -0.012 | below | WRONG PASS |   | 2.1283 |
| RB-22 | 1.86 | 1.61 | 1.428 | 1.84 | 1.659 | 1.6592 | 1.6085 | -0.182 | 0.049 | -0.0015 | -0.02 |   |   |   | 1.8485 |
| RB-23 | 1.93 | 1.64 | 1.461 | 1.922 | 1.706 | 1.7064 | 1.6494 | -0.179 | 0.066 | 0.0094 | -0.008 |   |   |   | 1.9284 |
| RB-24 | 1.94 | 1.61 | 1.489 | 1.922 | 1.661 | 1.6614 | 1.607 | -0.121 | 0.051 | -0.003 | -0.018 |   |   |   | 1.9421 |
| RB-25 | 2.01 | 1.39 | 1.192 | 1.987 | 1.51 | 1.51 | 1.393 | -0.198 | 0.12 | 0.003 | -0.023 | below | WRONG PASS |   | 2.0086 |
| RB-26 | 1.86 | 1.63 | 1.449 | 1.857 | 1.666 | 1.6665 | 1.6217 | -0.181 | 0.036 | -0.0083 | -0.003 |   |   |   | 1.8661 |
| RB-27 | 1.89 | 1.65 | 1.458 | 1.906 | 1.69 | 1.6906 | 1.6443 | -0.192 | 0.04 | -0.0057 | 0.016 |   |   |   | 1.8978 |
| RB-28 | 2.07 | 1.4 | 1.223 | 2.055 | 1.51 | 1.5108 | 1.4014 | -0.177 | 0.11 | 0.0014 | -0.015 | below | WRONG PASS |   | 2.0833 |
| RB-29 | 2.17 | 1.42 | 1.224 | 2.158 | 1.548 | 1.5483 | 1.4113 | -0.196 | 0.128 | -0.0087 | -0.012 | below | WRONG PASS |   | 2.1746 |
| RB-30 | 2.14 | 1.66 | 1.473 | 2.118 | 1.742 | 1.7425 | 1.6732 | -0.187 | 0.082 | 0.0132 | -0.022 |   |   |   | 2.1401 |
| RB-31 | 1.95 | 1.89 | 1.7 | 1.958 | 1.917 | 1.9177 | 1.8853 | -0.19 | 0.027 | -0.0047 | 0.008 |   |   |   | 1.955 |
| RB-32 | 2.01 | 1.67 | 1.482 | 2.004 | 1.733 | 1.7331 | 1.6744 | -0.188 | 0.063 | 0.0044 | -0.006 |   |   |   | 2.0178 |
| RB-33 | 1.93 | 1.21 | 1.019 | 1.919 | 1.299 | 1.2988 | 1.2073 | -0.191 | 0.089 | -0.0027 | -0.011 | below |   |   | 1.9335 |
| RB-34 | 1.86 | 1.81 | 1.616 | 1.86 | 1.815 | 1.8156 | 1.8076 | -0.194 | 0.005 | -0.0024 | 0 |   |   |   | 1.8603 |
| RB-35 | 2.03 | 1.95 | 1.748 | 2.045 | 1.98 | 1.98 | 1.9468 | -0.202 | 0.03 | -0.0032 | 0.015 |   |   |   | 2.0378 |
| RB-36 | 1.99 | 1.23 | 1.043 | 1.978 | 1.368 | 1.3678 | 1.2318 | -0.187 | 0.138 | 0.0018 | -0.012 | below |   |   | 1.9958 |
| RB-37 | 1.87 | 1.82 | 1.615 | 1.874 | 1.819 | 1.8192 | 1.8025 | -0.205 | -0.001 | -0.0175 | 0.004 |   |   |   | 1.8712 |
| RB-38 | 1.99 | 1.73 | 1.539 | 1.969 | 1.764 | 1.7644 | 1.7217 | -0.191 | 0.034 | -0.0083 | -0.021 |   |   |   | 1.9805 |
| RB-39 | 1.88 | 1.6 | 1.387 | 1.895 | 1.648 | 1.648 | 1.5914 | -0.213 | 0.048 | -0.0086 | 0.015 |   |   |   | 1.8953 |
| RB-40 | 2.13 | 1.77 | 1.569 | 2.142 | 1.821 | 1.8217 | 1.7698 | -0.201 | 0.051 | -0.0002 | 0.012 |   |   |   | 2.1404 |
| RB-41 | 1.87 | 1.66 | 1.448 | 1.875 | 1.706 | 1.7063 | 1.6496 | -0.212 | 0.046 | -0.0104 | 0.005 |   |   |   | 1.8826 |
| RB-42 | 1.91 | 1.66 | 1.448 | 1.887 | 1.697 | 1.6975 | 1.6481 | -0.212 | 0.037 | -0.0119 | -0.023 |   |   |   | 1.8981 |
| RB-43 | 2.11 | 1.27 | 1.091 | 2.075 | 1.412 | 1.4122 | 1.2725 | -0.179 | 0.142 | 0.0025 | -0.035 | below |   |   | 2.1077 |
| RB-44 | 2.15 | 1.28 | 1.129 | 2.136 | 1.424 | 1.424 | 1.3013 | -0.151 | 0.144 | 0.0213 | -0.014 | below |   |   | 2.1524 |

… (16 more rows and more columns in the original file)

**Sheet: Downgrades**

| Low-point downgrades before the drive, after the drive and since the pilots |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Pieces-weighted, from Data\_weekly. The start-up week itself is left out of both periods. |   |   |   |   |   |   |   |
| Site | Drive start-up, week ending | Before drive, % | After drive, fw 4.2, % | Added by the drive, points | As-found interference, million psi | Points per million psi | Fw 4.3 weeks, % |
| 1 | 2025-12-19 | 5.0567 | 7.2028 | 2.1461 | 0.0959 | 22.3872 |   |
| 2 | 2026-02-13 | 4.3322 | 7.4272 | 3.095 | 0.1616 | 19.152 |   |
| 3 | 2026-02-06 | 6.1929 | 10.0062 | 3.8132 | 0.2046 | 18.6338 | 2.9409 |
| 4 | 2026-01-23 | 5.7323 | 9.6616 | 3.9293 | 0.2277 | 17.2544 |   |
| 5 | 2026-03-06 | 6.6635 | 9.0969 | 2.4333 | 0.1737 | 14.0066 |   |
| 6 | 2025-12-12 | 4.737 | 10.3807 | 5.6437 | 0.2618 | 21.5601 |   |
| 7 | 2026-01-30 | 5.7827 | 8.0841 | 2.3014 | 0.0966 | 23.8121 | 2.9073 |
| 8 | 2026-02-20 | 7.2718 | 8.7736 | 1.5018 | 0.1006 | 14.9288 |   |
| 9 | 2026-03-13 | 4.7124 | 8.1924 | 3.48 | 0.1925 | 18.077 |   |
| 10 | 2026-01-16 | 6.1915 | 8.662 | 2.4705 | 0.1471 | 16.7925 |   |
| 11 | 2026-03-20 | 5.0378 | 6.4841 | 1.4463 | 0.0873 | 16.5756 |   |
| 12 | 2025-11-28 | 5.5591 | 11.2943 | 5.7351 | 0.2954 | 19.4136 |   |
| Slope, points added per million psi of interference, line through zero |   |   |   |   |   | 18.7339 |   |
| r squared between columns E and F |   |   |   |   |   | 0.9124 |   |
| The drive interference explains the rise at all twelve sites. The slope is used only to estimate downgrades after a kit-only visit. It is a rough guide, good to about a point. |   |   |   |   |   |   |   |
| Pieces passed under firmware 4.3 that the same tester would normally have dropped |   |   |   |   |   |   |   |
| Site | First week on 4.3 | Pieces graded | Low-point downgrades | Downgrades expected at the before-drive rate | Shortfall, pieces | Share of sub-limit pieces passed | Average per week |
| 3 | 2026-06-12 | 755648 | 22223 | 46796.8 | 24573.8 | 0.5251 | 4095.63 |
| 7 | 2026-06-19 | 408968 | 11890 | 23649.5 | 11759.5 | 0.4972 | 2351.91 |
| Both sites |   |   |   |   | 36333.3 |   |   |
| To week ending 17 July. Assumes the wood is as it was before the drive, as Riddle says it is. The mill's visual graders will have caught some. Week ending 19 June at site 7 is counted as all 4.3 (line down 15 and 16 June). |   |   |   |   |   |   |   |
| Riddle: how much of the 71% is real |   |   |   |   |   |   |   |
| Fall claimed, from after-drive rate to 4.3 rate, % |   |   |   |   |   | 70.6089 |   |
| Fall available by removing all interference (back to before-drive rate), % |   |   |   |   |   | 38.1088 |   |
| Share of the reduction that is genuine |   |   |   |   |   | 0.5397 |   |
| Mill's monthly gain, \$ (Howell, 15 July) |   |   |   |   |   | 31000 |   |
| Part of it that comes from sub-limit pieces, \$ a month |   |   |   |   |   | 14268.8 |   |

**Sheet: Boards**

| Rev D boards: does C14/C15 mismatch matter? |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Report section 4 says it does not because C13 is ten times C14. That holds well above the 152 Hz corner. At 60 Hz, below the corner, C13 takes off only about 7%. |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Allocated | C13, nF | C14, nF | C15, nF | R11, kohm | R12, kohm | Conversion at 60 Hz, V/V | Common-mode at its site, mV rms | 60 Hz in the reading, 2x4, million psi | Worst board allowed, same site | Measured | Comment |
| 2601 | shop | 99.1 | 9.87 | 9.91 | 4.988 | 4.991 | 0.0001 |   |   |   |   | Shop board. Well matched, which is why the bench never showed the problem. The bench was also on one ground bar. |
| 2602 | Site 3 | 101.4 | 10.12 | 10.01 | 4.992 | 4.989 | 0.0002 | 3 | 0.0007 | 0.0118 |   | Good match and low common-mode: fine at Riddle |
| 2603 | Site 7 | 98.6 | 9.58 | 10.19 | 4.989 | 4.988 | 0.0011 | 46 | 0.0541 | 0.1816 | 0.0543 | Calculated from its own capacitor values against the 16 June capture. They agree, so the 0.054 is the board, not the rolls. |
| 2604 | Site 1 | in tol. | in tol. | in tol. | 4.99 | 4.989 |   | 38 |   | 0.15 |   | 2604 to 2614: in-circuit test shows in or out of tolerance only, and no common-mode test was done. Passing it does not show 4.7 is met. |
| 2605 | Site 2 | in tol. | in tol. | in tol. | 4.988 | 4.991 |   | 2.4 |   | 0.0095 |   |   |
| 2606 | Site 4 | in tol. | in tol. | in tol. | 4.992 | 4.99 |   | 2.1 |   | 0.0083 |   |   |
| 2607 | Site 5 | in tol. | in tol. | in tol. | 4.989 | 4.991 |   | 27 |   | 0.1066 |   |   |
| 2608 | Site 6 | in tol. | in tol. | in tol. | 4.992 | 4.989 |   | 61 |   | 0.2408 |   |   |
| 2609 | Site 8 | in tol. | in tol. | in tol. | 4.99 | 4.99 |   | 19 |   | 0.0477 |   |   |
| 2610 | Site 9 | in tol. | in tol. | in tol. | 4.989 | 4.99 |   | 1.8 |   | 0.0071 |   |   |
| 2611 | Site 10 | in tol. | in tol. | in tol. | 4.99 | 4.99 |   | 33 |   | 0.1303 |   |   |
| 2612 | Site 11 | in tol. | in tol. | in tol. | 4.987 | 4.989 |   | 12 |   | 0.0474 |   |   |
| 2613 | Site 12 | in tol. | in tol. | in tol. | 4.989 | 4.989 |   | 85 |   | 0.3356 |   |   |
| 2614 | spare | in tol. | in tol. | in tol. | 4.989 | 4.99 |   |   |   |   |   |   |
| Worst board allowed by the bill of materials, V/V |   |   |   |   |   |   | 0.0036 |   |   |   |   |   |
| Same for Rev C, V/V |   |   |   |   |   |   | 0.0002 |   |   |   |   |   |
| Times worse |   |   |   |   |   |   | 18.6485 |   |   |   |   |   |
| Share taken off at 60 Hz by having C13, % |   |   |   |   |   |   | 6.9944 |   |   |   |   |   |

**Sheet: Report\_check**

| Closeout report, issue 1, claim by claim |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Section | Report says | Report figure | Data says | Where | Verdict | Comment |
| 1, 5.2 | Site 3 downgrades fell, % (after) | 2.9 | 2.9409 | Downgrades | Figure right, meaning wrong | Before the drive it was 6.2%. A tester reading correctly should come back to 6.2, not go below it |
| 1, 5.3 | Site 7 downgrades fell, % (after) | 3 | 2.9073 | Downgrades | Figure right, meaning wrong | Before the drive it was 5.8% |
| 1 | 71% reduction at site 3 | 71 | 38.1088 | Downgrades | Overstated | Removing all the interference is worth 38%. The rest is sub-limit wood passing |
| 5.1 | Old cable, Rev C, 4 kHz | 0.235 | 0.2348 | Captures | Right |   |
| 5.1 | Kit, Rev C, 4 kHz | 0.035 | 0.0349 | Captures | Right |   |
| 5.1 | Kit, Rev D, 4 kHz | 0.0013 | 0.0013 | Captures | Right |   |
| Fig. 1 | 2 kHz run looks the same: kit, Rev C | 0.035 | 0.0712 | Captures | Wrong | Twice the 4 kHz figure. Matters at sites 2, 6 and 12 (2 kHz), 4 and 10 (2.5 kHz) |
| Fig. 1 | 8 kHz run looks the same: kit, Rev C | 0.035 | 0.0178 | Captures | Wrong | Half the 4 kHz figure. This is what lets Rev C pass at site 5 |
| 3 | 160 Hz line, cause not known | 160 | 160 | Captures | Explained | It is the drive carrier folded down by the 480-per-second sampling: 4,000 - 8 x 480. The 2 kHz run gives 80 and the site 7 runs 40 and 200, all as predicted |
| 4 | C14/C15 mismatch does not matter | 0 | 0.0541 | Boards | Wrong | 0.054 at site 7 from a 0.61 nF mismatch that is inside tolerance |
| 4 | Rev D corner, Hz | 152 | 151.88 | Inputs | Right |   |
| 4 | Rev D delay, in. of travel at 1,200 ft/min | 0.25 | 0.2515 | Inputs | Right | The board does not blur the profile. The firmware was not checked and does |
| 4 | Nulls at 60 Hz and every multiple of 15 Hz: 60 Hz left over at site 12, share | 0 | 0.1296 | FW\_speed | True at 1,200 ft/min only | 480 per second only holds at 1,200 ft/min |
| 5.2 | Low-point downgrades among the 60 pieces | 14 | 22 | Ref\_pieces | 14 is too few | Static bench puts 22 below the limit. Eight sub-limit pieces passed |
| 5.2 | Mean low-point error, fw 4.3 | 0.07 | 0.0685 | Ref\_pieces | Right, but it matters | On the 22 sub-limit pieces it averages +0.12 |
| 5.3 | 3.0 in. ripple at site 7 is roll run-out | 0.054 | 0.0542 | Captures | Size right, cause wrong | 60 Hz at both speeds. Real run-out is 0.004, once per 25.1 in. |
| 6, 4.3 | Interference met | 0.02 | 0.3488 | Sites | Not met at eight sites with Rev D | Figure shown is the worst site, kit + Rev D + fw 4.2 |
| 6, 4.4 | Average E: pieces in band (57 needed) | 57 | 59 | Ref\_pieces | Right |   |
| 6, 4.5 | Low-point accuracy: pieces in band (57 needed) | 57 | 35 | Ref\_pieces | Not met | The report quotes the mean. The clause is about each piece |
| 6, 4.6 | Full scale, V at 3.2 million psi, widest size | 2.6 | 6.5259 | Sites | Not met at sites 4, 8, 11 and 12 | Neither pilot runs anything wider than 2x6 |
| 6, 4.7 | Boards interchangeable: worst board at site 7, million psi | 0.02 | 0.1856 | Sites | Not met | The board test has no common-mode check |

**Sheet: Data\_bench**

| shop\_captures\_2026-05-19.csv, logger ADC counts, unaltered |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| reading | OLD-C\_2k | KIT-C\_2k | OLD-D\_2k | KIT-D\_2k | OLD-C\_4k | KIT-C\_4k | OLD-D\_4k | KIT-D\_4k | OLD-C\_8k | KIT-C\_8k | OLD-D\_8k | KIT-D\_8k |
| 1 | 2962 | 3092 | 7435 | 7494 | 3136 | 2954 | 7530 | 7486 | 3405 | 3045 | 7489 | 7475 |
| 2 | 2641 | 2970 | 7513 | 7508 | 3276 | 3025 | 7471 | 7489 | 2848 | 3012 | 7483 | 7472 |
| 3 | 2718 | 2901 | 7571 | 7487 | 2635 | 3060 | 7490 | 7491 | 2794 | 2987 | 7475 | 7505 |
| 4 | 3086 | 2936 | 7525 | 7479 | 3134 | 2957 | 7533 | 7468 | 3409 | 3045 | 7495 | 7489 |
| 5 | 3385 | 3049 | 7454 | 7466 | 3288 | 3027 | 7482 | 7497 | 2862 | 3019 | 7489 | 7478 |
| 6 | 3317 | 3128 | 7420 | 7470 | 2630 | 3058 | 7461 | 7485 | 2773 | 2995 | 7478 | 7486 |
| 7 | 2932 | 3093 | 7439 | 7482 | 3131 | 2956 | 7513 | 7477 | 3404 | 3039 | 7471 | 7498 |
| 8 | 2638 | 2981 | 7499 | 7506 | 3283 | 3025 | 7486 | 7492 | 2868 | 3012 | 7488 | 7474 |
| 9 | 2721 | 2895 | 7549 | 7506 | 2634 | 3057 | 7463 | 7487 | 2755 | 2992 | 7463 | 7485 |
| 10 | 3104 | 2937 | 7534 | 7494 | 3122 | 2965 | 7514 | 7484 | 3403 | 3045 | 7501 | 7493 |
| 11 | 3391 | 3059 | 7468 | 7466 | 3296 | 3032 | 7482 | 7506 | 2891 | 3026 | 7487 | 7490 |
| 12 | 3311 | 3131 | 7423 | 7463 | 2640 | 3062 | 7464 | 7491 | 2759 | 2988 | 7456 | 7472 |
| 13 | 2922 | 3094 | 7443 | 7492 | 3111 | 2955 | 7515 | 7481 | 3399 | 3030 | 7482 | 7498 |
| 14 | 2634 | 2969 | 7518 | 7524 | 3300 | 3032 | 7466 | 7487 | 2902 | 3024 | 7492 | 7482 |
| 15 | 2732 | 2901 | 7539 | 7490 | 2641 | 3055 | 7456 | 7461 | 2741 | 2988 | 7452 | 7474 |
| 16 | 3103 | 2944 | 7531 | 7467 | 3110 | 2961 | 7531 | 7478 | 3393 | 3044 | 7491 | 7498 |
| 17 | 3393 | 3063 | 7463 | 7466 | 3301 | 3013 | 7485 | 7489 | 2912 | 3019 | 7474 | 7500 |
| 18 | 3302 | 3131 | 7409 | 7475 | 2646 | 3059 | 7461 | 7479 | 2731 | 2989 | 7460 | 7482 |
| 19 | 2911 | 3086 | 7450 | 7490 | 3097 | 2961 | 7520 | 7500 | 3387 | 3041 | 7495 | 7495 |
| 20 | 2632 | 2971 | 7518 | 7503 | 3314 | 3023 | 7482 | 7514 | 2928 | 3023 | 7508 | 7498 |
| 21 | 2736 | 2891 | 7560 | 7504 | 2644 | 3062 | 7466 | 7480 | 2730 | 2989 | 7468 | 7474 |
| 22 | 3110 | 2943 | 7522 | 7465 | 3087 | 2958 | 7501 | 7472 | 3386 | 3032 | 7469 | 7482 |
| 23 | 3392 | 3065 | 7438 | 7452 | 3313 | 3026 | 7471 | 7505 | 2943 | 3018 | 7490 | 7463 |
| 24 | 3290 | 3129 | 7417 | 7456 | 2650 | 3056 | 7439 | 7482 | 2710 | 2985 | 7486 | 7495 |
| 25 | 2906 | 3090 | 7443 | 7505 | 3083 | 2960 | 7510 | 7478 | 3389 | 3043 | 7487 | 7487 |
| 26 | 2634 | 2952 | 7513 | 7501 | 3319 | 3021 | 7479 | 7508 | 2956 | 3017 | 7501 | 7488 |
| 27 | 2745 | 2910 | 7540 | 7507 | 2652 | 3059 | 7475 | 7502 | 2707 | 2995 | 7465 | 7495 |
| 28 | 3134 | 2950 | 7524 | 7479 | 3068 | 2968 | 7510 | 7465 | 3379 | 3035 | 7472 | 7480 |
| 29 | 3405 | 3066 | 7448 | 7450 | 3327 | 3014 | 7473 | 7486 | 2967 | 3014 | 7517 | 7490 |
| 30 | 3281 | 3137 | 7404 | 7444 | 2653 | 3062 | 7461 | 7489 | 2699 | 2986 | 7476 | 7485 |
| 31 | 2894 | 3077 | 7453 | 7487 | 3066 | 2962 | 7502 | 7470 | 3376 | 3030 | 7468 | 7475 |
| 32 | 2634 | 2957 | 7520 | 7497 | 3342 | 3023 | 7492 | 7482 | 2985 | 3025 | 7510 | 7487 |
| 33 | 2754 | 2900 | 7544 | 7493 | 2648 | 3058 | 7456 | 7496 | 2692 | 2989 | 7471 | 7478 |
| 34 | 3140 | 2955 | 7524 | 7495 | 3058 | 2960 | 7524 | 7483 | 3369 | 3032 | 7494 | 7505 |
| 35 | 3398 | 3069 | 7449 | 7469 | 3332 | 3019 | 7487 | 7514 | 2997 | 3025 | 7496 | 7486 |
| 36 | 3279 | 3134 | 7418 | 7483 | 2664 | 3061 | 7429 | 7492 | 2681 | 2988 | 7479 | 7496 |
| 37 | 2892 | 3077 | 7478 | 7502 | 3052 | 2964 | 7525 | 7472 | 3360 | 3040 | 7478 | 7474 |
| 38 | 2621 | 2960 | 7517 | 7500 | 3335 | 3015 | 7479 | 7487 | 3007 | 3021 | 7497 | 7476 |
| 39 | 2763 | 2890 | 7569 | 7499 | 2655 | 3062 | 7455 | 7474 | 2670 | 2994 | 7458 | 7480 |
| 40 | 3147 | 2944 | 7540 | 7470 | 3039 | 2963 | 7497 | 7484 | 3354 | 3040 | 7490 | 7479 |
| 41 | 3400 | 3072 | 7467 | 7448 | 3343 | 3010 | 7507 | 7490 | 3030 | 3027 | 7495 | 7488 |
| 42 | 3261 | 3133 | 7418 | 7461 | 2668 | 3055 | 7462 | 7499 | 2667 | 2990 | 7470 | 7486 |
| 43 | 2877 | 3084 | 7456 | 7498 | 3038 | 2968 | 7520 | 7490 | 3349 | 3033 | 7479 | 7500 |
| 44 | 2628 | 2957 | 7523 | 7509 | 3344 | 3021 | 7482 | 7495 | 3035 | 3027 | 7513 | 7488 |
| 45 | 2767 | 2900 | 7542 | 7511 | 2668 | 3065 | 7455 | 7478 | 2668 | 2993 | 7473 | 7482 |
| 46 | 3153 | 2953 | 7529 | 7473 | 3028 | 2967 | 7507 | 7487 | 3343 | 3027 | 7471 | 7488 |
| 47 | 3398 | 3073 | 7450 | 7445 | 3349 | 3017 | 7497 | 7484 | 3050 | 3026 | 7492 | 7491 |
| 48 | 3261 | 3131 | 7421 | 7483 | 2671 | 3057 | 7462 | 7472 | 2655 | 2983 | 7472 | 7493 |
| 49 | 2868 | 3068 | 7442 | 7492 | 3025 | 2957 | 7531 | 7490 | 3336 | 3031 | 7485 | 7479 |
| 50 | 2628 | 2948 | 7523 | 7514 | 3356 | 3012 | 7500 | 7484 | 3058 | 3031 | 7492 | 7478 |
| 51 | 2780 | 2901 | 7562 | 7487 | 2679 | 3071 | 7449 | 7473 | 2654 | 2991 | 7467 | 7488 |
| 52 | 3172 | 2958 | 7535 | 7482 | 3017 | 2970 | 7525 | 7480 | 3325 | 3031 | 7481 | 7493 |
| 53 | 3413 | 3081 | 7438 | 7465 | 3363 | 3021 | 7493 | 7475 | 3079 | 3031 | 7508 | 7490 |
| 54 | 3249 | 3135 | 7410 | 7484 | 2680 | 3074 | 7455 | 7471 | 2645 | 2997 | 7483 | 7478 |
| 55 | 2856 | 3062 | 7453 | 7471 | 3000 | 2972 | 7527 | 7481 | 3314 | 3026 | 7482 | 7475 |
| 56 | 2620 | 2946 | 7517 | 7515 | 3362 | 3006 | 7501 | 7492 | 3092 | 3038 | 7504 | 7481 |
| 57 | 2786 | 2896 | 7570 | 7485 | 2684 | 3070 | 7450 | 7475 | 2635 | 2984 | 7464 | 7497 |
| 58 | 3180 | 2963 | 7521 | 7484 | 2997 | 2965 | 7521 | 7502 | 3304 | 3027 | 7494 | 7491 |

… (1,990 more rows in the original file)

… (4 more sheets in the original file: Data\_pilot2, Data\_log\_pass2, Calc\_avg32, Data\_weekly)
