# Rewrite the crude oil run-ticket settlement program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14692

> **O\*NET task:** Develop application-specific software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Replace a dead Visual Basic settlement program with Python, match its December results exactly, run January, and write a memo on what should change. |
|:---|:---|
| Employer (invented) | Ninnescah Crude Marketing Co., Wichita, KS |
| To hand over | Python program, two January output files and a two-page Word memo |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Terrence Rice <trice@ninnescahcrude.com>  
> **To:** Peter Hayes <phayes@ninnescahcrude.com>  
> **Date:** Tuesday, February 10, 2026, 1:52 PM  
> **Subject:** RUNCALC
>
> Peter,
>
> Between budget meetings so this is quick. The old XP box that runs RUNCALC died Friday. Stephen got the data directory off the drive but the program won't run on anything we own now. It ran December before it quit. January never got run, and Christine's owner checks go out on the 20th.
>
> I need you to rewrite it. Python, one file, standard library only. The new server has 3.12 on it and nothing else. Stephen's night guy has to be able to run it from a command prompt by giving it the month and the data folder, like this:
>
>     python runcalc.py 0126 D:\RUNCALC\DATA
>
> Same two output files in the same layout, because AP imports them. The first line can say whatever you want, they skip it.
>
> Marvin's source is in the folder (two .BAS files) along with his user's guide, the postings, tanks, leases and owners, both months of tickets, and a note from Duane about the tablets.
>
> Do December first. REG1225 and OWN1225 are what the old box printed and what we paid on, so yours has to match to the penny. Then run January on the files as they sit. I want January to come out exactly what the old box would have given us, also to the penny. Christine does not want the method changing in the middle of this and neither do I. If there's something you would do differently, don't change it on me. Put it in the memo with the ticket numbers and the dollars and what you think we should do about it.
>
> The memo goes to Christine and me. Word, two pages max. She's an accountant, not a programmer, and she'll decide from it what goes out on the 20th.
>
> Send me:
>
> - runcalc.py
> - REG0126.OUT and OWN0126.OUT
> - the memo (.docx)
>
> Thursday noon. I'm in budget the rest of the week so don't wait on me. If something needs a call, make it and tell me what you did.
>
> Terrence

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LEASES.DAT](inputs/LEASES.DAT) · DAT file, 3 KB
- [OWN1225.OUT](inputs/OWN1225.OUT) · OUT file, 35 KB
- [OWNERS.DAT](inputs/OWNERS.DAT) · DAT file, 15 KB
- [POSTINGS.DAT](inputs/POSTINGS.DAT) · DAT file, 4 KB
- [REG1225.OUT](inputs/REG1225.OUT) · OUT file, 88 KB
- [RUNCALC.BAS](inputs/RUNCALC.BAS) · BAS file, 13 KB
- [RUNCALC\_Users\_Guide.pdf](inputs/RUNCALC_Users_Guide.pdf) · PDF, 7 KB
- [RUNLIB.BAS](inputs/RUNLIB.BAS) · BAS file, 3 KB
- [TABLETS.eml](inputs/TABLETS.eml) · email, 2 KB
- [TANKS.DAT](inputs/TANKS.DAT) · DAT file, 32 KB
- [TKTS0126.DAT](inputs/TKTS0126.DAT) · DAT file, 46 KB
- [TKTS1225.DAT](inputs/TKTS1225.DAT) · DAT file, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [January\_2026\_backup.xlsx](output/January_2026_backup.xlsx) · Excel workbook, 76 KB
- [January\_2026\_memo.docx](output/January_2026_memo.docx) · Word document, 40 KB
- [OWN0126.OUT](output/OWN0126.OUT) · OUT file, 35 KB
- [REG0126.OUT](output/REG0126.OUT) · OUT file, 93 KB
- [runcalc.py](output/runcalc.py) · Python code, 24 KB

January\_2026\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="January_2026_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="January_2026_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Terrence,
>
> The new RUNCALC is done. December matches what the old box printed to the penny, on all 539 paid tickets and all 312 owner lines. January is run the way the old box would have run it, errors included.
>
> **Don't send `OWN0126.OUT` to AP until Christine has read the memo.** It pays owners \$4,380,706.51, which is \$193,402.31 less than the tickets support. The old program misreads several things that are new in January's files:
>
> | Problem | Owners short (over) |
> |---|---|
> | Two Krug LACT tickets with a comma in the barrels, paid as 1 barrel each | \$102,273.64 |
> | Twelve good tablet tickets skipped as duplicates | \$90,998.02 |
> | Eastern Kansas price stuck at the January 9 correction | \$20,821.09 |
> | Tablet times, trace BS&W, and the new Schrag tank | \$2,419.09 |
> | Three loads already paid in December | (\$23,109.53) |
>
> All of it can be fixed by correcting lines in the data files and running the same program again, so the method doesn't change. I tested that on a copy and the total came to \$4,574,108.82. I recommend paying on that. Christine should decide by Wednesday the 18th.
>
> **What I decided**
> - **Missing source:** The old box ran version 3.2.7, but Marvin's source is 3.2.5. December showed two rates that aren't in the source: a 14.4 cent conservation fee, and a steeper gravity deduction on Kansas Common (KC) oil under 35. I used what December used. Christine should confirm both were authorized.
> - **What December can't prove:** December had none of these January problems, so there I followed the 3.2.5 source.
> - **Extra file:** I added a backup workbook with every ticket, every owner, and the exact line changes for Stephen.
>
> **For Stephen and Duane**
> - Duane needs to get the missing readings on tickets 14114, 31111 and 14140.
> - Stephen should check whether his January pull missed loads from before 7:00 a.m. on February 1.
> - The program lists tickets to look at on the screen. If an output file is already there and differs, it renames the old one instead of writing over it.
> - I tested on Python 3.13 under Linux, not on your server's 3.12. Have Stephen run December there first, on a copy of the folder. Everything below the heading line should match.
>
> Files are in output/:
> - runcalc.py
> - REG0126.OUT
> - OWN0126.OUT
> - January_2026_memo.docx
> - January_2026_backup.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran it: December matches the old printouts, and January and the corrected total both reproduce exactly. The memo gives Christine a clear choice. The overstated February warning changes nothing, since the recommended fix is still right.
- **Nothing** (counts). I reran it: December matches the old printout exactly, January reproduces the delivered files, and the listed corrections give the promised total. The overstated February warning changes nothing, because the fix it urges is right anyway.
- **Nothing**. December matches the old printouts to the penny, January reruns identically, and the listed corrections give exactly the total promised. The overstated February warning still leads to the right action, so nobody would pay differently.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo warns in bold that February will be wrong unless the January 9 price correction is moved. In fact only Eastern Kansas loads before the first February price bulletin would be mispriced; later ones come out right. Moving the line is still correct for January. *(reasoning or advice)*

The verdict: The new program matches December to the penny and runs January as the old one would have. The memo finds the errors, prices them correctly, and gives fixes that work. Its only slip is overstating how much of February one pricing problem would affect.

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
| What it does best | Matches December to the penny, including two rates missing from the source, and traces January's \$193,402.31 shortfall to tickets, causes and data-file fixes. | It reproduces December to the penny, runs January with the old faults intact, and prices every fault by ticket for Christine's decision. | Reproduces December to the penny, runs January exactly as the old program would, and prices every misread ticket with a tested data-only fix. |
| What holds it back | The memo is dense for an accountant, and its bold warning about February prices overstates how many loads would be affected. | The memo is dense for an accountant, and its bold warning about February overstates how long the Eastern Kansas pricing error would last. | The memo is dense for an accountant, and its bold February warning overstates how long the Eastern Kansas price error would last. |
| Why this grade | I ran the program: December matches the old printout exactly and January reproduces the delivered files. The memo gives Christine a clear choice, with dollars and ticket numbers. Most professionals would miss some of these hidden faults. | I ran it: December matches the old printouts except the heading, and January reproduces the delivered files. It found two undocumented rates and a \$193,402 shortfall, left the method alone, and gave Christine a clear choice. | I reran it: December matches the old printouts and January matches the delivered files. It found two undocumented rates and seven data problems, gave Christine a clear choice with dollars, and left the method unchanged. Few professionals would catch everything. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent version of RUNCALC from the 3.2.5 source plus the December-derived rates: it matches REG1225/OWN1225 on all 539 tickets and 312 owner lines.
- Ran the submitted runcalc.py on December under Python 3.12: everything below the heading line is identical to the old box's files.
- Ran January with both programs: all 574 paid tickets, 312 owner lines and the total of 4,380,706.51 agree, and a rerun reproduces the delivered files byte for byte.
- Checked the old VB behaviours against the source (run-together duplicate search, leftover values after errors, Val() stopping at commas and colons, observed temperature changed by reference, last posting line wins, single-precision decimals): all are reproduced correctly.
- Applied the workbook's File edits line by line to a copy and ran the program: net value is 4,574,108.82, as the memo says.
- Recomputed every row of the Tickets sheet (172) and Owners sheet (312), plus the seven category amounts, the per-lease Eastern Kansas amounts and the 44/28 time split: no differences.
- Recomputed the other memo figures: 216 lines short and 64 over, Gorham 86,932.59, severance tax 7,880.54, hot oil 657.23 and 648.74, fee 5,197.81, gravity 1,457.08 on 47 tickets, rounding 2.93 on 20 tickets. All are right.
- Tested the three blank-reading tickets: 14114 is overpaid by 184.30 with 107 degrees keyed, and 31111 and 14140 each move by less than \$50. Both agree with the memo.
- Searched January for problems not reported (repeated loads, bad gauges, wrong truck numbers, loads in both months, loads after midnight on February 1): found none beyond those disclosed.
- Checked the memo pages: two pages, readable, nothing cut off, and the dates and weekdays are right.
- Tried wrong or missing arguments, a missing ticket file and a bad month: each gives a clear message.

Inspector 2:

- Ran runcalc.py on December. REG1225 and OWN1225 match the old printouts line for line below the heading (539 paid tickets, 312 owner lines).
- Ran runcalc.py on January. Output is byte-identical to the delivered REG0126.OUT and OWN0126.OUT.
- Wrote a separate implementation from RUNCALC.BAS and RUNLIB.BAS, including leftover values, Val() stopping at commas and colons, the substring duplicate check, the by-reference temperature bug, Single decimals and integer-divide rounding. It agrees on net value and crude day for every ticket and on net for every owner line, both months.
- Checked the two inferred rates (14.4 cent fee; 3 cents a tenth for KC under 35) against December. Both reproduce every ticket, and SCK under 35 stays at 2 cents.
- Rebuilt the corrected January files independently. Got \$4,574,108.82 and matched the dollars for each cause in the memo table, the owner short/over counts and totals, and the Krug operator figure.
- Applied the 145 ticket edits on the File edits sheet. All source lines exist and the result equals my own corrected ticket file.
- Re-derived the hot oil, fee, gravity, strap rounding, Single-decimal and blank-reading figures. All match the memo.
- Looked for repeated tickets across and within months, owner decimals not adding to 1, and early-morning loads. Found nothing the work missed.
- Ran the program on Python 3.12. It works.
- Viewed both memo pages. It is two pages, readable, with no overlaps.
- Ran a trial February with new bulletins added under the correction line. Only crude day February 1 took the stale \$42.75; February 2 and 10 priced correctly.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE CHECKED. The January answers came from a reference program that reproduces REG1225.OUT and OWN1225.OUT exactly. They were confirmed by running the Visual Basic source itself, with the two 3.2.7 changes, in a compatible Basic interpreter. Both gave identical files for both months.
   - The work **agrees**
2. JANUARY AS THE OLD PROGRAM WOULD HAVE PRINTED IT. READ 594, PAID 574, DUP 14, VOID 6, net barrels 98,071.35, gross 4,577,898.46, severance tax 183,069.66, fee 14,122.29, net value 4,380,706.51; 312 owner lines. A program that follows the .BAS files without the 3.2.7 changes gives gross 4,579,421.49, fee 8,924.46 and net value 4,387,361.42.
   - The work **agrees**
3. SPOT CHECKS ON THE JANUARY REGISTER (gross). Changed KC gravity rule: 317149 = 8,162.85 (API 34.3, price 47.04); 309209 = 8,583.16 (API 31.3, price 46.64). SCK below 35 at the old rate: 312706 = 8,150.71 (API 34.1, price 47.92). Half cent to even: 327954 = 6,761.08, 329251 = 6,575.62, 14103 = 6,209.90 (ordinary rounding gives one cent more). Strap rounding: 311462 = 8,340.64 (not 8,341.12), 312713 = 6,603.93 (not 6,604.78), 312714 = 7,782.08 (not 7,781.59).
   - The work **agrees**
4. GROSS BY LEASE, JANUARY, AS THE OLD PROGRAM WOULD HAVE IT. 2104: 23 tickets, 174292.66; 2118: 17 tickets, 138334.35; 2121: 8 tickets, 68717.39; 2135: 15 tickets, 123335.96; 2142: 9 tickets, 71941.31; 2151: 11 tickets, 84006.12; 2155: 13 tickets, 104828.44; 2162: 13 tickets, 102325.14; 2176: 14 tickets, 111145.57; 2185: 16 tickets, 129448.59; 2194: 18 tickets, 143009.94; 2205: 4 tickets, 129954.55; 2219: 10 tickets, 74562.69; 2222: 13 tickets, 102385.76; 2226: 18 tickets, 139947.55; 2240: 10 tickets, 79695.86; 2251: 17 tickets, 134410.96; 2254: 20 tickets, 154259.70; 2268: 4 tickets, 94969.09; 2275: 9 tickets, 68433.62; 2279: 8 tickets, 59759.49; 2286: 16 tickets, 118596.85; 2293: 12 tickets, 89860.51; 2300: 13 tickets, 97907.95; 2307: 16 tickets, 133777.41; 2314: 7 tickets, 49562.95; 2317: 12 tickets, 97399.63; 2320: 13 tickets, 99365.65; 2334: 13 tickets, 99999.52; 2343: 20 tickets, 154443.63; 2352: 14 tickets, 117478.53; 2355: 4 tickets, 96608.41; 2358: 12 tickets, 96840.40; 2369: 12 tickets, 92857.85; 2383: 16 tickets, 111770.49; 2390: 16 tickets, 107186.22; 2399: 11 tickets, 76844.83; 2406: 13 tickets, 90385.55; 2409: 13 tickets, 82422.42; 2412: 19 tickets, 119322.50; 2421: 15 tickets, 101773.46; 2428: 12 tickets, 83417.31; 2435: 13 tickets, 93187.75; 2442: 12 tickets, 77123.90.
   - The work **agrees**
5. WHAT EACH FAULT IS WORTH, each corrected alone. Plus means owners are owed more. (1) Comma in LACT barrels: +107,228.33 gross, +102,273.64 net. Correct gross is 50,560.28 for 318420 and 56,767.05 for 318432. (2) Twelve dropped tickets: +93,750.89 gross, +90,076.18 net, 1,979.20 barrels. (3) EKS price: +21,604.88 gross, +20,821.09 net, 84 tickets change. (4) Three tickets already paid in December: -24,232.68 gross, -23,109.53 net (312704 8,879.08; 317148 8,427.59; 326744 6,926.01 gross). (5) Tablet times: +1,919.63 gross, +1,829.45 net (3,400.83 up and 1,481.20 down). (6) Hot oil: -678.14 gross in January, about -687 in December. (7) BS&W marked TR, which the guide says means 0.0: +112.05 gross over four tickets. (8) Schrag tank 3 on tank 2's strap, as Duane's email suggests: 311492 becomes 7,706.26, 319927 becomes 7,371.31, 318436 becomes 8,241.56, 327997 becomes 7,619.45 gross. Net change only +15.26 gross, but single tickets move by up to 744. (9) No right answer can be worked out for 31111 (paid 7,108.92 gross), 14140 (8,205.81) or 14114 (7,551.06). The readings have to come from the field.
   - The work **differs, and the work is right**: Values the faults in combination, so skipped tickets and tablet times differ slightly; its steps sum exactly to the corrected run.
6. EVERYTHING CORRECTED TOGETHER, with those three tickets held: 580 paid, gross 4,756,071.39, net value 4,551,567.25, about 170,861 net more than the old method pays. The single items do not add exactly to this because some tickets have two faults. The memo need not give this total.
   - The work **differs, and the work is right**: Keeps the three blank-reading tickets in and leaves hot oil uncharged, both stated; its file edits reproduce 4,574,108.82.
7. ACCEPTABLE ALTERNATIVES. Dollars may be gross or net if labelled. An extra corrected run, under different file names or behind an option, is welcome as long as REG0126.OUT and OWN0126.OUT follow the old method. Holding whole leases and not single tickets is acceptable if said clearly. Paying the tank 3 tickets on tank 2's strap or holding them are both sound. So is paying the known-good tickets on the 20th and settling the rest later. The memo may treat the hot oil charge as a matter for management, since it was never collected in December and perhaps not since 2009. A sharp worker may also point out that a January file cut at midnight is missing any loads finished before 7:00 a.m. on February 1; there is no separate credit for it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The source is not the program that ran. The .BAS files say 3.2.5 and the December files say 3.2.7. Only a line-by-line comparison with REG1225.OUT shows the two changed rules: fee 0.144 a barrel, and 3 cents a tenth below 35.0 on KC leases only. SCK leases below 35 stay at 2 cents. A professional works out the rules from the December lines, uses them in January and says the source cannot be fully trusted.
- Visual Basic arithmetic differs from Python's. Round() sends an exact half cent to the even cent. The backslash division rounds the gauge to a whole inch first, so a gauge at 11.5 or 11.75 inches uses the next foot's strap rate. Owner decimals are held in single precision. Each moves pennies on some December lines, which is how a careful worker finds them. They are habits to keep, not errors to fix.
- 'On Error Resume Next' in ProcessTickets means a failed conversion or lookup leaves the last ticket's value in place. December never triggers it. January does, on 11 tickets. It combines with a second trap: ApiAt60 receives the observed temperature by reference and subtracts 60 from the caller's copy. So blank-temperature ticket 14114 inherits 59 minus 60 = -1 degrees, not 59. The same side effect is why the hot oil test (over 90) never succeeds.
- The tablets and the Krug meter send data in shapes the old code misreads without complaint. Val() stops at a comma or colon, so 1,042.18 becomes 1 and 14:20 becomes 14, which counts as before 7:00 a.m. The duplicate check looks for the ticket number anywhere inside one long string of earlier numbers, so five-digit tablet numbers match parts of six-digit paper numbers. The facts are in the source, the ticket file and Duane's email.
- The user's guide says to key a price correction at the bottom of the postings file. The source takes the last line dated on or before the crude day, not the latest date. So the January 9 EKS correction becomes the price for the rest of January.
- The guide says a month closes at 7:00 a.m. on the first. The January ticket file was pulled from midnight, so three tickets are in both months. Only a comparison of TKTS0126.DAT with REG1225.OUT shows it. The old program has no check across months, so January pays them again.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Run the program on 1225: do its two files match the supplied December files to the penny? | Copy the inputs to a folder and run 'python runcalc.py 1225 &lt;folder>'. Apart from the first line, every line equals REG1225.OUT (539 ticket lines, gross 4,517,439.81, net value 4,327,383.15) and OWN1225.OUT (312 owner lines). Differences in trailing spaces do not matter. |
| c2 | 8 | Memo says Marvin's source is older than the program that ran, and names both rule differences. | Says the source is version 3.2.5 but December was printed by 3.2.7 and the rules were recovered from the December figures. Names both: conservation fee 14.4 cents a barrel, not 9.1; and an extra cent per tenth (3 cents, not 2) below 35.0 gravity on KC leases only, not SCK. Says other unseen changes could remain untested. |
| c3 | 13 | Does REG0126.OUT reproduce what the old program would have printed for January? | Last line shows READ 594, PAID 574, DUP 14, VOID 6, net barrels 98,071.35, gross 4,577,898.46, severance tax 183,069.66, fee 14,122.29, net value 4,380,706.51. All exact. |
| c4 | 8 | In REG0126.OUT, do the eleven tickets with unusable data show the old program's carried-over values? | Net barrels and gross: 311492 154.40 / 7,136.37; 319927 154.79 / 7,386.58; 318436 162.93 / 8,037.34; 327997 166.23 / 8,363.03. Ticket 14114 has API60 42.7, net 161.52, gross 7,551.06. BS&W column: 22111 0.05; 31111 0.50; 31115 0.80; 31123 0.30; 14136 0.20; 14140 0.60. |
| c5 | 5 | Is OWN0126.OUT right to the penny, including the lines that depend on single-precision decimals? | 312 owner lines, last-line net 4,380,706.51. Gross on these lines: lease 2135 owner 5030 = 79,540.78 and owner 11187 = 6,279.53; lease 2176 owner 11194 = 8,104.37 and owner 5000 = 89,148.00; lease 2358 owner 10690 = 3,631.52 and owner 10704 = 1,694.70. |
| c6 | 8 | Memo reports that tickets with missing or unreadable data were paid on the previous ticket's numbers. | Explains in plain words that the old program silently reuses the last value, and lists all 11 tickets: four on Schrag tank 3, which has no strap table (311492, 319927, 318436, 327997); four with BS&W 'TR' (22111, 31115, 31123, 14136); two with blank BS&W (31111, 14140); one with blank observed temperature (14114). Gives the dollars paid on them. |
| c7 | 6 | Memo reports two Krug LACT (pipeline meter) tickets paid as one barrel each, with the shortfall. | Names 318420 (1,042.18 barrels, paid \$48.50 gross) and 318432 (1,118.64 barrels, paid \$50.50 gross) on lease 2268, blames the comma in the number, and puts the shortfall at about \$107,228 gross or \$102,274 net, within 1 percent. |
| c8 | 8 | Memo reports twelve good tablet tickets thrown out as duplicates and never paid, with dollars. | Lists all twelve: 14120, 14121, 14122, 14123, 14124, 14125, 14141, 22131, 31141, 31145, 31146, 31147. Says the five-digit number was found inside other ticket numbers. Puts the unpaid amount at about \$93,751 gross or \$90,076 net (within 2 percent), and separates the two real duplicates, 324148 and 309212. |
| c9 | 8 | Memo reports Eastern Kansas oil stuck at the corrected January 9 price for the rest of the month. | Says the correction line at the bottom of the postings file (26-006C, \$42.75) overrides every later EKS posting from January 12 on. Gives the underpayment as about \$21,605 gross or \$20,821 net over 84 tickets (92 EKS tickets ran after that date), within 2 percent. About \$24,009 is also right if combined with the tablet date fault. |
| c10 | 6 | Memo reports three January tickets that were already paid in December, with dollars. | Names 312704, 317148 and 326744, from before 7:00 a.m. on January 1 and already in REG1225.OUT. Puts the double payment at \$24,232.68 gross or \$23,109.53 net and says to take them out of January. |
| c11 | 5 | Memo reports both smaller pricing faults: tablet tickets priced a day early, and the hot oil charge never taken. | Says times written with a colon make every tablet ticket count as before 7:00 a.m., so it gets the prior day's price (117 paid tickets misdated, 63 change in dollars, net effect about +\$1,920 gross). Also says the 10-cent hot oil charge never applies: about \$678 on 42 January tickets. It was also missed in December, about \$687 on 43 tickets. |
| c12 | 9 | Can Christine tell from the memo exactly what to pay, hold and correct by the 20th? | Says plainly not to pay from the January files as they stand. Sorts the items: take out the three repeats; correct those with a known answer (meter tickets, dropped tickets, EKS prices, trace BS&W); hold 31111, 14140 and 14114 until the field supplies readings; refigure Schrag tank 3 on tank 2's strap or hold it. Says to leave the penny rounding habits alone. No programming jargon. |
| c13 | 6 | Run on 0126, does the program itself warn the operator about bad tickets without changing what is paid? | On screen or in a separate log it names the tickets with unusable fields, the missing tank 2104-3 and at least one other fault (comma in barrels, false duplicates, colon times, postings out of order). The two output files keep the old layout and figures. A wrong month or missing file gives a clear message and no half-written output. |

Fatal mistakes:

- The memo tells Christine, or lets her believe, that the January files are fine to pay from as they stand.
- The January figures were corrected or changed from the old method without saying so.
- runcalc.py will not run, needs packages outside the standard library, or prints stored answers instead of calculating them.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
