# Build the January home page ad rotation

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14760

> **O\*NET task:** Develop and implement marketing plans for home pages, including print advertising or advertisement rotation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Schedule ten vendor ads and nine in-house ads across three home page slots for January, then produce the site's rotation file and an Excel schedule. |
|:---|:---|
| Employer (invented) | Comstock Basin Supply, Reno, NV |
| To hand over | JSON ad rotation file and Excel schedule workbook |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carol Yoshida, Director of Marketing and E-Commerce <cyoshida@comstockbasinsupply.com>  
> **To:** Hassan Kelley, Web Administrator <hkelley@comstockbasinsupply.com>  
> **Cc:** Luis Price, Vendor Programs Manager <lprice@comstockbasinsupply.com>  
> **Date:** Friday, December 11, 2026  
> **Subject:** January 2027 home page ad rotation
>
> Dear Hassan,
>
> Please prepare the home page ad rotation for January 2027. Bookings for the month are closed, and all of the January artwork has been received and approved.
>
> I would be grateful for two files by noon on Thursday, December 17:
>
> 1. The January rotation file for the site, homepage-rotation-2027-01.json, complete and ready to load. It will replace the December file at midnight on January 1.
> 2. The January schedule as an Excel workbook. One sheet should be a calendar of what runs in each slot, on which dates and at what weight. A second sheet should list the vendors, with their run dates, weight and planned impressions against guarantee. Luis will confirm dates with the vendors from this sheet on Friday, December 18, and the branch managers will receive the calendar.
>
> Several vendors have left their dates to us. Please set those dates in accordance with the notes in the booking log and our advertising standards.
>
> The printed January Counter Sale mailer is due in mailboxes on Monday, January 11, and the home page should carry the sale from that morning. Please also ensure that the Sparks Counter Day ad is up from January 4, as Terrence George is relying on it for attendance.
>
> I have attached the following:
>
> - home-page-booking-log.xlsx
> - WEB-07-home-page-advertising-standards.docx
> - home-page-forecast-2027-q1.csv (forecast home page views by day)
> - home-page-creative-2027-01.zip (January artwork)
> - homepage-rotation-2026-12.json (the file now on the site)
> - rotation-file-notes.md
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Carol Yoshida  
> Director of Marketing and E-Commerce  
> Comstock Basin Supply, Reno, Nevada

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WEB-07-home-page-advertising-standards.docx](inputs/WEB-07-home-page-advertising-standards.docx) · Word document, 38 KB
- [home-page-booking-log.xlsx](inputs/home-page-booking-log.xlsx) · Excel workbook, 11 KB
- [home-page-creative-2027-01.zip](inputs/home-page-creative-2027-01.zip) · ZIP archive, 608 KB
- [home-page-forecast-2027-q1.csv](inputs/home-page-forecast-2027-q1.csv) · CSV table, 2 KB
- [homepage-rotation-2026-12.json](inputs/homepage-rotation-2026-12.json) · JSON data, 11 KB
- [rotation-file-notes.md](inputs/rotation-file-notes.md) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [home-page-schedule-2027-01.xlsx](output/home-page-schedule-2027-01.xlsx) · Excel workbook, 13 KB
- [homepage-rotation-2027-01.json](output/homepage-rotation-2027-01.json) · JSON data, 15 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dear Carol,
>
> The January rotation file and the schedule workbook are ready. I checked the rotation file against the module's rejection rules, WEB-07 and the booking log, and it passes. I have not loaded it on the site.
>
> The January Counter Sale goes up at midnight at the start of Monday, January 11. The Sparks Counter Day ad runs from January 4 through the event on January 21. All ten vendors plan at 105% or more of their guarantees.
>
> **Dates we set for vendors**
>
> | Vendor | January dates | Why |
> |---|---|---|
> | Calhoun Water Heaters | 4–17 | Norvane, also water heating, has 18–31 |
> | Brannock Tools | 4–24 | Kestrel is also power tools and cannot start before January 11 |
> | Kestrel Press Tools | 25–31 | The only week left once Brannock has its three |
> | Delmar Pump | 18–31 | First full weeks after stock arrives on January 15 |
> | Larkhaven Commercial | 4–17 | Earliest full weeks, as they asked |
> | Stellmark Fittings | 18–24 | The Counter Day week, as they asked |
>
> **For Luis, before Friday's calls:** Calhoun, Brannock, Kestrel and Delmar have no other January dates that fit our standards. If one of them declines, please tell me before offering anything else. Any date change means reissuing both files.
>
> **House ads**
> - **Lead slot:** The sale ad has 24% to 34% of page views. It is lowest from January 18 to 24, when three vendors share the slot. Online ordering is off the page January 11–15 and 18–24.
> - **Mid slot:** Counter Day has 34%, rising to 37% from January 18 to 21. The driver openings and jobsite delivery ads are off for those four days to make room.
>
> **Before January 1**
> - All 19 images in the artwork zip must be copied to `/assets/home/2027-01/`.
> - The landing pages need a click-through, as I could not open them from here. The ones to check first are the January sale, the price change notice, Counter Day and Kestrel's trade-in section.
>
> **Sending the calendar to branch managers:** Please send only the Calendar sheet, as the Vendors sheet shows every vendor's guarantee. Luis may also prefer to send each vendor only its own row.
>
> Sincerely,  
> Hassan
>
> Files are in output/:
> - homepage-rotation-2027-01.json
> - home-page-schedule-2027-01.xlsx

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

- **Nothing**. The site file follows every loading rule. Dates, ad shares, links and wording match the bookings, standards and artwork. The Excel calendar and vendor sheet agree with it and are clear enough to send out.
- **Nothing** (counts). The site file meets the loading rules I checked, every ad has the right dates, share and link, and the vendor dates follow the booking notes and standards. The calendar and vendor sheet match it and are ready to send.
- **Nothing**. The site file meets every loading rule, all vendor dates and percentages follow the booking notes and standards, and the schedule matches the file. The sale and Sparks event ads start on the days requested.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The rotation file meets the site's loading rules, and every run date, weight, link and image description follows the booking log and advertising standards. The calendar and vendor sheet match it exactly. No mistakes were found, and both files are ready to use.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every vendor date, weight and link follows the standards and booking notes, and the site file should load without changes. | Every open date, weight, link tag and alt text meets the standards, and the site file matches the schedule exactly. | Every open vendor date, weight, link and impression figure follows the standards exactly, and the rotation file would load without changes. |
| What holds it back | Forecast views are typed in as fixed numbers, so the workbook will not update if the forecast changes. | Forecast views are typed in rather than calculated from the daily forecast, so a changed date would need reworking by hand. | The calendar packs 31 narrow day columns onto one page, so it prints small, and vendor-sheet notes are written partly in internal terms. |
| Why this grade | I recalculated every weight and checked the dates, links and image details, and found no errors. The calendar is easy to read and the vendor sheet explains each date. Most professionals would slip somewhere among this many rules. | The site file will load as is, every vendor gets its promised views at the lowest allowed share, rival ads never overlap, and the calendar is clear enough to send straight to branches and vendors. | I recalculated the weights, dates and links and found no errors. Competing vendors never overlap, and the sale and Counter Day ads start on time. The workbook is clear and explains each date chosen. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The site file meets every loading rule, the dates and ad shares follow the booking notes and company standards, and the workbook matches it. Copying images and checking links are normal launch steps, clearly flagged.
- **Nothing** (counts). The site file meets the loading rules, and every date, percentage and link matches the bookings and company standards. The workbook agrees with it, and the message clearly flags the normal launch steps.
- **Nothing**. The site file meets every loading rule, and vendor dates, ad shares and links follow the booking log and company standards. The workbook matches it. Copying images and clicking through links are normal launch steps, clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The rotation file meets the site's loading rules and the company's ad standards, and the workbook matches it day for day. Vendor dates, weights, guarantees, links and image details all check out against the source files, and nothing was found wrong.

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
| What it does best | Every vendor date, weight, link and period follows the standards and booking notes, so the rotation file can be loaded as it stands. | Every date, weight, link and alt text follows the booking log and standards, so the rotation file can be loaded as it stands. | Every date, weight and link follows the standards, so the file loads cleanly and every vendor plans above its guarantee. |
| What holds it back | The calendar prints small on one wide page, and weights appear once per bar, so branch managers must look closely. | The calendar prints small, and the workbook must be split before it goes to branch managers because the second sheet shows vendor guarantees. | Branch managers get the calendar in the same workbook as vendor guarantees, so someone must separate the sheets before sending. |
| Why this grade | I recalculated the weights and checked dates, links and alt text, and found no errors. The schedule is clear, and the message warns which vendors have no other dates and not to share guarantees. Most professionals would slip somewhere. | The file is ready to load, competing vendors never overlap, and every guarantee is met at the lowest allowed weight. The calendar is clear, and the message flags which vendor dates cannot move. Most professionals would slip somewhere. | The site file passes every loading rule, and the tricky vendor date conflicts are solved the only way that works. The schedule is clear, and the note warns which vendors have no alternative dates. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- JSON parses; all 7 periods are contiguous from Jan 1 to Feb 1 with the right offsets; every slot adds to 100; every ad is used and sits in its correct slot
- Recalculated vendor weights from the forecast CSV: all 10 are the lowest whole percentage planning at least 105% of guarantee, and each is constant over its run
- Set the open dates independently from the booking log and WEB-07: Calhoun, Brannock, Kestrel and Delmar each have only one valid placement, and it matches; Larkhaven and Stellmark follow their notes
- Category conflicts: water heating and power tools vendors never overlap, across slots
- Slot rules: at most 5 ads, no vendor above 40, no ad below 10, house share at least 20, dated house ads at least 20; all pass in every period
- Dated house ads (holiday hours, price change, Counter Day, January sale) start and end on the log dates; every standing ad appears during the month
- Links: landing paths match the log, all four tags are present and correct, existing queries are kept, and fragments come after the query string
- Images: all 19 file names match the log and the zip, with exact slot pixel sizes and under 150 KB
- Alt text: compared with each image; sponsor, dates and offers match, and all are 125 characters or less
- Calendar sheet: every merged bar and weight matches the JSON day by day; the page images are readable
- Vendors sheet: dates, forecast views, planned impressions, guarantees and formulas all recompute correctly
- Message claims (sale ad 24-34%, Counter Day 34/37%, online ordering off dates, 19 images, ten vendors at 105% or more) all agree with the files

Inspector 2:

- Rotation file: parses; periods run Jan 1 to Feb 1 with no gap or overlap; every slot adds to 100; no more than 5 ads per slot; every ad is used and in its right slot. Passes.
- Vendor weights recalculated from the forecast: all ten are the lowest whole percentage that plans at least 105% of guarantee, and none is above 40. All match.
- House ads: at least 20 in every slot, dated house ads at least 20 each, no ad below 10, every standing ad appears in the month. Passes.
- Run dates: whole Monday to Sunday weeks, no two vendors in the same category at once, and all booking log notes met (Kestrel after 1/11, Delmar after 1/15, Stellmark in Counter Day week, Larkhaven earliest). Passes.
- Cancelled Moorfield booking and the February and March bookings are correctly left out. Sale starts Jan 11, Counter Day runs Jan 4 to 21, price change ends Jan 15, holiday hours end Jan 3. Correct.
- Links: paths match the log, existing queries kept, section links placed after the tags, all four tags correct for all 19 ads. Passes.
- Images: all 19 file names match the zip and the log, at exact slot sizes and under 150 KB. Passes.
- Alt text: compared with each piece of artwork; wording, dates and offers agree, sponsor is named, and all are 125 characters or less. Passes.
- Calendar sheet compared day by day with the rotation file: all 376 ad-days and weights are identical.
- Vendors sheet: forecast views, planned impressions, percentages, guarantees and dates recalculated and all correct. WEB-07 section 7 fields are all present.
- Message: dates, weight ranges, days house ads are off the page, image count and the claim that four vendors have no other dates were checked and hold.
- Page images of both sheets viewed: nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Open run dates: Calhoun Jan 4-17 (Norvane, same category, is fixed Jan 18-31); Brannock Jan 4-24 and Kestrel Jan 25-31 (same category, Kestrel not before Jan 11, Brannock needs three consecutive weeks); Delmar Jan 18-31 (stock arrives Jan 15); Larkhaven Jan 4-17 (earliest full weeks); Stellmark Jan 18-24 (requested week, and it fits at 23+29+24 = 76, leaving 24 for the sale ad).
   - The work **agrees**
2. Lead slot, weight = lowest whole percent planning at least 105% of guarantee: Auberon HP-0418 Jan 1-31, 56,850 forecast views, weight 23, 13,076 planned against 12,000; Calhoun HP-0426 Jan 4-17, 27,920 views, weight 31, 8,655 against 8,000; Norvane HP-0423 Jan 18-31, 27,690 views, weight 29, 8,030 against 7,500; Stellmark HP-0429 Jan 18-24, 13,420 views, weight 24, 3,221 against 3,000.
   - The work **agrees**
3. Mid slot, same rule: Tracewell HP-0421 Jan 1-31, 56,850 views, weight 19, about 10,802 planned against 10,000; Brannock HP-0427 Jan 4-24, 41,340 views, weight 23, 9,508 against 9,000; Delmar HP-0433 Jan 18-31, 27,690 views, weight 21, 5,815 against 5,500.
   - The work **agrees**
4. Tile slot, same rule: Ashgrove HP-0419 Jan 1-31, 56,850 views, weight 21, about 11,938 planned against 11,000; Larkhaven HP-0430 Jan 4-17, 27,920 views, weight 19, 5,305 against 5,000; Kestrel HP-0432 Jan 25-31, 14,270 views, weight 26, 3,710 against 3,500.
   - The work **agrees**
5. The month breaks into at least seven periods, starting Jan 1, 4, 11, 16, 18, 22 and 25 and ending Feb 1 at 00:00 -08:00. The Jan 16 and Jan 22 breaks come from the price change notice ending Jan 15 and Counter Day ending Jan 21. Extra breaks are acceptable if only house weights change.
   - The work **agrees**
6. Dated house ads, each at weight 20 or more throughout: holiday hours Jan 1-3 (Tile), price change Jan 1-15 (Lead), Counter Day Jan 4-21 (Mid), January Counter Sale Jan 11-31 (Lead, exactly 24 on Jan 18-24 because the sale needs 20 and no other ad can run below 10). The split among other house ads is open; every slot totals 100 and all five standing ads appear during the month.
   - The work **agrees**
7. The file holds 19 ads (10 vendor, 9 house). Moorfield HP-0424 is cancelled and left out, and February and March bookings are left out. The January forecast totals 56,850 home page views.
   - The work **agrees**
8. Links carry the four utm tags with the lower-case booking number. Norvane and Tracewell addresses already have a query, so the tags join with &. Kestrel, drivers and holiday hours addresses have a section link, so the tags go before the #, for example https://www.comstockbasinsupply.com/brands/kestrel/press-tools?utm_source=homepage&utm_medium=banner&utm_campaign=hp-0432&utm_content=tile#trade-in.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
