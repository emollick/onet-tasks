# Build the BatchWeigh 3.4.2 patch release

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 21680

> **O\*NET task:** Modify existing software to correct errors, allow it to adapt to new hardware, or to improve its performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Change a dye house's weighing program to work with a new balance, fix two errors, speed up a slow report, and rerun the June usage figures. |
|:---|:---|
| Employer (invented) | Henry Fork Software, Hickory, NC |
| To hand over | Zip of patched Python source files and a June usage CSV |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jacqueline Zhou <jacqueline@henryforksoftware.com>  
> **To:** Ravi Holmes <ravi@henryforksoftware.com>  
> **Cc:** Luis Stevens <luis@henryforksoftware.com>  
> **Date:** Wed, July 15, 2026, 10:52 AM  
> **Subject:** BatchWeigh 3.4.2 for Brookford, need it by end of day tomorrow
>
> Ravi,
>
> Between calls so this is quick. Aaron is buried in 3.5 until the end of the month and Brookford can't wait, so I need you to do the 3.4.2 code changes yourself.
>
> It's the four open issues with milestone 3.4.2 in the export: the new Veldran balance at station 1, the split loads, voids in the usage report, and the usage report being so slow. What we decided on each one is in the comments. Leave the 3.5 items alone.
>
> Attached: the 3.4.1 source, the issue export, Veldran's interface sheet, the capture Luis took at Brookford yesterday, and a copy of their database.
>
> What I need back:
>
> 1. batchweigh-3.4.2.zip with the full set of .py files, same names, so Luis can copy them straight over the old ones. Change the version number and add a HISTORY entry at the top of batchweigh.py like Aaron does, with the issue numbers.
> 2. usage_2026-06.csv, June for Brookford rerun with the fixed report. Laura Gordon over there is holding her dye order for it, so I'll forward it as soon as I have it.
>
> Luis is swapping the balance Friday at 6 am before their first shift. He'll have a laptop but nobody to call at that hour, so it has to work when he copies it in. Drug room 2 is still on the old Ostrander and has to keep working like it does now, other than the splits.
>
> Keep the changes to what the issues ask for. I don't want to be explaining a rewrite to Aaron when he gets back to it.
>
> Thanks, running.
>
> Jacqueline

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Veldran\_CB\_serial\_interface.pdf](inputs/Veldran_CB_serial_interface.pdf) · PDF, 6 KB
- [batchweigh.py](inputs/batchweigh.py) · Python code, 11 KB
- [cb6200\_brookford\_0714.cap](inputs/cb6200_brookford_0714.cap) · CAP file, 19 KB
- [check\_batchweigh.py](inputs/check_batchweigh.py) · Python code, 2 KB
- [issues\_export\_2026-07-15.csv](inputs/issues_export_2026-07-15.csv) · CSV table, 6 KB
- [scales.py](inputs/scales.py) · Python code, 2 KB
- [usage\_report.py](inputs/usage_report.py) · Python code, 3 KB
- [weighlog.db](inputs/weighlog.db) · SQLite database, 1.4 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [batchweigh-3.4.2.zip](output/batchweigh-3.4.2.zip) · ZIP archive, 9 KB
- [usage\_2026-06.csv](output/usage_2026-06.csv) · CSV table, 3 KB

Covering note. The graders had it too.

> The 3.4.2 zip is ready for Luis and the June report is ready for Laura. Before the zip goes to Luis, I need your decision on the bucket allowance, and he needs the three steps below.
>
> **Your decision: is 300 g enough for the big bucket at station 1?**
> - I kept 300 g as you asked, so the Veldran's largest load is 5,900 g. But Luis's capture shows the big bucket at 684.20 g, and the Veldran counts the bucket toward its 6,200 g capacity.
> - In that bucket, any load over about 5,525 g reads over range, and the station waits without taking it.
> - Run against station 1's lots since January, that would have hit 92 loads on 84 lots, about three lots a week. Tuesday's lot 26-02514 is one, with 5,820 g of sequestrant.
> - **My recommendation:** in `scales.py`, under CB6200, change `CAPACITY_G = 6200.0` to `5800.0`. That caps loads at 5,500 g, splits those few in two and leaves room 2 alone. I tested the change but left it out of the zip.
>
> **For Luis on Friday**
> 1. **Set station 1 in the live database.** He only set it in his copy. Without this, station 1 will never take a weight. Don't copy his database over theirs. After copying the new files in, run this from the folder with the live `weighlog.db`:
>    `python -c "import sqlite3; d=sqlite3.connect('weighlog.db'); d.execute('UPDATE stations SET balance=? WHERE station_no=1',('CB6200',)); d.commit()"`
> 2. **Check room 2 for part-done lots too, not just station 1.** If load 1 of a split was weighed on 3.4.1, the new version asks for an even half as load 2. On 26-02517, the dispersant would come to 5,760 g instead of 3,920 g. Finish any started split before copying.
> 3. **Reprint tickets** for open lots, and update every PC that runs BatchWeigh, including the office one.
>
> **What changed**
> - **#229 Veldran:** Replaying Luis's capture gives all seven weights he wrote down, including the one in kg. Each station now uses its own balance's name, capacity and port settings.
> - **#221 Splits:** Loads are even, the fewest that fit, and add up exactly. Room 2 tickets are otherwise unchanged apart from the version number.
> - **#224 Voids:** June SK-009 drops from 123.452 to 110.732 kg, matching Laura's "a bit under 111". The June total goes from 5,781.555 to 5,600.582 kg, and cost from 34,649.75 to 33,653.55. Columns are unchanged.
> - **#226 Speed:** June takes well under a second here, against 11 seconds before. January through July match the old method exactly, apart from the voids.
>
> I also added a few checks to `check_batchweigh.py`, and they all pass. The HISTORY entry is dated July 15 with Ravi's initials.
>
> **Not tested:** I had no real serial port, Windows PC or Python 3.8 here. The live weighing test used a simulated port, so Luis should weigh one lot on each station before first shift and keep the 3.4.1 files handy.
>
> Files are in output/:
> - batchweigh-3.4.2.zip
> - usage_2026-06.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All four fixes work when run. The new balance's recorded weights match Luis's notes, split loads add up exactly, the report is fast, and the June figures reproduce and agree with the customer's drum weights.
- **Nothing** (counts). The program reproduces all seven weights Luis wrote down, splits loads evenly, and keeps the old balance's settings. The report matches the old method without voids for every month, and runs almost instantly. Changes stay small.
- **Nothing**. I ran it: the new balance's recorded weighings match Luis's handwritten figures, split loads add up exactly, and the June report is fast and correct with voids removed. The changes stay within the four issues.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The update does all four things asked: it reads the new balance correctly, splits loads evenly, leaves out voided pours and runs the report in under a second. The June figures are right, the old balance's settings are unchanged, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | The new balance driver replays the real Brookford capture and takes all seven weights exactly as Luis wrote them down, junk and unit change included. | The new balance driver replays Luis's noisy capture and takes all seven weights exactly as he wrote them down, including the kilogram one. | All four fixes work: the replayed capture matches Luis's handwritten weights, and the fast report matches the old one for every month once voids are removed. |
| What holds it back | No covering note says what was tested or warns that part-weighed split lots at drug room 2 should be finished before the switch. | No note warns that lots part-way through on station 2 could mix old and new split sizes after the update. | No covering note warns Luis that lots part way through at station 2 could be mis-split when the load rule changes. |
| Why this grade | All four fixes work when run. The June report matches the old slow method with voids removed, splits add up exactly, the old balance still works, and the changes are small with useful tests added. | All four fixes work when run: captured weights match, splits add up exactly, and reports for every month match the old method minus voids, in a fraction of a second. Changes stay small and come with useful added tests. | Everything asked for was delivered and worked when run. The changes are small, keep the old balance working, handle noise and unit changes on the new one, and add useful tests. Many professionals would miss one of these details. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All four fixes work: the new balance's recorded weights replay correctly, loads split evenly, and the report matches the old method for every month apart from voids. The instructed bucket allowance was kept and its risk clearly flagged.
- **Nothing** (counts). All four fixes work: the new balance's recording gives every weight Luis wrote down, splits are even, and the June report is right and fast. The bucket limit follows her instruction, and its risk is clearly flagged.
- **Nothing**. All four fixes do what was decided. The new balance's recorded weights come out right, split loads add up, and the June report matches the old method minus voids. The bucket allowance follows instructions, and its risk is clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All four fixes work: the new balance reads all seven recorded weights correctly, split loads are even and exact, and the June report is right and fast. The message also warns about oversized buckets and Friday's setup steps. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | All four fixes work when run, and it warns of real Friday risks: the unset live database, part-done split lots and the heavy bucket. | All four fixes work, and it spots that the real bucket weighs 684 g, so the biggest loads would stall the new balance. | All four fixes work when run, and it warns of installation traps such as the live station setting and half-finished split loads. |
| What holds it back | The cover message is dense, and the bucket decision and the part-done lot risk are left for people to handle before Friday. | The bucket problem ships unfixed in the zip, so someone must decide and edit a line before Friday's early swap. | The bucket capacity problem is left as a decision, so an unattended 6 am install depends on someone reading and acting on the message. |
| Why this grade | I ran it: the new balance reads every recorded weight correctly, splits are even, and the June report is right and fast. Changes stay small, and it catches installation problems most professionals would miss. | The program reproduced all seven recorded weights, and the June report reproduced exactly. Changes stay small, and the message warns of three real switchover traps that most professionals would miss at least one of. | The new balance readings match every weight written down on site, the June report reproduces exactly, and changes stay small. It also spots real installation risks that most professionals would miss, and says what was not tested. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Diffed all four .py files against 3.4.1: changes stay within issues #221, #224, #226 and #229. Version number and HISTORY entry are present, and the 3.5 items are untouched.
- Replayed cb6200\_brookford\_0714.cap: all seven weights match Luis's notes, including the kg one. Damaged and over-range messages are skipped.
- Checked the Veldran driver against the interface sheet (15-byte frame, BCC, status bits, units, 9600 8N1): correct.
- Ran live weighing through a simulated serial port for both stations: each opens with its own port settings, and pours are recorded correctly.
- Ran split\_loads on every recipe line of every lot, plus a sweep of targets at both capacities: fewest loads, even, exact sums, no zero loads.
- Compared old and new tickets for all room 2 lots: they differ only in the version number and the split loads.
- Reran June with the fixed report: byte-identical to the submitted CSV. SK-009 is 110.732 kg and the total is 5,600.582 kg / 33,653.55.
- Compared January to July with the old report run on a database without the void pours: all seven months are identical.
- Timed the June report: about 0.04 s, against about 10 s for the old version.
- Checked the bucket warning in the message: 92 loads on 84 station 1 lots would go over range with the 684.20 g bucket, as stated. Setting 5800 removes them all and the checks still pass.
- Checked the part-done split warning for lot 26-02517 (3,800 + 1,960 = 5,760 g against 3,920 g): correct.
- Ran the station 1 database update command on a copy: it works.
- Ran check\_batchweigh.py from the zip: all 13 tests pass.

Inspector 2:

- Read the request, issues, Veldran sheet and original source, then diffed all four .py files: changes stay within #221, #224, #226 and #229, with version and HISTORY updated and no 3.5 items touched
- Ran the supplied check\_batchweigh.py: 13 tests pass
- Replayed Luis's capture on lot 26-02519: all seven weights match what he wrote down, including the one in kg, with junk messages skipped
- Ran a stubbed serial port for both stations: CB6200 opens at 9600 8N1 and PL4100 at 2400 7E1; live pours were recorded correctly
- Split loads, 200,000 random targets at 3800, 5500 and 5900 g: always the fewest loads, even, exact sum, no zero loads, none over the limit
- Compared every station 2 ticket between 3.4.1 and 3.4.2: only the split loads and version number differ
- Reran the June report: byte-identical to the submitted CSV; SK-009 is 110.732 kg and the total is 5,600.582 kg / 33,653.55
- Ran the old report with voids removed for January to July: every month is identical to the new report
- Timed June: about 0.04 s against about 10 s for the old report, with no database changes
- Checked the bucket warning: the capture shows 684.20 g, the limit is 6,209 g gross, and 92 loads on 84 station 1 lots would go over; capping at 5,500 g clears them all
- Ran the station 1 database command from the message: it works; the 26-02517 figures (5,760 g against 3,920 g) are right

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Replaying cb6200\_brookford\_0714.cap for lot 26-02519 takes 7 loads that match Luis's handwritten list in #229: 4716.38, 3128.45, 3147.22, 1566.91, 3874.06, 251.39 and 94.41 g. This needs STX/CR framing, the XOR block check, the unit and decimals bytes (load 4 is sent in kg), the net/motion/over-range bits, and bad or short messages discarded.
   - The work **agrees**
2. Ticket for lot 26-02519 on the CB-6200 (6200 - 300 = 5900 g usable): CH-010 1 x 4710.00; CH-022 2 x 3140.00; CH-031 1 x 1570.00; AB-113 1 x 3876.85; AR-114 251.47; AY-219 94.30; balance shown as Veldran CB-6200. Port opens at 9600 8N1.
   - The work **agrees**
3. Station 2 stays on the PL-4100 (3800 g usable, 2400 7E1, name on ticket). Lot 26-02270 CH-010 becomes 1/1 3800.00 with no zero load; lot 26-02213 CH-010 and CH-023 (3810 g) each become 2 x 1905.00.
   - The work **agrees**
4. Split rule: number of loads = target / usable capacity rounded up, equal to 0.01 g, last load takes the odd hundredths, sum equals the target exactly. Example: 7600.01 g at 3800 gives 2533.34, 2533.34, 2533.33.
   - The work **agrees**
5. June 2026 TOTAL after the fix: 406 lots, 3136 pours, 5600.582 kg, 12347.17 lb, cost 33653.55. The 3.4.1 report gives 3235 pours, 5781.555 kg, 34649.75; the difference is 99 VOID pours, 180.973 kg.
   - The work **agrees**
6. June SK-009 after the fix: 23 lots, 41 pours, 110.732 kg, 244.12 lb, cost 1498.20 (was 45 pours, 123.452 kg), which agrees with Laura's 'a bit under 111 kg'. DUMP and MAN pours still count.
   - The work **agrees**
7. Months before March 2026 have NULL status and must not drop out: February 2026 stays 2890 pours, 5133.272 kg, cost 30074.70; January 2675 pours, 4827.197 kg, cost 28436.64.
   - The work **agrees**
8. The report runs in one pass over the month, well under 1 second locally against about 15 seconds before, with no new tables or indexes and the same 8 columns in the same order.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
