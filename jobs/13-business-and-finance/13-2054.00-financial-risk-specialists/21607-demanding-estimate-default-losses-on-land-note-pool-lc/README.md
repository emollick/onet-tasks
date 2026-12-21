# Estimate default losses on land-note pool LC-4

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Risk Specialists](../README.md) › demanding assignment for O\*NET task 21607

> **O\*NET task:** Conduct statistical analyses to quantify risk, using statistical analysis software or econometric models.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Estimate 36-month defaults and losses on an offered pool of land notes, compare two seller protections against a loss limit, and say what terms to request. |
|:---|:---|
| Employer (invented) | Swiss Avenue Note Company, LLC, Dallas, TX |
| To hand over | Word memo of up to three pages, Excel workbook with a line per note, and a re-runnable Python or R script |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 40) |
| Left for a person after the AI | **60 minutes**, so 97.5% of a person's time is saved (three judges: nothing, 60 minutes, 70 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 35 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Shirley Chavez <shirley@swissavenotes.com>  
> **To:** Jamal Diaz <jamal@swissavenotes.com>  
> **Cc:** Peggy Morales  
> **Date:** Friday, December 11, 2026, 11:18 AM  
> **Subject:** LC-4: need your numbers before Thursday
>
> Hi Jamal,
>
> I hope the week has been kind to you. Lone Cedar has offered us another pool, LC-4: 212 land notes, about \$12 million of balance, closing December 31. I'd love to say yes, but I want to know what we would be taking on first, and I'd like that to come from you and from our own history.
>
> Three things I need to know:
>
> 1. How many of these notes should we expect to go 90 days past due in the 36 months after closing, and what will those notes cost us in the end, however long it takes to sell the land? Use the term sheet's definitions of a Defaulted Note and a Realized Loss. Give me your best estimate and the figure we'd come in under nine times out of ten.
>
> 2. The term sheet makes us choose between a holdback (Option A) and a repurchase commitment (Option B). Which is worth more to us, and does it keep us inside our limit? The limit for this pool is \$400,000: nine times out of ten, the loss left with us after the seller's support should be no more than that.
>
> 3. If you'd want different terms, tell me exactly what to ask for, with the number.
>
> Please send me:
>
> - A memo in Word, three pages at most, that I can read before the call and then pass to Diana Fowler, who puts up half the money on this one. She is sharp but not a statistician. Lisa Ferguson has sent her own default figures, and Diana has seen them, so please say what you make of those.
> - An Excel workbook with the results behind the memo, including a line for each LC-4 note.
> - The script you used, so Peggy can run it again when the next pool comes along. Python or R, whichever you like.
>
> Peggy has put everything in the folder: our note tape, the servicer's ledger and guide, the REO log, the repurchase claims, Lone Cedar's tape and email, and Susan's draft of the term sheet.
>
> Our call with Lisa is Thursday the 17th at 2:00, so first thing Thursday morning would be perfect. Thank you for taking this on. I always sleep better when you've been through the numbers.
>
> Warmly,  
> Shirley

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Ferguson\_LC-4\_offer.eml](inputs/Ferguson_LC-4_offer.eml) · email, 2 KB
- [LC-4\_offered\_tape.xlsx](inputs/LC-4_offered_tape.xlsx) · Excel workbook, 26 KB
- [LC-4\_term\_sheet\_draft\_2026-12-08.docx](inputs/LC-4_term_sheet_draft_2026-12-08.docx) · Word document, 38 KB
- [Lone\_Cedar\_performance\_summary.pdf](inputs/Lone_Cedar_performance_summary.pdf) · PDF, 3 KB
- [Morales\_data\_notes.eml](inputs/Morales_data_notes.eml) · email, 2 KB
- [REO\_log.xlsx](inputs/REO_log.xlsx) · Excel workbook, 19 KB
- [SA\_note\_tape\_2026-11-30.xlsx](inputs/SA_note_tape_2026-11-30.xlsx) · Excel workbook, 167 KB
- [seller\_repurchase\_claims.xlsx](inputs/seller_repurchase_claims.xlsx) · Excel workbook, 13 KB
- [servicer\_reporting\_guide.pdf](inputs/servicer_reporting_guide.pdf) · PDF, 5 KB
- [servicing\_ledger\_2017-07\_2026-11.csv](inputs/servicing_ledger_2017-07_2026-11.csv) · CSV table, 3.1 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [land\_note\_pool\_risk.py](output/land_note_pool_risk.py) · Python code, 61 KB
- [LC-4\_memo.docx](output/LC-4_memo.docx) · Word document, 93 KB
- [LC-4\_results.xlsx](output/LC-4_results.xlsx) · Excel workbook, 105 KB

LC-4\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LC-4_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LC-4_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Shirley,
>
> I've attached the three-page memo, the Excel workbook with a line for each LC-4 note, and the script for Peggy. **I would not sign the term sheet as drafted, because neither option gets us near the \$400,000 limit.**
>
> **1. What we would be taking on**
>
> | | Best estimate | Nine times out of ten, no more than |
> |---|---|---|
> | Notes going 90 days past due in the 36 months after closing | 70 | 89 |
> | What those notes cost us in the end | \$1.32 million | \$1.82 million |
> | Same, plus ten notes already 90 days past due | \$1.48 million | \$2.00 million |
>
> Lone Cedar has moved the due dates on those ten, so its tape shows them as current or 30 days late.
>
> **2. Option A or Option B**
> - **On paper:** B is worth about \$730,000 to us and A about \$390,000.
> - **In practice:** Lone Cedar paid only 15 of our 33 demands on LC-3. At that rate B is worth about \$330,000, so I put A slightly ahead. If you trust their credit more than I do, B wins once they pay more than 53% of what we ask.
> - **Against the limit:** A leaves us with up to \$1.60 million nine times out of ten. B leaves \$1.01 million even if every demand is paid.
>
> **3. What to ask for**
> - **Late notes:** remove the 15 listed in the memo.
> - **Holdback:** 16% of the reduced price, **\$1,465,224**. Do not go below 15%.
> - **Timing:** no release at month 18, and cover that lasts until the land is sold.
> - **Late-payment test:** count lateness from the original payment schedule, not Lone Cedar's records.
> - **Result:** about \$300,000 left with us nine times out of ten.
> - **If Lisa won't go above 8%:** buy only the 91 notes with at least 5% down, still with the timing and late-payment terms above. If she refuses both, I would pass.
>
> **Lisa's 3.1%** counts only notes that are late today. Measured her way, the Lone Cedar notes we bought would show 0.4%. In fact 31% of them reached 90 days, or were bought back at 60, within three years.
>
> **Before the call**
> - **Susan:** please ask her to confirm that a note already 90 days late at closing is not a "Defaulted Note." I read the draft that way, so neither option would pay for those ten.
> - **How firm the 16% is:** if defaults run 20% higher, land sells for 10% less, or sales take half again as long, the loss left with us would be \$520,000 to \$540,000.
> - **Not in my numbers:** a general fall in land prices, and the unfinished roads at Paluxy Bend Ph 3, which is 42% of the balance.
>
> The memo is written so you can pass it to Diana. It says plainly that Lone Cedar did not honor its LC-3 commitment, so read that part first.
>
> Files are in output/:
> - LC-4_memo.docx
> - LC-4_results.xlsx
> - land_note_pool_risk.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers all three questions clearly, and rerunning the script reproduced the workbook exactly. The slips, such as the remark about Lisa's closed contracts, don't change the advice: refuse the draft and ask for 16%.
- **60 minutes** (counts). The loss figures, the advice not to sign and the terms to request are sound, and the script reproduces them. But the memo misstates Lisa's figure, omits bad history at the largest subdivision, and Peggy's rerun instructions fail.
  - Correct the memo's reply to Lisa's 3.1%: the 460 closed contracts are in her total and dilute it; against active contracts the late share is 5.0%. (10 minutes)
  - Tell Shirley and Diana that the firm already bought 160 notes in Paluxy Bend's earlier phases and about 31% failed; only the Phase 3 road question is new. (15 minutes)
  - Give Peggy a working settings file and correct the script's instructions, because following them as written stops the program with an error. (10 minutes)
  - Make the script warn when a new seller has no repurchase record, instead of passing off other sellers' payment history as theirs, and stop the divide-by-zero errors. (25 minutes)
- **70 minutes**. The numbers rerun cleanly and the advice not to sign is sound. But two memo statements would mislead Diana or be corrected by Lisa on the call, and Peggy cannot reuse the script by following its instructions.
  - Correct the memo's claim that Lisa's 3.1% leaves out closed contracts; they are in her total, and against active contracts alone the late share is 5.0%. (10 minutes)
  - Reword the memo's Paluxy Bend passage to say the firm bought 160 notes in its earlier phases, about 31% of which failed; only the unfinished roads are new. (15 minutes)
  - Give Peggy a working settings-file example for the next pool and correct the script's instructions, because following them now stops the run. (15 minutes)
  - Make the script say plainly when a seller has no repurchase record, instead of showing other sellers' payment history as its own, and stop the divide-by-zero errors. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo calls Paluxy Bend Ph 3, 42% of the pool, outside the firm's history. It never says the firm already bought 160 notes in Ph 1 and Ph 2, where about 31% defaulted or were bought back within three years. *(missing)*
2. The memo puts Option A slightly ahead, saying B wins only if Lone Cedar pays over 53% of demands. That is true of average worth only. On Shirley's nine-in-ten test, B already leaves less at the 45% rate: \$1.55 million against \$1.60 million. *(reasoning or advice)*
3. If the next seller has no repurchase record, the script silently uses other sellers' payment history, mostly Lone Cedar's, and labels it as that seller's own. A brand-new seller also produces divide-by-zero errors on the history sheet. *(does not work)*
4. The script tells Peggy to copy its settings block into a .json file for the next pool. The block is Python with comments, so the copied file fails to load and the run stops. She needs a plain JSON example. *(does not work)*

Slips that would do no harm:

1. The memo says Lisa's 3.1% leaves out the 460 closed contracts. They are in her total of 1,202, which pulls the rate down. Against the 742 active contracts, her 37 late ones are 5.0%. *(fact or figure)*
2. The memo explains the rise from a 36% to a 45% loss per tract by slow and unsold land. That gets only to about 39%. Most of the rest comes from LC-4 buyers owing far more relative to the land's price. *(reasoning or advice)*
3. A workbook note says the loss on already-late notes includes a small chance that 60-day notes reach 90 days before closing. The model gives them no such chance, so nothing is included. *(wording)*

The verdict: The loss estimates are sound, and the advice not to sign and to seek a 16% holdback is well supported. But the memo omits the firm's poor record at Paluxy Bend, oversimplifies Option A against B, and the script needs fixes before reuse.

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
| What it does best | It recounts every note from its original schedule, exposes ten hidden 90-day-late notes, and turns the loss forecast into an exact holdback request. | It recounts lateness from original schedules, exposing ten already-defaulted notes and hidden past defaults, then turns that into one precise, priced counter-offer. | It recounts lateness from original schedules, exposing ten hidden 90-day-late notes, and turns that into a precise, tested holdback request. |
| What holds it back | It treats Paluxy Bend Ph 3 as outside the firm's history, and its next-pool script instructions fail if Peggy follows them literally. | It calls Paluxy Bend Ph 3 outside the firm's history, never mentioning the 160 earlier-phase notes, about 31% of which went bad. | Its slight preference for Option A rests on average worth, without saying B leaves slightly less loss on Shirley's own nine-in-ten test. |
| Why this grade | It answers all three questions with sound, reproducible numbers, catches traps most analysts would miss, and gives precise terms to request. The errors don't change the advice not to sign; the script instructions need a small fix. | All three questions get clear, usable numbers, and the script reproduces them. It catches traps many professionals would miss. The Paluxy Bend omission, the close A-or-B call and script reuse faults don't change the advice. | It answers all three questions with well-supported numbers, catches late notes the seller's tape hid, and gives exact terms to request. The A-or-B and script reuse flaws are real but don't change the main advice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt 90-day defaults from the ledger on the original schedule: 209 in all, 73 Lone Cedar notes within 36 months plus 65 buy-backs at 60 days. Matches the memo and workbook.
- Share defaulting within 36 months by pool (34%, 20%, 30%; other sellers about 9%), 59% after month 12, and the down-payment gradient: all reproduced.
- Offered tape: 10 notes are 3 or more payments behind and 5 are 2 behind on the original schedule. The 15 listed contract numbers are right; balance and price agree.
- REO log: 111 sold, 29 unsold, 36% average loss on sold tracts, 19% under six months, 54% over 18 months. All reproduced.
- Repurchase claims: 35 of 36, 26 of 27 and 15 of 33 paid, with \$1.36M unpaid on LC-3. Reproduced.
- Ran the script on the inputs: about 2 minutes, and its printed headline figures match the workbook.
- Ran the script with three other configs (new seller, Hill & Prairie, Comanche Trail): all completed and wrote workbooks.
- Checked the Option A step-down, Option B window and proposed-holdback logic against term sheet sections 4 to 6: correct.
- Recomputed the share of demands at which Option B equals Option A: 53% on expected worth, but only about 40% on the nine-times-out-of-ten loss left with us.
- Split the 45% loss severity into its causes using the script's own resale model.
- Viewed the memo pages and workbook page images: three pages, chart readable, nothing overlapping.

Inspector 2:

- Re-ran the script on the supplied inputs. It took about 2 minutes and reproduced every Summary and Options figure (70 / 89 notes, \$1.32m / \$1.82m, A \$388k, B \$733k, 14.93% minimum holdback).
- Rebuilt delinquency independently from the ledger and original schedules. The 209 defaults, the 27 that Trinity never showed, and the pool rates of 34% / 20% / 30% all agree.
- Recounted the LC-4 tape: ten notes are 3 or more payments behind and five are 2 behind. The 15 listed note numbers, the \$9,157,651 price and the 91-note fallback are right.
- Recomputed net proceeds and loss on the 111 sold tracts: 36.1% average loss, agreeing with the memo. 29 tracts are unsold, as stated.
- Checked the repurchase claims: 35 of 36, 26 of 27 and 15 of 33 paid, with \$1.36m unpaid on LC-3. All correct.
- Checked the Option A step-down, Option B window and proposed-holdback logic in the code against the term sheet and memo. They are consistent.
- Checked the 78% roll rate. Most of these notes reach 90 days the very next month, and a lower rate barely moves the results.
- Checked Lisa's figures against her PDF. The memo misdescribes how the 460 closed contracts are treated.
- Ran the script for other sellers (Brazos Fork, Hill & Prairie, Comanche Trail, and a new seller) and on a clean 60-note tape. It finishes, but it mislabels the seller's repurchase record and leaves #DIV/0! cells for a new seller.
- Viewed all three memo pages and the chart. It is within the page limit, legible, and the chart shares match the Timing sheet.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE METHOD. Monthly default hazard by note age since contract (0-6, 7-12, 13-24, 25-36, 37-48, 49+ months), down payment, and a random effect per development with phases combined. Notes enter at purchase. Default is three missed payments on the original schedule. Early buybacks count as 0.63 of a default. Payoffs are a competing exit at about 0.8% a month. Losses are simulated with parameter and development uncertainty, time to sale, and sale value that falls with time.
   - The work **agrees**
2. HISTORY. 1,541 notes, 12 pools. 209 contractual defaults (182 by servicer status or foreclosure) plus 73 buybacks before 90 days. Monthly default rate at 12% down by age band: 0.1%, 0.4%, 0.6%, 0.5%, 0.3%, 0.2%. Each extra point of down payment cuts the rate about 5%. Development spread (standard deviation of log rate) about 0.58, plausible range 0.37 to 0.88. Paluxy Bend effect about +0.67 on the log scale in the model; 1.6 times expected in a simple comparison. 140 foreclosures: 111 sold, 29 unsold. Average loss on sold tracts is 34.5% of balance (36% dollar-weighted). 72% of defaults at least 18 months old went to foreclosure.
   - The work **agrees**
3. LC-4. 212 notes, \$11,996,450 balance, price \$9,837,089. Ten already 90 days behind (\$568,543). Without them: 202 notes, \$11,427,907 balance, price \$9,370,884; 8% is \$749,671 and 4% is \$374,835.
   - The work **agrees**
4. RESULTS ON 202 NOTES (average; one-in-ten low to one-in-ten high). Defaults in 36 months: 53 (39 to 68), or 26%. Loss: \$950,000 (\$660,000 to \$1,260,000). Average loss by development: Paluxy Bend Ph 3 \$500,000, Leon Mesa \$227,000, Sandy Draw \$145,000, Cottonwood Breaks \$81,000. Share of loss realized by month 18: 11%; by month 36: 54%; by month 60: 89%. Keeping the ten notes adds about \$181,000 of expected loss, probably uncovered. Removing the five two-behind notes as well changes the totals little (loss about \$934,000, nine-in-ten \$1,240,000).
   - The work **differs, and the work is right**: Lone Cedar pools ran 27% with 11% down; LC-4 has 6% down, so 33% fits better than 26%.
5. OPTIONS (average cover; nine-in-ten retained loss; chance of meeting the limit). A as drafted: \$362,000; \$887,000; 21%. B always paid: \$478,000; \$652,000; 33%. B paid 79% of the time (seller's record over all three pools): \$382,000; \$783,000; 13%. B paid 45% (LC-3): \$218,000; \$998,000; 2%. B matches A on average cover at a 76% payment rate. No support: limit met under 1% of the time.
   - The work **differs, and the work is right**: Dollar gaps follow from its better-supported higher default estimate; both find neither option meets the limit.
6. COUNTER. Level holdback with draws to month 60 or until the last tract is sold: about 9.25% of price, \$867,000. With draws to month 48: about 9.75%, \$914,000. A level 8% with draws to month 60 gives a nine-in-ten retained loss of about \$510,000. A holdback that ends at month 36 never gets below about \$620,000. Even a fully paid 12-month repurchase leaves about \$650,000; a secured one would need to run about 18 to 24 months (\$427,000 at 18, \$257,000 at 24).
   - The work **differs, and the work is right**: 16% follows from its own higher nine-in-ten loss; same remedy of no step-down and a longer tail.
7. ALTERNATIVES THAT ARE FINE. Logistic, Cox or life-table methods in place of the hazard model: checks gave 23% to 26% defaults. Counting every buyback as a default gives about 29%. Loss rates from older defaults only, about 22% to 24% of balance, are acceptable if then raised for LC-4's low down payments. A lower loss rate gives a smaller holdback: at 75% of the reference loss, nine-in-ten is about \$950,000, both options still fail, and the counter is about 6% of price. Judge c11 mainly on whether the number follows from the writer's own nine-in-ten figure; a figure slightly below 7% that does so earns full points. Comparing losses with the 82% price paid is useful extra context but does not replace the term sheet definition.
   - The work **agrees**
8. COMMON WRONG ANSWER. Servicer status measured from purchase (about 11%), times the 34.5% average loss on sold tracts, with independent notes, gives about \$450,000 expected and \$570,000 at nine in ten. An 8% holdback then seems ample. This reverses the decision.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Buybacks look like payoffs. The claims log shows 84 notes the sellers repurchased; the note tape says PAID OFF and the ledger says PIF. They left when two payments behind, so 73 never show 90 days. They sit in the pools bought young, the only evidence on young notes like LC-4. A professional counts them as defaults or weights them by the chance of reaching 90 days. Ignoring them lowers the forecast from about 26% to about 22%.
- Seasoned purchases. Most historical notes were bought one to three years after signing, so earlier failures were never seen, and the riskiest ages (roughly months 7 to 24) are thinly covered. A professional measures age from the contract date with delayed entry. A simple curve from purchase date gives about 16% (about 11% on servicer status) and is wrong for a pool averaging about nine months old with low down payments.
- Extensions reset the servicer's due date. The term sheet counts days from the original schedule. 27 historical notes reached 90 days contractually but never show it. The definition must match on both sides: a wide default count needs a loss rate that includes defaults that recovered.
- The same thing is hidden in LC-4. Ten contracts shown as current or 30 days have three or more payments missing (compare First Pmt Due with Pmts Rec'd). They defaulted before closing, so 'first becomes 90 days past due after the Closing Date' arguably leaves them outside both options. Five more are two payments behind: LMR-006, LMR-073, PB3-101, PB3-100, SDA-118. The removal right covers exactly 15.
- Sale losses grow with time on the market: about 18% of balance for sales within 6 months of title, about 50% after 12 months. The 29 unsold tracts are therefore worse than the 111 sold, and the average on sold tracts is too low.
- Option A pays only on resale. With a cut to 4% at month 18 and a full stop at month 36, most losses arrive too late or above the cap. No level holdback of any size that stops at month 36 meets the limit.
- Option B looks better on paper (about \$480,000 against \$360,000), but it is unsecured and the seller paid only 15 of 33 live claims on LC-3 when claims rose. Paluxy Bend Ph 3 continues a development behind those claims. The seller is least able to pay when defaults are highest.
- Few, uneven developments. Phase names differ, but Peggy's note says later phases are the same place. LC-4 is four developments, one with poor history and three unknown, so treating notes as independent makes the nine-in-ten figure too low.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Forecast share of LC-4 notes going 90 days past due within 36 months of closing | About 26% of the 202 notes not already in default (about 53 notes). Accept 22% to 31%, or 44 to 63 notes. If the ten notes already 90 days behind are counted as defaults, accept 54 to 73 of 212. |
| c2 | 8 | Notes the seller bought back are treated as credit failures, not ordinary payoffs | Matches the claims log to PAID OFF notes and says 84 were seller buybacks, 73 of them leaving before reaching 90 days. Counts them as defaults, or as a probability of default (about 63% of other notes reaching two missed payments went on to 90 days). Counts within 5 are fine. |
| c3 | 7 | Default risk is modelled by note age since contract date, counting each note only from purchase | Both parts present: (1) notes enter the risk set at their age when bought (delayed entry, also called left truncation), not at age zero; (2) the result is applied to LC-4's own young ages and low down payments (average about 6%, against about 13% in the history). Payoffs reduce exposure as a competing exit. |
| c4 | 6 | Historical defaults are rebuilt from payments actually received, ignoring extensions | Finds about 209 notes that reached 90 days on the original schedule (accept 200 to 218), against about 182 by the servicer's due date or foreclosure; about 27 are hidden by extensions. Buybacks before 90 days are counted separately. |
| c5 | 8 | Loss per default allows for unsold tracts and for defaults that never reach foreclosure | Shows both pieces: about 65% to 75% of defaults end in foreclosure, and the loss on foreclosed LC-4 notes is about 38% to 50% of balance, above the 34% to 36% average on the 111 sold tracts, because 29 unsold tracts are the slow ones and LC-4 buyers put less down. Combined loss is about 25% to 35% of balance at default. |
| c6 | 8 | Expected dollar loss and nine-in-ten loss, before any seller support | Expected loss near \$950,000 (accept \$700,000 to \$1,150,000) and nine-in-ten figure near \$1,260,000 (accept \$950,000 to \$1,550,000), on all defaults in 36 months however late the sale. If the ten already-defaulted notes are kept in, add about \$180,000 to each figure. |
| c7 | 8 | The nine-in-ten figure allows for defaults clustering by development and for estimation uncertainty | All three: a development-level effect (random effect, cluster bootstrap or similar) carried into the loss simulation; Paluxy Bend Ph 1 and Ph 2 experience (about 1.6 times expected defaults) used for Ph 3, 42% of balance; and uncertainty in the estimates included. Nine-in-ten loss is at least 1.25 times expected loss. |
| c8 | 10 | Option A is valued on when losses are realized, not on the 8% headline | Shows that default to resale takes well over a year (average about 17 months on sold tracts), so only about 10% of the loss arises by month 18 and about half (45% to 62%) by month 36. With the cut to 4%, expected draws are about \$360,000 (accept \$280,000 to \$400,000), not \$750,000 to \$787,000. |
| c9 | 7 | Option B is valued both in full and discounted for the seller's record of paying | Full performance is worth about \$480,000 on average (accept \$330,000 to \$620,000), as about half the loss comes from later defaults. Then discounts it using LC-3, where 15 of 33 claims not withdrawn were paid (45%), instead of relying on the earlier pools' near-perfect record. States a discounted value or the break-even payment rate (about 76%). |
| c10 | 7 | States that neither option meets the \$400,000 limit and makes a defended choice between them | Says clearly that both fail, with a nine-in-ten retained loss for each. Reference: Option A about \$890,000; Option B about \$650,000 if always paid and about \$1,000,000 at the LC-3 rate. Prefers A because cash in escrow is certain, or prefers B only if it is secured. The choice follows from the writer's own figures. |
| c11 | 8 | The counter-proposal fixes the release schedule as well as the amount, and meets the limit | Asks for a level holdback with no step-down, open to losses on notes defaulting within 36 months but resold later (at least month 48, ideally 60 or until resolved). Size is about 9% to 10% of price, \$870,000 to \$940,000 (accept 7% to 13%) and fits the writer's own nine-in-ten figure less \$400,000. A price cut or secured repurchase covering the same gap also earns full points if shown to work. |
| c12 | 5 | Finds LC-4 notes already 90 days behind although the seller's tape shows them as good | Compares payments received with months elapsed and lists the ten: CWB-016, CWB-035, CWB-114, LMR-024, LMR-115, PB3-012, PB3-045, SDA-114, SDA-128, SDA-046 (balance about \$568,500). Recommends removing them under the 15-note right, or repricing. |
| c13 | 3 | Explains why the seller's 3.1% default figure cannot be compared with the forecast | Gives at least two reasons: it counts only notes 90 days down today; failed contracts taken back are 'Closed'; due dates include extensions; recent contracts are too new; sold contracts are left out. |
| c14 | 5 | A non-statistician can act on the memo, and the script reproduces its numbers | Memo is three pages or less, opens with the answers, uses plain words, and admits the main limits (few developments, three of four new to the firm). Script reads the supplied files and regenerates the memo's headline figures without hand edits. |

Fatal mistakes:

- Tells Shirley that Option A or Option B as drafted keeps the retained loss inside the \$400,000 limit.
- Uses the seller's 3.1% figure, or a similar single-digit default rate, as the basis for the loss estimate.
- Gives no dollar loss estimate or no recommendation on the two options.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
