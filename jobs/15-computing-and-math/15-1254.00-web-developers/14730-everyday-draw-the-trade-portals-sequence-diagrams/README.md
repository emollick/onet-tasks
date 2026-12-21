# Draw the trade portal's sequence diagrams

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14730

> **O\*NET task:** Develop system interaction or sequence diagrams.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a casting company's web portal code and draw three sequence diagrams showing how the portal, its payment service and its shop-floor system work together. |
|:---|:---|
| Employer (invented) | Claverick Casting Co., Providence, RI |
| To hand over | PDF of three sequence diagrams (11x17) with editable diagram source |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 4 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Hey,
>
> I'm off from Monday until after New Year's, so this one's yours. Sorry, I only got as far as pulling the files together.
>
> We're replacing BenchTrack with a hosted shop system in the spring. Brittany Howard, who runs integrations at the new vendor, asked how the trade portal works with it today, so she can see what their side has to take over. You and Janet Davis (she runs production) are walking her through it on Thursday the 17th. What she needs is sequence diagrams, three of them:
>
> - **SEQ-02 Upload and quote.** From the customer picking a file to a price on screen, or to the desk having to look at it.
> - **SEQ-03 Approve and deposit.** From hitting Approve to the customer getting a BenchTrack job number.
> - **SEQ-04 Weigh-up, balance and ship.** From the weigh-up showing in BenchTrack to the tracking email. Include the customer whose card gets declined and who pays from the link.
>
> Draw what the code does now, not what we'd like it to do. All the code for these three is in the folder, and the README has the names we use for everything.
>
> Please put the failures on there too, not just the good day. Brittany will definitely ask what happens when BenchTrack is down. The BenchTrack calls are the part she cares about most, so on those show the method, the path, and the fields we send and get back. Plain short labels are fine everywhere else.
>
> SEQ-01 (sign-in) is in there as well. Make the new ones look like a set with it: same kind of arrows, numbering, boxes and title block. Version 1.0, your date.
>
> What I'd like at the end:
>
> - one PDF, 11x17 landscape, a page per diagram. Janet prints these, so if one gets too cramped to read, run it onto a second page.
> - the editable source, so we can change them when the new system goes in. PlantUML, Mermaid, draw.io, whatever you like working in.
>
> No need to touch the code.
>
> Thanks, and happy holidays!
>
> Dylan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [README.md](inputs/README.md) · text, 3 KB
- [SEQ-01-sign-in.pdf](inputs/SEQ-01-sign-in.pdf) · PDF, 47 KB
- [benchtrack.ts](inputs/benchtrack.ts) · TypeScript code, 3 KB
- [browser.client.ts](inputs/browser.client.ts) · TypeScript code, 3 KB
- [orders.routes.ts](inputs/orders.routes.ts) · TypeScript code, 5 KB
- [syncJobs.ts](inputs/syncJobs.ts) · TypeScript code, 3 KB
- [uploads.routes.ts](inputs/uploads.routes.ts) · TypeScript code, 4 KB
- [worker.ts](inputs/worker.ts) · TypeScript code, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SEQ-02-to-04-trade-portal.pdf](output/SEQ-02-to-04-trade-portal.pdf) · PDF, 83 KB
- [source/build.py](output/source/build.py) · Python code, 15 KB
- [source/fonts/DejaVuSansCondensed-Bold.ttf](output/source/fonts/DejaVuSansCondensed-Bold.ttf) · TTF file, 652 KB
- [source/fonts/DejaVuSansCondensed-Oblique.ttf](output/source/fonts/DejaVuSansCondensed-Oblique.ttf) · TTF file, 587 KB
- [source/fonts/DejaVuSansCondensed.ttf](output/source/fonts/DejaVuSansCondensed.ttf) · TTF file, 667 KB
- [source/fonts/LICENSE.txt](output/source/fonts/LICENSE.txt) · text, 4 KB
- [source/SEQ-02-1.puml](output/source/SEQ-02-1.puml) · PUML file, 2 KB
- [source/SEQ-02-2.puml](output/source/SEQ-02-2.puml) · PUML file, 2 KB
- [source/SEQ-03-1.puml](output/source/SEQ-03-1.puml) · PUML file, 2 KB
- [source/SEQ-03-2.puml](output/source/SEQ-03-2.puml) · PUML file, 2 KB
- [source/SEQ-03-3.puml](output/source/SEQ-03-3.puml) · PUML file, 2 KB
- [source/SEQ-04-1.puml](output/source/SEQ-04-1.puml) · PUML file, 3 KB
- [source/SEQ-04-2.puml](output/source/SEQ-04-2.puml) · PUML file, 2 KB
- [source/SEQ-04-3.puml](output/source/SEQ-04-3.puml) · PUML file, 2 KB
- [source/style.iuml](output/source/style.iuml) · IUML file, 1 KB

SEQ-02-to-04-trade-portal.pdf (the first 2 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="SEQ-02-to-04-trade-portal.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SEQ-02-to-04-trade-portal.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Dylan,
>
> SEQ-02, 03 and 04 are done, drawn from the code as it is now. The PDF is 11x17 landscape in the SEQ-01 style, version 1.0, dated 2026-12-11.
>
> One page each was too cramped to read, so it's eight pages: SEQ-02 has two sheets, SEQ-03 three and SEQ-04 three. Step numbers run straight through each diagram. I added one thing SEQ-01 doesn't have, a "break" box meaning "stops here", and it's in the legend.
>
> **For Brittany:** the BenchTrack calls are in bold on SEQ-03 sheet 3 and SEQ-04 sheets 1 and 3. If BenchTrack is down:
> - **Creating or releasing a job:** the portal tries 6 times over about 16 minutes, then emails the desk. If BenchTrack rejects our data (a 4xx), it goes to the desk straight away.
> - **The 10-minute check for changes:** it waits for the next run. Updates arrive late but aren't lost, and nobody is told.
> - **BenchTrack fetches the model itself:** it downloads the file from S3 while creating the job, so the new system needs to do that too.
>
> **Things the code doesn't settle, best asked of Janet before Thursday:**
> 1. What does the desk do when it "finishes by hand"? If the job number and the `in_production` status aren't put back on the portal order, the weigh-up never charges the balance.
> 2. What puts the payment hold on in BenchTrack? The portal only takes it off. The new system will have to put it on somehow.
>
> **One for you, not urgent:** when charging a balance, any Stripe error other than a card error stops the whole run. The next run starts from the same place, so one order that keeps failing holds up every change after it. A balance of zero or less would probably do it. I drew it as it works now (SEQ-04 step 18).
>
> **Before printing:** I left the name under the date blank, where SEQ-01 has yours. To fill it in, set `BY` at the top of `build.py` and run it again.
>
> **Editing:** the source is one PlantUML text file per sheet. `build.py` turns them into the PDF and needs Python with reportlab. The files should also open in PlantUML itself, without the title block, but I didn't have it here to test.
>
> Happy holidays!
>
> Files are in output/:
> - SEQ-02-to-04-trade-portal.pdf
> - source/

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 4 |
| Without it | 4 minutes | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The diagrams match the code, including every BenchTrack call and what happens when it fails. They print clearly, match the sign-in sheet and can be edited. The missing author name changes nothing for Brittany or Janet.
- **4 minutes** (counts). The diagrams match the code, show the failures and the BenchTrack calls in full, and look like the sign-in sheet. Only the author's name is blank, which should be filled in before they go to the vendor.
  - Put the issuer's name under the date in the title block: type it once in the build file, re-run it, and check all eight sheets. (4 minutes)
- **4 minutes**. The diagrams match the code, including what happens when BenchTrack is down, and they print clearly. Only the author's name is missing from the title block, which was meant to match the earlier sheet.
  - Type the issuer's name into the one setting left empty for it, remake the PDF, and check it shows under the date on all eight sheets. (4 minutes)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The title block on all eight sheets leaves the name under the date blank. The earlier sign-in diagram shows its author there, and the new ones were meant to match. The issuer's name should be filled in. *(missing)*

The verdict: The diagrams match the code throughout, including every BenchTrack call, its fields, and what happens when BenchTrack is down. They print clearly, and the editable source rebuilds the PDF. The only gap is the author's name, left blank in the title block.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | Every BenchTrack call shows its method, path, fields and exact failure behaviour, including retries, waits and who gets told, all matching the code. | Every BenchTrack call shows its method, path and fields, and the diagrams state exactly what happens when BenchTrack is down, matching the code. | Every BenchTrack call shows method, path, fields and exact failure behaviour, including retries, waits and who gets told, all matching the code. |
| What holds it back | The author's name is blank in all eight title blocks, and eight dense sheets are a lot to walk through in one meeting. | The author's name is blank in every title block, and eight dense sheets take some flipping between to follow one story. | Three diagrams are spread over eight sheets, so readers must follow step numbers across pages, and the author name is left blank. |
| Why this grade | The diagrams follow the code closely, answer what happens when BenchTrack is down, and look like a true set with the existing sign-in sheet. Only a blank name needs filling in; most professionals would miss more. | The diagrams follow the real code closely, including retries, declined cards and outages, and look like a true set with the existing one. Only a missing name needs filling in before Thursday's meeting. | The diagrams match the code closely, answer the "what if BenchTrack is down" question fully, look like the existing sign-in sheet, and print legibly. Only a blank name and extra page-turning count against them. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The diagrams follow the code, show every BenchTrack call and what happens when it fails, and print clearly in the house style. The blank name and small drawing shortcuts would not mislead anyone on Thursday.
- **Nothing** (counts). The diagrams match the code, show every BenchTrack call with its fields and failures, and look like SEQ-01. The loose wording, missing stop mark and blank author name would not mislead anyone on Thursday.
- **Nothing**. The diagrams follow the code, show every BenchTrack call with its fields and failures, and print clearly in the matching style. The blank name and small drawing shortcuts would not mislead anyone at Thursday's walkthrough.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. SEQ-04 sheet 1, step 7 shows the portal finding an order and saving its stage in one go, before the answer "order or nothing". The code looks first, skips if there is no order, then saves separately. A note beside it mentions the skip. *(fact or figure)*
2. On SEQ-04 sheet 2, the "card refused" branch has no stop mark, so read strictly it runs on to Stripe confirming payment. It should end there until another card works, as the matching deposit sheet shows. *(reasoning or advice)*
3. The name under the date is blank on all eight sheets, though SEQ-01's title block has one and the new sheets were to match. The message admits this, but filling it in means editing and rerunning a script. *(missing)*
4. The message says the "break" box is the only thing added beyond SEQ-01. Four sheets also use "loop" boxes, which SEQ-01 does not have and the legend does not explain. *(wording)*

The verdict: The diagrams follow the code closely, show every BenchTrack call with its fields, and explain clearly what happens when BenchTrack is down. The faults are small: one database step out of order, one refused-card branch without a stop, and a blank name line.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every BenchTrack call shows its method, path, fields and failure behaviour, all matching the code, in a near-perfect match to the SEQ-01 style. | BenchTrack calls show exact methods, paths, fields, retries and failure outcomes, all matching the code, in a style that closely matches SEQ-01. | Every BenchTrack call shows method, path, fields and what happens when it fails, and all of it matches the code. |
| What holds it back | The name in the title block is blank on all eight sheets, and filling it in means editing and rerunning a custom script. | The author name is blank on every sheet, and filling it in means editing and rerunning a custom script before Janet can print. | The name is blank on every title block, and filling it in means rerunning a custom script. |
| Why this grade | The diagrams follow the real code closely, show what happens when BenchTrack is down, print clearly and look like the existing sheet. The message raises useful questions before the meeting. Only small, harmless slips remain. | The diagrams follow the real code closely, cover the failures Brittany will ask about, print legibly and match the existing sheet. The message raises useful questions before the meeting. Remaining slips are small and easily fixed. | The diagrams follow the code closely, cover the failures the vendor will ask about, print legibly and match the existing sheet. The message raises useful questions for production. The remaining slips are small and would not mislead anyone. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Traced every step on all 8 sheets against uploads.routes.ts, orders.routes.ts, worker.ts, syncJobs.ts, browser.client.ts and benchtrack.ts: statuses, HTTP codes, limits, polling times and email triggers match, apart from the drawing-order slips listed
- Checked all four BenchTrack calls for method, path, fields sent, fields returned and response code: all correct
- Recalculated the BenchTrack retries: 30 s + 1 + 2 + 4 + 8 min = 15.5 min, plus up to 10 s per try, so 'about 16 min' is right. The 4xx no-retry and single-try sync are also right
- Checked step numbering and cross-references between sheets and diagrams (SEQ-02 step 17, SEQ-03 steps 7 and 46, SEQ-04 steps 36 and 37, and others): all point to the right step
- Viewed all 8 pages as images: 17x11 in landscape, nothing clipped, no unreadable overlaps, style matches SEQ-01
- Ran build.py: it rebuilds a PDF with identical text and no layout warnings. Setting BY fills the name on all 8 sheets
- Ran all 8 .puml files through PlantUML 1.2024.7: all render without errors, so the untested claim in the message holds
- Checked the message's claims on failures, desk follow-up and the stuck sync run against the code: all supported

Inspector 2:

- Traced every step on all 8 sheets against the code in inputs/: statuses, HTTP codes, limits, loops and queue jobs match, apart from one small slip on SEQ-04 sheet 1
- Checked method, path, sent fields and returned fields for all four BenchTrack calls against benchtrack.ts: all correct and in bold
- Recalculated the retry window: 30+60+120+240+480 s = 15.5 min of waits, plus up to 10 s per try, so 'about 16 min' is right
- Checked the failure paths (BenchTrack down, 4xx, sixth try failed, sync failure, card declined, other Stripe errors, spot feed down, check-file crash): all match the code
- Checked every cross-reference between steps and sheets (for example SEQ-02 step 17, SEQ-03 steps 7, 36 and 46, SEQ-04 steps 36 and 37): all point to the right place
- Ran build.py on a copy: no warnings, and the text of the new PDF is identical to the one handed in
- Rendered all 8 .puml files in PlantUML 1.2024.7: all produced images without errors, so the message's untested claim holds
- Page size is 1224 x 792 pt (11x17 landscape). Looked at every page: no unreadable or overlapping text, and the style matches SEQ-01
- Checked the message's claims about the desk, the payment hold, the model download and a zero balance blocking the sync: all supported by the code

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Every BenchTrack call is made by the Worker. The Browser and Portal API never call BenchTrack, and BenchTrack never calls the portal (worker.ts, benchtrack.ts, syncJobs.ts). Its only other traffic is downloading the model from S3 through model\_url before it answers the create call.
   - The work **agrees**
2. Four BenchTrack calls appear. GET /v7/jobs?ext\_ref= returns 200 {jobs:[{job\_no, stage}]}. POST /v7/jobs sends {ext\_ref, cust\_code, alloy, qty, est\_weight\_g, due\_date, model\_url} and returns 201 {job\_no}. GET /v7/jobs/changes?cursor= returns 200 {changes:[{job\_no, stage, cast\_weight\_g, tracking\_no, changed\_at}], next\_cursor}. POST /v7/jobs/{job\_no}/release sends {paid\_ref} and returns 204. The first two belong on SEQ-03, the last two on SEQ-04.
   - The work **agrees**
3. BenchTrack down during push-job or release-job: 10 s timeout or 5xx, 6 tries in all with waits of 30 s, 1, 2, 4 and 8 min, then the order goes to needs\_attention and the desk is emailed. A 4xx goes straight there with no retry. Each push-job try looks up ext\_ref first, so a POST that timed out does not create a second job.
   - The work **agrees**
4. BenchTrack down during sync-jobs: one try, no email, the cursor does not move, and the next 10-minute run asks for the same changes again.
   - The work **agrees**
5. SEQ-02: the browser PUTs the file straight to S3 with a link the API signs locally (15 min). The API checks the object exists (409 if not), saves the quote as checking, queues check-file and answers 202. The browser polls every 3 s for up to 2 min. Mesh problems, or 3 failed tries 10 s apart, give needs\_review and an email to the desk. If the spot feed is down the last stored price is used. A ready quote holds for 4 hours.
   - The work **agrees**
6. SEQ-03: an expired quote gets 410 and the customer can reprice, which makes a new quote. Otherwise the order is awaiting\_deposit for 50% of the total, a PaymentIntent is created, and the browser confirms the card directly with Stripe. Only the signed Stripe webhook sets deposit\_paid and queues push-job. The browser's success does not. The worker then sets in\_production and emails the BenchTrack job number.
   - The work **agrees**
7. SEQ-04: the balance is the final total at cast weight and the quoted metal price, less the deposit, charged off-session by the Worker. If it goes through, the webhook sets balance\_paid and queues release-job. If the card is declined, the order is balance\_due and the customer is emailed a pay link. The browser gets the client secret from GET /api/orders/:id/balance and confirms with Stripe, and the same webhook and release-job path follows.
   - The work **agrees**
8. SEQ-04 ending: the release call sets released and sends a receipt. SHIPPED is picked up by a later sync-jobs run, which sets shipped, saves the tracking number and emails the customer. Changes for jobs that did not come from the portal are skipped.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
