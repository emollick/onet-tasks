# Estimate the Line 2 blancher rebuild

[All jobs](../../../README.md) › [Repair](../../README.md) › [First-Line Supervisors of Mechanics, Installers, and Repairers](../README.md) › everyday assignment for O\*NET task 2919

> **O\*NET task:** Compute estimates and actual costs of factors such as materials, labor, or outside contractors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Price the winter rebuild of a cannery's vegetable blancher on the company estimate form, and set it beside the actual cost of last winter's similar job. |
|:---|:---|
| Employer (invented) | Pensaukee Canning Co., Green Bay, WI |
| To hand over | Excel job estimate workbook |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Maintenance ticket MT-30412**
>
> - **Opened:** Thu 10/22/2026
> - **From:** Rebecca Salazar, Plant Engineering, Green Bay
> - **Assigned to:** Aaron Vandenberg, Maintenance Supervisor
> - **Needed by:** Thu 10/29/2026
> - **Subject:** Job estimate, Line 2 blancher rebuild (BL-202, WR 26-1187)
>
> Hi Aaron,
>
> Happy end of corn! Can you put together the job estimate for the Line 2 blancher rebuild? Tamika Pierce likes the idea but wants a real number before she signs, and Doris can't open a job number without it. It has to be on Doris's form (MF-14, attached). Fill it in, all the tabs, and send it back to me as Excel.
>
> What's attached:
>
> - Tunde's walkdown. He counted what it needs but didn't price anything.
> - Four quotes Wei chased down: panels and ring machining, drive and trunnions, the crane, and insulation (that one's just an email).
> - The stores price list from Tuesday.
> - The cost detail on the Line 1 blancher from last winter, WO 25-0932.
>
> Line 1 is your best guide for hours. Same machine, just shorter. It did have that mess with the wrong panels and the crane truck dying, so don't carry that time over. We're not planning on it twice!
>
> Tamika WILL ask why this isn't the same number as Line 1, so please fill in the Line 1 actual column too. That one should be what it really cost us, mess and all. Then a few lines in the notes box on what's driving the difference, in plain English.
>
> Oh, and timing: start Monday January 4, three weeks, day shift, straight time. I'll get POs out by mid-November, so the quotes will all still be good. The recirc pump isn't part of this, and we're keeping the VFD we have.
>
> Sorry this is a bit all over the place, it's been that kind of week. Thank you!!
>
> Rebecca

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MF-14\_Job\_Estimate\_Form.xlsx](inputs/MF-14_Job_Estimate_Form.xlsx) · Excel workbook, 16 KB
- [Quote\_AF-26-418\_panels\_ring\_machining.pdf](inputs/Quote_AF-26-418_panels_ring_machining.pdf) · PDF, 4 KB
- [Quote\_FCQ-60418\_drive\_trunnions.pdf](inputs/Quote_FCQ-60418_drive_trunnions.pdf) · PDF, 4 KB
- [Quote\_V-2611\_drum\_lifts.pdf](inputs/Quote_V-2611_drum_lifts.pdf) · PDF, 3 KB
- [RE\_Line\_2\_blancher\_insulation\_price.eml](inputs/RE_Line_2_blancher_insulation_price.eml) · email, 1 KB
- [Stores\_price\_list\_2026-10-20.csv](inputs/Stores_price_list_2026-10-20.csv) · CSV table, 6 KB
- [WO\_25-0932\_Line1\_blancher\_cost\_detail.xlsx](inputs/WO_25-0932_Line1_blancher_cost_detail.xlsx) · Excel workbook, 17 KB
- [WR\_26-1187\_BL-202\_walkdown.docx](inputs/WR_26-1187_BL-202_walkdown.docx) · Word document, 105 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MF-14\_Job\_Estimate\_WR\_26-1187\_BL-202.xlsx](output/MF-14_Job_Estimate_WR_26-1187_BL-202.xlsx) · Excel workbook, 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Rebecca,
>
> The Line 2 blancher estimate is done on Doris's MF-14. **The amount to request is \$96,600** (the total is \$96,501.70, and the form rounds up). Line 1 really cost us \$74,818.91, mess and all.
>
> For Tamika, the gap of about \$21,700 breaks down like this. It's in the notes box too.
>
> | What's driving it | Amount |
> |---|---|
> | Longer machine: 3 more panels, 2 more trunnion wheels, 2 more covers | +\$10,600 |
> | Contingency, which an actual cost doesn't have | +\$8,000 |
> | New work: machining the riding rings and patching the tank floor | +\$7,700 |
> | Higher rates and prices, net of small items | +\$1,500 |
> | Not on this job: recirc pump, a fourth steam bank, last year's crane wait and panel rework | –\$6,100 |
>
> The crane wait and panel rework were only about \$2,400 of Line 1's labor, so they don't explain much either way.
>
> **Judgment calls**
> - **Blankets:** I included the \$620 removable insulation blankets because Tunde asked for them. They're on their own line if Tamika wants them out.
> - **Ring machining:** The \$5,066 is an estimate billed at actual time, and the shop won't know how much to cut until they measure. This is the softest number here.
> - **Tank floor:** The 32 hours are Tunde's figure, since Line 1 had nothing like it.
> - **Estimate date:** I used 10/22, the ticket date. Change it if you want the day it goes to Tamika.
>
> **To watch**
> - **POs:** Mid-November works. The panels take 5 weeks, so that order has to be in by November 30 to arrive by January 4. The panel and drive quotes both expire December 15.
> - **Stores:** As of Tuesday's list we're short 10 steam injectors, 2 rolls of cover gasket and 1 hinge kit. They're priced in, but Wei needs to order them.
> - **Three weeks is tight:** Line 1 ran January 5 to 29 with two Saturdays. This job needs 196 welder hours, and two welders on straight time have 240. There's no overtime in the number.
>
> The approval and job number lines are blank for Tamika and Doris.
>
> Aaron
>
> Files are in /work/output:
> - MF-14_Job_Estimate_WR_26-1187_BL-202.xlsx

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

- **Nothing**. Every tab of the form is filled in. The Line 1 costs match the records, and the prices and quantities match the quotes and walkdown. The notes explain plainly why this job costs more.
- **Nothing** (counts). Every tab is filled in. Hours, prices and last winter's actual costs match the source records, the totals add up, and the notes explain the higher cost in plain English. It can go for signature.
- **Nothing**. The form is fully filled in. Its hours, prices and Line 1 costs match the quotes, price list and old job records, and the notes explain the higher cost plainly. It can go for signature as it is.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: A complete, accurate estimate on the required form: \$96,600 requested, against a true Line 1 cost of \$74,818.91. Hours, parts, quotes and contingency all trace to the source files, and the notes explain the \$21,700 gap plainly. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every hour, price and Line 1 actual traces to the source files, and the notes explain the \$21,700 gap in dollar pieces that add up. | Every hour and dollar traces to Line 1 history, a quote or the stores list, and the \$21,700 difference is explained in plain, reconciling lines. | Every figure ties to the quotes, price list and Line 1 records, and the \$21,700 difference is explained in plain dollar amounts that add up. |
| What holds it back | The notes give little on schedule: order lead times and the need to recheck the panel hole pattern are not mentioned. | It does not warn that five-week panel and gearmotor lead times leave little slack between mid-November orders and the January 4 start. | It does not mention part lead times, such as five weeks for panels, or an order-by date; some remarks are terse. |
| Why this grade | The form is complete and the numbers check out. Last winter's delays are left out of the new hours but kept in the Line 1 actual cost. The plant manager gets a plain, adding-up answer on the difference. | The form is fully completed, follows the company's estimating rules, avoids the traps in the source files, and gives the plant manager a supported number with a clear Line 1 comparison. Most supervisors would slip somewhere. | The form is complete and the total is right. Line 1's delays stay out of the new hours but in its actual cost. The plant manager gets a clear, reconciled answer on the difference, with few slips to fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The form is complete. Its hours, prices and Line 1 costs match the source records, the arithmetic holds, and the notes explain the difference plainly. Only the manager's and controller's sign-offs remain, as they should.
- **Nothing** (counts). The form is fully filled in. Hours, prices and last winter's actual cost match the records, the plant's estimating rules were followed, and the notes explain the cost difference plainly. It can go for signature.
- **Nothing**. The official form is fully filled in. Hours, prices and last winter's actual costs match the source records, the form's rules were followed, and the notes explain the higher price plainly. It can go for signature.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The estimate is complete and ready to use: the hours, parts, quotes and contingency trace to the files, and Line 1's true cost is right. The \$21,700 gap is explained plainly and adds up. No mistakes were found.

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
| What it does best | Every hour, price and Line 1 actual traces to the source files and follows the form's own estimating rules, giving a total Tamika can sign. | Every figure traces to a quote, price list or Line 1 record, and the cost gap is explained in plain dollar amounts. | Every hour, price and Line 1 actual traces to the source files, and the \$21,700 gap is explained in plain dollar amounts that add up. |
| What holds it back | The notes box is longer than the few lines requested, and the schedule and stores-shortage warnings appear only in the message, not on the form. | The notes box is dense, and the tight three-week schedule and stock shortages are explained only in the message, not on the form. | The end-seal and cover hours rest on a split that is only briefly explained, and the notes box is fairly dense. |
| Why this grade | The \$96,600 figure and the true Line 1 cost both check out against the records. The cost difference is explained in plain dollars, and ordering and schedule risks are flagged. Most supervisors would slip somewhere in this much detail. | The form is complete, its totals match the source records, and the usual traps were avoided. The plant manager gets a number she can sign and a clear reason it differs from Line 1. | The form is completely filled in and the totals check out against quotes, stores prices and last year's records. It avoids the traps, explains the difference clearly, and warns about order dates, stock shortages and a tight schedule. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt Line 1 labor from all 107 transactions: 572 hr and \$31,366.51 as posted, including 16 hr delay, 24 hr rework, overtime and the 7 hr reversal. Matches.
- Rebuilt Line 1 stores net of returns: \$6,911.25 parts and \$1,623.75 consumables. Invoices: \$23,802.40 material and \$11,115 services, using invoiced freight of \$196.40 and the \$535 extra. All match.
- Rebuilt Line 2 hours by op and craft from Line 1 regular time, scaled by panels, wheels, banks and covers, plus the floor patch and ring helper. 629 hr and \$34,859.50 match.
- Checked all 24 material lines against the quotes, stores list and walkdown counts, with full issue units. Quantities, prices and the \$35,793.70 total are right.
- Checked outside services: ring machining is T&M at \$5,066; crane \$6,480, insulation \$3,940 and blankets \$620 are firm. The panels and patch plate are correctly treated as material. Right.
- Recalculated consumables at 5%, contingency at 10% and 15%, the total of \$96,501.70 and the request of \$96,600. Right.
- Compared the form with the blank MF-14: no formulas, labels or rates were changed, and all tabs needing entries are filled.
- Rebuilt the explanation of the \$21,683 difference: about +10,575, +7,663, +8,000, +1,505 and -6,060. Agrees with the rounded figures in the notes and the message.
- Checked the message claims: stores shortages (10 injectors, 2 gasket rolls, 1 hinge kit), the November 30 panel order date, quote expiry dates, 196 against 240 welder hours, and Line 1 dates with two Saturdays. All hold.
- Looked at every page image: the text is readable, the notes fit their box and nothing overlaps.

Inspector 2:

- Rebuilt Line 1 labor from the 111-row export by op, craft and pay type: 572 hr and \$31,366.51 as posted. This includes 16 hr delay, 24 hr rework and the -7 hr wrong-WO reversal. Matches the form.
- Rebuilt the rest of the Line 1 actual column: parts \$6,911.25 net of returns, CONSUM \$1,623.75, material invoices \$23,802.40 (freight as invoiced at \$196.40) and services \$11,115 including the \$535 extra. Total is \$74,818.91, which matches.
- Scaled Line 1 hours without DLY and RWK for panels (15/12), trunnions (6/4), steam banks (3/4) and covers (10/8). Added the 32 hr tank patch and 16 hr ring helper, and left out the pump. All 12 ops and the 629 hr / \$34,859.50 total agree.
- Checked every materials line against the two quotes, the stores list and the walkdown counts, including whole rolls, boxes and pipe lengths and the panel price break. The \$35,793.70 total is right, and the VFD option and pump parts are correctly left out.
- Checked outside services: ring machining \$5,066 as T&M, crane \$6,480, insulation \$3,940 and blankets \$620 as firm. The fab shop's panels, patch plate and delivery are correctly in materials.
- Recalculated consumables at 5%, contingency at 10% and 15%, the \$96,501.70 total and the \$96,600 rounded request. All correct.
- Compared the submission with the blank MF-14: no form formula, rate or label was changed, and merged cells are intact.
- Recomputed the Line 1 to Line 2 difference breakdown: about \$10,575 size, \$7,663 new work, \$8,000 contingency, \$1,520 rates and prices, and -\$6,074 dropped items. The rounded figures are right and add to \$21,700.
- Checked dates and claims in the message: Jan 4 2027 is a Monday, and Nov 30 is 5 weeks before it. The quote expiries, stock shortages (10 injectors, 2 gasket rolls, 1 hinge kit), 196 against 240 welder hours and the two Line 1 Saturdays are all correct.
- Looked at the page images for the Summary, Labor, Materials and Outside tabs: the notes box text fits and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. In-house labor: about 632 hours and \$35,035 (MW 224, WF 196, EI 44, UT 168) at the 2026-27 straight-time rates. Line 1 hours without the 40 DLY/RWK hours and without the 16-hour recirc pump op, scaled by count (covers 10/8, panels 15/12, trunnions 6/4, banks 3/4), plus 32 hours for the tank patch and a 16-hour helper for the ring machinists. Reasonable judgment on scaling may land anywhere from about 600 to 665 hours; the totals below move with it.
   - The work **agrees**
2. Materials: \$35,793.70 = stores parts \$5,338.70 (15 stock items at current average cost in full issue units, including 3 gasket rolls, 3 pipe lengths, 2 chain boxes, 4 boxes each of bolts and nylocks) + fab shop items 1-3 \$16,585.00 + drive and trunnion quote \$13,870.00 including freight, leaving out the optional VFD.
   - The work **agrees**
3. Shop consumables: 5% of in-house labor = \$1,751.75.
   - The work **agrees**
4. Outside services: firm \$11,040.00 (crane \$6,480 for two trips + insulation \$4,560 including the removable blankets) and T&M \$5,066.00 (ring machining).
   - The work **agrees**
5. Contingency: \$7,258.05 (10% of labor, materials and consumables, \$72,580.45) + \$759.90 (15% of the T&M ring machining); none on firm services.
   - The work **agrees**
6. Estimate total: \$96,704.40, so \$96,800 requested. With other reasonable labor hours, roughly \$94,500 to \$99,000.
   - The work **agrees**
7. Line 1 actual: \$74,818.91 = labor 572 hours, \$31,366.51 (including delay, rework and OT, net of the reversed entry) + materials \$30,713.65 (stores parts net of returns \$6,911.25 + invoices \$23,802.40) + consumables \$1,623.75 + outside services \$11,115.00 (as invoiced, including the \$535 insulation extra).
   - The work **agrees**
8. Difference: about \$21,885 over Line 1. Main drivers: \$8,017.95 contingency, which actuals do not have; \$5,066 ring machining plus a helper; three more panels and two more trunnions with four more bearings; the tank floor patch; higher rates and prices. Offsets: one fewer injector bank, no pump rebuild, no delay or rework time.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
