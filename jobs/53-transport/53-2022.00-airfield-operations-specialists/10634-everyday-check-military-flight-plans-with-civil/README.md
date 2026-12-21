# Check military flight plans with civil agencies

[All jobs](../../../README.md) › [Transport](../../README.md) › [Airfield Operations Specialists](../README.md) › everyday assignment for O\*NET task 10634

> **O\*NET task:** Check military flight plans with civilian agencies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare 18 military flight plans leaving Duluth with what civil air traffic agencies hold, log every result, and write the messages that correct the differences. |
|:---|:---|
| Employer (invented) | Agate Bay Airfield Services, LLC, base operations contractor at Duluth International Airport, Duluth, MN |
| To hand over | Completed coordination log (Excel workbook) and correction messages (text file) |
| Time a person needs from scratch | **3.5 hours** (three estimates: 3, 3.5, 4) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WO-26-0147**  
> **Opened:** Tue 10 Feb 2026, 1558 local  
> **From:** David Thibodeaux, Airfield Operations Manager  
> **To:** Base ops desk, KDLH  
> **Due:** today, 1900 local  
> **Subject:** Check tomorrow's military flight plans with Minneapolis, Winnipeg/Edmonton and Flight Service
>
> Between meetings, so quick.
>
> The exercise units go home tomorrow. 18 plans filed for the 11th, DD 1801s attached. All three agencies have sent back what they're holding and it doesn't all match what the crews signed. One got rejected outright. I haven't had time to go further than that.
>
> Please run the normal check, Desk Instruction 4: every plan against every agency that should have it, then against the NOTAM pull. The airport put out a runway closure for tomorrow after most of these were filed, so look at that one.
>
> I need two things back:
>
> 1. The coordination log, filled in on the BO-12 form, both sheets. All 18 plans, including the ones that are fine. Save as `BO-12_11FEB26.xlsx`.
> 2. The correction messages, written out and ready to send, in one text file. Save as `FP_messages_11FEB26.txt`.
>
> Jesse Wagner has the night desk from 1900. He'll send the messages, log the acceptances and call the crews off sheet 2, so he has to be able to work from it without calling you at home. First one out is 1330Z.
>
> If a NOTAM breaks somebody's plan, don't fix it for them. Crew's call. Just tell Jesse what to ask.
>
> Thanks  
> David
>
> **Attachments**
> - DD1801_flight_plans_11FEB26.pdf
> - ZMP_proposals_on_file_102138Z.txt
> - Winnipeg_Edmonton_readback.eml
> - Flight_Service_VFR_list_102142Z.csv
> - NOTAM_pull_102130Z.txt
> - Airfield_agency_reference.xlsx
> - Desk_Instruction_4_flight_plan_checks.docx
> - BO-12_coordination_log_blank.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Airfield\_agency\_reference.xlsx](inputs/Airfield_agency_reference.xlsx) · Excel workbook, 9 KB
- [BO-12\_coordination\_log\_blank.xlsx](inputs/BO-12_coordination_log_blank.xlsx) · Excel workbook, 8 KB
- [DD1801\_flight\_plans\_11FEB26.pdf](inputs/DD1801_flight_plans_11FEB26.pdf) · PDF, 58 KB
- [Desk\_Instruction\_4\_flight\_plan\_checks.docx](inputs/Desk_Instruction_4_flight_plan_checks.docx) · Word document, 38 KB
- [Flight\_Service\_VFR\_list\_102142Z.csv](inputs/Flight_Service_VFR_list_102142Z.csv) · CSV table, 1 KB
- [NOTAM\_pull\_102130Z.txt](inputs/NOTAM_pull_102130Z.txt) · text, 3 KB
- [Winnipeg\_Edmonton\_readback.eml](inputs/Winnipeg_Edmonton_readback.eml) · email, 1 KB
- [ZMP\_proposals\_on\_file\_102138Z.txt](inputs/ZMP_proposals_on_file_102138Z.txt) · text, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BO-12\_11FEB26.xlsx](output/BO-12_11FEB26.xlsx) · Excel workbook, 12 KB
- [FP\_messages\_11FEB26.txt](output/FP_messages_11FEB26.txt) · text, 1 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> David,
>
> The log and the messages are ready for Jesse. Of the 18 plans, seven agree everywhere, nine need a message, and two are held for a crew decision.
>
> **Crew decisions (sheet 2)**
>
> Both are O. Maldonado's, 218-555-0152, so it's one call, and Jesse should make it tonight.
> - **ANVIL64 (KC-135, 1830Z):** This is the only plan the Duluth closure stops. Runway 09/27 is closed 1800–2030Z, and 03/21 is too short at 5,719 ft against the 7,000 ft they need. They can get airborne before 1800Z, or go at 2030Z or later. Answer is needed by 1530Z.
> - **NORSE46 (C-130, 1900Z):** La Crosse is closed 1400–2200Z to wingspans over 118 ft, and they'd arrive at 1950Z. They can leave at 2110Z or later, leave by 1309Z, or pick another destination. Answer is needed by 1600Z, or 1009Z if they want to go early.
>
> **Messages, in sending order**
>
> | Msg | Flight | What was wrong |
> |---|---|---|
> | 01 | LOBO31 | Minneapolis has 1100Z; the form says 1700Z |
> | 02 | PAT112 | On file twice; this removes the old 1300Z copy |
> | 03 | NORSE47 | Crew cancelled in pen; still on file |
> | 04 | JOSA318 | W (RVSM) missing from equipment |
> | 05 | SWORD51 | Crew moved to 1715Z; all three centres still have 1530Z |
> | 06 | ANVIL62 | The rejected one: PBN was left out of the copy sent; the form is right |
> | 07 | R08756 | Flight Service has St Cloud; the form says St Paul |
> | 08 | NORSE45 | Winnipeg doesn't have it |
> | 09 | RCH423 | End of the route missing |
>
> **Worth knowing**
> - LOBO31 (1700Z) and SWORD51 (1715Z) get out before the closure, but if either slips to 1800Z it waits until 2030Z.
> - The C-130 wingspan (about 133 ft) is from general knowledge, not our reference workbook. Maldonado can confirm it.
> - The NOTAM pull is from 2130Z today, so Jesse should run a fresh one before the 1330Z departure. Duluth's runway condition reports also expire around 2050Z tomorrow, before the last three departures.
> - I left "Prepared by" blank on the log for you to fill in. I also added the Duluth notices beside the codes at the bottom.
>
> Files are in output/:
> - BO-12_11FEB26.xlsx
> - FP_messages_11FEB26.txt

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 18 plans are checked correctly, the nine messages are right and in sending order, and both crew decisions are clear enough to phone through. The blank "Prepared by" box changes nothing the night desk does.
- **Nothing** (counts). All 18 plans are checked correctly, the nine messages are right and in sending order, and both crew calls give workable options. The blank "Prepared by" box changes nothing the night desk does.
- **Nothing**. All 18 plans are checked correctly, the nine messages are right and in sending order, and both crew questions give workable options. The blank "Prepared by" box changes nothing the night desk does.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared by" box at the top of the coordination log is blank, and nothing says it still needs a name. It should show who prepared the log or be marked for signature. *(missing)*

The verdict: All 18 flight plans are checked correctly, the nine correction messages are accurate and in the right order, and the night desk gets clear questions for the two crews stopped by closures. The only flaw is a blank \"Prepared by\" box on the log.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds every mismatch across 18 plans and drafts nine correct, ready-to-send messages in the right order, holding the two crew decisions properly. | All nine correction messages are right, in the required order and format, and both stopped flights have workable options worked out for the crews. | All nine correction messages are right, correctly addressed and in sending order, and the two runway or airport conflicts are left for the crews. |
| What holds it back | The log's "Prepared by" box is blank, and its cells are dense and print very small. | Log cells are dense with small text, and the "Prepared by" box was left blank without any flag. | The log is dense and prints very small, and the "Prepared by" box is blank with nothing to flag it. |
| Why this grade | Every plan, agency copy and airfield notice was checked correctly, including the easily missed wingspan limit at La Crosse. The night clerk can send, log and call from it unaided. Only a blank name box was missed. | Every mismatch between the signed plans and the agencies' copies was caught and correctly fixed. The two flights stopped by airfield closures were left to the crews, with exact times and questions. The night desk can work straight from it. | Every mismatch among the 18 plans was caught and corrected in the right format. The night desk gets exact questions, workable times and follow-up steps for both stopped flights. Only an unsigned name box is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 18 plans are logged correctly. The nine messages match the signed forms, in the right format and sending order. The two blocked flights are left to the crew, with clear questions, workable times and a phone number.
- **Nothing** (counts). All 18 plans were checked correctly against the agencies and airfield notices. The nine messages are in the required format and order, and the two crew calls give the night desk clear questions, times and phone numbers.
- **Nothing**. All 18 plans match the signed forms, agency lists and closure notices as logged. The nine messages are correct and in sending order, and the night desk has clear questions, phone number and deadlines for both held flights.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 18 flight plans are checked correctly, and the nine correction messages are accurate, in the right order and ready to send. The two flights stopped by airfield closures go to the crew with workable times and deadlines. No mistakes found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every mismatch is caught and turned into a correctly formatted, correctly ordered message, with clear crew questions and workable times for the two held flights. | It catches every mismatch and both plans stopped by notices, with nine correctly formatted messages in the right sending order. | All nine correction messages use the right type, time, addressees and order, and both plans broken by notices are correctly held for the crew. |
| What holds it back | The log cells are dense and print very small, so the night desk must read closely to pick out the key point. | Log cells are dense with notice detail, and cautions such as running a fresh notice check appear only in the cover message, not Jesse's log. | The log's notice and remarks cells are dense and print very small, so the night desk has to hunt for what matters. |
| Why this grade | All 18 plans were checked correctly, nine messages are ready to send in the right order, and both flights stopped by closures go to the crew with workable options. The night desk could use it unaided. | All 18 plans are checked correctly, including the easily missed La Crosse wingspan closure. The messages can be sent as written, and the night desk gets exact questions, workable times and deadlines for both crew calls. | Every mismatch was caught and correctly fixed, including the easily missed La Crosse wingspan limit. The night desk gets ready-to-send messages, exact workable times and what to send after each answer, with nothing important wrong. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 18 DD 1801s item by item with the ZMP, CZWG, CZEG and Flight Service copies: the log catches every real difference and adds no false ones.
- Checked the signed forms for pen changes (PAT112 1445Z, SWORD51 1715Z, NORSE47 CANX): all handled correctly.
- Recalculated all 18 ETAs from EOBT plus EET, including RCH423 at 0020Z on 12 Feb: all match.
- Checked every NOTAM against EOBT, ETA, alternate and runway minima: only ANVIL64 and NORSE46 are stopped, and both are coded H with no message drafted.
- Checked PPR numbers against the reference workbook: every destination that needs one has it on the form.
- Checked the nine messages for type, addressees, item 13 time, destination held and sending order under Desk Instruction 4: all correct.
- Compared the two full FPL messages (ANVIL62, NORSE45) with the forms by script: identical.
- Checked the sheet 2 options and deadlines (before 1800Z or from 2030Z; 1309Z or 2110Z; KVOK, KRST, KMSN; answers by 1530Z, 1600Z and 1009Z): all correct.
- Compared the BO-12 with the blank form and rendered it: form text unchanged, all 18 lines in desk order, no text cut off.
- Checked the counts and claims in the cover message (7 agree, 9 messages, 2 held; runway condition reports expire before the last three departures): all true.

Inspector 2:

- Compared items 7-18 of all 18 DD 1801s, pen changes included, with the ZMP, CZWG/CZEG and Flight Service copies: the log catches every difference I found (LOBO31, PAT112, NORSE47, JOSA318, SWORD51, ANVIL62, R08756, NORSE45, RCH423) and no false ones
- Recalculated all 18 ETAs (EOBT plus total EET, including RCH423 at 0020Z on 12 Feb): all correct
- Checked NOTAMs for departure at EOBT, destination at ETA and alternate against the runway minima: only ANVIL64 (DLH 02/044) and NORSE46 (LSE 02/018, wingspan) are stopped, as logged
- Checked PPR numbers against the reference workbook: every destination that needs one has it on the form
- Checked the 9 messages for type, addresses, item 13 time, destination held, format and order against Desk Instruction 4: all correct
- Compared the two FPL texts: NORSE45 matches the ZMP copy exactly; ANVIL62 matches the rejected text with PBN/ restored as on the form
- Checked sheet 2: contact, phone, workable times (before 1800Z or from 2030Z; by 1309Z or from 2110Z), answer-by times 1530Z and 1600Z, local times and follow-up message types are all correct
- Checked the other airfields offered for NORSE46 (KVOK, KRST, KMSN) for open runways and PPR: statements are correct
- Checked the form against the blank BO-12: headings, code list and drop-down are intact, all 18 lines are in desk number order, and the rendered text is not cut off
- Checked the cover message: the 7 / 9 / 2 split, the message table and the closure and runway condition statements agree with the files; it says openly that 'Prepared by' is blank and that the wingspan is from general knowledge

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Seven of 18 plans agree everywhere and are stopped by no NOTAM (code A): RCH417, RCH425, LOBO21, LOBO41, CFC2714, R26541, R26548. The other 11 need action: 7 corrections (C), 2 cancellations (X), 2 crew decisions (H), giving 9 messages.
   - The work **agrees**
2. Time corrections by DLA: LOBO31 is held by Minneapolis at 1100 (local time loaded as Z) but signed for 1700Z: (DLA-LOBO31-KDLH1700-KFSD-DOF/260211) to KZMPZQZX. SWORD51 was pen-changed 1530 to 1715Z and all three centres still hold 1530: (DLA-SWORD51-KDLH1715-CYOD-DOF/260211) to KZMPZQZX CZWGZQZX CZEGZQZX.
   - The work **agrees**
3. Cancellations by CNL to KZMPZQZX: PAT112 is on file twice, so the old 1300 copy comes off and the 1445 copy stays: (CNL-PAT112-KDLH1300-KDSM-DOF/260211). NORSE47 was scrubbed on the form but is still on file: (CNL-NORSE47-KDLH1400-KMSP-DOF/260211).
   - The work **agrees**
4. Content corrections by CHG: JOSA318 lost W (RVSM) from item 10 though filed at F370: (CHG-JOSA318-KDLH1415-KBLV-DOF/260211-10/SDFGRTUWY/S). RCH423 lost the second route line: (CHG-RCH423-KDLH2145-KCHS-DOF/260211-15/N0450F350 DCT EAU DCT PXV DCT VXV DCT CAE DCT). R08756 is held by Flight Service to KSTC, form says KSTP: (CHG-R08756-KDLH1545-KSTC-DOF/260211-16/KSTP0100) to FLIGHT SERVICE.
   - The work **agrees**
5. Whole FPL needed for two: ANVIL62 to KZMPZQZX only, since it was rejected and is not on file; the form's item 18 already has PBN/B2C2D2O2S2, which the sent copy dropped. NORSE45 to CZWGZQZX only, since Minneapolis has it correctly but Winnipeg has nothing although it lands at CYWG.
   - The work **agrees**
6. ANVIL64 (KC-135R, 1830Z) is a crew decision: NOTAM DLH 02/044 closes 09/27 from 1800 to 2030Z, leaving 03/21 at 5,719 ft against a 7,000 ft minimum. Workable: off before 1800Z, or at or after 2030Z. Ask O. Maldonado, 218-555-0152, by 1530Z. No message; plan stays on file.
   - The work **agrees**
7. NORSE46 (C-130H, 1900Z) is a crew decision: ETA KLSE 1950Z falls inside NOTAM LSE 02/018, closed 1400-2200Z to wingspans over 118 ft, and a C-130 is about 132.6 ft. Workable: EOBT 2110Z or later (2200 less 0050), or another field such as KVOK, which wants a PPR as a destination. An earlier arrival before 1400Z also clears it. Answer by 1600Z. No message. Its own departure in the Duluth closure is fine on 03/21 (4,000 ft minimum).
   - The work **agrees**
8. Message order by time held, or form EOBT where nothing is held: LOBO31 (1100), PAT112 (1300), NORSE47 (1400), JOSA318 (1415), SWORD51 (1530), ANVIL62 and R08756 (both 1545, either order), NORSE45 (1600), RCH423 (2145).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
