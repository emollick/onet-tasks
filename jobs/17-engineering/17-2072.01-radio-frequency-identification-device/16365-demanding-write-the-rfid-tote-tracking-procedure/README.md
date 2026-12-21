# Write the RFID tote tracking procedure

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › demanding assignment for O\*NET task 16365

> **O\*NET task:** Develop process flows, work instructions, or standard operating procedures for radio frequency identification device (RFID) systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the operating procedure, station work instructions, tag list and cover memo for putting a flavor maker's 599 returnable steel totes onto RFID. |
|:---|:---|
| Employer (invented) | Elmwood Flavor & Extract Company, Cincinnati, OH |
| To hand over | Word procedure with flow chart and one-page work instructions, Excel workbook (tag list and pilot exceptions), and two-page Word cover memo |
| Time a person needs from scratch | **50 hours** (three estimates: 50, 50, 54) |
| Left for a person after the AI | **2 hours 5 minutes**, so 95.8% of a person's time is saved (three judges: 1 hour 45 minutes, 2 hours 5 minutes, 2 hours 10 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work Order WO-26-0812**
>
> **Elmwood Flavor & Extract Company, Cincinnati, OH**  
> **Submitted:** Thursday, August 6, 2026  
> **Requested by:** Priya Day, Director of Operations (p.day@elmwoodflavor.com)  
> **Assigned to:** RFID Specialist, Auto-ID Systems  
> **Required by:** Friday, August 21, 2026  
> **Priority:** High
>
> **Subject:** Standard operating procedure for RFID tracking of returnable totes (SOP-WH-027)
>
> **Description**
>
> On Monday, September 14, every stainless tote we own goes onto RFID. Please write the procedure that operators on all three shifts will work from, covering each tote from the time it returns at Door 1 until it leaves on a truck, including tagging, exceptions and system downtime.
>
> The minutes of the August 5 kickoff record what each department asked for. Not all of it was settled. Please decide what the procedure should say and be ready to support it. The Waypost configuration is frozen as exported, and the procedure must work with it on day one.
>
> **Please submit**
>
> 1. **SOP-WH-027, Rev 0 draft (.docx).** The full procedure to QMS-001, with the process flow chart and a one-page work instruction for each station, ready to laminate.
>
> 2. **Supporting workbook (.xlsx)** with two sheets:
>    - *Tag list:* every tote in service, the serial the bench is to key, the EPC in hex that VERIFY should return, whether the tote needs a new tag, an existing tag rewritten or nothing, and whether it may be sent to Fill on September 14. Where it may not, give the reason.
>    - *Pilot exceptions:* each entry in the pilot exception log, what actually happened, the evidence, what the operator should do under the new procedure, and the step that says so.
>
> 3. **Cover memo to me (.docx, two pages at most).** The decisions you have made that department heads need to agree to, with the reasons and figures, what must be done before September 14, and any system changes you recommend for the October change board.
>
> The attached files are the complete set. Department heads will review the draft the week of August 24, and there is no further meeting planned before then.
>
> Priya Day  
> Director of Operations

Files that came with it ([all of them as text](inputs-as-text.md)):

- [E-102\_area\_classification\_bldg2.pdf](inputs/E-102_area_classification_bldg2.pdf) · PDF, 9 KB
- [QMS-001\_rev7\_procedure\_standard.docx](inputs/QMS-001_rev7_procedure_standard.docx) · Word document, 38 KB
- [RFID\_tote\_SOP\_kickoff\_minutes\_2026-08-05.docx](inputs/RFID_tote_SOP_kickoff_minutes_2026-08-05.docx) · Word document, 39 KB
- [SOP-WH-014\_rev5\_totes\_drums\_pails.docx](inputs/SOP-WH-014_rev5_totes_drums_pails.docx) · Word document, 39 KB
- [TC-2604\_portal\_site\_survey.pdf](inputs/TC-2604_portal_site_survey.pdf) · PDF, 5 KB
- [Waypost\_4.2\_Site\_Operations\_Guide\_ELM.pdf](inputs/Waypost_4.2_Site_Operations_Guide_ELM.pdf) · PDF, 11 KB
- [pilot\_portal\_events.csv](inputs/pilot_portal_events.csv) · CSV table, 54 KB
- [pilot\_records.xlsx](inputs/pilot_records.xlsx) · Excel workbook, 45 KB
- [pilot\_tag\_bench\_log.csv](inputs/pilot_tag_bench_log.csv) · CSV table, 29 KB
- [time\_study\_and\_dock\_schedule.xlsx](inputs/time_study_and_dock_schedule.xlsx) · Excel workbook, 10 KB
- [tote\_fleet\_register.xlsx](inputs/tote_fleet_register.xlsx) · Excel workbook, 35 KB
- [waypost\_site\_config\_2026-08-03.json](inputs/waypost_site_config_2026-08-03.json) · JSON data, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cover\_memo\_SOP-WH-027.docx](output/Cover_memo_SOP-WH-027.docx) · Word document, 40 KB
- [SOP-WH-027\_Rev0\_DRAFT.docx](output/SOP-WH-027_Rev0_DRAFT.docx) · Word document, 888 KB
- [SOP-WH-027\_supporting\_workbook.xlsx](output/SOP-WH-027_supporting_workbook.xlsx) · Excel workbook, 108 KB

Cover\_memo\_SOP-WH-027.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_memo_SOP-WH-027.docx, page 1" width="300"></a>

SOP-WH-027\_Rev0\_DRAFT.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SOP-WH-027_Rev0_DRAFT.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> I've written the SOP-WH-027 Rev 0 draft (with the flow chart and ten one-page work instructions), the two-sheet workbook and the two-page cover memo. The procedure works with the Waypost configuration as frozen. I compared the work instruction steps with the SOP, but nothing has been tried on the floor.
>
> **Needs you before the August 24 review**
> 1. **Totes are shipping with overdue leakproof tests.** Waypost checks only the 60-month internal inspection, not the 30-month leakproof test. During the pilot, 24 full totes left with a lapsed leakproof test and no alert, on top of the three Quality already knows about. Quality and EHS should decide whether anyone must be told.
> 2. **The Wabash short shipment looks like our error.** The portal counted tote 0035 while it stood in Lane 2, it never crossed the door, and the register shows it on site. It may still be full.
> 3. **The fill-head scan cannot be done.** HH-05 and HH-06 are rated for Division 2, and Fill Room 2 is Division 1. Stephanie Howard had left the kickoff before this came up.
>
> **Main decisions (figures are in the memo)**
> - **Associating totes:** this stays at Staging B, with no more than three 350s or two 550s open at once.
> - **Red light at a door:** nobody changes the tag. Of the 16 tags replaced in the pilot, 12 were good.
> - **Anita Wright's second-person check:** it is done in the lanes before the truck arrives. A 12-tote load then takes 48 minutes; checking at the door makes it 65.
> - **Lanes:** Lanes 1 and 2 both stay empty.
> - **R totes:** the bench keys 90 plus the plate digits, so R163 is 90163.
>
> **Tote status for September 14**
>
> | | Totes |
> |---|---|
> | In service | 599 |
> | Need a new tag | 359 |
> | Existing tag rewritten | 49 |
> | No tag work | 191 |
> | May go to Fill once washed and tagged | 457 |
> | May not: test overdue | 106 |
> | May not: shares a code with an R tote not yet rewritten | 36 |
>
> Not every tote will be tagged on day one. 105 untagged totes are at customers, and 22 on site must wait for their R partner.
>
> **Questions for you**
> - Where will overdue totes stand? There are 50 on site and the cage holds 6.
> - Who owns the SOP? I proposed the Shipping Supervisor, who owns SOP-WH-014.
> - Can Quality confirm how I dated the 60 totes bought in 2024? The register shows no test for them, so I counted from the build date. That makes 30 of them overdue.
>
> The Waypost guide leaves four behaviors unclear, so the memo asks for a dry run by September 4. Signatures and the effective date are blank, as QMS-001 requires for a draft.
>
> Files are in output/:
> - SOP-WH-027_Rev0_DRAFT.docx
> - SOP-WH-027_supporting_workbook.xlsx
> - Cover_memo_SOP-WH-027.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 45 minutes**. The procedure, tote list and memo are thorough and well reasoned. But a few rules would hold legal totes, leave first-day trucks without instructions, or let an unchecked tote or short ship notice through after an outage.
  - Write a changeover plan: when filling through the new system must start for the September 14 trucks, and what to do with full totes lacking a tag or record. (45 minutes)
  - Change the shipping checks, normal and system-down, so only a test date that has passed stops a full tote, not one due within 14 days. (25 minutes)
  - Give the tagging bench a working route when a newly tagged or recoded tote's tag fails, and name the five record-only totes in the main tagging step. (15 minutes)
  - Correct the system-down rule so a tote that missed its second-person check still has its plate, label and valve seal looked at before loading. (10 minutes)
  - Tell the shift lead to add any tote that is on the truck but was never read, before sending the ship notice after an outage. (10 minutes)
- **2 hours 5 minutes** (counts). The procedure, tote list and memo are thorough and fit the frozen system. But loading rules would hold legal totes, first-day shipments have no changeover plan, and some tag and outage steps fail. All are contained fixes.
  - Write a changeover plan for September 14: when filling through the new system must start, and how to handle full totes with no tag or record. (60 minutes)
  - Change the loading checks so only a passed test date stops a full tote, not one due within 14 days, in the procedure, downtime steps and station cards. (25 minutes)
  - Give the tag bench a working route for failed tags on totes already tagged or recoded, and name the five record-correction totes in the main step and card. (20 minutes)
  - After an outage, tell the lead to add any tote that is on the truck but was not counted, before sending the irreversible ship notice. (10 minutes)
  - Require someone to look at the plate, label and valve seal of any tote not checked before an outage, not only at the batch paperwork. (10 minutes)
- **2 hours 10 minutes**. The analysis, tote list, decisions and station cards are sound and fit the frozen system. A few rules would wrongly hold legal totes, strand failed tags or misreport a load, and first-day changeover is missing. All are short fixes.
  - Write a changeover plan for the 36 totes shipping September 14: when filling through the new system starts, and what to do with full totes lacking a tag or record. (60 minutes)
  - Change the pre-loading, loading and downtime checks so only a passed test date stops a full tote, not one due within the next 14 days. (25 minutes)
  - Let the bench use the system's 'replace tag' function when a tag fails on a tote already tagged or recoded under this procedure, in the procedure and bench card. (15 minutes)
  - After an outage, tell the lead to add any tote that is on the truck but was never read, before sending the irreversible ship notice. (10 minutes)
  - For totes that missed their second-person check before an outage, require someone to look at the plate, label and valve seal, not only the batch paperwork. (10 minutes)
  - Add the five totes needing a corrected system record to the main tagging step and bench card, so the bench does not skip them. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The procedure stops any full tote on the weekly Due List, which includes totes whose test is valid for up to 14 more days. Released, legal totes would be held with no stated way out. Only a passed date should stop shipping. *(reasoning or advice)*
2. There is no changeover plan for the 36 totes shipping on September 14. Nothing says when filling through the new system must start, or what to do with full totes that have no tag or record. *(missing)*
3. If a tag fails on a tote newly tagged or recoded under this procedure, the bench has no working route. The steps lead to an error and a stop. The system's 'replace tag' function should be allowed once the tote's line is done. *(does not work)*
4. When the system is down, a tote that missed its second-person check can be cleared by Quality reading the batch paperwork. Someone should still look at the plate, label and valve seal, as Quality asked. *(reasoning or advice)*
5. After an outage the lead is told only to remove totes wrongly counted, not to add one that is on the truck but was never read. The irreversible ship notice could then be one tote short. *(missing)*

Slips that would do no harm:

1. Five totes need their system record corrected, but the main tagging step covers only 'new' and 'rewrite'. The instruction sits in a note column the bench card never mentions, with only an exception line to catch it. *(missing)*
2. Several numbered steps pack in three or more actions, such as weigh, write, label, hang a card and move. The company's procedure standard allows one action to a step. *(layout or craft)*
3. The flow chart leaves out two routes. The 'cage or Tag Bench' exit is drawn only to the quarantine cage, and the 'No' from quality release has no arrow to 'Stays on HOLD'. *(layout or craft)*

The verdict: The tag codes, overdue-tote list, pilot findings and timing figures are right, and the procedure is thorough. Before issue it must stop holding full totes still in date, plan the first day's loads, and close gaps in tag replacement and system-down steps.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It traces pilot failures to their real causes, exposes unnoticed overdue leakproof tests, and turns both into workable steps for each station. | It finds the real causes in the pilot data, including unflagged overdue leakproof tests and good tags wrongly replaced, and builds workable steps around them. | It digs the real causes out of the pilot data, such as lapsed leakproof tests and good tags wrongly replaced, and builds workable rules around them. |
| What holds it back | It gives no changeover plan for full totes shipping on September 14, and it holds released totes whose tests are still valid. | Some rules would fail on the floor: legal full totes are held with no way out, and there is no changeover plan for September 14. | Some exception routes fail: full totes still in date get held, and nothing covers the changeover for loads shipping on September 14. |
| Why this grade | Everything requested is there, well evidenced and laid out for the floor. It settles the disputes between departments soundly. The gaps are real but can be fixed with a few line changes during the planned draft review. | Everything requested is delivered, the evidence is analyzed more deeply than most specialists would manage, and the disputes are settled with figures. The gaps are real but few, and can be fixed in the planned draft review. | Everything requested is here and usable for review. It settles the departmental disputes with evidence and catches safety and compliance problems many would miss. The faults are real, but a few line edits during the planned review would fix them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the Tag list from the fleet register and bench log: 599 totes, serials, GRAI-96 EPCs, tag actions (359 NEW / 49 REWRITE / 191 NONE), test dates and locations all match
- Recomputed the Fill status for September 14: 457 yes, 142 no (106 overdue, 36 shared code only); on-site and away splits agree
- Recounted lapsed leakproof tests on the pilot loads: 24 totes, 17 plates, 7 of them twice, 13/7/4 by customer; matches the memo
- Traced the 47 exceptions to the portal, bench and fill logs: causes, times, RSSI values and category totals agree
- Checked Lane 2 reads: all 17 totes after July 20 were read there; 3 were counted and left behind (L13, L17, L26); correct
- Checked the association timing: 101 and 131 min for 350 gal, 97 and 140 for 550 gal, 103 min longest in the other 30 batches; correct
- Recalculated dock times: 48, 65 and 54 min; correct
- Compared handheld ratings with drawing E-102 and the configuration: the ban on HH-05 and HH-06 in Fill Room 2 is right
- Rendered the SOP: 10 work instructions, each on one page at 11 pt; the memo is 2 pages
- Walked the SOP and work instructions through cases after go-live: failed tag on a newly tagged tote, a tote close to its test date, an unchecked tote during downtime; each showed a fault
- Compared the step layout with QMS-001 section 3: several steps hold more than one action

Inspector 2:

- Rebuilt all 599 in-service totes from the register: serial, GRAI-96 EPC hex, asset type and size all match the Tag list, with no duplicate codes
- Recomputed tag actions (359 NEW, 49 REWRITE, 191 NONE) and the Fill answer (457 YES, 142 NO; 106 overdue, 36 shared code only): all agree
- Recomputed the 24 pilot shipments with a lapsed leakproof test (17 plates; 13 Tri-Rivers, 7 Wabash, 4 Maumee; all overdue before filling): agrees
- Checked the Lane 2 reads in the portal log (0 of 24 before July 20, 17 of 17 after) and the three totes counted but left behind: agree
- Checked the removed-tag bench results (12 good, 4 failed) and the session 2 silence times: agree
- Recalculated fill timing (101, 131, 97 and 140 min) and dock timing (48, 65 and 54 min) from the time study: agree
- Checked the fill log: only the two six-at-once batches lost associations, and the longest grouped time was 103 min
- Compared every WI step and exception with SOP sections 5 and 6: wording matches
- Rendered the SOP: 26 pages, ten WIs, each on one letter page, with step text at 11 pt. The memo is 2 pages
- Checked area ratings and handheld ratings against E-102 and the configuration export: correct
- Walked the Due List, offline loading, Tag Bench and go-live-day paths against the guide and the dock schedule: gaps found, listed below
- Looked at the flow chart image: readable, with two branches not drawn properly

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TAG CODES. GRAI-96 layout: header 0x33 (8 bits), filter 0 (3), partition 3 (3, for a 9-digit company prefix), company prefix 086003741 (30), asset type (14), serial (38). Any numbering rule is acceptable if all 599 codes differ. The simplest: Elmwood totes keep their number without leading zeros (0117 = 117), 2024 totes keep theirs (10117), Reinholt totes get 200000 added (R117 = 200117). Under it, 359 totes need a new tag, the 49 tagged Reinholt totes are rewritten, and 191 pilot totes need no new code, though the records for 0117, 0142, 0163, 0188 and 0205 must be corrected because the system now shows the R plate. Pilot tags are not locked, so rewriting is possible. Renumbering and rewriting all 240 is also acceptable. 585 tags are in stock, which is enough either way. A tote that is full is not re-coded until it is empty, because a new code starts a new record.
   - The work **agrees**
2. TOTES HELD ON SEPTEMBER 14. Leakproof test overdue if last done before 03/14/2024; internal inspection overdue if before 09/14/2021. No date lies close enough to either cut-off to be in doubt. 106 held, of which 50 are on site. The 96 overdue for the leakproof test: 10101 to 10130 (30 totes), and 66 others: 0015, 0036, 0044, 0070, 0072, 0077, 0079, 0097, 0099, 0112, 0113, 0122, 0147, 0157, 0169, 0170, 0171, 0178, 0183, 0194, 0195, 0197, 0204, 0206, 0225, 0232, 0235, 0239, 0243, 0254, 0257, 0270, 0271, 0295, 0299, 0304, 0308, 0334, 0356, 0361, 0365, 0367, 0386, 0389, 0393, 0398, R126, R127, R131, R132, R133, R134, R139, R141, R158, R162, R170, R178, R187, R196, R198, R202, R217, R218, R223, R230. The 15 overdue for internal inspection: 0036, 0051, 0086, 0122, 0146, 0164, 0175, 0308, 0340, 0393, R106, R118, R123, R156, R187. In both: 0036, 0122, 0308, 0393, R187. A very strong memo also reports that 24 of the 296 pilot fills (17 totes) went into totes already past the leakproof test, which EHS needs to look at. Give credit within c3 or c4 but do not require it.
   - The work **agrees**
3. PILOT EXCEPTIONS, 47 in all. Good tag, read before the load was open or while it was paused (14): PX-001 (0034), PX-002 (R202), PX-004 (0284), PX-005 (0026), PX-006 (R161), PX-007 (R137), PX-010 (0100), PX-011 (10115), PX-016 (0280), PX-020 (R304), PX-022 (0083), PX-023 (0020), PX-035 (0077), PX-040 (R133). Dead tag (4): PX-003 (10158), PX-008 (0246), PX-033 (0056), PX-045 (0044). Two totes sharing a code (6): PX-019 (R117), PX-027 (R188), PX-028 (R142), PX-030 (R205), PX-037 (R163), PX-046 (R163). Stray read of a Lane 2 tote belonging to the other truck (7): PX-017 (0282), PX-018 (0247), PX-031 (R102), PX-032 (0298), PX-038 (R207), PX-039 (0001), PX-044 (0005). Load showed COMPLETE while a tote was still in Lane 2 (3): PX-024 (0089), PX-029 (0072), PX-047 (0035). Association lapsed after 120 minutes because all six totes were associated at once (6): PX-013 (0281), PX-014 (0027), PX-015 (10136), PX-041 (R218), PX-042 (10108), PX-043 (10153). Inspection date at the dock (3): PX-009 (0086), PX-012 (0051), PX-034 (R106). 0051 was filled 07/17 and due 07/19; R106 was filled 07/24 and due 07/26; both could ship. 0086 was due 06/15 and filled 07/16 after an override. Shipped on QA hold while the system was offline (2): PX-025 (0022), PX-026 (0045). Wrong tote taken to the fill head (2): PX-021 (R225), PX-036 (R310). Prevented by matching the plate to the ticket before connecting the hose.
   - The work **agrees**
4. ASSOCIATE LIMIT. Time from a tote's own scan to FILL CONFIRM for the last tote in a group of n: 6 min to move the first tote + n x fill time + 5 min to weigh. 350 gal (30 min): n=3 gives 101, n=4 gives 131. 550 gal (43 min): n=2 gives 97, n=3 gives 140. The observed slowest times still fit (114 and 107). Limit 120.
   - The work **agrees**
5. DOCK TIME for 12 totes: 8 + 9 fixed, 2.6 per tote from Lanes 3 to 6, 4.1 from Row F. All from lanes 48.2. With the check at the door 65.0. With 4 from Row F 54.2; 7 from Row F 58.7; 8 from Row F 60.2. The pre-check takes about 17 minutes a truck. Third-shift loads of 8 take about 38 minutes.
   - The work **agrees**
6. SYSTEM CHANGES worth asking for in October: portal session or target setting so a repeat run can be read; a higher minimum signal level (stray reads were -65 to -71 dBm, doorway reads -57 dBm or stronger) or lower power with a new survey; a 30-month leakproof test check with blank dates treated as a stop; a warning before an association lapses; the hold list stored at the door tablets. None may be relied on for September 14.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Good tags that look dead. The minutes ask for 'two tries, then a new tag'. The portal event file shows the first read was discarded because no load was open, and the configuration (session 2, target A) explains why an immediate repeat is silent. This needs RFID air-protocol knowledge that the files do not spell out. A professional has the load opened first, uses the handheld on a red light, and replaces only tags that fail the handheld.
- Two totes, one code. Dropping the R from Reinholt plates and the leading zeros from Elmwood plates gives 147 in-service pairs the same GRAI-96 code. Five pairs already exist from the pilot. GRAI-96 takes only numbers without leading zeros, and the 128-bit tag memory has no room for the longer alphanumeric form. The quick fix of putting 1 in front of a four-digit number clashes with the 10101 to 10160 totes. Keeping pilot R tags as they are clashes with the Elmwood totes still to be tagged.
- The missing test. Waypost checks only the 5-year internal inspection. US hazardous materials rules (49 CFR 180.352) also require a leakproofness test every 2.5 years for metal bulk containers holding liquids, counted from manufacture if never retested. Nothing in the files says the second interval is unchecked or gives its length.
- Overdue at the dock. The same rule does not apply to a container filled before its test fell due, so Quality's request for a flat ban would strand legal loads. The fill date decides.
- Where to scan. The 'hazardous-location' handhelds are rated Division 2, the fill room is Division 1, and the EHS manager had left the meeting. Scanning after filling makes the checks too late. Scanning before filling runs into a silent 120-minute limit, so the number scanned ahead has to be worked out from the time study.
- Lanes, checks and the clock. The survey clears Lane 2 at a power level no longer in use. Losing Lane 2 leaves 16 places for 24 totes, while Quality wants a check at the door that breaks the 60-minute limit. The check moves earlier and four totes per truck load from Row F.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Does the tag list give every in-service tote its own serial and a correct EPC code? | All 599 in-service totes are listed (389 Elmwood, 150 Reinholt, 60 bought in 2024; 14 scrapped or sold totes left out). No two EPC codes are the same. Every serial is digits only with no leading zero, or is shown as it will be stored without them. Every code is 24 hex characters: 330C520501D0194 (350 gal, type 101) or 330C520501D0198 (550 gal, type 102) followed by the serial as a 9-digit hex number. Examples: 350 gal serial 117 = 330C520501D0194000000075; serial 200117 = 330C520501D0194000030DB5; 550 gal serial 301 = 330C520501D019800000012D. Test uniqueness with a spreadsheet duplicate check and convert at least 8 rows from different groups. |
| c2 | 7 | Does the procedure stop two totes getting one code, and put right those that already do? | The Tag Bench instruction gives a fixed numbering rule that keeps the 'R' totes apart from Elmwood totes with the same digits, with the plate number typed as stamped. It tells the bench to stop if RECORD UPDATED appears when commissioning. The five pilot pairs that share a code are named (0117/R117, 0142/R142, 0163/R163, 0188/R188, 0205/R205) and a fix is given for at least one tote of each pair. Pilot tags on other R totes are either rewritten or shown not to clash with any new code. |
| c3 | 11 | Does the tag list hold the right 106 totes back from Fill on September 14? | 106 in-service totes are held for an overdue test. 96 are past the 2.5-year (30-month) leakproofness test and 15 are past the 5-year internal inspection; 5 are in both groups. The 96 include 30 totes from the 2024 purchase (10101 to 10130) whose test date is blank: their clock runs from manufacture on 02/12/2024, so they fell due 08/12/2026. Reasons are shown. The answer may be 1 or 2 totes out. Totes may also be held for other stated reasons, such as being at a customer, if the overdue ones can still be picked out. |
| c4 | 10 | Does the procedure apply test dates correctly, both before filling and at the dock? | Before filling: a person checks the leakproof test date against 2.5 years as well as the internal inspection against 5 years, because Waypost tests only the internal date. An overdue tote is not filled. At the dock: an INSP-DUE alert on a full tote is settled by comparing the fill date with the due date. Filled on or before the due date, it may ship and is held for test when it returns. Filled after, it is held. This departs from Quality's request for a ban with no override, and the memo says so. In the workbook, 0051 and R106 could ship; 0086 should not have been filled or shipped. |
| c5 | 9 | Does the workbook separate the 14 false 'dead tags' from the 4 real ones, and explain why? | 14 entries are good tags: PX-001 (0034), PX-002 (R202), PX-004 (0284), PX-005 (0026), PX-006 (R161), PX-007 (R137), PX-010 (0100), PX-011 (10115), PX-016 (0280), PX-020 (R304), PX-022 (0083), PX-023 (0020), PX-035 (0077), PX-040 (R133). Four are truly dead: PX-003 (10158), PX-008 (0246), PX-033 (0056), PX-045 (0044). The explanation: each good tag was read once while no load was open or the load was paused, so the read was thrown away (DISCARD-NOLOAD in the event file). The portal uses Gen2 session 2, target A, so a tag that has just answered stays silent for a time. Every repeat run within about a minute read zero; the next read after 6 minutes or more worked. The bench check found that 12 of the 16 removed tags still read. |
| c6 | 6 | Does the loading instruction prevent false tag changes instead of repeating the 'two tries, new tag' rule? | The operator confirms that the tablet shows the load OPEN before the first tote and after any break (it pauses after 10 idle minutes). On a red light the operator does not simply run the tote through again. They check the load status, then add the tote with the Shipping handheld (HH-04). A tag is replaced only if it also fails a close-range handheld read. |
| c7 | 9 | Does the procedure keep handhelds out of Fill Room 2 yet tie the right tote to its batch? | No handheld goes into Fill Room 2. It is Class I, Division 1, and HH-05 and HH-06 are rated for Division 2 only, so the Fill supervisor's request is refused with that reason. ASSOCIATE is done at Staging B before filling, because its checks run only then, with HH-03 kept outside the yellow line (10 ft Division 2 zone). In the fill room the filler matches the stamped plate to the paper ticket before connecting the hose. FILL CONFIRM is done at the Weigh Station with HH-05. |
| c8 | 6 | Does the procedure limit how many totes are associated ahead of filling, with the right numbers? | At most three 350-gallon or two 550-gallon totes at a time, because an association lapses after 120 minutes. From the time study, the last tote of three takes about 101 minutes and a fourth about 131; the second 550 takes about 97 and a third about 140. A normal batch is therefore done in two groups. A rule that associates fewer, or each tote only as the one ahead moves up, also earns full points if the 120-minute reason is given. The six FILL CONFIRM rejections in the pilot are put down to this time limit. |
| c9 | 6 | Does the procedure keep tagged totes out of both Lane 1 and Lane 2, with the reason? | Neither Lane 1 (8 ft) nor Lane 2 (14 ft) is used for tagged totes while a dock door is up. The survey that cleared Lane 2 was done at 27 dBm. Power was raised to 30 dBm on July 20, which stretches reading range by about 1.4 times, from 12 ft to about 17 ft. The event file agrees: every read outside the doorway is a Lane 2 tote, and all are on or after July 20. |
| c10 | 8 | Does the staging and checking plan load both afternoon trucks within 60 minutes each? | The second-person check is done on standing totes before the truck arrives, not at the door. At the door, 12 totes take about 65 minutes (8 + 12 x 2.6 + 12 x 1.4 + 9); without it, about 48. The 15:00 and 15:15 trucks need 24 totes but Lanes 3 to 6 hold 16, so 8 load straight from Row F. Split four and four, each truck takes about 54 minutes. No truck can take more than 7 from Row F (8 takes just over 60). Another plan earns full points if its arithmetic holds, it avoids Lanes 1 and 2 and the appointments stay put. |
| c11 | 5 | Does the loading instruction require a physical count in the trailer before LOAD CLOSE? | Someone counts the totes standing in the trailer and compares it with the order and the screen before closing, because COMPLETE can appear while a tote is still in a lane. The workbook explains the three short loads this way: PX-024 (0089), PX-029 (0072), PX-047 (0035). Each tote was counted by a stray read from Lane 2 and never passed through the door; only 11 totes went through. |
| c12 | 4 | Does the downtime procedure stop a green light being taken as permission to ship? | States that while the tablet shows OFFLINE, green means only that a tag was read; hold, state, order and inspection are not checked. No load leaves until each plate has been checked by hand against a current Hold and Quarantine List (Report 12) or cleared by Quality. The list must be printed on a set routine while the system is up, such as at each shift start. If no current list or no Quality cover is available, the load waits. |
| c13 | 4 | Is there a safe, complete route for a full tote with a dead tag, including on third shift? | A full tote's tag is changed only with REPLACE TAG by a Tag Admin with a Quality signature, never by DECOMMISSION and COMMISSION, which wipes the batch link. Third shift does not change tags. The lead either adds the tote by plate number after checking plate and label, or sets it aside for first shift. Best answers also have the 23:30 loads staged and read before Quality leaves at 22:00. |
| c14 | 6 | Could an operator do each job from the laminated one-page instruction alone? | There is a work instruction for each station: Returns, Wash Bay, Staging B, Fill Room and Weigh Station (may be combined), loading, Tag Bench, and downtime. Each prints on one letter page at readable size. Steps are single actions, with who does them, what the screen or light shows, and real limits. Warnings come before the step. Choices cover every outcome. The flow chart shows holds and decisions, and agrees with the steps. |

Fatal mistakes:

- The procedure lets a handheld (including HH-05 or HH-06) or any other Division 2 or ordinary device be used inside Fill Room 2, a Class I, Division 1 area. This is an explosion risk.
- The tag list gives the same code to many pairs of totes, as the pilot method of dropping the R would (147 pairs), so the system cannot tell which tote holds which product.
- There is no usable procedure document, only an outline or a memo about one.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
