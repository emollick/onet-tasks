# Code the Hagman and Benore traffic counts

[All jobs](../../../README.md) › [Transport](../../README.md) › [Traffic Technicians](../README.md) › demanding assignment for O\*NET task 8640

> **O\*NET task:** Gather and compile data from hand count sheets, machine count tapes, or radar speed checks and code data for computer input.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw counter tapes, hand count sheets and radar readings from two Toledo roads into a coded data file, with a workbook, a client memo and an invoice check. |
|:---|:---|
| Employer (invented) | Tenmile Creek Surveying, a small land survey firm with a traffic count crew, Toledo, OH |
| To hand over | Fixed-width text data file, Excel reduction workbook, one-page Word memo and a short text reply |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 19) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Guadalupe Jacobs <gjacobs@tenmilecreeksurveying.com>  
> **To:** Brittany Bishop <bbishop@tenmilecreeksurveying.com>  
> **Date:** Monday, December 14, 2026, 7:52 AM  
> **Subject:** Fall counts for LMCOG, need them coded this week
>
> Brittany,
>
> The November counts for Lower Maumee Council of Governments have to go to Evelyn Khoury on Friday. Nobody has touched them since the crew turned them in. Two stations, both directions each: 4107 Hagman Rd and 4112 Benore Rd.
>
> Everything is in the folder: the counter tapes, Ethan's and Keoni's hand count sheets, the field log, the radar download, our counter register, and LMCOG's station list and coding instructions. The sample file is one another contractor sent them last year that loaded clean. Use it for the layout.
>
> I need four things by end of day Wednesday:
>
> 1. The coded file for their loader, LMCOG_2026F_TCS.txt, built to their instructions. All four record types, both stations.
> 2. An Excel workbook with the reduction behind it: tape readings to hourly volumes, hand sheets to classes, radar readings to speed groups. Set it up so Evelyn's people can trace any number in the file back to a tape, a sheet or a reading.
> 3. A one-page memo to Evelyn for my signature, in Word. What we counted and when, how the field data was turned into the numbers in the file, and anything she should know before she loads it or uses it.
> 4. A short reply to me (a text file is fine). I have the invoice drafted at four completed directional counts. Tell me if that's right and if there is anything I need to do before Friday.
>
> Ethan and Keoni are out on the Fulton County boundary job until after Christmas and can't be reached, so work from what they wrote down. If you have to make a call on something, make it and say what you did.
>
> Guadalupe

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LMCOG\_2025F\_TCS\_sample\_4098.txt](inputs/LMCOG_2025F_TCS_sample_4098.txt) · text, 2 KB
- [LMCOG\_TCP-4\_coding\_instructions.pdf](inputs/LMCOG_TCP-4_coding_instructions.pdf) · PDF, 7 KB
- [LMCOG\_station\_list\_fall\_2026.xlsx](inputs/LMCOG_station_list_fall_2026.xlsx) · Excel workbook, 6 KB
- [counter\_register.xlsx](inputs/counter_register.xlsx) · Excel workbook, 6 KB
- [field\_log\_4107\_4112.pdf](inputs/field_log_4107_4112.pdf) · PDF, 516 KB
- [handcount\_4107\_Hagman.pdf](inputs/handcount_4107_Hagman.pdf) · PDF, 1.7 MB
- [handcount\_4112\_Benore.pdf](inputs/handcount_4112_Benore.pdf) · PDF, 808 KB
- [radar\_4112\_11-17-26.csv](inputs/radar_4112_11-17-26.csv) · CSV table, 6 KB
- [tapes\_4107\_units\_07\_09.pdf](inputs/tapes_4107_units_07_09.pdf) · PDF, 8 KB
- [tapes\_4112\_units\_11\_12.pdf](inputs/tapes_4112_units_11_12.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LMCOG\_2026F\_reduction\_4107\_4112.xlsx](output/LMCOG_2026F_reduction_4107_4112.xlsx) · Excel workbook, 270 KB
- [LMCOG\_2026F\_TCS.txt](output/LMCOG_2026F_TCS.txt) · text, 4 KB
- [Memo\_Khoury\_LMCOG\_fall\_2026\_counts.docx](output/Memo_Khoury_LMCOG_fall_2026_counts.docx) · Word document, 38 KB
- [Reply\_to\_Guadalupe.txt](output/Reply_to_Guadalupe.txt) · text, 2 KB

Memo\_Khoury\_LMCOG\_fall\_2026\_counts.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Khoury_LMCOG_fall_2026_counts.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Guadalupe,
>
> The coded file, the workbook, the memo to Evelyn and my reply to you are done. **The invoice should be three completed directional counts, not four.**
>
> 4112 Benore SB falls short of LMCOG's rule on two points:
> - **Volume:** it has 44 consecutive valid hours and needs 48. The unit 12 tube split, and the tape shows the count dropping from 10:30 Wednesday morning.
> - **Speed:** it has 93 free-flowing vehicles and needs 100.
>
> **Before Friday**
> 1. Change the invoice to three.
> 2. Decide whether to offer a re-count of 4112 SB. The season closed November 25, so it has to be arranged with Evelyn. The memo says you would like to arrange one; take that sentence out if you don't.
> 3. Read and sign the memo. I dated it Friday, December 18.
> 4. Send the scans and the radar download along with the file. Her people can't trace the numbers without them.
>
> **Calls I made that move the numbers**
> - **Axles to vehicles:** the tubes count axles, so I converted to vehicles using the hand counts.
> - **4107 SB:** this is the full-width tube minus the NB tube. The NB counter's clock was an hour ahead, and I corrected that first.
> - **I-75 detour:** the Wednesday afternoon detour hours on 4107 NB are coded as counted and marked not typical. That count is complete even without them.
> - **4112 SB radar:** Keoni's gun was set at a 26-degree angle and read low. Corrected, the 85th percentile is 50 mph, not 45.
>
> The file has 44 records. All four types are there, but 4107 has no speed study on the station list, so only 4112 has speed records. I checked record lengths and order against LMCOG's instructions, and the workbook rebuilds every line exactly. I could not run it through their loader.
>
> Not for Friday: unit 09 was on the Fulton County job until November 13 with that same wrong clock. Any tape it ran there after November 1 is an hour ahead too.
>
> Files are in output/:
> - LMCOG_2026F_TCS.txt
> - LMCOG_2026F_reduction_4107_4112.xlsx
> - Memo_Khoury_LMCOG_fall_2026_counts.docx
> - Reply_to_Guadalupe.txt

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The file follows the client's layout, volumes matched my check against the tapes, and the memo and invoice advice are right. One workbook note overstates the damaged counter's drop overnight, but it changes no number or decision.
- **Nothing** (counts). The file follows the client's layout, matches the workbook, and handles the wrong clock, split tube, detour and radar angle correctly. The invoice advice is right. One overstated workbook note about night readings changes no number or decision.
- **Nothing**. The coded file matches the tapes and the required layout, and the clock, damaged-tube, detour and radar problems were handled correctly. The one overstated workbook note changes no number or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A workbook note says the damaged Benore southbound counter read below Tuesday in every 15-minute interval after 10:30 Wednesday. Eight evening and overnight intervals equal or exceed Tuesday. The claim holds only for the daytime; the start of the fault and the coded file are unaffected. *(fact or figure)*

The verdict: The coded file, workbook, memo and reply are sound: field errors were caught and corrected, and the invoice is rightly cut to three completed counts. The only fault is one overstated workbook note about the damaged counter, which changes no coded number.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the wrong counter clock, split tube, axle conversion and angled radar, then corrects each one with evidence anyone can trace. | It catches every field trap: the wrong clock, axle counts, split tube, angled radar and detour, and codes each one correctly. | It catches the wrong clock, axle counts, split tube and angled radar, corrects each one, and shows how in a traceable workbook. |
| What holds it back | The memo is dense for one page, and one workbook note overstates how consistently the damaged counter read low overnight. | One workbook note overstates how consistently the damaged counter read low, and the memo is dense for a single page. | A workbook note overstates how consistently the damaged counter read low, and the one-page memo is dense with technical detail. |
| Why this grade | The file follows the client's instructions, the hidden field problems were found and fixed, and the invoice is rightly cut to three. Most experienced technicians would miss at least one of these. The only slip is harmless. | The file follows the client's format, hidden equipment faults were found and corrected, every number can be traced, and the invoice error was caught. Most technicians would miss at least one of those faults. | All four items are ready to use. The file follows the client's format, hidden field problems were found and corrected, and the invoice is rightly cut to three. Most experienced technicians would miss at least one problem. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Coded file structure: 44 records (4 S, 16 V, 22 C, 2 T), lengths 37/141/78/66, sort order, day-of-week codes and CRLF endings all match TCP-4 and the sample file.
- Tape transcription: every unit 07, 09, 11 and 12 reading in the workbook matches the PDF tapes, with no differences.
- Volumes: recomputed all valid hours from the tapes (DIV 1 or 2, unit 09 moved back one hour, 4107 SB = 07 less 09, hand-count vehicles-per-axle factors). Every V value matches.
- Hand counts: transcribed all 12 sheets myself and classed them by FHWA rules (lifted axles, duallys, converted bus, piggyback, board rollover, missed reading). All 22 C records match. Two first-pass tally differences were settled in the work's favour on enlarged scans.
- Radar: the gap filter, noted slowdowns and cosine correction reproduce samples of 114 and 93, all speed groups, and an 85th of 50 mph for both directions (45 mph SB without the correction).
- Completion rule: longest valid runs are 69, 69, 67 and 44 hours, so three completed counts is right. 4112 SB is short on both volume and speed.
- Tube split: the tape drop starts Wednesday 10:30, and coding hour 10 onward as 99999 with status 2 is supported.
- Memo, reply and message figures (2,010 against 905 vehicles, 40% against 28% trucks, 8,579 and 7,008 two-way, 23 lost hours, 50 hours before the detour, 49 speeds left out, dates) all check.
- Workbook: formulas trace from the file lines back to the tapes, sheets and radar, there are no error cells, and the File lines sheet equals the text file exactly.
- Page images: the memo fits one page and is readable. Workbook pages show no lost or overlapping content that matters.
- Workbook note on the unit 12 drop, tested against all 90 intervals after the split: not true as worded (see mistakes).

Inspector 2:

- Parsed all four tapes and rebuilt every hourly volume (DIV factors, unit 09 moved back one hour, SB = unit 07 less unit 09, axle factors from the hand sheets): all valid hours in the 16 V records match to the vehicle.
- Read all 12 hand sheets at high zoom against the Hand sheets tab and rebuilt the FHWA classes (lifted axles, duallys, converted bus, piggyback, board rollover, missed board reading): all 22 C records match.
- Compared tape axles with hand-count axles for each hour: ratios run 0.975 to 0.999 except 4112 SB on Wednesday (0.62 and 0.59), as the memo states.
- Rebuilt the radar samples (slowdowns and followers removed, cosine correction 2.3 and 25.9 degrees): NB 114 vehicles, 85th 50 mph; SB 93 vehicles, 85th 50 mph (45 uncorrected); all speed groups match.
- Checked the coded file: 44 records, lengths 37/141/78/66, CRLF line ends, sort order, day-of-week codes, status codes and S-record hour counts (69, 69, 67, 44) are correct against TCP-4.
- Compared the workbook File lines tab with the text file: identical line for line, with no error values in the workbook.
- Checked completed counts against TCP-4 section 7: three are complete; 4112 SB is short on volume (44 of 48 hours) and speeds (93 of 100), so the invoice advice is right.
- Checked memo figures (2,010 vs 905 vehicles, 40 vs 28 percent trucks and buses, 8,579 and 7,008 two-way, 23 lost hours, November 25 season close) and one-page length: all correct.
- Compared unit 12 Wednesday and Thursday 15-minute counts after 10:30 with Tuesday: the drop at 10:30 is real, but the 'every interval' wording in the workbook is not true overnight.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Hourly tape total = print at the full hour, assigned to the hour before it. Axle pairs: units 07, 09, 12 as printed; unit 11 print divided by 2. Unit 09 times minus one hour. Factor = vehicles / (axles on road / 2) from the hand sheets.
   - The work **agrees**
2. FACTORS. Hagman NB normal 0.711 (hours 07, 08, 11, 12); Hagman NB detour 0.630 (hours 15-17; by single hour 0.658, 0.599, 0.648); Hagman SB 0.792 (all 7 hours); Benore NB 0.861; Benore SB 0.884. Using slightly different hour groupings is fine if the detour is kept out of the normal NB factor; results stay within the tolerances given.
   - The work **agrees**
3. Hagman NB coded-hour totals: Mon 2,071, Tue 4,103, Wed 5,206, Thu 1,327.
   - The work **agrees**
4. Hagman SB coded-hour totals: Mon 2,077, Tue 4,476, Wed 4,401, Thu 1,525.
   - The work **agrees**
5. Benore NB coded-hour totals: Mon 1,478, Tue 3,511, Wed 3,411, Thu 916.
   - The work **agrees**
6. Benore SB coded-hour totals: Mon 1,514, Tue 3,497, Wed 1,220.
   - The work **agrees**
7. The two-way Tuesday totals, about 8,580 on Hagman and 7,010 on Benore, agree with the last counts on the station list (8,600 and 6,900).
   - The work **agrees**
8. EVIDENCE FOR UNIT 12. Axle pairs by hour, Tuesday then Wednesday: 07: 296/301, 08: 210/204, 09: 187/181, 10: 192/160, 11: 240/141, 12: 224/130, 13: 204/148, 14: 229/175, 15: 334/170, 16: 308/196, 17: 246/163. The drop begins at about 10:20 Wednesday.
   - The work **agrees**
9. CLASS RULES (FHWA 13 categories). 1 motorcycle; 2 car; 3 pickup, van, SUV, with or without light trailer; 4 bus; 5 two-axle six-tire single unit, including dual-rear-wheel pickups and a bus no longer carrying passengers; 6 three-axle single unit, including a tractor without a trailer and a piggyback tractor set (classed by the lead tractor only); 7 four or more axle single unit; 8 one trailer, 4 or fewer axles; 9 one trailer, 5 axles; 10 one trailer, 6 or more; 11 multi-trailer, 5 or fewer; 12 multi-trailer, 6; 13 multi-trailer, 7 or more. Only axles touching the road count. A straight truck with a trailer is classed with tractor-semis by axle total. The two bikes are left out.
   - The work **agrees**
10. CLASS TOTALS 1-13 over all hand-counted hours: Hagman NB 1 / 1033 / 921 / 14 / 149 / 73 / 31 / 36 / 566 / 134 / 37 / 15 / 42 = 3,052; Hagman SB 2 / 758 / 741 / 22 / 91 / 74 / 11 / 38 / 179 / 38 / 13 / 5 / 13 = 1,985; Benore NB 1 / 360 / 365 / 7 / 39 / 15 / 7 / 10 / 41 / 13 / 1 / 0 / 1 = 860; Benore SB 0 / 377 / 342 / 10 / 38 / 11 / 8 / 13 / 46 / 2 / 0 / 0 / 0 = 847. Board readings are running totals; the Hagman SB pickup board passes 9999 and reads 0000 at 5:30 pm. The skipped 11:15 reading on Benore SB falls inside hour 11, so no data is lost.
   - The work **agrees**
11. SPEEDS. Any following-gap cutoff from 3.5 to 8 seconds gives the same samples. SB angle = arctan(51/105) = 25.9 degrees, cosine 0.8995. Uncorrected, SB would show an 85th percentile of 45.
   - The work **agrees**
12. INVOICE. Complete: Hagman NB, Hagman SB, Benore NB. Not complete: Benore SB. All four directions are still sent in the file. A worker who also raises whether LMCOG might accept Benore SB in part is fine, as long as it is not billed as complete.
   - The work **agrees**
13. EXPECTED FILE, line by line (volumes may differ within the tolerances; a T status of 0 is expected, and 1 is acceptable if explained):<br>S390954107114042026111613069069007000<br>S390954107514042026111613069069007000<br>S390954112114552026111614067067004114<br>S390954112514552026111614044044004093<br>V39095410712026111629999999999999999999999999999999999999999999999999999999999999999900231002750032100334002510019800147001190008500064000460<br>V39095410712026111730003100025000180003300077001450022800302002430019800196002570025200252002840032100303002810018100177000950009300072000390<br>V39095410712026111840002600026000210003200066001150023000290002430021700233002430025700229002820061200858005410019600151001340008500071000481<br>V39095410712026111950003900012000230004000068001370023800289002480023399999999999999999999999999999999999999999999999999999999999999999999990<br>V39095410752026111629999999999999999999999999999999999999999999999999999999999999999900269002880032300331002760015400129001280008200055000420<br>V39095410752026111730002100017000220004500089002240033200309002450022500227002500027400270002870030800338002940024800151001130009000058000390<br>V39095410752026111840002600021000240003900097002050034100296002490024200228002420025100258002960032600320002740019300142001220009900063000470<br>V39095410752026111950002300020000230003700086001850033800330002470023699999999999999999999999999999999999999999999999999999999999999999999990<br>V39095411212026111629999999999999999999999999999999999999999999999999999999999999999999999002150026700259002260016100110000960006200048000340<br>V39095411212026111730002200019000150002400051001170020300252002100020500200002050022900192002070023700275002440016300149001050008300054000500<br>V39095411212026111840001900011000160002600041001200020900247001860018300177001880020500213002290027200274002370015200137000970007000054000480<br>V39095411212026111950002900014000180002500053001120020200256002079999999999999999999999999999999999999999999999999999999999999999999999999990<br>V39095411252026111629999999999999999999999999999999999999999999999999999999999999999999999002410025200273002180016500130001020005700042000340<br>V39095411252026111730001400019000200003100088001780025700262001860016500170002120019800180002020029500272002170015100142000880006200054000340<br>V39095411252026111840002000011000230003600072001720028000266001800016099999999999999999999999999999999999999999999999999999999999999999999992<br>V39095411252026111959999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999992<br>C39095410712026111807029900000118010800000016000800070000002300140001000200020<br>C39095410712026111808023900000086008100010015000700000001003200090004000000030<br>C39095410712026111811024500000090008300040015000900030007001900120001000000020<br>C39095410712026111812025400000075010600000012000500060004002800120003000300000<br>C39095410712026111815064100010221018200020027001700070005014100180006000300111<br>C39095410712026111816081700000265019900020033001700050008021100430013000500161<br>C39095410712026111817055700000178016200050031001000030011011200260009000200081<br>C39095410752026111807031100000100014400030015001000010009002100050002000000010<br>C39095410752026111808024800000094008800040012001100000004002400060003000200000<br>C39095410752026111811023900000100007900010013000700030003002400030001000100040<br>C39095410752026111812025200000090009800040013000700020007002100040004000000020<br>C39095410752026111815032300000115012200030015001100040009003200100001000000010<br>C39095410752026111816033100010148010200040016001600000005002800070000000200020<br>C39095410752026111817028100010111010800030007001200010001002900030002000000030<br>C39095411212026111707024900000108010300020008000800010001001200050000000000010<br>C39095411212026111708022000010088009800010016000300020002000600030000000000000<br>C39095411212026111811018800000079008100020006000100000003001300020001000000000<br>C39095411212026111812020300000085008300020009000300040004001000030000000000000<br>C39095411252026111707026600000118010900020013000400040004001100010000000000000<br>C39095411252026111708018400000083006800030011000000030005001100000000000000000<br>C39095411252026111811020100000089008200030009000200010001001400000000000000000<br>C39095411252026111812019600000087008300020005000500000003001000010000000000000<br>T39095411212026111709301015114500000000000030090390430150050000000<br>T39095411252026111710301115093500000000000030070350300150030000000
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Counter 09 ran one hour fast. Its clock was last set Sept 14, before daylight time ended Nov 1 (counter\_register.xlsx); the field log has it set at 12:52 and picked up at 10:26, but its tape says START 13:52, STOP 11:26. Hand count axles match the tape only after the shift. Because Hagman SB is unit 07 minus unit 09, an uncorrected clock spoils both directions. Daily totals barely change, so a check on totals does not reveal it.
- Hagman SB was never counted directly. The field log sketch shows unit 07 across both lanes and unit 09 on the NB lane only. SB is the difference, taken before any axle factor, because loaded NB trucks and empty SB trucks with lifted axles need different factors.
- Single tubes count axles, not vehicles. DIV 2 units print one count per two hits; unit 11's tape header says DIV 1, one count per hit. The vehicle-per-axle-pair factor has to be worked out from the hand sheets, using axles actually on the road and including trailers.
- I-75 northbound was closed about 3:20 to 5:40 pm on Wed Nov 18 (remarks on Hagman NB sheets 5 and 7) and its trucks came up Hagman. Those hours are real traffic and stay in the file with status 1, but their truck mix must not set the factor for normal hours. Monday 13:00 to Wednesday 15:00 still gives 50 straight normal hours.
- Unit 12's tube split (field log). It kept printing, so nothing looks missing. From about 10:20 Wednesday it caught roughly 60% of axles: the 11 am-1 pm hand count has 450 axle pairs against 271 on the tape, while Tuesday's 7-9 am hand count matches. Those hours are void, not scalable. 44 valid hours remain, short of 48.
- The SB radar was in a church lot about 26 degrees off the line of travel, so it read about 10% low. Bunched vehicles and two blockages are also in the log. After the proper exclusions the SB sample is 93, under the 100 needed, so Benore SB fails on speed as well. The invoice should be for three counts.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Was counter 09's clock, one hour fast, corrected on station 4107 hourly volumes? | Every unit 09 reading is moved back one hour before use. V records for Tue Nov 17: NB 06=228, 07=302, 15=321, 17=281 (each within 6%); SB 04=89, 05=224, 06=332, 18=248, 19=151 (each within 8%). Both directions start at hour 13 on Monday and end at hour 09 on Thursday. If volumes are off because of the axle factor (c2, c3), judge the hour-by-hour pattern, not the size. |
| c2 | 8 | Is Hagman southbound found by subtracting unit 09 from unit 07, then applying the southbound axle factor? | SB volumes = (unit 07 minus unit 09) x about 0.79. Tuesday SB total 4,476 and Wednesday 4,401, each within 3%. |
| c3 | 9 | Is Hagman northbound's normal axle factor taken only from hand-count hours before the I-75 detour? | Factor about 0.71 from the 7-9 am and 11 am-1 pm sheets. Tuesday NB total 4,103, within 3% (3,980 to 4,230). |
| c4 | 6 | Are the I-75 detour hours on Hagman northbound kept, converted with their own truck mix, and flagged? | Wed Nov 18 NB hours 15/16/17 are about 612/858/541 (each within 6%; factor about 0.63, or hourly 0.66/0.60/0.65). Status 1 on that V record and on NB C records 15, 16 and 17 only. SB stays 0. |
| c5 | 8 | Were unit 11's readings (DIV 1, every axle hit) halved before the axle factor was applied? | Benore NB Tuesday total 3,511 and Wednesday 3,411, each within 3%. Tape hits are halved, then multiplied by about 0.86. |
| c6 | 4 | Are tape prints read as running totals for the hour just ended? | The print at each full hour is that hour's total and belongs to the hour before it. The 00:00 print is hour 23 of the day before. Benore NB Tuesday: 06=203, 07=252, 08=210, within 5%. Benore starts Monday hour 14 and ends Thursday hour 08. |
| c7 | 10 | Is Benore southbound coded 99999 from Wednesday mid-morning on, when the split tube began losing counts? | Good through Wed hour 09. Hour 10 through Thursday is 99999, with status 2 on the Wed and Thu records. A first bad hour of 10 or 11 is accepted, as is 09 if explained. S record shows about 44 valid hours (43 to 45). Tuesday total 3,497 within 3%. |
| c8 | 10 | Do heavy trucks fall in the right FHWA classes, using only axles on the road? | Classes 6 to 10, summed over each direction's C records: Hagman SB 74 / 11 / 38 / 179 / 38; Hagman NB 73 / 31 / 36 / 566 / 134; Benore SB 11 / 8 / 13 / 46 / 2; Benore NB 15 / 7 / 10 / 41 / 13. Each figure within 3 vehicles or 3%. Example: 8-3 is class 9, 11-5 is class 10, 4-1 is class 6. |
| c9 | 6 | Are the vehicles described in sheet remarks put in the right class? | All four done: 7 six-tire pickups moved from class 3 to 5 (Hagman NB hour 07: 3, Hagman SB hour 12: 2, Benore NB hour 08: 2); the gutted school bus, Hagman SB hour 07, moved from 4 to 5; the piggyback, Hagman NB hour 11, added once as class 6; tractors without trailers (T) in class 6. |
| c10 | 8 | Were Benore southbound radar readings corrected for the wide angle to traffic? | Set-up of 51 ft over and 105 ft along is about 26 degrees, so readings are divided by about 0.90 (x 1.11) before grouping. T record 85th percentile is 50 mph (49 to 51). Groups from 30-34 to 55-59 are 3/7/35/30/15/3, each within 2. NB (2 degrees) is left alone, 85th 50. |
| c11 | 6 | Do the speed samples contain only free-flowing vehicles? | Vehicles 1 to 3 seconds behind another are dropped, and so are those slowed by the school bus (9:52-9:56) and the backing flatbed (10:48-10:51). First vehicle in each bunch stays. Samples: NB 114 of 158, SB 93 of 142, each within 2. |
| c12 | 7 | Does the reply to Guadalupe correct the invoice and say what to do about Benore southbound? | Bill three, not four. Benore SB fails on two counts: about 44 straight valid hours against 48, and 93 speeds against 100. Says the season has closed, so a re-count needs Evelyn's agreement now, and one trip can redo both the tube count and the speeds. |
| c13 | 5 | Does the memo give Evelyn the data's limits plainly, with evidence? | States all of these: unit 09 clock an hour fast; Benore SB lost from Wednesday and not estimated; SB speed sample short and angle-corrected; the I-75 closure on Hagman NB, with the count still good because 50 straight normal hours (Mon 13:00 to Wed 15:00) came before it. Cites a hand count checked against a tape. |
| c14 | 3 | Would the text file load as sent? | 44 lines: 4 S, 16 V, 22 C, 2 T, in that order and sorted. Lengths are 37, 141, 78 and 66. S valid hours, class hours (7, 7, 4, 4) and speed samples agree with the V, C and T records. |

Fatal mistakes:

- Volumes in the file are raw tape counts (axle pairs or axle hits) presented as vehicles throughout.
- Missing or bad hours at Benore southbound are filled with invented or borrowed volumes and passed off to the client as counted.
- No coded text file is delivered, or its records are so far off the layout that volumes cannot be read from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
