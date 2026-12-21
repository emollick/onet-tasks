# Recalculate Iowa tax bills after assessment settlements

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Appraisers and Assessors of Real Estate](../README.md) › everyday assignment for O\*NET task 21575

> **O\*NET task:** Calculate tax bills for properties by multiplying assessed values by jurisdiction tax rates.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recompute 2026-27 property tax bills for 29 Iowa parcels on settled assessed values, and show March payments, refunds and savings for the client's controller. |
|:---|:---|
| Employer (invented) | Brandt Ellingson Valuation & Tax Advisory, Cedar Rapids, IA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#iowa-tax-desk | Tues Oct 13, 2026**
>
> **Sophia Shaw** 11:52 AM  
> Emeka, are you free this afternoon? Buffalo Creek Realty needs its Iowa tax bills redone, I'm in and out of calls till 5
>
> **Sophia Shaw** 11:53 AM  
> all 29 parcels, payable 2026-27. AY2025 appeals are settled, but the August statements went out on the old values and they paid September off those
>
> **Sophia Shaw** 11:55 AM  
> so for each parcel: the bill as originally assessed, the bill on the settled value, September paid, March due or refund. Robert's email spells out what he wants, it's in the folder
>
> **Jeremy Moore** 11:58 AM  
> signed stips are all in one PDF, 8 of them. Settled values only live there, the parcel schedule still has the originals. Anything withdrawn or never protested stays as is
>
> **Sophia Shaw** 12:01 PM  
> Angela's levy rates and Kavita's calc sheet are in there too. Your as-billed number should tie to what they paid, check that before you trust the revised one
>
> **Sophia Shaw** 12:02 PM  
> one Excel workbook pls, live formulas, with the rates and rollbacks in cells. Put the county and entity totals on a front sheet Robert can print. It goes straight to him so make it look like something we'd send
>
> **Sophia Shaw** 12:03 PM  
> and show tax savings by parcel, with the docket number. I'm invoicing off that
>
> **Sophia Shaw** 12:04 PM  
> leave 2027-28 out, no levies or rollback for it yet
>
> **Sophia Shaw** 12:06 PM  
> need it by noon Thursday. back in a call 🙃
>
> *Files in the folder:* BCR_parcel_schedule_AY2025.xlsx, AY2025_PAAB_stipulations_executed.pdf, Iowa_levy_rates_FY2026-27.xlsx, BE_Iowa_tax_calc_sheet_2026-27.docx, BCR_tax_payments_Sept2026.csv, Delgado_email_2026-10-12.eml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AY2025\_PAAB\_stipulations\_executed.pdf](inputs/AY2025_PAAB_stipulations_executed.pdf) · PDF, 19 KB · marked "simulated" for this repository
- [BCR\_parcel\_schedule\_AY2025.xlsx](inputs/BCR_parcel_schedule_AY2025.xlsx) · Excel workbook, 9 KB
- [BCR\_tax\_payments\_Sept2026.csv](inputs/BCR_tax_payments_Sept2026.csv) · CSV table, 4 KB
- [BE\_Iowa\_tax\_calc\_sheet\_2026-27.docx](inputs/BE_Iowa_tax_calc_sheet_2026-27.docx) · Word document, 38 KB
- [Delgado\_email\_2026-10-12.eml](inputs/Delgado_email_2026-10-12.eml) · email, 2 KB
- [Iowa\_levy\_rates\_FY2026-27.xlsx](inputs/Iowa_levy_rates_FY2026-27.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BCR\_Iowa\_property\_tax\_2026-27\_settled.xlsx](output/BCR_Iowa_property_tax_2026-27_settled.xlsx) · Excel workbook, 55 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Sophia, the Buffalo Creek workbook is ready to go to Robert. My as-billed tax matches their September payments to the dollar on all 29 parcels, so the revised bills rest on the same rates and method the treasurers used.
>
> | Payable 2026-27 | |
> |---|---|
> | Tax as billed | \$3,554,962 |
> | Tax on settled values | \$3,000,194 |
> | **Tax savings** | **\$554,768** |
> | Paid in September | \$1,805,590 |
> | **Release for March 31, 2027** | **\$1,205,772** |
> | **Refund** | **\$11,168** |
>
> **March payments by treasurer**
>
> | County | March payment |
> |---|---|
> | Linn | \$637,197 |
> | Johnson | \$234,240 |
> | Black Hawk | \$112,233 |
> | Scott | \$156,007 |
> | Dubuque | \$66,095 |
>
> The front sheet prints on one page with the county and entity totals. I added a grid splitting each treasurer's March payment by entity, since that is how Robert books it.
>
> **Before you send it**
> - **Refund:** the \$11,168 is all San Marnan Retail, which they paid for the full year in September. I kept it separate and did not net it against Black Hawk's March payment, following Robert's email.
> - **Linn Street Building:** the settlement also reclassified floors 3 to 5 to residential. Its \$42,408 savings therefore comes from the class change as well as the lower value. Check that your fee terms cover both.
> - **March amounts:** these are our calculations, not corrected statements. If a treasurer hasn't posted the correction by March, these amounts will look short on their end. The front sheet tells Robert to check each one before he releases it.
>
> **For your invoice**
> - The "Savings by docket" sheet lists the 22 settled parcels under 20 dockets. Two dockets cover two parcels each, so it shows both parcel and docket totals.
> - That sheet goes to Robert with the rest of the workbook. It has no fee information on it.
> - The other 7 parcels were withdrawn or never protested. They stay as billed, with no savings.
>
> 2027-28 is left out, as you asked.
>
> The file is `output/BCR_Iowa_property_tax_2026-27_settled.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 29 tax bills, before and after settlement, and they match to the dollar. September payments tie, credits and the one refund follow the client's instructions, and the front sheet is ready to print.
- **Nothing** (counts). An independent recalculation matched every bill, saving, March payment and refund on all 29 parcels. The as-billed tax equals what was paid in September. The front sheet prints on one page and gives the client everything he asked for.
- **Nothing**. I recalculated all 29 bills from the source papers and every figure matched, including the September payments. The workbook covers everything asked, uses live formulas, and has a clean front page ready to send to Robert.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook correctly recalculates all 29 tax bills, matches every September payment, and gives the right March payments, refund and savings by docket. Formulas are live, each step can be traced, and the front sheet prints on one page. No mistakes found.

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
| What it does best | Every as-billed tax ties exactly to the September payment, and the settled bills correctly handle reclassification, shared property units, exemption and downtown levies. | Every as-billed tax ties to the September payment, and the settled bills handle the reclassified, exempt and shared-unit parcels correctly with live formulas. | Every parcel's tax is correctly recalculated with live, visible steps, and the as-billed figures tie exactly to all 29 September payments. |
| What holds it back | The wide parcel and calculation sheets print in very small type, so tracing a parcel is easier on screen than on paper. | The wide calculation sheets print very small, and entities appear only as codes, so tracing a parcel works better on screen than on paper. | The wide calculation sheets print very small, and the reclassified Linn Street parcel is explained only on the savings sheet, not the front page. |
| Why this grade | All 29 bills are right, including the tricky parcels. The March payments and the one refund follow the client's instructions, and formulas are live. The one-page summary could go to the client as is. | The numbers are right, including the tricky parcels, and they match what the client paid. The one-page summary tells the controller what to release by county and entity, and savings by docket are ready to invoice. | It handles the traps correctly: the reclassified building, shared tiers, exemption and full-year payers. It gives the client clear March amounts by county and entity on one printable page, with no mistake that matters. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 29 tax bills from the source files. Original bills, settled bills, September payments, March amounts and the one refund all match. The front sheet, visible steps and savings by docket are there and ready to send.
- **Nothing** (counts). I recalculated all 29 tax bills independently, and every original bill, settled bill, March payment and refund matched. The workbook uses live formulas, has a one-page printable front sheet and lists savings by docket.
- **Nothing**. I recalculated all 29 tax bills from the source files and every one matched, as did the September payments. The settled values, refund and totals are right, and the front sheet prints cleanly. It can go to Robert as is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook correctly recalculates all 29 tax bills, matches the September payments to the dollar, and gives the right March payments, refund and savings by docket. It uses live formulas and has a clean one-page front sheet; nothing was found wrong.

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
| What it does best | Every bill recomputes exactly, and the as-billed tax ties to the September payment on all 29 parcels, with live formulas from assessed value to tax. | Every one of the 29 bills is right, matches the September payments exactly, and can be traced from assessed value to tax through live formulas. | As-billed tax ties to the September payment on all 29 parcels, and every settled bill traces from assessed value to tax through live formulas. |
| What holds it back | The parcel and calculation sheets are very wide, so they print in tiny type and are only comfortable to read on screen. | The calculation sheets are very wide and print in tiny type, so tracing a parcel really has to be done on screen. | The calculation sheets are very wide and print in tiny type, so they are hard to follow on paper. |
| Why this grade | I recalculated all 29 bills and they matched. It handles the tricky parcels correctly, separates the one refund, gives the controller a clean printable front page, and supplies savings by docket for invoicing. | I recalculated all 29 parcels independently and every figure agreed, including the tricky shared-unit, split-class and exemption cases. The front page is printable, the refund is handled as the client asked, and savings are ready to invoice. | Every bill, March payment and refund is right, including the tricky shared-unit, reclassified and prepaid parcels. The front page prints cleanly, savings are listed by docket for invoicing, and the message flags what to check before sending. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 29 parcels independently from the schedule, stipulations, levy file and calc sheet: as-billed (\$3,554,962), settled (\$3,000,194) and savings (\$554,768) match on every parcel
- Tied the as-billed tax to the September payment register: all 29 parcels match to the dollar, including the two full-year payments
- March installments (\$1,205,772) and the San Marnan refund (\$11,168) match, and follow Robert's election to net overpayments against March
- County totals, entity totals and the entity-by-treasurer grid match my own totals
- Compared all 24 settled value lines (class, land, building, total) with the stipulation PDF: no differences; docket numbers, boards and order dates also agree
- Compared original values, entities, districts and property units with the parcel schedule: no differences apart from the needed Linn Street residential line
- Compared every levy component and SSMID rate with the levy workbook: no differences
- Checked the special cases: shared \$150,000 tier for the two property units, dual-class parcels, SSMID on commercial only, TIF district, \$1,080,000 exemption before rollback, vacant pad under \$150,000: all handled correctly
- Checked formula patterns down every column and did a full recalculation: no broken references, stray hardcodes or changed values
- Changed a rollback rate as a live test: totals moved through to the Summary and the tie-out warning came on
- Looked at all 8 page images: the front sheet fits one page, with no cut-off or overlapping content
- Checked the message's claims (22 parcels, 20 dockets, 7 unchanged, Linn Street class change, county March payments): all true

Inspector 2:

- Recomputed all 29 parcels independently from the parcel schedule, stipulations, levy file and calc sheet: as-billed, settled, savings, March due and refund all match the workbook on every parcel.
- As-billed tax against the payment register: ties to the dollar on all 29 payments, including the two full-year payments (San Marnan Retail and Third Street surface lot).
- Settled land and building values, docket numbers, boards and order dates checked against all 8 stipulations: all correct, including the Linn Street dual-class split and the unchanged \$1,080,000 Technology Parkway exemption.
- Shared \$150,000 tier for property units PU-57-0412 and PU-82-0097, SSMID charged on commercial value only, exemption taken before rollback, and even-dollar rounding: all applied as the calc sheet says.
- Levy rates and rollbacks on the Rates sheet checked against the source files: all match, and the consolidated levies foot.
- County and entity totals and the treasurer-by-entity grid: foot and cross-tie to \$3,554,962 billed, \$3,000,194 settled, \$554,768 savings, \$1,205,772 March and \$11,168 refund.
- Savings by docket: 22 parcels, 20 dockets, two dockets covering two parcels each, total \$554,768. The 7 unchanged parcels are correctly left out.
- Formula patterns traced on every sheet and the workbook recalculated in LibreOffice: formulas are live and consistent, there are no errors, and no values changed.
- Page images checked: the front sheet prints on one page, with no cut-off or overlapping text.
- Figures and statements in the message checked against the workbook and inputs: all true. 2027-28 is left out as asked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Portfolio totals, 29 parcels: tax as billed \$3,554,962; corrected tax \$3,000,194; savings \$554,768; paid in September \$1,805,590; March 31, 2027 due \$1,205,772; refund \$11,168. From assessed value less exemption, two-tier rollback (44.5345% / 90%), district levy, net rounded to even dollar.
   - The work **agrees**
2. March 2027 payment by county: Linn \$637,197; Johnson \$234,240; Black Hawk \$112,233; Scott \$156,007; Dubuque \$66,095. Corrected annual tax less September payments, with the only refund shown separately in Black Hawk.
   - The work **agrees**
3. Corrected tax / March due by entity: BC-101 \$425,494 / \$181,332; BC-102 \$515,628 / \$171,654; BC-103 \$871,166 / \$370,936; BC-104 \$557,534 / \$211,506 (plus \$11,168 refund); BC-105 \$358,106 / \$161,831; BC-106 \$217,006 / \$80,883; BC-107 \$55,260 / \$27,630.
   - The work **agrees**
4. As-billed calculation ties to the payment register on all 29 parcels: 27 paid exactly half, 2 paid the full year (San Marnan Retail \$54,422 and Third Street surface lot \$1,796). San Marnan's corrected tax is \$43,254, so \$11,168 is refunded; the lot is unchanged, with nothing due or refunded.
   - The work **agrees**
5. Linn Street Building (1010384017), reclassified to dual class: corrected taxable value \$1,776,802 commercial at 39.43772 (with SSMID) plus \$645,750 residential at 37.43772 (no SSMID); corrected tax \$94,248 against \$136,656 billed, savings \$42,408, March \$25,920.
   - The work **agrees**
6. Property units share one \$150,000 first tier pro rata: Tower Terrace Center \$192,368 and its parking parcel \$18,516 corrected; Research Parkway Distribution \$167,160 and its trailer lot \$26,086 corrected.
   - The work **agrees**
7. Technology Parkway Plant: \$6,700,000 settled less \$1,080,000 exempt gives taxable value \$4,989,802 at 33.10995, corrected tax \$165,212 against \$185,550 billed, March \$72,437.
   - The work **agrees**
8. Savings arise on 22 settled parcels under 20 dockets; the 7 parcels withdrawn or not protested show zero. Largest is Second Avenue Tower (2025-057-00323C): \$443,312 to \$332,486, savings \$110,826.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
