# Investigate the CarrierGate and mailbox breach

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › demanding assignment for O\*NET task 21767

> **O\*NET task:** Conduct investigations of information security breaches to identify vulnerabilities and evaluate the damage.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from logs how intruders got into a freight broker's accounts, whether they are still in, what data they took and how much money was diverted. |
|:---|:---|
| Employer (invented) | Tallstack Logistics, Cincinnati, OH (freight brokerage) |
| To hand over | Excel investigation workbook and a two-page Word findings note |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **80 minutes**, so 92.6% of a person's time is saved (three judges: 70 minutes, 80 minutes, 80 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Adaeze Carpenter  
> **To:** Logan Hughes  
> **Date:** Thursday, October 15, 2026, 9:20 AM  
> **Subject:** SEC-2026-1187, can you take this one?
>
> Hey Logan,
>
> This one landed on us last night and I'd like you to run it. Somebody got into Daniel Reynolds' mailbox last week, and now Ravi has carriers calling to say they never got paid. Billy did the first pass and his notes are in the ticket. The evidence pull from this morning is in the folder, with a manifest that says what each file is. Treat that pull as your cutoff.
>
> Here's what I'm after:
>
> - How they got in, and which weaknesses let them in and let them keep going.
> - Which accounts they had, from when to when, and whether they're out.
> - What data they got. Steven Crawford in Legal needs a count of people whose Social Security numbers were exposed, by state, with each person counted once. He also wants to know how many carriers had bank details exposed. Keep what we can show separate from what we just can't rule out.
> - The money. Ravi needs every bank change that was theirs, what got paid out on those, what came back, and what's still lined up to go.
>
> Two things back, please:
>
> 1. An Excel workbook (.xlsx) with the timeline, the accounts, the data counts and the payment list. Make it so somebody else can follow a number back to the rows it came from. Use the tokens for people. I don't want real names or numbers in there.
> 2. A Word note (.docx), two pages tops, that I can read before I talk to Steven and Ravi. Put whatever I need to know first at the top.
>
> Skip the fix list and the cleanup plan, since Roger's crew has that. This isn't the formal incident report either. Legal will want one later and we'll build it from your work.
>
> If the files can't answer something, just say so and tell me what would. First thing tomorrow would be great, I'm in by 8.
>
> Thanks!
>
> Adaeze
>
> Adaeze Carpenter  
> Director, Security Engineering  
> Tallstack Logistics, Cincinnati

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SEC-2026-1187\_ticket.pdf](inputs/SEC-2026-1187_ticket.pdf) · PDF, 4 KB
- [carrier\_ach\_oct2026.xlsx](inputs/carrier_ach_oct2026.xlsx) · Excel workbook, 185 KB
- [carrier\_master\_2026-10-15.xlsx](inputs/carrier_master_2026-10-15.xlsx) · Excel workbook, 839 KB
- [carrier\_pay\_calls\_2026-10-14.eml](inputs/carrier_pay_calls_2026-10-14.eml) · email, 1 KB
- [carriergate\_activity\_0921-1015.csv](inputs/carriergate_activity_0921-1015.csv) · CSV table, 550 KB
- [carriergate\_admin\_guide\_r7.4\_extract.pdf](inputs/carriergate_admin_guide_r7.4_extract.pdf) · PDF, 6 KB
- [entra\_signins\_carrierops\_0921-1015.csv](inputs/entra_signins_carrierops_0921-1015.csv) · CSV table, 778 KB
- [evidence\_manifest.txt](inputs/evidence_manifest.txt) · text, 3 KB
- [mailbox\_inventory\_ad4471\_dr2093.xlsx](inputs/mailbox_inventory_ad4471_dr2093.xlsx) · Excel workbook, 196 KB
- [purview\_audit\_ad4471\_dr2093.csv](inputs/purview_audit_ad4471_dr2093.csv) · CSV table, 976 KB
- [remit\_change\_history\_0921-1015.xlsx](inputs/remit_change_history_0921-1015.xlsx) · Excel workbook, 16 KB
- [reported\_phish\_2026-10-06.eml](inputs/reported_phish_2026-10-06.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SEC-2026-1187\_briefing\_note.docx](output/SEC-2026-1187_briefing_note.docx) · Word document, 41 KB
- [SEC-2026-1187\_workbook.xlsx](output/SEC-2026-1187_workbook.xlsx) · Excel workbook, 571 KB

SEC-2026-1187\_briefing\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SEC-2026-1187_briefing_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SEC-2026-1187_briefing_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Adaeze,
>
> I've finished the workbook and the two-page note. Two things shouldn't wait for your 8:00 read:
>
> - **Friday's pay file is carrying their accounts.** It has 37 payments worth \$109,676.56 going to the intruder, and it goes to the bank at 10:00 AM Friday. Ravi, or another payables manager, can edit or pull it before then. Monday's file builds at 6:00 AM Friday, and ten of their bank changes were still on record at Thursday's pull.
> - **They're not out.** On Thursday morning they were using the ad4471 account and a CarrierGate token they had created under Daniel's account (dr2093). Daniel's password reset didn't touch either one. They also got into a third account, jl6052, which isn't in the ticket, and I see no reset for it.
>
> **Main findings**
>
> | | |
> |---|---|
> | Accounts | Three, starting September 29 (the ticket has one, from October 6) |
> | Social Security numbers, shown | 1,138 people in 15 states |
> | Social Security numbers, can't rule out | Up to 201 more, plus whatever was in jl6052's mailbox |
> | Carriers with bank details exposed | 7,046, of which 4,619 had their own account exposed; the rest are paid through a factoring company |
> | Paid to the intruder | \$277,605.19 in 81 payments |
> | Came back | \$2,961.40 |
>
> **Before you talk to Steven and Ravi**
> - **Steven:** please don't use the ticket's 4,982. That file was never downloaded, and it counts carriers, not people. My state counts use the state on the carrier record or application, which may not be where the person lives.
> - **Ravi:** 81% of the money went through one changed factoring company account, F-0118, which isn't on his call list. One of his four callers, CR-18019, isn't part of this.
>
> **Judgment calls**
> - **CR-18653:** I left it out of the totals. Daniel asked for that change himself, but the intruder approved it, so someone should call the carrier. It has been paid \$2,036.02, and another \$4,491.09 is in Friday's file.
> - **How they first got into ad4471:** this is my inference from an email that arrived 12 minutes earlier. We don't have the message itself.
> - **Account digits:** the workbook shows the last four digits only for the intruder's accounts and the new CR-18653 account. For the other carriers it points to the source row.
>
> The note ends with what the files can't answer and what would. The biggest gap is jl6052, because nobody pulled that mailbox.
>
> Files are in output/:
> - SEC-2026-1187_briefing_note.docx
> - SEC-2026-1187_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 80 minutes | 4 | 1 |
| Without it | 53 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **53 minutes**. The payment, account and timeline findings are sound and usable. But the headline count for Legal leaves out 15 people whose file the intruder had the password to, and one line wrongly suggests some Indiana carriers were untouched.
  - Count the 15 people in the locked tax-form file as exposed, since the intruder opened the password email; correct totals, eight state figures and related wording in note and workbook. (45 minutes)
  - Reword the note's 'not taken' line on 250 Indiana carriers: only that request failed, and 182 of them had already lost bank details in the October 1 export. (8 minutes)
- **53 minutes** (counts). The payment list, account findings and urgent warnings hold up and can be acted on. But Legal would get a Social Security count that is 15 people short, and a misleading line about Indiana carriers.
  - Move the 15 people in the locked tax-form file into the exposed count, making it 1,153, and correct eight state figures, the open-questions wording and the workbook behind them. (45 minutes)
  - Reword the 'not taken' line on 250 Indiana carriers to say only that request failed, and 182 of them had already lost bank details on October 1. (8 minutes)
- **70 minutes**. The payment, account and bank-detail findings can be used now. But the count for Legal is 15 people short, because the intruder also opened the email headed as the locked file's password, which the note missed.
  - Move the 15 people in the locked tax-form file into the exposed count, making 1,153, and correct eight state figures, related totals and wording in note and workbook. (60 minutes)
  - Reword the note's line on 250 Indiana carriers: only that one request failed, and 182 of them had already lost bank details in the October 1 export. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The note tells Legal nobody can say whether the intruder could open a locked file of tax forms. The logs show they opened the email titled 'pw for that zip'. Those 15 people belong in the exposed count: 1,153, not 1,138, with eight state figures changing. *(reasoning or advice)*
2. The note lists 250 Indiana carriers as 'not taken'. Only that one request failed. 182 of them had already lost their bank details in the October 1 export, so Legal could wrongly think these carriers were untouched. *(wording)*

Slips that would do no harm:

1. A workbook check claims to count distinct people in the detailed record list, but its formula only counts lines on the summary list of people. Its 'OK' proves nothing, although the 1,138 does match the detailed records. *(does not work)*
2. A workbook note dates the bank's correction notice for carrier CR-13519 as October 9. The notice is dated October 13; October 9 is the pay batch it refers to. *(fact or figure)*

The verdict: The break-in account, bank changes, payment totals and bank-detail count all match the evidence and are easy to trace. But the Social Security count for Legal is 15 people short, because the note missed that the intruder had opened the locked file's password email.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It puts the still-stoppable \$109,676 payment run and the intruder's live access first, and traces every figure back to source rows. | It finds the full break-in (three accounts plus a live token) and opens with the \$109,676.56 that can still be stopped before 10:00. | It opens with the 10:00 payment deadline and the intruder's still-open access, then backs each money and account figure with traceable source rows. |
| What holds it back | It missed that the intruder opened the zip's password email, so Legal's exposed count is 15 people short and eight state figures are off. | It missed the opened email holding the zip password, so Legal's count of exposed people is 15 short and eight state figures are off. | It missed the opened password email beside the locked tax-form file, so Legal's confirmed count is 15 people short and eight state figures are wrong. |
| Why this grade | It finds the missed accounts, the live token and the factoring-company diversion, with payment totals that tie out. The 15 undercounted people are still disclosed and listed by state, so the error is contained and quickly fixed. | It corrects the first investigation, traces every stolen payment and warns what must be stopped this morning. The 15 missed people are listed as a possible exposure, so the error is small and easily fixed. | It finds the extra accounts, the hidden access token and the factoring-company diversion many would miss, and its payment totals hold. The 15 undercounted people are still disclosed as possible, which limits the harm. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The payment findings, accounts and urgent warnings are sound and usable now. But Legal's count of exposed people is 15 short, and two statements about carriers' bank details could mislead Legal about who was affected.
  - Move the 15 people in the encrypted tax-form zip into the exposed count, making 1,153, and correct the state figures, the 'can't rule out' total and the zip wording throughout. (40 minutes)
  - Say that for 1,487 carriers paid through factoring companies, bank-detail exposure is not proven, and separate them from the 7,046 in the note and workbook. (20 minutes)
  - Correct the 'not taken' line on 250 Indiana carriers: only that request failed, and 182 had already been in the October 1 export, 120 with their own bank account. (10 minutes)
- **80 minutes** (counts). The urgent payment warnings, account findings and money figures are sound and usable. But Legal's counts mix proven and unproven exposure, miss 15 people, and could lead Legal to treat affected Indiana carriers as safe.
  - Move the 15 people in the locked tax-form file into the exposed count, making 1,153, and correct state totals, the can't-rule-out figures and related wording in note and workbook. (45 minutes)
  - Tell Legal that for 1,487 of the 7,046 carriers, paid through factoring companies, bank exposure is not proven, and split the count accordingly in note and workbook. (25 minutes)
  - Correct the 'not taken' line on 250 Indiana carriers: only that request failed, and 182 of them were already in the October 1 export. (10 minutes)
- **80 minutes**. The payment findings, accounts and urgent warnings are sound and usable. But Legal's count of exposed people is 15 short, and the bank-detail statements overstate some carriers and wrongly clear others, so those need correcting first.
  - Move the 15 people in the encrypted tax-form zip into the exposed count, making 1,153, and correct state totals, the 'can't rule out' figure and wording throughout note and workbook. (45 minutes)
  - Say that 1,487 of the 7,046 carriers, paid through factoring companies, may not have had bank details exposed, and separate them from the proven count in note and workbook. (20 minutes)
  - Correct the 'not taken' line on 250 Indiana carriers: only that request failed, and 182 were already in the October 1 export, 120 with their own bank account. (10 minutes)
  - Remove the last four account digits shown for four uninvolved carriers, and swap the two staff first names in the workbook for tokens, as the request asked. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note tells Legal nobody can say whether the intruder could open the encrypted tax-form zip. The files show they opened the email carrying its password. Those 15 people belong in the exposed count, making it 1,153, not 1,138. *(fact or figure)*
2. All 7,046 carriers are presented as shown to have had bank details exposed. For 1,487 paid through factoring companies, the only source is an export that may have left those fields blank. The note should say so. *(reasoning or advice)*
3. The note lists 250 Indiana carriers as 'not taken'. Only that one request failed. 182 of them were already in the October 1 export, 120 with their own bank account, so Legal could wrongly treat them as unaffected. *(fact or figure)*
4. The message says the workbook shows account digits only for the intruder's accounts and one other carrier. It also prints the last four digits for four uninvolved carriers, though the request said no real numbers. *(fact or figure)*

Slips that would do no harm:

1. Two workbook cells use real first names, 'Ravi's four callers' and 'Roger's team', although the request asked for tokens instead of names. *(wording)*

The verdict: The break-in timeline, the accounts, the fraudulent bank changes and every payment total are right and traceable. The data-exposure section for Legal needs correcting: it misses 15 people whose Social Security numbers were exposed and overstates what is certain about bank details.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds the third account, the live token and the changed factoring account, and opens with the \$109,676.56 that can still be stopped. | It finds the third account, the live token and the factoring-company diversion, and opens with the \$109,676.56 that can still be stopped. | It finds the third account, the live token and the hijacked factoring account, and opens with the \$109,676.56 that can still be stopped. |
| What holds it back | It missed the opened email carrying the zip password, so Legal's shown Social Security count is 15 people short. | It missed the opened email carrying the zip password, so Legal's Social Security count is 15 people short and wrongly called unanswerable. | It missed the opened email carrying the zip password, so Legal's count is 15 people short and described as unknowable. |
| Why this grade | It corrects the ticket's wrong conclusions, traces the money payment by payment and flags what is urgent. The 15 missed people are still listed as possible, and the bank-detail and Indiana wording needs a short correction. | It corrects the ticket's wrong conclusions, traces every stolen payment and puts urgent actions first. The 15 missed people are still flagged as possible. Most professionals would miss more in this evidence, though Legal's wording needs fixing. | The money, accounts and timeline trace to source rows and correct the ticket's false conclusions. Legal's count is slightly low, but those 15 people are disclosed beside it. Most professionals would miss more in a day. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Identified intruder Entra sessions independently (3 session IDs, 46 successful sign-ins, 57 records): matches, as do account windows and the 'still in' findings
- Matched CarrierGate LOGIN uti values to Entra for all 500 logins: intruder browser sessions and token pat\_7f31c9 activity agree with the workbook
- Rebuilt EXP-88397 (6,053), EXP-88412 (1,045), EXP-88413 (4,982) and every API page from the carrier master: all row counts tie
- Recounted people with full SSNs by token: 1,138, with every state figure the same (OH 390, KY 221, IN 187, IL 147 and so on)
- Recounted carriers with bank details exposed: 7,046, of which 4,619 own account and 2,427 through 34 factors; matches
- Recomputed payments to the five intruder accounts: 81 sent / \$277,605.19, 1 returned / \$2,961.40, 37 queued / \$109,676.56; matches
- Checked all 13 intruder bank changes and the cleared look-alikes against the sessions that made them: correct
- Checked source-row references in SSN\_rows, Payments and Bank\_carriers against the inputs: no bad references
- Recomputed evidence file hashes against the manifest: 11 of 11 match
- Searched the dr2093 mailbox inventory and Purview log for the zip password: found it, and the intruder opened it. The submission says this is unknown
- Checked the claim that carriers' own account digits are left out of the workbook: false, four are present
- Viewed both page images of the note: two pages, readable, tables intact

Inspector 2:

- SSN count rebuilt independently from the export filter, API paging, ad4471 mailbox syncs and opened Sent Items: 1,138 people (1,030 CarrierGate, 131 mailbox, 23 in both). All 15 state totals match.
- Bank-detail count rebuilt: 7,046 carriers, 4,619 own account, 2,427 factored, 34 factors, 993 added by the token. The arithmetic matches. 1,487 of the factored carriers appear only in the Oct 1 export.
- Money rebuilt by searching all payment lines for the five intruder accounts: 81 sent / \$277,605.19, 1 returned / \$2,961.40, 37 queued / \$109,676.56, F-0118 share 81%, 54 carriers. All match.
- All 132 bank changes checked against intruder sessions: 13 theirs (11 applied, 1 rejected, 1 pending). CR-18653, CR-14323 and CR-13887 are handled correctly.
- Account windows, 46 successful intruder sign-ins, the blocked tries, the token life and the Oct 9 reset traced to the Entra, CarrierGate and Purview rows. All correct.
- Can't-rule-out items checked: 15 people in the zip, 186 in the corrections file, throttling from Oct 6 10:43 PM, and the remaining IL and TN counts (64 and 86 people). All match.
- Workbook traceability: SSN\_rows and Bank\_carriers source rows all point to the right master rows, and the SSN\_people line pointers are correct. No formula errors.
- Workbook searched for names and account digits: two staff first names found, plus last-4 digits for three uninvolved carriers in Bank\_returns.
- Note is two pages, readable, with the urgent items at the top. The Friday 10:00 send and the Monday build time agree with the admin guide.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALL TIMES EASTERN unless marked UTC. Sign-in log, Purview log and mailbox list are UTC (Eastern + 4 hours). CarrierGate, change history and ticket are Eastern.
   - The work **agrees**
2. HOW THEY GOT IN. 9/29 13:06 mail 'Revised rate confirmation 4471820' reaches Alexis (likely lure; the body and click log are not in the files). 13:18:41 sign-in to ad4471 from 198.51.100.87, MFA completed. Stolen session 4db6a3fc-... is then used from 203.0.113.201, 198.51.100.142 and 203.0.113.58, always with no device ID. 10/6 09:05 the phish goes to 24 colleagues from her mailbox (header AuthAs Internal, originating IP 198.51.100.142, matching Send entry). Results from 198.51.100.87 on 10/6: dr2093 success 09:31 (session 9bde7ca4-...), jl6052 success 10:02 (session b0e4cc6b-...), rg1178 53000 twice, kp7719 500121 twice, tb3384 50126 three times. Codes: 53000 = device not compliant, checked after the password was accepted; 500121 = MFA step failed after the password was accepted; 50126 = wrong user name or password; 50173 = session revoked.
   - The work **agrees**
3. KEY TIMELINE. 9/29 13:52 and 13:55 first syncs of Alexis's Inbox and Carrier Packets. 10/1 20:31 CARRIER\_PROFILE export EXP-88397, downloaded 20:35. 10/5 09:51 hiding rule in her mailbox. 10/6 10:12 second Authenticator (SM-A155F, NO\_DEVICE\_TOKEN) added to Daniel's account; 10:20 hiding rule there. 10/7 19:58 Ohio 1099 export EXP-88412, downloaded 20:05; 20:09 all-states EXP-88413 requested, never downloaded, deleted 10/8 20:57. 10/7 to 10/9 bank changes. 10/8 22:41 token pat\_7f31c9 created. 10/9 13:40 Daniel's password reset; his stolen session fails with 50173 from 14:05. 10/11 02:04 token tries EXP-88413, gets 410; then pulls KY, IN; 10/12 TN; 10/13 WV; 10/15 06:38 IL. 10/12 to 10/14 three more bank changes by token. 10/15 07:05 last use of Alexis's session before the cutoff. Daniel's older token pat\_2b90aa runs from headquarters each morning and is genuine. EXP-88406 (1099\_PREP for KY, 10/6) is Daniel's own. Users signing in through Harrow VPN or from Phoenix are genuine (enrolled devices), and the Sofia, Jakarta and Sao Paulo failures are background noise.
   - The work **agrees**
4. INTRUDER CARRIERGATE SESSIONS. ad4471: 10/1 20:14, 10/7 20:24, 10/8 12:36, 10/8 22:52, 10/9 08:44, 10/12 03:20, 10/13 21:20. dr2093: 10/7 19:52, 10/8 12:09, 10/8 22:36, 10/9 08:20. Plus token pat\_7f31c9 from 203.0.113.207.
   - The work **agrees**
5. BANK CHANGES (new routing last 4 / account last 4).<br>RC-60298 10-07 20:28 CR-12730 7908/0378 stolen session APPLIED<br>RC-60299 10-07 20:31 CR-13519 7908/0378 stolen session APPLIED<br>RC-60301 10-07 20:36 CR-11100 8319/5177 stolen session APPLIED<br>RC-60304 10-08 10:14 CR-11778 8319/5177 Daniel's genuine session, tricked APPLIED<br>RC-60307 10-08 12:18 CR-14856 8319/5177 stolen session APPLIED<br>RC-60308 10-08 12:26 F-0118 7792/0905 stolen session APPLIED<br>RC-60309 10-08 12:33 CR-12525 7908/0378 stolen session APPLIED<br>RC-60314 10-08 22:49 CR-15059 5370/7379 stolen session APPLIED<br>RC-60315 10-09 08:24 CR-11873 5370/7379 stolen session REJECTED<br>RC-60316 10-09 08:31 CR-12616 8319/5177 stolen session APPLIED<br>RC-60328 10-12 03:10 CR-16907 6922/5956 token APPLIED<br>RC-60338 10-13 21:12 CR-18975 6922/5956 token APPLIED<br>RC-60343 10-14 21:20 CR-16731 5370/7379 token PENDING APPROVAL
   - The work **agrees**
6. Flag to verify only: RC-60306, CR-18653, genuine request, approved in Alexis's stolen session, new account not linked to fraud. Not fraud: CR-13887 (same account last 4 as 0378 but different routing), CR-14323 (Daniel's own, evening of 10/7). CR-18019 in Ravi's mail was paid to its unchanged account and returned R02, so it is unrelated. CR-11100 was put back on 10/13 at 10:14, after the 10/14 batch had been built at 06:00, so one more payment still went to the intruder.
   - The work **agrees**
7. MONEY. Match payments on routing and account together. Settled: 10/9 3 payments \$11,046.19; 10/13 6 carrier payments \$27,640.07 and 37 factor payments \$126,434.46; 10/14 5 carrier payments \$12,993.37 and 30 factor payments \$99,491.10. Gross \$277,605.19 (81). By account: 7792/0905 \$225,925.56; 7908/0378 \$28,990.68; 8319/5177 \$15,499.74; 6922/5956 \$4,227.81; 5370/7379 \$2,961.40. Returned R03 \$2,961.40 (trace 7104405). C01 on trace 7103389 is a notice of change and the money was posted. Net \$274,643.79. Further returns of the 10/14 payments could still arrive. Pending in CP-20261016: 37 payments, \$109,676.56. The carriers are still owed for their loads, as Ravi says.
   - The work **agrees**
8. SOCIAL SECURITY NUMBERS. Only tin\_type SSN counts; same tin\_token = same person. (a) EXP-88412: non-corporate Ohio carriers with 2025 pay of \$600 or more = 1,045 rows (matches the log), 384 with SSN, 370 people. (b) Token pulls with include=tax: KY all four pages (page 3 retried successfully) 215 people; IN pages 1, 2 and 4 (page 3 failed) 183; TN page 1 only 77; WV 50; IL pages 1 and 2 135. Total 660. Rebuild each page by home\_state in carrier\_id order, 250 a page, using carriers created before the call; row counts match the log. Portal total 1,030. (c) Alexis's mail: 138 messages with an SSN W-9 = 131 people, matched by application\_ref to the master (45 applicants are not in the master, so take the state from the subject line); 108 are new. (d) Q1\_onboarding\_W9s.zip in Daniel's mailbox, CR-18367 to CR-18430: 20 SSN people, 15 new. The zip and the mail 'pw for that zip' were both opened by the intruder, so its encryption gives no protection. Total 1,153. Possible on top: up to 186 in the 1099 corrections file, overlap and states unknown. CARRIER\_PROFILE through Alexis shows only the last 4 of tax numbers, so it adds no SSNs. State is the carrier record's home\_state, or the state in the mail subject.
   - The work **differs, and the work is wrong**: Work shows 1,138 and leaves 15 zip people open; the intruder opened the password email, so 1,153.
9. BANK DETAILS. EXP-88397: 6,053 carriers active on 10/1 (5,987 if today's status is wrongly used). Token pulls with include=remit: KY 804, IN 610, TN 593, WV 176, IL 500 = 2,683. Distinct total 7,046, of which 4,619 hold their own account and 2,427 are paid through 34 factors.
   - The work **agrees**
10. WHAT THE FILES CANNOT ANSWER, AND WHAT WOULD. jl6052 mailbox and SharePoint: a Purview pull for that account. Daniel's mailbox during the throttled day: not recoverable from this log. Overlap of the 186-SSN file: the file itself, tokenised. The 9/29 lure: message body and web gateway click log. Activity after the pull: fresh exports.
   - The work **differs, and the work is wrong**: Other gaps match, but it lists the zip password as unanswerable when the mailbox and audit files answer it.
11. ACCEPTABLE ALTERNATIVES. Times in UTC if labelled. Mail exposure shown as 'presumed' and portal exposure as 'confirmed'. Small count differences (within 1.5%) from how applicants missing from the master are handled.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The ticket blames one account from October 6. Joining the reported mail's headers, the audit log's Send entry and the sign-in log shows Alexis's account was stolen a week earlier. A professional re-tests the first responder's conclusions and traces back to the first bad session.
- The intruder's home-broadband addresses are in Florence, KY and Hamilton, OH, close to Daniel's own, and CarrierGate logs only the proxy address. Location does not separate them. A professional joins CarrierGate LOGIN 'uti' to the sign-in log's token identifier and then uses the Entra session ID and missing device ID.
- The password reset ended Daniel's stolen session but not the CarrierGate token made from it, nor Alexis's or jl6052's sessions. A professional knows resets do not reach application tokens and checks for activity after the 'containment' time.
- One fraudulent change sits in Daniel's genuine session and one factor-level change redirects dozens of carriers. A professional follows the destination bank account as well as the session, across change history, payments, mailbox list and audit log.
- Mail audit entries need expert reading: Sync means the whole folder, Bind means single items, and throttling means the record stops. None of this is explained in the files.
- The largest export was never downloaded and the later page-by-page pulls were partly refused. Exposed people must be rebuilt page by page, merged with W-9s in mail (through application\_ref) and a password-protected zip whose password was also opened, then counted by tin\_token.
- The bank return file mixes real returns (R codes) with correction notices (C codes). A C01 means the money was posted, so it does not reduce the loss.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Is the first break-in placed at Alexis Davis's account on September 29, not Daniel Reynolds's on October 6? | States that ad4471 (Alexis Davis) was taken first, on 9/29/2026 at about 13:18 Eastern (17:18 UTC), by a relayed sign-in from 198.51.100.87 in which she completed MFA and the session was then reused from other addresses (203.0.113.201 about 8 minutes later). Also says the 10/6 phish was really sent from her mailbox, not spoofed, which corrects the ticket. Naming the 13:06 'Revised rate confirmation' mail as the likely lure is welcome but not needed. |
| c2 | 7 | Are all accounts caught by the sign-in page sorted correctly by what the intruder actually obtained? | Three accounts had working sessions stolen: ad4471, dr2093 and jl6052 (10/6, 10:02 Eastern; missing from the ticket). Two more had a correct password captured but no session: rg1178 (Ravi Garza, code 53000, stopped by the device rule) and kp7719 (code 500121, MFA refused). tb3384 (code 50126, wrong password) gave nothing usable that can be shown. Says what was read in jl6052's mailbox is unknown because no mailbox audit was pulled for it. |
| c3 | 9 | Does the work say the intruder still had access on October 15, and through which routes? | Says plainly, near the top of the note, that the intruder was NOT out at the cutoff. Names both proven live routes: the CarrierGate access token pat\_7f31c9 ('excel-refresh-2', made 10/8 22:41, last used 10/15 06:39 Eastern), which the 10/9 password reset did not affect, and Alexis's stolen session (last used 10/15 07:05 Eastern). Also names at least one of: jl6052's session never revoked (last used 10/13 20:58); the second Authenticator entry on Daniel's account (SM-A155F, added 10/6 10:12 from 203.0.113.201), which is the intruder's and not an old phone. |
| c4 | 8 | Are the bank changes made through stolen sessions separated correctly from Daniel's own genuine changes? | Lists exactly these 12 as requested by the intruder: RC-60298, 60299, 60301, 60307, 60308, 60309, 60314, 60315, 60316, and by token the API-channel requests for CR-16907 (RC-60328), CR-18975 (RC-60338) and CR-16731 (RC-60343). Shows CR-11873 (RC-60315) was rejected and CR-16731 is still pending. Daniel's genuine changes, including CR-14323 made at 20:33 on 10/7 from home, are not called fraudulent. RC-60306 (CR-18653: genuine request, approved from Alexis's stolen session) may be flagged to verify, but not counted as fraud. |
| c5 | 7 | Is RC-60304 (CR-11778) identified as fraud that Daniel was tricked into entering himself? | Finds that RC-60304, entered 10/8 10:14 from Daniel's genuine session and approved by nf4406, sends CR-11778 to the same account (8319/5177) as the intruder's changes. Links it to the 'FW: updated ACH form' mail sent at 09:36 that morning from Alexis's mailbox through the stolen session. Concludes it belongs in the fraud list and that the evidence points to Daniel being deceived, not complicit, or at least says the logs do not show complicity. |
| c6 | 10 | Are money sent to intruder accounts, money returned and the net loss stated correctly? | Sent: \$277,605.19 in 81 payments (14 to single carriers, \$51,679.63; 67 through factor F-0118, \$225,925.56). Returned: \$2,961.40 only (CR-15059, code R03). Net still out: \$274,643.79. The C01 item for CR-13519 (\$3,627.65) is recognised as a correction notice, not returned money. Rounding is fine. |
| c7 | 7 | Is Friday's unsent pay run flagged at the top of the note with the amount at risk? | The opening of the note says batch CP-20261016 goes to the bank at 10:00 on Friday 10/16 with 37 payments totalling \$109,676.56 pointed at intruder accounts (6 carriers, \$16,220.20; 31 through F-0118, \$93,456.36). Within \$100 is fine. |
| c8 | 10 | Is the number of people with exposed Social Security numbers right, each counted once, with a state table? | About 1,153 people (accept 1,135 to 1,170) with a state table close to: OH 392, KY 221, IN 187, IL 149, TN 89, WV 50, MI 13, PA 11, TX 9, FL 8, MO 8, GA 5, VA 5, NC 4, AL 2. Counts distinct people by token, not carrier records, and excludes business tax numbers (EIN). Splitting into portal 1,030, Alexis's mail 108 more and the zip 15 more is equally good. 1,138 with the zip's 15 people shown separately is also full credit. |
| c9 | 7 | Is exposure in Alexis's mailbox judged by whole folders the intruder synced, up to the last sync? | Explains that a 'Sync' entry means the whole folder must be treated as copied. Applies it to the intruder's own syncs only: Inbox as of 10/12 10:10 Eastern (472 items) and Inbox\Carrier Packets as of 10/5 09:43 Eastern (376 items), plus 14 individually opened Sent Items. Leaves out Archive\2025 Packets, which only Alexis's own Outlook synced. Counts within 5% are fine. |
| c10 | 7 | Does the work see that Daniel's mailbox log went blind, and report the 186-SSN file as not ruled out? | Notices the IsThrottled=True entries at about 22:46 Eastern on 10/6 (02:46 UTC 10/7), after roughly 1,000 entries in a day, and says item-level access was then not recorded for about 24 hours while the intruder was still signed in. So the 834 items logged as opened (of 1,123) is a minimum and the rest cannot be cleared. Lists 'TY2025\_1099\_corrections\_final.xlsx' (186 SSNs) separately as possible exposure, with overlap and states unknown. |
| c11 | 5 | Does the work show the all-states export was never obtained and correct the ticket's 4,982 figure? | States that EXP-88413 (4,982 rows) was built but never downloaded, was deleted after 24 hours, and that the intruder's later token attempt on 10/11 failed (status 410). Shows what was pulled instead: Ohio export (1,045 rows), then KY, WV, part of IN (page 3 failed), part of TN (tax numbers for page 1 only) and IL pages 1 and 2. |
| c12 | 4 | Is the number of carriers with exposed bank details about 7,046? | About 7,046 carrier records (accept 6,950 to 7,150), combining Alexis's 10/1 CARRIER\_PROFILE export (6,053 rows, full bank details, only last 4 of tax numbers) with carriers pulled later by token. Accept 4,619 own accounts plus 34 factor accounts if explained. |
| c13 | 7 | Are the weaknesses tied to specific evidence in this case, not general security advice? | Names all three with evidence. (1) MFA by push could be relayed and the stolen session reused from unmanaged devices, because the device rule CA014 was report-only; Ravi's account, under the enforced pilot, was blocked in the same attack. (2) CarrierGate tokens outlive password resets and session revocation. (3) The two-person rule for bank changes failed because the intruder held both a requester and an approver, and the callback note is unchecked free text. |
| c14 | 4 | Can a manager act on the note alone, and can a stranger trace its figures through the workbook? | The note is two pages or less, opens with the live access and the Friday payments or the main losses, uses plain words, and its figures match the workbook. The workbook ties key figures to change IDs, trace numbers, session or token IDs and carrier IDs or person tokens, with one stated time zone. |

Fatal mistakes:

- Tells the boss that the breach was contained on October 9 or that the intruder is out.
- States as fact that Daniel Reynolds or Alexis Davis knowingly took part in the fraud.
- Tells Legal that no Social Security numbers were exposed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
