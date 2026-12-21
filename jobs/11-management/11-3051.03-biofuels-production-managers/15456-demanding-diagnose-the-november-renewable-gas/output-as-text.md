# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_November\_RNG.docx

[Open the file](output/Memo_November_RNG.docx) · Word document, 165 KB

**Memorandum**

**To:** Bernice Ford, Deputy Director, Wastewater and Renewable Fuels  
**From:** Deepa Vega, Biofuels Production Manager, Tidelands  
**Date:** December 3, 2026  
**Subject:** November RNG: the cause, the fix, and the December nomination

**Give Harborline 27,000 MMBtu.** I expect December to deliver about 27,750. That clears the 26,500 contract minimum by about 1,250, a little over one day of production. If Digester 2 (D2) fails outright, we land near 24,700 and miss it.

November came in 14,674 MMBtu below September. It was not Digester 3 (D3), and the logs do not show worn-out membranes. It was one chain of events:

- On October 9 a replacement gas meter on D3 went in on the wrong scale. D3 only looked a quarter down.

- On October 14 we moved all the FOG to D2 to rest D3. D2 has been foaming and souring since.

- The foam plugs the demister pad in FS-201, ahead of the H2S vessels, and the blower then pulls a vacuum.

- Air then leaks in at V-202A. Its manway was closed on October 20 without the new gasket. Nitrogen in that air drops the heating value below 990, and Harborline shuts us in.

**I need three things from you:** your signature on the standing order, your agreement to divert a little over half the FOG loads this month (section 4), and the nomination sent before **noon Tuesday, December 8**. It is our only revision, and after that it is final.

#### 1. What each cause cost, November against September

| **Cause**                                                                                                           | **MMBtu**  | **Share** | **How it is counted**                                        |
|---------------------------------------------------------------------------------------------------------------------|------------|-----------|--------------------------------------------------------------|
| Air leak at V-202A with the pad plugged: 19 heating-value shut-ins, and holding back to about 1,080 scfm after each | 8,898      | 61%       | Gas flared that September did not flare                      |
| Less digester gas after all the FOG went to D2                                                                      | 4,254      | 29%       | Methane raised, all digesters. D1 and D4 are about 150 of it |
| Feed pressure raised from 185 to 212 psig to chase heating value                                                    | 988        | 7%        | Methane recovery fell from 97.2 to 93.3 % for the month      |
| Boiler burning more digester gas                                                                                    | 447        | 3%        | Cause not in the records. Colder weather is likely           |
| Planned compressor outage 2 hours longer, and rounding                                                              | 87         | 1%        | 12 h on November 5 against 10 h on September 16              |
| **Total**                                                                                                           | **14,674** | **100%**  | **38,695 less 24,021, Harborline statements**                |

The first three are 14,140 MMBtu, and all three trace back to the D3 meter and the missing gasket. The first needs both: a plugged pad with a sound gasket lets in no air, and a bad gasket with a clean pad does no harm to the gas. Shares round to more than 100.

#### 2. How I know

**D3 was a meter error (left chart below).** The new transmitter is set for 0 to 1,000 scfm (certificate IC-26-1009). The DCS still reads it as 0 to 750, so it shows 75 percent of the true flow. From October 10 to 13 the gas leaving the header did not drop, but the digester meters added up 131 scfm short. That is exactly the gap this error makes at a reading of 393. True flow was 524. The lab saw no change in D3 either. D3 did fall after October 14, to 255 scfm true, because we took its FOG away. That is what D1 and D4 make on sludge alone. D3 is healthy. Brandon read the number correctly. The number was wrong.

**D2 is overfed and souring.** It carries 0.18 lb of volatile solids per cubic foot per day against a design maximum month of 0.16. Since mid-October its acid-to-alkalinity ratio has gone from 0.05 to 0.40, pH from 7.2 to 6.90, and methane in its gas from 64 to 58.5 percent. Its gas peaked at 794 scfm on October 31 and was 578 on November 30. **This is the most urgent item.** The daily report shows it as normal because it only flags pH under 6.6.

(picture)

**The air enters at V-202A (right chart).** In the November 10 gas bags, nitrogen went from 0.32 percent ahead of V-202A to 1.17 percent after it, and did not change again up to the membranes. In 800-odd open hours since the manway was closed, nitrogen has been normal whenever blower suction was above zero. All 54 hours under 990 came with suction negative. The soap test on November 8 found no bubbles because the vessel was under vacuum, so air was going in, not gas coming out. The H2S chirps on that pad fit the same leak when the pressure is positive. The work order shows the 24-inch gasket requested, none issued, due December 4.

**Permeon’s readings are right, but their conclusion is not supported.** At 185 psig the skid recovered 97.2 percent of the methane in September and 97.1 percent in November, with product CO2 at 1.1 percent both times. That still meets the guarantee. The two low days in their table are the two days we ran at 212 psig. Heating value failed again at 986 in the hour after their conditioning finished on November 12. It came back once the night shift washed the demister pad. It came back again on November 21 after a pad wash with no Permeon visit. Their advice to stay above 210 psig costs about 7 points of recovery. The logs cannot say how much life the elements have left, and I am not commenting on the quote.

**Also abnormal: Digester 4 is going cold.** It has dropped from 98 to 95.8 F with the hot water valve on HX-304 wide open. On trend it reaches 95 F, the Class B temperature, about December 7. The exchanger is fouled or short of hot water. D4 therefore cannot take extra sludge. Dipping under 95 F does not by itself fail Class B, since D4 holds sludge about 28 days, but compliance staff should confirm before any is hauled.

#### 3. What we do, in order

| **When**                   | **Action**                                                                                                                                                                                 | **Who**   |
|----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| Thu Dec 3                  | Give FOG haulers the 24-hour notice. Friday loads that miss it are taken only while T-110 has room.                                                                                        | Virginia  |
| Fri Dec 4, 06:00           | Valve out V-202A and run on V-202B alone, as we did on October 20. This stops the air without waiting for the gasket. Then wash the FS-201 pad on its bypass.                              | Day shift |
| Fri Dec 4                  | Stop all FOG to D2. Start D3 at 15,000 gal/day and step to 29,000 by December 10. Move sludge off D2 and D4 to D1.                                                                         | Day shift |
| Fri Dec 4                  | Put support gas back on the thermal oxidizer, then lower feed pressure to 185 psig and run all the gas. The oxidizer has been living on methane we were wasting.                           | Day shift |
| Fri Dec 4                  | Change the FT-303 range on the DCS to 0 to 1,000 scfm. Then correct D3 gas in the October and November reports.                                                                            | Lucas     |
| Gasket arrival (due Dec 4) | Fit the gasket under permit, with the media kept wet because it can self-heat in air. Soap test at positive pressure before V-202A goes back in. If the gasket is late, we stay on V-202B. | Mechanics |
| By Mon Dec 7               | Open and clean HX-304. D4 sludge feed stays off while it is out, up to 12 hours.                                                                                                           | Mechanics |
| Daily from Dec 4           | Acids and alkalinity on D2 and D3. Weekend lab cover has to be arranged.                                                                                                                   | Rosa      |
| **Can wait**               | Membranes. C-230B bearing (0.21 in/s, limit 0.30, recheck due December 24). Boiler tuning check, this month. FOG back to D2, not before January.                                           |           |

If you release the order tonight, I would start the V-202A and pad work then. Each day it runs sooner is worth about 300 MMBtu. The forecast does not count on it.

#### 4. Why some FOG trucks have to be turned away

You asked me to show this. FOG piping reaches only D2 and D3, and about 58,000 gal/day arrives.

| **Option**                                | **D2 load** | **D3 load** | **Result**                                              |
|-------------------------------------------|-------------|-------------|---------------------------------------------------------|
| Leave it all on D2                        | 0.18        | 0.09        | Over the 0.16 maximum. This is what soured D2           |
| Move it all to D3                         | 0.08        | 0.18        | Same overload in our one healthy FOG tank               |
| Split it half and half again              | 0.14        | 0.14        | Right for two healthy tanks. D2 is not one              |
| **29,000 gal/day to D3, divert the rest** | **0.08**    | **0.14**    | **D3 at the load it ran all September without trouble** |
| Take no FOG                               | 0.08        | 0.09        | December drops to about 21,900 and misses the minimum   |

Loads are in lb of volatile solids per cubic foot per day. I cannot make room in D3 by moving its sludge: D1 is at its 0.12 design average once it helps D2 and D4, D4 is cold, and D5 is empty. We keep about 160 loads from December 4 to 31 and divert about 190, roughly 7 a day. There is no penalty to us, and Miramar Mesa takes up to 60,000 gal/day. The records do not show what tipping fees we give up.

#### 5. December

| **Case**        | **MMBtu**  | **Against 26,500** | **What it assumes**                                                            |
|-----------------|------------|--------------------|--------------------------------------------------------------------------------|
| Low             | 24,700     | 1,800 short        | D2 makes half its normal sludge gas, D3 is slow to take FOG, 5 % of hours lost |
| **Expected**    | **27,750** | **1,250 over**     | **December 1 to 3 at 597 a day, then 880 to 950 a day. 3 % of hours lost**     |
| High            | 29,500     | 3,000 over         | D2 recovers quickly, no hours lost                                             |
| No changes made | 18,500     | 8,000 short        | Late-November rate all month                                                   |

**Why 27,000.** The 10 percent tolerance around it runs from 24,300 to 29,700 and covers all three cases. I set it below my expected figure because more can go wrong than right. The 38,000 now on file would need at least 34,200, which we cannot reach.

**Why the minimum matters.** November was already under it. A second month under lets Harborline cut our reserved capacity for good, to the average of the two months, on 30 days notice. The November 5 outage gives us no relief.

**Two checks.** On Monday night I will compare December 5 to 7 with the forecast of about 885 a day. Below 750, the fix has not worked, and we should talk before you send the number. By midnight December 14 we need 10,400 delivered for the month. If we are behind and D3 is steady, I would ask you to let D3 go to 36,000 gal/day of FOG. That adds about 60 MMBtu a day, so it helps at the margin but would not rescue the low case.

#### 6. What I am less sure of

- **The gasket.** The samples put the leak at V-202A, and the manway is the only thing we opened. Nobody has seen the joint yet. Friday tests it: with V-202A out, nitrogen should stay near 0.5 percent.

- **How fast D2 recovers.** It still makes over twice the methane its sludge needs, so it should work off the acids. I expect pH near 6.8 before it turns.

- **D3 taking FOG again.** It has had none for seven weeks. That is why we step up over six days.

- **T-110 on Friday.** I used 130,000 gal. Read the gauge first; the plan works from about 60,000 up.

## RNG\_Nov2026\_Loss\_and\_Dec\_Forecast.xlsx

[Open the file](output/RNG_Nov2026_Loss_and_Dec_Forecast.xlsx) · Excel workbook, 863 KB

**Sheet: Start\_Here**

| November RNG shortfall and December forecast: workbook guide |   |
|---|---|
| Tidelands Renewable Fuels Unit. Supports the memo and standing order of December 3, 2026. |   |
| Sheet | What it holds |
| Dec\_Inputs | START HERE to change December. Four cases side by side, with results and the nomination test under them. |
| Feed\_Plan | Sludge, FOG and loads by day, as in the standing order, with digester loading. |
| Dec\_Base / Low / High / NoFOG | Day-by-day forecast for each case. |
| Loss\_Bridge | The MMBtu lost to each cause, November against September, tied to the Harborline statements. |
| D3\_Meter | The scale error on FT-303 and the gas balance that proves it. |
| Air\_Leak | Product nitrogen against blower suction, bag samples, pad washes. |
| Membranes | Recovery at each feed pressure, and the Permeon table rechecked. |
| Digesters | VFA/alkalinity, loading, D4 temperature trend. |
| FOG\_Options | Loading on D2 and D3 for each way of handling FOG. |
| T110\_Plan | Tank level and loads accepted or diverted. |
| Harborline | Statements and contract tests. |
| Daily, Hourly | Data. Hourly holds the historian export and the working columns. |
| Headline numbers |   |
| November less September, MMBtu | -14673.7 |
| Lost to air leak and fouled pad | 8898.41 |
| Lost to less digester gas | 4253.69 |
| Lost to feed pressure | 987.632 |
| Lost to boiler | 446.725 |
| December base case | 27753.6 |
| December low / high | 24,693 / 29,482 |
| Nomination | 27000 |
| Checks |   |
| Historian against statements, largest day difference, MMBtu | 4.0189 |
| Gas out less corrected digester gas, quarter average, scfm | 0.6848 |
| Bridge total less statement difference | 0 |
| T-110 plan inside limits all month? | Yes |
| Feed plan total less November sludge, gal/day | -883 |
| Notes |   |
| Yellow cells with blue type are inputs. Other cells are formulas or source data. Green cells are results. |   |
| D3 gas in the daily report and shift log from October 9 on is too low. Multiply by 1.333 until the DCS range is corrected. |   |
| Hours with no analyzer reading (valve closed) use the last good header methane. |   |
| Records through November 30. Nothing from December 1 or later was available. |   |

**Sheet: Dec\_Inputs**

| December assumptions: change the yellow cells |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue on yellow = change me. Everything on the Dec\_ sheets, FOG\_Options and T110\_Plan follows. |   |   |   |   |   |
| Assumption | Base | Low | High | No FOG | Where it comes from |
| Delivered a day, December 1 to 3, MMBtu | 597.2 | 597.2 | 597.2 | 597.2 | Average of Nov 28, 29, 30 statements, per your instruction |
| Hours on December 4 still at the old rate | 12 | 18 | 9 | 12 | Order starts 06:00. Six hours allowed to valve out V-202A, wash the pad and drop pressure. |
| Sludge gas, scfm per 1,000 gal/day | 1.9792 | 1.9792 | 1.9792 | 1.9792 | September, Digester 1, sludge only |
| FOG gas, scfm per 1,000 gal/day | 9.1212 | 9.1212 | 9.1212 | 9.1212 | September, D2 and D3 gas less the sludge share |
| Methane in sludge gas | 0.61 | 0.61 | 0.61 | 0.61 | Lab, D1 and D4, 60.7 to 61.3 % all quarter |
| Methane in FOG gas | 0.67 | 0.67 | 0.67 | 0.67 | Back-calculated from D2 and D3 at 64.1 % in September |
| Gas already in D2 above sludge rate: methane | 0.565 | 0.565 | 0.565 | 0.565 | Back-calculated from D2 at 58.5 % on Nov 24 |
| D1 gas yield against September | 0.96 | 0.93 | 1 | 0.96 | Detention falls from 28 to 21 days. Judgment. |
| D2 sludge gas yield against September | 0.85 | 0.5 | 0.95 | 0.85 | D2 is sour. Low case is D2 failing. Judgment. |
| D3 FOG gas yield against September | 1 | 0.9 | 1 | 1 | D3 has had no FOG since October 14. Judgment. |
| Days for gas to follow a feed change (time constant) | 2 | 3 | 1.8 | 2 | Fit to D3 falling and D2 rising after October 14: 1.8 and 1.5 days |
| Boiler gas on December 4, scfm | 120 | 122 | 120 | 120 | 118 scfm Nov 28 to 30, rising 0.5 a day |
| Boiler gas increase per day, scfm | 0.5 | 0.6 | 0.3 | 0.5 | November trend 0.48 a day |
| Methane recovery at 185 psig | 0.9713 | 0.9713 | 0.9713 | 0.9713 | Measured in November at 185 psig |
| Share of skid gas that gets delivered | 0.97 | 0.95 | 1 | 0.97 | September was 100 % outside the planned outage. Base allows about 20 hours lost, low about 33. |
| FOG to D3, share of Feed\_Plan | 1 | 1 | 1 | 0 | Zero shows what refusing every load would do |
| D1, D2, D3, D4 true gas at end of November: D1 | 254.819 | 254.819 | 254.819 | 254.819 | Average Nov 28 to 30 |
| D2 | 582.264 | 582.264 | 582.264 | 582.264 |   |
| D3 (corrected) | 255.37 | 255.37 | 255.37 | 255.37 |   |
| D4 | 254.347 | 254.347 | 254.347 | 254.347 |   |
| Result |   |   |   |   |   |
|   | Base | Low | High | No FOG |   |
| December deliveries, MMBtu | 27753.6 | 24692.8 | 29482.2 | 21922 |   |
| Revised nomination, MMBtu | 27000 |   |   |   | Type the number you intend to give Harborline |
| Over or under the 26,500 minimum | 1253.58 | -1807.16 | 2982.17 | -4578.03 |   |
| Inside the 10 percent band of the nomination? | Yes | Yes | Yes | No |   |
| If nothing changes (late-November rate all month) | 18513.2 |   |   |   |   |
| Constant |   |   |   |   |   |
| Pure methane, Btu/scf HHV dry | 1012.3 |   |   |   | RFU-DB-02 section 3 |

**Sheet: Feed\_Plan**

| December feed plan by day |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gallons a day and FOG loads, as in the standing order. Yellow cells can be changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loading in lb VS/cu ft/day. Design 0.12 average, 0.16 maximum month. Sludge total has to match what the plant sends, about 516,000 gal/day. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dec 1 to 3 shown for reference at November averages. To change a later day, type over the cell; the days after it follow. D3 moves up a step only if its last VFA/alkalinity is 0.10 or less and pH is 7.0 or higher. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | D1 sludge | D2 sludge | D3 sludge | D4 sludge | Sludge total | FOG to D2 | FOG to D3 | FOG loads to accept | D1 loading | D2 loading | D3 loading | D4 loading |
| 2026-12-01 | Tue | 128890 | 129387 | 129323 | 128283 | 515883 | 58553 | 0 | as received | 0.0893 | 0.1824 | 0.0896 | 0.0889 |
| 2026-12-02 | Wed | 128890 | 129387 | 129323 | 128283 | 515883 | 58553 | 0 | as received | 0.0893 | 0.1824 | 0.0896 | 0.0889 |
| 2026-12-03 | Thu | 128890 | 129387 | 129323 | 128283 | 515883 | 58553 | 0 | as received | 0.0893 | 0.1824 | 0.0896 | 0.0889 |
| 2026-12-04 | Fri | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 15000 | 5 | 0.1178 | 0.0797 | 0.1138 | 0.0693 |
| 2026-12-05 | Sat | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 15000 | 2 | 0.1178 | 0.0797 | 0.1138 | 0.0693 |
| 2026-12-06 | Sun | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 15000 | 2 | 0.1178 | 0.0797 | 0.1138 | 0.0693 |
| 2026-12-07 | Mon | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 22000 | 5 | 0.1178 | 0.0797 | 0.1249 | 0.0693 |
| 2026-12-08 | Tue | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 22000 | 5 | 0.1178 | 0.0797 | 0.1249 | 0.0693 |
| 2026-12-09 | Wed | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 22000 | 5 | 0.1178 | 0.0797 | 0.1249 | 0.0693 |
| 2026-12-10 | Thu | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-11 | Fri | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-12 | Sat | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 4 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-13 | Sun | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 4 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-14 | Mon | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-15 | Tue | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-16 | Wed | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-17 | Thu | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-18 | Fri | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-19 | Sat | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 4 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-20 | Sun | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 4 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-21 | Mon | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-22 | Tue | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-23 | Wed | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-24 | Thu | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-25 | Fri | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-26 | Sat | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 4 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-27 | Sun | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 4 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-28 | Mon | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-29 | Tue | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-30 | Wed | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |
| 2026-12-31 | Thu | 170000 | 115000 | 130000 | 100000 | 515000 | 0 | 29000 | 7 | 0.1178 | 0.0797 | 0.136 | 0.0693 |

**Sheet: Dec\_Base**

| December daily forecast: base case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Formulas only. Change Dec\_Inputs or Feed\_Plan instead. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gas moves toward (feed x yield) with the time constant in Dec\_Inputs. Delivered = (gas - boiler) x methane x recovery x share delivered. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | D1 gas | D2 sludge gas | D2 leftover FOG gas | D3 sludge gas | D3 FOG gas | D4 gas | Total gas, scfm | Methane, scfm | Methane, % | Boiler, scfm | Skid inlet, scfm | D2 total | D3 total | D3 FOG fed, gal | Share delivered |
| 2026-12-01 | 254.819 | 256.088 | 326.176 | 255.37 | 0 | 254.347 | 1346.8 | 806.871 | 0.5991 | 118 | 1228.8 | 582.264 | 255.37 | 0 | n/a |
| 2026-12-02 | 254.819 | 256.088 | 326.176 | 255.37 | 0 | 254.347 | 1346.8 | 806.871 | 0.5991 | 118 | 1228.8 | 582.264 | 255.37 | 0 | n/a |
| 2026-12-03 | 254.819 | 256.088 | 326.176 | 255.37 | 0 | 254.347 | 1346.8 | 806.871 | 0.5991 | 118 | 1228.8 | 582.264 | 255.37 | 0 | n/a |
| 2026-12-04 | 281.651 | 231.45 | 197.836 | 256.13 | 53.8338 | 232.147 | 1253.05 | 758.686 | 0.6055 | 120 | 1133.05 | 429.286 | 309.964 | 15000 | 0.97 |
| 2026-12-05 | 297.926 | 216.506 | 119.993 | 256.591 | 86.4856 | 218.681 | 1196.18 | 729.461 | 0.6098 | 120.5 | 1075.68 | 336.5 | 343.077 | 15000 | 0.97 |
| 2026-12-06 | 307.796 | 207.443 | 72.7796 | 256.871 | 106.29 | 210.514 | 1161.69 | 711.735 | 0.6127 | 121 | 1040.69 | 280.222 | 363.161 | 15000 | 0.97 |
| 2026-12-07 | 313.783 | 201.945 | 44.1431 | 257.04 | 143.424 | 205.56 | 1165.9 | 717.816 | 0.6157 | 121.5 | 1044.4 | 246.088 | 400.464 | 22000 | 0.97 |
| 2026-12-08 | 317.415 | 198.611 | 26.7741 | 257.143 | 165.947 | 202.556 | 1168.45 | 721.504 | 0.6175 | 122 | 1046.45 | 225.385 | 423.09 | 22000 | 0.97 |
| 2026-12-09 | 319.617 | 196.589 | 16.2393 | 257.205 | 179.608 | 200.733 | 1169.99 | 723.741 | 0.6186 | 122.5 | 1047.49 | 212.828 | 436.814 | 22000 | 0.97 |
| 2026-12-10 | 320.953 | 195.362 | 9.8497 | 257.243 | 213.017 | 199.628 | 1196.05 | 741.93 | 0.6203 | 123 | 1073.05 | 205.212 | 470.26 | 29000 | 0.97 |
| 2026-12-11 | 321.763 | 194.618 | 5.9741 | 257.266 | 233.28 | 198.958 | 1211.86 | 752.962 | 0.6213 | 123.5 | 1088.36 | 200.592 | 490.546 | 29000 | 0.97 |
| 2026-12-12 | 322.255 | 194.167 | 3.6235 | 257.28 | 245.57 | 198.551 | 1221.45 | 759.653 | 0.6219 | 124 | 1097.45 | 197.79 | 502.85 | 29000 | 0.97 |
| 2026-12-13 | 322.553 | 193.893 | 2.1978 | 257.288 | 253.024 | 198.304 | 1227.26 | 763.712 | 0.6223 | 124.5 | 1102.76 | 196.091 | 510.313 | 29000 | 0.97 |
| 2026-12-14 | 322.734 | 193.727 | 1.333 | 257.294 | 257.546 | 198.155 | 1230.79 | 766.173 | 0.6225 | 125 | 1105.79 | 195.06 | 514.839 | 29000 | 0.97 |
| 2026-12-15 | 322.843 | 193.626 | 0.8085 | 257.297 | 260.288 | 198.064 | 1232.93 | 767.666 | 0.6226 | 125.5 | 1107.43 | 194.435 | 517.585 | 29000 | 0.97 |
| 2026-12-16 | 322.91 | 193.565 | 0.4904 | 257.299 | 261.951 | 198.009 | 1234.22 | 768.572 | 0.6227 | 126 | 1108.22 | 194.055 | 519.25 | 29000 | 0.97 |
| 2026-12-17 | 322.95 | 193.528 | 0.2974 | 257.3 | 262.96 | 197.976 | 1235.01 | 769.121 | 0.6228 | 126.5 | 1108.51 | 193.826 | 520.26 | 29000 | 0.97 |
| 2026-12-18 | 322.975 | 193.506 | 0.1804 | 257.3 | 263.572 | 197.955 | 1235.49 | 769.454 | 0.6228 | 127 | 1108.49 | 193.686 | 520.872 | 29000 | 0.97 |
| 2026-12-19 | 322.989 | 193.492 | 0.1094 | 257.301 | 263.943 | 197.943 | 1235.78 | 769.656 | 0.6228 | 127.5 | 1108.28 | 193.601 | 521.244 | 29000 | 0.97 |
| 2026-12-20 | 322.998 | 193.484 | 0.0664 | 257.301 | 264.168 | 197.936 | 1235.95 | 769.779 | 0.6228 | 128 | 1107.95 | 193.55 | 521.469 | 29000 | 0.97 |
| 2026-12-21 | 323.004 | 193.479 | 0.0403 | 257.301 | 264.305 | 197.931 | 1236.06 | 769.853 | 0.6228 | 128.5 | 1107.56 | 193.519 | 521.606 | 29000 | 0.97 |
| 2026-12-22 | 323.007 | 193.476 | 0.0244 | 257.301 | 264.387 | 197.928 | 1236.12 | 769.898 | 0.6228 | 129 | 1107.12 | 193.5 | 521.689 | 29000 | 0.97 |
| 2026-12-23 | 323.009 | 193.474 | 0.0148 | 257.301 | 264.438 | 197.927 | 1236.16 | 769.926 | 0.6228 | 129.5 | 1106.66 | 193.489 | 521.739 | 29000 | 0.97 |
| 2026-12-24 | 323.01 | 193.473 | 0.009 | 257.301 | 264.468 | 197.926 | 1236.19 | 769.942 | 0.6228 | 130 | 1106.19 | 193.482 | 521.77 | 29000 | 0.97 |
| 2026-12-25 | 323.011 | 193.472 | 0.0054 | 257.301 | 264.487 | 197.925 | 1236.2 | 769.952 | 0.6228 | 130.5 | 1105.7 | 193.477 | 521.788 | 29000 | 0.97 |
| 2026-12-26 | 323.012 | 193.472 | 0.0033 | 257.301 | 264.498 | 197.925 | 1236.21 | 769.958 | 0.6228 | 131 | 1105.21 | 193.475 | 521.799 | 29000 | 0.97 |
| 2026-12-27 | 323.012 | 193.471 | 0.002 | 257.301 | 264.505 | 197.925 | 1236.22 | 769.962 | 0.6228 | 131.5 | 1104.72 | 193.473 | 521.806 | 29000 | 0.97 |
| 2026-12-28 | 323.012 | 193.471 | 0.0012 | 257.301 | 264.509 | 197.924 | 1236.22 | 769.964 | 0.6228 | 132 | 1104.22 | 193.472 | 521.81 | 29000 | 0.97 |
| 2026-12-29 | 323.012 | 193.471 | 0.0007 | 257.301 | 264.511 | 197.924 | 1236.22 | 769.966 | 0.6228 | 132.5 | 1103.72 | 193.472 | 521.813 | 29000 | 0.97 |
| 2026-12-30 | 323.012 | 193.471 | 0.0004 | 257.301 | 264.513 | 197.924 | 1236.22 | 769.966 | 0.6228 | 133 | 1103.22 | 193.471 | 521.814 | 29000 | 0.97 |
| 2026-12-31 | 323.012 | 193.471 | 0.0003 | 257.301 | 264.514 | 197.924 | 1236.22 | 769.967 | 0.6228 | 133.5 | 1102.72 | 193.471 | 521.815 | 29000 | 0.97 |
| December |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Over or under 26,500 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Dec\_Low**

| December daily forecast: low case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Formulas only. Change Dec\_Inputs or Feed\_Plan instead. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gas moves toward (feed x yield) with the time constant in Dec\_Inputs. Delivered = (gas - boiler) x methane x recovery x share delivered. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | D1 gas | D2 sludge gas | D2 leftover FOG gas | D3 sludge gas | D3 FOG gas | D4 gas | Total gas, scfm | Methane, scfm | Methane, % | Boiler, scfm | Skid inlet, scfm | D2 total | D3 total | D3 FOG fed, gal | Share delivered |
| 2026-12-01 | 254.819 | 256.088 | 326.176 | 255.37 | 0 | 254.347 | 1346.8 | 806.871 | 0.5991 | 118 | 1228.8 | 582.264 | 255.37 | 0 | n/a |
| 2026-12-02 | 254.819 | 256.088 | 326.176 | 255.37 | 0 | 254.347 | 1346.8 | 806.871 | 0.5991 | 118 | 1228.8 | 582.264 | 255.37 | 0 | n/a |
| 2026-12-03 | 254.819 | 256.088 | 326.176 | 255.37 | 0 | 254.347 | 1346.8 | 806.871 | 0.5991 | 118 | 1228.8 | 582.264 | 255.37 | 0 | n/a |
| 2026-12-04 | 271.289 | 215.756 | 233.715 | 255.918 | 34.9053 | 238.353 | 1249.94 | 754.038 | 0.6033 | 122 | 1127.94 | 449.471 | 290.823 | 15000 | 0.95 |
| 2026-12-05 | 283.089 | 186.856 | 167.464 | 256.31 | 59.9161 | 226.893 | 1180.53 | 716.182 | 0.6067 | 122.6 | 1057.93 | 354.32 | 316.226 | 15000 | 0.95 |
| 2026-12-06 | 291.545 | 166.149 | 119.993 | 256.591 | 77.837 | 218.681 | 1130.8 | 689.056 | 0.6094 | 123.2 | 1007.6 | 286.142 | 334.428 | 15000 | 0.95 |
| 2026-12-07 | 297.603 | 151.311 | 85.979 | 256.792 | 106.967 | 212.797 | 1111.45 | 680.534 | 0.6123 | 123.8 | 987.651 | 237.291 | 363.76 | 22000 | 0.95 |
| 2026-12-08 | 301.945 | 140.68 | 61.6066 | 256.937 | 127.84 | 208.581 | 1097.59 | 674.427 | 0.6145 | 124.4 | 973.189 | 202.287 | 384.776 | 22000 | 0.95 |
| 2026-12-09 | 305.055 | 133.062 | 44.1431 | 257.04 | 142.796 | 205.56 | 1087.66 | 670.052 | 0.6161 | 125 | 962.657 | 177.205 | 399.836 | 22000 | 0.95 |
| 2026-12-10 | 307.284 | 127.604 | 31.6299 | 257.114 | 169.801 | 203.396 | 1096.83 | 677.83 | 0.618 | 125.6 | 971.229 | 159.234 | 426.915 | 29000 | 0.95 |
| 2026-12-11 | 308.881 | 123.693 | 22.6638 | 257.167 | 189.151 | 201.845 | 1103.4 | 683.404 | 0.6194 | 126.2 | 977.201 | 146.357 | 446.319 | 29000 | 0.95 |
| 2026-12-12 | 310.026 | 120.89 | 16.2393 | 257.205 | 203.017 | 200.733 | 1108.11 | 687.398 | 0.6203 | 126.8 | 981.31 | 137.13 | 460.222 | 29000 | 0.95 |
| 2026-12-13 | 310.846 | 118.882 | 11.636 | 257.233 | 212.951 | 199.937 | 1111.48 | 690.259 | 0.621 | 127.4 | 984.085 | 130.518 | 470.184 | 29000 | 0.95 |
| 2026-12-14 | 311.433 | 117.443 | 8.3376 | 257.252 | 220.07 | 199.367 | 1113.9 | 692.309 | 0.6215 | 128 | 985.903 | 125.781 | 477.322 | 29000 | 0.95 |
| 2026-12-15 | 311.854 | 116.412 | 5.9741 | 257.266 | 225.171 | 198.958 | 1115.63 | 693.779 | 0.6219 | 128.6 | 987.035 | 122.386 | 482.437 | 29000 | 0.95 |
| 2026-12-16 | 312.156 | 115.674 | 4.2806 | 257.276 | 228.825 | 198.665 | 1116.88 | 694.831 | 0.6221 | 129.2 | 987.676 | 119.954 | 486.101 | 29000 | 0.95 |
| 2026-12-17 | 312.372 | 115.144 | 3.0672 | 257.283 | 231.444 | 198.455 | 1117.77 | 695.586 | 0.6223 | 129.8 | 987.966 | 118.212 | 488.727 | 29000 | 0.95 |
| 2026-12-18 | 312.527 | 114.765 | 2.1978 | 257.288 | 233.321 | 198.304 | 1118.4 | 696.126 | 0.6224 | 130.4 | 988.003 | 116.963 | 490.609 | 29000 | 0.95 |
| 2026-12-19 | 312.638 | 114.493 | 1.5748 | 257.292 | 234.665 | 198.197 | 1118.86 | 696.513 | 0.6225 | 131 | 987.86 | 116.068 | 491.957 | 29000 | 0.95 |
| 2026-12-20 | 312.717 | 114.299 | 1.1284 | 257.295 | 235.629 | 198.119 | 1119.19 | 696.791 | 0.6226 | 131.6 | 987.587 | 115.427 | 492.923 | 29000 | 0.95 |
| 2026-12-21 | 312.774 | 114.159 | 0.8085 | 257.297 | 236.319 | 198.064 | 1119.42 | 696.99 | 0.6226 | 132.2 | 987.221 | 114.968 | 493.615 | 29000 | 0.95 |
| 2026-12-22 | 312.815 | 114.059 | 0.5793 | 257.298 | 236.813 | 198.024 | 1119.59 | 697.132 | 0.6227 | 132.8 | 986.789 | 114.638 | 494.111 | 29000 | 0.95 |
| 2026-12-23 | 312.844 | 113.987 | 0.4151 | 257.299 | 237.168 | 197.996 | 1119.71 | 697.234 | 0.6227 | 133.4 | 986.31 | 114.403 | 494.467 | 29000 | 0.95 |
| 2026-12-24 | 312.865 | 113.936 | 0.2974 | 257.3 | 237.422 | 197.976 | 1119.8 | 697.308 | 0.6227 | 134 | 985.796 | 114.234 | 494.721 | 29000 | 0.95 |
| 2026-12-25 | 312.88 | 113.899 | 0.2131 | 257.3 | 237.604 | 197.961 | 1119.86 | 697.36 | 0.6227 | 134.6 | 985.258 | 114.112 | 494.904 | 29000 | 0.95 |
| 2026-12-26 | 312.891 | 113.873 | 0.1527 | 257.301 | 237.734 | 197.951 | 1119.9 | 697.397 | 0.6227 | 135.2 | 984.702 | 114.026 | 495.035 | 29000 | 0.95 |
| 2026-12-27 | 312.899 | 113.854 | 0.1094 | 257.301 | 237.827 | 197.943 | 1119.93 | 697.424 | 0.6227 | 135.8 | 984.134 | 113.964 | 495.128 | 29000 | 0.95 |
| 2026-12-28 | 312.904 | 113.841 | 0.0784 | 257.301 | 237.894 | 197.938 | 1119.96 | 697.444 | 0.6227 | 136.4 | 983.557 | 113.919 | 495.195 | 29000 | 0.95 |
| 2026-12-29 | 312.908 | 113.831 | 0.0562 | 257.301 | 237.942 | 197.934 | 1119.97 | 697.457 | 0.6227 | 137 | 982.973 | 113.887 | 495.244 | 29000 | 0.95 |
| 2026-12-30 | 312.911 | 113.824 | 0.0403 | 257.301 | 237.977 | 197.931 | 1119.98 | 697.467 | 0.6227 | 137.6 | 982.385 | 113.864 | 495.278 | 29000 | 0.95 |
| 2026-12-31 | 312.913 | 113.819 | 0.0288 | 257.301 | 238.001 | 197.929 | 1119.99 | 697.474 | 0.6227 | 138.2 | 981.793 | 113.848 | 495.303 | 29000 | 0.95 |
| December |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Over or under 26,500 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Dec\_High**

| December daily forecast: high case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Formulas only. Change Dec\_Inputs or Feed\_Plan instead. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gas moves toward (feed x yield) with the time constant in Dec\_Inputs. Delivered = (gas - boiler) x methane x recovery x share delivered. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | D1 gas | D2 sludge gas | D2 leftover FOG gas | D3 sludge gas | D3 FOG gas | D4 gas | Total gas, scfm | Methane, scfm | Methane, % | Boiler, scfm | Skid inlet, scfm | D2 total | D3 total | D3 FOG fed, gal | Share delivered |
| 2026-12-01 | 254.819 | 256.088 | 326.176 | 255.37 | 0 | 254.347 | 1346.8 | 806.871 | 0.5991 | 118 | 1228.8 | 582.264 | 255.37 | 0 | n/a |
| 2026-12-02 | 254.819 | 256.088 | 326.176 | 255.37 | 0 | 254.347 | 1346.8 | 806.871 | 0.5991 | 118 | 1228.8 | 582.264 | 255.37 | 0 | n/a |
| 2026-12-03 | 254.819 | 256.088 | 326.176 | 255.37 | 0 | 254.347 | 1346.8 | 806.871 | 0.5991 | 118 | 1228.8 | 582.264 | 255.37 | 0 | n/a |
| 2026-12-04 | 289.623 | 239.1 | 187.144 | 256.193 | 58.3183 | 230.297 | 1260.68 | 764.09 | 0.6061 | 120 | 1140.68 | 426.244 | 314.512 | 15000 | 1 |
| 2026-12-05 | 309.592 | 229.352 | 107.375 | 256.666 | 91.7786 | 216.498 | 1211.26 | 739.545 | 0.6106 | 120.3 | 1090.96 | 336.727 | 348.444 | 15000 | 1 |
| 2026-12-06 | 321.049 | 223.76 | 61.6066 | 256.937 | 110.977 | 208.581 | 1182.91 | 725.462 | 0.6133 | 120.6 | 1062.31 | 285.367 | 367.913 | 15000 | 1 |
| 2026-12-07 | 327.623 | 220.551 | 35.347 | 257.092 | 149.207 | 204.039 | 1193.86 | 735.616 | 0.6162 | 120.9 | 1072.96 | 255.898 | 406.299 | 22000 | 1 |
| 2026-12-08 | 331.394 | 218.71 | 20.2805 | 257.181 | 171.141 | 201.432 | 1200.14 | 741.441 | 0.6178 | 121.2 | 1078.94 | 238.991 | 428.323 | 22000 | 1 |
| 2026-12-09 | 333.558 | 217.654 | 11.636 | 257.233 | 183.726 | 199.937 | 1203.74 | 744.784 | 0.6187 | 121.5 | 1082.24 | 229.29 | 440.959 | 22000 | 1 |
| 2026-12-10 | 334.8 | 217.048 | 6.6762 | 257.262 | 218.162 | 199.079 | 1233.03 | 764.936 | 0.6204 | 121.8 | 1111.23 | 223.724 | 475.424 | 29000 | 1 |
| 2026-12-11 | 335.512 | 216.7 | 3.8305 | 257.279 | 237.92 | 198.587 | 1249.83 | 776.498 | 0.6213 | 122.1 | 1127.73 | 220.531 | 495.199 | 29000 | 1 |
| 2026-12-12 | 335.921 | 216.501 | 2.1978 | 257.288 | 249.256 | 198.304 | 1259.47 | 783.132 | 0.6218 | 122.4 | 1137.07 | 218.698 | 506.545 | 29000 | 1 |
| 2026-12-13 | 336.156 | 216.386 | 1.261 | 257.294 | 255.76 | 198.142 | 1265 | 786.938 | 0.6221 | 122.7 | 1142.3 | 217.647 | 513.054 | 29000 | 1 |
| 2026-12-14 | 336.29 | 216.321 | 0.7235 | 257.297 | 259.492 | 198.049 | 1268.17 | 789.122 | 0.6223 | 123 | 1145.17 | 217.044 | 516.789 | 29000 | 1 |
| 2026-12-15 | 336.367 | 216.283 | 0.4151 | 257.299 | 261.633 | 197.996 | 1269.99 | 790.375 | 0.6223 | 123.3 | 1146.69 | 216.698 | 518.932 | 29000 | 1 |
| 2026-12-16 | 336.412 | 216.261 | 0.2382 | 257.3 | 262.862 | 197.965 | 1271.04 | 791.094 | 0.6224 | 123.6 | 1147.44 | 216.5 | 520.162 | 29000 | 1 |
| 2026-12-17 | 336.437 | 216.249 | 0.1366 | 257.301 | 263.566 | 197.948 | 1271.64 | 791.507 | 0.6224 | 123.9 | 1147.74 | 216.386 | 520.867 | 29000 | 1 |
| 2026-12-18 | 336.452 | 216.242 | 0.0784 | 257.301 | 263.971 | 197.938 | 1271.98 | 791.743 | 0.6224 | 124.2 | 1147.78 | 216.32 | 521.272 | 29000 | 1 |
| 2026-12-19 | 336.46 | 216.238 | 0.045 | 257.301 | 264.203 | 197.932 | 1272.18 | 791.879 | 0.6225 | 124.5 | 1147.68 | 216.283 | 521.504 | 29000 | 1 |
| 2026-12-20 | 336.465 | 216.235 | 0.0258 | 257.301 | 264.336 | 197.929 | 1272.29 | 791.957 | 0.6225 | 124.8 | 1147.49 | 216.261 | 521.637 | 29000 | 1 |
| 2026-12-21 | 336.467 | 216.234 | 0.0148 | 257.301 | 264.412 | 197.927 | 1272.36 | 792.002 | 0.6225 | 125.1 | 1147.26 | 216.249 | 521.714 | 29000 | 1 |
| 2026-12-22 | 336.469 | 216.233 | 0.0085 | 257.301 | 264.456 | 197.926 | 1272.39 | 792.027 | 0.6225 | 125.4 | 1146.99 | 216.242 | 521.758 | 29000 | 1 |
| 2026-12-23 | 336.47 | 216.233 | 0.0049 | 257.301 | 264.481 | 197.925 | 1272.42 | 792.042 | 0.6225 | 125.7 | 1146.72 | 216.238 | 521.783 | 29000 | 1 |
| 2026-12-24 | 336.471 | 216.233 | 0.0028 | 257.301 | 264.496 | 197.925 | 1272.43 | 792.051 | 0.6225 | 126 | 1146.43 | 216.235 | 521.797 | 29000 | 1 |
| 2026-12-25 | 336.471 | 216.232 | 0.0016 | 257.301 | 264.504 | 197.924 | 1272.43 | 792.055 | 0.6225 | 126.3 | 1146.13 | 216.234 | 521.806 | 29000 | 1 |
| 2026-12-26 | 336.471 | 216.232 | 0.0009 | 257.301 | 264.509 | 197.924 | 1272.44 | 792.058 | 0.6225 | 126.6 | 1145.84 | 216.233 | 521.81 | 29000 | 1 |
| 2026-12-27 | 336.471 | 216.232 | 0.0005 | 257.301 | 264.512 | 197.924 | 1272.44 | 792.06 | 0.6225 | 126.9 | 1145.54 | 216.233 | 521.813 | 29000 | 1 |
| 2026-12-28 | 336.471 | 216.232 | 0.0003 | 257.301 | 264.513 | 197.924 | 1272.44 | 792.061 | 0.6225 | 127.2 | 1145.24 | 216.232 | 521.815 | 29000 | 1 |
| 2026-12-29 | 336.471 | 216.232 | 0.0002 | 257.301 | 264.514 | 197.924 | 1272.44 | 792.061 | 0.6225 | 127.5 | 1144.94 | 216.232 | 521.816 | 29000 | 1 |
| 2026-12-30 | 336.471 | 216.232 | 0.0001 | 257.301 | 264.514 | 197.924 | 1272.44 | 792.062 | 0.6225 | 127.8 | 1144.64 | 216.232 | 521.816 | 29000 | 1 |
| 2026-12-31 | 336.471 | 216.232 | 0.0001 | 257.301 | 264.515 | 197.924 | 1272.44 | 792.062 | 0.6225 | 128.1 | 1144.34 | 216.232 | 521.816 | 29000 | 1 |
| December |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Over or under 26,500 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Dec\_NoFOG**

| December daily forecast: base case with no FOG fed at all |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Formulas only. Change Dec\_Inputs or Feed\_Plan instead. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gas moves toward (feed x yield) with the time constant in Dec\_Inputs. Delivered = (gas - boiler) x methane x recovery x share delivered. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | D1 gas | D2 sludge gas | D2 leftover FOG gas | D3 sludge gas | D3 FOG gas | D4 gas | Total gas, scfm | Methane, scfm | Methane, % | Boiler, scfm | Skid inlet, scfm | D2 total | D3 total | D3 FOG fed, gal | Share delivered |
| 2026-12-01 | 254.819 | 256.088 | 326.176 | 255.37 | 0 | 254.347 | 1346.8 | 806.871 | 0.5991 | 118 | 1228.8 | 582.264 | 255.37 | 0 | n/a |
| 2026-12-02 | 254.819 | 256.088 | 326.176 | 255.37 | 0 | 254.347 | 1346.8 | 806.871 | 0.5991 | 118 | 1228.8 | 582.264 | 255.37 | 0 | n/a |
| 2026-12-03 | 254.819 | 256.088 | 326.176 | 255.37 | 0 | 254.347 | 1346.8 | 806.871 | 0.5991 | 118 | 1228.8 | 582.264 | 255.37 | 0 | n/a |
| 2026-12-04 | 281.651 | 231.45 | 197.836 | 256.13 | 0 | 232.147 | 1199.21 | 722.618 | 0.6026 | 120 | 1079.21 | 429.286 | 256.13 | 0 | 0.97 |
| 2026-12-05 | 297.926 | 216.506 | 119.993 | 256.591 | 0 | 218.681 | 1109.7 | 671.516 | 0.6051 | 120.5 | 989.198 | 336.5 | 256.591 | 0 | 0.97 |
| 2026-12-06 | 307.796 | 207.443 | 72.7796 | 256.871 | 0 | 210.514 | 1055.4 | 640.521 | 0.6069 | 121 | 934.403 | 280.222 | 256.871 | 0 | 0.97 |
| 2026-12-07 | 313.783 | 201.945 | 44.1431 | 257.04 | 0 | 205.56 | 1022.47 | 621.722 | 0.6081 | 121.5 | 900.972 | 246.088 | 257.04 | 0 | 0.97 |
| 2026-12-08 | 317.415 | 198.611 | 26.7741 | 257.143 | 0 | 202.556 | 1002.5 | 610.319 | 0.6088 | 122 | 880.498 | 225.385 | 257.143 | 0 | 0.97 |
| 2026-12-09 | 319.617 | 196.589 | 16.2393 | 257.205 | 0 | 200.733 | 990.384 | 603.403 | 0.6093 | 122.5 | 867.884 | 212.828 | 257.205 | 0 | 0.97 |
| 2026-12-10 | 320.953 | 195.362 | 9.8497 | 257.243 | 0 | 199.628 | 983.036 | 599.209 | 0.6095 | 123 | 860.036 | 205.212 | 257.243 | 0 | 0.97 |
| 2026-12-11 | 321.763 | 194.618 | 5.9741 | 257.266 | 0 | 198.958 | 978.579 | 596.664 | 0.6097 | 123.5 | 855.079 | 200.592 | 257.266 | 0 | 0.97 |
| 2026-12-12 | 322.255 | 194.167 | 3.6235 | 257.28 | 0 | 198.551 | 975.876 | 595.121 | 0.6098 | 124 | 851.876 | 197.79 | 257.28 | 0 | 0.97 |
| 2026-12-13 | 322.553 | 193.893 | 2.1978 | 257.288 | 0 | 198.304 | 974.236 | 594.185 | 0.6099 | 124.5 | 849.736 | 196.091 | 257.288 | 0 | 0.97 |
| 2026-12-14 | 322.734 | 193.727 | 1.333 | 257.294 | 0 | 198.155 | 973.242 | 593.618 | 0.6099 | 125 | 848.242 | 195.06 | 257.294 | 0 | 0.97 |
| 2026-12-15 | 322.843 | 193.626 | 0.8085 | 257.297 | 0 | 198.064 | 972.639 | 593.273 | 0.61 | 125.5 | 847.139 | 194.435 | 257.297 | 0 | 0.97 |
| 2026-12-16 | 322.91 | 193.565 | 0.4904 | 257.299 | 0 | 198.009 | 972.273 | 593.064 | 0.61 | 126 | 846.273 | 194.055 | 257.299 | 0 | 0.97 |
| 2026-12-17 | 322.95 | 193.528 | 0.2974 | 257.3 | 0 | 197.976 | 972.051 | 592.938 | 0.61 | 126.5 | 845.551 | 193.826 | 257.3 | 0 | 0.97 |
| 2026-12-18 | 322.975 | 193.506 | 0.1804 | 257.3 | 0 | 197.955 | 971.916 | 592.861 | 0.61 | 127 | 844.916 | 193.686 | 257.3 | 0 | 0.97 |
| 2026-12-19 | 322.989 | 193.492 | 0.1094 | 257.301 | 0 | 197.943 | 971.835 | 592.814 | 0.61 | 127.5 | 844.335 | 193.601 | 257.301 | 0 | 0.97 |
| 2026-12-20 | 322.998 | 193.484 | 0.0664 | 257.301 | 0 | 197.936 | 971.785 | 592.786 | 0.61 | 128 | 843.785 | 193.55 | 257.301 | 0 | 0.97 |
| 2026-12-21 | 323.004 | 193.479 | 0.0403 | 257.301 | 0 | 197.931 | 971.755 | 592.769 | 0.61 | 128.5 | 843.255 | 193.519 | 257.301 | 0 | 0.97 |
| 2026-12-22 | 323.007 | 193.476 | 0.0244 | 257.301 | 0 | 197.928 | 971.737 | 592.759 | 0.61 | 129 | 842.737 | 193.5 | 257.301 | 0 | 0.97 |
| 2026-12-23 | 323.009 | 193.474 | 0.0148 | 257.301 | 0 | 197.927 | 971.726 | 592.752 | 0.61 | 129.5 | 842.226 | 193.489 | 257.301 | 0 | 0.97 |
| 2026-12-24 | 323.01 | 193.473 | 0.009 | 257.301 | 0 | 197.926 | 971.719 | 592.748 | 0.61 | 130 | 841.719 | 193.482 | 257.301 | 0 | 0.97 |
| 2026-12-25 | 323.011 | 193.472 | 0.0054 | 257.301 | 0 | 197.925 | 971.715 | 592.746 | 0.61 | 130.5 | 841.215 | 193.477 | 257.301 | 0 | 0.97 |
| 2026-12-26 | 323.012 | 193.472 | 0.0033 | 257.301 | 0 | 197.925 | 971.713 | 592.745 | 0.61 | 131 | 840.713 | 193.475 | 257.301 | 0 | 0.97 |
| 2026-12-27 | 323.012 | 193.471 | 0.002 | 257.301 | 0 | 197.925 | 971.711 | 592.744 | 0.61 | 131.5 | 840.211 | 193.473 | 257.301 | 0 | 0.97 |
| 2026-12-28 | 323.012 | 193.471 | 0.0012 | 257.301 | 0 | 197.924 | 971.71 | 592.743 | 0.61 | 132 | 839.71 | 193.472 | 257.301 | 0 | 0.97 |
| 2026-12-29 | 323.012 | 193.471 | 0.0007 | 257.301 | 0 | 197.924 | 971.71 | 592.743 | 0.61 | 132.5 | 839.21 | 193.472 | 257.301 | 0 | 0.97 |
| 2026-12-30 | 323.012 | 193.471 | 0.0004 | 257.301 | 0 | 197.924 | 971.71 | 592.743 | 0.61 | 133 | 838.71 | 193.471 | 257.301 | 0 | 0.97 |
| 2026-12-31 | 323.012 | 193.471 | 0.0003 | 257.301 | 0 | 197.924 | 971.709 | 592.743 | 0.61 | 133.5 | 838.209 | 193.471 | 257.301 | 0 | 0.97 |
| December |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Over or under 26,500 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Loss\_Bridge**

| Where the November MMBtu went, against September |   |   |   |   |   |
|---|---|---|---|---|---|
| Built from Hourly. Methane energy on the HHV basis in RFU-DB-02 (1,012.3 Btu/scf). |   |   |   |   |   |
| Methane energy, MMBtu | September | October | November | Nov less Sep | How it is built |
| Raised by the digesters | 42877 | 43701.2 | 38498.9 | -4378.13 | Sum of the five uses below |
| to the boiler | 2501.83 | 2772.23 | 2961.62 | 459.793 | FT-280 x header methane |
| flared in planned outages | 556.451 | 323.332 | 633.883 | 77.4321 | Sep 16 10 h, Oct 7 6 h, Nov 5 12 h |
| flared in HHV shut-ins | 0 | 2069.62 | 7108.03 | 7108.03 | XV-250 closed, not planned |
| flared while holding back to about 1,080 scfm | 0 | 653.134 | 2050.69 | 2050.69 | XV-250 open and flare flow above zero |
| to the skid | 39818.7 | 37882.9 | 25744.6 | -14074.1 | FT-220 x AIT-220 methane |
| Methane recovery on the skid | 0.9716 | 0.9708 | 0.9332 | -0.0384 | Product methane / inlet methane |
| Delivered, historian | 38687 | 36775.3 | 24025.4 | -14661.6 | FT-250 x GC-250 HHV |
| Delivered, Harborline statement | 38694.7 | 36779.6 | 24021 | -14673.7 | Paid quantity |
| Cause | MMBtu lost in November against September | Share |   |   | Formula in words |
| 1. Air through the V-202A manway once the FS-201 pad fouled: shut-ins and hold-back | 8898.41 | 0.6064 |   |   | Extra gas flared x September recovery |
| 2. Less digester gas, from putting all the FOG on D2 | 4253.69 | 0.2899 |   |   | Fall in methane raised x September recovery. D1 and D4 are about 150 of it, see rows 29 to 32. |
| 3. Feed pressure raised from 185 to as high as 212 psig | 987.632 | 0.0673 |   |   | Recovery points lost x November skid inlet |
| 4. Boiler burning more digester gas | 446.725 | 0.0304 |   |   | Cause not shown by the records. Colder weather is likely. |
| 5. Planned compressor outage two hours longer | 75.2314 | 0.0051 |   |   | 12 h on Nov 5 against 10 h on Sep 16 |
| 6. Rounding between our meters and the statement | 12.0076 | 0.0008 |   |   | Statement difference less causes 1 to 5 |
| Total, on the Harborline statements | 14673.7 | 1 |   |   | Equals September less November on the statements |
| Order matters a little. Valued at November recovery instead of September, the flare loss is: | 8547.06 |   |   |   |   |
| Cross-check: methane raised, by digester (corrected flow x weekly lab methane), MMBtu |   |   |   |   |   |
| Digester | September | October | November | Nov less Sep |   |
| Digester 1 | 6826 | 7036 | 6769 | -57 |   |
| Digester 2 | 14619 | 18733 | 18173 | 3554 |   |
| Digester 3 | 14623 | 10867 | 6814 | -7809 |   |
| Digester 4 | 6836 | 7028 | 6737 | -99 |   |
| Sum | 42904 | 43664 | 38493 | -4411 | Within 0.2 % of row 5 |
| Rows 28 to 31 are entered values, computed outside the sheet from Hourly flows and the weekly digester gas lab results interpolated by time. |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: D3\_Meter**

| FT-303: the meter reads 75 percent of true since October 9 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Item | Value | Source |   |   |   |   |   |
| FT-303 range on DCS, scfm | 750 | RFU-DB-02 section 3 |   |   |   |   |   |
| Range of replacement transmitter 40377, scfm | 1000 | Certificate IC-26-1009 |   |   |   |   |   |
| True flow / DCS reading | 1.3333 | 4-20 mA signal scaled on the wrong span |   |   |   |   |   |
| DCS reading / true flow | 0.75 |   |   |   |   |   |   |
| In service from | 2026-10-09 11:00 | Shift log, WO-26-8880 |   |   |   |   |   |
| Period | D3 as logged | Skid+flare+boiler | Sum of meters as logged | Missing gas | D3 corrected | Missing after correction | D2 gas |
| Sep 1 to Oct 8, old transmitter | 520.374 | 1551.43 | 1551.41 | 0.023 | 520.374 | 0.023 | 520.314 |
| Oct 10 to 13, new transmitter, FOG still on D3 | 392.792 | 1561.24 | 1430.31 | 130.927 | 523.722 | -0.0035 | 527.448 |
| Oct 20 to 31, sludge only | 193.233 | 1536.12 | 1471.16 | 64.9583 | 257.644 | 0.5475 | 763.132 |
| Nov 1 to 30, sludge only | 191.269 | 1445.77 | 1380.21 | 65.5597 | 255.026 | 1.8032 | 682.404 |
| Reading: the gas leaving the header never fell on October 9. The meters came up about 131 scfm short, one third of the new D3 reading, which is what a 750/1,000 scale error gives. |   |   |   |   |   |   |   |
| D3 methane 64.1 % (10/13), VFA 220 mg/L and pH 7.18 to 7.19 (10/12 to 10/14) were the same as September. The degreaser load went to D2 as well through T-110, and D2 did not move. |   |   |   |   |   |   |   |
| D3 really did fall after 09:30 on October 14, to about 255 scfm, because its FOG was taken away. 255 scfm is what D1 and D4 make on the same sludge. |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Air\_Leak**

| Air entry at V-202A against blower suction pressure |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Hours with the pipeline open, by B-210 suction pressure PT-210 |   |   |   |   |   |   |   |
| Period and PT-210 band, in. w.c. | From | To | Hours | Avg product N2, % | Avg skid O2, % | Hours HHV under 990 | Reading |
| Before the manway was opened Oct 20, all | -30 | 30 | 1174 | 0.4781 | 0.06 | 0 | Suction never went below +2, so no air could enter |
| After: +2 and above | 2 | 30 | 350 | 0.4852 | 0.06 | 0 | N2 the same as September |
| After: +1 to +2 | 1 | 2 | 216 | 0.4839 | 0.06 | 0 |   |
| After: 0 to +1 | 0 | 1 | 94 | 0.4915 | 0.06 | 0 | Still clean right down to atmospheric |
| After: -0.5 to 0 | -0.5 | 0 | 26 | 0.4865 | 0.06 | 0 | No measurable air yet |
| After: -1 to -0.5 | -1 | -0.5 | 32 | 0.9113 | 0.1341 | 5 | HHV fails here at 185 psig |
| After: -2 to -1 | -2 | -1 | 54 | 1.4417 | 0.2294 | 12 | HHV fails even at higher pressure |
| After: below -2 | -30 | -2 | 41 | 1.8746 | 0.308 | 37 | Nearly every hour fails |
| Gas bags around the skid (lab, 10:00 samples). N2 and O2 jump across V-202A only, and only when suction is negative. |   |   |   |   |   |   |   |
| Point | Sep 15 N2 | Nov 10 N2 | Nov 14 N2 | Sep 15 O2 | Nov 10 O2 | Nov 14 O2 |   |
| SP-1  Digester gas header ahead of FS-201 | 0.32 | 0.31 | 0.32 | 0.06 | 0.06 | 0.06 |   |
| SP-2  FS-201 outlet, ahead of V-202A | 0.32 | 0.32 | 0.32 | 0.06 | 0.06 | 0.06 |   |
| SP-3  Between V-202A and V-202B | 0.32 | 1.17 | 0.29 | 0.06 | 0.29 | 0.06 |   |
| SP-4  V-202B outlet / B-210 suction | 0.32 | 1.18 | 0.29 | 0.06 | 0.29 | 0.06 |   |
| SP-5  B-210 discharge, after chiller | 0.32 | 1.17 | 0.28 | 0.06 | 0.29 | 0.06 |   |
| SP-6  Product gas at GC-250 | 0.48 | 1.82 | 0.43 | 0.04 | 0.16 | 0.04 |   |
| PT-210 at 10:00 that day, in. w.c. | 3.39 | -2.16 | 3.04 |   |   |   |   |
| What was done, and what the next full-flow hours showed |   |   |   |   |   |   |   |
| Event | PT-210 before | PT-210 after | HHV before | HHV after |   |   | What it says |
| Nov 12 08:30-16:30 Permeon conditioning, pad still fouled |   | -4.3 |   | 986.1 |   |   | First hour after conditioning failed at full flow |
| Nov 12 20:00-22:30 FS-201 pad washed | -4.3 | 3.73 | 986.1 | 1004.6 |   |   | HHV good at full flow the moment the pad was clean |
| Nov 21 10:00 FS-201 pad washed, no Permeon visit | -2.37 | 3.27 | 989.4 | 997.9 |   |   | Same recovery without any membrane work |
| Nov 8 09:00-11:00 soap test on V-202 flanges |   | -2.46 |   | 989.5 |   |   | Vessel was under suction. Air goes in, so no bubbles can show. |
| WO-26-8908 (Oct 20): 24 in. full-face gasket 1 requested, 0 issued, on order, due 12/04. The manway was closed the same day without a new gasket. |   |   |   |   |   |   |   |
| PT-210 is read at the blower, downstream of V-202A. The zero-crossing is an observed threshold; the pressure at the manway itself is not measured. |   |   |   |   |   |   |   |
| H2S clip alarms on the pad (Oct 21, 23, Nov 14, 22) came when suction was positive: gas leaks out then, air leaks in when it is negative. |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Membranes**

| Membrane skid: does the log support end-of-life? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Feed pressure band (while delivering) | From psig | To psig | Hours | Methane recovery | Avg product CO2, % | Avg product N2, % | Note |
| September, 185 psig | 180 | 187 | 709 | 0.9716 | 1.1084 | 0.4773 | Guarantee: 97.0 % or better, CO2 1.5 % or less at 185 psig |
| October, 185 psig | 180 | 187 | 676 | 0.9714 | 1.11 | 0.4914 |   |
| November, 185 psig | 180 | 187 | 100 | 0.9713 | 1.1049 | 0.5269 | Same skid, same pressure, same result after 32 months |
| November, 188 | 187 | 191 | 78 | 0.9664 | 0.9617 | 0.5118 |   |
| November, 195 | 191 | 197 | 47 | 0.9509 | 0.6828 | 0.6462 |   |
| November, 205 | 197 | 208 | 111 | 0.9254 | 0.4142 | 0.7341 |   |
| November, 212 | 208 | 216 | 238 | 0.904 | 0.2906 | 0.7739 | Pressure pushes methane into the tail gas |
| Permeon table in FSR-5527, rechecked against the historian |   |   |   |   |   |   |   |
| Day | Permeon: psig | Permeon: recovery | Permeon: CO2, % | Historian: psig | Historian: recovery | Historian: CO2, % |   |
| Oct 5 | 185 | 0.972 | 1.1 | 184.633 | 0.9715 | 1.1079 |   |
| Nov 11 | 212 | 0.903 | 0.3 | 212.256 | 0.9033 | 0.2838 |   |
| Nov 14 | 185 | 0.971 | 1.1 | 184.933 | 0.9713 | 1.1092 |   |
| Nov 20 | 212 | 0.905 | 0.3 | 211.957 | 0.9047 | 0.2936 |   |
| Reading: their readings are right. The two low-recovery days are the two days at 212 psig. Recovery follows the pressure we set, not the age of the elements. |   |   |   |   |   |   |   |
| Limit of this evidence: there are no 212 psig hours before November, so the log cannot show how a new skid would do at 212. |   |   |   |   |   |   |   |
| Purchase of elements (Q-26-3380) is not assessed here. |   |   |   |   |   |   |   |

**Sheet: Digesters**

| Digester loading, stability and D4 temperature |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sample date | D1 VFA/alk | D2 VFA/alk | D3 VFA/alk | D4 VFA/alk | D2 VFA, mg/L | D2 pH, lab | D3 pH, lab | D2 VS, % of TS | D4 temp, F (lab) | D2 gas CH4, % (weekly) | Monthly feed and loading | September | October | November |
| 2026-09-02 | 0.0383 | 0.0488 | 0.0462 | 0.0476 | 220 | 7.15 | 7.22 | 63.8 | 98.2 | 64 | D1 sludge, gal/day | 129207 | 128948 | 128890 |
| 2026-09-04 | 0.0416 | 0.049 | 0.0503 | 0.0462 | 220 | 7.18 | 7.17 | 64 | 98.1 | 64 | D2 sludge, gal/day | 128833 | 129435 | 129387 |
| 2026-09-09 | 0.0488 | 0.0497 | 0.0472 | 0.0457 | 220 | 7.18 | 7.19 | 63.8 | 98.5 | 64.1 | D3 sludge, gal/day | 128853 | 129484 | 129323 |
| 2026-09-11 | 0.0422 | 0.0493 | 0.0469 | 0.0536 | 220 | 7.19 | 7.19 | 64 | 98.2 | 64.1 | D4 sludge, gal/day | 129247 | 128877 | 128283 |
| 2026-09-14 | 0.0474 | 0.0576 | 0.0481 | 0.0464 | 260 | 7.19 | 7.19 | 64.3 | 98 | 64.1 | FOG to D2, gal/day | 29177 | 46365 | 58553 |
| 2026-09-16 | 0.0415 | 0.0521 | 0.0475 | 0.0513 | 240 | 7.21 | 7.21 | 64.1 | 98 | 64.2 | FOG to D3, gal/day | 29270 | 12887 | 0 |
| 2026-09-18 | 0.0461 | 0.0523 | 0.0447 | 0.049 | 230 | 7.18 | 7.18 | 64.1 | 98.4 | 64.2 | Sludge VS, % of wet weight | 4.02 | 3.995 | 3.974 |
| 2026-09-21 | 0.0445 | 0.0484 | 0.0474 | 0.0481 | 220 | 7.2 | 7.2 | 63.8 | 98.1 | 64.2 | FOG VS, % of wet weight | 9.184 | 9.036 | 9.196 |
| 2026-09-23 | 0.0419 | 0.0488 | 0.0451 | 0.0514 | 220 | 7.2 | 7.18 | 63.8 | 98.3 | 64.3 |   |   |   |   |
| 2026-09-25 | 0.0459 | 0.0531 | 0.0529 | 0.0539 | 240 | 7.19 | 7.16 | 64 | 98.4 | 64.3 | D1 loading, lb VS/cu ft/day | 0.0901 | 0.0893 | 0.0888 |
| 2026-09-28 | 0.0411 | 0.0551 | 0.0497 | 0.0512 | 250 | 7.18 | 7.18 | 64.1 | 98.2 | 64.3 | D2 loading, lb VS/cu ft/day | 0.1363 | 0.1623 | 0.1825 |
| 2026-09-30 | 0.0524 | 0.0493 | 0.0525 | 0.0486 | 220 | 7.22 | 7.19 | 64 | 98.1 | 64 | D3 loading, lb VS/cu ft/day | 0.1364 | 0.1099 | 0.0891 |
| 2026-10-02 | 0.0399 | 0.0487 | 0.0491 | 0.0526 | 220 | 7.19 | 7.19 | 64 | 98.4 | 64 | D4 loading, lb VS/cu ft/day | 0.0901 | 0.0893 | 0.0884 |
| 2026-10-05 | 0.0464 | 0.0545 | 0.0464 | 0.049 | 240 | 7.2 | 7.2 | 64.1 | 98.2 | 64 | Design: 0.12 average, 0.16 maximum month (RFU-DB-02). D2 has run above maximum month since October 14. |   |   |   |
| 2026-10-07 | 0.0415 | 0.0544 | 0.0494 | 0.0413 | 240 | 7.18 | 7.18 | 63.9 | 98.3 | 64.1 |   |   |   |   |
| 2026-10-09 | 0.0473 | 0.0515 | 0.0484 | 0.0463 | 230 | 7.2 | 7.18 | 63.7 | 98.2 | 64.1 | D4 temperature |   |   |   |
| 2026-10-12 | 0.046 | 0.0535 | 0.05 | 0.0423 | 240 | 7.18 | 7.19 | 64 | 98.2 | 64.1 | Last 14 days, daily report: |   |   |   |
| 2026-10-14 | 0.0445 | 0.0561 | 0.0491 | 0.0471 | 250 | 7.22 | 7.18 | 64.3 | 98.3 | 64.2 | Date | D4 temp, F | HX-304 rise, F | Valve, % open |
| 2026-10-16 | 0.0389 | 0.0601 | 0.0487 | 0.0467 | 270 | 7.2 | 7.18 | 65.1 | 98.2 | 64.2 | 2026-11-17 | 96.7 | 6.4 | 81 |
| 2026-10-19 | 0.0434 | 0.0764 | 0.0506 | 0.0369 | 340 | 7.15 | 7.14 | 65.7 | 98.2 | 64.2 | 2026-11-18 | 96.8 | 6.5 | 83 |
| 2026-10-21 | 0.0446 | 0.0787 | 0.0449 | 0.0483 | 350 | 7.2 | 7.15 | 65.6 | 98.3 | 64.7 | 2026-11-19 | 96.5 | 6.4 | 85 |
| 2026-10-23 | 0.0482 | 0.0903 | 0.0448 | 0.0507 | 400 | 7.18 | 7.14 | 65.5 | 98.1 | 64.7 | 2026-11-20 | 96.4 | 6.3 | 86 |
| 2026-10-26 | 0.0502 | 0.0975 | 0.0509 | 0.0507 | 430 | 7.16 | 7.19 | 65.7 | 98.3 | 64.7 | 2026-11-21 | 96.8 | 6.2 | 90 |
| 2026-10-28 | 0.0438 | 0.1043 | 0.0501 | 0.0459 | 460 | 7.16 | 7.15 | 65.7 | 98.1 | 63.7 | 2026-11-22 | 96.5 | 6 | 90 |
| 2026-10-30 | 0.0452 | 0.1002 | 0.0517 | 0.0461 | 440 | 7.16 | 7.14 | 65.6 | 98.2 | 63.7 | 2026-11-23 | 96.5 | 5.6 | 95 |
| 2026-11-02 | 0.0434 | 0.1134 | 0.0507 | 0.0466 | 490 | 7.16 | 7.12 | 65.5 | 97.8 | 63.7 | 2026-11-24 | 96.2 | 5.8 | 97 |
| 2026-11-04 | 0.0486 | 0.116 | 0.0525 | 0.044 | 500 | 7.13 | 7.15 | 65.7 | 97.9 | 63.2 | 2026-11-25 | 96.2 | 5.4 | 98 |
| 2026-11-06 | 0.0435 | 0.1365 | 0.0486 | 0.0502 | 580 | 7.12 | 7.11 | 65.7 | 97.4 | 63.2 | 2026-11-26 | 96.2 | 5 | 100 |
| 2026-11-09 | 0.0505 | 0.1502 | 0.0452 | 0.0503 | 640 | 7.1 | 7.13 | 66.2 | 97.3 | 63.2 | 2026-11-27 | 96 | 5.7 | 100 |
| 2026-11-11 | 0.0418 | 0.1515 | 0.0505 | 0.0444 | 650 | 7.12 | 7.14 | 66.3 | 97.1 | 62.3 | 2026-11-28 | 95.8 | 6 | 100 |
| 2026-11-13 | 0.0491 | 0.179 | 0.058 | 0.0486 | 750 | 7.06 | 7.12 | 66.5 | 97.1 | 62.3 | 2026-11-29 | 95.7 | 5.8 | 100 |
| 2026-11-16 | 0.0458 | 0.2024 | 0.0506 | 0.0488 | 830 | 7.07 | 7.14 | 67.3 | 96.7 | 62.3 | 2026-11-30 | 95.8 | 5 | 100 |
| 2026-11-18 | 0.0452 | 0.2127 | 0.0557 | 0.0509 | 870 | 7.07 | 7.11 | 67.1 | 96.7 | 60.7 |   |   |   |   |
| 2026-11-20 | 0.0456 | 0.2469 | 0.0512 | 0.0499 | 990 | 7.03 | 7.13 | 67.6 | 96.5 | 60.7 | Trend, F a day | -0.0815 |   |   |
| 2026-11-23 | 0.046 | 0.2734 | 0.0518 | 0.0471 | 1080 | 7 | 7.12 | 67.9 | 96.4 | 60.7 | Reaches 95.0 F, if nothing changes | 2026-12-07 01:19 |   |   |
| 2026-11-25 | 0.0484 | 0.3091 | 0.0483 | 0.0513 | 1190 | 6.99 | 7.16 | 68.5 | 96.2 | 58.5 | In September HX-304 gave about 9 F with the valve 40 % open. It now gives 5 to 6 F at 100 %. |   |   |   |
| 2026-11-27 | 0.0434 | 0.342 | 0.0537 | 0.051 | 1320 | 6.96 | 7.13 | 69.1 | 95.9 | 58.5 | Feed cut that stops the cooling, gal/day | 11289.9 |   |   |
| 2026-11-30 | 0.0463 | 0.4005 | 0.0493 | 0.0574 | 1490 | 6.9 | 7.13 | 69.6 | 95.9 | 58.5 | Sludge feed temperature, F (assumed) | 70 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | Tank volume x cooling rate / (tank temperature - sludge temperature). The plan cuts D4 by about 28,000 gal/day. |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   | D2 methane now, scfm (578 x 58.5 %) | 340.624 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | D2 methane needed on 115,000 gal sludge, scfm | 138.844 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | D2 is still making over twice the methane its sludge alone would need, so its acids should draw down once FOG stops. |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   | Class B needs 15 days at 95 F or more, or longer at lower temperature (40 CFR 503 PSRP). D4 detention is about 28 days. |   |   |   |

… (5 more sheets in the original file: FOG\_Options, T110\_Plan, Harborline, Daily, Hourly)

## Standing\_Order\_Dec4.docx

[Open the file](output/Standing_Order_Dec4.docx) · Word document, 39 KB

**Standing Order: Digester Feed, FOG and RNG Skid**

Tidelands Renewable Fuels Unit. All shifts. **In effect 06:00 Friday, December 4, 2026, until replaced.** It replaces the October 14 FOG instruction.

**1. First thing Friday, in this order**

> **1.** Valve out V-202A and tag it. Run on V-202B alone.
>
> **2.** Put FS-201 on bypass, wash the pad, put it back in line.
>
> **3.** Close and lock the D2 FOG valve. Unlock and open the D3 FOG valve.
>
> **4.** Set the sludge timers to the table below.
>
> **5.** Put TOX-260 support gas back in auto, then lower membrane feed pressure to 185 psig.
>
> **6.** Send all gas to the skid. Do not hold back at 1,080 scfm.

**2. Feed, gallons a day, spread evenly over 24 hours**

|                   | **D1**  | **D2**  | **D3**  | **D4**  | **FOG loads to accept**    |
|-------------------|---------|---------|---------|---------|----------------------------|
| Sludge, every day | 170,000 | 115,000 | 130,000 | 100,000 |                            |
| FOG, Dec 4 to 6   | 0       | 0       | 15,000  | 0       | Fri 5, Sat 2, Sun 2        |
| FOG, Dec 7 to 9   | 0       | 0       | 22,000  | 0       | 5 a day                    |
| FOG, Dec 10 on    | 0       | 0       | 29,000  | 0       | Mon to Fri 7, Sat 4, Sun 4 |

Step D3 FOG up only if its last lab acid/alkalinity is 0.10 or less, pH is 7.0 or more and there is no foam. Otherwise stay at the step you are on. Extra sludge goes to D1, up to 180,000. **Loads over the count go to Miramar Mesa Organics** (60,000 gal/day limit). Take a hauler who had no 24-hour notice only if T-110 is under 150,000 gal.

**3. Skid settings**

| **Item**                      | **Set at**                | **Note**                                                                                                      |
|-------------------------------|---------------------------|---------------------------------------------------------------------------------------------------------------|
| Membrane feed pressure PT-240 | 185 psig (183 to 187)     | Do not raise it to fix heating value. It wastes methane                                                       |
| Blower B-210                  | Auto, header 8.0 in. w.c. | All gas to the skid                                                                                           |
| H2S vessels                   | V-202B only               | V-202A stays out until it has its gasket, passes a soap test at positive pressure, and is released in writing |
| FS-201 pad                    | Wash every 3 days         | Sooner if PDT-202 reaches 4.0 in. or PT-210 falls to +1.5 in. Use the bypass; stay on line                    |
| TOX-260                       | 1,550 F minimum           | Support gas in auto                                                                                           |

**4. Checks**

| **How often** | **Check and log**                                                                                                                                                                                                 |
|---------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Every 2 hours | PT-210, PDT-202, product N2 and HHV, PT-240, skid O2, TOX-260 temperature, D4 temperature                                                                                                                         |
| Every 4 hours | D2 and D3 foam in the sight glass, all digester gas flows. **D3 gas: multiply the DCS reading by 1.33 until I&C posts that FT-303 is rescaled.** True D3 is about 255 now and should climb past 400 by December 9 |
| Every shift   | Grab pH on D2 and D3. Drain FS-201 and log gallons. T-110 level. Walk the V-202 pad with the handheld meter                                                                                                       |
| Every day     | Lab sample on D2 and D3 for acids and alkalinity. H2S tube at V-202B outlet (SP-4)                                                                                                                                |

**5. Stop and call**

| **Reading**                                                                         | **Do this now, then call**                                                                                                        |
|-------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| PT-210 at 0 or below, or N2 0.8 % or more, or one hourly HHV under 992              | Cut skid flow until PT-210 is above +1.0. Flare the rest. Wash the pad                                                            |
| Harborline closes XV-250                                                            | Flare. Find the cause before reopening. After two good GC runs on recycle, call Harborline to reopen                              |
| D2 grab pH 6.7 or lower, or acid/alkalinity 0.60 or more (6.8 is expected at first) | Stop D2 sludge. Split it between D1 and D3, 12 hours at most. D1 never above a 220,000 rate                                       |
| D3 pH under 7.0, acid/alkalinity over 0.10, or foam                                 | Go back one FOG step. At pH 6.9 or 0.15, stop FOG                                                                                 |
| D4 at 95.2 F or lower                                                               | Stop D4 sludge until D4 is back to 95.6 F. Split it between D1 and D3, 12 hours at most. Below 95.0 F, also stop D4 to dewatering |
| T-110 at 150,000 gal, or under 35,000 gal                                           | High: send trucks to Miramar. Low: cut FOG feed. Never below 25,000                                                               |
| H2S 1 ppm or more at SP-4, or TOX-260 under 1,550 F                                 | Resample at once. If H2S confirms at 4 ppm, or the TOX does not recover in 15 minutes, take the skid down and flare               |
| Clip monitor alarm on the V-202 pad                                                 | Leave the pad. Go back only with a handheld meter and a second person                                                             |

Call Deepa Vega first, then Brandon Fontenot, on the numbers posted in the control room. **Crews do not open V-202A or change any number on this sheet.**

Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Bernice Ford, Deputy Director, Wastewater and Renewable Fuels Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_
