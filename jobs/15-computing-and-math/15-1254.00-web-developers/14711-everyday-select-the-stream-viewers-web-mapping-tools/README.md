# Select the stream viewer's web mapping tools

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14711

> **O\*NET task:** Select programming languages, design tools, or applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the map library, basemap, address search and chart library for a nonprofit's new water-quality map, and work out three years of service fees. |
|:---|:---|
| Employer (invented) | Meridian Hill Mapworks (a seven-person web mapping studio), Washington, DC |
| To hand over | Word recommendation and Excel cost workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Theresa Murphy <tmurphy@potomactributarywatch.org>  
> **To:** Benjamin Okafor <bokafor@meridianhillmapworks.com>  
> **Cc:** Edward Santos, Carolyn Ortiz  
> **Date:** Tuesday, March 10, 2026, 9:42 AM  
> **Subject:** What to build the new stream viewer with
>
> Hi Benjamin,
>
> Before you start building the new Stream Data Viewer, our technology committee has to approve the tools it will be built with. They meet Tuesday, March 24. I need your recommendation by the end of Thursday, March 19.
>
> Please choose one of each from the shortlist in the requirements: map library, basemap, address search and charts. Send me two files.
>
> 1. A Word document of about four to six pages that the committee can vote from. Say what you chose for each part and why, what you passed over and why, how the full set meets our requirements, what it costs in each of the first three budget years, and anything we would be accepting or need to watch. Include the list of components with exact versions and licenses that our grant asks for.
>
> 2. An Excel workbook with outside service fees month by month, July 2026 to June 2029, for four setups: staying with Google, moving to Mapbox, Halyard for both basemap and search, and our own copy of the basemap with Halyard for search only. Martha will want to try other growth figures, so please keep the formulas live.
>
> On the committee, Edward will read the technical detail. Martha Papadakis, our treasurer, and Gloria Montgomery, our chair, are not technical and need to be able to follow the document too.
>
> Attached:
> - Requirements, version 1.2
> - 2025 usage and Google charges, from Edward
> - Henry's test results from last week
> - Henry's notes on prices, licenses and terms
> - The Halyard quote
> - Section 7 of our grant agreement
>
> Thank you,
>
> Theresa Murphy  
> Program Director, Potomac Tributary Watch  
> Washington, DC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HEF\_Grant\_2025-117\_Section\_7.pdf](inputs/HEF_Grant_2025-117_Section_7.pdf) · PDF, 3 KB
- [Halyard\_Quote\_HM-26-0318.pdf](inputs/Halyard_Quote_HM-26-0318.pdf) · PDF, 3 KB
- [Prices\_Licenses\_Terms\_2026-03-06.docx](inputs/Prices_Licenses_Terms_2026-03-06.docx) · Word document, 39 KB
- [Stream\_Viewer\_Requirements\_v1.2.docx](inputs/Stream_Viewer_Requirements_v1.2.docx) · Word document, 39 KB
- [viewer\_tool\_tests\_2026-03.xlsx](inputs/viewer_tool_tests_2026-03.xlsx) · Excel workbook, 14 KB
- [viewer\_usage\_2025.xlsx](inputs/viewer_usage_2025.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Stream\_Viewer\_Service\_Fees\_2026-2029.xlsx](output/Stream_Viewer_Service_Fees_2026-2029.xlsx) · Excel workbook, 34 KB
- [Stream\_Viewer\_Tools\_Recommendation.docx](output/Stream_Viewer_Tools_Recommendation.docx) · Word document, 102 KB

Stream\_Viewer\_Tools\_Recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Stream_Viewer_Tools_Recommendation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Stream_Viewer_Tools_Recommendation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Theresa,
>
> I've prepared the recommendation for the committee (a five-page Word document) and the fee workbook.
>
> **Recommendation:** build the viewer with MapLibre for the map library and our own copy of OpenStreetMap for the basemap. Use Halyard Maps for address search and Chart.js for charts. Together they meet every "must" requirement except accessibility, which no shortlisted tool provides and we would have to build. The Watch would pay \$360 in outside service fees each year.
>
> | Setup | Year 1 | Year 2 | Year 3 | Within \$1,200 every year? |
> |---|---|---|---|---|
> | Staying with Google | \$3,637 | \$4,349 | \$5,144 | No |
> | Moving to Mapbox | \$574 | \$899 | \$1,276 | No |
> | Halyard for both | \$960 | \$1,170 | \$1,530 | No |
> | **Own basemap, Halyard search** | **\$360** | **\$360** | **\$360** | **Yes** |
>
> The grant also rules out the Google and Mapbox map libraries, because neither has an approved open-source license. Halyard for both is the close alternative, and the document explains that trade-off.
>
> **To settle before you sign Halyard's quote, which is open until April 30:**
> 1. **How does Halyard count a search?** I assumed every suggestion request counts, about 60 units for a typical search. If picking a result counts too, year 3 becomes \$420. If a whole search counts as only 10 units, Halyard for both would come in just under the limit in year 3, at \$1,170. Our own basemap would still be cheaper.
> 2. **Can we have a test key from April?** The quote starts July 1, and the price hold runs from that date.
>
> **To finish before building starts:** the grant's component list has the ten main items with exact versions and licenses. We still need to add the smaller libraries bundled inside MapLibre and Chart.js, plus any map icons and file-conversion tools. The finished list has to reach the Fund before building begins in April.
>
> **My additions for the committee:** I ask it to let you move to Halyard's \$90 plan in any month when searches may outgrow the \$30 one. Even a full year on that plan would cost \$1,080. I also suggest the MIT license for the viewer's own code, but that choice is the Watch's.
>
> **For Martha:** the growth figures to change are the blue cells at the top of the Summary sheet, and everything else recalculates. Build cost and support hours are not included.
>
> Files are in output/:
> - Stream_Viewer_Tools_Recommendation.docx
> - Stream_Viewer_Service_Fees_2026-2029.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The choices, test figures, costs and licenses match the source files, and the formulas are live. One workbook note is loosely worded, but the report gives the higher \$420 case, so the vote is unaffected.
- **Nothing** (counts). The choices fit the rules and test results, and the costs follow from the prices supplied. One workbook note is loosely worded, but the report gives the higher \$420 figure, still far below the limit.
- **Nothing**. The choices follow from the tests, prices and grant rules, the costs check out and the workbook recalculates. One side note misdescribes a costing assumption, but the report gives the dearer case correctly, so no decision changes.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The workbook's Notes sheet calls 60 units a search the dearer of two ways to read Halyard's quote. The report itself gives a dearer one: if picking a result also counts, it is 70 units and year 3 costs \$420, not \$360. *(wording)*

The verdict: The committee can vote from this: the four choices fit the tests, grant terms and fee limit, the costs are right, and the workbook recalculates properly. The only flaw is a workbook note that overlooks a slightly dearer reading of Halyard's quote, which the report discloses.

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
| What it does best | It reaches the right set of tools, proves it against every requirement and grant rule, and says plainly what could go wrong and what to do. | It gives the committee a clear, votable choice, backed by correct fees, live formulas and honest, practical risks with an action for each. | It picks the right set of tools, proves each choice against the test results and grant terms, and gives the committee clear items to vote on. |
| What holds it back | It is dense with tables, and one workbook note misdescribes the dearest reading of Halyard's quote, which the report itself states correctly. | Dense tables carry much of the argument, and one workbook note wrongly calls 60 units a search the dearest reading of Halyard's quote. | The risk and requirements tables are dense for the non-technical readers, and one workbook note disagrees slightly with the report on Halyard's counting. |
| Why this grade | The committee can vote from page one. Costs are right, the workbook recalculates when growth changes, and risks such as search running out or unclear quote wording are caught with practical fixes. Most professionals would miss some of these. | The four choices fit the grant, speed and cost rules, and the fees check out against the source files. It also flags supplier questions, thin margins and hosting renewal that many professionals would miss. The only slip is harmless. | The choices follow the grant and test evidence, the fees are correct and live in the workbook, and the report flags issues many would miss, such as how Halyard counts searches and the web host renewal. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The choices fit the rules and test results, the fees I checked are right, and the workbook recalculates. The slip in the workbook's notes changes no decision, because the document and message both explain the \$420 case.
- **Nothing** (counts). The choices fit the rules, the costs match the source prices, and the workbook recalculates properly. One loose note about search counting changes nothing, because the document and settings sheet already cover the costlier case.
- **Nothing**. The choices follow from the tests, grant rules and fee limit, and the costs agree with the source files. One workbook note is loosely worded, but the document and message both give the costlier case, so no decision changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook's Notes sheet calls 60 units a search the dearer of two ways to read Halyard's quote. The document gives a costlier third: if picking a result also counts, a search costs 70 units and year 3 is \$420, not \$360. *(wording)*

The verdict: The committee can vote from this: the four choices follow from the tests, grant terms and fee limit, the costs are right, and the workbook recalculates properly. The only slip is a workbook note that understates the costliest reading of Halyard's quote, which the document explains correctly.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It picks the one set of tools that passes every rule and backs it with correct, live month-by-month costs and well-spotted practical risks. | It picks the one combination that meets the grant, speed and fee limits, and backs it with correct month-by-month costs and live formulas. | It reaches the right tool set with correct costs, and catches the ambiguous search-counting wording in the supplier's quote before anyone signs. |
| What holds it back | The document is dense with tables, and its risk section packs nine points tightly for two non-technical readers. | The grant's component list is not yet complete, and the dense tables of risks and requirements ask a lot of the non-technical readers. | The document is dense with tables, and the grant's component list still needs the bundled libraries added before it can be sent. |
| Why this grade | The choices, test figures and fees agree with the source files. The committee can vote from page one, the treasurer can change growth figures, and unclear supplier terms are flagged before signing. Only a trivial wording slip was found. | The committee can vote straight from it. The choices are right, the figures match the source files, and it catches risks many would miss, such as how Halyard counts searches and when web hosting expires. Only one harmless slip was found. | The committee can vote from it as it stands. Choices follow the grant, speed and fee rules, the figures match the source files, the workbook recalculates, and real risks come with practical actions. The only slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 36 months for the four setups in separate code from the 2025 usage, price notes and quote. Every monthly fee, yearly total and three-year total matches the workbook, the document and the message.
- Recalculated the workbook in LibreOffice with higher growth, very high growth, negative growth, separate search growth, 1 and 0 extra pick requests, and the Sloop minimum. Totals, plans, flags and checks all updated correctly.
- Checked the alternative Halyard counting claims: \$420 in year 3 if the pick counts, \$1,170 for Halyard for both if a whole search is 10 units, and \$1,080 for a full year on Sloop. All correct.
- Recomputed the medians: map 3.4, 3.1, 3.6, 6.8 and 5.1 s; charts 0.62, 0.58, 0.72 and 0.11 s. All correct.
- Recounted searches within 250 m: Halyard 28, Google 30, Mapbox 29, Nominatim 26, Census 13. All correct.
- Recomputed the WebGL 2 share at 98.5%, upkeep at 9 against 4 hours, and peak host transfer at about 335 GB. All correct.
- Compared all ten component versions and licenses with Henry's notes, and the grant clauses, dates and quote terms with their sources. All match.
- Looked at all five document pages and five of the six workbook page images (not page 5). Nothing unreadable or overlapping, and the chart values match the tables.
- Checked the brief's list: choices, rejections, requirements fit, three-year cost, risks, component list, length, monthly workbook and live formulas are all present.

Inspector 2:

- Rebuilt all 36 months of fees for the four setups from the 2025 use, price notes and Halyard quote. Yearly and three-year totals match the workbook, Word document and message (Google 3,637/4,349/5,144; Mapbox 574/899/1,276; Halyard for both 960/1,170/1,530; own basemap 360 each year).
- Checked the Halyard plan for each month. Sloop is outgrown in June of year 2 and in July, May and June of year 3, as stated. Skiff peaks at 92% in June 2029.
- Checked the other readings of Halyard's counting. If the final pick counts, year 3 is \$420. If a whole search counts as 10 units, Halyard for both is \$1,170 in year 3. Both are as stated.
- Changed growth, search-count and smallest-plan cells and recalculated in LibreOffice. Formulas are live, plans step up correctly, and 'Over largest plan' and beyond-listed-price warnings appear when they should.
- Google tier formula reproduces the March to December 2025 bills to the cent.
- Medians of the map runs (3.4, 3.1, 3.6, 6.8, 5.1 s) and chart runs (0.62, 0.58, 0.72, 0.11 s) match the test file.
- Recounted search hits within 250 m: Halyard 28, Google 30, Mapbox 29, Nominatim 26, Census 13. All match, and the two Halyard misses are quoted correctly.
- Browser share with WebGL 2 comes to 98.53%, matching 98.5%.
- Upkeep of 9 hours against 4, storage of about 13 GB and transfer of about 335 GB in June 2029 all check out.
- Compared the component versions and licenses with Henry's notes. All ten are correct, and the items still to be added are disclosed.
- Checked the grant terms, quote terms and dates (section 7 clauses, April 30 expiry, 36-month hold, \$90 within the grant term, July 31 publication). All are correct.
- Looked at every page image. The document is five pages, and nothing is cut off, overlapping or at odds with the text.
- Checked the request item by item. Both files and every requested part are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Map library: MapLibre GL JS 5.16.0. It is the only candidate that passes both the 4.0 s limit (median 3.4 s with own basemap, 3.1 s with Halyard) and grant clause 7.2. Leaflet is open source but its median is 6.8 s. Mapbox GL JS is fast enough (3.6 s) but under a proprietary license. Google fails both (5.1 s, proprietary) and exceeds the fee limit. WebGL 2 covers 98.53% of 2025 visits against the 97% needed.
   - The work **agrees**
2. Basemap: own Protomaps (.pmtiles) copy on the present host. It has no service fee; the 1.7 GB file fits the 5 GB file limit and 49 GB free; the peak month (June 2029) is about 114,746 loads x 2.3 MB = about 264 GB, under 500 GB; byte ranges work; upkeep is 3 + 6 = 9 hours a year against a limit of 10. Halyard's hosted basemap is the natural fallback, since it works with the same library.
   - The work **agrees**
3. Address search: Halyard on the Skiff plan. It gets 28 of 30 test searches within 250 m, gives suggestions, and may be used on any map. Google (30/30) and Mapbox (29/30) results are tied to their own maps. Nominatim (26/30) bars suggestions. US Census (13/30) has no ZIP codes, places or suggestions.
   - The work **agrees**
4. Charts: Chart.js 4.5.1 with the annotation plugin 3.1.0 and date adapter is the best supported choice (median 0.62 s, 96 KB, MIT, already known to Edward), with the series split at gaps and a data table and summary on the page. ECharts 6.0.0 (0.58 s, 173 KB, Apache 2.0) also passes every must and is the runner-up. Highcharts fails grant clause 7.2. uPlot needs custom code for the limit line and tooltips.
   - The work **agrees**
5. Service fees, years 1 / 2 / 3 / total, from 2025 months x 1.30, then x 1.15 twice, 6 suggestion requests a search: Google \$3,636.84 / \$4,348.88 / \$5,144.18 / \$13,129.90; Mapbox \$573.52 / \$898.72 / \$1,275.80 / \$2,748.04. Rounding of loads may move these by under a dollar.
   - The work **agrees**
6. Halyard for both, at 26 basemap requests a load plus 60 units a search, smallest sufficient plan each month: \$960 / \$1,170 / \$1,530 / \$3,660. Own basemap with Halyard search only: \$360 each year, \$1,080 in total; the busiest month is 550,740 units against 600,000 on the Skiff plan. If Halyard plans are not changed month by month, the first of these costs more and the second is unchanged.
   - The work **agrees**
7. Against the \$1,200 yearly limit: Google fails every year; Mapbox and all-Halyard pass in years 1 and 2 and fail in year 3; own basemap with Halyard search passes every year.
   - The work **agrees**
8. Points to watch: the Skiff plan is about 92% used in June 2029 and stops answering rather than billing more; the Halyard quote must be signed by April 30, 2026; hosting is paid only to December 2028; the component list goes to the Fund before the April build; OpenStreetMap and Halyard credits must be shown.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
