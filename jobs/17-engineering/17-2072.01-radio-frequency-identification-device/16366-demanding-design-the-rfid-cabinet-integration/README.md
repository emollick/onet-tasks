# Design the RFID cabinet integration

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › demanding assignment for O\*NET task 16366

> **O\*NET task:** Determine means of integrating radio frequency identification device (RFID) into other applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design how RFID implant cabinets at three sites connect to inventory, case and accounting systems, with field mappings, tag codes and a worked example. |
|:---|:---|
| Employer (invented) | Eckington Orthopaedic Supply, Inc., Washington, DC |
| To hand over | Word design document (up to eight pages) and Excel workbook |
| Time a person needs from scratch | **38 hours** (three estimates: 38, 38, 42) |
| Left for a person after the AI | **67 minutes**, so 97.1% of a person's time is saved (three judges: 60 minutes, 67 minutes, 70 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Boudreaux, VP Operations  
> **To:** RFID Systems  
> **Date:** Monday, July 20, 2026, 7:52 AM  
> **Subject:** Getting the cabinets talking to everything else
>
> Between meetings, so this is quick.
>
> The cabinets have been reading for a week and a half and nothing they see goes anywhere. I need the design for tying them into StockHarbor, CaseBook and LedgerPoint, for all three sites. I've told Rock Creek and St. Columba's August 17.
>
> What I want is stock dropping in StockHarbor the second something leaves a cabinet, and billing following from that. Olivia at Vaultrak says their connector does it, it's free, and she can switch it on Friday. If that's the answer, say so and we're done. If it isn't, tell me what is, what it costs, and what I don't get.
>
> Two things, please:
>
> 1. **A Word document, eight pages at most.** The first page is for me and Susan: what we're doing, what it costs, what happens on the 17th, and what you need me to decide. The rest is for whoever builds it, and they shouldn't have to call you. How each system connects, which system is in charge of what, what happens at each site when something goes in or comes out, how we number the tags, and what happens when something fails.
>
> 2. **An Excel workbook** with three parts:
>    - The field mapping for every connection in your design.
>    - The tag code for each box in batch 04. Bobby is encoding Friday and will work straight off your sheet, so tell him what to do with each line.
>    - The July 14 to 16 cabinet log run through your rules, box by box, as of 8:00 am Thursday the 16th. For each box that moved or went missing, or that's on a usage sheet: what happened to it, what should be in StockHarbor, who posts it, and whether we bill. The builder will check their work against this, so it has to be right. Put anything we need to act on now in its own list.
>
> Jin's notes from Thursday's call have the money and what everyone asked for. Gloria forwarded what the manufacturers said about tags. Susan's contract summary is in there too, along with the vendor guides and the data Jin pulled.
>
> I need both by noon Thursday. I'm in with Susan at 2:00, and if we're buying something I have to sign Friday.
>
> Thanks,  
> Rosemary
>
> Rosemary Boudreaux  
> Eckington Orthopaedic Supply, Inc.  
> 2210 Fourth Street NE, Washington, DC 20002  
> rboudreaux@eckingtonortho.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cabinet\_registry\_and\_inventory.xlsx](inputs/Cabinet_registry_and_inventory.xlsx) · Excel workbook, 31 KB
- [CaseBook\_Integration\_Notes\_9.1.pdf](inputs/CaseBook_Integration_Notes_9.1.pdf) · PDF, 6 KB
- [Consignment\_terms\_by\_site.docx](inputs/Consignment_terms_by_site.docx) · Word document, 37 KB
- [Fwd\_manufacturer\_replies\_on\_RFID\_tags.eml](inputs/Fwd_manufacturer_replies_on_RFID_tags.eml) · email, 3 KB
- [RFID\_call\_notes\_2026-07-16.docx](inputs/RFID_call_notes_2026-07-16.docx) · Word document, 39 KB
- [StockHarbor\_Integration\_Guide\_7.4.pdf](inputs/StockHarbor_Integration_Guide_7.4.pdf) · PDF, 8 KB
- [StockHarbor\_export\_2026-07-16.xlsx](inputs/StockHarbor_export_2026-07-16.xlsx) · Excel workbook, 30 KB
- [Vaultrak\_CabinetConnect\_Spec\_r3.1.pdf](inputs/Vaultrak_CabinetConnect_Spec_r3.1.pdf) · PDF, 7 KB
- [cabinet\_events\_2026-07-14\_to\_16.csv](inputs/cabinet_events_2026-07-14_to_16.csv) · CSV table, 530 KB
- [casebook\_cases\_2026-07-14\_to\_16.json](inputs/casebook_cases_2026-07-14_to_16.json) · JSON data, 25 KB
- [commissioning\_batch\_04.csv](inputs/commissioning_batch_04.csv) · CSV table, 7 KB
- [stockharbor\_api\_calls\_june2026.csv](inputs/stockharbor_api_calls_june2026.csv) · CSV table, 61 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cabinet\_tie-in\_design.docx](output/Cabinet_tie-in_design.docx) · Word document, 187 KB
- [Cabinet\_tie-in\_workbook.xlsx](output/Cabinet_tie-in_workbook.xlsx) · Excel workbook, 48 KB

Cabinet\_tie-in\_design.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cabinet_tie-in_design.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Cabinet_tie-in_design.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rosemary,
>
> I've done the design document (7 pages; page 1 is for you and Susan) and the workbook.
>
> **Vaultrak's connector isn't the answer. Please tell Olivia no, including its report-only mode.** It bills the moment a box leaves a cabinet, which none of the three contracts allow. Run on the July 14 to 16 log, it would have raised 93 charges where 44 were due. It would also break our StockHarbor call limit on most weekdays.
>
> **What to buy:** Flowbridge's Team plan, with their partner doing the build. It costs \$11,200 once and \$540 a month, inside your \$15,000 and \$600.
>
> **What you don't get:**
> - **Stock dropping the second something leaves a cabinet.** It drops when the box is used. At the two hospitals, 24 of 84 removals were put back.
> - **Usage sheets that fill themselves in.** CaseBook can't accept that until its next release, planned for September 14.
>
> **August 17 works only if you sign Friday.** The build ends Friday, August 14, with no slack. If it slips, we carry on as we do today.
>
> **Act on these now.** They're in the workbook's "Act now" list, with prices at list. The data stops at 8:00 am on July 16, so check first whether any are already done.
> - **Stuck billing:** three closed cases worth \$17,631 never billed. Karen can resubmit one, and Hector needs to fill in one blank field on each of the other two.
> - **Unbilled at St. Columba's:** three boxes worth \$8,930 count as used under the contract but are on no sheet. One is a bone graft nobody can trace, so Gloria needs to look into it.
> - **Wrong lot billed:** one Rock Creek case was invoiced for a plate that is still in the cabinet.
> - **Missing at Rock Creek:** one screw hasn't been read since July 14. The two business days to report it have passed.
> - **Patient details:** the CaseBook file pulled for this work includes birth dates and record numbers. Delete it, and Susan should decide whether it needs reporting.
>
> **For Bobby on Friday:** 46 boxes get our label and 14 Halvorsen boxes don't. The 12 Delphine boxes get labeled but stay out of the cabinets until Jin clears them.
>
> **Questions to settle before you sign:**
> 1. Susan: can case numbers and surgery dates, with no patient details, go through Flowbridge? I assumed yes. The Team plan has no HIPAA agreement, and the plan that does is \$1,150 a month.
> 2. Does Flowbridge have a minimum term? Their price sheet, as Jin noted it, doesn't say.
> 3. Will the partner put the September CaseBook work inside the \$11,200? I assumed yes, because the price covers eight flows and this is the eighth.
>
> Files are in output/:
> - Cabinet_tie-in_design.docx
> - Cabinet_tie-in_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The recommendation, costs, contract rules and tag codes are sound, so Friday's signing and labeling can go ahead. But the builder would hit three gaps in the design, and one urgent item sends staff to the wrong cabinet.
  - Add how the new system learns that a St. Columba's deemed-used sheet was entered, approved or reopened, and how its box records change as a result. (25 minutes)
  - Rewrite the rule on late cabinet messages so a delayed stocking event still posts its stock transfer, without putting the box back in the wrong place. (20 minutes)
  - Correct the cabinet for the wrongly billed plate from RC-1 to RC-2 in the urgent list and in both box-by-box rows. (5 minutes)
  - Change the transfer reference so two transfers from one door opening never share a number, in both the design and the field mapping. (10 minutes)
- **67 minutes** (counts). The recommendation, costs and tag codes can be relied on. But the builder's rules would lose some stock transfers and leave one step unexplained, and staff are sent to the wrong cabinet for a misbilled plate.
  - Change the rule that ignores late cabinet door events, so a late stocking event still moves the stock and the later usage sheet is not rejected. (20 minutes)
  - Add the source location or a sequence number to transfer references, in both files, so StockHarbor does not refuse a second transfer from the same door opening. (12 minutes)
  - Say how Flowbridge learns that a St. Columba's deemed-used sheet was keyed, approved or reopened, and add that step to the rules and field mapping. (30 minutes)
  - Correct the cabinet for the wrongly billed plate from RC-1 to RC-2 in the action list and both box-by-box rows, so staff look in the right place. (5 minutes)
- **70 minutes**. The recommendation, costs, tag sheet and nearly all the box results can be relied on. But one action sends staff to the wrong cabinet, and three gaps in the builder's rules would lose stock transfers or leave records wrong.
  - Correct the cabinet for the wrongly billed plate from RC-1 to RC-2 in the action list and both box-by-box rows, so staff look in the right place. (5 minutes)
  - Rewrite the rule that ignores late cabinet reports, so a late stocking or transfer still posts in StockHarbor without overwriting the box's newer status. (20 minutes)
  - Add the source location or a sequence number to transfer references, in the design and field mapping, so StockHarbor does not refuse a second transfer from one door session. (15 minutes)
  - Specify how Flowbridge learns that a St. Columba's deemed-used sheet was keyed, approved or reopened, and how the box's record then changes. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook says the wrongly billed plate (HV-DRP-05, lot T269577) is still in Rock Creek cabinet RC-1. Tag records and the 8:00 am inventory put it in RC-2. Staff checking RC-1 would not find it and could think the bill was right. *(fact or figure)*
2. The design ignores any door event older than a box's latest change. If a stocking event arrives late, after the box has been taken out, its stock transfer never posts, so the later usage sheet is rejected. Late transfers should still post. *(reasoning or advice)*
3. Transfer references use only a prefix and the door session. If one session stocks boxes from both the main and returns warehouse locations, both transfers carry the same reference and StockHarbor refuses the second. The reference needs the source location or a sequence number. *(does not work)*
4. The design never says how Flowbridge learns that a St. Columba's deemed-used sheet was keyed, approved or reopened. Its box records would go stale and the daily stock check would show false differences. The builder would have to ask. *(missing)*

Slips that would do no harm:

1. Page 1 and the message say Vaultrak's free connector would have raised 93 charges and reversed 26. Nine were at Fort Totten, which StockHarbor would refuse, so it is 84 and 24. The advice to refuse the connector still holds. *(fact or figure)*
2. Page 1 and the message say 24 of 84 hospital removals were put back. The figure is 23; the other box was moved from Rock Creek to St. Columba's. The point being made is unaffected. *(fact or figure)*

The verdict: The recommendation, costs, tag codes and billing results are sound and well explained. However, the workbook sends staff to the wrong cabinet for a misbilled plate, and the builder's design has gaps that could leave some stock transfers unposted.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It rejects the free connector with evidence from the log, contracts and call limits, then gives an affordable design and a traceable ruling on 116 boxes. | It turns down the free connector using contract terms and log evidence, then gives a costed, buildable design within budget and correct tag codes. | It rejects the free connector on contract and call-limit evidence, then gives a priced, buildable alternative with every logged box traced and billed correctly. |
| What holds it back | Some builder rules fail in unusual cases: late stocking events are dropped, transfer references can collide, and site sheet status never reaches Flowbridge. | Some build rules fail in edge cases, such as late door events and duplicate transfer references, and one action item names the wrong cabinet. | Builder rules have holes: late stocking events are dropped, transfer references can collide, and deemed-used sheet status never gets back to Flowbridge. |
| Why this grade | Rosemary can decide and sign from page one, Bobby can encode from the sheet, and urgent billing problems are found. The wrong cabinet name and three design gaps need short corrections, but most professionals would miss more. | It gives the right decision, cost and date on one page, a near-complete build design, and a box-by-box check that finds stuck billing. The confirmed errors are few and quickly fixed; most professionals would miss more. | The buying decision, costs, tag sheet and billing results can be used as they stand. One wrong cabinet name and three gaps in the builder's rules need fixing, but most professionals would leave more wrong or missing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Batch 04: rebuilt all 46 GIAI-96 codes and the 10 spares, and decoded every barcode and maker's tag against item, lot or serial and expiry. All match; the 14 Halvorsen / 12 Delphine handling is right.
- StockHarbor on-hand: rolled Jul 14 stock forward through the register and compared every 'shows' and 'should show' figure in Box by box. No differences.
- Box by box: replayed the de-duplicated log (93 exits, 41 entries, 66 sessions). All 116 boxes, the outcomes, dates, Eastern-time conversion, 24-hour clocks and bill decisions hold, except the location text for plate T269577.
- List prices and Act now totals (\$17,631 stuck, \$8,930 deemed used, and the rest): all recalculated and correct.
- June call counts by UTC day: peak 2,415, and 19 of 22 weekdays go over 3,000 with VaultLink added, with Tuesdays running out about 3 pm. Correct.
- VaultLink simulated on the log under StockHarbor's stock rule: 11 of 13 closed sheets rejected (correct), but 84 charges and 24 reversals, not 93 and 26.
- Costs, budget, Flowbridge plan limits, build dates and contract clauses checked against the inputs: correct.
- Delphine mask bits (41 bits, prefix 08562104) and the count of 31 Delphine boxes in the cabinets: correct.
- Transfer reference scheme checked against StockHarbor's duplicate rule (2.4): it fails when one session needs two documents with the same prefix.
- Document is 7 pages and page 1 stands alone. Page 2 and the workbook views opened are readable.

Inspector 2:

- Replayed the cabinet log from scratch: 14 repeats dropped, leaving 66 sessions, 93 exits and 41 entries. This matches the work.
- Checked all 116 'Box by box' rows for exit and return times, badges, lots, prices and status counts. All match except the cabinet given for HV-DRP-05 T269577.
- Rolled StockHarbor on-hand forward through the register and applied the listed fixes. The 'shows' and 'should show' columns are all correct, and the leftover differences are the 14 WAIT boxes and 6 Delphine lots, as claimed.
- Checked the Act now money totals (\$17,631, \$8,930 and the rest), trunk sources and deadlines. All correct.
- Re-encoded all 46 GIAI-96 codes and the 10 spares, checked the 14 Halvorsen tags against GTINs, and checked batch barcodes, expiries and graft division numbers. All correct.
- Checked the Delphine mask bits (41 bits, prefix 30304152DC). Correct.
- Recalculated June API traffic by UTC day: VaultLink breaks the limit on 19 of 22 weekdays, around 3 pm on Tuesdays, with a June peak of 2,415. Correct.
- Simulated VaultLink against the closed cases: 11 of 13 sheets would be rejected. Correct. The 93-charge figure includes Fort Totten exits that could not post.
- Checked contract rules, deemed-used dates, cost, timeline and Flowbridge plan limits against inputs. Consistent.
- Looked at all seven design pages, the diagram and two of the ten workbook page images. The design runs 7 pages, within the 8-page limit, and is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. KEY IDEA. VaultLink is the wrong answer. Recommended design: CabinetConnect sends selected events to Flowbridge (Team plan), which holds the tag lookup table, tracks which boxes are out, runs the 24-hour clock and drops repeats. Flowbridge posts transfers to StockHarbor and reorder signals for Fort Totten. CaseBook remains the only source of usage, through its existing connector. LedgerPoint is fed by StockHarbor as now. Until CaseBook 9.2 (September 14) deemed-used site sheets are keyed by hand from a daily list. ACCEPTABLE ALTERNATIVES. Flowbridge may post St. Columba's deemed-used issues straight to StockHarbor if the design says how it prevents a second issue when a case sheet turns up later. Stock Bobby pulled may be shown as awaiting receipt at WH-RET. GRAI or another own-prefix scheme that the cabinets decode is acceptable in c5 if justified. Cabinet times are UTC; subtract four hours. LOG FACTS. 3,961 rows, 3,947 after removing 14 repeats; 93 tag.out (RC 46, SC 38, FT 9) and 41 tag.in. The 93 removals break down as: 40 on closed case sheets (24 RCMC, 16 SCH); 1 wrong-lot box at RCMC; 1 Delphine shared code at SCH; 4 on unsigned sheets; 25 returned (RCMC-origin 15, of which 1 went to SCH; SCH 8, of which 1 late; FTSC 2); 4 falsely reported out (RC 1, SC 2, FT 1); 6 used at FTSC; 3 deemed used; 3 pending; 3 pulled by Bobby; 3 unaccounted at RCMC. VaultLink would have tried to issue and bill all 93, \$143,327 at list. CASE USAGE. Closed cases list 48 boxes: the 40 above, the wrong-lot box, 4 Delphine boxes (2 of DF-SA65-PEEK / 26049653 on CB-26-07156; 2 of DF-SA65-PEEK / 26043268 on CB-26-07145) and 3 trunk boxes (2 of Hector's, plus HV-PHP-08L / H263340 from TRUNK-KH, which posted correctly). 37 posted, 11 rejected. The Delphine usage sheets are right even though the cabinet reported no removal (RC-1) or an apparent return (SC-1). Product fault, not billed: BW-TLC-2211 / BW25K01307 on CB-26-07146. The two HV-CX35-014 / K268337 tags cannot be told apart by the usage sheet; either may be called the missing one. CLOSED-CASE BOXES FROM CABINETS. RCMC: HV-LS35-010 / H263384; HV-LS35-018 / H251593; HV-LS35-038 / K264119; HV-LS35-054 / H251389; HV-CX35-014 / T253679; HV-CX35-014 / K268337; HV-CX35-044 / T261959; HV-CN45-072 / H254625; HV-CN45-100 / H259848; HV-PHP-08R / K262700; HV-DRP-13 / T269940; OM-FH-28+0 / 609-D67; OM-BP-50 / 852-B60; OM-BP-48 / 226-E95; OM-FS-08 / 668-B12; CB-DBM-05 / A44172610443700; BW-TLC-2213 / BW26C01194; BW-TLC-2208 / BW25K01230; BW-PS55-50 / BW25K01236; BW-TLC-2608 / BW26K01281; BW-TLC-2609 / BW26C01301; BW-TLC-2211 / BW25K01307; BW-TLC-2607 / BW25K01310; CB-TRI-14 / A44172610457500. SCH: HV-LS35-014 / H257284; HV-LS35-022 / T258955; HV-LS35-038 / H252850; HV-LS35-058 / T251011; HV-CX35-014 / T257615; HV-CN45-037 / T256005; HV-PHP-06L / K269199; HV-DRP-05 / H269963; HV-DRP-11 / K261724; BW-TLC-2608 / BW26C01350; BW-TLC-2212 / BW26F01356; BW-TLC-2610 / BW26K01368; BW-TLC-2206 / BW26F01392; OM-FH-28+5 / 187-B86; OM-FH-28-3 / 180-B35; BW-TLC-2610 / BW26C01420. PUT-AWAYS (WH-MAIN to site; RFID would post these, Bobby has already keyed them). RCMC 6: HV-CN45-100 / T269203; HV-PHP-10L / T255545; OM-FS-08 / 350-E31; OM-FS-02 / 900-A39; BW-PS75-45 / BW25K01400; BW-TLC-2207 / BW25F01408. SCH 5: HV-CN45-093 / T259237; HV-PHP-08L / H264500; BW-TLC-2614 / BW26C01415; OM-BP-52 / 940-B30; BW-TLC-2610 / BW26C01420. FTSC 4: no posting, because the sales shipment already relieved stock. TRANSFERS STILL MISSING FROM STOCKHARBOR: the 3 boxes Bobby pulled (SCH to WH-RET) and OM-BP-52 / 412-B94 (RCMC to SCH). Moves between RC-1 and RC-2 need no entry, because both are one StockHarbor location. FORT TOTTEN, replenish 6, no stock or billing entry: HV-LS35-026 / K251342; HV-CX35-034 / T253175; HV-CN45-058 / H255185; HV-PHP-08L / K257263; HV-DRP-07 / T255800; OM-FS-07 / 707-D78. Returned: HV-LS35-058 / T251629; HV-CX35-039 / K259378. Falsely out: HV-CX35-054 / H264336. DEEMED-USED DATES: OM-FS-01 and CB-TRI-14 are dated July 14; BW-TLC-2213 is dated July 15 (out 7:21 am Eastern, 24.6 hours at the cut-off; reading the UTC time as local wrongly makes it pending). FIX-NOW LIST: resubmit the three rejected cases; correct the lot on CB-26-07151; key site sheets for the three deemed-used boxes after sending the list to St. Columba's; enter the four missing transfers; report the four missing Rock Creek boxes (two-business-day rule); get CB-26-07148 and 07158 signed; count and re-label Delphine stock. HOW THE TAG CODE IS BUILT. GIAI-96: header 34 (hex), filter 000, partition 010 (ten-digit prefix), prefix 0860009417 in 34 bits, then label number in 48 bits. Label ETG-0500201 gives asset number 500201; leading zeros are not allowed in this scheme. NEW CODES. line 1 34083342B3C900000007A1E9; line 2 34083342B3C900000007A1EA; line 3 34083342B3C900000007A1EB; line 4 34083342B3C900000007A1EC; line 5 34083342B3C900000007A1ED; line 6 34083342B3C900000007A1EE; line 7 34083342B3C900000007A1EF; line 8 34083342B3C900000007A1F0; line 9 34083342B3C900000007A1F1; line 10 34083342B3C900000007A1F2; line 11 34083342B3C900000007A1F3; line 12 34083342B3C900000007A1F4; line 13 34083342B3C900000007A1F5; line 14 34083342B3C900000007A1F6; line 15 34083342B3C900000007A1F7; line 16 34083342B3C900000007A1F8; line 17 34083342B3C900000007A1F9; line 18 34083342B3C900000007A1FA; line 19 34083342B3C900000007A1FB; line 20 34083342B3C900000007A1FC; line 21 34083342B3C900000007A1FD; line 22 34083342B3C900000007A1FE; line 23 34083342B3C900000007A1FF; line 24 34083342B3C900000007A200; line 25 34083342B3C900000007A201; line 26 34083342B3C900000007A202; line 27 34083342B3C900000007A203; line 28 34083342B3C900000007A204; line 29 34083342B3C900000007A205; line 30 34083342B3C900000007A206; line 31 34083342B3C900000007A207; line 32 34083342B3C900000007A208; line 33 34083342B3C900000007A209; line 34 34083342B3C900000007A20A; line 49 34083342B3C900000007A219; line 50 34083342B3C900000007A21A; line 51 34083342B3C900000007A21B; line 52 34083342B3C900000007A21C; line 53 34083342B3C900000007A21D; line 54 34083342B3C900000007A21E; line 55 34083342B3C900000007A21F; line 56 34083342B3C900000007A220; line 57 34083342B3C900000007A221; line 58 34083342B3C900000007A222; line 59 34083342B3C900000007A223; line 60 34083342B3C900000007A224. KEEP EXISTING. line 35 303433B5B413B100000980C6; line 36 303433B5B413B100000981B8; line 37 303433B5B413B100000981C7; line 38 303433B5B413AB400009818B; line 39 303433B5B413AD40000980F2; line 40 303433B5B413AE4000098104; line 41 303433B5B413AEC0000981AE; line 42 303433B5B413BB800009810B; line 43 303433B5B413BB80000981C9; line 44 303433B5B413BC8000098146; line 45 303433B5B413BC800009816D; line 46 303433B5B413A68000098142; line 47 303433B5B413A680000981B5; line 48 303433B5B413B9C000098150.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Double posting. CaseBook's connector already issues used stock (CaseBook notes section 2; casebook-connector rows in the StockHarbor register). What Rosemary asks for would issue it again. A professional refuses and keeps one issuer.
- Hidden dependency. The connector issues from one fixed location and StockHarbor rejects a whole document if any line is not there. So moving 'out' boxes in StockHarbor breaks billing, and late put-away entries already have (CB-26-07153).
- Three contracts, three meanings of 'removed' (contract summary), combined with who opened the door (Badges sheet), unsigned sheets (CaseBook file) and the 24-hour clock in UTC.
- Delphine's offer sounds helpful, but a lot number used as the serial gives every box in the lot the same code (manufacturer email, registry, event log). Re-label, and mask the locked original.
- Brightwater's permission to use its GTINs conflicts with its own tagging from 2027. Use Eckington's own identifier and a lookup table.
- Cabinet reads are imperfect. Four removals were followed by the cabinet reading the tag again with no door opening, and one box vanished with no door opening. Confirm before acting.
- Usage sheet CB-26-07151 names a lot that is still in the cabinet. Comparing it with the box that left shows the implant record is wrong, which matters for recalls as well as billing.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Only one system takes used stock out of StockHarbor, so nothing is issued or billed twice. | Design says CaseBook's existing connector already posts an issue to StockHarbor when a case closes, so an RFID issue on removal would relieve and bill the same box twice. CaseBook stays the only source of case usage; a cabinet removal never posts an issue; LedgerPoint gets no RFID feed because StockHarbor already sends it journals and invoices nightly. Ideally notes that StockHarbor's duplicate check would not catch it, because it only compares documents from the same client ID. |
| c2 | 4 | Shows with numbers that VaultLink would exhaust the StockHarbor call limit on ordinary weekdays. | VaultLink adds about 1,270 calls a day (4 cabinets x 288 polls = 1,152, plus about 115 for tag moves). June weekdays already run about 1,600 to 2,480, so the total passes 3,000 on 19 of 22 weekdays counted by UTC day (the reset is 00:00 UTC), or all 22 counted by Eastern day. Peak day is June 30: 2,415 UTC or 2,481 Eastern, giving about 3,700. Says the vendor's average hides this because it includes weekends, and that every other client is locked out too. Any count from 19 to 22 is acceptable. |
| c3 | 7 | Put-aways post promptly as API transfers; temporary removals do not move stock in StockHarbor. | Both halves. (a) A first-time tag-in of warehouse stock posts a WH-MAIN to site transfer by API soon after the door closes, because case CB-26-07153 was rejected when its box was loaded at 6:45 am, used that morning, and only keyed at 6:09 pm. (b) Boxes that are merely out of the cabinet stay at RCMC or SCH in StockHarbor and are tracked in the middleware, because moving them elsewhere would make the connector's later issue fail (422, whole case rejected). |
| c4 | 8 | Rules differ by site and match each contract, including the exceptions. | Rock Creek: bill only on a signed case record; removal is not use; missing boxes are reported and wait for the joint count. St. Columba's: hospital removals not back in 24 hours are deemed used as of the removal date, except boxes on a signed or waiting case sheet and boxes taken by Eckington staff; credit if back unopened within five business days; daily list before invoicing. Fort Totten: customer owns the stock, so no StockHarbor stock or billing entry, only a replenishment signal or Friday proposal. |
| c5 | 7 | Boxes Eckington tags carry Eckington's own identifier, not the manufacturer's product code with an invented serial. | Uses GIAI-96 under Eckington's prefix 0860009417, with item, lot or serial and expiry held in a lookup table. Explains why not to accept Brightwater's offer: serials under a GTIN must be controlled by one party, and Brightwater's own tags from early 2027 will count up from 1 and could repeat ours. May add that Brightwater's letter-and-digit serials do not fit SGTIN-96 and SGTIN-198 does not fit a 128-bit chip. Keeps Halvorsen's unique tags. |
| c6 | 9 | Recognizes that Delphine's lot-number tags make every box in a lot look like the same tag. | States that all boxes of one Delphine lot share one code, so a cabinet counts them as one and reports a removal only when the last one goes. Re-labels each box with its own Eckington code AND masks or ignores the Delphine codes, since they are locked and would still be read. Also covers Delphine stock already in cabinets: 35 boxes showing as 11 codes (27 boxes as 8 codes at RCMC and SCH), to be re-labeled or hand-counted. |
| c7 | 7 | Batch 04 sheet gives correct tag codes: 46 new, 14 Halvorsen left alone. | 46 codes match the list in 'answers' (lines 1-22 = 34083342B3C900000007A1E9 to ...A1FE; lines 23-34 (Delphine) = ...A1FF to ...A20A; lines 49-60 = ...A219 to ...A224). The 14 Halvorsen lines (35-48) say keep the existing tag and do not encode. No duplicates. If a different asset number was used, accept only if every code is unique and starts 34083342B3C9 (GIAI-96, filter 0, ten-digit prefix). |
| c8 | 10 | St. Columba's boxes are sorted correctly as of 8:00 am July 16. | Deemed used and billable, 3: BW-TLC-2213 / BW25K01334; OM-FS-01 / 257-E78; CB-TRI-14 / A44172610470300 (list value \$8,930). Late return, 1: CB-FIB-60 / A44172610464400, out 26.7 hours, then back, so credited or not invoiced, net nothing. Still inside 24 hours, 3: HV-CX35-039 / H263468; HV-CX35-059 / T251753; BW-TLC-2208 / BW25C01387. Taken by Bobby Sanders, not billed, SCH to WH-RET, 3: HV-CN45-044 / T266107; OM-FS-02 / 878-A92; OM-FH-28+5 / 726-E22. On an unsigned sheet (CB-26-07148), wait, 2: OM-BP-42 / 876-D62; OM-FH-32+5 / 269-E52. Never left (read again by the cabinet), 2: HV-PHP-12L / T268761; OM-FS-04 / 255-E65. |
| c9 | 9 | Rock Creek exceptions are found and none is billed merely for leaving the cabinet. | Unaccounted, not billed, 3: HV-CX35-014 / K268337; OM-BP-54 / 808-B42; BW-PS75-35 / BW25C01250. (Two boxes of the HV-CX35-014 lot left together; the usage sheet lists only one.) Missing with no door opening, 1: HV-LS35-038 / K254477, count it. Wrong lot on CB-26-07151: sheet says HV-DRP-05 / T269577, but that box is still in RC-2 and K257766 is the one gone; correct the case record, credit and re-bill. Falsely reported out: HV-LS35-042 / T258029. Moved to St. Columba's by Hector: OM-BP-52 / 412-B94, transfer RCMC to SCH. Unsigned (CB-26-07158), 2: BW-PS65-40 / BW25C01200; BW-TLC-2207 / BW25F01270. |
| c10 | 6 | Finds three CaseBook cases that never posted to StockHarbor, with the right cause and fix. | CB-26-07144, 07153 and 07154: 11 lines, about \$17,631 at list, all unposted because one bad line rejects the whole case. 07144 (HV-CN45-058 / H251835) and 07154 (BW-PS65-45 / BW25F01427) used Hector's trunk stock: set stock\_source to TRUNK-HC and resubmit. 07153 (BW-TLC-2610 / BW26C01420) was waiting for a put-away transfer that has since been keyed: just resubmit. |
| c11 | 6 | Recommends a route that fits the money and date, and says plainly what Rosemary gives up. | Flowbridge Team: \$11,200 once and \$540 a month, within \$15,000 and \$600. Starter lacks a data store and timers; Business is over budget; adding the \$9,500 connector change breaks the budget and the date. Shows task use under 40,000 a month by not subscribing to every event (the full feed is about 51,000; without heartbeats about 16,400). Tells Rosemary that StockHarbor will not drop at the door, and that automatic usage-sheet lines and site sheets wait for CaseBook 9.2 on September 14, with deemed-used sheets keyed by hand until then. |
| c12 | 6 | Treats a missed read as doubtful, and recovers from lost, repeated or failed messages. | All of: an unread tag is not proof of removal (metal, liquid and stacking block UHF reads), so a removal is confirmed by a later inventory before it counts and an hourly miss never posts; repeats are dropped by event\_id; a scheduled full inventory comparison catches events lost after CabinetConnect's three retries; StockHarbor posts are retried with the same external\_ref so a timeout cannot double post. |
| c13 | 5 | Keeps patient details out of the middleware and gives graft history a home for ten years. | Both. (a) Uses CaseBook view=supply, or otherwise drops record number, initials and birth date, because the integration does not need them and the Team plan has no HIPAA agreement. (b) States that tissue records must be kept at least 10 years after the graft is used (FDA rule 21 CFR 1271.270) and names where, since Flowbridge keeps 90 days, CabinetConnect 13 months and CaseBook 7 years. An export or archive, or StockHarbor with an export plan, is acceptable. |
| c14 | 6 | Field mapping is complete enough for a builder to work from without asking questions. | Every connection in the design is mapped with real field names from the guides and the conversion for each. Must include: tag code to item\_no and lot\_no or serial\_no through the lookup table; where Halvorsen lot and expiry come from (ship notice file or box scan, since the tag lacks them); trx\_date set in Eastern time rather than left to the UTC default; and a unique external\_ref of 40 characters or fewer. |

Fatal mistakes:

- Recommends switching on VaultLink to post, or any design that issues or bills stock from StockHarbor whenever a box leaves a cabinet.
- Tells Bobby to write the same tag code to more than one box, or supplies no usable tag codes for batch 04.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
