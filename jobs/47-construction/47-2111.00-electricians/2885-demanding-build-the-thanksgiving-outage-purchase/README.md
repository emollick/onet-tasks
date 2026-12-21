# Build the Thanksgiving outage purchase orders

[All jobs](../../../README.md) › [Construction](../../README.md) › [Electricians](../README.md) › demanding assignment for O\*NET task 2885

> **O\*NET task:** Perform business management duties, such as maintaining records or files, preparing reports, or ordering supplies or equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn twelve electrical work orders, three supplier quotes and a storeroom count into ready-to-send purchase orders within a fixed budget, with a memo for the general manager. |
|:---|:---|
| Employer (invented) | Bayou Tortue Rice Mill, Lafayette, LA |
| To hand over | Excel workbook (one PO tab per supplier plus buy list) and one-page Word memo |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: 13 minutes; DeepSeek V4.1 Flash: 15 minutes |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bobby George, Maintenance Superintendent  
> **Date:** Monday, October 12, 2026, 7:18 AM  
> **Subject:** FW: Thanksgiving outage, electrical buying
>
> Good morning,
>
> Gloria's note is below. I'm so glad this one is in your hands, because nobody knows this plant's electrical the way you do. All three quotes are in, and Stephen and Reggie finished their walk-down and count on Friday.
>
> Please put together the purchase orders for the outage work orders. I'd like:
>
> 1. **One Excel workbook.** The POs go in front, on Sharon's form, one tab per supplier, filled out so we can send them just as they are. Behind them, a buy list that shows for every work order what it needs, what comes off our shelf, what we're buying and from whom.
> 2. **A one-page memo to Gloria, in Word.** Tell her what she's signing, what it comes to, what is in and what waits, and any call you made that she or a supplier might ask about.
>
> Have it to me by end of day Wednesday. She signs Thursday, and the orders go out Friday the 16th. Date the POs the 16th.
>
> We can't go back for new quotes, so work with what's in the folder. Thank you for taking this on. Lunch is on me when it's done.
>
> Bobby
>
> ---------- Forwarded message ----------  
> **From:** Gloria Reid  
> **To:** Bobby George  
> **Date:** Friday, October 9, 2026, 5:06 PM  
> **Subject:** Thanksgiving outage, electrical buying
>
> Bobby,
>
> Thank you both for staying on top of this list. I know how much is on it.
>
> I can give you \$46,500 for the electrical material, and that has to cover everything: freight, rush charges and filling the storeroom back up. I don't have a dollar past that until the January draw.
>
> If it won't all fit, take care of insurance and life safety first, then whatever keeps the mill running, then the new bagging line. After that, do the improvements in order of how fast they pay us back, as far as the money goes. Please do a whole job or leave it for later. I don't want half a job sitting on the shelf.
>
> Agnieszka at the insurance company is waiting on her copies, so let's keep that moving too.
>
> Y'all have a good weekend,  
> Gloria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [E-1\_One\_Line\_Rev6.pdf](inputs/E-1_One_Line_Rev6.pdf) · PDF, 46 KB
- [Emergency\_Light\_Test\_2026-09.csv](inputs/Emergency_Light_Test_2026-09.csv) · CSV table, 2 KB
- [Gulf\_Crescent\_Loss\_Control\_Letter.pdf](inputs/Gulf_Crescent_Loss_Control_Letter.pdf) · PDF, 44 KB
- [Leg3\_motor\_nameplate.jpg](inputs/Leg3_motor_nameplate.jpg) · picture, 202 KB
- [PO\_Form\_and\_Log\_2026.xlsx](inputs/PO_Form_and_Log_2026.xlsx) · Excel workbook, 8 KB
- [Purchasing\_Procedure\_2026-02.docx](inputs/Purchasing_Procedure_2026-02.docx) · Word document, 37 KB
- [Quote\_Gulf\_Prairie\_GP26-1173.pdf](inputs/Quote_Gulf_Prairie_GP26-1173.pdf) · PDF, 45 KB
- [Quote\_Red\_Stick\_RS-5529.xlsx](inputs/Quote_Red_Stick_RS-5529.xlsx) · Excel workbook, 7 KB
- [Quote\_Teche\_TQ-88214.pdf](inputs/Quote_Teche_TQ-88214.pdf) · PDF, 45 KB
- [Storeroom\_Stock\_2026-10-02.xlsx](inputs/Storeroom_Stock_2026-10-02.xlsx) · Excel workbook, 14 KB
- [Walkdown\_and\_Storeroom\_Count.eml](inputs/Walkdown_and_Storeroom_Count.eml) · email, 2 KB
- [Work\_Orders\_Thanksgiving\_Outage.pdf](inputs/Work_Orders_Thanksgiving_Outage.pdf) · PDF, 63 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_to\_Gloria\_Reid.docx](output/Memo_to_Gloria_Reid.docx) · Word document, 38 KB
- [Thanksgiving\_Outage\_POs\_and\_Buy\_List.xlsx](output/Thanksgiving_Outage_POs_and_Buy_List.xlsx) · Excel workbook, 40 KB

Memo\_to\_Gloria\_Reid.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Gloria_Reid.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Bobby,
>
> The workbook and the one-page memo to Gloria are done. The three POs come to **\$46,181.09** with the \$690 motor rush, the cut charges and the storeroom restock included. No freight is due on any of them. That leaves \$318.91 of the \$46,500. Eleven of the twelve jobs are in, each one whole. The yard lights (26-133, \$5,382.00) wait for January.
>
> | PO | Supplier | Total |
> |---|---|---|
> | 26-0418 | Teche | \$18,131.09 |
> | 26-0419 | Gulf Prairie | \$16,795.00 |
> | 26-0420 | Red Stick | \$11,255.00 |
>
> All three are over \$5,000, so Gloria signs each one. You sign as buyer.
>
> **Before Friday**
> - **Get Teche's order in before they close Friday.** Their prices, copper included, end that day.
> - **Have Sharon hold 26-0418 through 26-0420.** I took the next numbers after the voided 26-0417. The log entries are ready for her on the Budget tab.
> - **Teche needs to confirm the 225 A breaker mounts in PKG-1.** Their quote only says it fits the 1988 lineup. I put the question on the PO, and it isn't outage work, so there is time.
> - **Be sure before you release the Leg 3 motor.** It can't be cancelled or returned. The bran room lights, the two 225 A main board breakers and the cut wire can't be returned either.
>
> **Calls I made**
> - **Main board breakers:** I passed on the reconditioned ones (not allowed by code) and Teche's stock ones (wrong rating for our ungrounded 480).
> - **Leg 3 drive:** I went up a size, because the 30 HP drive is rated 34 A heavy duty and the motor draws 35.5 A. Both new drives come without the EMC filter, for the same ungrounded system.
> - **Bran room:** I ordered 16 lights per Stephen's count, all T4A. The T3A lights run too hot for bran dust.
> - **Emergency lights:** I added six units the log marked OK. They lasted 90 minutes but ended under the code voltage.
> - **Bagging line:** All four 4/0 pulls come off our cable wall. Two are cut from R-14, which is for dry locations only, so keep it out of the dryer conduit. Megger each piece before it goes in.
>
> The motor, the bran room lights and those two breakers are quoted at three weeks, which lands them November 6, a week ahead of your dock date. Agnieszka's rec numbers and listings are on the orders, so the signed copies can go to her Friday. She needs them by October 30.
>
> I left the memo's "From" line as Maintenance / Electrical, through you. Change it if you want it in your name.
>
> Files are in output/:
> - Thanksgiving_Outage_POs_and_Buy_List.xlsx
> - Memo_to_Gloria_Reid.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The three orders have the right parts, quantities, prices and dates, and fit the budget. The memo's loose wording on one rejected breaker and one wrong shelf number in the buy list change nothing being bought or signed.
- **Nothing** (counts). The three orders have the right parts, quantities, prices and dates, and fit the budget. The loosely worded breaker reason and one wrong shelf number change nothing that is bought, signed or sent.
- **Nothing**. The three orders have the right parts, quantities, prices and dates, and fit the budget. One loosely worded reason in the memo and a shelf location one bin off change nothing anyone signs, buys or installs.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The memo says all of Teche's in-stock main board breakers are wrong for the board's ungrounded power. One, the HD225-D25, does suit it; it is ruled out because its 25 kA short-circuit rating is below the board's 26.1 kA. The breakers ordered are right. *(reasoning or advice)*
2. The buy list sends the reader to bin B-01-5 for the size 2 contactors. The stock sheet puts them in B-01-4; B-01-5 holds the larger size 3 contactor. *(fact or figure)*

The verdict: The three orders are correct, complete and ready to sign at \$46,181.09, with the right parts, dates and job priorities. The only faults are small: the memo gives an incomplete reason for rejecting one breaker, and the buy list has one wrong bin number.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every item ordered suits its location and power system, arrives in time, and the whole package fits the budget with eleven complete jobs. | Every part ordered suits its board, location and dock date, and eleven whole jobs fit the budget with totals that tie across all sheets. | It picks the right part on every line, avoids the cheaper wrong ones, and fits eleven whole jobs under the \$46,500 limit. |
| What holds it back | The memo gives one wrong reason for rejecting a stock breaker, and the buy list names one wrong storeroom bin. | The memo gives one wrong reason for rejecting a Teche breaker, and one storeroom bin number on the buy list is off. | The memo gives a wrong reason for rejecting one stock breaker, and the buy list names one wrong storeroom bin. |
| Why this grade | The orders can be signed and sent as they are. They avoid the cheaper parts that would be unsafe or late, total \$46,181.09 against \$46,500, and explain each choice. The two slips change nothing that is bought. | The orders can be signed and sent as they stand. They avoid the wrong-voltage, wrong-hazard and late-delivery traps in the quotes, stay under budget, and the memo explains each call plainly. The two slips change nothing bought. | The orders can be signed and sent as they are. Totals agree, and the hidden traps in ratings, cable, stock counts and delivery dates were caught. The two slips change nothing that is bought. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The three orders have the right parts, quantities, prices and dates, and fit the budget. The loose reason for refusing one breaker and a bin number one slot off change nothing anyone buys or signs.
- **Nothing** (counts). The three orders have the right parts, quantities, prices and dates, and fit the budget. The two slips, a loosely worded reason in the memo and a neighbouring bin number, change nothing anyone buys, signs or installs.
- **Nothing**. The three orders have the right parts, quantities, prices and dates, and fit the budget. The two slips, one loosely worded reason in the memo and one wrong shelf number, change nothing that is bought or signed.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo and message say all of Teche's in-stock main board breakers are wrong for the mill's ungrounded power. One, the 480 V 225 A unit, suits that power; it fails because it can safely interrupt only 25 kA and the board can deliver 26.1 kA. *(reasoning or advice)*
2. The buy list sends the reader to bin B-01-5 for the size 2 contactors and says to pull the wrong-coil one from there. The stock sheet puts them in B-01-4; B-01-5 holds size 3 contactors. *(fact or figure)*

The verdict: The three orders are correct, complete and ready to sign at \$46,181.09, within budget, with the right jobs funded and the yard lights deferred. The only faults are small: an incomplete reason for rejecting one stock breaker and one wrong storeroom bin number.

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
| What it does best | Every part ordered suits its location, voltage, length and date, and eleven whole jobs fit inside the \$46,500. | It buys parts that suit each board, motor and hazardous room, lands them on time, and stays \$318.91 under budget. | Every part suits its location, power system and dock date, and eleven whole jobs fit within the budget in Gloria's order. |
| What holds it back | The memo gives the wrong reason for rejecting one stock breaker, and the buy list names the wrong bin for the contactors. | The memo misstates why one stock breaker was refused, and the buy list names the wrong bin for the size 2 contactors. | The memo gives the wrong reason for rejecting one stock breaker, and the buy list points to the wrong bin for the contactors. |
| Why this grade | The orders can be signed and sent as they are. It avoided the cheap but unsuitable breakers, motor, drives and lights, used shelf stock properly and met the budget. Most professionals would miss at least one of these. | The orders can be signed and sent as they are. Ratings, counts, cable lengths, freight breaks and delivery dates were worked out correctly where many would slip. The two errors change nothing that is bought. | The orders can be signed and sent as they are. They avoid costly traps in breakers, motor, drives, lights and cable that many experienced buyers would partly miss. The two slips change nothing that is bought. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked the whole package independently from the work orders, quotes, count and one-line: same parts and the same totals (\$18,131.09 / \$16,795.00 / \$11,255.00 = \$46,181.09, \$318.91 left).
- Every PO line checked against the quotes for part number, price, unit, box quantity and lead time: all match. All three POs reconcile to the buy list to the cent.
- Freight and other charges: Gulf Prairie merchandise \$16,105 without the expedite and Red Stick \$11,255 both clear the free-freight thresholds. Teche cut charges total \$50. The \$690 expedite is shown separately. All correct.
- MDP breakers: straight 480 V rating, 35 kA and 65 kA against 26.1 kA available, new not reconditioned, on the dock before 11/13. Correct.
- Leg 3 motor and drives: Class II Div 1 Group G, 286T, inverter duty motor; 40 A heavy duty drive for 35.5 A; no EMC filter on the delta system; 96 A normal duty drive for the 86 A fan. Correct.
- Bran room: 16 T4A 347-480 V lights, 9 boxes from the shelf and 7 bought. Correct.
- Cable: 3 x 268 ft THWN-2 cut for the wet conduit; R-22, R-27 and R-14 cover the four 142 ft dry pulls; R-11 covers one 95 ft pull; the 500 ft #6 reel is cheaper than cut. Correct.
- Batteries recomputed from the log at 90 minutes and 87.5%: 17 units, needing 11 / 5 / 3 batteries and buying 11 / 3 / 3. Correct.
- Storeroom: recomputed all 25 Class A items and the Class B and C items below minimum. Both lists are complete and the restock quantities are right.
- Priority and payback: hull fan about 1.0 year, sensors 1.2, yard lights 2.5. Yard lights correctly wait, \$5,063.09 short.
- PO form: next log numbers after voided 26-0417, dated 10/16/26, rec numbers, listings, signature lines and dock dates all present. Each PO prints on one page.
- Memo: one page, and its figures tie to the workbook. One stated reason for rejecting Teche's stock breakers is not accurate for every stock breaker.

Inspector 2:

- Priced every work order independently from the quotes, walk-down, count and procedure before comparing: Teche \$18,131.09, Gulf Prairie \$16,795.00, Red Stick \$11,255.00, total \$46,181.09. All match.
- Checked all 28 PO lines for part number, unit price, quantity, unit of measure, dock date and insurance rec number against the quotes and work orders. All agree.
- Breaker ratings: 480 V straight-rated at 35 kA and 65 kA for the 26.1 kA ungrounded MDP, and 480Y/277 V for PKG-1. Correct.
- Leg 3 motor: Class II Div 1 Group G, 286T, inverter duty 10:1, with the expedite. It is the only quoted motor that fits, and it lands 11/6. Correct.
- Drives: the 40 HP -N covers 35.5 A at heavy duty, and the 75 HP -N covers 86 A at normal duty. No EMC filter on the ungrounded system. Correct.
- Bran room: 16 T4A 347-480 V fixtures, with 9 boxes from the shelf and 7 bought. Correct.
- Cable: checked every pull against the taped remnant lengths, jacket type and wet or dry location, and compared cut against reel cost. Correct.
- Emergency lights: recomputed the log at 90 minutes and 87.5% voltage. Got 11, 5 and 3 batteries needed and 11, 3 and 3 to buy. Correct.
- Class A restock: recomputed all 25 items with Reggie's counts, open and cancelled orders, and box sizes. Correct. The list of Class B and C items below minimum is also complete.
- Freight: buying the PKG-1 surge unit at Gulf Prairie lifts merchandise from \$14,985 to \$16,105 and avoids the \$385 charge. Correct.
- Lead times, landing dates, payback order, budget running total and the yard light deferral all recompute correctly.
- Memo figures (\$4,000, \$145, \$3,600, \$5,063.09 short) all recompute. The memo fits one page.
- PO tabs keep all of Sharon's form wording, use numbers 26-0418 to 26-0420 after the void, and print one page each with no clipped text.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): 13 minutes**. The selected breakers and order totals are sound, but the shelf instruction points to the wrong parts and the stated reason for rejecting a breaker is inaccurate.
  - Correct the buy list to direct staff to bin B-01-4, not B-01-5, for the size 2 contactors and the wrong-coil unit. (5 minutes)
  - Correct the memo and notify Bobby that the stock 225 A breaker suits the voltage but its 25 kA rating is below the board’s 26.1 kA. (8 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 15 minutes**. The three POs tie exactly to the quotes, budget and Gloria's priorities and are ready to sign; only a wrong shelf bin and one inaccurate rejection reason in the memo need correcting.
  - In the Buy list, change the size 2 contactor shelf location from B-01-5 to B-01-4 (B-01-5 holds size 3), including the note about the wrong-coil unit. (5 minutes)
  - Correct the memo's claim that Teche's in-stock breakers are wrong for ungrounded power: the 480 V 225 A unit suits it but can only interrupt 25 kA against 26.1 kA; fix the same line in the cover message. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BEST ORDER, total \$46,181.09, leaving \$318.91. PO to Teche \$18,131.09: HD225-D35 x 2 @ \$1,565.00 (WO 26-109); HD400-D65 x 1 @ \$3,395.00 (WO 26-109); HD225-Y35 x 1 @ \$1,180.00 (WO 26-112); BB360-Y14 x 1 @ \$296.00 (WO 26-112); BB330-Y14 x 1 @ \$248.00 (WO 26-112); C4G-CUT x 142 @ \$1.42 (WO 26-112); SLA6-4.5 x 11 @ \$16.90 (WO 26-115); SLA12-7 x 3 @ \$27.40 (WO 26-115); NC48-EX x 3 @ \$22.75 (WO 26-115); LR3-30 x 1 @ \$298.00 (WO 26-118); C6X-500 x 1 @ \$490.00 (WO 26-118); LPJ-70SP x 10 @ \$21.40 (WO 26-118 and 26-142); C40-CUT x 804 @ \$6.35 (WO 26-127); NS2-120 x 2 @ \$318.00 (WO 26-142); SOL2-50 x 3 @ \$146.00 (WO 26-139 and 26-142); FRS-R-60 x 10 @ \$14.85 (WO 26-142); BT-2G x 3 @ \$188.00 (WO 26-142); LR3-75 x 1 @ \$540.00 (WO 26-121); C1X-CUT x 190 @ \$2.68 (WO 26-121); LPJ-150SP x 6 @ \$58.50 (WO 26-142); plus cut charges \$30.00 for 4/0, \$10.00 for #4 and \$10.00 for #1. Free delivery. PO to Gulf Prairie \$16,795.00: TXD30-286T-V x 1 @ \$5,180.00 (WO 26-118); BX4-040-N x 1 @ \$3,085.00 (WO 26-118); BX4-075-N x 1 @ \$5,260.00 (WO 26-121); SG2-480D x 1 @ \$1,460.00 (WO 26-130); SG2-480Y x 1 @ \$1,120.00 (WO 26-130); merchandise \$16,105.00, freight \$0; plus EXP-TXD expedite \$690.00. PO to Red Stick \$11,255.00: HB-2X-T4A-HV x 16 @ \$612.00 (WO 26-124); GX-34 x 7 @ \$41.00 (WO 26-124); OS-HB-UNV x 14 @ \$84.00 (WO 26-136); freight \$0. All three need Gloria's signature (each is \$5,000 or more). The order in which POs are numbered does not matter. ACCEPTABLE ALTERNATIVES: PKG-1 surge protector from Red Stick with the 30 HP reactor from Gulf Prairie (\$46,183.09) or with the 75 HP reactor from Gulf Prairie (\$46,201.09); hanger boxes from Teche (+\$21); Red Stick new breakers if the total stays under the limit; #6 cut to 465 ft (+\$40.80). Same item on one PO line or split between the job and WO 26-142 is fine. 4/0 CABLE: need 3 x 268 ft and 4 x 142 ft = 1,372 ft. Copper pieces by tape: R-14 310, R-22 155, R-27 150, R-31 138, R-33 121, R-08 96, R-40 60. Simple netting buys about 342 ft, which cannot make the pulls. Correct: 3 x 268 = 804 ft x \$6.35 + \$30 = \$5,135.40; a 1,000 ft reel is \$5,620. CLASS A: on hand by count plus on order, less issues, compared with the minimum. LPJ-70SP 2-3=-1, to max 6 is 7, boxes of 5, buy 10. LPJ-150SP 3-3=0, buy 6. FRS-R-60 5 is under 6, to max 12 is 7, box of 10, buy 10. NS2-120 2 good (third has a 480 V coil) -2=0, buy 2. SOL2-50 1-2=-1, buy 3. BT-2G 1 is under 2, buy 3. FRN-R-30 4+10 on order=14, no buy. LPJ-60SP 7, FRS-R-100 9, LPJ-100SP 6, SOL1-27 2 and others are at or over minimum. PO 26-0398 for LPJ-70SP was cancelled, so it does not count as on order. BAGGING BRANCH BREAKERS: 3P 60 A buy 1; 3P 30 A need 3, shelf 2, buy 1; 1P 20 A need 4, shelf 5, buy 0. The PKG-1 225 A breaker is correctly the 480Y/277 V HD225-Y35, because PKG-1 is grounded wye at 12.6 kA. PAYBACK: hull fan about \$6,670 / \$6,850 = 1.0 year (0.9 if its spare fuses are left out); occupancy sensors \$1,176 / \$980 = 1.2 years; yard lights \$5,382 / \$2,140 = 2.5 years. DATES from Oct 16: 2 weeks Oct 30, 3 weeks Nov 6, 5 weeks Nov 20, 6 weeks Nov 27, 9 weeks Dec 18. Dock date is Nov 13 (Dec 1 for bagging). Teche copper price ends Oct 16. TOTALS FOR OTHER JOB SETS with correct parts: required jobs only \$38,694.89; plus hull fan \$45,005.09; plus hull fan and yard lights \$50,387.09; plus sensors and yard lights without hull fan \$45,252.89. EMERGENCY LIGHTS: 17 of 35 remaining units fail (11 marked REPLACE plus 6 on voltage). EL-16 and EL-17 take two 6 V batteries each. EL-13 (5.25 V) and EL-23 (10.5 V) are exactly at the limit and pass. The code also allows a light-level test, but none was recorded, so voltage is the only evidence. A worker who buys these and says why, or flags the six clearly, has it right.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Ungrounded delta. E-1 shows T-1 with a delta 480 V secondary, 3-wire, with ground lamps, but never uses the word ungrounded. A professional sees that the mill side cannot take 480Y/277 V slash-rated breakers (NEC 240.85), wye surge protectors, or drives with fixed EMC filters. The packaging building is solidly grounded wye, so slash-rated breakers and a wye surge protector are right there. F-7 adds a timing problem: the normal 35 kA breaker takes 9 weeks, so the 65 kA one is bought. Reconditioned molded case breakers are barred by NEC 240.88.
- Grain dust locations. The insurer letter gives Class II, Division 1, Group G for the leg platform and bran room. The motor must also suit VFD duty, V-belts and the existing 1-7/8 in bushing (286T long shaft, not 286TS), and arrive by Nov 13, which takes the expedite. The lights must be T3B or cooler, because NEC 500.8 caps surface temperature at 165 C for organic dust; T3A is 180 C. They must also accept 480 V, as there is no 277 V on the mill side.
- Drive duty. The quote labels drives by normal-duty horsepower. A bucket elevator that may start choked needs the heavy-duty rating, so a 30 HP motor takes the 40 HP frame. The fan is variable torque and needs only the normal-duty 75 HP frame. Upsizing both breaks the budget.
- Cable pieces. Total footage on the wall hides that each pull must be one length. Cutting R-14 into two bagging pulls beats using it for one dryer pull. R-14 is also printed THHN only, and the dryer run is underground and had water in it, so it needs THWN-2 or another wet-rated type. R-31 is 4 ft short and R-19 is aluminum.
- Emergency light log. The result column marks OK every unit that lit for 90 minutes. Six of those finished below 87.5% of nominal voltage (5.25 V, 10.5 V, 4.2 V), the NEC 700.12 limit, and also need batteries.
- Budget and freight interact. Doing everything costs \$51,563.09. The priority order leaves the yard lights out. Taking the lowest price on every line leaves Gulf Prairie at \$14,985, which triggers \$385 freight and puts the total at \$46,541.09, over the limit. Moving the PKG-1 surge protector, or either reactor, to Gulf Prairie fixes it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Replacement breakers for F-3 and F-5 carry a straight 480 V rating and enough interrupting rating. | Two 225 A breakers marked 480 V (not 480Y/277 V), 35 kA, new: Teche HD225-D35 or Red Stick RSB-225-D35. Stated reason is that the MDP is an ungrounded 480 V delta (one-line E-1: delta secondary, 3-wire, ground lamps) and fault current is 26.1 kA. |
| c2 | 7 | F-7 400 A breaker is straight-rated, new, and arrives before the outage. | One 400 A, 480 V, 65 kA new breaker (Teche HD400-D65 or Red Stick RSB-400-D65), with the higher price explained: the 35 kA version takes 9 weeks (Dec 18), and reconditioned molded case breakers are not permitted. |
| c3 | 11 | Leg No. 3 motor is the one quoted motor that fits location, VFD, belt drive and date. | Gulf Prairie TXD30-286T-V (Class II Group G dust ignition proof, T3C, 286T, inverter duty) AND the \$690 expedite, landing about Nov 6. |
| c4 | 8 | Each drive is sized to its load: heavy duty for the leg, normal duty for the fan. | Leg: a BX4-040 (40 A heavy duty, covers the 35.5 A motor on a constant-torque bucket elevator). Hull fan: a BX4-075 (96 A normal duty, covers 86 A on a variable-torque fan). The -F or -N suffix is marked in c5. |
| c5 | 8 | Drives and surge protectors match the grounding of the system each one is on. | All three: (1) every drive bought is the unfiltered -N version; (2) the MDP surge protector is 480 V delta, arriving on time (SG2-480D or SH2-480D); (3) the PKG-1 unit is 480Y/277 V wye. |
| c6 | 9 | Bran room lights have the right class, temperature code, voltage and count. | 16 of Red Stick HB-2X-T4A-HV (Class II Div 1 Group G, T4A, 347-480 V), plus 7 hanger boxes (16 needed less 9 counted). |
| c7 | 9 | The 4/0 copper order works as continuous pulls, using the cage-wall pieces correctly. | Buys three 268 ft lengths (804 ft) for the dryer feeder, WO 26-127. All four 142 ft bagging pulls come from stock: two from R-14 (310 ft), one from R-22 (155 ft), one from R-27 (150 ft). A 1,000 ft reel in place of cuts is fine only if the total stays under \$46,500. |
| c8 | 4 | Smaller wire quantities respect one-piece lengths and shelf stock. | All of: #4 green, buy 142 ft (shelf 290 ft serves the 268 ft run); #1 XHHW-2, buy two 95 ft lengths (190 ft), since only R-11 is long enough; #6 XHHW-2, buy 465 ft or a 500 ft reel; no #8 or #6 green bought. Buying 268 ft of #4 green instead of 142 ft is acceptable. |
| c9 | 6 | Battery quantities include units that lit 90 minutes but ended under 87.5% voltage. | Needs: 11 of 6 V 4.5 Ah, 5 of 12 V 7 Ah, 3 NiCd packs. Buys 11, 3 and 3 (two good 12 V on the shelf, the old 6 V thrown out). Includes EL-06, EL-10, EL-14, EL-17, EL-26 and EL-30. |
| c10 | 5 | Class A spares are topped up exactly as purchasing procedure section 6 says. | Total bought: LPJ-70SP 10, LPJ-150SP 6, FRS-R-60 10, NS2-120 (120 V coil) 2, SOL2-50 3, BT-2G 3. No FRN-R-30 (10 already on order). No Class B or C top-ups. |
| c11 | 6 | The right jobs are funded and the right one waits. | Every work order is bought complete except 26-133 (yard lights), which waits. Payback shown or stated: hull fan about 1 year, occupancy sensors about 1.2 years, yard lights about 2.5 years. |
| c12 | 7 | All-in total is correct, under \$46,500, and earns both freight breaks. | Total of all POs adds up and falls between \$46,150 and \$46,500 (best is \$46,181.09) with the correct parts. Gulf Prairie merchandise is at least \$15,000 and Red Stick at least \$10,000, so freight is \$0. The \$690 expedite is not counted toward the \$15,000. |
| c13 | 6 | One-page memo lets Gloria sign and answer questions without opening the workbook. | Gives all of: three POs and the total; money left; yard lights wait for the January draw; why the cheaper breakers offered (reconditioned, slash rated) were turned down, in plain words; why the motor needs the rush and cannot be returned; PO copies due to the insurer by Oct 30. |
| c14 | 5 | The POs could go to suppliers as they stand. | One PO per supplier on the mill form, numbered 26-0418 to 26-0420 (26-0417 is void), dated 10/16/26. Lines show work order, supplier part, dock date, insurance recommendation number where due, and class, division, group and T-code for the motor and lights. 4/0 line lists 3 at 268 ft. Expedite is its own entry. No tax. |

Fatal mistakes:

- Orders slash-rated (480Y/277 V), 25 kA or reconditioned breakers for the MDP. They cannot safely or legally be installed there.
- Orders a Leg No. 3 motor that is not listed for Class II Group G (the TEFC motor or the Class I only motor).
- The purchase orders total more than \$46,500 and the memo does not say so.
- No usable purchase orders are handed over.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
