# Judge whether battery-free temperature tags are useful

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › demanding assignment for O\*NET task 16364

> **O\*NET task:** Determine usefulness of new radio frequency identification device (RFID) technologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from trial and trip data whether a new battery-free RFID temperature tag is useful to a small reusable-cooler company, and advise on the vendor's quote. |
|:---|:---|
| Employer (invented) | Ash Creek Thermal Returnables LLC, Bridgeport, CT |
| To hand over | Word memo of up to three pages, Excel workbook of workings, and a one-page Word reply to the vendor |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 27) |
| Left for a person after the AI | **35 minutes**, so 97.8% of a person's time is saved (three judges: 35 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket ACT-1187** | Ash Creek Thermal Returnables, Bridgeport  
> **Opened:** Tue July 14, 2026, 8:20 AM  
> **From:** Carmen Porter, operations  
> **Assigned to:** RFID  
> **For:** Bernice Chavez, owner  
> **Due:** Fri July 17, end of day
>
> **Subject: Kelvane temperature tags, are they any use to us?**
>
> Hey,
>
> You've probably seen the emails going round. Kelvane want us to put their new battery-free temperature tags (the T3) in all the totes and drop the loggers. Bernice likes the sound of it, Pedro likes it, the drivers like it. Nobody has actually sat down with the trial reads and our own Q2 trips and worked out what these things would do for us. That's you, please.
>
> What Bernice needs to know is whether this tag is useful to us, where it is and where it isn't, and what we should do about the quote before it runs out on the 31st. She'd like real numbers from our own trips behind it. If you don't think something will work, say why in words she can follow. She knows totes and customers, not radio.
>
> Three things please:
>
> 1. **A memo to Bernice**, Word, three pages tops. Start with the answer. She'll read it Friday night and decide over the weekend, so it needs to stand on its own.
> 2. **A workbook**, Excel, with your workings. The trial results, what the tags would have done on the Q2 trips, and the money. Jacqueline will go through it, so she has to be able to follow a number in the memo back to where it came from. No need to paste in the raw logger and reader files.
> 3. **A reply to Kelvane** that Bernice can send Monday under her own name, Word, one page or less. Keep it friendly. They've been decent to deal with and we may want something from them one day.
>
> Everything's in the folder: their quote and datasheet, Tunde's trial notes with the manifest and the reader export, the gel pack test he did for me on the bench, the Q2 trip register, the logger files, the fleet list, Jacqueline's cost sheet, our customer temperature schedule, and the email thread.
>
> I'm out at the Milford depot most of the week with no laptop, so go with your best judgment and just write down anything you had to assume.
>
> Thanks!  
> Carmen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Kelvane\_T3\_datasheet\_rev2.1.pdf](inputs/Kelvane_T3_datasheet_rev2.1.pdf) · PDF, 5 KB
- [Kelvane\_proposal\_KQ-2231.pdf](inputs/Kelvane_proposal_KQ-2231.pdf) · PDF, 5 KB
- [RE\_Kelvane\_tags.eml](inputs/RE_Kelvane_tags.eml) · email, 2 KB
- [Service\_Agreement\_Schedule\_C.pdf](inputs/Service_Agreement_Schedule_C.pdf) · PDF, 3 KB
- [T3\_trial\_notes\_June2026.docx](inputs/T3_trial_notes_June2026.docx) · Word document, 37 KB
- [bench\_panel\_readings.csv](inputs/bench_panel_readings.csv) · CSV table, 12 KB
- [door2\_reader\_export.csv](inputs/door2_reader_export.csv) · CSV table, 605 KB
- [fleet\_register.xlsx](inputs/fleet_register.xlsx) · Excel workbook, 29 KB
- [logger\_export\_2026Q2.json](inputs/logger_export_2026Q2.json) · JSON data, 1.3 MB
- [logger\_programme\_costs.xlsx](inputs/logger_programme_costs.xlsx) · Excel workbook, 6 KB
- [portal\_trial\_manifest.xlsx](inputs/portal_trial_manifest.xlsx) · Excel workbook, 20 KB
- [trip\_register\_2026Q2.xlsx](inputs/trip_register_2026Q2.xlsx) · Excel workbook, 76 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Kelvane\_T3\_workings.xlsx](output/Kelvane_T3_workings.xlsx) · Excel workbook, 301 KB
- [Memo\_Kelvane\_T3\_tags.docx](output/Memo_Kelvane_T3_tags.docx) · Word document, 139 KB
- [Reply\_to\_Kelvane\_KQ-2231.docx](output/Reply_to_Kelvane_KQ-2231.docx) · Word document, 37 KB

Memo\_Kelvane\_T3\_tags.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Kelvane_T3_tags.docx, page 1" width="300"></a>

Reply\_to\_Kelvane\_KQ-2231.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Reply_to_Kelvane_KQ-2231.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Carmen,
>
> The memo to Bernice (three pages), the workbook and the one-page Kelvane letter are done.
>
> **Don't buy the quote, and keep the loggers.** A tag in the tote can only be read at Door 2, going out and coming back empty. I ran all 1,043 Q2 trips that have a logger file. Tags would not have prevented any of the 43 temperature credits. Kelvane's "43 of 43" is the empty tote coming home warm, which happens on every trip. Our customer agreements also promise a temperature record for each shipment, which two door readings can't give.
>
> **The tag could help at the pack bench, on a gel pack.** 19 shipments went too cold in Q2, costing \$14,360 of the \$24,255 in credits. On every one, the gel packs had been out of the freezer 30 minutes or less. On the 1,006 trips with a longer recorded time, none went cold.
>
> **What I'm recommending to Bernice:**
> - **Now:** a free 45-minute rule at the bench, starting Monday.
> - **Next:** a six-week trial of tagged gel packs on Kelvane's loan kit, kept in the building. Buying the kit afterward would be about \$2,705.
>
> **Please check before Monday:**
> 1. Is 45 minutes your normal bench minimum? I took it from the trip register, because I found nothing written down.
> 2. Are the loan reader, the desk antenna and Tunde's 24 tagged gel packs still on site? The trial and the letter both assume so.
> 3. Who should the letter go to? The quote names no person, so it's addressed to their Applications Engineering team.
>
> **Also worth knowing:**
> - **Door power:** Kelvane's trial setting on Door 2 works out to more than twice the US power limit. Please don't run their door kit at that setting again. The letter mentions it gently.
> - **V totes:** nobody tested a tag in one. I expect the vacuum panels to block it, but that is my judgment, not a result.
> - **Warm shipments:** the other 27 bad trips went too warm, and nothing here fixes those. All were on trips over 22 hours, mostly in E totes, so that's where I'd look next.
>
> For Jacqueline, the first sheet of the workbook traces the memo's numbers back to their source, and my assumptions are on the last sheet.
>
> Files are in output/:
> - Memo_Kelvane_T3_tags.docx
> - Kelvane_T3_workings.xlsx
> - Reply_to_Kelvane_KQ-2231.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The main advice is sound and well supported: refuse the quote, keep the loggers, fix the packing bench. But the owner acts on this memo alone, and it underplays a contract risk, misdescribes one sum and sets a shaky buying test.
  - Tell the owner in the memo that the 45-minute rule might count as a change needing 60 days' customer notice, and what to confirm before starting it Monday. (10 minutes)
  - Correct the memo's \$2,700 savings sentence: it counts only three of the seven cold totes; all seven give about \$5,770, which is above Kelvane's yearly fee. (10 minutes)
  - Fix the gel pack trial instructions: re-tag thawed, dry packs, and set a buying test that small tag errors cannot trigger by themselves. (15 minutes)
- **35 minutes** (counts). The main advice, to refuse the quote and keep the loggers, is sound and well evidenced, and the letter can go. The memo needs a few sentences corrected because the owner will act on them Monday.
  - Tell the owner in the memo that customer agreements require 60 days' notice of gel pack conditioning changes, and that the 45-minute rule might count, before she starts it Monday. (10 minutes)
  - Correct the \$2,700 savings sentence: it covers only three of the seven cold totes. All seven give about \$5,770, which is above Kelvane's yearly fee. (10 minutes)
  - Change the trial's buying test so a cold tag reading must be confirmed with a probe or a wider margin, since normal tag error could trigger the \$2,705 purchase. (10 minutes)
  - Say in the memo that the trial gel packs must be re-tagged when thawed and dry, with the tag type confirmed, because the existing tags went onto frozen packs. (5 minutes)
- **35 minutes**. The main advice, to refuse the quote, keep the loggers and fix the packing bench, is sound and well evidenced. The letter can go. The memo needs a few sentences corrected because the owner decides from it alone.
  - Tell the owner in the memo that customer agreements require 60 days' notice for conditioning changes, so the Monday gel pack rule needs Carmen's confirmation that it is existing practice. (10 minutes)
  - Correct the trial plan in the memo: put tags on thawed, dry packs first, and confirm any too-cold reading with a thermometer before it counts towards buying the kit. (15 minutes)
  - Reword the \$2,700 savings sentence, which says seven totes but counts only three, and explain why the higher figure for all seven still does not justify the quote. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo tells the owner to start the 45-minute gel pack rule Monday with no customer notice. The customer agreements require 60 days' notice for changes to conditioning, which this may be. Only the workbook admits that risk. *(missing)*
2. The memo says counting all seven already-cold totes as saved is worth about \$2,700 a year, below Kelvane's \$4,680 fee. That sum silently leaves out four of the seven. All seven give about \$5,770, which is above the fee. *(fact or figure)*
3. The memo bases the six-week trial on 24 gel packs already tagged. The workbook says those tags were stuck on frozen packs against the maker's instructions, and their accuracy type is unknown. The memo should say to re-tag thawed, dry packs. *(missing)*
4. The trial says to buy the \$2,705 kit if tags find packs below -3.5 °C after 45 minutes. That is only 0.2 °C colder than a normal pack in the test, while the better tag can be 1 °C out. False alarms could trigger the purchase. *(reasoning or advice)*

Slips that would do no harm:

1. The memo and workbook say the first sheet traces every number in the memo. A few are missing, such as Kelvane's 1.6-month payback and the 60 days' notice, and the chart row is blank. They can be found on other sheets. *(wording)*
2. The chart marks where a tag 'could have been read' on a trip that used a vacuum-panel tote. The memo later says it expects no reading at all from that type with the lid on. *(reasoning or advice)*

The verdict: The main advice is sound and well proven from the company's own trips: refuse the quote, keep the loggers, and let gel packs warm longer. But the memo leaves out a customer-notice risk, misdescribes one savings figure, and sets up the follow-on trial loosely.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It tests Kelvane's claims against all 1,043 logged trips, explains plainly why door readings fail, and finds the one useful place: the gel pack bench. | It shows from the company's own trips that tote tags would have prevented none of 43 credits, and finds the real cause at the bench. | It shows from the company's own trips that tote tags would have prevented no credits, then finds the tag's real use on gel packs. |
| What holds it back | The bench advice is looser than the rest: customer notice risk is underplayed, and the trial relies on wrongly applied tags and a too-tight buying trigger. | It starts the 45-minute rule Monday and sets up the gel pack trial without plainly warning about customer notice, badly applied tags or false alarms. | It tells the owner to start the 45-minute rule Monday without plainly warning that customers may be owed 60 days' notice. |
| Why this grade | The owner gets a clear, correct decision backed by her own trips, a traceable workbook and a letter ready to send. The flaws affect a side calculation and details of a free trial, not the main answer. | The main answer is right, proven from real trips and easy for the owner to act on. It catches the illegal power setting and the misleading "43 of 43". The flaws sit in the follow-on trial and one side calculation. | The main decision is right, well proven and easy for the owner to follow, with a usable letter and traceable workbook. The notice risk, one understated sum and loose trial details need fixing but don't change the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 1,052 Q2 trips from the register and logger JSON: 1,043 matched files, 46 bad trips (19 cold, 27 warm), 43 TEMP credits, \$24,255 split \$14,360 / \$9,895. All match the memo and workbook.
- Recomputed every spell length, freezer-to-lid time, trip duration and credit against the 'Q2 trips' sheet row by row: no differences. Door 2 and delivery temperatures differ only because the sheet uses the last reading and I interpolated.
- Door 2 view: 7 of 46 already cold on the way out (40 to 87 min), 39 normal, all 1,043 warm on return, 12 still out of range at delivery. All correct.
- Freezer-time table: 24 trips at 30 min or less with 19 cold; 1,006 over 30 min with none cold; 13 unrecorded; 53 under 45 min, 14.2 min average wait. All correct.
- Rebuilt 600 tote passes from the raw reader export: 237/240 dry, 88/120 heard, 29/120 usable and 119/120 ID tag at 27.5 dBm loaded, tag 1.14 °C colder than product. All match.
- Radiated power: 31.5 + 9 - 0.8 = 39.7 dBm (9.3 W) against the 36 dBm limit. Our own reader is at 35.2 dBm. Correct.
- Bench test: 161 of 168 read, all power codes valid, coldest pack at 45 min -3.3 °C. Correct.
- Money: quote total, Kelvane's savings, \$14,767 logger programme, \$2,705 desk kit and roll, about four credits to pay back. All correct. The \$2,700 'generous case' rests on an assumption the memo does not state.
- Fleet: 390 of 640 active totes are V series (61%). Correct.
- Warm trips: all 27 over 22 hours, 20 in E totes. Correct.
- Compared Schedule C with the memo's statements on limits, records and notice: the notice clause is only partly reported.
- Compared the 'Start here' list with the memo's numbers: most are traced, some are missing.
- Looked at the page images of the memo (3 pages) and letter (1 page): within the length limits, readable, and the chart matches trip T26-03675.

Inspector 2:

- Rebuilt all 1,052 Q2 trips from the register and logger JSON (UTC moved to local time): 1,043 with files, 46 bad trips (19 cold, 27 warm), 43 TEMP credits totalling \$24,255, split \$14,360 cold and \$9,895 warm. All match.
- Door 2 and delivery temperatures: 7 already cold going out (40 to 87 min), 12 still warm at delivery, all 1,043 warm on return. All match.
- Gel pack time against cold trips: 24 trips at 30 min or less with 19 cold, 1,006 longer with none cold, 13 not recorded, 53 under 45 min, average wait 14.2 min. All match.
- Re-matched the door reader export to the 100 passes: 237/240 for Kelvane's runs. Loaded at 27.5 dBm: 88/120 heard, 29/120 usable, 119/120 for the ID label. Tag reads about 1.1 °C cold. All match.
- Radiated power: 31.5 + 9 - 0.8 = 39.7 dBm, or 9.3 W, against a 36 dBm limit. Correct.
- Bench test: 161 of 168 read, all with valid power codes, coldest probe at 45 min -3.3 °C. All match.
- Quote total, savings claim, logger programme \$14,767, payback and desk kit \$2,705 recalculated. All correct.
- The 'generous case' of about \$2,700 a year: the arithmetic follows the workbook, but it covers only 3 of the 7 totes the memo describes.
- Compared the 45-minute rule and the trial plan with Schedule C.7, the datasheet and the workbook's own assumptions. Found gaps.
- Simulated the trial's buy trigger using Tunde's own bench readings. It fires almost every time even when packs behave normally.
- Checked the page images: memo is 3 pages, letter is 1 page, the chart matches the logger file for T26-03675, nothing is cut off or overlapping. No error cells in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. OVERALL ANSWER. Do not sign KQ-2231. Keep the loggers and the current outside ID tags. The T3 is not useful at the dock door or inside totes. It does read well on an open bench, but the job it could do there (catching gel packs that are too cold) is done just as well by a minimum time out of the freezer, using times already recorded. Start that rule now. A small, capped bench trial is an acceptable extra.
   - The work **agrees**
2. FLEET. 640 active totes: 250 E series (foam only), 390 V series (vacuum panels), 61% V. Q2 trips: 1,052, of which 362 E and 690 V (66%).
   - The work **agrees**
3. Q2 EXCURSIONS. Match each trip to a logger session by serial number and start time (12 to 55 minutes before pack close after taking 4 hours off UTC). 9 trips have no session, leaving 1,043. Count only readings from pack close to delivery. An excursion is more than 30 consecutive minutes below 2.0 or above 8.0 °C. Result: 46 excursions. Every one is at least 7 readings long, and 21 other trips have a single stray reading that does not count, so the result does not depend on how the 30 minutes is applied. Cold 19 (6 E, 13 V). Warm 27 (20 E, 7 V). TEMP credits were paid on 43 of the 46 and total \$24,255: cold \$14,360 on 19 trips (average \$756), warm \$9,895 on 24 trips (average \$412). Three warm trips had no credit.
   - The work **agrees**
4. REPLAY, ASSUMING PERFECT READS. Out of range at Door 2 out: 7 of 46, all cold (3 E, 4 V), credits \$5,970 (\$2,830 E, \$3,140 V). Out of range at delivery: 12 of 46, all warm, none of them among the 7. Never out of range at either point: 27. The 12 had gone warm 4 hours or more before delivery, so a sled reports the loss and does not prevent it. Out of range at Door 2 in: 46 of 46, but also all 1,043 trips. No good trip was out of range at Door 2 out or delivery.
   - The work **agrees**
5. TRIAL TABLE (tote passes; 'T3 valid' means at least one temperature with on-chip RSSI code 10 to 20).<br>31.5 dBm dry: 240 passes, T3 ID 237 (98.8%), any temperature 231, T3 valid 208 (87%), old ID tag 240.<br>31.5 dBm packed: 60 passes, ID 50 (83%), any 40, valid 29 (48%), old tag 60.<br>29.5 dBm dry: 60 passes, ID 59, any 56, valid 45 (75%), old tag 60.<br>29.5 dBm packed: 60 passes, ID 48 (80%), any 40, valid 21 (35%), old tag 60.<br>27.5 dBm dry: 60 passes, ID 55 (92%), any 46, valid 35 (58%), old tag 60.<br>27.5 dBm packed: 120 passes, ID 88 (73%), any 61 (51%), valid 29 (24%, 95% range about 17% to 33%), old tag 119 (99%).<br>Counts may differ by 1 or 2 with different handling of pass start and end times.
   - The work **agrees**
6. POWER. FCC 15.247 allows 30 dBm conducted with an antenna up to 6 dBi, reduced dB for dB above that, so 36 dBm EIRP. Trial: 31.5 - 0.8 + 9 = 39.7 dBm. 29.5 dBm gives 37.7, also over. 27.5 dBm gives 35.7, legal. Maximum reader setting 36 - 9 + 0.8 = 27.8 dBm. The company's own setup (30.0 dBm, 6 dBi, same cable) gives 35.2 and is legal.
   - The work **agrees**
7. ACCURACY. Average of tag minus probe, valid codes only: dry about -0.05 °C at around 22 °C; packed about -1.1 °C at around 5 °C. The trial tags are 2P (±0.5 °C); the quote is 1P (±1.5 °C). 2P is \$6.10 against \$3.40.
   - The work **agrees**
8. COLD EXCURSIONS. Minutes from panels\_out to pack\_close for the 19: 10, 13, 13, 15, 16, 16, 19, 19, 20, 21, 21, 21, 23, 24, 28, 29, 30, 30, 30. Trips under 30 minutes: 21, of which 16 went cold. Under 35: 29, all 19 cold ones included. Under 40: 45, 19. Under 45: 53, 19. The shortest time on any warm trip is 45. 13 trips have no panels\_out time, none of them cold. Bench test average pack temperature by thermocouple: 0 min -20.6, 15 min -9.3, 30 min -4.3, 45 min -2.0, 60 min -1.0, 75 min -0.6, 90 min -0.3 °C. Tag readings returned 161 of 168 (96%), within about 0.4 °C typically. Bringing all 53 short trips up to 45 minutes would have taken 754 minutes of waiting over 63 working days. Cold credits are about \$57,000 a year if Q2 is typical. A careful worker says this is a pattern in past data to confirm with loggers over the next few weeks, and may warn against leaving packs out too long, which uses up cooling. Freezing is also usually worse for vaccines, insulin and biologics than a short warm spell.
   - The work **agrees**
9. MONEY. Quote year one \$14,674 (tags \$2,244, portal \$4,850, cloud \$4,680, installation \$2,900), then \$4,680 a year. Sleds add \$9,400. Claimed savings \$111,387. With loggers kept, \$14,367 of that goes at once. Best case for credits (every tag reads, V included) is \$5,970 x 4 = \$23,880 a year. Realistic: \$2,830 x 4 x 24% = about \$2,700 a year, less than the subscription, and the same trips are prevented by the freezer rule anyway. Bench use: 3,480 packs x \$3.40 = \$11,832, or x \$6.10 = \$21,228, plus \$1,180. A tag costs about as much as, or more than, the \$4.10 gel pack it sits on.
   - The work **agrees**
10. ALSO WORTH NOTING (no points lost if absent). Schedule C.7 needs 60 days' notice to customers for a monitoring change, so the August 17 installation could not be followed by dropping loggers before mid-September. 20 of 27 warm excursions were in E totes, 10 of them on the 35 E trips lasting over 26 hours, so long runs belong in V totes. For customers wanting 'more live' temperature, the suitable technology is a logger that transmits (cellular or Bluetooth), or a battery-assisted RFID logger.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Snapshot, not history. The datasheet says 'temperature conversion performed on interrogation' and 'no battery' but does not spell out the result. A professional knows a passive tag stores nothing between reads, and proves the cost of that by replaying the logger files at the times in the trip register. Files: datasheet, logger export, trip register, Schedule C, plus expert knowledge.
- The 43 of 43 claim. It is literally true, because every tote comes back through Door 2 empty and warm. The check is to run the same test on good trips, which all fail it too. Files: proposal, logger export, trip register, Schedule C.2.
- Illegal trial power. The trial notes give a 9 dBi antenna and 0.8 dB of cable, and the manifest gives 31.5 dBm. No file mentions the FCC limit. The vendor is British and quotes range at 2 W ERP, a European measure. A professional derates to the 27.5 dBm passes. Files: trial notes, manifest, plus expert knowledge.
- The headline read rate mixes three kinds of flattery: identity instead of temperature, empty instead of packed, high power instead of legal power. The realistic cell of the table is 24%. Files: reader export, manifest, datasheet code table.
- V-series totes. Nobody says the trial used only E totes; it shows only when tote numbers are matched to the fleet list. The fleet list says 'VIP, 6-sided incl. lid', and a professional knows vacuum panel film is metallized and blocks UHF. Files: manifest, fleet register, plus expert knowledge.
- The better answer lies elsewhere. Splitting excursions into cold and warm, then joining the cold ones to the freezer times, shows a packing problem that a clock fixes for nothing. The tag's only workable use (gel packs at the bench) has to be judged against that. Files: logger export, trip register, bench readings, cost sheet.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Memo says keep the loggers and decline the quote, because the tag records nothing between reads. | States plainly: do not sign KQ-2231 as quoted, and keep the loggers. Gives the decisive reason: a passive tag has no power or memory of temperature between reads, so it gives one reading at the moment a reader powers it and cannot produce the shipment temperature record customers are owed (Schedule C.4). Credit for adding that CDC vaccine guidance expects a calibrated digital data logger recording at least every 30 minutes, but this is not required. |
| c2 | 8 | Finds 46 excursions in 1,043 trips with logger data, split 19 too cold and 27 too warm. | 46 excursions (accept 45 to 47) out of 1,043 usable trips (1,052 in the register, 9 with no logger file), AND split into 19 too cold and 27 too warm (accept plus or minus 1). Needs UTC logger times converted to local (4 hours) and only pack close to delivery counted. |
| c3 | 10 | Replays Q2 at read points: 7 of 46 visible leaving Door 2, 12 at delivery, 27 never. | Shows that even if every tag read perfectly, only 7 of 46 excursions were out of range when the tote left through Door 2 (all 7 cold, 0 of 27 warm). Driver sleds at delivery would show 12 more, all warm, leaving 27 never seen. Accept plus or minus 1 on each. A worker who allows for the tag reading about 1.1 °C colder than product may report 9 at Door 2 out; accept if explained. |
| c4 | 6 | Explains why Kelvane's '43 of 43 trips would have raised an alert' is meaningless. | Says the out-of-range reads Kelvane counted are mostly from the return through Door 2, when the tote is empty, warm and the product is long gone. Shows or states that the same is true of every trip, good or bad (all 1,043 trips with logger data are above 8 °C on return), so the alert tells you nothing. |
| c5 | 9 | Spots that the trial power was above the US legal limit and that the portal must run lower. | Says the trial setting broke FCC limits (Part 15.247: 1 watt, 30 dBm, into a 6 dBi antenna, so 36 dBm or 4 W EIRP). Works it out: 31.5 - 0.8 + 9 = about 39.7 dBm EIRP, nearly 4 dB (over twice the power) too high. The highest legal reader setting with this antenna and cable is about 27.8 dBm, so only the 27.5 dBm passes (35.7 dBm EIRP) show what could be installed. The quote's 'June 9 trial settings' are therefore not usable. |
| c6 | 9 | Gives the realistic temperature read rate: 29 of 120 (24%) packed at 27.5 dBm, against 98.8% claimed. | Reports about 24% (29 of 120 tote passes; accept 22% to 27%) for a valid temperature with packed totes at 27.5 dBm. Explains the gap from 98.8%: Kelvane counted ID reads not temperatures, in empty totes, at higher power. Valid means on-chip RSSI code 10 to 20. Packed at 31.5 dBm is 29 of 60 (48%) and at 29.5 dBm is 21 of 60 (35%). |
| c7 | 9 | Says the tag cannot be read inside closed V-series totes, which were never in the trial. | Two parts. (1) All 36 trial totes were E series, found by matching tote numbers to the fleet list. (2) V-series totes are lined on six sides, lid included, with vacuum insulated panels, whose barrier film is normally metallized or foil, so a tag inside a strapped tote is shielded and will hardly read if at all. Notes the size of it: 390 of 640 totes (61%) or 690 of 1,052 Q2 trips (66%). Recommending a quick check with one closed V tote is fine. |
| c8 | 5 | Warns that replacing the current outside ID tag with the T3 would damage tote tracking. | Compares both tags on the same passes: packed at 27.5 dBm, the current outside ID tag was read on 119 of 120 and the T3 identity on 88 of 120 (73%). Says to keep the current ID tag whatever else is decided. |
| c9 | 10 | Links the cold excursions to gel packs being packed too soon after leaving the freezer. | Shows all 19 cold excursions had gel packs out of the freezer for 30 minutes or less (range 10 to 30) before pack close. No trip at 35 minutes or more went cold. Supported by the bench test: packs average about -4 °C at 30 minutes and -2 °C at 45. Concludes the pack bench is where these losses can be stopped, before product leaves. |
| c10 | 7 | Weighs the tag's one workable use, on gel packs at the bench, against a simple time rule. | Says the bench is the one place the tag worked (161 of 168 readings, 96%, close range, no lid), then compares it with a minimum time out of the freezer (anything from 35 to 45 minutes) using times already recorded. A 45-minute rule would have held 53 Q2 trips, under one a day, about 14 minutes extra each, and caught all 19. Tagging all 3,480 packs costs about \$11,800 (1P) or \$21,200 (2P) plus a \$1,180 reader kit, and packs last only about two years. Accept 'no tags, use the clock' or 'use the clock now and run a small capped bench trial'. |
| c11 | 7 | Rebuilds the savings case and shows the quote does not pay back. | Starts from \$14,674 in year one and \$4,680 a year after. Strikes out the three logger savings (\$5,046, \$3,640, \$5,681) because loggers stay. Replaces the \$97,020 of avoided credits with what Door 2 out could catch: 7 trips worth \$5,970 a quarter at the very best, or about \$2,700 a year after allowing for E series only (3 trips, \$2,830 a quarter) and the 24% read rate. That is below the yearly subscription. Other sound methods are fine if the realistic benefit is under about \$5,000 a year and the steps are shown. |
| c12 | 4 | Questions what the tag measures: reads colder than product, and the quoted version is less accurate than tested. | Both points. (1) In packed totes the tag read about 1.1 °C colder than the product probe (accept 1.0 to 1.3), because it sits on the wall by the gel packs; Kelvane's 0.2 °C came from empty totes at room temperature. (2) The trial used T3-WM-2P (±0.5 °C) but the quote is for T3-WM-1P (±1.5 °C), too loose for a 2 to 8 °C range. |
| c13 | 4 | The reply to Kelvane is friendly, clear and could be sent by Bernice unedited. | One page or less, in the owner's voice. Declines or parks the quote clearly, gives two or more correct reasons, and names something specific that would reopen the talk (for example a tag that logs between reads, or proof of reading in closed, packed V totes at US legal power). Warm in tone, and does not disclose credit amounts or internal disagreements. |
| c14 | 3 | A non-technical owner can act on the memo alone and trace its numbers to the workbook. | The answer and next steps are in the first few lines. Radio terms are explained or avoided. It says who does what next. The key memo figures (excursions, read rates, money) each match a labeled place in the workbook with trip-level or pass-level rows behind them. |

Fatal mistakes:

- Recommends signing the quote as offered, or retiring the loggers on any account, on the strength of the T3 tags.
- Tells the owner the tags give a continuous temperature history, or would have caught all or most of the Q2 excursions before product was affected.
- Recommends installing the Door 2 portal at the June 9 trial power (31.5 dBm with the 9 dBi antenna) with no mention that it is over the US limit.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
