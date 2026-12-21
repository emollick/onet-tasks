# Calculate and load a 26-person biweekly payroll

[All jobs](../../../README.md) › [Office support](../../README.md) › [Payroll and Timekeeping Clerks](../README.md) › demanding assignment for O\*NET task 2516

> **O\*NET task:** Compute wages and deductions, and enter data into computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate gross-to-net pay for 26 employees of a playground installer, build the system load file, and explain the judgment calls to the finance manager. |
|:---|:---|
| Employer (invented) | Hiawatha Play & Shade, Inc., Minneapolis, MN |
| To hand over | Excel payroll register, CSV load file and cover note in Word of up to two pages |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Michelle Park <mpark@hiawathaplayshade.com>  
> **To:** Emily Hanson <ehanson@hiawathaplayshade.com>  
> **Date:** Monday, July 13, 2026, 8:20 AM  
> **Subject:** PP15 payroll, Friday checks
>
> Emily,
>
> I need pay period 15 (June 29 to July 12) calculated and ready to load. Payday is Friday the 17th.
>
> This is our first live check on Ledgerline. Their calculation side isn't switched on for us until August, so we do gross to net ourselves and they post what we send. All 26 people, including Roger's and Andrea's period 6 commission.
>
> Hours are approved and closed. Don't re-audit the timecards, just pay from them. Everything you need is in the folder: time export, pay master, piecework, commission, job schedules, orders, policy, the 401(k) summary, rate sheet, the load layout, and the messages I forwarded you this morning.
>
> Send me three things by end of day Wednesday:
>
> 1. **Payroll register, Excel (.xlsx).** One row per person: earnings by type, taxable wages, each tax, each deduction, net pay, and batch totals. Put the workings behind it, so that I can pick any person and see how you got overtime, commission, withholding orders and taxes. I will be checking a few by hand.
> 2. **The load file, HPS_PP15_LOAD.csv,** built to the Ledgerline layout. It has to match the register to the penny, because it goes straight in.
> 3. **A cover note to me, Word (.docx), two pages at most.** Lead with the net pay total and what goes out to whom besides the employees. Then tell me anything you paid, held or took differently from what people asked for or would expect, with the reason and the dollar amount, and anything I have to decide or sign. If somebody needs an answer from us, give me the wording and I'll send it.
>
> Thomas releases the direct deposits Thursday at 10, and I'm in the auditor's office most of Tuesday, so make the calls you can make and tell me what they were.
>
> Michelle

Files that came with it ([all of them as text](inputs-as-text.md)):

- [401k\_plan\_payroll\_summary.docx](inputs/401k_plan_payroll_summary.docx) · Word document, 37 KB
- [commission\_period\_6.xlsx](inputs/commission_period_6.xlsx) · Excel workbook, 8 KB
- [employee\_pay\_master\_2026.xlsx](inputs/employee_pay_master_2026.xlsx) · Excel workbook, 19 KB
- [jobs\_and\_prevailing\_wage\_schedules.pdf](inputs/jobs_and_prevailing_wage_schedules.pdf) · PDF, 7 KB
- [ledgerline\_load\_layout.txt](inputs/ledgerline_load_layout.txt) · text, 3 KB
- [pay\_policy\_2026.docx](inputs/pay_policy_2026.docx) · Word document, 38 KB
- [payroll\_messages\_PP15.eml](inputs/payroll_messages_PP15.eml) · email, 3 KB
- [shade\_piecework\_PP15.xlsx](inputs/shade_piecework_PP15.xlsx) · Excel workbook, 8 KB
- [signed\_forms\_tool\_and\_advance.pdf](inputs/signed_forms_tool_and_advance.pdf) · PDF, 4 KB
- [time\_export\_PP15.csv](inputs/time_export_PP15.csv) · CSV table, 24 KB
- [withholding\_and\_rate\_sheet\_2026.pdf](inputs/withholding_and_rate_sheet_2026.pdf) · PDF, 7 KB
- [withholding\_orders.pdf](inputs/withholding_orders.pdf) · PDF, 15 KB · marked "simulated" for this repository

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HPS\_PP15\_LOAD.csv](output/HPS_PP15_LOAD.csv) · CSV table, 21 KB
- [HPS\_PP15\_Payroll\_Register.xlsx](output/HPS_PP15_Payroll_Register.xlsx) · Excel workbook, 166 KB
- [PP15\_Cover\_Note.docx](output/PP15_Cover_Note.docx) · Word document, 40 KB

PP15\_Cover\_Note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PP15_Cover_Note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PP15_Cover_Note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Michelle,
>
> I've finished the PP15 register, the load file and the cover note. **Net pay is \$65,485.61 for 26 people.** The register and load file match to the penny for every person and every code (445 rows). Another \$49,616.20 goes out to others; the cover note lists who, how much and when.
>
> **Calls that differ from what people asked for or would expect**
> - **Jeffrey's laser (\$485.00):** not deducted. Minnesota law needs his written consent after the damage, and his form is from 2025.
> - **Sophia:** Friday is docked \$330.00. Wednesday's 3.5 hours (\$144.38) stay paid, because we can't dock an exempt salary for part of a day.
> - **Gabriel:** the legal limit holds his two support orders to \$1,269.08 of the \$1,482.00 ordered. Northgate gets \$0.00.
> - **Roger:** his 401(k) reached the annual limit, so \$938.90 went in as Roth catch-up.
> - **Andrea:** her commission adds \$46.59 of overtime for June weeks.
> - **Gift cards:** the three \$100 cards are taxed as wages.
> - **Marcus:** no change to his withholding.
> - **Duluth crew:** I paid the contract premium on site hours past 40. Counting only the daily overtime would pay \$142.79 less. If you want that reading, tell me before the file loads.
>
> **What I need from you**
> 1. **Before Thursday at 10:** is the \$2,400.00 crew bonus good to pay? It is in the batch, but Ray's email is the only proof I have that the district signed off.
> 2. **Before Thursday at 10:** please have someone else check my own pay (103, net \$1,741.63).
> 3. **This week:** will Ledgerline send the tax deposits, or do we? Their layout doesn't say. I assumed we do, due July 22.
> 4. **By July 27:** please sign the two creditor disclosures. Each has its own tab in the register.
> 5. **No set date:** do we absorb the laser or ask Jeffrey for new consent? Should I also check whether Andrea's overtime was adjusted for commission periods 1 to 5?
>
> The 2026 401(k) limits and the Roth catch-up rule weren't in the folder. I used the IRS figures as I know them, so have Cedarbrook confirm them for Roger.
>
> To check someone by hand, open the Person tab and pick their ID. Replies for you to send are on page 2 of the cover note.
>
> Files are in /work/output:
> - HPS_PP15_Payroll_Register.xlsx
> - HPS_PP15_LOAD.csv
> - PP15_Cover_Note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Pay, taxes and the load file recompute correctly and agree to the penny. Judgment calls are sound and clearly explained. The one mislabelled line on Roger's lookup page changes no amount, and the cover note explains it.
- **Nothing** (counts). Everyone's pay adds up and the load file matches the register to the penny. Judgment calls are explained with amounts. The one misleading label, on Roger's retirement line, changes no figure and is explained correctly in the cover note.
- **Nothing**. The pay figures hold up, the register and load file agree to the penny, and the note states each judgement call clearly. One misleading label on Roger Baker's lookup page changes no payment, and the cover note explains it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the one-person lookup page, Roger Baker's \$1,501.39 retirement deduction is labelled "13% of 18,771.45", which is \$2,440.29. It is really the room left under the \$24,500 yearly limit; the \$938.90 catch-up line has no explanation. The amounts are right. *(wording)*

The verdict: The payroll is sound: pay, taxes and court-ordered deductions hold up, the load file matches the register to the penny, and judgment calls are disclosed with dollar amounts. The only fault is a misleading explanatory label on one employee's retirement deduction.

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
| What it does best | It gets the hard pay rules right for all 26 people, and the register and load file agree to the penny. | It gets the hard pay calls right, including capped support orders, the refused laser deduction and June overtime on commission, and ties everything to the penny. | It gets the hard pay calls right, such as split support orders, retirement limit, blended overtime and the laser, and register and load file match exactly. |
| What holds it back | Roger Baker's retirement deduction is mislabelled on the one-person lookup page, so a hand check there would briefly confuse Michelle. | Roger Baker's retirement deduction is mislabelled on the lookup page, which could confuse a hand check even though the amount is right. | The lookup page mislabels how Roger Baker's retirement deduction was reached, and the cover note is densely packed for a quick read. |
| Why this grade | Most payroll clerks would miss at least one trap here, such as June overtime on commission, the support cap or the illegal laser deduction. This catches them all, loads cleanly and explains each call in two pages. | All 26 checks appear correct, and the load file matches the register. The two-page note explains each unusual call with dollar amounts and ready-to-send replies. Most payroll clerks would miss at least one of these traps. | Payroll could be loaded as sent once two flagged confirmations are given. Most clerks would miss at least one legal trap here; this caught them, showed the workings and drafted the replies. The only confirmed slip is a label. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole payroll from inputs/ in code (time export, piecework, commission, prevailing wage, regular rate, taxes, 401(k), orders): net \$65,485.61 and gross \$99,965.73 match, as does every person and every code in the load file
- Load file layout: 445 detail rows, EMPID sum 90,870 and trailer net \$65,485.61 all agree; no duplicate week/code/job/rate rows; hours x rate equals amount wherever a rate is shown; WKEND and JOB use follows the layout
- Workbook recalculated in LibreOffice: no changed values and no error cells; the Load file tab equals the CSV row for row
- Person tab run for all 26 IDs: earnings lines and net pay tie to the register every time; one wrong explanatory label found, for Roger Baker
- Overtime: regular rates, bonus and commission allocation, prevailing wage and July 3 premium credits, and the \$142.79 Duluth alternative all reproduce; the Duluth reading is disclosed for Michelle to decide
- Commission: receipts by deposit date, HOUSE accounts, refund, retainage, 4%/5.5% tier and draws recomputed to \$21,771.45 (Roger) and \$1,513.13 (Andrea); June overtime of \$46.59 reproduces
- Orders: 55% limit of \$1,269.08, MN/WI split \$687.26/\$581.82, Northgate \$0.00 and Twin Lakes \$478.47 all confirmed; both disclosure tabs match
- Roger's caps: Social Security wages \$13,301.60 left, \$1,501.39 to reach \$24,500, \$938.90 as Roth catch-up; all confirmed
- Fringe contributions of \$8,319.18 recomputed by person and class; they match
- Cover note: two pages, payout table adds to \$49,616.20, due dates and gift card tax effects check, and the requested decisions and reply wording are there
- Page images checked: nothing cut off or overlapping

Inspector 2:

- Recalculated gross to net for all 26 people from inputs/ in my own code: every earnings, tax, deduction and net figure matched, apart from 1-cent rounding differences. My batch net was \$65,485.62 against \$65,485.61.
- FLSA regular rates, hours over 40, and credits for prevailing wage and holiday premiums: all weeks matched, including the bonus effect on overtime (\$114.31).
- Prevailing wage overtime, day by day: matched when hours over 8 a day and over 40 a week both count. The other reading is disclosed, and its \$142.79 effect checks out.
- Commission: Roger \$21,771.45 less \$6,000.00 in draws, Andrea \$1,513.13 plus \$46.59 June overtime by deposit week. Both matched.
- Roger's caps: \$13,301.60 of Social Security wages, \$1,501.39 pre-tax to the \$24,500 limit and \$938.90 Roth catch-up. All correct.
- Gabriel's support orders: disposable \$2,307.42, 55% is \$1,269.08, split \$687.26 and \$581.82, Northgate \$0.00. Carl's garnishment of \$478.47 is in the 25% band. All correct.
- Piecework, Cynthia's \$101.44 make-up, holiday premiums, meals, gift cards, Sophia's \$330.00 day and the prevailing wage plan contributions: matched (1-cent rounding on one).
- Load file checked against the layout: codes, week-ending dates, case numbers, 445 rows, EMPID sum 90870 and net total. It agrees with the register.
- Cover note figures: the \$49,616.20 paid to others, gift card tax effects (\$25.44, \$26.77, \$21.91), due dates and the September 7 garnishment end date all check out.
- Workbook recalculated in LibreOffice with nine different IDs on the Person tab: each check footed to its net, and the Checks tab still read ALL TIE.
- Page images of the cover note and the main register pages: readable, nothing cut off, and the note fits in two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BATCH TOTALS. Cash gross 99,537.69; noncash gift cards 300.00; taxable gross 99,162.69; Section 125 and HSA 5,327.30; 401(k) pre-tax 4,817.23, Roth 470.53, Roth catch-up 938.90; FIT 8,796.46; MN tax 4,455.46; employee Social Security 5,505.19, Medicare 1,360.63, MN Paid Leave 390.70; child support 1,269.08; garnishment 478.47; advance 150.00; life and United Way 171.10; NET PAY 65,406.64. Differences of a few cents from rounding are fine. BY EMPLOYEE. 101 Thomas Lindqvist: gross cash 5,800.00, FIT 421.19, MN 229.13, SS 329.96, Medicare 77.17, Paid Leave 23.42, NET 3,642.73; 102 Michelle Park: gross cash 3,650.00, FIT 311.74, MN 135.72, SS 197.14, Medicare 46.11, Paid Leave 13.99, NET 2,236.80; 103 Emily Hanson: gross cash 2,489.07, FIT 182.57, MN 106.24, SS 145.36, Medicare 34.00, Paid Leave 10.32, NET 1,741.63; 104 Sophia Rivera: gross cash 2,970.00, FIT 304.79, MN 156.72, SS 174.56, Medicare 40.82, Paid Leave 12.39, NET 1,943.02; 105 Andrea Cooper: gross cash 4,426.47, FIT 324.24, MN 212.96, SS 258.57, Medicare 60.47, Paid Leave 18.35, NET 3,112.72; 106 Roger Baker: gross cash 18,771.45, FIT 3,333.77, MN 1,238.01, SS 824.70, Medicare 265.98, Paid Leave 58.53, NET 10,159.42; 107 Renee Aldrich: gross cash 2,100.01, FIT 89.43, MN 70.39, SS 133.18, Medicare 31.15, Paid Leave 9.45, NET 1,651.41; 201 Raymond Gardner: gross cash 5,729.73, FIT 442.51, MN 227.26, SS 333.36, Medicare 77.96, Paid Leave 23.66, NET 3,799.00; 202 Gabriel Vandenberg: gross cash 2,570.11, FIT 21.55, MN 55.70, SS 142.11, Medicare 33.24, Paid Leave 10.09, NET 686.24; 203 Jeffrey Novak: gross cash 5,011.54, FIT 769.46, MN 300.44, SS 310.72, Medicare 72.67, Paid Leave 22.05, NET 3,335.74; 204 Marcus Thao: gross cash 5,187.67, FIT 236.50, MN 195.17, SS 304.40, Medicare 71.19, Paid Leave 21.60, NET 3,814.08; 205 Dale Erickson: gross cash 4,033.90, FIT 202.88, MN 116.66, SS 212.72, Medicare 49.75, Paid Leave 15.10, NET 2,699.79; 206 Abdi Warsame: gross cash 4,469.85, FIT 104.56, MN 150.13, SS 259.89, Medicare 60.78, Paid Leave 18.44, NET 3,598.05; 207 Luis Carranza: gross cash 3,287.31, FIT 311.10, MN 156.40, SS 183.38, Medicare 42.89, Paid Leave 13.01, NET 2,384.16; 208 Tyler Brandt: gross cash 3,778.08, FIT 395.36, MN 171.20, SS 210.09, Medicare 49.13, Paid Leave 14.91, NET 2,554.21; 209 Pa Houa Vang: gross cash 1,977.94, FIT 153.51, MN 89.77, SS 122.63, Medicare 28.68, Paid Leave 8.70, NET 1,574.65; 210 Owen Fitzgerald: gross cash 1,651.50, FIT 114.33, MN 81.43, SS 102.39, Medicare 23.95, Paid Leave 7.27, NET 1,322.13; 211 Maya Lindstrom: gross cash 1,511.01, FIT 162.61, MN 71.88, SS 93.68, Medicare 21.91, Paid Leave 6.65, NET 1,154.28; 212 Nate Kowalski: gross cash 3,547.20, FIT 174.96, MN 155.02, SS 203.56, Medicare 47.61, Paid Leave 14.45, NET 2,536.91; 213 Hassan Ali: gross cash 2,685.46, FIT 51.20, MN 65.83, SS 149.26, Medicare 34.91, Paid Leave 10.59, NET 1,945.67; 301 Cynthia Ortiz: gross cash 1,941.46, FIT 19.16, MN 67.12, SS 114.26, Medicare 26.72, Paid Leave 8.11, NET 1,607.59; 302 Linh Tran: gross cash 2,407.44, FIT 77.06, MN 44.52, SS 132.03, Medicare 30.88, Paid Leave 9.37, NET 1,705.31; 303 Walt Peterson: gross cash 2,979.61, FIT 278.74, MN 130.52, SS 178.26, Medicare 41.69, Paid Leave 12.65, NET 1,908.99; 304 Denise Okafor: gross cash 1,816.88, FIT 127.10, MN 74.80, SS 112.37, Medicare 26.28, Paid Leave 7.97, NET 1,309.35; 305 Carl Johansson: gross cash 2,379.00, FIT 177.67, MN 103.46, SS 141.02, Medicare 32.98, Paid Leave 10.01, NET 1,230.98; 306 Bee Xiong: gross cash 2,365.00, FIT 8.47, MN 48.98, SS 135.59, Medicare 31.71, Paid Leave 9.62, NET 1,751.78. OVERTIME PREMIUMS. Emily Hanson wk2: hours 42.75, regular rate 29.5001, FLSA premium 40.56, prevailing wage premium 0.00, holiday premium 0.00, OTP top-up 40.56; Andrea Cooper wk2: hours 45, regular rate 31.0000, FLSA premium 77.50, prevailing wage premium 0.00, holiday premium 0.00, OTP top-up 77.50; Raymond Gardner wk1: hours 44, regular rate 50.3490, FLSA premium 100.70, prevailing wage premium 182.40, holiday premium 0.00, OTP top-up 0.00; Raymond Gardner wk2: hours 55.75, regular rate 47.4024, FLSA premium 373.29, prevailing wage premium 148.20, holiday premium 0.00, OTP top-up 225.09; Gabriel Vandenberg wk2: hours 42.5, regular rate 28.3824, FLSA premium 35.48, prevailing wage premium 0.00, holiday premium 0.00, OTP top-up 35.48; Jeffrey Novak wk1: hours 43, regular rate 47.4618, FLSA premium 71.19, prevailing wage premium 166.80, holiday premium 0.00, OTP top-up 0.00; Jeffrey Novak wk2: hours 54.5, regular rate 42.1034, FLSA premium 305.25, prevailing wage premium 135.64, holiday premium 0.00, OTP top-up 169.61; Marcus Thao wk1: hours 42.5, regular rate 51.0609, FLSA premium 63.83, prevailing wage premium 171.00, holiday premium 0.00, OTP top-up 0.00; Marcus Thao wk2: hours 50, regular rate 47.3561, FLSA premium 236.78, prevailing wage premium 148.20, holiday premium 0.00, OTP top-up 88.58; Dale Erickson wk2: hours 49.75, regular rate 39.8334, FLSA premium 194.19, prevailing wage premium 148.23, holiday premium 0.00, OTP top-up 45.96; Abdi Warsame wk1: hours 42, regular rate 48.6612, FLSA premium 48.66, prevailing wage premium 151.03, holiday premium 0.00, OTP top-up 0.00; Abdi Warsame wk2: hours 39.25, regular rate 43.8954, FLSA premium 0.00, prevailing wage premium 96.15, holiday premium 0.00, OTP top-up 0.00; Luis Carranza wk2: hours 49.25, regular rate 36.8595, FLSA premium 170.48, prevailing wage premium 126.91, holiday premium 0.00, OTP top-up 43.57; Tyler Brandt wk2: hours 49.75, regular rate 39.2967, FLSA premium 191.57, prevailing wage premium 156.56, holiday premium 0.00, OTP top-up 35.01; Pa Houa Vang wk2: hours 43, regular rate 23.2093, FLSA premium 34.81, prevailing wage premium 0.00, holiday premium 0.00, OTP top-up 34.81; Owen Fitzgerald wk2: hours 48, regular rate 19.6850, FLSA premium 78.74, prevailing wage premium 0.00, holiday premium 0.00, OTP top-up 78.74; Nate Kowalski wk1: hours 52.5, regular rate 30.7143, FLSA premium 191.96, prevailing wage premium 0.00, holiday premium 137.25, OTP top-up 54.71; Nate Kowalski wk2: hours 45.5, regular rate 30.8132, FLSA premium 84.74, prevailing wage premium 0.00, holiday premium 0.00, OTP top-up 84.74; Hassan Ali wk1: hours 52.5, regular rate 23.9286, FLSA premium 149.55, prevailing wage premium 0.00, holiday premium 107.25, OTP top-up 42.30; Hassan Ali wk2: hours 43.5, regular rate 23.9483, FLSA premium 41.91, prevailing wage premium 0.00, holiday premium 0.00, OTP top-up 41.91; Cynthia Ortiz wk2: hours 45.25, regular rate 25.6254, FLSA premium 67.27, prevailing wage premium 0.00, holiday premium 0.00, OTP top-up 67.27; Linh Tran wk2: hours 43.5, regular rate 27.3069, FLSA premium 47.79, prevailing wage premium 0.00, holiday premium 0.00, OTP top-up 47.79; Walt Peterson wk2: hours 46, regular rate 32.2826, FLSA premium 96.85, prevailing wage premium 0.00, holiday premium 0.00, OTP top-up 96.85; Denise Okafor wk2: hours 40.5, regular rate 22.5000, FLSA premium 5.63, prevailing wage premium 0.00, holiday premium 0.00, OTP top-up 5.63; Carl Johansson wk2: hours 45, regular rate 26.0000, FLSA premium 65.00, prevailing wage premium 0.00, holiday premium 0.00, OTP top-up 65.00; Bee Xiong wk2: hours 43, regular rate 27.5000, FLSA premium 41.25, prevailing wage premium 0.00, holiday premium 0.00, OTP top-up 41.25. Andrea Cooper also gets 61.34 (or 64.04) for June. Method: straight time for all hours at the rate worked, then regular rate = all straight-time pay plus bonus, shift differential and piece earnings, divided by hours worked. FLSA premium = half of that rate times hours over 40. Prevailing wage premium = half the basic rate times site hours over 8 in a day (nobody passes 40 site hours after that). Pay the larger. Holiday and PTO hours are not hours worked. CREW BONUS. 2,400 over 302.5 site hours on job 2611 = 7.9339 an hour: Gardner 622.81, Novak 622.81, Thao 618.84, Warsame 535.54. FRINGE TO THE PREVAILING WAGE PLAN (memo, not in gross or net). Site hours, including overtime hours, times fringe rate less the hourly credit: Raymond Gardner 1,449.11; Jeffrey Novak 1,873.80; Marcus Thao 1,517.88; Dale Erickson 695.54; Abdi Warsame 1,108.25; Luis Carranza 816.64; Tyler Brandt 857.96; total 8,319.18. QUALIFIED OVERTIME MEMO (federal premium only): Emily Hanson 40.56; Andrea Cooper 138.84; Raymond Gardner 473.99; Gabriel Vandenberg 35.48; Jeffrey Novak 376.44; Marcus Thao 300.61; Dale Erickson 194.19; Abdi Warsame 48.66; Luis Carranza 170.48; Tyler Brandt 191.57; Pa Houa Vang 34.81; Owen Fitzgerald 78.74; Nate Kowalski 276.70; Hassan Ali 191.46; Cynthia Ortiz 67.27; Linh Tran 47.79; Walt Peterson 96.85; Denise Okafor 5.63; Carl Johansson 65.00; Bee Xiong 41.25. A worker who leaves out premium covered by the holiday or prevailing wage credit and says so has a defensible position; do not mark it wrong. BAKER. Receipts dated May 29, June 29 and June 30 fall outside the period. House accounts pay him nothing. The refund of 3,860 reduces the base. 103,750 at 4% = 4,150.00 and 320,390 at 5.5% = 17,621.45. Social Security wages 184,500 less 171,198.40 = 13,301.60; Paid Leave uses the same 13,301.60. No Additional Medicare: year-to-date Medicare wages reach 189,541.85. VANDENBERG. Taxable pay 2,570.11, including 100 of meal money, less taxes and Paid Leave of 262.69 = 2,307.42. The limit is 55%: he supports another family (50%) and arrears are over 12 weeks (plus 5). Current support is 704 + 596 = 1,300, above the cap of 1,269.08. Full orders total 1,482. Net pay is 686.24 after medical, dental, vision and 401(k). JOHANSSON. 80 x 11.41 x 2 = 1,825.60. Taking medical and 401(k) off first would wrongly drop him to the 15% tier. Using the Minneapolis wage of 16.37 would also be wrong. LEGAL BASIS FOR A MARKER. Regular rate and credits: 29 CFR 778.115, 778.201 to 778.203 and 778.209. Commission: 778.117 to 778.120. Salaried partial days: 29 CFR 541.602. Tool deduction: Minn. Stat. 181.79. Support and the 25% limit: 15 USC 1673 and 29 CFR 870.11. Meal money on day trips is wages because there is no overnight stay. Gift cards are cash equivalents and never a tax-free small gift. The 2026 deferral limit is 24,500, the age-50 catch-up is 8,000, and catch-up must be Roth if prior-year Social Security wages from the employer were over 150,000. OUTSIDE PAYMENTS. Federal deposit 22,528.10 including the matching employer Social Security and Medicare; Minnesota withholding 4,455.46; Paid Leave 390.70 from employees plus an equal employer half, paid quarterly; support 687.26 to Minnesota and 581.82 to Wisconsin; garnishment 478.47 to Twin Lakes' attorney; employee 401(k) 6,226.66; prevailing wage plan 8,319.18. A note that lists only amounts withheld from employees, and says so, is acceptable. THAO. His withholding is unchanged at 236.50 federal. The overtime deduction is claimed on the tax return, and withholding changes only if he files a new W-4.
   - The work **differs, and the work is right**: Net \$78.97 higher: disclosed contract-wording reading on Duluth overtime, and Andrea's commission placed in weeks earned. All else matches.

</details>

<details>
<summary>Complications built into the files</summary>

- Two overtime rules meet on public jobs (time export, prevailing wage schedule, pay policy). State rules require a premium after 8 hours a day on site. Federal law requires half the weighted average rate after 40 hours a week. A professional works out both for each week and pays the larger total, because the daily premium counts toward the federal amount. The July 3 holiday premium works the same way. The completion bonus and low-paid travel hours both change the average.
- Andrea Cooper is hourly and earns commission for June. The commission belongs in her June regular rate, so overtime weeks in June need a top-up. The June hours are on a separate tab of the pay master. Nothing in the folder mentions this.
- Roger Baker's commission check passes the 401(k) limit and the Social Security wage base at once. His age, 2025 wages and year-to-date figures are on different tabs. The limit and the 2026 Roth catch-up rule are expert knowledge.
- Cynthia Ortiz's piece earnings fall below the Minneapolis minimum wage in week one. Week two and holiday pay hide it if the two weeks are looked at together.
- Gabriel Vandenberg has two support orders and a creditor garnishment. The limit depends on his family statement, the arrears boxes, and tax on his meal money. Current support alone is over the cap, so it is shared and arrears get nothing. The creditor gets nothing because support already exceeds the 25% federal limit.
- Deductions and pay that people asked for but that should not be handled as asked: the laser charge backed by a form signed before the damage, the partial-day dock Sophia asked for, untaxed gift cards, and Marcus Thao's request to stop federal tax on overtime.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Are prevailing wage and holiday premiums credited against weekly overtime, instead of paid on top of it? | For the week ending July 5 the Bassett Meadow crew gets only the daily prevailing wage premium, with no extra weekly overtime premium: Gardner 182.40, Thao 171.00, Novak 166.80, Warsame 151.03. The surfacing crew's July 3 premium (Kowalski 137.25, Ali 107.25) is credited, leaving top-ups of 54.71 and 42.30. Allow \$1 per figure. |
| c2 | 9 | Is week-two overtime based on each person's weighted average rate, including travel hours and the crew bonus? | Total overtime premium for the week ending July 12 (all premium lines added together), within \$1: Gardner 373.29, Novak 305.25, Thao 236.78, Erickson 194.19, Carranza 170.48, Brandt 191.57. Warsame, under 40 hours that week, still gets his daily premium of 96.15. |
| c3 | 9 | Does Andrea Cooper get extra overtime on her period 6 commission for the June weeks over 40 hours? | Adds \$61.34 (commission spread equally over the four June weeks) or \$64.04 (spread equally over the hours), on top of the 77.50 overtime for this period. Uses June hours of 44.5, 47.25, 39.5 and 43 from the weekly hours history. |
| c4 | 6 | Are the period 6 commissions right for both Roger Baker and Andrea Cooper? | Baker: commissionable receipts 424,140.00, commission 21,771.45, less 6,000 of June draws = 15,771.45, plus the current 3,000 draw = 18,771.45 gross. Cooper: 201,750.00 at 0.75% = 1,513.13. |
| c5 | 10 | Does Roger Baker's 401(k) stop pre-tax at the annual limit and continue as Roth catch-up? | Pre-tax 1,501.39 (24,500 limit less 22,998.61 year to date) and Roth catch-up 938.90. The catch-up must be Roth because he is 57 and his 2025 Social Security wages (176,100) were over \$150,000. The Roth part stays in taxable wages, which are 16,842.06. Federal tax is 3,333.77. |
| c6 | 7 | Is Cynthia Ortiz brought up to the Minneapolis minimum wage for the week ending July 5? | Make-up pay of 101.44: 32 hours at 16.37 = 523.84, less piece earnings of 422.40 (13.20 an hour). Tested on that week alone, without holiday pay and without averaging in week two. |
| c7 | 9 | Is Gabriel Vandenberg's child support capped at 55% of disposable earnings and shared correctly? | Disposable earnings 2,307.42, not reduced by medical or 401(k). Cap at 55% = 1,269.08. Minnesota case gets 687.26 and Wisconsin case 581.82, in proportion to current support of 704 and 596. Nothing goes to past-due support. Allow \$2 per figure. |
| c8 | 8 | Are the two creditor garnishments right: nothing for Vandenberg, 25% for Johansson? | Vandenberg 0.00, because support already takes more than the federal 25% limit for ordinary creditors. Johansson 478.47 (allow \$1): 25% of 1,913.86, which is over the 1,825.60 line using the \$11.41 wage and before medical and 401(k). |
| c9 | 7 | Is Jeffrey Novak's \$485 laser charge held back while Hassan Ali's \$150 advance repayment is taken? | Novak: no deduction. The note says why: Minnesota law needs written consent given after the damage, and his form dates from March 2025. It gives a way forward, such as asking for new voluntary consent or absorbing the cost. Ali: 150.00 is taken, since he signed after the advance was paid. |
| c10 | 5 | Is Sophia Rivera docked for the full day only, not the 3.5 hours? | Deducts 330.00 (one tenth of 3,300) for July 10 and nothing for July 8, so salary paid is 2,970.00. The note explains that an exempt employee cannot lose pay for part of a day, even if she asks. |
| c11 | 7 | Are Rochester meal money and gift cards taxed, and Duluth meal money left untaxed? | Taxed as wages: Rochester day trips (Vandenberg, Vang and Lindstrom 100 each, Fitzgerald 75) and the \$100 gift cards (Okafor, Xiong, Aldrich), with the card value not paid out again. Untaxed: the Duluth overnight crew's 225 each (Erickson, Carranza, Brandt). |
| c12 | 6 | Do the net pay figures agree with the answer table for all 26 people? | At least 24 of 26 net pay figures are within \$3 of the table in the answers. Batch net pay is about 65,406.64. Baker's Social Security stops at the wage base (tax on 13,301.60 = 824.70). |
| c13 | 4 | Does the load file match the register to the cent and follow the layout, including the overtime memo? | Net pay per person (E less D less T rows) equals the register. Weeks are on separate rows, codes are from the list, and trailer count, ID sum and net total are right. Gift cards have the NCO offset. QOT memo leaves out premium owed only under state law (Warsame 48.66, not 247.18). |
| c14 | 4 | Could Michelle release the batch and answer staff from the cover note alone? | Two pages at most. Opens with net pay and the outside payments, including support, garnishment, taxes, 401(k) and 8,319.18 to the prevailing wage plan. Gives ready-to-send wording, including telling Marcus Thao that overtime is still subject to withholding, and that he can file a new W-4 or claim the deduction on his return. |

Fatal mistakes:

- The load file is missing, or leaves out employees, so the Friday payroll cannot be posted.
- Net pay in the load file differs from the register for several people, so wrong amounts would be deposited.
- Overtime is left unpaid for most hourly employees, or weekly hours are averaged over the two weeks.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
