# Draw the after-hours prescription pickup sequence diagrams

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21696

> **O\*NET task:** Develop system interaction or sequence diagrams.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Draw the full set of sequence diagrams for an after-hours prescription locker pickup, with a worked example and a two-page note of decisions. |
|:---|:---|
| Employer (invented) | Third Creek Kiosk Company, Knoxville, TN |
| To hand over | 11 x 17 PDF diagram set, editable diagram source, and Word note of up to two pages |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 34) |
| Left for a person after the AI | **85 minutes**, so 95.3% of a person's time is saved (three judges: 40 minutes, 85 minutes, 85 minutes) |
| Mistakes that matter | **8**, and 4 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Helen Harris <hharris@thirdcreekkiosk.com>  
> **To:** Nadia Cook <ncook@thirdcreekkiosk.com>  
> **Date:** Monday, April 20, 2026, 8:12 AM  
> **Subject:** NightShelf sequence diagrams for the April 28 meeting
>
> Dear Nadia,
>
> Please prepare the sequence diagrams for a NightShelf after-hours pickup at Tazewell Pike Drug. The meeting to begin integration is on Tuesday, April 28, and I should like to send the set out on Friday, April 24.
>
> Four people will work from it. Raul Reed will build the kiosk and locker side. Darnell Diaz at ScriptLedger and Fatima Fields at Tillbridge will check the calls made to their systems. Christine Campbell, the pharmacist in charge, must approve the order of events before the pilot goes ahead. Raul should be able to build from the diagrams without telephoning us.
>
> The set should run from the patient entering a pickup code to the sale and receipt being complete. It should cover the normal pickup and the ways a pickup can depart from it, including what each system does next and what the patient sees. Please use the screen numbers from our inventory, and show the length of any wait that has a limit. How many sheets you need, and how you divide the work among them, I leave to you.
>
> Please also include one worked example with real amounts: sample order C from the scope document, on a night when bay 11 does not open and the patient takes the other two bags.
>
> The only diagram we have is the one Alan drew for the November demonstration. Your set will replace it.
>
> Please send me:
>
> 1. The diagrams as one PDF, landscape, 11 x 17 inches. They will be printed for the meeting.
> 2. The editable source for the diagrams, in whatever tool you use.
> 3. A note in Word, no longer than two pages, addressed to the four people above. It should give the decisions you made and the reasons for them, and list anything that one of them must confirm or change before work begins.
>
> The scope document, the two suppliers' guides, the ScriptLedger interface file, the screen inventory, the March test results and the relevant correspondence are in the folder. Please settle what you can from these. Where a choice is open, make it, and say in the note that you have done so.
>
> Yours sincerely,
>
> Helen Harris  
> Principal, Third Creek Kiosk Company  
> Knoxville, Tennessee

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-03-27\_Knight\_bench\_test.eml](inputs/2026-03-27_Knight_bench_test.eml) · email, 1 KB
- [2026-04-10\_Fields\_merchant\_profile.eml](inputs/2026-04-10_Fields_merchant_profile.eml) · email, 2 KB
- [2026-04-14\_Campbell\_release\_and\_payment.eml](inputs/2026-04-14_Campbell_release_and_payment.eml) · email, 2 KB
- [Kiosk\_usability\_timings\_March2026.csv](inputs/Kiosk_usability_timings_March2026.csv) · CSV table, 3 KB
- [LBC24\_bench\_log\_2026-03-23\_to\_25.csv](inputs/LBC24_bench_log_2026-03-23_to_25.csv) · CSV table, 93 KB
- [Ostrander\_LBC-24\_host\_protocol\_v2.3.pdf](inputs/Ostrander_LBC-24_host_protocol_v2.3.pdf) · PDF, 7 KB
- [TCK-PRD-014\_NightShelf\_pilot\_scope\_RevC.docx](inputs/TCK-PRD-014_NightShelf_pilot_scope_RevC.docx) · Word document, 41 KB
- [TCK-UX-031\_screen\_inventory.pdf](inputs/TCK-UX-031_screen_inventory.pdf) · PDF, 13 KB
- [Tillbridge\_terminal\_payments\_guide.pdf](inputs/Tillbridge_terminal_payments_guide.pdf) · PDF, 7 KB
- [nightshelf\_happy\_path\_v0.4.png](inputs/nightshelf_happy_path_v0.4.png) · picture, 105 KB
- [nightshelf\_happy\_path\_v0.4.puml](inputs/nightshelf_happy_path_v0.4.puml) · PUML file, 1 KB
- [scriptledger\_partner\_api\_v3.4.1.json](inputs/scriptledger_partner_api_v3.4.1.json) · JSON data, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NightShelf\_diagram\_source/draw\_sheets.py](output/NightShelf_diagram_source/draw_sheets.py) · Python code, 29 KB
- [NightShelf\_diagram\_source/README.txt](output/NightShelf_diagram_source/README.txt) · text, 1 KB
- [NightShelf\_diagram\_source/sheets/01\_order\_of\_events.puml](output/NightShelf_diagram_source/sheets/01_order_of_events.puml) · PUML file, 3 KB
- [NightShelf\_diagram\_source/sheets/02\_normal\_1\_code\_to\_card.puml](output/NightShelf_diagram_source/sheets/02_normal_1_code_to_card.puml) · PUML file, 3 KB
- [NightShelf\_diagram\_source/sheets/03\_normal\_2\_bays\_to\_receipt.puml](output/NightShelf_diagram_source/sheets/03_normal_2_bays_to_receipt.puml) · PUML file, 3 KB
- [NightShelf\_diagram\_source/sheets/04\_order\_not\_found\_or\_stopped.puml](output/NightShelf_diagram_source/sheets/04_order_not_found_or_stopped.puml) · PUML file, 4 KB
- [NightShelf\_diagram\_source/sheets/05\_counselling.puml](output/NightShelf_diagram_source/sheets/05_counselling.puml) · PUML file, 3 KB
- [NightShelf\_diagram\_source/sheets/06\_card\_problems.puml](output/NightShelf_diagram_source/sheets/06_card_problems.puml) · PUML file, 4 KB
- [NightShelf\_diagram\_source/sheets/07\_bay\_does\_not\_open.puml](output/NightShelf_diagram_source/sheets/07_bay_does_not_open.puml) · PUML file, 4 KB
- [NightShelf\_diagram\_source/sheets/08\_bag\_left\_door\_open.puml](output/NightShelf_diagram_source/sheets/08_bag_left_door_open.puml) · PUML file, 4 KB
- [NightShelf\_diagram\_source/sheets/09\_connection\_and\_power.puml](output/NightShelf_diagram_source/sheets/09_connection_and_power.puml) · PUML file, 4 KB
- [NightShelf\_diagram\_source/sheets/10\_settling.puml](output/NightShelf_diagram_source/sheets/10_settling.puml) · PUML file, 4 KB
- [NightShelf\_diagram\_source/sheets/11\_example\_order\_C\_part\_1.puml](output/NightShelf_diagram_source/sheets/11_example_order_C_part_1.puml) · PUML file, 3 KB
- [NightShelf\_diagram\_source/sheets/12\_example\_order\_C\_part\_2.puml](output/NightShelf_diagram_source/sheets/12_example_order_C_part_2.puml) · PUML file, 3 KB
- [NightShelf\_diagram\_source/sheets/13\_waits\_and\_who\_is\_told.puml](output/NightShelf_diagram_source/sheets/13_waits_and_who_is_told.puml) · PUML file, 4 KB
- [NightShelf\_diagram\_source/sheets/14\_screens.puml](output/NightShelf_diagram_source/sheets/14_screens.puml) · PUML file, 2 KB
- [NightShelf\_diagram\_source/sheets/15\_kiosk\_cloud\_messages.puml](output/NightShelf_diagram_source/sheets/15_kiosk_cloud_messages.puml) · PUML file, 4 KB
- [NightShelf\_diagram\_source/sheets/style.iuml](output/NightShelf_diagram_source/sheets/style.iuml) · IUML file, 1 KB
- [NightShelf\_diagram\_source/svg/01\_order\_of\_events.svg](output/NightShelf_diagram_source/svg/01_order_of_events.svg) · drawing (SVG), 64 KB
- [NightShelf\_diagram\_source/svg/02\_normal\_1\_code\_to\_card.svg](output/NightShelf_diagram_source/svg/02_normal_1_code_to_card.svg) · drawing (SVG), 60 KB
- [NightShelf\_diagram\_source/svg/03\_normal\_2\_bays\_to\_receipt.svg](output/NightShelf_diagram_source/svg/03_normal_2_bays_to_receipt.svg) · drawing (SVG), 57 KB
- [NightShelf\_diagram\_source/svg/04\_order\_not\_found\_or\_stopped.svg](output/NightShelf_diagram_source/svg/04_order_not_found_or_stopped.svg) · drawing (SVG), 81 KB
- [NightShelf\_diagram\_source/svg/05\_counselling.svg](output/NightShelf_diagram_source/svg/05_counselling.svg) · drawing (SVG), 56 KB
- [NightShelf\_diagram\_source/svg/06\_card\_problems.svg](output/NightShelf_diagram_source/svg/06_card_problems.svg) · drawing (SVG), 69 KB
- [NightShelf\_diagram\_source/svg/07\_bay\_does\_not\_open.svg](output/NightShelf_diagram_source/svg/07_bay_does_not_open.svg) · drawing (SVG), 65 KB
- [NightShelf\_diagram\_source/svg/08\_bag\_left\_door\_open.svg](output/NightShelf_diagram_source/svg/08_bag_left_door_open.svg) · drawing (SVG), 64 KB
- [NightShelf\_diagram\_source/svg/09\_connection\_and\_power.svg](output/NightShelf_diagram_source/svg/09_connection_and_power.svg) · drawing (SVG), 74 KB
- [NightShelf\_diagram\_source/svg/10\_settling.svg](output/NightShelf_diagram_source/svg/10_settling.svg) · drawing (SVG), 71 KB
- [NightShelf\_diagram\_source/svg/11\_example\_order\_C\_part\_1.svg](output/NightShelf_diagram_source/svg/11_example_order_C_part_1.svg) · drawing (SVG), 51 KB
- [NightShelf\_diagram\_source/svg/12\_example\_order\_C\_part\_2.svg](output/NightShelf_diagram_source/svg/12_example_order_C_part_2.svg) · drawing (SVG), 59 KB
- [NightShelf\_diagram\_source/svg/13\_waits\_and\_who\_is\_told.svg](output/NightShelf_diagram_source/svg/13_waits_and_who_is_told.svg) · drawing (SVG), 64 KB
- [NightShelf\_diagram\_source/svg/14\_screens.svg](output/NightShelf_diagram_source/svg/14_screens.svg) · drawing (SVG), 48 KB
- [NightShelf\_diagram\_source/svg/15\_kiosk\_cloud\_messages.svg](output/NightShelf_diagram_source/svg/15_kiosk_cloud_messages.svg) · drawing (SVG), 52 KB
- [NightShelf\_note\_to\_reviewers.docx](output/NightShelf_note_to_reviewers.docx) · Word document, 40 KB
- [NightShelf\_sequence\_diagrams.pdf](output/NightShelf_sequence_diagrams.pdf) · PDF, 234 KB

NightShelf\_diagram\_source/svg/01\_order\_of\_events.svg:

<a href="preview/1.webp"><img src="preview/1.webp" alt="NightShelf_diagram_source/svg/01_order_of_events.svg, page 1" width="420"></a>

NightShelf\_diagram\_source/svg/02\_normal\_1\_code\_to\_card.svg:

<a href="preview/2.webp"><img src="preview/2.webp" alt="NightShelf_diagram_source/svg/02_normal_1_code_to_card.svg, page 1" width="420"></a>

NightShelf\_diagram\_source/svg/03\_normal\_2\_bays\_to\_receipt.svg:

<a href="preview/3.webp"><img src="preview/3.webp" alt="NightShelf_diagram_source/svg/03_normal_2_bays_to_receipt.svg, page 1" width="420"></a>

NightShelf\_diagram\_source/svg/04\_order\_not\_found\_or\_stopped.svg:

<a href="preview/4.webp"><img src="preview/4.webp" alt="NightShelf_diagram_source/svg/04_order_not_found_or_stopped.svg, page 1" width="420"></a>

NightShelf\_diagram\_source/svg/05\_counselling.svg:

<a href="preview/5.webp"><img src="preview/5.webp" alt="NightShelf_diagram_source/svg/05_counselling.svg, page 1" width="420"></a>

NightShelf\_diagram\_source/svg/06\_card\_problems.svg:

<a href="preview/6.webp"><img src="preview/6.webp" alt="NightShelf_diagram_source/svg/06_card_problems.svg, page 1" width="420"></a>

Covering note. The graders had it too.

> Dear Helen,
>
> The NightShelf diagrams, their editable source and the note to the four reviewers are ready. The set is 15 sheets, 11 x 17 landscape. Sheet 1 gives the order of events on one page, and Sheets 11 and 12 work through order C.
>
> **Most important for Christine.** She asked for the card to be charged before any door opens. I have drawn it as approved in full before any door opens, then charged after the last door closes, and only for the bags taken. Otherwise every bay that fails would need a refund, which takes 3 to 5 business days. The pilot has no refunds at the kiosk. In the example, \$49.15 is approved, \$45.00 is charged, and the \$4.15 bag stays in bay 11. This is the first question to her in the note.
>
> **For you to decide:**
>
> 1. **Is 10 seconds enough on the "more time" screen (S-19)?** In the March trials it ended 5 of 36 sessions. Those patients had low vision, arthritis, or read slowly. I kept the 10 seconds because you approved rule R-05, but I recommend at least 20, the usual accessibility minimum. It is a quick change to the sheets and to the screen wording.
> 2. **Do you accept one exception to R-05?** After a pharmacist call, the signature screen waits up to 5 minutes for a first touch. Otherwise a patient still on the phone could be timed out.
> 3. **Who builds the NightShelf Cloud side?** None of the four is named for it, and much of the work falls there. I had to name the messages between kiosk and Cloud myself (Sheet 15).
> 4. **Who will send Fatima our webhook address?** She needs it by May 1.
>
> **Please hold Martha's order for stronger latches.** Of the 16 bench "failures", 12 bays had in fact opened; the kiosk gave up too soon. Four truly failed, three of them bay 11 and none in the cold column.
>
> **Before the build,** three screens must be changed and three added. Sheet 14 has sketches with English wording; the Spanish is still to be written.
>
> The source files are in the same format as Alan's diagram, but I drew the PDF with the included script. I could not test the files in PlantUML itself.
>
> The note is dated April 24 and goes out in Nadia's name, so she should read it before it is sent.
>
> Files are in output/:
> - NightShelf_sequence_diagrams.pdf
> - NightShelf_note_to_reviewers.docx
> - NightShelf_diagram_source/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The set is complete, clear and well reasoned, and the worked example adds up. But one step could charge a patient just told there is no charge, and the alert list Christine must approve is incomplete. Both are quick corrections.
  - Correct Sheet 7 so a bag recorded as not opened, but later found missing, is not charged and the pharmacist is alerted; carry this through to the related sheets. (15 minutes)
  - Have the pharmacist alerted, or ask Christine to agree otherwise, when a long pharmacy-system outage leaves a patient at the kiosk without medicine. (12 minutes)
  - Add the two missing alerts, locker controller not answering and no second release arriving, to the Sheet 13 table Christine is asked to approve. (5 minutes)
  - Give orders with nothing to pay their own deadline for recording an unconfirmed bag, since the present one counts from a card approval they never have. (8 minutes)
- **85 minutes** (counts). The set is thorough, clear and nearly ready. But one rule charges a patient just told there is no charge, and the alert list the pharmacist must approve is incomplete. Both should be fixed before four people build from it.
  - Correct Sheet 7 so a bag reported as not opened, but later found gone, is not charged and the pharmacist is alerted; carry this through to Sheets 10 and 13. (25 minutes)
  - Alert the pharmacist when a long pharmacy-system outage leaves a patient without medicine, or ask Christine to accept the exception; update Sheets 4 and 13 and the note. (20 minutes)
  - Add the two missing pharmacist alerts, dead locker controller and lost second opening, to the Sheet 13 list Christine is asked to approve. (10 minutes)
  - Give orders with nothing to pay their own deadline for settling an unconfirmed bag, since the present 22 hours runs from a card approval they never have. (15 minutes)
  - Show on Sheet 10 what happens when the pharmacy system refuses to extend the order lock, or rejects the sale because the lock expired. (15 minutes)
- **85 minutes**. The set is thorough, clear and close to ready. But one drawn rule could charge a patient just told there is no charge, and a few alert and deadline gaps affect what Christine approves and the builders follow.
  - Correct Sheet 7 so a bay reported as not opened but later found empty is treated as unaccounted for: no charge, and the pharmacist is paged. (20 minutes)
  - Decide when a long pharmacy-system outage should page the pharmacist, draw it on Sheet 4, and put the choice to Christine in the note. (20 minutes)
  - Give orders with nothing to pay their own deadline for settling an unconfirmed bag, since the present 22 hours counts from a card approval they never have. (15 minutes)
  - Show on Sheet 10 what happens when the pharmacy system refuses to extend the order lock, or rejects the sale because the lock has expired. (20 minutes)
  - Add the two missing pharmacist alerts to the Sheet 13 table Christine must approve: locker controller not answering, and no second release after a bag is left inside. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Sheet 7 says a bay recorded as 'not opened' that later reads empty counts as taken and is charged. The patient has just been told there is no charge. The bag should be treated as unaccounted for: not charged, and the pharmacist paged. *(reasoning or advice)*
2. If the pharmacy system is down for any length of time, the patient sees 'Out of service' and nobody is paged. The rules require a page when a patient is at the kiosk without medicine, and Christine was not asked about this exception. *(reasoning or advice)*
3. The table of what pages the pharmacist, which Christine is asked to approve, leaves out two pages drawn elsewhere: the locker controller not answering (Sheet 7), and no second release arriving after a bag is left inside (Sheet 8). *(missing)*
4. An unconfirmed bag is settled 22 hours after card approval. About one order in five has nothing to pay and so no approval, which leaves those orders with no deadline for recording the sale or alerting staff. *(missing)*
5. The drawings assume the order lock always renews. ScriptLedger can refuse the renewal, for example during 2 a.m. maintenance, and can then reject the sale because the lock expired. No sheet says what to do in either case. *(missing)*
6. Sheet 7 treats the 'bay number out of range' reply as a dead locker controller, holds every remaining bag and goes out of service. The controller is working; only that bag should be held and the others released. *(fact or figure)*
7. The note never tells the four reviewers that the 10-second 'more time' limit is in doubt, or that it ended 5 of 36 trial sessions. Only Helen is told, so Raul and Christine would take it as settled. *(missing)*
8. The message asks Helen to accept 'one exception' to her 45-second inactivity rule. The drawings switch that rule off on seven screens and let the end screens close without asking, so she is not told the full extent. *(fact or figure)*

Slips that would do no harm:

1. The note says Sheet 13 marks every wait the team chose. Several are missing there, including the payment-start retries, the 60-second repeat checks and the 10-second door checks. They appear only on their own sheets. *(missing)*
2. The source files say the main waits need changing in one place only. Two entries on Sheet 13 are typed by hand, so after a change the sheet contradicts itself. *(does not work)*
3. The instructions for redrawing the PDF leave out a required font that the script looks for only in a Linux folder. On a typical Windows or Mac computer it stops until the script is edited. *(missing)*
4. Diagram blocks reuse the names a, b, c and d across the source files. Exporting the whole folder with PlantUML, the tool behind the old diagram, makes the images overwrite one another. *(does not work)*

The verdict: A clear, thorough set: the order of events, the \$45.00 worked example and the reading of the test log are all correct. Several rarer failures need fixing before the build, notably a possible wrong charge, a missing page to the pharmacist and unhandled lock refusals.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It resolves the hidden conflicts over payment timing, order lock and slow latches, and draws nearly every failure path with screens, waits and alerts. | It resolves the hard conflicts between documents, such as when to lock, charge and record, and explains each choice clearly to the right person. | It resolves the hard conflicts in the source documents, such as approving first and charging last, and draws nearly every departure with screens and time limits. |
| What holds it back | A few rare failure paths are wrong or missing, notably charging for a bag after the patient was told there would be no charge. | A few rare failure paths are wrong or missing, notably charging for a bag the patient was told would be free. | A few rare-case branches are wrong or missing, notably charging for a bag the patient was told was free, and the paging list is incomplete. |
| Why this grade | The set is clear, printable and unusually thorough. Its worked example is correct, and the note asks each reviewer the right questions. The errors sit in rare cases and can be fixed at the review meeting. | The main order of events, worked example and note are right, thorough and ready for the meeting. The errors sit in rare cases and can be fixed in review; most professionals would miss more. | The order of events, worked example and questions for each reviewer are sound and ready for the meeting. The errors sit in rare branches that a review meeting can fix, and most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Bench log recomputed from the CSV: 205 opened on pulse 1, 19 on pulse 2, 9 on pulse 3, 3 lost DOOR\_OPEN events, 4 LATCH\_FAIL (bay 11 three times, bay 17 once, no cold bays). Sheet 7, the note and the message all match.
- March timings recomputed: 12 of 36 sessions over 240 s from the order screen, 2 over 240 s from the card stage, longest 327 s, longest call 611 s, S-19 ended 5 sessions. All match.
- Order C: 35.00 + 10.00 + 4.15 = 49.15 approved, 45.00 charged, 4.15 let go. Cold bay 22 opens last. Clock times, lock expiry, renewal time and the 94 s lock all add up.
- Supplier facts (240 s lock renewed once, 4/8/12 s latch pulses, 120 s txid, 45/105/165 s ajar, 90 s and 20 s card limits, 24 h approval, 50 cent minimum, one capture) checked against the guides. All correct.
- Step cross-references (2.24, 3.9, 3.15, 7.26, 9.6, 12.33 and the Sheet 15 step column) checked against the drawn numbers. All correct.
- PDF is 15 pages at 1224 x 792 pt (11 x 17 landscape). Every page image was viewed and no text is clipped or overlapping. The note is two pages.
- draw\_sheets.py runs and rebuilds the PDF with every sheet reported as fitting.
- The .puml files were rendered in PlantUML 1.2025.4. The 12 diagram files draw without syntax errors, and 2B was viewed and its step numbers match. Sheets 13 to 15 hold no @startuml block, as the README says.
- The shared waits in style.iuml were changed and the set redrawn. Two entries on Sheet 13 did not update.
- Failure branches traced against rules R-01 to R-22 and Christine's email. Gaps found in 7A, 4B and 10D.

Inspector 2:

- Order C recalculated: \$35.00 + \$10.00 + \$4.15 = \$49.15 approved, \$45.00 charged, \$4.15 let go. Cents, sale lines, opening order (07, 11, 22) and clock times (lock off after 94 s) all correct.
- Bench log re-run in code: 240 openings, 16 timer failures, 12 of those had opened (9 on pulse 3, 3 with a lost event), 4 true LATCH\_FAIL (bay 11 three times, bay 17 once), 0 cold. The Sheet 7 table matches, including the cold-bay split.
- Usability timings recalculated: 12 of 36 sessions over 240 s from the order screen, 2 over 240 s from the card stage, maximum 327 s; S-19 ended 5 of 36. The note and message are right.
- ScriptLedger calls compared with the API file: paths, response codes, lock after counselling, 240 s lock, one renewal and one sale are right, but the PUT failure answers and the sale 410 are not drawn.
- Tillbridge calls compared with the guide: manual capture, cents, 50-cent minimum, cancel and void rules, 90 s and 20 s waits, and 24 h approval life are right.
- LBC-24 handling compared with the protocol: pulses, 12 s LATCH\_FAIL, txid reuse, NAK 07, NAK 09 and ajar times are right; NAK 04 is mishandled.
- Step-number cross-references (2.21, 2.24, 3.9, 3.15, 4.33 to 4.35, 7.26, 9.6, 11.9, 12.33 and the Sheet 15 steps) checked on the rendered pages: all correct.
- All waits and pages on Sheets 2 to 10 compared with the summary tables on Sheet 13: several are missing.
- PDF is 15 pages at 17 x 11 in. Every page viewed: no overlaps or unreadable text. The note is 2 pages.
- draw\_sheets.py run: reproduces the issued SVGs exactly and every sheet fits. With the Liberation fonts absent it stops with a TTFError.
- All .puml files run in PlantUML 1.2024.7: no syntax errors, but a batch run leaves only 5 images because block names repeat.
- Changed the wait variables in style.iuml and redrew: two values on Sheet 13 did not follow.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RIGHT ORDER OF EVENTS<br>1. Identify. Patient enters code and date of birth. Kiosk to Cloud, Cloud to ScriptLedger GET /pickups. 404 and 422 give the patient the same message. Third failure: S-06.<br>2. S-07, then counselling. None: skip. Offer and No: the Cloud records declined. Required, or Offer and Yes: handset call, pharmacist records completed in ScriptLedger from her phone, the Cloud reads the order every 5 s or slower. No lock yet. Idle timer paused.<br>3. Signature, S-10.<br>4. Cloud locks the order (240 s). 409 order\_changed leads to S-20.<br>5. If an amount is due, the Cloud creates a payment with capture=manual and a neutral reference. The reader asks for a card for up to 90 s, then processing takes up to 20 s. The result comes by webhook, with GET as the check. If nothing is due, go straight to release.<br>6. Approved. The Cloud renews the lock once, to 240 s from that moment, then sends the first release instruction.<br>7. For each bay, one at a time, cold last: OPEN, ACK, then DOOR\_OPEN or LATCH\_FAIL at 12 s. DOOR\_CLOSED. BAY\_CLEAR or BAY\_OCCUPIED within 2 s. The kiosk saves each result and reports it.<br>8. After the last bay, the Cloud captures once, posts one sale, and sends the receipt. A failed capture or sale is repeated with the same key or client\_ref. It goes to the Morning List and does not page anyone. ScriptLedger is down from 02:00 to 02:20 daily, so a sale may have to wait.
   - The work **differs, and the work is right**: Same order; renews lock at 210 s and uses the inventory's separate S-03 and S-05 screens. Both are sound.
2. WHAT COUNTS FOR EACH BAY<br>Taken (door closed, BAY\_CLEAR): charge, sold. Left behind after one more opening (BAY\_OCCUPIED): do not charge, held. Never opened (LATCH\_FAIL, STATUS closed): do not charge, held, page on-call. Unknown (link lost, or door left open and patient gone): do not capture or void yet, page on-call, settle within 24 hours.<br>If nothing was taken: void the hold, and either post no sale and release the lock, or post a sale with every bag held and amount 0. Either is acceptable.
   - The work **agrees**
3. ORDER C<br>\$35.00 + \$10.00 + \$4.15 = \$49.15 held. Bay 07 taken, bay 11 fails, bay 22 taken. Capture \$10.00 + \$35.00 = \$45.00. Sale: 07 sold, 22 sold, 11 held, amount\_collected 45.00. The other \$4.15 is let go when the capture is made. Page the on-call pharmacist and show S-16, either straight after bay 11 or after bay 22. The counselling mark is offer, so S-08 should appear. One more attempt at bay 11, with a new txid and after STATUS shows it closed, is acceptable.
   - The work **agrees**
4. TIME FIGURES<br>Card try: 90 + 20 = 110 s. Two tries 220 s, which fits 240. Three tries 330 s, which does not. One bay at worst: 12 + 45 + 2 = 59 s. Three bays 177 s, which fits. Three bays and one reopening 236 s, which only just fits. All three reopened 354 s, which does not, so the late sale is needed.<br>March sessions (36): time from S-07 to the last door was over 240 s in 12 sessions and over 480 s in 5. All 10 sessions with a counselling call were over 240 s. From the card step to the last door, only U20 (327 s) and U34 (252 s) were over 240 s, and both had three card tries. These figures support the answer, but a worker need not quote them.
   - The work **agrees**
5. BENCH LOG<br>240 openings. 16 TIMER\_5S rows. 9 of them have DOOR\_OPEN between 8.3 and 9.2 s, 7 of those in the cold bays. 3 have no DOOR\_OPEN, but STATUS at 15 s gives door=OPEN. 4 have LATCH\_FAIL and STATUS closed. Real failures: 4 of 240, or 1.7%. The stronger latches for the cold column are not supported by this log, since only a longer wait is needed. Bags left behind: 10. Doors left open past 45 s: 5.
   - The work **agrees**
6. WEEKEND<br>13:00 Saturday to 08:30 Monday is 43.5 hours. Any pickup before 08:30 on Sunday passes 24 hours before staff return. If the pharmacist never answers, either of these is acceptable when it is stated with a reason: void just before 24 hours and follow up the amount later (this keeps to R-17, and is preferred), or capture when the evidence shows that the door opened.
   - The work **agrees**
7. OTHER ACCEPTABLE CHOICES<br>A fresh lock for each card try, or two tries per lock. Renewal before a third try, if the late sale is drawn for what follows. Any drawing tool and any number of sheets. The reader and the gateway as one lifeline or two. Extra systems such as the text message service may be left out as lifelines if the messages are shown. Capture before sale is the natural order, but both may be sent together. A worker may charge for a bag when the door was left open and the pharmacist confirms that it was taken.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Charge timing. Christine Campbell asks for the card to be charged before any door opens (her email, point 1), while R-17 says nobody pays for a bag not received. The Tillbridge guide (section 5) allows one capture, for the held amount or less. A professional holds the full amount first, captures once after the last bay for the bags taken, and explains this to her.
- Counselling and the lock. The old diagram locks the order at lookup. The ScriptLedger file says a locked order refuses counselling entries from the mobile app, which is how Christine records them (her email, point 3). A required order would never get past counselling. The lock has to come after counselling. In the March timings ScriptLedger was simulated, so the fault did not show (Martha Knight's email).
- Lock time against card tries and bays. The lock is 240 s with one renewal, a card try is up to 110 s, R-11 allows three tries, and each bay can take 59 s. They do not all fit. Something gives: a fresh lock for each try or fewer tries, renewal after approval, and the late sale as the way out.
- Doors that open late. The kiosk gives up at 5 s, but the controller pulses at 0, 4 and 8 s and reports failure at 12 s. Martha's email reports 16 failures. The log shows that 12 of those doors opened. The old rule would have refunded patients who had their medicine. Wait for LATCH\_FAIL or 12 s and then ask for STATUS.
- Silence after a release instruction. The router drops out for up to 11 minutes (scope, section 2). If the link is lost after the release instruction, the Cloud cannot know whether the bay opened, so it must not void or capture. This is expert knowledge and is not stated in any file.
- Weekend gap. A hold lasts 24 hours (Fatima Fields's email), but the pharmacy is closed from 13:00 Saturday to 08:30 Monday (scope, section 3). The Morning List is too late for a pickup that has not been settled. Page the on-call pharmacist (R-21, R-22).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | The card is approved before any bay opens, and money is taken only after bags are taken. | The payment is created with capture=manual for the full amount due. Approval (authorized) comes before the first OPEN. Capture is drawn after the bay outcomes are known. The note tells Christine Campbell that this is not the charge-first order she asked for in point 1 of her 14 April email, and why it still protects the pharmacy (the money is held before any door opens). |
| c2 | 9 | The order C example shows the right bay order, amounts and sale lines, with one capture and one sale. | Hold of \$49.15. Bays opened in the order 07, 11, 22 (cold bag last; 11 then 07 is also acceptable). Bay 11 fails and bay 22 is still opened. One capture of \$45.00 after the last bay. One sale with amount\_collected 45.00, bags 07 and 22 sold, bag 11 held. \$4.15 is never charged and needs no refund. Text receipt says \$45.00. |
| c3 | 10 | The ScriptLedger lock is taken after counselling and signature, directly before the card step. | Lock is drawn after counselling is finished and the patient has signed, just before payment (or before release when nothing is due). While the patient is on the call there is no lock, and the Cloud reads the order every 5 seconds or slower until it shows completed. Diagram or note gives the reason: a locked order refuses the pharmacist's own counselling entry (423), so locking at lookup, as in the old diagram, would leave the patient stuck. A 409 order\_changed at the lock leads to S-20. |
| c4 | 8 | The set shows how three card tries and up to three bays fit the 240-second lock. | Recognizes that one card try can take about 110 s (90 + 20), so three (330 s) do not fit in 240 s, and settles it: a fresh lock for each try, or a limit of two tries per lock, or an equivalent. The single renewal is used after approval and before the first bay opens. If the lock still runs out, the sale is sent with release\_ref as a late sale. |
| c5 | 9 | An unknown or late card result is checked with Tillbridge before anything else is done. | All of these are drawn. (a) When no result arrives, the Cloud reads the payment status (GET) and does not start another payment until the first one is final. (b) Cancel answered 409 card\_presented: wait for the real result, and void it if approved. (c) An approval that arrives after the session has ended is voided. (d) A repeated create uses the same Idempotency-Key, and a new try uses a new one. |
| c6 | 8 | A bay is called failed only after at least 12 seconds and a check of the door state. | The kiosk waits for LATCH\_FAIL, or at least 12 s, and sends STATUS? before deciding when neither DOOR\_OPEN nor LATCH\_FAIL has arrived. ACK is not treated as open. The note corrects the bench result: of 16 marked failed, 12 doors had opened (9 opened at 8 to 9 s, 3 lost their event) and 4 really failed, 1.7% and not 6.7%. |
| c7 | 10 | A lost link is handled differently before and after the release instruction is sent. | Before any release instruction: no bay opens, the hold is voided and the lock released. After one has been sent: the Cloud does not void or capture on silence, because the bay may have opened. The kiosk writes the opening and its result to its own drive, writing the intent before it sends OPEN, reads the door state with STATUS? after a restart, and resends its record when the link returns. The Cloud ignores repeats. |
| c8 | 6 | An unsettled pickup is settled before the 24-hour card hold runs out, not left for Monday. | States that a hold lasts 24 hours, while a pickup after closing at 13:00 on Saturday may wait until 08:30 on Monday (up to 43.5 hours). So the on-call pharmacist is paged the same night and settles each bay from the console, with a stated deadline inside 24 hours and a stated action if nobody answers. |
| c9 | 6 | Taking the bag is judged by the bay sensor, with the bag-left and door-left-open cases drawn. | Taken means the door closed and BAY\_CLEAR arrived, not merely that the door opened. BAY\_OCCUPIED: the patient is told, one more opening is offered with a new txid, and if the bag is left again it is held and not charged. Door still open at 45 s (DOOR\_AJAR): S-15 is shown, no other bay can open (NAK 07), and if the patient has gone the on-call pharmacist is paged and the bay stays unsettled. |
| c10 | 5 | Health details stay out of messages that do not need them, and failed sign-in gives one answer. | Nothing sent to Tillbridge, the locker controller or by text message carries a drug name or Rx number. The old diagram's description field is changed to a neutral reference. A wrong code and a wrong date of birth give the patient the same message, so S-03 and S-05 are merged or reworded, with the reason given. |
| c11 | 5 | The 45-second idle timer is paused where the patient is busy elsewhere, and S-19 allows enough time. | The idle timer is stopped or replaced during the handset call, the card reader step and the open-bay step. The note says 10 seconds on S-19 is too short, proposes at least 20 seconds (the WCAG 2.2.1 figure), and may cite the March sessions, where S-19 ended 5 of the 10 sessions in which it appeared. |
| c12 | 4 | Screens that are wrong or missing for the new flow are named. | Says S-12 is wrong because the card has not been charged at that point, and S-17 is wrong when a bag is missing. Names at least two missing screens, such as checking your payment, bag still in the bay, part of the order collected, or connection lost. |
| c13 | 6 | The diagrams use standard UML sequence notation correctly, and calls run only between connected systems. | Choices, options and repeats sit in labelled alt, opt, loop or break frames with a condition on each branch. Synchronous calls, replies and one-way events (webhooks, door events) have different arrows. The card result is drawn as a later event, not as the reply to create. The kiosk never calls ScriptLedger or Tillbridge, and the Cloud never calls the locker controller. No more than two slips in the whole set. |
| c14 | 5 | Printed at 11 x 17, every sheet can be read and followed by someone new to the project. | No text is cut off, overlapping, or smaller than about 7 point. Each sheet has a number, a title and one clear subject. A first sheet or overview shows how the sheets connect, and branches name the sheet they lead to. System names are the same on every sheet. It looks fit to hand to outside companies. |

Fatal mistakes:

- The card is charged (captured) before the bays open, with a refund if a bay fails. This keeps the fault of the old diagram and breaks rule R-17.
- A bay opens for an order with an amount due before the card has been approved.
- What is handed over is not a set of sequence diagrams, or the PDF does not open or cannot be read.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
