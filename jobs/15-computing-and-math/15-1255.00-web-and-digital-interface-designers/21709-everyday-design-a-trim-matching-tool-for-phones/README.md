# Design a trim-matching tool for phones

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21709

> **O\*NET task:** Research and apply innovative solutions for product design, visuals, and user experience to meet the needs of individual Web development projects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design phone and desktop screens that let owners of old houses match a piece of trim to a millwork shop's stock profiles. |
|:---|:---|
| Employer (invented) | Gwynns Falls Millwork, Baltimore, MD |
| To hand over | PDF of annotated phone and desktop screens with a one-page rationale |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **70 minutes**, so 96.1% of a person's time is saved (three judges: 65 minutes, 70 minutes, 85 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kelly Garrett  
> **To:** Web Design  
> **Date:** Tuesday, August 11, 2026  
> **Subject:** helping people match their old trim on the site
>
> Hey!
>
> So you know the thing where someone walks in with a chunk of door casing from their rowhouse and Hassan finds the match at the counter? I want the site to do that. Right now it's 77 drawings in number order, and most people don't know the number, or even what the thing is called. They give up and drive over, or we never hear from them.
>
> Can you work out the best way to do it and design it? I don't have a picture in my head, so how it works is up to you. Hassan wrote down how he matches a piece (second tab of his counter log) and the site should come up with the same answers he would. Minh sent what he can and can't build.
>
> What I'd like back is one PDF:
>
> - A first page on what you saw in the search data and the log, and why you went the way you did. Keep it short, Jorge will read it.
> - The finished phone screens at 390 wide, all the way from the Profiles page to a sample in the cart. Phone matters most.
> - The desktop version of the start and the results, at 1440.
> - Notes next to the screens so Minh can build it without calling you every ten minutes.
>
> Use real pieces from Hassan's log so we can see it working: 7-19 (the Remington door casing), 7-27 (the dining room crown, nothing exact) and 7-34 (the Reservoir Hill baseboard, nothing close at all). I'd like to see what each of those people gets, and the last one shouldn't be a dead end. Rebecca wants those jobs.
>
> Stick with our current look, it's all on the UI sheet. The drawings are in the SVG file, grouped by profile number, so pull whatever you need.
>
> End of day Monday the 17th would be great. I'm sitting down with Jorge and Minh on Tuesday.
>
> Thanks!  
> Kelly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [counter\_log\_july\_2026.xlsx](inputs/counter_log_july_2026.xlsx) · Excel workbook, 13 KB
- [current\_profiles\_page.png](inputs/current_profiles_page.png) · picture, 158 KB
- [gfm\_logo.svg](inputs/gfm_logo.svg) · drawing (SVG), 14 KB
- [minh\_what\_i\_can\_build.eml](inputs/minh_what_i_can_build.eml) · email, 2 KB
- [profile\_drawings.svg](inputs/profile_drawings.svg) · drawing (SVG), 34 KB
- [profiles\_export\_2026-08-03.csv](inputs/profiles_export_2026-08-03.csv) · CSV table, 9 KB
- [site\_data\_may-jul\_2026.xlsx](inputs/site_data_may-jul_2026.xlsx) · Excel workbook, 10 KB
- [web\_ui\_sheet.pdf](inputs/web_ui_sheet.pdf) · PDF, 94 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [match\_your\_old\_trim\_design.pdf](output/match_your_old_trim_design.pdf) · PDF, 1.2 MB

match\_your\_old\_trim\_design.pdf (the first 2 of 18 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="match_your_old_trim_design.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="match_your_old_trim_design.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Kelly,
>
> The design is ready as one 18-page PDF. Page 1 is for Jorge, pages 2 to 10 are the phone screens, 11 to 15 are desktop, and 16 to 18 are reference tables for Minh. His notes sit next to each screen.
>
> **How it works:** the site asks Hassan's four questions, using pictures in place of our trade words: where it goes, what the cut end looks like, how wide, how thick. It then answers with his written rules. I ran those rules against all 48 jobs in the July log, and they gave the same profiles in the same order every time.
>
> **What your three people get**
> - **7-19, Remington casing:** GF-115, then GF-114, with a sample one tap away. The first measurement, 5-1/8, would have brought up the wrong profile. So the site asks how they held the tape before it takes a number.
> - **7-27, dining room crown:** no exact match, but GF-411 and GF-412 are close. They see a plain warning that the difference will show next to the old piece, and can order both samples for \$12.
> - **7-34, Reservoir Hill baseboard:** "We don't stock this one, but we can make it." The knife charge, 60 ft minimum and four weeks come first, then Rebecca's form with the size and shape filled in.
>
> **What stood out in the data:** 60% of searches from May through July showed nothing. "Baseboard" is the second most common search, and it comes up empty because we call it base. A short word list fixes 393 of those 916 searches, and it can go live before the rest.
>
> **Questions for Tuesday**
> 1. Is the lead paint wording right? Hassan tells people to scrape a spot, and these are old houses, so I added a short caution. He should check it.
> 2. How soon does Rebecca reply? The "sent" screen should say, and I left it out because I don't know.
> 3. Is Rebecca comfortable stating the 60 ft minimum up front to someone who needs 11 ft? It may turn a few people away.
> 4. Does the \$6 sample credit come off in the cart by itself, or does someone do it by hand?
>
> I haven't seen your live cart or the Custom Work form, so those two screens are my best guess, and Minh should keep what's there where it differs. The plan adds up to his 35 hours, but the hours for each piece are my guess. I marked what can wait if it runs over.
>
> The file is `output/match_your_old_trim_design.pdf`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 70 minutes | 5 | 3 |
| Without it | 65 minutes | 6 | 6 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The matching rules, all three example customers and the build notes are sound and follow the counter's method. But one measuring picture would mislead crown customers, and a few instructions the developer needs are missing.
  - Redraw the crown thickness picture so the arrow runs from the flat back to the face, and change the build note to put the arrow at each shape's thickest point. (20 minutes)
  - Write the short 'how to look at these' instructions, and say how the drawings sit, for the four kinds of trim that have none, so the developer needn't guess. (25 minutes)
  - On the custom quote form, add an 'I'm mailing a piece' checkbox that lifts the photo requirement, and carry over or ask for the wood wanted. (15 minutes)
- **65 minutes** (counts). The matching rules, three customer journeys and build notes are sound and ready to discuss. But one measuring picture would give customers wrong sizes, and the quote form and some instructions have gaps the developer would otherwise build in.
  - Redraw the crown thickness picture so the arrow runs from the flat back to the front, and change the build note to put arrows at each shape's thickest point. (20 minutes)
  - On the custom quote form, add a wood choice carried over from the results, and a visible "I'm mailing a piece" option that lifts the photo requirement. (25 minutes)
  - Write the short shape-question instructions for the four kinds of trim that have none, and say which way their drawings should sit. (20 minutes)
- **80 minutes**. The design is complete, follows the counter's matching rules and handles all three example customers well. But one measuring picture would mislead customers, the quote form has gaps, and the developer lacks wording for four kinds of trim.
  - Redraw the crown thickness picture so the arrow runs from the flat back to the face, instead of starting partway through the wood. (15 minutes)
  - On the custom quote form, add the wood the customer wants and a visible "I'm mailing a piece" checkbox that lifts the photo requirement, and update the notes. (25 minutes)
  - Write the shape-question instructions for the four kinds of trim that have none, and say which way their drawings sit so labels like "top" and "below" make sense. (25 minutes)
  - Change the developer's note so the thickness arrow points at each shape's thickest point, not always at the thick edge. (5 minutes)
  - On the phone and desktop baseboard results, say the two alternatives' prices are for poplar and that the dearer one is made to order, about two weeks. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The picture showing how to measure crown thickness is wrong. Its arrow starts partway through the wood instead of at the flat back, so a customer copying it would read too thin and could be told nothing matches. *(fact or figure)*
2. The custom quote form never asks which wood the customer wants, and no note says to carry it over. The design itself says the price per foot depends on the wood, so Rebecca would have to write back. *(missing)*
3. The quote form requires a photo unless the customer writes in the notes that they are mailing a piece. The screen never tells them this, so people using the mail-in option could be blocked. It needs a checkbox. *(does not work)*
4. The build note puts the thickness arrow at the 'thick edge' of every shape. Belly casing and chair rail are thickest in the middle, so the arrow would point customers to the wrong spot. It belongs at the thickest point. *(reasoning or advice)*
5. The shape question has instructions only for casing, baseboard and crown. The other four kinds have none, and rail labels such as 'Rounded top, scoop below' clash with the note to lay drawings on their backs. *(missing)*
6. The first page says five people came in with a wrong width. The log shows ten. Two of the others would be told 'match' where Hassan said 'close', and the tape question would not catch them. *(fact or figure)*

Slips that would do no harm:

1. The baseboard result lists two alternatives at \$7.10 and \$9.35 a foot without saying these are poplar prices, or that the dearer one is made to order and takes two weeks. *(missing)*
2. The no-match screen says a wrong width is 'the usual reason nothing comes up'. In the July log, three of the five such cases were measured correctly and simply not stocked. *(fact or figure)*
3. The width screen is never drawn as it first appears, with nothing picked. The notes say the number boxes are hidden, but the only picture with nothing picked shows them, so the developer must guess. *(missing)*
4. The desktop crown result leaves out the 'Measure again' link that the phone version has, although the note says the wording is the same. Customers can still use the Width link. *(missing)*
5. The print page picture is labelled the top half of a letter page but has the shape of a whole sheet, and the casing is drawn too large for it. The written print instructions are right. *(layout or craft)*
6. The numbered notes on page 3 jump from 2 to 4, so a reader may look for a note that does not exist. *(layout or craft)*

The verdict: A thorough, well-presented design that gives all three customers the same answers Hassan would and follows the shop's current look. Before building, fix the misleading crown thickness picture, the quote form's missing wood question and photo rule, and the missing instructions for four trim types.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Turns Hassan's counter method into four plain picture questions, with a tape check, correct results for all three real pieces, and a tested rule for Minh. | It turns Hassan's counter method into a picture-led phone flow that gives his answers and catches the common tape-measuring mistake. | It turns Hassan's counter method into a picture-led phone flow that gives his answers and catches wrong tape measurements before they mislead anyone. |
| What holds it back | Some measuring guidance is wrong or incomplete, notably the crown thickness arrow, and the quote form never asks which wood the customer wants. | Some measuring guidance is wrong or missing, notably the crown thickness arrow, and the quote form never asks which wood. | The crown thickness picture shows the wrong starting point, and the quote form omits wood and hides its photo rule. |
| Why this grade | Kelly gets every screen she asked for, right answers for all three customers, and notes Minh could build from within his 35 hours. The misplaced arrow, missing wood field and unclear photo rule are quick fixes. | All three real customers get the right answer on finished screens, and the developer gets rules, test cases, wording and an hours plan. The errors are real but quick to fix, and most professionals would deliver less. | All three real customers get the right outcome, every requested screen is there, and the developer gets a tested rule, word lists and an hours plan. The faults are real but quick to fix in review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The design is sound, complete and follows the shop's own matching rules. But one measuring picture would mislead crown customers, and a few instructions are missing or can't be built as written. All are quick fixes.
  - Redraw the arrow on the crown thickness picture so it spans the full thickness, from the flat back to the highest part of the face. (15 minutes)
  - Add a note saying that changing "Where" on the results page clears the old shape and sizes, and what each of the other links keeps. (10 minutes)
  - Write the shape-question instructions, and say which way the drawings lie, for the four kinds of trim that have none. (25 minutes)
  - Add a clear "I'll mail a piece" choice to the quote form, and change the note so the photo is required only when it isn't picked. (15 minutes)
- **70 minutes** (counts). The design is thorough, follows the counter's matching rules and covers all three customers. But one measuring picture misleads, one link can wrongly send people to a \$185 custom job, and the developer lacks a few instructions.
  - Redraw the arrow on the crown thickness picture so it spans the full thickness, from the flat back to the highest part of the face. (15 minutes)
  - Change the build notes so that picking a new "Where" answer clears the old shape and sizes, and say what each change link opens next. (10 minutes)
  - Write the shape question's instructions, and say which way the drawings lie, for the four kinds of trim not covered: base cap, rails, panel mould and window parts. (30 minutes)
  - Add a clear "I'll mail a piece" choice to the quote form, and correct the note on when a photo is required. (15 minutes)
- **85 minutes**. The matching method, screens and three customer examples are sound and nearly ready to build. But one measuring picture would mislead crown customers, changing an answer can wrongly send people to custom work, and the developer lacks some instructions.
  - Redraw the arrow on the crown thickness picture so it spans the full thickness, from the flat back to the highest part of the face. (15 minutes)
  - Say in the build notes that changing where the trim goes clears the old shape and width, and how each change link opens its step. (15 minutes)
  - Write the shape-question instructions and say how the drawings should lie for the four kinds of trim not covered: caps, rails, panel moulds and window parts. (35 minutes)
  - Add a clear "I'll mail a piece" choice to the quote form, and change the note so that choice lifts the photo requirement. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The picture showing how to measure crown thickness has its arrow in the wrong place. It spans just over half the real thickness, so a customer copying it could enter about 1/2 in. instead of 3/4 and be told nothing in stock fits. *(fact or figure)*
2. Changing "Where" from the results page keeps the old shape and width, even when the new kind of trim doesn't come in that shape. The customer is wrongly sent to a \$185 custom job. The notes should clear those answers and say how each link opens its step. *(does not work)*
3. The quote form requires a photo unless the customer writes in the notes that they are mailing a piece. A form can't reliably check that, and the screen never tells them to. It needs a clear "I'll mail a piece" choice. *(does not work)*
4. The custom job page says the price depends on the wood, but the quote form never asks which wood or passes it along. Rebecca would have to write back before she could price the job. *(missing)*
5. The shape question has instructions and a stated drawing position for only three of the seven kinds of trim. For base cap, rail, panel mould and window parts, the developer must ask or guess how the pieces lie and which way to read them. *(missing)*

Slips that would do no harm:

1. The width screen is never shown as it first opens, before a tape picture is picked. The developer has to work out from scattered notes that the number boxes are hidden while the Next button shows. *(missing)*
2. The desktop results for the dining room crown leave out the "Measure again" link that the phone version has. Customers can still change the width from the strip at the top. *(missing)*
3. The numbered notes on page 3 skip from 2 to 4, so a reader may wonder whether a note was lost. *(layout or craft)*

The verdict: A thorough, good-looking design that gives all three customers the same answers Hassan would, with accurate figures. Before building, fix the misleading crown thickness picture, the faulty \"change an answer\" rule and the gaps in the custom quote form.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Turns Hassan's counter method into four picture-led questions that catch the common tape-measure mistake before a number is ever entered. | It turns Hassan's counter method into four picture-led questions that catch bad tape measurements and return his exact answers for all three customers. | It turns Hassan's counter method into four picture questions, checked against all 48 logged jobs, and catches the wrong-tape mistake before it misleads anyone. |
| What holds it back | The crown thickness picture shows the arrow spanning too little, so customers copying it could measure wrong and be told nothing fits. | The crown thickness picture points to the wrong span, so a customer copying it could be told nothing in stock fits. | The crown thickness picture points at the wrong span, so a customer copying it could be told nothing in stock fits. |
| Why this grade | All three customers get the answers Hassan gave, on finished screens with unusually thorough build notes. The wrong crown arrow and quote form gaps need fixing, but they are small corrections to a design most professionals wouldn't equal. | Everything requested is here, in the shop's own look, with build notes, test cases and an hours plan most designers would skip. The misplaced arrow and quote form gaps are real but quick to fix before building. | Everything asked for is here, in the shop's own look, with correct answers for all three customers and unusually thorough build notes. The crown arrow, stale answers and quote form gaps need fixing, but each is a quick correction. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Coded the page 16 matching rule and ran all 48 July log rows through it: same result, same profiles, same order as the log every time.
- Worked out 7-19, 7-27 and 7-34 separately: GF-115 then GF-114 (match), GF-411 then GF-412 (close), none. All agree with the screens, including prices, stock status and size differences.
- Ran the widths customers first gave: 5-1/8 brings up GF-118, 2-7/8 brings up nothing, and three wrong profiles plus two nothings overall. The page 1 claims hold.
- Recounted the search data: 916 of 1,523 found nothing, 170 number searches at 84%, 1,353 others at 15%, 137 with a size, word list 393, redirects 110, remainder 413. All correct.
- Checked devices and log averages: 62% of visits, 18 of 68 orders, 36 looked first with 30 matches, 13 against 5 minutes. All correct.
- Compared the page 17 table with the export: all 35 category and curve combinations, the counts and the drawing IDs are right, and no retired profiles are used.
- Tried every width and thickness in sixteenths: three is the most matches or close results anyone can get, as claimed.
- Checked the SVG instructions: rotate(-90) puts the thick edge on the left, crown width is corner to corner, and the base curves all sit in the top 3 in.
- Looked at all 18 pages: the tape marks, dimension lines and overlays are in the right places. Interface text on the phone and desktop screens is 14 px or larger.
- Added up the hours table: 35.
- Traced the page flow and the answers kept in the address: found a fault when the kind of piece is changed.

Inspector 2:

- Rebuilt Hassan's rules in code and ran all 48 log jobs: every result and every order matches the log, as claimed. 7-19, 7-27 and 7-34 come out as shown.
- Ran the customers' wrong widths: 5-1/8 gives GF-118. Of the five, three get the wrong profile and two get nothing, as page 1 says.
- Recalculated the search data: 916 of 1,523 (60%), 170 at 84%, 1,353 at 15%, 137 size searches at 0%, 393 fixed by the word list, 413 left over. All correct.
- Recalculated devices and log counts: 62% of visits, 18 of 68 orders, 36 looked first, 30 matched, 13 against 5 minutes. All correct.
- Checked page 17 against the export: 77 published profiles and 35 category and curve combinations, with every count right. The maximum of three results also holds.
- Checked prices, sizes, stock status, differences, sample totals and the 35-hour sum. All correct.
- Viewed all 18 pages for overlap, cut-off text and drawing accuracy. The casing and crown width lines and the overlays are to scale.
- Measured the crown thickness arrow on page 7 from the PDF vectors. It is wrong.
- Walked the address, back and edit rules on pages 2, 5 and 17 through a changed answer. They conflict.
- Read the form and step 3 notes against the screens for rules Minh could build as written. Found two gaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Log 7-19 (casing; ogee, bead; 4-7/16 x 13/16): two matches, best first GF-115 (4-1/2 x 13/16, off 1/16 and 0, in stock, \$4.75/ft poplar) then GF-114 (4-3/8 x 7/8, off 1/16 and 1/16, made to order, 2 weeks, \$5.40/ft). Close: GF-113 (4-1/4 x 13/16) then GF-116 (4-5/8 x 3/4), each 3/16 off in width. From the width, thickness and curve rules in 'How we match' applied to published profiles in the export.
   - The work **agrees**
2. Log 7-27 (crown; ogee, cove; 3-11/16 x 3/4): no match. Two close, GF-411 (3-1/2 x 3/4, 3/16 narrower, \$3.70/ft) then GF-412 (3-7/8 x 13/16, 3/16 wider and 1/16 thicker, \$4.20/ft), both in stock. One wall is being replaced, so the difference could show beside the old crown and samples come first.
   - The work **agrees**
3. Log 7-34 (base; cove, bead; 7-3/4 x 7/8): no match and nothing close. Nearest are GF-213 (8-1/4 x 7/8) and GF-212 (7-1/4 x 13/16), each 1/2 off in width, outside the 1/4 limit. Goes to Rebecca's custom quote form with fields filled in and a photo of the cut end: \$185 knife, 60 ft minimum, about 4 weeks, against the 11 ft the customer is short.
   - The work **agrees**
4. Search data, May to July: 916 of 1,523 searches (60%) showed no profiles; only 170 (11%) were a profile number. Plain words such as baseboard (88), door trim (58) and window trim (55) return nothing because search reads only product name and number.
   - The work **agrees**
5. Devices, May to July: phones are 3,826 of 6,214 sessions (62%) but 18 of 68 orders (26%), about 0.5% of phone sessions against 2.3% on desktop (47 of 2,011).
   - The work **agrees**
6. Counter log: 36 of 48 people had looked on the site first. Measuring errors recur: crown measured down the wall (7-04, 7-18, 7-27) and casing measured over the curves (7-19, 5-1/8 given, 4-7/16 actual). The design needs measuring help per kind of piece and entry in sixteenths.
   - The work **agrees**
7. Limits from Minh: no photo recognition, no true size on screen without calibration, no accounts, about 35 developer hours, WCAG 2.1 AA, and the 3 retired profiles (Published = 0) never shown, which leaves 77 of 80.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
