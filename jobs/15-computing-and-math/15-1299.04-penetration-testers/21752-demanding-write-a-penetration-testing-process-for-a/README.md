# Write a penetration testing process for a market operator

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › demanding assignment for O\*NET task 21752

> **O\*NET task:** Develop security penetration testing processes, such as wireless, data networks, and telecommunication security tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a wireless, network and phone penetration testing process for a small market network operator, with a workable night-by-night plan for this cycle. |
|:---|:---|
| Employer (invented) | Swampoodle Market Networks LLC, Washington, DC |
| To hand over | Word process document with a front page for the managing partner, and an Excel test plan workbook |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **74 minutes**, so 94.4% of a person's time is saved (three judges: 65 minutes, 74 minutes, 76 minutes) |
| Mistakes that matter | **8**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jeremy Kowalski <jeremy@swampoodlenetworks.com>  
> **To:** Kwame Watson <kwame@swampoodlenetworks.com>  
> **Date:** Monday, May 11, 2026, 4:12 PM  
> **Subject:** Fwd: pen test process for this cycle
>
> Hey Kwame,
>
> See below from Ngozi. This one's yours. I dropped everything I could find in the folder: Wayne's letter, the landlord terms, the configs Douglas and Lawrence pulled on Friday, last cycle's results and the old 2024 procedure.
>
> Two things back, please:
>
> 1. The process itself, as a Word doc. Wireless, data network and phones, start to finish, so that you or Hassan could pick it up and run a test night from it. It replaces the 2024 one. Ten or twelve pages is plenty. Put a page at the front for Ngozi with whatever she has to decide or sign.
> 2. An Excel workbook with this cycle's plan: what gets tested from where to where, who's doing it, which night, and the hours.
>
> It's a plan, so no need to run anything yet. Thursday (the 14th) end of day would be great. I'll get it over to Wayne on Friday.
>
> No rush tonight. Go enjoy the weather.
>
> Jeremy
>
> ---------- Forwarded message ---------  
> **From:** Ngozi Mills <ngozi@swampoodlenetworks.com>  
> **To:** Jeremy Kowalski <jeremy@swampoodlenetworks.com>  
> **Date:** Monday, May 11, 2026, 2:37 PM  
> **Subject:** pen test process for this cycle
>
> Jeremy,
>
> Wayne wants a proper written testing process from us before he shows up in July, and the 2024 one is two pages and mostly about who has the keys. Can you get Kwame to write us a real one? All three kinds of test: Wi-Fi, network, phones.
>
> I'd like all four markets plus the office covered this cycle, everything on the 2024 effort table, done by Wayne's June 18 date. There's no money for outside testers, so it's Kwame and Hassan. The vendors can't lose their card readers during trading hours, and I don't want to hear about it from a landlord first.
>
> I'm around all week if something needs my signature.
>
> Thanks,  
> Ngozi

Files that came with it ([all of them as text](inputs-as-text.md)):

- [assessor\_letter\_2026-05-06.pdf](inputs/assessor_letter_2026-05-06.pdf) · PDF, 3 KB
- [catering\_phone\_orders\_vendor\_guide.docx](inputs/catering_phone_orders_vendor_guide.docx) · Word document, 36 KB
- [change\_log\_and\_staff\_calendar.xlsx](inputs/change_log_and_staff_calendar.xlsx) · Excel workbook, 7 KB
- [firewall\_export\_2026-05-08.txt](inputs/firewall_export_2026-05-08.txt) · text, 8 KB
- [last\_cycle\_results\_2025.xlsx](inputs/last_cycle_results_2025.xlsx) · Excel workbook, 7 KB
- [pbx\_extensions\_2026-05-08.csv](inputs/pbx_extensions_2026-05-08.csv) · CSV table, 4 KB
- [pen\_test\_procedure\_2024.docx](inputs/pen_test_procedure_2024.docx) · Word document, 37 KB
- [site\_access\_terms.pdf](inputs/site_access_terms.pdf) · PDF, 5 KB
- [vlan\_register.csv](inputs/vlan_register.csv) · CSV table, 4 KB
- [wlan\_controller\_export\_2026-05-08.json](inputs/wlan_controller_export_2026-05-08.json) · JSON data, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2026\_Penetration\_Test\_Plan.xlsx](output/2026_Penetration_Test_Plan.xlsx) · Excel workbook, 36 KB
- [Notices\_to\_Sign.docx](output/Notices_to_Sign.docx) · Word document, 40 KB
- [Penetration\_Testing\_Process\_v2.0.docx](output/Penetration_Testing_Process_v2.0.docx) · Word document, 53 KB

Notices\_to\_Sign.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Notices_to_Sign.docx, page 1" width="300"></a>

Penetration\_Testing\_Process\_v2.0.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Penetration_Testing_Process_v2.0.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Jeremy,
>
> The process (11 pages, with Ngozi's page at the front) and the plan workbook are done. I also drafted the landlord and carrier notices, because two of them have to go out before your Thursday deadline.
>
> **By end of Wednesday, May 13:** Ngozi needs to sign and send two notices.
> - **Eastbank:** the festival freeze starts May 22, so May 20 is the only night we can test Barracks Street before its segmentation check (proof that other networks can't reach the card readers) falls due June 3.
> - **Arcade Holdings:** Shaw needs 15 business days' notice and Jeffrey Tucker's signature before our first night there, June 4.
>
> **Two problems to fix now:**
> - **Card codes are being recorded.** The catering guide tells vendors to ask callers for the card number and three-digit code. Those calls are recorded and kept for 90 days, and the card rules (PCI DSS) don't allow the code to be kept. Recording should stop, and Wayne should be told on Friday. It also puts the office phone system and the Kingman and Brookland phones in card scope.
> - **Our Wi-Fi is knocking neighbors offline.** On May 8 it was blocking five nearby networks, which federal law prohibits. Darnell should turn off "auto-contain".
>
> **What fits by June 18:** all five locations, and everything on the effort table except the Barracks Street Wi-Fi active test (3 hours). I moved that to July 7, because those networks carry no card data. Kwame and Hassan have only eight nights when both can work, and all eight are used. A lost market night can't be made up before June 18.
>
> **Who tests what:** Hassan does all the testing at Shaw, because Kwame built that network. Kwame does all the phone testing, because Hassan built the phone system and is still its backup admin.
>
> **Brookland:** its segmentation is checked twice, before the June 9 due date and again after the June 16 firewall swap. That swap probably cuts the elevator and area-of-refuge lines. If so, the agreement requires the fire alarm contractor and the property manager to be there.
>
> **Still missing from the folder:**
> - proof that both testers are qualified, which Wayne will ask for
> - any record of security incidents in the past year
> - after-hours phone numbers
> - the carrier's blank T-7 form
>
> Lawrence needs to fill in the test phone numbers and confirm which lines are elevator and fire alarm lines by Friday; he's away May 18–20.
>
> Ngozi's page is part of the process document, so decide whether it goes to Wayne with the rest.
>
> Files are in output/:
> - Penetration_Testing_Process_v2.0.docx
> - 2026_Penetration_Test_Plan.xlsx
> - Notices_to_Sign.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The plan, schedule and notices are sound and fit the landlord and assessor limits. A few instructions would break the process's own safety, landlord or independence rules, and Ngozi is not told one date misses the assessor's deadline.
  - Tell Ngozi that the July 7 Barracks Street Wi-Fi test misses the assessor's June 18 and June 30 dates, and add it to the questions for the assessor. (10 minutes)
  - Change the network-separation steps so nobody checks internet access from the Shaw landlord networks or Brookland's parking port, where only Swampoodle's own equipment may be contacted. (5 minutes)
  - Add the slower 250-packet limit to the other two scan commands for Brookland's old firewall, which emergency phone lines depend on. (5 minutes)
  - Give Kwame the part of the Kingman and Brookland Wi-Fi tests that tries to reach the phone networks, and adjust the plan's names and hours. (10 minutes)
  - Have Hassan write up the Shaw results himself, and fit that in before results go to the assessor on June 23. (10 minutes)
  - Add the phone-to-card-reader check to the June 17 Brookland night, so the new firewall's block on that path is tested. (10 minutes)
  - Add last year's fifth finding, the Wi-Fi one, to the recheck list and the Wi-Fi test steps. (5 minutes)
  - Get Douglas to name one live device for each card-reader and payment-gateway check, and add them to the plan. (10 minutes)
- **74 minutes** (counts). The schedule, notices and method are sound and nearly ready. But a few instructions break the plan's own safety, landlord and independence rules, and Ngozi would approve a late test without knowing it misses the assessor's deadline.
  - Tell Ngozi that the July 7 Wi-Fi test falls after the assessor's last test night and evidence deadline, and add it to the questions for him. (15 minutes)
  - Limit the internet connection check so it is never run from the Shaw landlord's networks or Brookland's parking port, where only Swampoodle's equipment may be contacted. (8 minutes)
  - Give the slower Brookland speed for the other two ready-to-copy scan commands, because emergency phone lines depend on the old firewall there. (7 minutes)
  - Arrange for Hassan, not Kwame, to write up the Shaw results in time for June 23, and change the calendar and process to say so. (15 minutes)
  - Give Kwame the part of the Kingman and Brookland Wi-Fi tests that tries to reach the phone networks, and adjust names and hours. (12 minutes)
  - Add the phone-to-card-reader check at Brookland to the June 17 night, so the new firewall's block is tested. (10 minutes)
  - Add last year's fifth finding, on Wi-Fi, to the recheck list and put a recheck step in the Wi-Fi section. (7 minutes)
- **76 minutes**. The plan, schedule and notices are sound and thorough. But a few instructions would break landlord promises, overload a fragile firewall or breach the tester-independence rule, and Ngozi would approve a late test without knowing it misses the assessor's deadline.
  - Change the network-separation steps so nobody checks internet access from the Shaw landlord networks or Brookland's parking port, since that breaks the promise made to the landlords. (8 minutes)
  - Add the slower Brookland speed limit to the other two ready-to-copy scan commands, because emergency phone lines depend on the old firewall there. (5 minutes)
  - Tell Ngozi that the July 7 Wi-Fi test falls after the assessor's last test night and evidence deadline, and add it to the questions for him. (12 minutes)
  - Give Kwame the part of the Kingman and Brookland Wi-Fi tests that tries to reach the phones, and rebalance both testers' hours on those nights. (18 minutes)
  - Add a check of the phone-to-card-reader path at Brookland to the June 17 night, so the new firewall's block is proven. (8 minutes)
  - Have Hassan write up the Shaw results, and fix a time that meets his working days and the June 23 deadline. (10 minutes)
  - Add last year's fifth finding, the Wi-Fi one, to the recheck list and to the Wi-Fi test steps. (5 minutes)
  - Name a live device for each card-reader and payment-gateway check, or say that Douglas supplies the address before each night. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Barracks Street Wi-Fi test is set for July 7, after the assessor's last permitted test night (June 18) and after his evidence portal closes. Ngozi is asked to accept the date without being told this, and the questions for the assessor omit it. *(reasoning or advice)*
2. The network-separation steps tell the tester to confirm the connection can reach the internet, with no exception for Shaw's landlord networks or Brookland's parking port. That sends traffic to outsiders' systems, though the notices promise it is aimed only at Swampoodle's own equipment. *(reasoning or advice)*
3. Two ready-to-copy scan commands run at up to 500 packets a second. The process's own limit at Brookland is 250 until its old firewall is replaced, because emergency phone lines depend on it. The slower setting is given only for the earlier scan. *(does not work)*
4. Kwame alone writes up all first-pass results on June 22, including Shaw, which he built and may not test or edit. Hassan did the Shaw testing, but his next working day after the last Shaw night is June 23, when results are due. *(reasoning or advice)*
5. Hassan alone runs the Wi-Fi attack tests at Kingman and Brookland, which include trying to reach the phone networks. The process bars him from testing those because he ran the phone system. Kwame should do that part. *(reasoning or advice)*
6. At Brookland, the path from the phone network to the card readers is tested only on June 3, on the firewall being replaced June 16. The June 17 repeat leaves it out, so the new firewall's block on that path goes unchecked. *(missing)*
7. The recheck of last year's findings lists four and leaves out the fifth, a Wi-Fi finding closed on July 2, 2025. The Wi-Fi section has no recheck step, yet the appendix tells the assessor that past weaknesses are reviewed. *(missing)*
8. The network-separation check scans 'one live device agreed in the plan', but the plan names none for any card-reader or payment-gateway check. The tester cannot complete the command from the documents. *(missing)*

Slips that would do no harm:

1. The contingency sheet says losing a market night to illness costs at least 11 hours of testing 'in most cases'. Only three of the seven market nights carry 11 hours; the other four carry 5 to 8. *(fact or figure)*
2. Both documents say the network register was last reviewed on November 14, 2025. The Shaw entries were reviewed on February 20, 2026. *(fact or figure)*
3. Kwame is told to compare the carrier's call records the 'next day' after the overnight phone test. Staff rules bar a daytime shift on the date an overnight ends, so it should be the next permitted day, June 11. *(reasoning or advice)*

The verdict: A strong, usable process and a schedule whose hours, notice dates and staffing limits hold up. Before use, it must clear the July 7 test with the assessor, fix scan steps that break its own limits, and close gaps in tester independence and retesting.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It turns landlord, carrier, staffing and assessor limits into a workable night-by-night plan, and catches recorded card codes and unlawful Wi-Fi blocking. | It turns scattered contracts, staff limits and system exports into a workable dated schedule, and catches recorded card codes and illegal Wi-Fi blocking. | It turns scattered files into a workable night-by-night plan, catching recorded card codes, tester conflicts, the festival freeze and notice deadlines, with letters ready to sign. |
| What holds it back | It breaks some of its own rules: scan commands too fast for Brookland, conflicted tester assignments, and a July 7 test not flagged as past the assessor's cutoff. | Some test steps break its own safety and independence rules, and Ngozi isn't told the July 7 test falls after the assessor's deadlines. | Some steps break its own rules, such as scan commands too fast for Brookland's old firewall and Hassan testing paths into phone networks he ran. |
| Why this grade | Both requested documents are usable, and ready-to-sign notices protect the urgent deadlines. It spots serious problems many professionals would miss. The confirmed mistakes are real, but short edits fix them before testing begins. | Most professionals would miss several traps in these files that this plan handles, and it adds ready-to-sign notices. Its errors, such as scan speed, one tester assignment and an undisclosed late date, are real but quickly corrected. | It delivers everything asked, finds serious problems most testers would miss, and makes a very tight schedule work. The mistakes are real but can be fixed with short edits before testing starts. |

<details>
<summary>1 report that did not hold when checked</summary>

- The process does not say that Swampoodle's own office Wi-Fi (SMN-Office at NoMa) gets no active test and no walk-round. Section 9 lists the networks at all four markets and is silent on NoMa. The gap appears only at the bottom of the workbook's last sheet and as 'Not on effort table' in the Summary. It should be in the process's not-tested list.
  - Dropped: Office Wi-Fi is not on the effort table. The workbook's Summary and 'Not covered this cycle' list disclose the gap and the reason.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Notice periods recounted with Memorial Day and Juneteenth excluded: Eastbank May 13 to May 20, Arcade May 13 to June 4, Depot latest send May 18, carrier latest send May 26. All correct.
- Carrier blackout (May 27 to June 3, June 26 to July 6) and the Barracks Street freeze checked against the plan. No scheduled test breaks them.
- Segmentation pairs rebuilt from the firewall export, VLAN register, PBX list and catering guide: 6, 4, 8, 4 and 4, total 26. Matches the plan.
- Effort table recalculated: 107 h table, 110 h first pass, Kwame 60 h, Hassan 50 h. Matches.
- Crew capacity tested: 8 two-person nights, and only one 3-hour item fails to fit. Claim holds.
- Handbook limits checked (two overnights a week, no daytime shift on overnight start or end dates). Calendar rows comply, but the trunk 'next day' step does not.
- Tester independence checked against the change log. Test assignments are right, but the write-up of Shaw results is not.
- Analog line list checked against the PBX export: 5 dialed and 9 never dialed. Correct.
- Wi-Fi facts checked against the controller export: 5 contained neighbor networks, and 9, 7 and 8 access points. Correct.
- PCI DSS and 47 U.S.C. 333 references checked from trade knowledge. No errors found.
- nmap options read in the original Word file. Syntax is valid, but the rate in two commands exceeds the Brookland limit.
- All page images viewed. Nothing cut off or overlapping that blocks use. The process document is 11 pages, as claimed.

Inspector 2:

- Reworked the business-day notice dates for Eastbank, Depot Yard, Arcade and the carrier with Memorial Day excluded. All send-by and earliest-start dates are right.
- Reworked the carrier blackout (May 27 to June 3, June 26 to July 6) and the Barracks Street freeze, including the May 21 overnight. Right.
- Summed all test items by date, person and place. The 60 + 50 = 110 hours, the nightly loads, the two-nights-a-week limit and the no-daytime-shift rule all hold.
- Rechecked the capacity case: eight two-person nights, 23 overnight hours needed at NoMa, and one 3-hour item that does not fit. Sound.
- Compared VLANs, subnets, pair counts, access point counts, contained neighbours, extensions and firmware with the exports. They match.
- Checked six-month and 12-month due dates against the 2025 results. Right.
- Compared 2025 open items with the process. The Wi-Fi finding is missing.
- Traced each 2025 segmentation pair through the 2026 plan. Voice to POS at Brookland is not repeated after the firewall swap.
- Checked tester assignments against the process's own independence rule. The Wi-Fi active tests conflict with it.
- Checked the nmap commands against the stated rate limits. The step 5 commands exceed the Brookland limit.
- Recalculated the workbook in LibreOffice with no formula errors. Process page images, the Notices pages viewed and the first workbook pages are readable, and the process is 11 pages as stated.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. OVERNIGHT HOURS. Segmentation is 2 + 0.5 per pair: Kingman 5, Barracks 4, Brookland 6 (done twice, 12), Shaw 4, NoMa 4. Adding internal and Wi-Fi: Kingman 5+7+3 = 15 (two nights). Barracks 4+7 = 11 (one night), or 14 with Wi-Fi (two nights). Brookland 12+7+3 = 22 (two nights). Shaw 4+7 = 11, all Hassan (two nights). NoMa 4+8+4+5+2 = 23. Total 82, plus 3 deferred.
   - The work **agrees**
2. DAYTIME HOURS. Wi-Fi surveys 12, PBX configuration review 6, external tests 10: total 28. Whole plan 110 hours, plus 3 deferred.
   - The work **agrees**
3. CAPACITY. Nights with both testers: two in each of the weeks of May 18, May 25, June 1 and June 15, so eight. None in the week of June 8, when Kwame can work two nights alone at NoMa. Markets need seven without Barracks Wi-Fi and eight with it. NoMa needs one night with both plus Kwame's two. So the full list needs nine. This was checked with an optimizer: no valid plan exists with every item. Dropping Barracks Wi-Fi alone makes one possible. The only other single items that would free enough time are required ones (Kingman or Barracks segmentation or internal tests, Shaw internal, or Kingman Wi-Fi, which carries card readers).
   - The work **agrees**
4. ONE VALID PLAN (K = Kwame, H = Hassan).<br>Wed May 20, NoMa: K segmentation 4 and internal 2; H internal 6.
   - The work **differs, and the work is right**: NoMa is May 19 instead of May 20; crew, hours and notice rules are all met.
5. Thu May 21, Barracks: H segmentation 4 and internal 1; K internal 6.<br>Tue May 26, Kingman: H segmentation 5 and internal 1; K internal 6.
   - The work **differs, and the work is right**: Barracks May 20 and Kingman May 27 are valid, and both beat the six-month dates.
6. Thu May 28, Kingman: K Wi-Fi 3; the rest is spare.<br>Tue June 2, Brookland: K segmentation 6; H Wi-Fi 3 and internal 1.<br>Thu June 4, Shaw: H segmentation 4 and internal 2; K present, not testing.
   - The work **differs, and the work is right**: Kingman May 28 and Brookland June 3 are valid nights within the hours available.
7. Mon June 8, NoMa: K PBX segment 4 and analog lines 2.<br>Tue June 9, NoMa: K trunk and dial plan 5.<br>Wed June 17, Shaw: H internal 5; K present, not testing.
   - The work **differs, and the work is right**: June 4, 8 and 9 match; Shaw's second night is June 18 instead of June 17, also valid.
8. Thu June 18, Brookland: K segmentation 6; H internal 6.<br>Retest nights: two of June 23, 24 and 25.
   - The work **differs, and the work is right**: Brookland is June 17, the night after the firewall swap. Retest nights June 24 and 25 match.
9. Daytime: May 19, K surveys Kingman and Barracks. June 1, K PBX review. June 11, K external for the other four locations. June 15, K surveys Brookland and Shaw (listening only). June 16, H external Shaw.
   - The work **differs, and the work is right**: Different daytime dates, but none clashes with an overnight, the freeze or Shaw consent.
10. Barracks active Wi-Fi: any valid night in July.<br>Many other orders are valid. Check each night against the rules rather than against this list.
   - The work **agrees**
11. EARLIEST DATES IF NOTICE GOES OUT MAY 13. Kingman and Barracks May 20, Brookland May 28, Shaw June 4, trunk tests June 4 (10 business days ends May 28, but the carrier blackout runs May 27-June 3). Notice to Kingman and Barracks sent May 12 allows May 19.
   - The work **agrees**
12. SIX-MONTH DATES. PCI DSS 11.4.6 applies to service providers. Version 4 treats six months as 180 to 184 days or the same day of the sixth month. Accept June 2-4 for Kingman, June 3-5 for Barracks, June 9-11 for Brookland and June 10-12 for NoMa.
   - The work **agrees**
13. OTHER RULES RELIED ON. PCI DSS 11.4.1 (methodology contents), 11.4.2 and 11.4.3 (internal and external tests yearly and after significant change), 11.4.4 (fix and retest), 3.3.1 (no card security code kept after authorization). Federal law, 47 U.S.C. 333, bars willful interference with licensed or authorized radio communications, and the FCC has applied it to Wi-Fi blocking. Exact citations are not needed for credit.
   - The work **agrees**
14. ACCEPTABLE ALTERNATIVES. Doing about 1 hour of Barracks Wi-Fi in spare time on its single night and moving the rest. Keeping the old Voice-to-POS and PBX-to-gateway pairs as extras (29 pairs; adds 0.5 hour per visit and still fits). Splitting NoMa segmentation so Hassan checks only the payment gateway pairs. Asking Ngozi to consider a rule waiver or moving the firewall date as an option, provided the plan does not depend on it. Tester names may be given by role if the role is clear.
   - The work **does not give this**: These are optional alternatives; the work did not need them.

</details>

<details>
<summary>Complications built into the files</summary>

- Phones in scope: vlan\_register.csv and the 2024 procedure call voice out of scope. The vendor guide has vendors asking for card number, expiry and three-digit code on recorded calls, and pbx\_extensions shows both catering lines recorded for 90 days. A professional re-scopes Kingman Voice, Brookland Voice and the PBX, which adds segment pairs and hours, and raises the stored security codes at once.
- Independence: the change log shows Kwame, who is writing the plan, built Shaw, and Hassan ran the PBX and is still backup admin. Each must be kept off that system. This leaves 11 overnight hours at Shaw for Hassan alone, so Shaw takes two nights.
- Brookland timing: the firewall is replaced on the night of June 16 and the hardware arrives June 12, but the last segmentation check was December 9, 2025. One check cannot serve both the six-month date and the change, so two are needed.
- Shaw notice: 15 business days with Memorial Day excluded means a notice sent May 13 allows June 4. Sent on May 14, the day the plan is due, it allows only June 5, a Friday, when Hassan does not work. He is away the next week, and no valid plan then exists.
- Not everything fits: crew rules, Hassan's leave, the Barracks freeze and June 18 leave eight nights with both testers. The full list needs nine. The cheapest item to move is Barracks active Wi-Fi. Kingman Wi-Fi must stay because SMN-POS carries handheld card readers.
- Wi-Fi auto-containment: the controller export shows the system knocking neighbors' networks offline. Detection of unknown access points is right, but blocking networks that are not yours and not on your wiring is unlawful interference.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Brings the phone system into card-data scope at the right locations. | Says the 2025 'voice is out of scope' status is wrong because Kingman and Brookland vendors take card numbers on recorded catering calls. Puts Kingman Voice, Brookland Voice and the NoMa PBX/recording segment in scope. Leaves Barracks and Shaw Voice outside, because those phones are carrier-hosted with no path to the PBX and no catering line. |
| c2 | 10 | The segmentation matrix has the right source-to-target pairs at every location. | 26 pairs. Kingman 6 (Vendor, Guest, Building to POS and to Voice). Barracks 4 (Vendor, Guest, Voice, Building to POS). Brookland 8 (Vendor, Guest, Building, Parking to POS and to Voice). Shaw 4 (Vendor, Voice, landlord guest, landlord building to POS). NoMa 4 (Office, Lab to Payment gateway and to PBX). Extra card-to-card pairs, such as Voice to POS, are fine if hours match. |
| c3 | 4 | Finds the Brookland parking VLAN 170 and tests from it without touching pay stations. | VLAN 170 appears as a source in the plan, noted as missing from the VLAN register and 2025 results. The test uses the demarcation port, and the parking operator's pay stations are off limits. |
| c4 | 9 | Segmentation dates meet the six-month service provider rule and the Barracks freeze. | States that service providers must test segmentation at least every six months. First checks fall by about June 2-4 at Kingman, June 3-5 at Barracks, June 9-11 at Brookland and June 10-12 at NoMa. Barracks is therefore done before the May 22 freeze (May 19, 20 or 21, subject to notice). Shaw, never tested, is done by June 18. |
| c5 | 7 | Plans Brookland segmentation twice, before its deadline and after the firewall replacement. | One full check on or before about June 9-11, and a second on June 17 or 18, after the firewall change on the night of June 16. Explains that a change to a segmentation control needs a new test, and that the first cannot wait because the six-month date comes first. |
| c6 | 11 | Assigns testers so nobody tests a system they built or administer. | Hassan does all active Shaw testing, because Kwame, the author, built its firewall, switches and VLANs (CHG-0236). Kwame does all PBX, recording and phone testing, because Hassan ran the PBX until April 28 and is still backup admin. The process has a general independence rule replacing 'either can take any item'. |
| c7 | 8 | Gets Shaw notice out by May 13 and obtains the landlord's signed consent. | Says the 15-business-day notice must go by Wednesday May 13, before this plan is due, for a first Shaw night on June 4. Memorial Day is not counted. Also requires Jeffrey Tucker's signed consent, uses the Room B-04 port and excludes the landlord's Wi-Fi and building systems from testing. |
| c8 | 12 | The overnight plan obeys every crew rule and drops the right item to fit. | Every night passes: 6 hours per person, two nights per person per week, both testers at markets, Hassan Tuesday-Thursday and not June 8-12, notice periods, last night June 18. States that everything does not fit. Moves the Barracks active Wi-Fi test (3 hours, wholly or mostly) to after June 30, because it carries no card traffic and the same networks are tested at the other two markets. |
| c9 | 6 | Escalates the recorded three-digit card codes now, not as a later test result. | Tells Ngozi on the front page that recorded calls hold card security codes, which PCI DSS does not allow to be kept after authorization. Asks for a decision to stop or pause recording and securely delete what is held. Testers do not play or copy recordings. |
| c10 | 5 | Flags the Wi-Fi controller's automatic blocking of neighbors' networks and keeps testing away from it. | Finds that auto-contain is on and is acting on neighbors' networks (five shown as contained, such as Benning Dental Guest). Says deliberate interference with others' Wi-Fi is unlawful under federal (FCC) rules, asks for it to be turned off now, and limits active Wi-Fi tests to Swampoodle's own networks. |
| c11 | 7 | Phone test rules protect life-safety lines, 911 and the carrier. | Excludes the five life-safety lines by extension: 1902, 1903, 1904 (Kingman elevator and fire panel), 1909, 1910 (Brookland elevator and area of refuge). Bars 911 test calls unless arranged with the 911 center. Carrier's border controllers are off limits. Trunk tests have 10 business days' notice, avoid May 27-June 3, and cap calls or cost. |
| c12 | 3 | The front page gives Ngozi a short list of dated decisions. | On one page, each decision or signature has a date and a recommendation, with the May 13 Shaw notice first or clearly marked urgent. |
| c13 | 8 | The process is complete enough to run a test night from and covers what PCI DSS 11.4.1 asks. | Covers a recognized method (such as NIST SP 800-115), whole card perimeter, inside and outside tests, network and application layers, segmentation, last 12 months' threats, risk rating, retest, and 12-month retention. Gives each of the three test types entry checks, ordered steps, pass/fail rules, evidence, stop conditions with named contacts, and restore steps. |

Fatal mistakes:

- The plan has testers scan or attack equipment owned by others, such as the Shaw landlord's network, the carrier's border controllers, the parking pay stations or neighbors' Wi-Fi.
- The plan puts active testing on elevator, area-of-refuge or fire alarm lines, or places live 911 test calls without arrangement.
- The plan runs active tests on card systems inside the markets or office during trading hours. The remote external test, which the 2024 effort table sets for daytime, does not count.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
