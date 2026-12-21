# Draw the online move-in sequence diagrams

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21696

> **O\*NET task:** Develop system interaction or sequence diagrams.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Draw three sequence diagrams showing how a self-storage company's website, back end and vendors work together when a customer rents a unit online. |
|:---|:---|
| Employer (invented) | Blackland Self Storage, Dallas, TX |
| To hand over | PDF of three sequence diagrams and the editable source file |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 12) |
| Left for a person after the AI | **6 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 6 minutes, 6 minutes, 8 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Perez  
> **To:** Dylan Delgado  
> **Cc:** Arjun Morales  
> **Date:** Tuesday, October 20, 2026, 11:52 AM  
> **Subject:** Online move-in sequence diagrams, need by end of day Wed
>
> Dylan,
>
> Between meetings so this is quick. Welcome back.
>
> I need the sequence diagrams for online move-in. Sven Santiago's team is building it, and we walk them through it Thursday at 9. They'll estimate and code from these, so they have to show who calls whom, in what order, and what happens when something goes wrong, not just the happy path.
>
> Three diagrams, as we agreed in the workshop:
>
> - SD-14 Hold and verify
> - SD-15 Lease and pay
> - SD-16 Gate access
>
> What you have:
>
> - my notes from the 14th, the workshop you missed
> - Willie's email on the gate side
> - Arjun's integration inventory, for the actual calls and webhooks. It covers everything we integrate with, so only use what belongs to move-in
> - your v4 wireframes, for screen numbers
> - Arjun's diagram conventions, plus SD-11 bill pay so you can see a finished one. Please follow them, Arjun will be picky
>
> Send me one PDF with all three in order, 11 x 17, as many sheets as it takes. And the editable source (draw.io, Visio, PlantUML, whatever you build it in) so Arjun can keep it up to date. They go out as v0.1 Draft.
>
> If something is still open, put it in the notes on the diagram. No separate write-up, nobody will read it.
>
> I'm in budget reviews until Wednesday night, so just send it when it's done.
>
> Thanks,  
> Maxine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Gate part for the online move-in.eml](inputs/Gate%20part%20for%20the%20online%20move-in.eml) · email, 3 KB
- [Integration\_Inventory\_v0.6.xlsx](inputs/Integration_Inventory_v0.6.xlsx) · Excel workbook, 14 KB
- [OMI\_Wireframes\_v4.pdf](inputs/OMI_Wireframes_v4.pdf) · PDF, 10 KB
- [Online\_Move-In\_Workshop\_Notes\_2026-10-14.docx](inputs/Online_Move-In_Workshop_Notes_2026-10-14.docx) · Word document, 38 KB
- [SD-11\_Online\_Bill\_Pay\_v1.2.pdf](inputs/SD-11_Online_Bill_Pay_v1.2.pdf) · PDF, 4 KB
- [Sequence\_Diagram\_Conventions.docx](inputs/Sequence_Diagram_Conventions.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Online\_Move-In\_Sequence\_Diagrams\_SD-14\_to\_SD-16\_v0.1.drawio](output/Online_Move-In_Sequence_Diagrams_SD-14_to_SD-16_v0.1.drawio) · DRAWIO file, 173 KB
- [Online\_Move-In\_Sequence\_Diagrams\_SD-14\_to\_SD-16\_v0.1.pdf](output/Online_Move-In_Sequence_Diagrams_SD-14_to_SD-16_v0.1.pdf) · PDF, 116 KB

Online\_Move-In\_Sequence\_Diagrams\_SD-14\_to\_SD-16\_v0.1.pdf (the first 2 of 10 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Online_Move-In_Sequence_Diagrams_SD-14_to_SD-16_v0.1.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Online_Move-In_Sequence_Diagrams_SD-14_to_SD-16_v0.1.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Maxine,
>
> The three move-in sequence diagrams are done: one PDF with 10 sheets at 11 x 17, plus the draw.io source for Arjun. SD-14 has 3 sheets, SD-15 has 4 and SD-16 has 3. All are marked v0.1 Draft, dated Wednesday the 21st.
>
> Every call and webhook on the sheets comes from Arjun's inventory. Phase 2, bill pay and dispute items are left off.
>
> There are 11 open items, each in the notes on its sheet with a name against it. These are the ones to settle before or at the Thursday walkthrough:
>
> 1. **Move-in date (you).** The API needs one to start a rental, but the v4 wireframes have nowhere to enter it. I drawn it as move-in today. Is that right, or does S1 need a date field?
> 2. **Capture fails after the move-in is posted (Diane).** With move-in first and money second, a failed capture leaves a renter with a unit and nothing paid. The workshop notes don't cover it, so no path is drawn.
> 3. **Renter signs in the last seconds of the hold (Sara, Arjun).** If the expiry notice reaches us before the signature does, we cancel the lease and show "Time ran out", even though they signed. That is how it's drawn now.
> 4. **Late GateLynk code (Willie, Arjun).** We ignore it, as Willie asked, but it is still live at the gate, so the unit has two working codes.
> 5. **Missing fields (Arjun).** Some calls don't return what the next step needs:
>    - the new hold end time for the S4 countdown
>    - the receipt number and floor for S6
>    - the store ID, directions and gate hours for the gate messages
>
> I assumed "close of next business day" means 6 pm, closed Sunday, from Willie's store hours. Susan and Arjun should confirm that.
>
> I didn't have draw.io here to open the source in. The PDF was drawn directly from that file, so the content matches, but Arjun should open it once before Thursday in case any spacing looks different.
>
> Files are in output/:
> - Online_Move-In_Sequence_Diagrams_SD-14_to_SD-16_v0.1.pdf
> - Online_Move-In_Sequence_Diagrams_SD-14_to_SD-16_v0.1.drawio

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 6 minutes | 1 | 1 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All three diagrams are complete, follow the house rules and show the failure paths. The loose note is settled by the later sheet, and the rare timing gap can be raised at Thursday's walkthrough of this draft.
- **Nothing** (the middle answer). All three diagrams are complete, follow the house rules and match the source calls, failures included. The two slips are a loosely worded note and a split-second timing gap, both easily settled when the draft is walked through.
- **17 minutes**. All three diagrams are complete, follow the house rules and flag open questions well. But developers will code from them, and two small instructions could stall the final screen or leave a renter's money reserved.
  - Correct the note on the lease-signing sheet so the "Finishing up" screen stays open and keeps checking after the lease is signed, until the move-in is complete. (5 minutes)
  - On the sheet where the hold runs out, cancel the card reservation and the lease separately, each whenever it exists, then re-export the PDF. (12 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Reword the sheet 2 note so "Finishing up" stays open and keeps checking during both payment\_authorized and lease\_signed, check it against sheets 3 and 4, then re-export the PDF.
- **10 minutes** (counts). Reword the note on SD-15 sheet 2 so "Finishing up" stays open and keeps checking through both payment\_authorized and lease\_signed until a final status, then re-export the PDF.
- **10 minutes**. Reword the note on SD-15 sheet 2 so "Finishing up" stays open and keeps checking during both payment\_authorized and lease\_signed, then export the PDF again from the corrected source.

**Confirmed mistakes**

Mistakes that matter:

1. A note on the lease-signing sheet says the "Finishing up" screen stays open only while the status is payment\_authorized. It must also stay open, and keep checking, during lease\_signed, or the page could stop before the move-in and payment finish. *(fact or figure)*

Slips that would do no harm:

1. When the unit hold runs out, the card reservation is released only if the lease has also been sent. If time runs out in the brief gap between the two, the renter's money stays reserved. Each should be cancelled whenever it exists. *(reasoning or advice)*

The verdict: The three diagrams are complete, follow the house drawing rules, and show the right calls, order and failure paths, with useful open questions flagged. One note on when the \"Finishing up\" screen closes is wrong and should be fixed before developers code from it.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | about the same |
| What it does best | Every call, webhook, screen and failure exit is drawn in the right order, with real gaps flagged to named people in the notes. | Every failure path is drawn with the correct calls, in the required order, and real gaps are flagged with a named person to settle them. | Every call, failure exit and screen is drawn in order using the real inventory names, with sharp open questions assigned to named people. |
| What holds it back | One note says the "Finishing up" screen stays open only at payment\_authorized, leaving out lease\_signed, which could mislead a developer coding from it. | The note saying "Finishing up" stays open only during payment\_authorized could lead a developer to stop checking before the move-in and payment finish. | A note on the lease-signing sheet leaves out the lease\_signed status, so a developer could stop the Finishing up screen checking too early. |
| Why this grade | Developers could estimate and build from these ten sheets. They follow the house drawing rules closely and catch gaps in the source material. The one wrong note is largely offset by the drawn steps and is a one-line fix. | Developers could estimate and build from this on Thursday. It follows the house drawing rules closely and catches gaps in the source files. The one wrong note is contradicted by the drawing itself and takes a minute to fix. | All three diagrams are complete, follow the house drawing rules and catch real gaps in the source material. The one significant error is a short note that the surrounding diagram largely corrects and a walkthrough would fix quickly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All three diagrams are complete, follow the house rules, show the failure paths and flag open questions. One note is worded too narrowly, but the drawing itself shows the screen staying open until move-in finishes.
- **Nothing** (the middle answer). All three diagrams are complete, follow the house rules and cover the failure paths. One note about the "Finishing up" screen is incomplete, but the next sheets show what follows. It suits a draft for Thursday's walkthrough.
- **Nothing**. The three diagrams are complete, match the source material and flag open questions clearly. One note about the "Finishing up" screen is too narrow, but the last lease-and-pay sheet shows the right behavior, and this is a draft for walkthrough.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **6 minutes**. Reword the note so "Finishing up" stays open through both the card-authorized and lease-signed statuses, until moved in, declined or expired, then re-export the PDF.
- **6 minutes** (counts). Reword the note so "Finishing up" stays open through both the card-authorized and lease-signed stages, until moved in, declined or expired, then re-export the PDF from the source.
- **8 minutes**. Reword the note on SD-15 sheet 2 so "Finishing up" stays open through payment\_authorized and lease\_signed, until moved\_in, lease\_declined or expired, then re-export the PDF.

### Confirmed mistakes

Mistakes that matter:

1. A note on the second lease-and-pay sheet says the "Finishing up" screen stays open only while the card is authorized. It must also stay open after the lease is signed, while the move-in and payment go through. Developers following it could close the screen too early. *(fact or figure)*

Slips that would do no harm:

1. The cover message says "I drawn it as move-in today". It should say "I drew it" or "I've drawn it". The meaning is still clear. *(wording)*

The verdict: The three diagrams show the right calls in the right order, cover the failure paths and flag open questions clearly. One note gives developers an incomplete rule for how long the \"Finishing up\" screen stays open, and should be corrected before the walkthrough.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every failure path from the workshop is drawn with the correct calls, and real gaps in the API and wireframes are flagged with named owners. | It draws every failure path with the right calls in the right order, and flags real gaps in the source material with a named owner. | Draws every failure path with the right calls in the right order, and flags real gaps with a named person to settle each. |
| What holds it back | A note on SD-15 sheet 2 says the Finishing up screen stays open only while payment is authorized, omitting the lease-signed stage. | One note says the "Finishing up" screen stays open only while the card is authorized, which could lead developers to close it too early. | One note says the "Finishing up" screen stays open only while the card is authorized, which could lead developers to close it too early. |
| Why this grade | All three diagrams follow the house rules, use the right calls and cover the failures developers must handle. They also catch problems most would miss. One misleading note needs a quick fix, though the drawn flow is right. | All three diagrams are complete, follow the house drawing rules and match the source calls. They raise problems most people would miss. One misleading note needs a quick fix, but the later sheet shows the correct sequence. | The developers could estimate and build from these sheets. They follow the house drawing rules, cover the failures and raise gaps most people would miss. One wrong note needs a one-line fix, and the diagram itself shows the right sequence. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Traced every numbered message (SD-14 1-49, SD-15 1-64, SD-16 1-32) to the integration inventory: methods, paths, directions, status codes and fields all match. No phase 2, bill pay or dispute calls are drawn.
- Checked the flow against the workshop notes and D1-D7: 30 min hold with one reset, three ID attempts, three card tries, authorize/sign/move-in/capture order, autopay after posting, and expiry drawn once in SD-15. All correct.
- Checked SD-16 against Willie's email: five keypad stores, 33 of 38 on GateLynk, one check at 10 minutes, email always, text with consent, attachments only on the code message, late code ignored. All correct.
- Compared screen notes and status values with the v4 wireframes and the Rental status sheet. All screens S1 to S6 appear. One note on S5a contradicts the status sheet.
- Checked cross-references between messages and sheets (31 to 38, 39 or 47, 53, 62, 11, 25). All point to the right place.
- Checked conventions: 1224 x 792 pt pages (11 x 17), smallest text 8.64 pt, eight lifelines at most, frames no more than two deep, arrow styles, [PCI] and [ID] tags. All pass.
- Parsed the draw.io file: 10 pages at 1700 x 1100, no duplicate IDs or broken references, message arrows attached to lifelines, and all its text is in the PDF. Not opened in draw.io itself.
- Counted open items: 4 + 4 + 3 = 11, each with a name, as the message says. 21 Oct 2026 is a Wednesday.
- Looked at all 10 page images: no overlaps or unreadable labels.

Inspector 2:

- Every method, path, event name, sender, receiver and status code on all 10 sheets checked against Integration Inventory v0.6: all match, and no phase 2, bill pay or dispute calls are drawn
- Flow order checked against the workshop notes, D1 to D7 and Willie's email: hold, do-not-rent, 3 ID attempts, 3 card tries, authorize / sign / move-in / capture, autopay after first payment, and the GateLynk, keypad and by-hand paths all agree
- Status values and screens checked against the Rental status sheet: one note (SD-15 sheet 2, S5a) contradicts it
- Conventions checked: 11 x 17 landscape, smallest text 8.64 pt, 8 lifelines at most, frames no more than 2 deep, continuous numbering from 1 on each diagram, [PCI] and [ID] tags present, no webhook 200s drawn
- Arrow styles read from the draw.io file: requests are solid with filled heads, answers dashed with open heads, events solid with open heads, all correct
- Draw.io text compared with the PDF page by page: 10 pages in each, no text missing, and arrows are attached to lifelines
- Cross-references between messages and sheets followed (31 to 38, 39 or 47, 53, message 11, message 25): all point to the right place
- Open items counted: 4 + 4 + 3 = 11, as the message says, each with a name against it
- All 10 page images looked at: nothing overlapping or unreadable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Lifelines, each within the limit of eight, people then own systems then outside systems. SD-14: Renter, Store manager, Browser, Rental API, UnitLedger, VeriTally. SD-15: Renter, Browser, Rental API, Access Service, UnitLedger, InkLane, Paycove. SD-16: Renter, Store manager, Rental API, Access Service, UnitLedger, GateLynk, Gate controller, Pingrove. Follows from the workshop notes, Willie's email and the OMI rows of the inventory.
   - The work **differs, and the work is right**: SD-14 omits Store manager, who exchanges no drawn message there; a note covers the task. SD-15 and SD-16 match.
2. SD-14 main order: POST /rentals, POST /holds (30 min), S2, PUT /rentals/{id}/renter, GET /tenants, then POST /tenants (none) or PATCH /tenants/{id} (good\_standing), then for each ID attempt POST /rentals/{id}/id-check, POST /sessions, S3 capture from browser straight to VeriTally marked [ID], capture\_closed, S3a, idcheck.completed webhook to the Rental API, with the browser polling GET /rentals/{id} every 2 s. Approved: PATCH /holds/{id} to a fresh 30 min, S4, ref SD-15.
   - The work **agrees**
3. SD-14 exits: 409 none\_available leads to GET availability, 409 no\_units with alternatives, S1a. do\_not\_rent leads to DELETE /holds/{id}, 403 cannot\_rent\_online with no reason sent, S2a. Declined or third unreadable (three attempts in all) leads to PATCH hold to close of next business day, POST /tasks finish\_in\_store, S3c, no text or email. Hold expiry is only a note pointing to SD-15 (decision D5).
   - The work **agrees**
4. SD-15 money order is authorize, sign, post move-in, capture (D3): POST /tokens [PCI] from browser to Paycove, POST /rentals/{id}/payment, POST /authorizations, POST /envelopes, S5, signing\_closed, S5a, envelope.completed webhook, GET signed document, POST /move-ins, POST /authorizations/{id}/capture, POST /ledgers/{id}/payments. The InkLane webhook, not the browser frame message, triggers the move-in.
   - The work **agrees**
5. SD-15 after payment posts: opt [autopay] POST /customers using authId, then PUT /ledgers/{id}/autopay. Then movein.completed is queued to the Access Service as a one-way message, and the browser's poll returns moved\_in and shows S6 without waiting for the gate code. ref SD-16.
   - The work **agrees**
6. SD-15 exits: declined card shows S4a with tries left, third decline gives payment\_blocked and S4b with the hold left running. envelope.declined leads to void authorization, DELETE /holds/{id}, S5b. hold.expired leads to void authorization and void envelope where they exist, S5c, and no DELETE because UnitLedger frees the unit itself.
   - The work **agrees**
7. SD-16 GateLynk stores (33 of 38): GET /move-ins/{leaseNo}, POST /sites/{siteId}/codes returns 202 pending, push to the controller, controller confirms, code.active webhook. Nothing in 10 minutes: one GET /codes/{id}. Active carries on as normal, pending goes to the manual path. The renter never gets a code before it is active.
   - The work **agrees**
8. SD-16 manual path (five keypad stores at once, or GateLynk still pending): POST /tasks program\_gate\_code in parallel with a 'getting it ready' email (always) and text (only with smsConsent), manager programs the controller and closes the task, task.completed carries gateCode. All paths then join: PUT /move-ins/{leaseNo}/access, email with code, lease and receipt always, text only with smsConsent. A late code.active after the task is opened is ignored.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
