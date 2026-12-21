# Build manure spreading files for Edwards Dairy

[All jobs](../../../README.md) › [Science](../../README.md) › [Geographers](../README.md) › everyday assignment for O\*NET task 5514

> **O\*NET task:** Provide geographical information systems support to the private and public sectors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare tractor display shapefiles and an acreage sheet showing where manure can be spread on 13 dairy fields and whether 3.8 million gallons fits. |
|:---|:---|
| Employer (invented) | Red Banks Cooperative, Green Bay, WI |
| To hand over | Zipped shapefiles and Excel acreage sheet |
| Time a person needs from scratch | **7 hours** (three estimates: 6, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Julia Kowalski <jkowalski@redbankscoop.com>  
> **To:** Brittany Choi, GIS Specialist <bchoi@redbankscoop.com>  
> **Date:** Tuesday, June 9, 2026, 8:14 AM  
> **Subject:** FW: Edwards Dairy summer pumping
>
> Brittany,
>
> Raul's request is below. Please put together the applicator files and an acreage sheet for Edwards Dairy by Monday, June 15. I'll send both on to Raul and Timothy.
>
> 1. **Applicator files:** one zip with the SPREAD and NOSPREAD shapefiles, set up as in AG-14. Only the 13 fields in the plan. The boundary file has the whole farm.
> 2. **Acreage sheet (Excel):** one row per field with boundary acres, no-spread acres, spreadable acres, method, rate, gallons, and which setbacks took the ground. Total it at the bottom and show how that compares with the gallons Timothy has to move. If it won't all fit, the rest waits for corn ground this fall, so I need to know how much that is. Raul will print this, so keep it to one page.
>
> Everything is attached: plan, AG-14, field boundaries, county hydrography, the state bedrock depth layer, our grassed waterways, and the points Emeka and Lori collected in April.
>
> Thanks,  
> Julia Kowalski  
> Agronomy Services Manager, Red Banks Cooperative, Green Bay
>
> ---------- Forwarded message ----------  
> **From:** Raul Carter, Carter Custom Pumping  
> **Date:** Monday, June 8, 2026, 4:52 PM  
> **To:** Julia Kowalski  
> **Subject:** Edwards Dairy summer pumping
>
> Julia,
>
> We start on Timothy's hay ground July 6. Can you get me the files for the tractor displays, where we can go and where we can't, same as last year? Both tractors read shapefiles.
>
> I also need spreadable acres and gallons by field so I can plan hose moves. Timothy says 3.8 million gallons in the east lagoon. Is there room for all of it on these fields?
>
> Raul

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AG-14\_setbacks\_and\_applicator\_files.docx](inputs/AG-14_setbacks_and_applicator_files.docx) · Word document, 37 KB
- [EDW-26-S\_application\_plan.xlsx](inputs/EDW-26-S_application_plan.xlsx) · Excel workbook, 6 KB
- [EdwardsDairy\_boundaries\_2026.zip](inputs/EdwardsDairy_boundaries_2026.zip) · ZIP archive, 14 KB
- [bedrock\_depth\_clip.zip](inputs/bedrock_depth_clip.zip) · ZIP archive, 12 KB
- [county\_hydrography\_clip.geojson](inputs/county_hydrography_clip.geojson) · map data, 19 KB
- [grassed\_waterways.geojson](inputs/grassed_waterways.geojson) · map data, 9 KB
- [scouting\_points\_2026.csv](inputs/scouting_points_2026.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EdwardsDairy\_Summer\_2026.zip](output/EdwardsDairy_Summer_2026.zip) · ZIP archive, 102 KB
- [EdwardsDairy\_Summer\_2026\_Acreage.xlsx](output/EdwardsDairy_Summer_2026_Acreage.xlsx) · Excel workbook, 9 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Julia,
>
> The applicator zip and the acreage sheet for Edwards Dairy are ready to send to Raul and Timothy.
>
> **It won't all fit.** At plan rates the 13 fields take 3,645,550 of Timothy's 3,800,000 gallons. That leaves **154,450 gallons** for corn ground this fall. The fields total 706.9 boundary acres, with 76.4 no-spread and 630.5 spreadable.
>
> **For Raul**
> - Long Hay is the only field that loses no ground, so it is in SPREAD but not in NOSPREAD.
> - Park 60 loses the most ground, 15.1 acres. Most of that is the 1,000 ft setback from the mobile home park well across the line.
> - The grassed waterway also cuts Park 60 into two separate pieces, 11.7 acres on the west and 31.4 on the east. That matters for hose moves.
> - In Barn Side, the waterway and ditch setbacks cut off a 0.3-acre corner. It went to no-spread under the 1-acre rule.
>
> **One point to confirm:** in East Hay, Emeka coded P19 as a sinkhole, but his note says "Depression, takes water in spring." I kept the full 300 ft setback, which takes 6.3 acres, or about 25,000 gallons. If it turns out not to be an opening to bedrock, that ground comes back. The total would still be about 129,000 gallons short.
>
> **How I worked it**
> - I used the drawn boundaries, not FSA acres, so some fields differ from the plan. Ledge South is the biggest difference, at 69.9 acres against 67.3 FSA.
> - Gallons are figured from acres rounded to 0.1, so Raul can check them by hand from the printout.
> - I added a plan order column to the sheet to help him plan hose moves.
> - I reopened the finished shapefiles and checked them against every setback, and they were clean. I could not load them on a tractor display, so Raul should try them on both tractors before July 6.
>
> Files are in output/:
> - EdwardsDairy_Summer_2026.zip
> - EdwardsDairy_Summer_2026_Acreage.xlsx
>
> Brittany

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt every setback from the source files. All 13 fields matched on shape, acres, gallons and reasons. The map files follow the house rules, and the one-page sheet clearly shows 154,450 gallons left for fall.
- **Nothing** (counts). I recalculated every field from the source maps. The acres, gallons, setback reasons and tractor map shapes all matched. The one-page sheet clearly shows 154,450 gallons must wait for fall.
- **Nothing**. I recalculated every field from the source maps and the acres, gallons and no-go areas all matched. The tractor files follow the office's rules, and the one-page sheet clearly shows 154,450 gallons must wait.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The tractor maps and the one-page acreage sheet are correct and ready to use. Redrawing every setback from the source files gave the same ground, acres and gallons, including the 154,450 gallons that must wait for fall. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Every field's spreadable acres, setback codes and gallons match an independent rebuild from the source layers, and the map files follow AG-14 exactly. | Every field's acres, gallons and setback codes match an independent rebuild from the source layers, and the map files follow the AG-14 sheet exactly. | Every field's spreadable area, setback codes and gallons match an independent rebuild from the source layers, and the tractor files follow the co-op's specification exactly. |
| What holds it back | It comes with no cover note listing choices made, such as which wells were skipped or which shallow-rock areas counted. | It has no cover note or overview map, so Julia must trust the setback choices, such as skipped sealed wells, without seeing them explained. | It has no covering note, and does not point out things Julia might want to know, such as which features outside the fields took ground. |
| Why this grade | I rebuilt the setbacks from the source maps and got the same 3,645,550 gallons, leaving 154,450 for fall. The tractor files are clean and the sheet prints on one page. Many professionals would slip on at least one setback rule. | I recalculated all 13 fields and got the same acres, gallons and 154,450-gallon shortfall. The tractor files are built to specification, the sheet prints on one page, and it avoids traps many people would hit. | I rebuilt the setbacks from the raw maps and got the same acres and the same 154,450-gallon shortfall. The files load cleanly, and the one-page sheet answers the hauler's question. Many professionals would slip on at least one setback. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every field from the source maps, and the acres, gallons, setbacks and map files all match. The message names the wrong field as losing most ground, but the sheet is right and nobody's decision changes.
- **Nothing** (counts). I recalculated all 13 fields, and the map files, acres and gallons match the co-op's rules. The only slip is a cover-note remark naming the wrong field as losing most ground; the printed sheet shows it correctly.
- **Nothing**. I rebuilt every field's setbacks from the source files, and the acres, gallons and map shapes all matched. The one slip, calling Park 60 the biggest loser by 0.3 acres, is only in the cover message and changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message says the field Park 60 loses the most ground, at 15.1 acres. East Hay loses more, at 15.4 acres, as the acreage sheet and map files correctly show. No acres or gallons change. *(fact or figure)*

The verdict: The map files and one-page acreage sheet are accurate and follow the co-op's setback rules, correctly showing 154,450 gallons will not fit. The only error is a sentence in the message naming the wrong field as losing the most ground.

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
| What it does best | Every setback, acreage and gallon figure matches an independent rebuild, and the map files follow the co-op's specification exactly. | Every setback is applied at the right distance, so the tractor files, acres and 154,450-gallon shortfall can be relied on. | Every setback is applied correctly, so the tractor files, acreage sheet and 154,450-gallon shortfall all agree and can be used as they are. |
| What holds it back | The cover message names Park 60 as losing the most ground, when the sheet shows East Hay loses slightly more. | The cover message names Park 60 as losing the most ground, when the sheet correctly shows East Hay does. | The message wrongly names Park 60 as the field losing the most ground, when East Hay loses slightly more. |
| Why this grade | The maps and one-page sheet are correct and ready to use. They catch traps many would miss, flag a doubtful sinkhole and state the shortfall plainly. The only slip is one harmless sentence in the message. | My own recalculation matched the files on all 13 fields. The one-page sheet answers whether the manure fits, and the message flags a doubtful sinkhole and a split field. The only slip is one harmless sentence in the message. | My own recalculation matched its acres and setbacks. The files follow the co-op's rules, the one-page sheet answers the gallons question, and it flags a doubtful sinkhole. The only slip is one harmless sentence in the message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 13 fields from inputs/ in EPSG 7591 with AG-14 setbacks: boundary, no-spread and spreadable acres all match the sheet to 0.1
- Compared submitted SPREAD polygons with my own: the difference is under 0.001 acre in every field, with no meaningful overlap with NOSPREAD or spill past the boundaries
- Checked setback codes per field, including off-field features, AW/EN/RK points with no setback, and the bedrock &lt;2 ft class only: all REASON lists are correct
- Checked leftover pieces: Barn Side 0.29 acre goes to SM; Park 60 is in two pieces of 11.7 and 31.4 acres, as stated
- Recalculated gallons: 3,645,550 fit and 154,450 are left over; methods, rates and plan order match the plan
- Checked the zip: name, two shapefiles, WGS84, required attributes, valid geometry, one record per field, Long Hay left out of NOSPREAD
- Checked the sheet print setup: landscape, fits one page, and the page image is readable
- Checked the message claims: P19 takes 6.34 acres, about 25,000 gallons, leaving about 129,000 short (right); Ledge South has the largest FSA difference (right); Park 60 loses the most ground (wrong)

Inspector 2:

- Rebuilt all 13 fields from inputs/ in EPSG 7591 with the AG-14 setbacks by method: every field's spreadable area matches SPREAD.shp to within 0.001 ac; total 630.5 ac
- Gallons recomputed from acres to 0.1 x plan rate: 3,645,550 fit and 154,450 do not, same as the sheet and message
- Methods, rates and plan order checked against EDW-26-S rev. 2: all match
- Setback codes per field checked against the features that actually reach in, including off-field wells, the stream east of the Ledge fields and bedrock &lt;2 ft: all match, in both the sheet and REASON
- Filled wells, field entrances and rock piles correctly given no setback; the under 1 acre rule applied only to the 0.29 ac Barn Side piece
- Shapefiles: 13 SPREAD and 12 NOSPREAD records, WGS84, attributes as in AG-14, valid geometry, no real overlap, gap or spill outside the boundaries; Long Hay left out of NOSPREAD
- Park 60 pieces: 11.7 ac west and 31.4 ac east, confirmed
- Dropping the P19 sinkhole setback returns 6.3 ac, about 25,000 gal, leaving about 129,000 gal short: confirmed
- Ledge South is the biggest difference from FSA acres (69.9 against 67.3): confirmed
- Sheet formulas, totals and one-page landscape print setup: fine
- Message's field rankings compared with the sheet: the claim about which field loses the most ground is wrong

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Totals for the 13 plan fields in EPSG 7591: about 706.9 boundary acres, 76.4 no-spread, 630.5 spreadable (about +/-0.5 ac depending on buffer arc resolution). Boundary minus the union of all setbacks, overlaps counted once.
   - The work **agrees**
2. Gallons at plan rates total about 3,645,550 (within about 5,000), from spreadable acres to 0.1 times the rate.
   - The work **agrees**
3. It does not all fit: 3,800,000 less about 3,645,550 leaves about 154,000 gallons (about 4%) for corn ground in the fall. Using full boundary acres would wrongly show room for about 4.05 million.
   - The work **agrees**
4. By field, boundary/no-spread/spreadable acres, gallons, setbacks that took ground: ED-01 54.3/2.0/52.3 ac, 339,950 gal, GW | ED-02 31.9/2.0/29.9 ac, 194,350 gal, PW;TI | ED-03 36.6/1.2/35.4 ac, 230,100 gal, DI;TI;GW;SM | ED-05 46.5/0.0/46.5 ac, 186,000 gal, none | ED-07 45.2/1.6/43.6 ac, 283,400 gal, TI;GW | ED-08 62.7/14.3/48.4 ac, 242,000 gal, ST;SH;BR | ED-09 69.9/10.6/59.3 ac, 296,500 gal, ST;SH;BR | ED-10 60.6/15.4/45.2 ac, 180,800 gal, ST;PW;SH | ED-11 70.6/3.3/67.3 ac, 437,450 gal, PO;GW | ED-12 58.3/15.1/43.2 ac, 302,400 gal, CW;TI;GW | ED-13 39.0/1.2/37.8 ac, 264,600 gal, GW | ED-15 68.6/1.4/67.2 ac, 470,400 gal, ST | ED-16 62.7/8.3/54.4 ac, 217,600 gal, ST;BR
   - The work **agrees**
5. ED-05 loses no ground: its shallow rock is in the 2-5 ft class, which stays open. It is in SPREAD and left out of NOSPREAD, so SPREAD has 13 records and NOSPREAD has 12.
   - The work **agrees**
6. ED-12 loses about 13.2 ac to the 1,000 ft community well setback from a well outside the field. The waterway leaves it in two pieces, about 11.7 and 31.4 ac, both kept.
   - The work **agrees**
7. ED-03 has one leftover corner of about 0.29 ac cut off by waterway GW-1; it is under 1.0 acre and goes to no-spread as SM.
   - The work **agrees**
8. Hay fields ED-05, ED-10 and ED-16 are surface applied, so the 200 ft stream setback applies (ED-10 about 8.5 ac, ED-16 about 5.5 ac); injected fields use 100 ft. Filled and sealed wells in ED-03 and ED-15 (P05, P26) get no setback.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
