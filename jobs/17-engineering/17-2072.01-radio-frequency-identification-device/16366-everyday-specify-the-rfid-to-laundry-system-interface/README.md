# Specify the RFID to laundry system interface

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › everyday assignment for O\*NET task 16366

> **O\*NET task:** Determine means of integrating radio frequency identification device (RFID) into other applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the interface specification connecting a hospital linen plant's RFID readers to its laundry accounting system, and build a sample import file from one day of pilot reads. |
|:---|:---|
| Employer (invented) | Bogue Phalia Healthcare Linen Cooperative, Leland, MS |
| To hand over | Interface specification (Word) and sample import file (CSV) |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **8 minutes**, so 99.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 8 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Bogue Phalia Healthcare Linen Cooperative, Leland, MS**  
> **Notes: RFID to PlantLedger, Tue 9/22/2026, 9:00**
>
> In the room: George Clark (GM), Curtis Marquez, Leilani Ortega, Nicholas Palmer (notes). On the phone: Ama Li (Tallis, ReadBridge), Sean Fuller (Corvane, PlantLedger).
>
> **Settled**
> - Pilot reads are good. From Mon 11/2 the readers replace hand counts of tagged linen for the three pilot accounts.
> - No new licenses or modules this fiscal year. No custom program in the middle that we would have to look after.
> - Billing rules don't change. See Leilani's write-up.
>
> **Action: RFID specialist, due Tue 9/29**
>
> Work out how ReadBridge ties into PlantLedger and write it up. Two things back:
>
> 1. **Interface specification (Word).** Ama builds the export job from it and Sean sets up his side from it, so neither should have to call us. Cover:
>    - how the two systems connect, and why that way
>    - which read events post to PlantLedger, as what, and which don't
>    - every field: where it comes from and how it is converted, with the code tables
>    - timing
>    - re-runs, duplicates, rejects, and tags or sessions we can't place, and who here picks each one up
>    - what has to be set up or changed, and by whom, before 11/2
> 2. **Sample import file (.csv).** The whole pilot day, Mon 9/14, in one file, built to your spec. Sean loads it in the test company, which will be set back to the start of 9/14. It's our first file there. In the spec, list any event you left out of it and why, and any tags you couldn't count.
>
> Curtis and Leilani will read the spec too, so keep the front part plain.
>
> **Files**
> - ReadBridge_3.2_Events_and_Export.pdf
> - PlantLedger_7.4_Transaction_Import.pdf
> - Read_Points_Leland.xlsx
> - Tag_Registry.xlsx
> - PlantLedger_Master_Extract_2026-09-18.xlsx
> - How_Counts_Get_Posted_Today.docx
> - pilot_events_2026-09-14.jsonl (one event per line)
>
> Nicholas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [How\_Counts\_Get\_Posted\_Today.docx](inputs/How_Counts_Get_Posted_Today.docx) · Word document, 38 KB
- [PlantLedger\_7.4\_Transaction\_Import.pdf](inputs/PlantLedger_7.4_Transaction_Import.pdf) · PDF, 12 KB
- [PlantLedger\_Master\_Extract\_2026-09-18.xlsx](inputs/PlantLedger_Master_Extract_2026-09-18.xlsx) · Excel workbook, 11 KB
- [ReadBridge\_3.2\_Events\_and\_Export.pdf](inputs/ReadBridge_3.2_Events_and_Export.pdf) · PDF, 8 KB
- [Read\_Points\_Leland.xlsx](inputs/Read_Points_Leland.xlsx) · Excel workbook, 8 KB
- [Tag\_Registry.xlsx](inputs/Tag_Registry.xlsx) · Excel workbook, 33 KB
- [pilot\_events\_2026-09-14.jsonl](inputs/pilot_events_2026-09-14.jsonl) · JSON data, 525 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PLTX\_RFID\_000001.csv](output/PLTX_RFID_000001.csv) · CSV table, 8 KB
- [ReadBridge\_PlantLedger\_Interface\_Spec.docx](output/ReadBridge_PlantLedger_Interface_Spec.docx) · Word document, 224 KB

ReadBridge\_PlantLedger\_Interface\_Spec.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ReadBridge_PlantLedger_Interface_Spec.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ReadBridge_PlantLedger_Interface_Spec.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Nicholas,
>
> The interface specification and the sample import file for 9/14 are ready. I checked the file against Corvane's written import rules, but it has not been loaded in PlantLedger. Sean's load will be the first real test.
>
> **How it connects:** ReadBridge writes a file every 2 minutes, and PlantLedger reads it with the Transaction Import you already have. That needs no license, no module and no program in between. A cart posts within about 8 minutes of the tunnel, in time for the manifest.
>
> **What the sample shows for 9/14**
> - 9 carts shipped with 1,130 tagged pieces, and 1 more cart is packed (144 pieces).
> - 896 soil pieces were counted, 96 new bath blankets went into service and 18 pieces were retired.
> - 15 of the day's 44 events are left out. Twelve are server messages and one is the Black Bayou shelf count. One is a cart run without a ticket, then rerun correctly. The last is a soil count with no stop.
> - 11 tags could not be counted. Three were on cart 127, which shipped on ticket 0041219, so those pieces are not billed.
>
> **Answers needed** (the build can start without them)
> 1. **Leilani:** are old-style IV gowns billed as the current IV gown? PlantLedger rejects the old code, so I used its listed replacement, at 0.58 instead of 0.54. That affects 9 gowns shipped on 9/14.
> 2. **Wanda:** whose soil was the 5:08 pm session on 9/14 (event 118241, 111 pieces)?
> 3. **Tuan:** what are the five tags that look like ours but aren't in the registry?
> 4. **Curtis:** can shipping reprint a manifest when a cart is pulled back and recounted? On 9/14, cart 205 left with 18 more pieces than the 13:40 manifest would have shown.
>
> **Watch for at go-live**
> - Anything keyed by hand during an outage must be closed in ReadBridge, or it bills twice.
> - A cart the door reader misses is never invoiced unless someone keys Ship Cart. The spec gives Curtis that check before each route closes.
> - The live job must send only events from 11/2 on, or the pilot history posts too.
>
> Setup dates between 9/29 and 11/2 are my proposals. I set the sample's header time to 9/14 at 21:00 to suit the reset test company. Section 11.2 lists six points the manuals don't settle, four for Sean and two for Ama.
>
> Files are in /work/output:
> - ReadBridge_PlantLedger_Interface_Spec.docx
> - PLTX_RFID_000001.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 8 minutes | 1 | 2 |
| Without it | 13 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the sample file from the raw reader data and every line matched. The specification is complete enough to build and test from. Its few slips are small: safe cart times appear in section 8, and staff know their own e-mail addresses.
- **13 minutes** (counts). The sample file matches the pilot day's reads exactly and the design follows both manuals. Three short gaps in the instructions could cause a phone call, a cart missing from the manifest, or a short linen count.
  - Add the e-mail addresses for the two daily 7:00 reports, copied from the billing write-up, so the ReadBridge builder need not call to ask. (4 minutes)
  - Change the plant manager's deadlines for fixing a cart with no ticket to 12:17 and 13:32, so the cart still appears on the delivery manifest. (3 minutes)
  - Tell the linen stores lead to wait for the daily tag list load before releasing held linen, and say who fixes an unknown retire reason. (6 minutes)
- **14 minutes**. The design is sound and the sample file matches the pilot day's reads exactly when recalculated. Three short instructions need correcting first, because people would follow them and miss a manifest, miscount linen or have to call.
  - Change the plant manager's deadlines for fixing a cart with no ticket to 12:17 and 13:32, so the cart still reaches the delivery manifest. (3 minutes)
  - Add the e-mail addresses for the two daily reports, taken from the supplied billing notes, so the builder can set them up without calling. (4 minutes)
  - Tell the linen stores lead to wait for the daily tag list load before releasing held linen, and say what to do about an unknown retire reason. (7 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plant manager is told to fix a cart with no ticket before 12:25 or 13:40, when the delivery manifest prints. Posting can take 8 minutes, so the safe limits are 12:17 and 13:32. A later fix can leave the cart off the manifest. *(reasoning or advice)*
2. For new or retired linen with unknown tags, the linen stores lead is told to correct the registry, then release. The corrected list loads only once a day, so he must wait for that load first. The row also gives no fix for an unknown retire reason. *(reasoning or advice)*
3. The ReadBridge builder must set up two daily e-mailed reports, but the specification gives no e-mail addresses. They were in the supplied files, and the request said she should not have to call for details. *(missing)*

Slips that would do no harm:

1. The appendix says the sample file's 21:00 header time is just after the day's last event. The last event was a server status message at 22:00; 21:00 only follows the last event that posts. The file still loads. *(fact or figure)*

The verdict: The sample file is correct: its counts, codes and totals match the pilot-day reads, and the specification is thorough enough to build from. Its weak spots are two staff instructions that leave out waiting time, and missing e-mail addresses for the daily reports.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | The sample file matches an independent rebuild from the raw events on every line, and the spec explains each conversion, hold and omission. | The sample file is right: every item count I rebuilt from the raw reader data matched, including recounted carts and old-style tags. | The sample file's counts all match the raw reads, including recounted carts, old tags, another laundry's linen and a cart pulled back. |
| What holds it back | Some staff instructions are loose: the cart-fix deadline ignores posting delay, the registry fix omits the daily load wait, and report e-mail addresses are missing. | The exception table gives Curtis cart-fix deadlines about eight minutes too late, and the report e-mail addresses are missing. | Some who-does-what instructions are loose: the no-ticket cart deadline is about eight minutes late, and the report e-mail addresses are missing. |
| Why this grade | The test file is right throughout, and the builders get nearly everything, including traps most would miss. The flaws are quick fixes: the safe cart times appear in section 8, and the addresses are one short question. | The import file should load and its counts are correct. The specification covers fields, timing, rejects, setup and tests in usable detail. The late deadlines and missing addresses are quick fixes, and most professionals would leave bigger gaps. | I recounted the pilot day and every quantity in the sample file matched. The specification is buildable and handles the hard cases most people miss. The late deadline and missing addresses are quick corrections. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I rebuilt the sample file from the raw reader data and every line matched. The specification covers everything asked, clearly enough to build from. The loose cart deadline is given correctly in its timing section; the other slips are harmless.
- **Nothing** (the middle answer). I rebuilt the sample file from the raw reader events and all 100 lines matched. The specification covers everything asked. Its slips are small, and the safe cart deadlines are already in its timing table.
- **Nothing**. I rebuilt the sample file from the raw pilot data and it matched on every line. Both suppliers can build from the specification. The loose cart deadline is covered by its own timing table, which gives the safe times.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. In the section 4 table, change the deadlines for fixing a cart with no ticket to 12:17 and 13:32, and match Curtis's queue-check instruction in the setup list.
- **8 minutes** (counts). In section 4's table, change the deadlines for fixing no-ticket carts to 12:17 and 13:32, matching section 8, and time Curtis's section 10 pre-manifest check to suit.
- **10 minutes**. In section 4's table, change Curtis's deadlines for fixing ticketless carts to 12:17 and 13:32, and time the section 10 pre-manifest queue check to allow for them.

### Confirmed mistakes

Mistakes that matter:

1. The plant manager is told to fix a cart with no ticket by 12:25 or 13:40, when the delivery manifests print. A fixed cart can take 8 minutes to post, so the safe deadlines are 12:17 and 13:32; later carts may miss the manifest. *(reasoning or advice)*

Slips that would do no harm:

1. One test says the held soil count 118241 will post if released with any test stop. The spec's own rule holds tagged linen on stops outside the three pilot customers, so the test works only with a pilot stop. *(does not work)*
2. The appendix says the sample file's 21:00 header time is just after the day's last event. The last event was a server message at 22:00; 21:00 is only after the last event that posts. Loading is not affected. *(fact or figure)*

The verdict: The sample file matches a full recount of the pilot day, and the specification is clear and complete enough to build from. Its main fault is telling the plant manager to fix unticketed carts by manifest print time, about 8 minutes too late.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | The sample file matches the pilot data and import rules, and the spec gives both vendors ready-to-build templates, code tables and expected totals. | The sample file matches an independent rebuild from the raw reads line for line, and the spec explains every conversion, hold and reject. | The sample file matches the raw tag reads on every event, and the specification is complete enough to build from without calling. |
| What holds it back | Curtis's deadline for fixing no-ticket carts is the manifest print time, ignoring the 8-minute posting delay, so late fixes could miss the manifest. | The plant manager's deadline for fixing ticketless carts is the manifest print time, ignoring the eight-minute posting delay shown later in the spec. | Curtis's deadlines for fixing carts with no ticket ignore the eight-minute posting delay, so a late fix could miss the delivery manifest. |
| Why this grade | Both vendors could build from this without calling. The test file's counts check out, and billing traps such as recounts, pulled-back carts and retired codes are handled. The one real error, a deadline about eight minutes late, is easily corrected. | The import file is correct in all 100 records, and both vendors could build from the spec without calling. It catches traps many would miss. One deadline is eight minutes late, but the timing table gives the right one. | I recounted the whole pilot day from the raw reads and every posted line matched. The specification handles the awkward cases most people miss. The wrong cart deadline is a quick fix, and the correct times appear in section 8. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted distinct EPCs per item for every pilot event (GRAI-96 decode, older-tag list, GWNIVS mapped to GOWNIV): every quantity in the CSV matches.
- Checked the file format against PL-74-TXI: 18 fields on all 100 TXN lines, plain ASCII, CR/LF, HDR and TRL right, quantity sum 2,479.
- Checked the required and empty fields for SR, CP, CS, CV, AJ and IJ: they match the manual's table.
- Checked the ship, void, replace and reship order for cart 205, and the A/R actions on carts 131, 109 and 205: they follow the manual's rules.
- Checked UTC to Central dates and times, including the 9/15 UTC events, and the 11/1 clock change and 06:00Z cutover: correct.
- Checked customer, work center, reason, item and cart codes against the master extract, read points and registry: all match.
- Counted the events: 44 in total, 29 sent and 15 left out. The reasons given for the ones left out hold up.
- Decoded the tags that could not be counted: 11, with prefixes 0851902 and 0194555 and five unlisted AD72140058 tags, as stated.
- Counted commas and field positions in the five record templates: each one gives 18 fields in the right places.
- Checked the totals in appendix A.2 and the message (1,130 shipped, 144 packed, 896 soil, 96 new, 18 retired, 9 old IV gowns, 18 extra pieces): all correct.
- Checked timing, acknowledgement, duplicate, hold and reject rules against both manuals and Leilani's write-up: consistent.
- Looked at page images 1 to 12 for unreadable or overlapping parts: none found. Page 13 was checked only in the text version.

Inspector 2:

- Rebuilt all item counts from the 44 raw events (distinct EPCs, GRAI-96 decode, older-tag list, GWNIVS to GOWNIV). Every item and quantity line in the CSV matches.
- Checked the CSV format: 100 TXN lines, 18 fields each, CR/LF, plain ASCII, trailer 100 / 2479. All correct.
- Checked transaction order and actions: 118216 sent as R after its held first pass, and cart 205 as CS, CV, CP R, CS. Both follow the PlantLedger rules.
- Checked UTC to Central time, the late-evening date rollover, the 11/1 clock change, the go-live cut-off of 06:00Z and the weekday dates. All correct.
- Checked the appendix totals: 1,130 shipped, 144 packed, 896 soil, 96 new, 18 retired, 15 events left out and 11 uncounted tags. All match my own count.
- Counted the commas in each record template against the 18-field layout. All put values in the right fields.
- Checked the code tables for read points, stops, asset types and retire reasons against the input files. All match.
- Compared the section 4 deadlines with the section 8 timing. They conflict for held carts.
- Compared the section 11.1 tests with the hold rules in 7.7. One test is worded too loosely.
- Looked at all 13 page images. Nothing is cut off, overlapping or unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Connection: ReadBridge export job writing PLTX\_RFID\_nnnnnn.csv to the PlantLedger Transaction Import folder, with the ack listener reading the ACK folder. REST (Connect) needs a new license, webhook needs a custom converter, direct database writes are unsupported. All needed conversions exist as ReadBridge export functions.
   - The work **agrees**
2. Event map: soil.session.closed = SR; pack.session.closed = CP (A, or R when supersedes is filled); portal.pass OUT = CS and IN = CV, cart only, no linen quantities; piece.retired = AJ with negative quantity; piece.commissioned = IJ. inventory.count and system.heartbeat do not post (no PlantLedger transaction). Untagged items stay keyed on Cart Entry.
   - The work **agrees**
3. Key conversions: EXT\_REF built from eventNo (for example RB118209) because the 36-character eventId exceeds C16; quantity = distinct EPCs per item, not tag rows; item from the older-tag list or from GRAI company prefix 0860331 plus asset type; GWNIVS (inactive) goes to GOWNIV; 10310 and 10311 both go to SPREAD; closedAt UTC to America/Chicago by named zone (9/14 is UTC-5, go-live 11/2 is UTC-6 as daylight time ends 11/1); stop barcode to CUST\_NO; ticket without the T; cart serial to C0nnn; TORN/STAINED/WORN = 31/32/33; RP01 SOIL1, RP02 PACK3, RP03 DOCK1, RP04 DOCK2, RP05 LINRM, HH01 SEWRM; USER\_ID RFIDSVC.
   - The work **agrees**
4. Timing: run the export on each event or every minute. With the fixed 5-minute pickup and up to 1 minute to acknowledge, a cart posts in about 6 to 7 minutes, inside the 15 to 20 minutes between the last cart off the line and the manifest print. Files wait in IN during the 23:30 to 00:20 stop.
   - The work **differs, and the work is right**: Exports every 2 minutes, so 8 minutes worst case. This still beats the 15 to 20 minute window.
5. Sample file, one record set per qualifying event: header company BPT, source RFID, file number 000001, version 74; 29 transactions (12 CP, 10 CS, 1 CV, 4 SR, 1 AJ, 1 IJ) in 100 TXN records; trailer count 100, quantity sum 2,479 (CP 1,505 + SR 896 + IJ 96 - AJ 18). Leaving out the superseded C0131 pass would be a different but workable choice if the spec says so (96 records, 2,344).
   - The work **agrees**
6. Final piece counts by cart: C0118 158, C0104 90, C0131 142 (re-run replaces 135), C0212 98, C0109 130, C0127 148, C0205 114 (96, shipped, voided, repacked, shipped again), C0115 130, C0122 120, C0136 144 (packed, not shipped). Total 1,274 packed, 1,130 shipped. Soil: 004120 361 + 116 = 477, 004135 222, 004162 197.
   - The work **agrees**
7. Left out: 118215 (cart 109 without a ticket, covered by re-run 118216 with ticket 0041215); 118241 (soil, 111 pieces, no stop scanned, held for Wanda Carroll); 118207 (shelf count); 12 heartbeats.
   - The work **agrees**
8. Tags not counted: 3 unregistered older-style tags on cart C0127 (118217) and 2 in Silver Lake soil (118244); 4 GRAI tags with another company's prefix 0851902 in Quiver River soil (118243); 2 retail SGTIN tags in Black Bayou soil (118239). Cart tags in the tag lists are also excluded from linen counts.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
