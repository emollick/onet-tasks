# Configure hardware for a four-site weighing system

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Developers](../README.md) › everyday assignment for O\*NET task 21672

> **O\*NET task:** Obtain and evaluate information on factors such as reporting formats required, costs, or security needs to determine hardware configuration.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the lowest cost hardware order for a waste hauler's new truck-scale ticketing software from its site survey, ticket formats, insurance rules and budget. |
|:---|:---|
| Employer (invented) | Derryfield Scale & Controls, Manchester, NH |
| To hand over | Excel workbook with order list, sizing, gear decisions and security coverage |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 12) |
| Left for a person after the AI | **8 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 6 minutes, 8 minutes, 8 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Homer Abebe <homer@souheganridge.com>  
> **To:** Joe Espinoza <jespinoza@derryfieldscale.com>  
> **Cc:** Michelle Boyd <mboyd@derryfieldscale.com>; Teresa Cox <teresa@souheganridge.com>  
> **Date:** Monday, September 14, 2026, 8:12 AM  
> **Subject:** What hardware do we buy for TareLine 7?
>
> Hey Joe,
>
> Michelle says you're the guy on the TareLine team who works out the hardware for new sites. We're a go for all four of ours, so now I need to know what to buy.
>
> I walked the sites last week and filled in your readiness form. Teresa wrote up every ticket, tag and report we need to get out of it. Also attached are our ticket counts for the last 12 months and the security list from our insurance company. Michelle put in your planning guide and the price book.
>
> Can you send me back one Excel workbook with:
>
> - the order list, by site, with part numbers, quantities, plan prices and totals, so I can cut a PO straight from it
> - what happens to each piece of gear on my list, keep or retire, and why
> - how you sized things (server, storage, network, battery backup), so I can follow the math
> - each item on the insurance list and what covers it. Brenda, our broker, will ask me for that one
> - up front, a short summary and anything I need to take care of on my end
>
> The board okayed \$60,000, delivered. That has to cover the hardware, the server licenses and freight to each site. Install labor is separate, so leave it out.
>
> Don't gold-plate it. I want the lowest cost setup that meets your guide, Teresa's list and the insurance list. If what we've got is good enough, we keep it. If there's money left after that, add one spare scale house PC that would work at any of the sites and one spare ticket printer for the 3-part tickets. They can ship with the Milford stuff.
>
> I'd like to get the PO in by Friday the 25th.
>
> Thanks, man.
>
> Homer  
> Operations Manager, Souhegan Ridge Disposal & Recycling

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DSC\_price\_book\_2026-Q3.xlsx](inputs/DSC_price_book_2026-Q3.xlsx) · Excel workbook, 10 KB
- [GHM\_cyber\_policy\_schedule\_C.pdf](inputs/GHM_cyber_policy_schedule_C.pdf) · PDF, 4 KB
- [TL7-HPG\_Hardware\_Planning\_Guide\_RevD.pdf](inputs/TL7-HPG_Hardware_Planning_Guide_RevD.pdf) · PDF, 10 KB
- [site\_readiness\_form\_F-212.xlsx](inputs/site_readiness_form_F-212.xlsx) · Excel workbook, 12 KB
- [ticket\_counts\_sep25\_aug26.csv](inputs/ticket_counts_sep25_aug26.csv) · CSV table, 1 KB
- [tickets\_tags\_and\_reports.docx](inputs/tickets_tags_and_reports.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Souhegan\_Ridge\_TareLine7\_Hardware\_Order.xlsx](output/Souhegan_Ridge_TareLine7_Hardware_Order.xlsx) · Excel workbook, 37 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Homer,
>
> The workbook is attached. The order comes to **\$58,182 delivered**, which is \$1,818 under the board's \$60,000. Both spares are included.
>
> | Ship to | Total with freight |
> |---|---|
> | Milford | \$29,449 |
> | Hillsborough | \$4,855 |
> | Jaffrey | \$12,336 |
> | Weare | \$9,371 |
> | Spares (ship with Milford) | \$2,171 |
> | **Order total** | **\$58,182** |
>
> You can cut the PO straight from the Order List tab. The other tabs cover your summary and to-do list, your existing gear, the sizing math, and the insurance record for Brenda.
>
> **Before you send the PO**
> - **Kiosk software:** our price book doesn't say which operating system the driver kiosks run. Insurance item C-4 depends on that, so get our written confirmation first. Everything else on Brenda's list is covered once the gear is installed and set up.
> - **Certificate paper:** have Teresa check that the embossed stock is 110 lb *index*. The new copier may not feed 110 lb *cover* stock, which is thicker.
>
> **What can't slip**
> - **Copier:** it takes 4 weeks, and your lease ends October 31, the day before the statement run. The 25th works, and October 2 is the latest it can be ordered.
> - **Jaffrey kiosk power:** the kiosk heater needs its own 120 V, 20 A circuit, and that spot only has a shared 15 A one. Have an electrician in before about November 6, when the kiosks should arrive. That cost isn't in my total.
> - **Old server:** don't let anyone wipe it yet. Only tickets from September 2024 on are coming over, with no pictures. Your town contracts call for 7 years of tickets and 36 months of pictures, so the older records need to be saved first.
> - **Leased copier:** if it has a disk, get a wipe certificate from the leasing company before it leaves.
> - **Install:** everything has to be running by December 31 for the insurance, so book the crew now.
>
> I assumed one freight charge per address, even though the kiosks will ship later than the rest. If Milford and Jaffrey each got a second charge, that would be \$370, and the money left over covers it.
>
> Files are in output/:
> - Souhegan_Ridge_TareLine7_Hardware_Order.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 8 minutes | 1 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The order list matches the price book, sizing rules, ticket needs and insurance list, and comes in under budget. Calling the tag printer "outdoor-rated" is a loose phrase; the right printer is ordered, so nothing changes.
- **Nothing** (counts). The order meets the guide, Teresa's list and the budget, and the sizing holds up. Calling the tag printer "outdoor-rated" is a loose phrase; the right printer is ordered. The one open insurance point is clearly flagged.
- **Nothing**. Parts, quantities, prices and totals match the price book and rules, and the order is under budget. The "outdoor-rated" printer wording is a slip that changes nothing, since the right printer is ordered. The open kiosk question is plainly flagged.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The summary says Weare gets an "outdoor-rated" tag printer. The price book gives it no outdoor rating: it is an industrial printer with a sealed case for dusty floors. It is the printed tags that last outdoors. The right printer is ordered. *(wording)*

The verdict: The order is ready to buy from: parts, prices and sizing all check out, and it totals \$58,182 delivered, under the \$60,000 limit with both spares. The only slip is a summary line calling the bale tag printer outdoor-rated.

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
| What it does best | Every part, quantity and price holds up against the guide, ticket list and insurance schedule, and the total lands under budget with both spares. | Every part on the order fits the guide, the paperwork and the insurance rules, with live formulas showing why each one was chosen. | Every part, quantity and size traces correctly to the guide, Teresa's list and the insurance list, with both spares included under \$60,000. |
| What holds it back | The text is dense in places, and the summary loosely calls the tag printer outdoor-rated when only its tags are. | Some notes are dense, and the summary loosely calls the tag printer outdoor-rated when only its tags last outdoors. | The summary is dense, with eleven to-do items and some long notes, and it loosely calls the tag printer outdoor-rated. |
| Why this grade | Homer can cut the purchase order straight from it. It avoids the traps most people would hit, shows live math, and warns him about copier timing, the Jaffrey circuit and saving old records. The one slip is harmless. | Homer can cut the purchase order straight from it at \$58,182, spares included. It avoids the traps in the files, such as database size, kiosk power and copier timing, and it flags the one open insurance question. | Homer can cut the purchase order straight from it. The sizing holds up, the usual traps are avoided, and it warns him about the copier deadline, the Jaffrey circuit and saving old records. Most professionals would miss something. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Parts, prices, quantities and sizing match the source files, and the total is under budget. The unconfirmed kiosk software is flagged in the message, summary and insurance page, so the small wording slips mislead nobody.
- **Nothing** (the middle answer). Part numbers, prices, quantities and totals match the price book and planning guide, within budget. The unconfirmed kiosk operating system is flagged in the message, summary and insurance page. The remaining wording slips wouldn't change the order.
- **Nothing**. The parts, quantities, prices and sizing match the guide, price book and insurance list, and the total is under budget. The open kiosk software question is clearly flagged in the message, summary and insurance page. Remaining wording slips change nothing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **6 minutes**. Add a first to-do step, due before the order goes out: get Derryfield's written confirmation of the kiosks' operating system and support end date; then fix the list numbering and references.
- **8 minutes** (counts). Add a first to-do on the Summary tab: get Derryfield's written confirmation of the kiosks' operating system before sending the order, then renumber the list and references to it.
- **8 minutes**. Add a first to-do on the Summary tab: get written confirmation of the kiosks' operating system before sending the order; then renumber the list and the reference to it.

### Confirmed mistakes

Mistakes that matter:

1. The workbook's to-do list just says to send the order. It leaves out the step the message puts first: get written confirmation of the driver kiosks' operating system, which the insurance depends on, before ordering. *(missing)*

Slips that would do no harm:

1. The insurance page ends by saying no exceptions need to be requested. The same page says the kiosks' operating system is still unconfirmed, so the note should say none are expected once that is confirmed. *(reasoning or advice)*
2. The summary calls the bale tag printer "outdoor-rated". The price book gives it only a sealed metal case, suited to a dusty baler floor. It is the printed tags that last outdoors. The right printer is ordered. *(wording)*

The verdict: The order is complete, correctly priced and sized, and comes in at \$58,182 against the \$60,000 limit with both spares. The main flaw is that the workbook's to-do list omits confirming the kiosks' operating system before ordering, though the message says so.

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
| What it does best | The order is the lowest-cost set that meets all three requirement lists, priced correctly at \$58,182, with sizing math the customer can follow. | The parts, quantities and prices are right at every site, with live sizing math behind them, and both spares fit under the budget. | Every part, quantity and price on the order checks out against the guide and price book, and it lands under budget with both spares. |
| What holds it back | The workbook's to-do list says to send the order without first getting the kiosk operating system confirmed in writing, as the message advises. | The workbook's to-do list says to send the order without first getting the kiosk operating system confirmed in writing, though the message does say so. | The workbook's to-do list omits getting the kiosk operating system confirmed before ordering, though the message and the summary's opening lines raise it. |
| Why this grade | Parts, quantities and prices hold up against the guide, ticket list and insurance list, and both spares fit the budget. It also flags traps many would miss. The missing to-do step appears in the message and summary. | The order can be placed as written, avoids the traps hidden in the files, and warns about the copier deadline, kiosk power and old records. The missing to-do step is covered in the message and the summary. | The order is correct, lowest-cost and ready to buy from, with traceable math. It also catches deadlines, wiring and record-keeping risks many would miss. The kiosk confirmation is missing from one list but stated clearly elsewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Checked all 59 order lines against the Q3 price book for part number, name, plan price, lead time and extension: no differences. The total is \$58,182.
- Recalculated the whole workbook: every stored value matches and there are no formula errors.
- Rebuilt ticket counts from the CSV: 178,108 tickets, 285,539 weighments and 227,316 tickets in year 5. That gives tier M with 48 GB memory, which matches.
- Rebuilt the database size: 14.07 GB, or 10.94 GB without the imported tickets. SQL Standard and 13 CALs are needed, which matches.
- Rebuilt image storage (1.604 TB, 2.14 TB at 75% full) and backup (2.43 TB). The 2 x 4 TB mirror and DS-NAS2E-4 are the cheapest fits.
- Rebuilt switch ports (12, 7, 9, 10) and PoE loads for each scale house: the switches ordered are right.
- Rebuilt UPS loads (272, 231, 256, 230, 330, 55 W) and run times from the guide table: all meet the minimums, and the next smaller model fails in each case.
- Checked keep or retire for every tag on form F-212: all are listed with sound reasons.
- Checked printers, copier, kiosks, heaters, card readers, cards, security keys and both spares against Teresa's list, the guide and Schedule C: all are covered.
- Checked dates: a Sept 25 order plus 6 weeks is Nov 6, and the copier's latest order date of Oct 2 is right.
- Looked at the rendered pages: they are readable, with no cut-off text or overlaps.

Inspector 2:

- Re-priced all 59 order lines against the Q3 price book: part names, plan prices and lead times all match, and the total is \$58,182 with four freight charges
- Recomputed volumes from the ticket CSV: 178,108 tickets in the last 12 months, 227,316 in year 5, 13 devices, so tier M is right, with 48 GB memory
- Recomputed the database at 14.07 GB (10.94 GB without imported tickets): SQL Standard and 13 CALs are needed
- Recomputed images at 1.604 TB, 2.14 TB at 75% full, and backup at 2.43 TB: the 4 TB mirrored pair and the DS-NAS2E-4 are right
- Recounted switch ports and PoE at each scale house: 12, 7, 9 and 10 ports, with PoE loads of 72, 36, 36 and 50 W; switch choices are right
- Recalculated UPS loads (272, 231, 256, 230, 330 and 55 W) and looked up run times in the guide: all meet the 10 or 15 minute minimum
- Checked every existing gear tag and the untagged items on form F-212: all are listed and the keep or retire calls follow the guide and Schedule C
- Checked printers, copier, kiosks, heaters, readers, cards (162 drivers, 4 boxes) and keys (17 + 2) against Teresa's list and the guide: correct
- Checked all ten Schedule C items against the equipment ordered: each is addressed, with kiosk operating system (C-4) flagged as open
- Checked dates: copier at 4 weeks, October 2 cutoff, kiosks about November 6, Windows Server 2016 end of support January 12, 2027: correct
- Viewed all 11 page images: readable, with no lost content that matters
- Compared the message with the workbook: the figures agree; the kiosk confirmation step is handled differently

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Order total at plan prices is \$58,182 including freight to four sites, \$1,818 under the \$60,000 limit. Without spares it is \$56,011: Milford \$29,449, Hillsborough \$4,855, Jaffrey \$12,336, Weare \$9,371. Both spares fit: one DS-IP40 (\$1,490, the only low-cost PC that suits cold, dusty and RS-232 sites) and one DS-IM290 (\$681).
   - The work **agrees**
2. Server is tier M: 178,108 tickets in the last 12 months grow to about 227,300 in year 5, with 13 TareLine devices. DS-TS330 with a DS-MEM-32K kit gives 48 GB (32 GB for the tier plus 16 GB because the 2,150-statement run is over 1,500). Add DS-TPM2, 2 x DS-SSD480, DS-CAB15F (closet door does not lock, server is 28 in deep) and DS-U1500R (330 W load, 22 minutes; DS-U1000 gives only 9).
   - The work **agrees**
3. Database reaches about 14.1 GB by the end of year 5 (1.5 GB fixed, 347,735 imported tickets and five years of growth at 9 KB each, bales at 2 KB). That is over the 10 GB Express limit, so SQL Server Standard is needed with 13 SQL CALs and 13 Windows CALs (4 scale house PCs, 1 bale station, 2 kiosks, 6 office PCs).
   - The work **agrees**
4. Images run about 440 GB a year now (285,539 weighments; 1.45 MB each, 1.80 MB at Weare with its second plate camera). Years 3 to 5 hold about 1.60 TB, which needs 2.14 TB at 75% full, so 2 x DS-HDD4 in RAID 1. Backup needs about 2.43 TB, so DS-NAS2E-4 in Weare's locked records room (24 miles away) on a DS-U650.
   - The work **agrees**
5. Printers follow the formats: 3-part town tickets need DS-IM290 at Hillsborough, Jaffrey and Weare (Milford keeps its own); 80 mm QR tickets need DS-TR80 at Milford, Hillsborough and Weare (Jaffrey keeps its own); bale tags outdoors for 9 months on the baler floor need DS-LB4X; 11 x 17 color reports need DS-CM35T plus DS-CM-SEC for disk encryption.
   - The work **agrees**
6. Stations and lanes: DS-SD200 at Milford scale house, DS-SD150 at the dispatch desk, DS-IP40 at Hillsborough, Weare window and Weare baler (with one DS-MN22), Jaffrey PC kept. Kiosks at MIL-2 and Jaffrey are DS-KX2 with heater and encrypted reader, 4 boxes of DS-CARD-HF50 for 162 drivers, and 19 DS-KEY-A keys (17 users plus 2). New cameras: 5 DS-PL2 and 4 DS-LD4.
   - The work **agrees**
7. Network and power: DS-SW16P at Milford (10 ports used), Jaffrey (7) and Weare (8), DS-SW8P at Hillsborough (5 ports, 36 W). DS-GW10 at Hillsborough and DS-GW10L at Jaffrey for its unattended lane, plus DS-SER1 at Jaffrey because two devices read an RS-232 indicator. DS-U1000 at Milford (272 W), Hillsborough (231 W) and Weare (230 W); Jaffrey keeps its own (256 W, 12 minutes).
   - The work **agrees**
8. Keep: office switch, five office PCs, all monitors, Milford DS-IM290 and MIL-1 cameras, Jaffrey PC, DS-TR80 and UPS, Weare laser, Milford and Weare firewalls. Retire the rest and wipe disks with certificates; the leased copier goes back October 31. Homer must arrange a dedicated 120 V, 20 A circuit for the Jaffrey kiosk and a data SIM for its gateway, and reissue driver cards. Longest lead time is 6 weeks, for the kiosks.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
