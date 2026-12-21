# Prepare the Bergeron Oaks drop pad schedule

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Line Installers and Repairers](../README.md) › everyday assignment for O\*NET task 11859

> **O\*NET task:** Compute impedance of wires from poles to houses to determine additional resistance needed for reducing signals to desired levels.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the cable loss from pole to house for 41 drops, choose the pad each one needs, and list the materials for the crew. |
|:---|:---|
| Employer (invented) | Vermilion Basin Line Services, Lafayette, LA |
| To hand over | Excel workbook: drop pad schedule and material pull list |
| Time a person needs from scratch | **5 hours** (three estimates: 4.5, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; GPT-6.2 Sol: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Monique Dixon <mdixon@vermilionbasinline.com>  
> **To:** Kenneth Grant <kgrant@vermilionbasinline.com>  
> **Date:** Monday, August 17, 2026, 7:52 AM  
> **Subject:** Pad schedule for Bergeron Oaks, LF-207 / LE-4
>
> Morning Kenneth,
>
> Hope the weekend treated you well, mine was all ball fields and sunburn. Anyway!
>
> Prairie Basse switched LE-4 over to mid-split last Wednesday, and now the tap ports on Bergeron Oaks are running hot. Jamal's crew goes out Thursday the 20th to get the drops right, and they need a pad schedule in hand before they roll. Could you work it up for me? WO is 26-08-1187.
>
> I need every drop on our DP-3 form, figured to their DS-14: the loss from pole to house, what pad goes on (if any), what the levels should read after, and whether the cable stays or gets changed. Put it in pole order, P-31 to P-41, then by port, so Jamal can just walk it down the road. Dead drops go on there too. Crew notes short please, he reads them on a ladder. Things like an old pad to take off, or a house that has to go back to PBB.
>
> Oh, and fill in the Pull List tab while you're in there. Pads, drop cable and terminators only, the truck already has connectors, clamps and boots. Two spares of each pad we're using, 10% extra on cable, no spares on terminators. Show me anything we're short on, because Deborah needs to order it by tomorrow afternoon.
>
> Rosemary and Amanda did the survey Thursday and Friday, so that's fresh. Everything's attached: survey, Soo-ah's balance report, the strand map, DS-14, the cable sheet, Friday's warehouse count and the blank form.
>
> Send me back the one Excel file, filled in, first thing tomorrow. Jamal will print it on 11x17.
>
> Thanks a bunch. There are kolaches in the break room if you get here before Amanda does.
>
> Monique

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LF207\_LE4\_Balance\_Report\_2026-08-12.pdf](inputs/LF207_LE4_Balance_Report_2026-08-12.pdf) · PDF, 4 KB
- [LF207\_LE4\_Drop\_Survey.xlsx](inputs/LF207_LE4_Drop_Survey.xlsx) · Excel workbook, 10 KB
- [LF207\_LE4\_Strand\_Map.pdf](inputs/LF207_LE4_Strand_Map.pdf) · PDF, 5 KB
- [Lafayette\_Warehouse\_Stock\_2026-08-14.csv](inputs/Lafayette_Warehouse_Stock_2026-08-14.csv) · CSV table, 1 KB
- [PBB\_DS-14\_Drop\_Levels\_and\_Padding\_RevC.pdf](inputs/PBB_DS-14_Drop_Levels_and_Padding_RevC.pdf) · PDF, 5 KB
- [TriCrest\_Drop\_Cable\_Data.pdf](inputs/TriCrest_Drop_Cable_Data.pdf) · PDF, 3 KB
- [VBLS\_Form\_DP-3\_Pad\_Schedule.xlsx](inputs/VBLS_Form_DP-3_Pad_Schedule.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [VBLS\_DP-3\_Pad\_Schedule\_LF207\_LE4.xlsx](output/VBLS_DP-3_Pad_Schedule_LF207_LE4.xlsx) · Excel workbook, 16 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Morning Monique,
>
> The DP-3 is filled in: all 41 drops in pole and port order, plus the Pull List tab. The schedule prints on one 11x17 sheet.
>
> **Short, for Deborah to order by this afternoon**
>
> | Part | Need, with spares/waste | On hand | Short |
> |---|---|---|---|
> | PD-FPA-6 | 9 | 5 | **4** |
> | DC-RG11-M | 994 ft | 640 ft | **354 ft** |
>
> Everything else on the list is covered.
>
> **If the order isn't in by Thursday**
> - **RG-11:** We have enough for any two of the four RG-11 drops: 1706, 1715, 1770 and 1777.
> - **FPA-6:** We have five for seven houses. Please don't let the crew swap in a flat FAM-6, because it puts those modems over the 48.0 limit. An FPA-9 would read in the window at 1719 and 1753, and we have enough of those. DS-14 calls for the smallest pad that works, so PBB would have to OK it first.
>
> **What the crew is doing**
> - **Pads:** 32 drops get one. Six active drops need none.
> - **Cable:** Nine drops get changed, five to RG-6 and four to RG-11.
>     - Six are old RG-59, and 1722 is squirrel-chewed.
>     - 1706 and 1777 are sound RG-6, but no single pad puts them in the window, so DS-14 calls for RG-11.
> - **Old pads to take off:** 1710, 1727, 1751 and 1773.
> - **Dead drops to terminate:** 1707, 1738 and 1758.
>
> **Back to PBB:** 1736 is the only one. Even with the right pad, its modem figures 50.0 against the 48.0 limit. The crew still fits the pad, but PBB Fulfillment needs to be told so they can move the modem leg.
>
> **What I assumed**
> - 1738 is already off at the tap, so its port may have a terminator on it. I counted one anyway, and Jamal's note says to check.
> - I put your 10% on the measured footage and rounded up to the next foot.
> - I put Kenneth's name under "Prepared by" and dated it 8/17.
>
> The file is `output/VBLS_DP-3_Pad_Schedule_LF207_LE4.xlsx`.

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

- **Nothing**. I refigured all 41 drops from the survey and rules, and every pad, cable decision and level matched. The order is right, notes are short, and the pull list correctly shows the two shortages to order.
- **Nothing** (counts). I recalculated all 41 house lines from the survey and the cable company's rules, and every one matched. The order is right, crew notes are short, and the two material shortages are clearly highlighted for ordering.
- **Nothing**. I recalculated all 41 drops from the survey and the cable company's rules, and every pad, level and cable decision matched. The order is right, the notes are short, and the two material shortages are clearly shown.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule covers all 41 drops in walking order, and every footage, loss, pad, level and cable decision holds up against the survey and the cable company's rules. The pull list correctly shows both shortages, and the crew can work from it as is.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | All 41 drops have the right footage, cable decision, pad and modem level, including the awkward houses where the usual choice fails. | All 41 drops have the right footage, cable decision, pad and levels under DS-14, including the awkward ones that need RG-11 or a forward-path pad. | All 41 drops are figured correctly to DS-14, including the right pad type, cable changes and the one house to refer back. |
| What holds it back | The two shortages are only shaded rows on the second tab, with no prompt that Deborah must order them by tomorrow afternoon. | A few crew notes are thin or repetitive, and the two shortages are only shaded on the Pull List, with no order note for Deborah. | The shortages are only shaded on the Pull List, with no note telling Deborah what to order or by when. |
| Why this grade | I refigured every drop from the survey and standard and all 41 matched. The order is right, notes are short, and shortages are correct. Most experienced people would slip on at least one tricky drop. | I recalculated every drop from the survey and standard and all 41 matched. The order is right, notes are short, both shortages are correct, and it prints on 11x17. Most people would slip on at least one drop. | I recalculated every drop, and all losses, pads, levels and cable decisions matched the standard. Shortages are right, crew notes are short, and it prints on one 11x17 sheet. Most people would slip somewhere across 41 lines. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 41 house cables from the survey and the cable company's rules, and every figure, pad and cable decision matched. The order shortages are right, notes are short, and the sheet prints on one page.
- **Nothing** (counts). I refigured all 41 house lines from the survey and the cable company's rules, and every pad, cable choice and level matched. The shortages are right, the crew notes are short, and the sheet prints on one page.
- **Nothing**. I refigured all 41 houses from the survey and the network owner's rules, and every pad, level and cable decision matched. The parts list and the two shortages are right, and the sheet is ready to print.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule covers all 41 drops in walking order, with pads, levels and cable changes that match the customer's standard. The pull list correctly shows the two shortages to order. No mistakes were found, and the crew can use it as it stands.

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
| What it does best | All 41 drops have the correct loss, pad, cable decision and modem check, including the tricky RG-11 changes and forward-only pads. | Every one of the 41 drops has the right footage, cable decision, pad and levels under DS-14, in walking order. | All 41 drops have the right footage, cable decision and pad type under the standard, including the tricky forward-path pads and RG-11 changeouts. |
| What holds it back | Printed text is small for someone on a ladder, and a few routine rows carry no crew note. | The fallback advice names only two houses where an FPA-9 would work, though a few others would also fit. | Small printed type and repeated "FPA only, not FAM" notes make the sheet slightly harder to read on a ladder. |
| Why this grade | I recalculated every house against the cable company's rules and all matched. The shortage list is right, the crew notes are short, and the message adds a sensible fallback if parts arrive late. Most professionals would slip somewhere. | I recalculated all 41 drops and found no errors, including the tricky cable swaps and special pads. Shortages are clear for ordering, crew notes are short, and the message adds a useful plan if parts arrive late. | I refigured the pads and levels and found no errors. The shortages are right and stated up front, with sensible fallbacks if parts arrive late. Most working professionals would slip on at least one of 41 drops. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked all 41 drops independently from the survey, balance report, DS-14 and cable sheet, using exact arithmetic. Footage, losses, ground block levels, pad, after-pad levels and modem transmit all match.
- Pole and port order, house, tap, port and cable found match the survey. There are no duplicate ports and no missing drops.
- Cable decisions: six RG-59 and the damaged 1722 are replaced. 1706 and 1777 go to RG-11 because no single pad works on their RG-6. The 200 ft rule is applied correctly and 1731 and 1764 rightly stay.
- Pad choice: every pad is the smallest stock value that works. FAM or FPA is correct at the 48.0 limit in every case. 1736 is the only REFER IN-HOUSE, at 49.95 dBmV.
- Crew notes: the old pads at 1710, 1727, 1751 and 1773, the dead drops at 1707, 1738 and 1758, and the referral are all noted correctly.
- Pull List: pad counts of 7, 10, 5, 1, 1, 7 and 1, RG-6 at 680+68 ft, RG-11 at 903+91 ft and 3 terminators all recompute. On-hand figures match the CSV. The shorts of 4 FPA-6 and 354 ft RG-11 are right.
- Formulas traced on sample schedule rows and the whole Pull List: references and constants are correct, and cached values match the recalculation.
- Message claims hold: 32 pads and 6 none, nine cable changes, 640 ft covers any two RG-11 drops but not three, FAM-6 goes over limit at all seven FPA-6 houses, and FPA-9 reads in the window at 1719 and 1753.
- Printing: the schedule fits one landscape 11x17 page, the Pull List is one page, and no text is cut off or overlapping.

Inspector 2:

- Rebuilt all 41 drops from the survey, balance report, DS-14 and cable sheet with independent code. House, pole, tap, port, cable found, footage, cable work, cable in service, port levels, losses, GB levels, pad, after-pad levels and modem transmit all match, with no differences.
- Order is right: P-31 to P-41, then by port, with all 41 survey drops present and none duplicated.
- Footage checks out, including the reversed print at 1714 and span + house run + 10 ft on the RG-59 drops with no readable print.
- Cable rules are applied correctly: six RG-59 drops and damaged 1722 replaced, RG-11 over 200 ft, 1706 and 1777 changed to RG-11 because no single pad works on RG-6, and 1731 and 1764 rightly kept.
- FAM or FPA choice checked against the 48.0 limit on every padded drop: all correct. Only 1736 is REFER IN-HOUSE (49.95 dBmV).
- Crew notes checked against the survey: old pads at 1710, 1727, 1751 and 1773, and dead drops at 1707, 1738 and 1758, are all covered.
- Pull List recalculated: pad counts 7/10/5/1/1/7/1, RG-6 680+68=748 ft, RG-11 903+91=994 ft, 3 terminators. On-hand figures match the warehouse count. Shortages of 4 FPA-6 and 354 ft RG-11 are correct.
- Message claims checked and true: 32 pads, 6 with none, 9 cable changes, any two RG-11 drops covered by 640 ft (worst pair 473 ft, 521 ft with waste), FPA-9 in window at 1719 and 1753, and FAM-6 over the limit at all seven FPA-6 houses.
- Print check: the schedule is set to 11x17 landscape and comes out on one page. No cut-off or overlapping text in the page images.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **GPT-6.2 Sol (OpenAI): nothing**. The 11×17 schedule covers all 41 drops in pole and port order, including inactive drops and the PBB referral. The calculations match DS-14, and the pull list correctly flags shortages of four FPA-6 pads and 354 feet of RG-11.

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The schedule and pull list cover the surveyed drops, apply the supplied standard, and identify the material shortages and referral.
- **Muse Ember (Meta): nothing**. I checked all 41 drops in pole/port order: footage, cable changes, smallest pad (FPA where a FAM would exceed 48 dBmV), after-pad levels in window, modem and pull-list totals. Everything is usable as handed in, with shortages already flagged in the message.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 41 drops in all: 38 active and 3 inactive. Inactive, terminate only: 1707 (T-5 port 4), 1738 (T-1 port 4), 1758 (T-7 port 6).
   - The work **agrees**
2. Flat pads, smallest stock value with both levels 0 to +10 dBmV and modem transmit at or under 48.0: FAM-3 at 1722, 1723, 1730, 1735, 1748, 1750, 1764; FAM-6 at 1710, 1711, 1714, 1718, 1726, 1740 Unit A, 1760, 1761, 1767, 1770; FAM-9 at 1702, 1703, 1706, 1774, 1777; FAM-12 at 1773. No pad at 1727, 1731, 1739, 1751, 1754, 1755.
   - The work **agrees**
3. Forward path pads, where an FAM of the same value would put modem transmit over 48.0 dBmV: FPA-3 at 1745; FPA-6 at 1715, 1719, 1736, 1740 Unit B, 1744, 1753, 1768; FPA-9 at 1734.
   - The work **agrees**
4. Cable: nine replacements. RG-6 messengered, 680 ft: 1703 (130 ft, RG-59), 1722 (192 ft, damaged), 1730 (103 ft, RG-59), 1748 (105 ft, RG-59), 1755 (150 ft, RG-59). RG-11 messengered, 903 ft: 1706 (219 ft, no stock pad fits), 1715 (229 ft, RG-59), 1770 (244 ft, RG-59), 1777 (211 ft, no stock pad fits). 1731 and 1764 are RG-6 over 200 ft but meet the window and stay.
   - The work **agrees**
5. Refer in-house: only 1736. On the 4-way leg transmit is 49.95 (shown 49.9 or 50.0) dBmV even with FPA-6; FPA-6 is still fitted.
   - The work **agrees**
6. Old pads to remove: 1710 (FAM-3), 1727 (FAM-3), 1751 (FAM-6), 1773 (FAM-6). 1727 and 1751 then need none.
   - The work **agrees**
7. Pull list with two spares per pad value and 10% on cable: FAM-3 9, FAM-6 12, FAM-9 7, FAM-12 3, FPA-3 3, FPA-6 9, FPA-9 3, terminators 3, RG-6 748 ft, RG-11 993.3 ft (about 994). Short: FPA-6 by 4 (5 on hand) and RG-11 by about 354 ft (640 on hand). Nothing else is short.
   - The work **agrees**
8. Full schedule (footage and cable after work; pad; levels after pad at 108/1002 MHz, dBmV; modem transmit at 85 MHz): 1702 114 ft RG-6: FAM-9, 9.0/2.5, Tx 45.3 | 1703 130 ft RG-6: FAM-9, 8.6/1.5, Tx 41.9 | 1706 219 ft RG-11: FAM-9, 8.5/0.5, Tx 45.7 | 1710 92 ft RG-6: FAM-6, 9.7/6.3, Tx 45.1 | 1711 174 ft RG-6: FAM-6, 7.9/0.9, Tx 46.7 | 1714 128 ft RG-6: FAM-6, 8.9/3.9, Tx 42.0 | 1715 229 ft RG-11: FPA-6, 8.6/2.3, Tx 44.4 | 1718 70 ft RG-6: FAM-6, 9.4/9.3, Tx 45.4 | 1719 138 ft RG-6: FPA-6, 7.9/4.9, Tx 45.1 | 1722 192 ft RG-6: FAM-3, 9.7/4.3, Tx 44.8 | 1723 308 ft RG-11: FAM-3, 9.7/3.5, Tx 44.7 | 1726 83 ft RG-6: FAM-6, 5.2/7.4, Tx 46.0 | 1727 152 ft RG-6: None, 9.7/8.8, Tx 45.2 | 1730 103 ft RG-6: FAM-3, 7.7/9.1, Tx 47.2 | 1731 252 ft RG-6: None, 7.5/2.3, Tx 47.2 | 1734 45 ft RG-6: FPA-9, 1.3/7.7, Tx 45.5 | 1735 111 ft RG-6: FAM-3, 5.9/9.3, Tx 45.2 | 1736 89 ft RG-6: FPA-6, 3.3/7.8, Tx 50.0 | 1739 173 ft RG-6: None, 7.5/8.3, Tx 47.2 | 1740 Unit A 68 ft RG-6: FAM-6, 3.8/9.1, Tx 47.3 | 1740 Unit B 81 ft RG-6: FPA-6, 3.5/8.3, Tx 46.2 | 1744 72 ft RG-6: FPA-6, 3.8/8.9, Tx 46.0 | 1745 142 ft RG-6: FPA-3, 5.3/7.3, Tx 47.4 | 1748 105 ft RG-6: FAM-3, 6.1/9.7, Tx 45.1 | 1750 105 ft RG-6: FAM-3, 7.3/8.2, Tx 47.4 | 1751 138 ft RG-6: None, 9.6/9.1, Tx 41.2 | 1753 48 ft RG-6: FPA-6, 5.5/9.0, Tx 47.4 | 1754 321 ft RG-11: None, 8.3/4.1, Tx 42.4 | 1755 150 ft RG-6: None, 9.3/8.3, Tx 45.3 | 1760 127 ft RG-6: FAM-6, 8.4/5.6, Tx 46.5 | 1761 75 ft RG-6: FAM-6, 9.6/9.0, Tx 45.5 | 1764 243 ft RG-6: FAM-3, 8.9/1.0, Tx 42.0 | 1767 84 ft RG-6: FAM-6, 9.6/6.7, Tx 45.0 | 1768 155 ft RG-6: FPA-6, 8.0/2.0, Tx 44.8 | 1770 244 ft RG-11: FAM-6, 8.1/1.6, Tx 46.2 | 1773 58 ft RG-6: FAM-12, 7.4/2.8, Tx 43.4 | 1774 136 ft RG-6: FAM-9, 8.7/0.7, Tx 45.8 | 1777 211 ft RG-11: FAM-9, 8.9/0.4, Tx 45.6
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
