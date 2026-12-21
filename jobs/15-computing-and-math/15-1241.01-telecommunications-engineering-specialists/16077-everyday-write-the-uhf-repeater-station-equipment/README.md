# Write the UHF repeater station equipment standard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Telecommunications Engineering Specialists](../README.md) › everyday assignment for O\*NET task 16077

> **O\*NET task:** Document technical specifications and operating standards for telecommunications equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the technical specification and operating standard for a new digital two-way radio repeater station, including power and alarm settings for ten mill sites. |
|:---|:---|
| Employer (invented) | Bannock Ridge Wood Products, Inc., Boise, ID |
| To hand over | Word equipment standard (TS-RF-031 Rev A draft) with site settings and calculations appendices |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Direct message: Carolyn Jones → Ebony Lopez**  
> Thursday, July 16, 2026
>
> **Carolyn Jones** 9:52 AM  
> hi Ebony, between meetings so this is quick. need the NR-5500U station standard written. Board moved us up, Justin has it on the agenda Thursday 7/23
>
> **Carolyn Jones** 9:53 AM  
> Sharon gave us the number: TS-RF-031, "UHF DMR Repeater Station, 50 W". I need it by Tuesday noon so she can format check and get it out to the Board
>
> **Carolyn Jones** 9:55 AM  
> Word doc, one file, laid out the way TS-000 says. complete enough that they can sign it Thursday. Roy's crew, Luz and Matthew all work from it after that
>
> **Carolyn Jones** 9:56 AM  
> Appendix A matters most. ten Phase 1 sites, with the power setting, alarm watts and everything else filled in for each. Roy's crew sets the radios from that page and Luz loads her alarms from it
>
> **Carolyn Jones** 10:31 AM  
> sorry, back. it replaces 009 at the Phase 1 sites as each one cuts over. everything else stays on 009 for now
>
> **Carolyn Jones** 10:32 AM  
> you also need to pick the battery and charger models from the cut sheets, we never settled those. rest of the kit is what Roger tested
>
> **Carolyn Jones** 10:33 AM  
> everything's in the folder: TS-000, old 009, Norvane data sheet, cut sheets, Roger's bench and pilot results, Roy's site data, the FCC license extract, and the email thread with everyone's comments
>
> **Carolyn Jones** 10:34 AM  
> you're "prepared by", I'm owner, leave the approval line blank for Justin. gotta run

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NR-5500U\_bench\_and\_pilot\_results.xlsx](inputs/NR-5500U_bench_and_pilot_results.xlsx) · Excel workbook, 11 KB
- [Norvane\_NR-5500U\_datasheet.pdf](inputs/Norvane_NR-5500U_datasheet.pdf) · PDF, 43 KB
- [Phase1\_site\_data.xlsx](inputs/Phase1_site_data.xlsx) · Excel workbook, 7 KB
- [RE\_NR-5500\_station\_standard\_comments.eml](inputs/RE_NR-5500_station_standard_comments.eml) · email, 4 KB
- [Station\_component\_cut\_sheets.pdf](inputs/Station_component_cut_sheets.pdf) · PDF, 120 KB
- [TS-000\_RevD\_Rules\_for\_Equipment\_Standards.docx](inputs/TS-000_RevD_Rules_for_Equipment_Standards.docx) · Word document, 42 KB
- [TS-RF-009\_RevC\_UHF\_Analog\_Repeater\_Station.docx](inputs/TS-RF-009_RevC_UHF_Analog_Repeater_Station.docx) · Word document, 40 KB
- [ULS\_license\_extract\_2026-07-06.csv](inputs/ULS_license_extract_2026-07-06.csv) · CSV table, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TS-RF-031\_RevA\_DRAFT\_UHF\_DMR\_Repeater\_Station.docx](output/TS-RF-031_RevA_DRAFT_UHF_DMR_Repeater_Station.docx) · Word document, 59 KB

TS-RF-031\_RevA\_DRAFT\_UHF\_DMR\_Repeater\_Station.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TS-RF-031_RevA_DRAFT_UHF_DMR_Repeater_Station.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TS-RF-031_RevA_DRAFT_UHF_DMR_Repeater_Station.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carolyn, TS-RF-031 is written as one Word file, 15 pages, in the TS-000 section order. It's ready for Sharon's format check. The status line reads "Rev A – DRAFT for Board review". The approval line, effective date and revision date are blank.
>
> **Power settings (Appendix A, Table A-1)**
>
> | Site | Set, W | Held by |
> |---|---|---|
> | R01 Emmett | 32 | licensed ERP |
> | R02 Council | 35 | licensed ERP |
> | R03 Grangeville | 36 | licensed ERP |
> | R04 Orofino | 35 | licensed output |
> | R05 St. Maries | 22 | licensed ERP |
> | R06 Priest River | 24 | licensed ERP |
> | R07 Colville | 40 | 80% cap |
> | R08 Omak | 40 | 80% cap |
> | R09 John Day | 29 | licensed ERP |
> | R10 Lakeview | 25 | licensed ERP |
>
> Roy's crew and Luz can both work from that one landscape page. It also has the alarm watts, frequencies, color codes, radio IDs and talk groups for each site.
>
> **Battery and charger**
> - **Battery:** GV12-100. The station needs 70.3 Ah, and the next size down gives 66 Ah.
> - **Charger:** CP-1225R. The station needs 20 A and this gives 25 A. The 40 A model could exceed the battery's maximum charge current.
>
> **Before Thursday**
> 1. **Two parts I added:** the tested kit has no receive cable (duplexer to repeater) and no 20 A DC fuse or breaker. Both are needed, so I listed them by rating with no model. Please have Roy confirm them.
> 2. **Rack space:** the station takes 14U and weighs 152 lb, with the battery now in the rack. Nothing in the folder shows free rack space at the sites, so Roy or Matthew should check.
> 3. **Two alarm severities:** VSWR foldback and reference unlocked are set to Major, as you and Luz agreed. TS-000 doesn't cover them, so the Board should know this standard sets them.
>
> **What the Board may ask about**
> - **Lakeview:** it cuts over in analog and stays there until Ann says the FCC grant has posted. Its digital values are already in the table, shaded.
> - **Emmett:** the pilot repeater goes from 30 to 32 W, and its borrowed battery and charger have to be replaced by cutover on 08/18.
> - **Antenna safety distances:** 3 ft for RF-trained people and 6 ft for everyone else, replacing the old 4 ft. These are the calculated 2.6 and 5.9 ft, rounded up.
> - **Lockout before climbing:** I put it on the DC feed, because the battery keeps the transmitter running with AC off.
> - **MOP-RF-044:** the standard points to it for installation steps, and it isn't due out until 08/07.
>
> Files are in /work/output:
> - TS-RF-031_RevA_DRAFT_UHF_DMR_Repeater_Station.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every site's power and alarm figures recalculate correctly, and the battery and charger choices hold up. The one gap, not naming what sets the lower humidity limit, changes nothing anyone does; the table beside it shows it.
- **Nothing** (counts). Site power settings, alarm levels, and battery and charger choices agree with the source files and company rules. The one gap, not naming what sets the lower humidity limit, changes nobody's work, and the table shows it.
- **Nothing**. Power settings, alarm watts, and battery and charger choices were recalculated and match the rules and source files. The one gap, not naming what sets the lower humidity limit, changes nothing anyone does, and the table shows it.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Clause 4.4.1 does not say which equipment sets the 5% lower humidity limit, though the company's rules require the item behind each end to be named. It is the repeater and the NG-20 gateway; the limit itself is correct. *(missing)*

The verdict: The standard is ready for the Board: the power settings, alarm watts, battery and charger choices and license conditions all check out against the source files. Its only flaw is a harmless omission about which equipment sets the lower humidity limit.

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
| What it does best | Appendix A gives crew and alarm staff one correct, ready-to-enter row per site, with power, alarm watts and the Lakeview analog exception handled. | Appendix A gives every site correct power, alarm watts and radio settings on one page the crew and alarm desk can load directly. | One landscape page gives the crew and the alarm desk correct power and alarm watts for all ten sites, with the arithmetic shown behind them. |
| What holds it back | The environmental clause does not name which equipment sets the 5% lower humidity limit, a small miss against the company's own writing rules. | Clause 4.4.1 does not name the equipment behind the 5% lower humidity limit, a small breach of the company's own rules. | The environmental clause does not name which equipment sets the 5% lower humidity limit, as the company's rules require. |
| Why this grade | Every site setting, alarm value and battery choice follows the company's rules and checks out. It covers each colleague's request and catches practical traps, such as locking out battery power. The Board could sign it as it stands. | I recalculated the power settings and alarm watts for all ten sites and they match. Battery and charger choices are right, the license problem at Lakeview is handled, and the Board could sign it as it stands. | The site power and alarm figures are right, the battery and charger picks follow company rules, and everyone's comments are covered. The Board could sign it with one trivial wording fix; most professionals would leave more errors. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The power settings and alarm values for all ten sites match the license, site and test data when recalculated. The document follows the house layout, the battery and charger choices hold up, and the open points are clearly flagged.
- **Nothing** (counts). The site power settings, alarm values, frequencies and equipment choices agree with the source files and company rules. Every required section is there, open points are flagged honestly, and the Board can review and sign it.
- **Nothing**. The standard follows the house rules, and its site power settings, alarm values, and battery and charger choices agree with the source files. The added cable and fuse are sensible and openly flagged, so it can go to format check.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The standard is complete, follows the company's required layout, and gives correct power settings, alarm levels, battery and charger choices and safety distances for all ten sites. Checked against the source files, nothing in it was found to be wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | The one-page site table gives correct power, alarm watts and radio settings for all ten sites, each traceable to a worked calculation. | One landscape page gives correct power, alarm watts and radio settings for all ten sites, backed by worked calculations that follow the house rules. | Appendix A gives every site correct power and alarm watts on one landscape page, with the working shown so anyone can check it. |
| What holds it back | The receive cable and DC breaker are listed only by rating, so someone must still confirm those two parts before purchasing. | The receive cable and DC breaker are listed by rating only, so someone must still confirm actual parts before ordering. | The receive cable and DC breaker are listed only by rating, with no model, so purchasing needs Roy's confirmation before ordering. |
| Why this grade | Every site setting, battery and charger choice and safety distance checks out against the source files and house rules. It is ready to sign, and the cover message flags the few open points honestly. | The settings field crews and alarm staff will load are right for every site, the battery and charger choices are sound, the licensing trap at Lakeview is handled, and gaps are openly flagged before the Board signs. | It follows the company's rules closely, sets every site's power within its license, and picks the right battery and charger. It also catches missing parts and a lockout hazard most people would overlook. Ready for the Board. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed losses, net gain, power setting, ERP and one-watt-higher ERP for all ten sites from the license extract, site data, cut sheets and bench averages: every value in Tables A-1, A-2, B-2 and B-3 matches
- Recomputed acceptance minimum, forward Minor/Major and reflected Minor/Major watts for all ten sites: all match to one decimal
- Compared call signs, TX/RX frequencies, licensed output and ERP, expiry dates, antennas, heights, feedlines, lengths, color codes, radio IDs, talk groups and cutover dates with the inputs: all match, and Heppner (R11) is correctly left out
- Converted licensed antenna heights from metres to feet: they agree with the site data at all ten sites; the R10 elevation of 4,774 ft is right
- Battery sizing: 5.75 A, 46.0 Ah, 70.3 Ah required, GV12-100 (84 Ah to 1.85 V per cell) is the smallest that fits: correct
- Charger sizing: 20.0 A required, CP-1225R (25 A) is the correct choice and stays within the battery's 25 A charge limit
- Heat load: 154.5 W AC less 28.0 W RF = 126.6 W, 432 BTU/h: correct
- Rack space 14U and weight 152 lb: correct
- Environmental envelope, 0 to 50 °C, 5 to 90% humidity and 10,000 ft, with the limiting items named: correct
- DC, PA temperature and room temperature alarm points, LVD voltage, object names and severities checked against TS-000 5.4, the data sheet ranges and Luz's email: correct
- Acceptance and maintenance limits, Hz figures, dBm/µV conversions, duplexer-port sensitivity and float voltage table: correct
- RF exposure distances at 73.4 W ERP and 451.2375 MHz: 2.62 ft and 5.85 ft, rounded up to 3 ft and 6 ft: correct
- Common radio settings, firmware and kit compared with the accepted configuration: match
- Section order, title block, blank approval and effective date, source codes and exclusions checked against TS-000: nothing wrong that would matter
- Stakeholder requests (Ann, Matthew, Luz, Roy) traced to clauses: all covered, including R10 analog until grant, Line A, R04 crane lockout, depots and spares
- Rendered the Word file: 15 pages as the message says; Appendix A tables are readable, each on one landscape page, with no clipping or overlap
- Checked message.md figures and claims against the document and inputs: consistent

Inspector 2:

- Recalculated losses, net gain, power setting and ERP for all ten sites under TS-000 5.2 and 5.3: every Table A-1, A-2 and B-3 value matches (32, 35, 36, 35, 22, 24, 40, 40, 29, 25 W).
- Recalculated acceptance minimum, forward Minor/Major and reflected Minor/Major watts for all ten sites: all match to one decimal.
- Checked call signs, frequencies, licensed output and ERP, emissions, expiry dates, antenna heights, feedline, color codes, radio IDs, talk groups and cutover dates against the license extract and site data: all match, and canceled R11 is correctly left out.
- Recalculated battery sizing (70.3 Ah, so GV12-100) and charger sizing (20.0 A, so CP-1225R), including the battery's 25 A charge limit: correct.
- Recalculated heat load (127 W, 432 BTU/h), rack space (14U) and weight (152 lb): correct.
- Checked DC, PA and room temperature alarm thresholds, severities and object names against TS-000 5.4, the data sheet and the email thread: correct and within the settable ranges.
- Recalculated frequency error in Hz, sensitivity in dBm and µV at both ports, the float voltage table and the battery test limits: correct.
- Recalculated RF exposure distances at the highest ERP (R03, 73.4 W): 0.80 m and 1.78 m, correctly rounded up to 3 ft and 6 ft.
- Compared published specifications and common radio settings with the data sheet, cut sheets and accepted configuration: they match.
- Checked section order, title block, draft status, blank approval and effective date, scope wording and source codes against TS-000 and the brief: all present.
- Checked email requirements (Lakeview analog until grant, Line A, spares depots, crane lockout, MOP-RF-044 pointer, heat and rack data): all covered.
- Looked at the 14 page images supplied: no clipped, overlapping or unreadable content; the footer confirms 15 pages as the message says.
- Checked the claims in message.md against the document: they agree.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Complete and consistent: every site's power and alarm settings match the FCC license, bench results and company rules. The noted part confirmation, rack-space check and pending MOP are installation follow-ups, not document faults, so it is usable as it stands.
- **GPT-6.1 Terra (OpenAI): nothing**. The draft is complete for Board review, with site settings, calculations, equipment selections and cutover conditions in place. The remaining checks are identified for implementation.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Repeater output settings: R01 Emmett 32 W (ERP 58.6 of 60 W, set by ERP); R02 Council 35 W (ERP 34.4 of 35 W, set by ERP); R03 Grangeville 36 W (ERP 73.4 of 75 W, set by ERP); R04 Orofino 35 W (ERP 67.4 of 100 W, set by licensed output); R05 St. Maries 22 W (ERP 43.9 of 45 W, set by ERP); R06 Priest River 24 W (ERP 49.4 of 50 W, set by ERP); R07 Colville 40 W (ERP 70.8 of 100 W, set by 80% cap); R08 Omak 40 W (ERP 36.1 of 60 W, set by 80% cap); R09 John Day 29 W (ERP 29.5 of 30 W, set by ERP); R10 Lakeview 25 W (ERP 49.5 of 50 W, set by ERP). Highest whole watt meeting licensed ERP, licensed output and the 40 W cap (80% of 50 W). Losses: duplexer bench average 1.40 dB, jumpers 0.30 dB, arrestor 0.1 dB, feedline at 450 MHz (1.50 or 0.82 dB/100 ft) x length; antenna gain in dBd.
   - The work **agrees**
2. Alarm thresholds in watts, minor/major: R01 fwd 25.4/16.0, refl 1.3/3.6; R02 fwd 27.8/17.5, refl 1.4/3.9; R03 fwd 28.6/18.0, refl 1.4/4.0; R04 fwd 27.8/17.5, refl 1.4/3.9; R05 fwd 17.5/11.0, refl 0.9/2.4; R06 fwd 19.1/12.0, refl 1.0/2.7; R07 fwd 31.8/20.0, refl 1.6/4.4; R08 fwd 31.8/20.0, refl 1.6/4.4; R09 fwd 23.0/14.5, refl 1.2/3.2; R10 fwd 19.9/12.5, refl 1.0/2.8. Forward is the setting less 1.0 and 3.0 dB; reflected is 4.0% (VSWR 1.5:1) and 11.1% (2.0:1) of the setting. Rounding may differ by 0.1 W.
   - The work **agrees**
3. Battery: GV12-100. Design load 0.5 x 9.4 + 0.5 x 0.9 + 0.6 = 5.75 A; 8 h = 46.0 Ah; x 1.25 x 1.10 / 0.90 = 70.3 Ah, against 84 Ah at the 8 h rate to 1.85 V/cell (GV12-80 gives 66 Ah). Charger: CP-1225R, since 9.4 + 0.6 + 10 = 20.0 A is needed.
   - The work **agrees**
4. Common alarms: PA temperature 70 / 80 C; DC low 12.6 V minor, 11.7 V major, LVD 11.1 V critical; DC high 14.4 V major; AC fail minor; room temperature minor 5 and 45 C, major 0 and 50 C; fan, VSWR foldback and reference unlock major; two missed 5-minute polls (10 min) critical.
   - The work **agrees**
5. Station envelope 0 to +50 C (32 to 122 F): NG-20 sets the low end; NG-20, charger and battery set the high end. Humidity 5 to 90%, set by NG-20. Rack 14U and 152 lb: repeater 2U/33, duplexer 4U/24, charger 2U/14, NG-20 1U/4, SK-5 shelf 5U/9 with battery 68.
   - The work **agrees**
6. Heat load about 126 W, 428 BTU/h: (9.4 + 0.6) A x 13.6 V / 0.88 = 154.5 W AC input, less 29.0 W RF at the duplexer antenna port (40 W less 1.40 dB).
   - The work **differs, and the work is right**: 127 W, 432 BTU/h: it also counts the in-rack jumper's 0.15 dB, whose loss does stay as room heat.
7. Limits: frequency error 0.25 ppm (about 113 Hz) at acceptance and 0.5 ppm (about 226 Hz) in service; sensitivity 0.25 uV = -119.0 dBm at the RX port and -117.6 dBm at the duplexer antenna port, in service 2 dB worse (-117.0 and -115.6 dBm). RF exposure distances at highest ERP 73.4 W (Grangeville, EIRP about 120 W): about 1.8 m (5.9 ft) general population, 0.8 m (2.6 ft) occupational.
   - The work **agrees**
8. Lakeview (R10, WQVH133) license shows only 11K2F3E; it runs analog 12.5 kHz with CTCSS 123.0 Hz until modification 0012104418 is granted, then digital at the same 25 W. The other nine run DMR. Heppner (R11) is out. Priest River, Colville and Omak carry the Line A condition.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
