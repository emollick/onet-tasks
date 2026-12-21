# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ECP-2026-0417\_SupportReview\_Memo.docx

[Open the file](output/ECP-2026-0417_SupportReview_Memo.docx) · Word document, 114 KB

**To:** Cross Timbers change board, through Yolanda Carter  
**From:** Zachary Schultz, Product Support Logistics, Barton Ridge Wind Systems  
**Date:** July 1, 2026, for the vote on July 9

#### Recommendation

**Approve Alternative B, the ultracapacitor pack, as amended below, at four sites. Keep Sand Hollow on the old pack until its turbines come down in 2029.** Please do not approve Rev B as written. It would fit the new pack to chargers that cannot run it in 123 turbines, buy half the old packs you need, and start work in a season when the service agreement forbids it.

| Old packs to order by July 31, 2026 | **384**, against 192 in the ECP                                                   |
|-------------------------------------|-----------------------------------------------------------------------------------|
| Rollout order                       | **Rio Escondido, Caprock Mesa, Llano Viejo, Double Mountain**                     |
| Rollout dates                       | First turbine June 1, 2027. Last turbine **November 20, 2028** in average weather |
| New packs on the shelf              | **14:** Rio Escondido 3, Caprock Mesa 4, Llano Viejo 3, Double Mountain 4         |
| To the end of 2036                  | About 17 pack failures a year, and one planned second set at the two hot sites    |

Each turbine has three backup packs, one per blade. If the grid fails, the pack turns its blade out of the wind so the turbine stops safely. A turbine with one dead pack stays shut down. The present pack is a lead battery that must be changed every 48 months, and its maker, Kestrel, is closing the line.

#### Why B, and not A or C

| **What the service agreement or the site needs**      | **A: lead battery**  | **B: ultracapacitor** | **C: lithium**    |
|-------------------------------------------------------|----------------------|-----------------------|-------------------|
| Failures per turbine per year, limit 0.06 from 2029   | **0.108, fails**     | 0.049, passes         | 0.044, passes     |
| Pack life at every site, at least 60 months from 2029 | **48 months, fails** | 82 months, passes     | 68 months, passes |
| Charger boards to replace at the four sites           | 0                    | 369                   | 849               |
| All four sites converted by the end of 2028           | **No**               | Yes                   | **No**            |
| Spares allowed in the building at Double Mountain     | Yes                  | Yes                   | **No**            |
| Charges in freezing weather                           | Yes                  | Yes                   | **No**            |

**A** is the familiar box, but it fails the agreement twice. The ECP gives 0.006 failures because it counted one battery block per pack; there are 18, and any one stops the pack. Heat halves battery life for every 10 °C, so a 10-year battery lasts about four years at Rio Escondido and Double Mountain. Nor is it only a charge setting for the site teams. All three packs in a turbine must match, so the first one due brings out all three.

**C** needs the newest charger board in 283 of the 352 turbines. Crews could not finish before the 2029 limits start. The pack will not charge below 0 °C, which is 625 hours a year at Caprock Mesa and 417 at Llano Viejo. Double Mountain would need five spares, and your insurer’s limit allows four.

**B passes, but not by much.** The ECP figure of 0.008 counted one module per pack; there are six, so the real figure is 0.049. At that rate, each site has roughly a one in three chance of going over the limit in any single year through bad luck. Our cabinets mostly run cooler than the test behind that figure, which should help, but I want Nordhaven to say so in writing (amendment 12).

#### What has to change in the ECP before you sign

|     | **ECP section**           | **Change to**                                                                                                                                                                                                                                                      |
|-----|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | 4, Applicability          | 352 turbines at four sites, not 412. Sand Hollow is excluded: your investment committee has approved its removal from April 2029, and the agreement exempts a turbine’s last 12 months.                                                                            |
| 2   | 4, Hardware               | “No other hardware change” is wrong. The oldest charger board (Rev D) cannot charge the new pack and no software will fix it. Replace 369 boards in 123 turbines: Caprock Mesa 71, Llano Viejo 40, Double Mountain 12. Add 12 as shelf spares; we hold none today. |
| 3   | 4, Part number            | Give the new pack and the converted cabinet new numbers. Under one number, nothing in the system would stop old and new packs meeting in one turbine. Calling it “Rev D” also invites confusion with the Rev D charger board.                                      |
| 4   | 4, Form, fit, function    | The packs share a plug but not a voltage. The old setting (245 V) is over the new pack’s 243 V maximum and can make its cells vent. The new setting (225 V) slowly ruins the old pack. Add a keyed plug or adapter, and a label.                                   |
| 5   | 4, Existing stock         | Separate bins. Use old packs only within 18 months of manufacture, or as tested reused packs. Delete “use to exhaustion” and “may share a bin”.                                                                                                                    |
| 6   | 4, Spares                 | 14 packs, placed as above, on the shelf before the first turbine at each site. Not five.                                                                                                                                                                           |
| 7   | 4, Test equipment         | The present tester cannot read the new pack. Add five NX-T5 testers and five NX-DR1 discharge sets, one per site and one for the crews. Order by December 1, 2026.                                                                                                 |
| 8   | 4, Transport and storage  | “Not a battery” does not make it exempt. Each cell holds 1.2 Wh, above the 0.3 Wh threshold for dangerous goods (UN 3499, Class 9). Ship and store discharged with the shorting link fitted. Nordhaven’s transport documents in hand before the first shipment.    |
| 9   | 4 and 5, Manual, training | Manual by April 30, 2027, and hands-on training before each site’s first turbine. Rev B delivers both months after work starts, on a pack that can hold a dangerous charge for days.                                                                               |
| 10  | 4, Disposal               | Test removed old packs and keep the good ones for reuse. Name a recycler for ultracapacitors. Take the packs out at Sand Hollow before the scrap buyer collects the hubs.                                                                                          |
| 11  | 3, Life                   | “No scheduled replacement” becomes one planned second set at Rio Escondido and Double Mountain.                                                                                                                                                                    |
| 12  | 2, Failure rates          | Correct A to 0.108 and B to 0.049. Before the August 3 production order, get Nordhaven’s written failure rate for a whole pack, and its acceptance of about four hours a year above 65 °C at Double Mountain.                                                      |
| 13  | 5 and 6, Rollout          | Use the order and dates below. Deliver sets to match; 40 a month from April 2027 would leave about 185 sets waiting by the end of that year.                                                                                                                       |
| 14  | 7, Last buy               | 384 packs, shipped 96 a month from September to December 2026.                                                                                                                                                                                                     |

#### The last buy: 384 old packs

The ECP used last year’s average of 10.5 packs a month. Last year was quiet because few packs reached 48 months. The next wave starts at Double Mountain this August. With 192, stock would run out around April 2027, before the first turbine is converted.

| **From June 2026 to May 2028**                                                   | **Packs**             |
|----------------------------------------------------------------------------------|-----------------------|
| 48-month changes that fall due before each turbine is converted or comes down    | 416                   |
| Failures and lightning                                                           | 62                    |
| Allowance for a bad run, to be 95% sure                                          | 13                    |
| Less packs in store that can still be fitted (83 are listed, but 21 are too old) | −62                   |
| Less the open order due July 15                                                  | −48                   |
| **Needed, then rounded up to lots of 24**                                        | **381, so order 384** |

The count stops in May 2028 because Kestrel’s last packs will then be too old to fit. After that, Double Mountain and Sand Hollow need about 75 more, which can come from good packs removed at the converted sites. About 80 should be out by then with enough life left to see Sand Hollow through, and Double Mountain releases many more from August 2028. The 384 does not count on any of them, so they are also its safety margin: crews running 10% slow would add about nine packs to the need. Any new packs left in May 2028 should go into Sand Hollow early.

#### Rollout order and dates

The ECP dates do not work. They start in the March to May no-outage season, assume 43 turbines a month when crews average 11 to 36, and allow no time for changing charger boards. With real crew-days, the ECP order would finish in June 2029, while Sand Hollow was being dismantled, and would need more old packs than Kestrel will sell us. My order converts each site just before its own wave of 48-month changes. Double Mountain goes last because its wave comes before the new pack exists.

(picture: Timeline by site from June 2026 to August 2029 showing old packs reaching 48 months each month and the planned conversion period for each site)

Orange: crews converting turbines. Blue: old packs reaching their 48-month date each month (tallest: 45).

| **Site**        | **Turbines** | **First turbine** | **Last turbine**  | **New boards** | **New packs on shelf** |
|-----------------|--------------|-------------------|-------------------|----------------|------------------------|
| Rio Escondido   | 74           | June 1, 2027      | August 6, 2027    | 0              | 3                      |
| Caprock Mesa    | 96           | August 9, 2027    | January 10, 2028  | 213            | 4                      |
| Llano Viejo     | 64           | January 12, 2028  | July 26, 2028     | 120            | 3                      |
| Double Mountain | 118          | July 27, 2028     | November 20, 2028 | 36             | 4                      |

**How far I trust the date.** It rests on five-year average weather, and half of years are worse. Losing up to 6% of crew-days still finishes before January 1, 2029. For anything worse, set a checkpoint now: the plan has 191 turbines done by February 29, 2028. **If fewer than 180 are done, Double Mountain goes ahead of the rest of Llano Viejo.** Double Mountain then still makes the deadline even if crews lose 20% of their days. Llano Viejo would run into 2029 (late February if crews lose 10%), where the old pack still meets the life limit, though only just.

**Why 14 spares and not five.** The agreement wants each site 95% sure of not running out during the 16 weeks a new pack takes to arrive, without borrowing. With one pack, Double Mountain would have less than an even chance. Four gets it there.

#### What to expect from 2027 to 2036

- **During the changeover,** sites hold both kinds of pack. Keep both testers, separate bins, and never mix the two in one turbine.

- **Every year,** measure each new pack at the annual service. Expect about 17 failures a year across the four sites. Reorder the same day; a spare takes 16 weeks.

- **A second set at the hot sites.** The 12-year life is quoted at 25 °C. The ECP used the fleet average, but the hot hours do most of the damage. I expect about seven years at Rio Escondido and Double Mountain, and about eleven at the other two. Plan 222 packs at Rio Escondido from November 2033 to February 2034, and 354 at Double Mountain from June to September 2035. Yearly tests will firm up those dates.

- **Sand Hollow** stays on old and reused packs until the last turbine is down in August 2029.

#### Who needs to do what

| **By**    | **Who**           | **What**                                                                                                                            |
|-----------|-------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| July 9    | Change board      | Approve Alternative B with the 14 amendments                                                                                        |
| July 10   | Mary Flores       | Order the charger boards. They take 50 weeks. An order after mid-August delays the rollout                                          |
| July 24   | Patricia Gonzalez | Confirm the Sand Hollow removal dates in writing. If any turbine there will run past December 2029, this plan changes               |
| July 31   | Mary Flores       | Place the Kestrel order for 384 packs                                                                                               |
| August 3  | Josiah Burke      | Nordhaven’s letter (amendment 12) in hand before the production order                                                               |
| September | Vernon Brown      | Space and charging for up to about 310 old packs at year end. Battery rooms are limited to 60 each, so part must stay at Sweetwater |

## ECP-2026-0417\_SupportReview\_Workbook.xlsx

[Open the file](output/ECP-2026-0417_SupportReview_Workbook.xlsx) · Excel workbook, 428 KB

**Sheet: Summary**

| ECP-2026-0417: support review, numbers behind the memo |   |   |   |
|---|---|---|---|
| Pitch backup packs, Cross Timbers fleet. For the change board of 9 July 2026. |   |   |   |
| Answers |   |   |   |
| Question | This review | ECP Rev B | Where it comes from |
| Alternative to back | B, with amendments | B | Alternatives sheet |
| Turbines to retrofit | 352 | 412 | Four sites. Sand Hollow runs out its time on old packs |
| Old packs to order by 31 July 2026 | 384 | 192 | LastBuy sheet |
| Charger boards to replace | 369 | None | Rollout sheet, from the as-maintained list |
| First turbine | 2027-06-01 | 2027-04-05 | After the spring no-outage season |
| Last turbine, average weather | 2028-11-20 | 2028-01-28 | Rollout sheet. 1 January 2029 is the contract date |
| New packs on the shelf, all sites | 14 | 5 | Spares sheet |
| Rio Escondido | 3 | 1 |   |
| Caprock Mesa | 4 | 1 |   |
| Llano Viejo | 3 | 1 |   |
| Double Mountain | 4 | 1 |   |
| Sand Hollow | 0 | 1 | No new packs there |
| New-pack failures per turbine per year | 0.0493 | 0.008 | Failures sheet |
| New-pack failures a year, four sites | 17.3448 | 3.3 | Failures sheet |
| Packs in a second set before the end of 2036 | 576 | None | After sheet: Rio Escondido 2033 to 2034, Double Mountain 2035 |
| How to follow it |   |   |   |
| Inputs | Every assumption with its source. Change yellow cells only. |   |   |
| Rollout | Order of sites, dates, turbines per month, board and delivery checks. Change the order here. |   |   |
| LastBuy | The old-pack order, month by month, and the reuse check after May 2028. |   |   |
| Spares | Shelf quantities, new and old packs. |   |   |
| After | Second set, yearly failures and work calendar to 2036. |   |   |
| Alternatives | A, B and C against the contract. |   |   |
| Life, Failures | How heat and parts count turn the datasheets into site figures. |   |   |
| Scenarios | Slower crews, other orders, other dates. Copied results, not live. |   |   |
| Turbines, Packs, Stock | One row per turbine, pack position and stored pack. |   |   |
| CrewDays, RemovalLog, RolloutCalc | Source data and the month-by-month crew arithmetic. |   |   |
| Assumptions I made that the folder does not settle |   |   |   |
| Pack life halves for every 10 °C. Our own bench results agree with it to within half a point at every site (Life sheet). |   |   |   |
| Crew-days are the five-year average. A season 6% worse still meets the contract date in the recommended order; worse than that needs the fallback. |   |   |   |
| The first batch of boards is 60, the same as each later month. |   |   |   |
| Old-pack failures carry on at each site's rate since January 2021. A separate month-by-month simulation that let older packs fail more often gave the same 95% total (491 packs). |   |   |   |
| Reused packs are not counted in the last buy. They are a reserve until May 2028 and the only supply after it. |   |   |   |
| Sand Hollow comes down on the dates Patricia gave on 4 June. If any turbine there will still be running after 31 December 2029, the contract limits apply to it and this plan changes. |   |   |   |
| I read "does not run out" in Annex D.3.2 as always having a pack when one fails. A stricter reading adds one pack per site. |   |   |   |
| The second set of packs counts as elective work, so it also avoids March to May. |   |   |   |
| Twelve spare charger boards, five testers and five discharge sets are my judgment; the folder has no board failure history. |   |   |   |
| The dangerous-goods entry for ultracapacitors (UN 3499, Class 9, above 0.3 Wh) comes from the transport regulations, not the folder. Nordhaven and a dangerous-goods adviser should confirm the packing rules. |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |
|---|---|---|
| Yellow cells can be changed; every other sheet recalculates. Nothing else needs to be typed over. |   |   |
| Rollout | Value | Source or reason |
| First working month of the retrofit (first day) | 2027-06-01 | Annex D.4: no elective outage 1 March to 31 May, and retrofits are elective (D.4.2). Sets arrive from 1 April 2027 (ECP s.5), so June is the first usable month. |
| Retrofit crews | 2 | Crew capacity workbook. No further crews before 2029. |
| Share of the average crew-days we actually get | 1 | Assumption: 100% = the five-year average. Marcus says half the time it is a bit worse. Try 90%. |
| Crew-days per turbine, packs only | 1 | Crew capacity workbook |
| Extra crew-days where three charger boards are changed | 0.5 | Crew capacity workbook; M. Valdez 5 June |
| First month with no elective outage | 3 | Annex D.4.1 (March) |
| Last month with no elective outage | 5 | Annex D.4.1 (May) |
| First turbine sets delivered | 2027-04-01 | ECP s.5 |
| Turbine sets delivered per month | 40 | ECP s.5 |
| Charger boards | Value | Source or reason |
| Charger boards ordered | 2026-07-10 | Recommendation: the day after the vote |
| Weeks from order to first batch | 50 | M. Valdez 5 June |
| Boards per month (first batch assumed the same size) | 60 | M. Valdez 5 June; size of first batch is my assumption |
| Old pack (Kestrel KSP-216-7) rules and supply | Value | Source or reason |
| Months in service before a pack must be changed | 48 | SM-4420 7.3.1 |
| Months after manufacture a new pack may still be fitted | 18 | SM-4420 7.4.2; Kestrel PDN-26-014 |
| Month of last Kestrel production | 2026-11-30 | PDN-26-014 |
| Order multiple, packs | 24 | PDN-26-014 |
| Most Kestrel will supply, packs | 480 | PDN-26-014 |
| Start of the demand count | 2026-06-01 | Day after the as-maintained extract; stock was counted 29 May |
| Confidence used for the last buy and for spares | 0.95 | Annex D.3.2 requires 95% for spares; I used the same for the last buy |
| Lowest bench capacity for reuse, % | 85 | SM-4420 7.5.1 |
| Fewest months left on the clock for reuse | 6 | SM-4420 7.5.1 |
| Sand Hollow repower | Value | Source or reason |
| First turbine comes down | 2029-04-01 | Call notes 4 June. Please confirm in writing. |
| Turbines taken down per month, in number order | 12 | Call notes 4 June |
| New pack and alternatives (supplier datasheets) | Value | Source or reason |
| Alt B module MTBF, hours at 40 °C | 3200000 | NX-243 datasheet |
| Alt B modules per pack (any one failing stops the pack) | 6 | NX-243 datasheet, note 1 |
| Alt B life at 25 °C, years | 12 | NX-243 datasheet |
| Alt B spares lead time, weeks | 16 | NX-243 datasheet |
| Alt A failures per monobloc per year at 25 °C | 0.002 | TP216-9 datasheet |
| Alt A monoblocs per pack (any one failing stops the pack) | 18 | TP216-9 datasheet, note 1 |
| Alt A life at 20 °C, years | 10 | TP216-9 datasheet |
| Alt C pack MTBF, hours at 40 °C | 600000 | LF205-10 datasheet |
| Alt C life at 25 °C, years | 10 | LF205-10 datasheet |
| Alt C spares lead time, weeks | 20 | LF205-10 datasheet |
| Alt C stored energy per pack, kWh | 2.05 | LF205-10 datasheet |
| Lithium-ion limit per O&amp;M building, kWh | 10 | Annex D.5.1 |
| Old pack life at 20 °C, years | 8 | KSP-216-7 datasheet |
| Temperature rise that halves pack life, °C | 10 | Standard rule for lead-acid batteries and ultracapacitors; not in the datasheets. Checked against our own bench tests on the Life sheet. |
| Contract | Value | Source or reason |
| Most confirmed failures per turbine per year, each site | 0.06 | Annex D.2.1, from 1 January 2029 |
| Shortest pack life in site conditions, months | 60 | Annex D.2.2, from 1 January 2029 |
| Date both limits start | 2029-01-01 | Annex D.2 |
| End of agreement | 2036-12-31 | Annex D.1.2 |
| Hub-entry days per crew are on the CrewDays sheet. |   |   |

**Sheet: Rollout**

| Rollout order and dates |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Change the order in the yellow cells. To split a site, list it twice and give the share of its work done in each block. |   |   |   |   |   |   |   |   |   |   |
| Block | Site | Share of site done in this block | Turbines in site | Crew-days |   |   |   |   |   |   |
| 1 | Rio Escondido | 1 | 74 | 74 |   |   |   |   |   |   |
| 2 | Caprock Mesa | 1 | 96 | 131.5 |   |   |   |   |   |   |
| 3 | Llano Viejo | 1 | 64 | 84 |   |   |   |   |   |   |
| 4 | Double Mountain | 1 | 118 | 124 |   |   |   |   |   |   |
| 5 |   |   |   | 0 |   |   |   |   |   |   |
| 6 |   |   |   | 0 |   |   |   |   |   |   |
| Dates by site |   |   |   |   |   |   |   |   |   |   |
| Site | Retrofit? | Turbines | Need new boards | Boards to order | First turbine | Last turbine | Finished before the 2029 limits start? | If not finished, is the old pack still allowed on life? |   |   |
| Rio Escondido | Yes | 74 | 0 | 0 | 2027-06-01 | 2027-08-06 | Yes | No |   |   |
| Caprock Mesa | Yes | 96 | 71 | 213 | 2027-08-09 | 2028-01-10 | Yes | Yes |   |   |
| Llano Viejo | Yes | 64 | 40 | 120 | 2028-01-12 | 2028-07-26 | Yes | Yes |   |   |
| Double Mountain | Yes | 118 | 12 | 36 | 2028-07-27 | 2028-11-20 | Yes | No |   |   |
| Sand Hollow | No | 60 | 22 | 0 | Stays on old pack | Stays on old pack | Exempt: last 12 months (D.2.3) | No |   |   |
| Total retrofitted |   | 352 | 123 | 369 | Last turbine: | 2028-11-20 |   |   |   |   |
| Turbines finished by month, with supply checks |   |   |   |   |   |   |   |   |   |   |
| Month | Rio Escondido | Caprock Mesa | Llano Viejo | Double Mountain | Sand Hollow | All sites, running total | Boards needed so far | Boards delivered by the 1st | Boards OK? | Sets OK? |
| 2027-06-01 | 32 | 0 | 0 | 0 | 0 | 32 | 0 | 0 | OK | OK |
| 2027-07-01 | 34 | 0 | 0 | 0 | 0 | 66 | 0 | 60 | OK | OK |
| 2027-08-01 | 8 | 28 | 0 | 0 | 0 | 102 | 9 | 120 | OK | OK |
| 2027-09-01 | 0 | 21 | 0 | 0 | 0 | 123 | 72 | 180 | OK | OK |
| 2027-10-01 | 0 | 17 | 0 | 0 | 0 | 140 | 123 | 240 | OK | OK |
| 2027-11-01 | 0 | 16 | 0 | 0 | 0 | 156 | 171 | 300 | OK | OK |
| 2027-12-01 | 0 | 11 | 0 | 0 | 0 | 167 | 204 | 360 | OK | OK |
| 2028-01-01 | 0 | 3 | 8 | 0 | 0 | 178 | 231 | 369 | OK | OK |
| 2028-02-01 | 0 | 0 | 13 | 0 | 0 | 191 | 264 | 369 | OK | OK |
| 2028-03-01 | 0 | 0 | 0 | 0 | 0 | 191 | 264 | 369 | OK | OK |
| 2028-04-01 | 0 | 0 | 0 | 0 | 0 | 191 | 264 | 369 | OK | OK |
| 2028-05-01 | 0 | 0 | 0 | 0 | 0 | 191 | 264 | 369 | OK | OK |
| 2028-06-01 | 0 | 0 | 21 | 0 | 0 | 212 | 315 | 369 | OK | OK |
| 2028-07-01 | 0 | 0 | 22 | 6 | 0 | 240 | 336 | 369 | OK | OK |
| 2028-08-01 | 0 | 0 | 0 | 33 | 0 | 273 | 351 | 369 | OK | OK |
| 2028-09-01 | 0 | 0 | 0 | 33 | 0 | 306 | 354 | 369 | OK | OK |
| 2028-10-01 | 0 | 0 | 0 | 30 | 0 | 336 | 357 | 369 | OK | OK |
| 2028-11-01 | 0 | 0 | 0 | 16 | 0 | 352 | 369 | 369 | OK | OK |
| 2028-12-01 | 0 | 0 | 0 | 0 | 0 | 352 | 369 | 369 | OK | OK |
| 2029-01-01 | 0 | 0 | 0 | 0 | 0 | 352 | 369 | 369 | OK | OK |
| 2029-02-01 | 0 | 0 | 0 | 0 | 0 | 352 | 369 | 369 | OK | OK |
| 2029-03-01 | 0 | 0 | 0 | 0 | 0 | 352 | 369 | 369 | OK | OK |
| 2029-04-01 | 0 | 0 | 0 | 0 | 0 | 352 | 369 | 369 | OK | OK |
| 2029-05-01 | 0 | 0 | 0 | 0 | 0 | 352 | 369 | 369 | OK | OK |
| 2029-06-01 | 0 | 0 | 0 | 0 | 0 | 352 | 369 | 369 | OK | OK |
| 2029-07-01 | 0 | 0 | 0 | 0 | 0 | 352 | 369 | 369 | OK | OK |
| 2029-08-01 | 0 | 0 | 0 | 0 | 0 | 352 | 369 | 369 | OK | OK |
| 2029-09-01 | 0 | 0 | 0 | 0 | 0 | 352 | 369 | 369 | OK | OK |
| 2029-10-01 | 0 | 0 | 0 | 0 | 0 | 352 | 369 | 369 | OK | OK |
| 2029-11-01 | 0 | 0 | 0 | 0 | 0 | 352 | 369 | 369 | OK | OK |
| Blank months from March to May are the no-outage season. If a check says SHORT, the dates above are too early and the order or the board order date has to change. |   |   |   |   |   |   |   |   |   |   |

**Sheet: LastBuy**

| Last buy of the old pack |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every old pack needed until each turbine is converted or taken down, less what we already have. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. The answer |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Packs | How |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Last day a new Kestrel pack may be fitted | 2028-05-31 | 18 months after the last production month |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 48-month changes up to that day | 416 | Section 2, from the Packs sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Failures and lightning up to that day | 62.1514 | Failure rate by site x packs in service. A pack already due for its 48-month change is not counted twice |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Allowance for a bad run of failures | 12.9674 | Enough for 95% of outcomes |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total to cover | 491.119 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Less packs in store that can be fitted | -62 | Stock sheet. Leaves out over-age and quarantined packs |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Less open order | -48 | PO 4500718826, separate from the last buy |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Still to buy | 381.119 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Last buy, rounded up to full lots | 384 | Multiples of 24 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity used in section 2 | 384 | Follows the line above. Type a number over it to test another quantity, for example the 192 in the ECP |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Within the Kestrel allocation? | Yes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Packs in hand over the 95% need | 2.8812 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| First month the stock runs out (average need) | Does not run out | Section 2, with the quantity above |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What is not counted |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reused packs. Anything taken out in good order from June 2027 is a reserve on top of this number, and covers the need after the last new pack is too old to fit (section 3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If packs are left over in May 2028, fit them early at Sand Hollow (packs due there from June 2028), so they are not scrapped. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The ECP took last year's use, 10.5 packs a month for 18 months. Last year fell between two waves of 48-month changes. The next wave is at Double Mountain, August 2026 to April 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Most new packs in store at once | 307.851 | End of December 2026. Battery rooms hold 60 each (Annex D.5.2), 300 in all, so Sweetwater has to hold part of it, with a refresh charge every 90 days |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reusable packs out by 31 May 2028, good past Aug 2029 | 83 | Reserve behind the last buy. Predicted, subject to bench test |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Double Mountain: need to 30 Sept less own stock | 29.9685 | Send these from the 48 packs due 15 July. No need to borrow from Caprock Mesa, which needs its own 10 packs |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Month by month, average need |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 48-month changes |   |   |   |   |   | Failures and lightning |   |   |   |   |   | New packs |   |   |
| Month | Rio Escondido | Caprock Mesa | Llano Viejo | Double Mountain | Sand Hollow | Total | Rio Escondido | Caprock Mesa | Llano Viejo | Double Mountain | Sand Hollow | Total | Need in month | Kestrel deliveries | Open order |
| 2026-06-01 | 1 | 0 | 1 | 2 | 1 | 5 | 0.7612 | 0.3955 | 0.369 | 0.4333 | 0.096 | 2.055 | 7.055 | 0 | 0 |
| 2026-07-01 | 1 | 0 | 0 | 3 | 1 | 5 | 0.769 | 0.3955 | 0.369 | 0.4472 | 0.1003 | 2.081 | 7.081 | 0 | 48 |
| 2026-08-01 | 1 | 1 | 0 | 25 | 2 | 29 | 0.769 | 0.3955 | 0.369 | 0.4933 | 0.1003 | 2.1271 | 31.1271 | 0 | 0 |
| 2026-09-01 | 4 | 3 | 1 | 18 | 5 | 31 | 0.7806 | 0.3984 | 0.369 | 0.5947 | 0.1134 | 2.2561 | 33.2561 | 96 | 0 |
| 2026-10-01 | 3 | 3 | 0 | 18 | 5 | 29 | 0.8 | 0.4027 | 0.3711 | 0.6915 | 0.1483 | 2.4136 | 31.4136 | 96 | 0 |
| 2026-11-01 | 1 | 0 | 1 | 29 | 4 | 35 | 0.8039 | 0.4056 | 0.3711 | 0.7837 | 0.1614 | 2.5257 | 37.5257 | 96 | 0 |
| 2026-12-01 | 5 | 0 | 0 | 29 | 2 | 36 | 0.8156 | 0.4056 | 0.3732 | 0.922 | 0.1745 | 2.6908 | 38.6908 | 96 | 0 |
| 2027-01-01 | 3 | 0 | 2 | 33 | 2 | 40 | 0.8311 | 0.4056 | 0.3732 | 1.0649 | 0.1832 | 2.858 | 42.858 | 0 | 0 |
| 2027-02-01 | 1 | 1 | 0 | 15 | 10 | 27 | 0.835 | 0.407 | 0.3774 | 1.1986 | 0.2007 | 3.0186 | 30.0186 | 0 | 0 |
| 2027-03-01 | 3 | 3 | 1 | 23 | 6 | 36 | 0.8427 | 0.4099 | 0.3794 | 1.277 | 0.2443 | 3.1534 | 39.1534 | 0 | 0 |
| 2027-04-01 | 2 | 2 | 2 | 23 | 2 | 31 | 0.8505 | 0.4114 | 0.3815 | 1.383 | 0.2617 | 3.2881 | 34.2881 | 0 | 0 |
| 2027-05-01 | 1 | 0 | 1 | 5 | 3 | 10 | 0.8583 | 0.4142 | 0.3857 | 1.4568 | 0.2661 | 3.3811 | 13.3811 | 0 | 0 |
| 2027-06-01 | 0 | 0 | 1 | 2 | 4 | 7 | 0.6758 | 0.4142 | 0.3857 | 1.466 | 0.2879 | 3.2296 | 10.2296 | 0 | 0 |
| 2027-07-01 | 0 | 0 | 1 | 4 | 1 | 6 | 0.2913 | 0.4142 | 0.3878 | 1.4798 | 0.301 | 2.8741 | 8.8741 | 0 | 0 |
| 2027-08-01 | 0 | 1 | 3 | 5 | 8 | 17 | 0 | 0.381 | 0.392 | 1.5029 | 0.3228 | 2.5987 | 19.5987 | 0 | 0 |
| 2027-09-01 | 0 | 0 | 0 | 2 | 10 | 12 | 0 | 0.2511 | 0.3961 | 1.5121 | 0.3577 | 2.5171 | 14.5171 | 0 | 0 |
| 2027-10-01 | 0 | 0 | 0 | 2 | 6 | 8 | 0 | 0.1645 | 0.3961 | 1.5167 | 0.3926 | 2.47 | 10.47 | 0 | 0 |
| 2027-11-01 | 0 | 0 | 0 | 1 | 7 | 8 | 0 | 0.0909 | 0.3961 | 1.5305 | 0.4362 | 2.4538 | 10.4538 | 0 | 0 |
| 2027-12-01 | 0 | 0 | 1 | 1 | 4 | 6 | 0 | 0.039 | 0.3961 | 1.5305 | 0.4406 | 2.4062 | 8.4062 | 0 | 0 |
| 2028-01-01 | 0 | 0 | 1 | 1 | 3 | 5 | 0 | 0 | 0.392 | 1.5351 | 0.458 | 2.3851 | 7.3851 | 0 | 0 |
| 2028-02-01 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0.3127 | 1.5444 | 0.4667 | 2.3238 | 3.3238 | 0 | 0 |
| 2028-03-01 | 0 | 0 | 0 | 4 | 7 | 11 | 0 | 0 | 0.2689 | 1.5536 | 0.4798 | 2.3024 | 13.3024 | 0 | 0 |
| 2028-04-01 | 0 | 0 | 0 | 1 | 11 | 12 | 0 | 0 | 0.2689 | 1.5674 | 0.5016 | 2.338 | 14.338 | 0 | 0 |
| 2028-05-01 | 0 | 0 | 0 | 4 | 5 | 9 | 0 | 0 | 0.2689 | 1.5812 | 0.554 | 2.4042 | 11.4042 | 0 | 0 |
| 2028-06-01 | 0 | 0 | 0 | 4 | 3 | 7 | 0 | 0 | 0.2064 | 1.5997 | 0.5714 | 2.3775 | 9.3775 | 0 | 0 |
| 2028-07-01 | 0 | 0 | 0 | 4 | 12 | 16 | 0 | 0 | 0.0625 | 1.6135 | 0.5976 | 2.2737 | 18.2737 | 0 | 0 |
| 2028-08-01 | 0 | 0 | 0 | 2 | 8 | 10 | 0 | 0 | 0 | 1.3093 | 0.6543 | 1.9636 | 11.9636 | 0 | 0 |
| 2028-09-01 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0.8575 | 0.6674 | 1.5249 | 2.5249 | 0 | 0 |
| 2028-10-01 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 | 0.4564 | 0.6761 | 1.1325 | 7.1325 | 0 | 0 |
| 2028-11-01 | 0 | 0 | 0 | 0 | 3 | 3 | 0 | 0 | 0 | 0.0415 | 0.6979 | 0.7394 | 3.7394 | 0 | 0 |
| 2028-12-01 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0.7154 | 0.7154 | 1.7154 | 0 | 0 |
| 2029-01-01 | 0 | 0 | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0.7154 | 0.7154 | 2.7154 | 0 | 0 |
| 2029-02-01 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0.7285 | 0.7285 | 1.7285 | 0 | 0 |

… (24 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Spares**

| New packs to keep on each shelf |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Annex D.3.2: at least 95% sure of not running out during one lead time, each site on its own. Every failed pack is reordered the day it is used. |   |   |   |   |   |   |
| 1. Alternative B (recommended) |   |   |   |   |   |   |
|   | Rio Escondido | Caprock Mesa | Llano Viejo | Double Mountain | Total | How |
| Turbines | 74 | 96 | 64 | 118 |   |   |
| Failures expected in one lead time | 1.1189 | 1.4515 | 0.9677 | 1.7842 |   | Turbines x failures per turbine per year x lead time |
| Chance demand is 0 or fewer | 0.3266 | 0.2342 | 0.38 | 0.1679 |   | Poisson, the standard method for random failures |
| Chance demand is 1 or fewer | 0.6921 | 0.5742 | 0.7476 | 0.4676 |   |   |
| Chance demand is 2 or fewer | 0.8966 | 0.8209 | 0.9255 | 0.7349 |   |   |
| Chance demand is 3 or fewer | 0.9728 | 0.9403 | 0.9829 | 0.8938 |   |   |
| Chance demand is 4 or fewer | 0.9942 | 0.9836 | 0.9968 | 0.9647 |   |   |
| Chance demand is 5 or fewer | 0.9989 | 0.9962 | 0.9995 | 0.99 |   |   |
| Chance demand is 6 or fewer | 0.9998 | 0.9992 | 0.9999 | 0.9976 |   |   |
| Packs to hold | 3 | 4 | 3 | 4 | 14 | Smallest number that reaches the confidence level |
| Stricter reading: if "does not run out" means the shelf never reaches zero, add one pack at each site (18 in total). I read it as never failing to have a pack when one is needed. |   |   |   |   |   |   |
| Sand Hollow holds none: it stays on the old pack until its turbines come down. |   |   |   |   |   |   |
| 2. Alternative C, against the lithium limit |   |   |   |   |   |   |
|   | Rio Escondido | Caprock Mesa | Llano Viejo | Double Mountain | Total | How |
| Turbines | 74 | 96 | 64 | 118 |   |   |
| Failures expected in one lead time | 1.2432 | 1.6128 | 1.0752 | 1.9824 |   | Turbines x failures per turbine per year x lead time |
| Chance demand is 0 or fewer | 0.2885 | 0.1993 | 0.3412 | 0.1377 |   | Poisson, the standard method for random failures |
| Chance demand is 1 or fewer | 0.6471 | 0.5208 | 0.7081 | 0.4108 |   |   |
| Chance demand is 2 or fewer | 0.87 | 0.78 | 0.9054 | 0.6814 |   |   |
| Chance demand is 3 or fewer | 0.9624 | 0.9194 | 0.9761 | 0.8603 |   |   |
| Chance demand is 4 or fewer | 0.9911 | 0.9756 | 0.9951 | 0.9489 |   |   |
| Chance demand is 5 or fewer | 0.9982 | 0.9937 | 0.9991 | 0.9841 |   |   |
| Chance demand is 6 or fewer | 0.9997 | 0.9986 | 0.9999 | 0.9957 |   |   |
| Packs to hold | 3 | 4 | 3 | 5 | 15 | Smallest number that reaches the confidence level |
| Energy on the shelf, kWh | 6.15 | 8.2 | 6.15 | 10.25 |   | Annex D.5.1 counts new, returned and quarantined packs |
| Within the 10 kWh building limit? | Yes | Yes | Yes | No |   | Double Mountain cannot meet both rules at once |
| Energy with one failed pack waiting for return, kWh | 8.2 | 10.25 | 8.2 | 12.3 |   | After one failure, once its replacement arrives and before the failed pack leaves. A turbine set (3 packs) is another 6.15 kWh |
| 3. Old packs to keep on each shelf until the site is converted |   |   |   |   |   |   |
|   | Rio Escondido | Caprock Mesa | Llano Viejo | Double Mountain | Sand Hollow | How |
| Weeks to restock a site from Sweetwater | 4 |   |   |   |   | Assumption: a monthly run. Regional stock cannot be counted (D.3.2), so each site needs its own |
| Chance failures are 0 or fewer | 0.4522 | 0.682 | 0.6918 | 0.2226 | 0.4854 |   |
| Chance failures are 1 or fewer | 0.8111 | 0.943 | 0.9467 | 0.5571 | 0.8362 |   |
| Chance failures are 2 or fewer | 0.9535 | 0.993 | 0.9937 | 0.8083 | 0.963 |   |
| Chance failures are 3 or fewer | 0.9912 | 0.9993 | 0.9994 | 0.9341 | 0.9936 |   |
| Chance failures are 4 or fewer | 0.9986 | 1 | 1 | 0.9813 | 0.9991 |   |
| Chance failures are 5 or fewer | 0.9998 | 1 | 1 | 0.9955 | 0.9999 |   |
| Packs to hold for failures | 2 | 2 | 2 | 4 | 2 | On top of the packs needed for that month's 48-month changes (LastBuy sheet) |

**Sheet: After**

| What the new packs need, 2027 to 2036 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Alternative B at four sites. |   |   |   |   |   |   |   |   |   |   |   |
| 1. When the packs wear out |   |   |   |   |   |   |   |   |   |   |   |
|   | Rio Escondido | Caprock Mesa | Llano Viejo | Double Mountain | Total |   |   |   |   |   |   |
| First turbine converted | 2027-06-01 | 2027-08-09 | 2028-01-12 | 2028-07-27 |   |   |   |   |   |   |   |
| Last turbine converted | 2027-08-06 | 2028-01-10 | 2028-07-26 | 2028-11-20 |   |   |   |   |   |   |   |
| Pack life at this site, years | 6.842 | 11.1832 | 10.8676 | 6.9943 |   |   |   |   |   |   |   |
| First packs reach end of life | 2034-04-04 00:46 | 2038-10-14 16:11 | 2038-11-24 09:32 | 2035-07-25 16:28 |   |   |   |   |   |   |   |
| Last packs reach end of life | 2034-06-09 00:46 | 2039-03-17 16:11 | 2039-06-08 09:32 | 2035-11-18 16:28 |   |   |   |   |   |   |   |
| Planned second set before the agreement ends? | Yes | No | No | Yes |   |   |   |   |   |   |   |
| Packs in the second set | 222 | 0 | 0 | 354 | 576 |   |   |   |   |   |   |
| Crew-days for the second set | 74 | 0 | 0 | 118 | 192 |   |   |   |   |   |   |
| End of life is 20% loss of capacitance or doubled resistance (NX-243 datasheet). The yearly test will show the true date; plan the second set for these dates until it does. |   |   |   |   |   |   |   |   |   |   |   |
| 2. Failures to expect each year |   |   |   |   |   |   |   |   |   |   |   |
|   | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | Total |
| New packs failing, average | 2.9145 | 12.0363 | 17.3329 | 17.3329 | 17.3329 | 17.3804 | 17.3329 | 17.3329 | 17.3329 | 17.3804 | 153.709 |
| 3. Work calendar for the recommended rollout (typed in; update it if the dates above change) |   |   |   |   |   |   |   |   |   |   |   |
| When | What |   |   |   |   |   |   |   |   |   |   |
| By 1 December 2026 | Order five NX-T5 testers and five NX-DR1 discharge sets (22 weeks): one per retrofitted site, one for the crews |   |   |   |   |   |   |   |   |   |   |
| By 30 April 2027 | Service manual SM-4420 Rev H released |   |   |   |   |   |   |   |   |   |   |
| Before the first turbine at each site | Hands-on training finished, tester and discharge set on site, spares on the shelf, battery bins separated |   |   |   |   |   |   |   |   |   |   |
| June 2027 to November 2028 | Both pack types in the fleet. Keep both testers, both manuals and separate bins. Never mix types in one turbine |   |   |   |   |   |   |   |   |   |   |
| Every year from conversion | Measure capacitance and resistance of every new pack at the annual service with the NX-T5; record by serial number; compare with the life forecast above |   |   |   |   |   |   |   |   |   |   |
| As packs fail, about 17 a year | Fit a spare within 48 hours, reorder the same day (16 weeks), discharge and short the failed pack, return it through the ultracapacitor recycler |   |   |   |   |   |   |   |   |   |   |
| June 2028 to August 2029 | Keep Double Mountain and Sand Hollow going on reused old packs. Refresh charge every 90 days |   |   |   |   |   |   |   |   |   |   |
| April to August 2029 | Sand Hollow comes down. Take the old packs out before the scrap buyer takes the hubs, and send them to the lead recycler with records (Annex D.6.1) |   |   |   |   |   |   |   |   |   |   |
| Every year | Ask Nordhaven for a written end-of-production forecast; agree at least 12 months notice and a last-buy right |   |   |   |   |   |   |   |   |   |   |
| 2032 | Order decision for the second set, using five years of test results |   |   |   |   |   |   |   |   |   |   |
| November 2033 to February 2034 | Second set at Rio Escondido, 74 turbines, 222 packs, finished before the March no-outage season and the first end-of-life dates |   |   |   |   |   |   |   |   |   |   |
| June to September 2035 | Second set at Double Mountain, 118 turbines, 354 packs, oldest first |   |   |   |   |   |   |   |   |   |   |
| 2036 | Agree who takes the packs at the end of the agreement |   |   |   |   |   |   |   |   |   |   |

**Sheet: Alternatives**

| The three alternatives against the service agreement |   |   |   |   |
|---|---|---|---|---|
| Four sites that will run past 2029. Sand Hollow is left out because its turbines come down from April 2029. |   |   |   |   |
| Test | Alt A: lead battery | Alt B: ultracapacitor | Alt C: lithium | How |
| Failures per turbine per year (limit 0.06) | 0.108 | 0.0493 | 0.0438 | Failures sheet |
| Meets the failure limit? | No | Yes | Yes | Annex D.2.1 |
| Shortest pack life at the four sites, months | 48.3801 | 82.1037 | 68.4198 | Life sheet. Limit is 60 months |
| Meets the life limit at all four? | No | Yes | Yes | Annex D.2.2 |
| Charger boards to replace | 0 | 369 | 849 | SM-4420 7.2. B needs Rev E or F (soft start, 225 V). C needs Rev F (data link). A can use every revision |
| Last boards delivered | n/a | 2027-12-25 | 2028-08-25 | 50 weeks, then 60 a month |
| Retrofit crew-days needed | n/a | 413.5 | 493.5 | One crew-day a turbine, half a day more where boards change |
| Crew-days available, June 2027 to December 2028 | n/a | 448.216 | 448.216 | Recommended order, average weather: crew-days worked plus those left over after the last turbine |
| Can it finish before 1 January 2029? | No | Yes | No | A follows each pack's 48-month date, so packs fitted in January 2027 would stay until January 2031. The old pack is not allowed at Rio Escondido or Double Mountain after 2028 |
| Spares needed on the shelf at Double Mountain, packs | n/a | 4 | 5 | Spares sheet |
| Allowed in the building? | Yes | Yes | No | Annex D.5.1: 10 kWh of lithium-ion per building, counting failed packs |
| Hours a year it cannot charge, Caprock Mesa | 0 | 0 | 625 | LF205-10 blocks charging below 0 °C. No heater is available |
| Hours a year it cannot charge, Llano Viejo | 0 | 0 | 417 | As above |
| Only one alternative will be certified (ECP s.2), so A at the cool sites and B at the hot ones is not on offer. A fails the failure limit at every site in any case. |   |   |   |   |
| Alternative A is also more than a charge setting for the technicians: in 279 of 412 turbines the three packs are more than a month apart in age, and all three must be the same part number (SM-4420 7.3.3), so all three come out when the first one is due. |   |   |   |   |

**Sheet: Life**

| How long each pack lasts at each site |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every 10 °C hotter halves the life. Using the hours at each temperature, not the average, because the hot hours do most of the damage. |   |   |   |   |   |   |
| 1. Cabinet hours at each temperature (measured 1 June 2025 to 31 May 2026) |   |   |   |   |   |   |
| Band, °C | Rio Escondido | Caprock Mesa | Llano Viejo | Double Mountain | Sand Hollow | Middle of band, °C |
| -20 to -15 | 0 | 17 | 6 | 0 | 0 | -17.5 |
| -15 to -10 | 0 | 61 | 29 | 5 | 6 | -12.5 |
| -10 to -5 | 0 | 177 | 107 | 25 | 26 | -7.5 |
| -5 to 0 | 8 | 370 | 275 | 90 | 84 | -2.5 |
| 0 to 5 | 49 | 686 | 585 | 246 | 225 | 2.5 |
| 5 to 10 | 196 | 947 | 872 | 496 | 465 | 7.5 |
| 10 to 15 | 548 | 1027 | 1110 | 788 | 811 | 12.5 |
| 15 to 20 | 1035 | 1164 | 1214 | 1022 | 1027 | 17.5 |
| 20 to 25 | 1295 | 1113 | 1172 | 1193 | 1132 | 22.5 |
| 25 to 30 | 1476 | 1085 | 1134 | 1251 | 1157 | 27.5 |
| 30 to 35 | 1426 | 910 | 1001 | 1164 | 1184 | 32.5 |
| 35 to 40 | 1281 | 601 | 664 | 978 | 1012 | 37.5 |
| 40 to 45 | 845 | 361 | 372 | 731 | 769 | 42.5 |
| 45 to 50 | 426 | 162 | 156 | 469 | 505 | 47.5 |
| 50 to 55 | 140 | 60 | 51 | 208 | 233 | 52.5 |
| 55 to 60 | 31 | 15 | 12 | 70 | 91 | 57.5 |
| 60 to 65 | 4 | 4 | 0 | 20 | 27 | 62.5 |
| 65 to 70 | 0 | 0 | 0 | 4 | 6 | 67.5 |
| 2. Life by site |   |   |   |   |   |   |
|   | Rio Escondido | Caprock Mesa | Llano Viejo | Double Mountain | Sand Hollow | How |
| Average temperature, °C | 29.2437 | 19.7494 | 20.8607 | 27.0725 | 27.5828 | Hours-weighted |
| Wear speed against 20 °C | 2.4804 | 1.5175 | 1.5616 | 2.4263 | 2.5472 | 2 = life is half the 20 °C figure |
| Old pack life, months | 38.7041 | 63.2619 | 61.4765 | 39.566 | 37.6878 | Datasheet life at 20 °C divided by wear speed |
| Alt A life, months | 48.3801 | 79.0774 | 76.8457 | 49.4575 | 47.1098 | Datasheet life at 20 °C divided by wear speed |
| Alt B life, years | 6.842 | 11.1832 | 10.8676 | 6.9943 | 6.6623 | Datasheet life is at 25 °C |
| Alt C life, years | 5.7016 | 9.3194 | 9.0563 | 5.8286 | 5.5519 | Datasheet life is at 25 °C |
| Alt A: at least 60 months? | No | Yes | Yes | No | No | Annex D.2.2 |
| Alt B: at least 60 months? | Yes | Yes | Yes | Yes | Yes | Annex D.2.2 |
| Alt C: at least 60 months? | Yes | Yes | Yes | Yes | Yes | Annex D.2.2 |
| Old pack: at least 60 months? | No | Yes | Yes | No | No | Annex D.2.2. Rio Escondido and Double Mountain must be finished before 1 January 2029 |
| Hours a year below 0 °C (Alt C cannot charge) | 8 | 625 | 417 | 120 | 116 | LF205-10 datasheet: charging blocked below 0 °C |
| Hours a year above 60 °C (over Alt C limit) | 4 | 4 | 0 | 24 | 33 | LF205-10 datasheet |
| Hours a year above 65 °C (over Alt B limit) | 0 | 0 | 0 | 4 | 6 | NX-243 datasheet. Ask Nordhaven to accept this in writing |
| 3. Check of the temperature rule against our own bench tests |   |   |   |   |   |   |
|   | Rio Escondido | Caprock Mesa | Llano Viejo | Double Mountain | Sand Hollow | How |
| Capacity lost at the 48-month change, measured, % | 24.651 | 15.1826 | 15.4551 | 24.0992 | 25.0835 | Average bench result of all SCHED-48 removals since 2021 |
| Capacity lost in 48 months, predicted by the rule, % | 24.8036 | 15.175 | 15.6157 | 24.2632 | 25.4724 | 20% loss is end of life, taken as a straight line |
| Difference, points | -0.1526 | 0.0076 | -0.1606 | -0.1641 | -0.3889 | Under half a point at every site, so the rule holds for our cabinets |

**Sheet: Failures**

| Failures per turbine per year |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A pack stops when any one of its parts fails, and a turbine stops when any one of its three packs fails. The ECP counted one part per pack. |   |   |   |   |   |   |
| 1. Alternatives, from the datasheets |   |   |   |   |   |   |
|   | Alt A | Alt B | Alt C |   |   | How |
| Parts in series per pack | 18 | 6 | 1 |   |   | 18 monoblocs; 6 modules; Alt C is quoted per pack |
| Failures per part per year | 0.002 | 0.0027 | 0.0146 |   |   | Alt A at 25 °C; B and C at 40 °C, so B and C should do a little better in our cabinets and A worse at the hot sites |
| Failures per turbine per year | 0.108 | 0.0493 | 0.0438 |   |   | Three packs per turbine |
| Figure in the ECP | 0.006 | 0.008 | 0.044 |   |   | ECP s.2 |
| Within the 0.06 limit? | No | Yes | Yes |   |   | Annex D.2.1 |
| 2. Old pack, from the removal log |   |   |   |   |   |   |
|   | Rio Escondido | Caprock Mesa | Llano Viejo | Double Mountain | Sand Hollow | How |
| Turbines | 74 | 96 | 64 | 118 | 60 | As-maintained extract |
| Failed the capacity check | 34 | 14 | 14 | 49 | 24 | Jan 2021 to May 2026 |
| Fault confirmed on the bench | 19 | 11 | 10 | 50 | 24 | Jan 2021 to May 2026 |
| Lightning damage | 3 | 2 | 2 | 7 | 3 | Uses a pack, but is not a pack failure under Annex D |
| Unplanned packs used per pack per year | 0.0466 | 0.0173 | 0.025 | 0.0553 | 0.0523 | 65 months of history. Used for the last buy |
| Confirmed failures per turbine per year, last three years | 0.1261 | 0.0417 | 0.0781 | 0.1525 | 0.1611 | June 2023 to May 2026. No-fault-found removals are left out |
| 3. How close Alt B runs to the limit |   |   |   |   |   |   |
|   | Rio Escondido | Caprock Mesa | Llano Viejo | Double Mountain |   | How |
| Expected failures a year | 3.6463 | 4.7304 | 3.1536 | 5.8144 |   | Datasheet rate |
| Most allowed in a calendar year | 4 | 5 | 3 | 7 |   | 0.06 x turbines, whole failures |
| Chance of going over in any one year | 0.3024 | 0.3369 | 0.3871 | 0.2309 |   | At the datasheet rate, random variation alone. This is why I want a pack-level figure from Nordhaven |
| Same, if cooler cabinets slow failures as they slow ageing | 0.0793 | 0.0102 | 0.0365 | 0.0278 |   | Rate adjusted from 40 °C to the site with the same 10 °C rule. Plausible but not confirmed by Nordhaven |

**Sheet: Scenarios**

| What happens if an assumption changes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Results copied from this workbook with the inputs changed as shown. They do not recalculate; to repeat one, change the yellow cells on Inputs and Rollout. |   |   |   |   |   |   |
| Case | Last turbine | Double Mountain finished | Rio Escondido finished | Packs to buy at 95% | Full lots of 24 | Comment |
| Recommended: Rio Escondido, Caprock Mesa, Llano Viejo, Double Mountain | 2028-11-20 | 2028-11-20 | 2027-08-06 | 381 | 384 |   |
| Crews get 5% fewer days | 2028-12-21 | 2028-12-21 | 2027-08-10 | 383 | 384 |   |
| Crews get 6% fewer days | 2028-12-28 | 2028-12-28 | 2027-08-10 | 386 | 408 | The most slippage that still meets 1 January 2029 |
| Crews get 10% fewer days, order unchanged | 2029-02-01 | 2029-02-01 | 2027-08-13 | 390 | 408 | Double Mountain misses 1 January 2029 |
| Crews get 10% fewer days, Double Mountain moved ahead of Llano Viejo | 2029-02-26 | 2028-10-02 | 2027-08-13 | 384 | 408 | The fallback. Llano Viejo finishes 26 February 2029, where the old pack still meets the life limit |
| Crews get 20% fewer days, Double Mountain moved ahead of Llano Viejo | 2029-07-20 | 2028-11-21 | 2027-08-23 | 393 | 408 | Double Mountain still makes it |
| Last buy at 99% confidence | 2028-11-20 | 2028-11-20 | 2027-08-06 | 386 | 408 | Extra lot not needed: reused packs cover the tail |
| Boards ordered 14 August 2026 instead of 10 July | 2028-11-20 | 2028-11-20 | 2027-08-06 | 381 | 384 | Latest order date that passes the board check |
| Sand Hollow added at the end | 2029-02-23 | 2028-11-20 | 2027-08-06 | 383 | 384 | Crews would be fitting packs weeks before the turbines come down |
| ECP order, all five sites, with real crew-days and the spring ban | 2029-06-11 | 2027-09-20 | 2028-12-11 | 511 | 528 | Rio Escondido has weeks to spare; need is above the 480 Kestrel will supply |
| Every possible order of the four sites, smallest last buy first |   |   |   |   |   |   |
| Order | Last turbine | Double Mountain finished | Rio Escondido finished | Packs to buy at 95% | Full lots of 24 | Charger boards arrive in time? |
| Rio Escondido, Caprock Mesa, Llano Viejo, Double Mountain | 2028-11-20 | 2028-11-20 | 2027-08-06 | 381 | 384 | Yes |
| Rio Escondido, Caprock Mesa, Double Mountain, Llano Viejo | 2028-11-21 | 2028-08-18 | 2027-08-06 | 377 | 384 | Yes |
| Caprock Mesa, Rio Escondido, Llano Viejo, Double Mountain | 2028-11-07 | 2028-11-07 | 2027-12-21 | 464 | 480 | No |
| Caprock Mesa, Rio Escondido, Double Mountain, Llano Viejo | 2028-11-03 | 2028-08-07 | 2027-12-21 | 461 | 480 | No |
| Rio Escondido, Llano Viejo, Caprock Mesa, Double Mountain | 2028-12-04 | 2028-12-04 | 2027-08-06 | 493 | 504 | Yes |
| Rio Escondido, Double Mountain, Llano Viejo, Caprock Mesa | 2028-11-13 | 2027-12-06 | 2027-08-06 | 500 | 504 | Yes |
| Rio Escondido, Double Mountain, Caprock Mesa, Llano Viejo | 2028-12-01 | 2027-12-06 | 2027-08-06 | 498 | 504 | Yes |
| Caprock Mesa, Llano Viejo, Rio Escondido, Double Mountain | 2028-11-17 | 2028-11-17 | 2028-07-24 | 522 | 528 | No |
| Llano Viejo, Caprock Mesa, Rio Escondido, Double Mountain | 2028-11-27 | 2028-11-27 | 2028-07-31 | 519 | 528 | No |
| Caprock Mesa, Llano Viejo, Double Mountain, Rio Escondido | 2028-11-27 | 2028-09-08 | 2028-11-27 | 522 | 528 | No |
| Llano Viejo, Caprock Mesa, Double Mountain, Rio Escondido | 2028-12-04 | 2028-09-15 | 2028-12-04 | 518 | 528 | No |
| Caprock Mesa, Double Mountain, Llano Viejo, Rio Escondido | 2028-11-08 | 2028-02-29 | 2028-11-08 | 512 | 528 | No |
| Rio Escondido, Llano Viejo, Double Mountain, Caprock Mesa | 2028-11-03 | 2028-07-03 | 2027-08-06 | 508 | 528 | Yes |
| Double Mountain, Caprock Mesa, Llano Viejo, Rio Escondido | 2028-12-11 | 2027-09-20 | 2028-12-11 | 509 | 528 | No |
| Caprock Mesa, Double Mountain, Rio Escondido, Llano Viejo | 2028-11-02 | 2028-02-29 | 2028-08-07 | 510 | 528 | No |
| Double Mountain, Caprock Mesa, Rio Escondido, Llano Viejo | 2028-12-20 | 2027-09-20 | 2028-09-04 | 507 | 528 | No |
| Llano Viejo, Rio Escondido, Caprock Mesa, Double Mountain | 2028-12-07 | 2028-12-07 | 2027-11-09 | 562 | 576 | No |
| Llano Viejo, Rio Escondido, Double Mountain, Caprock Mesa | 2028-11-10 | 2028-07-05 | 2027-11-09 | 560 | 576 | No |
| Double Mountain, Rio Escondido, Llano Viejo, Caprock Mesa | 2028-11-15 | 2027-09-20 | 2027-12-08 | 563 | 576 | No |
| Double Mountain, Rio Escondido, Caprock Mesa, Llano Viejo | 2028-12-04 | 2027-09-20 | 2027-12-08 | 560 | 576 | No |
| Llano Viejo, Double Mountain, Rio Escondido, Caprock Mesa | 2028-10-26 | 2027-12-30 | 2028-06-26 | 631 | 648 | No |
| Llano Viejo, Double Mountain, Caprock Mesa, Rio Escondido | 2028-11-22 | 2027-12-30 | 2028-11-22 | 635 | 648 | No |
| Double Mountain, Llano Viejo, Caprock Mesa, Rio Escondido | 2028-12-04 | 2027-09-20 | 2028-12-04 | 629 | 648 | No |
| Double Mountain, Llano Viejo, Rio Escondido, Caprock Mesa | 2028-11-17 | 2027-09-20 | 2028-07-10 | 628 | 648 | No |
| Only the first two orders need less than the 480 packs Kestrel will supply and have boards in time. The second needs about 50 more pack changes from reused stock at Llano Viejo, so I keep it as the fallback. |   |   |   |   |   |   |

**Sheet: Turbines**

| Turbines: board revision, work order and date the old packs come out |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Work sequence (yellow) is the order inside each site: earliest 48-month date first; at Caprock Mesa, turbines that need no new boards go first. |   |   |   |   |   |   |   |   |   |   |   |
| Turbine | Site | Charger board | Firmware now | Earliest pack change due from June 2027 | Work sequence in site | Crew-days | Crew-days in site so far | Retrofit? | Month number | Retrofit date | Old packs leave service |
| RE-062 | Rio Escondido | Rev E | 5.2.1 | 2027-06-02 | 1 | 1 | 1 | Yes | 1 | 2027-06-01 | 2027-06-01 |
| RE-001 | Rio Escondido | Rev E | 5.2.1 | 2027-06-07 | 2 | 1 | 2 | Yes | 1 | 2027-06-02 | 2027-06-02 |
| RE-022 | Rio Escondido | Rev E | 5.2.1 | 2027-06-09 | 3 | 1 | 3 | Yes | 1 | 2027-06-03 | 2027-06-03 |
| RE-028 | Rio Escondido | Rev E | 5.2.1 | 2027-06-14 | 4 | 1 | 4 | Yes | 1 | 2027-06-04 | 2027-06-04 |
| RE-065 | Rio Escondido | Rev E | 5.2.1 | 2027-06-16 | 5 | 1 | 5 | Yes | 1 | 2027-06-07 | 2027-06-07 |
| RE-002 | Rio Escondido | Rev E | 5.2.1 | 2027-06-23 | 6 | 1 | 6 | Yes | 1 | 2027-06-07 | 2027-06-07 |
| RE-003 | Rio Escondido | Rev E | 5.2.1 | 2027-06-29 | 7 | 1 | 7 | Yes | 1 | 2027-06-07 | 2027-06-07 |
| RE-005 | Rio Escondido | Rev E | 5.2.1 | 2027-06-30 | 8 | 1 | 8 | Yes | 1 | 2027-06-08 | 2027-06-08 |
| RE-006 | Rio Escondido | Rev F | 5.2.3 | 2027-07-05 | 9 | 1 | 9 | Yes | 1 | 2027-06-09 | 2027-06-09 |
| RE-057 | Rio Escondido | Rev F | 5.2.3 | 2027-07-06 | 10 | 1 | 10 | Yes | 1 | 2027-06-10 | 2027-06-10 |
| RE-004 | Rio Escondido | Rev E | 5.2.1 | 2027-07-18 | 11 | 1 | 11 | Yes | 1 | 2027-06-11 | 2027-06-11 |
| RE-009 | Rio Escondido | Rev E | 5.2.1 | 2027-07-19 | 12 | 1 | 12 | Yes | 1 | 2027-06-14 | 2027-06-14 |
| RE-012 | Rio Escondido | Rev E | 5.2.1 | 2027-07-20 | 13 | 1 | 13 | Yes | 1 | 2027-06-14 | 2027-06-14 |
| RE-007 | Rio Escondido | Rev E | 5.2.1 | 2027-07-24 | 14 | 1 | 14 | Yes | 1 | 2027-06-14 | 2027-06-14 |
| RE-008 | Rio Escondido | Rev F | 5.2.3 | 2027-07-26 | 15 | 1 | 15 | Yes | 1 | 2027-06-15 | 2027-06-15 |
| RE-011 | Rio Escondido | Rev E | 5.2.1 | 2027-07-31 | 16 | 1 | 16 | Yes | 1 | 2027-06-15 | 2027-06-15 |
| RE-064 | Rio Escondido | Rev F | 5.2.3 | 2027-08-04 | 17 | 1 | 17 | Yes | 1 | 2027-06-16 | 2027-06-16 |
| RE-013 | Rio Escondido | Rev F | 5.2.3 | 2027-08-09 | 18 | 1 | 18 | Yes | 1 | 2027-06-17 | 2027-06-17 |
| RE-014 | Rio Escondido | Rev E | 5.2.1 | 2027-08-11 | 19 | 1 | 19 | Yes | 1 | 2027-06-18 | 2027-06-18 |
| RE-019 | Rio Escondido | Rev E | 5.2.1 | 2027-08-14 | 20 | 1 | 20 | Yes | 1 | 2027-06-21 | 2027-06-21 |
| RE-050 | Rio Escondido | Rev F | 5.2.3 | 2027-08-14 | 21 | 1 | 21 | Yes | 1 | 2027-06-21 | 2027-06-21 |
| RE-017 | Rio Escondido | Rev E | 5.2.1 | 2027-08-21 | 22 | 1 | 22 | Yes | 1 | 2027-06-21 | 2027-06-21 |
| RE-018 | Rio Escondido | Rev E | 5.2.1 | 2027-08-22 | 23 | 1 | 23 | Yes | 1 | 2027-06-22 | 2027-06-22 |
| RE-020 | Rio Escondido | Rev F | 5.2.3 | 2027-08-22 | 24 | 1 | 24 | Yes | 1 | 2027-06-23 | 2027-06-23 |
| RE-016 | Rio Escondido | Rev E | 5.2.1 | 2027-08-25 | 25 | 1 | 25 | Yes | 1 | 2027-06-24 | 2027-06-24 |
| RE-021 | Rio Escondido | Rev E | 5.2.1 | 2027-08-25 | 26 | 1 | 26 | Yes | 1 | 2027-06-25 | 2027-06-25 |
| RE-023 | Rio Escondido | Rev F | 5.2.3 | 2027-08-25 | 27 | 1 | 27 | Yes | 1 | 2027-06-28 | 2027-06-28 |
| RE-024 | Rio Escondido | Rev E | 5.2.1 | 2027-09-01 | 28 | 1 | 28 | Yes | 1 | 2027-06-28 | 2027-06-28 |
| RE-026 | Rio Escondido | Rev E | 5.2.1 | 2027-09-07 | 29 | 1 | 29 | Yes | 1 | 2027-06-28 | 2027-06-28 |
| RE-027 | Rio Escondido | Rev E | 5.2.1 | 2027-09-07 | 30 | 1 | 30 | Yes | 1 | 2027-06-29 | 2027-06-29 |
| RE-029 | Rio Escondido | Rev F | 5.2.3 | 2027-09-15 | 31 | 1 | 31 | Yes | 1 | 2027-06-30 | 2027-06-30 |
| RE-030 | Rio Escondido | Rev E | 5.2.1 | 2027-09-15 | 32 | 1 | 32 | Yes | 1 | 2027-06-30 | 2027-06-30 |
| RE-032 | Rio Escondido | Rev E | 5.2.1 | 2027-09-20 | 33 | 1 | 33 | Yes | 2 | 2027-07-01 | 2027-07-01 |
| RE-031 | Rio Escondido | Rev E | 5.2.1 | 2027-09-22 | 34 | 1 | 34 | Yes | 2 | 2027-07-02 | 2027-07-02 |
| RE-033 | Rio Escondido | Rev E | 5.2.1 | 2027-09-29 | 35 | 1 | 35 | Yes | 2 | 2027-07-05 | 2027-07-05 |
| RE-056 | Rio Escondido | Rev E | 5.2.1 | 2027-09-29 | 36 | 1 | 36 | Yes | 2 | 2027-07-05 | 2027-07-05 |
| RE-035 | Rio Escondido | Rev F | 5.2.3 | 2027-10-04 | 37 | 1 | 37 | Yes | 2 | 2027-07-05 | 2027-07-05 |
| RE-034 | Rio Escondido | Rev F | 5.2.3 | 2027-10-06 | 38 | 1 | 38 | Yes | 2 | 2027-07-06 | 2027-07-06 |
| RE-036 | Rio Escondido | Rev F | 5.2.3 | 2027-10-13 | 39 | 1 | 39 | Yes | 2 | 2027-07-07 | 2027-07-07 |
| RE-037 | Rio Escondido | Rev F | 5.2.3 | 2027-10-13 | 40 | 1 | 40 | Yes | 2 | 2027-07-07 | 2027-07-07 |
| RE-038 | Rio Escondido | Rev E | 5.2.1 | 2027-10-26 | 41 | 1 | 41 | Yes | 2 | 2027-07-08 | 2027-07-08 |
| RE-070 | Rio Escondido | Rev E | 5.2.1 | 2027-10-26 | 42 | 1 | 42 | Yes | 2 | 2027-07-09 | 2027-07-09 |
| RE-039 | Rio Escondido | Rev E | 5.2.1 | 2027-11-01 | 43 | 1 | 43 | Yes | 2 | 2027-07-12 | 2027-07-12 |
| RE-042 | Rio Escondido | Rev F | 5.2.3 | 2027-11-03 | 44 | 1 | 44 | Yes | 2 | 2027-07-12 | 2027-07-12 |
| RE-040 | Rio Escondido | Rev E | 5.2.1 | 2027-11-09 | 45 | 1 | 45 | Yes | 2 | 2027-07-12 | 2027-07-12 |
| RE-041 | Rio Escondido | Rev F | 5.2.3 | 2027-11-15 | 46 | 1 | 46 | Yes | 2 | 2027-07-13 | 2027-07-13 |
| RE-043 | Rio Escondido | Rev E | 5.2.1 | 2027-11-17 | 47 | 1 | 47 | Yes | 2 | 2027-07-13 | 2027-07-13 |
| RE-059 | Rio Escondido | Rev F | 5.2.3 | 2027-11-17 | 48 | 1 | 48 | Yes | 2 | 2027-07-14 | 2027-07-14 |
| RE-045 | Rio Escondido | Rev E | 5.2.1 | 2027-11-20 | 49 | 1 | 49 | Yes | 2 | 2027-07-15 | 2027-07-15 |
| RE-044 | Rio Escondido | Rev E | 5.2.1 | 2027-11-23 | 50 | 1 | 50 | Yes | 2 | 2027-07-16 | 2027-07-16 |
| RE-046 | Rio Escondido | Rev F | 5.2.3 | 2027-11-29 | 51 | 1 | 51 | Yes | 2 | 2027-07-19 | 2027-07-19 |
| RE-048 | Rio Escondido | Rev E | 5.2.1 | 2027-12-11 | 52 | 1 | 52 | Yes | 2 | 2027-07-19 | 2027-07-19 |
| RE-049 | Rio Escondido | Rev E | 5.2.1 | 2027-12-11 | 53 | 1 | 53 | Yes | 2 | 2027-07-19 | 2027-07-19 |
| RE-047 | Rio Escondido | Rev F | 5.2.3 | 2027-12-18 | 54 | 1 | 54 | Yes | 2 | 2027-07-19 | 2027-07-19 |
| RE-052 | Rio Escondido | Rev E | 5.2.1 | 2027-12-25 | 55 | 1 | 55 | Yes | 2 | 2027-07-20 | 2027-07-20 |
| RE-051 | Rio Escondido | Rev E | 5.2.1 | 2027-12-26 | 56 | 1 | 56 | Yes | 2 | 2027-07-21 | 2027-07-21 |
| RE-053 | Rio Escondido | Rev F | 5.2.3 | 2028-01-01 | 57 | 1 | 57 | Yes | 2 | 2027-07-22 | 2027-07-22 |

… (355 more rows in the original file)

**Sheet: Packs**

| Old packs in service: 1,236 positions |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per position. A pack whose 48-month date falls before its turbine leaves the old pack must be changed once more for an old pack. |   |   |   |   |   |   |   |   |   |   |   |   |
| Turbine | Site | Axis | Serial | Installed | 48-month date | Old packs leave service | Changed for another old pack? (1 = yes) | Start of last clock | Months on clock when removed | Predicted capacity then, % | Fit for reuse? (1 = yes) | Clock runs out |
| DM-001 | Double Mountain | A | K7-2318722 | 2023-01-02 | 2027-01-02 | 2028-09-27 | 1 | 2027-01-02 | 20.8296 | 89.471 | 1 | 2031-01-02 |
| DM-001 | Double Mountain | B | K7-2521803 | 2025-08-29 | 2029-08-29 | 2028-09-27 | 0 | 2025-08-29 | 36.961 | 81.3168 | 0 | 2029-08-29 |
| DM-001 | Double Mountain | C | K7-2218140 | 2022-07-12 | 2026-07-12 | 2028-09-27 | 1 | 2026-07-12 | 26.5462 | 86.5813 | 1 | 2030-07-12 |
| DM-002 | Double Mountain | A | K7-2521413 | 2025-01-01 | 2029-01-01 | 2028-09-04 | 0 | 2025-01-01 | 44.0903 | 77.713 | 0 | 2029-01-01 |
| DM-002 | Double Mountain | B | K7-2521821 | 2025-09-10 | 2029-09-10 | 2028-09-04 | 0 | 2025-09-10 | 35.8111 | 81.8981 | 0 | 2029-09-10 |
| DM-002 | Double Mountain | C | K7-2521683 | 2025-05-02 | 2029-05-02 | 2028-09-04 | 0 | 2025-05-02 | 40.115 | 79.7225 | 0 | 2029-05-02 |
| DM-003 | Double Mountain | A | K7-2521858 | 2025-10-10 | 2029-10-10 | 2028-09-13 | 0 | 2025-10-10 | 35.1211 | 82.2468 | 0 | 2029-10-10 |
| DM-003 | Double Mountain | B | K7-2218154 | 2022-07-22 | 2026-07-22 | 2028-09-13 | 1 | 2026-07-22 | 25.7577 | 86.9799 | 1 | 2030-07-22 |
| DM-003 | Double Mountain | C | K7-2521606 | 2025-03-12 | 2029-03-12 | 2028-09-13 | 0 | 2025-03-12 | 42.0862 | 78.7261 | 0 | 2029-03-12 |
| DM-004 | Double Mountain | A | K7-2420481 | 2024-05-15 | 2028-05-15 | 2028-08-18 | 1 | 2028-05-15 | 3.1211 | 98.4223 | 1 | 2032-05-15 |
| DM-004 | Double Mountain | B | K7-2218203 | 2022-08-18 | 2026-08-18 | 2028-08-18 | 1 | 2026-08-18 | 24.0164 | 87.8601 | 1 | 2030-08-18 |
| DM-004 | Double Mountain | C | K7-2218201 | 2022-08-17 | 2026-08-17 | 2028-08-18 | 1 | 2026-08-17 | 24.0493 | 87.8435 | 1 | 2030-08-17 |
| DM-005 | Double Mountain | A | K7-2521784 | 2025-08-14 | 2029-08-14 | 2028-09-25 | 0 | 2025-08-14 | 37.3881 | 81.1009 | 0 | 2029-08-14 |
| DM-005 | Double Mountain | B | K7-2622021 | 2026-03-06 | 2030-03-06 | 2028-09-25 | 0 | 2026-03-06 | 30.6858 | 84.4888 | 0 | 2030-03-06 |
| DM-005 | Double Mountain | C | K7-2218157 | 2022-08-02 | 2026-08-02 | 2028-09-25 | 1 | 2026-08-02 | 25.7906 | 86.9633 | 1 | 2030-08-02 |
| DM-006 | Double Mountain | A | K7-2218175 | 2022-08-10 | 2026-08-10 | 2028-07-31 | 1 | 2026-08-10 | 23.6879 | 88.0261 | 1 | 2030-08-10 |
| DM-006 | Double Mountain | B | K7-2521908 | 2025-11-21 | 2029-11-21 | 2028-07-31 | 0 | 2025-11-21 | 32.2957 | 83.675 | 0 | 2029-11-21 |
| DM-006 | Double Mountain | C | K7-2319316 | 2023-07-25 | 2027-07-25 | 2028-07-31 | 1 | 2027-07-25 | 12.2218 | 93.8221 | 1 | 2031-07-25 |
| DM-007 | Double Mountain | A | K7-2218179 | 2022-08-12 | 2026-08-12 | 2028-08-07 | 1 | 2026-08-12 | 23.8522 | 87.9431 | 1 | 2030-08-12 |
| DM-007 | Double Mountain | B | K7-2218191 | 2022-08-16 | 2026-08-16 | 2028-08-07 | 1 | 2026-08-16 | 23.7207 | 88.0095 | 1 | 2030-08-16 |
| DM-007 | Double Mountain | C | K7-2319494 | 2023-09-15 | 2027-09-15 | 2028-08-07 | 1 | 2027-09-15 | 10.7433 | 94.5694 | 1 | 2031-09-15 |
| DM-008 | Double Mountain | A | K7-2218171 | 2022-08-09 | 2026-08-09 | 2028-10-18 | 1 | 2026-08-09 | 26.3162 | 86.6976 | 1 | 2030-08-09 |
| DM-008 | Double Mountain | B | K7-2218232 | 2022-08-24 | 2026-08-24 | 2028-10-18 | 1 | 2026-08-24 | 25.8234 | 86.9467 | 1 | 2030-08-24 |
| DM-008 | Double Mountain | C | K7-2218193 | 2022-08-16 | 2026-08-16 | 2028-10-18 | 1 | 2026-08-16 | 26.0862 | 86.8138 | 1 | 2030-08-16 |
| DM-009 | Double Mountain | A | K7-2218172 | 2022-08-09 | 2026-08-09 | 2028-10-19 | 1 | 2026-08-09 | 26.3491 | 86.681 | 1 | 2030-08-09 |
| DM-009 | Double Mountain | B | K7-2218209 | 2022-08-19 | 2026-08-19 | 2028-10-19 | 1 | 2026-08-19 | 26.0205 | 86.847 | 1 | 2030-08-19 |
| DM-009 | Double Mountain | C | K7-2218181 | 2022-08-12 | 2026-08-12 | 2028-10-19 | 1 | 2026-08-12 | 26.2505 | 86.7308 | 1 | 2030-08-12 |
| DM-010 | Double Mountain | A | K7-2218165 | 2022-08-05 | 2026-08-05 | 2028-09-28 | 1 | 2026-08-05 | 25.7906 | 86.9633 | 1 | 2030-08-05 |
| DM-010 | Double Mountain | B | K7-2521809 | 2025-09-01 | 2029-09-01 | 2028-09-28 | 0 | 2025-09-01 | 36.8953 | 81.35 | 0 | 2029-09-01 |
| DM-010 | Double Mountain | C | K7-2521836 | 2025-09-16 | 2029-09-16 | 2028-09-28 | 0 | 2025-09-16 | 36.4025 | 81.5991 | 0 | 2029-09-16 |
| DM-011 | Double Mountain | A | K7-2521421 | 2025-01-03 | 2029-01-03 | 2028-09-04 | 0 | 2025-01-03 | 44.0246 | 77.7462 | 0 | 2029-01-03 |
| DM-011 | Double Mountain | B | K7-2218212 | 2022-08-19 | 2026-08-19 | 2028-09-04 | 1 | 2026-08-19 | 24.5421 | 87.5944 | 1 | 2030-08-19 |
| DM-011 | Double Mountain | C | K7-2218247 | 2022-08-29 | 2026-08-29 | 2028-09-04 | 1 | 2026-08-29 | 24.2136 | 87.7604 | 1 | 2030-08-29 |
| DM-012 | Double Mountain | A | K7-2218185 | 2022-08-12 | 2026-08-12 | 2028-09-21 | 1 | 2026-08-12 | 25.3306 | 87.1958 | 1 | 2030-08-12 |
| DM-012 | Double Mountain | B | K7-2521742 | 2025-07-07 | 2029-07-07 | 2028-09-21 | 0 | 2025-07-07 | 38.5051 | 80.5363 | 0 | 2029-07-07 |
| DM-012 | Double Mountain | C | K7-2218205 | 2022-08-18 | 2026-08-18 | 2028-09-21 | 1 | 2026-08-18 | 25.1335 | 87.2954 | 1 | 2030-08-18 |
| DM-013 | Double Mountain | A | K7-2521800 | 2025-08-28 | 2029-08-28 | 2028-09-26 | 0 | 2025-08-28 | 36.961 | 81.3168 | 0 | 2029-08-28 |
| DM-013 | Double Mountain | B | K7-2521818 | 2025-09-09 | 2029-09-09 | 2028-09-26 | 0 | 2025-09-09 | 36.5667 | 81.5161 | 0 | 2029-09-09 |
| DM-013 | Double Mountain | C | K7-2218242 | 2022-08-26 | 2026-08-26 | 2028-09-26 | 1 | 2026-08-26 | 25.0349 | 87.3452 | 1 | 2030-08-26 |
| DM-014 | Double Mountain | A | K7-2622012 | 2026-03-02 | 2030-03-02 | 2028-10-12 | 0 | 2026-03-02 | 31.3758 | 84.14 | 0 | 2030-03-02 |
| DM-014 | Double Mountain | B | K7-2218221 | 2022-08-22 | 2026-08-22 | 2028-10-12 | 1 | 2026-08-22 | 25.692 | 87.0131 | 1 | 2030-08-22 |
| DM-014 | Double Mountain | C | K7-2218266 | 2022-09-05 | 2026-09-05 | 2028-10-12 | 1 | 2026-09-05 | 25.232 | 87.2456 | 1 | 2030-09-05 |
| DM-015 | Double Mountain | A | K7-2218237 | 2022-08-24 | 2026-08-24 | 2028-09-18 | 1 | 2026-08-24 | 24.8378 | 87.4449 | 1 | 2030-08-24 |
| DM-015 | Double Mountain | B | K7-2521693 | 2025-05-07 | 2029-05-07 | 2028-09-18 | 0 | 2025-05-07 | 40.4107 | 79.573 | 0 | 2029-05-07 |
| DM-015 | Double Mountain | C | K7-2218226 | 2022-08-23 | 2026-08-23 | 2028-09-18 | 1 | 2026-08-23 | 24.8706 | 87.4283 | 1 | 2030-08-23 |
| DM-016 | Double Mountain | A | K7-2622003 | 2026-02-18 | 2030-02-18 | 2028-08-28 | 0 | 2026-02-18 | 30.2916 | 84.6881 | 0 | 2030-02-18 |
| DM-016 | Double Mountain | B | K7-2218289 | 2022-09-13 | 2026-09-13 | 2028-08-28 | 1 | 2026-09-13 | 23.4908 | 88.1258 | 1 | 2030-09-13 |
| DM-016 | Double Mountain | C | K7-2420769 | 2024-07-19 | 2028-07-19 | 2028-08-28 | 1 | 2028-07-19 | 1.3142 | 99.3357 | 1 | 2032-07-19 |
| DM-017 | Double Mountain | A | K7-2421348 | 2024-12-06 | 2028-12-06 | 2028-09-01 | 0 | 2024-12-06 | 44.846 | 77.3311 | 0 | 2028-12-06 |
| DM-017 | Double Mountain | B | K7-2218214 | 2022-08-19 | 2026-08-19 | 2028-09-01 | 1 | 2026-08-19 | 24.4435 | 87.6442 | 1 | 2030-08-19 |
| DM-017 | Double Mountain | C | K7-2318984 | 2023-03-07 | 2027-03-07 | 2028-09-01 | 1 | 2027-03-07 | 17.8727 | 90.9656 | 1 | 2031-03-07 |
| DM-018 | Double Mountain | A | K7-2521872 | 2025-10-24 | 2029-10-24 | 2028-08-01 | 0 | 2025-10-24 | 33.2485 | 83.1934 | 0 | 2029-10-24 |
| DM-018 | Double Mountain | B | K7-2319365 | 2023-08-11 | 2027-08-11 | 2028-08-01 | 1 | 2027-08-11 | 11.6961 | 94.0878 | 1 | 2031-08-11 |
| DM-018 | Double Mountain | C | K7-2218261 | 2022-09-01 | 2026-09-01 | 2028-08-01 | 1 | 2026-09-01 | 22.9979 | 88.3749 | 1 | 2030-09-01 |
| DM-019 | Double Mountain | A | K7-2521672 | 2025-04-18 | 2029-04-18 | 2028-09-14 | 0 | 2025-04-18 | 40.9035 | 79.3239 | 0 | 2029-04-18 |
| DM-019 | Double Mountain | B | K7-2521861 | 2025-10-20 | 2029-10-20 | 2028-09-14 | 0 | 2025-10-20 | 34.8255 | 82.3963 | 0 | 2029-10-20 |
| DM-019 | Double Mountain | C | K7-2521787 | 2025-08-18 | 2029-08-18 | 2028-09-14 | 0 | 2025-08-18 | 36.8953 | 81.35 | 0 | 2029-08-18 |

… (1,179 more rows in the original file)

… (4 more sheets in the original file: Stock, CrewDays, RolloutCalc, RemovalLog)
