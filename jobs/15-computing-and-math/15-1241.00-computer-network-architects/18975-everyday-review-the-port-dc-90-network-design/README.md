# Review the Port DC 90% network design

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18975

> **O\*NET task:** Evaluate network designs to determine whether customer requirements are met efficiently and effectively.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check an integrator's network design for a new foodservice warehouse against 29 written requirements, then record findings, costs, order decisions and a letter back to the integrator. |
|:---|:---|
| Employer (invented) | Pruitt-Delmar Foodservice, Inc., Little Rock, AR |
| To hand over | Completed design review workbook (xlsx) and one-page letter to the integrator (docx) |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **20 minutes**, so 98.1% of a person's time is saved (three judges: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Chat: Bernice Salazar, Kavita Sullivan, you**  
> Friday, December 11, 2026
>
> **Bernice Salazar** 9:14 AM  
> morning! Big Maumelle's 90% design for the Port DC network landed Tuesday and you're the lucky reviewer 🙂 need you to check it against our requirements doc (v1.3) and tell me if it really does what we asked
>
> **Bernice Salazar** 9:15 AM  
> all in the folder: requirements, their narrative + drawing, the schedules, the quote, Josiah's cover email, and a blank NA-104
>
> **Kavita Sullivan** 9:18 AM  
> fwiw ops signed off on v1.3, so device counts and traffic numbers are final. and the cap is the cap 😅
>
> **Bernice Salazar** 9:21 AM  
> yep. so two things back from me please:
>
> 1. the NA-104 filled in (xlsx). every requirement gets a status with the numbers behind it, then your comments to the integrator. put your calcs on extra tabs so Josiah can follow them
> 2. a one-page letter to Josiah for my signature (docx) with our decision and what has to change
>
> **Bernice Salazar** 9:23 AM  
> don't only look for where they're short. if they've sold us more than we need, call it out too. price the changes off the adds/deducts and circuits tabs so we can see where we end up against the cap
>
> **Kavita Sullivan** 9:25 AM  
> and can I still release the PO on the 21st? if only part of it can go, I need to know which quote lines go and which wait, and how long the waiting ones can wait before we miss March 1
>
> **Bernice Salazar** 9:26 AM  
> ^ that goes on the NA-104 cover page. end of day Wednesday the 16th works, I'll send it all to Josiah Thursday. thanks!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-12-08\_BMT\_90pct\_transmittal.eml](inputs/2026-12-08_BMT_90pct_transmittal.eml) · email, 2 KB
- [BMT\_Quote\_Q26-1187.xlsx](inputs/BMT_Quote_Q26-1187.xlsx) · Excel workbook, 14 KB
- [NA-104\_Design\_Review\_Form.xlsx](inputs/NA-104_Design_Review_Form.xlsx) · Excel workbook, 10 KB
- [PortDC\_90pct\_Design\_Narrative\_RevC.pdf](inputs/PortDC_90pct_Design_Narrative_RevC.pdf) · PDF, 344 KB
- [PortDC\_90pct\_Schedules\_RevC.xlsx](inputs/PortDC_90pct_Schedules_RevC.xlsx) · Excel workbook, 52 KB
- [PortDC\_Network\_Requirements\_v1.3.docx](inputs/PortDC_Network_Requirements_v1.3.docx) · Word document, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Letter\_to\_BMT\_PortDC\_90pct\_Review.docx](output/Letter_to_BMT_PortDC_90pct_Review.docx) · Word document, 38 KB
- [NA-104\_PortDC\_90pct\_RevC.xlsx](output/NA-104_PortDC_90pct_RevC.xlsx) · Excel workbook, 117 KB

Letter\_to\_BMT\_PortDC\_90pct\_Review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_to_BMT_PortDC_90pct_Review.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Bernice, Kavita: I've filled in the NA-104 and written the one-page letter to Josiah, dated Thursday the 17th for Bernice's signature. The design doesn't fully do what we asked, so the decision is **C, revise and resubmit**. Of 29 requirements, 18 are met, 9 partly met, 1 not met and 1 not addressed.
>
> **Must change before the affected items are ordered**
> 1. The freezer APs are rated to -4 F, but the freezer drops to -20 F.
> 2. The IDF-4 switches can't carry their power load plus 20% if one power supply fails.
> 3. The IDF-4 UPS runs 15.8 minutes at full load, not 20. IDF-5 drops to 19 once the freezer APs change.
> 4. Six IDF-5 cable runs are over 295 ft. Moving IDF-5 about 75 ft north fixes them.
> 5. The backup circuit is far too small. It needs 218 Mbps each way and they quoted 100 down, 20 up.
> 6. There is no way to reach the MDF consoles when both circuits are down.
>
> Four more misses are corrected at no cost.
>
> **More than we need:** the 2 Gbps primary circuit (1 Gbps is enough), the second fleet shop switch, and 3 of the 11 APs on each office floor.
>
> | | Quoted | Fixes only | Fixes and savings | Cap |
> |---|---|---|---|---|
> | One-time | \$805,755 | \$827,955 | **\$808,925** | \$825,000 |
> | Monthly | \$3,809 | \$4,585 | **\$3,255** | \$4,500 |
>
> Without the savings, the fixes put us over both caps.
>
> **Kavita, the PO:** yes, part of it can go on the 21st.
> - **Release:** 24 of 34 lines, \$290,470. These are lines 1, 4–8, 11, 12, 15, 17–20, 22, 24, 25 and 27–34, plus circuit C-2.
> - **Hold:** lines 2, 3, 9, 10, 13, 14, 16, 21, 23 and 26. I held 3, 9, 13 and 14 because their quantities should drop.
> - **Deadlines:** line 21 (enclosures) must go by **December 28**. Plan on everything else by **January 4**. Each line's own date is on the cover page.
>
> **Before you send it**
> - **Reviewer name:** I left this blank on the cover page for you to fill in.
> - **Fleet shop:** with one switch, the shop and yard go down if it fails. The letter accepts that, so please confirm you're comfortable with it.
> - **Office APs:** the cut depends on Big Maumelle re-running its coverage model. If all 22 stay, we are still \$5,395 under the cap.
> - **IDF-5:** David Vega should confirm the new spot above the freezer is clear of refrigeration equipment.
> - **Circuits:** the quote gives no install times, so I couldn't set a latest order date. Treat the backup circuit as urgent.
>
> Files are in /work/output:
> - NA-104_PortDC_90pct_RevC.xlsx
> - Letter_to_BMT_PortDC_90pct_Review.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 4 |
| Without it | 1 minute | 1 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The findings, prices and order dates I checked against the source files hold up, and the decision is clear. The blank reviewer box, one spare \$95 cable and the survey line would not change what anyone does.
- **1 minute** (counts). The review finds the real faults, the prices add up, and the order split and dates are clear. Only the reviewer's name is missing. The other slips, including the survey line, would not change what anyone does.
  - Fill in the reviewer's name on the form's cover page, which was left blank, before the form goes to the integrator. (1 minute)
- **1 minute**. The checks, costs, order dates and letter are sound and answer everything asked. Only the reviewer's name is missing. The survey line marked as affected can safely be ordered, and the spare cable and power note change nothing.
  - Type the reviewer's name into the blank Reviewer box on the form's cover page before it goes to the outside firm. (1 minute)

**Confirmed mistakes**

Mistakes that matter:

1. The form lists quote line 31 (wireless survey, \$16,800) as affected by a must-fix comment, yet the order tab, cover and letter release it on December 21. The form's own rule holds such lines; it should be held, or the exception explained. *(reasoning or advice)*

Slips that would do no harm:

1. The Reviewer field on the form's cover page is blank, and nothing says a name is still needed. The request was for a completed form, so it should carry a name or a visible note. *(missing)*
2. The order tab says 15 stacking cables are needed after one fleet shop switch is removed. The remaining single switch has nothing to connect to, so both its cables drop out and 14 are needed. The surplus is one \$95 cable. *(fact or figure)*
3. A note says any further powered device in the freezer telecom room (IDF-5) needs larger power supplies. Each switch there has 11 W to spare after the safety margin, so one more 7 W phone would still fit. *(fact or figure)*

The verdict: A thorough, dependable review: it finds the design's real shortfalls and oversizing, prices the fixes correctly and gives clear order dates. Its main flaw is releasing a \$16,800 survey line that its own rule says to hold; the rest are small slips.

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
| What it does best | It catches the knock-on effects, such as the replacement freezer access points pushing a passing battery backup below 20 minutes, and prices every fix. | It catches linked problems, such as hardened freezer access points pushing a passing UPS below 20 minutes, and prices every fix against both caps. | It catches the hidden design failures, prices every fix and saving against both caps, and gives a line-by-line order plan with latest safe dates. |
| What holds it back | It releases the \$16,800 wireless survey line while its own comment lists that line as affected by a must-fix item, with no explanation. | It releases the \$16,800 wireless survey line while its own comment list ties that line to a must-fix item, without explaining the exception. | It releases the wireless survey line while its own comment lists that line as affected by a must-fix item, without explaining the exception. |
| Why this grade | It finds the real design failures and the oversized items, shows the sums, lands under both caps and gives clear order dates. The slips are a blank reviewer name, one inconsistent order line and a spare \$95 cable. | All 29 requirements are checked with traceable numbers, the real design faults and oversizing are found, and the order split has usable dates. The survey-line inconsistency and blank reviewer name take minutes to fix. | All 29 requirements are scored with numbers, real faults and oversizing are found, and the costs add up. The order plan and one-page letter are ready to use after a small fix to one line and the reviewer's name. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The findings, costs and order plan hold up and can be used. But the form passes a requirement the drawing contradicts: one switch failure could stop all warehouse Wi-Fi. The signed letter repeats that count without mentioning it.
  - Change the core switch recovery requirement from Met to Partly met, because the drawing hangs all Wi-Fi on one switch; correct the totals, order note, letter and message. (20 minutes)
- **20 minutes** (counts). The sizing, costs, order split and dates hold up. But one requirement is passed although the drawing suggests a single switch failure could stop all warehouse Wi-Fi, and the letter to be signed repeats that count without mentioning it.
  - Change the core switch recovery requirement from Met to partly met, because the drawing hangs all Wi-Fi control on one switch; correct the counts and raise it in the letter. (20 minutes)
- **25 minutes**. The checks, costs and order dates are sound. But the review passes a requirement the supplier's drawing contradicts: one failed core switch could stop all Wi-Fi. The signed letter repeats that count and never mentions the problem.
  - Change the core switch recovery requirement from Met to partly met, raise the Wi-Fi controller connection in the letter, and correct the counts and the controller order note. (20 minutes)
  - Settle the \$16,800 wireless survey: take it off the must-fix freezer comment, or hold it and correct the order lists and totals. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The form marks recovery from a core switch failure as Met. The drawing connects both Wi-Fi controllers to one core switch only, so its failure could stop all Wi-Fi. It should be left open or partly met, and raised in the letter and message. *(reasoning or advice)*

Slips that would do no harm:

1. The \$16,800 wireless survey (quote line 31) is listed as affected by a must-fix comment, yet it is released for order on December 21. The form's own rule holds such lines. Either hold it or remove it from that comment. *(reasoning or advice)*
2. The order tab says there is no open comment on the wireless controllers (quote line 8). Comment 14 is open on how those controllers are connected and whether their cables are in the price. *(fact or figure)*
3. The message tells Bernice the letter accepts the fleet shop and yard going down if their single switch fails. The letter never says this. The acceptance is only in comment 12 of the review form. *(fact or figure)*
4. The form says the Wi-Fi design uses 20 MHz channels throughout. The 22 office access points use 40 MHz. The requirement covers only the warehouse zones, so the Met status is still right. *(fact or figure)*

The verdict: A thorough, accurate review: it finds the design's real shortfalls and oversizing, prices the fixes correctly and gives a usable order plan. Its main fault is passing core switch recovery although the drawing suggests one failure could stop all Wi-Fi.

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
| What it does best | It catches all the costly design misses, including knock-on effects of its own fixes, and ties each one to price, quote line and order deadline. | It finds the real design faults, including knock-on effects, and turns them into priced changes and a line-by-line order plan with dates. | It traces knock-on effects, such as hardened freezer access points pushing a second battery unit below 20 minutes, and prices every change against both caps. |
| What holds it back | It marks core switch recovery as met though the drawing hangs both Wi-Fi controllers on one core, and leaves this out of the letter. | Core switch recovery is marked Met though the drawing shows both Wi-Fi controllers on one core; only a low-priority comment raises it. | It marks core switch recovery as Met although the drawing ties both Wi-Fi controllers to one core, and leaves that out of the letter and message. |
| Why this grade | Both files are nearly ready to send, with traceable numbers and a clear answer on what to order when. The one wrong status is softened because comment 14 still asks the integrator to fix it. | Nearly every fault and oversell is found, calculated and priced, and the buyer knows what to order and when. One requirement is marked too generously, but the form still asks the integrator to fix it. | It finds the costly design faults, prices the fixes correctly and gives usable order dates line by line. The Wi-Fi controller risk is scored too kindly, but a comment still asks the integrator to fix it. |

<details>
<summary>1 report that did not hold when checked</summary>

- The form says the office APs exceed the need with 'no operational reason' given. The narrative does give one. The review should have quoted it and answered it, as it did for the fleet shop switches.
  - Dropped: The narrative sentence describes AP spacing, not an operational need. The form cites section 4.1 and answers on coverage, so its judgment is defensible.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 549 drop lengths from the coordinates: all match S-2; six IDF-5 links are over 295 ft (309 to 360). At Y 145 the longest is 285 ft. Agrees.
- Summed PoE by switch and tested load x 1.20 on one supply: only the two IDF-4 switches fail (837 W and 834.6 W against 740 W). After the freezer AP change, IDF-5 is at 729 W. Agrees.
- Recomputed UPS runtimes from S-7: IDF-4 15.8 min, IDF-5 21.9 falling to 19.0 after the AP change, other rooms pass. Agrees.
- WAN sizing: 594 x 1.3 / 0.8 = 965 Mbps and 134 x 1.3 / 0.8 = 218 Mbps. C-2 and C-5 are the right circuits. Agrees.
- Subnets: VLAN 160 is outside the block and VLAN 60 is too small. The proposed re-plan fits with no overlaps. Agrees.
- 5 GHz channel reuse by distance: closest warehouse pair is 176 ft; seven office-to-dry pairs are at 96 to 126 ft. Agrees.
- Fiber: 12 cables total 10,630 ft. IDF-3 is the only warehouse room with both uplinks in one tray. Agrees.
- Cost: quote \$805,755, fixes +\$22,200, savings -\$19,030, giving \$808,925. Monthly \$3,255. Release \$290,470 and hold \$515,285. All agree.
- Latest release dates from the lead times: December 28, January 4, January 18, January 25 and January 29 are right, and January 18, 2027 is a holiday.
- Status counts of 18 / 9 / 1 / 1 match the Compliance tab. The letter fits one page, and its figures and line lists match the form.
- Compared each released line with the quote lines named in the priority 1 comments: line 31 conflicts.
- Compared Compliance wording and statuses with the narrative, Figure 1 and S-3: found the R-03, R-13 and R-29 points listed.

Inspector 2:

- Recomputed all 549 S-2 link lengths from coordinates: the same six IDF-5 runs exceed 295 ft (309, 309, 327, 327, 360, 360). IDF-5 at Y 145 gives a 285 ft maximum. Matches.
- Summed PoE per switch, plus 20%, against 740 W: only IDF4-SW1 (837 W) and IDF4-SW2 (834.6 W) fail. IDF-5 after the freezer AP change is 729 W, and a single IDF-6 switch is 672 W. Matches.
- Interpolated UPS runtime at base + PoE/0.90: IDF-4 15.8 min, IDF-5 21.9 falling to 19.0, all others pass. Matches.
- WAN sizing: 965.25 Mbps primary and 217.75 Mbps secondary. C-2 at 77% and C-5 at 58% pass; C-4 at 87% fails. Matches.
- Subnet sizes and overlaps: VLAN 60 needs 283 against 254, and VLAN 160 sits inside Springdale's block. The proposed replacement plan has no overlaps. Matches.
- Channel reuse, clients per AP, APs per switch, spare ports, oversubscription and fibre strands recomputed. All match.
- Cost: 805,755 + 22,200 - 19,030 = 808,925 one-time, and 3,255 monthly. The what-if cases (\$5,395 and \$7,725 under) also match.
- PO split: 24 lines at \$290,470 and 10 lines at \$515,285. Latest-release dates recomputed from lead times and quote expiry. All correct.
- Status counts 18/9/1/1 agree with the Compliance tab, the cover, the letter and the message.
- The S-2 and S-3 data tabs match the input schedules row for row. No formula errors found.
- Letter is one page, its figures agree with the workbook, and there is no clipped text.
- Compared statements in the message, letter, Comments tab and PO release tab with each other: three inconsistencies found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overall: 18 of 29 requirements are met. Not fully met: R-02, R-05, R-06, R-08, R-15, R-18, R-19, R-22, R-23, R-29; not addressed: R-26 (no out-of-band access anywhere in the package). Disposition C (revise and resubmit, with unaffected lines released) fits the form's codes.
   - The work **agrees**
2. IDF-4 is short of power. Switch PoE loads are 697.5 W and 695.5 W; plus 20% is 837 W and 834.6 W against 740 W on one supply (the narrative uses 1,440 W with both). UPS full load is 300 + 1,393/0.90 = 1,848 W, about 16 minutes against 20. Fix: four 1,900 W supplies (\$1,640) and one battery module (\$1,120). All other rooms pass both checks (IDF-2 and IDF-3 about 21.7 min, IDF-5 about 21.9 min).
   - The work **agrees**
3. Freezer and IDF-3: the 12 freezer APs are TN-A650e, rated to -4 F, in a zone at -10 F to -20 F; change to TN-A670x, 12 x \$940 = \$11,280. That raises IDF-5 PoE to 607.5 W per switch (729 W with 20%, still passes) and UPS load to 1,650 W, about 19 min, so IDF-5 then also needs a battery module (\$1,120). Both IDF-3 uplinks (F-3A and F-3B) are in the north tray; move one to the south tray at no charge.
   - The work **agrees**
4. Six IDF-5 drops exceed 295 ft: IDF5-AP-13 and AP-16 (309 ft), CAM-01 and CAM-02 (360 ft), RFC-01 and RFC-05 (327 ft). Moving IDF-5 80 ft north to Y = 150 brings every drop to 280 ft or less for \$4,900; a remote 8-port switch at \$6,850 also works.
   - The work **agrees**
5. WAN: critical traffic 134 x 1.3 = 174.2 Mbps, needing at least 217.8 Mbps at 80%, so 100/20 Mbps fails and 300/300 Mbps is the smallest option that passes (200 runs at 87%). Total traffic 594 x 1.3 = 772.2 Mbps is 77% of 1 Gbps, so 2 Gbps is more than needed. BGP hold time of 180 s misses the 30 s failover limit; use BFD or shorter timers.
   - The work **agrees**
6. Addressing: VLAN 160 (10.48.16.0/26) is outside 10.48.0.0/20 and overlaps Springdale's 10.48.16.0/21; it can move to 10.48.13.64/26. VLAN 60 needs 200 x 1.4 = 280 addresses and a /24 gives 251 after gateways; it needs a /23, which requires moving another subnet, for example voice picking.
   - The work **agrees**
7. Overbuilt: 22 office APs where 8 per floor (16) meet 25 clients per AP with 20% growth, deduct 6 x \$1,780 = \$10,680; second fleet shop switch not needed (26 ports and 560 W, or 672 W with 20%, fit one switch), deduct \$8,350; primary circuit at 2 Gbps, saves \$1,330 a month at 1 Gbps.
   - The work **agrees**
8. Cost and order: one-time \$805,755 quoted, about \$808,925 after all changes including \$2,140 for out-of-band access, within \$825,000. Monthly \$3,809 falls to \$3,255 (\$2,150 + \$1,060 + \$45), within \$4,500. A partial order can go December 21: core, routers, controllers, optics and other unaffected lines. Affected lines wait (access switches and support, APs and licenses, VR-3000 battery modules, IDF-5 enclosure, drops, both circuits). Latest release for March 1 delivery: enclosures at 9 weeks December 28, TN-A670x at 8 weeks January 4, access switches and TN-A650e at 6 weeks January 18.
   - The work **differs, and the work is right**: Costs and dates match. Work releases the 1 Gbps primary circuit now; no priority 1 comment touches it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
