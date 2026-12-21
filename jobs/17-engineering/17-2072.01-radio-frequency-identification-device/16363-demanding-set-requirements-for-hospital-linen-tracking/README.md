# Set requirements for hospital linen tracking

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › demanding assignment for O\*NET task 16363

> **O\*NET task:** Identify operational requirements for new systems to inform selection of technological solutions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the operational requirements for a system that tracks individual pieces of hospital linen, so vendors can bid against them and a customer can be charged for losses. |
|:---|:---|
| Employer (invented) | Brays Crossing Textile Services, Houston, TX |
| To hand over | Word requirements document and Excel workbook |
| Time a person needs from scratch | **46 hours** (three estimates: 46, 46, 48) |
| Left for a person after the AI | **2 hours 40 minutes**, so 94.2% of a person's time is saved (three judges: 2 hours 10 minutes, 2 hours 40 minutes, 2 hours 55 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Arjun Myers, Director of Engineering and Systems <amyers@brayscrossing.com>  
> **To:** RFID Specialist  
> **Date:** Mon, April 6, 2026, 8:12 AM  
> **Subject:** FW: Piece tracking, what exactly are we buying
>
> This one is yours. Kathryn's note is below, files attached.
>
> I need the operational requirements for the new piece tracking system: which goods it covers, where pieces get read and why there, how accurate, how fast and how many, what tags and equipment have to live through, what has to be recorded and kept, and how we prove it works before we accept it. Vendors will bid against this in May, so every requirement gets a number, a figure someone can test, where it came from, and how we would check it. No brands, no vendor picks, no pricing of readers. They tell us how. We tell them what.
>
> People here want different things. Where they do, settle it and say why. Anything only Kathryn, Winona or Adaeze can decide, put to them with your recommendation.
>
> Two files back to me by Friday, April 17:
>
> 1. Requirements document, Word (.docx). First page is for Kathryn: what we are asking for, what she has to decide, by when. Keep the whole thing to about 12 pages.
> 2. Workbook, Excel (.xlsx), with the figures behind it, formulas live, so Winona can follow them.
>
> Everyone has been interviewed and is sick of me, so work from what is here.
>
> Arjun
>
> ---------- Forwarded message ----------  
> **From:** Kathryn Gardner <kgardner@brayscrossing.com>  
> **To:** Arjun Myers  
> **Cc:** Winona Mills; Adaeze Romero  
> **Date:** Sun, April 5, 2026, 7:40 PM  
> **Subject:** Piece tracking, what exactly are we buying
>
> Arjun,
>
> Harbor Oaks is signed. From October 1 we can charge them for what they lose, and I want to be doing it from October 1.
>
> Before we talk to a single vendor I want one document that says what this system has to do for us. Last time we let the vendor write it. I take it to the steering meeting on Tuesday the 21st, and Adaeze needs the goods list out of it for her notice to Harbor Oaks.
>
> Katy comes on in January. Build that in.
>
> Kathryn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [A-101\_clean\_side\_floor\_plan.pdf](inputs/A-101_clean_side_floor_plan.pdf) · PDF, 6 KB
- [AA-23-118\_portal\_trial\_report\_2023.pdf](inputs/AA-23-118_portal_trial_report_2023.pdf) · PDF, 8 KB
- [LSA-2022-014\_Amendment\_3\_executed.pdf](inputs/LSA-2022-014_Amendment_3_executed.pdf) · PDF, 8 KB
- [PC-07\_plant\_process\_conditions\_rev7.docx](inputs/PC-07_plant_process_conditions_rev7.docx) · Word document, 39 KB
- [RE\_tagging\_what\_we\_already\_own.eml](inputs/RE_tagging_what_we_already_own.eml) · email, 2 KB
- [cart\_manifest\_detail\_2026-03-02\_to\_2026-03-15.csv](inputs/cart_manifest_detail_2026-03-02_to_2026-03-15.csv) · CSV table, 3.0 MB
- [customer\_facility\_profiles\_2026.xlsx](inputs/customer_facility_profiles_2026.xlsx) · Excel workbook, 13 KB
- [finance\_memo\_tagging\_funding\_2026-04-01.docx](inputs/finance_memo_tagging_funding_2026-04-01.docx) · Word document, 37 KB
- [interview\_notes\_March\_2026.docx](inputs/interview_notes_March_2026.docx) · Word document, 40 KB
- [linen\_pool\_rollforward\_FY26.xlsx](inputs/linen_pool_rollforward_FY26.xlsx) · Excel workbook, 14 KB
- [plant\_RF\_and\_network\_inventory.xlsx](inputs/plant_RF_and_network_inventory.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Piece\_Tracking\_Figures.xlsx](output/Piece_Tracking_Figures.xlsx) · Excel workbook, 819 KB
- [Piece\_Tracking\_Requirements.docx](output/Piece_Tracking_Requirements.docx) · Word document, 221 KB

Piece\_Tracking\_Requirements.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Piece_Tracking_Requirements.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Piece_Tracking_Requirements.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Arjun,
>
> The requirements document (11 pages) and the workbook are ready. Kathryn's page is first.
>
> **Check today:** has Brian's heat seal press order gone out? It had to be released by April 10 for tagging to start July 6. If it waits for the 21st, tagging starts July 17 and the presses do about 181,800 pieces. We need about 200,200 to have 98% of every code tagged by October 1.
>
> **What it asks for**
> - **Goods:** tag nine product codes, not every piece. They carry 68.6% of Harbor Oaks' baseline loss, and the contract needs 65%. That is 204,600 pieces and \$188,232, against Winona's \$200,000.
> - **Where pieces are read:** at pack-out, stack by stack, not at the dock door. Only 14 of the 40 carts in the 2023 door trial would have met the Harbor Oaks tolerance.
> - **Accuracy:** 99.9%. At Kathryn's 99.5%, we would pass the monthly 50-cart count about one month in five.
> - **First charge:** December 30, because the 90 days start October 1. Kathryn expects to be charging from October 1, so tell her before the meeting.
>
> **What needs deciding**
> - **Winona, by May 15:** allow bath blankets below her 1.5 hurdle. Without them the list falls to 60.2% and we can charge for nothing. The request is written for you to send (section A3).
> - **Winona, also by May 15:** find about \$120,800 for tags the mill fits to new goods through March. Katy's added pieces need \$44,900 more before those goods are ordered. I found no budget line for either.
> - **Adaeze, by June 1:** send the goods notice. Her privacy curtains are left off because they hang about 180 days, so we would charge for them and then have to refund.
> - **Kathryn, on April 21:** four items, all on page 1.
>
> **Before it goes to vendors**
> - Send only Part B, which starts on page 5. Part A and the workbook show our money and our position with Harbor Oaks.
> - Some limits are my judgment because no document sets them. They are marked "our judgment" in the source column.
> - The bid and award dates are mine, and supplier lead times are unknown. I split the buy in two, with tags first, because the mill needs our tag by July 1.
> - Tagging has only 2.3 spare working days in 62.
>
> Files are in output/:
> - Piece_Tracking_Requirements.docx
> - Piece_Tracking_Figures.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 10 minutes**. The goods list, reading points and most figures are sound and well sourced. But one safety fallback misses goods that enter the magnet room, and several requirements and tests would not work as written once suppliers bid on them.
  - Extend the untagged-piece requirement, its test and the 99-months-in-100 promise to part stacks, which packers create about one time in eight. (35 minutes)
  - Widen the magnet-room fallback to cover thermal blankets and isolation gowns as well as bath blankets, and correct quantity, cost and Kathryn's page 1 decision. (30 minutes)
  - Change how the September cart-count test is scored or timed, so suppliers are not failed because many pieces are still untagged. (25 minutes)
  - Fix the tag-life test: the plant's presses cannot reach 60 bar, so send that run to an outside laboratory or set a pressure the plant can reach. (15 minutes)
  - Resize or lengthen the scrap-recording test, or allow substitute pieces, because the plant scraps too few pieces in those eleven days. (15 minutes)
  - Correct the request to Winona: say a curtain list does reach 65% on paper, and why it is still not recommended. (10 minutes)
- **2 hours 40 minutes** (counts). The goods list, reading points and most figures are sound and well sourced. But the finance request misstates the alternatives, one accuracy gap undermines the main promise, and several supplier tests cannot be run or passed as written.
  - Correct the Controller's request: a list with privacy curtains instead of bath blankets also qualifies and recovers about \$420,000, so refusal does not mean nothing; recheck the recommendation. (30 minutes)
  - Require untagged pieces to be caught in broken stacks as well as full ones, add a test for it, and recheck the 99-months-in-100 promise on page 1. (30 minutes)
  - Rework the September cart-count test so suppliers are not failed for pieces the plant has not yet tagged, by using fully tagged carts or moving the count later. (30 minutes)
  - Extend the fallback for the strongest MRI scanner to thermal blankets and isolation gowns, with new quantities and cost, on page 1 and in the workbook. (30 minutes)
  - Move the 60 bar tag-life test to an outside laboratory, or reset the pressure and date, because neither plant press can reach 60 bar. (15 minutes)
  - Make the scrap-recording test achievable: lengthen it, shrink the sample or allow pieces to be passed through repeatedly, since the plant scraps only about 850 a week. (15 minutes)
  - Correct the statement telling bidders that a system just below standard has at most a 1 in 20 chance of passing; it is untrue for cart counts and stock sweeps. (10 minutes)
- **2 hours 55 minutes**. The goods list, reading places and most figures are sound and well sourced. But some acceptance tests cannot be run or passed fairly, one safety fallback is incomplete, and the Controller would decide on a wrong statement.
  - Require untagged pieces to be caught in broken stacks as well as full ones, add a test for it, and correct the promised 99-in-100 monthly pass rate. (45 minutes)
  - Rewrite the September acceptance run so cart counts are scored fairly while about a quarter of pieces are still untagged, or move that check after tagging finishes. (40 minutes)
  - Correct the request to the Controller: a list with privacy curtains also reaches 65%, so refusing bath blankets does not mean recovering nothing. Explain why blankets are still preferred. (25 minutes)
  - Extend the magnet-room fallback to thermal blankets and isolation gowns, with quantities and cost, so no unproven tag reaches the 7 tesla scanner. (25 minutes)
  - Move the 60 bar tag-life test to an outside laboratory or change the in-plant pressure, because the plant's presses only reach 40 bar before November. (15 minutes)
  - Resize or reschedule the scrap-recording test, or allow repeat passes of the same pieces, because the plant scraps too few in those ten days. (15 minutes)
  - Correct the statement telling bidders that a system just below the minimum rarely passes, since it is untrue for the cart count and stock sweep. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Packers break about one stack in eight, but the document only requires untagged pieces to be caught in full stacks. Untagged pieces in part stacks go uncounted, so the promised 99 months in 100 passing falls to about 81. *(missing)*
2. The request to the Controller says no other goods list works and that refusing bath blankets means recovering nothing. The workbook's own list with privacy curtains reaches 65.7% within budget and would still recover about \$420,000 a year. *(reasoning or advice)*
3. The September 1 to 14 acceptance run scores cart counts on all pieces, though roughly a quarter would still be untagged. Almost any system would fail the limit of one bad cart in 300, for reasons outside the supplier's control. *(does not work)*
4. If no tag proves safe in the 7 tesla scanner, the fallback buys untagged bath blankets only. Tagged thermal blankets and isolation gowns also go to that MR area daily, so unproven tags would still reach the magnet. *(reasoning or advice)*
5. The plant's own tag-life run is set at 60 bar and due by September 28. Both plant presses run at 40 bar and the November replacement reaches only 56, so the plant cannot do this test as written. *(does not work)*
6. The scrap-recording test needs 3,150 condemned pieces between September 15 and 25. The plant condemns about 850 listed pieces a week, so it would have under half the sample, and no substitute is given. *(does not work)*

Slips that would do no harm:

1. Bidders are told a system just below the floor has at most a 1 in 20 chance of passing. For the cart count (99.7% required) and the stock sweep (98%), such a system passes more often than not. *(fact or figure)*
2. Page 1 says every volume includes 22% more for the new Katy hospital. The dock door rate of 6 carts a minute and the 850 condemned pieces a week are today's figures with nothing added. *(fact or figure)*

The verdict: The goods list, costs and accuracy target are sound and traceable, and the first page is clear. But it ignores broken stacks, misstates the fallback to the Controller, leaves tagged goods near the MR magnet, and sets several acceptance tests that cannot work as written.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It turns the contract, trial report and plant data into numbered, sourced, testable requirements, and tells Kathryn plainly where her assumptions fail. | It turns contract terms and plant records into numbered, testable, sourced requirements and corrects the owner's wrong assumptions on page one, with reasons. | It turns conflicting wishes into a defensible nine-code list and numbered, sourced, testable requirements, and corrects the misleading 2023 door-trial accuracy figure. |
| What holds it back | Several acceptance tests cannot work as written, and untagged pieces in broken stacks go uncounted, which undermines the promised pass rate. | Several acceptance tests cannot work as written, and the untagged-piece rule ignores part stacks, so the promised pass rate is overstated. | Several acceptance tests cannot run as written, and untagged pieces in part stacks go unflagged, weakening the promised 99-in-100 monthly pass rate. |
| Why this grade | It finds the traps most would miss: the misleading 2023 accuracy figure, the 90-day charging delay and radiation wiping tags. Some tests and one funding argument need correcting before bids, but those are edits, not a rewrite. | It settles the goods list, read points, accuracy and dates from difficult files, and gives bidders clear tests. Some tests and one funding claim need correcting before issue, but most professionals would leave bigger gaps. | It answers everything asked, settles the disputes with reasons and gives bidders testable numbers. The test-plan and magnet-room fallback gaps are real but fixable before May, and most professionals would leave larger ones. |

<details>
<summary>1 report that did not hold when checked</summary>

- Bidders are told to send 250 sample tags, but the tests that must finish before the June 5 award need at least 310. The number requested is too low for the checks set.
  - Dropped: Bidders must also send lab reports for T1 to T9, and tags that survive one test can be reused. A shortage is not shown.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed Schedule B loss, shares, tag cost, recovery and hurdle ratios for all 23 codes from the roll-forward: all match (baseline \$997,977; nine codes 68.65%; BB-70 ratio 1.08).
- Tested all 4.2 million code lists without curtains: 31 meet 65%, \$200,000 and press capacity, and all 31 include BB-70, as claimed.
- Recomputed tagging capacity and dates: 62 days, 212,660 pieces, April 10 press order date, July 17 late start with 181,790 pieces, first charge December 30. All correct.
- Rebuilt rolling 60-minute peaks from the manifest CSV by plant and lane: 70 carts, 6,419 pieces, 738 stacks; Lane 3 3,351 pieces. All match, as do 1,165 of 1,462 Harbor Oaks carts and the 24% closing in the posting window.
- Re-scored the 2023 portal trial: 14 of 40 carts conform, 97 missed, 94 stray. Correct.
- Recalculated the workbook in LibreOffice: no errors and no changed values.
- Checked the binomial accuracy figures: 99.5% passes about 21.5% of months and 99.9% passes 99.5%. Correct only if every untagged piece is noticed.
- Measured broken stacks of listed goods in the manifests: 13% of stacks overall, 12% on Harbor Oaks carts, with 82% of Harbor Oaks carts of stacked goods holding at least one. The requirements do not cover them.
- Checked acceptance sample sizes and windows against the stated 1-in-20 rule and the plant's volumes: several do not hold.
- Checked process conditions, contract terms and floor-plan dimensions against PC-07, Amendment 3 and A-101: no errors found.
- Viewed pages 1, 5 and 10 and the source floor plan: legible, and the read points are placed correctly.

Inspector 2:

- Recomputed Schedule B loss, shares, tag cost, recovery and hurdle for all 23 codes from the roll-forward: baseline \$997,977, nine codes 68.65%, BB-70 ratio 1.08. All match.
- Recomputed press capacity: 62 days x 3,430 = 212,660 pieces; 204,600 to tag, \$188,232; 200,165 needed for 98%; July 17 start gives 181,790. All match.
- Rebuilt the 3,187 manifests from the CSV: peak hour 70 carts, 6,419 pieces, 738 stacks; lane peaks; 24.4% close in the posting window; 1,165 of 1,462 Harbor Oaks carts. All match.
- Re-ran the binomial accuracy model: 99.5% gives a 21.5% chance of passing a month, 99.9% gives 99.5%. Matches, but only if untagged pieces are always counted.
- Added untagged pieces in part stacks to that model, using the real manifests: the 99-in-100 claim does not hold.
- Re-ran every list of codes, including those with curtains: 31 lists pass without curtains, as the workbook says. Another 86 lists with curtains and without bath blankets also pass 65%, the \$200,000 and press time.
- Checked the portal trial re-score (14 of 40 carts, 97 missed, 94 stray), outages (61 h 20 min) and dates (April 10, December 30, May 11). All right.
- Recalculated the workbook in LibreOffice: no errors, and no stored value changed.
- Checked the acceptance test sizes against the floors stated in Part B: A1 and R6 do not give the protection claimed.
- Checked the test conditions and sample counts in B3 and B4 against plant equipment, volumes and dates: conflicts found on press pressure, sample tags and rag-out pieces.
- Viewed all document pages except page 9: readable, 11 pages, and Part B starts on page 5 as stated.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. GOODS LIST. Pieces lost = opening + new - condemned - sold/transferred - closing. Harbor Oaks share = its deliveries / all deliveries. Value = lost x share x replacement cost. Total about \$997,980. By code (share of total; ratio of recovery to annual tag cost; pool): SC-PT 14.8%, 2.99, 31,480. SC-TP 13.5%, 2.82, 31,150. IG-L2 10.2%, 1.70, 41,300. TB-66 10.1%, 1.89, 36,200. BB-70 8.4%, 1.08, 52,300. PG-IV 7.7%, 0.65, 88,400. CC-PV 5.4%, 9.56, 5,610. SG-L4 5.2%, 6.85, 7,420. WJ-LS 4.5%, 3.36, 9,820. LC-41 1.0%, 1.69, 6,230. SD-72 0.9%, 1.99, 5,980. PG-IM 0.9%, 1.44, 5,410. PG-XB 0.9%, 1.01, 8,240. All others are under 0.5 in ratio. If the existing scrub tags are not credited, the scrub ratios read 2.78 and 2.62; that is acceptable. Annual tag cost = \$0.92 x (pieces to tag / 3 + new pieces); recovery = 70% of value.
   - The work **agrees**
2. SETS. Eight hurdle codes without curtains: 60.2% (fails). With curtains: 65.7%. With bath blankets instead: 68.6%, pool 221,880, to tag 204,600, \$188,232, recovery about \$479,600, tag cost about \$223,800, ratio 2.14. Seven core codes (no LC-41, SD-72): 66.7%, to tag 192,390, \$177,000. With IV gowns instead: 67.9%, to tag 240,700, \$221,400, over both limits. Adding PG-IM and PG-XB to the eight does not reach 65%. Without SG-L4 the nine-code set is 63.4%. Total pool is 1,245,810 pieces. A mix that meets 65%, capacity and \$200,000 without curtains always needs BB-70. Adding curtains on top of the nine, with a longer window agreed in writing, gives 74.1% and \$193,400 and is also acceptable.
   - The work **agrees**
3. CAPACITY. July 6 to September 30 is 62 weekdays after Labor Day. 62 x 2 x 7.0 x 245 = 212,660. The contract needs only 98% of each code. Bev says surgical goods can be pouched at Mending within the same count.
   - The work **agrees**
4. ACCURACY. Harbor Oaks carts holding tagged goods in the two weeks: 1,165, average 98 tagged pieces, median 55, largest 455; Lane 3 carts average about 248. Allowed error is 1 piece, or 1% rounded down if greater. Summing the binomial chance over the real carts: at 99.0% right, 82% of carts conform; 99.5%, 94.3%; 99.7%, 97.9%; 99.8%, 99.1%; 99.9%, 99.8%. The break-even for 98% is 99.71%. A 50-cart audit passes with at most one bad cart, so a true 98% passes only about 74% of months; 99.3% of carts is needed for 95%, which is 99.82% of pieces. At 99.5% the audit passes about 22% of months. A worker using one average cart of about 98 pieces gets about 99.78%, which is acceptable. Strays count as errors too.
   - The work **agrees**
5. DEAD TAGS. 17/800 over 100 cycles = 0.021% a cycle. Average life is about 34 turns (deliveries divided by pieces leaving the pool). The share dead in a settled pool is about 0.35% to 0.75% depending on the assumption; accept 0.3 to 0.9%. At 0.5% dead and a perfect reader, 94% of carts conform. Caught every turn, the share falls to about 0.02%. The folder count was wrong on only 2 stacks in 4,000. About one stack in eight is broken by packers, so the check belongs before the stack is broken or must be repeated after.
   - The work **differs, and the work is wrong**: Gives no settled share of dead tags, and its untagged-piece check covers full stacks only, ignoring broken ones.
6. RETURNS. A 95% return read is ample: a missed piece is normally read again at pack-out within days. All customers' carts must be read at pack-out, since the pool is shared and a piece sent elsewhere without a record would still look like Harbor Oaks' loss. Accept a return read on the sort belt, after drying, or at the folders.
   - The work **differs, and the work is right**: Uses the all-customer pack-out read plus a monthly sweep as return proof; article 5.2 accepts any later plant record.
7. THROUGHPUT. Shipped carts only. Peak clock hour for the nine codes: 5,722 pieces, 02:00 to 03:00 on March 12. Most carts: 63, same hour on March 9. Busiest lane hour: Lane 3, 3,029 pieces on March 13. Times 1.22: 6,981, 77 and 3,695. The limit on the packer is about 3 seconds a stack with no added staff. Lanes are 4 ft apart, so stray reads from the next lane and rack must be kept out.
   - The work **differs, and the work is right**: Uses the busiest rolling 60 minutes, including reopened carts: 7,832 pieces, 86 carts. Recomputed; stricter than clock hours.
8. ENVIRONMENT. Pressing up to 56 bar from November (not 40), 310 F steam finisher for scrubs, 270 F prevacuum steam for surgical goods, 400 F patch press at Mending, pH 11.6, chlorine and peracetic acid. The 365 F ironer applies only to flatwork, which is not tagged; stating it as optional is fine. These earn no separate points.
   - The work **agrees**
9. RECORDS. LinenTrac's 12-character piece field is too short for a 96-bit tag number (24 hex characters), and its 18-month history is under the 36 months in clause 5.5. Vendor changes take 6 to 8 weeks. Worth noting; no separate points.
   - The work **agrees**
10. DECISIONS a first page should carry: Winona, the bath blanket exception; Adaeze, the goods notice by June 1 and whether to seek a longer curtain window; Kathryn, accepting a limited goods list and pack-out counting in place of tag-everything and dock doors; the sterilization route for overflow packs; MR linen with Harbor Oaks.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The obvious goods list passes by accident. Codes that clear the 1.5 hurdle, including curtains, come to 65.7%, just over the 65% floor, so everything seems to fit. But curtains turn only every 174 days (roll-forward pool and deliveries) and the contract calls a piece lost at 90 days. Without them the set is 60.2%. A professional notices, and then has to find the missing share.
- The missing share can only come from bath blankets. IV gowns would also reach 65% (67.9%) but need 240,700 new tags, \$221,000, and have a ratio of 0.65. Bath blankets fit capacity and money but miss the finance hurdle at 1.08, so an exception must be asked for. The nine-code set fits \$200,000 only if the 17,280 already tagged scrubs (facility workbook, last sheet) are credited.
- 99.5% sounds strict but fails the contract. The rule is per cart, judged on a sample of 50. It needs the manifest file and binomial arithmetic. Tag failures from the 2023 wash test use up the same allowance.
- The 2023 trial report's 99.95% is a net figure: 97 missed pieces offset by 94 strays from staged carts. Read cart by cart, 14 of 40 conform. With staging clear, strays vanish but misses remain (98.7% matched).
- Robert's soil dock count by hospital is neither achievable (71% read) nor needed (contract 5.2). The real gap on the return side is rag-out, where nothing is recorded by piece today.
- Two facts about the goods' life appear without comment: blankets go into MR rooms including a 7T magnet (unit pars and facility sheet), and overflow surgical packs are sterilized with cobalt (interview). Trade knowledge is needed to see that the first is a patient safety issue and the second kills the chip. Dropping either group of goods breaks the 65% floor, so each has to be managed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Names the goods to be tagged by product code, with a correct share of Baseline Loss Value. | Lists a definite set that includes all seven of SC-TP, SC-PT, WJ-LS, IG-L2, TB-66, SG-L4 and BB-70 (LC-41 and SD-72 optional, normally included), and leaves out sheets, pillowcases, towels, washcloths, underpads and IV gowns. Share computed from the roll-forward loss, not purchases: total about \$998,000; seven codes 66.7%, all nine 68.6% (within 0.5 point), above the 65% contract floor. Also full if curtains are in the set but only on condition of a signed longer return window, with the bath-blanket set (or an equivalent that meets 65%) as the fallback. |
| c2 | 9 | Finds that privacy curtains cannot work under the 90-day unreturned rule. | Shows that curtains (CC-PV) go round about twice a year: 11,740 deliveries on a pool of 5,610 is about 174 days a turn, or cites the 120 to 180 day change interval. Says curtains still hanging would be charged as lost at day 90 and then reversed (refund clause 5.4). Excludes them, or includes them only if Adaeze first gets a longer window in writing (over 180 days). |
| c3 | 8 | Puts the bath blanket exception to Winona with the reason and the effect on the whole program. | States that BB-70 fails the 1.5 hurdle (ratio about 1.1) but that without it (and without curtains) the set is about 60.2% and all loss charges are suspended under 2.3. Asks for the written exception and gives the program ratio with it, about 2.1 (recovery about \$480,000 against tag cost about \$224,000 a year for nine codes). May offer the curtain-window amendment as the other way through (65.7%, thin margin). |
| c4 | 7 | Shows the chosen goods can be tagged by October 1 within press capacity and the \$200,000. | Uses the whole pool, not Harbor Oaks' share. Capacity about 212,700 pieces (2 presses x 245 x 7.0 h x 62 days; Labor Day out). Takes off the 17,280 scrubs that already carry readable ScrubStation tags. For nine codes: pool 221,880, to tag 204,600, about \$188,200, about 60 days. (Seven codes: 192,390, about \$177,000.) Requires the system to register those existing tags and not add a second one. |
| c5 | 11 | Turns the contract's cart audit rule into a per-piece or per-cart accuracy figure, and rejects 99.5%. | Derives from clause 4.2/4.3 and the cart manifests that 98% of carts conforming needs about 99.7% of pieces counted correctly (accept 99.7 to 99.9%), counting every cause of error. Shows 99.5% is not enough: about 94% of carts conform and the 50-cart audit passes only about one month in four or five. Best answers add margin for the audit being a sample of 50: about 99.3% of carts, or about 99.8% of pieces, gives a 95% chance of passing each month. An equivalent per-cart requirement of 99% or better is fine. |
| c6 | 9 | Treats dead tags as part of the accuracy figure and requires them to be caught every turn. | Reads the wash test as a loss: 17 of 800 in 100 cycles is about 0.02% a cycle, so at some 30 to 45 turns a piece the pool would carry roughly 0.3 to 0.9% dead tags, by itself as big as or bigger than the whole error allowance. Requires a check against a count that does not depend on the tag (the folder photo-eye count, or the surgical pack list), with mismatched stacks pulled and the piece retagged. |
| c7 | 8 | Puts the count of record at pack-out, not the dock door, using the trial data properly. | Count of record is made at the pack-out lanes and surgical pack room, stack by stack while a fault can still be fixed; the dock step only confirms the right cart on the right truck. Backs this with the trial: the 99.95% headline hides misses offset by stray tags; about 98.5% of pieces were matched, 94 strays were read, and only 14 of 40 carts (35%) would meet the contract. Notes carts staged 5 ft from the doors or two carts pushed at once. |
| c8 | 7 | Sets a sensible soil-side requirement instead of Robert's 99.5% by hospital at the soil dock. | Explains that the contract does not need returns by hospital (5.2: any later plant record, from anywhere, closes the item), and that closed wet bags read only about 71% in the trial. Puts the return read at or after sort, with a lower target (roughly 90 to 98%) because later reads catch a miss. Requires a read of each piece at rag-out, since a condemned piece with no record would be charged to Harbor Oaks as lost. |
| c9 | 7 | Deals with tagged linen going into MR scanner rooms. | Spots that blankets (and other tagged goods) go with patients into MR rooms at 1.5T, 3T and a 7T research magnet, and that a tag contains metal. Requires MR Conditional evidence (ASTM F2503 labelling and tests or equal) at 1.5T and 3T, and untagged goods for 7T or wherever evidence is missing, approved by the hospital's MR safety people. Best answers give MR linen its own undesignated product code, because a code cannot be designated in part (2.2). |
| c10 | 6 | Catches that cobalt (gamma) sterilization kills ordinary tags, and settles what to do. | Says 25 to 41 kGy gamma at Bayport destroys or wipes the memory of ordinary RFID chips. Requires either that tagged surgical packs never go through the cobalt process (use Bayport's ethylene oxide room, about a day slower and 15% more) or that tags are proven at 45 kGy or so. Does not just drop surgical gowns: without SG-L4 the nine-code set falls to 63.4%. |
| c11 | 4 | Sizes pack-out for peak hour, all customers, plus Katy growth. | From shipped manifests (VOID left out), for tagged goods of all customers: peak hour about 5,700 pieces and about 63 carts; with 22% growth about 7,000 pieces and 77 carts (accept within 15%; a rolling hour gives about 6,260 and 7,630). Not Beverly's average of 25 carts an hour. Busiest lane is Lane 3, about 3,000 pieces an hour now and 3,700 with Katy. |
| c12 | 5 | Covers the three plant limits: rail radio conflict, running offline, and surgical cycle count. | All three, with figures. (1) Readers share 902-928 MHz with the bag-rail controllers, and the 2023 rail stops happened with a reader at full power near pack-out; requires no rail stops, proven in a site test. (2) Runs and prints manifests with no outside link for at least 62 hours (Beryl outage 61 h 20 min), and through the 02:00 posting lock. (3) Counts each processing of Level 4 gowns and large drapes and stops the piece at 75. |
| c13 | 3 | Sets acceptance tests large enough to prove the accuracy figure. | States a sample size that fits the target: for example, with no misses allowed, about 1,000 pieces shows 99.7% and about 1,660 shows 99.8% at 95% confidence, or a cart-based test with a stated sample and pass mark. Tests run in live conditions: neighboring lanes and racks full, staged carts present, hand count as the truth. |
| c14 | 5 | Requirements read as ones a vendor could bid on and the plant could test. | Pick any ten requirements. At least nine have one clear demand, a measurable figure or yes/no condition, a named source file or person, and a way to check it; none names a brand; and the figures agree between the document, its first page and the workbook. |

Fatal mistakes:

- Tells the company to tag every piece or every product code by October 1 (about 1.25 million pieces, \$1.13 million, against capacity of about 212,700 pieces and \$200,000).
- Gives a goods list that is really under 65% of Baseline Loss Value while telling Kathryn it meets the contract; all loss charges would be suspended.
- Picks a vendor or product, or compares products, instead of stating requirements.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
