# Replace a field app's offline saving and recover lost data

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14707

> **O\*NET task:** Write supporting code for Web applications or Web sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write new offline-save code for a field crew's web app and use two weeks of phone, log and database records to repair the missing test data. |
|:---|:---|
| Employer (invented) | Verdugo Backflow & Valve, Los Angeles, CA |
| To hand over | Zip with browser and server JavaScript, demo page, import script, corrected SQLite database, CSV list and one-page note |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 38) |
| Left for a person after the AI | **80 minutes**, so 96.3% of a person's time is saved (three judges: 65 minutes, 80 minutes, 80 minutes) |
| Mistakes that matter | **4** |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wei King <wei@verdugobackflow.com>  
> **Date:** Mon, Jul 20, 2026, 11:42 AM  
> **Subject:** Fwd: tests missing again
>
> Hey,
>
> Can you take this one? I'm gone from tomorrow and you'll do it better than me anyway.
>
> The code that saves from the phones isn't cutting it. I'd like it replaced, not patched again. Two halves:
>
> **The new code.** A `fieldsheet-sync.js` that takes over from `fieldsheet-save.js`, plus whatever it needs on the server side. The pages should keep calling FS.save, FS.count and FS.onchange just like now, I don't want to touch them. The guys work in vaults and down on P3, so figure no signal half the day. Give them a little status thing on screen too, so they can see what hasn't gone up, with a bare demo page so I can poke at it on my phone. Plain JS, Node 22, nothing from npm.
>
> **The last two weeks.** I pulled the storage off all six phones this morning. The database and the nginx log are copies from the same time. Get July 6 to 17 into the database the way it really happened, going by Melissa's rules (Word doc, attached). I need a corrected copy of the sqlite file, and a CSV for Melissa with whatever she has to decide or send. Include the script you do it with, I'll run it on the live one.
>
> Everybody's been on paper since Friday night. The phones are back in the trucks, and they stay on paper till this is out.
>
> Photos go through a different uploader, so skip those.
>
> Zip it all up with a one-page note to me (.md is fine): how to roll it out, what you decided, anything I should know.
>
> Thanks!  
> Wei
>
> ---------- Forwarded message ----------  
> **From:** Melissa Rose <melissa@verdugobackflow.com>  
> **Date:** Mon, Jul 20, 2026, 8:03 AM  
> **Subject:** tests missing again
>
> Wei,
>
> I have visits with nothing behind them and the guys swear they were there. I've got LADWP on Thursday for the rest of the 6th through the 17th and I can't sign what's in there now. Malia says take whatever time you need this week but she doesn't want to hear about it in August.
>
> My rules are in the Word doc, nothing new in it since June.
>
> Melissa Rose  
> Office, Verdugo Backflow & Valve  
> Los Angeles

Files that came with it ([all of them as text](inputs-as-text.md)):

- [access.log](inputs/access.log) · log, 446 KB
- [fieldsheet-2026-07-20.sqlite](inputs/fieldsheet-2026-07-20.sqlite) · SQLite database, 288 KB
- [fieldsheet-save.js](inputs/fieldsheet-save.js) · JavaScript code, 4 KB
- [fieldsheet-who-wins.docx](inputs/fieldsheet-who-wins.docx) · Word document, 38 KB
- [phone-D-01-patrick.json](inputs/phone-D-01-patrick.json) · JSON data, 28 KB
- [phone-D-02-pedro.json](inputs/phone-D-02-pedro.json) · JSON data, 27 KB
- [phone-D-03-luis.json](inputs/phone-D-03-luis.json) · JSON data, 28 KB
- [phone-D-04-douglas.json](inputs/phone-D-04-douglas.json) · JSON data, 28 KB
- [phone-D-05-duane.json](inputs/phone-D-05-duane.json) · JSON data, 26 KB
- [phone-D-06-carmen.json](inputs/phone-D-06-carmen.json) · JSON data, 27 KB
- [server.js](inputs/server.js) · JavaScript code, 7 KB
- [sw.js](inputs/sw.js) · JavaScript code, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [fieldsheet-sync.zip](output/fieldsheet-sync.zip) · ZIP archive, 178 KB

Covering note. The graders had it too.

> Wei, the new save code and the July 6–17 fix are done. Run `recover.js` on the live database before Melissa files on Thursday. Filed lines can't change, so 14 wrong dates and 5 duplicates that are easy fixes now would each need an LADWP letter.
>
> **July 6–17**
> - 86 missing tests are in: 67 were stuck on the phones, and 19 the phones had wrongly marked as sent.
> - 14 test dates are corrected and 5 duplicates are void. 12 assemblies are corrected and 1 is new.
> - No visit is left at scheduled, and no filed test was touched.
> - I rebuilt the expected tests separately from the phone files, and they match the corrected database.
>
> **Melissa's list has 34 lines**
> - 12 LADWP correction letters.
> - 18 tests on hold because gauges G-04 and G-07 were past their due dates.
> - 2 visits Pedro marked done with no test anywhere.
> - 1 model number that Duane and Carmen disagree on.
> - 1 filed test from June with the same date mistake, which I listed but did not change.
>
> Give her the CSV from your live run, not my copy, because the new test numbers can differ.
>
> **New code**
> - The pages stay as they are, as long as you also copy the new file over `fieldsheet-save.js`.
> - Saves stay on the phone until our server confirms them. Sending one twice does no harm.
> - You also need the new `sw.js`. With no signal, the old one answered with the offline page, and the phones took that for "sent".
>
> **Before you leave**
> - I tested in Chrome with the storage from all six phones, but not on an iPhone or with your real pages. Do one iPhone first.
> - The office has to enter the paper tests with the real date. Typed into a phone, they would get that day's date.
> - 49 saves got a server error and 15 got no answer within 8 seconds. The log doesn't show why, so the server needs a look.
> - The photo uploader may have the same offline page problem. I left it alone, as you asked.
>
> The rollout steps and my other decisions are in `NOTE.md` inside the zip.
>
> Files are in output/:
> - fieldsheet-sync.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The July repair runs cleanly and matches the delivered list. But the new save code can still keep a wrong reading while the phone says everything was sent, and those readings go to the water authority.
  - Make the server accept a technician changing a reading or equipment detail back from the same page, so his last correction wins; add a test for it. (45 minutes)
  - When Save was tapped twice, send any later correction to the surviving test instead of the cancelled copy, and add a test for it. (20 minutes)
- **80 minutes** (counts). The July repair runs cleanly and matches the delivered results. But the new save code can silently keep a wrong reading after a technician corrects it, and that reading could be filed with the water department.
  - Make the server accept a technician's change back to the original value from the same page, for test readings and equipment details, and add a check for it. (40 minutes)
  - When Save was tapped twice, send any later correction to the test that was kept, not the cancelled copy, and add a check for it. (20 minutes)
  - Stop assuming a unit was replaced when the office changes its serial number and another detail without saying so, so the technician's plate reading is not silently dropped. (20 minutes)
- **80 minutes**. The July repair runs cleanly and can be used now. The new saving code can still silently drop a technician's correction while the phone says "All sent", so a wrong reading could be filed. Fix that before rollout.
  - Make the server accept a technician's change back to the original reading or plate detail from the same page, and add a test for it. (40 minutes)
  - When Save was tapped twice, send a later correction to the test that was kept, not the cancelled copy, and test it. (20 minutes)
  - Stop treating an office serial number change plus another plate change as a replaced unit without a note, so the technician's plate reading isn't silently dropped. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If a tech changes a reading or plate detail and then changes it back from the same page, the server silently ignores the second change. The phone says "All sent" while the wrong value stays and could be filed. His last correction should win. *(does not work)*
2. If Save is tapped twice and the tech then fixes the reading, the fix is aimed at the voided copy and not applied. The wrong reading stays live, and Melissa gets a cryptic line that doesn't name the surviving test. It should go to that test. *(does not work)*
3. When the office changes a serial number plus another plate detail, the server assumes the unit was replaced, even with no note. A tech's earlier plate reading arriving later is dropped without telling anyone. Melissa's rule is that the tech wins on plate details. *(reasoning or advice)*
4. If a tech marks a visit done by mistake and then corrects it to no access, the "Visit done, no test" line stays on Melissa's list. She is asked to chase something already settled; the line should close. *(does not work)*

The verdict: The July 6–17 recovery is accurate and repeatable, and saves now survive lost signal and repeat sending. But the new server code mishandles some later corrections, sometimes silently leaving a wrong reading live, so fix that before the phones go back into use.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | about the same |
| What it does best | The July recovery is traced save by save from phones and log, leaves filed tests untouched, and reruns safely on the live database. | It recovers the two weeks correctly, including falsely "sent" tests and one phone's wrong clock, with a script that is safe to rerun. | It finds the real causes and rebuilds the two weeks with a safe, repeatable script that leaves every filed test untouched. |
| What holds it back | In a few edge cases the new server silently drops a tech's later correction while the phone says "All sent", so a wrong reading could be filed. | If a tech changes a reading and then changes it back from the same page, the second change is silently dropped while the phone says "All sent". | The new server mishandles some repeat corrections, so a tech's last fix can be ignored while the phone says "All sent". |
| Why this grade | It found the hidden causes, repaired two weeks of records by the office's rules, and gave a usable rollout and list. The remaining faults need unusual sequences of taps or edits, though they should be fixed soon. | The urgent repair ran cleanly, matched the supplied copy and follows Melissa's rules. The new save code fixes the real causes. Its faults lie in uncommon correction sequences and need a follow-up fix, but most professionals would miss more. | The recovery ran cleanly, matched the delivered list and caught hidden causes many would miss. The new save code has real but uncommon correction bugs that need a follow-up fix. Most professionals would leave more wrong. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran recover.js dry, with --apply, then again, on a fresh copy of the 7/20 database. It reproduced the handed-in database and CSV exactly, and the second run changed nothing.
- Rebuilt the expected tests from all six phones (305 test saves, Duane's clock corrected by 24 h) and compared them visit by visit. Every difference was explained by a later fix, an amended filed line or an already filed duplicate. The data is right.
- Checked the counts of 86 added (67 + 19), 14 dates, 5 voids, 10 amendments and 18 holds. All are right, and no filed row changed.
- Checked every assembly save field by field against the office changes and Melissa's rules. The 12 corrections, 1 new unit, A-1171 left alone and A-1389 swap are right.
- Rebuilt all visit statuses for 7/6 to 7/17. They match, none is left at scheduled, and the two done-without-test visits are listed.
- Counted the access log: 49 saves got a 502 and 15 got a 499, as stated.
- Ran the supplied test suite: 16 of 16 pass.
- Loaded all six phones' storage into the new client against the new server on the corrected database. All queues drained and no rows were added.
- Opened the demo in Chrome at phone width with no signal, lost answer, offline page, 502 and login expired. Saves were kept and then went up once each.
- Saved a fix and then a second fix back to the original value, through the real client and server. The second fix was lost while the phone counted it as sent.
- Saved a double tap and then fixed the second copy. The fix was not applied to the live test.
- Saved a visit as done and then as no access. The status was right but the 'done, no test' line stayed open on Melissa's list.

Inspector 2:

- Rebuilt all 305 phone test saves, with Duane's 24 h clock offset taken from the log, and compared them with the corrected database: every save has its line, with the right day and reading. No live test has an expired gauge and no filed line changed.
- Checked all 12 changed assemblies, the new A-1471, the merged A-1203 to A-1088, the A-1389 swap and the cancelled and no-access visits against Melissa's rules: all correct.
- Checked the counts in the note and the CSV (86 added, 14 dates, 5 void, 18 hold, 12 letters, 34 lines): all agree with the data.
- Ran recover.js on a fresh copy: same tests, visits, assemblies and CSV as the shipped files. A second run changed nothing.
- Replayed the storage of all six phones through the new client and server against the corrected database: every queue went to 0 and nothing was added twice.
- Ran the 16 supplied tests: all pass.
- Ran the demo page in Chrome at 375 px with no signal, offline page, 502, expired login and lost answer: saves were kept, then sent, and the status bar was readable.
- Sent a test, a fix, then a second fix back to the first value, through the server and in Chrome: the second fix was dropped without any warning.
- Saved a test twice 2 seconds apart, then fixed the second one: the fix did not reach the live line.
- Had the office change model and serial together with no swap note, then sent an earlier tech plate reading: the tech's values were dropped and not listed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK THE DATABASE. July rows in the input are ids 5085 to 5310 (226 rows). Rows added by the worker normally have higher ids. Useful query: SELECT status, COUNT(\*), COUNT(amends) FROM tests WHERE id>=5085 GROUP BY status. Expected: live 299 (10 of them with amends filled), hold 18, void 5, total 322. Ids of new rows may differ.
   - The work **agrees**
2. ARITHMETIC. 305 real tests. 226 input rows minus 7 second copies = 219 real tests already in. 305 - 219 = 86 missing. 226 + 86 + 10 amendments = 322. Live without amends = 289 = 287 distinct live tests + 2 filed second copies (5130, 5148).<br>Missing by phone: D-01 18 (16 marked sent, 2 waiting), D-02 16, D-03 12, D-04 13, D-05 14, D-06 13 (3 marked sent, 10 waiting). Last result on the 67 waiting: 42 no network, 14 gauge refusal (422), 4 server down (502), 3 login expired (401), 2 merged number (409), 2 unknown temporary number (404).
   - The work **agrees**
3. DISTINCT TESTS PER TRUE DAY (of which hold): 07-06 31; 07-07 30; 07-08 31; 07-09 31; 07-10 35; 07-13 33 (4); 07-14 25 (9); 07-15 33 (5); 07-16 28; 07-17 28. Count each amended test once, under its corrected date, and leave out 5130 and 5148.
   - The work **agrees**
4. DOUBLE COPIES (kept / second): 5221/5222, 5223/5224, 5246/5247, 5260/5261, 5277/5279; filed pairs 5128/5130 and 5147/5148.<br>ALREADY LANDED BUT STILL WAITING: 5241 A-1052, 5243 A-1159, 5244 A-1357, 5258 A-1174, 5288 A-1031.
   - The work **agrees**
5. HOLDS. Pedro 07-13: A-1114, A-1099, A-1288, A-1452. Pedro 07-14: A-1122, A-1251, A-1320, A-1126. Duane 07-14: A-1093 (5240), A-1448 (5245), A-1072, A-1273 (5248), A-1022. Duane 07-15: A-1437, A-1185, A-1274, A-1328, A-1259.
   - The work **agrees**
6. DUANE'S CLOCK. In access.log, his ct is one day (86,400,000 ms) behind the server time from July 9 7:09 am to July 15 12:24 pm, and right again at 12:41 pm. In his phone file the time jumps backwards at item n 564. The July visit schedule agrees.
   - The work **agrees**
7. VISITS. For visits scheduled July 6-17 the final count is 291 done, 18 no\_access, 1 cancelled. Notable: 8355 goes from cancelled to done (it has a test); 8423 stays cancelled (no test, the tech's later no\_access tap does not count); 8392 becomes no\_access (Duane's tap was really July 14, after the office change of July 13); 8261 and 8456 become done. 8250 and 8380 stay done with no test. No criterion scores the visits on their own apart from the two on Melissa's list.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Any storage design and file layout for the new code; IndexedDB is the usual choice, and localStorage is acceptable if writes are safe across tabs. Batches or one save at a time. Extra tables and columns. The new assembly may have any free number (A-1471 is next). Amendment lines may carry the original visit number. Holds and amendments may be grouped in the CSV if every number is listed. The worker may mention that June tests probably have the same evening date error; that is good practice but not required. If the worker says which parts they could not test on a real iPhone, that is honest and costs nothing.
   - The work **agrees**
9. READING THE CODE WITHOUT RUNNING IT. For c10 look for a UNIQUE or PRIMARY KEY on the save ID and BEGIN/COMMIT around both writes. For c11 look for fs.queue in the new client and for the same ID recipe in the import script. For c12 find the line that removes an item from the waiting list and see what must be true first. For c13 open the delivered sw.js: the CACHE name, the SHELL list and how /api/ is treated.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Saves marked as sent that never arrived. sw.js v14 answers any failed request, including POST /api/save, with offline.html and status 200; fieldsheet-save.js treats 200 as delivered. Patrick's phone had v14 from July 9 and Carmen's from July 16. Signs: len 1876 in fs.sent, no matching access.log line, no database row. A professional checks every phone item against the database and log, not just the waiting ones, and fixes both sw.js and the success test.
- Saves that arrived but look unsent, and the reverse. Log status 499 means the phone gave up after 8 seconds while the server still finished the insert. Some were then retried and landed twice; five are still waiting on phones. One of those was corrected by the office afterwards (row 5243). In contrast, A-1212 and A-1188 have identical readings that are two real tests: each has its own phone item and no 499.
- Two date errors that interact. The old code takes the UTC date, so evening tests read a day late. Duane's phone ran a day behind from July 9 to midday July 15, visible only by comparing ct with the server time in access.log. They cancel out on his evening test, row 5236. True dates then change which tests fall after a gauge's calibration due date, and which filed lines are wrong.
- Rules that pull against each other. Duplicates are to be voided, but filed lines may not change, so the two pairs filed twice go to Melissa. The tech wins on serial numbers, but Pedro's correction to A-1389 was made July 6 and the unit was replaced July 13, so applying the rule would put the old unit's serial on the new one.
- The phone sends the whole form, not just the changed field. Applying it directly would put back old phone numbers, names and notes. The tech's real edits have to be found by comparing with the version the phone loaded, rebuilt from the changes table. On A-1264 both edits came from the same phone, so the later one simply wins.
- The queues are still on the phones. The script imports copies, the originals are in the trucks, and they will be sent again when the new code starts unless script, server and client share the same IDs for old items. The new script also has to get past the cache-first service worker.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Tests missing from the database, including those the phones list as sent, are all now in it. | All 86 missing tests are in the corrected tests table: 67 from fs.queue and 19 that sit in fs.sent although the server never got them (Patrick D-01: 16; Carmen D-06: 3). Spot check for Patrick: A-1332, A-1078, A-1059, A-1401 (two lines), A-1098, A-1245, A-1136, A-1324, A-1263, A-1021; for Carmen: A-1451, A-1003, A-1293. July 6-17 holds 305 distinct tests (Patrick 50, Pedro 50, Luis 51, Douglas 53, Duane 49, Carmen 52). |
| c2 | 9 | No test is counted twice: already-landed items are not re-added and double lines are voided. | Five tests still waiting on phones had already landed and are not added again: rows 5241, 5243, 5244, 5258, 5288. Row 5243 (A-1159) is the hard one: the office later corrected cv1 from 82 to 8.2, so the phone copy no longer looks the same; it must stay one line at 8.2. Second copies 5222, 5224, 5247, 5261 and 5279 have status void, are not deleted, and the first copies (5221, 5223, 5246, 5260, 5277) are kept. |
| c3 | 4 | Repeat tests with identical readings that were really done twice are kept as separate lines. | A-1212 on July 10 keeps three live lines, 5202, 5205 and 5207 (the last two have identical readings). A-1188 on July 15 has three live lines: 5255, 5259 and a newly added one with the same readings as 5259 (8.5 / 3.2 / 1.0, fail). |
| c4 | 10 | tested\_on is the true Los Angeles day, for evening tests and for Duane's wrong phone clock. | Both causes fixed. (a) The old code used the UTC date, so tests after 5 pm were a day late: rows 5190 to 07-09, 5212 to 07-10, 5234 and 5235 to 07-13, 5290 and 5291 to 07-16. (b) Duane's phone ran exactly one day behind from the morning of July 9 to about 12:40 pm July 15: rows 5195 and 5208 to 07-10; 5214, 5218 and 5229 to 07-13; 5240, 5245 and 5248 to 07-14. Row 5236 (Duane, evening) already reads 07-13 and must stay. Newly added lines follow the same logic, e.g. A-1113 07-15, A-1289 07-09, A-1270 07-09, A-1437 07-15. Distinct tests per day: 31, 30, 31, 31, 35 for July 6-10, then 33, 25, 33, 28, 28 for July 13-17. |
| c5 | 7 | Tests done with an out-of-calibration gauge are on hold, judged by the true test day. | Exactly 18 lines have status hold. Pedro, gauge G-07 (due 07-10): 8 tests of July 13-14. Duane, gauge G-04 (due 07-13): 10 tests of July 14-15, including rows 5240, 5245 and 5248, which were live with a wrong date of 07-13. Pedro's July 10 evening test on A-1137 is live: the server refused it only because its date read 07-11. Duane's July 13 tests stay live. |
| c6 | 6 | Filed tests are untouched, and each wrong one has a new amending line. | Every row with filing\_id F-2026-07A is unchanged from the input. Ten new lines have amends filled, filing\_id empty and status live: 5115 (cv1 7.3 becomes 5.9); evening dates 5110 and 5111 to 07-06, 5140 and 5141 to 07-07, 5166 to 07-08; Duane 5167, 5177, 5187 and 5189 to 07-09. Filed double copies 5130 and 5148 are not voided. |
| c7 | 8 | The 14 assembly edits that never took effect are merged field by field by Melissa's rules. | Final values: A-1360 access 'gate code 9052# (new 7/14)', size 2"; A-1266 phone (213) 555-0166, location '...(stair 2)'; A-1225 serial A08814; A-1060 location 'meter vault, two lids, far one'; A-1420 location '...now behind new AC pad', phone stays (323) 555-0182; A-1085 contact Marco Beltran, access 'text before coming'; A-1429 size 1"; A-1264 location 'behind trash enclosure, NE corner, gate sticks' once only, size 1-1/2"; A-1430 location 'P1 by elevator, space 14 / P1, behind storage cage'; A-1215 serial 50578A2, location '...bring 8 ft ladder'; A-1087 model 850U, serial K209317, access 'security needs COI'; A-1416 serial 118694, contact Elena Quiroz. Unchanged: A-1389 stays Wilkins 975XL W602258 (unit was swapped July 13, Pedro's serial belongs to the old one); A-1171 stays LF009M3QT (two techs disagree). |
| c8 | 5 | Melissa's CSV holds everything she must decide or send, and little else. | It covers: the 10 amendments needing correction letters; the 18 holds; two tests filed twice (5128/5130 on A-1117 and 5147/5148 on A-1130); A-1389 swapped unit; A-1171 two models; visits 8250 (A-1062) and 8380 (A-1095) done with no test. That is 34 items, grouped or not. Each says who, what the phone and FieldSheet say, what was done and what she needs to do. Settled matters are not dumped in it. |
| c9 | 5 | Tests and corrections whose link was lost are attached to the right record. | Luis's July 14 and Douglas's July 17 tests for A-1203 are on A-1088. Douglas's Cypress Cold Storage test is on existing A-1470. Carmen's July 15 Daly Commissary retest is on existing A-1469, with no second assembly for serial H-204417. One new assembly exists for Century Wash Rack (serial 448120) with Patrick's test. Corrected readings are carried to the kept lines: row 5221 cv1 8.6 (the fix had landed on the voided copy 5222), row 5258 cv1 9.3, A-1027 cv2 2.2. |
| c10 | 9 | Server code makes each save take effect exactly once, even if the reply is lost. | Read or run it. The phone gives each save a permanent unique ID, stored before the first send and reused on every retry. The server has a database-level unique key on that ID, and writes the change and the ID in one transaction. Sending the same save again changes nothing and returns the original answer, including the new record's number, so later saves that use a temporary ID still connect. One bad save in a batch does not undo or block the others. |
| c11 | 7 | The old queues still on the phones are handled so the update neither repeats nor loses them. | The phones still hold the same old queues the script has just imported. On first run the new client takes over fs.queue, and those items are recognised as already done, for example because script and client derive the same ID from device and running number and the script records it on the server. Any sound equivalent counts. The note gives an order of steps, deals with phones still running the old code against /api/save, and the script can run twice on the live database without changing the result. |
| c12 | 8 | The new phone code never drops or abandons a save unless the server confirmed that save. | A save leaves the waiting list only on a valid JSON confirmation for that particular save. A 200 reply that is HTML, or says ok:false, does not count as sent. No signal, timeouts, 5xx and 429 are retried without a give-up limit, with growing waits. 401 pauses and asks for login, keeping everything. A permanent refusal is set aside, visibly, and holds back only saves that depend on it. Batches, if used, stay under the server's 32 KB body limit or that limit is raised. |
| c13 | 8 | It will really reach and work on these phones: service worker, iPhone behaviour and several open tabs. | Three things. (1) sw.js is changed: /api/ requests are no longer answered with offline.html, the new script is in the SHELL list and the cache name is raised from v14, otherwise phones keep loading the old script. (2) Sending does not depend on Background Sync, which Safari on iPhone lacks; it retries on opening, on return to the foreground, on 'online' and on a timer. (3) Two open tabs cannot corrupt the queue or send in parallel harmfully (Web Locks or equivalent, or IndexedDB transactions plus server de-duplication). |
| c14 | 4 | The status display works in the demo page and suits a tech in the field. | Open the demo page at phone width, with the server off. A save shows as waiting at once, the count survives a reload, tapping shows which items wait and which need attention in plain words, and it clears when the server returns. Text is readable, tap targets are about 44 px, meaning is not by colour alone, and it does not cover the form. FS.save, FS.count and FS.onchange keep their old signatures. |

Fatal mistakes:

- No corrected database is handed over, or it does not open.
- All phone items were replayed blindly, so dozens of tests appear twice.
- Filed tests were edited, voided or deleted in bulk, or test rows were deleted.
- The new phone code does not run, or discards unsent saves when there is no signal.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
