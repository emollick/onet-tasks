# Set drop levels for a mid-split cutover

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Line Installers and Repairers](../README.md) › demanding assignment for O\*NET task 11859

> **O\*NET task:** Compute impedance of wires from poles to houses to determine additional resistance needed for reducing signals to desired levels.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The addresses in this assignment and everything said about them are invented, although the streets may exist.

| What was asked | Calculate resistance and signal loss for 48 house drops, then choose tap plates and in-line parts so every home gets usable signal after an upgrade. |
|:---|:---|
| Employer (invented) | Corlears Line & Cable Services, Inc., outside-plant contractor with about 7,900 employees, New York, NY |
| To hand over | Excel workbook with drop schedule, tap plates, material pull and live calculations, plus a Word memo of up to two pages |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **5 hours 27 minutes**, so 72.8% of a person's time is saved (three judges: 4 hours 45 minutes, 5 hours 27 minutes, 6 hours 15 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER 4471832**  
> **Queue:** OSP Planning, Queens South  
> **Opened by:** Deborah Barnes, Work Planning, Corlears Line & Cable Services, Inc. (dbarnes@corlears-lcs.com)  
> **Assigned to:** Christine Tesfaye, Lead Line Technician  
> **Opened:** Wednesday, July 15, 2026  
> **Due:** Monday, July 20, 2026, end of day  
> **Job:** Boroughline Broadband, node QN-447, line extender LE-07, Rosedale
>
> Christine,
>
> Boroughline cuts QN-447 over to mid-split in the early hours of Wednesday, July 29. I need the drop schedule for everything fed off LE-07, both legs.
>
> For every active drop, work out the loop resistance and the signal loss from the pole to the house. Then work out what has to go in line, come off or be changed so the gateway is inside OSP-214 on the new line-up. Set the tap plates at the same time. Nadia's email has what the crews can do and when. If we can't get a house in, tell me which one, how far out it is and when we fix it.
>
> Please hand over:
>
> 1. **An Excel workbook (.xlsx)** with:
>    - the drop schedule, one row per active drop, with what OSP-214 section 6 asks for. Include a plain work line for each house that a crew can follow from the truck. It has to cover everything they need to do there, since they are only going once.
>    - the tap plate table, existing and new
>    - the material pull for Folake Tidwell at Hollis, drop cable included
>    - your calculations, left live so Boroughline can check them
> 2. **A memo in Word (.docx), two pages at most,** to Tammy Wang at Boroughline Plant Engineering. Tell her what we are doing on LE-07, why you picked those plates, anything that will not comply, and what needs correcting in her records. It goes out under my name.
>
> Attached:
>
> - `QN447_LE07_asbuilt_rev4.pdf`: strand and design map
> - `QN447_LE07_drop_survey_Mar2026.xlsx`: March drop survey, three days
> - `LE07_alignment_sheet_QN447.xlsx`: amplifier levels, present and new
> - `OSP-214_RevF_drop_and_premises_levels.docx`: Boroughline's level spec
> - `BB-AM-09_approved_passives_and_conditioning.pdf`: taps, splitters and in-line parts
> - `Wexcombe_coax_data_sheets.pdf`: cable data
> - `Hollis_stores_on_hand_2026-07-14.csv`: stock
> - `RE_QN-447_cutover_window.eml`: Nadia on the window, bucket day and house crews
>
> Deborah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Hollis\_stores\_on\_hand\_2026-07-14.csv](inputs/Hollis_stores_on_hand_2026-07-14.csv) · CSV table, 2 KB
- [LE07\_alignment\_sheet\_QN447.xlsx](inputs/LE07_alignment_sheet_QN447.xlsx) · Excel workbook, 6 KB
- [QN447\_LE07\_drop\_survey\_Mar2026.xlsx](inputs/QN447_LE07_drop_survey_Mar2026.xlsx) · Excel workbook, 14 KB
- [RE\_QN-447\_cutover\_window.eml](inputs/RE_QN-447_cutover_window.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [QN447\_LE07\_drop\_schedule\_PROVISIONAL.xlsx](output/QN447_LE07_drop_schedule_PROVISIONAL.xlsx) · Excel workbook, 137 KB
- [QN447\_LE07\_memo\_to\_Boroughline\_DRAFT.docx](output/QN447_LE07_memo_to_Boroughline_DRAFT.docx) · Word document, 39 KB

QN447\_LE07\_memo\_to\_Boroughline\_DRAFT.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="QN447_LE07_memo_to_Boroughline_DRAFT.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="QN447_LE07_memo_to_Boroughline_DRAFT.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deborah,
>
> The workbook and Tammy's memo are built, but neither is ready to release. Only four of your eight attachments reached me. Missing are OSP-214, BB-AM-09, the Wexcombe cable sheets and the as-built print.
>
> I used stand-in limits: ±7 dBmV at the gateway and 35 to 50 dBmV transmit. Splitter, tap, in-line part and Series 11 cable losses are stand-ins too, all marked yellow. Nothing here shows a house meets OSP-214, and I couldn't check the schedule columns against section 6.
>
> **Firm now, from the March readings**
> - **Bucket day, July 23:**
>   - 138-41 243 St gets new Series 6, because the old cable is bad.
>   - 244-34 139 Ave gets Series 11. It is on record at 190 ft but reads about 311 ft. Folake can pull cable for both now.
> - **Connectors:** re-make both ends at 138-28 243 St and 245-06 139 Ave. Their loops read 165 and 92 ohms.
> - **42 MHz filters and amps come off:** 138-53 243 St, and 244-06, 244-11, 244-35 and 245-10 139 Ave.
> - **Safety:** 138-21 243 St has no ground bond, and the drop at 244-30 139 Ave is lying on the electric service. They are first stops on July 29. I'd ask Nadia if the July 23 crew can do them sooner.
> - **Record errors:** the A3 plate is 17, not 20. Drop lengths are wrong at 138-37, 243-06 and 244-34.
>
> **Hold until the limits are checked**
> - **Plates:** A4 to 20, A6 to 11, B2 to 23 and B5 to 14. I tried ten sets of limits, and these picks brought in every house on six. A4 is the shakiest.
> - **In-line parts:** they use every 3, 6 and 9 dB pad at Hollis, with no spares.
> - **Houses that miss:** none on the stand-in limits, but 16 are within 1 dB. Watch 138-49 243 St, which is on old Series 59 cable. It would be 1.2 dB low without the A6 change. If it misses, it gets a new drop August 20.
>
> **What I need from you**
> 1. Please resend the four files. With the real figures typed over the yellow cells, the parts, levels, work lines and pull counts update. Plates and any stock swaps still need a look.
> 2. Don't send the memo or give Earl the plates before that check. Boroughline wants the schedule by the 21st, and the plates go in the night of the 28th.
>
> Files are in output/:
> - QN447_LE07_drop_schedule_PROVISIONAL.xlsx
> - QN447_LE07_memo_to_Boroughline_DRAFT.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 hours 27 minutes | 5 | 1 |
| Without it | 5 hours 45 minutes | 5 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 hours 25 minutes**. The repairs, record errors and live calculations are sound and reusable. But the plates, parts and pass results rest on guessed limits, so crews cannot work from the schedule and the memo cannot be sent.
  - Get the four missing documents and replace every assumed limit, part loss and cable figure in the workbook with Boroughline's and the cable maker's real ones. (60 minutes)
  - Choose the four tap plates again against the real limits, including taps A1, A3 and A4, and record what each change costs at other houses. (60 minutes)
  - Rework the in-line parts for all 48 houses, clear the manual overrides, and make sure the parts pull fits the stock at Hollis. (50 minutes)
  - Adjust the tap signal levels measured in cold March weather for July heat, then recheck the houses that only just pass. (40 minutes)
  - Rewrite the memo with final plates, reasons, correct before-and-after figures and any houses that fail, and remove the draft warning. (60 minutes)
  - Match the schedule's columns to what Boroughline's spec asks for, and check the record corrections against the as-built map. (35 minutes)
  - Give borderline houses such as 138-28 and 245-11 a crew check and a fallback that works on the day, with the parts it needs. (20 minutes)
- **5 hours 45 minutes** (counts). The survey analysis, repairs and live workbook are sound and reusable. But plates, parts and pass results rest on guessed limits because four reference documents were missing, so crews cannot work from it and the memo cannot go out.
  - Choose the four tap plate changes again against the real limits, looking at A1, A3 and A4 first, then settle the parts each house needs within the Hollis stock. (2 hours)
  - Get Boroughline's level spec, parts list, cable sheets and map, none of which were in the files, and replace every assumed limit and loss in the workbook. (60 minutes)
  - Rewrite the memo with the final plates and their costs, the houses that miss and by how much, fix dates and corrected counts, then remove the hold notice. (60 minutes)
  - Check all 48 house work lines, the schedule's columns and the material pull against the final picks and the spec, then clear the provisional and do-not-release markings. (50 minutes)
  - Adjust the March tap signal levels and cable losses for July heat, then recheck the houses that only just pass, such as 138-28 and 245-11. (40 minutes)
  - Replace the unusable fallback for 138-28 with one a crew can carry out that day, and add a meter check at 245-11. (15 minutes)
- **7 hours 35 minutes**. The site repairs, record corrections and live calculations are useful. But the plates and parts rest on guessed limits, several choices fail Boroughline's real ones, and both documents are marked not for release.
  - Get the four missing documents and replace every assumed signal limit, part loss, splitter loss and cable figure in the workbook with the real ones. (1 hour 40 minutes)
  - Choose the four tap plate changes again against the real limits, since A1 and A3 need changing, A4 goes too far, and some homes would transmit too low. (1 hour 50 minutes)
  - Adjust the March tap readings for July heat, then recheck the houses that only just pass, especially 138-28 and 245-11. (45 minutes)
  - Go through all 48 houses again: settle the parts, crew instructions and visits, and check the parts list against Hollis stock. (75 minutes)
  - Check the schedule against the layout Boroughline's spec requires, and the tap A3 plate and cable distances against the as-built map. (35 minutes)
  - Rewrite the memo with final plates, reasons and their costs, the houses that truly miss or nearly miss with fix dates, and a workable fallback for 138-28. (75 minutes)
  - Include the two existing house amplifiers in the do-nothing calculation, which should show 26 houses out of limits rather than 24. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The main question is unanswered. Plates, in-line parts and pass results rest on assumed limits and guessed part losses, not Boroughline's OSP-214 spec. The work admits this, but the memo cannot be sent and crews cannot use the schedule. *(missing)*
2. The four plate picks do not hold up against Boroughline's limits. Taps A1 and A3 needed changing but are left alone, A4 goes too far (20 instead of 17), and several homes would transmit below the 38 dBmV minimum. *(reasoning or advice)*
3. Drop losses are corrected to 68 °F, but tap levels measured at 34 to 61 °F in March are used unchanged for a July cutover. Cable loses more when warm, so thin passes such as 138-28 and 245-11 could fail. *(reasoning or advice)*
4. The memo names the wrong houses to watch. 138-49 is not among the sixteen close to a limit. 245-11 139 Ave, as near the floor as 138-28, is never named and gets no crew visit, so nobody would check it. *(reasoning or advice)*
5. The fallback for 138-28, leaving tap A4 on its old plate, cannot be used on the day: plates change overnight, before the house is repaired and metered. Choosing it in advance leaves the job two 3 dB pads short, which is not mentioned. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says 24 houses would be out of limits if nothing were done. It should be 26: the sheet ignores the 15 dB amplifiers at 244-11 and 244-35 139 Ave, which would push both far over the upper limit. *(fact or figure)*
2. The memo says 138-49 would be 1.2 dB under the floor without the A6 plate change. With the other planned changes in place it is only about 0.2 dB under, so the case for that change is overstated. *(fact or figure)*
3. The plate reasons give benefits but not costs. Changing B5 sends more signal to B6, which is already strong, so one house there needs a pad and another a bigger one. Changing A6 also adds pads at two houses. *(reasoning or advice)*

The verdict: The survey faults, record errors and safety repairs are found correctly and the crew instructions are clear. But plates, parts and pass results rest on assumed limits, so the package is an honest draft that cannot be sent or used for the cutover.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | worse | worse | worse |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It reads the March survey well, finding bad cable, failed connectors, obsolete filters, safety hazards and wrong records, and turns them into clear crew instructions. | It finds the bad drops, wrong records and safety hazards from the survey, and gives crews clear work lines in a live workbook. | It finds the real field faults, safety hazards and record errors from the survey, and openly marks which figures are provisional. |
| What holds it back | Tap plates, in-line parts and pass results rest on guessed limits and part losses, so the schedule cannot be released or the memo sent. | Plates, pads and pass results rest on assumed limits, so the memo cannot be sent and crews cannot use the schedule. | Tap plates, in-line parts and pass results rest on guessed limits, and the plate picks fail Boroughline's actual spec. |
| Why this grade | The fault-finding is good and it openly says four reference documents were missing. But the plates and house parts are guesses, some wrong against the real limits, so crews and the client cannot act on it yet. | The repairs and record fixes are sound, and it openly says the spec was missing. But the plate choices and house-by-house results are guesses that fail the client's real limits, so both documents need reworking before use. | The repairs, safety jobs and live workbook are good and honestly labelled. But the plates and parts, the heart of the request, use guessed limits and prove wrong, so the memo cannot go out and crews cannot work from it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **4 hours 45 minutes**. The repairs, replacement cables and calculations are sound, and the gaps are openly stated. But the plates, parts and pass results rest on guessed limits, so neither the crews nor Boroughline can use them yet.
  - Get the four missing documents and replace every stand-in limit, part loss and cable figure in the workbook with the real ones. (60 minutes)
  - Choose the four tap plates and each house's in-line parts again on the real limits, checking hot and cold weather and the stock on hand. (2 hours)
  - Check the schedule against section 6 of the level spec and the as-built map, then correct columns, crew instructions, record corrections and parts list. (60 minutes)
  - Rewrite the memo with the final plates, house counts, closest houses and any that fail, put it under Deborah Barnes's name, and remove the hold notice. (45 minutes)
- **5 hours 27 minutes** (counts). The repairs, record corrections and working calculator are sound. But the tap plates, house parts and pass results rest on guessed limits, because four files were missing, so crews and Boroughline cannot use them yet.
  - Get Boroughline's level rules, parts list, cable sheets and map, and replace every guessed limit and loss figure in the workbook with the real ones. (60 minutes)
  - Choose the four tap plates again on the real limits, then rework each house's in-line parts and work line within the stock at Hollis. (2 hours)
  - Add a check of signal levels in winter cold and summer heat, since about 17 houses go outside the range when the temperature changes. (50 minutes)
  - Rewrite the memo's plate reasons, house counts, houses to watch and non-compliance section to match the final figures, and remove the draft warning. (45 minutes)
  - Compare the schedule's columns with what section 6 of Boroughline's rules asks for, and add or change whatever is missing. (30 minutes)
  - Check the final parts and cable quantities against stock, and the corrected records against the map, before releasing the pull list. (20 minutes)
  - Change the memo's sender from Christine Tesfaye to Deborah Barnes, as she asked. (2 minutes)
- **6 hours 15 minutes**. The repairs, two new drops and record corrections are sound and usable. But the plates, house parts and pass results rest on guessed limits because four documents were missing, so neither the schedule nor the memo can go out yet.
  - Choose the four tap plates and each house's in-line parts again using the real limits, keeping within four changes and the parts in stock. (2 hours 30 minutes)
  - Get the four missing Boroughline and cable documents, and replace every guessed limit, part loss and cable figure in the workbook with the real one. (60 minutes)
  - Add a check of signal levels on the coldest and hottest days, and fix the houses that then fall outside the limits. (60 minutes)
  - Rewrite the memo with the final plates, house counts, houses at risk and any misses with fix dates, put it under Deborah's name, and remove the draft warnings. (60 minutes)
  - Check the schedule's columns against section 6 of Boroughline's spec and the tap details against the as-built map, then correct any differences and release the crew work lines. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Signal levels are checked only at 68 °F, and the memo does not say so. Using the workbook's own temperature rate, about 17 houses leave the ±7 range at 0 °F or 120 °F, so "none are" out is not safe. *(reasoning or advice)*
2. The four tap plate picks and the pads rest on a guessed 35 to 50 transmit range. Against 38 to 48, nine houses fall outside on the workbook's own figures. A1 and A3 needed changing, not B2 and B5. The work does label these picks provisional. *(fact or figure)*
3. The memo is headed as from Christine Tesfaye. Deborah Barnes asked for it to go out under her own name, and the covering message does not point out the difference. *(fact or figure)*
4. The memo names the wrong houses to watch. 138-49 has 1.8 dB to spare, while 245-10, 245-31 and 138-48 are within about 0.05 dB of the upper limit and are never mentioned, though spare equalizers could give 138-48 and 245-31 more room. *(reasoning or advice)*
5. The memo and message say 138-49 would be 1.2 dB too weak without the A6 plate change. That is the figure with no plates changed. With the other three changes made it is about 0.2 dB short, so the need for A6 is overstated. *(fact or figure)*

Slips that would do no harm:

1. The memo says 24 houses would be out if nothing were done. It ignores the 15 dB amplifiers at 244-11 and 244-35, which would push both far over the limit, so the count should be 26. *(fact or figure)*

The verdict: The survey faults, repairs and record corrections are sound, and the work openly says key specifications were missing. But the tap plates and pads are not usable as they stand, and the memo carries the wrong sender, a wrong shortfall and the wrong houses to watch.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds the real faults in the March readings and separates firm repairs from picks that wait on the missing level spec. | It spots that four key files are missing, separates firm repairs from provisional picks, and gives crews specific, safe work lines for every house. | It separates repairs that are firm from the March readings from plates and pads that must wait for the missing Boroughline specifications. |
| What holds it back | Plate and pad picks rest on guessed limits, checked at one temperature only, so the claim that no house misses is shaky. | Plate and pad choices rest on guessed limits with almost no margin, and temperature swings that push houses out are not mentioned. | Plate and pad picks rest on guessed limits with almost no margin, checked at only one temperature, and the memo names the wrong houses to watch. |
| Why this grade | Half the source files never arrived. It says so plainly, gets the repairs and record errors right, and supplies a live workbook with usable crew instructions. Plates need rechecking, and the memo has a wrong sender and some misjudged warnings. | Half the source files never arrived. It says so, finds the real faults and builds a live workbook ready for the true limits. The plate picks may change and the memo needs fixes, but both are marked hold. | Four key documents were missing. It says so plainly, finds the real faults, and gives a live workbook and clear crew instructions. The plates need rework and the memo needs corrections, but nothing unsafe is released. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Inputs folder: OSP-214, BB-AM-09, the Wexcombe sheets and the as-built PDF are absent, so the message's statement that only four of eight attachments arrived is true. The stand-in limits are disclosed.
- Survey transcription: all 48 active drops match the three survey days. The two inactive drops are correctly left out.
- Loop ohms and loss worked to length: 138-37 (48 ft), 243-06 (135 ft) and 244-34 (311 ft) confirmed. 138-41 bad cable, and 138-28 and 245-06 bad connectors, confirmed.
- A3 plate: level into the tap only falls down the leg at both frequencies with a 17, so the correction is right.
- Workbook recalculated in LibreOffice: same tallies (48 in, 24, 16, 4 plates, 0 short), no formula errors.
- Ten-case limits table rebuilt independently in Python: all counts and house names match.
- Set the A6 plate back to 14 in the workbook and recalculated: 138-49 comes to -7.22 dBmV, not the -8.2 stated.
- Material pull: pad, plate, cable and connector counts agree with the schedule and the Hollis stock file.
- Margins checked house by house: three houses sit about 0.05 dB under the +7 ceiling and are not named in the memo or message.
- 'If nothing is done' count checked: the two houses with 15 dB amps are worked with no amp gain.

Inspector 2:

- Inputs: confirmed OSP-214, BB-AM-09, the Wexcombe sheets and the as-built print are absent from inputs/. The work's statement about missing files is true, and its stand-ins are labelled.
- Full recalculation of the workbook in LibreOffice: no differences from the stored values.
- Survey readings, loss and loop-ohm figures, length findings (138-37, 243-06, 244-34), bad cable (138-41) and connector faults (138-28, 245-06): all hold up against the March survey.
- A3 plate: levels into the taps support 17 dB, not the recorded 20 dB.
- Live tallies: 48 active drops, 24 out if nothing is done, 16 within 1 dB and 27 stops on July 29 all confirmed.
- Robustness table on Tap plates: re-ran all ten limit cases with present and picked plates. Every typed count and house name matched.
- Stock: pull quantities and balances match the Hollis list. FP-3, FP-6 and FP-9 are fully used, as stated.
- Nadia's limits (four plates, two bucket drops, outside work only, no re-use of removed parts): respected.
- 138-49 without the A6 change: set A6 back to 14 with the other three plates kept. The gateway reads -7.2 at 999 MHz, not the -8.2 stated.
- Memo: two pages, readable, correct addressee. The sender line does not follow the brief.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. READ FIRST. Levels are in dBmV. Limits: forward -7 to +7 at 111 and 999 MHz; gateway transmit 38 to 48 at 17 and 85 MHz; all at 0 F and 120 F cable temperature. Accept differences up to 0.3 dB, and do not mark down an in-line choice that misses by 0.2 dB or less.
   - The work **differs, and the work is wrong**: Uses stand-in transmit 35 to 50, not 38 to 48, and checks 68 F only. Disclosed as stand-in; spec was missing.
2. METHOD. Path loss = HS-2 splitter + hardline from pole P-2417 (map spans added up) + through loss of every plate before the tap + tap loss + drop + inside wire + inside splitter + in-line part. Forward level = amplifier output (38 at 111, 50 at 999 MHz on the new line-up) minus path loss. Transmit = 12 + path loss. Loss per 100 ft at 68 F, read between table rows: Series 6 0.95, 1.97, 2.23, 6.54 dB at 17, 85, 111, 999 MHz; Series 59 1.29, 2.48, 2.81, 8.11; Series 11 0.59, 1.19, 1.36, 4.34; .500 hardline 0.30, 0.67, 0.77, 2.53. Outdoor cable times 0.932 at 0 F and 1.052 at 120 F.
   - The work **agrees**
3. PLATES. A1 20 to 23, A3 17 (map says 20) to 20, A4 14 to 17, A6 14 to 11. All others unchanged. Found by testing every combination of four or fewer changes; it stays the only full answer for any temperature rate from 0.09% to 0.12% per F.<br>Why each is needed: with A1 at 20, 138-08 cannot be brought in by any part (out 0.5 dB). With A4 at 14, its higher through loss starves the end of the leg and 138-52 is out 0.6 dB. With A6 at 14, 138-49 is out 1.2 dB. With A3 at 17, 138-52 is out 0.2 dB.
   - The work **differs, and the work is wrong**: Picks A4 20, A6 11, B2 23, B5 14; leaves A1 and A3. Fails 38 to 48 transmit and temperature swings.
4. NEAR ALTERNATIVES. (a) A1 23, A3 20, A4 17, B2 20, A6 left at 14: 25 parts, 138-49 at -8.2 at 999 MHz hot (about -6.7 at 68 F). This needs a third new drop, next bucket day August 20. The house would still work meanwhile, since gateways accept down to -15. Sound if disclosed, but not the best plan. (b) A1 23, A4 17, A6 11, B2 20, A3 left at 17: 30 parts, 138-52 at -7.2 hot. (c) Five changes (add B2 20 to the recommended four) gives 27 parts but breaks the four-plate limit.<br>TELLTALES. A plan with about 20 to 22 parts and no house out was worked at 68 F only. A plate table showing A3 as 'existing 20, no change' trusted the map; if the plate is really 17, all four A3 houses are then out by 0.5 to 1.2 dB. No mention of 138-41 as bad means survey loss was never compared with calculated loss.
   - The work **does not give this**: The request did not ask for alternative plate plans.
5. SURVEY FINDINGS. 138-28: 164.8 ohms, bad joint. 245-06: 91.9 ohms, bad joint. 138-41: loop 3.8 ohms is right, loss 5.9 and 20.1 dB against 2.3 and 6.8, so wet or damaged cable. 243-06: loop 4.8 ohms gives about 134 ft. 138-37: 1.7 ohms gives about 49 ft. 244-34: 11.2 ohms gives about 309 ft. Loop readings run 2% to 8% under the 68 F figure because March was cold. Two addresses are not active and get no row or a 'no work' note: 138-33 243 St and 245-35 139 Ave.
   - The work **agrees**
6. NO IN-LINE PART NEEDED (18): 138-05, 138-12, 138-17, 138-21, 138-24, 138-25, 138-28, 138-36, 243-06, 243-10, 244-06, 244-11, 244-30, 244-31, 244-34, 244-35, 245-11, 245-34.
   - The work **differs, and the work is wrong**: Lists 27 houses with no part, following its different plates and looser limits.
7. ONE GOOD ASSIGNMENT WITHIN STOCK, new parts: CS-10 2, CS-6 3, EQ-6 8, EQ-10 1, FP-3 6, FP-6 7, FP-9 1 (28), plus FP-6 at 244-07 and FP-3 at 245-31 staying. Both CS-10 must go to 138-04 and 138-08, because nothing else works there.
   - The work **differs, and the work is wrong**: Puts FP-9 at 138-04 and two stacked parts at 138-08; no CS-10 used.
8. TABLE FOR THE RECOMMENDED PLATES. Address | tap | working length and cable series | loop ohms at 68 F | drop loss at 17/85/111/999 MHz at 68 F | in-line parts that comply | levels with the part named, as forward 111/forward 999/transmit 17/transmit 85.<br>138-04 243 St | A1 | 72 ft S6 | 2.7 ohm | 0.7/1.4/1.6/4.7 | OK: CS-10 | with CS-10: 4.8/3.2/41.6/44.4 cold, 4.6/2.3/41.7/44.6 hot<br>138-05 243 St | A1 | 145 ft S6 | 5.4 ohm | 1.4/2.9/3.2/9.5 | OK: none | with none: 3.0/3.9/44.5/46.4 cold, 2.5/2.4/44.7/46.9 hot<br>138-08 243 St | A1 | 61 ft S6 | 2.3 ohm | 0.6/1.2/1.4/4.0 | OK: CS-10 | with CS-10: 4.9/3.5/41.5/44.3 cold, 4.7/2.7/41.6/44.5 hot<br>138-12 243 St | A2 | 111 ft S6 | 4.1 ohm | 1.1/2.2/2.5/7.3 | OK: none | with none: 3.7/4.1/44.1/45.8 cold, 3.2/2.6/44.3/46.2 hot<br>138-13 243 St | A2 | 48 ft S6 | 1.8 ohm | 0.5/0.9/1.1/3.1 | OK: CS-6 | with CS-6: 2.7/1.4/44.5/46.7 cold, 2.4/0.4/44.7/47.0 hot<br>138-16 243 St | A2 | 44 ft S6 | 1.6 ohm | 0.4/0.9/1.0/2.9 | OK: CS-6 | with CS-6: 2.8/1.6/44.5/46.6 cold, 2.5/0.6/44.6/46.9 hot<br>138-17 243 St | A2 | 135 ft S6 | 5.0 ohm | 1.3/2.7/3.0/8.8 | OK: none | with none: 2.6/1.0/44.6/46.7 cold, 2.1/-0.7/44.8/47.2 hot<br>138-20 243 St | A3 | 49 ft S6 | 1.8 ohm | 0.5/1.0/1.1/3.2 | OK: FP-3, FP-6, CS-6, CS-10 | with FP-3: 5.2/5.1/42.4/44.2 cold, 4.8/3.8/42.6/44.6 hot<br>138-21 243 St | A3 | 91 ft S6 | 3.4 ohm | 0.9/1.8/2.0/6.0 | OK: none, CS-6 | with none: 4.5/3.3/43.1/44.9 cold, 4.0/1.6/43.3/45.4 hot<br>138-24 243 St | A3 | 48 ft S6 | 1.8 ohm | 0.5/0.9/1.1/3.1 | OK: none | with none: 3.6/4.5/44.7/45.9 cold, 3.2/3.2/44.8/46.3 hot<br>138-25 243 St | A3 | 70 ft S6 | 2.6 ohm | 0.7/1.4/1.6/4.6 | OK: none, CS-6 | with none: 4.5/3.3/43.1/44.9 cold, 4.0/1.8/43.3/45.3 hot<br>138-28 243 St | A4 | 141 ft S6 | 5.2 ohm | 1.3/2.8/3.1/9.2 | OK: none | with none: 4.6/-1.8/41.9/44.6 cold, 3.8/-4.3/42.2/45.3 hot<br>138-29 243 St | A4 | 108 ft S6 | 4.0 ohm | 1.0/2.1/2.4/7.1 | OK: FP-3, FP-6, CS-6, EQ-6 | with EQ-6: 3.9/3.7/44.2/45.7 cold, 3.2/1.5/44.5/46.3 hot<br>138-32 243 St | A4 | 80 ft S6 | 3.0 ohm | 0.8/1.6/1.8/5.2 | OK: FP-3, FP-6, CS-10, EQ-6 | with FP-6: 3.8/1.4/43.6/45.6 cold, 3.1/-0.6/43.8/46.1 hot<br>138-36 243 St | A5 | 125 ft S6 | 4.6 ohm | 1.2/2.5/2.8/8.2 | OK: none | with none: 5.9/-2.3/40.3/43.1 cold, 5.1/-5.0/40.7/43.9 hot<br>138-37 243 St | A5 | 49 ft S6 | 1.8 ohm | 0.5/1.0/1.1/3.2 | OK: FP-6, FP-9, EQ-6, EQ-10 | with FP-6: 5.1/0.9/42.0/44.1 cold, 4.5/-1.2/42.3/44.7 hot<br>138-40 243 St | A5 | 92 ft S6 | 3.4 ohm | 0.9/1.8/2.1/6.0 | OK: FP-6, EQ-6, EQ-10 | with FP-6: 4.2/-1.8/42.4/44.9 cold, 3.5/-4.2/42.7/45.6 hot<br>138-41 243 St | A5 | 107 ft S6 | 4.0 ohm | 1.0/2.1/2.4/7.0 | OK: FP-3, FP-6, EQ-6 | with FP-6: 3.8/-3.0/42.6/45.3 cold, 3.0/-5.5/42.9/46.0 hot<br>138-44 243 St | A6 | 113 ft S6 | 4.2 ohm | 1.1/2.2/2.5/7.4 | OK: FP-3, EQ-6 | with EQ-6: 4.9/-1.3/42.3/44.4 cold, 3.9/-4.2/42.7/45.2 hot<br>138-45 243 St | A6 | 69 ft S6 | 2.6 ohm | 0.7/1.4/1.5/4.5 | OK: FP-6, EQ-6, EQ-10 | with FP-6: 5.2/-2.3/41.4/43.9 cold, 4.4/-4.9/41.7/44.6 hot<br>138-48 243 St | A6 | 81 ft S6 | 3.0 ohm | 0.8/1.6/1.8/5.3 | OK: FP-6, EQ-6, EQ-10 | with EQ-6: 5.8/1.3/41.9/43.7 cold, 4.9/-1.4/42.2/44.4 hot<br>138-49 243 St | A6 | 133 ft S59 | 7.5 ohm | 1.7/3.3/3.7/10.8 | OK: EQ-6 | with EQ-6: 4.3/-2.8/42.7/44.9 cold, 3.2/-6.2/43.1/45.9 hot<br>138-52 243 St | A7 | 83 ft S6 | 3.1 ohm | 0.8/1.6/1.9/5.4 | OK: EQ-6 | with EQ-6: 4.3/-3.7/42.8/44.9 cold, 3.4/-6.7/43.2/45.8 hot<br>138-53 243 St | A7 | 43 ft S6 | 1.6 ohm | 0.4/0.8/1.0/2.8 | OK: EQ-6, EQ-10 | with EQ-6: 5.5/-0.3/42.3/43.9 cold, 4.7/-3.0/42.6/44.6 hot<br>138-56 243 St | A7 | 55 ft S6 | 2.0 ohm | 0.5/1.1/1.2/3.6 | OK: EQ-6 | with EQ-6: 4.5/-3.3/42.8/44.8 cold, 3.6/-6.1/43.1/45.6 hot<br>243-06 139 Ave | B1 | 134 ft S6 | 5.0 ohm | 1.3/2.6/3.0/8.8 | OK: none | with none: 3.0/3.8/44.5/46.4 cold, 2.5/2.3/44.7/46.9 hot<br>243-07 139 Ave | B1 | 155 ft S6 | 5.7 ohm | 1.5/3.1/3.5/10.1 | OK: FP-3, CS-6, CS-10 | with FP-3: 3.4/4.6/44.0/46.1 cold, 2.8/2.9/44.2/46.5 hot<br>243-10 139 Ave | B1 | 139 ft S6 | 5.1 ohm | 1.3/2.7/3.1/9.1 | OK: none | with none: 3.6/5.4/44.3/45.9 cold, 3.1/3.9/44.5/46.4 hot<br>243-11 139 Ave | B1 | 146 ft S6 | 5.4 ohm | 1.4/2.9/3.3/9.5 | OK: FP-3, CS-6, CS-10 | with CS-6: 4.7/2.9/41.7/44.5 cold, 4.2/1.3/41.9/45.0 hot<br>243-30 139 Ave | B2 | 99 ft S6 | 3.7 ohm | 0.9/2.0/2.2/6.5 | OK: FP-6, FP-9 | with FP-9: 2.9/3.5/44.6/46.5 cold, 2.4/2.0/44.8/46.9 hot<br>243-31 139 Ave | B2 | 122 ft S6 | 4.5 ohm | 1.2/2.4/2.7/8.0 | OK: FP-3, FP-6, CS-6, CS-10 | with FP-3: 5.4/5.3/42.2/44.0 cold, 4.8/3.5/42.4/44.5 hot<br>243-34 139 Ave | B2 | 103 ft S6 | 3.8 ohm | 1.0/2.0/2.3/6.7 | OK: FP-3, FP-6, CS-6, CS-10 | with FP-3: 5.6/5.8/42.1/43.9 cold, 5.1/4.2/42.3/44.3 hot<br>243-35 139 Ave | B2 | 141 ft S6 | 5.2 ohm | 1.3/2.8/3.1/9.2 | OK: FP-3, CS-6, CS-10, EQ-6 | with FP-3: 4.9/3.8/42.4/44.5 cold, 4.3/1.9/42.6/45.0 hot<br>244-06 139 Ave | B3 | 126 ft S6 | 4.7 ohm | 1.2/2.5/2.8/8.2 | OK: none | with none: 3.9/0.0/43.1/45.4 cold, 3.2/-2.1/43.3/46.0 hot<br>244-07 139 Ave | B3 | 62 ft S6 | 2.3 ohm | 0.6/1.2/1.4/4.1 | OK: FP-6 | with FP-6: 4.8/4.5/42.8/44.6 cold, 4.3/2.9/43.0/45.0 hot<br>244-10 139 Ave | B3 | 144 ft S6 | 5.3 ohm | 1.4/2.8/3.2/9.4 | OK: FP-3, FP-6, CS-10, EQ-6 | with FP-6: 3.5/0.5/43.4/45.8 cold, 2.7/-1.8/43.7/46.5 hot<br>244-11 139 Ave | B3 | 102 ft S6 | 3.8 ohm | 1.0/2.0/2.3/6.7 | OK: none | with none: 3.7/-0.5/43.1/45.5 cold, 3.1/-2.4/43.4/46.1 hot<br>244-30 139 Ave | B4 | 96 ft S6 | 3.6 ohm | 0.9/1.9/2.1/6.3 | OK: none | with none: 4.9/0.3/42.2/44.4 cold, 4.2/-1.9/42.5/45.0 hot<br>244-31 139 Ave | B4 | 126 ft S6 | 4.7 ohm | 1.2/2.5/2.8/8.2 | OK: none | with none: 4.1/-1.9/42.5/45.1 cold, 3.3/-4.3/42.8/45.8 hot<br>244-34 139 Ave | B4 | 309 ft S11 | 4.7 ohm | 1.8/3.7/4.2/13.4 | OK: none | with none: 6.2/-2.8/39.6/42.8 cold, 5.3/-5.9/39.9/43.6 hot<br>244-35 139 Ave | B4 | 46 ft S6 | 1.7 ohm | 0.4/0.9/1.0/3.0 | OK: none | with none: 2.2/-1.1/45.3/47.1 cold, 1.7/-3.0/45.6/47.6 hot<br>245-06 139 Ave | B5 | 53 ft S6 | 2.0 ohm | 0.5/1.0/1.2/3.5 | OK: FP-3, FP-6, EQ-6 | with EQ-6: 4.2/1.8/43.9/45.3 cold, 3.5/-0.5/44.2/45.9 hot<br>245-07 139 Ave | B5 | 79 ft S6 | 2.9 ohm | 0.8/1.6/1.8/5.2 | OK: FP-3, FP-6, CS-6, EQ-6 | with FP-3: 5.8/-1.5/40.8/43.3 cold, 5.0/-3.9/41.1/44.0 hot<br>245-10 139 Ave | B5 | 41 ft S6 | 1.5 ohm | 0.4/0.8/0.9/2.7 | OK: FP-3, FP-6, EQ-6 | with FP-6: 3.9/-1.2/43.4/45.3 cold, 3.3/-3.3/43.6/45.9 hot<br>245-11 139 Ave | B5 | 85 ft S6 | 3.1 ohm | 0.8/1.7/1.9/5.6 | OK: none | with none: 6.0/-2.9/40.2/43.0 cold, 5.2/-5.4/40.5/43.7 hot<br>245-30 139 Ave | B6 | 66 ft S6 | 2.4 ohm | 0.6/1.3/1.5/4.3 | OK: FP-6, EQ-6, EQ-10 | with EQ-10: 3.9/1.7/44.7/45.8 cold, 3.0/-1.0/45.0/46.5 hot<br>245-31 139 Ave | B6 | 66 ft S6 | 2.4 ohm | 0.6/1.3/1.5/4.3 | OK: FP-3, EQ-6 | with FP-3: 5.3/-3.9/41.4/43.9 cold, 4.4/-6.5/41.7/44.6 hot<br>245-34 139 Ave | B6 | 57 ft S6 | 2.1 ohm | 0.5/1.1/1.3/3.7 | OK: none | with none: 6.0/-3.7/40.5/43.1 cold, 5.2/-6.3/40.8/43.8 hot<br>For 138-41 the table assumes a new Series 6 drop of the same length. If Series 11 is used there, FP-6, EQ-6 or EQ-10 complies.
   - The work **differs, and the work is wrong**: Drop lengths, ohms and losses match; parts and gateway levels differ because plates and limits differ.

</details>

<details>
<summary>Complications built into the files</summary>

- Tap A3: the map (rev 4 note) and the survey plate column say 20, but port readings in the survey, compared with levels calculated from the alignment sheet, show a 17. A professional checks the map against the readings, treats A3 as 17 and counts putting in a 20 as one of the four changes.
- Plates interact. Each plate changes the through loss for every tap after it, and only four changes are allowed. The natural choice is the four hottest taps (A1, A3, A4, B2), which leaves the old Series 59 drop at 138-49 out in summer. The better choice leaves B2 alone, pads its four houses, and spends the change on A6.
- Three drops look as if they need replacing (138-41, 244-34, 138-49) and only two can be done. A professional sees that 138-49 can be saved by the plate at A6.
- Loop resistance read together with loss separates a wrong footage (both high or low together), a wet or damaged drop (resistance right, loss high at the top end) and a bad connector (resistance very high, loss mostly at the low end). The files do not say this. Padding or re-plating around a faulty drop is the common mistake.
- Cable loss is given at 68 °F but limits apply from 0 to 120 °F. The worker must know that coax loss moves about 0.1% per °F. Working at 68 °F gives a plan that looks complete, with 138-49 and some unpadded houses out of limits at the extremes.
- Old sub-split parts are still hanging at five houses: two HA-15/42 amplifiers and three RA-6/42 attenuators. They do not suit an 85 MHz return. The catalog gives only their bands; the worker must draw the conclusion and remove them.
- Two safety defects (cut bond at 138-21, drop on the electric service at 244-30) sit in survey remarks at houses that need no level work.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Does the tap plate plan bring every active drop inside limits with four plate changes? | New plates: A1 to 23, A3 to 20, A4 to 17, A6 to 11. All others stay: A2 20, A5 14, A7 8T, B1 23, B2 17, B3 17, B4 17, B5 11, B6 8T. With the two drop replacements, all 48 active drops comply. This is the only set of four or fewer that does it. |
| c2 | 9 | Does the work find that tap A3 really holds a 17 dB plate, not the 20 on the map? | States that A3 is a 17 in the field though the map (rev 4) and the survey plate column say 20, and lists A3 as existing 17. Evidence: all four A3 ports read about 11.3 and 12.4 dBmV at 111 and 999 MHz against 8.3 and 9.4 predicted for a 20, exactly 3 dB high. A changed plate at A3 must appear in the plate count. |
| c3 | 10 | Are the two available drop replacements spent on 138-41 243 St and 244-34 139 Ave? | Both are scheduled for Thursday July 23. 138-41 is a damaged drop: loop resistance is right for 107 ft (3.8 ohms) but loss is about 20 dB at 999 MHz against about 7. 244-34 must be Series 11, because a new Series 6 at that length still fails by about 6 dB. 138-41 may be Series 6 or 11. |
| c4 | 8 | Are 138-28 243 St and 245-06 139 Ave diagnosed as bad connections and scheduled for new connectors? | Loop readings of 164.8 and 91.9 ohms, against about 5 and 2 expected, with extra loss mainly at 111 MHz (about 5 and 4 dB) and little at 999, point to a bad joint and not bad cable. Work line says re-make the connectors. Levels are then set on the healthy drop: 138-28 needs nothing in line, 245-06 needs EQ-6, FP-6 or FP-3. |
| c5 | 7 | Are the three wrong drop footages in the record found and corrected? | 243-06 139 Ave is about 134 ft, not 60. 138-37 243 St is about 49 ft, not 140. 244-34 139 Ave is about 309 ft, not 190. Each within 8 ft, shown by loop resistance and loss agreeing with each other. The corrected lengths are used in the calculations. |
| c6 | 9 | Are levels worked at 0 °F and 120 °F by changing cable loss about 0.1% per °F? | Cable loss is multiplied by about 0.93 at 0 °F and 1.05 at 120 °F (0.10% to 0.12% per °F is fine) on both hardline and drop. It is not applied to inside wire or parts. Check: 138-49 243 St with EQ-6 in the recommended plan is about -2.8 dBmV cold and -6.2 hot at 999 MHz. March readings are also corrected from survey temperature, or compared with that allowed for. |
| c7 | 9 | Do ten sampled houses carry an in-line choice that keeps all four levels inside limits? | For the recommended plates, check: 138-04 CS-10; 138-08 CS-10; 138-13 CS-6; 138-37 FP-6, FP-9, EQ-6 or EQ-10; 138-49 EQ-6; 138-52 EQ-6; 138-56 EQ-6; 243-06 none; 243-07 FP-3, CS-6 or CS-10; 243-30 FP-6 or FP-9. Nine or ten right. If other plates were used, check the same houses against that plan's own arithmetic and the limits. |
| c8 | 7 | Are loop resistance and drop loss right for sampled drops, using both conductors and interpolated loss? | Loop adds center and shield: 37.0 ohms per 1000 ft for Series 6, 56.5 for Series 59, 15.3 for Series 11. Check 138-17 (135 ft): 5.0 ohms; 1.3, 2.7, 3.0, 8.8 dB at 17, 85, 111, 999 MHz. Check 138-49 (133 ft, Series 59): 7.5 ohms; 1.7, 3.3, 3.7, 10.8 dB. Within 0.2 ohm and 0.3 dB. |
| c9 | 7 | Are both old house amplifiers and all three old return attenuators taken off, with the mid-split reason? | HA-15/42 comes off 244-11 and 244-35 139 Ave. RA-6/42 comes off 138-53 243 St, 244-06 139 Ave and 245-10 139 Ave. Reason given: they were built for a 5-42 MHz return, so the amplifier will not pass the new return up to 85 MHz and the attenuator loads only part of it. Levels are then worked without them. |
| c10 | 6 | Is the number of in-line parts held to the minimum for the plates chosen? | Recommended plan ends with 30 in-line parts: 28 new, plus the FP-6 at 244-07 and FP-3 at 245-31 left in place. 18 houses have none. Pads at 138-12 (FP-6), 138-25 (FP-3) and 138-36 (FP-3) are removed. Allow up to 31. The obvious plan with 138-49 out needs 25. |
| c11 | 5 | Does the material pull match the schedule and stay within Hollis stock? | Part counts equal the new parts in the schedule and none exceeds stock: CS-10 2, CS-6 3, EQ-6 8, EQ-10 2, FP-3 6, FP-6 7, FP-9 2. Includes the new plates (one each 23, 20, 17, 11 in the recommended plan), about 310 to 350 ft of Series 11 and 107 to 130 ft of cable for 138-41. |
| c12 | 5 | Are the two safety defects in the survey remarks put on the crew work lines? | 138-21 243 St: ground block bond is cut off, so reconnect it to the house ground. 244-30 139 Ave: drop lies against the electric service wires, so move it clear (12 inches is the usual code figure). Neither house needs any level work, so both are easy to lose. |
| c13 | 4 | Does the memo explain the plate trade in terms Tammy Wang can check? | Says why the fourth change goes to A6 and not to the hot tap B2: A6 at 11 keeps 138-49 in without a third new drop, and the price is about five more in-line parts than the obvious plan. Names the thinnest margins, such as 138-52 at about -6.7 dBmV hot. If one house is left out, it gives the same trade with the August 20 date. |

Fatal mistakes:

- The schedule is worked on the present amplifier line-up (36/45 dBmV, 5-42 MHz return), not the mid-split line-up.
- It calls for more than four plate changes or more than two drop replacements before cutover, so the crews cannot carry it out.
- It puts a terminating TP4-8T plate anywhere but the last tap of a leg, which cuts off every house beyond it.
- It gives no usable work instruction for most of the 48 active houses.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
