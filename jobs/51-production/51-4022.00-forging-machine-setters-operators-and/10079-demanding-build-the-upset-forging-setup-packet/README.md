# Build the upset forging setup packet

[All jobs](../../../README.md) › [Production](../../README.md) › [Forging Machine Setters, Operators, and Tenders, Metal and Plastic](../README.md) › demanding assignment for O\*NET task 10079

> **O\*NET task:** Read work orders or blueprints to determine specified tolerances and sequences of operations for machine setup.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a five-part irrigation gate work order and its drawings into forging machine setup sheets, a cut list, a run order and a one-page purchasing memo. |
|:---|:---|
| Employer (invented) | Rock Creek Upset & Forge, Twin Falls, ID |
| To hand over | Excel setup workbook and one-page Word memo |
| Time a person needs from scratch | **15 hours** (three estimates: 15, 15, 16) |
| Left for a person after the AI | **57 minutes**, so 93.7% of a person's time is saved (three judges: 45 minutes, 57 minutes, 68 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Wed Oct 14, between meetings
>
> You're taking over WO 26-118 from me. I'm at the bank with Janice till noon and then gone through the 30th, no phone, so here's the whole thing.
>
> It's the Cedar Draw Irrigation District shutdown job. Five parts, all upset work, five different bars. I opened the traveler and pencilled some machines and tooling on it, then ran out of day. District drawings, tooling register, machine cards, the bar count, mill certs, the crew board, our practice sheet, Teresa's email about dates and last year's anchor job are all in the folder.
>
> Two things:
>
> 1. **Setup packet, one Excel workbook.** Frank starts on this Wednesday the 28th and nobody will be here to answer questions, so he has to be able to stand at the machine with it. I need:
>    - A setup sheet for each of the five parts. Forged sizes with limits, machine, which end goes first, every hit in order with station, insert, header, stop and size after the hit, heat range, how it cools, what to check. Say why you picked the machine and tooling. Frank always asks.
>    - Your gather figures on their own tab, live formulas, so he can put in a different bar mike and get a new stop.
>    - A cut list, bar by bar, with heat numbers.
>    - Run order against the crew board, with hours, through to the truck for each part.
>    - If the tool room has to make anything, the size you want cut.
>
> 2. **Memo to Janice, Word, one page.** What she has to buy, decide or tell Teresa, by what date, and what happens if she doesn't. She signs POs Friday morning and then she's out too, so anything that has to be ordered has to be in there. She isn't a setter. Keep the die talk short.
>
> Everything Cedar Draw wants on the Nov 3 truck has to be on the Nov 3 truck. After that use your judgment on what goes when.
>
> Sorry to dump it on you.
>
> Dylan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CDID-2601\_drawings\_revB.pdf](inputs/CDID-2601_drawings_revB.pdf) · PDF, 19 KB
- [RE\_PO\_CD-4471\_what\_we\_need\_when.eml](inputs/RE_PO_CD-4471_what_we_need_when.eml) · email, 2 KB
- [WO\_25-097\_setup\_and\_run\_log.xlsx](inputs/WO_25-097_setup_and_run_log.xlsx) · Excel workbook, 9 KB
- [WO\_26-118\_traveler.pdf](inputs/WO_26-118_traveler.pdf) · PDF, 13 KB
- [bar\_rack\_count\_2026-10-13.csv](inputs/bar_rack_count_2026-10-13.csv) · CSV table, 2 KB
- [crew\_board\_oct-nov\_2026.xlsx](inputs/crew_board_oct-nov_2026.xlsx) · Excel workbook, 6 KB
- [machine\_cards.pdf](inputs/machine_cards.pdf) · PDF, 5 KB
- [mill\_certs\_26-118.pdf](inputs/mill_certs_26-118.pdf) · PDF, 9 KB
- [shop\_practice\_upset\_work.docx](inputs/shop_practice_upset_work.docx) · Word document, 37 KB
- [tooling\_register.xlsx](inputs/tooling_register.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WO\_26-118\_memo\_to\_Janice.docx](output/WO_26-118_memo_to_Janice.docx) · Word document, 38 KB
- [WO\_26-118\_setup\_packet.xlsx](output/WO_26-118_setup_packet.xlsx) · Excel workbook, 287 KB

WO\_26-118\_memo\_to\_Janice.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WO_26-118_memo_to_Janice.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dylan,
>
> The setup packet (Excel) and Janice's memo (Word, one page) are done. All 8 stems and 12 links can make the Nov 3 truck, but the stems have to be in Boise by 4:00 on Wednesday the 28th. They have to be annealed, and a later drop comes back after the truck leaves. They get back Monday night.
>
> **What I changed from your pencil**
> - **Lift stem:** moved to U-3. The head in 304 is about 265 tons, and U-2 is rated 225. The thread end would fold in G-07 in one hit, so it needs a new first gather, G-18. The header is H-19, because H-18 comes out small.
> - **Rack C-2 is 303, not 304.** The mill cert says so. That leaves steel for eight stems, one to section and no spare, so Teresa's ninth is a no for now.
> - **Link, second end:** R-03. The large head won't go in R-02.
> - **Anchors:** the laps came from G-14, not cold bars. It lapped 18 of 27; G-12 lapped none of 17, some of them at the same heat. Use G-12, H-31, an 8-9/16 stop and 2,200 F.
> - **Latch pin:** needs a second gather. G-04 is split, so it needs a new insert, G-19.
> - **Cooling:** stems go in the water tank, not the box. Tension rods go on the rack, because they're longer than the box.
>
> **Needs to move this week**
> - **Sergio:** he should start G-18 tomorrow, on the only blank we have. Sizes are on the Tool room tab.
> - **Janice, Friday:** she signs for the Boise heat treat and a \$1,140 die blank for the latch pins. I also asked her to have Boise Basin swap the 303 for one bar of real 304. Nothing in the folder gives a heat treat price, so she has to call for one.
>
> **Where I'm least sure**
> - **Tension rods:** 3 percent looks thin on those ends. Frank saws one, proves it, then saws the rest.
> - **304 figures:** the tonnage, shrink and all the temperatures are standard forging numbers, not ours.
> - **G-12 punch:** its length isn't on the register. It has to be tried before the 28th and may need a spacer for the links.
> - **Sawing:** stem and link blanks have to be cut by Tuesday the 27th, and the board shows no time for it.
>
> Anchors run Nov 9, after the clutch, and go on the Nov 13 truck. I left "Set by" blank on the setup sheets.
>
> Files are in output/:
> - WO_26-118_setup_packet.xlsx
> - WO_26-118_memo_to_Janice.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 57 minutes | 5 | 1 |
| Without it | 30 minutes | 4 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. Machines, tooling, steel and dates are soundly worked out, and the memo is clear. Two small gaps could still cost the November 3 truck, and nobody will be there to ask. Both are quick additions.
  - Add to the link sheet the gap between heads to expect while links are still hot, so short ones are caught and remade before the machine stops Thursday. (15 minutes)
  - Name who saws the lift stem and link blanks by Tuesday October 27, and add that to Janice's memo so she settles it before she leaves. (10 minutes)
- **30 minutes** (counts). The machine, tooling, steel and schedule choices are sound and clearly explained. But nobody is assigned to saw the first blanks, and two link instructions could cost the November 3 truck when nobody is there to ask.
  - Add to Janice's memo, and match in the packet, a named person to measure and saw the stem and link blanks by Tuesday October 27. (10 minutes)
  - Give Frank a safe hot measurement for the links, so any that will shrink too short are caught and remade before the machine goes down Thursday. (15 minutes)
  - Correct the late-machine backup plan: the tooling change for the links must be done Wednesday, because Thursday morning is too short for everything. (5 minutes)
- **40 minutes**. The tooling, purchases, cut list and schedule are sound and catch serious traps in the job. Three small gaps could still cost the November 3 truck, and nobody will be there to ask.
  - Add a line to Janice's memo asking her to name who saws the stem and link blanks by Tuesday October 27, and match it in the packet. (10 minutes)
  - Give the link sheet a hot measurement limit, or a way to cool and check links Thursday morning, so short ones are caught before the machine goes down. (20 minutes)
  - Correct the late-machine backup plan: the link tooling must go in Wednesday afternoon, because the links cannot be finished Thursday by 11:30 otherwise. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The link sheet wants every link gauged before the machine goes down Thursday, but the links are still hot and boxed until Friday. Only cold limits are given. A link that will shrink too short could pass, and be found too late to remake. *(reasoning or advice)*
2. The tension rod sheet promises ends 5.00 to 5.25 inches long and the figures tab says OK. Its own note expects about 4.9, below the 5.00 minimum. The starting stop and cut length should have allowed more steel. *(fact or figure)*
3. The backup plan for a late machine says to run the links Thursday by 11:30. By the packet's own hours they need 4.8 hours and only 4.5 are available, so the tooling change has to be done Wednesday. *(reasoning or advice)*
4. Stem and link blanks must be sawn by Tuesday October 27, while the crew is on another job. The packet leaves open who does it, and the memo never asks Janice to settle it before she leaves. *(missing)*

The verdict: The tooling, machine choices, steel check, schedule and purchase requests are sound, and they correct the pencilled errors. The weak spots are checking links while hot, a rod setting its own note expects to run short, a backup plan that does not fit, and unassigned sawing.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | It catches the mislabeled stainless, wrong machine and bad pencilled tooling, then gives Frank clear sheets with reasons and a plan that makes November 3. | It catches the costly traps in the pencilled plan: wrong stainless, overloaded machine, lap-causing insert, missing tools and the single workable Boise heat-treat date. | It catches the costly traps in the pencilled plan: wrong steel on the rack, overloaded machine, fold-prone tooling and the single workable heat-treat drop date. |
| What holds it back | Links are to be checked while still hot using cold limits only, so short ones could be found after the machine is down. | The link gauging plan gives only cold limits while links are hot or boxed, so short ones could surface after the machine is down. | Links are to be gauged while still hot using cold limits only, so a short one could surface after the machine is down. |
| Why this grade | It finds nearly every trap in the job and gives the operator and office manager usable instructions. The hot-link check, short rod allowance and unassigned sawing are real gaps, but most setters would miss more. | Frank can run all five parts from it and Janice knows what to sign. Most setters would miss at least one trap it catches. The link gauging, rod length and sawing gaps are real but fixable on the floor. | Frank could run all five parts from it, and Janice gets a clear one-page list. It fixes errors many setters would miss. The link gauging, rod length and sawing gaps are real but mostly flagged or recoverable. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The machine choices, tooling, steel and schedule are sound and well explained. But nobody is assigned to saw the urgent blanks, the link blanks are slightly short, and two customer requirements lack a usable check at the machine.
  - Add a line to Janice's memo asking her to assign someone to saw the stem and link blanks by October 27, and say the stems miss the truck otherwise. (8 minutes)
  - Lengthen the link blank by about a sixteenth to an eighth of an inch, and correct the cut list and second-end stop note, so the small head has enough steel. (15 minutes)
  - Give the link sheet a hot measurement for the 5.00 gap, so bad links are caught Thursday morning while the machine can still make replacements. (10 minutes)
  - Add the required rounded corner under the heads, .12 to .19, to the four headed parts' setup sheets, with an instruction to check the tooling and first piece. (12 minutes)
- **57 minutes** (counts). The machine choices, tooling, schedule and purchases are sound and clearly explained. A few gaps could cost parts or the November 3 truck, and nobody will be there to answer Frank's questions, so fix them first.
  - Add a line to Janice's memo asking her to assign someone to saw the stem and link blanks by October 27, keeping it to one page. (8 minutes)
  - Lengthen the link blank by about .08 inch so the second head has enough steel, then correct the stop note and check the cut list still fits the bar. (15 minutes)
  - Give the link sheet a hot measurement for the 5.00 gap, so short links are caught and replaced before the machine goes down Thursday. (10 minutes)
  - Add the required .12 to .19 rounded corner under the head to the four headed-part sheets, with an instruction to check tooling and setup piece. (12 minutes)
  - Set the tension rod steel allowance to the 6 percent the sheet itself expects to need, and correct the typed stick-out, heating length and related notes. (12 minutes)
- **68 minutes**. The machines, tooling, steel and schedule are soundly chosen, and serious errors in the pencilled plan were caught. A few gaps could still cost the November 3 truck or get parts rejected, with nobody around to ask.
  - Add to Janice's memo that she must assign someone to saw the stem and link blanks by October 27, because the schedule has no time for it. (8 minutes)
  - Give the links a hot measurement for the critical 5.00 gap, so bad ones are caught and replaced before the machine goes down Thursday, with a cold recheck afterwards. (20 minutes)
  - Lengthen the link blank slightly so the second head has enough steel, and make the stop, cut length, cut list and note agree. (20 minutes)
  - Add the required rounded corner under every head to the four headed-part sheets, with a check of the tool edges and the first piece. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The link sheet says to gauge every link before the machine goes down Thursday at 11:30, but also to cool them slowly overnight. It gives no hot measurement for the critical 5.00 gap, so undersize links could be found too late to replace. *(missing)*
2. The link's second-end stop is printed as 2-9/16, but with the first head seated as instructed only about 2-1/2 of bar sticks out. The blank is cut about .08 short, leaving almost no spare steel to fill the small head. *(fact or figure)*
3. The tension rod sheet promises ends 5.00 to 5.25 long and the figures tab says OK, yet its own note expects about 4.9, under the minimum. The OK check never tests whether there is enough steel. *(reasoning or advice)*
4. The drawings require a rounded corner of .12 to .19 under every head, and the customer will accept no exceptions. The setup sheets never list it or tell the setter to check it. *(missing)*
5. Stem and link blanks must be sawn by October 27, and the packet admits the schedule has no time for it. The memo never asks Janice to assign anyone, though late blanks would make the stems miss the truck. *(missing)*

Slips that would do no harm:

1. If the setter raises the rod allowance to 6 percent as told, the stop changes but the typed notes do not. They still say 13/16 sticks out, when it would be 1-1/4, and give the old heating length. *(does not work)*

The verdict: A strong packet: machines, tooling, steel, schedule and purchases are right, and it catches the wrong stainless and the true cause of last year's folds. The link and tension rod sheets contradict themselves, and a required corner radius and a sawing assignment are missing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | It catches the wrong stainless, overloaded machine, lap-causing insert, split tool and single workable Boise heat-treat drop, then plans the job around them. | It catches the job's costly traps: mislabelled 303 bar, overloaded machine, lapping insert, missing gathers, and the single Boise drop that makes the truck. | It catches the costly traps: wrong stainless in the rack, too small a machine, last year's lap cause, and the only Boise drop that works. |
| What holds it back | Links must be gauged before Thursday's shutdown while still cooling, with no hot size given, and the memo never asks Janice to assign sawing. | It omits the required corner radius under the heads, gives no hot gauge size for links, and never asks Janice to assign the sawing. | Links can be found undersize after the machine goes down, and nobody is asked to saw the first blanks in time. |
| Why this grade | Frank could run from this, and it corrects pencilled choices that would have scrapped parts or missed the truck. The gaps are real, but setup-piece checks, spare link blanks and stated warnings would catch most of them. | Frank could run all five parts from this, and Janice knows what to sign and when. It corrects serious pencilled errors many setters would miss. The gaps are real but mostly caught by setup pieces and spare blanks. | The setups, tooling orders and dates hold together and protect the November 3 truck. The flaws, such as no hot link gauge, thin rod stock and unassigned sawing, are real but mostly flagged or recoverable. Most setters would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out stock, stops and cut lengths for all five parts from the drawings, the miked bars and the 3 percent rule: all match the packet, except the link second end, which ignores the 5.08 seat in R-03
- Tonnage, header travel, die clearance and the 3 / 1.5 / 1.0 upsetting limits: machine and insert choices hold (U-3 for stems, links and anchors; G-18 and G-19 needed)
- Shrink from the 25-097 log (4.50 header to 4.43 head): H-19, H-25, H-17, H-31 and H-27 all land inside limits
- Run log counts (18 of 27 laps in G-14, 0 of 17 in G-12, 7 of those at 2,168 to 2,208 F): correct
- Mill certs against the rack count: C-2 is S30300, correctly pulled; the other heats match
- Cut list: bar yields, kerf, crop, piece counts and heat numbers are correct
- Run order against the crew board, Boise turnaround, die blank lead time (Nov 6) and latest order date (Oct 23): correct
- Changed all the bar mikes and recalculated: stops, cut lengths, setup sheets and cut list all update
- Changed the rod allowance to 6 percent as the rod sheet directs: stop goes to 13-3/4, but the typed notes and heat length do not change
- Looked at the memo page, several setup sheet pages, the cut list, the first run order page and the tool room pages: readable, and the memo is one page

Inspector 2:

- Refigured all seven gathers from nominal forged size + 3% on the miked bar: 10.43, 3.72, 13.33, 5.91, 2.54, 8.59 and 12.56 in. All match the packet's stops to the nearest 1/16.
- Checked the buckling limits (3 dia, 1.5x cavity, 1 dia sticking out) for every insert. G-18/G-07, G-05/G-06, G-12 and G-03/G-19 all pass. The pencilled G-07, G-14 and G-03-to-H-27 fail, as the packet says.
- Checked tonnage against the machine cards: stem head about 265 tons at 37.5, link 276, anchor 398, pin 148, rod 78. Machine choices hold.
- Checked header and cavity sizes with shrink against the drawing limits. H-19, H-25, H-17, H-31, H-27, G-06 and G-07 all land inside.
- Checked R-03 pocket and seat for the link's second end. The 3.90 pocket takes the 3.75 head, and the 5.080 seat gives 5.00 cold.
- Counted the 25-097 log: G-14 lapped 18 of 27 (13 of 19 at 2,200, 5 of 8 at 2,330) and G-12 lapped 0 of 17. This matches the packet.
- Read the mill certs: heat 52N881 is S30300 with .312 S, and 7K2216 is S30400. The packet is right to pull C-2.
- Refigured the cut list for counts, kerf, crop and heats. All blanks fit and the counts are right, setup and section pieces included.
- Changed the bar mikes and the rod allowance and recalculated. Stops, cut lengths and cut list all followed with no errors.
- Checked the run order against the crew board, practice-sheet rates, Boise turnaround, blank lead time and Veterans Day. Hours and dates hold.
- Checked the memo for one page, dates, \$1,140, about 310 lb and 15 working days to Nov 6. All correct.
- Searched every tab and the printed packet for the under-head fillet called out on the drawings. It is not there.
- Worked out the run-out volume on the tension rod end at 3% stock. Full diameter comes to about 4.93 to 4.94 in., under the 5.00 minimum.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RULES OF UPSETTING (standard trade knowledge, deliberately not in the files; d = bar diameter). (1) Bar standing unsupported can be upset in one hit only up to about 3d; many shops use 2.5d. (2) A longer length can be upset in one hit if the cavity is no more than 1.5d in diameter. (3) In that case no more than about 1d of bar may stand outside the cavity. After a gather, the gathered diameter becomes the new d and the rules apply again. GATHER LENGTH = 1.03 x thickness x (head dia / miked bar dia)^2. STEM: bar 1.498. Thread end 1.87 x 6.50: 10.43 in. (6.96d), upset ratio 1.25, one hit; cavity depth needed 10.43 - 1.50 = 8.9 or more; G-07 at 6.75 leaves 3.68 (2.5d). Cavity 1.905 gives 1.87 cold. Head 3.00 x .90: 3.72 in. (2.48d), one hit, PG-150 + H-19, U-3. Either end may go first. Cut 76.15. ROD: bar 1.240. Each end 1.995 x 5.00: 13.33 in. (10.75d), ratio 1.61. G-05: ratio 1.46, .83 in. outside; gathered end about 1.78 dia x 6.4 long. G-06: ratio about 1.12 on the gathered end, about .9 in. outside. U-2 (about 78 tons) or U-3. Cut 114.66. LINK: bar 1.750. Large head 5.91 in. (3.38d), gathered in G-12 to about 2.52 dia x 2.85, then H-25; 276 tons, so U-3. Small head 2.54 in. (1.45d), one hit. Seat 5.080 gives 5.00 to 5.08 cold; R-04 at 5.000 can give as little as 4.92, which is scrap. All three stations fit one block. Cut 13.46. ANCHOR: bar 1.742. 8.59 in. (4.93d). G-12: ratio 1.47, 1.59 in. outside (.91d), gathered to about 2.52 x 4.1, then PG-175 + H-31; 398 tons, so U-3. G-14: ratio 1.58, 2.34 in. outside (1.34d). Last year's 8-1/4 stop was also short for a full 4.50 head. Log totals: G-14 18 laps in 27 (13 of 19 at about 2165-2222 F, 5 of 8 at about 2301-2336 F); G-12 0 in 17 (8 hot, 9 falling to about 2168 F). Cut 44.59. PIN: bar .996. 12.56 in. (12.6d). G-03: ratio 1.47, .56 in. outside, gathered to about 1.45 x 5.96 (4.1 diameters). New insert, for example 2.06 cavity x 5 deep, gathers to about 2.03 x 3.0 (1.5 diameters). Then PG-100 + H-27. 148 tons, U-2 or U-3. Cut 21.06. COLD SIZE = tool size / 1.0156 (carbon and alloy) or about /1.018-1.02 (304): 4.500 gives 4.43, 4.562 gives 4.49, 3.750 gives 3.69, 3.812 gives 3.75, 2.750 gives 2.71, 2.797 gives 2.75, 3.000 gives 2.95, 3.047 gives 2.99. Every smaller header of a pair falls under the low limit. SCHEDULE: Sergio bores BL-1 (1.5 days) on any open day before Oct 28. Wed Oct 28: stems 2.0 + 20 ends / 8 = 4.5 h on U-3, then Boise by 4:00; ready Mon Nov 2 at 4:00 p.m. Links 2.0 + 28/10 = 4.8 h, Wed afternoon to Thu morning. Anchors on the same block .75 + 22/10 = 2.95 h. Total 12.25 h against 12.5 h available on U-3; with a separate anchor setup it would be 13.5 h and would not fit. Because there is almost no slack, holding the anchors until Nov 9-12 (4.2 h, due Dec 4) is equally acceptable. Running links before stems misses the Boise drop. Rods 2.0 + 28/12 = 4.3 h on U-2, Oct 30, for Nov 13. Pins 2.0 + 26/15 = 3.7 h, Nov 10 to 12, for Nov 20. MEMO: second blank pair PO by Fri Oct 16 (\$1,140, 15 working days, so Nov 6), otherwise pins miss Nov 20; Gem State PO and a driver Oct 28; heat 52N881 back to Boise Basin Metals as the wrong grade; tell Teresa eight stems and no spare. If replacement 304 is bought for a later spare, note 7 means a new heat also needs its own test piece. ALTERNATIVES: link gather is fine in any order of stations so long as the large head goes first. A worker who uses tag bar sizes instead of miked sizes lands within 2 percent and should not be marked down in c2. Rounding stops to the nearest 1/16 or slightly up is correct.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Stem thread end (drawing sheet 2, traveler, tooling register). The pencilled G-07 has the right diameter and looks long enough for a 6.5 in. upset, but the cavity must hold the 10.4 in. of starting bar less about one diameter. The professional keeps one hit and orders a deeper cavity.
- One blank, two needs (register Blanks sheet, crew board, customer email). The stem and the latch pin each need an insert that does not exist. The stem is due Nov 3 and gets the blank. A second is ordered Friday Oct 16, arrives Nov 6, is bored Nov 9-10, and the pins still make Nov 20.
- Latch pin pencilled as two hits (traveler). 12.6 diameters of stock cannot reach the head in two hits. A second gather is needed and the old one, G-04, is scrapped (register).
- Link sequence (drawing sheet 4, register). Small head first with R-02 looks natural but rules out the straight-bore gather insert. Large head must go first, then R-03 with its bigger pocket.
- Anchor laps (last year's run log, traveler). Heat was raised at piece 20 and the insert changed at piece 28, and the operator credited the heat. Pieces 20-27 hot still lapped and pieces 36-44 cooler did not. The insert was the cause.
- Shrink (register gives cold die sizes; drawings give cold part sizes). Headers cut to the print size make undersize heads. The files do not state the shrink rule, though last year's 4.43 heads from a 4.500 header show it.
- Stainless (machine card, shop practice, certs, rack count, drawing note 8). The shop tonnage figure is for carbon and alloy only. Two of five bars tagged 304 are 303. Box cooling spoils corrosion resistance. The anneal turnaround forces stems to run first on Oct 28, and the spare stem is given up.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Setup sheets give the right forged sizes and limits for all five parts, with machining stock added. | Forged sizes (cold, in.): stem thread end 1.87 dia (1.84-1.93) x 6.50 long (to 6.75), stem head 3.00 dia (2.97-3.06) x .90 (.87-.96); rod ends 1.995 dia (about 1.965-2.055) x 5.00 (to 5.25); link heads 3.75 (3.72-3.81) x 1.25 and 2.75 (2.72-2.81) x 1.00, with 5.00 +.12/-.00 between heads; anchor head 4.50 (4.47-4.56) x 1.25 (1.22-1.31); pin head 2.75 (2.72-2.81) x 1.60 (1.57-1.66), pin shank 8.50. Rounding of .01 is fine. One slip on a limit is allowed. |
| c2 | 8 | Gather lengths (stops) for the seven different upset ends are right within about 4 percent. | Stock lengths from 1.03 x head volume / miked bar area: stem thread end 10.43; stem head 3.72; rod ends 13.33 (13.4 if 2.00 dia used); link large head 5.91; link small head 2.54; anchor 8.59; pin 12.56. At least six of these seven are within 4 percent, and the gather tab uses live formulas in which changing the bar diameter changes the stop. |
| c3 | 9 | Stem thread end: one hit, G-07 rejected as too shallow, and a deeper insert sized for the blank. | States that the 10.4 in. of stock (about 7 bar diameters) can be upset in ONE hit because the upset is only about 1.25 times the bar (under 1.5), but that no more than about one bar diameter may stand outside the cavity. G-07 is 6.75 deep, leaving about 3.7 in. (2.5 diameters) outside, so it is rejected. Orders the one blank, BL-1, bored for 1-1/2 bar with cavity 1.89-1.94 dia and at least 8.9 deep (9 to 12 in. is fine). |
| c4 | 6 | Tension rod: two hits per end, gather in G-05 and then finish in G-06. | Both ends: hit 1 in G-05 (1.812 x 12.5, 1.45 times the bar, under one diameter outside), hit 2 in G-06 (2.031 x 5.5). Explains that one hit straight to 2.00 is not allowed because 2.00 is 1.6 times the bar, or that G-09 at 1.969 is also over 1.5 times the bar. |
| c5 | 9 | Stoplog link: large head first with a gather hit, then small head in relieved grip R-03. | Order is large head FIRST: gather in G-12, finish in PG-175 with H-25, then small head in one hit in R-03 (pocket 3.90, seat 5.080) with H-17. Reason given: the large head needs 3.4 diameters of stock, over the 3-diameter limit, so it needs a gather; the gather insert is a straight bore, so a piece with a small head already on it, only 5 in. away, will not lie in it. R-02 is rejected because its 2.90 pocket will not take the 3.75 head. |
| c6 | 9 | Anchor rod: last year's laps are traced to gather insert G-14, not to cold bars, and G-12 is used. | Uses G-12 then PG-175, stop about 8-9/16 to 8-5/8, and does not raise the furnace to 2400. Cites the run log: G-14 lapped 18 of 27 pieces, including 5 of 8 after the furnace was turned up; G-12 lapped 0 of 17, including the last six at about 2168-2208 F after the burner failed. Explains why G-14 fails: cavity about 1.57 times the bar (over 1.5) and/or too much bar outside (about 2.3 in., 1.3 diameters). |
| c7 | 8 | Latch pin: three hits, with the missing second gather insert spotted, sized and ordered. | Sees that after G-03 (1.469 dia) the gathered end is still about 6 in. long, about 4 diameters, so going straight to the 2.75 head will fold. Adds a second gather, cavity about 1.7-2.17 dia (best near 2.0-2.1) and at least 4.5 deep, for 1 in. bar. Notes that G-04, which did this, is scrapped. Orders a second blank (about \$1,140) so it can be bored by about Nov 10 for the Nov 20 truck, because the only blank in stock goes to the stems. |
| c8 | 8 | Headers are chosen so that heads measure within limits after the steel shrinks on cooling. | Picks the larger of each pair: H-19 (3.047) stem, H-25 (3.812) and H-17 (2.797) link, H-31 (4.562) anchor, H-27 (2.797 x 1.63) pin. States or clearly uses a hot-to-cold shrink of about 1.5 percent (3/16 in. per foot), more for stainless. Supporting evidence, not required: last year's 4.500 header gave 4.43 heads, which the District will not accept again. |
| c9 | 6 | Stem is moved from U-2 to U-3 because 304 stainless needs far more force than carbon steel. | Runs at least the stem HEAD on U-3. Reason: the shop figure gives 7.07 sq in. x 25 = 177 tons, which looks safe on the 225-ton U-2, but 304 is about 1.5 to 2 times as stiff hot, so about 265-350 tons. Running the thread end on U-2 would be acceptable. |
| c10 | 8 | Heat 52N881 bars are rejected and the stem count is worked out from the three good bars. | Finds from the cert that heat 52N881 is type 303 (UNS S30300, sulfur .312 percent), not 304: it splits when hot upset and is not the steel ordered. Uses only heat 7K2216: 3 bars x 3 = 9 pieces = 8 to ship plus 1 test piece. Concludes there is no ninth stem to ship and no stainless to scrap, and the memo tells Janice, for Teresa and for the supplier. |
| c11 | 6 | Heat ranges suit each steel, and stainless is not slow-cooled in the vermiculite box. | Top heat no higher than about 2350 F for A36, 2300 for 1045, 2250-2300 for 4140 and 2300 for 304, with a stop-hitting figure in the region of 1600-1850 F (1700 or more for 304). 304 is water quenched straight from the machine, not box cooled. 4140 is box or slow cooled and never quenched from the machine. Small differences between published tables are fine. |
| c12 | 6 | Stems run first on Oct 28, then get a full solution anneal before the Nov 3 truck. | Recognises that heating only the ends leaves part of the stem un-annealed (sensitised, prone to corrosion in water), so drawing note 8 calls for a solution anneal after forging. Runs stems first on Wed Oct 28 (about 4.5 h), drops them at Gem State in Boise by 4:00 that day, ready 4:00 p.m. Mon Nov 2, on the 10:00 a.m. truck Nov 3. The memo asks for the PO and a driver. |
| c13 | 5 | Cut list shows the right piece counts, cut lengths and heats, including setup and test pieces. | Stem 9 of heat 7K2216 plus 1 setup piece in 1018 at about 76.15 (3 to a bar). Rod 14 at about 114.7 (2 to a bar, 7 bars). Link 14 at about 13.46 (1 bar). Anchor 22 at about 44.6 (5 to a bar, all from heat 45581). Pin 26 at about 21.06 (11 to a bar, 3 bars). Anchors cut partly from the old heat 43906 are right only if a second test piece is added. |
| c14 | 5 | Run order fits the crew board with hours, and Frank and Janice could act on the papers without asking. | Links also finish on U-3 before 11:30 on Oct 29 (about 4.8 h). Anchors either follow the links on the shared block (about 2.95 h, finishing with minutes to spare) or wait for Nov 9 or later. Rods run on U-2 about Oct 30 and pins about Nov 10-12. Setup sheets read one part to a sheet, hit by hit. The memo is one page in plain words with dates. |

Fatal mistakes:

- Stems are cut from heat 52N881 (type 303) and planned for shipment.
- The plan leaves the stems or the links off the Nov 3 truck, for example by giving the only blank insert to the latch pins or scheduling links after U-3 goes down.
- There are no usable setup sheets: hits, inserts or stops are missing for most of the five parts.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
