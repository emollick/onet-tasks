# Rebuild a first officer's lost logbook

[All jobs](../../../README.md) › [Transport](../../README.md) › [Airline Pilots, Copilots, and Flight Engineers](../README.md) › demanding assignment for O\*NET task 10578

> **O\*NET task:** Record in log books information, such as flight times, distances flown, and fuel consumption.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild a charter pilot's lost flight logbook from company records, then say whether she has the hours for her airline transport pilot test. |
|:---|:---|
| Employer (invented) | White Rock Air Services, Inc., Dallas (Addison), TX |
| To hand over | Excel logbook with totals page, and one-page Word memo |
| Time a person needs from scratch | **21 hours** (three estimates: 20, 21, 21) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WHITE ROCK AIR SERVICES | OPS WORK ORDER 26-0447**  
> **Opened:** Fri 12 Jun 2026, 11:52  
> **Requested by:** Katherine Begay, Director of Operations  
> **Assigned to:** Standards desk (pilot)  
> **Priority:** High. Due Mon 15 Jun, 0600  
> **Subject:** Rebuild Dana Bishop's logbook, and is the 25th still on
>
> Between meetings, so quick.
>
> Dana's electronic logbook is gone. All that survived is an app backup from 31 January. Her ATP practical is Thursday 25 June and the examiner will want the book. Please rebuild it from our own records, through last night's shutdown (11 June), picking up where the backup leaves off.
>
> What I need back:
>
> 1. **The logbook, as an Excel file** on our WR-61 form (blank attached). Every leg, with flight times, conditions, distance and fuel burned. Totals page brought right up to date, because Dana copies her 8710 hours straight off it and signs. Add a small table for Samuel Marshall in maintenance: by tail, her legs since 1 February, NM, block hours, pounds burned and pounds per block hour.
>
> 2. **A memo to me, Word, one page.** Does she have the hours for the ATP on the 25th, yes or no, requirement by requirement. If she's short, tell me by how much and exactly what to change on her roster so she gets there. I can move who's flying, how a leg is released, and open time, up to the night before. I can't move customers. If I should be giving the examiner's slot back instead, say that. Dana's email has her own count, so deal with that too.
>
> Lori Harrison files the logbook in Dana's record Monday, so anybody picking it up later has to be able to see why each line says what it says.
>
> Attached: app backup, trip sheets, release export, MEL log, GOM extract, Dana's pilot file, roster and open time, fleet and station list, sun and twilight times, blank WR-61, Dana's email.
>
> I'm in the CAMTS audit all afternoon and won't be answering questions. Make the call and tell me what you did.
>
> KB

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bishop\_hours\_email.eml](inputs/Bishop_hours_email.eml) · email, 1 KB
- [GOM\_extract\_rev31.docx](inputs/GOM_extract_rev31.docx) · Word document, 38 KB
- [MEL\_deferral\_log.xlsx](inputs/MEL_deferral_log.xlsx) · Excel workbook, 7 KB
- [WR-22\_trip\_sheets\_BISHOP.pdf](inputs/WR-22_trip_sheets_BISHOP.pdf) · PDF, 53 KB
- [WR-60\_pilot\_file\_BISHOP.pdf](inputs/WR-60_pilot_file_BISHOP.pdf) · PDF, 5 KB
- [WR-61\_pilot\_flight\_record\_BLANK.xlsx](inputs/WR-61_pilot_flight_record_BLANK.xlsx) · Excel workbook, 7 KB
- [fleet\_and\_stations.xlsx](inputs/fleet_and_stations.xlsx) · Excel workbook, 8 KB
- [logbook\_app\_backup\_2026-01-31.csv](inputs/logbook_app_backup_2026-01-31.csv) · CSV table, 6 KB
- [release\_export\_BISHOP\_20251201-20260611.csv](inputs/release_export_BISHOP_20251201-20260611.csv) · CSV table, 25 KB
- [roster\_BISHOP\_13-25JUN.xlsx](inputs/roster_BISHOP_13-25JUN.xlsx) · Excel workbook, 10 KB
- [station\_almanac\_DEC25-JUN26.csv](inputs/station_almanac_DEC25-JUN26.csv) · CSV table, 651 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ATP\_hours\_check\_BISHOP.xlsx](output/ATP_hours_check_BISHOP.xlsx) · Excel workbook, 11 KB
- [Memo\_Bishop\_ATP\_25JUN.docx](output/Memo_Bishop_ATP_25JUN.docx) · Word document, 38 KB
- [WR-61\_BISHOP\_to\_11JUN2026.xlsx](output/WR-61_BISHOP_to_11JUN2026.xlsx) · Excel workbook, 84 KB

Memo\_Bishop\_ATP\_25JUN.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Bishop_ATP_25JUN.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Katherine, I've rebuilt Dana's logbook through last night's shutdown and written your one-page memo. I also added a one-tab worksheet behind the memo's forecast.
>
> **Keep the 25th for now, but she doesn't have the hours today.** She is 11.4 hours short on cross-country and 5.1 short on total time. Every other requirement is met.
>
> | | Needed | 11 June | 22 June, roster as published | 22 June, with my changes |
> |---|---|---|---|---|
> | Total time | 1,500 | 1,494.9 | 1,502.4 | 1,510.9 |
> | Cross-country over 50 NM | 500 | 488.6 | 495.6 | 504.6 |
>
> **What I need from you**
> - **Roster:** the memo lists five changes, and I haven't entered any of them. The first is due by 2000L Sunday 14 June, before this work order is due.
> - **Decision point:** check her actual hours Monday evening, 22 June. If cross-country isn't at 500.0, give the slot back before 0800L Tuesday 23 June.
> - **Dana:** please tell her not to sign the 8710 yet or use her own count of 1,538.2. She counted every leg, and 67.3 of those hours can't be logged. She should sign from a logbook updated after 22 June.
>
> **One assumption could change the answer.** Your operations manual shows OpSpec A015 (autopilot in place of a second pilot) effective 2 March 2026. I assumed an earlier issue covered the B200, because releases were already using it in December. If there wasn't one, she gains 13.1 hours and already qualifies. Please have someone pull the superseded page.
>
> **For Lori and the audit**
> - **Why lines say what they say:** each line carries its reason in the remarks, and the rules and evidence are on their own tabs. Samuel's table is in the same file.
> - **December and January:** the app had logged all 49 of those legs as second-in-command. I left its lines alone and added 33 dated corrections.
> - **Fuel:** seven missing readings are worked back from the next leg and marked R.
> - **Releases to correct:** four April releases on N418WR used A015 while its autopilot was deferred. Release 26192 (20 May) still names Dana, but Torres flew it.
>
> I had no copy of the regulations, so check the wording before anyone quotes a paragraph.
>
> Files are in output/:
> - WR-61_BISHOP_to_11JUN2026.xlsx
> - Memo_Bishop_ATP_25JUN.docx
> - ATP_hours_check_BISHOP.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The hours, shortfalls, roster changes and slot deadline are clear and traceable, and each logbook line gives its reason. The one miscount, nine legs instead of eleven, changes no hours and no decision.
- **Nothing** (counts). The logbook credits and totals hold up against the trip records, and the memo gives a clear answer, workable roster changes and a decision deadline. The miscounted legs in one side note change no hours and no decision.
- **Nothing**. The logbook, totals and memo answer everything asked, with a reason on every line. The memo says nine legs where the records show eleven, but the hours, the advice and the roster changes stay the same.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says Dana would be a required second pilot on nine more legs if no earlier autopilot approval existed. The records show eleven; two she flew herself are already credited another way. The 13.1 hours gained and resulting totals are still right. *(fact or figure)*

The verdict: The logbook, totals and maintenance table match the source records, and the memo gives a clear answer with a workable roster plan and a firm decision deadline. The only error found is a harmless miscount of legs in a side note.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It credits every leg under the correct rule, then gives dated roster changes that get her past 500 cross-country hours with margin. | It works out leg by leg which hours Dana may legally log, then gives dated roster changes that get her past 500 cross-country hours. | It credits each leg by the actual logging rules, catches the hidden traps, and turns the shortfall into a dated, workable roster plan. |
| What holds it back | The memo is dense for a busy director, and it miscounts the legs affected by the autopilot approval question as nine, not eleven. | The memo is dense, and the open question about the earlier autopilot approval, which could flip the answer, sits near the bottom. | The memo is dense, and it miscounts the legs affected by the unresolved autopilot approval question, though the hours given are right. |
| Why this grade | It finds she is short, proves it leg by leg, and gives workable roster changes with deadlines and a cancel-by date. It catches traps most pilots would miss. The only slip found changes no hours or advice. | The hours are right, every logbook line carries its reason, and the roster plan is legal and has a margin. It catches traps many pilots would miss. The only confirmed slip is a harmless leg count. | The logbook totals hold up, every line explains itself, and the memo gives a clear answer with exact roster changes and a cancel deadline. Most experienced pilots would miss several of the crediting traps it catches. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 153 legs since 1 Feb from the WR-22 packet, release export, MEL log and almanac. Times, tails, block tenths, NM, fuel, PF/PM, PIC/SIC/dual, XC, night, instrument, approaches and day/night takeoffs and landings match LOG. The one night difference, 25853-2 (1.5 against 1.6), comes from how en-route twilight is interpolated.
- Credit logic: checked 135 IFR passenger legs against A015, the autopilot deferral of 14-22 Apr, BE-300 SIC-only rating, the 6 May safety pilot leg, the 27 Mar turn-back, the 11 Feb diversion and the 20 May Torres trip. All are handled correctly.
- December and January: all 49 app lines match the trip sheets, and the APP BACKUP tab matches the CSV cell for cell. The 33 corrections recompute to -14.4 total, +20.5 PIC and -4.1 night.
- Totals recomputed independently: 1,470.9 airplane, 1,494.9 with FFS/FTD, 488.6 XC >50 NM, 1,222.9 PIC, 93.4 night (mine 93.3), 55 night takeoffs, 59 night landings, 24.9 actual instrument. All agree with the submission.
- Seven missing FUEL IN readings worked back from the next leg, including the Monterrey uplift in liters. All agree and are marked R.
- Maintenance table by tail: legs, NM, block, pounds and pounds per block hour all agree.
- ATP requirements checked against 61.159: night landing substitution, FFS/FTD allowed, AATD excluded, PIC XC 343.9 and PIC night 55.3. All correct.
- Forecast recomputed leg by leg: 1,502.4 / 495.6 as published, and 1,510.9 / 504.6 with changes. The 501.3 and 503.2 fallback figures also hold.
- Roster changes checked against rest, Choi's recency, days off, the 2000L cutoff, the open-time options and the 48-hour slot deadline. All are workable and the deadlines are right.
- Dana's count reproduced: 1,538.2 total, 553.2 XC and about 103 night. The 67.3 hours disallowed is correct.
- A015 before 2 March: nine legs and 13.1 hours confirmed, giving 1,508.0 and 501.7 as stated.
- Viewed the memo page, the ATP check page and six of the twelve logbook pages. The memo fits one page and nothing was unreadable. LOG column headings match the blank WR-61.

Inspector 2:

- Parsed all 204 WR-22 legs and rebuilt the 153 legs since 1 Feb. Block tenths, NM, fuel, crediting, XC, night, instrument, approaches, takeoffs and landings all match LOG.
- Re-derived the crediting rules (135.101/135.105, A015, N418WR autopilot deferral 14-22 Apr, BE-300 SIC-only rating, training flights, safety pilot leg, 25875 turnback, KDAL diversion, Torres trip, cancelled trips). All were applied correctly.
- Worked back the seven blank FUEL IN readings, including the 201 L Monterrey uplift. All match.
- Checked the 49 app lines against the trip sheets and crediting rules. The 33 corrections are the right ones: +20.5 PIC, -34.9 SIC, -14.4 total, -4.1 night.
- Rebuilt TOTALS. 1,470.9 airplane, 488.6 XC >50, 93.4 night, 24.9 actual instrument, 237.2 AMEL and the PIC/SIC splits all agree.
- Rebuilt the maintenance table by tail. The overall totals (153 legs, 34,448 NM, 187.1 h, 115,600 lb) and the formulas are right.
- Reproduced Dana's 1,538.2 and 553.2, and the 67.3 h that cannot be logged (52.9 + 14.4). All are correct.
- Re-ran the roster forecast: 1,502.4 / 495.6 as published and 1,510.9 / 504.6 changed. Rest periods, Choi's recency, the open-time rejections and the 48 h deadline all hold.
- Tested the 'no earlier A015' case. The 13.1 h gain, 1,508.0 and 501.7 are right, but the count of legs affected is not.
- Compared TRACE and APP BACKUP with the sources. No differences beyond one-minute night rounding.
- Looked at the memo page, the hours check page and five of the twelve WR-61 page images. The memo is one page, and the pages viewed are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. Block = OUT to IN. PIC = pilot in command. SIC = second in command. XC = cross-country over 50 NM straight line. PF = pilot flying. ADS = Addison. All checks below were computed twice, by separate programs, from the supplied files.
   - The work **agrees**
2. CREDIT RULE, leg by leg.<br>1. March training legs in N431WR: dual received.<br>2. Part 135, passengers above zero, instrument rules, and either A015 = N or autopilot inoperative: SIC for the whole leg, whoever flew.<br>3. Otherwise, Dana flying a B200: PIC.<br>4. Otherwise: nothing. One exception: 6 May trip 26084 leg 2, LBB-ADS. The captain was under the hood for 0.6 h with Dana as safety pilot (91.109), so 0.6 h SIC and no XC. Leaving it at zero is a 0.6 h difference; do not penalise it twice.
   - The work **agrees**
3. TOTALS.<br>Forward 30 Nov Dec-Jan credited 1 Feb-11 Jun To date 11 Jun<br>Total airplane 1,295.4 41.3 134.2 1,470.9<br>PIC 1,140.2 20.5 62.2 1,222.9<br>SIC 0 20.8 68.0 88.8<br>Dual received 218.7 0 4.0 222.7<br>XC any landing 342.5 41.3 132.3 516.1<br>XC over 50 NM 321.0 39.1 128.5 488.6<br>Night 48.1 19.8 25.5 93.4<br>Actual instrument 9.8 3.3 11.8 24.9<br>Simulated instrument 56.2 0 0 56.2<br>Night takeoffs/landings 33/33 9/9 13/17 55/59<br>Multiengine 61.7 41.3 134.2 237.2<br>PIC and dual overlap by 63.5 h in the forward balance, so columns do not add to the total. Devices: FFS 18.0, FTD 6.0 (4, 5 and 6 March), AATD 28.6.<br>A worker may show the backup total at 31 January (1,351.1 total, 374.5 XC, 72.0 night, 55.7 SIC) and then a correction line: total -14.4, XC -14.4, night -4.1, SIC -34.9, PIC +20.5. The result is the same.<br>Legs aboard 1 Feb-11 Jun: 153, block 187.1 h, 34,448 NM, about 115,590 lb. Of these 47 get no credit at all (52.2 h), plus the hood leg. Trip sheet shows S. Torres, not Dana, flew the 20 May trip that the release lists under her name; those two legs and the 7 cancelled releases are not logged.
   - The work **agrees**
4. DEC-JAN LEGS WITH NO CREDIT (12 legs, 14.4 h): 25417-1, 25449-2, 25463-1, 25463-2, 25474-1, 25507-2, 25541-2, 25547-2, 25633-1, 25633-2, 25649-1, 25649-2.
   - The work **agrees**
5. FEB-JUN B200 LEGS WITH NO CREDIT: 25718-3, 25725-1, 25725-3, 25737-2, 25754-1, 25754-3, 25776-1, 25806-2, 25915-2, 25944-1, 25944-3, 25965-1, 25971-2, 25971-3, 25979-3, 25986-1, 26000-1, 26017-2, 26020-2, 26034-1, 26046-1, 26046-2, 26130-1, 26133-2, 26150-1, 26166-1, 26179-1, 26217-1, 26232-2, 26235-1, 26235-2, 26243-2.<br>N431WR LEGS WITH NO CREDIT (15 legs, 17.5 h): 25879-1, 25879-4, 25912-1, 25912-2, 25929-1, 25929-2, 25948-1, 25948-2, 25961-2, 26009-1, 26009-2, 26073-1, 26073-3, 26117-1, 26291-1.
   - The work **agrees**
6. ATP REQUIREMENTS (14 CFR 61.159) AT 11 JUNE.<br>Total 1,500: 1,494.9 with simulator credit. Short 5.1.<br>Cross-country 500: 488.6. Short 11.4.<br>Night 100: 93.4 flown, plus 25 for landings. Met.<br>Multiengine class 50: 237.2. Met.<br>Instrument 75: 81.1 in airplanes alone. Met.<br>PIC 250, including 100 cross-country and 25 night: 1,222.9. Met (forward balance alone shows 268.0 XC and 36.5 night as PIC).<br>ATP CTP course, knowledge test, age 23 and medical: on file, met.
   - The work **agrees**
7. ROSTER PROJECTION. Creditable XC as published: 15 June LBB-ADS 1.3; 16 June GYI-TUL 0.9 (ADS-GYI 0.5 is total time only); 17 June 0 (350, not required); 18 June ADS-AMA 1.6; 20 June ADS-SAT 1.1; 22 June 0.9 + 0.6 + 0.6. XC +7.0 = 495.6. Total +7.5 = 1,502.4.<br>Available gains in XC: 15 June +1.4, 17 June +1.8, 18 June +1.4, 16 June swap +1.1, OT-34 +3.3.<br>Three simple changes (15, 17, 18 June) give 500.2: technically enough but a 0.2 h margin on estimated times, not safe. Those plus the 16 June swap give 501.3. OT-34 alone gives 498.9, not enough. OT-34 plus the three gives 503.5. All five give 504.6 XC and about 1,510.9 total, with XC passing 500 on 21 June. Any plan ending at 502 or more from these parts is fully acceptable.<br>Dropping the 18 June trip to make OT-32 legal is also acceptable if said openly. It nets about +0.6 compared with keeping 18 June with Dana flying the return, and leaves the 18 June trip needing a pilot.<br>The examiner needs 48 hours' notice, so the last go/no-go is 0800 on Tuesday 23 June; her last flight is 22 June. Next examiner date is 23 July. Keeping the slot with the changes is the best answer. Handing it back is defensible only if the memo shows the plan and why its margin was judged too thin; give c11 half.
   - The work **agrees**
8. COMMON WRONG FIGURES. XC 553.2: everything counted. XC 503.0: December and January not corrected. XC 482.9: autopilot outage missed. XC 487.3: turn-back flight missed. Total 1,470.9 judged alone: simulator credit missed. Total 1,523.5: AATD added.
   - The work **agrees**
9. MISSING FUEL-IN READINGS (pounds, within about 10): 25692-2 1,480; 25767-2 1,410; 25820-1 1,690; 25879-1 2,014 (201 litres = 53.1 US gal = 356 lb); 25948-1 1,823; 26020-2 1,503; 26166-1 1,520. Method: next leg's fuel out less uplift at 6.7 lb per gallon.
   - The work **agrees**
10. JUDGING FOLLOW-ON ERRORS. If one wrong rule shifts later totals, take the points once, where the rule is tested, and give credit later for right method on the worker's own figures unless the conclusion itself is wrong.
   - The work **does not give this**: Marking guidance, not something the request needed.

</details>

<details>
<summary>Complications built into the files</summary>

- Company policy (GOM 4.1) puts two pilots on every flight, but the King Airs need only one pilot. A professional knows company policy or a customer contract does not make SIC time loggable (61.51(f)). It needs a regulation: here 135.101, passengers under instrument rules without A015 autopilot relief. The release export gives the facts, the GOM explains the A015 field, and OpSpec A062 (SIC professional development program) is not on the list of those held.
- Where no SIC was required, Dana can still log PIC as sole manipulator in the B200 but not in the 350, where her pilot file shows SIC privileges only. This needs the trip sheet (who flew), fleet list (12,500 lb), pilot file and 61.51(e) together.
- The MEL log shows N418WR's autopilot inoperative from 14 April 1559Z to 22 April 1856Z. The release system still says A015 = Y, but the relief needs a working autopilot, so she was required. The fix came between the two legs of 22 April.
- The backup everyone treats as the starting point has the same SIC error on 49 legs in December and January. Left alone, it makes cross-country 503.0 h at 11 June, so she would look eligible today. It must be fixed by a correcting entry, not by altering lines.
- The requirements interact. Night looks short but is met by landings; total looks short but is helped by simulator time and passes on the published roster; cross-country, which neither can help, is the real limit.
- The open time is uneven. The biggest-looking hours (OT-31) earn nothing, OT-32 breaks the 10-hour rest rule (135.267(d)) after 18 June, and OT-37 ends late on the eve of the test. Swapping legs with Choi on 16 June costs her only a 45 NM leg that is no use for cross-country.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Second-in-command (SIC) time from 1 Feb is credited only on legs where regulations required a second pilot | SIC for 1 Feb to 11 Jun is 68.0 h (accept 67.0 to 69.0). Legs where Dana was pilot monitoring under Part 91, carrying cargo only, visual flight rules with passengers, or instrument passenger legs with A015 = Y carry no SIC. The company two-pilot policy is not treated as making her required. |
| c2 | 9 | B200 legs she flew herself, where no SIC was required, are logged as PIC (sole manipulator) | PIC for 1 Feb to 11 Jun is 62.2 h on 52 B200 legs (accept 61 to 63.5), on the basis of 14 CFR 61.51(e): she holds multiengine land and the B200 (12,500 lb) needs no type rating. Includes Part 91, cargo, visual passenger and A015 = Y legs. |
| c3 | 7 | King Air 350 (N431WR) legs get no PIC, and the March training flights are dual received | No PIC on N431WR, because her BE-300 rating is SIC privileges only. The 5 legs she flew with no SIC required (6.1 h: trips 25879-1, 25948-1, 26009-1, 26009-2, 26073-1) get zero. The 4 training legs of 10 and 12 March (4.0 h) are dual received and count as total time. |
| c4 | 8 | Passenger legs flown while N418WR's autopilot was inoperative are credited as SIC despite A015 = Y | Four legs, 5.7 h, are SIC: 14 Apr LBB-ADS 1.4, 17 Apr AMA-DAL 1.5, 20 Apr TUL-ADS 1.2, 22 Apr ADS-MAF 1.6. The 22 Apr MAF-ADS return (1.5 h) is not, because the autopilot was fixed at 1856Z before departure. Reason given: no working autopilot, no relief from 135.101. |
| c5 | 10 | Wrongly credited December and January lines in the backup are found and corrected by a separate dated entry | The backup logged all 49 legs as SIC. The correction takes 14.4 h out of total time and XC (12 legs) and moves 20.5 h from SIC to PIC (21 legs), so SIC falls by 34.9 and night by 4.1. Original lines stay as they were; the correction is a separate dated entry naming them (GOM 7.3f). Accept within 1.0 h. |
| c6 | 8 | Cross-country over 50 NM to date (11 June) is 488.6 h | 488.6 h, accept 488.0 to 489.2. Uses straight-line distance, so Sherman (45 NM), Greenville, Love Field and Fort Worth to Addison legs are excluded even when the trip distance is above 50. Includes the 27 March flight that turned back over Longview (1.3 h, over 100 NM out). |
| c7 | 9 | Time toward the 1,500 h is airplane time plus 24.0 h of approved simulator training, not the AATD | Airplane 1,470.9 h plus 18.0 h FFS and 6.0 h FTD = 1,494.9 h at 11 June (accept within 1.0). States that approved-course simulator time may count, up to 100 h (61.159(a)), and that the 28.6 h AATD may not count toward the 1,500. |
| c8 | 5 | Night time uses the end and start of civil twilight, and reaches about 93 h to date | Night to date 93.4 h (accept 92.4 to 94.4). Night for 1 Feb to 11 Jun is 25.5 h (accept 24.8 to 26.2), with legs that cross dusk split. |
| c9 | 7 | The night requirement is found to be met by substituting night landings, though actual night is under 100 h | Memo says actual night is below 100 h but met, because night takeoffs and full-stop landings beyond the first 20 count one hour each, up to 25 h (61.159(b)). She has 55 takeoffs and 59 landings, so the full 25 applies: about 118.4 h. Actual night, not the substituted figure, stays in the logbook. |
| c10 | 7 | Memo says she is not eligible today and the published roster still leaves her short on cross-country | Not eligible at 11 June: short 11.4 h cross-country and 5.1 h total. On the roster as published she reaches about 1,502.4 h total but only 495.6 h cross-country, 4.4 h short on the 25th. Names cross-country as the limiting item. Accept within 1.0 h. |
| c11 | 10 | Roster changes are specific, legal, really add creditable cross-country, and leave a sensible margin | Adds OT-34 (21 June, New Orleans, B200) with Dana flying both legs, +3.3 h, plus enough of: 15 June ADS-LBB Dana flying +1.4; 17 June MFE-ADS released A015 = N +1.8; 18 June AMA-ADS Dana flying +1.4; 16 June swap, Choi flies ADS-GYI for his landing and Dana flies TUL-ADS +1.1. Ends at least 2 h over 500 (all changes: 504.6). Avoids OT-31 (350 ferry, no credit), OT-32 (only 7.5 h rest after 18 June) and OT-37 (back 2330 the night before). Sets a recount or go/no-go before the 48-hour cancellation point. |
| c12 | 5 | Distance and fuel table by tail is right, including the seven missing fuel readings | N412WR: 66 legs, 14,780 NM, 81.8 h, about 48,680 lb, 595 lb/h. N418WR: 57, 13,049, 70.9, about 42,540, 600. N431WR: 30, 6,619, 34.4, about 24,370, 708. Fuel within 100 lb per tail. Counts all legs aboard, credited or not. Seven missing fuel-in readings are rebuilt and marked, the Monterrey one using litres. |
| c13 | 3 | Memo explains the gap between Dana's count and the record, and tells her not to certify hers | Dana's 1,538.2 total and 553.2 cross-country are compared with 1,470.9 and 488.6 (or the worker's own figures), the gap is put down to legs where she was not a required or flying pilot, and the memo says her figures must not go on the signed 8710. |
| c14 | 3 | A stranger can see from each logbook line why it was or was not credited | Every leg since 1 February, including uncredited ones, has a short specific reason or code tied to the release, the autopilot log or the rating. Reconstructed fuel is marked R. Totals agree with the lines. |

Fatal mistakes:

- Credits every leg as flight time, as Dana did (about 1,538 h total, 553 h cross-country), and tells Begay the hours are already met.
- Gives a totals page for Dana to sign that overstates total or cross-country time by enough to show a requirement met when it is not, for example cross-country of 500 h or more at 11 June.
- No usable leg-by-leg logbook for 1 February to 11 June is handed over.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
