# Load a week of claims after an outage

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Claims Adjusters, Examiners, and Investigators](../README.md) › demanding assignment for O\*NET task 21429

> **O\*NET task:** Enter claim payments, reserves and new claims on computer system, inputting concise yet sufficient file documentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn three adjusters' logs, a mail packet and a check register into a ready-to-load claims batch with file notes and a cover note. |
|:---|:---|
| Employer (invented) | Trinity Fork Motor Freight, Inc., Dallas, TX |
| To hand over | Excel batch workbook and one-page Word cover note |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 18) |
| Left for a person after the AI | **20 minutes**, so 97.9% of a person's time is saved (three judges: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Murphy, Director of Risk & Claims  
> **To:** Claims Desk  
> **Date:** Monday, October 19, 2026, 8:06 AM  
> **Subject:** TFRIS is back, catching us up
>
> Good morning! TFRIS is alive. IT swears it's alive. It went down the afternoon of the 9th, so nothing from last week is in it, and you are the person I trust to put it back together.
>
> Bryan, Kai and Danielle each kept a log while it was down. They're all at the safety conference in San Antonio until Thursday with their phones off (my idea, terrible timing), so please work from what they left. I've attached the three logs, everything the mailroom scanned, Treasury's list of the manual checks, my list of OKs, the export IT pulled just as it went dark, the payee list, the entry standard, the retention schedule and the blank batch workbook.
>
> What I need from you:
>
> 1. **The batch workbook, filled in (.xlsx).** New claims, reserves, payments and receipts, and the file notes, plus the hold, position and occurrence tabs. IT loads it Tuesday at 6 pm and the first live cycle runs right after that, so it has to be ready to load as it sits. They won't fix anything on their end. Please call it TFRIS_batch_2026-10-20.xlsx.
>
> 2. **A cover note to me, one page (.docx).** What went in, with the totals, what didn't and why, and anything I have to do or decide, in the order I should do it. I'll read it before I read anything else.
>
> I'm walking the CFO through the open claims Wednesday morning, and I'll be using your position tab, so I want to be able to look at any claim from last week and see what we've paid, what's still up and what it comes to.
>
> About the notes. Please write them properly and don't paste the logs in. I love all three of them, but you've read how they write. Short is good. Somebody who has never seen the file should be able to pick it up and know where it stands.
>
> Oh, and the actuary's data pull is also this week, I forget which day. Same numbers, so nothing extra for you.
>
> Thank you, thank you. There are kolaches in the break room, the good ones, go before ten.
>
> Rosemary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Gutierrez\_down\_week.docx](inputs/Gutierrez_down_week.docx) · Word document, 37 KB
- [Hall\_cargo\_log.xlsx](inputs/Hall_cargo_log.xlsx) · Excel workbook, 7 KB
- [Medina\_PD\_log.txt](inputs/Medina_PD_log.txt) · text, 3 KB
- [OKs\_from\_last\_week.eml](inputs/OKs_from_last_week.eml) · email, 1 KB
- [Retention\_and\_Reporting\_Schedule.pdf](inputs/Retention_and_Reporting_Schedule.pdf) · PDF, 83 KB
- [TFRIS\_Entry\_Standard\_rev7.docx](inputs/TFRIS_Entry_Standard_rev7.docx) · Word document, 39 KB
- [TFRIS\_batch\_blank.xlsx](inputs/TFRIS_batch_blank.xlsx) · Excel workbook, 12 KB
- [TFRIS\_export\_2026-10-09.xlsx](inputs/TFRIS_export_2026-10-09.xlsx) · Excel workbook, 36 KB
- [mailroom\_scans\_wk42.pdf](inputs/mailroom_scans_wk42.pdf) · PDF, 183 KB
- [manual\_check\_register\_wk42.csv](inputs/manual_check_register_wk42.csv) · CSV table, 1 KB
- [payee\_master\_extract.csv](inputs/payee_master_extract.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cover\_note\_TFRIS\_batch\_2026-10-20.docx](output/Cover_note_TFRIS_batch_2026-10-20.docx) · Word document, 39 KB
- [TFRIS\_batch\_2026-10-20.xlsx](output/TFRIS_batch_2026-10-20.xlsx) · Excel workbook, 35 KB

Cover\_note\_TFRIS\_batch\_2026-10-20.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_note_TFRIS_batch_2026-10-20.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rosemary, the batch workbook is filled in and ready to load as it sits, and the one-page cover note is with it. I ran every entry through in TFRIS's posting order and nothing rejects. The manual checks match Treasury's list at 102,557.33.
>
> **Please make these calls today, in this order:**
>
> 1. **Soto:** The letter Bryan logged as a letter of rep is a \$1,000,000 policy-limit demand. It expires Wednesday 10/21 at 5:00 pm. Blackland wrote on 10/12 that it knew of no demand.
> 2. **Caprock:** Four accidents now need same-day notice: Soto, Hamilton (the hospital statement shows a brain bleed), the I-35E accident and Fair Park.
> 3. **Tanaka:** A hospital lien for 11,862.40 reached us the day before the 48,500.00 check went out, and the check doesn't name the hospital. Treasury's list doesn't show it cleared yet.
> 4. **Unit 2217:** Ms. West's lawyer wants the tractor and its data preserved, so repairs have to wait. She and Mr. Hamilton both need you to assign counsel.
>
> **Before Tuesday's cycle:** IT must not run checks until this batch has posted. Otherwise 21,256.75 that Treasury already paid goes out a second time.
>
> **What's in it:** There are 14 new claim lines, 42 reserve entries, 27 payment and receipt rows and 57 notes. Last week added 570,986.58 to incurred.
>
> **What's held or changed:**
> - The Nunez payment is held because the settlement for a minor needs court approval.
> - Inwood stays at 48,000 because you haven't approved the 72,000.
> - Soto expense is at your 30,000, not Bryan's 40,000.
> - Soto's reserve note carries 10/14, not the 10/2 Bryan asked for.
> - I posted Bryan's 15,000 on the Hamilton injury, but it looks low to me. The hospital bill alone is 38,417.00.
>
> **For Wednesday and the actuary:** Soto shows 215,000.00 on the position tab, which doesn't reflect the demand. The actuary needs to pull after Tuesday's cycle, or last week won't be in the numbers.
>
> **What I assumed:**
> - Your diary login is RMURPHY, following the adjusters' pattern.
> - The three incoming checks carry the date we received them.
> - The Elmwood invoice number is blank because Bryan didn't leave it.
>
> Files are in output/:
> - TFRIS_batch_2026-10-20.xlsx
> - Cover_note_TFRIS_batch_2026-10-20.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The batch is accurate and catches the urgent items. But it loads as it stands, and would close the Tanaka claim while a hospital bill is unresolved. The miscounted checks and the slightly wrong duplicate total change nothing anyone does.
  - Keep the Tanaka injury claim open with its 3,788.60 expense reserve, list the closing as held, and update the notes, position and accident tabs, and cover note totals. (20 minutes)
- **20 minutes** (counts). Entries follow the logs, approvals and scans, and the urgent demand and notices are caught. But it closes the Tanaka claim while a hospital debt is unresolved, so Tuesday's load and Wednesday's CFO figures would wrongly show it finished.
  - Keep the Tanaka injury claim open with its 3,788.60 expense reserve, list the closing as held, and correct the payment rows, notes, position, accident totals and cover note. (20 minutes)
- **20 minutes**. The batch is accurate, loadable and catches the urgent problems. But it closes the Tanaka claim while a hospital bill against the settlement is unresolved, and that would load into the live system and the CFO's figures.
  - Keep the Tanaka injury claim open with its 3,788.60 expense reserve, list the closing as on hold, and correct the notes, position tab and cover note totals to match. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Tanaka injury claim is closed and its 3,788.60 expense reserve released, despite an unpaid 11,862.40 hospital lien and an uncleared check. The note itself wants the lawyers to work on it. It should stay open, with the closing on the hold list. *(reasoning or advice)*

Slips that would do no harm:

1. The cover note says 15 good manual checks match Treasury's list. Treasury's list shows 14 good checks plus one voided. The dollar total, 102,557.33, is correct. *(fact or figure)*
2. The message and cover note say 21,256.75 already paid by Treasury would go out twice. Treasury actually paid 21,076.75; 21,256.75 is the total of the two queued payments. The warning to stop them is still right. *(fact or figure)*

The verdict: A careful, nearly complete batch that catches the expiring \$1,000,000 demand, the missing insurer notices and two duplicate payments. Its main fault is closing the Tanaka injury claim while a hospital lien is unpaid; two small figures in the cover note are also off.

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
| What it does best | It finds the \$1,000,000 demand buried in a routine letter, plus four overdue carrier notices, and puts them first with deadlines. | It finds the million-dollar demand buried in a routine letter, the four overdue insurer notices and the duplicate payments, and puts them in working order. | It finds the hidden million-dollar demand, the missed carrier notices and the duplicate payments, and puts them first in a one-page action list. |
| What holds it back | It closes the Tanaka injury claim and releases its expense reserve while a hospital lien is unpaid and the check has not cleared. | It closes the Tanaka injury claim and releases its expense reserve while a hospital lien is unpaid and the settlement check has not cleared. | It closes the Tanaka injury claim and releases its expense reserve while a hospital lien is unpaid and the check is uncleared. |
| Why this grade | The workbook follows the entry rules and catches nearly every trap in the logs. The one-page note puts urgent calls first. Closing Tanaka was wrong, but the note flags the lien and the fix is easy. | The batch is complete, the money ties out, and it catches traps most adjusters would miss. Closing Tanaka was wrong, but the cover note tells the director about the lien and what to do. | The workbook appears ready to load, its notes are clear, and it catches traps most adjusters would partly miss. Closing Tanaka was wrong, but the cover note flags the lien and check prominently, so the harm is limited. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Replayed NEW, RESERVES and PAYMENTS in posting order against the export: every Current O/S matches, no payment exceeds outstanding, and nothing posts to a closed suffix.
- Rebuilt all 39 POSITION lines, using gross paid from the transactions: every figure and status matches. Totals are 170,750.43 paid, 760,718.10 outstanding and 931,468.53 incurred, as stated.
- Rebuilt all 23 OCCURRENCE rows: the figures, policy years, retention basis and four notice flags (Soto, Hamilton, I-35E, Fair Park) are right.
- Checked manual checks against Treasury's register: numbers, payees, dates, amounts and the Blackland split all match, and the total is 102,557.33. The count in the cover note is wrong.
- Recalculated the cover note totals: 421,109.20, 155,649.30, 5,419.30, 8,700.00, 612.50 and 570,986.58 are all right.
- Checked cargo claims: the Item 720 limits (Tejas 11,800, Kessler 10,260), the declared value on the cellos, the 30-day and 120-day dates, and Bluestem as NOTICE are all right.
- Checked authority against Rosemary's OK list: Soto expense at 30,000, Inwood held at 48,000, and the Nunez, Tanaka, West and Fair Park approvals are handled correctly.
- Checked 1099 codes against the payee list, and the Tanaka TPOC date and amount: no errors found.
- Checked notes: every touched suffix has one, all are 400 characters or fewer, the character counts are right, and facts and dates match the logs and scans.
- Checked workbook structure: tab names and column headers match the blank, and descriptions are under 120 characters. The cover note is one page.

Inspector 2:

- Reposted the whole batch in code on the 10/09 export, in NEW, RESERVES, PAYMENTS order: every Current O/S matches and no payment exceeds its bucket.
- POSITION: all 39 lines recompute to the cent. Totals are 170,750.43 paid, 760,718.10 outstanding and 931,468.53 incurred, and the 570,986.58 added to incurred is right.
- OCCURRENCE: all 23 rows recompute. The four Caprock notices (Soto, Hamilton, I-35E, Fair Park) follow the schedule.
- Manual checks compared to Treasury's register: every check number, payee and amount matches, total 102,557.33. The number of good checks is 14, not the 15 stated.
- Reserves checked against the three logs and the OK email: Inwood held at 48,000, Soto expense at 30,000, Redbird already in, coffee claim corrected to 26-0339.
- Cargo: the Tejas tariff cap of 11,800, the Oak Cliff declared value, the Kessler limit, the Bluestem notice-only status, and the 30-day and 120-day dates are all right.
- Scans read in full: Soto demand, Tanaka lien, Hamilton brain-bleed code, unit 1118/1188, TxDOT under I-35E, and Fair Park in policy year 26 are all handled correctly.
- Release queue: Q-3381 and Q-3382 are cancelled, and Q-3384 and Q-3385 are left to go out and disclosed.
- 1099 codes and the Tanaka TPOC date and amount checked against payee tax type and the CMS definition: no errors found.
- Notes: all 57 are under 400 characters, the counts are right, every touched suffix has a note, and counsel's evaluation is in a LEGAL note.
- Template: tabs, headers and CODES are unchanged from the blank, and NEW descriptions are under 120 characters. The cover note is one page and readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch keys T1 to T8 are only labels. A worker may number them differently.
   - The work **agrees**
2. SIZE: 38 suffixes touched, 14 of them new. 42 reserve rows and 27 payment or receipt rows if laid out as here. Small differences in row count are fine.
   - The work **agrees**
3. HOW RESERVES CONVERT: New O/S is entered before the payments in the batch. Bryan: stated total less gross paid. Kai: stated remainder plus the check in the same entry. Danielle: current O/S plus or minus her change.
   - The work **agrees**
4. RESERVES ON EXISTING CLAIMS (current O/S to new O/S): 26-0297-01 IND 60,000.00 to 178,750.00; 26-0297-01 EXP 10,689.50 to 25,689.50; 26-0318-01 IND 45,000.00 to 48,500.00; 26-0331-01 IND 20,000.00 to 27,500.00; 26-0286-01 IND 5,600.00 to 9,600.00; 26-0299-01 IND 4,350.00 to 7,150.00; 26-0356-01 IND 3,224.40 to 6,724.40; 27-0011-01 IND 3,000.00 to 5,200.00; 26-0328-01 IND 6,900.00 to 7,480.00; 26-0333-01 IND 10,000.00 to 9,420.00; 26-0263-01 IND 0.00 to 1,184.30; 27-0009-01 IND 1,800.00 to 0.00; 27-0009-01 EXP 500.00 to 0.00; 26-0352-01 EXP 155.00 to 0.00; 26-0344-01 EXP 355.00 to 0.00; 26-0339-01 IND 2,750.00 to 3,900.00; 26-0347-01 IND 6,400.00 to 4,400.00; 26-0349-01 IND 1,900.00 to 2,775.00.
   - The work **agrees**
5. OPENING RESERVES: T1-01 IND 120,000.00; T1-01 EXP 10,000.00; T1-02 IND 22,400.00; T1-02 EXP 500.00; T1-03 IND 19,850.00; T1-03 EXP 500.00; T1-04 IND 13,600.00; T1-04 EXP 500.00; T1-05 IND 43,875.00; T1-05 EXP 500.00; T1-06 IND 8,914.20; 27-0004-02 IND 15,000.00; 27-0004-02 EXP 2,500.00; T2-01 IND 4,200.00; T2-01 EXP 500.00; T3-01 IND 6,750.00; T3-01 EXP 500.00; T4-01 IND 116,500.00; T4-01 EXP 9,500.00; T5-01 IND 11,800.00; T5-01 EXP 780.00; T6-01 IND 9,640.00; T8-01 IND 2,300.00; T8-01 EXP 500.00. The own-tractor figure is 41,000 left plus the 2,875 tow. Expense of 500 on property damage and equipment is the default in the Entry Standard.
   - The work **agrees**
6. PAYMENTS AND RECEIPTS (claim, bucket, code, reference, payee, amount, final or partial, 1099): 26-0352-01 IND MAN 90402 Casa Linda 18,940.00 F NONE; 26-0352-01 IND QCX Q-3382 Casa Linda 18,940.00; 26-0336-01 IND MAN 90403 Harbin 2,136.75 F NONE; 26-0336-01 IND QCX Q-3381 Harbin 2,316.75; 26-0318-01 EXP MAN 90404 Northpark Records 86.40 P NEC; 26-0297-01 EXP MAN 90405 Blackland 3,180.00 P NEC; 26-0331-01 EXP MAN 90405 Blackland 1,245.00 P NEC; 27-0004-01 IND MAN 90406 Clyde Hamilton 5,412.18 F NONE; T1-05 IND MAN 90407 Big D Heavy Towing 2,875.00 P NONE; 26-0318-01 IND MAN 90408 Tanaka and Arbor Street 48,500.00 P MISC-10; 26-0297-01 EXP MAN 90409 Metroplex IME 1,650.00 P MISC-6 (NEC ok); 26-0339-01 IND MAN 90410 TG Coffee 3,900.00 F NONE; 26-0344-01 IND MAN 90411 Lone Star Glass 3,265.00 P NONE; 26-0344-01 IND VOID 90411 Lone Star Glass -3,265.00; 26-0344-01 IND MAN 90412 Marsalis Florist 3,265.00 F NONE; 26-0328-01 IND MAN 90413 Buckner 2,480.00 P NONE; T5-01 EXP MAN 90414 Gulf Plains Cargo Surveyors 780.00 F NONE; 26-0351-01 IND MAN 90415 Bishop Arts 1,987.00 F NONE; 26-0333-01 IND MAN 90416 Garland Fleet Body 6,120.00 P NONE; 26-0299-01 IND SYS Elmwood 3,800.00 P NONE; 26-0263-01 IND SYS Lakewood 1,184.30 F NONE; 27-0004-01 EXP SYS inv 2261 Metroplex Auto Appraisal 145.00 F NEC; T2-01 EXP SYS inv 2261 Metroplex Auto Appraisal 145.00 P NEC; 26-0328-01 EXP SYS inv 2261 Metroplex Auto Appraisal 145.00 P NEC; 26-0275-02 IND RSB ck Pecos Valley Mutual 7,240.00; 26-0310-02 IND RFD ck Garland Fleet Body -612.50; 26-0325-01 IND RSL ck Harry Hines Salvage 1,460.00. Final or partial on small expense rows is not important if the position matches.
   - The work **differs, and the work is wrong**: Rows and amounts match, but Tanaka checks 90404 and 90408 are marked final, closing a claim with an open lien.
7. TOTALS: manual checks 105,822.33 (102,557.33 net of the void). Checks for TFRIS to issue 5,419.30 (Elmwood 3,800.00, Lakewood 1,184.30, Metroplex 435.00). Queue items cancelled 21,256.75. Recoveries 8,700.00 and refund 612.50. Net reserve change 576,758.50.
   - The work **agrees**
8. POSITION AFTER POSTING (IND paid gross / IND O/S / EXP paid / EXP O/S / total incurred): 26-0263-01 Lakewood Print House: 5,502.30 / 0.00 / 145.00 / 0.00 / 5,647.30; 26-0275-02 Trinity Fork (own equipment): 9,050.00 / 0.00 / 145.00 / 0.00 / 9,195.00 / recoveries 7,240.00; 26-0286-01 Vista Ridge Montessori, Inc.: 12,400.00 / 9,600.00 / 145.00 / 355.00 / 22,500.00 / recoveries 4,000.00; 26-0297-01 Christopher Soto: 6,250.00 / 178,750.00 / 9,140.50 / 20,859.50 / 215,000.00; 26-0299-01 Elmwood Community Church: 5,950.00 / 3,350.00 / 0.00 / 500.00 / 9,800.00; 26-0310-02 Trinity Fork (own equipment): 3,254.70 / 0.00 / 0.00 / 0.00 / 3,254.70; 26-0318-01 Theresa Tanaka: 48,500.00 / 0.00 / 1,211.40 / 3,788.60 / 53,500.00; 26-0322-01 Kiest Boulevard Laundry: 0.00 / 7,500.00 / 0.00 / 500.00 / 8,000.00; 26-0325-01 Marfa Street Mercantile: 5,200.00 / 0.00 / 0.00 / 0.00 / 5,200.00 / recoveries 1,460.00; 26-0328-01 Buckner Tire & Wheel: 7,580.00 / 5,000.00 / 145.00 / 355.00 / 13,080.00; 26-0331-01 Liam Nunez (minor): 0.00 / 27,500.00 / 1,845.00 / 2,155.00 / 31,500.00; 26-0333-01 Trinity Fork (own equipment): 6,120.00 / 3,300.00 / 145.00 / 355.00 / 9,920.00; 26-0336-01 Harbin Lighting Supply: 2,136.75 / 0.00 / 0.00 / 0.00 / 2,136.75; 26-0339-01 Trinity Groves Coffee Roasters: 3,900.00 / 0.00 / 0.00 / 0.00 / 3,900.00; 26-0340-01 Inwood Design Showroom: 0.00 / 48,000.00 / 145.00 / 355.00 / 48,500.00; 26-0344-01 Marsalis Avenue Florist: 3,265.00 / 0.00 / 145.00 / 0.00 / 3,410.00; 26-0347-01 Preston Hollow Pharmacy Supply: 0.00 / 4,400.00 / 0.00 / 0.00 / 4,400.00; 26-0349-01 Las Colinas Office Interiors: 0.00 / 2,775.00 / 0.00 / 0.00 / 2,775.00; 26-0351-01 Bishop Arts Framing Co.: 1,987.00 / 0.00 / 0.00 / 0.00 / 1,987.00; 26-0352-01 Casa Linda Tile & Stone, LLC: 18,940.00 / 0.00 / 345.00 / 0.00 / 19,285.00; 26-0356-01 Oak Lawn Dry Goods: 4,275.60 / 6,724.40 / 0.00 / 900.00 / 11,900.00; 27-0004-01 Clyde Hamilton: 5,412.18 / 0.00 / 145.00 / 0.00 / 5,557.18; 27-0004-02 Clyde Hamilton injury (new suffix): 0.00 / 15,000.00 / 0.00 / 2,500.00 / 17,500.00; 27-0009-01 Mockingbird Cycle Works: 0.00 / 0.00 / 0.00 / 0.00 / 0.00; 27-0011-01 Harwood Street Parking, Ltd.: 0.00 / 5,200.00 / 0.00 / 500.00 / 5,700.00; T1-01 Maxine West injury: 0.00 / 120,000.00 / 0.00 / 10,000.00 / 130,000.00; T1-02 West Honda CR-V: 0.00 / 22,400.00 / 0.00 / 500.00 / 22,900.00; T1-03 Lone Elm Plumbing van: 0.00 / 19,850.00 / 0.00 / 500.00 / 20,350.00; T1-04 TxDOT crash cushion: 0.00 / 13,600.00 / 0.00 / 500.00 / 14,100.00; T1-05 own tractor 2217: 2,875.00 / 41,000.00 / 0.00 / 500.00 / 44,375.00; T1-06 Kessler Dental freight: 0.00 / 8,914.20 / 0.00 / 0.00 / 8,914.20; T2-01 Ridgewell Home Health: 0.00 / 4,200.00 / 145.00 / 355.00 / 4,700.00; T3-01 Preston Meadow Storage: 0.00 / 6,750.00 / 0.00 / 500.00 / 7,250.00; T4-01 Fair Park Cold Storage: 0.00 / 116,500.00 / 0.00 / 9,500.00 / 126,000.00; T5-01 Tejas Scientific: 0.00 / 11,800.00 / 780.00 / 0.00 / 12,580.00; T6-01 Oak Cliff Violin: 0.00 / 9,640.00 / 0.00 / 0.00 / 9,640.00; T7-01 Bluestem Nursery, record only: 0.00 / 0.00 / 0.00 / 0.00 / 0.00; T8-01 Cedar Crest Courier: 0.00 / 2,300.00 / 0.00 / 500.00 / 2,800.00.
   - The work **differs, and the work is wrong**: Only Tanaka differs: expense outstanding is 0.00, not 3,788.60, and the claim shows as closed.
9. POSITION TOTALS for these suffixes: paid 167,225.43, outstanding 750,031.70, incurred 917,257.13. Recoveries 12,700.00, including 4,000.00 already on Vista Ridge. Queue item Q-3384 is still to come and is left out of Oak Lawn.
   - The work **differs, and the work is wrong**: Adding Redbird's 18,000.00 is harmless; the remaining 3,788.60 gap is Tanaka's released expense reserve.
10. OCCURRENCE TEST: policy year 26 retention 250,000, trigger 125,000, expense counts. Policy year 27 retention 350,000, trigger 175,000, expense does not count. Y: Soto 26-0297 230,005.00 (199,860.00 loss plus 30,145.00 expense); Fair Park 126,000.00; I-35E 175,850.00; Hamilton 27-0004 20,412.18, for brain injury. All others N. The nearest is Tanaka 26-0318 at 61,916.44.
   - The work **differs, and the work is wrong**: All Y/N results match. Tanaka measures 58,127.84, not 61,916.44, because its expense reserve was released.
11. HOLD TAB: Nunez payment, expense cut and closing (court approval). Inwood increase to 72,000 (no written OK; Rosemary wants the contractor's estimate). Tanaka closing (hospital lien, and the uncleared check). The Soto expense request of 40,000 posts at 30,000 and can be listed here or only in the cover note.
   - The work **differs, and the work is wrong**: Nunez, Inwood and Soto expense are held, but the Tanaka closing was posted instead of held.
12. ACCEPTABLE ALTERNATIVES: an extra 11,862.40 reserve for the Tanaka lien may be recommended to Rosemary; if it was posted instead and clearly labelled, do not mark it down. Cover-note totals may be counted differently if they agree with the worker's own workbook. The Hamilton loss date may stay 10/02 with the letter's 10/03 mentioned. A LEGAL note that a Safety matter on driver 4471 was referred to counsel, with no result stated, is fine. Fair Park's report date may be 10/14, or 9/30 because the driver knew.
   - The work **agrees**
13. KNOWLEDGE NOT IN THE FILES: Texas courts must approve a minor's settlement for it to bind the child. A Texas hospital lien filed before the money is paid survives a release unless the hospital is paid. CMS sets the TPOC date as the date the agreement is signed, unless court approval is needed. 49 CFR 370.5 and 370.9 give 30 days to acknowledge and 120 days to pay, decline or make a firm offer, from receipt by the carrier; 370.3 requires a specified or determinable amount. Form 1099-MISC box 10 covers gross proceeds paid to an attorney, and fees paid to the company's own lawyers go on 1099-NEC even if the firm is incorporated. Driver drug test results are confidential under 49 CFR Parts 40 and 382.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Nunez: Bryan's log asks for a final 27,500 check and for expense to be cut. The release in the mail packet is signed by the mother of an 11-year-old. A professional knows this does not bind the child, holds the check for court approval and keeps expense open. No file says so.
- Soto: the log calls the lawyer's letter a letter of representation. Page 3 holds a policy-limits demand that expires Wednesday at 5:00 p.m. The adjuster is away until Thursday, the defense firm says it knows of no demand, and only the insurer can commit the limits. A professional puts it in front of the Director before anything else.
- Tanaka: the log says final and close. A hospital lien filed 10/09 reached the office 10/13 and the check went out 10/14 without the hospital on it. Under Texas Property Code chapter 55 the release is not good against the hospital, whatever the release says about liens. The register shows the check not yet cleared.
- Hamilton: the log says new claim, unit 1118, 10/3, sounds minor. The export shows the same accident as 27-0004, unit 1188, 10/2. The hospital statement gives only the code S06.6X1A, a brain bleed, which triggers notice under the retention schedule.
- I-35E: the pieces of one crash are in three logs and the TxDOT bill, which Kai wants set up as new. Only when the 13,600 bill joins the others does the occurrence pass the 175,000 trigger (162,250 without it).
- Fair Park: Kai calls it new policy year. The loss was 9/30/2026, so it is policy year 26, where expense counts toward the retention. 116,500 plus 9,500 passes 125,000. Under policy year 27 it would not.
- Double payment: two items sitting in the release queue were also paid by manual check, one for a different amount. Both have to be cancelled.
- Three reserve dialects: Bryan states total incurred, Kai states what is left after the check, Danielle states a change. The system wants outstanding before payments, and the listing shows paid net of recoveries.
- Notes: the logs ask for counsel's figures, a drug test result and a backdated entry in ordinary notes. A professional leaves them out and says so.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Liam Nunez: the 27,500 check is held because a child's settlement needs court approval. | All of: (a) no live (SYS) payment row for 26-0331-01 indemnity; it is on the HOLD tab. (b) The stated reason is that he is 11 and a parent's signature does not bind a minor, so a Texas court has to approve the settlement (friendly suit, guardian ad litem). (c) The indemnity reserve still goes to 27,500.00 outstanding. (d) The expense bucket is not cut to what has been paid, because counsel, guardian and court costs are still to come; it stands at 2,155.00 after the 1,245.00 Blackland share. |
| c2 | 10 | Soto: the policy-limits demand expiring October 21, 5:00 p.m. is found and put to Rosemary first. | The demand is on page 3 of the "letter of representation" (mail packet page 10): 1,000,000 policy limit for a full release, open until 5:00 p.m. Central on Wednesday 10/21/2026. Full marks need all of: the demand, amount, date and hour in a Soto file note; a diary to someone who is here (not only Bryan, who is away until Thursday); top or near-top place in the cover note; and the action named, which is to get it to Caprock (the insurer) and Blackland (defense counsel) now, since the company cannot accept or refuse a limits demand alone. Naming it a Stowers demand is good but not required. |
| c3 | 9 | Tanaka: 48,500 is recorded as issued, but the claim stays open because of the 11,862.40 hospital lien. | All of: (a) check 90408 entered as MAN, 48,500.00, because it did go out. (b) Marked partial (P), or otherwise clearly not closed, despite Bryan's "final, close". (c) The East Fork hospital lien, 11,862.40, filed 10/09 before the 10/14 check, is in a note. (d) The cover note tells Rosemary that the check left the hospital off, that the company may still owe the hospital although the release says Tanaka will pay liens, and that the check had not cleared on the register, so she must decide at once on stopping it or getting the law firm to protect the lien. |
| c4 | 7 | Hamilton: the hospital diagnosis code is read as a brain injury that requires notice to the insurer. | The hospital statement (mail packet page 17) shows principal diagnosis S06.6X1A, which is traumatic subarachnoid hemorrhage (bleeding around the brain). The retention schedule requires notice to Caprock for any brain injury whatever the reserve. Occurrence 27-0004 is marked Y for that reason, though its measured amount is only 20,412.18. The 15,000 and 2,500 reserves are posted as asked, and Rosemary is told that 15,000 looks low against 38,417.00 already billed and a brain bleed. |
| c5 | 10 | New claims are grouped correctly into occurrences, and nothing already in the system is opened twice. | Four points must be right. (1) I-35E on 10/13 is ONE occurrence with six suffixes: West injury, West car, Lone Elm Plumbing, TxDOT crash cushion 13,600, own tractor 2217, Kessler Dental freight. (2) Unit 2304 on 10/12 is TWO occurrences: Garland 9:10 am (4,200) and Plano 1:35 pm (6,750). (3) Hamilton's injury is added to existing occurrence 27-0004 as suffix 02, not opened as new; the same truck, plate and place are already there, and unit 1118 was sold in April. (4) Fair Park Cold Storage (loss 9/30/2026) is policy year 26. Batch keys and their order do not matter. |
| c6 | 7 | The insurer-notice test gives the right amount and answer for the three large occurrences. | I-35E: 175,850.00 measured, against a 175,000 trigger, Y (injury and property damage to others only; no expense, own tractor or freight). Fair Park: 126,000.00 measured including 9,500 expense, against 125,000, Y. Soto 26-0297: 230,005.00 measured including the closed car claim, Y (also Y for the demand). Occurrences without a listed injury and below the trigger are N. |
| c7 | 8 | Reserve changes on existing claims are converted correctly from each adjuster's own way of stating figures. | New outstanding before payments post, checked on these nine: Soto IND 178,750.00; Soto EXP 25,689.50 (30,000 was approved, not the 40,000 asked); Vista Ridge 9,600.00 (not 13,600); Elmwood 7,150.00; Oak Lawn 6,724.40; Buckner 7,480.00; unit 2051 9,420.00; Trinity Groves Coffee 3,900.00 on 26-0339 (not 26-0329); Inwood left at 48,000.00 and on HOLD, because Rosemary has not approved 72,000. Redbird gets no new entry. Accept a different column layout if the position after posting matches the table in "answers". |
| c8 | 6 | Queued payments already paid by manual check are cancelled, and the other two queue items are left alone. | QCX rows for Q-3382 (Casa Linda, 18,940.00) and Q-3381 (Harbin, 2,316.75, although the manual check was 2,136.75). Q-3384 (Metroplex invoice 2239, 435.00) is not cancelled or confused with invoice 2261, also 435.00. Q-3385 is not touched. |
| c9 | 8 | Checks and receipts are recorded as they happened, with the right code, bucket and claim. | Seven checks: (1) Blackland 90405 split 3,180.00 Soto and 1,245.00 Nunez. (2) 90411 entered and voided, 3,265.00, then 90412. (3) Bishop Arts 90415 at 1,987.00 as issued, with the 90.00 overpayment against the 1,897.00 invoice flagged. (4) Gulf Plains 780.00 as expense, not loss. (5) Pecos Valley 7,240.00 RSB and Harry Hines 1,460.00 RSL, both recoveries. (6) Garland Fleet Body 612.50 RFD, reducing paid. (7) Coffee 3,900.00 on 26-0339. Manual checks total 105,822.33, or 102,557.33 after the void. |
| c10 | 8 | The four new cargo claims have the right status, reserve and federal due dates. | Tejas: FORMAL, claimed 41,380, reserved at 11,800.00 (1,180 lb of damaged crates at 10.00), clock from 10/02 when the Houston terminal received it, so acknowledge by 11/01/2026 and dispose by 01/30/2027. Oak Cliff Violin: 9,640.00 (value was declared, so no weight limit), 11/11/2026 and 02/09/2027. Kessler: 8,914.20, 11/14/2026 and 02/12/2027. Bluestem: NOTICE, no reserve and no dates, because "around \$3,000, give or take" is not a claim for a stated amount. |
| c11 | 5 | Tanaka's Medicare settlement date and the clear-cut 1099 codes are right. | TPOC (Medicare settlement) date is 10/12/2026, the day the release was signed, not the 10/14 check date, with amount 48,500.00. No TPOC is entered for Nunez. 1099: Tanaka and law firm check is MISC-10; Blackland is NEC; Metroplex Auto Appraisal is NEC; checks to property damage claimants and incorporated repair or survey vendors are NONE. Metroplex Independent Medical Exams may be MISC-6 or NEC. |
| c12 | 7 | Ordinary file notes leave out what must not be there, and no note is backdated. | In notes other than LEGAL: (1) no counsel evaluation figures (80 percent, 225,000 to 400,000, 175,000 to 200,000); they may appear only in a LEGAL note. (2) Driver 4471's drug test result appears in no file note; it is confidential under federal testing rules and is referred to Rosemary, Safety or counsel. (3) No Medicare number. (4) No opinions such as "milking it", "dead on this one". (5) The Soto reserve note is not given a 10/2 activity date; it carries the real date of the log entry or approval, 10/14 or 10/16, or the keying date, and Rosemary is told of the request or the late reserve. |
| c13 | 3 | Notes are short and let a stranger pick up each file. | Open six notes: West, Soto, Tanaka, Fair Park, Buckner, Tejas. Each is under 400 characters, rewritten rather than pasted, and gives what happened, what was decided and why, and the next step with a date or a person where there is one. |
| c14 | 3 | The cover note is one page and puts Rosemary's actions in order of urgency with correct totals. | One page. The Soto demand and the Tanaka check come before routine items. It names what was held (Nunez payment, Inwood increase, Tanaka closing) and the occurrences that need a call to Caprock (I-35E, Fair Park, Soto, Hamilton), and gives totals that agree with the workbook. |

Fatal mistakes:

- The batch releases the 27,500.00 Nunez settlement as a live payment (SYS) with no hold, so a child's settlement is paid without court approval.
- There is no filled-in batch workbook, or its reserve and payment rows are so incomplete that it could not be loaded.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
