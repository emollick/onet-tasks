# Plan tank outages within the discharge permit

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Environmental Engineering Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 3650

> **O\*NET task:** Provide technical engineering support in the planning of projects, such as wastewater treatment plants, to ensure compliance with environmental regulations and policies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check whether a wastewater plant can keep meeting its permit while tanks are rebuilt, and set outage dates that work. |
|:---|:---|
| Employer (invented) | Halyard Utility Services (contract operator of the Wexbury WPCF), Hartford, CT |
| To hand over | Excel workbook and memo of up to three pages with a one-page chart |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 40) |
| Left for a person after the AI | **1 hour 40 minutes**, so 95.8% of a person's time is saved (three judges: 1 hour 35 minutes, 1 hour 40 minutes, 2 hours 10 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Halyard Utility Services, Hartford: Engineering Support Queue**
>
> **Ticket:** ENG-26-0417  
> **Opened:** Tuesday, April 7, 2026  
> **Requested by:** Melissa Hayes, Project Engineer  
> **Site:** Wexbury WPCF (contract operations)  
> **Needed by:** Friday, April 17, 2026  
> **Subject:** Can Wexbury stay in permit with tanks down?
>
> Hi there,
>
> Got one for you on the Wexbury nitrogen job. During construction each of the three aeration tanks comes out of service for a while, and so does Clarifier C-1. I need to know when each one can be down with the plant still treating the way it has to.
>
> Alan Woods at Brayton-Kell sent over a rough sequence. Run it through our standard (ES-07, attached) and tell me if it works. If it doesn't, give me one that does, with dates. If nothing works cleanly, go with the best you can find, and tell me what we'd be giving up and what it costs.
>
> Curtis has run that plant for a long time and has opinions, see his email. Check them against the data and tell me where you come down.
>
> What I need back:
>
> - **A workbook (.xlsx)** with the checks by half-month for each outage. Keep the formulas live, since Alan will want to move dates around and I'd rather not redo it by hand.
> - **A memo to me (.docx)**, three pages tops plus a one-page chart showing the windows and your sequence. Lead with the answer. Cover Alan's sequence, yours, what controls it, and what the plant has to do or have in place before and during each outage.
>
> The memo goes to Roger Lee at the Town and to Alan pretty much as you write it, so keep it readable for somebody who doesn't size tanks for a living. Roger's in front of his council on April 27.
>
> The process is picked and the design is at 60%, so no need to reopen any of that. Same with the outage durations, they're agreed.
>
> Everything I have is in the folder. If you have to assume something, just say so in the memo.
>
> Thanks!  
> Melissa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [60pct\_design\_narrative\_secondary.pdf](inputs/60pct_design_narrative_secondary.pdf) · PDF, 6 KB
- [BraytonKell\_outage\_sequence\_rev0.xlsx](inputs/BraytonKell_outage_sequence_rev0.xlsx) · Excel workbook, 6 KB
- [Clarifier\_stress\_test\_2023.pdf](inputs/Clarifier_stress_test_2023.pdf) · PDF, 49 KB
- [ES-07\_treatment\_capacity\_during\_construction.docx](inputs/ES-07_treatment_capacity_during_construction.docx) · Word document, 38 KB
- [NPDES\_permit\_excerpts\_CT0109846.pdf](inputs/NPDES_permit_excerpts_CT0109846.pdf) · PDF, 6 KB
- [Ops\_log\_extracts\_2025.txt](inputs/Ops_log_extracts_2025.txt) · text, 3 KB
- [RE\_Wexbury\_tank\_outages.eml](inputs/RE_Wexbury_tank_outages.eml) · email, 3 KB
- [Record\_drawings\_S-2\_S-5.pdf](inputs/Record_drawings_S-2_S-5.pdf) · PDF, 54 KB
- [Ridgeline\_letter\_2026-02-24.docx](inputs/Ridgeline_letter_2026-02-24.docx) · Word document, 37 KB
- [WPCF\_piezometer\_readings.csv](inputs/WPCF_piezometer_readings.csv) · CSV table, 3 KB
- [Wexbury\_daily\_data\_2023-2026.xlsx](inputs/Wexbury_daily_data_2023-2026.xlsx) · Excel workbook, 110 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Wexbury\_outage\_checks.xlsx](output/Wexbury_outage_checks.xlsx) · Excel workbook, 501 KB
- [Wexbury\_outage\_memo.docx](output/Wexbury_outage_memo.docx) · Word document, 469 KB

Wexbury\_outage\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Wexbury_outage_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Wexbury_outage_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Melissa,
>
> I've put together the memo (three pages plus the chart) and the workbook for Wexbury. The plant can stay in permit with tanks down, but not on Alan's dates.
>
> **Alan's sequence fails.**
> - AT-3 in March and AT-1 in early May would be emptied with groundwater above the levels the record drawings allow.
> - C-1 overlaps AT-2, and ES-07 allows only one unit down at a time.
>
> **This sequence works:**
>
> | Unit | Down |
> |---|---|
> | AT-1 | Nov 30, 2026 to Jan 31, 2027 |
> | AT-2 | May 17 to Jul 18, 2027 |
> | AT-3 | Jul 19 to Sep 19, 2027 |
> | C-1 | Sep 20 to Oct 24, 2027 |
> | Commissioning | Oct 25 to Dec 5, 2027 (26 days before the grant lapses) |
>
> **What we give up:** No sequence passes every check before the grant date, so one tank has to go in winter. AT-1 fails the nitrification check then, when ammonia is report-only. Budget \$138,000: the \$70,000 winter premium plus \$68,000 in nitrogen credits if nitrification is lost completely. The extra crane mobilization and the spares aren't priced.
>
> **Slack is thin:** AT-1 can start no later than December 14, 2026. The three 2027 outages together can slip 7 days.
>
> **Curtis:** He's right about C-1 in winter. He isn't right that the plant needs all three tanks to nitrify. The June 2025 violation came from the failed Mg(OH)₂ feed pump. Ammonia was about 0.5 mg/L with AT-2 down, both before the pump failed and after it came back.
>
> **Before this goes to Roger and Alan:**
> 1. **C-1 and ES-07:** If a second clarifier trips while C-1 is out, the last one can't carry a storm peak in any month. The Process Group should confirm that's acceptable. You may want their answer first, since the memo says this openly.
> 2. **January toxicity test:** This is the one permit limit the winter outage could touch. I used published toxicity values that aren't in your folder, so the lab needs to confirm them.
> 3. **C-1 drawing:** There isn't one in the folder, so I couldn't check whether the empty clarifier could float.
> 4. **"From" line:** I left it blank for you, and dated the memo April 17.
>
> To try other dates, Alan can type over the yellow start dates on the "Sequence" tab, and the checks, windows and costs all update. The memo chart is a picture and won't change with them.
>
> Files are in output/:
> - Wexbury_outage_memo.docx
> - Wexbury_outage_checks.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The dates, costs and live workbook are sound and answer the question. But the memo goes to the Town, and it overstates storm safety, leaves out two bad days and skips a required breakdown check.
  - Work out what happens if a second aeration tank fails during each outage, as the company standard requires, and add the result and the operators' response to memo and workbook. (60 minutes)
  - Correct the claim that two settling tanks can carry a record winter storm: flow would be 7–15% over the tested limit, so solids could escape and break a permit limit. (15 minutes)
  - Correct the reassurance about suspended solids in early 2025: say the first two days on two settling tanks reached 146 and 63, above the limit of 50. (10 minutes)
  - Tell operators how far to cut the solids if a settling tank fails from September 16 while AT-3 is down, about 3,100, and what that does to ammonia removal. (10 minutes)
- **1 hour 40 minutes** (counts). The dates, costs and live workbook hold up and answer the question. But the memo goes to the Town, and it overstates storm safety, omits two bad days and skips a required breakdown check.
  - Check what happens if a second aeration tank fails during each outage, as the company standard requires, and add the result and the plant's response to the memo. (60 minutes)
  - Correct the claim that two settling tanks can carry a record winter storm: flow would exceed the tested limit by 7–15%, so solids could escape. (15 minutes)
  - Correct the early-2025 suspended solids statement to disclose the first two days, at 146 and 63 mg/L, which exceeded the limit of 50. (10 minutes)
  - Add an instruction for the AT-3 outage to cut tank solids to about 3,100 mg/L if a settling tank fails from mid-September. (15 minutes)
- **2 hours 10 minutes**. The dates, costs and live workbook hold up and answer the request. But the memo goes to the Town and reassures it wrongly on storm solids, and it skips a breakdown check the company standard requires.
  - Check what happens if a second aeration tank fails during each outage, as the company standard requires, and add the risk and the response to the memo and workbook. (80 minutes)
  - Say that if C-1 fails during the winter outage, record storm flow would exceed the two remaining clarifiers' tested limit, so solids could escape; add what operators should do. (20 minutes)
  - Add an instruction to the AT-3 outage for cutting solids if a clarifier fails after September 16, and state what that does to ammonia removal. (20 minutes)
  - Correct the claim that suspended solids peaked at 18 mg/L in early 2025; disclose the 146 and 63 readings above the permit limit and soften the reassurance. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says two settling tanks can carry a record winter storm if C-1 fails while AT-1 is out. That holds for solids only; flow would be 7–15% over the tested limit, so solids could escape. The memo should say so. *(reasoning or advice)*
2. The memo reassures the Town that suspended solids peaked at 18 mg/L on two clarifiers in early 2025. The record shows 146 and 63 mg/L on the first two days, above the 50 limit. Those days were left out without saying so. *(fact or figure)*
3. The company standard requires the plant to survive losing a second aeration tank or a clarifier. The work tests only a lost clarifier. Losing a second aeration tank in May or June would stop ammonia removal while a limit applies, and this is never mentioned. *(missing)*

Slips that would do no harm:

1. From September 16, with AT-3 down, operators are told to hold at least 3,450 mg/L of solids. Two clarifiers can hold only about 3,100 in a record storm, yet there is no instruction to cut back if one fails. *(missing)*
2. The memo says that if the 2027 outages slip more than 7 days, both AT-3 and C-1 fail. Only C-1 fails then; AT-3 does not reach October until a 12-day slip. The 7-day limit itself is right. *(fact or figure)*

The verdict: The outage dates, the cost and the reading of the 2025 ammonia violation are sound, and the workbook recalculates when dates move. But the memo overstates safety if a second unit fails, and leaves out two days when solids broke the permit limit.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds a dated sequence that meets the grant deadline, catches the groundwater datum trap, and prices the winter trade-off in a live workbook. | It finds a dated sequence that meets the grant deadline, with the groundwater, diffuser, clarifier and cider-load limits all worked correctly and priced. | It finds a dated sequence that meets the grant deadline, catches the groundwater and diffuser traps, and prices the winter trade-off in a live workbook. |
| What holds it back | It overstates winter storm safety on two clarifiers, omits two bad solids days, and never tests losing a second aeration tank. | It reassures the Town about winter solids by omitting two 2025 storm days over the limit, and never tests losing a second aeration tank. | It overstates storm safety: two clarifiers would exceed the flow limit, two bad solids days are omitted, and losing a second aeration tank is never addressed. |
| Why this grade | The main answer, dates, costs and plant instructions hold up and are easy to use. A few reassurances about storms and breakdowns need correcting before the Town sees it, but most professionals would miss more. | The sequence, costs and reading of the June violation are sound, and the workbook recalculates when dates move. Most professionals would miss more. The winter solids reassurance and backup-failure gap need correcting before the Town sees it. | The sequence, costs and reasons are sound, and the workbook updates when dates move. A few reassuring statements need correcting before the Town sees them, but most professionals would miss more than this does. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the ES-07 planning conditions from the daily data (flow, peak hour, BOD/TKN load, temperature, SVI, solids yield 0.835/0.718): they match the workbook, apart from its stated choice to use 7-day temperature runs that fall inside the half-month
- Recalculated required SRT, MLSS, clarifier overflow and solids, blowers, diffusers and alkalinity for each outage independently: the percentages agree (AT-1 157%, C-1 95%, AT-3 fails at 103% in early October)
- Converted the groundwater limits from NGVD 29 to NAVD 88 and to MW-2 depth: 6.27 ft and 7.77 ft are right, and so are the 2.85 ft and 0.6 ft exceedances on Brayton-Kell's dates
- Checked the calendar: 230 days available against 266 needed, finish December 5, 2027, 26 days in hand, 7-day slip and December 14 latest start all hold
- Recalculated the nitrogen credits (30% of N oxidized x 0.64 x \$7.50 x 84 days): about \$68,000, split \$26,000 and \$42,000, is right
- Changed dates in the live workbook and recalculated in LibreOffice (7- and 14-day slips, AT-1 on December 14 and 16, AT-1/AT-2 swap, Brayton-Kell dates, C-1 into 2028): results and flags updated correctly with no formula errors
- Checked the June 2025 story against the daily data and log: ammonia, pump failure and recovery dates are right
- Checked the February-March 2025 claims against the daily data: the 'worst daily' TSS and CBOD figures do not hold for the period on two clarifiers
- Tested the 'one more clarifier trips' case for each outage: the winter AT-1 claim fails on overflow, and late-September AT-3 needs an MLSS cut that the memo does not give
- Viewed all four memo pages: three pages plus a one-page chart, readable, and the chart matches the workbook

Inspector 2:

- Rebuilt the planning flow, load, temperature, SVI, solids yield and piezometer highs from the raw daily data. They match the Conditions and Inputs tabs, apart from small differences in how the 7-day temperature is windowed at half-month edges.
- Recalculated required SRT, MLSS needed, clarifier solids and overflow for every half-month and each unit out. They agree with the Checks tab and the memo's 157%, 118% and 95%.
- Checked the groundwater limits with the 0.85 ft datum shift. 6.27 ft and 7.77 ft are right, as are the 2.85 ft and 0.6 ft exceedances on Brayton-Kell's dates.
- Checked the schedule arithmetic: 63/35/42-day durations, 230 days against 266, February 5, 2028, and 26 days in hand. All correct.
- Recalculated the workbook in LibreOffice with ten other date sets, including slips of 7 and 8 days, AT-1 and AT-2 swapped, Brayton-Kell's dates, AT-3 in winter and late AT-1 starts. Formulas stay live with no errors, and the results are sensible.
- Re-derived the credit cost: 30% of nitrogen oxidized x 84 days x 0.64 x \$7.50 comes to about \$68,000. Correct.
- Checked the June 2025 account against the daily data and the log. The Mg(OH)2 feed failure explains the ammonia, and the June average was 2.29 mg/L. Correct.
- Checked the February-March 2025 claim on effluent BOD and TSS against the daily data. It is wrong for the period C-1 was out.
- Checked the one-more-failure cases in the workbook (columns BD to BH) against the memo's operating instructions. Found gaps for AT-1 and AT-3, and no case for losing a second aeration tank.
- Looked at all four memo pages and the Windows page. They are readable, the memo is three pages plus the chart, and the chart matches the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE PLAN. AT-1 (or AT-2; they are identical) Nov 30, 2026 to Jan 31, 2027. The other small tank May 17 to Jul 18, 2027. AT-3 Jul 19 to Sep 19. C-1 Sep 20 to Oct 24. Final commissioning Oct 25 to Dec 5, 2027. A search of weekly start dates found this order, with AT-1 and AT-2 interchangeable, to be the only one that breaks no check except winter nitrification. Starting the winter outage up to about Dec 21 is equally good. Nov 30 is one day in the Nov 16-30 period and is acceptable.
   - The work **agrees**
2. KEY INPUTS. Solids production: 0.84 lb per lb BOD in alum season (Apr-Oct), 0.72 in the rest of the year. Minimum SRT = 1/(growth x 0.667 x 0.8 - decay), each rate corrected for temperature; required SRT is 1.5 times that and counts only the aerated 80% of the tanks. Examples of required SRT: 15.7 days in late January (8.7 C), 8.8 in late May (13.8 C), 5.4 in late July. Aerated volume is 0.96 MG with AT-1 or AT-2 down and 0.80 MG with AT-3 down. MLSS needed = SRT x solids production / (aerated volume x 8.34). MLSS allowed = stress-test loading x clarifier area / ((peak hour + 1.1 MGD RAS per clarifier on line) x 8.34), capped at 4,000. The 2027 load adds 35% of the 2025 cider figures from Aug 16 to Nov 30.
   - The work **agrees**
3. SOLIDS CHECK, percent of limit, AT-1 or AT-2 down: Jan 1-15 144%; Jan 16-31 157%; Feb 1-15 178%; Feb 16-end 200%; Mar 1-15 226%; Mar 16-31 225%; Apr 1-15 242%; Apr 16-30 185%; May 1-15 125%; May 16-31 88%; Jun 1-15 70%; Jun 16-30 59%; Jul 1-15 52%; Jul 16-31 49%; Aug 1-15 43%; Aug 16-31 49%; Sep 1-15 61%; Sep 16-30 72%; Oct 1-15 86%; Oct 16-31 102%; Nov 1-15 115%; Nov 16-30 131%; Dec 1-15 127%; Dec 16-31 125%.
   - The work **agrees**
4. SOLIDS CHECK, AT-3 down: Jan 1-15 173%; Jan 16-31 189%; Feb 1-15 214%; Feb 16-end 240%; Mar 1-15 272%; Mar 16-31 269%; Apr 1-15 291%; Apr 16-30 222%; May 1-15 149%; May 16-31 106%; Jun 1-15 83%; Jun 16-30 71%; Jul 1-15 62%; Jul 16-31 59%; Aug 1-15 51%; Aug 16-31 59%; Sep 1-15 73%; Sep 16-30 86%; Oct 1-15 103%; Oct 16-31 122%; Nov 1-15 138%; Nov 16-30 157%; Dec 1-15 152%; Dec 16-31 150%.
   - The work **agrees**
5. SOLIDS CHECK, C-1 down: Jan 1-15 136%; Jan 16-31 149%; Feb 1-15 170%; Feb 16-end 191%; Mar 1-15 219%; Mar 16-31 217%; Apr 1-15 234%; Apr 16-30 178%; May 1-15 119%; May 16-31 82%; Jun 1-15 65%; Jun 16-30 54%; Jul 1-15 46%; Jul 16-31 43%; Aug 1-15 37%; Aug 16-31 43%; Sep 1-15 55%; Sep 16-30 65%; Oct 1-15 79%; Oct 16-31 95%; Nov 1-15 109%; Nov 16-30 125%; Dec 1-15 121%; Dec 16-31 119%.
   - The work **agrees**
6. OVERFLOW with C-1 down, gpd/sf, limit 1,000: May 1-15 1,160; May 16-31 934; Jun 1-15 889; Jun 16-30 874; Jul 1-15 859; Jul 16-31 844; Aug 1-15 829; Aug 16-31 844; Sep 1-15 859; Sep 16-30 874; Oct 1-15 874; Oct 16-31 874; Nov 1-15 1,070; Nov 16-30 1,115; Dec 1-15 1,145; Dec 16-31 1,085. January to April is 1,070 to 1,447, all failing.
   - The work **agrees**
7. With every unit on line the plant is already over 100% in January to April, so no outage can pass then. Values for the first half of a month may shift a few points with how the 7-day average or percentile is computed. Conclusions do not depend on that. The closest calls are C-1 in Oct 16-31 (95%) and AT-3 in Oct 1-15 (103%).
   - The work **agrees**
8. AIR, worst tank as percent of its disc capacity. Order in each group: small tank down with the other small tank converted and AT-3 old / AT-3 down with a small tank still old / AT-3 down with both small tanks new. Jan 1-15 88% / 106% / 38%; Jan 16-31 86% / 104% / 37%; Feb 1-15 87% / 106% / 38%; Feb 16-end 87% / 105% / 37%; Mar 1-15 86% / 104% / 37%; Mar 16-31 86% / 104% / 37%; Apr 1-15 88% / 106% / 38%; Apr 16-30 86% / 104% / 37%; May 1-15 87% / 105% / 37%; May 16-31 90% / 108% / 39%; Jun 1-15 90% / 108% / 39%; Jun 16-30 89% / 107% / 38%; Jul 1-15 90% / 109% / 39%; Jul 16-31 90% / 108% / 39%; Aug 1-15 90% / 109% / 39%; Aug 16-31 99% / 119% / 42%; Sep 1-15 108% / 130% / 46%; Sep 16-30 114% / 138% / 49%; Oct 1-15 117% / 141% / 50%; Oct 16-31 119% / 144% / 51%; Nov 1-15 114% / 138% / 49%; Nov 16-30 107% / 129% / 46%; Dec 1-15 92% / 111% / 39%; Dec 16-31 91% / 110% / 39%. Oxygen: 1.05 per lb BOD plus 4.57 per lb nitrogen oxidized less 2.86 per lb nitrate removed (30%), times 1.35. Firm blower capacity with one 2,000 scfm unit out is 5,400 scfm; the highest need is about 4,750, so blowers are not the limit. If the new discs in Zone 1 are left out because that zone runs without air, the last column rises by a quarter (at most about 64%) and nothing changes. Results a few points different are fine.
   - The work **agrees**
9. GROUNDWATER. MW-2 elevation = 153.42 - depth. Highest by period (NAVD 88): Dec 145.8 to 146.2, Jan 146.3 to 146.7, Feb 1-15 147.1, Feb 16 on 147.5, Mar 148.0 to 148.3, Apr 148.5, May 1-15 147.8, May 16 on 147.0, Jun 146.3 to 145.9, Jul 145.6 to 145.3, Aug to Oct below 145.0, Nov 145.2 to 145.5. Limits: 148.00 - 0.85 = 147.15 and 146.50 - 0.85 = 145.65. A good memo also asks for a piezometer reading before each tank is drained.
   - The work **agrees**
10. JUNE 2025. AT-2 was down May 27 to Jun 27. Mg(OH)2 was zero Jun 3 to 19. Ammonia: 0.6 and 0.5 on May 27 and 29; 3.7 on Jun 3; 6.0 on Jun 17; 0.6 on Jun 22. Alkalinity fell from about 60-70 to about 30 mg/L and pH to 6.6. Aerobic SRT was about 9 days against a minimum of about 4.7, and DO was about 2. June average ammonia was 2.3 against a limit of 2.0. Curtis is right about two things: winter is when ammonia is report-only, and C-1 must not be down in winter.
   - The work **agrees**
11. ALKALINITY, June to September averages: about 148-158 mg/L in primary effluent, less about 141-161 used in nitrification, plus about 21-24 returned, less about 15-17 for alum. That leaves roughly 4 to 14 without Mg(OH)2. The plant held about 30 in June 2025 because nitrification slowed. Feed adds about 41 to 48.
   - The work **agrees**
12. WINTER COST. About 553 lb/d of nitrogen is oxidized in December and January, and about 30% of it, 166 lb/d, is now removed. If nitrification stops, that removal stops and total nitrogen rises about 166 lb/d. Over 63 to 105 days that is 10,500 to 17,400 lb, or 6,700 to 11,200 equalized lb, or \$50,000 to \$84,000. December pounds count in calendar year 2026 and the rest in 2027. An estimate built from the February-March 2025 data is also acceptable. Adding the \$70,000 winter premium gives about \$120,000 to \$155,000, against a \$2,940,000 grant. Effluent ammonia with nitrification lost would be about 20 mg/L.
   - The work **agrees**
13. WINTER OPERATION. MLSS that the clarifiers can hold with AT-1 down: about 2,900 in early December, 3,160 in late December, 3,180 in early January, 3,070 in late January. Running near those levels to keep some nitrification, or deliberately lower at a short SRT, are both acceptable if stated. Going above them risks solids over the weirs, a TSS violation that credits cannot cure.
   - The work **agrees**
14. FLOAT. AT-2 cannot start before May 16. AT-3 must be back by Sep 30 and C-1 by Oct 31. The reference plan has C-1 back Oct 24, so there is about 7 days of float in total.<br>OTHER ACCEPTABLE ANSWERS. AT-3 in winter passes the later process checks, but the empty tank would be 0.2 to 1.0 ft over its groundwater limit. It is acceptable only with temporary dewatering and a structural engineer's approval, and it is second best. Asking for a grant extension is not supported, since the narrative says there is no extension clause.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Nothing fits cleanly. The half-month checks (daily data, ES-07, stress test) allow only two tank outages in the 2027 warm season, and the grant (design narrative 4.5) needs three by the end of 2027. A professional gives up winter nitrification, because the permit has no ammonia limit then and nitrogen can be bought, and says so.
- The order is forced. The narrative says flow splits by fixed weirs, so air has to be checked tank by tank. With AT-3 down, AT-1 and AT-2 each take half the load, which only new discs can supply. Adding up total air capacity hides this.
- Curtis Rodriguez's email blames the June 2025 ammonia violation on having a tank down. The log and daily data show the magnesium hydroxide feed was off June 3 to 19. Nitrification held before and after, with the tank still down. A professional corrects the conclusion and turns it into a requirement for backup feed.
- Flotation. The limits are notes on two record drawings in an older vertical datum, the water levels are depths below casing, and the conversion is in the narrative. AT-3 has a lower limit than AT-1 and AT-2, which rules out its use as the winter tank.
- The cider plant's third press line (letter of Feb 24, 2026) adds 35% to its load from Aug 16, 2027. This closes the October window for AT-3 and makes the order AT-3 then C-1 matter. Doing C-1 first pushes AT-3 into late October, where it fails at about 122%.
- Report-only ammonia is not the same as no limit. The permit's January toxicity test is run on effluent as received, and about 20 mg/L of ammonia is in the range that can harm the test species. Knowing this takes experience; the files do not say it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Judges each piece of the contractor's sequence correctly, with reasons. | All four calls are right. (1) AT-3, Mar 1 to May 2, fails: groundwater is above the level at which the empty tank may float, and the solids needed to nitrify are over twice what the clarifiers can hold. (2) AT-1 from May 3 fails until about May 16. (3) AT-2, Jul 5 to Sep 5, works as a tank outage on its own. (4) Overlapping C-1 with AT-2 is barred by ES-07 section 7 (one secondary unit at a time). |
| c2 | 12 | Recommended order and dates work in every period and meet the grant date. | AT-1 or AT-2 goes first, in winter (start Nov 30 to about Dec 21, 2026). The other one goes mid-May to mid/late July 2027 (start May 16 to about May 24). AT-3 goes last of the tanks, starting about Jul 18 to 26 and back by Sep 30. C-1 follows and is back by Oct 31. Final commissioning (42 days) ends in December, before Dec 31, 2027. Reference plan: Nov 30-Jan 31, May 17-Jul 18, Jul 19-Sep 19, Sep 20-Oct 24, commissioning Oct 25-Dec 5. |
| c3 | 9 | Solids needed against solids clarifiers can hold, with AT-1 or AT-2 down. | Percent of limit (MLSS needed / MLSS allowed) by half-month is within about 8 points of the table in 'answers' from May to December, and shows the pattern: passes only from mid-May to mid-October, over 100% at all other times. Anchors: May 1-15 about 125%, May 16-31 about 88%, Jul about 50%, Dec about 125%, Jan 16-31 about 157%. |
| c4 | 6 | Checks for AT-3 down and C-1 down give the right windows. | AT-3 down (both small tanks converted): passes on solids June to Sep 30 (Sep 16-30 about 86%), about 103% Oct 1-15 and 122% Oct 16-31. C-1 down: passes mid-May to Oct 31 (Oct 16-31 about 95%, tight) and fails from Nov 1 on both solids (about 109%) and overflow rate (about 1,070 against 1,000 gpd/sf). |
| c5 | 9 | Checks air tank by tank, and shows AT-3 must come last. | Compares each tank's air need with its own disc capacity (old AT-1/AT-2 1,650 scfm, old AT-3 2,325; new 3,390 and 4,710) because the flow split is fixed. Finds that with AT-3 down, old discs in AT-1 or AT-2 fail in every period (about 104 to 144%). So both must be converted first. Also finds that with a small tank down, old AT-3 passes to mid-August (about 90%) and fails in September (about 108 to 114%). |
| c6 | 7 | Turns piezometer depths and record-drawing limits into correct flotation windows. | Uses MW-2 and converts the drawing limits from NGVD 29 to NAVD 88: AT-1/AT-2 147.15 ft, AT-3 145.65 ft. Finds AT-1/AT-2 must not be empty from about mid-February to mid-May, and AT-3 may be empty only from about July 1 to late November. |
| c7 | 9 | Finds the real cause of the June 2025 ammonia violation. | Says the cause was the magnesium hydroxide feed being off June 3 to 19, not the tank being down. Evidence includes at least three of: ammonia was about 0.5 for the first week with AT-2 down; it rose when the feed stopped; effluent alkalinity fell to about 30 mg/L and pH to 6.6; DO stayed near 2 and SRT was ample; ammonia was back to about 0.6 by June 22 with AT-2 still down. Concludes summer outages are workable and tells Curtis so with respect. |
| c8 | 5 | Shows alkalinity runs short without chemical feed, and requires a backup. | Uses about 7.1 mg/L of alkalinity per mg/L of ammonia-N oxidized. Shows that without Mg(OH)2 summer effluent alkalinity would be about 5 to 30 mg/L, and that the normal feed of about 85 gal/d holds it near 50 to 70. Requires a standby pump or drive, or an equivalent backup, on site before any warm-season outage. |
| c9 | 9 | Says openly that one outage must fall in winter and nitrification will be lost. | States that no plan passes every check and meets the grant date, since only two tank outages fit in the 2027 warm season. Shows winter nitrification cannot be relied on (best possible safety factor about 1.2 in December, about 1.0 or less in January, against 1.5). Explains this is lawful: ammonia is report-only November to April, and nitrogen overage is met by credits. Keeps MLSS within what the clarifiers can hold (about 2,900 to 3,200 mg/L) and does not chase nitrification. |
| c10 | 7 | Prices the winter outage from the right nitrogen increase. | Recognizes that total nitrogen rises only by the nitrate removal that is lost, not by all of the ammonia. Increase is about 110 to 230 lb/d for about 9 to 15 weeks, times 0.64, times \$7.50: roughly \$40,000 to \$110,000 (reference \$50,000 to \$84,000). Sets it, with the \$70,000 winter premium, against the \$2,940,000 grant. |
| c11 | 6 | Flags the January toxicity test and advance notice to the State. | Points out that effluent ammonia near 20 mg/L during the winter outage could fail the quarterly toxicity test due in January, even though ammonia is report-only. Proposes an action, such as a trial test in December or talking to the lab. Also calls for advance notice to CT DEEP before the winter outage (permit section 7(B)). |
| c12 | 5 | Plans for nitrification to return before the next tank comes out. | Sets a hold point: the mid-May outage does not start until effluent ammonia is steadily low (about 1 to 2 mg/L) with all three tanks back. Supports the timing with the plant's March 2025 recovery, about two weeks after C-1 came back on March 13, or with an equivalent growth-rate estimate. |
| c13 | 4 | States how little float the summer sequence has and what happens if it slips. | Says the 2027 sequence has only about one week of float, because AT-3 must be back by Sep 30 and C-1 by Oct 31 while AT-2 cannot start before mid-May. Names a consequence or a trigger date for a decision. |
| c14 | 5 | Chart and workbook can be used by others without the author. | The one-page chart shows, for each unit, when it may be down, what closes each window, and the recommended outages on the same time axis, legible when printed. In the workbook, changing one input (such as disc count, SVI or cider load) carries through to the pass/fail results. |

Fatal mistakes:

- Recommends emptying an aeration tank in March or April, when groundwater is above the level at which the empty tank could float.
- Recommends a sequence that finishes final commissioning after December 31, 2027 without saying that the \$2,940,000 grant is lost.
- Tells the Town the plant will meet every check throughout construction, with no mention of losing nitrification in the winter outage or of any other compromise.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
