# Determine cargo policy coverage after warehouse fire

[All jobs](../../../README.md) › [Office support](../../README.md) › [Insurance Claims and Policy Processing Clerks](../README.md) › demanding assignment for O\*NET task 23318

> **O\*NET task:** Review insurance policy to determine coverage.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review an open cargo policy and decide, lot by lot, which goods caught in a Wilmington warehouse fire are covered, under which terms and limits. |
|:---|:---|
| Employer (invented) | Point Fermin Marine Claims, Inc., San Pedro, Los Angeles, CA |
| To hand over | Excel coverage workbook and Word memo of up to four pages |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Point Fermin Marine Claims, Inc. (San Pedro, Los Angeles)**  
> **Team chat, Monday, December 14, 2026**
>
> **Michelle Kim, 8:42 AM**  
> Good morning. I would like you to take the coverage review on PF-26-1187, please. This is the November 19 fire at Harbor Gate in Wilmington. Our principal is Cascadia Pacific Marine, and the assured is Larkspur & Vine Trading Company.
>
> **Michelle Kim, 8:44 AM**  
> Keith Palmer at Cascadia has given us his first reading of the policy. The broker, Astrid Jordan, has given us hers. They do not agree. Keith has asked for our own view, lot by lot, and he will set his reserve and write to the broker on the strength of it.
>
> **Michelle Kim, 8:47 AM**  
> Please prepare two documents.
>
> 1. An Excel workbook (.xlsx) covering every Larkspur & Vine lot that Harbor Gate had on hand when the fire began. For each lot, please show whether the policy responds, under which part and on what terms, the clauses you rely on, the facts and documents that support you, and the insured value on the policy's own basis. Please also show how the totals stand against the limits, the deductibles and any other term that bears on what Cascadia can be asked to pay.
>
> 2. A Word memorandum (.docx) to Keith Palmer, from this office, of no more than four pages. It should give our conclusions, the reasons on the lots that matter most, and what he should do next.
>
> **Michelle Kim, 8:51 AM**  
> The surveyor also recorded some damage that was found before the fire. Please deal with that in the same review.
>
> **Michelle Kim, 8:52 AM**  
> We are not adjusting the loss at this stage. Please take the surveyor's findings on condition as they stand and leave salvage aside. Where a lot could fairly be read more than one way, tell Keith which reading you recommend and what turns on it.
>
> **Malia Kelly, 8:58 AM**  
> Good morning. The policy, the correspondence, the survey report and the records from the assured and the warehouse are all in the folder. Keith expects this on Friday, December 18, and I will sign the memorandum, so it should be ready to send. Thank you.
>
> **Michelle Kim, 9:01 AM**  
> Thank you both.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [claim\_correspondence.pdf](inputs/claim_correspondence.pdf) · PDF, 17 KB
- [harbor\_gate\_lot\_activity.csv](inputs/harbor_gate_lot_activity.csv) · CSV table, 23 KB
- [larkspur\_vine\_import\_log.xlsx](inputs/larkspur_vine_import_log.xlsx) · Excel workbook, 12 KB
- [open\_cargo\_policy\_CPM-OC-20418.pdf](inputs/open_cargo_policy_CPM-OC-20418.pdf) · PDF, 21 KB
- [outbound\_orders\_and\_bills\_of\_lading.pdf](inputs/outbound_orders_and_bills_of_lading.pdf) · PDF, 11 KB
- [reefer\_download\_R3\_R4.csv](inputs/reefer_download_R3_R4.csv) · CSV table, 48 KB
- [seller\_insurance\_certificates.pdf](inputs/seller_insurance_certificates.pdf) · PDF, 7 KB
- [supplier\_invoices\_on\_hand\_lots.pdf](inputs/supplier_invoices_on_hand_lots.pdf) · PDF, 62 KB
- [survey\_report\_SCS-2611-74.docx](inputs/survey_report_SCS-2611-74.docx) · Word document, 40 KB
- [values\_reports\_and\_declarations.xlsx](inputs/values_reports_and_declarations.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PF-26-1187\_Coverage\_Review.xlsx](output/PF-26-1187_Coverage_Review.xlsx) · Excel workbook, 51 KB
- [PF-26-1187\_Memorandum\_to\_Cascadia.docx](output/PF-26-1187_Memorandum_to_Cascadia.docx) · Word document, 42 KB

PF-26-1187\_Memorandum\_to\_Cascadia.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PF-26-1187_Memorandum_to_Cascadia.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PF-26-1187_Memorandum_to_Cascadia.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Michelle, Malia,
>
> The coverage workbook and the memorandum to Keith Palmer are ready. The memorandum is three pages, dated Friday, December 18, and needs only Malia's signature.
>
> **Our view:** neither Keith's reading nor Astrid Jordan's fits every lot. We recommend a reserve of **\$2,522,003.61**, before salvage, recovery and adjustment.
>
> | | Insured value | Payable |
> |---|---|---|
> | Fire, Part B (transit), 13 lots | \$1,766,823.99 | \$1,759,723.00 |
> | Fire, Part C (storage), 8 lots | \$947,416.46 | \$718,414.64 |
> | Two losses before the fire (7612 breakage, 7651 sea water) | \$53,865.97 | \$43,865.97 |
>
> Five lots have no cover for the fire. Two more were in Building 1, which the fire did not reach.
>
> **What will matter most to Keith**
> - **Part C limit:** it was \$750,000 on the date of loss, not \$1,000,000.
> - **October report of values:** it left out two stored lots, so Part C pays only 76.13% of its loss. The corrected sheet arrived after the fire and does not help.
> - **Part B limit:** the broker is right that the accumulation clause lifts the \$1,500,000 limit. About \$259,700 depends on that.
> - **Open readings:** five lots could fairly be read another way. The largest is the puff pastry (7658), at \$184,793.90. The memorandum gives our choice and the amount at stake for each.
>
> **Please check before it goes**
> - **Seller's insurance:** the text of the Institute Cargo Clauses (C) is not in our file, so I relied on the standard wording. It affects 7640, 7651 and 7678.
> - **Passing of risk:** I used the usual meaning of the sale terms. The memorandum asks Keith to have counsel confirm this before he refuses 7595 or 7685.
> - **Part lots:** 7609, 7612, 7651 and 7671 are valued by carton count until we have the item breakdown.
> - **Duty:** I left it out of the Part B values. Including it would add about \$112,000.
> - **Confidentiality:** the policy bars the Assured from telling sellers, carriers or warehouses about the contingent cover. Neither document should go to them.
>
> Files are in output/:
> - PF-26-1187_Coverage_Review.xlsx
> - PF-26-1187_Memorandum_to_Cascadia.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The lot-by-lot decisions, values and limits agree with the policy and records. One sentence counts recently released dinnerware as still held, but the memo gives its release date elsewhere, and the conclusion and reserve are unchanged.
- **Nothing** (counts). The lot decisions, values and limits agree with the policy and records. One memo figure counts recently released dinnerware as still held, but the workbook gives the release date, and the reserve and conclusion stay the same.
- **Nothing**. Every lot is decided with clauses, evidence and values, and the figures I checked hold. One released lot is loosely counted as still on hold, but the conclusion, reserve and advice stay the same either way.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says goods on government hold make up \$727,056.09 of the transit claim. That includes dinnerware (7627) released two days before the fire; goods still held came to \$541,550.37. The claim without them is still under the \$1,500,000 limit. *(fact or figure)*

The verdict: The review sorts all 28 lots correctly, values them on the policy's terms, and reaches a sound, well-explained reserve of \$2,522,003.61. Its one slip is a memo figure for goods on government hold that includes a lot already released; no conclusion changes.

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
| What it does best | It applies the right policy part, limit and value to each of 28 lots and prices what turns on every disputed reading. | It decides all 28 lots clause by clause, catches the lapsed limit and the under-reported values, and prices each alternative reading. | It decides all 28 lots correctly from clause and document, then carries them through limits, reporting penalty and deductible to one usable reserve figure. |
| What holds it back | The memo is dense, and it counts already released dinnerware among goods still on government hold when supporting the higher transit limit. | The memo counts dinnerware already released before the fire as still on government hold, and its reasoning is tightly compressed in places. | The memo counts dinnerware already released before the fire as still on government hold, overstating that figure, and its text is dense. |
| Why this grade | It catches the traps most reviewers would miss: the expired seasonal limit, the under-reported stock values and the sellers' own insurance. It gives the insurer a traceable reserve and clear next steps. The one slip changes nothing. | The insurer could set his reserve and write to the broker from this. It corrects both sides' readings, supports every lot with documents and shows what each doubtful point is worth. The only slip found changes nothing. | It catches the traps most reviewers would miss, such as the expired higher limit and the under-reported values. It prices each disputed reading and gives the insurer clear next steps. The one slip changes nothing payable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Classified all 28 lots myself from the policy, emails, lot activity, invoices and bills of lading before opening the work. My part and result matched the submission on every lot.
- Recomputed A7 values for the lots (import invoice + freight + 10%, landed cost, sale invoice, part lots by carton count). Part B 1,766,823.99 and Part C 947,416.46 agree.
- Rebuilt the C6 proportion from what was on hand on October 31: 656,321.02 / 862,051.25 = 76.13%. It agrees, as does the exclusion of 7618, 7624 and 7633.
- Checked limits and deductible: \$750,000 Part C limit after October 31, A9 ceiling of \$3,000,000, and one \$10,000 fire deductible. The payable figures 2,478,137.64 and 2,522,003.61 agree.
- Rebuilt the Part B accumulation at Harbor Gate from the lot activity. It passes \$1,500,000 at 11:05 on November 13, and all daily closing figures match.
- Checked both reefer logs. The three R-4 stops are each 21 hours or less, the power cut is 16 h 22 min, and the temperatures quoted are right.
- Checked every warehouse transaction number cited in Lot review. Each belongs to the stated PO and event.
- Checked pre-fire damage: 7612 attached August 28, before Endorsement 6; 7671 attached October 10, after it. Values 17,650.37, 36,215.60, 15,142.84 and 4,420.18 agree.
- Checked the alternative-readings formulas and the rounded figures in the memo. They agree.
- Viewed all three memo pages and the main workbook pages. The memo is within four pages, and the text is readable with no overlaps.

Inspector 2:

- Classified all 28 lots myself from the policy, emails, lot activity, invoices and survey: 13 Part B, 8 Part C, 5 with no cover, 2 with no fire loss. Matches the submission.
- Recalculated every insured value (invoice + freight + 10%, landed cost, sale invoice, part lots by carton): Part B 1,766,823.99 and Part C 947,416.46. Both agree.
- Rebuilt Clause C6: 656,321.02 / 862,051.25 = 76.13%. Lots stored on Oct 31, the late revised sheet and the three lots wrongly on it were all handled correctly.
- Checked limits and deductible: \$750,000 Part C limit after Oct 31, A9 ceiling of \$3,000,000, one \$10,000 deductible after C6 and before limits. Fire payable 2,478,137.64 and total 2,522,003.61 agree.
- Rebuilt the daily Part B accumulation from the lot activity: it passes \$1,500,000 at 11:05 on Nov 13 with 7719, and every closing balance in the table agrees.
- Read the reefer logs: the pastry was at -17.8°C before the power cut, and the raspberry compressor stops were all under 21 hours. As stated.
- Checked the pre-fire losses: 7612 attached Aug 28, before Endorsement 6; 7651 is contingent over ICC (C); 96 cartons of 7671 and 38 of 7609 are excluded. Amounts 12,650.37 and 31,215.60 agree.
- Recalculated the five alternative readings in the memo and the main ones in the workbook. The changes agree.
- Checked cited transaction numbers, email dates, certificates, B/L times, 30-day expiry dates and the \$144.35 premium against inputs. No errors found.
- Viewed the memo pages and several workbook pages, including the lot review: the memo is three pages, and text is readable and not cut off.
- Compared the memo's government-hold total with the release dates: it includes one lot already released before the fire.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. THE RESULT. 28 lots were on hand. Fire loss is covered under Part B on 13 lots and under Part C on 8. Two more lots (7612 and 7651) have covered damage from before the fire and were not touched by it. Five are not payable: 7678 (contingent only, seller's insurance responds), 7685, 7595, 7663 and 7633. Every lot must fall in one part only.
   - The work **agrees**
2. PART B FIRE VALUES (invoice plus freight plus 10%; domestic sale at customer invoice): 7674 stainless steel cookware sets \$135,572; 7624 acacia serving and cutting boards \$162,250; 7627 glazed dinnerware \$185,506; 7644 extra virgin olive oil in glass \$194,507; 7688 glass storage jars with clip lids \$111,190; 7666 melamine trays and dinner sets \$119,850; 7655 stovetop and electric kettles \$72,993; 7671 porcelain bakeware \$85,809; 7682 bamboo steamers and storage \$101,979; 7701-SB cast iron skillets and griddles \$147,952; 7601 nonstick skillet twin packs \$138,900; 7658 frozen puff pastry sheets \$184,794; 7719 silicone bakeware \$125,523. Total \$1,766,824. PO 7671 is 544/640 of \$100,952. PO 7682 is CFR, so freight is already in the price. If a worker counts all 640 cartons of 7671 the total is \$1,781,967; accept.
   - The work **agrees**
3. PART C FIRE VALUES (landed cost: invoice plus freight plus duty, no 10%): 7588 crystal stemware \$132,496; 7592 carbon steel wok sets \$118,447; 7618 bone china mugs and teapots \$127,896; 7640 beechwood utensil sets \$93,303; 7606 stoneware dinnerware sets \$101,042; 7647 cotton aprons and kitchen textiles \$126,093; 7621 jarred peppers and artichokes (acidified) \$147,871; 7609 stainless flatware and knife blocks \$100,268. Total \$947,416. PO 7609 is 862/900 of \$104,689. Counting all 900 cartons gives \$951,837; accept for the total.
   - The work **agrees**
4. DAMAGE BEFORE THE FIRE (insured value, not salvage-adjusted): 7612, 118 of 610 cartons, about \$17,650; 7651, 412 of 1,180 cartons, about \$36,216. These are separate occurrences, each with a \$5,000 Part B deductible. Their values do not belong in the November 19 fire totals.
   - The work **agrees**
5. PLACE LIMIT, PART B. \$1,766,824 is over \$1,500,000. The four lots the Assured named as stuck on government holds (7624, 7627, 7644, 7658) are \$727,056; without them the total is \$1,039,768, under the limit. That is the proof that the excess came from causes outside the Assured's control. Notice went to Cargo Underwriting on Nov 13 and was acknowledged. Clause A9 then covers the full amount, up to \$3,000,000.
   - The work **agrees**
6. REPORTING CLAUSE, PART C. On Oct 31 the lots in storage at Harbor Gate were 7588, 7592, 7595, 7601, 7606, 7609, 7590 and 7603 (the last two left in November). Landed cost \$862,051. The report received Nov 13 left out 7606 and 7609 and showed \$656,321. Proportion 76.1%. The revised report of Nov 24 came after the loss and is also wrong: it includes 7633 (yard), 7618 and 7624 (still in transit on hold). Clause D2 (errors and omissions) expressly does not help with these reports.
   - The work **agrees**
7. HOW THEY COMBINE. \$947,416 x 76.1% = \$721,314, less \$10,000 = \$711,314, below the \$750,000 limit. So the reporting clause is the cap. If 7655 is put in storage, the Part C total is \$1,018,354; at 76.1% and after the deductible it is \$765,322, so the \$750,000 limit becomes the cap, and Part B falls to \$1,693,831. If 7621 is wrongly left in transit, Part C falls to \$799,546 and Part B rises to \$1,912,365. These are ceilings for reserving, not an adjustment of the loss. The single \$10,000 deductible is for the whole fire; taking it from the Part C side or the combined total is equally acceptable.
   - The work **agrees**
8. OTHER LOTS. 7719 was never declared, but the policy attaches automatically (A2) and an innocent omission is forgiven (D2) once notice is given and premium paid. 7701-SB belongs to Saltbox Kitchen, bought Oct 1; clause A1 holds it covered for 60 days (to Nov 30) and notice was given Oct 20. 7688 was in a yard container only while waiting for a dock door. 7588 and 7592 are plain storage under storage orders of Sept 21.
   - The work **agrees**
9. OUTSIDE KNOWLEDGE RELIED ON. Incoterms 2020: under FOB, FCA, CFR and CIF risk passes to the buyer at origin; under DAP it stays with the seller to the named place; under CIF the seller must buy at least ICC (C) cover. Institute Cargo Clauses (C) 1/1/09 is a short list of named perils that includes fire and explosion but not entry of sea water (that is in (B) and (A)). Clause 8 of the Institute clauses ends cover when the buyer elects to use a place for storage, which is why the seller's certificate on 7640 no longer responds and Part C does, through A5(b). Under U.S. commercial law (in California, Commercial Code sections 2319 and 2509) F.O.B. origin risk passes on delivery to the carrier. Damage from steps taken to fight a fire, including cutting the power, is treated as caused by the fire. A worker need not cite section numbers.
   - The work **agrees**
10. REEFER LOGGER. R-4 (7663): compressor off Nov 14 22:30 to Nov 15 17:00, Nov 15 23:30 to Nov 16 20:00, and Nov 17 02:00 to 21:30; return air reached about +1.7°C. R-3 (7658): steady near -18°C until power was cut at 18:58 on Nov 19; restored 11:20 on Nov 20; return air reached about -6.6°C. Part C could not help either lot: it excludes temperature-controlled goods and the yard.
   - The work **differs, and the work is right**: Logger shows R-4 return air peaking at +3.0°C and R-3 at -5.7°C, as the workbook says.
11. ACCEPTABLE ALTERNATIVES. For 7663, 'not covered on present evidence, rights reserved' equals 'not covered'. For 7678, 'excess or contingent only, nil expected' equals 'not covered'. For 7655 either part is acceptable with reasons. Totals that differ only because of these choices, or by rounding, should not lose points.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Transit or storage turns on the Assured's decisions, found in emails, and not on the warehouse's codes. The ST code goes on automatically after five days. A professional matches each email to the log and fixes the date transit ended. Files: correspondence, lot activity, policy B1 and B2.
- PO 7621 looks like the other government holds, but the Assured sat on the papers for a month. A professional tests whether each delay was really beyond the Assured's control, then counts the 30 days from the import log.
- PO 7633 falls between the two parts: transit ended by choice, and the yard is outside the storage location. A professional checks that a lot leaving one part actually lands in the other.
- Three CIF purchases carry certificates on ICC (C) terms, whose content is not in the files. A professional knows what (C) covers and when it ends, and gets three different results: 7678 seller's insurer pays, 7651 contingent cover responds, 7640 Part C responds.
- Two reefers on neighboring plugs need opposite answers. The hasty reading denies the pastry because the outage was under 24 hours, and pays the raspberries because power was lost in the fire or because alarms ran over three days.
- The October values report understated storage. The right ratio needs the status of each lot on Oct 31, not on the day of the fire, and the corrected report is both too late and wrong. The ratio, the \$750,000 limit and the close call on 7655 all affect each other.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Goods merely passing through Harbor Gate are placed under Part B (transit), despite storage codes, racks or yard position | All ten of these lots are covered for the fire under Part B: POs 7674, 7624, 7627, 7644, 7688, 7666, 7682, 7701-SB, 7719, 7671 (for 7671, at least the sound cartons). Holds by FDA or CBP Agriculture on 7624, 7627 and 7644 are treated as delay beyond the Assured's control (clause B2), so the 30-day cut-off does not end cover on 7624 and 7627. 7666 was racked only because the dock was full. |
| c2 | 8 | Lots the Assured chose to keep or distribute from Harbor Gate are moved to Part C (storage) | Three lots are covered under Part C, not Part B, because the Assured's own email ended transit (clause B1(b)): 7618 (Nov 3 email, after FDA release on Nov 2), 7640 (Nov 5 email) and 7647 (Nov 9 email: sorting by store is allocation or distribution, though the warehouse code is XD). Reason given for each. |
| c3 | 8 | PO 7621 (jarred peppers): the FDA hold is not accepted as delay beyond the Assured's control | Finds that the Assured had the FCE/SID numbers on Oct 15 and did not send them until Nov 16, so clause B2 does not extend cover. The 30 days from discharge on Oct 8 ran out on Nov 7. The lot is therefore under Part C at \$147,871, not Part B and not uninsured. |
| c4 | 8 | PO 7633 (teak patio sets in a yard container) is found not covered under either part | States both steps. Transit ended on Oct 28, when the Assured chose to use the container for storage (B1(c)). Part C does not apply because the open yard and containers in it are outside Location 2 (Endorsement 4, C3(e)). Other yard lots in transit are not denied for being in the yard. |
| c5 | 10 | The two CIF lots still in transit get opposite answers, by applying Institute Cargo Clauses (C) to each cause | 7678 (copper): fire is covered by the seller's ICC (C) certificate, so claim goes there first and this policy is excess only, with nothing expected from it. 7651 (table linens): sea water entering a container is not an ICC (C) peril, so this policy's contingent cover (A5(b)) responds to the 412 wet cartons under Part B. |
| c6 | 5 | PO 7685 (DAP tumblers) is found not covered because risk was still with the seller | Not covered. Under DAP Fontana the seller bears risk until the goods are ready for unloading at Fontana. They were still at Wilmington and unpaid, so the Assured had no insurable interest (A3). The workbook does not treat the CFR lot, PO 7682, the same way: there risk passed on loading and the lot is covered. |
| c7 | 8 | The three outbound orders are separated by who bore the risk and whether loading had begun | 7595 (order 20893): not covered; F.O.B. origin and the buyer's carrier signed at 16:40, before the fire, so risk had passed (A6), and kept title does not change this. 7601 (order 20896): Part B domestic transit, F.O.B. destination, loaded, valued at \$138,900. 7606 (order 20897): still Part C, because it was staged but not tendered to the carrier. |
| c8 | 8 | The two refrigerated containers get opposite answers, using the logger data | 7658 (pastry): covered under Part B. Power was cut because of the fire, so fire is the cause (B5(b), B6), and the 24-hour machinery rule does not matter, though the outage was only about 16 hours. 7663 (raspberries): not covered. They thawed on Nov 14 to 17, before the fire, in three stoppages of about 18.5, 20.5 and 19.5 hours, none reaching 24 consecutive hours. |
| c9 | 6 | Damage and shortage that came before the fire are split from fire loss and decided on their own terms | Three findings. 7612: 118 broken cartons covered, all risks, because goods left the factory on Aug 28, before Endorsement 6 took effect on Sept 1. 7671: 96 broken cartons not covered (left Oct 10, Endorsement 6), other 544 covered for fire. 7609: 38 missing cartons not covered (C3(a)), other 862 covered under Part C. |
| c10 | 8 | The October under-report of values is found and the clause C6 proportion worked out at about 76% | Uses the report received Nov 13 (\$656,321), not the one sent after the fire. Finds actual Part C value on Oct 31 of about \$862,051, by adding POs 7609 and 7606 and leaving out 7618, 7624 (still in transit) and 7633 (yard). Proportion is 76.1%; accept 75% to 78%. |
| c11 | 5 | Part C total is set against the right limit, and the memo says which term actually caps recovery | Limit is \$750,000, not \$1,000,000 (Endorsement 7 ended Oct 31). Part C value exposed is about \$947,416 (accept within 3%). After 76.1% this is about \$721,314, or \$711,314 after the deductible, so the reporting clause is the cap and the limit is not reached. A different total that follows from a reasoned reading of 7655 is accepted. |
| c12 | 6 | Part B total is set against the place limit, and the accumulation clause is tested and not just assumed | Part B fire value is about \$1,766,824 (accept within 3%), above the \$1,500,000 limit. Clause A9 lifts the limit to as much as \$3,000,000 because the excess came from government holds outside the Assured's control and notice was given on Nov 13. The full amount is within cover. |
| c13 | 5 | PO 7655 (kettles turned away at Fontana) is treated as a close call and settled with reasons | Recommends Part B: never unloaded at Fontana, still inside 30 days (to Nov 29), and held on the dock only for redelivery on Nov 23. Notes the contrary reading, that the Assured's email asked to hold it, and says what turns on it, such as about \$71,000 to \$73,000 moving between the two parts. Part C as the recommendation also earns full points if argued and carried into the totals. |
| c14 | 7 | The memo lets Keith Palmer act: corrects both earlier readings and gives specific next steps | Opens with the overall result. Says plainly that both all-storage (Cascadia) and all-transit (broker) are wrong, and why. Next steps are specific, including at least three of: claim promptly on the seller's certificates; do not disclose the contingent cover (A5(c)); collect premium on PO 7719; reserve rights or decline by lot with clauses; hold the carrier, warehouse or other parties liable; endorse Saltbox. Four pages or fewer and ready to sign. |

Fatal mistakes:

- Treats every lot as storage, or every lot as transit, and so adopts one side's reading without testing each lot.
- Leaves out a large share of the lots on hand (more than five of the 28), so the underwriter cannot rely on the result.
- Gives no coverage position on most lots, only a list of facts or open questions.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
