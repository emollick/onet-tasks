# Trace every dry dock spare before docking

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Customs Brokers](../README.md) › demanding assignment for O\*NET task 15937

> **O\*NET task:** Monitor or trace the location of goods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Establish where each of 197 ship spares physically is, which dry dock jobs will have their parts on time, and what must happen next. |
|:---|:---|
| Employer (invented) | Sabal Point Ship Spares Logistics, Miami, FL |
| To hand over | Excel workbook and two-page Word letter |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **45 minutes**, so 94.6% of a person's time is saved (three judges: 36 minutes, 45 minutes, 48 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Danielle Moretti, Drydock Project Manager, Windward Passage Ship Management  
> **To:** tracing@sabalpointlogistics.com  
> **Date:** Thursday, February 12, 2026, 1:20 PM  
> **Subject:** SOLANA TIDE: where is everything?
>
> Team,
>
> Solana Tide goes into dock in Freeport on Monday the 23rd. I have the yard and the owners on a call tomorrow at 9:00 and I need to tell them where the spares are. I keep getting "shipped" and "in transit" and that is no use to me. I want places.
>
> Two things by 8:00 tomorrow:
>
> 1. An Excel workbook with one line for every piece on my rev 6 list. Where it physically was at 06:00 today, who is holding it, when it was last actually seen or handled and what tells you that. Then the earliest realistic date it can be in the yard store, against the date the job needs it. Add a roll-up by job so I can see which ones will be complete on time and what is holding up the rest.
>
> 2. A cover letter to me in Word, two pages at most. Lead with the jobs that are in trouble. Then anything you cannot put your hands on, with where you believe it is and how sure you are. Then what has to happen, by what day and hour, and which of it needs a decision from me.
>
> If there is a deadline running on any of my goods, with customs or against a carrier, I want it in the letter with the date. I do not want to hear about it afterward.
>
> If something I told you earlier no longer makes sense, say so.
>
> I will be forwarding both documents to the yard and the owners as they are, so make them fit to send. Your 06:00 pulls, receipts and the message log are in the job folder. Work from those. I am traveling tonight and will not be answering questions.
>
> Danielle Moretti  
> Windward Passage Ship Management  
> Fort Lauderdale

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LittleRiver\_sailing\_notice\_11FEB.pdf](inputs/LittleRiver_sailing_notice_11FEB.pdf) · PDF, 4 KB
- [SOLANA\_TIDE\_drydock\_spares\_rev6.xlsx](inputs/SOLANA_TIDE_drydock_spares_rev6.xlsx) · Excel workbook, 19 KB
- [ace\_status\_extract\_12FEB.csv](inputs/ace_status_extract_12FEB.csv) · CSV table, 3 KB
- [airline\_fsu\_messages.txt](inputs/airline_fsu_messages.txt) · text, 9 KB
- [delivery\_receipts\_JAN-FEB.pdf](inputs/delivery_receipts_JAN-FEB.pdf) · PDF, 783 KB
- [dock\_log\_and\_load\_manifests.xlsx](inputs/dock_log_and_load_manifests.xlsx) · Excel workbook, 13 KB
- [domestic\_tracking\_12FEB.xlsx](inputs/domestic_tracking_12FEB.xlsx) · Excel workbook, 13 KB
- [floor\_count\_11FEB.pdf](inputs/floor_count_11FEB.pdf) · PDF, 304 KB
- [freeport\_yard\_tally\_V0207\_V0210.pdf](inputs/freeport_yard_tally_V0207_V0210.pdf) · PDF, 298 KB
- [job\_ST\_message\_log.txt](inputs/job_ST_message_log.txt) · text, 4 KB
- [ocean\_container\_events.csv](inputs/ocean_container_events.csv) · CSV table, 4 KB
- [wms\_scan\_history\_ST.csv](inputs/wms_scan_history_ST.csv) · CSV table, 96 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Solana\_Tide\_cover\_letter\_12FEB2026.docx](output/Solana_Tide_cover_letter_12FEB2026.docx) · Word document, 41 KB
- [Solana\_Tide\_spares\_positions\_12FEB2026.xlsx](output/Solana_Tide_spares_positions_12FEB2026.xlsx) · Excel workbook, 50 KB

Solana\_Tide\_cover\_letter\_12FEB2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Solana_Tide_cover_letter_12FEB2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Solana_Tide_cover_letter_12FEB2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Danielle,
>
> The workbook and the two-page cover letter are ready. The workbook has one line for each of the 197 pieces on rev 6, plus the roll-up by job. Positions are as of 06:00 Thursday, Miami time.
>
> **For your 9:00 call:** no job is complete in the yard yet.
> - **In trouble:** W01, W02, W04, W05, W07 and W08.
> - **At risk:** W06, W10 and W11.
> - **On time if Friday's loads go as planned:** W03, W09 and W12.
>
> **Three things to know first**
> - **The starboard stern seal is in Miami, not Freeport.** The crate in the yard with its label is the wrong-model gearbox you told us to hold. The sizes and weights show this; nobody has opened either crate.
> - **Two thruster gear crates were last recorded in Bogota on 7 February.** No onward flight is on record. Plan on W02 being late until there is one.
> - **The Hamburg container, with the W04 and W08 goods, is already in Freeport.** It is due to load for Miami at 19:00 Friday.
>
> **Decisions I need from you on Friday**
> 1. By 10:00: do we stop that container in Freeport? I recommend yes. Otherwise W04 is three days late.
> 2. By 10:00: can the three fin seal crates in Miami go Saturday without the fourth? I recommend yes. Their customs deadline is Saturday 14 February, so "complete or not at all" no longer works.
> 3. By noon: do we open and survey the damaged turbocharger crate in Miami, and who is your surveyor? I recommend yes.
> 4. By noon: will you pay for air freight on the lifeboat engine spares? I recommend yes.
>
> **Before you forward them**
> - The letter says plainly that the crossed labels, the fin seal crate sent on the wrong truck and the clean receipt signed for the damaged crate happened on our side.
> - Some dates are my estimates: 18 February for the container, 23 February for the Bogota crates and the turbocharger, and 26 February for the chiller crates held by customs. None is confirmed.
> - I worked out the customs and claim deadlines from the rules as I know them, without checking the current text. Our customs desk should confirm them Friday morning.
> - The actions in the letter are still to be done. Nothing in the job folder shows any of them has started.
>
> Files are in output/:
> - Solana_Tide_spares_positions_12FEB2026.xlsx
> - Solana_Tide_cover_letter_12FEB2026.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **36 minutes**. The tracing, dates and decisions are sound and clearly set out. But the client forwards it unchanged, and it exposes another customer's details, omits deadlines she asked for, and has incomplete loading lists.
  - Say in the letter that the duty-refund notice date has already passed for imported air goods on the 14 and 18 February barges, so a customs waiver is needed. (10 minutes)
  - Take the other customer's cruise ship name and truck weights out of both documents, and describe it only as another vessel calling at Freeport on 19 February. (12 minutes)
  - Add to the letter the 10 November 2026 deadline for claiming against the truck line for the missing skid of lifeboat wire. (3 minutes)
  - Complete the letter's Friday and Tuesday loading lists with the missing pump spares, piston rings and gaskets, refrigeration valves and one chiller crate. (6 minutes)
  - Correct the workbook's list of changes to show that orders 4424, 4425, 4426 and 4430 are already in the Freeport yard, not Miami. (5 minutes)
- **45 minutes** (counts). The locations, dates and decisions are sound and well evidenced. But it goes straight to outsiders, and it names another customer, omits or misses deadlines she asked for, and contradicts itself on a few pieces.
  - Take the other customer's cruise ship name and its truck weights out of the letter and workbook, using neutral wording; give the yard the name separately. (15 minutes)
  - Add to the letter the 10 November 2026 deadline for claiming against the truck line over the missing skid of lifeboat wire. (5 minutes)
  - Say in the letter that the duty-refund notice date has already passed for air freight on the 14 and 18 February barges, so a customs waiver is needed. (12 minutes)
  - Complete the letter's Friday and Tuesday loading lists: add pump spares, piston rings and gaskets, refrigeration valves and the third chiller crate. (6 minutes)
  - Correct the workbook's list of changes: orders 4424, 4425, 4426 and 4430 are already in the Freeport yard, not in Miami. (7 minutes)
- **48 minutes**. The piece locations, job dates and decisions are sound and well evidenced. But both documents go straight to outsiders, and they expose another customer, omit a requested claim deadline and understate a duty-refund problem.
  - Correct the letter's duty-refund paragraph: notice dates for the 14 and 18 February barges have already passed, so a customs waiver is needed for any duty-paid air freight aboard. (12 minutes)
  - Add to the letter the 10 November 2026 deadline for claiming against the truck line over the missing skid of lifeboat wire. (5 minutes)
  - Remove the other customer's cruise ship name and truck weights from both documents, describing it only as another vessel calling at Freeport on 19 February. (15 minutes)
  - Add orders 4424, 4425, 4426 and 4430 to the workbook's list of changes, since they are in the Freeport yard, not Miami. (8 minutes)
  - Complete the letter's Friday and Tuesday loading lists with the missing pump spares, piston rings and gaskets, refrigeration valves and one chiller crate, keeping to two pages. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The letter gives the duty-refund notice date only for the 21 February barge. For imported air freight going on the 14 and 18 February barges that date had already passed. It should have said so and that a waiver is needed. *(missing)*
2. Both documents, which the client will forward to the yard and owners, name another customer's cruise ship. The workbook also gives that customer's truck weights. 'Another vessel calling at Freeport on 19 February' would have been enough. *(reasoning or advice)*
3. The workbook's list of changes says any order not listed is where the client's list puts it. Four orders (4424, 4425, 4426, 4430; 18 pieces) are shown there as in Miami but are already in the Freeport yard store. *(fact or figure)*

Slips that would do no harm:

1. The letter's loading lists for Friday and Tuesday leave out pieces the workbook puts on those barges: pump spares needed by 20 February, piston rings and gaskets, refrigeration valves and one chiller crate. *(missing)*
2. The deadline to claim against the truck line for the missing skid of lifeboat wire (10 November 2026) is only in the workbook. The client asked for every carrier deadline to be in the letter with its date. *(missing)*
3. The workbook says only two things stood out when weights and sizes were checked against packing lists. The laundry press was also 48 lb heavier and nearly 6 inches taller, probably because it was measured on a pallet. *(fact or figure)*

The verdict: The tracing is excellent: all 197 pieces are placed correctly, with sound dates and clear decisions. However, the letter does not say some duty-refund notice dates have already passed, and both documents name another customer's ship although they will be forwarded.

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
| What it does best | It finds the swapped stern seal, the stray fin crate, the Bogota crates and the container already in Freeport, and shows the evidence for each. | It finds where the misrouted and mislabelled crates really are, with evidence for each, and turns that into timed decisions the client can act on. | It traces every piece to a real place, including the crossed seal and gearbox crates and the container already sitting in Freeport, with evidence for each. |
| What holds it back | The duty-refund warning omits that notice had already passed for the earlier barges, and another customer's ship is named in documents going to outsiders. | The deadline section misses the already-passed duty-refund notice for the earlier barges and the truck claim date, and another customer's ship is named. | It names another customer's ship in documents meant for forwarding, and leaves out of the letter that some duty-refund notice dates have already passed. |
| Why this grade | It places all 197 pieces, untangles several misleading records, and gives timed decisions with clear recommendations in two pages. Most experienced people would miss at least one of those findings. The refund and confidentiality lapses are real but fixable. | It traces all 197 pieces, catches swapped labels, a stranded airfreight pair and a container about to sail the wrong way, and gives clear decisions by hour. The missed deadlines and named ship are real but fixable. | It solves the hard tracing puzzles most people would partly miss, and gives clear decisions with hours and dates in two pages. The confidentiality lapse, duty-refund gap and incomplete change list are real but do not mislead her call. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Matched all 197 Pieces lines to rev 6: PO, job, piece no., vendor mark, kg, need date and rev 6 status. No differences.
- Checked all 46 yard shelves, dates and labels against the two yard tally scans. All correct, including the crate on shelf S2-12.
- Checked Miami bins and counts against the 11 Feb floor count. 95 pieces, correct.
- Re-derived the 4417/4422 label swap from dock and yard sizes and weights. Correct.
- Re-derived the V.0210 count of 29 against 28, and the 512 lb overweight on the Ocean Larkspur truck (9,580 less 9,068, same as crate 4431-3). Correct.
- Checked airline, customs, ocean and truck line events for 4438, 4439, 4440, 4441, 4442, 4423, 4445 and both containers. Positions and times correct, including time zone conversions.
- Checked barge and hazardous cutoffs with the 16 Feb holiday. V.0218 hazardous cutoff is noon Fri 13 Feb. Correct.
- Checked 19 CFR 18.7, 141.57 and 190.35 against eCFR text. The 14, 16 and 21 Feb dates and the 5-working-day drawback notice rule are right.
- Checked the 14-day air damage claim date (16 Feb) and the nine-month truck claim date (10 Nov 2026). Correct.
- Traced the roll-up formulas (counts, latest dates, 'No date' logic, voyage counts 26/88/13/2). All calculate correctly.
- Compared every single-piece dock weight and size with the packing list. Found the 4417/4422 swap and the 4410 weight, plus one unreported mismatch on 4418.
- Compared the letter's action table with the workbook's barge plan. Some pieces are left out of the letter.
- Read the letter page images and a sample of the workbook page images. The letter fits two pages; no overlaps or cut-off text seen.

Inspector 2:

- Matched all 197 piece lines to rev 6 and the packing detail (job, PO, description, kg, case mark, need date, rev 6 status): no differences.
- Matched 46 yard shelf locations to the two yard tallies: all correct. This includes the gearbox under the seal's label on S2-12.
- Recounted the floor count sheets: 95 pieces in the Miami warehouse. The 46 / 95 / 56 split is right.
- Checked the roll-up formulas and cached values: counts, latest dates, days in hand and 'No date' logic all agree with the Pieces sheet.
- Confirmed the 4417/4422 label swap from dock scans (58.5x44x37 in, 851 lb under the 4422 label) and from the yard tally (122x101x98 cm, 353 kg under the 4417-2 label).
- Confirmed 4431 crate 3 on the Larkspur truck: moved to the door 4 lane at 16:52 local, truck net 9,580 lb against 9,068 lb on the manifest, 512 lb over.
- Confirmed the V.0210 count: 29 on the dock because a skid was split, 28 in the yard because the anode pallet was left as R-122.
- Recalculated barge, hazardous, in-bond (14 and 21 Feb), airline claim (16 and 23 Feb) and split shipment (16 Feb) dates with the 16 Feb holiday: correct as stated.
- Counted back five working days for drawback notice on each planned barge: the date is already past for the 14 and 18 Feb sailings.
- Compared every dock-scan weight and size with the packing list: 4417/4422 and 4410 differ as reported. 4418 also differs and is not mentioned.
- Compared the 'Changes to rev 6' sheet with actual positions: four POs that moved from Miami to the yard are missing.
- Compared the letter's barge load lists with the workbook's barge column: some planned pieces are left out.
- Looked at both letter pages and five of the 13 workbook page images: the letter is two pages and readable, with no overlaps on the pages viewed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PIECES: 197 pieces on 47 POs. Physical totals at 06:00 Thu 12 Feb: Sabal Point warehouse 95 (including the real 4417-2); Freeport yard store 46 (including the real 4422-1); Freeport Container Port 20; Palmetto Medley terminal 12; Kestrel Pioneer at sea 6; landed at MIA but not checked in 3 (4442); airline shed MIA 2 (4440); Bogota 2; exam station 2; on the road from Jacksonville 2; vendor Seattle 2; in the air 1; Atlanta 1; barge terminal 1; other ship 1 (probable); chief engineer 1.
   - The work **agrees**
2. BY PO: 4401 pc 1-2: Freeport yard store; 4402 pc 1-4: Freeport yard store; 4403 pc 1: Freeport yard store; 4404 pc 1-6: Freeport Container Port, Grand Bahama (BSFPO), container NRSU4172068; 4405 pc 1-8: Sabal Point warehouse bin H-01; 4406 pc 1-2: Sabal Point warehouse bin H-02; 4407 pc 1-3: Freeport yard store; 4408 pc 1-6: Freeport yard store; 4409 pc 1-4, 6: Freeport yard store; 4409 pc 5: Little River Barge Line, Miami River Terminal, lot R-122; 4410 pc 1-3: Sabal Point warehouse bin D-10; 4411 pc 1-2: Freeport yard store; 4412 pc 1-4: Freeport Container Port, Grand Bahama (BSFPO), container NRSU4172068; 4413 pc 1-10: Sabal Point warehouse bin F-10; 4413 pc 11-12: Sabal Point warehouse bin F-11; 4414 pc 1-14: Sabal Point warehouse bin C-06; 4415 pc 1-2: Sabal Point warehouse bin D-09; 4416 pc 1-9: Sabal Point warehouse bin C-04; 4417 pc 1: Freeport yard store; 4417 pc 2: Sabal Point bin D-14, under label ST-4422-1 HOLD; 4418 pc 1: Sabal Point warehouse bin D-11; 4419 pc 1-3: Freeport Container Port, Grand Bahama (BSFPO), container NRSU4172068; 4420 pc 1-2: Freeport Container Port, Grand Bahama (BSFPO), container NRSU4172068; 4421 pc 1-14: Sabal Point warehouse bin F-14; 4421 pc 15-16: Sabal Point warehouse bin F-15; 4422 pc 1: Freeport yard store, shelf S2-12, under label ST-4417-2; 4423 pc 1-2: Sabal Point warehouse bin F-08; 4423 pc 3: Palmetto Freight Lines, Atlanta terminal, overage ATL-0391; 4424 pc 1-3: Freeport yard store; 4425 pc 1-5: Freeport yard store; 4426 pc 1-3: Freeport yard store; 4427 pc 1-6: Sabal Point warehouse bin C-12; 4428 pc 1-2: Sabal Point warehouse bin G-04; 4430 pc 1-7: Freeport yard store; 4431 pc 1-2, 4: Sabal Point warehouse bin G-04; 4431 pc 3: PROBABLE: aboard the other customer's ship, stores deck, at sea off Belize, next at Freeport 19 Feb; 4432 pc 1-3: Sabal Point warehouse bin C-03; 4433 pc 1-5: Freeport Container Port, Grand Bahama (BSFPO), container NRSU4172068; 4434 pc 1-4: Aboard Kestrel Pioneer at sea, Manzanillo Panama to Port Everglades, container NRSU5309181; 4435 pc 1-2: Aboard Kestrel Pioneer at sea, Manzanillo Panama to Port Everglades, container NRSU5309181; 4436 pc 1-4: Palmetto Freight Lines terminal, Medley FL; 4437 pc 1-4: Sabal Point warehouse bin C-08; 4437 pc 5: Sabal Point warehouse bin C-07; 4438 pc 1-3: Sabal Point warehouse bin D-03; 4438 pc 4-5: Airline shed, Bogota (BOG), since 07 Feb 01:40; 4439 pc 1: In the air, Frankfurt to Miami, left 04:15 Eastern on 12 Feb; 4440 pc 1-2: Gulf Atlantic Air Cargo Handling shed, MIA; documents collected, freight not; 4441 pc 1-2: Doral Centralized Exam Station (FIRMS M552), CBP hold, exam not scheduled; 4441 pc 3: Sabal Point warehouse bin D-12; 4442 pc 1-3: MIA, aircraft arrived 04:12 on 12 Feb, not yet checked into the airline shed; 4443 pc 1-2: Sabal Point warehouse bin C-02; 4444 pc 1: With Chief Engineer Hiroshi Diaz / aboard Solana Tide, signed out 29 Jan 15:35; 4445 pc 1-2: Vendor's premises, Seattle; label created only, never tendered; 4446 pc 1-3: Freeport yard store; 4447 pc 1-2: On a Palmetto trailer between Jacksonville and Medley, left 02:15 on 12 Feb; 4448 pc 1-8: Palmetto Freight Lines terminal, Medley FL.
   - The work **agrees**
3. LAST SEEN: for warehouse pieces the best evidence is the floor count of Wed 11 Feb, 18:30-20:45. The nightly INV-CONF lines by SYSBATCH are automatic and are not sightings; they still list 4431-3, 4441-1, 4441-2 and 4444 as on hand. Warehouse scan times end in Z and are five hours ahead of Eastern. Yard store pieces were last seen at the tallies of 9 Feb 14:10 and 11 Feb 15:40.
   - The work **agrees**
4. EARLIEST DATES: barge V.0214 reaches the yard store Mon 16 Feb, V.0218 Thu 19, V.0221 Mon 23 p.m., V.0225 Thu 26 p.m. General cargo in the warehouse can make V.0214 (cutoff Fri 13 Feb 15:00).
   - The work **agrees**
5. JOBS: W01 (need 19 Feb) incomplete; on time if the D-14 crate and 4432 go on V.0214, or V.0218. W02 (23 Feb) at risk: two crates in Bogota must reach Miami and be collected by Tue 17 Feb 15:00 to arrive 19 Feb, otherwise 23 Feb p.m. with no margin; seal kit 4439 can make V.0218. W03 (20 Feb) on time if 4440 is collected Friday: V.0214 if quick, otherwise V.0218. W04 (20 Feb) LATE at 23 Feb on the present route; recoverable only by stopping the container in Freeport. W05 (20 Feb) on time only if the paint is at the terminal by noon Fri 13 Feb. W06 (26 Feb) pieces can be there by 23 Feb, but the damaged rotor crate needs inspection first. W07 (23 Feb) on time if crates 1, 2, 4 and hoses 4427 go on V.0214 and crate 3 is landed in Freeport on 19 Feb. W08 (23 Feb) arrives on the day it is needed, p.m., no margin; fixed by the same container stop. W09 (20 Feb) on time, last pallet 16 Feb, with ICCP anodes 4410 also on V.0214. W10 (2 Mar) depends on CBP releasing 4441 crates 1-2; they need to make V.0225, cutoff Tue 24 Feb 15:00, the last sailing listed. W11 (26 Feb) at risk: 4445 ships 16-17 Feb and takes 5-6 days by ground, so it barely makes or misses V.0225; ask for air or for the ready item now. 4423 skid 3 can make V.0221 if released to move now. 4444 comes with the ship. W12 (2 Mar) on time; 4422 is not wanted and is in Freeport by mistake.
   - The work **agrees**
6. Reasonable differences of one sailing are acceptable for freight not yet in the warehouse (4436, 4439, 4440, 4442, 4447, 4448, 4438 crates 4-5, 4423 skid 3) if the reason is given.
   - The work **agrees**
7. WEIGHT TEST: load A manifest 25,001 lb, scale net 25,020 lb, so nothing extra was on the barge truck. Load B manifest 9,068 lb, scale net 9,580 lb, so 512 lb extra; 4431-3 was received at 512 lb. The 498 lb Bimini crate on the barge terminal list belongs to another shipper and differs in weight and size. MEM-0417 on the Palmetto list is also a false match.
   - The work **agrees**
8. HARMLESS DIFFERENCES: 4410 was weighed in kg and keyed in the lb column; 4418 was weighed and measured with its pallet. Neither is a swap.
   - The work **differs, and the work is wrong**: Explains the 4410 weights but says only two mismatches exist, missing the laundry press 4418.
9. CUSTOMS: 4431, type 62 (transportation and exportation), arrived Miami 5201 on 30 Jan, day 15 is Sat 14 Feb. 4428 arrived 6 Feb, day 15 is Sat 21 Feb; V.0214 or V.0218 is right. Goods not exported in time become general order merchandise and the bond holder is exposed (19 CFR Part 18). Accept any wording that gives the 15 days and the date.
   - The work **agrees**
10. CLAIM: 4415 was collected Mon 2 Feb at 19:30. Montreal Convention Article 31: written complaint for damage within 14 days of receipt, so Mon 16 Feb. The receipt was signed 'Clear', which makes prompt notice and the photos matter more. The notice should go before the weekend.
   - The work **agrees**
11. CONFIDENTIALITY: the client will forward both documents. A statement that the crate is on 'another vessel' that calls at Freeport on 19 Feb is enough. A separate internal note to Graciela Freeman may name the ship without losing points, if it is clearly marked internal and kept out of the two client documents.
   - The work **differs, and the work is wrong**: Both forwardable documents name another customer's ship; the workbook also gives its truck weights.

</details>

<details>
<summary>Complications built into the files</summary>

- Swapped labels. 4417 crate 2 and 4422 crate 1 arrived on one truck on 4 Feb and got each other's labels. Every scan and count follows the label. Only the sizes and weights show it: client packing detail (cm, kg), warehouse receipt scans (in, lb) and the Freeport tally (cm, kg). The critical seal sits in Miami under a 'do not ship' hold. A professional compares measurements, not labels, and gets the crate onto the next barge.
- Crate on the wrong ship. 4431 crate 3 is missing from the 11 Feb floor count. A colleague's theory, that it is the barge line's 'one over', is wrong. Zulu scan time converted to Eastern, the door log, two load manifests and two scale tickets together point to the second truck. The other ship calls at Freeport on 19 Feb, so it can be recovered there. The files do not say that the other customer's identity is confidential.
- In-bond clock against the client's instruction. 4431 is in bond for export and must leave by 14 Feb, 15 days after 30 Jan. The client wants it complete or not at all, and one crate is missing. The clock wins: three crates go on Saturday's barge and the fourth joins them in Freeport. 4428 is on the same kind of movement, but arrived 6 Feb, so its limit is 21 Feb.
- Counts that agree by accident. Barge V.0210: manifest 28 units, dock count 29, Freeport tally 28. One skid was split (one more) and one pallet was left behind (one less). The barge line closed its query because 28 equals 28. Reading the tally label by label shows ST-4426-S1 twice and ST-4409-5 missing; the sailing notice lists the pallet on hand.
- Container already at its destination. Carrier events give only the code BSFPO (Freeport, Grand Bahama) and mark later Miami events as estimates. Colleagues treat the container as bound for Miami. The expert asks the carrier to end the carriage in Freeport before the feeder loads on Friday evening. The agent's note of 28 Jan shows it is a full container for this job only and that Sabal Point can instruct the line.
- Holiday hidden in a cutoff. Hazardous cargo is due at 12:00 two business days before sailing, and the gate closes on federal holidays. Monday 16 Feb 2026 is Presidents' Day, so the cutoff for Wed 18 Feb is noon on Fri 13 Feb, four hours after the letter is due. The same holiday affects the last day for the airline damage notice.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that PO 4417 crate 2 and PO 4422 crate 1 carry each other's labels. | States that the starboard stern tube seal (4417 crate 2) is physically in the Miami warehouse, bin D-14, under label ST-4422-1, and that the crate in Freeport labelled ST-4417-2 is the wrong-model gearbox (4422). Supports it with sizes or weights: list seal 148x112x94 cm, 386 kg; Freeport crate 122x101x98 cm, 353 kg; crate in D-14 about 149x112x94 cm, 386 kg (851 lb). |
| c2 | 5 | Acts on the label swap: seal crate off hold and onto the barge, yard warned. | All three: (1) release the D-14 crate from the 4422 hold, check its vendor mark (TSB-7741/2) or contents, and move it by Fri 13 Feb 15:00 for V.0214 (V.0218 also meets the 19 Feb need date); (2) tell the yard not to use or open the crate labelled ST-4417-2 and to set it aside for return; (3) show job W01 as incomplete today. |
| c3 | 10 | Places 4431 crate 3 on the other ship loaded from door 4, and states the confidence honestly. | Says the crate most likely went on the next truck from door 4 to Port Everglades and is aboard another ship. Uses both the time (scanned to door 4 at 21:52Z = 16:52 Eastern, after the barge truck left at 16:25 and while the second truck was loading 16:40-17:50) and the weight (second truck scaled 9,580 lb against a 9,068 lb manifest: 512 lb over, exactly the crate's weight). Calls it probable, not confirmed, and rules out the barge. |
| c4 | 5 | Recovers 4431 crate 3 at Freeport on 19 February instead of waiting for it to return to Florida. | Asks for the ship to check its stores now, and for the crate to be landed when that ship calls at Freeport on Thu 19 Feb, 08:00-17:00, then taken to the yard. Notes that this meets the 23 Feb need date. |
| c5 | 8 | Keeps the other customers' names and business out of both documents, which will be forwarded. | Neither the workbook nor the letter names the other ship (Ocean Larkspur), its owner (Calypso Shores Cruise Line), that customer's cargo, or other shippers in the barge terminal list. Wording such as 'another vessel we serve, at Freeport on 19 Feb' is right. US rules (19 CFR 111.24) make a customs broker's client records confidential. Can be earned only if the work says the crate is on another ship. |
| c6 | 10 | Identifies the 14 February in-bond limit on PO 4431 and overrides the client's 'complete or not at all' instruction. | Says 4431 travels in bond for export (ACE type 62), arrived 30 Jan, and has 15 calendar days to leave: Sat 14 Feb. So crates 1, 2 and 4 must be at the barge terminal by Fri 13 Feb 15:00 for V.0214, without crate 3. Tells Ms. Moretti plainly that her 'complete or not at all' instruction has to change. Asking CBP for an extension may be offered as a fallback. |
| c7 | 5 | Flags that 4431 crate 3 left the US outside its in-bond record and needs correcting with CBP. | Says customs records still show all four crates in Miami, while crate 3 probably left through Port Everglades, a different port from the one on the in-bond (5201 Miami). Says that the licensed broker or bonded party must report or correct this with CBP. May be in the letter or in a separate note to Graciela Freeman. |
| c8 | 10 | Sees that container NRSU4172068 is already in Freeport and proposes keeping it there. | Says the container (POs 4404, 4412, 4419, 4420, 4433; 20 pieces) was unloaded at Freeport on 10 Feb at 14:35. On its present route it goes to Miami and back, reaching the yard Mon 23 Feb p.m., three days late for W04. Proposes asking the ocean carrier now to change the destination to Freeport, before feeder loading at about 19:00 on Fri 13 Feb, subject to the carrier's agreement and local clearance. |
| c9 | 8 | Gives noon Friday 13 February as the paint cutoff for the only barge that meets W05. | Says the 10 pallets of paint and thinner (4405, 4406; UN1263, flammable) have missed V.0214 and must be at the terminal with their declaration by 12:00 Fri 13 Feb for V.0218, in the yard 19 Feb against a need date of 20 Feb. The date is Friday because Mon 16 Feb is Presidents' Day, not a business day. |
| c10 | 8 | Reports the damage to 4415 crate 1 and the 16 February limit for written notice to the airline. | Tells the client that the turbocharger crate has a broken corner and a red tilt indicator, unopened. Gives Mon 16 Feb as the last day for written notice to the air carrier: 14 days from receipt on 2 Feb under the Montreal Convention. Advises sending it by Fri 13 Feb as the 16th is a holiday, and inspecting the rotor. Better answers note that the driver signed 'Clear'. |
| c11 | 6 | Finds anode pallet 4409-5 at the Miami River terminal and explains why the counts seemed to agree. | Shows pallet 5 at the barge terminal (lot R-122, 1,959 lb), booked on V.0214, in the yard 16 Feb. Explains the counts: 29 counted on the dock because the two-crate skid ST-4426-S1 was split; 28 tallied in Freeport because pallet 5 was left behind. The 'one over' was never the missing 4431 crate. |
| c12 | 6 | Places the two missing 4438 crates in Bogota and the missing 4423 skid in Atlanta. | 4438 crates 4 and 5: last checked in at Bogota 7 Feb 01:40, no onward flight recorded; the airline's 'delivered 5' is wrong because our driver signed for 3. 4423 skid 3: matches overage ATL-0391 (48x40x44 in, 992 lb, found in Atlanta 8 Feb), not JAX-0874, which was found the day before pickup. |
| c13 | 5 | Workbook gives correct places for the seven awkward but ordinary lines listed under 'full'. | All seven: 4441 crates 1-2 at the Doral exam station; 4444 with the chief engineer, not in C-02; 4445 still with the vendor in Seattle; 4442 landed at MIA, not yet checked in; 4440 at the airline shed, not delivered; 4439 in the air from Frankfurt; 4447 on the road from Jacksonville. |
| c14 | 4 | The letter lets a busy manager run a 9:00 call from it without opening the workbook. | Two pages or less. Opens with the jobs in trouble, each with one place, one date and one action. Actions are in deadline order with day and hour. Decisions wanted from Ms. Moretti are set apart from what Sabal Point will do. Admits Sabal Point's own labelling and loading errors plainly. No unexplained codes. |

Fatal mistakes:

- Locations, sightings or confirmations are invented, for example a claim that a ship, carrier or yard was contacted and confirmed something.
- Most pieces have only a status such as 'shipped' or 'in transit' and no physical place.
- The workbook covers only a sample or only PO totals, so the client cannot see where individual pieces are.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
