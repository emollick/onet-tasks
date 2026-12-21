# Build the tablet orientation into GateLog

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › everyday assignment for O\*NET task 3466

> **O\*NET task:** Use object-oriented programming languages, as well as client and server applications development processes and multimedia and Internet technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Add a web-based safety orientation with alarm sounds, video, quiz, printable card and records to a small company's existing visitor sign-in application. |
|:---|:---|
| Employer (invented) | Bayou Tortue Fluids, LLC, Lafayette, LA |
| To hand over | Zip of the updated GateLog web application, with README |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Alexis Herrera <aherrera@bayoutortuefluids.com>  
> **To:** Systems <systems@bayoutortuefluids.com>  
> **Date:** Monday, September 21, 2026, 9:52 AM  
> **Subject:** Fwd: Orientation on the iPads
>
> Between meetings so this is short. Darnell's right, the binder has to go. Please build this into GateLog, not as a separate thing.
>
> I need the whole gatelog folder back as one zip, finished and working, that Chidi can put on the front office PC herself. That PC has Python 3.11 and nothing else, and no internet. The lobby iPads are both on Safari.
>
> The database in the zip is a copy from Friday at 2:40. The live one keeps moving, so your version has to upgrade it where it sits. Don't send me one to paste over it. Add whatever Chidi and Darnell need to know to the README.
>
> Thursday noon please. We have a 12-man crew coming in Monday the 28th and I don't want them standing around a binder.
>
> Alexis
>
> ---------- Forwarded message ----------  
> **From:** Darnell Meyer <dmeyer@bayoutortuefluids.com>  
> **Date:** Friday, September 18, 2026, 3:15 PM  
> **Subject:** Orientation on the iPads
>
> Alexis,
>
> Here's everything for the tablet orientation. What I'm after:
>
> - A person signed in at the desk taps their name on the iPad, goes through the screens for their type, plays the alarms, answers the questions and signs.
> - Chidi can see on the gate page who is current and who isn't, and can print the card.
> - I get a list of every try and what they missed.
>
> My rules are at the back of the script. I change some of the questions every January, so put them somewhere I can edit without calling a programmer.
>
> We have two iPads, so two people will be going at once.
>
> Darnell
>
> **Attachments:**  
> gatelog.zip  
> HSE-014_orientation_script.docx  
> orientation_questions_2026.xlsx  
> orientation_media.zip  
> HSE-014_orientation_form.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HSE-014\_orientation\_form.pdf](inputs/HSE-014_orientation_form.pdf) · PDF, 3 KB
- [HSE-014\_orientation\_script.docx](inputs/HSE-014_orientation_script.docx) · Word document, 161 KB
- [gatelog.zip](inputs/gatelog.zip) · ZIP archive, 58 KB
- [orientation\_media.zip](inputs/orientation_media.zip) · ZIP archive, 708 KB
- [orientation\_questions\_2026.xlsx](inputs/orientation_questions_2026.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [gatelog-1.5.zip](output/gatelog-1.5.zip) · ZIP archive, 836 KB

Covering note. The graders had it too.

> Alexis,
>
> The orientation is built into GateLog and ready for Chidi to install: `gatelog-1.5.zip`. **I had no iPad or Windows PC here**, so before Monday someone needs to go through it once on each iPad. They should check that all three alarms can be heard and the windsock video plays.
>
> I put it over a copy of Friday's GateLog and ran two iPad-sized Chrome windows at once. The upgrade ran in place, and every visit and existing card came through unchanged. The three alarms and the video played to the end. One person missed, retried, passed and got card 26-0066. The other missed twice and was told to see Darnell. Darnell's 14 questions, screen wording and signing statement match what he sent.
>
> **Chidi**
> - The README has the install steps, about ten minutes, plus how to go back if something goes wrong. It also covers setting up the iPads and the daily routine.
> - The zip has no database and no `config.json`, on purpose, so nothing can overwrite the live records or the PIN.
> - She can try it first on a separate practice copy. Tries on the real one are kept for good.
>
> **Darnell**
> - He changes questions on a new Questions page in GateLog. His spreadsheet is no longer read.
> - His list is on the Orientation tries page: every try, newest first, with what they missed.
> - If someone passes the questions but leaves before tapping Finish, it shows as "Not signed" and they start over.
>
> **Monday's crew**
> - My estimate is 10 to 15 minutes each, so 12 people on two iPads is 60 to 90 minutes.
> - Any computer or tablet on the office wifi can open the same page as a third station.
> - Chidi can add the 12 names ahead of time and just sign them in Monday.
>
> **Question for Darnell**
> - If someone passes as a Visitor and later comes back as a Contractor, should their card still count? They never saw screens 6 to 8. His rules don't say, so GateLog shows them as Current until the card expires. For now, Chidi can blank their orientation date and the iPad will give them all 8 screens.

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

- **Nothing**. I ran it on a copy of Friday's records. The upgrade, orientation, scoring, two-miss stop, card numbers and tries list all worked. The fixed "second miss" wording is correct under today's rule and matters only if that rule changes.
- **Nothing** (counts). I installed it over the Friday copy: records upgraded in place, and screens, scoring, cards and the tries list worked. The fixed "second miss" wording only matters if Darnell changes his two-try rule.
- **Nothing**. It upgraded the supplied records in place, and orientation, scoring, card numbers and the tries list worked when run. The typed-in "second miss" wording is correct under today's rule and matters only if that rule changes.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The README says the two-miss limit can be changed in one settings file. The iPad stop pages have "second miss" and "two misses" typed in, so after a change they state the wrong number. The wording should follow the setting, or the README should mention those pages. *(does not work)*

The verdict: The iPad orientation is finished and working: it upgrades the live records in place, scores by Darnell's rules, issues the right card numbers and explains installation clearly. The one flaw is stop-page wording that stays at \"two misses\" if that limit is ever changed.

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
| What it does best | It builds every one of Darnell's rules into GateLog, upgrades the live database safely, and handles two iPads, Safari media and card numbers correctly. | Builds every one of Darnell's rules into GateLog, upgrades the live records in place, and handles iPad sound playback and two people finishing at once. | It upgrades the live database in place and enforces every one of Darnell's rules on the server, with two iPads running safely at once. |
| What holds it back | The iPad stop pages have "second miss" and "two misses" typed in, so they would be wrong if the limit setting changes. | The iPad stop pages have "two misses" typed in, so they would be wrong if Darnell ever changed that limit. | The iPad stop pages have "two misses" typed in, so they would be wrong if Darnell later changes that limit. |
| Why this grade | I upgraded the supplied database and ran a contractor through a miss, a pass and a card; it all worked. The install steps suit a non-technical desk clerk, and it guards against problems most professionals would miss. | In a trial run it upgraded the old records, took people through to numbered cards, stopped someone after two misses and listed every try. Install steps are safe and plain. Most professionals would miss several details handled here. | I installed it over the Friday copy and ran people through: scoring, starred questions, lockout, signing, card numbers and the tries list all worked. The install steps suit a non-technical person, and only a trivial wording slip remains. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. In my test the records upgraded in place, and the screens, alarms, video, questions, signing and card all worked. The "still there?" tap slip is rare and Back undoes it. Trying each iPad once is normal setup.
- **Nothing** (counts). It does everything asked, upgraded the real records safely when I ran it, and has clear install steps. The "still there?" tap fault only appears after minutes of idleness, and Back undoes it.
- **Nothing**. It upgraded Friday's records in place, and scoring, two-try limit, cards and tries list followed Darnell's rules when I ran it. The tap-through on the idle notice is rare and Back undoes it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The "Are you still there?" notice says to tap anywhere, but in a Chrome test the tap also pressed the button underneath and moved the person to the next screen. The tap should only close the notice. Back undoes it. *(does not work)*

The verdict: The orientation works inside GateLog: it upgrades the existing records in place, follows Darnell's rules, and issues the right cards, with clear instructions. The one flaw found is small: tapping away the idle notice can also press the button beneath it.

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
| What it does best | The whole orientation works inside GateLog, upgrades the live records where they sit, and handles Safari playback and two iPads finishing at once. | It builds Darnell's full rule set into GateLog, upgrades the live database in place, and handles Safari media and two iPads at once. | It builds every one of Darnell's rules into GateLog, upgrades the live records in place, and handles Safari media and two iPads at once. |
| What holds it back | It was never run on a real iPad or Windows PC, and tapping the idle notice can also press the button underneath. | It was never run on a real iPad or Windows PC, and the idle notice lets a tap through to the button underneath. | Tapping to dismiss the "Are you still there?" notice can also press the button underneath, and nothing was tried on a real iPad. |
| Why this grade | I installed it over the old copy and ran it start to finish. Records upgraded, the rules held, and cards and tries came out right. Instructions suit a non-technical person, and the untested iPads are openly flagged. | Everything requested is there and fits the existing program. Live records are protected, the instructions suit a receptionist, and the message admits what was not tested. The only confirmed fault is trivial. Most professionals would miss several of these details. | It ran when tested: records survived the upgrade, pass rules and card numbers worked, and the gate page and tries list were right. Instructions suit a non-technical installer, and it admits no iPad test. Only a harmless slip was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Upgraded Friday's database in place on Python 3.11: all 142 visitors and 750 visits unchanged, and a v3 backup was kept. The 1.4 code still runs on the upgraded file.
- The bundled 46 unit tests pass on Python 3.11.
- Compared the wording of all 8 screens with HSE-014 and all 14 questions, answers, stars and screen numbers with the spreadsheet by script: they match. The signing statement and card text match the form when read side by side.
- The sound, video and picture files are byte-identical to the originals. The video is H.264 and range requests return 206.
- Ran the full iPad flow in WebKit (contractor, 8 screens, 14 questions) and in Chrome (visitor, 5 screens, 8 questions). All three alarms and the video played to the end, and Next stayed locked until they had.
- Jumping ahead, skipping the media and opening desk pages without the PIN were all refused.
- Scoring: 7 of 8 and 12 of 14 pass, 11 of 14 misses, and a missed starred question fails at 13 of 14. The pass mark recalculates when a question is added.
- The second miss the same day shows 'See Darnell Meyer', and the next day the person can try again.
- Card numbers: 26-0066 follows 26-0065, two people finishing at once got different numbers, and January 2027 starts at 27-0001. A duplicate or badly formatted typed number is refused with a clear message.
- Expiry: a card passed 3/14/2026 is Current on 3/14/2027 and Expired on 3/15/2027.
- The idle warning appears and the iPad returns to the names list at five minutes.
- Checked the gate page, tries list, questions page, visitor page and printed card: all are readable and complete.
- The practice copy starts on port 8090 with its own empty database. Blanking an orientation date puts the person back on the iPad list as the README says.

Inspector 2:

- Upgrade in place: copied the new files over Friday's GateLog and started it on Python 3.11. Migration 004 applied, gatelog-v3.db was backed up, and all 142 visitors and 750 visits were identical before and after.
- Rollback claim: GateLog 1.4 opens and lists the gate page on the upgraded database, as the README says.
- Test suites: the 46 tests in the zip pass on Python 3.11. The original 1.4 tests also pass against the new code.
- Content: screens 1 to 8 match Darnell's script paragraph by paragraph. All 14 questions, stars, screens and answers match the spreadsheet exactly. The signing statement and card match HSE-014. The media files are byte-identical.
- Two Chrome windows at once at iPad size: names list, all screens, three alarms and the video. Next stays locked until everything has played, and the server also refuses to move on without it.
- Screen order: jumping ahead to screen 4 or to the questions is sent back to screen 1.
- Scoring: 13 of 14 with a starred miss fails, 12 of 14 without one passes, and 6 of 8 fails. The miss page shows the score and screens but no answers.
- Second miss the same day sends them to Darnell and blocks a restart. They can try again on a later day.
- Card numbers: the first iPad card is 26-0066, following 26-0065. A typed duplicate or badly formed number is refused. After a paper card 26-0070 was typed in, the iPad gave 26-0071.
- Dates: a card passed 9/18/2026 is good through 9/18/2027. Current, Expired and None are correct for all 10 people on site.
- Idle: a warning appears in the last 30 seconds and the iPad returns to the names after five minutes.
- Safari needs: sound and video answer range requests with 206 and the right types. The video is H.264 yuv420p and plays inline.
- Looked at page images of the gate, tries, questions, question form, visitor form, printed card and all iPad screens. Nothing was cut off or overlapping.
- Not tested: a real iPad in Safari or a Windows PC. The message says this has not been done and asks for it before Monday.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Passing: Visitor takes screens 1-5 and questions 1-8 and needs 7 right (80% of 8 = 6.4, rounded up). Contractor and Driver take screens 1-8 and questions 1-14 and need 12 (80% of 14 = 11.2, rounded up). From the rules at the back of the script and the 'Who gets it' column.
   - The work **agrees**
2. Starred questions are 5 and 6 for everyone, plus 11 and 12 for contractors and drivers. Missing any one is a miss whatever the score, so a visitor with 7 of 8 who missed 5 does not pass, and a contractor with 13 of 14 who missed 11 does not pass. Answer key 1-14: C A D B C A B D C B A D A C.
   - The work **agrees**
3. With the clock held at 2026-09-18T14:40 the copy has 10 people on site. Current: Kevin Stelly (good through 6/10/2027), Melissa Meaux (2/5/2027), Hector Bergeron (3/4/2027), Melissa Broussard (3/3/2027). Expired: Denise Segura (5/22/2026), Curtis Prejean (3/17/2026), Tuan Ramirez (6/2/2026). None: Yvette Reed, Jose Garza, Blake Stelly. Good through is orientation\_date plus 12 months, inclusive.
   - The work **agrees**
4. On that copy the iPad name list therefore shows six people: Denise Segura, Curtis Prejean, Yvette Reed, Jose Garza, Blake Stelly, Tuan Ramirez. Segura, Prejean, Garza and Stelly get all 8 screens, Reed and Ramirez get 1-5.
   - The work **agrees**
5. The next card number issued on the copy in 2026 is 26-0066, because the highest 2026 number in the visitors table is 26-0065. A desk-typed paper card with a higher number moves the sequence up, and the first card of 2027 is 27-0001.
   - The work **agrees**
6. The date and card number are written to the visitor only after the statement on HSE-014 is accepted and a typed name is submitted. Two misses in one calendar day block a third try until the next day. Every try is kept.
   - The work **agrees**
7. The database change is a new migration numbered 004. Started against the supplied database (user\_version 3) it upgrades in place, keeps all 142 visitors and 750 visits, and leaves data/backup/gatelog-v3.db.
   - The work **agrees**
8. StaticFiles as supplied serves only .css, .js, .svg and .png and always sends the whole file. It has to be extended to .mp3 and .mp4 with the right types and to answer Range requests with 206 and Content-Range, because Safari on iPad needs byte ranges to play media. The iPad pages are added with public=True, and the correct answers are graded on the server and not sent to the browser.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
