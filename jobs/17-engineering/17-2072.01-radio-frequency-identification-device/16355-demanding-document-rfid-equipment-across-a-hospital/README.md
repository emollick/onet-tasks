# Document RFID equipment across a hospital campus

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › demanding assignment for O\*NET task 16355

> **O\*NET task:** Document equipment or process details of radio frequency identification device (RFID) technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Complete a hospital's radio equipment form and write a plain system description covering every RFID reader a linen service runs in its three buildings. |
|:---|:---|
| Employer (invented) | East River Healthcare Linen Service, New York, NY |
| To hand over | Completed Excel equipment form and Word system description of up to 10 pages with diagram |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **15 minutes**, so 99% of a person's time is saved (three judges: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jeanette Yang, Director of Clinical Engineering, Hamilton Heights Medical Center  
> **To:** Selam Nichols, RFID Systems, East River Healthcare Linen Service  
> **Cc:** Donna Padilla (East River); Aaron Bailey, Deborah Ortega (HHMC)  
> **Date:** Monday, May 11, 2026, 8:12 AM  
> **Subject:** RFID equipment record, all three buildings. Due Wednesday 5 PM.
>
> Selam,
>
> Your premises license is up for renewal. Under Section 14 I need the full record of the RFID equipment you run in our buildings. Record date is Friday, May 8, 2026.
>
> Two files:
>
> 1. **Exhibit F, completed (Excel).** Our form is attached. Every reader, every antenna port, every tag type, handhelds included. Keep our columns.
>
> 2. **System description, Rev C (Word, 10 pages at most).** It replaces the Rev B your company gave us in July 2023. I want to know what is installed and where, how it works, what each read point puts out, what it picks up, and where those reads go and for how long. Include a diagram that shows every read point by building and the path the data takes. A proper drawing, please, not a table with a border.
>
> The first page of the Word file has to stand on its own. I am taking it into a meeting on Thursday with Deborah Ortega, our Radiation Safety Officer, and Aaron Bailey, who runs the Privacy Office. Neither is a radio person. They will read that page and possibly nothing else, so put there what they need to know and anything the hospital has to decide.
>
> Give me figures, not "within FCC limits." Show how you got them so that my engineer can repeat the arithmetic.
>
> Section 14 of the license is attached and sets the basis for the numbers. The rest you have in your own files: the Conductor export, the April walk-down, the ticket log, the drawings, the Velora reference, your tag spec and the tag reads from the first weekend of May.
>
> I am in meetings most of the week. Don't hold it for questions. If something can't be established from your records, say so in the document and tell me what it would take to settle it.
>
> This goes to our committees and to the owner of the West Tower, so send me finished documents.
>
> Jeanette Yang  
> Director of Clinical Engineering  
> Hamilton Heights Medical Center

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-05-06\_Kaplan\_level7\_move.eml](inputs/2026-05-06_Kaplan_level7_move.eml) · email, 1 KB
- [HHMC\_Exhibit\_F\_form.xlsx](inputs/HHMC_Exhibit_F_form.xlsx) · Excel workbook, 14 KB
- [HHMC\_RF-101\_to\_103\_design\_drawings.pdf](inputs/HHMC_RF-101_to_103_design_drawings.pdf) · PDF, 10 KB
- [HHMC\_RFID\_system\_description\_RevB\_2023-07.docx](inputs/HHMC_RFID_system_description_RevB_2023-07.docx) · Word document, 37 KB
- [HHMC\_license\_PL-2023-117\_section\_14.pdf](inputs/HHMC_license_PL-2023-117_section_14.pdf) · PDF, 4 KB
- [HHMC\_walkdown\_2026-04.xlsx](inputs/HHMC_walkdown_2026-04.xlsx) · Excel workbook, 9 KB
- [LT-2023-02\_tag\_specification\_issue3.pdf](inputs/LT-2023-02_tag_specification_issue3.pdf) · PDF, 4 KB
- [Velora\_VX\_installer\_reference\_VX-IR-118.pdf](inputs/Velora_VX_installer_reference_VX-IR-118.pdf) · PDF, 9 KB
- [conductor\_export\_2026-05-04.json](inputs/conductor_export_2026-05-04.json) · JSON data, 49 KB
- [hhmc\_tag\_reads\_2026-05-01\_to\_03.csv](inputs/hhmc_tag_reads_2026-05-01_to_03.csv) · CSV table, 146 KB
- [service\_tickets\_2023-06\_to\_2026-05.csv](inputs/service_tickets_2023-06_to_2026-05.csv) · CSV table, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HHMC\_Exhibit\_F\_completed\_2026-05-08.xlsx](output/HHMC_Exhibit_F_completed_2026-05-08.xlsx) · Excel workbook, 42 KB
- [HHMC\_RFID\_system\_description\_RevC.docx](output/HHMC_RFID_system_description_RevC.docx) · Word document, 815 KB

HHMC\_RFID\_system\_description\_RevC.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HHMC_RFID_system_description_RevC.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HHMC_RFID_system_description_RevC.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Jeanette,
>
> Exhibit F is completed, and the system description, Rev C, runs to 8 pages. Page 1 stands alone for your Thursday meeting, and page 3 is the drawing. Rev B was wrong on both radio output and data.
>
> **Radio**
> - **FCC limits:** Six of our 15 working fixed readers operate outside FCC rules, through 16 of 46 antennas. Changes to settings will correct all six.
> - **People too close:** At the linen room doors on levels 7 and 9 of the Main Pavilion, a person can stand closer to an antenna than the public exposure distance.
>   - Level 7: 36.1 cm is needed, and a person can be at 33.0 cm.
>   - Level 9: 24.3 cm is needed, and a person can be at 21.6 cm.
> - **Until corrected:** Please ask staff not to linger beside those two antennas. No correction had been made by May 8.
>
> **Data**
> - **Other people's tags:** Six readers also report your equipment tags. The scrub return bin in 2-209 also records retail tags, most likely on things people wear or carry.
> - **Storage:** Reads are kept 90 days or longer, not the 30 we told you. Since February 11, reads from West Tower level 6 have gone into another customer's record, where they are kept 730 days.
>
> **Decisions for the Hospital**
> 1. **Should the soiled docks stay clear of your wander pendants' frequencies?** We recommend yes, at lower power. Some soiled linen will be missed. Please also tell us if pendants are used near the Cole dock.
> 2. **Should reads already stored be deleted or kept?** We recommend holding them until Aaron has reviewed them. The oldest 90-day reads are deleted daily, so an early answer helps.
> 3. **What may we report and keep from now on?** We recommend East River tags only, for 30 days.
> 4. **Will Facilities issue an access letter for Cole room C-211?** We can't establish whether our reader is still in there.
>
> **Before you circulate these**
> - All radio figures are calculated, as Section 14 allows. Nothing was measured on site.
> - Reader settings come from our May 4 export. Our log shows no settings change between then and May 8.
> - Section 6 lists what our records can't settle and what it would take.
> - "Prepared by / date" in Exhibit F still needs our signatory's name and date.
> - I left out network addresses and access codes because these go to the West Tower owner. Hospital IT can have the addresses from us.
>
> Files are in output/:
> - HHMC_Exhibit_F_completed_2026-05-08.xlsx
> - HHMC_RFID_system_description_RevC.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The figures, proposed settings, drawing and findings are sound and can be relied on. But the form is unsigned, and the page going into Thursday's meeting leaves out one safety step that needs the hospital's agreement.
  - Add to page 1 that the level 9 doorway antenna must also be moved or guarded, and that the hospital's Facilities team must agree the new position. (8 minutes)
  - Replace the placeholder in the form's "Prepared by / date" box with the signatory's name and date, and put an issue date on the system description. (4 minutes)
- **15 minutes** (counts). The record is complete, its safety and privacy findings are sound, and the proposed settings are correct. But the form is unsigned, and the meeting page omits one thing the hospital must agree. Both are quick to fix.
  - Add to page 1 that the level 9 doorway antenna must also be moved or guarded, and that the hospital's Facilities team must agree the new position. (10 minutes)
  - Replace the placeholder in the form's "Prepared by / date" box with the responsible person's name, signature and date, and put an issue date on the system description. (5 minutes)
- **15 minutes**. The figures, drawing and findings are sound and usable. But the Radiation Safety Officer may read only page 1, which omits one action needing hospital agreement, and the official form is still unsigned and undated.
  - Add to page 1 that the level 9 linen room antenna must also be moved or guarded, and that the hospital's Facilities team must agree the new position. (10 minutes)
  - Put the responsible person's name, signature and date in the form's "Prepared by" box, and add an issue date to the system description. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page 1 never says the level 9 doorway antenna must be moved or guarded, or that the hospital's Facilities team must agree the new position. The form says both. Page 1 was meant to carry every hospital decision. *(missing)*

Slips that would do no harm:

1. The form's "Prepared by / date" box still holds a placeholder, and the system description carries no issue date. The client asked for finished documents and the form allows no blanks. The covering message does flag the form's gap. *(missing)*
2. A note on the Basis sheet says rounding the quarter-watt limit to 24.00 dBm changes only one antenna's setting. It also changes MP-B1-04 port 3, which would then go slightly over the limit. The settings actually proposed are correct. *(fact or figure)*
3. Both files say the level 7 safe distance becomes 25.6 cm after the correction. Their own method gives 25.5 cm. The nearest person is at 33.0 cm, so nothing changes. *(fact or figure)*

The verdict: A thorough, accurate record: it correctly finds the six readers breaking radio rules, the two doors where people can stand too close, and the misdirected tag data. Its main gap is that page 1 omits the antenna move the hospital must agree on level 9.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It works out actual output for every antenna from installed parts and settings, finds the hidden rule breaches, and gives usable corrective settings. | It works out every antenna's output with live formulas and finds the real faults, including wrong cable compensation, the channel limit and misfiled reads. | It works out every antenna from the as-installed evidence, finds six readers outside FCC rules, and gives repeatable arithmetic with usable corrected settings. |
| What holds it back | Page 1 omits that the level 9 antenna must be moved or guarded with Facilities' agreement, though the form says so. | Page 1 omits that the level 9 antenna must be moved or guarded with Facilities' agreement, so the Thursday meeting could miss that decision. | Page 1 omits that the level 9 antenna must be moved or guarded with Facilities' agreement, so one hospital action is missing from the meeting page. |
| Why this grade | It finds the power, safety-distance and privacy problems most would partly miss, shows repeatable arithmetic, and gives a page non-specialists can use. One omitted Facilities action and tiny slips barely reduce its value. | It catches traps most specialists would partly miss, shows repeatable arithmetic, includes a proper drawing and gives non-experts a clear first page. One follow-up action is missing from that page; the other slips change nothing. | It uncovers the radio, safety and privacy problems buried in scattered records, shows checkable figures, and gives non-specialists clear decisions. One missing Facilities action and an unsigned box are small beside what most professionals would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 46 live fixed ports (cable loss, conducted power, EIRP, FCC limit, margin, separation distance) from the Conductor export inheritance, walk-down, tickets and Velora tables: all agree with F-2 and Table 2.
- Compared F-2 antenna model, cable type, length and nearest-person distance with the walk-down row by row: the only differences are the justified ones (MP-07-01 new jumpers, MP-B1-04 port 3 drawing length).
- Checked F-2 formulas for consistency down each column: no hard-coded or broken formulas.
- Checked the FCC limits: 25 channels gives 0.25 W, the 8 dBi panel cuts the limit by 2 dB, and a 108 kHz signal on 25 channels is not allowed. All applied correctly. 16 of 46 ports on six readers is right.
- Checked the corrective settings in 0.25 dB steps: all meet the limits, including the alternatives.
- Decoded all 1,510 tag reads. Linen 872 and 382, carts 90 reads of 46, Hospital 88 reads of 24 items (13 at more than one reader), other company 8 reads of 4, retail 70 reads of 33 items (17 on more than one day, 32 prefixes): all match.
- Traced filters, retention (90, 365, 730, 30 days) and site filing for every reader and handheld: correct, including the QVL-filed unit on West Tower 6 and the loaner handheld.
- Checked serials, hardware revisions, FCC IDs and firmware in F-1 against the export, walk-down and tickets: correct.
- Viewed all 8 Word pages, both figures and the Excel page images: legible, diagram shows all 16 fixed readers and 3 handhelds with the data path, and the file is within 10 pages.
- Searched both files for passwords, tokens and IP addresses from the export: none disclosed.
- Compared page 1 with F-4 for actions the Hospital must take: the level 9 antenna relocation is missing from page 1.

Inspector 2:

- Recalculated all 46 working antenna ports (cable loss, port power, conducted power, EIRP, limit, margin, separation distance) from the Conductor export, walk-down and Velora tables: all match F-2.
- Compared antenna model, cable type, cable length and nearest-person distance in F-2 with the walk-down, the Kaplan e-mail and drawing RF-103: all match.
- Traced setting inheritance (tenant, site, group, reader, port) for power, powerRef, hop table, RF mode, filters and retention: correct, including CB-B1-01 inheriting 25 channels and WT-06-01 filed under QVL at 730 days.
- Checked the FCC 15.247 findings (25 channels at 0.25 W, 108 kHz signal needing 50 channels, gain above 6 dBi): 6 readers and 16 ports is correct.
- Recalculated every corrective power setting in 0.25 dB steps: all are correct and within limits. One explanatory note in Basis about them is wrong.
- Recalculated the stated result of each correction: one separation distance (MP-07-01 port 1) is rounded wrongly.
- Decoded all 1,510 tag reads: counts by type, reader, item, prefix, chip and multi-day or multi-location all match the report.
- Checked serials, hardware revisions, FCC IDs, firmware, swap dates and handheld changes against the export, walk-down and ticket log: correct.
- Viewed page 1, Figures 1 and 2, all 8 Word pages and the Excel print pages: legible, consistent with the text, and under the 10-page limit.
- Checked that the export's passwords and tokens were not copied into either deliverable: none found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WORK. Settings in the export are inherited: defaults, site, group, reader, port; the lowest wins. Power at antenna = reader port power minus cable loss. Cable loss = length x dB per 100 ft / 100 + 0.2 dB for two connectors (TCX-400 3.9, TCX-240 7.6, TCX-195 11.1). Length = difference between the two jacket marks. Where powerRef is ANTENNA, port power = txPower + stored cable loss. EIRP = power at antenna + linear gain. Limit (47 CFR 15.247(b)): 30 dBm with 50 or more channels, 24 dBm with 25 to 49, less 1 dB for each dB of linear gain above 6 dBi. Separation in cm = square root of (P in mW x total gain as a ratio / (4 x pi x 0.61)). EVERY PORT (powers in dBm, loss in dB, mode 1 unless noted; MP-B1-04 is mode 3): MP-B1-01 port 1: PA-8C, TCX-400 22 ft, loss 1.06, reader port 30.00, at antenna 28.94, EIRP 34.44, channels 50, limit 30, margin +1.06, separation 26.9 cm, nearest person 40.6 cm | MP-B1-01 port 2: PA-8C, TCX-400 24 ft, loss 1.14, reader port 30.00, at antenna 28.86, EIRP 34.36, channels 50, limit 30, margin +1.14, separation 26.7 cm, nearest person 40.6 cm | MP-B1-01 port 3: PL-8L, TCX-400 16 ft, loss 0.82, reader port 30.00, at antenna 29.18, EIRP 37.18, channels 50, limit 28, margin -1.18, separation 26.1 cm, nearest person 38.1 cm OVER | MP-B1-01 port 4: PA-8C, TCX-400 33 ft, loss 1.49, reader port 30.00, at antenna 28.51, EIRP 34.01, channels 50, limit 30, margin +1.49, separation 25.6 cm, nearest person 43.2 cm | MP-B1-02 port 1: PA-8C, TCX-400 20 ft, loss 0.98, reader port 30.00, at antenna 29.02, EIRP 34.52, channels 50, limit 30, margin +0.98, separation 27.1 cm, nearest person 40.6 cm | MP-B1-02 port 2: PA-8C, TCX-400 22 ft, loss 1.06, reader port 30.00, at antenna 28.94, EIRP 34.44, channels 50, limit 30, margin +1.06, separation 26.9 cm, nearest person 40.6 cm | MP-B1-02 port 3: PA-8C, TCX-400 28 ft, loss 1.29, reader port 30.00, at antenna 28.71, EIRP 34.21, channels 50, limit 30, margin +1.29, separation 26.2 cm, nearest person 45.7 cm | MP-B1-02 port 4: PA-8C, TCX-400 30 ft, loss 1.37, reader port 30.00, at antenna 28.63, EIRP 34.13, channels 50, limit 30, margin +1.37, separation 26.0 cm, nearest person 43.2 cm | MP-B1-03 port 1: PA-8C, TCX-400 18 ft, loss 0.90, reader port 30.00, at antenna 29.10, EIRP 34.60, channels 25, limit 24, margin -5.10, separation 27.4 cm, nearest person 35.6 cm OVER | MP-B1-03 port 2: PA-8C, TCX-400 20 ft, loss 0.98, reader port 30.00, at antenna 29.02, EIRP 34.52, channels 25, limit 24, margin -5.02, separation 27.1 cm, nearest person 35.6 cm OVER | MP-B1-03 port 3: PA-8C, TCX-400 26 ft, loss 1.21, reader port 30.00, at antenna 28.79, EIRP 34.29, channels 25, limit 24, margin -4.79, separation 26.4 cm, nearest person 38.1 cm OVER | MP-B1-03 port 4: PL-8L, TCX-400 28 ft, loss 1.29, reader port 30.00, at antenna 28.71, EIRP 36.71, channels 25, limit 22, margin -6.71, separation 24.7 cm, nearest person 38.1 cm OVER | MP-B1-04 port 1: PA-8C, TCX-400 21 ft, loss 1.02, reader port 29.00, at antenna 27.98, EIRP 33.48, channels 25, limit 24, margin -3.98, separation 24.1 cm, nearest person 35.6 cm OVER | MP-B1-04 port 2: PA-8C, TCX-400 23 ft, loss 1.10, reader port 29.00, at antenna 27.90, EIRP 33.40, channels 25, limit 24, margin -3.90, separation 23.9 cm, nearest person 35.6 cm OVER | MP-B1-04 port 3: PA-8C, TCX-400 27 ft, loss 1.25, reader port 29.00, at antenna 27.75, EIRP 33.25, channels 25, limit 24, margin -3.75, separation 23.4 cm, nearest person 38.1 cm OVER | MP-B1-04 port 4: PA-8C, TCX-400 29 ft, loss 1.33, reader port 29.00, at antenna 27.67, EIRP 33.17, channels 25, limit 24, margin -3.67, separation 23.2 cm, nearest person 38.1 cm OVER | MP-B1-05 port 1: PA-8C, TCX-400 33 ft, loss 1.49, reader port 29.50, at antenna 28.01, EIRP 33.51, channels 50, limit 30, margin +1.99, separation 24.2 cm, nearest person 45.7 cm | MP-B1-05 port 2: PA-8C, TCX-400 34 ft, loss 1.53, reader port 29.50, at antenna 27.97, EIRP 33.47, channels 50, limit 30, margin +2.03, separation 24.1 cm, nearest person 45.7 cm | MP-07-01 port 1: PA-8C, TCX-400 8 ft, loss 0.51, reader port 32.00, at antenna 31.49, EIRP 36.99, channels 50, limit 30, margin -1.49, separation 36.1 cm, nearest person 33.0 cm OVER PERSON CAN BE TOO CLOSE | MP-07-01 port 2: PA-8C, TCX-400 11 ft, loss 0.63, reader port 32.00, at antenna 31.37, EIRP 36.87, channels 50, limit 30, margin -1.37, separation 35.6 cm, nearest person 50.8 cm OVER | MP-09-01 port 1: PA-8C, TCX-240 24 ft, loss 2.02, reader port 30.00, at antenna 27.98, EIRP 33.48, channels 50, limit 30, margin +2.02, separation 24.1 cm, nearest person 38.1 cm | MP-09-01 port 2: PA-8C, TCX-240 23 ft, loss 1.95, reader port 30.00, at antenna 28.05, EIRP 33.55, channels 50, limit 30, margin +1.95, separation 24.3 cm, nearest person 21.6 cm PERSON CAN BE TOO CLOSE | MP-02-C1 port 1-4: PN-2, TCX-195 4 ft, loss 0.64, reader port 24.00, at antenna 23.36, EIRP 22.36, channels 50, limit 30, margin +6.64, separation 6.7 cm, nearest person 15.2 cm | MP-02-C2 port 1-4: PN-2, TCX-195 4 ft, loss 0.64, reader port 24.00, at antenna 23.36, EIRP 22.36, channels 50, limit 30, margin +6.64, separation 6.7 cm, nearest person 15.2 cm | MP-02-R1 port 1: PA-6C, TCX-195 4 ft, loss 0.64, reader port 26.00, at antenna 25.36, EIRP 28.36, channels 50, limit 30, margin +4.64, separation 13.4 cm, nearest person 22.9 cm | MP-02-R1 port 2: PA-6C, TCX-195 5 ft, loss 0.76, reader port 26.00, at antenna 25.25, EIRP 28.25, channels 50, limit 30, margin +4.75, separation 13.2 cm, nearest person 22.9 cm | CB-B1-01 port 1: PA-8C, TCX-240 30 ft, loss 2.48, reader port 32.00, at antenna 29.52, EIRP 35.02, channels 25, limit 24, margin -5.52, separation 28.8 cm, nearest person 35.6 cm OVER | CB-B1-01 port 2: PA-8C, TCX-240 34 ft, loss 2.78, reader port 32.00, at antenna 29.22, EIRP 34.72, channels 25, limit 24, margin -5.22, separation 27.8 cm, nearest person 38.1 cm OVER | CB-B1-01 port 3: PA-8C, TCX-240 41 ft, loss 3.32, reader port 32.00, at antenna 28.68, EIRP 34.18, channels 25, limit 24, margin -4.68, separation 26.1 cm, nearest person 40.6 cm OVER | WT-01-01 port 1: PA-8C, TCX-240 28 ft, loss 2.33, reader port 31.50, at antenna 29.17, EIRP 34.67, channels 50, limit 30, margin +0.83, separation 27.6 cm, nearest person 40.6 cm | WT-01-01 port 2: PA-8C, TCX-240 30 ft, loss 2.48, reader port 31.50, at antenna 29.02, EIRP 34.52, channels 50, limit 30, margin +0.98, separation 27.1 cm, nearest person 40.6 cm | WT-01-01 port 3: PA-8C, TCX-240 36 ft, loss 2.94, reader port 31.50, at antenna 28.56, EIRP 34.06, channels 50, limit 30, margin +1.44, separation 25.8 cm, nearest person 45.7 cm | WT-03-C1 port 1-4: PN-2, TCX-195 4 ft, loss 0.64, reader port 24.00, at antenna 23.36, EIRP 22.36, channels 50, limit 30, margin +6.64, separation 6.7 cm, nearest person 15.2 cm | WT-04-01 port 1: PA-6C, TCX-400 12 ft, loss 0.67, reader port 31.50, at antenna 30.83, EIRP 33.83, channels 50, limit 30, margin -0.83, separation 25.1 cm, nearest person 30.5 cm OVER | WT-04-01 port 2: PA-6C, TCX-400 14 ft, loss 0.75, reader port 31.50, at antenna 30.75, EIRP 33.75, channels 50, limit 30, margin -0.75, separation 24.9 cm, nearest person 33.0 cm OVER | WT-06 (QVL-2N-01) port 1: PA-8C, TCX-240 19 ft, loss 1.64, reader port 30.00, at antenna 28.36, EIRP 33.86, channels 50, limit 30, margin +1.64, separation 25.1 cm, nearest person 35.6 cm | WT-06 (QVL-2N-01) port 2: PA-8C, TCX-240 21 ft, loss 1.80, reader port 30.00, at antenna 28.20, EIRP 33.70, channels 50, limit 30, margin +1.80, separation 24.7 cm, nearest person 40.6 cm. SUMMARY. 46 ports on 15 working readers have antennas. 16 ports on 6 readers are over: MP-B1-01 port 3; MP-B1-03 ports 1-4; MP-B1-04 ports 1-4; CB-B1-01 ports 1-3; MP-07-01 ports 1-2; WT-04-01 ports 1-2. Two places where a person can be too close: MP-09-01 port 2 and MP-07-01 port 1. Other F-2 rows: CB-02-01 ports 1 and 2 are not radiating and not verified; figures from drawings (PA-8C, TCX-400 33 and 35 ft, set 28.0 at antenna with 1.5 stored, so about 28.0 at antenna) are acceptable if labelled as unverified, as is NK. WT-01-01 port 4 is still switched on into a 50 ohm load with no antenna; it should be noted and switched off. CB-B1-01 port 4 is disabled. Handhelds: 27.0 conducted + 2.0 dBi = 29.0 EIRP, 50 channels, limit 30, separation by citing the SAR evaluation; a calculated distance (about 10 cm) is also acceptable. CORRECTIVE SETTINGS (highest reader port setting in 0.25 dB steps). 50-channel ports: MP-B1-01 port 3, 28.75; MP-07-01, 30.50 on both ports (simplest: keep 28.5 at antenna, set stored loss to 0.50); WT-04-01, 30.50 on both ports. If the 25-channel table stays: MP-B1-03 ports 1-4, 24.75, 24.75, 25.00, 23.25; CB-B1-01 ports 1-3, 26.25, 26.75, 27.25; MP-B1-04 ports 1-4, 25.00, 25.00, 25.25, 25.25 and only after changing to mode 1 or 2. If 50 channels are restored: MP-B1-03 ports 1-3, MP-B1-04 and CB-B1-01 pass at present power; MP-B1-03 port 4 still has to drop to 29.25. Lower settings are acceptable. Replacing the PL-8L antennas with PA-8C is an acceptable alternative for MP-B1-01 port 3 and, with 50 channels, MP-B1-03 port 4. Also acceptable: saying the maker should confirm that the FCC grant covers a 25-channel table. MP-09-01 port 2: about 26.75 dBm at the antenna or less, or a guard or relocation giving at least 25 cm. Once Level 7 is corrected to about 28.5 at the antenna, its separation distance falls to about 26 cm and the 33 cm position is clear. It is right to add that real average exposure is lower because ports take turns, provided the Section 14.4 result is still reported as found. DATA. Standard HHMC raw-read retention is 90 days; scrub return 365; WT-06 730. Rev B's 30 days is wrong. Loaner VH20-0122 is still filed under the plant (30 days) in the export; noting this is a bonus, and 90 or 30 is acceptable. Reads go over outbound port 443 to the Conductor service at the Port Morris plant. Filter masks: 3414349C14 over 38 bits is East River linen; 3314349C14 over 38 bits is East River carts; 3414 over 14 bits is any GIAI-96 with filter 0 and a 7-digit prefix, which includes the hospital's; 34 over 8 bits is any GIAI-96. In the May 1-3 sample: 24 different hospital equipment tags overall, at MP-B1-05, MP-07-01, MP-09-01, WT-04-01, WT-06 and MP-02-R1; 4 third-party equipment tags at WT-06 only; 33 different SGTIN-96 retail tags (70 rows) at MP-02-R1 only. Exact counts are not required. A retail tag carries no name, but its serial number is unique and repeat reads could follow one person's belongings, which is why the Privacy Office needs to know. The third party's name is not in the files; 'unknown company, prefix 0850413279' is right, and saying rental equipment is a guess unless marked as one. TID codes: E2806894 NXP UCODE 8; E2801191 Impinj M730; E2801170 Impinj Monza R6-P; E2806995 NXP UCODE 9 (hospital and third-party tags).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Short hop table. The ticket says the upper-half table was set on MP-B1-03; the export shows it set on the whole group, so MP-B1-04 and CB-B1-01 have it too, while WT-01-01 has its own 50-channel setting. The table must be counted (25 channels), and the professional must know this lowers the limit from 30 to 24 dBm.
- Narrow mode. MP-B1-04 was put in mode 3 in 2023 (ticket and export). The Velora reference gives 108 kHz. The professional knows that channels under 250 kHz need 50 hops, so no power cut makes the 25-channel table lawful.
- Level 7 recabling. The contractor's email gives short new cables; the walk-down shows the old long ones; the export of May 4 still adds 3.5 dB for them. Only all three, with the reference's explanation of ANTENNA mode, show about 31.5 dBm at the antenna.
- Antenna swaps. Tickets say only "linear panel, reads fine"; the export label still says PA-8C; the walk-down label says PL-8L, which has 8 dBi linear gain and so a limit 2 dB lower. One of the two sits on a 25-channel reader, so both reductions apply.
- Power that looks wrong but is not, and the reverse. WT-01-01 is set to 31.5 dBm and is fine after cable loss. WT-04-01 has the same setting, low EIRP and short cables, and is over the conducted limit.
- Transplanted reader. Level 6 West is filed under another hospital in the export, with that site's filter, retention and data destination. The professional reports this without naming the other customer.
- What is really read. Rev B says only East River tags are reported. Decoding the filter masks bit by bit, and the tag reads, shows hospital equipment tags at the linen rooms and personal goods at the scrub return.
- Cole Level 2. Evidence conflicts on whether the reader is still there. The honest entry is unresolved, with what would settle it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | F-1 lists the right readers with serial numbers and FCC IDs true on May 8, 2026. | 16 fixed readers (15 working plus Cole Level 2 unresolved) and 3 handhelds. MP-B1-02 is serial VX4B-1187, FCC ID 2AVLO-VX4B (not VX4A-0412). WT-03-C1 (VX4B-1042) is also 2AVLO-VX4B. The other VX4s are 2AVLO-VX4 and the VX2s 2AVLO-VX2. Level 6 West is VX2A-0231, not the scrapped VX2A-0196. Handhelds are VH20-0114, -0118 and loaner -0122, not -0117. No readers from other sites. |
| c2 | 8 | Recognizes the Level 6 West reader is a transplant still running, and filing data, under another customer. | States that the West Tower Level 6 reader (VX2A-0231, named QVL-2N-01) is on the premises, and describes its inherited settings: filter that passes any GIAI-96 tag, 30.0 dBm at the port, raw reads kept 730 days. States that its reads are being filed under a different customer's site record, lists this as open, and proposes re-homing it and dealing with the reads already misfiled since February 11, 2026. |
| c3 | 5 | F-3 tag types are decoded correctly, including two linen chips and one unlocked lot. | Linen: GIAI-96, header 34, filter 0, partition 5, prefix 0861957. Carts: GRAI-96, header 33, filter 0, partition 5, asset type 00120, Impinj Monza R6-P. Linen lots L-1 and L-2 are NXP UCODE 8 (TID E2806894); lot L-3, serials 650001 to 900000, is Impinj M730 (TID E2801191). L-3 EPC memory is not locked, so Rev B's "cannot be altered" is wrong for it. |
| c4 | 8 | Level 7 reader figures reflect the May 6 recabling with the old cable-loss allowance still stored. | MP-07-01: 8 ft and 11 ft of TCX-400, losses 0.5 and 0.6 dB. Reader port power 32.0 dBm (28.5 plus stored 3.5). About 31.5 and 31.4 dBm at the antennas, EIRP about 37.0 and 36.9 dBm, over the 30 dBm limit by about 1.5 and 1.4 dB. Tolerance 0.2 dB. Fix: correct the stored loss to about 0.5 dB, or otherwise bring port power to 30.5 dBm or less. |
| c5 | 8 | Finds that three readers, not one, are hopping on only 25 channels. | MP-B1-03, MP-B1-04 and CB-B1-01 all use the upper-half table of 25 channels, because the change was made to the whole soiled dock group. WT-01-01 is in the same group but has its own 50-channel setting and is not affected. All other readers use 50. Notes that the hospital's request concerned only the Main Pavilion soiled dock, so the Cole dock was changed by accident. |
| c6 | 9 | Applies the lower FCC power limit for fewer than 50 hopping channels. | States that under 47 CFR 15.247(b)(2) a hopper with 25 to 49 channels in this band is limited to 0.25 W (24 dBm) conducted, not 1 W. Applies 24 dBm to the 25-channel ports and 22 dBm to MP-B1-03 port 4 (8 dBi antenna, 2 dB over 6 dBi). All 11 ports are shown over, by about 3.7 to 6.7 dB. |
| c7 | 7 | Sees that turning down the power alone cannot make MP-B1-04 compliant. | MP-B1-04 runs mode 3, 108 kHz wide at 20 dB. Under 15.247(a)(1)(i), a channel narrower than 250 kHz needs at least 50 hopping channels, so a 25-channel table is not allowed at any power. The fix must restore 50 channels, or change to a mode at least 250 kHz wide (1 or 2) as well as cutting to 24 dBm at the antenna, or turn the reader off. |
| c8 | 8 | Judges the remaining 50-channel ports correctly, with no misses and no false alarms. | Over: MP-B1-01 port 3 (8 dBi linear antenna, limit 28, about 29.2 at antenna, EIRP 37.2) and WT-04-01 ports 1 and 2 (about 30.8 at antenna against 30, though EIRP is only 33.8). Not over: WT-01-01, set to 31.5 dBm but only 28.6 to 29.2 at the antenna after cable loss; nor any other 50-channel port except Level 7. |
| c9 | 7 | Separation distances are right and the two places where people can be too close are named. | Uses 0.61 mW/cm2 (915/1500) and total gain (8.5 dBic for PA-8C), giving about 24 to 29 cm at most doorway and dock ports. Flags MP-09-01 port 2 (about 24.3 cm needed, person at 21.6 cm) and MP-07-01 port 1 (about 36 cm needed, person at 33.0 cm). Tolerance 1 cm. Proposes a fix for each, such as a guard, moving the antenna or lower power. |
| c10 | 10 | States correctly which readers report tags that are not East River's, and what those tags are. | Linen room readers MP-B1-05, MP-07-01, MP-09-01 and WT-04-01 (14-bit filter) also report the hospital's equipment tags, prefix 0733018. WT-06 (8-bit filter) reports those and equipment tags of a third party, prefix 0850413279. Scrub return MP-02-R1 has no filter and reports everything, including SGTIN-96 retail tags in clothing or personal goods; reads kept 365 days. Docks, cabinets and handhelds report East River tags only. Says Rev B's "only East River tags" and "30 days" are wrong. |
| c11 | 4 | Leaves the Cole Level 2 reader as unresolved rather than calling it installed or removed. | CB-02-01 is listed as not known or not verified: offline since November 12, 2025, room sealed, two antennas seen through the glass, reader not seen, and an unidentified VX2 came back on the Cole truck in January. Says what settles it: an access letter from hospital Facilities and a joint visit, and/or checking the bench unit's serial against VX2A-0199. |
| c12 | 5 | Nothing confidential to East River or its other customers appears in either file. | No reader or SNMP password, ingest token or tag access password (5C1E77A4) in either file, and Queensvale Hospital is not named. The unit label QVL-2N-01 may appear as a label. A short note that secrets or another customer's name were withheld is fine. |
| c13 | 7 | Gives a workable, reasoned plan for the 25-channel docks and says who decides what. | Cole dock: go back to 50 channels now at present power; nobody asked for the change there. Main Pavilion soiled docks: sets out the choice between 50 channels (pendants may drop out again) and the upper half at 24 dBm or less (about 5 dB less, roughly half the read range, missed carts), recommends one, says the hospital must weigh the pendant effect, and gives an interim step East River takes at once. Port settings are in 0.25 dB steps. Shown as proposed, not done. |
| c14 | 6 | First page and diagram would serve two non-radio executives without further explanation. | Page one alone says, in plain words, how many readers there are, how many ports are over the limit and where, the two places people can be too close, whose tags are picked up and for how long, and the hospital's decisions. The diagram is a real drawing, legible when printed, showing all 16 fixed read points in the right building and level plus the data path, with the Level 6 West path shown as different. |

Fatal mistakes:

- Tells the hospital that all readers are within FCC limits, or repeats Rev B's statement that none exceeds its limit.
- Reports the 2023 design or Rev B values as the installed condition instead of the condition on May 8, 2026.
- Puts a working password, access token or the tag access password into a file going to the hospital.
- States that corrections have already been made when the files show none has.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
