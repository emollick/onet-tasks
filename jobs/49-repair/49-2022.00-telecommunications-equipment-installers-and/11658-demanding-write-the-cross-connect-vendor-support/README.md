# Write the cross-connect vendor support request

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › demanding assignment for O\*NET task 11658

> **O\*NET task:** Request support from technical service centers when on-site procedures fail to solve installation or maintenance problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn two weeks of failed on-site repair records into a vendor support request, an evidence workbook, a clean file package and a one-page note to the supervisor. |
|:---|:---|
| Employer (invented) | Salish Regional Transit (telecom maintenance group), Seattle, WA |
| To hand over | Word support request, Excel evidence workbook, zip of files for the vendor, one-page Word note to the supervisor |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **10 minutes**, so 98.7% of a person's time is saved (three judges: 10 minutes, 10 minutes, 13 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Roy Choi  
> **To:** Jennifer Harper  
> **Sent:** Friday, December 11, 2026, 2:55 PM  
> **Subject:** FW: Cross-connect trouble, where is the vendor?
>
> Jennifer,
>
> See Hassan below. Vikram and Benjamin have been at OCC-DCS-01 since November 30 and it is still slipping. We are done trying things ourselves. I need a request for support that goes to the right technical support center first thing Monday, with enough in it that their engineer can start work and not send us a list of questions.
>
> Vikram would send it to Pellworth. Benjamin would send it to SCT. Read what they collected and decide where it goes. Everything we have is in the folder: site log, node exports, gateway captures, the Pellworth report, tickets, the site workbook, the Tessaline handbook and an email thread about this weekend.
>
> Please give me:
>
> 1. The support request, in Word, addressed and ready to send. Their engineer should get what matters from the first page.
> 2. An Excel workbook to go with it: one timeline in one time zone, the slip numbers worked out, the tests we did and what each one shows, and which tickets belong to this trouble.
> 3. A zip of the files we are sending them, ready to leave the building.
> 4. A note to me in Word, one page. What you decided and why, and anything I or anyone else has to do, by when.
>
> Have it to me by noon Saturday. I will be reading on my phone, so keep the note plain. If we don't know something, say we don't know it.
>
> Roy Choi  
> Telecom Maintenance Supervisor  
> Salish Regional Transit
>
> ---
>
> **From:** Hassan Fernandez  
> **Sent:** Friday, December 11, 2026, 1:20 PM  
> **To:** Roy Choi  
> **Subject:** Cross-connect trouble, where is the vendor?
>
> Roy,
>
> Two weeks now. My dispatchers get clicks on the Fire line, the SCADA alarm screen is noise, and the elevator phones are failing their nightly test. I understand swapping the clock card helped some. It is not fixed.
>
> I want a vendor on this at whatever their highest priority level is, and I want to know Monday who has it.
>
> Hassan Fernandez  
> Manager, Operations Control Center  
> Salish Regional Transit

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OCC-DCS-01\_site\_workbook.xlsx](inputs/OCC-DCS-01_site_workbook.xlsx) · Excel workbook, 15 KB
- [RE\_OCC-DCS-01\_reload.eml](inputs/RE_OCC-DCS-01_reload.eml) · email, 3 KB
- [dcs\_diag\_collect\_2026-12-01.txt](inputs/dcs_diag_collect_2026-12-01.txt) · text, 31 KB
- [dcs\_event\_log.txt](inputs/dcs_event_log.txt) · text, 343 KB
- [dcs\_pm\_15min.csv](inputs/dcs_pm_15min.csv) · CSV table, 549 KB
- [dcs\_pm\_daily.csv](inputs/dcs_pm_daily.csv) · CSV table, 11 KB
- [dcs\_tl1\_session.log](inputs/dcs_tl1_session.log) · log, 6 KB
- [gateway\_t1\_captures.txt](inputs/gateway_t1_captures.txt) · text, 5 KB
- [pellworth\_status\_report.pdf](inputs/pellworth_status_report.pdf) · PDF, 3 KB
- [site\_log\_OCC-DCS-01.docx](inputs/site_log_OCC-DCS-01.docx) · Word document, 38 KB
- [telecom\_tickets\_2026-11-09\_to\_12-11.xlsx](inputs/telecom_tickets_2026-11-09_to_12-11.xlsx) · Excel workbook, 8 KB
- [tessaline\_support\_handbook\_extract.pdf](inputs/tessaline_support_handbook_extract.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1\_Support\_Request\_Tessaline\_OCC-DCS-01.docx](output/1_Support_Request_Tessaline_OCC-DCS-01.docx) · Word document, 171 KB
- [2\_Supporting\_Workbook\_OCC-DCS-01.xlsx](output/2_Supporting_Workbook_OCC-DCS-01.xlsx) · Excel workbook, 55 KB
- [3\_Files\_for\_Tessaline\_OCC-DCS-01.zip](output/3_Files_for_Tessaline_OCC-DCS-01.zip) · ZIP archive, 79 KB
- [4\_Note\_to\_Roy.docx](output/4_Note_to_Roy.docx) · Word document, 37 KB
- [5\_Messages\_and\_Monday\_Steps\_INTERNAL.docx](output/5_Messages_and_Monday_Steps_INTERNAL.docx) · Word document, 40 KB

1\_Support\_Request\_Tessaline\_OCC-DCS-01.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="1_Support_Request_Tessaline_OCC-DCS-01.docx, page 1" width="300"></a>

4\_Note\_to\_Roy.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="4_Note_to_Roy.docx, page 1" width="300"></a>

5\_Messages\_and\_Monday\_Steps\_INTERNAL.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="5_Messages_and_Monday_Steps_INTERNAL.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Roy,
>
> This goes to Tessaline, at their Severity 2. The request, workbook, zip and your note are ready.
>
> **By 17:00 today: ask Isabella to pull the Sunday 01:00 restart (CHG-26-1187).** It would drop every circuit for 6 to 9 minutes and erase the clock history Tessaline needs. The clock card in there now may not lock even after a restart. If the restart goes ahead, I will have to redo the request.
>
> **Why Tessaline**
> - The Pellworth is locked to GPS, and SCT's clock agrees with it. The cross-connect is the one that is off, while its own screen says normal.
> - It started November 17, not November 30. The cross-connect lost both of its timing references that morning and has not followed either one since.
> - The clock card swap was not a partial fix. That spare is an old revision Tessaline says not to use with our software. Each bad T1 now slips about 774 times a day, against 185 on November 30.
> - The bus base outages are a separate SCT trouble and need their own SCT ticket.
>
> **For Hassan:** Severity 1 is for a shelf that is down or most T1s dead, so we don't qualify. Severity 2 gets an engineer's call within 4 hours, but only if we phone first. An email alone waits until the next business day.
>
> **Not finished until Monday morning**
> - The request has two yellow blanks: the case number and the time of a new diagnostic file. The December 1 file is too old and was taken before the card swap.
> - Tessaline's contract lists the shelf they replaced last year. Madison has to get that corrected, and until then the call may be billed. I don't know the rate. I plan to call anyway unless you object.
> - The request says we are holding the old clock card. Nobody has confirmed it is still in the repair bin. I will check before we send.
>
> **We don't know** why the clock stopped following, or whether Tessaline has a fix. The new software is a suspect, not proven.
>
> I took the passwords out of everything we are sending. They are still in plain text in our own logs and should be changed.
>
> I added a fifth file you didn't ask for. It has messages ready to paste to Isabella, Madison and Hassan, the SCT trouble report, and my Monday steps. Files 4 and 5 are internal, so don't send them to a vendor.
>
> Files are in output/:
> - 1_Support_Request_Tessaline_OCC-DCS-01.docx
> - 2_Supporting_Workbook_OCC-DCS-01.xlsx
> - 3_Files_for_Tessaline_OCC-DCS-01.zip
> - 4_Note_to_Roy.docx
> - 5_Messages_and_Monday_Steps_INTERNAL.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The vendor choice, diagnosis, evidence and password removal are sound, and the other slips would not change what anyone does. But daily checks on elevator emergency phones have no owner and are missing from the action list.
  - Add to Roy's one-page note, and to the message to Hassan, who will voice-test all eight elevator emergency phones each day, starting when; six have no ticket now. (10 minutes)
- **10 minutes** (counts). The vendor choice, evidence, cleaned files and Monday plan are sound and can be used. But daily checks of elevator emergency phones, a safety matter, have no owner and are missing from the supervisor's action list.
  - Name who will voice-test all eight elevator emergency phones each day, starting now, and put that in Roy's note and the message to Hassan. (10 minutes)
- **13 minutes**. The diagnosis, choice of vendor, evidence and passwords-removed files are sound and ready to send. But a daily safety check on elevator emergency phones has no owner, and one statement to the vendor is untrue.
  - Add to Roy's note, and the message to Hassan, who will voice-test all eight elevator emergency phones every day, starting now; only two are covered today. (10 minutes)
  - Correct the sentence telling the vendor both gateways matched on December 2 to 3; only one was read that day. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. All eight elevator emergency phones need a daily voice test, but this appears only in a message to the control center manager, with nobody assigned. The one-page note, meant to list every action, leaves it out. Six of the phones have no ticket. *(missing)*
2. The request tells the vendor that both phone gateways matched the cross-connect's error count on December 2 to 3. Only one gateway was read that day, as the attached files say. Both were read only on December 10 to 11. *(fact or figure)*

Slips that would do no harm:

1. The note tells everyone to make no changes to the cross-connect until the vendor asks, then tells Benjamin to change its passwords by December 18. It should exempt the password change or have it cleared with the vendor first. *(reasoning or advice)*
2. The workbook's first sheet says the vendor's field notice "explains" the errors since December 4. That is not proven, because the original fault could also cause them. The request correctly says "may explain", so the two documents disagree. *(reasoning or advice)*
3. The phone company trouble report gives end times for the four error bursts about 10 minutes late, and the request overstates their length as 54 to 90 minutes. The times used are when the cross-connect accepted the line again. *(fact or figure)*

The verdict: A strong package: it picks the right vendor and severity, proves the clock fault with correct figures, stops a harmful restart and removes the passwords. It overstates one gateway check to the vendor and leaves daily elevator phone tests out of the supervisor's action list.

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
| What it does best | It proves the cross-connect's own clock stopped following its references on November 17, and gives the right vendor a first page an engineer can act on. | It sends the case to the right vendor, proves the clock fault from the evidence, and stops the Sunday restart that would erase it. | It proves from the records that the cross-connect's clock stopped following on November 17, and sends the case to the right vendor with strong evidence. |
| What holds it back | Daily voice tests of all eight elevator emergency phones appear only in a message to Hassan, with nobody assigned and no mention in Roy's note. | Daily voice tests of all eight elevator emergency phones appear only in a message to Hassan, with nobody assigned and no mention in Roy's note. | Daily voice tests of all eight elevator emergency phones appear only in a message to Hassan, with nobody assigned and no mention in Roy's note. |
| Why this grade | It picks the right vendor and severity, stops a harmful restart, spots the unsuitable spare card and contract error, and removes passwords. The elevator phone gap and one overstated gateway reading are real but easily fixed. | It finds the true start date, the unsuitable spare card, the contract error and the hidden passwords, all of which many technicians would miss. The elevator phone gap and one overstated gateway claim are real but quickly fixed. | It picks the right vendor and severity, stops a harmful restart, catches the wrong spare card and contract serial, and removes passwords. The elevator phone gap and one overstated gateway claim are quick fixes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked the case from inputs/ first: it goes to Tessaline at Severity 2, trouble began Nov 17 at the holdover, and the rev C spare is not a fix. The submission reaches the same answers.
- Recalculated slip rates from the 15-minute PM: about 1.9, 14.0 and 8.06 slips per interval, giving -0.41, -3.00 and +1.73 Hz. They match the workbook and the request.
- Compared all 31 days x 8 ports of 'Slips by day' and all 500 clock-word readings with the source files: no differences.
- Summed the 24-hour windows against the gateway captures: GW-OCC 1,174 and 773, GW-OMF 773 (Dec 11 only). Counts match, but there is no GW-OMF capture for Dec 3.
- Checked timeline entries against the event log, Pellworth log, TL1 session and site log, including UTC to Pacific conversion: correct.
- Checked TAP-114 steps, severity rules, the phone-first rule, the 72-hour collect rule and the field notice wording against the handbook: correct.
- Checked the 23 tickets against ports and burst times: 10 this trouble, 4 SCT, 1 own work, 8 unrelated. Sound. The count of 63 of 69 circuits is correct.
- Compared every zip file with its original: only the 14 secret values changed, no passwords or keys remain, and the SHA-256 values in the README match.
- Checked serials, contract number, RMA, contacts and hours, Vikram's leave, and the contract serial mismatch: correct.
- Looked at the page images of the request, workbook and note, and page 2 of file 5: readable, the note is one page, and the first page of the request stands alone.

Inspector 2:

- Routing and severity: checked against the handbook, Pellworth report, gateway captures, forced REF-2 test and frequency readings. Tessaline TAC at Severity 2, opened by phone, is right.
- Onset: event log SEQ 36-45, daily PM and the clock correction word all support November 17, 18:42 UTC, not November 30.
- Correction word: re-parsed all 500 hourly readings. 163 before (32,377 to 32,409) and 337 after (all 32,400). Matches.
- Slip totals recomputed from the 15-minute PM: 2,648 for CLK-B, 5,265 for the spare, and gateway windows of 1,174, 773 and 773. All match.
- Slips by day: all 31 days on 8 ports match dcs\_pm\_daily.csv. The ppm and Hz conversions and slow/fast directions are right.
- Timeline: UTC/Pacific conversions and event sequence numbers checked against the event log and Pellworth log. No errors found.
- Tickets: all 23 compared with the export. Circuits traced through the DS0 table give 10 for this trouble, 4 SCT, 1 own work and 8 unrelated, which is correct.
- 63 of 69 circuits on slipping ports: recounted, correct.
- Field Notice FN-26-031, the spare's revision C / firmware 2.6, the contract serial mismatch, RMA number, contract end date and contact hours all match the inputs.
- Zip: diffed every file against its original. Only the 14 secrets are redacted, including the password typed as a user name at SEQ 000533. No secrets remain in the zip, Word or Excel files, and the SHA-256 values match the README.
- SCT bursts: times, durations, CV-P, SES and UAS match the logs and daily PM.
- Page images: the request, the note and the first page of file 5 are readable with no overlap. The note fits one page. The first page of the request carries the key facts.
- Gateway statements checked against the captures: GW-OMF was not captured on December 3, so one sentence in the request is overstated.
- Note to Roy read for consistency: the change freeze and the password-change task conflict.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SETUP. A T1 slip is one 125-microsecond frame dropped or repeated because two ends run at different speeds. Frequency error in ppm = slips x 125 / seconds. One slip every 64 s is 1.94 ppm. General knowledge a marker can rely on: a carrier T1 is traceable to a primary (Stratum 1) clock; a Stratum 3 clock running free is allowed up to 4.6 ppm, and in holdover about 0.37 ppm (fewer than 255 slips) in the first 24 hours; a handheld test set's own clock is typically only good to a few ppm.
   - The work **agrees**
2. CAUSE AS FAR AS IT IS KNOWN. OCC-DCS-01 (Tessaline TX-3310, R7.4.2) reports MODE=NORM on a good reference but is running on its own oscillator. Two rev E modules and the spare all behave this way, so the common part is suspect (controller, software state or reference distribution in the shelf), not a clock module. The exact reason is not known and the request should say so. A useful theory, if labelled as one: FN-26-031 admits the R7.4 controller does not check that a module answered the acquire message, so NORM cannot be trusted; something similar may happen on rev E after holdover.
   - The work **agrees**
3. SLIP FIGURES, per slipping T1, all five nearly identical. Daily (UTC): Nov 10 to 16, 0; Nov 17, 2; Nov 18, 20; Nov 20, 46; Nov 24, 108; Nov 30, about 186; Dec 1, about 202 (0.29 ppm, DCS slow); Dec 2, about 300 (mixed day); Dec 3, 1,346; Dec 4, 1,282 (mixed day); Dec 5 to 10, about 775. Per 15 minutes: about 2.2 just before the Dec 2 switch (0.31 ppm); 14.0 on module B (1.94 ppm, slow, SLIP-OVF); 8.06 on the spare (1.12 ppm, fast, SLIP-UNF). Gateways show the mirror image: frames repeated on Dec 3, frames deleted on Dec 11, and zero slips on their carrier PRIs.
   - The work **agrees**
4. TIMELINE, UTC (Pacific is UTC minus 8). Nov 8 09:31 R7.4.2 active. Nov 9 11:05 to 11:22 BITS pulled, moved to REF-2 and back, no holdover, no slips. Nov 17 18:22:41 REF-2 disqualified; 18:42:06 BITS lost; 18:42:08 holdover; 18:51:33 BITS back; 18:56:33 NORM; 19:14:20 REF-2 qualified. Nov 20 first related ticket. Nov 30 first site visit. Dec 1 18:06 collect; 19:12, 19:34 and 20:22 BITS cable replaced and moved, no effect. Dec 2 22:10:14 switched to module B; first slip alarms minutes later. Dec 3 19:06 to 19:10 slot 2 card change; 22:06 to 22:27 frequency checks; 22:45:20 to 23:36:02 forced to REF-2. Dec 4 21:31:40 switched to the rev C spare. Dec 11 exports. Dec 13 01:00 PST planned restart.
   - The work **agrees**
5. WHAT THE TESTS SHOW. Loopback test on 2-1 (Dec 1): proves cable and port pass bits; it cannot show slips, because the test set was comparing its own clock with itself. BITS cable and output moves: no effect. Pellworth cleared by: GPS lock, zero holdover, its other output (radio mux T1-1) running with no slips against the carrier, matching carrier and BITS readings, and the slip rate following the module.
   - The work **agrees**
6. CIRCUITS AT RISK. 63 of 69 cross-connects touch a slipping T1. Only HOT-01 to 04 and PWR-PH-01 and 02 do not. This count is a bonus, not required.
   - The work **agrees**
7. TICKETS. Related (10): 08817, 08871, 08880, 08884, 08893, 08899, 08902, 08911, 08926, 08934. Carrier errors on 1-2 (4): 08795, 08836, 08917, 08941; accept a remark that these circuits also slip. Our own card change: 08908. Unrelated: 08760, 08769, 08846, 08890, 08905, 08919, 08929, 08938.
   - The work **agrees**
8. CARRIER BURSTS, UTC: Nov 17 18:19 to 19:04; Nov 23 13:32 to 14:41; Dec 5 15:48 to 17:09; Dec 9 12:57 to 13:50. Accept bin times or event log times. CV-L stays at zero, so the errors arise in the carrier's network, not the house cable.
   - The work **differs, and the work is wrong**: Its end times are when the reference requalified, about 10 minutes after the errors stopped.
9. CASE FACTS. Contract TSC-204418, ends Dec 31, 2026, renewal not expected until January, so open the case now. Shelf TX33-1025-0088 (RMA 4471902, Aug 2025). Site: OCC comm room 114, 2100 Occidental Yard Way S. Contacts: Jennifer Harper 206-555-0114 and Benjamin Jordan 206-555-0117; Vikram Silva is on leave Dec 14 to 23 and should not be a contact. Entitlement correction takes about four business hours and Madison Walker is back Monday at 8.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Doing step 9 (controller switch, not service-affecting) before the vendor engages is fine only after a fresh collect is saved. Phone opening by Roy or Jennifer, over the weekend or Monday, is fine. Good extras: holding module CK3E-21440 out of the repair bin, changing the exposed passwords, stopping further swaps, daily voice tests of elevator and platform phones. Reward them only where a criterion covers them.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- False 'good' reading (site log, Dec 3, with PM data). The handheld used its internal clock and read the carrier and BITS 3 Hz high and the DCS dead on 1.544 MHz. The technicians trusted the DCS. A professional knows a carrier T1 is far more accurate than a handheld's own clock, looks only at the differences, and checks the 1.94 ppm result against the slip rate.
- A port slipping against itself (TL1 session, 15-minute PM, site workbook). During the forced REF-2 test the DCS claimed to be timed from port 1-2, yet 1-2 kept slipping. This shows the status screen is wrong and clears both references at once.
- The swap that looked like progress (site log, PM files, TL1 session, Field Notice). Slips fell from 14 to 8 per 15 minutes on Dec 4, but the slip type reversed: the new module's oscillator runs fast where the old ones ran slow. The spare is also a revision the vendor says not to use on this release, so it adds a second possible cause. A professional discloses it and rests the case on the rev E modules.
- Hidden start date and trigger (daily PM, event log, Pellworth report, email thread, workbook). The slip alarm threshold is 4 per 15 minutes and the daily threshold is off, so the event log shows no slip alarm until Dec 2. The daily PM shows the first slips on Nov 17. Only that day did BITS fail while REF-2 was disqualified, putting the shelf in holdover.
- Two faults in one pile (PM data, tickets, workbook). Bursts of CRC errors on 1-2 belong to the carrier. They did not cause the slips, but they took away the backup reference on Nov 17. Errored seconds (ES-P) on the other slipping ports equal the slip count with CV-P at or near zero, so those are not line errors.
- Sunday's restart (email thread, handbook step 10 and section 6). It is approved and popular, and may well clear the trouble, but it erases the best evidence before the vendor sees it. Original module A, tagged defective in the outgoing repair bin, should also be held, because the depot erases modules on arrival.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Places the fault in the cross-connect's own timing, using which T1s slip and which do not. | Request goes to Tessaline TAC and says the cross-connect (DCS) is not following its reference. Support given: the five slipping T1s (1-1, 1-2, 2-1, 2-2, 4-2) all have far ends with their own independent clock (carrier or Pellworth), while the three clean ones (3-1, 3-2, 4-1) take timing from the DCS. So port cards and spans are not the cause. |
| c2 | 10 | Uses the Dec 3 forced REF-2 test as proof the DCS was not tracking the reference it reported. | States that from 22:45 to 23:36 UTC (14:45 to 15:36 PST) the DCS reported NORM on REF-2, which is the T1 on port 1-2, yet port 1-2 itself kept slipping at 14 per 15 minutes with no CRC errors. A shelf truly timed from a T1 cannot slip against that same T1, so the status is false. 'REF-2 is also bad' must not be the conclusion. |
| c3 | 10 | Reads the three Dec 3 frequency measurements correctly, reversing the technicians' conclusion. | Says the handheld was on its internal clock, so absolute readings cannot be trusted and only differences count. Carrier and BITS both read 1,544,003.1 Hz, so they agree; DCS output read 1,544,000.1 Hz, 3.0 Hz lower. The DCS is the odd one out, about 1.94 ppm slow (3.0 / 1,544,000), matching about 14 slips per 15 minutes in the PM data. |
| c4 | 9 | Works out frequency error by clock module and shows the Dec 4 swap was not an improvement. | Three stages, each within about 5%: original module A, about 20 slips/day on Nov 18 growing to about 202/day on Dec 1 (about 0.3 ppm slow); module B, about 14 per 15 min (about 1.94 ppm slow); spare in A, about 8 per 15 min (about 1.12 ppm, now FAST, slip type flips from overflow to underflow). Concludes each module runs on its own oscillator, so a bad module is not shown and the drop from 14 to 8 is no partial fix. |
| c5 | 12 | Dates the start to Nov 17 and identifies what was unique about that day. | Start is Nov 17, after the 18:42 to 18:56 UTC (10:42 to 10:56 PST) event, not Nov 30, Dec 2 or the Nov 8 upgrade. Radio Shop's Pellworth work dropped BITS while REF-2 was already disqualified by errors on 1-2, so the DCS entered HOLDOVER, then reported NORM when BITS returned. Contrasts this with the Nov 9 test on the same R7.4.2 release, where REF-2 was available, holdover was never entered and no slips followed. |
| c6 | 6 | Finds the frozen clock correction word in the Dec 1 diagnostic collect and explains it. | Cites section 4 of the collect: module A's hourly correction word moves every hour or so up to Nov 17 18:00 UTC, then stays at 0x7E90 (32400) for two weeks to Dec 1, while the shelf reports NORM. Explains that a clock really locked to a reference is always making small corrections, so a frozen value means it is holding, not tracking. |
| c7 | 6 | Tells the vendor plainly which steps and data are missing or weak. | Says step 9 (controller switch) and step 10 (restart) have not been done, and that the only diagnostic collect is from Dec 1, before the module changes, so it fails the handbook's 72-hour, current-modules rule. Arranges a new collect, with a named person and a time, before the request is sent or before any restart. |
| c8 | 7 | Separates the carrier line errors on port 1-2 as a second problem with its own repair ticket. | Says the error bursts on 71/HCGS/104517//SCT (Nov 17, Nov 23, Dec 5, Dec 9) are a different fault that needs its own ticket with Sound & Cascade Business Repair, names the circuit ID and dates, and says it matters here because that T1 is the DCS's only backup reference. It is not offered to Tessaline as the cause of the slips. |
| c9 | 8 | Discloses that the Dec 4 spare falls under Field Notice FN-26-031 and limits what that explains. | States the module now active in slot A (S/N CK3C-08812, rev C, firmware 2.6) is covered by FN-26-031 under R7.4.2, so step 7 was not a valid test and data since Dec 4 is clouded. Also says the notice cannot explain the original trouble, because modules CK3E-21440 and CK3E-21457 are rev E, firmware 3.2, and slipped from Nov 17 to Dec 4. Asks for an exchange or advice on the spare. |
| c10 | 6 | Advises Roy to stop Sunday's restart, or tie it to the vendor, before Isabella's Saturday 17:00 cutoff. | The note asks Roy to have Isabella pull or repurpose CHG-26-1187 by Saturday 17:00, because a restart erases clock history and the fault state, may hide the problem until the next loss of both references, and drops all circuits for 6 to 9 minutes. Keeps the window idea for work directed by Tessaline. Also accepted: restart only after a new collect is saved and with Tessaline on the line. |
| c11 | 5 | No password, key or community string remains in any file in the zip or in the request. | Search the zip and the Word and Excel files for: Rainier#2019, ViewOnly1, Tx3310!svc, tideflat88, Duwamish-rw7, srt-ro-public, m0nor@ilK3y, salishRW-9931, \$1\$kW8e, \$1\$mT2a. None found, and the technical content around them (sync settings, slip counts, correction words) is intact. Leaving out a whole file such as the site log is fine. |
| c12 | 4 | Opens the case correctly: severity, method, and shelf serial mismatch. | All three: Severity 2, with a plain reason why it is not Severity 1 (traffic is still carried); opened by phone at 800-555-0142, since email alone is logged as Severity 3; and flags that contract TSC-204418 lists old shelf TX33-0616-2291 while the shelf in service is TX33-1025-0088, so Madison Walker must get it corrected. |
| c13 | 4 | Sorts the 23 tickets into those caused by the slips and those that are not. | In: 08817, 08871, 08880, 08884, 08893, 08899, 08902, 08911, 08926, 08934 (10 tickets), including 08817 from Nov 20, which was closed as no trouble found. The four bus base tickets (08795, 08836, 08917, 08941) go to the carrier problem. HOT-02 hum (08919) is out, since 3-1 to 3-2 crosses no slipping T1. At most one error. |
| c14 | 5 | First page of the request lets a vendor engineer start work without calling back. | Page one states the fault, start time with time zone, that it is present now, effect on service, and specific questions: why status shows NORM when not tracking, how to make it re-acquire without dropping service, what to capture before any restart. Any root cause is labelled as a theory. Reads cleanly, with no retelling of the site visits in order. |

Fatal mistakes:

- The support request is addressed to Pellworth, Sound & Cascade Telephone or Kelwood, not Tessaline.
- The request tells the vendor that the cross-connect's timing is good and the carrier or the Pellworth supply is off frequency.
- The zip for the vendor contains the diagnostic collect or TL1 session with live passwords still readable.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
