# Design a time-of-use billing test set

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14638

> **O\*NET task:** Design test plans, scenarios, scripts, or procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design twelve overnight test bills, with exact expected results, for a new residential time-of-use electric rate, and explain what they will not prove. |
|:---|:---|
| Employer (invented) | Black Prairie Utility Services, Tupelo, MS |
| To hand over | Excel test workbook and one-page Word note |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **10 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 8 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-26-0137**
>
> **Opened by:** Christine Robinson, QA Manager, Black Prairie Utility Services, Tupelo  
> **Date opened:** Tuesday, January 20, 2026  
> **Due:** Monday, January 26, 2026, end of day  
> **Change:** CR-4417, residential time-of-use billing (Schedule RT-1), MeterLine release 26.1  
> **Member utility:** Twentymile Electric Power Association
>
> **Work requested**
>
> Design the billing test set for CR-4417. It runs on BillRig on the two nights Clyde has booked, and the results go to the release decision.
>
> Please hand over two files:
>
> 1. **CR-4417_Test_Set.xlsx**, built on the BillRig load template. It needs every slot, load, Peak Event and expected bill, complete and within the rig's limits. Grace Yang will load it as it stands. For each slot, say in the Purpose column what it is there to catch. Grace has not worked on this change, and she will be the one telling Jeremy what a mismatch points to.
>
> 2. **CR-4417_Test_Note.docx**, one page, to me. Tell me how you divided the slots between the two nights and why, what we still will not know about RT-1 billing after both nights have run, and anything that has to be settled or corrected, and by whom. I will use it in the release meeting on February 3 with Gregory Hansen and Jeremy Webb, who will not have the workbook open.
>
> The test set covers what is in CR-4417 only. Enrollment, event calling, meter exchanges and bill print have their own work orders.
>
> **Attached**
>
> - RT-1_Rate_Schedule.pdf
> - CR-4417_Requirements_v1.3.docx
> - CR-4417_Design_Note.docx
> - CR-4417_mail_thread.eml
> - RT1_rig_tables.csv
> - HES_interval_layout.txt
> - HES_sample_20260105-07.csv
> - BillRig_Operators_Guide_r7.pdf
> - BillRig_Load_Template_r7.xlsx
> - BillRig_booking.eml
>
> Christine Robinson  
> QA Manager  
> crobinson@blackprairieus.coop

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BillRig\_Load\_Template\_r7.xlsx](inputs/BillRig_Load_Template_r7.xlsx) · Excel workbook, 14 KB
- [BillRig\_Operators\_Guide\_r7.pdf](inputs/BillRig_Operators_Guide_r7.pdf) · PDF, 5 KB
- [BillRig\_booking.eml](inputs/BillRig_booking.eml) · email, 1 KB
- [CR-4417\_Design\_Note.docx](inputs/CR-4417_Design_Note.docx) · Word document, 37 KB
- [CR-4417\_Requirements\_v1.3.docx](inputs/CR-4417_Requirements_v1.3.docx) · Word document, 39 KB
- [CR-4417\_mail\_thread.eml](inputs/CR-4417_mail_thread.eml) · email, 3 KB
- [HES\_interval\_layout.txt](inputs/HES_interval_layout.txt) · text, 1 KB
- [HES\_sample\_20260105-07.csv](inputs/HES_sample_20260105-07.csv) · CSV table, 22 KB
- [RT-1\_Rate\_Schedule.pdf](inputs/RT-1_Rate_Schedule.pdf) · PDF, 6 KB
- [RT1\_rig\_tables.csv](inputs/RT1_rig_tables.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CR-4417\_Test\_Note.docx](output/CR-4417_Test_Note.docx) · Word document, 38 KB
- [CR-4417\_Test\_Set.xlsx](output/CR-4417_Test_Set.xlsx) · Excel workbook, 32 KB

CR-4417\_Test\_Note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CR-4417_Test_Note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Christine,
>
> The test set and the one-page note for February 3 are done. The test set uses all 12 slots, and I checked it against the limits in the BillRig guide. I calculated the expected bills twice by separate methods, and the two agree. Nothing has been run on the rig or through its loader.
>
> **Act on these before Tuesday**
> - **Jeremy's design note has faults that will fail the first bills.** It counts days from elapsed seconds, so cycle 2 (March 2 to 27) comes out at 24 days instead of 25. Each Customer Charge would be \$18.00 instead of \$22.50, or \$954 across the 212 bills. On-Peak hours also shift by an hour after the March 8 clock change. The note lists the rest. It is better to fix these before 5:30 Tuesday than to spend the night confirming them.
> - **There is no booked night to re-test a fix before production on February 20.** The next open night is March 10, and I suggest asking Clyde to hold it now.
> - **Grace should check one format with Clyde.** The template and guide don't say how to fill in the Night column on the Events sheet. I used 1 and 2.
>
> **How the nights are split**
> - **Night 1** uses the real dates of cycles 2, 5 and 9, plus one bill for each hold code.
> - **Night 2** is mostly what first matters from June. Three hold checks that apply from the first bills are also there, because Night 1 had no room. The note says what each one risks.
>
> **What I assumed**
> - Pamela's January 12 answers replace version 1.3: 48 missing readings, 2 kWh, no event price on filled readings, and 4:00 p.m. exactly is on time.
> - Independence Day is Friday, July 3, the observed day in the rate schedule. Appendix B has July 4.
> - A Peak Event with late notice does not use up one of the ten for the year. Pamela needs to confirm this before Thursday's load. If she disagrees, only N2-04 changes, and the replacement figures are at the top of the "If it fails" sheet.
>
> I added three sheets that the loader ignores. "If it fails" is for Grace: for each slot it gives the figures each likely fault would produce and what they point to. "Workings" and "Coverage" show the basis for the expected bills.
>
> Files are in output/:
> - CR-4417_Test_Set.xlsx
> - CR-4417_Test_Note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated all twelve expected results and they match; the workbook keeps to the rig's limits. The note is clear and fits one page. The late-notice question is openly flagged, with replacement figures ready, so the overlap is harmless.
- **Nothing** (the middle answer). All twelve expected bills matched my own recalculation, and the workbook keeps within the test rig's limits. The note's early instruction on late-notice events is a small slip; the open question sits beside it, with replacement figures ready.
- **Nothing**. I recalculated all twelve expected results and they match, within the rig's limits. The note is clear and fits one page. The late-notice item is openly marked unsettled just below, follows the written requirement, and matters only from December.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. In the note's table, take the late-notice counting point off Jeremy's January 27 corrections and have him change it only if Twentymile answers that late events don't count.
- **10 minutes** (counts). In the note's action table, take the late-notice counting item off Jeremy's January 27 fix list and make it depend on Pamela's answer: change the code only if she says late events don't count.
- **10 minutes**. In the note's table, take the late-notice counting point out of Jeremy's January 27 corrections and say he changes it only if Pamela at Twentymile answers that late events don't count.

### Confirmed mistakes

Mistakes that matter:

1. The note tells the developer to correct, by January 27, code that counts a late-notice event toward the yearly limit of ten. The same table asks Twentymile, by January 29, whether that counting is right. The fix should wait for the answer. *(reasoning or advice)*

The verdict: A strong, loadable test set: all twelve expected results are correct, the rig's limits are met, and likely faults are explained clearly. The one-page note is sound, except that it orders one code fix before the rule behind it is settled.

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
| What it does best | All twelve expected results are correct, and each test is built so a mismatch points Grace to a specific likely fault. | All twelve expected bills match an independent recalculation, and a lookup sheet tells Grace which fault each mismatch points to. | All twelve expected bills recompute exactly, and each slot is built so a mismatch points Grace to a specific fault. |
| What holds it back | The note tells Jeremy to correct late-notice event counting two days before Twentymile is due to say whether it is wrong. | The note tells Jeremy to change how late-notice events are counted two days before Pamela is due to say which way is right. | The note tells Jeremy to fix late-notice event counting by January 27, before Twentymile has answered whether that counting is wrong. |
| Why this grade | I recalculated every expected bill and all matched. The tests fit the rig's limits, put the first real bills on the firm night and explain failures well. One fix is requested too early, but the open question is flagged. | The workbook is within the guide's limits and its expected bills are right. Night 1 covers the real first bills. The one-page note finds serious design faults early. One instruction runs ahead of an open question, which is easily fixed. | The test set can be loaded as it stands, its expected bills are right, and the riskiest first bills run on the guaranteed night. One instruction to the developer is premature, but the open question is clearly flagged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own RT-1 billing engine from the rate schedule, requirements v1.3, the January 12 and 15 mail and the rig tables. It matched all 12 slots on Expected: status, kWh, every dollar line and total, with no differences.
- Rig limits: From and To dates, 1-45 day periods, interval values, 40 load rows per slot, one-day stamp window, 15 events per night and event order all pass.
- Template structure: sheet names and headers are unchanged, the added sheets come after the template sheets, and dates and stamps are stored as text.
- Converted every load row from UTC to Central time: all dates, weekdays, clock times and On-Peak/Off-Peak notes are correct, including March 8 and November 1.
- Events: length, start on the hour, on-time or late notice, and the count to ten all agree with the notes on the Events sheet.
- Hold slots: gap lengths, missing counts (48 and 49) and register differences (2.000, 2.001, 4 and 10 kWh) are as described, and the H1/H2/H3 order is right.
- Simulated most of the faults on 'If it fails' (clock, stamp, season, holiday, notice, event limit, fill) and worked the rounding, FCA and Customer Charge rows by hand. Every figure checked agreed.
- N2-04 replacement figures if late events count toward the ten: confirmed at 97.400, 654.600 and 9.000 kWh, total \$106.64.
- Test note: 24 days instead of 25, \$18.00 instead of \$22.50, \$954 across 212 bills, booking dates, March 10, July 3 observed and the design-note faults all agree with the inputs. It fits on one page.
- Looked at the note page image and the 14 workbook page images: nothing is cut off or overlapping in a way that affects use.

Inspector 2:

- Rebuilt an RT-1 billing engine from the rate schedule, requirements v1.3 and the January 12 answers, and billed all 12 slots: every status, kWh, dollar line, FCA, Customer Charge and total on the Expected sheet matched with no differences.
- Checked the rig limits: From and To dates, 24 to 36 day periods, interval values 0 to 12 kWh with three decimals, at most 20 load rows per slot (limit 40), load stamps within one day of the period, 5 and 12 events per night (limit 15), events in start order, 6 slots per night. All passed.
- Compared the workbook with the template: the original sheet names, order and column headers are unchanged, the three added sheets come last, and there are no formulas in the loader sheets.
- Checked every event for local time, 2 to 4 hour length, start on the hour, and on-time or late notice against the 4:00 p.m. cutoff in CST and CDT. All are as the notes state, and the on-time count reaches ten on December 10 and eleven on December 17.
- Simulated most of the faults on the 'If it fails' sheet (single UTC offset, standard time all year, no UTC conversion, end stamp read as start, weekend and holiday errors, late events charged, fill methods, November 1 overwrite, event limit, season errors) and worked the Customer Charge, FCA and rounding rows by hand. The figures matched.
- Recalculated the alternative N2-04 bill if late-notice events use up one of the ten: 97.400, 654.600 and 9.000 kWh, total \$106.64, as stated. No other slot changes.
- Checked the hold slots: N1-04 has a longest gap of 9 and 49 missing, N1-05 has gaps of 7 and 49 missing, N1-06 is +2.001 kWh, N2-06 is -2.001 kWh, N2-02 is exactly 2.000 kWh, and N2-05 has 48 missing in gaps of 8 with a register rollover. All are right.
- Checked the note and message against the inputs: 24 days against 25, \$18.00 against \$22.50, \$954 across 212 bills, booking dates, July 3 observed holiday, the January 12 answers, the design-note faults and the March 10 fallback. All are supported.
- Viewed the note's page image and a Slots page image: the note fits on one page, and the text is readable with nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Open CR-4417\_Test\_Set.xlsx. Most checks are a search on the Loads sheet for a date and UTC stamp, then a look at that slot's From and To dates (Slots) and its Expected row. All stamps are UTC and mark the END of a 15-minute interval. Any dates or kWh amounts are acceptable if they meet the condition; the reference set below is one good answer, not the only one. A base load of zero is allowed. Where base load is not zero, add it in.
   - The work **agrees**
2. THE IDEA. A test is worth something only if a wrongly built engine would give a different bill. A load that earns the same bill whether the rule is followed or broken proves nothing. Several obvious tests here fail that way: load at 2 a.m. on the clock-change Sunday (Sundays are Off-Peak all day), July 4 (a Saturday), Memorial Day and Thanksgiving (May and November have no On-Peak hours), and a gap wholly inside one price period (averaging and a straight line give the same total).
   - The work **agrees**
3. CLOCK. US daylight time in 2026 starts Sunday March 8 and ends Sunday November 1. Before March 8 and from November 1 local time is UTC minus 6; between, UTC minus 5.<br>Interval-end stamps (first On-Peak / last On-Peak interval of a weekday; the neighbours just outside are Off-Peak):<br>- Winter, March 2 to 6: 11:15Z / 15:00Z. Outside: 11:00Z and 15:15Z.<br>- Winter, March 9 to 31: 10:15Z / 14:00Z. Outside: 10:00Z and 14:15Z.<br>- Summer, June to September: 19:15Z / 01:00Z next day. Outside: 19:00Z and 01:15Z next day.<br>- December: 11:15Z / 15:00Z. Outside: 11:00Z and 15:15Z.<br>Billing period: first interval ends 00:15 local on From; last ends 00:00 local on To. For From 2026-03-02 To 2026-03-27 that is 2026-03-02T06:15Z to 2026-03-27T05:00Z.<br>March 8 has 92 intervals; the hour from 2 to 3 a.m. does not exist. The last interval before it ends 08:00Z and the first after it ends 08:15Z. November 1 has 100 intervals; 1 to 2 a.m. happens twice, ending 06:15Z to 07:00Z and 07:15Z to 08:00Z.<br>4:00 p.m. notice cutoff: 21:00:00Z on daylight time, 22:00:00Z on standard time.
   - The work **agrees**
4. WORKING ANY EXPECTED BILL. P1 prices: summer On-Peak 0.21500, winter On-Peak 0.18500, Off-Peak 0.06250, Peak Event 0.48000, Customer Charge 22.50. P2 (use on and after October 1): winter On-Peak 0.19300, Off-Peak 0.06550, Peak Event 0.50000, Customer Charge 24.00. FCA 2026: Mar 0.02104, Apr -0.00150, May 0.02215, Jun 0.02450, Jul 0.02518, Aug 0.02491, Sep 0.02302, Oct 0.02076, Nov 0.01942, Dec 0.02163; take the month of the day BEFORE the To date and apply it to all kWh. Customer Charge is the one in effect on the day before To, times days/30 only if days are under 25 or over 35. Round each line to the cent, exact halves away from zero, then add. Gap limits in force are 8 in a row and 48 in all; the register limit is 2 kWh (the mail thread replaces the 96 and 5 in requirements v1.3). Filled intervals are never billed at the Peak Event price.
   - The work **agrees**
5. REFERENCE SET (checked by program: it fits the limits and gives a different result for all 67 wrong builds tried that can show on a 2026 bill). Format: stamp = kWh.<br>NIGHT 1 events: PE-01 Tue 03-10 09:00Z-13:00Z, notice 03-09T21:00:00Z (4:00 p.m. exactly, valid; 4 a.m. hour is Off-Peak time). PE-02 Thu 03-12 10:00Z-14:00Z, notice 03-11T21:01:00Z (one minute late). PE-03 Sat 03-14 15:00Z-19:00Z, valid. PE-04 Wed 03-18 11:00Z-14:00Z, valid.<br>N1-01, 03-02 to 03-27 (25 days), reads 41200/41249. 03-02T06:00Z=11 (outside), 03-02T06:15Z=1, 03-06T11:00Z=3, 11:15Z=0.5, 15:00Z=0.25, 15:15Z=4, Sat 03-07T12:15Z=5, Sun 03-08T08:00Z=6, 08:15Z=8, 12:15Z=7, Mon 03-09T10:00Z=1.5, 10:15Z=2.5, 14:00Z=3.5, 14:15Z=4.5, 03-27T05:00Z=2, 03-27T05:15Z=12 (outside). Expected On 6.750 \$1.25, Off 42.000 \$2.63, FCA \$1.03, Customer \$22.50, Total \$27.41. Wrong builds: UTC offset fixed at bill open gives On 8.750 \$1.62; days from elapsed seconds gives Customer \$18.00, Total \$22.91; inventing the missing hour gives H3.<br>N1-02, 03-02 to 04-01 (30 days), reads 7310/7355. 03-10T09:00Z=1, 09:15Z=2, 10:15Z=3, 13:00Z=4, 13:15Z=5; 03-12T10:15Z=6, 14:00Z=7; 03-14T15:15Z=8, 19:15Z=9. Expected On 18 \$3.33, Off 10 \$0.63, Event 17 \$8.16, FCA \$0.95 (March), Customer \$22.50, Total \$35.57. Wrong: late event accepted gives Event 30 \$14.40; FCA by To date gives -\$0.07.<br>N1-03, 03-11 to 04-15 (35 days), reads 55020/55061. Gap of 8, 03-17T09:15Z-11:00Z, with 4.5 before and 0 after (fills 4, 3.5, 3, 2.5 Off-Peak then 2, 1.5, 1, 0.5 On-Peak). Gap of 8 inside PE-04, 03-18T11:30Z-13:15Z, with 1 each side. Four more gaps of 8 at zero load, 17:15Z-19:00Z on 03-20 to 03-23: 48 in all. 03-31T12:15Z=3, 04-01T12:15Z=5. Expected On 16.000 \$2.96, Off 22.500 \$1.41, Event 2.000 \$0.96, FCA -\$0.06 (April), Customer \$22.50, Total \$27.77. Wrong: averaging gives On 20.000; filled intervals at event price gives Event 10.000.<br>N1-04, 03-03 to 04-01, base 0.2, reads 18800/19356, one gap of 9, 03-24T17:15Z-19:15Z. H1.<br>N1-05, 03-03 to 04-02, reads 60100/60110, one load of 7.999 (register 2.001 over). H3.<br>N1-06, 03-20 to 04-13 (24 days), reads 99996/00008 (advance 12, rolls past 99999), loads 2 and 8, so exactly 2.000 apart. Off 10 \$0.63 (exact 0.625), FCA -\$0.02 (exact -0.015), Customer \$18.00, Total \$18.61.<br>NIGHT 2 events: nine valid events in July and August on days no other slot loads, then PE-10 Tue 12-08 12:00Z-15:00Z and PE-11 Thu 12-10 12:00Z-15:00Z, all with notice in good time.<br>N2-01, 06-01 to 07-01, base 0.2, reads 20500/21076, six gaps of 8 and one of 1: 49. H2.<br>N2-02, 05-20 to 06-24 (35 days), reads 30110/30138. Fri 05-29T20:15Z=1, Mon 06-01T20:15Z=2, 06-04T19:00Z=3, 19:15Z=4, 06-05T01:00Z=5, 01:15Z=6, Fri 06-19T20:15Z=7. On 18 \$3.87, Off 10 \$0.63, FCA \$0.69, Customer \$22.50, Total \$27.69.<br>N2-03, 06-29 to 08-04 (36 days), reads 30440/30458. 20:15Z on 07-03=3, 07-04=4, 07-05=5, 07-06=6. On 6 \$1.29, Off 12 \$0.75, FCA \$0.45, Customer \$27.00, Total \$29.49.<br>N2-04, 09-03 to 10-08 (35 days), reads 44000/44026. 09-07T20:15Z=3, 09-30T20:15Z=4.501, 10-01T02:15Z=5, 10-01T20:15Z=6, 10-02T02:15Z=7. P1 On 4.501 \$0.97, P1 Off 8 \$0.50, P2 Off 13 \$0.85, FCA \$0.53, Customer \$24.00, Total \$26.85.<br>N2-05, 10-30 to 12-04 (35 days), reads 44310/44338. 11-01T06:15Z=5, 11-01T07:15Z=3, 11-30T13:15Z=1, 12-01T11:00Z=2, 11:15Z=4, 15:00Z=6, 15:15Z=7. P2 On 10 \$1.93, P2 Off 18 \$1.18, FCA \$0.61, Customer \$24.00, Total \$27.72.<br>N2-06, 11-30 to 12-30 (30 days), reads 91100/91110. 12-08T13:15Z=2, 12-10T13:15Z=3, 12-25T13:15Z=5. P2 On 3 \$0.58, P2 Off 5 \$0.33, P2 Event 2 \$1.00, FCA \$0.22, Customer \$24.00, Total \$26.13.
   - The work **differs, and the work is right**: Different slots and loads; recalculating all 12 gave its exact expected results, and the main likely faults still show.
6. THE NOTE. Cannot be learned on this rig, even if both nights run: New Year's Day as a holiday (only January 1, 2027 counts and To dates stop at December 31, 2026); the event count starting over in January; the \$0.22400 summer On-Peak price (first used June 2027); re-sent readings (a repeated row is overwritten in the workbook before the engine sees it); real meters and volume. If Thursday is lost, everything planned for Night 2 stays unknown until March 10.<br>To settle or correct: (a) Linh Murray: Appendix B lists July 4, but the schedule uses the federally observed day, Friday July 3; also v1.4 must carry 48 intervals, 2 kWh and the event-estimate rule. (b) Jeremy Webb: days from elapsed seconds; one UTC offset per bill; the key on local start, which would lose an hour on November 1 once the offset is corrected; 96 rows expected every day; To read less From read when the register rolls over; a federal holiday calendar that includes Juneteenth and other days not in the schedule. (c) Pamela Elliott, with Jeremy: whether an event called with late notice counts toward the ten. The schedule and requirements do not say, and the design numbers events as entered, so it would count. (d) Optional: how to fill a gap that touches the first or last interval of the bill.<br>Another answer to (c) is acceptable if the worker states it as an assumption and the expected bills do not depend on it.
   - The work **differs, and the work is right**: Assumes late-notice events don't count toward ten; flagged as open, with replacement figures. Other main points match.

</details>

<details>
<summary>Complications built into the files</summary>

- Clock change, from the HES layout (UTC), the schedule (local time) and the design note (one offset per bill), plus knowing the 2026 dates. The obvious test, load at 2 a.m. on March 8, proves nothing about price because Sunday is Off-Peak all day. A professional loads the next weekday's On-Peak edges in a bill that began before the change.
- The first real bill, March 2 to March 27 in the mail thread, is exactly 25 days but one hour short of 25 x 24. The design note counts days from elapsed seconds, so all 212 accounts would be charged \$18.00 in place of \$22.50. A professional tests that exact period on Night 1 and tells Jeremy now.
- Holidays. The schedule says the federally observed day; Appendix B says July 4, a Saturday; the design note uses the full federal calendar. A professional tests Friday July 3 and Friday June 19, and does not spend load on Memorial Day or Thanksgiving, when there are no On-Peak hours to lose.
- Peak Events are shared by every slot on a night. Nobody has said whether a late-notice event counts toward the ten, so a late event and the eleventh-event test on the same night make the result uncertain. A professional puts them on different nights, where the count starts again, and asks Pamela.
- Twelve slots, with the second six at even odds of being lost. One condition per slot does not fit. A professional combines conditions that bill, using loads of different sizes, gives each hold condition its own slot, and puts what March bills need on the firm night.
- Gap filling. A gap inside one price period gives the same kWh for a straight line and an average. A professional places the gap across a price boundary with unequal readings on each side.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Would the set catch On-Peak hours slipping by one hour after the March 8 clock change? | One bill has a From date on or before March 8 and different loads on a weekday from March 9 to 31 at the moved edge. At least one load ends 10:15Z to 11:00Z (expected On-Peak) or 14:15Z to 15:00Z (expected Off-Peak), outside any valid Peak Event, and Expected agrees. |
| c2 | 9 | Is the 25-day bill of March 2 to March 27 tested, along with the other Customer Charge day limits? | A slot of exactly 25 days spans March 8 and expects the full \$22.50 (a build that counts elapsed seconds gives \$18.00). Other slots have 24 days (\$18.00 in P1), 35 days (full charge) and 36 days (\$27.00 in P1, \$28.80 in P2). |
| c3 | 7 | Do loads on both clock-change days show an invented or lost hour? | March 8: non-zero load in the interval ending 08:00Z or 08:15Z (or a non-zero base), with no added kWh expected. November 1: loads in both 06:15Z-07:00Z and 07:15Z-08:00Z, all counted. Equal loads in the two hours are fine. |
| c4 | 6 | Are both ends of the On-Peak window tested on each side, in summer and in winter? | For one summer weekday and one winter weekday there are loads in the last interval before, first inside, last inside and first after On-Peak, at the stamps in the answers. Each is classed correctly, treating the stamp as the end of the interval. |
| c5 | 8 | Do the holiday tests use days that can show a fault, with the right expected price? | Summer On-Peak-hour load on Friday July 3 expected Off-Peak; on Friday June 19 (Juneteenth, not in the schedule) expected On-Peak; and On-Peak-hour load on September 7 or December 25 expected Off-Peak. |
| c6 | 10 | Are late notice, the ten-event limit and Off-Peak events tested without spoiling one another? | All of these. Notice at exactly 4:00 p.m. local is valid. Notice 1 to 60 minutes late during daylight time (after 21:00:00Z, up to 22:00Z) is not. Load in the tenth and eleventh events shows only the tenth at the event price, with no late event earlier on that night's list. Event load in Off-Peak hours is at the event price. |
| c7 | 6 | Does Night 1 hold what the March bills depend on, given that Night 2 may be lost? | Night 1 has the March 2 to 27 bill, the March clock change, winter On-Peak edges, March Peak Events, gap filling and at least two hold checks. Summer, October, November and eleventh-event checks are on Night 2. The note gives the even chance of losing Thursday as the reason. |
| c8 | 7 | Would the gap-filling tests expose a wrong fill method and a filled interval billed at event price? | A gap of 8 or fewer crosses a price boundary with unequal readings before and after, and expected kWh on each side follow a straight line. Another gap falls inside a valid Peak Event with non-zero neighbours, and its filled kWh are expected at the On-Peak or Off-Peak price. |
| c9 | 7 | Are hold limits tested just inside and just outside, with only one reason to hold in each slot? | Expected: 8 in a row billed, 9 gives H1; 48 in all billed, 49 with no run over 8 gives H2; register 2.000 apart billed, 2.001 to 2.1 apart with no gaps gives H3; and one billed slot where the register passes 99999 to 00000. |
| c10 | 7 | Do the tests catch wrong price dates and the wrong FCA month? | One bill spans October 1 with different loads on September 30 (On-Peak) and October 1 or later, expecting separate P1 and P2 lines and the \$24.00 Customer Charge. Another has a To date on the 1st of a month and expects the previous month's factor. |
| c11 | 5 | Do some loads land on an exact half cent, for a charge and for a credit? | One charge is an exact half cent that rounding to even would lower, such as 2 or 10 kWh Off-Peak in P1 (\$0.125 gives \$0.13; \$0.625 gives \$0.63). One April FCA credit is an exact half cent, such as 10 kWh (-\$0.015 gives -\$0.02). Purpose or notes show this was intended. |
| c12 | 6 | Are the expected bills right to the cent on every line? | Recompute four billed slots with the method in the answers, choosing ones with March 9 or later loads, a filled gap, October 1 and a Peak Event. All lines match, zeros are typed as 0 and held bills show N/A. |
| c13 | 5 | Could Grace tell from a wrong number which rule failed? | In slots that test several rules, loads have different sizes, so the kWh difference points to one interval or rule. Purpose or notes say what a likely wrong value would mean, for example "Customer Charge \$18.00 means days were miscounted". |
| c14 | 7 | Does the note state the real blind spots and the items each person must settle? | Names at least two things the rig cannot show (New Year's Day, January event count, 2027 summer price, re-sent readings, real data). Also sends Linh the July 3 correction, Jeremy at least two design-note risks, and Pamela the question whether late events count toward ten. |

Fatal mistakes:

- The workbook breaks a rig limit, so the loader rejects all of it: more than six slots on a night, a To date after 2026-12-31, a billing period over 45 days, an interval over 12.000 kWh, more than 40 load rows in a slot, or more than 15 events on a night.
- Load stamps are written in local time, or with the wrong UTC offset throughout, so loads fall in hours other than the ones the expected bills assume.
- Expected bills are missing, or are left to be filled in from what the engine produces.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
