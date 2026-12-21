# Examine deductions on five occupancy tax returns

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Tax Examiners and Collectors, and Revenue Agents](../README.md) › everyday assignment for O\*NET task 5296

> **O\*NET task:** Review filed tax returns to determine whether claimed tax credits and deductions are allowed by law.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Examine five hotels' quarterly occupancy tax returns, decide which deductions and credits the county law allows, and write up the corrected tax for each. |
|:---|:---|
| Employer (invented) | Scajaquada Municipal Revenue Services, Inc., Buffalo, NY |
| To hand over | Excel exam workpaper and Word statements of audit changes |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 19) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Scajaquada Municipal Revenue Services, Inc.**  
> Main Street, Buffalo, NY
>
> **Meeting notes: Ellicott County occupancy tax, Q4 2025 desk exams**  
> Tuesday, February 10, 2026, 9:30  
> Present: Olga Kelley (examination supervisor), Malia Vargas (records), William Santiago (accounts). By phone: Kimberly Sandoval, Deputy County Treasurer.
> Notes by O. Kelley, okelley@scajaquadamunicipal.com
>
> **Discussed**
>
> - The County selected five Q4 2025 returns (HOT-0107, 0118, 0131, 0163, 0244) because of their deductions and credits. Line 1 ties to the operators' books. It is not in question.
> - The document request closed February 6. The folder is the complete record. Malia checked the paper agreements, bills and payment records against Schedule B, and the dates, terms and remarks agree. No more time for anyone to produce a missing form.
>
> **Action item: you. Due Friday, February 20, noon.**
>
> Examine every deduction and credit claimed on the five returns. Decide what the local law and regulations allow. I want two files:
>
> 1. **Exam workpaper (.xlsx).** Every Schedule B item, plus the line 11c credit on each return. For each: claimed, allowed, disallowed, reason, section. Allowed items get a section too. Show the night counts where an item is allowed in part. Then recompute each return, lines 1 to 13, as filed and as corrected, with a total for all five.
> 2. **Statements of Audit Changes (.docx).** One per operator, all in one file. Each has lines 1 to 13 as filed, as corrected and the change, then an explanation of every item changed. Kimberly attaches these to her determinations and the operators will read them, so write them for a hotel owner.
>
> Exact cents. Cite the subsection, not just the section. "Insufficient support" is not a reason. Say what is wrong with the item.
>
> Tax only. The County computes interest and penalties and sends the notices.
>
> O.K.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Booking\_Service\_Reports\_Q4-2025.csv](inputs/Booking_Service_Reports_Q4-2025.csv) · CSV table, 3 KB
- [Ellicott\_Accounts\_Extract\_2026-02-06.xlsx](inputs/Ellicott_Accounts_Extract_2026-02-06.xlsx) · Excel workbook, 12 KB
- [Ellicott\_LL5-2011\_Occupancy\_Tax\_Law\_and\_Regs.pdf](inputs/Ellicott_LL5-2011_Occupancy_Tax_Law_and_Regs.pdf) · PDF, 14 KB
- [Q4-2025\_Exemption\_Certificates.pdf](inputs/Q4-2025_Exemption_Certificates.pdf) · PDF, 49 KB
- [Q4-2025\_HOT-1\_Returns\_as\_filed.pdf](inputs/Q4-2025_HOT-1_Returns_as_filed.pdf) · PDF, 17 KB
- [Q4-2025\_Schedule\_B\_Detail.xlsx](inputs/Q4-2025_Schedule_B_Detail.xlsx) · Excel workbook, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Q4-2025\_Exam\_Workpaper.xlsx](output/Q4-2025_Exam_Workpaper.xlsx) · Excel workbook, 46 KB
- [Q4-2025\_Statements\_of\_Audit\_Changes.docx](output/Q4-2025_Statements_of_Audit_Changes.docx) · Word document, 58 KB

Q4-2025\_Statements\_of\_Audit\_Changes.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Q4-2025_Statements_of_Audit_Changes.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Q4-2025_Statements_of_Audit_Changes.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Olga,
>
> I've finished the exam workpaper and the five Statements of Audit Changes. I examined 115 items: the 110 on Schedule B and the five line 11c credits. I changed 46 of them, for **\$10,912.95** in additional tax across the five returns.
>
> | Account | Hotel | Line 13 as filed | Line 13 as corrected | Additional tax | Items changed |
> |---|---|---:|---:|---:|---:|
> | HOT-0107 | Marlow House | 38,794.51 | 43,837.96 | 5,043.45 | 16 |
> | HOT-0118 | Cold Brook | 28,558.74 | 31,137.17 | 2,578.43 | 7 |
> | HOT-0131 | Tamarack | 17,661.86 | 19,697.56 | 2,035.70 | 11 |
> | HOT-0163 | Twin Pines | 4,261.25 | 4,440.05 | 178.80 | 4 |
> | HOT-0244 | Lakebluff | 1,963.38 | 3,039.95 | 1,076.57 | 8 |
> | **Total** | | **91,239.74** | **102,152.69** | **10,912.95** | **46** |
>
> The largest single change is Marlow House's \$73,776.00 amenity fee, which adds \$3,688.80 of tax.
>
> **Two questions before the statements go out, both on Marlow House**
>
> 1. **Should the amenity fee on exempt rooms be allowed?**
>    - I disallowed the whole fee on line 6 because it is rent. But 148 of the 6,148 room nights charged belong to stays I allowed as exempt on lines 3 and 4.
>    - The fee on those nights, \$1,776.00, looks exempt too. The hotel did not claim it there, so I left it out of the figures.
>    - Allowing it would cut the tax by \$88.80. Marlow House would then owe \$4,954.65 more, and the five-return total would be \$10,824.15. The replacement line figures are on the Summary sheet, and the Marlow House statement would need to be changed to match.
>
> 2. **Does Kimberly want to wait out the 90-day certificate period on two items?**
>    - I disallowed 0107-09 (no certificate) and 0107-11 (unsigned and undated) on the closed record, as you instructed.
>    - Under §6(b), however, the hotel can still receive valid forms until March 3 and March 11, 2026. The tax at stake is \$37.20 and \$49.60.
>
> **Judgment calls**
> - **Tamarack crew block (0131-10):** the agreement covers 6 rooms, "more as needed." I allowed those 6 rooms and judged the extra rooms on their own nights. None reached 30.
> - **Timely filing credit:**
>   - Cold Brook's is cut to the \$400.00 limit.
>   - Lakebluff's is denied because it filed two days late.
>   - Twin Pines keeps its credit because its return was postmarked on the due date.
>
> Each statement starts on its own page with its own page numbering, so Kimberly can separate them. They carry no preparer name, signature or issue date, and they say nothing about appeal rights because the law you sent has no provision on them.
>
> Files are in output/:
> - Q4-2025_Exam_Workpaper.xlsx
> - Q4-2025_Statements_of_Audit_Changes.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every deduction and credit is decided in line with the law and records, the figures agree across both files, and the letters are clear. The one stray night count is explained beside it and changes no tax.
- **Nothing** (counts). Every deduction and credit is decided correctly with a clear reason and rule, and the tax figures agree across both files. The one wrong night count sits beside a note explaining it and changes no tax.
- **Nothing**. Every deduction and credit is decided correctly under the county's rules, the totals agree, and the hotel letters are clear. The one wrong night count sits beside a note explaining it and changes no tax.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The night-count sheet lists 45 taxable nights for the Border Patrol guest at Tamarack Suites (item 0131-17). None is taxable: the whole stay is allowed as exempt government lodging elsewhere. The note beside it says so, and no tax figure is affected. *(fact or figure)*

The verdict: The work decides every deduction and credit correctly, reaches the right additional tax of \$10,912.95, and explains each change in plain words with the rule cited. The only flaw is one mislabelled night count in the workpaper, which changes no amount.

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
| What it does best | Every one of the 115 items is decided correctly, to the cent, with the exact subsection and a reason a hotel owner can follow. | All 115 items are decided correctly to the cent, each with a specific reason and subsection, in wording a hotel owner can follow. | Every one of 115 items is decided correctly to the cent, with a specific reason and subsection, in language a hotel owner can follow. |
| What holds it back | The night-count sheet shows 45 taxable nights for a Border Patrol guest whose stay is fully exempt on another line. | The night-count sheet shows 45 taxable nights for a Border Patrol stay that is fully exempt, though the note explains it and no tax changes. | One night-count row shows 45 taxable nights for an exempt Border Patrol stay, and the summary's decision notes are dense. |
| Why this grade | All five returns are recomputed correctly, the traps in the records are caught, and the owner letters are plain and specific. It also flags amenity fees on exempt rooms and open certificate deadlines, which most examiners would miss. | Every claim was decided correctly and the tax recomputed exactly. The letters explain each change plainly. It also warns the supervisor about a fee on exempt rooms and certificate deadlines still running, which most examiners would miss. | All five returns are recomputed correctly, the subtle traps are caught, and owners get plain explanations. It also warns the supervisor about the amenity fee on exempt rooms and certificate deadlines still open, which most examiners would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every deduction and credit was decided correctly against the law and records, the totals agree, and the letters are clear to hotel owners. The one mislabelled night count is explained beside it and changes no tax.
- **Nothing** (counts). Every item is decided correctly under the county's law, the figures agree across both files, and the hotel letters are clear. The one mislabelled night count is explained beside it and changes no tax.
- **Nothing**. Every deduction and credit is decided correctly under the county's rules, the sums agree across both files, and the letters are clear to hotel owners. The one mislabelled night count is explained beside it and changes no tax.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workpaper's night-count sheet lists the Border Patrol guest's 45 nights at Tamarack as taxable. They are exempt and allowed in full elsewhere; only a 15-night duplicate claim was removed. A note beside it explains this, and no tax figure is affected. *(fact or figure)*

The verdict: All five returns are corrected accurately, adding \$10,912.95 in tax, with clear reasons and legal citations a hotel owner can follow. Open questions are flagged before issue. The only error is one mislabelled night count in the workpaper, which changes no tax.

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
| What it does best | Decides all 115 items correctly, with exact cents, specific reasons and subsection citations, in plain statements a hotel owner can follow. | All 115 items are decided correctly to the cent, each with a specific reason and subsection, and explained in language a hotel owner can follow. | Every one of 115 items is decided correctly, with the specific defect, the night count and the exact subsection, and the totals tie to the cent. |
| What holds it back | The night-count sheet labels the Border Patrol guest's 45 exempt nights as taxable, which could briefly confuse a reviewer though no figure changes. | The night-count sheet shows the Border Patrol guest's 45 exempt nights as taxable, which could briefly confuse a reviewer but changes no tax figure. | The night-count sheet shows the Border Patrol guest's 45 exempt nights as taxable, which could briefly confuse a reviewer though no tax figure changes. |
| Why this grade | Every claim was ruled on and the tax recomputed without a mistake that matters. It also caught subtle traps and raised two real questions before the notices go out. Most examiners would miss something here. | Every deduction was decided correctly, the totals agree across both files, and the hotel letters are plain and ready to attach. It also raises two real legal questions before issue that most examiners would miss. | All the traps in the returns were caught and the tax is right to the cent. Hotel owners can follow the explanations, and the supervisor is warned about two real issues before statements go out. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Decided all 110 Schedule B items and the five line 11c credits independently from the law, regulations, certificates, exemption list, booking reports, DSS vouchers, credit memos and filing log: every allowed and disallowed amount agrees with the workpaper.
- Recomputed lines 1 to 13 for all five returns: corrected line 13 of 43,837.96, 31,137.17, 19,697.56, 4,440.05 and 3,039.95, total 102,152.69, additional tax 10,912.95. All agree.
- Compared the claimed amount on all 110 items with the Schedule B file by code: no differences, and claimed equals allowed plus disallowed on each.
- Viewed all certificate images for signatures, dates, rooms and payer: only 0107-G10 is unsigned and undated, and blanket certificate 0107-X05 had expired. Both were treated correctly.
- Recounted line 2 nights, day-31 dates and the Tri-Lakes crew block (426 exempt, 107 taxable room nights): all correct.
- Checked filing and payment dates and amounts against the County filing log: line 11c results are right for all five returns.
- Checked the amenity fee side calculation (148 exempt room nights, \$1,776.00, \$88.80, \$4,954.65, \$10,824.15) and the 90-day dates (March 3 and March 11, 2026): correct.
- Read all five statements against the workpaper: figures, reasons and section cites agree, all 46 changed items are explained, and each statement starts on its own page with its own numbering.
- Traced the workbook formulas, the five-return total and the Checks sheet: the links are sound and every tie-out is zero.
- Looked at the page images of both files: no cut-off or overlapping text found.

Inspector 2:

- Worked all 110 Schedule B items and the five line 11c credits independently from the law, regulations, certificates, accounts extract and booking service reports: every allowed and disallowed amount matches the submission
- Recomputed lines 1 to 13 for all five returns: line 13 as corrected of 43,837.96, 31,137.17, 19,697.56, 4,440.05 and 3,039.95, total additional tax 10,912.95, all match
- Counted line 2 nights from the dates (day 31, agreement dates, broken stays, 6-room crew block 426 of 533 room nights): all match
- Checked the certificate forms for signature, date, exemption number, blanket period and dates of stay: the unsigned form, expired blanket, revoked number and missing numbers were all caught
- Compared line 5 items with the booking service report and register: the 4 unreported nights, the missing November entry and the October Nestaway nights before registration are treated correctly
- Checked credits: charge-off dates, recovery, banquet portion, credit memo balance of 612.35, the 400.00 cap, the late Lakebluff filing and the Twin Pines postmark are all right
- Traced workbook formulas, totals, item counts (115 examined, 46 changed) and the tie-out sheet: no errors found
- Compared the Word statements with the workbook: line tables, item amounts, night counts and added tax agree, and all 46 changed items are explained
- Checked subsection citations against the text of the law and regulations: they support the reasons given
- Checked the message's open questions: 148 exempt room nights, 1,776.00 and 88.80 of tax, alternative totals 4,954.65 and 10,824.15, and the 90-day dates of March 3 and March 11, 2026 are correct
- Looked at all page images: readable, no overlaps, and each statement starts on its own page with its own page numbering as claimed

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All five returns: net tax (line 13) goes from \$91,239.74 as filed to \$102,152.69 as corrected, an increase of \$10,912.95. Of 110 Schedule B items, 44 are changed; the line 11c credit is also changed on 0118 and 0244. Corrected net by return: 0107 \$43,837.96 (+\$5,043.45); 0118 \$31,137.17 (+\$2,578.43); 0131 \$19,697.56 (+\$2,035.70); 0163 \$4,440.05 (+\$178.80); 0244 \$3,039.95 (+\$1,076.57).
   - The work **agrees**
2. 0107 The Marlow House Hotel: deductions \$188,962.55 to \$96,043.55; taxable rent \$798,680.25 to \$891,599.25; tax \$39,934.01 to \$44,579.96; credits \$1,139.50 to \$742.00; net \$38,794.51 to \$43,837.96. Disallowed: 0107-03 \$834.00: Agency of another state; only New York State, its subdivisions and the United States are exempt [§5(a)-(b); Reg. 3.4] | 0107-07 \$556.00: Agency of a foreign government; not an exempt occupant [§5(a)-(b); Reg. 3.4] | 0107-08 \$1,668.00: Occupants are employees of a private contractor, not of the United States [§5(b); Reg. 3.6] | 0107-09 \$744.00: No certificate of exemption produced [§6(a), (d); Reg. 4.5] | 0107-11 \$992.00: Certificate not signed or dated by the occupant; not properly completed [§6(b); Reg. 4.2] | 0107-13 \$372.00 (allow \$248.00): Certificate covers official business 12/19 to 12/21 only (2 nights); the 3 nights to 12/24 are outside it [§5(b); Reg. 3.1] | 0107-15 \$834.00: Paid from a member's personal funds, not by the organization [§5(c); Reg. 3.3] | 0107-16 \$2,948.00: Trade association (IRC 501(c)(6)); holds no county exemption number; not organized exclusively for religious, charitable or educational purposes [§5(c); §6(c)] | 0107-18 \$1,032.00: Blanket certificate dated 9/3/2024 had run its one-year term before the stay [§6(b); Reg. 4.4] | 0107-20 \$3,968.00: County exemption number revoked 6/30/2025, before the stay [§5(c); §6(c)] | 0107-24 \$73,776.00: Fee charged on every occupied room night; a mandatory charge is rent even if separately stated [§2(f); Reg. 1.1(a)] | 0107-25 \$4,870.00: Charge kept for a room held available to the guest is rent [Reg. 1.4] | 0107-28 \$325.00: Gift cards are not a refund of rent; no rent was returned or credited [§9(f)] | 0107-31 \$295.00 (allow \$124.00): Credit reaches only the rent of \$2,480.00; no occupancy tax was paid on the \$5,900.00 banquet charge [§10(a)] | 0107-32 \$71.50: Charged off 1/8/2026, after the quarter ended; may be claimed on the Q1 2026 return [§10(a)] | 0107-33 \$31.00 (allow \$62.00): Credit must be reduced by the \$620.00 of rent recovered 12/3/2025 [§10(a)] Line 11c \$400.00 allowed at the cap. NYS Police certificate dated 1/9/2026 is within 90 days and accepted; court employee paying by personal card is allowed (Reg. 3.2).
   - The work **agrees**
3. 0118 Cold Brook Lodge & Conference Center: deductions \$143,587.00 to \$95,675.00; taxable rent \$582,831.35 to \$630,743.35; tax \$29,141.57 to \$31,537.17; credits \$582.83 to \$400.00; net \$28,558.74 to \$31,137.17. Disallowed: 0118-03 \$4,950.00: Agency of another state, and no county exemption number held as an educational organization [§5(a)-(c); Reg. 3.4] | 0118-08 \$4,752.00: Labor organization (IRC 501(c)(5)); holds no county exemption number; not organized exclusively for religious, charitable or educational purposes [§5(c); §6(c)] | 0118-09 \$2,900.00 (allow \$1,160.00): Only the 4 rooms on the master bill were paid by the organization; 10 rooms x 2 nights were paid by the attendees [§5(c); Reg. 3.3] | 0118-12 \$27,930.00: Package sold at one price with nothing itemized on the bill; the whole charge is rent [Reg. 1.3] | 0118-13 \$1,140.00: Charge for an extra bed is rent [Reg. 1.1(b)] | 0118-16 \$6,240.00: Deposits were never included in line 1 of any return, so there is no rent to deduct [§9(f)] Line 11c claimed \$582.83, allowed \$400.00 (cap, §10(c)).
   - The work **agrees**
4. 0131 Tamarack Suites Extended Stay: deductions \$128,284.75 to \$99,015.75; taxable rent \$384,621.65 to \$413,890.65; tax \$19,231.08 to \$20,694.53; credits \$1,569.22 to \$996.97; net \$17,661.86 to \$19,697.56. Disallowed: 0131-02 \$1,078.00 (allow \$3,822.00): No written agreement; exemption begins with the 31st night (10/12). Nights 10/1-10/11 taxable (11 nights) [§4(b); Reg. 2.1] | 0131-04 \$1,995.00: 60-night agreement not fulfilled; occupancy ended after 21 nights, so all rent is taxable [§4(c); Reg. 2.2] | 0131-05 \$2,744.00: 28 consecutive nights and no written agreement; not a permanent resident [§2(e); §4(b)] | 0131-07 \$1,960.00: Only 20 nights by 12/31 and no written agreement; 31st night not reached in the quarter [§4(b); Reg. 2.1] | 0131-08 \$3,800.00: Two separate stays of 22 and 18 nights; checked out 11/25 and room not kept, so the count restarted 12/1. Neither reaches 30 nights [§2(e); Reg. 2.3] | 0131-09 \$2,760.00 (allow \$3,956.00): No written agreement; exemption begins with the 31st night (11/7). First 30 nights taxable. The room change does not break the stay [§4(b); Reg. 2.1, 2.3] | 0131-10 \$8,988.00 (allow \$35,784.00): Only the 6 rooms held throughout (71 nights) have permanent-resident status. Extra rooms: 3 x 19 nights and 2 x 25 nights = 107 room nights taxable [Reg. 2.4] | 0131-13 \$2,940.00 (allow \$98.00): No written agreement; only the 31st night (12/10) is exempt. First 30 nights taxable [§4(b); Reg. 2.1] | 0131-14 \$1,564.00 (allow \$4,140.00): Agreement made 11/1, after the stay began; it has effect only from its date. Nights 10/15-10/31 taxable (17 nights) [§4(c); Reg. 2.2] | 0131-17 \$1,440.00: Same nights already deducted on line 3 (item 0131-19); a rent may be deducted once only [§9(a)] | 0131-23 \$572.25 (allow \$612.35): Credit Memo CM-2025-018 had only \$612.35 left; \$572.25 was applied to the Q2 2025 return [§10(b)] Line 11c \$384.62 allowed. The duplicate stay may be removed from line 2 or line 3; the tax is the same.
   - The work **agrees**
5. 0163 Twin Pines Motor Lodge: deductions \$22,354.25 to \$18,778.25; taxable rent \$86,964.25 to \$90,540.25; tax \$4,348.21 to \$4,527.01; credits \$86.96 to \$86.96; net \$4,261.25 to \$4,440.05. Disallowed: 0163-03 \$1,248.00: 24 nights at this motel. Nights at the Wagon Wheel Motel, a separate hotel, do not count; under 30 nights and no agreement [§2(e); Reg. 2.3] | 0163-07 \$420.00 (allow \$1,260.00): Guest's own share of \$420.00 was not paid by the district [§5(a); Reg. 3.5] | 0163-09 \$720.00: No voucher issued and no district payment; rent not shown to be paid by the district [§5(a); Reg. 3.5] | 0163-12 \$1,188.00: Investor-owned utility; a private corporation, not a public corporation or agency of the State [§5(a); Reg. 3.4] Line 11c \$86.96 allowed: postmarked 1/20/2026, so timely though received 1/26 (§8(b)).
   - The work **agrees**
6. 0244 Lakebluff Cottage Rentals: deductions \$78,673.00 to \$57,943.00; taxable rent \$40,069.00 to \$60,799.00; tax \$2,003.45 to \$3,039.95; credits \$40.07 to \$0.00; net \$1,963.38 to \$3,039.95. Disallowed: 0244-11 \$1,220.00 (allow \$3,660.00): StayHarbor reported and paid tax on \$3,660.00 only; the other \$1,220.00 was not taxed through the service [§7(c); Reg. 5.2] | 0244-13 \$1,665.00: Not on the StayHarbor report; no tax remitted by the service for this listing in November [§7(c); Reg. 5.2] | 0244-15 \$3,870.00: Nestaway was not registered until 11/1/2025 and remitted no tax for October nights [§7(b)-(c); Reg. 5.1] | 0244-18 \$3,360.00: Nestaway was not registered until 11/1/2025 and remitted no tax for October nights [§7(b)-(c); Reg. 5.1] | 0244-20 \$3,430.00: LakeLodge Direct is not a registered booking service and did not collect or remit the tax [§7(b)-(c); Reg. 5.1] | 0244-21 \$1,935.00: LakeLodge Direct is not a registered booking service and did not collect or remit the tax [§7(b)-(c); Reg. 5.1] | 0244-22 \$5,250.00: Cleaning fee is charged on every booking and cannot be declined; it is rent [§2(f); Reg. 1.1(a)] Line 11c \$40.07 disallowed: filed and paid 1/22/2026, after the 1/20 due date (§8(a), §10(c)).
   - The work **agrees**
7. All other Schedule B items are allowed as claimed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
