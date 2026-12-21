# Fix the Will Call page from customer feedback

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21702

> **O\*NET task:** Identify problems uncovered by testing or customer feedback, and correct problems or refer problems to appropriate personnel for correction.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Correct the reported problems in a supply distributor's online pickup-order page, and complete the problem log, sending everything outside the web team to the right owner. |
|:---|:---|
| Employer (invented) | Beargrass Supply Company (plumbing and HVAC wholesale distributor), Louisville, KY |
| To hand over | Corrected HTML, CSS and JavaScript page files and completed Excel problem log |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 12) |
| Left for a person after the AI | **30 minutes**, so 95.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Daniel OBrien, Web Design  
> **From:** Andrea Rios, Digital Commerce  
> **Date:** Tuesday, August 11, 2026  
> **Re:** Will Call page, fixes and log for Thursday's release
>
> Daniel,
>
> Typing this between the branch managers' call and budget, so forgive the shorthand.
>
> The Will Call page has been live with 4.3.0 since June 30 and the complaints have piled up: 28 on the log. Tunde has a release slot Thursday at 6 AM. I'd like us to clear the whole list in one go.
>
> Two things from you by end of day Wednesday:
>
> 1. **The corrected page.** Fix everything on the list that's ours to fix, in will-call.html, will-call.css and will-call.js. Same file names, ready for Tunde to put up. It should still look like our site. Leave will-call-data.js alone, the ERP rewrites it every night.
>
> 2. **The log, finished (.xlsx).** Fill in the blue columns for every line: fixed, referred, duplicate or closed, and what was changed or what the owner needs to do. I'm sending it to the owners Thursday morning and nobody is going to call you for details, so put the details in. The routing guide has who takes what and how we rate severity.
>
> Carol ran five contractors through the page at Preston Highway at the end of July. Her notes are in the folder. Anything she saw that isn't already on the log, add it at the bottom with the next numbers and treat it like the rest.
>
> The page runs straight from the folder. Open will-call.html in a browser and it has a preview account and a pretend order service, so you can place orders all day.
>
> The screenshot is the one the Highview Comfort Air tech sent with WCF-109.
>
> Thanks. I'm in meetings until about 4 both days.
>
> Andrea

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WCF-109-customer-screenshot.png](inputs/WCF-109-customer-screenshot.png) · picture, 115 KB
- [counter-session-notes.docx](inputs/counter-session-notes.docx) · Word document, 38 KB
- [web-problem-routing-guide.pdf](inputs/web-problem-routing-guide.pdf) · PDF, 16 KB
- [will-call-data.js](inputs/will-call-data.js) · JavaScript code, 8 KB
- [will-call-problem-log.xlsx](inputs/will-call-problem-log.xlsx) · Excel workbook, 10 KB
- [will-call.css](inputs/will-call.css) · style sheet, 6 KB
- [will-call.html](inputs/will-call.html) · web page, 7 KB
- [will-call.js](inputs/will-call.js) · JavaScript code, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [will-call-data.js](output/will-call-data.js) · JavaScript code, 8 KB
- [will-call-problem-log.xlsx](output/will-call-problem-log.xlsx) · Excel workbook, 16 KB
- [will-call.css](output/will-call.css) · style sheet, 9 KB
- [will-call.html](output/will-call.html) · web page, 9 KB
- [will-call.js](output/will-call.js) · JavaScript code, 16 KB

will-call.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="will-call.html, page 1" width="300"></a>

Covering note. The graders had it too.

> Andrea,
>
> The corrected page and the finished log are ready. Everything on the list that is ours to fix is fixed, and the page is marked release 4.3.1. I tested it only in Chrome, at phone, tablet and desktop sizes. Before Thursday, someone should place one order on a real iPhone, try it in Firefox and Edge, and scan a few tags with the Clarksville scanner.
>
> **The log has 32 lines:** your 28 plus four from Carol's sessions (WCF-129 to 132).
>
> | Status | Lines |
> |---|---|
> | Fixed | 17 |
> | Referred | 10 |
> | Duplicate | 3 |
> | Closed | 2 |
>
> Everything else Carol saw was already on the log.
>
> **Please push these before or on Thursday.** The page can't correct them, and customers will keep hitting them:
> - **Dixie Highway hours (WCF-108, Floyd):** our data still says the branch closes at 5:00, and the door sign says 4:30. Until he changes it, the page will offer 4:30 pickups at a locked door.
> - **Water heater 410062 (WCF-117, Anthony):** the August 10 data still shows 4 at Shepherdsville. The counter said they had none.
> - **Filter 220418 (WCF-114, Evelyn):** it still has the wrong size in its description.
> - **Wrong POs already sent (WCF-104 and 128):** the page is fixed, but Inside Sales should correct the Fern Creek invoice and the St. Matthews order. Inside Sales isn't on the owner list, so they won't see this unless you tell them.
>
> **What customers will notice:**
> - The Place order button is now the darker brand orange, so the white letters can be read outdoors.
> - The total bar still stays in view on phones, because Carol's people liked it. It no longer covers the last boxes.
> - Enter no longer places an order. Only the button does.
>
> **My calls:**
> - The 2-hour notice counts straight clock time, so an evening order can still be picked up at 7:00 the next morning.
> - I rated the compliment (WCF-126) a 3 only to keep the column complete.
>
> I also fixed one thing nobody reported: the Indiana branches showed the tax rate as "7.000000000000001%".
>
> **For Tunde:** put up only will-call.html, will-call.css and will-call.js. The will-call-data.js in the folder is the unchanged preview copy, there so the page opens for you. It should not go live.
>
> Daniel
>
> Files are in output/:
> - will-call.html
> - will-call.css
> - will-call.js
> - will-call-problem-log.xlsx
> - will-call-data.js (preview only, do not upload)

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 2 |
| Without it | 15 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The page worked when I placed a test order at phone size, and the log gives each owner what they need. The leftover time warning disappears once a time is picked, and orders still go through correctly.
- **Nothing** (the middle answer). The page took correct test orders at phone, tablet and desktop widths, and the log gives each owner enough to act on. A warning that lingers until a time is picked doesn't affect the order.
- **Nothing**. The page works on phone and desktop, orders go through correctly, and every log line tells its owner what to do. A leftover time warning can mislead briefly, but the right times are still offered and choosing one clears it.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. In the page's script, make every date or branch change clear the old pickup-time warning or recheck that time against the new choice, then test several date and branch switches.
- **15 minutes** (counts). In will-call.js, make the page clear or recheck the old pickup-time warning whenever the date or branch changes, then test several date and branch switches.
- **15 minutes**. In the page's script, make every date or branch change clear or recheck the old pickup-time warning, then test several date and branch changes and placing an order.

**Confirmed mistakes**

Mistakes that matter:

1. After a pickup time is cleared as unavailable, the red warning stays when the customer changes the date or branch again. The page then says 2:00 PM is not available when it is, and can name the wrong branch. The warning should clear or be rechecked. *(does not work)*

Slips that would do no harm:

1. The log describes one test customer's computer as a Windows laptop in three of the new entries. The session notes say only "Counter laptop, Chrome", so Windows is an unsupported addition. *(fact or figure)*

The verdict: The corrected page fixes every problem that was the web team's to fix, and the log gives each owner enough to act on. One fault remains: a pickup time warning can stay on screen after it stops being true.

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
| What it does best | It fixes every page fault at its cause and gives each outside owner the facts needed to act without calling. | Every page fault on the list is properly fixed, and each referral gives the owner the account, order, figures and dates needed to act. | It fixes every page fault that was Web Design's to fix and gives each owner the specific facts needed to act without calling. |
| What holds it back | A red "time not available" warning can linger after the customer changes the date or branch again, and then says something untrue. | A red "time not available" warning can linger after the customer changes date or branch again, wrongly telling them a good time is unavailable. | A red "time not available" warning stays up after the customer changes the date or branch, so it can be wrong until they pick a time. |
| Why this grade | The page is ready to release, works on phones and still looks like the company's site. All 32 log lines are sorted and detailed. The lingering warning is confusing, but it does not block or corrupt an order. | The page is ready to release and works on phones, and the log is correctly sorted with details owners can act on. The leftover warning is confusing, but it clears once a time is picked and no wrong order results. | The page worked when tested at phone size, including one order from a double press. All 32 log lines are routed with usable detail. The leftover warning is confusing but does not stop or spoil an order. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The corrected page worked when I placed test orders at phone and tablet sizes, and every log line tells its owner what to do. The confirmed faults are small and would not change what anyone does.
- **Nothing** (the middle answer). The page worked when I tried it at phone and tablet widths, and the reported faults are fixed. Every log line tells its owner what to do. The remaining slips are small and change nobody's actions.
- **Nothing**. The page worked when I tried it on phone and computer layouts, and every log line tells its owner what to do. The confirmed slips are small and would not change what customers or owners do.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Add a time limit to the order step so that, when no answer comes, the page shows the existing "call the branch" message, handles late replies safely, and is tested.
- **30 minutes** (counts). Add a time limit to order sending so silence triggers the existing call-the-branch message, handle late replies safely, test with a non-answering service, and update the log entry.
- **30 minutes**. Add a time limit on waiting for the order service, after which the existing "call the branch" message appears; handle late answers safely, test with no reply, and update the log entry.

### Confirmed mistakes

Mistakes that matter:

1. The log says that if the order service fails to answer, the page tells the customer to call the branch. That happens only when an error comes back. If no answer ever comes, the button stays on "Placing order..." indefinitely with no visible message. *(does not work)*

Slips that would do no harm:

1. The log says pickup times now run from branch opening. Preston Highway, Bluegrass Parkway and Lexington open at 6:30 AM on weekdays, but the page's first time is still 7:00 AM. The log's own Bluegrass entry (WCF-127) says 7:00. *(fact or figure)*
2. Three of the added log lines say the purchasing clerk used a Windows laptop. The session notes say only "Counter laptop, Chrome", so Windows is a guess entered as fact. *(fact or figure)*

The verdict: The corrected page works on phones, tablets and desktop, and the log gives each owner the details needed to act. The main flaw is that a customer is left waiting with no message if the order service never answers, though the log says otherwise.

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
| What it does best | Every page fault is traced to its cause and properly fixed, and each log line gives its owner enough to act without calling. | It fixes the causes behind the complaints, and gives each owner a log entry with enough detail to act on without calling. | Every complaint is traced to its cause, fixed on the page or referred with enough detail for the owner to act without calling. |
| What holds it back | If the order service never answers, the button stays on "Placing order..." with no visible message, though the log says customers are told to call. | If the order service never answers, the button stays on "Placing order..." with no visible message, though the log says customers are told to call. | If the order service never answers, the button stays on "Placing order..." with no message, though the log says customers are told to call. |
| Why this grade | I ran the page at phone, tablet and desktop widths, and the order, error messages and confirmation worked. All 28 complaints and four new findings are sorted sensibly. The no-answer gap is real but rare; most professionals would miss more. | In my phone-size test the page worked: one order per double press, PO zeros kept, clear errors. All 32 log lines are filled in usefully. The no-answer gap is real but rare, and the other slips are minor. | The page works on phones and desktop, all 32 log lines are filled in usefully, and the message flags what still needs pushing. The missing timeout is a real but uncommon gap that most professionals would also leave. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the page in Chromium at 13 widths from 320 to 1366 px: no sideways overflow, the item table fits, and all targets are at least 44 px (the checkbox is 20 px but sits in a 44 px label)
- Ran pickup times with the clock set to 10:15 AM: the first slot today is 12:30, Saturday ends at 11:30, Sunday is refused, and switching to Shepherdsville clears 4:30 with a message
- Placed an order with PO 00418 and mobile +1 (812) 555-0163: the payload kept the zeros and sent 10 digits
- Double-clicked Place order: one order was sent, and the thank you screen showed number, branch, time and total
- Typed an item code and pressed Enter, as the scanner does: the item was added and no order was placed; C230B-24 gave a clear not-found message
- Submitted blank boxes on a 360x640 phone: the message by the button named the missing boxes, focus moved to the first one, and the total bar rested below the text checkbox
- Tabbed through the page at four screen sizes: every stop showed a focus ring, and the total bar covered at most 2 px of a box, only while an error was showing
- Changed branch: items stayed, stock and tax updated, and Indiana tax read 7%
- Recalculated contrast: 2.5 to 7.1 and 2.9 to 5.6, as the log says
- Compared the log with the inputs: original columns A to G unchanged for all 28 lines, and status counts of 17/10/3/2 match the message
- Checked owners, severities, duplicates, dates, prices and tax figures against the routing guide, data file and Carol's notes: no errors that matter
- Confirmed will-call-data.js is byte-identical to the input and the field names sent to the order service are unchanged

Inspector 2:

- Opened the page in Chromium at 14 widths from 320 to 1280 px: nothing runs off the side, and every button and box is at least 44 px high (the checkbox is 20 px inside a 44 px label)
- Pickup times: at 10:15 AM the first same-day slot is 12:30 PM; New Albany Saturday runs 8:00-11:30; Sundays, closed Saturdays and past dates are refused. Preston and Bluegrass weekdays start at 7:00 although they open at 6:30
- Placed an order with PO 00418 and mobile (812) 555-0163: PO kept its zeros, mobile was sent as 10 digits, and a double click sent one order
- Enter after a typed item code adds the item and does not place the order; an unknown code gives a message
- Pressed Place order with boxes blank at 360 px: the message names the missing boxes and focus moves to the first one
- Scrolled to the bottom at 360x640: the text checkbox sits clear above the total bar
- Switched branch to New Albany: items stay, and stock and tax (7%) update
- Order service rejecting: message and branch phone appear and the button comes back. Order service never answering: stuck on 'Placing order...' after 40 seconds with no message
- Left the page open an hour with a same-day time picked: the stale time is refused when Place order is pressed
- Recalculated contrast ratios: slate 7.1:1 and deep orange 5.6:1 on white, as the log says
- Log: the 28 original lines are unaltered, status counts are 17/10/3/2, duplicates point to the right entries, and referral facts match the inputs
- will-call-data.js is identical to the input file

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Log split of the 28 original lines: 13 Fixed (WCF-102, 104, 105, 106, 110, 111, 113, 116, 119, 120, 121, 122, 123), 9 Referred (103, 107, 108, 112, 114, 117, 118, 124, 127), 4 Duplicate (109 same as 102, 115 same as 106, 125 same as 105, 128 same as 104), 2 Closed (101, 126). 128 may reasonably be logged as Fixed in its own right, since leading zeros are lost in the script and letters in the field type.
   - The work **agrees**
2. Four new lines from the session notes, WCF-129 to 132 in any order: changing branch empties the order (Fixed), plus/minus buttons too small (Fixed), placeholder-only labels in Your details (Fixed), manufacturer number C230B-24 not found for item 330127 (Referred to Product Data, because the mfr field is blank in the ERP data while CD45-5R works).
   - The work **agrees**
3. Referral owners: 103 Pricing (Sandra Gilbert; acct 40718, item 330127, \$21.35 shown, \$17.90 expected, quote Q-26-1184); 107 Credit and Tax (Deepa Henry; acct 52290, WC-618090, \$31.14 tax on \$519.00, exempt since 2019); 108 and 127 Branch Operations (Floyd Watkins; Dixie Hwy closes 4:30 not 5:00 since June 1; Bluegrass Pkwy window unstaffed 7:15 to 7:40 AM on 8/6, WC-618733); 112 and 118 Commerce Applications (Tunde Ray; late text on WC-618204, ready 9:10 AM and text 1:47 PM; sign-out after about 10 minutes); 114 Product Data (Evelyn Ramos; 220418 should read 16x25x1, box marked PF8-16251); 117 Inventory Control (Anthony Friedman; 410062 at Shepherdsville shows 4, shelf 0 since 7/17); 124 Digital Commerce (Andrea Rios; saved reorder list).
   - The work **agrees**
4. WCF-101 is already fixed: the page header comment records the iOS menu fix in v4.2.1 on 2026-06-23, after the 6/9 report, and the menu opens in 4.3.0. WCF-126 is praise.
   - The work **agrees**
5. PO field: change type=number to text with a 22 character limit and stop the script passing it through Number(), so FC-2291 and 00418 both reach the order service as typed. Mobile accepts dashes, parentheses and spaces but is still sent as 10 digits.
   - The work **agrees**
6. Pickup times must come from the branch's hours for the chosen day, ending 30 minutes before close, with 2 hours' lead on the same day. Examples: New Albany on a Saturday offers 8:00 to 11:30 AM; Preston Highway at 10:15 AM on a weekday offers 12:30 to 4:30 PM for that day; Sundays and closed Saturdays offer none.
   - The work **agrees**
7. Behavior in the corrected page: Enter in the item box adds the line and does not submit; changing branch keeps the lines and refreshes stock; a second press of Place order during the 2.5 second wait sends nothing; missing or wrong fields get a written message and focus; the thank you view shows order number, branch, date and time.
   - The work **agrees**
8. Layout and accessibility: at 360 to 390 px quantity, price and remove are all reachable; the total bar stays pinned but no longer covers the last fields; targets are at least 44 px (were 22); pinch zoom works; keyboard focus is visible; gray #9AA5AD on white (2.5:1) and white on #E8772E (2.9:1) are replaced with palette colors of at least 4.5:1, such as slate #4A5A67 (7.1:1) and orange-deep #AD4A0C (5.6:1). will-call-data.js is unchanged.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
