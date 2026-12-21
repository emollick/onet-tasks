# Choose the toolset for six museum touchscreens

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21712

> **O\*NET task:** Select programming languages, design tools, or applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which software six museum touchscreen stations should be built and run on, and back it with a memo, a workbook and a client letter. |
|:---|:---|
| Employer (invented) | Dequindre Exhibit Works LLC, Detroit, MI |
| To hand over | Word decision memo, Excel workbook and one-page Word client letter |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 30) |
| Left for a person after the AI | **60 minutes**, so 96.2% of a person's time is saved (three judges: 60 minutes, 60 minutes, 70 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order DXW-2291**  
> **Job:** 26-041 Caniff Street Museum, *Second Shift*  
> **Opened by:** Steven Carter, Mon Oct 12, 2026, 8:12 AM  
> **Assigned to:** Interface design  
> **Due:** Fri Oct 16, noon  
> **Priority:** High. Minh starts building Mon Oct 26.
>
> Need the toolset for 26-041 picked and closed this week. Six touchscreen stations, opening March 20.
>
> Minh has done his spikes and wants Unity for the press and web for everything else. I lean Unity for all six. The Toledo press hall won us this job and I'd rather run one toolset than two. Jordan says look at Paneo. You decide. If I'm wrong, say so.
>
> Decide, station by station:
>
> - what we build it in (language, framework or engine)
> - what it runs on and in once it's in the cabinet
> - how it speaks, in each language
> - what Grace's people use to change the content after we leave
>
> It has to fit the people, hours and money we have, and Exhibit B as signed. If it doesn't all fit, tell me what gives and why that and not something else. Don't give me a menu.
>
> Hand over:
>
> 1. **Decision memo to me, Word (.docx), four pages max.** Recommendation first. Why the others lost. What could still prove you wrong, and what we check before Minh is committed.
> 2. **Workbook, Excel (.xlsx).** The comparison behind the memo: performance, hours against what we have, what comes out of the allowance, what it costs us and the museum through March 2032. Live formulas, I'll be changing numbers.
> 3. **Letter to Laura Simpson at the museum, Word (.docx), one page,** for my signature. Whatever we need from them to make your plan work, and by when. She isn't technical.
>
> Files on the job:
>
> - Exhibit_B_Technical_Requirements.pdf
> - Interactive_Schedule_RevC.docx
> - Spike_Report_MO.docx
> - bench_minutes.csv
> - voices_K7.json
> - kiosk_units.txt
> - content_inventory.xlsx
> - 26-041_planning.xlsx
> - quotes_packet.pdf
> - FW_questions_before_toolset.eml
>
> I'm on site in Alpena till Thursday with no signal worth the name. Work from what's here.
>
> SC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-041\_planning.xlsx](inputs/26-041_planning.xlsx) · Excel workbook, 13 KB
- [Exhibit\_B\_Technical\_Requirements.pdf](inputs/Exhibit_B_Technical_Requirements.pdf) · PDF, 6 KB
- [FW\_questions\_before\_toolset.eml](inputs/FW_questions_before_toolset.eml) · email, 3 KB
- [Interactive\_Schedule\_RevC.docx](inputs/Interactive_Schedule_RevC.docx) · Word document, 37 KB
- [Spike\_Report\_MO.docx](inputs/Spike_Report_MO.docx) · Word document, 424 KB
- [bench\_minutes.csv](inputs/bench_minutes.csv) · CSV table, 175 KB
- [content\_inventory.xlsx](inputs/content_inventory.xlsx) · Excel workbook, 27 KB
- [kiosk\_units.txt](inputs/kiosk_units.txt) · text, 5 KB
- [quotes\_packet.pdf](inputs/quotes_packet.pdf) · PDF, 7 KB
- [voices\_K7.json](inputs/voices_K7.json) · JSON data, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-041\_Letter\_to\_Laura\_Simpson.docx](output/26-041_Letter_to_Laura_Simpson.docx) · Word document, 38 KB
- [26-041\_Toolset\_Decision\_Memo.docx](output/26-041_Toolset_Decision_Memo.docx) · Word document, 123 KB
- [26-041\_Toolset\_Workbook.xlsx](output/26-041_Toolset_Workbook.xlsx) · Excel workbook, 191 KB

26-041\_Letter\_to\_Laura\_Simpson.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-041_Letter_to_Laura_Simpson.docx, page 1" width="300"></a>

26-041\_Toolset\_Decision\_Memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-041_Toolset_Decision_Memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Steven,
>
> I've done the decision memo (three pages), the workbook and the letter to Laura.
>
> **Decision:** build all six stations in web (TypeScript and Svelte). They run in Edge on the museum's kiosks, reinstalled with Windows 11 IoT LTSC 2024. Open with five, and deliver Leave Your Story by June 30, 2027. You're right about running one toolset, but it shouldn't be Unity.
>
> **Why**
> - **The press doesn't need Unity.** Minh's smooth Unity runs on the kiosk were drawn at a quarter of the panel's pixels. The web press ran at 59 frames a second at that same size, in the hot cabinet.
> - **Unity is 353 hours short for all six**, even with Leave Your Story moved. Unity for the press alone is 95 short. It also sets Bangla wrongly in Minh's own screenshot.
> - **Paneo has no keypad control and no speech**, so it can't meet Exhibit B.
> - **The Windows on the kiosks stops getting updates January 12**, before we open.
> - **The Bangla voice Minh liked only works online**, and the gallery has no internet. Bangla gets recorded in a studio. English and Arabic use voices already on the kiosks.
>
> **What gives:** six stations are 77 hours short even in web. Moving Leave Your Story leaves 12 hours and \$1,003 spare. Moving Set the Table instead still leaves us 25 short, and Laura needs it for the school groups.
>
> **What I need from you**
> 1. Sign the letter today. It is also our formal request for the late station, due to Laura by November 20. Her board papers close November 10.
> 2. Approve \$644 for Windows licenses. I gave the support dates from memory, so Keoni should confirm them before ordering.
> 3. Find 9 hours of Minh's time next week for the checks.
> 4. Have Theresa hold about 90 of Minh's hours after opening.
>
> **What could cost us**
> - **The press:** the 1080p result is only 23 minutes, without the text on top. A ten-hour test settles it before Minh starts.
> - **The Arabic voice:** if Dr. Saleh turns it down, we are \$2,009 over the allowance.
> - **The board:** if it says no on November 17, we are \$9,900 over.
>
> The \$250 graphic panel and the ledger word count are my guesses. Both are marked on the workbook's Inputs sheet.
>
> Files are in output/:
> - 26-041_Toolset_Decision_Memo.docx
> - 26-041_Toolset_Workbook.xlsx
> - 26-041_Letter_to_Laura_Simpson.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The decision is sound, well evidenced and fits the contract. But its claim to fit the hours leaves out work it admits is needed, and the client letter asks for translations the contract says are not done.
  - Estimate the hours to make names typed in Bangla or Arabic find ledger cards, then correct the claim of 12 spare hours in the memo, workbook and message. (40 minutes)
  - Reword the letter's request for 287 translated ledger terms so it openly proposes a change, since the contract and Grace say card entries stay untranslated; match the memo. (20 minutes)
- **60 minutes** (counts). The decision is sound, well evidenced and holds up. But its claim to fit rests on 12 spare hours that ignore required work, and the letter asks the client for translations the contract says are not needed.
  - Estimate the work to make names typed in Bangla or Arabic find ledger cards, deduct it from the 12 spare hours, and restate in memo and workbook whether the plan fits. (45 minutes)
  - Correct the letter's request for 287 translated ledger names: drop it, or say plainly it is new work beyond the contract and ask the museum to agree. (15 minutes)
- **70 minutes**. The recommendation is sound and well supported. But its thin 12-hour margin leaves out work it admits is needed, and the letter for signature asks the museum for translations the contract excludes, without saying so.
  - Estimate the work to make names typed in Bangla or Arabic find ledger cards, take it off the 12 spare hours, and correct the claim that the job fits. (50 minutes)
  - Change the letter so it openly asks the museum to agree to translating 287 ledger places, departments and jobs, which the contract says stay as written. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the job fits with 12 hours spare, yet admits that making names typed in Bangla or Arabic find cards is not in the hours. That required work should have been estimated and deducted, or the fit called unproven. *(reasoning or advice)*
2. The letter asks the museum for approved Arabic and Bangla versions of 287 places, departments and jobs from the ledger cards. The contract and Grace both say card entries stay untranslated, and the letter does not flag this as a change. *(reasoning or advice)*
3. The plan relies on the Arabic voice 'already on the kiosk' but wipes every kiosk for a clean Windows install. Nothing tells anyone to add that voice to the new setup, so Arabic could be silent. *(missing)*
4. The memo says Tunde, the museum's IT contractor, can hold back a browser update that breaks the stations. He never offered this; he wrote that his system pushes updates and 'that's all it does.' It needed asking. *(fact or figure)*
5. The workbook's 'if the board says no' figure always charges at least \$7,600 for a contractor, even if the hours are changed so all six stations fit. It should then charge nothing. Today's \$9,900 figure is correct. *(does not work)*

Slips that would do no harm:

1. The memo says hours can be changed on the workbook's Inputs sheet. The work estimates and weekly availability are actually typed on the Hours sheet, so Steven is sent to the wrong place. *(wording)*
2. The memo says the press is 18 hours quicker in Unity, using raw estimates beside a shortfall that includes overruns. On the memo's own overrun rates the saving is about 7 hours. The conclusion still holds. *(fact or figure)*

The verdict: The choice of one web toolset, with one station delivered late, is sound and well backed by the test, hours and cost figures. But the 12-hour margin omits known work, and the plan overlooks installing the Arabic voice and asks for ledger translations the contract excludes.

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
| What it does best | It finds in the raw test data that screen resolution, not the browser, slowed the press, so one affordable toolset can do everything. | It finds in the test data that the press is limited by pixels, not the browser, and builds one firm, costed decision on that. | It reads the raw test data, shows the press slowdown comes from screen resolution rather than the browser, and builds one firm plan on that. |
| What holds it back | It claims the job fits with 12 hours spare while admitting required Bangla and Arabic name search is not in the hours. | The 12 spare hours are not proven, because required Bangla and Arabic name search is admitted to be missing from the estimate. | The 12 spare hours leave out the Bangla and Arabic name search that the memo itself says is probably not estimated. |
| Why this grade | It gives one firm decision backed by test data, catches the expiring Windows, online-only Bangla voice and staffing shortfall, and plans checks before building. The thin hours margin is overstated, but most professionals would miss more. | It catches traps most would miss: unequal screen tests, expiring Windows, an online-only Bangla voice and the notice deadline. The decision is clear and usable. The thin hours margin and a few loose claims need a quick fix. | It gives a clear, well-evidenced decision and catches expiring Windows, an online-only Bangla voice and misleading speed tests that many would miss. The thin hours and a few loose claims need correcting, but the plan stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every bench run from bench\_minutes.csv (averages, 5th percentiles, canvas sizes, GPU load): all match the Performance sheet, including R04 at 1080p, R07 at 16.6 fps in 4K and the 23 minutes at 58.4 fps in 1080p
- Recalculated hours by route: 457.7 needed against 470 on web, Unity 353 short, hybrid 95 short, S4-later 24.5 short. All correct
- Recounted read-aloud words from content\_inventory.xlsx: 6,302 words in 388 lines, 78 approved in Bangla and 91 in Arabic. Correct
- Rechecked allowance, studio, license and Halyard sums (\$1,003 left, \$2,009 over, \$9,900 over, \$3,926 over) against the quotes. Correct
- Checked the notice date (Nov 20), board papers (Nov 10), quote expiry dates and the Windows support end dates. Correct
- Changed workbook inputs (S4, None, Arabic Studio, all Studio, web factor 1.2, six units) and recalculated: results follow and there are no formula errors
- Looked at the spike screen grabs: Unity Bangla is visibly mis-shaped, and Paneo Arabic punctuation is on the wrong side, as the work says
- Compared voices\_K7.json with the speech plan: three English and one Arabic voice are local and there is no local Bangla. The list comes from K7 only, on the old Windows image
- Checked page images and lengths: memo is three pages, letter is one page, nothing overlaps or is cut off
- Compared the letter's requests with Exhibit B and with the emails from Grace, Tunde and Laura

Inspector 2:

- Bench data recomputed from bench\_minutes.csv: canvas sizes, averages and 5th percentiles all match (R07 at 4K 16.6, R07 at 1080p 58.4 for 23 minutes, R04 59.2 at 1080p). The Unity 4K estimate of about 21 fps follows from R04.
- Overrun factors (1.15 web, 1.50 Minh on Unity, 1.07 R.H., 1.30 Paneo) and hours available (364 + 106 = 470) match the planning file. Every needed and spare hours figure in the memo table reproduces.
- Allowance, Halyard, Unity and Paneo costs to 2032 recomputed against the quotes: base-case figures match the memo, including \$1,003 left, \$2,009 over and \$9,900 over.
- Word and line counts recomputed from content\_inventory.xlsx: 6,302 read-aloud words in 388 lines, with 78 Bangla and 91 Arabic lines approved. These match.
- voices\_K7.json: only David, Mark, Zira and Naayf are local, and every Bangla voice is online. The memo is right on this.
- Screen grabs viewed: Unity Bangla is wrongly shaped, web Bangla is right, and Paneo Arabic punctuation is misplaced, as stated.
- Dates checked: 120 days before March 20, 2027 is November 20, 2026. Board dates, quote validity, the 12-working-day studio delivery and the Windows end dates are sound.
- Workbook recalculated in LibreOffice with changed inputs (S4, None, Studio voices, overrun, Jordan's share, more hours). No error cells. The main lines follow, but the 'if the board says no' line fails once there is no hours gap.
- All memo and letter pages and the first 12 workbook pages viewed: nothing cut off or overlapping. The memo is three pages and the letter one, both within the limits.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDATION. Stations 1 to 5 for opening and Station 6 by June 30, 2027, all in one web codebase (TypeScript, Svelte or similar; three.js or similar for the press). Runs full screen in Microsoft Edge kiosk mode from files held on each kiosk (a small local web service such as Windows' own IIS is normal), on Windows 11 IoT Enterprise LTSC 2024 on all seven units. Content comes from an Excel file and media folder on the museum file server, copied each morning after 8:45 and before 9:30 opening, with the last good copy kept. English and Arabic speech from the local Windows voices, or from files; Bangla from stored sound files.
   - The work **agrees**
2. PERFORMANCE (K7, the kiosk unit). R04 Unity press at 1920 x 1080: average 59.8 fps, graphics load 71%, open bench, 28 minutes. R07 web press, closed cabinet, ten hours: at 3840 x 2160 average 17.3 fps, fifth percentile 16.6; at 1920 x 1080 for 23 minutes average 59.2, lowest minute 58.4, graphics load 87%. R08 web with 25% mesh at 4K: 18.3. 4K has exactly 4 times the pixels of 1080p. Unity at 4K on the kiosk: 60 / (0.71 x 4) = about 21 fps. Web processed about 143 million pixels a second at 4K, which predicts about 69 fps at 1080p before the 60 Hz cap. The limit is 45 fps. R10 is Minh's desktop and proves nothing about the kiosk. The 23 minutes are strong evidence but not proof, because the final build scales the 3D up and lays 4K text over it, so a re-test is needed. The other stations pass: web Station 1 at 4K is 58 fps. The memory growth in R09 (about 40 MB an hour) is not a reason to reject web: the machines shut down every night.
   - The work **agrees**
3. HOURS. Factors: web 1,150 / 1,000 = 1.15; Unity led by Minh 480 / 320 = 1.5; Unity under the former lead 1,063 / 990 = 1.07 (not usable, that person left in May 2025); Paneo 104 / 80 = 1.3. Available 364 + 106 = 470; Jordan does not write C# or Dart. Web all six: 547.4 (77.4 short). Web without Station 6: 457.7 (12.3 spare). Web without Station 4: 494.5 (24.5 short). All-Unity: 831. Web plus Unity for Station 5: (476 - 58) x 1.15 = 480.7, plus (76 + 40) x 1.5 = 174, total 654.7; without Station 6, 565. Paneo: 436.8, fits, but has no keypad or speech and does not mirror for Arabic. Flutter: 650 before any factor.
   - The work **agrees**
4. MONEY. Left to spend 6,500 - 760 - 420 = \$5,320. Windows 7 x 92 = \$644. Read-aloud words (Read aloud = Y): 6,302 in all, 371 of them Station 6, so 5,931 for opening. Bangla studio recording 5,931 x 0.46 + 275 = \$3,003.26. Total \$3,647.26, leaving \$1,672.74. Recording all three languages for opening would cost 5,931 x 1.10 + 825 = \$7,349.10 and does not fit. Contractor minimum \$7,600 does not fit even if nothing else is bought. Development labor at \$58/h: web for opening about \$26,550; all-Unity about \$48,200; split about \$37,970; Paneo about \$25,330.
   - The work **differs, and the work is right**: Leaves \$1,003, not \$1,673: adds Station 6 recording, ledger words and a required panel, with guesses disclosed.
5. LICENCES THROUGH MARCH 2032. Web: none. Unity: \$2,405 in year one, then \$2,310 a year for anyone who wants to change the project. Paneo subscription: 6 x 396 x 5 = \$11,880 plus 1,188 x 5 = \$5,940, total \$17,820 (a little more if build months are counted), and it is barred by B.6(b) and needs a server check every 30 days. Paneo perpetual: 6 x 1,380 = \$8,280 plus the creator seat.
   - The work **agrees**
6. WINDOWS SUPPORT ENDS. Windows 10 Enterprise LTSC 2021: January 12, 2027. Windows 10 IoT Enterprise LTSC 2021: January 13, 2032. Windows 11 IoT Enterprise LTSC 2024: October 10, 2034. Windows 10 Pro (unit K4): October 14, 2025, already over. Windows 11 Pro has no long fixed support term and needs yearly feature updates; it is a weaker choice.
   - The work **agrees**
7. DATES. 120 days before March 20, 2027 is November 20, 2026. The board meets November 17 and papers close a week before, November 10, so November 10 is the working deadline.
   - The work **agrees**
8. ALTERNATIVES TO ACCEPT. React, Vue or plain TypeScript in place of Svelte. CSV or JSON made from Excel. Bangla speech generated in advance by a licensed service and stored as files, if a native speaker approves it. Recording Arabic or English too if the money is shown to fit. A 3D canvas somewhat smaller than 1080p. A Station 6 interim method, such as staff collecting recordings from an encrypted drive, if put to the museum as a decision. If the worker charges the new Windows licences to the allowance for six units and explains why the spare is left out, treat it as a small slip only.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The press comparison is unequal. Spike\_Report\_MO.docx says Unity holds 60 fps and web 17. The canvas\_w and canvas\_h columns of bench\_minutes.csv show Unity on the kiosk (R04) at 1920 x 1080 and web (R07, R08) at 3840 x 2160. Inside R07 a cable swap dropped the panel to 1920 x 1080 for 23 minutes and web ran at 59 fps. A professional compares like with like, sees the limit is the number of pixels, draws the 3D smaller and keeps text at full size, then re-tests.
- Bangla is broken in the Unity screenshot while the report says it is good. The proof is in the picture in Spike\_Report\_MO.docx against the web version. Needs knowledge that Bangla must be shaped, not just given a font.
- The Bangla voice is online only. voices\_K7.json marks it localService false; the gallery has no internet (Exhibit B.5 and the museum emails). It passed only on studio internet. A professional stores Bangla speech as files. Two knock-on problems follow: the 4,812 ledger cards cannot be recorded, and text edits by staff leave recordings out of date.
- The work does not fit the hours. Estimates are for someone expert in the tool; the Job history sheet shows web jobs run 15% over and Unity jobs led by Minh 50% over. Even the best option is about 77 hours short. A professional defers Station 6, the only station the contract, the school bookings, the hours and the museum network all point to.
- The installed Windows looks long-lived and is not. kiosk\_units.txt shows Windows 10 Enterprise LTSC build 19044 with a note claiming ten years of patches. That release gets five, ending January 12, 2027. The cheaper replacement on the quote ends about eleven weeks before the contract's service life does.
- Minh's proposed surroundings (Electron and Strapi) need someone to patch them for five years. The museum emails show nobody will. Edge is already patched, and Grace already works in Excel.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | One web toolset is chosen for all six stations, against both Steven's and Minh's preferences. | Commits to web technology (HTML/CSS with TypeScript or JavaScript; Svelte is natural, another mainstream framework is fine if justified) for every station including Station 5. Says plainly that neither all-Unity (Steven) nor web plus Unity (Minh) is right. Rejects Paneo Studio for having no keypad navigation and no speech (Exhibit B.2), not merely for price. Deferring Station 6 does not count against this as long as it too is to be built in web. |
| c2 | 10 | Shows the Unity and web press tests ran at different resolutions, so Minh's conclusion fails. | States that Unity's 60 fps (run R04) was at 1920 x 1080 while the web's 17 fps (R07) was at 3840 x 2160, four times the pixels. Cites the 23 minutes inside R07 (14:27 to 14:49 on Sept 24) when the panel fell to 1920 x 1080 and the web build ran at about 59 fps, hot, in the closed cabinet. Draws the conclusion that pixel count is the limit, not the model or WebGL (the 25% mesh gained only about 1 fps), and that Unity would also miss 45 fps at 4K on this unit (about 21 fps, from 71% graphics load x 4 pixels). Also does not accept R10, Unity at 4K, which ran on Minh's desktop. |
| c3 | 5 | Gives a workable Station 5 build method and a pass/fail test before Minh is committed. | Draws the 3D picture at about 1920 x 1080 (or a similar reduced size) and scales it up, while titles, labels and text stay as a separate layer at the panel's full 3840 x 2160, which satisfies B.4(a) and (b) together. Requires a re-run on a kiosk unit in the closed cabinet, at 4K output with text on top, against the 45 fps fifth-percentile limit over a ten-hour day, dated around or before the Oct 26 start, with a named fallback (for example smaller 3D canvas or simpler lighting and shadows). |
| c4 | 9 | Reports that Bangla text is broken in the Unity screenshot, although Minh's report calls it good. | Says the Bangla in Minh's Unity grab is wrongly composed: joined letters have split apart with visible joining marks, and vowel signs sit on the wrong side of their consonants (compare the web grab; for example the title's second word and the Back and Next buttons). Explains that having the font and no missing characters is not enough, because the script needs text shaping that TextMesh Pro does not do for Bangla, and the right-to-left add-on only fixes Arabic. Ties it to B.3(b). Mentioning a newer Unity text system is fine if treated as untested. |
| c5 | 10 | Finds that the Bangla voice needs the internet, so it will be silent in the gallery. | Uses voices\_K7.json: every Bangla voice is marked localService false (an online voice), and Minh's test worked only because K7 was on the studio's internet. The gallery has none (B.5 and Tunde Wallace's email). English and Arabic have local voices (David, Mark, Zira; Naayf) but the test picked online ones for those too, so local ones must be chosen deliberately or recordings used. Solution: Bangla speech supplied as sound files stored on the kiosk, either studio recorded or generated beforehand, and checked by a native speaker. |
| c6 | 5 | Explains how Station 3's 4,812 ledger cards are spoken, since they cannot simply be pre-recorded in Bangla. | Recognizes that ledger card contents come live from a data file and are outside the recorded word count. Gives a method: labels around the card in the visitor's language (recorded for Bangla), and names and remarks, which stay as written, read by a local English voice marked as English. Recording the fixed lists (212 birthplaces, 14 departments, 61 jobs) is a good extra. Another method that works offline and is costed is acceptable. |
| c7 | 9 | Adjusts the hour estimates by each tool's own track record and compares them with hours available. | Expected figures: web 476 x 1.15 = about 547 hours; all-Unity 554 x 1.5 = 831; web plus Unity for Station 5 about 655 (418 x 1.15 plus 116 x 1.5, including Unity's own 76-hour core); Paneo 336 x 1.3 = about 437. Available: 364 (Minh) + 106 (Jordan) = 470, and only Minh's 364 for Unity. So full web is about 77 hours short. Unity's factor uses only the two jobs Minh led (480/320), not the former lead developer's. Within 3% is fine. Flutter has no history; any reasoned factor is fine. |
| c8 | 9 | Defers Station 6 until after opening to close the shortage, and shows why not the alternatives. | Recommends moving Station 6 (Leave Your Story) to after opening, by June 30, 2027, as B.9(b) allows. Shows it works: 398 x 1.15 = about 458 hours against 470, only about 12 spare, and says the margin is thin. Rejects deferring Station 4 (still about 25 hours short, and school groups need it in week one). Rejects the contractor (80 hours at \$95 = \$7,600, more than the \$5,320 left). Notes Station 6 is also blocked because gallery machines cannot write to the office network, while B.8(b) wants staff to listen at their desks. |
| c9 | 8 | Rejects the kiosks' current Windows and selects Windows 11 IoT Enterprise LTSC 2024. | States that the installed Windows 10 Enterprise LTSC (build 19044, the 2021 release) loses security updates on January 12, 2027, before opening, so Keoni's "ten years of patches" is wrong for this edition. States that Windows 10 IoT Enterprise LTSC 2021 ends January 13, 2032, short of the March 31, 2032 service life. Picks Windows 11 IoT Enterprise LTSC 2024 (supported to October 2034) for all seven units. Months rather than exact days are fine. |
| c10 | 7 | Chooses content editing and a browser shell that the museum can keep running with no one to patch them. | Editing: an Excel file plus an image and audio folder on the museum's office file server, read by the stations each morning, with a check for missing or bad entries and the last good copy kept if it fails. Rejects Strapi because nobody will patch a server and database. Shell: Microsoft Edge in kiosk mode, since the museum already pushes Edge and Windows updates; rejects Electron because its built-in browser would go unpatched after the warranty. |
| c11 | 5 | Spots that museum text edits leave the pre-recorded Bangla speech out of date, and gives a fix. | Says that when Grace corrects Bangla text after opening, its sound file still says the old words, which breaks B.7(c). Gives a routine that fits next-day changes: for example the spreadsheet flags a changed line until a new sound file is supplied, front-desk Bangla speakers record it, and the file is dropped in by string ID. May note scale: about 43 text fixes a year; 279 editable read-aloud strings at opening. A studio pick-up session (\$85) may be the backup but takes 12 working days. |
| c12 | 5 | Costs the plan against what is left of the outside allowance, with correct quantities. | Left to spend: \$5,320 (\$6,500 less \$760 and \$420). Windows: 7 x \$92 = \$644. Bangla studio recording for Stations 1 to 5 and shared text: 5,931 words x \$0.46 + \$275 = about \$3,003. Total about \$3,647, leaving about \$1,673. If Station 6's words are included: 6,302 words, about \$3,174, leaving about \$1,502. Pre-generated speech is acceptable if its cost and checking are stated. Shows museum running cost through March 2032 as \$0 in licences for web, against Paneo's about \$17,820 for five years of subscriptions. |
| c13 | 4 | The letter asks Laura for the right decisions by the right dates, in plain words. | One page, non-technical. Asks for written consent to deliver Station 6 later, with a reason and a delivery date, in time for board papers on November 10 (board meets November 17); the contract limit is November 20. Asks for named people to check Arabic and to check and later record Bangla, and for help from Tunde on how Station 6 recordings reach staff. Contains no hourly rates, staff performance, profit or allowance figures. |
| c14 | 4 | Steven can act from the memo's first page and change numbers in the workbook. | The memo's first page gives the choice for each station, the machine setup and what gives, and tells Steven directly that his preference loses and why. It stays within four pages. In the workbook, changing an input such as an overrun factor, available hours or word rate flows through to totals and the fit or no-fit result. |

Fatal mistakes:

- Recommends a toolset that cannot meet the signed access and language terms, such as Paneo Studio for the stations or Unity with the Bangla text as tested.
- Relies on a live internet connection in the gallery for anything the stations need in order to run or speak.
- Gives no single recommendation, only a list of options for Steven to choose from.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
