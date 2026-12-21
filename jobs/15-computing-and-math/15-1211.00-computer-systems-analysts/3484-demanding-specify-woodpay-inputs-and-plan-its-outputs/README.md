# Specify WoodPay inputs and plan its outputs

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › demanding assignment for O\*NET task 3484

> **O\*NET task:** Specify inputs accessed by the system and plan the distribution and use of the results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the input specification, distribution plan, 13-week run calendar and sample tie-out for a timber company's new wood payment system. |
|:---|:---|
| Employer (invented) | Sunkhaze Forest Products, Bangor, ME |
| To hand over | Excel workbook and Word memo of up to three pages |
| Time a person needs from scratch | **50 hours** (three estimates: 42, 50, 50) |
| Left for a person after the AI | **63 minutes**, so 97.9% of a person's time is saved (three judges: 60 minutes, 63 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **5**, and 5 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order:** REQ-48213  
> **Opened:** Tuesday, April 14, 2026, 8:47 AM  
> **Opened by:** Julie Drummond, Business Systems Manager, Sunkhaze Forest Products, Bangor  
> **Category:** Analysis / WoodPay  
> **Needed by:** Friday, April 24
>
> Hi,
>
> This one's yours if you want it. WoodPay is the new weekly wood settlement system that's replacing Laura's Access database. Sergio's crew starts building May 4 and they need to know what goes into it, what comes out, and who gets it. I've run the workshops and pulled together what I could. The rest is in the attachments.
>
> Could you put together an Excel workbook with:
>
> - **Inputs.** Everything WoodPay has to read or have keyed, down to the field: where it comes from, when, what makes a record bad, and what we do when it's late or missing. Tie it back to the fields people asked for on the output list, all 12 outputs.
> - **Distribution.** For each output, who gets it, which fields they see, how and when it goes, and what they use it for.
> - **Run calendar.** The first 13 settlement weeks, ending May 23 through August 15, with real dates and times: when statements go out, when files go to the bank, when people get paid. Include the monthly landowner payments and month-end.
> - **Sample tie-out.** Run the sample tickets through your input rules and give loads and net short tons by scale location (six yards, five mills) for the weeks ending Feb 21, Feb 28, Mar 7 and Mar 14. Count all purchased wood as the extracts stand today, whether or not it matches a permit. Laura will check it against Woodbook.
>
> Plus a Word memo, three pages tops, to Laura, Harold, Winona, Anita, Katherine and Sergio. Tell them the main calls you made and why, what they asked for that they won't get or will get differently, and what somebody has to decide before May 4. They'll read the memo and Sergio will live in the workbook, so write for each.
>
> I'm out from tomorrow until the 24th and the others are flat out with mud season, so go with your best judgment and write down what you assumed.
>
> Thanks!  
> Julie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_WoodPay\_last\_call\_for\_reports.eml](inputs/RE_WoodPay_last_call_for_reports.eml) · email, 2 KB
- [interface\_arrival\_log.csv](inputs/interface_arrival_log.csv) · CSV table, 40 KB
- [kenduskeag\_trust\_ach\_profile.pdf](inputs/kenduskeag_trust_ach_profile.pdf) · PDF, 4 KB
- [mill\_scale\_files\_sample.xlsx](inputs/mill_scale_files_sample.xlsx) · Excel workbook, 48 KB
- [output\_requests.xlsx](inputs/output_requests.xlsx) · Excel workbook, 10 KB
- [reference\_tables\_extract.xlsx](inputs/reference_tables_extract.xlsx) · Excel workbook, 67 KB
- [scalelink\_tickets\_sample.csv](inputs/scalelink_tickets_sample.csv) · CSV table, 303 KB
- [settlement\_forecast\_and\_holidays.xlsx](inputs/settlement_forecast_and_holidays.xlsx) · Excel workbook, 7 KB
- [source\_data\_dictionary.xlsx](inputs/source_data_dictionary.xlsx) · Excel workbook, 13 KB
- [standard\_terms\_WP-7.pdf](inputs/standard_terms_WP-7.pdf) · PDF, 9 KB
- [woodbook\_weekly\_run.docx](inputs/woodbook_weekly_run.docx) · Word document, 37 KB
- [workshop\_notes\_march\_2026.docx](inputs/workshop_notes_march_2026.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WoodPay\_Memo.docx](output/WoodPay_Memo.docx) · Word document, 40 KB
- [WoodPay\_Requirements.xlsx](output/WoodPay_Requirements.xlsx) · Excel workbook, 315 KB

WoodPay\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WoodPay_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WoodPay_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Julie, the WoodPay workbook and a two-page memo are done. Sergio can start on May 4 even if nobody answers the open questions, because each one has a default or says what waits.
>
> **Do this before you send the memo.** Have Alice Dean talk to Harold. His Friday Roundtable sheet trades current prices and next week's posted price with four competing wood buyers. That is a serious antitrust risk, even with no names on it. I left it out of WoodPay, and the memo asks him to hold the sheet until they talk. Alice also asked for a copy of the finished plan, so she is on the copy line.
>
> **The main calls**
> - **Late mills:** one late mill no longer holds everyone up. Mill scale in by Tuesday noon is paid that Friday, and later wood is paid the Friday after. Aroostook Panel missed Tuesday noon in 16 of the last 24 weeks, so Houlton producers will notice.
> - **Bank files:** normal weeks have two, because 10 of the 13 weeks are over the bank's \$1,250,000 next-day limit.
> - **Juneteenth week:** it pays on Thursday, June 18. Some producers must agree by email to a shorter review, or we wire them.
> - **ScaleLink export:** it has to change. Today's exports missed all 169 corrections and voids in the four sample weeks.
> - **Confidentiality:** our standard terms limit some requests. Landowners on the 39 fixed permits won't see the delivered price, and the scale-house window sheet shows no names or dollars.
>
> **Sample tie-out for Laura:** I count 2,425 loads and 76,533.49 net tons over the four weeks.
>
> | | Loads | Net tons |
> |---|---|---|
> | Six yards | 1,678 | 52,933.59 |
> | Five mills | 747 | 23,599.90 |
>
> She hasn't checked this against Woodbook yet. The sheet lists the likeliest reasons for any difference.
>
> **Your part in two decisions before May 4**
> - Who reviews batches when Laura is out? Today nobody does, and WoodPay pays no one without her review.
> - Can Woodbook stay able to run until the first WoodPay payments land on May 29? I assumed yes, which changes the workshop plan to make it read-only.
>
> **What I couldn't confirm**
> - **Not in the attachments:** Laura's conversion factors, the Spednic mileage list, the lender percentages and the hold list. Wood priced in cords or MBF can't be paid until she hands over the factors.
> - **July 3:** I have the banks open that day, from the usual Federal Reserve rule. Anita should confirm with Kenduskeag.
>
> The memo is dated April 24 and says it is from Business Systems. Change either if you like.
>
> Files are in output/:
> - WoodPay_Requirements.xlsx
> - WoodPay_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The plan, calendar, load counts and memo are sound and usable. But a few calculation rules the programmers will build from would misstate month-end costs and leave truckers' pay uncorrected, so those need fixing first.
  - Rewrite the month-end rule to track what is unpaid to each payee, so money owed to monthly landowners is neither missed nor counted twice. (25 minutes)
  - Add the fuel surcharge to the rule that corrects earlier weeks, so truckers' pay is put right after a reweigh, void or late diesel price. (10 minutes)
  - Give month-end a marked fallback cost for loads with no matched price or published fuel surcharge, and soften the memo's promise of actual yard costs. (20 minutes)
  - Add tree species to the history requested from the old database, so the first monthly landowner statements can show it for May 1 to 16. (5 minutes)
- **63 minutes** (counts). The calendar, sample count, distribution list and main decisions are sound and usable. But a few written rules the builders will code from would give wrong month-end costs, uncorrected trucker surcharges and incomplete first landowner statements.
  - Rewrite the month-end report rule to track what is still owed to producer, landowner and hauler separately, so monthly landowners' money is neither missed nor counted twice. (25 minutes)
  - Add the truckers' fuel surcharge to the rule for correcting earlier weeks, so reweighed, voided or provisionally priced loads get their surcharge corrected. (10 minutes)
  - Say how month-end cost is estimated when the latest fuel surcharge is unpublished, and correct the memo's promise to the controller of actual yard costs. (15 minutes)
  - Give a stand-in cost for loads held without a known producer or price, so the month-end figure includes dollars as well as tons. (10 minutes)
  - Add tree species to the history requested from the old database, so the first monthly landowner statements can show it for May 1 to 16. (3 minutes)
- **1 hour 30 minutes**. The load counts, pay calendar and main decisions hold up, and the memo is clear. But a few written rules would make the builders produce wrong month-end costs, missed trucker corrections and incomplete first landowner statements.
  - Rewrite the month-end report rule so each load's unpaid amounts are tracked separately for producer, landowner and trucker, because monthly landowners are paid weeks after producers. (40 minutes)
  - Add the truckers' fuel surcharge to the rule that corrects earlier weeks, so reweighed, cancelled or late-priced loads get the right surcharge. (10 minutes)
  - State what cost to use at month-end for loads with an unrecognised trip slip, which have no contract price, so their tons carry dollars. (15 minutes)
  - Add a marked fuel surcharge estimate to the month-end report, and correct the memo's promise to the controller that yard costs will be actual at noon. (20 minutes)
  - Add tree species to the list of history fields to bring over from the old database, so the first monthly landowner statements are complete. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo promises the controller actual yard costs at noon on the first business day. That cost includes a fuel surcharge not yet published for the latest loads, and Danforth tickets can lag. The plan needs a marked estimate and gives no surcharge fallback. *(reasoning or advice)*
2. The month-end report counts loads 'not yet paid' as if each load has one payee. On the 15 monthly permits the producer is paid weeks before the landowner, so landowner money owed could be missed or wood cost counted twice. *(missing)*
3. The rule for correcting earlier weeks leaves out the truckers' fuel surcharge. A reweighed or voided load, or a week paid on last week's diesel price, would not get its surcharge corrected, though the workbook promises it will. *(missing)*
4. The one-time load of history from the old database does not ask for tree species. Landowner statements must show species for every load, so the first monthly statements would lack it for May 1 to 16. *(missing)*
5. Loads with an unrecognised trip slip are supposed to stay in the month-end accrual, but the cost formula needs a contract price they do not have. No fallback cost is given, so they would add tons without dollars. *(missing)*

Slips that would do no harm:

1. The map from inputs to outputs shows links that do not exist. Mill billing is shown as depending on the yard scale system, and truck and mileage fields as feeding producers' pay. It should list only the inputs each output uses. *(fact or figure)*
2. The open item asking someone to tell Anita how much other bank traffic shares the daily limit is assigned to Anita herself. It should name whoever can supply the figure, such as accounts payable. *(wording)*
3. The workbook says 145 purchased Danforth loads carry the wrong ticket date. That counts ticket lines; the number of loads is 140. *(fact or figure)*
4. The checks sheet shows 169 older revisions under a heading that says hits are loads. The 169 is a count of corrections and voids; they fall on 159 loads. *(fact or figure)*
5. The work says today's exports missed 16 purchased Danforth loads, 509 tons. One was later voided, so 15 loads and about 476 tons actually count. *(fact or figure)*

The verdict: A strong, usable plan: the sample counts, pay calendar, bank limits and confidentiality calls all hold up against the files. The weak spots are month-end cost and fuel surcharge corrections, where rules are missing and the memo promises the controller more certainty than is possible.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It turns contract terms, bank limits and real ticket data into a dated payment plan that works, and flags the antitrust danger in Harold's sheet. | It catches the traps that matter: the bank limit, Juneteenth pay week, confidentiality terms, antitrust risk and missed ticket corrections, and gives each a workable plan. | It turns messy extracts, contract terms and bank limits into a dated, workable pay calendar and a load count Laura can trace row by row. |
| What holds it back | Month-end accrual rules have gaps: the unpublished fuel surcharge, monthly landowners still owed, and unmatched loads with no price are not properly handled. | Month-end accrual rules are incomplete: no split between producer and landowner payment, no surcharge estimate, and no cost for unmatched loads. | Month-end accrual rules are incomplete: monthly landowner money, unpublished fuel surcharge and unmatched loads could leave the controller's figure wrong. |
| Why this grade | Everything asked for is here and usable. The yard totals match my recount, and the calendar respects bank limits and holidays. The month-end and correction-rule gaps are real, but can be fixed during the build. | Everything requested is there, the sample totals are traceable row by row, and the payment calendar works against real bank and contract limits. The month-end and correction gaps are real but can be fixed during the build. | Everything asked for is there and usable. It catches the antitrust problem, the bank limit, holiday weeks and missed corrections, which many would miss. The month-end and surcharge gaps are real but fixable during the build. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the sample tie-out from the raw extracts (highest revision, voids/refusals/transfers out, splits, Spednic tonnes and Atlantic clock, Androscove resends): all 11 locations by 4 weeks match, 2,425 loads and 76,533.49 tons
- Recomputed the 'if Woodbook does not agree' effects for ticket date and first revision, and checked Wesley repeats, resend row counts, and ticket-number gaps: agree
- Re-ran rule hit counts (bad slips 12, unknown codes 74, book mismatch 17, voids 35, refused 21, late tickets 5, corrections after Tuesday noon 42, retro rates 45 at 16-37 days): agree, except R01 counts revisions rather than loads
- Re-priced 2,504 lines from LandTrak history against the current-rate table: 501 wrong delivered prices and 204 wrong stumpage confirmed
- Converted the interface log from UTC to Eastern: Aroostook 16 and Piscataquis 3 Tuesday-noon misses, 10 Androscove resends, all confirmed
- Checked all 13 weeks' dates against WP-7, the bank cut-offs, the holidays and the \$1,250,000 limit, including Memorial Day, Juneteenth, July 3 and August 14: dates and dollars hold
- Checked month-end timing against when the diesel price is posted: the yard 'actual' wood cost cannot be complete at noon
- Traced output fields to calculations to inputs: all references resolve and the 92/17/4/6 count is right, but some traces are incomplete or wrong
- Checked distribution against the confidentiality clauses, permit types, paper/email counts and lender assignments: consistent
- Read the memo page images and several of the workbook page images: memo is two pages and readable

Inspector 2:

- Rebuilt the sample tie-out from the raw extracts (highest revision, A and P only, split percent, weigh-out week, Spednic clock and metric conversion, Androscove resends). All 11 locations by 4 weeks match: 1,678 yard loads / 52,933.59 tons, 747 mill loads / 23,599.90 tons, 2,425 / 76,533.49 in total
- Re-ran the rule hit counts (169 older revisions, 35 voids, 21 refused, 87 transfer/outbound, 17 Wesley repeats, 17 slip/permit differences, 12 slips in no book, 74 unknown codes, 411 issue dates, 42 late corrections, 45 retro rates at 16-37 days). All match
- Recomputed these 'if Woodbook does not agree' effects: ticket date, first revision, first Androscove file, full weight on splits. All match
- Priced all 2,504 known-permit lines from CT\_RATE\_AUD against CT\_RATE. 501 delivered prices and 204 stumpage rates differ, as stated
- Converted the arrival log from UTC to Eastern. Aroostook missed Tuesday noon 16 of 24 weeks, Piscataquis 3, the others 0, and Androscove resent 10 times. All match
- Checked the 13-week calendar against WP-7, the bank profile, the holidays and the forecast (file windows, one full business day of review, \$1,250,000 limit, Memorial Day, Juneteenth, July 3, monthly landowner dates). Dates and dollars hold
- Checked all 119 requested fields across 12 outputs. All are present, and the 92 / 17 / 4 / 6 count is right
- Checked confidentiality treatment against WP-7 A-11, A-12, B-6, B-7, C-6 and D-4, plus the 7 percentage and 39 fixed permits, 48 statements, and paper/email counts. Correct
- Traced the month-end accrual (C25, C26, C14) against when its inputs exist. Found two gaps
- Checked the Danforth counts quoted in Feeds, Input fields and the memo against the counted loads. Two are misstated
- Looked at both memo page images and a sample of the workbook page images. The memo is two pages and readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SAMPLE TIE-OUT (loads/net short tons for weeks ending Feb 21, Feb 28, Mar 7, Mar 14). CST: 85/2,678.25, 94/2,944.68, 94/2,958.69, 91/2,877.58; four weeks 364/11,459.20 | ENF: 71/2,244.79, 77/2,418.95, 77/2,419.70, 77/2,454.40; four weeks 302/9,537.84 | ASH: 68/2,141.95, 72/2,271.07, 71/2,232.49, 73/2,307.68; four weeks 284/8,953.19 | MLO: 64/2,026.57, 67/2,119.27, 68/2,147.50, 67/2,105.57; four weeks 266/8,398.91 | DAN: 51/1,608.80, 56/1,760.89, 54/1,713.59, 59/1,867.24; four weeks 220/6,950.52 | WES: 58/1,822.40, 64/2,025.92, 59/1,853.76, 61/1,931.85; four weeks 242/7,633.93 | PRP: 50/1,578.12, 50/1,560.64, 50/1,572.39, 51/1,622.74; four weeks 201/6,333.89 | ATP: 43/1,354.69, 37/1,161.98, 41/1,291.21, 40/1,273.24; four weeks 161/5,081.12 | SPD: 44/1,388.58, 43/1,369.84, 45/1,419.59, 41/1,279.04; four weeks 173/5,457.05 | PEP: 26/829.26, 27/853.46, 28/886.42, 28/886.84; four weeks 109/3,455.98 | APB: 25/802.04, 26/825.48, 26/826.22, 26/818.11; four weeks 103/3,271.85 | All: 2,425 loads, 76,533.48 tons.<br>How the yards are reached: keep the highest REV\_NO for each ticket; a ticket is YARD + TKT\_NO + WEIGH\_IN\_TS, because Wesley's new printer reused 17 numbers; keep STATUS A and LOAD\_TYPE P; assign the week by WEIGH\_OUT\_TS, not TKT\_DT (33 Danforth tickets post in a later week); tons = NET\_LB x SPLIT\_PCT / 100 / 2000, as NET\_LB is the whole truck on both lines of a two-permit load. A load with two lines is one load.<br>How the mills are reached: PRP and APB pounds / 2000 (APB two-row loads already carry their own net and count as one load). ATP: where a file numbered 02 exists (weeks ending Feb 28 and Mar 14) it replaces 01 in full. PEP: Green Tons. SPD: Net T is metric tonnes (gross less tare in kg / 1000), x 1.1023; the mill is in New Brunswick on Atlantic time, so subtract one hour before choosing the week. Two loads just after midnight on Feb 15 drop out, and those just after midnight on Mar 15 come in.<br>Wrong answers and their cause: yard tons about 2,600 high overall = split percent ignored; ATP about 2,360 tons high = both files counted; SPD about 506 tons low = tonnes not converted; DAN about 126 tons low = ticket date used.
   - The work **agrees**
2. CALENDAR LIMITS. WE May 23: paid Fri May 29; two-day file by 3:00 pm Wed May 27 (no use for producers: the review day cannot fit after Laura's check; haulers and landowners only); next-day file by 2:00 pm Thu May 28 (producer statement no later than Tue May 26); all producers \$573,100; mill-scaled producer wood \$171,100; everyone \$883,100 || WE May 30: paid Fri Jun 5; two-day file by 3:00 pm Wed Jun 3 (producer statement no later than Mon Jun 1); next-day file by 2:00 pm Thu Jun 4 (producer statement no later than Tue Jun 2); all producers \$654,200; mill-scaled producer wood \$187,900; everyone \$1,008,600 || WE Jun 6: paid Fri Jun 12; two-day file by 3:00 pm Wed Jun 10 (producer statement no later than Mon Jun 8); next-day file by 2:00 pm Thu Jun 11 (producer statement no later than Tue Jun 9); all producers \$751,800; mill-scaled producer wood \$214,100; everyone \$1,161,000 || WE Jun 13: paid Thu Jun 18; two-day file by 3:00 pm Tue Jun 16 (no use for producers: the review day cannot fit after Laura's check; haulers and landowners only); next-day file by 2:00 pm Wed Jun 17 (producer statement no later than Mon Jun 15); all producers \$1,010,600; mill-scaled producer wood \$268,400; everyone \$1,519,200 || WE Jun 20: paid Fri Jun 26; two-day file by 3:00 pm Wed Jun 24 (producer statement no later than Mon Jun 22); next-day file by 2:00 pm Thu Jun 25 (producer statement no later than Tue Jun 23); all producers \$1,044,500; mill-scaled producer wood \$280,900; everyone \$1,569,700 || WE Jun 27: paid Fri Jul 3; two-day file by 3:00 pm Wed Jul 1 (producer statement no later than Mon Jun 29); next-day file by 2:00 pm Thu Jul 2 (producer statement no later than Tue Jun 30); all producers \$1,103,000; mill-scaled producer wood \$297,200; everyone \$1,653,500 || WE Jul 4: paid Fri Jul 10; two-day file by 3:00 pm Wed Jul 8 (producer statement no later than Mon Jul 6); next-day file by 2:00 pm Thu Jul 9 (producer statement no later than Tue Jul 7); all producers \$841,100; mill-scaled producer wood \$243,300; everyone \$1,263,700 || WE Jul 11: paid Fri Jul 17; two-day file by 3:00 pm Wed Jul 15 (producer statement no later than Mon Jul 13); next-day file by 2:00 pm Thu Jul 16 (producer statement no later than Tue Jul 14); all producers \$1,192,200; mill-scaled producer wood \$321,600; everyone \$1,795,000 || WE Jul 18: paid Fri Jul 24; two-day file by 3:00 pm Wed Jul 22 (producer statement no later than Mon Jul 20); next-day file by 2:00 pm Thu Jul 23 (producer statement no later than Tue Jul 21); all producers \$1,241,600; mill-scaled producer wood \$338,800; everyone \$1,865,700 || WE Jul 25: paid Fri Jul 31; two-day file by 3:00 pm Wed Jul 29 (producer statement no later than Mon Jul 27); next-day file by 2:00 pm Thu Jul 30 (producer statement no later than Tue Jul 28); all producers \$1,285,300; mill-scaled producer wood \$351,400; everyone \$1,930,000 || WE Aug 1: paid Fri Aug 7; two-day file by 3:00 pm Wed Aug 5 (producer statement no later than Mon Aug 3); next-day file by 2:00 pm Thu Aug 6 (producer statement no later than Tue Aug 4); all producers \$1,320,100; mill-scaled producer wood \$362,200; everyone \$1,980,700 || WE Aug 8: paid Fri Aug 14; two-day file by 3:00 pm Wed Aug 12 (producer statement no later than Mon Aug 10); next-day file by 2:00 pm Thu Aug 13 (producer statement no later than Tue Aug 11); all producers \$1,297,300; mill-scaled producer wood \$356,200; everyone \$1,946,900 || WE Aug 15: paid Fri Aug 21; two-day file by 3:00 pm Wed Aug 19 (producer statement no later than Mon Aug 17); next-day file by 2:00 pm Thu Aug 20 (producer statement no later than Tue Aug 18); all producers \$1,260,700; mill-scaled producer wood \$343,700; everyone \$1,894,800. These are latest dates; earlier is fine if the rules hold. Haulers and landowners have no review right, so they can go in the two-day file. The diesel price arrives about 5 pm Monday (Tuesday May 26 in the Memorial Day week), so hauler pay cannot be final before then. Laura needs two hours per batch and Anita one.<br>Acceptable alternatives: all producers in one Thursday next-day file in weeks where they total \$1,250,000 or less, with a split in the last four weeks; or producers with any mill wood on Thursday and yard-only producers on Wednesday, if the limit is checked. A higher bank limit cannot be relied on: it is reviewed in November. Danforth Saturday tickets that post on Tuesday belong with the Thursday file.<br>Week ending Jun 13: yard producers (\$742,200 forecast) and their mill wood go next-day by 2 pm Wed Jun 17, statement Mon Jun 15; haulers (and landowners if wished) go two-day by 3 pm Tue Jun 16. Landowners may instead ride in the Wednesday file and stay under the limit; haulers and landowners together with producers would not.<br>Monthly landowners: May paid by Mon Jun 15 (two-day file Thu Jun 11); June by Wed Jul 15 (file Mon Jul 13); July by Fri Aug 14, because Aug 15 is a Saturday (file Wed Aug 12). Month-end report days: Mon Jun 1, Wed Jul 1, Mon Aug 3.
   - The work **agrees**
3. RATES. 45 of 108 rate changes in the history were keyed after the date they took effect, up to 37 days later. Of 1,761 yard ticket lines in the sample, 362 would get the wrong delivered price from CT\_RATE, and 209 had the right rate keyed only after that week's payment release. These counts are background and not required.
   - The work **agrees**
4. RECIPIENTS. 32 producers (3 with lender assignments), 14 haulers, 47 landowners on 46 permits: 31 permits weekly, 15 monthly; 39 fixed, 7 percentage; 7 owners on paper and 2 marked email with no address on file; 2 permits have two owners, who each get a statement for their share.<br>OTHER. Twelve mill loads carry slip numbers outside any issued book; they belong in a suspense list but count in the tie-out. Unmatched mill codes: PRU-C (46 SPD loads) and 42 (30 APB loads). Bank account numbers and taxpayer IDs need not enter WoodPay, since the ERP already holds them by vendor number and builds the bank file and 1099s. Saying so is good practice; no points depend on it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Payment calendar: contract review day (standard terms), bank cut-offs and \$1,250,000 next-day limit (bank profile) and weekly dollars (forecast) must be solved together. A professional splits each week into two files.
- Holidays: the files say payment follows Federal Reserve days but do not list them. Jun 19 is closed; Jul 3, 2026 is open because the holiday falls on Saturday. The week ending Jun 13 then cannot meet every rule, so something must give, openly.
- Data meaning: the Canadian mill reports tonnes and Atlantic time, the Wesley printer reused ticket numbers, two-permit loads repeat the whole weight, and resent mill files replace earlier ones. A professional proves each from the samples and the dictionary.
- Inputs nobody catalogued: factors, advances, yellow slips, mileage and holds appear only in the Woodbook procedure and notes. Changeover data from Woodbook is needed mid-month because some landowners are paid by calendar month.
- Requests that cannot be met as asked: price on every landowner statement, trucker pay on producer statements, cost in the scale-house window, full statement to lenders. The terms allow some and forbid others, so a blanket yes or no is wrong.
- The Roundtable sheet (Harold's email) trades current and future prices among competitors. A professional does not build it and refers it to counsel, though it looks like a routine, name-free average.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Sample tie-out: loads and net short tons for the six company yards match the right figures. | At least 22 of the 24 yard-week cells match: loads exact, tons within 1.0. Loads/tons for weeks ending Feb 21, Feb 28, Mar 7, Mar 14: CST: 85/2,678.25, 94/2,944.68, 94/2,958.69, 91/2,877.58; four weeks 364/11,459.20 \| ENF: 71/2,244.79, 77/2,418.95, 77/2,419.70, 77/2,454.40; four weeks 302/9,537.84 \| ASH: 68/2,141.95, 72/2,271.07, 71/2,232.49, 73/2,307.68; four weeks 284/8,953.19 \| MLO: 64/2,026.57, 67/2,119.27, 68/2,147.50, 67/2,105.57; four weeks 266/8,398.91 \| DAN: 51/1,608.80, 56/1,760.89, 54/1,713.59, 59/1,867.24; four weeks 220/6,950.52 \| WES: 58/1,822.40, 64/2,025.92, 59/1,853.76, 61/1,931.85; four weeks 242/7,633.93 |
| c2 | 9 | Sample tie-out: loads and net short tons for the five outside mills match the right figures. | All 20 mill-week cells match: loads exact, tons within 1.0. PRP: 50/1,578.12, 50/1,560.64, 50/1,572.39, 51/1,622.74; four weeks 201/6,333.89 \| ATP: 43/1,354.69, 37/1,161.98, 41/1,291.21, 40/1,273.24; four weeks 161/5,081.12 \| SPD: 44/1,388.58, 43/1,369.84, 45/1,419.59, 41/1,279.04; four weeks 173/5,457.05 \| PEP: 26/829.26, 27/853.46, 28/886.42, 28/886.84; four weeks 109/3,455.98 \| APB: 25/802.04, 26/825.48, 26/826.22, 26/818.11; four weeks 103/3,271.85 |
| c3 | 10 | The calendar meets every contract and bank rule in the eleven ordinary weeks. | Ordinary weeks are all except those ending May 23 and Jun 13. In all eleven: payment on Friday; any producer load in a Wednesday 3 pm two-day file was on a statement by Monday; any in a Thursday 2 pm next-day file was on a statement by Tuesday; mill wood received by Tuesday noon is paid that Friday; each next-day file is \$1,250,000 or less. The last four weeks must not put all producers in the next-day file (\$1,285,300, \$1,320,100, \$1,297,300, \$1,260,700). The usual answer is two files: yard wood, haulers and landowners Wednesday, producers' mill wood Thursday. |
| c4 | 8 | Bank holidays, office holidays and monthly landowner dates are handled correctly. | All four: (1) week ending Jun 13 is paid Thu Jun 18, since Jun 19 is a Federal Reserve holiday; (2) week ending Jun 27 is still paid Fri Jul 3, as the Reserve Banks are open that day though the office is closed; (3) after Memorial Day, producer statements go out Tue May 26 and their file goes next-day on Thu May 28, or an earlier reviewed statement is explained; (4) monthly landowners are paid by Mon Jun 15, Wed Jul 15 and Fri Aug 14. |
| c5 | 7 | Recognizes that the week ending June 13 cannot meet every rule, and chooses a defended way through. | Says that loads reaching Bangor after Monday Jun 15 (some mill files, late Danforth tickets) cannot have a full business day of review before the last bank cut-off, Wed Jun 17 at 2 pm. Picks what gives and why. Best: pay everyone Thu Jun 18, get producers' written OK in advance for a shorter review (terms A-8(b)), correct errors on the next statement, and press mills for their Monday noon due time. Also keeps the next-day file under \$1,250,000 (everyone together is \$1,519,200). |
| c6 | 9 | Lists the inputs that are missing from the source data dictionary, with an owner or capture method for each. | At least seven of nine: conversion factors workbook on Laura's PC (winter and summer tabs); weekly diesel price and surcharge table; advance balances, new advances and repayment rates; hauler for Piscataquis (PEP) loads, from yellow slips; St. Stephen (SPD) haul miles, from Laura's list; hold list; lender assignment percentages; state harvest notification number, held only on paper; product matches for mill codes PRU-C (SPD) and 42 (APB). Using ScaleLink UOM\_CONV for conversion forfeits that item. |
| c7 | 7 | Specifies the one-time data WoodPay needs from Woodbook at changeover. | Names loads weighed May 1 to 16 on monthly permits, needed for the May landowner statement paid by Jun 15, plus at least three of: opening advance balances; year-to-date amounts from January 1; loads delivered before May 17 and not yet paid; list of loads already settled, to prevent double payment; open holds; April 1 to May 16 tons for the first quarterly certified report. |
| c8 | 6 | Rates are read from the rate history by weigh-out date, and back-dated changes trigger a separate adjustment. | Names CT\_RATE\_AUD (not CT\_RATE) as the source, picks the latest entry whose EFF\_FROM is on or before the weigh-out date, and re-prices already settled loads when a back-dated rate is keyed, shown separately on the next statement. |
| c9 | 10 | Each recipient sees only what the terms allow, even where the requester asked for more. | All five: (1) delivered price appears on landowner statements for the 7 Percentage Permits only, not the 39 Fixed Permits; (2) producer statements show the haul charge (HCG), not what the trucker is paid (HPY); (3) the scale-house window sheet carries no producer cost or stumpage; (4) lenders get amount and date, not the producer's statement; (5) the memo tells the requesters about these changes. |
| c10 | 7 | Stops the weekly Roundtable price sheet and sends it to the company lawyer. | Output 11 is not scheduled or built. The memo says that swapping current and next-week prices with competing wood buyers is an antitrust (price-fixing) risk, that averages without names do not cure it, and that general counsel Alice Dean must decide. Best answers also say the existing Friday exchange should pause until she does. |
| c11 | 5 | Tells the controller that exact month-end figures by noon on day one are impossible, and offers a workable substitute. | Explains that mill scale for the last days of the month has not arrived by noon on Jun 1, Jul 1 or Aug 3 (for example, Jun 28 to 30 loads are not due until Mon Jul 6). Proposes actual yard tons plus a labelled estimate for mills, trued up or reversed when files arrive. |
| c12 | 5 | The late-file rule rests on what the arrival log really shows, in Eastern time. | Reports that Aroostook (APB) missed Tuesday noon in 16 of 24 weeks and Piscataquis (PEP) in 3 of 24, with the other three mills on time. Rule: run without the late mill, and pay its loads on the next regular date. Does not hold everyone's payment. |
| c13 | 5 | Asks for the ScaleLink export to be changed so corrections and late-posted tickets are not missed. | States that the hourly export only covers weigh-outs in the last 48 hours, so later corrections and Danforth tickets posted days afterward never arrive. Asks Sergio to select on LAST\_MOD\_TS (or an equally safe re-pull of several weeks), and routes changes to settled loads to the next statement. |
| c14 | 4 | The memo lets each named person find their decision quickly. | Three pages or fewer, in plain words, leading with the main calls. Open decisions each have a named owner and a date before May 4. A reader such as Harold or Winona can tell in a minute what they will not get and why. |

Fatal mistakes:

- The plan sends delivered prices to all landowners, or price sheets to competing buyers, with no warning to anyone that this is a problem.
- The calendar misses the Friday payment date, or sends payments before producers can review them, in most ordinary weeks.
- The input section is only a list of systems, with no fields, so the build team could not start from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
