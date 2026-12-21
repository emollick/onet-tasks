# Enter claims taken over from another administrator

[All jobs](../../../README.md) › [Office support](../../README.md) › [Insurance Claims and Policy Processing Clerks](../README.md) › demanding assignment for O\*NET task 23337

> **O\*NET task:** Enter insurance- and claims-related information into database systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Enter 40 workers' compensation claim numbers from an outgoing administrator into the Fund's claim system, and write a one-page memo on what needs action. |
|:---|:---|
| Employer (invented) | Kisatchie Timber Employers Fund, Shreveport, LA |
| To hand over | Six-tab Excel load workbook and one-page Word memo |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leticia Yoshida, Claims Operations  
> **To:** Jin Hamilton  
> **Date:** Monday, February 9, 2026, 7:52 AM  
> **Subject:** Gulf Meridian takeover load, need it Thursday noon
>
> Jin,
>
> We took claims administration back from Gulf Meridian on February 1. Their book has to be in ClaimBase before we go live Monday the 16th. You're doing the load.
>
> Everything is attached:
>
> - Maxine Morris's transfer email
> - Loss run valued 12/31/2025
> - January payment register
> - Joe Dunn's file abstracts
> - ClaimBase load template, code tables and load standards
> - Member coverage and the ClaimBase person extract
> - Excess program schedule and extracts
>
> Load the book valued at January 31, 2026. Every Gulf Meridian claim number needs to be accounted for, either in the load or on the EXCEPTIONS tab. The coding is yours to do.
>
> I need two things back by noon Thursday the 12th:
>
> 1. The completed load workbook (.xlsx), on our template, all six tabs filled in. Keep the column headings as they are. IT posts it as you send it.
> 2. A memo to me, one page (.docx). Tell me what you loaded, how it ties to Gulf Meridian's numbers, and what has to be acted on, by whom and by when. Put the most pressing first. I'll forward it to Sven Wagner, Bryan Simpson and the three adjusters, so they need to be able to act from it without opening the workbook.
>
> I'm in Baton Rouge with the Commission through Wednesday and won't be answering email. Make the calls you can make. Where it isn't your call, tell me whose it is.
>
> Leticia
>
> Leticia Yoshida  
> Claims Operations Manager  
> Kisatchie Timber Employers Fund  
> Shreveport, LA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ClaimBase\_code\_tables.xlsx](inputs/ClaimBase_code_tables.xlsx) · Excel workbook, 11 KB
- [ClaimBase\_load\_standards.pdf](inputs/ClaimBase_load_standards.pdf) · PDF, 7 KB
- [ClaimBase\_load\_template.xlsx](inputs/ClaimBase_load_template.xlsx) · Excel workbook, 9 KB
- [ClaimBase\_person\_extract.csv](inputs/ClaimBase_person_extract.csv) · CSV table, 4 KB
- [Excess\_program\_2022-2026.pdf](inputs/Excess_program_2022-2026.pdf) · PDF, 4 KB
- [GM\_file\_abstracts.pdf](inputs/GM_file_abstracts.pdf) · PDF, 35 KB
- [GM\_loss\_run\_2025-12-31.xlsx](inputs/GM_loss_run_2025-12-31.xlsx) · Excel workbook, 11 KB
- [GM\_payment\_register\_Jan2026.csv](inputs/GM_payment_register_Jan2026.csv) · CSV table, 11 KB
- [Maxine\_Morris\_transfer\_email.eml](inputs/Maxine_Morris_transfer_email.eml) · email, 2 KB
- [member\_coverage.csv](inputs/member_coverage.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ClaimBase\_load\_Gulf\_Meridian\_2026-01-31.xlsx](output/ClaimBase_load_Gulf_Meridian_2026-01-31.xlsx) · Excel workbook, 30 KB
- [Memo\_Gulf\_Meridian\_load.docx](output/Memo_Gulf_Meridian_load.docx) · Word document, 39 KB

Memo\_Gulf\_Meridian\_load.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Gulf_Meridian_load.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Leticia,
>
> The load workbook and the one-page memo are done. The load is 38 claims in 34 occurrences, valued 01/31/2026, with gross incurred of \$3,113,666.36. It ties to Gulf Meridian's loss run and January register in every bucket. All 40 of their claim numbers are accounted for. I checked the rows against the load standards but could not test-post to ClaimBase.
>
> **Please forward the memo to Sven as soon as you open it. Three excess notices can't wait:**
> - **Harold Meeks (death):** overdue. Gulf Meridian used the date of death as the loss date and notified Norfield. The accident was 12/19/2024, so Tallgrass is the carrier.
> - **Raymond Sibley and Anthony Lyles:** overdue. One falling log hurt both men, so they are one occurrence, and together they are over the reporting trigger.
> - **Roy Dell Carpenter:** due Friday the 13th.
>
> A fourth notice, for the October crew truck rollover, is due to Norfield on 02/20.
>
> **Also pressing**
> - **Weekly checks:** nine workers or survivors were last paid 01/30. Nothing in the files shows who paid them on 02/06 or will on 02/13.
> - **Thibodeaux settlement:** \$68,500 should go out by 02/20. The late-payment penalty is my reading of Louisiana law, so defense counsel should confirm it.
>
> **Not loaded:** Reggie Fant was hurt two days after Toledo Chip & Fiber's coverage ended. His claim is on EXCEPTIONS with its money, for Bryan to decide.
>
> **Judgment calls to know about**
> - Otis Landry's expense reserve and Nathaniel Crewe's medical reserve came out negative. I loaded both at zero, which adds \$3,062.60 to incurred until the adjusters set them.
> - Eugene Thibodeaux has two birth dates on file. I used Gulf Meridian's, 07/03/1955, and flagged it.
> - Seven claims had injury codes that could be argued another way. They are in the last row of EXCEPTIONS.
> - Where the files set no deadline, the 02/16 and 02/27 dates are mine.
> - The memo is dated Thursday the 12th, so "today" and "tomorrow" in it count from then.
>
> Occurrence descriptions show on the member portal, so I left names and private medical details out of them.
>
> Files are in output/:
> - ClaimBase_load_Gulf_Meridian_2026-01-31.xlsx
> - Memo_Gulf_Meridian_load.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every claim's money and it matches the old administrator's records. The four urgent insurer notices are right, judgment calls are flagged, and the one-page memo tells each person what to do and when.
- **Nothing** (counts). The money matches the old administrator's records to the cent. Every claim number is accounted for, the dates and carriers follow the rules, and the one-page memo tells each person what to do and by when.
- **Nothing**. Every claim is accounted for, the money agrees with the outgoing administrator's records, and hidden date, coverage and notice problems were caught. The one-page memo tells each person what to do and by when.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook loads 38 claims correctly, ties to the old administrator's figures to the penny and catches every overdue or upcoming excess insurer notice. The one-page memo says clearly who must act and by when. No real mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | It finds the missed and misdirected excess carrier notices, works out each deadline, and tells the right person exactly where to send them. | It catches late or missing excess carrier notices hidden in the files and ties every dollar back to Gulf Meridian's totals. | It catches the missed and misdirected excess carrier notices, with correct policies, amounts and deadlines, and ties every dollar back to Gulf Meridian. |
| What holds it back | The one-page memo is dense, with several unrelated follow-ups packed into single table cells for the later deadlines. | The one-page memo is dense, with several unrelated follow-ups packed into single table cells for each adjuster. | The one-page memo is dense, with several minor follow-ups packed into single table cells that adjusters must pick apart. |
| Why this grade | All 40 claim numbers are accounted for and the money reconciles to the cent. It catches wrong loss dates, linked accidents and overdue notices that most clerks would partly miss, and the memo can be acted on as it stands. | The load balances to zero, follows the standards and accounts for all 40 claim numbers. It finds buried traps most clerks would partly miss, and the memo tells each person what to do and by when. | The load balances to the penny, accounts for all 40 claim numbers and follows the standards. It finds costly problems most clerks would partly miss, and the memo says who must act and by when. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 40 claims from the loss run, January register and dated reserve notes: every FINANCIAL row matches. The only differences are Crewe's medical and Landry's expense outstanding, floored at zero and disclosed.
- Footed the CONTROL walk by bucket and compared it with the FINANCIAL tab and the memo table: all tie to \$3,113,666.36 gross, with register totals agreeing.
- Compared DOL, notice, DOB, SSN4, hire, off/RTW, member, type/status and litigation fields with the abstracts: every difference is a supported correction (Meeks, Stackhouse, Robinson, Pruitt, Boudreaux, Broussard, Vela, Grubbs) and is on EXCEPTIONS.
- Matched claimants to the person extract by SSN4 and DOB: existing IDs are used correctly, and the same-name different people (Lyles, Gaines, Medina) have new IDs.
- Checked member coverage on each corrected date of loss: only Fant fails, and he is correctly held out with his money listed.
- Worked the excess terms for each occurrence: Y flags, policies, triggers and 30-day dates hold (Sibley/Lyles \$260,100; Carpenter 02/13; rollover \$409,400, 02/20). Medina is correctly N at \$361,000.
- Checked part, nature and cause codes against the code tables and the current diagnosis: all are valid and defensible, with the arguable ones disclosed.
- Checked the MSP tab: MBI format including the Coley O-to-zero fix, ORM and TPOC for Thibodeaux, Weems and Landry, and U for Hutchins, Odom, Vela and Delgadillo. All sound.
- Checked the template: headings unchanged, six tabs, true dates, codes and SSN4 held as text with leading zeros, all descriptions 90 characters or fewer, no names or sensitive details in them.
- Checked the adjuster rule on all 38 claims and the memo's names, claim numbers, weekdays, amounts and one-page length: all correct.

Inspector 2:

- Rebuilt all 38 FINANCIAL rows from the loss run, the 109 register lines and the January reserve notes in date order. Every bucket and the gross incurred of 3,113,666.36 matched to the cent.
- Footed the January register: indemnity 34,400.00, medical 49,375.59, expense 10,090.00, recoveries -6,500.00. This agrees with Gulf Meridian's email and with CONTROL.
- Re-added CONTROL line by line. The subtotal foots in every bucket, the reserve changes total 115,053.90, the negative-reserve lines total 3,062.60, and the difference is zero.
- Compared dates, SSN4, hire and notice dates, member, type and status with the file abstracts. Every changed or blanked value is correct and explained on EXCEPTIONS.
- Matched people to the ClaimBase extract. Existing IDs are right for Carpenter, Thibodeaux, Moss, Webb/Robinson, Boudreaux and Fuller. Lyles, Gaines Jr. and Medina are correctly new people.
- Tested occurrences against the policy wording. The 05/21/2024 log drop and the 10/16/2025 rollover are each grouped correctly, Crain is correctly separate, and 34 occurrences is right.
- Tested the excess reporting triggers. Sibley/Lyles 260,100, Carpenter 266,200, rollover 409,400 (indemnity and medical) and the Meeks death are all reportable. Medina at 361,000 and Thibodeaux at 229,355 are correctly N.
- Checked the notice deadlines: 02/13/2026 for Carpenter and 02/20/2026 for the rollover are right, and Meeks and Sibley/Lyles are overdue. Carriers and policy numbers are right.
- Checked coverage on the loss date. Fant (07/02/2025) falls after Toledo's 06/30/2025 end date and is correctly held out with his money. Stackhouse is covered at 11/30/2023.
- Checked MSP: the U, Y and N calls, the Coley MBI letter O corrected to zero, the Thibodeaux ORM end and TPOC of 68,500 on 01/22/2026, Weems with no TPOC, and Landry with ORM N. All are sound.
- Checked part, nature and cause codes against the injury notes and code tables. All are supportable, and the arguable ones are disclosed.
- Checked adjuster assignments against the three-step rule. All are correct.
- Checked the template headings (unchanged), descriptions (all 90 characters or fewer), and codes and SSN4 (stored as text with leading zeros kept).
- Read the memo and message against the workbook. The memo is one page, its amounts, owners and dates agree with the workbook, and no drug-screen, hepatitis or surveillance details are disclosed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS: 39 loss run claims plus one new January claim (GM-26-0004 Delgadillo) make 40 numbers. Less Fant (held) and less one for the Boudreaux duplicate gives 38 claims in 34 occurrences. Types: 28 LT, 9 MO, 1 FT. Seven loaded claims are closed: Crewe, Vela, Hale, Wimberly, Broussard, Santos, Blanchard. Keeping Crewe closed or reopening him with a flag are both acceptable. BRIDGE (gross incurred): loss run 12/31/2025 net 2,991,752.72 + recoveries 15,000.00 = 3,006,752.72 gross. Less Fant 12,702.86. Plus Delgadillo 1,500.00. Plus January reserve changes 115,053.90: Carpenter +30,000.00, Tillery +24,000.00, Arceneaux +40,000.00, Moss shoulder +20,598.90, Thibodeaux +9,355.00, Fuller -5,000.00, Castille -3,900.00. Plus payments above reserve 3,062.60: Landry 2,650.00 and Crewe 412.60. Equals 3,113,666.36. Total paid 2,114,509.57; total outstanding 999,156.79. January register: IND 34,400.00, MED 49,375.59, EXP 10,090.00, recoveries 6,500.00. The bridge may be laid out differently if it ties. EXCESS: Hutchins, 2022, retention 400,000, incurred 350,400.00, amputation, notice given 09/14/2022. Carpenter, 2023, 500,000, incurred 266,200.00 with expense; crossed 250,000 on 01/14/2026; notice due 02/13/2026. Sibley 171,200.00 + Lyles 88,900.00 = 260,100.00, 2024; already above 250,000 at 12/31/2025, so notice was due by 01/30/2026 at the latest. Netting the 15,000 recovery or dropping expense wrongly puts it under. Meeks, 2024, death, 293,411.08; the administrator knew by 01/07/2025, so notice was due about 02/06/2025. Rollover, 2025, 750,000: 409,400.00 without expense; it stood at 369,400.00 after 01/07 and crossed 375,000 on 01/21/2026; notice due 02/20/2026. Anyone who counts expense gets a wrong crossing date of 01/07. Medina 382,400.00 with expense, 361,000.00 without, so N. Reporting Medina as a courtesy is fine only if the field stays N. Thibodeaux 229,355.00 is below 250,000. HUTCHINS DATES: the notice date is 09/14/2022, not the 09/19 acknowledgment. OTHER CODES that are acceptable but not scored: Robinson part 34 or 39, nature 78; Tillery part 90 or 46, nature 28 or 90; Sibley part 21, nature 28, cause 75; Fuller cause 45; Castille part 61, nature 34, cause 56. Any sensible code is fine where this guide is silent. Hearing loss nature 31 is wrong because that code is for traumatic loss only. Cause 98 for hearing loss is the common miss. Cause 89 for Hale is wrong because the code for a fellow worker is 74. PLACES: the rollover was in Columbia County, Arkansas and Fuller's accident in Panola County, Texas. Jurisdiction is LA for every claim. MISSING DATA: Vela's birth date is blank and flagged. Grubbs's hire date of 11/12/2025 falls after his 11/05/2025 accident, so it is left blank and flagged, or loaded only with a clear flag. PAYMENTS THAT NEED COVER: Gulf Meridian stopped issuing on 01/31. The last weekly checks were 01/30 for Hutchins 612, Carpenter 704, Meeks's widow 668, Medina 702, Moss 662, Tillery 688, Arceneaux 655, Pruitt 540 and Ebarb 570, total 5,801 a week. The next were due 02/06 and 02/13, before go-live. The files do not say who is paying, so asking someone to confirm is the right handling. Sibley's monthly SEB of 1,120 is similar. The Thibodeaux settlement of 68,500 is approved but unpaid. LEGAL BASIS: Louisiana's waiting period is the first week of disability. The weekly benefit question of when the first week is later paid does not affect any answer.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- One accident spread over several claim numbers (abstracts, excess extracts). Four crew members in one rollover were set up separately, one with the wrong date. Two men hit by the same log work for different members. The excess policy counts one accident as one occurrence whatever the number of workers or members. A professional links them by place, time and facts, then adds the money together.
- Excess notice depends on the year (excess extracts, register, abstracts). Tallgrass policies count claim expense toward the 50% trigger and Norfield policies do not. Both ignore recoveries. This makes Carpenter (266,200 against 250,000) and the log accident (260,100 against 250,000) reportable and leaves Medina (361,000 against 375,000) not reportable. The rollover crossed only on 01/21/2026.
- Wrong dates of loss (abstracts, coverage file, excess extracts). Two disease claims carry diagnosis dates and one fatality carries the death date. Disease takes the last day of last exposure. Death follows the accident. Stackhouse looks uncovered until his date is fixed. Fant also looks uncovered and really is. The Meeks correction shows that the fatality notice went to the wrong carrier.
- Medicare reporting knowledge the files do not supply (abstracts, MSP tab). SSDI leads to Medicare after 24 months. An old 'no match' goes stale at 65. An MBI never contains the letter O. An old HICN is not an MBI. A court-approved settlement is dated at approval. Denied claims carry no ongoing medical responsibility. An indemnity-only settlement does not end it.
- WCIO coding from narrative (abstracts, code tables). The outgoing administrator's cause words mislead. The code follows the event that caused the harm and the current diagnosis, such as 52 Continual Noise for hearing loss and 48 Vehicle Upset when a driver swerves for a deer.
- January roll-forward (loss run, register, abstracts). Reserve changes are stated two ways, total incurred or outstanding, and fall between payments, so date order matters. Voids restore the reserve. Two payments overran the reserve, so outstanding is zero and the adjuster must be told.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | FINANCIAL tab column totals are right at January 31, 2026. | Totals over the loaded claims, within \$1 each. Paid: IND 720,903.28, MED 1,258,953.79, EXP 134,652.50. Outstanding: IND 537,550.43, MED 418,833.86, EXP 42,772.50. Recoveries 21,500.00. Gross incurred 3,113,666.36. |
| c2 | 8 | Outstanding balances are right on ten claims with January reserve changes, voids or overspent reserves. | At least 9 of 10 right. Carpenter MED 49,455.66. Tillery MED 39,545.75. Arceneaux MED 51,610.00. Moss shoulder (GM-25-0266) MED 33,370.00. Thibodeaux IND 45,000 / MED 23,500 / EXP 1,487.50. Fuller IND 1,200.00. Castille IND 0. Batiste MED 15,394.90. Landry EXP 0 with EXP paid 11,150.00. Crewe MED 0 with MED paid 23,097.50. |
| c3 | 9 | Claims from one accident share one occurrence, and unrelated claims do not. | Crew truck rollover: Tillery, Arceneaux, Pruitt and Brandt share one occurrence dated 10/16/2025. Loose log at Chatham: Sibley (M-1017) and Lyles (M-1004) share one occurrence dated 05/21/2024 although their employers differ. Crain, hurt the same day as the rollover, is separate. Total 34 occurrences and 38 claims. |
| c4 | 9 | Date of loss is corrected for Stackhouse, Robinson and Meeks. | All three loaded with the right DOL, fund year and excess policy. Stackhouse 11/30/2023, 2023, TXC-23-00418 (last exposure; he is loaded, not held for lack of coverage). Robinson 12/27/2024, 2024, TXC-24-00418 (last exposure). Meeks 12/19/2024, 2024, TXC-24-00418 (accident date, not death date). The changes are on EXCEPTIONS. |
| c5 | 8 | Finds that the Meeks fatality notice went to the wrong excess carrier. | The Meeks occurrence shows EXCESS\_RPT = Y with EXCESS\_NOTICE\_DT blank. The memo says the 01/13/2025 notice went to Norfield (2025 policy), that the accident falls under Tallgrass TXC-24-00418, that Tallgrass has no notice, that it is long overdue, and that Sven Wagner must send it now. |
| c6 | 10 | Exactly the right five occurrences are marked reportable to excess, with correct notice dates. | EXCESS\_RPT = Y on exactly five: Hutchins (notice 09/14/2022), Carpenter, the Sibley/Lyles log accident, Meeks, and the crew truck rollover. The last four have blank notice dates. Medina is N (\$361,000 without expense, below \$375,000). The memo or EXCEPTIONS gives due dates of 02/13/2026 for Carpenter and 02/20/2026 for the rollover, and calls the log accident overdue. |
| c7 | 11 | Injury codes are right on a fixed list of 20 coding checks. | At least 18 of these 20. CAUSE\_CD: (1) all four rollover claims 48; (2) Thibodeaux 46; (3) Stackhouse 52; (4) Robinson 97; (5) Vela 03; (6) Hale 74; (7) Batiste 77; (8) Odom 54; (9) Moss knee 30; (10) Moss shoulder 61; (11) Hodge 57; (12) Boudreaux 68; (13) Blanchard 07; (14) Ebarb 28; (15) Stroud 05; (16) Dupree 17. NATURE\_CD: (17) Stackhouse 72. PART\_CD: (18) Vela 91; (19) Arceneaux 63; (20) Carpenter 43. |
| c8 | 6 | Medicare responsibility and settlement fields are right for the four beneficiaries who need them. | Thibodeaux: ORM Y, ORM\_TERM\_DT 01/22/2026, TPOC\_DT 01/22/2026 (judge's approval, not the 12/11/2025 mediation), TPOC\_AMT 68,500. Weems: ORM Y, no end date, no TPOC for the indemnity-only settlement. Coley: ORM Y, no end date. Landry: ORM N (denied), nothing else. |
| c9 | 5 | Stale or faulty Medicare status and ID data are caught. | Hutchins is not N: U (or Y with a flag), because SSDI from February 2023 brings Medicare about February 2025. Odom is U: he turned 65 on 01/19/2026, after his query. Vela and Delgadillo are U: never queried. Coley's MBI is not loaded with a letter O: either 5RN0CY8PV31 with a zero, or blank, and flagged. Weems's old HICN is not loaded as an MBI; the field is blank and flagged. |
| c10 | 7 | Three odd records are handled properly: Fant, the double Boudreaux claim and the misposted Moss MRI. | All three. Fant (GM-25-0217) is off the data tabs, date unchanged, listed with paid 10,165.16 and outstanding 2,537.70 and sent to Bryan Simpson. GM-25-0188 and GM-25-0203 are one claim, DOL 06/10/2025, both numbers shown, incurred 37,561.40. The \$1,485.00 shoulder MRI stays on Moss's knee claim and is flagged for a journal to the shoulder claim. |
| c11 | 4 | Existing people are matched to their ClaimBase IDs, and look-alikes are not. | Existing IDs: Carpenter P-00421, Boudreaux P-00446, Robinson P-00474 (filed as Latasha Webb), Thibodeaux P-00799 (birth day and month swapped; flagged), Moss P-01001 on both claims, Fuller P-01603. New IDs for Willie Gaines Jr., Anthony Lyles and Jorge Medina, whose namesakes in the extract have different birth dates. |
| c12 | 4 | Claim type is corrected for two claims and adjuster assignments follow from everything else. | Broussard is LT (12 days off on full salary). Vela is MO (5 days off, within Louisiana's one-week waiting period). Adjusters: Marquez 13, Castro 17, Smith 8. Brandt, a medical-only claim, goes to Marquez because his occurrence is reportable. |
| c13 | 3 | Occurrence descriptions are safe and useful for members to read. | Every description says plainly what happened, in 90 characters or fewer. None has a worker's name, the drug screen (Gaines), hepatitis C (Castille), surveillance or the roofing rumor (Medina), legal advice, blame or reserves. |
| c14 | 7 | The memo lets each reader act on the urgent items without the workbook. | About one page. Excess notices come first, with Carpenter's 02/13 date. It names who does what and by when. It walks \$2,991,752.72 net (or \$3,006,752.72 gross) to \$3,113,666.36. It also raises money now due from the Fund: weekly checks stopped after 01/30 for nine people (\$5,801 a week), or the unpaid \$68,500 Thibodeaux settlement. |

Fatal mistakes:

- Fant's 07/02/2025 loss date is changed, or he is loaded under a member with no coverage, so the whole batch rejects.
- The FINANCIAL tab still carries December 31 balances, with January activity not applied.
- Any made-up value is keyed as fact, such as a birth date for Vela, a hire date for Grubbs or an MBI for Weems.
- The workbook is not on the template or leaves out a substantial share of the claims without saying so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
