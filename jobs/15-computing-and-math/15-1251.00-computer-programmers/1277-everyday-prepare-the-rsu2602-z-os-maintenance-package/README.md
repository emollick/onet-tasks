# Prepare the RSU2602 z/OS maintenance package

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › everyday assignment for O\*NET task 1277

> **O\*NET task:** Perform systems analysis and programming tasks to maintain and control the use of computer systems software as a systems programmer.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a first trial run of quarterly mainframe maintenance into ready-to-run install jobs, a worksheet of required actions, and the updated system configuration members. |
|:---|:---|
| Employer (invented) | Balsam Gap Freight Lines, Asheville, NC |
| To hand over | SMP/E job stream (JCL), Excel hold worksheet and changed configuration members (text) |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carol Reynolds <creynolds@balsamgapfreight.com>  
> **To:** Wei Bradley <wbradley@balsamgapfreight.com>  
> **Cc:** Zachary Payne; Carolyn Robinson  
> **Date:** Monday, March 9, 2026, 10:06 AM  
> **Subject:** RSU2602 package for CHG0049317 - need it by noon Wednesday
>
> Wei,
>
> Zach cloned set 1 to set 2 on Friday and ran the first APPLY CHECK against TZNRB2 this morning. No bypass and no exclude, so nearly everything is held. I need you to turn it into the package we run from.
>
> Dates: apply Thursday 3/12, SYST IPL Sunday 3/22, SYSB then SYSA on Sunday 4/12.
>
> Three files, same form as last cycle, per MS-014:
>
> 1. **RSU2602.jcl** - the full job stream for set 2, ready to submit. Final excludes and bypasses in place.
> 2. **RSU2602_holds.xlsx** - the hold worksheet. Check every hold against our config and members. I want to see whether it applies to us, what gets done, when, and who does it. Don't paste in IBM's text. Grace, Luis, Olivia and Tyrone will work straight from it.
> 3. **RSU2602_members.txt** - the changed members, complete.
>
> Service is frozen as of this morning, so work with what is in the global zone. I am not signing off on any error hold bypass. The CE visit stays on April 19 and I can't move it up.
>
> Attached:
> - RSU2602_apply_check.txt - Zach's output
> - RSU2602_holddata.txt - holds for the candidate PTFs
> - RSU2602_smplist.txt - global zone list of the same PTFs
> - current_members.txt - the members as they are today, all three LPARs
> - BGF_zOS_config.xlsx
> - MS-014_maintenance_standard.docx
> - RSU2511.jcl and RSU2511_holds.xlsx - last cycle
>
> Carolyn takes the package to the change board at 1:00 Wednesday, so noon is firm.
>
> Carol

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BGF\_zOS\_config.xlsx](inputs/BGF_zOS_config.xlsx) · Excel workbook, 13 KB
- [MS-014\_maintenance\_standard.docx](inputs/MS-014_maintenance_standard.docx) · Word document, 39 KB
- [RSU2511.jcl](inputs/RSU2511.jcl) · JCL file, 3 KB
- [RSU2511\_holds.xlsx](inputs/RSU2511_holds.xlsx) · Excel workbook, 9 KB
- [RSU2602\_apply\_check.txt](inputs/RSU2602_apply_check.txt) · text, 15 KB
- [RSU2602\_holddata.txt](inputs/RSU2602_holddata.txt) · text, 46 KB
- [RSU2602\_smplist.txt](inputs/RSU2602_smplist.txt) · text, 22 KB
- [current\_members.txt](inputs/current_members.txt) · text, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RSU2602.jcl](output/RSU2602.jcl) · JCL file, 6 KB
- [RSU2602\_holds.xlsx](output/RSU2602_holds.xlsx) · Excel workbook, 15 KB
- [RSU2602\_members.txt](output/RSU2602_members.txt) · text, 5 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Carol,
>
> The RSU2602 package is ready for Carolyn: the job stream, the hold worksheet and the changed members. Of the 60 PTFs, 53 go on and 7 are excluded. No error hold is bypassed. I have not run any of the jobs. RSU2602C is the proof, and it must end RC 4 or lower before RSU2602A is released.
>
> **Excluded**
>
> | Root cause | Why | Also held back |
> |---|---|---|
> | UJ97381 | Needs z15 bundle S97. We are at S83, and the April 19 CE visit is after all three IPLs. | UJ97448 |
> | UJ97415 | PTF in error; the HOLDDATA names no fix. | UJ97502, UJ97529 |
> | UO05207 | PTF in error; fix UO05611 was not received before the freeze. | UO05344 |
>
> - **HIPER left off:** UJ97415 is a GRS fix that came in as HIPER, so the board should know we go without it this cycle.
> - **Error holds cleared:** UJ97188 and UJ97551 also have error holds, but their fixes are in the global zone and go on in the same APPLY.
>
> **Holds:** there are 51 system holds on the PTFs we apply. 32 apply to us, and 21 of those are covered by the scheduled IPLs. The ones that can hurt us if missed:
> - **JES2 exits (me):** exits 5 and 6 must be reassembled for set 2 before the March 22 IPL, or JES2 may not start.
> - **RACF (Olivia):** two new CSFSERV profiles are needed in both databases before March 22, or TLS 1.3 connections fail.
> - **Spool move (Grace):** the ZBSPL3 move must either finish before 02:00 on April 12 or wait until SYSB and SYSA are both on set 2.
> - **RMF Monitor III (me, then Tyrone):** Tyrone must not start it after an IPL until I have redefined that LPAR's data sets. Our config does not list their volumes, so I will take them from LISTCAT.
>
> **Members changed**
> - **IEASYS00:** SQA goes from (16,1600) to (16,1814).
> - **ARCCMD00:** the +3D7 patch is removed.
> - **PROFTCP:** NOZERT is added to keep today's behavior.
> - **BGFAUT01:** the OSA-down tests now look at token 7.
>
> Tyrone copies these to each LPAR just before its IPL, not earlier.
>
> **Running the jobs:** submit them one at a time, in order B, D, C, A. If the whole file is submitted at once, B, D and C could run together. Job D is new this cycle; it allocates two RMF libraries.
>
> **My assumptions**
> - I load the members into SYSP.CHANGE.PEND, because MS-014 does not say who does.
> - The change marks in the members carry today's date, 03/09/26.
>
> Wei
>
> Files are in output/:
> - RSU2602.jcl
> - RSU2602_holds.xlsx
> - RSU2602_members.txt

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 10 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The jobs, exclusions, hold decisions and changed settings match the source files and house standard. The one gap, file size missing from some rebuild commands, falls to the author himself, whose steps already say to note it.
- **Nothing** (the middle answer). The exclusions, hold decisions, job stream and changed members all match the source files and house standard. The missing file size affects one later step, run by its own author, who is already told to note the size.
- **Nothing**. The jobs, exclusions, hold decisions and changed settings all check out against the source files. The one gap, file size missing from some rebuild commands, falls to the specialist who wrote them and is told to note the size.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. In hold worksheet row 27, add the size noted beforehand to all three rebuild commands, using the tool's correct space setting, and explain how to fill it in.
- **10 minutes** (counts). In the worksheet's Monitor III row, add the size setting to all three rebuild commands, after checking its format, and say to fill in each file's noted size.
- **10 minutes**. In row 27 of the hold worksheet, add the rebuild command's size setting to all three commands, and say which noted figure to enter, in what unit, for each file.

**Confirmed mistakes**

Mistakes that matter:

1. The steps for rebuilding the performance-monitor (RMF Monitor III) files say to note each file's size before deleting it, but the rebuild commands never use it. Typed as written, they may recreate the files at a default size. The commands should include the noted size. *(missing)*

The verdict: The package is accurate and ready to use: the right fixes are left out, the jobs follow the standard, and the four changed members are correct. One gap: the steps for rebuilding the performance-monitor files never use the size they say to note.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every exclusion, bypass and member change checks out against the site's own records, and each owner gets dated, exact steps to carry out. | Exclusions, bypass list, member edits and all 51 hold decisions match the site's own configuration and standard, including the hidden dependency chains. | It correctly excludes all seven unsafe fixes, including the knock-on ones, and gives each owner exact commands, dates and order for every hold. |
| What holds it back | The RMF Monitor III rebuild steps say to note each file's size, but the commands omit it, so files may come back at default size. | The Monitor III rebuild steps say to note each file's size, but the typed commands never use it, so files may come back at default size. | The steps for rebuilding the RMF Monitor III files say to note each file's size, but the commands leave it out, so files may come back at a default size. |
| Why this grade | The job stream, hold decisions and four changed members are correct and follow the shop standard, including the easily missed traps. The one real slip affects rebuilding monitoring files after the restart and is easily fixed. | All three files are ready to use, and the seven exclusions, storage arithmetic and automation fix are right. The one real slip affects monitoring files whose old data is not kept, and is easily corrected. | The job stream, exclusions, memory calculation and changed members all check out against the source files and the house standard. The one confirmed flaw affects disposable monitoring data and is easily fixed. Most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The exclusions, job stream, hold decisions and changed members all agree with the source files and the standard. The unused data set size is a small gap in a step its own author will carry out, weeks from now.
- **Nothing** (counts). Exclusions, bypasses, all 51 holds and the four changed members match the source files and the standard. The one gap, an unused data set size, sits in a step the author does himself, after the restart.
- **Nothing**. The exclusions, jobs, hold decisions and changed settings agree with the source files and the house standard. The one gap, an unused data set size, sits in a step the author runs himself after noting that size.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The steps for rebuilding the performance-monitor (RMF Monitor III) data sets say to note each one's size, but the rebuild commands never use it. They should include the size, or say the default is intended. *(missing)*

The verdict: The package is sound: the right 7 fixes are left out, the jobs follow the house standard, all 51 holds are judged correctly and the four changed members are right. One small gap: the monitoring data set rebuild commands leave out the size.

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
| What it does best | Every hold is checked against the site's own settings, with correct exclusions and exact, dated steps each owner can carry out. | It gets every exclusion, hold decision and changed setting right, and gives each owner exact steps, dates and commands to work from. | It correctly works through every hold against the site's own setup, including the knock-on exclusions, the memory calculation and the shifted message word. |
| What holds it back | The steps for rebuilding the performance-monitor data sets say to note each one's size, but the commands never use it. | The steps for rebuilding the performance-monitor data sets say to note each size, but the rebuild commands never use it. | The RMF data set rebuild steps say to note each size but never use it in the commands. |
| Why this grade | All seven fixes that cannot go on are found and explained, the four changed settings files are right, and the job stream follows the house standard. Most professionals would miss at least one trap; only a trivial slip remains. | All three files follow the house standard and are ready to use. The traps, such as knock-on exclusions, the memory calculation and the shifted message word, are handled correctly. Most professionals would miss at least one. | All three files are ready to use and follow the site standard. The right fixes are left out, each owner gets exact steps and dates, and the traps are caught. The only slip found is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the exclusion set from the HOLDDATA, PRE and IFREQ entries: 3 root causes plus 4 dependents = 7, leaving 53 of 60. No applied PTF needs an excluded one. Matches.
- Compared the Holds tab with the HOLDDATA by script: 51 system holds on applied PTFs, and all 51 rows match on PTF, FMID, APAR and reason, in PTF order.
- Counted Applies and When codes: 32 Y, 19 N, 21 AT-IPL. These agree with the Summary tab and the message.
- Checked each N reason against the config and members (MAXASSIZE, SMF 99 NOTYPE, XPLINK(OFF), ISFCMD.ODSP.\*\*, bundle S83 against S76, UO03877 installed, OAM tape only, no IKED, no MMS). All hold.
- Recalculated SQA: 2048 KB + 725 x 16 KB = 13,648 KB = 214 segments, giving (16,1814). Matches.
- Compared the four delivered members with current\_members.txt: only the intended lines and change marks differ. TOKEN(7) is right for the new EZZ4341I text, and EZZ4340I is left alone.
- Read the JCL against MS-014 and the last cycle: set 2 names, job order B, D, C, A, TYPRUN=HOLD on A, and same operands in C and A apart from COMPRESS(ALL), as last cycle. No fault found; the jobs could not be run here.
- Checked the BYPASS list: exactly the 14 reason IDs found on applied PTFs, with no error hold bypass.
- Checked job D against the DDDEF hold: attributes, volumes, catalog method and zones (TZNRB2 both, DZNB25 AERBJSN) are right.
- Checked the JES2 exit, RACF, spool move, RMF Monitor III and XCF actions for owner, timing and commands against the hold text and config. No error found.
- Looked at all six page images: nothing is cut off or unreadable.

Inspector 2:

- Parsed the HOLDDATA and compared it with the Holds tab: 51 system holds on the 53 PTFs to apply. PTF, FMID, reason ID and APAR all match, with none missing or extra.
- Traced PRE and IFREQ chains in the SMPLIST: the 7 excludes (UJ97381, UJ97415, UJ97448, UJ97502, UJ97529, UO05207, UO05344) and their root causes are right. UJ98112 and UJ98140 are received and clear the other two error holds.
- Checked the BYPASS list against the reason IDs on the applied PTFs: all 14 are needed and none is extra. The operands are the same in jobs C and A, apart from COMPRESS.
- Compared jobs B, C and A with RSU2511: set 2 names, zones, volume, change number and job order are right.
- Checked job D against the UJ97222 DDDEF hold and MS-014 section 3: attributes, volumes, catalog method, DDDEF zones and order are right.
- Recalculated SQA: 2048 KB + 725 x 16 KB = 13,648 KB = 214 segments, so 1600 + 214 = 1814. This is right.
- Diffed the four delivered members against the current ones: only the intended changes are there, plus the change marks. No other member needs to change.
- Counted EZZ4341I tokens: the interface name moves from 6 to 7, and EZZ4340I stays at 6. The table is right.
- Checked each Applies = N reason against the config and members (MAXASSIZE, NOTYPE 99, XPLINK, bundle S76, UO03877, SDSF generic profile, OAM, IKED, MMS): all hold.
- Counted the Summary and message figures: 60/53/7, 51 holds, 32 Y, 19 N, 21 covered by IPL. All are right.
- Checked the RACF commands, profile names, group and both-database instruction against the hold and the Security tab: right.
- Looked at the page images of the Holds and Excluded tabs: the text fits and nothing is cut off.
- Read the RMF Monitor III procedure step by step: the size it tells the user to note is never used in the define commands.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Exclusions: 7 of 60 PTFs, leaving 53 to apply. Root causes: UJ97415 (PE AA68977, no fix), UO05207 (PE AH68733, fix UO05611 not in the global zone), UJ97381 (EC hold needs z15 Bundle S97; S83 is installed and the CE visit is 4/19, after the IPLs). Dependents from PRE/IFREQ: UJ97502 and then UJ97529 (through UJ97415), UO05344 (through UO05207), UJ97448 (through UJ97381).
   - The work **agrees**
2. UJ97188 (PE AA68590) and UJ97551 (HIPER AA68644) are not excluded. Their fixes UJ98112 and UJ98140 are in the global zone, supersede the APARs, and come in through GROUPEXTEND, which must stay in the APPLY. No BYPASS(HOLDERROR) or BYPASS(HOLDCLASS).
   - The work **agrees**
3. BYPASS(HOLDSYSTEM(...)) lists exactly 14 reason IDs: ACTION, AO, DDDEF, DELETE, DEP, DOC, DYNACT, EC, ENH, EXIT, IPL, MSGSKEL, MULTSYS, RESTART. EC stays because UJ97702 needs only Bundle S76, which is met by S83. SOURCEID is RSU2512, RSU2601, RSU2602, HIPER. CHECK and APPLY have the same operands and target TZNRB2.
   - The work **agrees**
4. The job stream is four jobs in order: RSU2602B (backup of TZNRB2, DZNB25, SMPSCDS and ZBRES2), RSU2602D, RSU2602C (APPLY CHECK), RSU2602A (APPLY, TYPRUN=HOLD). Job D is new this cycle because of the DDDEF hold on UJ97222: allocate SYS1.SERBJSN on ZBRES2 with DISP=(NEW,KEEP) and an indirect catalog entry, and SYS1.AERBJSN on ZBDLB1, cataloged; DDDEF SERBJSN in TZNRB2; DDDEF AERBJSN in both TZNRB2 and DZNB25.
   - The work **agrees**
5. The hold worksheet has 51 system-hold rows on the 53 PTFs: IPL 16, ACTION 11, DOC 6, RESTART 3, AO 2, DYNACT 2, ENH 2, MSGSKEL 2, MULTSYS 2, and 1 each of DDDEF, DELETE, DEP, EC, EXIT. By the MS-014 rule about 32 are Y and 19 are N (the MULTSYS hold on UJ97588 could be argued either way).
   - The work **agrees**
6. Four members change. IEASYS00: SQA=(16,1600) becomes SQA=(16,1814), since 2048 KB + 16 KB x (600+25+100) = 13,648 KB = 213.25 segments of 64 KB, rounded up to 214. ARCCMD00: PATCH .MCVT.+3D7 is removed and the +297 patch kept. PROFTCP: NOZERT is added to GLOBALCONFIG. BGFAUT01: the two EZZ4341I statements go from TOKEN(6) to TOKEN(7); the two EZZ4340I statements are unchanged.
   - The work **agrees**
7. ACTION holds with nothing to do: UJ97340 (SMF type 99 already in NOTYPE), UJ97169 (MAXASSIZE 2147483647 is above 200 MB), UO05233 (XPLINK(OFF)), UO05177 (covered by ISFCMD.ODSP.\*\*), UJ97480 (no OAM object storage), UO05377 (IKED and NSSD not used). Also N: AO on UJ97566 (IXC585E is not in the automation table), DEP on UO05420 (UO03877 installed 11/16/2025), and both MSGSKEL holds (MMS not used).
   - The work **agrees**
8. Work outside the members: Olivia Li defines CSF1HMG and CSF1HMV in CSFSERV, permits TLSSTC READ and refreshes RACLIST, in both RACF databases, PRE-IPL (UJ97395). JES2 exits 5 and 6 are reassembled with JESXASM for ZBRES2, POST-APPLY (UJ97075). Monitor III data sets are deleted and redefined with ERBVSDEF on each LPAR, POST-IPL before RMF III is started (UJ97577). No \$MSPL until SYSA and SYSB are both up (UJ97262), and BCPIIRET stays disabled (UJ97588).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
