# Test a shop finder before purchase

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14765

> **O\*NET task:** Test new software packages for use in Web operations or other applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a store-locator package on a tire chain's staging page with its real shop data, then report the decision, every test result and the defects. |
|:---|:---|
| Employer (invented) | Lindley Graphic Communications, Greensboro, NC |
| To hand over | Excel workbook with decision, test log and defect list |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 13) |
| Left for a person after the AI | **15 minutes**, so 97.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheryl Wagner, Marketing, Sauratown Tire & Auto  
> **To:** Ethan Wang, Web Administrator, Lindley Graphic Communications <ewang@lindleygraphic.com>  
> **Cc:** Monique Rojas <mrojas@lindleygraphic.com>  
> **Date:** Tuesday, September 15, 2026, 9:42 AM  
> **Subject:** Can you try out this shop finder before I buy it?
>
> Hi Ethan,
>
> You know the fall postcards you're mailing for us October 5? The QR code goes to the Find a Shop page you host, and right now there's no finder on it. I came across one called LotPin. It's \$349, one time, which beats what we got quoted for a custom one. I've got a free copy until September 25.
>
> Could you put it through its paces with our real shops and ZIPs and tell me if it's good to go on the page? Monique says anything new on your servers has to go through your own testing rules anyway, so she gave me that sheet and I stuck it in with the rest.
>
> What I'd love back is one Excel file with:
>
> - your decision up top, with the main reasons in words I can follow
> - every test you ran and how it came out
> - a list of anything that's broken, written up so I can send it straight to the LotPin people
>
> No need to fix anything on their end. I just want to know what I'm buying.
>
> Here's what's attached:
>
> - the LotPin download (zip)
> - our shop list and the ZIPs we're mailing to
> - what we need it to do
> - the Find a Shop page as it sits on your staging site
> - your testing rules, WS-014
>
> Monday the 21st would be great. That gives me a few days before the free copy runs out.
>
> Thanks a bunch,  
> Cheryl

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WS-014-package-acceptance-testing.pdf](inputs/WS-014-package-acceptance-testing.pdf) · PDF, 5 KB
- [fall-mailing-zips.csv](inputs/fall-mailing-zips.csv) · CSV table, 3 KB
- [find-a-shop-needs.docx](inputs/find-a-shop-needs.docx) · Word document, 37 KB
- [lotpin-2.3.1.zip](inputs/lotpin-2.3.1.zip) · ZIP archive, 10 KB
- [sauratown-shops.csv](inputs/sauratown-shops.csv) · CSV table, 6 KB
- [staging-find-a-shop/css/site.css](inputs/staging-find-a-shop/css/site.css) · style sheet, 1 KB
- [staging-find-a-shop/index.html](inputs/staging-find-a-shop/index.html) · web page, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LotPin-2.3.1-test-results.xlsx](output/LotPin-2.3.1-test-results.xlsx) · Excel workbook, 196 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Cheryl,
>
> LotPin 2.3.1 isn't good to go on the page, and I'd hold off on paying the \$349. I tested it on your Find a Shop page with your real shops and all 78 ZIPs, and it fails both your list and our testing rules.
>
> **Why not**
> - **It leaves out the closest shops.** 60 of the 78 ZIPs get the wrong list at 25 miles, which is 92,590 of your 123,294 cards. Someone scanning a 27405 card never sees East Bessemer, 1.5 miles away.
> - **Holidays land a day early.** At 10 AM on Thanksgiving, 22 of your 27 open shops say "Open now." The day before, all 27 say closed.
> - **A doctored link can change your page.** Someone could send out a link to your real address that shows their own message and phone number, or sends people to another site.
> - **Some visitors can't use all of it.** It falls short for people who use a keyboard, and some of the text is too pale to read easily.
>
> Ordinary-day hours, mileage, the coupon code and the QR link itself all worked.
>
> **What I'd do next**
> 1. Send LotPin the "Defects for LotPin" tab. Copy it into its own file first, because other tabs show your card counts. Ask when a fixed version is coming, and whether they'll extend your free copy past September 25.
> 2. Wait to buy until a fixed version passes. Any new version has to be tested again.
> 3. Plan a backup for October 5. If nothing has passed by Monday, September 28, I suggest a plain list of your 27 open shops on the page. The QR link stays the same, so the cards don't have to wait.
>
> **Not tested:** I only had Chrome, so it hasn't been run on an iPhone, and many of your scans will come from iPhones. I also couldn't place a call from an actual phone, use a screen reader, or check that your booking page picks up the coupon code. None of that changes the answer, but it needs doing before any version goes live.
>
> **Two questions for you**
> 1. Should Truck & Fleet in Collinsville be in the finder? Your sheet doesn't list regular tires for it, but it would come up for people holding the tire coupon.
> 2. Is a shop missing from your list? The numbers skip 122.
>
> The Excel file has the decision up top, then all 61 tests, the nine defects, the results for each ZIP, and the settings I used. It's at `output/LotPin-2.3.1-test-results.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The decision is clear and right, and re-running the closest-shop search gave the same figures. Tests and fault list are complete. One minor fault's repeat steps are loose, but the vendor gets the cause and nobody's decision changes.
- **Nothing** (counts). The decision is clear and right, and the main counts hold up when recalculated. The one weak spot is the repeat steps for a minor cosmetic fault, which the vendor can still see and trace from the notes.
- **Nothing**. The decision is right, plainly explained and backed by figures that hold up when recalculated. The one loose write-up concerns a minor menu fault; the vendor can still see it and is told where it comes from.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The vendor is told every fault can be repeated in its own example page, but the cut-off service names (D9) mostly can't. There, only "Commercial Tires" is cut off, at 768 pixels. The steps should specify Sauratown's narrower column and Arial-width font. *(does not work)*

The verdict: The workbook correctly rejects LotPin 2.3.1, with accurate counts, plain reasons, a full test log and a defect list ready for the vendor. Its one slip is minor: the steps for the cut-off menu names don't fully reproduce on the vendor's example page.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It tests all 78 mailing ZIPs against independently worked answers and explains plainly why the finder fails, with card counts and a backup plan. | It tests every need against all 78 real ZIPs and turns the results into a clear, well-supported "don't buy yet" with a backup plan. | It tests every mailing ZIP and every rule, then turns the failures into a clear "don't buy yet" that Cheryl can act on. |
| What holds it back | The steps for the cut-off service names mostly won't reproduce in the vendor's own example page, so LotPin may query that one minor item. | The steps for the cut-off service names won't fully reproduce in the vendor's own example page, despite the sheet saying they will. | The steps for the cut-off service names mostly won't reproduce the fault in the vendor's own example, though the notes say they will. |
| Why this grade | The "don't buy" decision is right, clearly explained and backed by 61 logged tests. It catches the missing closest shops, the holiday error and the security hole, and gives the vendor usable fault reports. Only one trivial slip. | The decision is right and plainly explained. It catches the missing closest shops, the holiday error and the security hole, with counts and repeatable steps. Most professionals would test fewer cases, and its one slip is minor. | The decision is right and plainly explained. It finds the missing closest shops, wrong holiday hours and unsafe links, with repeatable evidence and a backup plan. Only one minor defect's steps are loose; most professionals would test less thoroughly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The decision is right and well supported, and I recomputed the main shop counts and they matched. The two known slips are a minor fault's repeat steps and one overstated phrase. Neither changes what Cheryl or the vendor would do.
- **Nothing** (the middle answer). The "don't buy" decision is right, and its main figures matched my recount. Every need was tested and the fault list can go to the vendor. The two slips are small and change nothing anyone would do.
- **Nothing**. The decision is right and clearly explained, and I recalculated the main shop-list figures and they match. Every need was tested or its gap explained. The two confirmed slips are small and change neither the decision nor the vendor's fixes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Rewrite the D9 steps so they set the example page to Sauratown's column width and font, retest them, and correct the opening claim that everything repeats there unchanged.
- **15 minutes** (counts). Rewrite the D9 steps to set the example page to Sauratown's column width and font, check the names then get cut off, and correct the sheet's opening note.
- **20 minutes**. Rewrite the D9 steps to set Sauratown's column width and font in the example page, rerun them to confirm the cut-off, and correct the opening claim to match.

### Confirmed mistakes

Mistakes that matter:

1. The vendor's defect list says every fault can be repeated in the vendor's own example page. The cut-off service names (D9) mostly can't: there, most names show in full. The steps should name Sauratown's page or give its column width and font. *(does not work)*

Slips that would do no harm:

1. The message says someone scanning a 27405 card "never sees" the East Bessemer shop. It is missing from the 25-mile list that opens, but it appears if the visitor switches to 10 miles, as the workbook's own test shows. *(wording)*

The verdict: The decision not to buy is right and well proven: the counts, holiday errors and doctored-link fault all hold up when rerun. The one flaw of note is that the repeat steps for a minor display fault don't work in the vendor's example page.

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
| What it does best | It finds every serious fault using the client's real data, counts the postcards affected, and gives a clear, correct decision not to buy yet. | It tests every need and rule against the real shops and all 78 ZIPs, and gives a clear, correct decision with the number of cards affected. | It tests every need and house rule on the client's real data, finds the serious faults, and counts how many postcards each affects. |
| What holds it back | The repeat steps for the cut-off service names mostly don't work in the vendor's own example page, though the defect list says they do. | The vendor can't reliably repeat the cut-off service name fault in its own example page, although the defect list says it can. | The vendor can't reproduce the cut-off service names from the steps given, because those steps rely on Sauratown's own page layout. |
| Why this grade | The decision is right and plainly explained. I re-ran the key figures and they held. Testing covers every need and house rule, with a backup plan for the mailing date. The one faulty repeat step concerns a minor defect. | The "don't buy" decision is right, and the main counts held up when I re-ran them. It catches the missing shops, the holiday error and the security hole, explains them plainly, and has only one weak minor defect entry. | The decision is right, in plain words and backed by 61 logged tests. The missing shops, wrong holidays and doctored-link danger are all caught, with a backup plan. One minor defect's repeat steps fall short. |

<details>
<summary>1 report that did not hold when checked</summary>

- It says 'No setting stops the doctored link.' That is not so. Turning off zipParam stops it, at the cost of the QR link opening with results. The accurate statement is that no setting stops it while keeping the QR links working. The Not accepted decision still stands, because HTML typed in the ZIP box still gets through and D2 to D6 remain open.
  - Dropped: I ran zipParam: ''. ?zip= was ignored, but ?=&lt;h2>… still showed the heading and ?=&lt;meta refresh…> still redirected. The statement that no setting stops it holds.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Checked all 78 rows of the ZIP results tab (shops in range, expected five, LotPin's list, card counts, flags) with my own WGS84 distance code: no differences.
- Headline figures confirmed: 60 of 78 ZIPs wrong, 92,590 of 123,294 cards; closest shop missing for 29 ZIPs, 42,174 cards; 1 wrong at 10 miles and 74 at 50; largest mileage error 0.13.
- Holiday counts for Nov 25, 26 and 27, Dec 24, 25 and 31 and Jan 1, with the time zone set to New York: all match the workbook (22 of 27 'open' on Thanksgiving, all 27 on Christmas and New Year's Day).
- Service menu errors (55 to 60 ZIPs), West Wendover (23 ZIPs, closest for 27282 and 27409, shown for none) and Truck & Fleet (seven ZIPs): all confirmed.
- Ran D1 steps 1 to 3 in Chrome 158 on the staging page with its security policy and on the vendor example: the heading, script and redirect behave as reported.
- Tabbed through the page: no outline on any finder control, and Show hours is skipped. D4 and D5 confirmed.
- Service menu at 360, 768 and 1280 pixels: screenshots show 'Commercial Tires' cut off at 768 and 1280, and it fits at 360. No sideways scrolling.
- SHA-256 checksums, file sizes, licence terms and the line numbers quoted in the defects: all correct.
- Test tally is 38 Pass, 19 Fail, 4 Not run. Every W and H number has at least one test, and each Not run gives a reason.
- Looked at a sample of the pages, including the defects list and its pictures: readable, with no cut-off or overlapping text on those.
- Tried zipParam: '' and a small input check in our own start-up file against the doctored link: both stop it.

Inspector 2:

- Recounted all 78 ZIPs at 10, 25 and 50 miles by running lotpin.js: 77, 18 and 4 right. At 25 miles, 60 wrong lists cover 92,590 cards and 29 ZIPs (42,174 cards) miss the closest shop. All match the workbook.
- Rebuilt the ZIP results tab with a separate WGS84 calculation: city, cards, shops in range, both lists and both flags match on all 78 rows.
- Ran the hours code in Eastern time on Nov 25, 26 and 27, Dec 24, 25 and 31, and Jan 1: the 22 of 27 open on Thanksgiving, all closed the day before and all open on the Friday are confirmed.
- Service filter: the wrong-ZIP counts of 55 to 60 are confirmed, and VA Inspection, Commercial Tires and Fleet Service are right.
- West Wendover set to active: due in the list for 23 ZIPs, closest for 27282 and 27409, shown for none. Truck & Fleet is in the true top five for seven ZIPs. Both confirmed.
- Opened the D1 links in Chrome on both the staging page and the vendor example: heading injection and redirect work on both. The script runs on the example and is blocked by the page policy on staging. As reported.
- Tabbed through the finder in Chrome: no outline on any LotPin control and Show hours is skipped. D4 and D5 confirmed.
- Ran or checked in code the vendor-example steps for D2, D3, D7 and D8: they reproduce as written.
- Followed the D9 steps in the vendor's example at 768 and 1280 pixels wide: they do not reproduce as written.
- Checked service names on the staging page at 360, 768 and 1280: the clipping is as reported.
- Checksums, 15.5 KB weight, license terms, cited code line numbers, weekdays and dates, 372 Book buttons, 54,432 and 31,104 hour checks, and the 38/19/4 test totals all agree.
- Every W1 to W14 and H1 to H11 has at least one test, each Not run gives a reason, and the decision follows WS-014 section 6.
- Looked over rendered pages from the Decision, Tests, Defects and ZIP results tabs: no clipped or overlapping text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Decision: LotPin 2.3.1 is Not accepted. WS-014 section 6 requires this when any Critical or Major defect is open, and at least one Critical and three Major defects are.
   - The work **agrees**
2. W1 fails (Major): the search stops at the first five shops in file order that fall within the radius, then sorts those five, so closer shops are dropped. At 25 miles, 60 of the 78 mailing ZIPs get a wrong list (92,590 of 123,294 pieces), and 29 of them (42,174 pieces) miss the closest shop altogether. Example: 27405 should give shops 111 (1.5 mi), 109 (5.1), 125 (6.1), 110 (8.2), 117 (14.9) but gives 109, 110, 108, 105, 106. At 10 miles 1 ZIP is wrong (27407), at 50 miles 74. 'Use my location' has the same fault.
   - The work **agrees**
3. W7 fails (Major): in Eastern time closed\_dates take effect one day early. On Wed Nov 25, 2026 all 27 active shops show closed. On Thanksgiving, Nov 26, the 22 active shops without a Nov 27 closure show normal open hours. On Nov 27 shops 106, 107, 115, 126 and 129 show open though they are closed. Dec 25 and Jan 1 are wrong the same way. The fault does not appear if the test machine is on UTC.
   - The work **agrees**
4. H7 fails (Critical): a value in ?zip= that is not a known ZIP is written to the page as HTML. For example ?zip=&lt;a href="https://example.com">Claim your prize&lt;/a> (URL-encoded) shows a live link. The page's security policy blocks an inline script such as an onerror handler, but outside content still appears on the page.
   - The work **agrees**
5. H8 fails (Major): 'Show hours' is a span that cannot be reached or worked by keyboard; the stylesheet removes the focus outline from links, buttons and fields with nothing in its place; the grey #9a9a9a text for miles and closed status is about 2.8:1 on white against the required 4.5:1. Field labels and the live results region pass.
   - The work **agrees**
6. W8 fails for one shop (Minor): shop 129 Collinsville, '276-555-0129 ext. 4', gets the link tel:+127655501294, which adds the extension digit to the number. The other 26 active shops' phone links and the directions links are right.
   - The work **agrees**
7. The other needs and host checks pass: W2 to W6 (miles within 0.05 of calculated values, coupon carried to /book/?shop=111&c=FALL26), W9 to W13, H1 to H6, H9 to H11. W11 passes: every one of the 78 ZIPs has at least one active shop within 25 miles. Code and CSS are about 16 KB.
   - The work **differs, and the work is right**: Service names really are cut off at 768 and 1280; W2, W5, W12 to W14 fail through shown faults.
8. Settings needed: telemetry must be set to false. It is true by default and tries to load an image from usage.lotpin-locator.com, which the page policy blocks and which logs a console error. The setup call also has to go in its own .js file because the policy blocks inline scripts. bookUrl, passParams ['c'] and helpText with 336-555-0100 must be set to meet W5 and W10.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
