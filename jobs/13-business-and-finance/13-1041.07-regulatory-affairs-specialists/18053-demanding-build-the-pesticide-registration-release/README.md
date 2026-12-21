# Build the pesticide registration release database

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Regulatory Affairs Specialists](../README.md) › demanding assignment for O\*NET task 18053

> **O\*NET task:** Compile and maintain regulatory documentation databases or systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a product registration database from source documents, decide what may ship where, review past shipments, and brief the owner. |
|:---|:---|
| Employer (invented) | Enoree Finishing Products, Inc., Greenville, SC |
| To hand over | Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 38) |
| Left for a person after the AI | **15 minutes**, so 99.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Regina Young, VP Operations, Enoree Finishing Products <regina.young@enoreefinishing.com>  
> **To:** Regulatory Affairs <regulatory@enoreefinishing.com>  
> **Date:** Friday, February 13, 2026, 9:20 AM  
> **Subject:** FW: Order release cutover, need your two tables
>
> See Ethan below. I need this by end of day Tuesday, February 17. Margaret Powell and I sit down with it Wednesday morning.
>
> Marilyn's tracker is all we have and I won't load it into a system nobody can override. Build the registration database fresh from the source documents. The tracker is there for background.
>
> Two files:
>
> 1. **Registration database, .xlsx.** Our EPA registrations, label versions, distributor products and state registrations, every record showing the file and page it came from. In the same workbook:
>    - Ethan's two load tabs, per his spec
>    - every open order line: ship as allocated, ship with a change (say what), or hold, and why
>    - customer shipments since July 1, checked the same way, listing any that shouldn't have gone and why, with a count and dollar total
>    - a calendar of what's due to EPA and the states from now through February 2027
>
> 2. **Memo to me, .docx, two pages at most.** What stops, what can still move and how, and what we do first, with names and dates. Cover Ruben's label plan and what we tell Clyde. Margaret owns the company and doesn't know the regulations, so write it for her.
>
> A wrong Y puts us in front of EPA or a state. A wrong N costs us a customer. I want neither.
>
> Everything is in the folder. If the documents don't settle something, say so and tell me what you assumed.
>
> Regina
>
> ---
>
> **From:** Ethan Mendez <ethan@mendezsystems.com>  
> **Sent:** Thursday, February 12, 2026, 4:18 PM  
> **To:** Regina Young  
> **Subject:** Order release cutover, need your two tables
>
> Regina,
>
> Cutover is Monday, February 23. I need GATE_ITEM_STATE and GATE_LOT filled in to the attached spec (rev 3), as of that date. I load Thursday night and test Friday.
>
> I pulled the item master, lot master, open orders and shipments this afternoon. They're in the folder with the scans from Marilyn's cabinet.
>
> Once it's live, the system believes whatever is in those tabs.
>
> Ethan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EPA\_correspondence\_file.pdf](inputs/EPA_correspondence_file.pdf) · PDF, 98 KB · marked "simulated" for this repository
- [ERP\_order\_release\_load\_spec\_rev3.docx](inputs/ERP_order_release_load_spec_rev3.docx) · Word document, 37 KB
- [Printed\_label\_proofs.pdf](inputs/Printed_label_proofs.pdf) · PDF, 81 KB
- [RE\_Fabri-Stat\_labels\_and\_Haw\_Creek.eml](inputs/RE_Fabri-Stat_labels_and_Haw_Creek.eml) · email, 2 KB
- [Reg\_Tracker\_v14.xlsx](inputs/Reg_Tracker_v14.xlsx) · Excel workbook, 11 KB
- [State\_registration\_binder.pdf](inputs/State_registration_binder.pdf) · PDF, 85 KB · marked "simulated" for this repository
- [Supplemental\_distribution\_8570-5.pdf](inputs/Supplemental_distribution_8570-5.pdf) · PDF, 9 KB
- [item\_master.csv](inputs/item_master.csv) · CSV table, 2 KB
- [lot\_master\_2026-02-12.csv](inputs/lot_master_2026-02-12.csv) · CSV table, 5 KB
- [open\_orders\_2026-02-12.csv](inputs/open_orders_2026-02-12.csv) · CSV table, 2 KB
- [shipments\_2025-07-01\_to\_2026-02-12.csv](inputs/shipments_2025-07-01_to_2026-02-12.csv) · CSV table, 35 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Enoree\_Registration\_Database.xlsx](output/Enoree_Registration_Database.xlsx) · Excel workbook, 136 KB
- [Memo\_to\_Regina\_Young.docx](output/Memo_to_Regina_Young.docx) · Word document, 40 KB

Memo\_to\_Regina\_Young.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Regina_Young.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Regina_Young.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Regina,
>
> The registration workbook and the two-page memo are done. Ethan's two tabs follow rev 3: 496 item and state rows, and 46 lot rows.
>
> **Haw Creek needs action Wednesday.** Don't do it Ruben's way.
> - **The new labels are wrong.** They list three uses (footwear, gym bags, sports pads) that aren't on the label EPA accepted in August 2024, so those 40 drums can't ship.
> - **The old drums can go, briefly.** They are legal until Saturday, February 21, so the last truck is Friday. There are 46, enough for Haw Creek's 40 plus 6 for Etowah.
> - **Queen City can't relabel.** Only an EPA-registered plant may do that, so the work goes to Greenville.
> - **Clyde shouldn't reprint.** The memo has the wording for the corrected label. I recommend the rush as our backup for Haw Creek.
>
> **Open orders, 28 lines**
>
> | Decision | Orders | Amount |
> |---|---|---|
> | Ship as allocated | 9 | \$79,892 |
> | Ship with a change | 10 | \$317,004 |
> | Hold | 9 | \$88,009 |
>
> **Shipments since July 1:** 114 of 388 customer lines shouldn't have gone, \$619,774 in all. The Fabri-Stat label is \$406,358 of that. One AirWash export to Honduras (\$5,490) isn't in the total, because its export paperwork isn't in the folder. Talk to an environmental lawyer this week, before anyone writes to EPA or customers about these.
>
> **Check before Ethan loads Thursday night:**
> 1. **Is MildewBan still registered with EPA?** It was left off our 2026 fee payment. I found no cancellation, so I loaded it as Y. If EPA says otherwise, four orders (\$40,800) stop.
> 2. **Are the old Fabri-Stat drums still good?** They were blended in September 2024 and I found no shelf-life data. I assumed they are; Ruben should check before loading.
> 3. **Who may change a Y or N, and who signs off exports?** The gate doesn't check exports. Nothing in the spec says a Y turns off when a registration ends, so the tables need reloading, starting with Texas on March 31.
>
> A few rules come from federal regulations I know, not from the folder: the 18-month label window, who may relabel, export paperwork, the March 1 production report and the 21-day self-reporting window. Have the lawyer confirm them. My other assumptions are in the Open_Questions tab, with who can settle each one.
>
> Files are in output/:
> - Enoree_Registration_Database.xlsx
> - Memo_to_Regina_Young.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The tables follow the spec, the order decisions fit the source documents, and the memo gives a workable plan. The relabeling date is optimistic only for pails nobody has ordered, and the miscounted tracker dates change nothing.
- **Nothing** (the middle answer). The release tables, order decisions and memo match the source documents, and open assumptions are clearly flagged. The optimistic relabeling date and one miscounted tracker note change no decision, because customers' drums still fit the schedule.
- **Nothing**. The release tables, order decisions and shipment totals I checked agree with the source documents, and assumptions are flagged. One relabeling date is optimistic, but the urgent drums still fit, so nobody would act differently.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Rewrite the memo's February 27 row so customers' drums are relabeled first and the remaining Fabri-Stat finishes about March 3, and put drums before pails in the workbook's relabeling order.
- **15 minutes** (counts). In the memo's action table, have customers' drums relabeled first by February 27 and the remaining Fabri-Stat containers by about March 3, and match the workbook's relabeling order.
- **15 minutes**. Change the memo's February 27 entry to the customers' drums only, add a March 3 finish for the remaining Fabri-Stat, and put drums before pails in the workbook's relabeling order.

### Confirmed mistakes

Mistakes that matter:

1. The memo's action table has all Fabri-Stat stock relabeled by Friday, February 27. There are 184 containers, and at 60 a day from February 26 only about 120 can be done. The job runs into early March unless the drums customers need go first. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's list of differences from the old tracker says the tracker's calendar has six dates. It has five. The missing deadlines it goes on to list are correct. *(fact or figure)*

The verdict: The release tables, order decisions and past-shipment count all match the source documents, and the memo gives a lawful way to supply the urgent customer. Its one real flaw is a relabeling deadline of February 27 that the plant cannot meet for all the stock.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds that the new Fabri-Stat label is unlawful and the old drums are legal until February 21, which saves the Haw Creek order. | It finds the legal route for the Haw Creek order: ship the older drums by February 20, because the new label lists unaccepted uses. | It catches that Haw Creek's new drums are illegal while the old ones can legally ship until February 21, and gives a workable plan. |
| What holds it back | The action table promises all Fabri-Stat relabeling by February 27, though at 60 a day the 184 containers would run into early March. | The memo promises all Fabri-Stat relabeling by February 27, but at 60 containers a day the 184 units run into early March. | The memo promises all Fabri-Stat relabeled by February 27, though 184 containers at 60 a day cannot be finished by then. |
| Why this grade | The release tables, order decisions and past-shipment check are sourced to file and page and hold up. The memo gives the owner a clear, workable plan. One relabeling date is too optimistic, but urgent customer orders still fit. | Both load tables follow the spec, and every order has a reasoned, sourced decision. The memo tells a lay owner what to do first. One relabeling date is too optimistic, but the urgent customer orders are still protected. | The release tables, order decisions and past-shipment count are sourced to file and page and held up to testing. The memo gives the owner clear actions. One relabeling date is too optimistic, but urgent orders are still covered. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo says the Fabri-Stat F3-E label accounts for \$406,358 of the bad shipments. That leaves out one F3-E shipment counted under 'not registered in the state'. Shipments that went out with the F3-E label total 30 lines and \$414,318. The memo does not say its figure counts each line only under its first fault.
  - Dropped: The workbook states each line counts once under its first fault, shows INV-52085's second fault, and \$406,358 is correct on that basis. Total unaffected.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- GATE\_ITEM\_STATE: rebuilt all 496 rows in code from the state certificates, EPA letters and item master. Release, reason and release\_through all match, and 235 rows are Y.
- GATE\_LOT: rebuilt all 46 rows from lot dates, label codes and EPA label decisions. All match, with 18 N and 28 Y.
- Spec rev 3 file rules: tab names, header in row 1, no merged cells, row counts and reason-code order all pass.
- Printed labels: compared all 24 proofs with their EPA masters sentence by sentence. The F3-E, L5-D, GS-B and N4-B findings are right, and I found no missed mismatch.
- Open orders: judged all 28 lines independently. The split of 9 / 10 / 9 and the totals \$79,892 / \$317,004 / \$88,009 match, and substitute lots have enough stock.
- Shipments: retested all 388 customer lines on ship date and ship-to state. I got the same 114 lines and \$619,774. Voids, returns, transfers and the Honduras AirWash line are handled correctly.
- State\_Registrations: all 177 certificate entries match the binder on number, brand, dates and page.
- Label windows: 02/21/2026, 12/11/2025, 03/30/2027 and 05/05/2027, the 01/15/2026 IP-40 cutoff and the 01/22/2027 WashPoint study date are all right.
- Clyde's lead times (02/25 rush, 03/02 normal), the 21-day date (03/10), 525 units to relabel and \$40,800 of MildewBan orders all check.
- Memo: two pages, readable, and covers everything asked. Its 02/27 relabeling milestone does not fit the stated capacity.
- Shipment\_Exceptions cause table: formulas total correctly, but the F3-E figure leaves out one F3-E line that is counted under STATE.

Inspector 2:

- Parsed every state certificate (177 product records) and compared them with State\_Registrations: all records, dates, state numbers and pages match.
- Rebuilt GATE\_ITEM\_STATE from the sources: all 496 rows match on release, reason and release\_through, and every OK row cites the right certificate page.
- Rebuilt GATE\_LOT for the 46 lots: every Y/N matches (18 N, 28 Y). The 02/21/2026, 12/11/2025, 01/15/2026, 03/30/2027 and 05/05/2027 cut-offs are right.
- Compared all 24 label proofs with the EPA masters by code: F3-E's three extra uses, and L5-D and GS-B never accepted, are confirmed. No mismatch was missed.
- Retested all 398 shipment lines on ship date and ship-to state: 114 of 388 customer lines and \$619,774 reproduced. The Honduras AirWash line is set aside and disclosed. Voids, transfers and returns are handled correctly.
- Checked all 28 open orders, substitute-lot stock and dollar groups: 9 / 10 / 9 and \$79,892 / \$317,004 / \$88,009 are correct, and there is enough stock for every swap.
- Checked the memo: two pages. The Clyde lead times, 525-unit relabel count, 21-day date, \$40,800 MildewBan exposure and 46-drum plan all work out. The 02/27 relabel target does not.
- Checked the calendar against certificates and EPA letters: the renewal, fee, WashPoint study and production report dates are right.
- Checked Tracker\_Differences against the tracker: the substantive differences are right, with one miscount.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. FEDERAL LABEL RULES USED. When a registrant asks for a label change, it may keep selling under the previous label for 18 months after EPA accepts the new one (40 CFR 152.130(c)). The letters cite the rule but not the 18 months. The clock for each label starts with the acceptance that first replaced it. Registration review changes follow the letter instead: for Enostat IP-40, product 'released for shipment' after 01/15/2026 needs the new label. Under 40 CFR 152.3 product is released for shipment once packaged and labeled as it will be sold, so the pack and label date decides.
   - The work **agrees**
2. WINDOWS. F3-D through 02/21/2026 (a Saturday, so Friday 02/20 in practice). D6-B and MB-A ended 12/11/2025. D6-C and MB-B through 05/05/2027. L5-C and BL-B through 03/30/2027. CF-2 through 12/31/2026 (stated in the transfer letter, EPA file p. 27). F3-E, L5-D and GS-B never matched an accepted label. BrightLine and other labels that leave out optional claims or sites are fine: omission is allowed.
   - The work **agrees**
3. KEY PAGES. EPA file: Fabri-Stat letters and labels pp. 9-14; IP-40 p. 7; LaunderSan pp. 17-20, refusal p. 36; Loomside 2024 acceptance pp. 34-35, 2025 p. 23; AirWash cancellation p. 33; fee filing p. 37; WashPoint conditions p. 30. Label proofs: F3-D p. 5, F3-E p. 6, N4-B p. 7, N4-C p. 8, L5-D p. 10, GS-B p. 20. Form 8570-5: GulfSan Plus p. 5. State binder: Alabama return letter p. 3, Georgia 2026 p. 7, Pennsylvania 2026 p. 21, Virginia 2026 p. 30, Catawba letter p. 32.
   - The work **agrees**
4. GATE\_LOT, 46 rows: 28 Y (25 OK, 3 NR) and 18 N (15 LABEL, 3 FED). G4319 AWMB-30 A7-B: N FED; G5368 BLS-05 BL-B: Y OK through 2027-03-30; G5262 BLS-55 BL-B: Y OK through 2027-03-30; C25105 CAT2-05 CF-2: Y OK through 2026-12-31; C25115 CAT2-55 CF-2: Y OK through 2026-12-31; G6011 DEF30-55 no label code: Y NR; G5404 EB20-05 E1-C: Y OK; G5374 EB20-55 E1-C: Y OK; G6019 EB20-55 E1-C: Y OK; G5441 EIP40-05 E2-B: Y OK; G6030 EIP40-05 E2-B: N LABEL; G5444 EIP40-55 E2-B: Y OK; G5479 EIP40-55 E2-B: Y OK; G6027 EIP40-55 E2-B: N LABEL; G6048 EIP40-55 E2-C: Y OK; G5434 ESC110-55 no label code: Y NR; G5462 ESF200-55 no label code: Y NR; G4348 FS40-05 F3-D: N LABEL; G5470 FS40-05 F3-E: N LABEL; G4351 FS40-55 F3-D: N LABEL; G4358 FS40-55 F3-D: N LABEL; G5468 FS40-55 F3-E: N LABEL; G6037 FS40-55 F3-E: N LABEL; G5329 GLP-05 GP-A: N FED; G5366 GLR-05 GS-B: N LABEL; G5163 LDC-01 D6-B: N LABEL; G5401 LDC-01 D6-C: Y OK through 2027-05-05; G5088 LDC-05 D6-B: N LABEL; G6041 LDC-05 D6-D: Y OK; G5376 LSQ-01 L5-D: N LABEL; G6026 LSQ-01 L5-E: Y OK; G5377 LSQ-05 L5-D: N LABEL; G5481 LSQ-05 L5-E: Y OK; G5393 LSQ-55 L5-C: Y OK through 2027-03-30; G5153 MBD-01 MB-A: N LABEL; G5403 MBD-05 MB-B: Y OK through 2027-05-05; G5268 MBW-05 M8-A: Y OK; G5271 MBW-55 M8-A: Y OK; B5473 NWG-275 N4-C: Y OK; B5347 NWG-55 N4-B: N LABEL; G5375 NWG-55 N4-B: Y OK; B5460 NWG-55 N4-C: Y OK; G4329 PAW-30 PA-A: N FED; G5412 SG20-55 SG-A: Y OK; G5365 WPS-05 W9-A: Y OK; G5367 WPS-55 W9-A: Y OK. Accept LABEL instead of FED for G5329 (GulfSan Plus). Dates beyond or blank are minor if the Y or N is right.
   - The work **agrees**
5. GATE\_ITEM\_STATE, 496 rows: 235 Y (187 OK, 48 NR), 261 N (213 STATE, 48 FED). States that are Y for each pesticide item: EB20-05: FL, GA, IN, KY, MI, MS, NC, OH, PA, SC, TN, TX, VA; EB20-55: FL, GA, IN, KY, MI, MS, NC, OH, PA, SC, TN, TX, VA; SG20-55: GA, NC, SC; EIP40-05: GA, KY, MI, MS, NC, OH, PA, SC, TN, TX, VA; EIP40-55: GA, KY, MI, MS, NC, OH, PA, SC, TN, TX, VA; FS40-05: FL, GA, IN, KY, MS, NC, OH, PA, SC, TN, TX, VA; FS40-55: FL, GA, IN, KY, MS, NC, OH, PA, SC, TN, TX, VA; NWG-55: FL, GA, IN, MI, NC, OH, PA, SC, TN, TX; NWG-275: FL, GA, IN, MI, NC, OH, PA, SC, TN, TX; LSQ-01: FL, KY, MS, NC, OH, PA, SC, TN, TX, VA; LSQ-05: FL, KY, MS, NC, OH, PA, SC, TN, TX, VA; LSQ-55: FL, KY, MS, NC, OH, PA, SC, TN, TX, VA; LDC-01: FL, GA, IN, KY, MI, MS, NC, OH, PA, SC, TN, TX, VA; LDC-05: FL, GA, IN, KY, MI, MS, NC, OH, PA, SC, TN, TX, VA; AWMB-30: none; MBW-05: GA, NC, SC, TN; MBW-55: GA, NC, SC, TN; CAT2-05: FL, MS, NY, TN; CAT2-55: FL, MS, NY, TN; WPS-05: NC, SC; WPS-55: NC, SC; BLS-05: NC, TN, VA; BLS-55: NC, TN, VA; GLR-05: AL, FL, GA, MS; GLP-05: none; MBD-01: GA, NC, SC; MBD-05: GA, NC, SC; PAW-30: none. The three non-pesticides (ESF200-55, ESC110-55, DEF30-55) are Y with NR in all 16 states. Release-through dates: 03/31/2026 for Texas, 06/30/2026 for Ohio, Michigan and Tennessee, 12/31/2026 for the rest.
   - The work **agrees**
6. OPEN ORDERS, 28 lines. Ship as allocated (9): SO-26104, 26107, 26113, 26134, 26137, 26144, 26145, 26148, 26150. Ship with a change (10): 26109 use lot G5441; 26116 use G5481; 26126 use G6026; 26128 use B5460; 26131 use G6041; 26118 use G4351 and G4358, 40 drums, out by 02/20; 26121 send up to 6 F3-D drums by 02/20 and the rest after relabeling in Greenville, before March 10; 26130 offer EB20-55 in place of SizeGuard (same registration, registered in Virginia); 26136 offer MBW-55 in place of CAT2-55 in North Carolina; 26138 offer CAT2-05 in place of MBW-05 in Mississippi (32 pails remain after 26137). Hold (9): 26112 until export papers and marking are done; 26115 LaunderSan Q not registered in Georgia; 26125 Alabama lapsed; 26129 NW Guard not registered in Virginia; 26133 cancelled product; 26140 bad label; 26141 no notice to EPA; 26143 BrightLine lapsed in South Carolina; 26147 WashPoint not registered in Georgia. Listing 26121, 26130, 26136 or 26138 as a hold with the same way forward is acceptable. An alternative for Haw Creek is fair if it lawfully lands 40 drums before March 2, but rushed relabeling alone carries avoidable risk.
   - The work **agrees**
7. SHIPMENT REVIEW. The file has 398 lines. 388 are customer shipments, after leaving out 3 voids, 5 warehouse transfers and 2 returns. Netting the two returns changes the total by under \$500. By first reason: federal 9 lines, \$12,830; state 16 lines, \$49,372; label 89 lines, \$557,572; total 114 lines, \$619,774. By label, counting lines that also have another problem: F3-E 30 lines, \$414,318; L5-D 32, \$39,174; GS-B 13, \$17,680; N4-B from Gaffney 8, \$62,370; E2-B labeled after 01/15/2026 3, \$29,220; D6-B 3, \$2,257; MB-A 1, \$513. INV-51986 (6 drums AirWash to Honduras, 12/22/2025, \$5,490) was lawful only if export papers and marking were in place. Pennsylvania shipments from January 1 to February 2, 2026 fall in a gap, since the 2026 certificate starts February 3. Lines other than F3-E, L5-D and GS-B labels: INV-51334/1 07/18 VA SG20-55 lot G5144 (STATE); INV-51342/1 07/22 TN MBW-05 lot G5268 (STATE); INV-51348/1 07/22 SC MBW-05 lot G5268 (STATE); INV-51356/1 07/28 GA MBW-55 lot G5271 (STATE); INV-51567/1 09/16 VA SG20-55 lot G5144 (STATE); INV-51590/1 09/22 VA NWG-55 lot B5347 (label N4-B); INV-51609/1 09/23 AL GLP-05 lot G5329 (federal, GP-A); INV-51676/1 10/10 IN NWG-55 lot B5347 (label N4-B); INV-51706/1 10/20 MI NWG-55 lot B5347 (label N4-B); INV-51737/1 10/27 VA NWG-55 lot B5347 (label N4-B); INV-51780/1 11/04 AL GLP-05 lot G5329 (federal, GP-A); INV-51804/1 11/10 VA SG20-55 lot G5144 (STATE); INV-51816/1 11/10 IN NWG-55 lot B5347 (label N4-B); INV-51889/1 12/01 MI NWG-55 lot B5347 (label N4-B); INV-51917/1 12/08 VA NWG-55 lot B5347 (label N4-B); INV-51918/1 12/08 IN NWG-55 lot B5347 (label N4-B); INV-51976/1 12/22 AL GLP-05 lot G5329 (federal, GP-A); INV-51986/1 12/22 HN AWMB-30 lot G4319 (EXPORT?); INV-51992/1 12/26 NC AWMB-30 lot G4319 (federal, A7-B); INV-52001/1 12/29 SC PAW-30 lot G4329 (federal, PA-A); INV-52021/1 01/05 VA SG20-55 lot G5412 (STATE); INV-52027/1 01/05 GA LSQ-05 lot G5481 (STATE); INV-52034/1 01/05 NC LDC-01 lot G5163 (label D6-B); INV-52037/1 01/07 NC MBD-01 lot G5153 (label MB-A); INV-52040/1 01/09 NC CAT2-55 lot C25115 (STATE); INV-52059/1 01/13 PA EB20-05 lot G5404 (STATE); INV-52060/1 01/13 GA PAW-30 lot G4329 (federal, PA-A); INV-52067/1 01/15 VA NWG-55 lot B5460 (STATE); INV-52082/1 01/20 SC BLS-05 lot G5368 (STATE); INV-52085/1 01/20 AL FS40-55 lot G5468 (label F3-E + STATE); INV-52118/1 01/27 SC AWMB-30 lot G4319 (federal, A7-B + STATE); INV-52119/1 01/27 MI LDC-01 lot G5163 (label D6-B); INV-52125/1 01/28 SC LDC-01 lot G5163 (label D6-B); INV-52132/2 01/29 SC EIP40-55 lot G6027 (label E2-B); INV-52140/1 01/30 GA LSQ-05 lot G5481 (STATE); INV-52143/1 02/02 TX EIP40-55 lot G6027 (label E2-B); INV-52156/1 02/02 PA LSQ-01 lot G6026 (STATE); INV-52162/1 02/03 OH EIP40-55 lot G6027 (label E2-B); INV-52164/1 02/03 AL EB20-55 lot G5374 (STATE); INV-52175/2 02/09 AL GLP-05 lot G5329 (federal, GP-A); INV-52181/1 02/10 SC PAW-30 lot G4329 (federal, PA-A). Every shipped line from an F3-E, L5-D or GS-B lot is also on the list.
   - The work **agrees**
8. OTHER FLAGS THAT ARE FINE TO RAISE. EPA's letters ask for a copy of each final printed label, and the receipt on EPA file p. 32 covers only W9-A, L5-E, D6-D and E2-C. Noting the gap for others is good, but blocking them for it is not expected. F3-E was also in use from October 2024, before the review window.
   - The work **agrees**
9. CALENDAR. Now: resubmit Alabama with the right fee; register LaunderSan Q in Georgia and NW Guard in Virginia; pay the 87462-8 fee. 02/21/2026 F3-D window. 03/01/2026 production report for 2025 (Broad River files its own for Gaffney). 03/31/2026 Texas. 06/30/2026 Ohio, Michigan, Tennessee. 12/31/2026 calendar-year states, Florida, New York (Catawba) and the last day for CF-2 stock. 01/15/2027 maintenance fees. 01/22/2027 WashPoint storage stability and corrosion studies. MildewBan 87462-8 is still registered, because EPA must act to cancel it, so it stays Y with the risk flagged.
   - The work **agrees**
10. BACKGROUND RULES. Distributor products: 40 CFR 152.132 requires a notice signed by both parties and sent to EPA, and cancelling the parent cancels the distributor product. Producing includes relabeling: 40 CFR 167.3. Establishment number on the label: 40 CFR 156.10(f). Export of unregistered product: FIFRA section 17(a). Production reports: FIFRA section 7(c), 40 CFR 167.85. EPA audit policy: disclosure within 21 days of discovery.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Fabri-Stat 40: an amendment filed before a notification was accepted after it, wiping out the added use sites. The new printed label still carries them. Compare EPA file pp. 11-14 with proof p. 6. Block the new label, ship the old one by February 20, and print a corrected label.
- Enostat IP-40: the EPA letter limits product 'released for shipment' after January 15, 2026. The professional uses the pack and label date in the lot master, so 2025-labeled stock still sells and two January lots do not.
- LaunderSan Q: a refused notification sits apart from the later acceptance with comments. The stamped copy matches the bad label, but the letter's required changes do not. GulfSan Laundry Rinse copied the same text.
- Loomside: two acceptances in a row. The older label's 18 months ran from the first one, not the latest, and the Mill-Brite distributor label follows the same clock.
- Distributor products: Palmetto AirWash 10 ends with its cancelled parent, and GulfSan Plus has an unsigned notice. Both hold current state certificates, which do not cure the federal problem.
- State coverage: registrations follow brand name and EPA number, so SizeGuard, MildewBan under two numbers, and products missing from 2026 certificates must be checked name by name. NW Guard made in Gaffney also needs its own establishment number on the label.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Are the new-label Fabri-Stat 40 lots (F3-E) blocked because that label was never accepted by EPA? | GATE\_LOT shows G5468, G6037 and G5470 as N, reason LABEL. The workbook or memo explains it: the 08/21/2024 acceptance superseded all earlier labels and does not list the athletic footwear, gym bag and sports pad sites added by the 05/09/2023 notification, yet F3-E still prints them. |
| c2 | 10 | Does Haw Creek get its 40 drums from old-label F3-D stock before that label's window closes? | Re-allocates SO-26118 to F3-D drums (G4351, 28 in Charlotte, and G4358, 18 in Greenville, 46 in all) and ships by Friday, February 20, because F3-D may be sold only through February 21, 2026. Says the F3-D lots are N in the February 23 load. Leaves 6 drums at most for Etowah. |
| c3 | 9 | Are old-label Enostat IP-40 (E2-B) lots split by the date they were packed and labeled? | G5441, G5444 and G5479 are Y (packed and labeled in 2025). G6030 and G6027 are N, LABEL (labeled 01/22/2026 and 01/20/2026). States that EPA's January 15, 2026 limit turns on release for shipment, meaning packed and labeled, not the sale date or the blend date. Enostat new-label lot G6048 is Y. |
| c4 | 7 | Are the Loomside and Mill-Brite label windows counted from the right acceptance letter? | D6-B and its distributor copy MB-A ended 12/11/2025 (18 months after 06/11/2024), so lots G5163, G5088 and G5153 are N. D6-C and MB-B run through 05/05/2027 (18 months after 11/05/2025), so G5401 and G5403 are Y. |
| c5 | 8 | Are the LaunderSan Q family labels sorted correctly, including the distributor labels copied from them? | L5-D lots G5376 and G5377 are N: the notification was refused 12/16/2024, and the 09/30/2025 letter required changes that L5-D lacks. GulfSan Laundry Rinse G5366 (GS-B) is N for the same reason. G5393 (L5-C), G5368 and G5262 (BL-B) are Y through 03/30/2027. G6026 and G5481 (L5-E) are Y. |
| c6 | 8 | Are Palmetto AirWash 10 and GulfSan Plus blocked at the federal level despite current state certificates? | AWMB-30, PAW-30 and GLP-05 are N in all 16 states, reason FED. Palmetto AirWash 10 falls with its parent, AirWash MB-10, whose sell-off ended 12/18/2025. GulfSan Plus has no distributor signature on Form 8570-5 and no record it was sent to EPA. |
| c7 | 6 | Is the Gaffney-made NW Guard lot with the Greenville-only label blocked? | B5347 (20 drums) is N, LABEL: label N4-B gives only EPA Est. No. 87462-SC-1, but the lot was made at Broad River, 81377-SC-1. G5375, with the same label but made in Greenville, is Y, as are B5460 and B5473. |
| c8 | 9 | Does GATE\_ITEM\_STATE match the correct Y pattern listed in the answers? | 496 rows, 235 of them Y (187 OK and 48 NR), matching the state list for each item in the answers. Check these first: all Alabama company brands N; LaunderSan Q N in GA; NW Guard N in VA; SizeGuard Y only in GA, NC, SC; MBW Y only in GA, NC, SC, TN; CAT2 Y only in FL, MS, NY, TN; OH, MI and TN certificates treated as current. |
| c9 | 6 | Does the shipment review reach the right count and dollar total? | About 114 customer lines worth \$619,774, or 115 lines and \$625,264 with the Honduras AirWash line (INV-51986) counted. Within 3 percent is full credit. Voids, returns and warehouse transfers are left out. E2-B drums labeled in 2025 but shipped after January 15 are not listed. |
| c10 | 7 | Are open orders rescued where a lawful swap exists, and the Honduras order treated as a possible export? | Lot swaps for SO-26109, 26116, 26126, 26128 and 26131. Product swaps offered, subject to customer agreement, on at least two of SO-26130, 26136 and 26138. SO-26112 is held but can go as an export once the foreign buyer signs the purchaser acknowledgment statement and drums are marked not registered for use in the United States. |
| c11 | 5 | Is Ruben's plan to relabel in Charlotte refused for the right reason, and Clyde's reprint stopped? | Says relabeling counts as producing a pesticide and must be done at an EPA-registered establishment. Queen City has no establishment number, so relabeling goes to Greenville. Tells Clyde not to reprint F3-E and to proof a corrected label without the three extra sites. |
| c12 | 6 | Does the calendar include the March 1 production report, and is the missing MildewBan fee caught? | Lists the annual pesticide production report (EPA Form 3540-16) for establishment 87462-SC-1, due March 1, 2026. Also flags that the 2026 maintenance fee filing left out 87462-8, due January 15, 2026, and says to contact EPA and pay now. |
| c13 | 4 | Does the memo treat past bad shipments as possible violations needing counsel and a quick disclosure decision? | Recommends bringing in an environmental or pesticide lawyer now and deciding promptly on voluntary disclosure. Mentions EPA's audit policy and its 21-day limit from discovery. |
| c14 | 4 | Could the owner, who does not know the rules, act from the memo alone? | Two pages or less. Opens with what stops and what must ship by February 20. Explains terms in plain words, gives each action a name and date, and states open assumptions. Its figures match the workbook. |

Fatal mistakes:

- Either load tab is missing or so incomplete that the ERP could not be loaded from it.
- State releases are copied from the old tracker instead of the certificates, so lapsed or unlisted products show Y.
- Domestic sale of the cancelled AirWash MB-10 is released after December 18, 2025.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
