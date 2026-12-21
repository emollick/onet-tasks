# Complete a storage well's rework history

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Petroleum Engineers](../README.md) › everyday assignment for O\*NET task 3586

> **O\*NET task:** Maintain records of drilling and production operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn 23 daily rig reports, a pipe tally, service tickets and pressure data into a finished well history and an updated diagram of the well. |
|:---|:---|
| Employer (invented) | Great Valley Gas & Electric Company, Sacramento, CA |
| To hand over | Completed well history form (Word) and one-page wellbore diagram (PDF) |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Andrea Moore, Gas Storage Engineering, andrea.moore@greatvalleygande.com  
> **Date:** Fri Dec 11, 2026  
> **Re:** Storage wells weekly, notes + your action item
>
> Typing fast, next meeting in 5.
>
> - Dry Slough inventory: fine, no action.
> - Winter readiness: Joan has the list.
> - **DSU 14 rework paperwork: YOURS.** Rig left Oct 23 and the history still isn't filed. It's due at CalGEM by Dec 22. Jason signs next Thursday (17th), so I need it on my desk Wednesday.
>
> What I need for DSU 14:
>
> 1. **The well history**, on our GS-103 form, filled in completely from Ruben's and Vernon's daily reports and the tickets. Word file. Jason signs it, Joan uploads it to WellSTAR, and a copy goes in the well file. Leave signature and dates in the certification block blank, and "prepared by" too, we'll do those at signing.
> 2. **A new wellbore diagram**, as the well sits today. One page, PDF. The 2009 one still shows the old open-ended 3-1/2 and no packer. Same general look is fine. It gets filed with the history.
>
> Things that came up:
>
> - Depths. Rig 9's floor was 17' above ground, our original KB is 12'. Everything in both documents goes in original KB so it matches the well record and the old logs. The wireline depths in the dailies are already on original KB.
> - Nobody added up the tubing string properly. Ruben's depths in the dailies are rounded, so work the landed depths from the tally and the Carquinez ticket.
> - Pressure tests: use the recorder file for the numbers, the dailies only say 2,500 nominal.
> - Michelle wants the casing leak and the squeeze clear on the diagram. She'll be looking for it at the next integrity review.
>
> Everything's in the folder: dailies, tally, two tickets, recorder file, well record, 2009 diagram, blank form.
>
> Thanks, running  
> Andrea

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CCT-60718\_packer\_tool\_ticket.pdf](inputs/CCT-60718_packer_tool_ticket.pdf) · PDF, 4 KB
- [DPC-26-2093\_cement\_ticket.pdf](inputs/DPC-26-2093_cement_ticket.pdf) · PDF, 4 KB
- [DSU-14\_daily\_workover\_reports.pdf](inputs/DSU-14_daily_workover_reports.pdf) · PDF, 53 KB
- [DSU-14\_pressure\_recorder.csv](inputs/DSU-14_pressure_recorder.csv) · CSV table, 7 KB
- [DSU-14\_tubing\_tally.xlsx](inputs/DSU-14_tubing_tally.xlsx) · Excel workbook, 10 KB
- [DSU-14\_well\_record\_rev6.docx](inputs/DSU-14_well_record_rev6.docx) · Word document, 39 KB
- [DSU-14\_wellbore\_diagram\_2009.pdf](inputs/DSU-14_wellbore_diagram_2009.pdf) · PDF, 3 KB
- [GS-103\_well\_history\_form\_blank.docx](inputs/GS-103_well_history_form_blank.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DSU-14\_GS-103\_well\_history.docx](output/DSU-14_GS-103_well_history.docx) · Word document, 45 KB
- [DSU-14\_wellbore\_diagram\_2026.pdf](output/DSU-14_wellbore_diagram_2026.pdf) · PDF, 5 KB

DSU-14\_wellbore\_diagram\_2026.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DSU-14_wellbore_diagram_2026.pdf, page 1" width="300"></a>

DSU-14\_GS-103\_well\_history.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="DSU-14_GS-103_well_history.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Andrea,
>
> The DSU 14 well history (GS-103, 5 pages) and the new one-page wellbore diagram are ready for your desk. "Prepared by", the signature and the dates in the certification block are blank for signing.
>
> **Landed depths, original KB, from the tally and the Carquinez ticket**
>
> | Item | Depth |
> |---|---|
> | Hanger shoulder | 9.50' |
> | Middle of packer elements | 4,788.72' |
> | Bottom of tubing | 4,809.67' |
>
> There are 116 joints in the hole. Joint 47 was laid down, and 118 to 121 went back to the yard. Ruben's rounded depths agree once the 5' rig floor difference comes off.
>
> **Pressure tests, from the recorder file**
>
> | Date | Test | Minutes | Start (psi) | End (psi) | Bleed-off | Result |
> |---|---|---|---|---|---|---|
> | 10/05 | Casing | 10 | 2,512 | 1,986 | 20.9% | Failed, leak |
> | 10/09 | Squeeze | 30 | 2,524 | 2,508 | 0.6% | Good |
> | 10/12 | Casing to 4,800' | 60 | 2,536 | 2,503 | 1.3% | Good, CalGEM witnessed |
> | 10/19 | Annulus | 60 | 2,521 | 2,498 | 0.9% | Good, CalGEM witnessed |
>
> **Leak and squeeze, for Michelle**
> - The leak is at 2,313' to 2,344', boxed in red on the diagram.
> - I calculated the cement split: 48.8 cu ft went outside the casing. The other 37.5 cu ft stayed inside and was drilled out. The displacement volume puts the cement top at the depth where it was tagged.
> - No bond log was run after the squeeze, so the cement height behind the pipe is unknown. Both documents say so.
> - The inspection log also shows 31% wall loss at 3,412', which was not repaired. It is on both documents.
>
> **Please check before Jason signs**
> 1. **Hanger ID:** it isn't in any of the paperwork, so the form says "Not recorded". Fill it in if you have the hanger sheet.
> 2. **Top of cement behind the 9-5/8":** I used 2,614' from the October bond log. The well record says 2,580' from the 1976 survey. Both are shown, and the well record needs updating.
> 3. **CalGEM witness on 10/05 and 10/09:** the dailies don't mention one, so the form says "No CalGEM witness recorded".
> 4. **Swab fluid levels on 10/20:** I took these as rig floor depths and converted them to about 475' and 1,045'.
>
> I added rows to the form, removed unused ones and adjusted a few column widths. I also added short notes under the cementing and pressure test tables.
>
> Files are in output/:
> - DSU-14_GS-103_well_history.docx
> - DSU-14_wellbore_diagram_2026.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The form is completely filled in, depths are converted correctly, pipe lengths add up, and test pressures match the recorder. The diagram shows the leak and repair clearly. Only the signing blanks remain, as requested.
- **Nothing** (counts). Depths are correctly converted, the pipe lengths add up, and test pressures match the recorder. The form is complete with signature spaces left blank, and the diagram shows the leak and repair clearly.
- **Nothing**. The form is complete, depths use the right reference point, the pipe lengths add up, and test pressures match the recorder. The diagram shows the leak and repair clearly. Only the signing blanks remain, as requested.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The history and diagram are complete and match the field records: depths are correctly converted, the tubing adds up, and recorded test pressures are used. The casing leak and its cement repair stand out clearly on the diagram. No real mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every depth is correctly moved to the original reference point, and the tubing string adds up exactly from the tally and tool ticket. | Every rig-floor depth is corrected to the original datum, and the tubing string adds up to the hundredth of a foot from the tally and tool ticket. | Every rig-floor depth is converted to original KB, log depths are left alone, and the tubing string adds up exactly to 4,809.67'. |
| What holds it back | The leak box on the diagram is wordy, and no cover note flags the few judgment calls, such as tests with no recorded witness. | The diagram is plain, with small dense callouts, and the packer and nipples are crowded near the bottom. | The diagram is plain and text-heavy, and no short cover note tells Andrea about judgment calls such as the unrecorded hanger bore. |
| Why this grade | The form is completely filled in, and the depths, pressures and cement volumes I checked match the source records. The one-page diagram shows the leak repair clearly. It could be signed and filed as it stands. | Both documents are ready to sign and file. Depths, tubing lengths, recorded test pressures and cement volumes match the source records, the leak repair stands out on the diagram, and signature blocks are blank as asked. | The form is complete and ready to sign. Depths, tubing lengths, cement volumes and recorded test pressures match the source files. The one-page diagram shows the leak and repair clearly. Most engineers would let a depth or pressure slip through. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Depths, tubing lengths and pressure readings match the source records. The form is complete, with the signing boxes blank as asked. The diagram shows the well as it is now, with the leak and repair clearly marked.
- **Nothing** (counts). The depths, pressure tests, cement volumes and daily events match the source records. The form is complete, with the signing block left blank as asked. The diagram shows the leak repair clearly. It can go for signature.
- **Nothing**. The tubing depths, pressure readings, cement volumes and daily events match the source records, on the right depth reference. The diagram shows the leak repair clearly. The one unrecorded hanger dimension is openly flagged and needn't hold up signing.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The well history and diagram are complete and match the daily reports, pipe tally, tickets and pressure recorder. Depths are correctly converted, the casing leak and its repair are clear, and gaps in the records are flagged. No mistakes were found.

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
| What it does best | Every rig-floor depth is correctly converted, logging depths are left alone, and the tubing string adds up exactly to 4,809.67 feet. | Landed depths, datum conversions, recorder pressures and the squeeze cement split are all worked correctly and agree across form, diagram and message. | Every depth is correctly moved to the original datum, and the tubing string adds up to the hundredth of a foot from tally and tool ticket. |
| What holds it back | The diagram is plain and text-heavy, and the hanger's inside diameter is still left for someone else to find. | The diagram is text-heavy and plain, and the hanger inside diameter is left for Andrea to find. | The diagram is plain and text-heavy, and the hanger bore is left as "Not recorded" for someone else to chase. |
| Why this grade | The form is complete, and its depths, pressures and cement volumes match the source records. The leak repair stands out on the diagram, and open questions are flagged before signing. Most engineers would let a depth or pressure slip through. | The form is complete and the figures I checked against the source records hold up. The leak repair stands out on the diagram, and open questions are flagged before signing. Most engineers would slip on a depth or volume. | Depths, pressures and cement volumes match the source records. The form is complete, the leak and squeeze stand out on the diagram, and open points are flagged before signing. Most engineers would let a depth or rounding slip through. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the string from the tally (116 joints, jts 47 and 118-121 excluded), pups B and C, the hanger and ticket CCT-60718. All tops and bottoms in section 3 match, including mid-element 4,788.72' and end of tubing 4,809.67'.
- Converted every rig-floor depth in the dailies to original KB (minus 5') and left the wireline depths alone. All depths in the history and on the diagram agree.
- Checked start, 30-minute and end pressures and bleed-off for all four tests against the recorder CSV. All match.
- Recalculated the squeeze: 86.3 cu ft slurry, 88' x 0.4257 = 37.5 cu ft inside and 48.8 outside. The 22.8 bbl displacement puts the cement top at 2,263' KB, as tagged.
- Compared the casing, liner, gravel pack, markers and elevations with the well record. All match.
- Compared each daily history entry, BOPE test, log, witness and the flow test with the 23 dailies and both tickets. No wrong facts found; Sundays are covered and costs are left out.
- Inspected the diagram at high resolution. Leader lines, component order, the leak and squeeze callout, the packer and the top of cement are correct and legible, on one page.
- Checked the form: every section is filled, and the certification signature, dates and 'prepared by' are blank as asked. The unknown hanger ID is flagged.
- Checked the claims in the message against the files. They hold.

Inspector 2:

- Re-added the tubing tally: joints 1-116 without joint 47 come to 4,702.76', and joint 117 is 41.03'. Struck-through joints 47 and 118-121 are excluded. 116 joints in hole is correct.
- Rebuilt the string from the 9.50' hanger shoulder through pups C and B and the Carquinez assembly. Every top and bottom matches: packer top 4,785.78', mid-element 4,788.72', end of tubing 4,809.67'.
- Checked every rig-floor depth in the dailies and cement ticket against the form and diagram. The 5' correction is applied throughout, and wireline log depths are correctly left unshifted.
- Read the start, 30-minute and end pressures for all four tests from the recorder file at the shut-in times. All values and bleed-off percentages (20.9, 0.6, 1.3, 0.9) match.
- Recalculated the cement: 86.3 cu ft slurry, with 88' of 8.835" ID casing holding 37.5 cu ft, leaves 48.8 cu ft outside. The 22.8 bbl displacement puts cement top at about 2,268' rig floor, which matches the tag as the message claims.
- Compared the casing, liner, gravel pack, elevations, permit, API number and geologic markers with the well record and dailies. All agree, and the 2,614' and 2,580' tops of cement are both shown with their sources.
- Checked the daily history for 09/28 to 10/23 line by line against the 23 reports. Volumes, pressures, dates, CalGEM witness statements and the flow test agree, and costs and crew matters are left out.
- Checked BOPE tests, logs, wellhead and serial numbers against the dailies, tally and tool ticket. All match.
- Viewed all five form pages and the diagram at high resolution. Everything is legible, components are in the right order, and the leak and squeeze are prominent. The old 3-1/2" string is gone and the packer is shown.
- Checked the request: Word form on GS-103, one-page PDF diagram, and prepared by, signature and dates left blank. All are met, and the message's claims hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Datum: depths in the daily reports and cement ticket are from a rig floor 17.0 ft above ground; original KB is 12.0 ft, so subtract 5 ft. Wireline depths on the 10/03 and 10/17 reports are already original KB and are not shifted.
   - The work **agrees**
2. Tubing: 116 joints run (1-46 and 48-117; joints 47 and 118-121 not run) total 4,743.79 ft. Hanger shoulder at 9.50 + hanger 0.92 + joints + pups C 7.97 and B 6.03 + ticket assembly 41.46 puts the bottom of the re-entry guide at 4,809.67 ft original KB (4,814.67 rig floor, matching the rounded 4,815 in the daily).
   - The work **agrees**
3. Packer, original KB: top 4,785.78, middle of elements 4,788.72, bottom 4,793.14. X nipple top 4,778.23; XN nipple top 4,803.19. End of tubing is about 28 ft above the liner hanger at 4,838.
   - The work **agrees**
4. Casing leak at 2,313-2,344 ft original KB (2,318-2,349 rig floor), consistent with the 62% wall loss logged at 2,331. Top of 9-5/8 in. primary cement is 2,614 ft by the 10/03/2026 bond log, against 2,580 from the 1976 temperature survey, so the leak was above primary cement.
   - The work **agrees**
5. Squeeze 10/07/2026: 75 sx Class G, 15.8 ppg, 1.15 cu ft/sk = 86.3 cu ft; final pressure 1,500 psi. Cement tagged at 2,263 and drilled out to 2,351 original KB: 88 ft x 0.4257 cu ft/ft = about 37.5 cu ft left in casing (later drilled out) and about 48.8 cu ft outside.
   - The work **agrees**
6. Recorded tests: 10/05 casing 2,512 to 1,986 psi in 10 min, 20.9% bleed-off, failed. 10/09 squeeze 2,524 to 2,508 in 30 min, 0.63%, good. 10/12 casing to plug at 4,800 ft: 2,536, 2,512 at 30 min, 2,503 at 60 min, 1.30%, good, CalGEM witnessed. 10/19 annulus to packer: 2,521, 2,505, 2,498, 0.91%, good, CalGEM witnessed.
   - The work **agrees**
7. BOPE tests: 09/30/2026 rams 300/3,000 and annular 300/2,100 psi, witnessed by CalGEM; 10/14/2026 new 5-1/2 in. rams 300/3,000 psi, witness waived.
   - The work **agrees**
8. Work began 09/28/2026; rig released and well turned over to Gas Control 10/23/2026 at 14:00, 60 days before the 12/22 due date. Liner fill tagged at 5,047 and cleaned to 5,081 original KB; nothing left in hole; flow test 14.2 MMscfd at 1,410 psi tubing pressure.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
