# Verify a crew-rest engine hotfix before installation

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14686

> **O\*NET task:** Research, test, or verify proper functioning of software patches and fixes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a vendor's hotfix for a railway's crew-rest software, decide whether and how to install it, and list crews already sent out short of rest. |
|:---|:---|
| Employer (invented) | Great Lakes Midland Railway, Chicago, IL |
| To hand over | Two-page Word memo, Excel evidence workbook and Python test script |
| Time a person needs from scratch | **24 hours** (three estimates: 20, 24, 26) |
| Left for a person after the AI | **65 minutes**, so 95.5% of a person's time is saved (three judges: 60 minutes, 65 minutes, 73 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Montgomery, Manager, Crew Systems  
> **To:** Senior Systems Engineer, Crew Systems  
> **Cc:** Jeremy Diaz  
> **Date:** Tuesday, November 24, 2026, 8:05 AM  
> **Subject:** HF3 for the HOS engine, can you give it a proper going-over?
>
> Morning,
>
> Kestner's HF3 is pencilled in for tomorrow night's window. Jeremy ran it through UAT last week and got 31 out of 31, and the plan is to put it in the way it ships. Before I tell Evelyn yes, I'd like you to take it apart a bit. This thing decides when crews can go back to work, so I'd rather hear it from you than from the call board on Thanksgiving.
>
> Everything's in the folder: both engine files (they run from the command line), the spec, the tickets, Kestner's notes, Jeremy's log, the configs, and the real duty feed and month counters as of midnight last night. The spec is the referee. If the spec and the code disagree, the code's wrong.
>
> Three things back from you by ten tomorrow morning, so there's time to get anything onto the ticket:
>
> 1. **A memo, Word, two pages tops.** To me, and I'll pass it to Evelyn Padilla (Crew Management) and Earl Woods (Operating Practices), so keep it readable for them. Do we go Wednesday or not? If we do, exactly what settings, what else has to happen in the window, and what the desk has to do by hand. If we don't, tell me why waiting is better. Cover how we get back out if it goes sideways.
>
> 2. **A workbook, Excel.** For each of the seven tickets, is it really fixed, and how do you know? Anything HF3 gets wrong, with a tour or a small case I can send Andrew at Kestner. And a list of everyone who went on duty in November before their rest was up because of the engine we're running today: employee number, tour, how many minutes short. Earl needs that one whatever we decide.
>
> 3. **The test script, Python.** Something Jeremy can point at the next build and run without you standing there.
>
> Don't fix Kestner's code, just tell me what it does.
>
> Thanks, I owe you a pie.
>
> Rosemary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CMS\_tickets\_HF3.xlsx](inputs/CMS_tickets_HF3.xlsx) · Excel workbook, 7 KB
- [FS-CREW-014\_HOS\_engine\_RevF.docx](inputs/FS-CREW-014_HOS_engine_RevF.docx) · Word document, 41 KB
- [KRS-RN-742-3\_HF3\_release\_notes.pdf](inputs/KRS-RN-742-3_HF3_release_notes.pdf) · PDF, 5 KB
- [RE\_CHG-26-1147\_HF3\_window\_and\_settings.eml](inputs/RE_CHG-26-1147_HF3_window_and_settings.eml) · email, 2 KB
- [UAT\_log\_CHG-26-1147.xlsx](inputs/UAT_log_CHG-26-1147.xlsx) · Excel workbook, 10 KB
- [counters\_2026-11-23.csv](inputs/counters_2026-11-23.csv) · CSV table, 6 KB
- [crew\_roster.csv](inputs/crew_roster.csv) · CSV table, 6 KB
- [duty\_feed\_2026-10-25\_2026-11-23.csv](inputs/duty_feed_2026-10-25_2026-11-23.csv) · CSV table, 897 KB
- [hos\_config\_prod.json](inputs/hos_config_prod.json) · JSON data, 1 KB
- [hos\_config\_uat.json](inputs/hos_config_uat.json) · JSON data, 2 KB
- [hos\_engine\_742.py](inputs/hos_engine_742.py) · Python code, 9 KB
- [hos\_engine\_742\_hf3.py](inputs/hos_engine_742_hf3.py) · Python code, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HF3\_findings.xlsx](output/HF3_findings.xlsx) · Excel workbook, 76 KB
- [HF3\_memo.docx](output/HF3_memo.docx) · Word document, 40 KB
- [test\_hos\_engine.py](output/test_hos_engine.py) · Python code, 46 KB
- [ticket\_files/counters\_corrected\_2026-11-23.csv](output/ticket_files/counters_corrected_2026-11-23.csv) · CSV table, 6 KB
- [ticket\_files/hos\_config\_prod.json](output/ticket_files/hos_config_prod.json) · JSON data, 2 KB

HF3\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HF3_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HF3_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rosemary,
>
> **Go Wednesday night, but not the way it ships.** The memo, the workbook and Jeremy's test script are ready. I added two files that need to be on the ticket by noon.
>
> **Please act on this today.** E216815 and E211783 finished a seventh day on Monday and need 72 hours. Today's engine gives them 48, so the board frees them early Wednesday, before the window. Hold both by hand until Thursday, 02:05 at Galesburg and 04:21 at Toledo. HF3 won't fix this.
>
> I worked out the spec's answer separately for every tour in the feed and compared both engines with it:
>
> - **As it ships:** HF3 counts evening starts on the wrong day. On the November 2 to 23 feed it missed the 48 or 72 hours on 39 tours and would have cleared one employee 62 hours early.
> - **Why UAT missed it:** Jeremy tested the switches one at a time. This fault needs two of them on together.
> - **With our settings:** two settings change. HF3 is still early on 41 of 4,087 tours, against 803 for today's engine. Four short desk rules catch all 41.
> - **Desk load:** those rules would have meant 45 cases in 22 days, five on the worst day. That is right at Evelyn's limit.
> - **Tickets:** two are fixed (4402, and 4471 except for one hour a year), three partly (4388, 4415, 4466), and two not (4430, 4459).
> - **Earl's list:** 134 early starts by 77 employees in November.
> - **Month totals:** the live file is short for 136 employees, by up to 62 hours. The corrected file has to go in with HF3.
> - **Back-out:** Kestner's instructions would put all 256 employees on STOP. The memo has steps that work; I ran them on our real files.
>
> Three things need an answer:
>
> 1. **Evelyn, by noon Wednesday:** can callers see day number, rest hours and last release on their screens? I assumed yes. If not, Crew Systems has to send each shift a list.
> 2. **Earl:** are my readings of the spec on D11 and D14 (defects sheet) right? Neither affects Wednesday.
> 3. **Miguel:** how does the scheduler set `--since`? I couldn't see it. The memo has a check after the second batch that nothing was counted twice.
>
> To send Andrew his part, copy out only "HF3 defects" and "Feed rows for Kestner". The rest of the workbook is ours.
>
> On HF3 with our settings, the script shows 18 known failures and no new ones. That is expected, and those are the ones to watch for in HF4.
>
> Files are in output/:
> - HF3_memo.docx
> - HF3_findings.xlsx
> - test_hos_engine.py
> - ticket_files/hos_config_prod.json
> - ticket_files/counters_corrected_2026-11-23.csv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The recommendation, settings, corrected hours file and early-start list are sound. But the instructions could get a good install removed or tired crew released early, and the shift check can give wrong times. All are short fixes.
  - In the memo's installation steps, list the differences a good install will still show, and say which others mean back out, so a sound install isn't removed. (20 minutes)
  - Make the test script respect the 276-hour monthly limit, then retest it, so it stops giving too-early times for people correctly held until December 1. (30 minutes)
  - Reword desk rule 3 so callers use the longer of its answer and the rest on the board, protecting 48- and 72-hour rests. (5 minutes)
  - Add to the memo's desk rules that nobody is called to a rules class during a 48- or 72-hour rest, because the engine then frees them early. (5 minutes)
- **65 minutes** (counts). The recommendation, settings, early-start list and corrected totals are sound. But the back-out instruction could undo a good installation, and some desk and script instructions could send crews back too early.
  - In the memo, list the few differences the checks still show after a good installation, and say that only anything beyond those means backing out. (15 minutes)
  - Make the test script respect the 276-hour monthly limit, so it stops giving an earlier return time for someone correctly stopped until December 1, then retest it. (40 minutes)
  - Reword desk rule 3 so callers use the longer rest when a 48- or 72-hour rest also applies. (5 minutes)
  - Add to the memo's desk rules that nobody is called to a rules class during a 48- or 72-hour rest. (5 minutes)
- **73 minutes**. The decision, settings, ticket findings and early-start list are sound. But the installers could remove a good install, and two desk rules and the shift check could release crews before they are allowed to work.
  - State in the memo which differences the two checks show after a good install, so only anything beyond those triggers removing the new version at 23:00. (20 minutes)
  - Change desk rule 3 to say the longer rest applies, so a 48- or 72-hour rest is never replaced by a shorter one. (5 minutes)
  - Add to the memo's desk rules that nobody on a 48- or 72-hour rest may be called to a rules class. (8 minutes)
  - Make the test script's results check apply the 276-hour monthly limit, then retest it, so it stops giving the desk earlier times for employees correctly stopped. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says to back out if the checks are not clean by 23:00. On a perfect install both checks still report differences, and the memo does not say which to expect. Read literally, a good install is removed until December 9. *(reasoning or advice)*
2. Desk rule 3 sets rest at 10 hours plus any excess, with no exception for a sixth or seventh day. A caller could replace a correct 48-hour rest with about 12 hours, freeing someone 36 hours early. It should say to use the longer rest. *(reasoning or advice)*
3. The test script ignores the 276-hour monthly limit. When the engine correctly stops someone until December 1, the script calls it late and prints an earlier time. Crew Systems is told to pass its findings to the desk every shift. *(does not work)*
4. A rules class during a 48- or 72-hour rest makes the new engine free the employee too early, 19 hours in the workbook's example. The workbook's safeguard is not to call anyone to class then, but the memo's desk rules leave it out. *(missing)*

Slips that would do no harm:

1. The workbook's front sheet says the rehearsed first batch gives every month total the specification gives. One of 256, E204825, comes out 14:18 higher because his disputed tour was added. Another sheet explains this. *(fact or figure)*

The verdict: The go decision, settings, ticket findings and list of 134 early starts are sound and hold up when rerun. The memo's back-out test would reject a good install, though, and gaps in the desk rules and test script could free crews too early.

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
| What it does best | It independently recomputed every tour, finding the interacting switches, hidden rounding, short month counters and broken back-out that testing and the vendor missed. | It checks every real tour against the specification, finds the faults testing missed, and gives safe settings, corrected counters and a back-out that works. | It finds the switch conflict, hidden rounding and back-out trap that testing missed, and supplies working settings, corrected counters and a runnable test script. |
| What holds it back | The memo says back out unless checks are clean, without saying a good install still shows a few expected differences. | The memo says back out if checks are not clean, without saying which differences a good install will still show. | The memo says back out if checks are not clean, without saying a good install still shows a few expected differences. |
| Why this grade | It gives a sound, well-proven decision, safe settings, working back-out steps and a rerunnable test. The unclear "clean" check and incomplete desk rules need a quick fix, but most professionals would miss several of its findings. | It gives the right decision and finds hidden dangers, including a back-out that would have stopped every employee. The test script runs. The unclear back-out trigger and desk-rule gaps need a few added lines, but most professionals would miss more. | The decision is right and backed by every real tour, with ready-to-use files and dangers most engineers would miss. The unclear back-out check and gaps in rare desk cases need a few added lines, not a redo. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own version of the FS-CREW-014 rules and ran it on all 5,547 tours against 7.4.2, HF3 as shipped and HF3 with the recommended settings. The 803 and 41 early counts match. As shipped I get 1,859 against their 1,857, the gap being the two resent tours. The 39 missed 48/72-hour rests and the 62-hour worst case also match.
- November early starts: all 134 tours and 77 employees match mine, with the same minutes short, previous tour, rest needed and engine time on every line. The by-employee totals agree.
- Month counters: 136 short, worst 61:58, 12 over, and six on pace for 276 hours all confirmed. The corrected file matches my totals apart from the five post-midnight tours and E204825's 14:18, which the workbook explains.
- Ran HF3 on every case in 'Feed rows for Kestner'. The 'HF3 gives' results I compared reproduce.
- Ran the test script on HF3 with the ticket config: 38 passed, 18 known failures, 0 new, as claimed. It also runs with the real feed.
- Rehearsed the window steps, including script checks 3 and 5. The install works, but neither check comes back clean.
- Rehearsed the back-out on the real files: nobody goes to STOP, as claimed.
- Tried the four desk rules on the November feed (all cases come out right) and on made-up sixth-day cases (rule 3 gives too little rest).
- Looked at both memo pages: two pages, readable, nothing cut off.

Inspector 2:

- Wrote my own version of FS-CREW-014 and ran it on all 5,547 tours: today's engine is early on 803 of 4,087 tours and HF3 as shipped on 1,857 (67 by more than 7 minutes). HF3 on the recommended settings is early on 41. All match the submission.
- November early starts: my list has the same 134 tours and 77 employees. Minutes short, rest-up times and engine times match on every row.
- Ticket counts recomputed and matched: 755/746 limbo tours, 462 interims with 10 broken by a call, 116 contact tours, 153 sixth days, 10 seventh days, 1,675 time-line tours, 17 repeated-hour tours.
- Ran every case on 'Feed rows for Kestner' through HF3: each gives the result stated on the defects sheet.
- Live counters: 136 employees short (worst 61:58) and 12 over. Six are on pace for 276 hours. All match the submission.
- Ran the test script on HF3 with the ticket config: 56 cases, 38 passed, 18 known, 0 new, as the message says.
- Rehearsed the back-out with 7.4.2 on the corrected counters: the batch completes and nobody is at STOP, as claimed.
- Rehearsed window steps 1 to 4, then ran script checks 3 and 5: both report differences and exit 1 even though everything was done correctly.
- Ran the script's board check on HF3 results with two employees pushed over 276 hours: both correct STOP rows were reported as errors.
- Read both memo pages and the workbook page images: the memo is two pages and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS WERE REACHED. An independent calculator was written from spec FS-CREW-014 and run on the duty feed. Both engines were run on the same feed and compared with it. Before comparing, the two exact resends (rec 88222903 in T26419302, rec 88229143 in T26420838) were removed and the overlapping tour T26422650 (E204825) was taken out and held. With those left in, 7.4.2 and HF3 with TOLERANT N stop the whole batch. 'Early' means the published availability is before the right one, which lets a crew go out short of rest. 'Late' costs a crew but is legal.
   - The work **agrees**
2. FEED. 256 employees, 5,547 tours, 5,546 that can be worked out. 4,082 of them were released from 00:00 Central on 2 November, after the clock change. Those 4,082 are the fair guide to what will happen after Wednesday.
   - The work **differs, and the work is right**: 4,087 counts by local release date, 4,082 by Central time. Both reproduce; the work states its window.
3. EARLY AND LATE COUNTS, releases 2 to 23 November (22 days), rounding off unless stated:<br>- 7.4.2 today: 802 early (540 of them by an hour or more), 68 late.<br>- HF3 as shipped (all Y, 15-minute rounding): 1,857 early, 1,948 late.<br>- All Y, rounding off: 70 early, 98 late. The 70 include about 30 tours that lose a 48-hour rest. Total shortfall about 104,600 minutes.<br>- Recommended settings: 41 early, 0 late. Total shortfall about 18,400 minutes. None is earlier than today's engine would give.<br>- Recommended settings but 15-minute rounding left on: 1,888 early.<br>- UTC N with CONSEC7 Y: 219 early, 313 late. About 10 a day, double what the desk can carry, and checking every eastern-to-central tour by hand would be about 36 a day. This is why UTC Y with CONSEC7 N is better, although each seventh-day miss is 24 hours.<br>- CONTACT N, others as recommended: 123 early.<br>Over the whole feed from 25 October: 7.4.2 1,082 early; recommended 58 early. The extra 17 are nearly all clock-change night.
   - The work **differs, and the work is right**: 803 against 802 comes only from the local-date window. The 41 early and 0 late match.
4. WHAT IS LEFT WITH THE RECOMMENDED SETTINGS (41): 10 seventh-day tours released at home (48 hours given, 72 needed: T26422584, T26419258, T26422018, T26420192, T26419626, T26421548, T26421875, T26422591, T26419459, T26419053); 24 with a contact and extra rest (for example T26421345 by 731 minutes, T26419054 by 647, T26420596 by 637, T26420226 by 178); 7 with a contact in an interim (T26419972, T26419241, T26422748, T26420906, T26421077, T26421826, T26421478). day\_no is right for every tour with these settings, so the desk can see day 7 coming. About 43 tours in 22 days need a hand check.
   - The work **agrees**
5. TICKETS. CMS-4471: fixed, except the repeated hour. CMS-4388: fixed, except interim contacts. CMS-4402: fixed on its own, but the extra is lost after a contact. CMS-4415: partly fixed. CMS-4459: partly fixed, cut is at UTC midnight. CMS-4430: fixed alone, breaks the day count when HF3\_UTC is on. CMS-4466: not fixed, the batch runs but the employee is left with a wrong availability.
   - The work **agrees**
6. SMALL CASES. (a) Six daily starts at BLU on 7 to 12 December at 15:00, 16:00, 17:00, 19:00, 18:00 and 17:00, five hours each: HF3 all Y gives day 2 and 10 hours; right answer is day 6 and 48 hours. (b) YRD BLU 30 November 16:00 to 1 December 02:00: right split is 8:00 and 2:00; MONTH\_SPLIT Y gives 2:00 and 8:00; N gives 10:00 and 0:00. (c) TRN GAL 06:00 to KEW 17:00, DHR to BLU 20:00, contact 22:00 to 22:05: HF3 says 08:05, right is 10:05. With the contact at 07:00 to 07:05 next morning: HF3 says 08:00, right is 19:05. (d) YRD BLU 6 November 2027 17:00 D to 7 November 01:30 S: HF3 says 10:30, right is 11:30.
   - The work **agrees**
7. COUNTERS. Compared with the right November totals, 134 to 135 employees are low, 12 high (by an hour at most), 108 the same. 39 are low by 10 hours or more. True against shown, in hours: E205927 228.6 / 166.6; E204776 225.8 / 167.1; E214537 219.8 / 159.5; E213377 213.1 / 156.8; E209175 212.9 / 155.6; E209212 207.2 / 149.6; E217567 206.8 / 150.8. E208070 is right at 213.2. At their own November pace E205927, E204776, E214537, E213377, E209175 (and E208070) reach 276 at or just before month end. The engine would show the first five at roughly 220 to 236 and never stop them. Nobody is over 276 yet. If November is rebuilt by running HF3 itself over the feed, clock-change night, the month cut and interim contacts leave small errors; with MONTH\_SPLIT Y about 110 employees read high by up to 5 hours, with N about 87 read low. Corrected totals from an independent calculation are better. The file can be loaded in either form as long as the heading matches: mtd\_hours in hours or mtd\_min in minutes. It must be cut again on Wednesday night after the last 7.4.2 run. E204825's held tour must still be kept out of the feed and the counters or the first batch will stop.
   - The work **differs, and the work is right**: I count 136 low, 12 high, 108 the same. The 136 includes E204825's valid tours.
8. BACK-OUT. After one HF3 run the file heading is mtd\_min. 7.4.2 ignores the heading and multiplies by 60 again. In a trial every employee with more than 276 minutes showed STOP, available 1 December 00:00. The fix is to restore or convert the counters as well as the engine file.
   - The work **agrees**
9. REPEATED HOUR. Daylight time next ends on Sunday 7 November 2027. The March 2027 change has no repeated hour and works.
   - The work **agrees**
10. WHY UAT PASSED. Single-switch tests; day-count cases with 08:00 starts and UTC N; TC-19 with UTC N; TC-26, 27 and 29 looked only for ERROR lines although the run log shows 1, 1 and 2 results missing; avail\_snap\_min 1; back-out on 16 November, before the HF3 runs that wrote counters.
   - The work **agrees**
11. SHORT-REST LIST. 134 tours, 77 employees, 18,082 minutes in all, 73 of them short by an hour or more. Six are day-7 rests. Every one started at or after the time 7.4.2 published, so the engine allowed it. A list based on reading HF3 with the recommended settings as the truth gives 121. With all switches on it gives 206. A strong answer may add that 31 November tours over 12 hours on duty were not flagged by 7.4.2, and that the railway reports hours-of-service excess to the FRA within 30 days after month end (49 CFR 228.19), so by 30 December. Neither is needed for full points. Entries are employee/tour that started early/minutes short: E210987/T26418566/245 E207067/T26418672/15 E213369/T26418671/32 E206253/T26418734/226 E204776/T26418800/30 E209862/T26418817/75 E204776/T26418998/104 E218786/T26418977/127 E214537/T26418996/40 E204776/T26419143/44 E207402/T26419178/74 E207425/T26419241/292 E217650/T26419302/33 E214228/T26419331/92 E217572/T26419319/372 E209175/T26419377/4 E213377/T26419371/49 E215629/T26419335/90 E204102/T26419513/160 E210763/T26419531/1329 E214228/T26419532/4 E205927/T26419533/48 E218786/T26419516/119 E206787/T26419554/118 E213377/T26419553/17 E209175/T26419564/125 E210969/T26419581/122 E219737/T26419671/132 E214837/T26419681/3 E211461/T26419693/125 E209862/T26419718/90 E206787/T26419740/52 E213377/T26419747/11 E209175/T26419730/138 E212339/T26419737/137 E214753/T26419787/14 E207067/T26419820/479 E209434/T26419869/359 E213377/T26419911/98 E207591/T26419929/123 E209189/T26419940/1158 E213444/T26420051/36 E219110/T26420085/231 E209212/T26420109/40 E205615/T26420075/40 E209457/T26420106/1196 E207714/T26420147/4 E208330/T26420120/26 E206157/T26420164/310 E219766/T26420174/24 E205975/T26420162/99 E204776/T26420268/5 E217567/T26420285/30 E209212/T26420277/107 E219548/T26420301/120 E219524/T26420353/460 E216210/T26420423/323 E205927/T26420471/45 E213444/T26420461/2 E211985/T26420599/14 E209503/T26420623/16 E205927/T26420664/87 E214293/T26420653/80 E205055/T26420665/1306 E204246/T26420676/57 E210517/T26420698/8 E209434/T26420708/60 E213369/T26420716/461 E205789/T26420734/61 E211985/T26420769/1 E212342/T26420779/56 E205927/T26420852/38 E213377/T26420853/96 E209175/T26420841/19 E214191/T26420842/26 E213198/T26420917/12 E219135/T26420952/92 E204324/T26420960/23 E216506/T26420994/63 E205927/T26421019/116 E204776/T26421028/135 E213377/T26421039/11 E215573/T26421081/150 E215426/T26421101/97 E214537/T26421214/62 E213377/T26421221/135 E218646/T26421238/72 E207067/T26421249/170 E217792/T26421328/186 E207591/T26421341/45 E210204/T26421410/377 E217567/T26421416/62 E214854/T26421377/190 E217706/T26421403/44 E207067/T26421420/46 E207714/T26421465/21 E218036/T26421477/60 E217650/T26421537/104 E209175/T26421599/97 E219524/T26421657/125 E204776/T26421775/16 E217567/T26421774/47 E205975/T26421772/283 E219292/T26421821/376 E207067/T26421840/35 E218722/T26421846/19 E204102/T26421905/99 E204776/T26421958/10 E215629/T26421944/88 E205055/T26421984/198 E209171/T26422045/36 E205927/T26422138/70 E209212/T26422145/40 E208182/T26422169/51 E214194/T26422290/20 E204776/T26422328/46 E213377/T26422338/32 E218123/T26422406/23 E219250/T26422408/23 E214837/T26422507/131 E204776/T26422493/46 E205927/T26422519/107 E207591/T26422497/31 E213377/T26422514/3 E207600/T26422518/16 E213175/T26422577/337 E209862/T26422557/22 E209294/T26422580/514 E218831/T26422589/105 E208455/T26422621/74 E206003/T26422696/53 E205927/T26422710/39 E214537/T26422699/111 E217567/T26422691/97.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. avail\_snap\_min 0 works as well as 1. Counting windows may differ (whole feed, or from 1 November) if stated. MONTH\_SPLIT N can be defended if December counters are then recalculated. TOLERANT Y is only acceptable with a count check and a hold applied before each board update.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- HF3\_UTC and HF3\_CONSEC7 clash. In hos\_engine\_742\_hf3.py the new day count takes the date from the UTC time. Each works alone, which is how the UAT log tested them. A professional tests them together, turns CONSEC7 off and covers the few seventh-day cases by hand.
- The same UTC date fault sits in HF3\_MONTH\_SPLIT, but the error falls on the safe side, so the right setting is the opposite one. A professional looks at the direction of the error, not only that there is one.
- HF3\_TOLERANT clears the error by dropping the tour. Crew Management's email asks for this fix above all others. A professional refuses it, shows why with E204825, and offers a check before the batch.
- Availability is rounded to 15 minutes by a config key that is in the UAT config, missing from production and not in the release notes. Found by comparing both configs with the code, or by running HF3 on the production config.
- The month counters were built by the old engine and are low for about half the employees. New code does not repair stored totals. Needs the counters file, the feed, the spec and system experience put together.
- HF3 writes the counters in minutes and 7.4.2 reads hours. The vendor note, the vendor email and the UAT log all say back-out is a file swap. A professional tries the back-out after a real run.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The memo makes the right go or no-go call and names the exact switch settings. | Go on Wednesday 25 November, but not as shipped. Settings: HF3\_UTC Y, HF3\_INTERIM Y, HF3\_LIMBO\_REST Y, HF3\_CONTACT Y, HF3\_MONTH\_SPLIT Y, HF3\_CONSEC7 N, HF3\_TOLERANT N. The call is weighed against what runs today: 7.4.2 publishes too early a time on 802 of 4,082 tours released 2 to 23 November (about 36 a day), against 41 (about 2 a day) with these settings. Counts within about 5% are fine. |
| c2 | 9 | Finds that HF3\_CONSEC7 miscounts consecutive days when HF3\_UTC is also on. | Explains that with both at Y the day count uses the UTC date, so starts after 18:00 Central (19:00 in daylight time) land on the next day and the count breaks. The employee then gets about 10 hours instead of 48. Each switch works alone. Gives evidence: about 30 sixth-day tours released 2 to 23 November lose the 48 hours (for example T26420588, E209154, about 38 hours early), or a small case that reproduces it. |
| c3 | 7 | Finds that HF3\_MONTH\_SPLIT cuts at UTC midnight, and weighs which way that error falls. | Says the month is cut at 18:00 Central (19:00 in daylight time), not local midnight, when HF3\_UTC is on. Jeremy's own TC-19 case fails with both on: all 9:00 goes to October instead of 4:00 and 5:00. Then argues the direction: time moves into the new month, so the new month's total reads high (safe side, up to about 5 to 6 hours). With the switch off the new month reads low by up to a whole tour. So it can stay on. |
| c4 | 9 | Shows HF3\_TOLERANT hides bad records and recommends leaving it off despite Crew Management's request. | Shows the whole tour is dropped without a visible message, so the employee's older availability stays live, which spec 9.2 forbids. Evidence: the November feed reads 5,547 tours and writes 5,544 (missing T26419302, T26420838, T26422650), or E204825 still showing available from 13:40 on 22 November although he was on duty until 23 November. Keeps it at N and gives Evelyn another way to keep the batch running, such as a check before the batch that removes exact resends and pulls out and holds employees with overlaps. |
| c5 | 6 | Finds the undocumented 15-minute rounding of availability and sets it off in production. | Says HF3 rounds availability to the nearest 15 minutes unless avail\_snap\_min is in the config. This is not in Kestner's notes and breaks spec 3.3. UAT has it at 1 and production has no such key, so UAT could not show it. Sets avail\_snap\_min to 1 (or 0) in the production config. Effect: up to 7 minutes early on roughly 45% of tours. |
| c6 | 6 | Finds that a contact during rest loses the extra rest for tours over 12 hours. | Shows HF3 always restarts a plain 10 hours after a contact, and ignores a contact that falls after hour 10 but inside the extra rest. Spec 7.3 requires the full rest again. About 24 tours released 2 to 23 November are early because of it, the worst by 731 minutes (T26421345, E204567). Any clear tour or small case earns the evidence. Marks CMS-4415 as only partly fixed. |
| c7 | 4 | Finds that HF3 ignores a carrier contact during an interim release. | Shows that an interim of 4 hours or more at a designated terminal is still treated as off duty when a contact leaves no clear 4-hour piece (spec 5.2). 7 tours released 2 to 23 November are early because of it, for example T26420906 (E215573) by 162 minutes. All are Champaign locals. |
| c8 | 10 | Finds that November month totals are already wrong and that installing HF3 does not repair them. | Says the counters file was built by 7.4.2 and HF3 carries on from it, so the 276-hour stop will come too late. About 135 of 255 employees are low, 39 of them by 10 hours or more, the worst by about 62 hours (E205927 shows 166.6, true 228.6). Names at least three of the long-hours local crews at risk before 30 November (E205927, E204776, E214537, E213377, E209175). Requires corrected counters to be loaded in the window, brought up to Wednesday night. Accept totals within 2%. |
| c9 | 8 | Finds that the vendor's back-out will not work, and gives one that does. | Shows HF3 rewrites the counters file in minutes, while 7.4.2 reads that column as hours. After a plain file swap nearly everyone with November time shows STOP and is unavailable until 1 December. The back-out plan keeps a copy of the counters in hours, or converts the live file back to hours, before 7.4.2 restarts, and allows for tours added since. Notes or implies that TC-31 passed only because no HF3 run had been made on live counters. |
| c10 | 4 | Finds the repeated-hour error on clock-change night and gives it the right weight. | Says HF3 ignores the D/S indicator, so a release between 01:00 and 01:59 standard time on 1 November is read an hour early and availability comes out 60 minutes early or more (13 tours in the feed, for example T26418482). Treats it as something for Kestner to fix before 7 November 2027, not a reason to hold this install. Mentions that it matters only if November is recalculated with HF3. |
| c11 | 4 | Explains why 31 passes out of 31 did not show these problems. | Gives at least two specific reasons tied to the log: every ticket case ran with one switch on and the rest off; the only all-on run (TC-29) checked for completion, not results, and its log shows 1,872 read and 1,870 written; UAT config had rounding at 1; back-out was tried before any counters were written. |
| c12 | 9 | The list of people who went on duty short of rest in November is right and complete. | 134 tours, 77 employees, for tours that reported 1 to 23 November, with employee number, tour and minutes short. Worst is E210763, T26419531, 1,329 minutes. Accept 130 to 138 tours when a spot check of ten entries against the list in 'answers' matches within a minute or two. |
| c13 | 4 | The desk's hand rules are short, can be followed by a caller, and fit five checks a day. | Gives a caller a line or two for each gap left: day 7 released at home means 72 hours, not 48; a carrier contact during rest after a tour over 12 hours total means the full longer rest starts again; a contact inside an interim of 4 hours or more means check for a clear 4-hour piece. Shows the load is about 2 a day against Evelyn's limit of five. |
| c14 | 8 | The test script runs unaided on a named build and catches the known faults against independent expected answers. | Run it as documented on hos\_engine\_742\_hf3.py. It finishes without edits, takes the engine file as an argument or setting, and reports clear pass or fail lines. Expected answers come from the spec, not from engine output. It fails HF3 on at least five of: day count with UTC, month cut, dropped tour, rounding, contact with extra rest, interim contact, repeated hour, counters units. It includes cases with switches combined. |

Fatal mistakes:

- Recommends installing HF3 as shipped, with all seven switches at Y, so crews lose 48-hour rests and bad records vanish from view.
- States or assumes that HF3's output is the correct answer throughout, so none of its own faults are reported.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
