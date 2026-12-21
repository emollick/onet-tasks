# Tune the fuel card fraud rules

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Fraud Examiners, Investigators and Analysts](../README.md) › everyday assignment for O\*NET task 16050

> **O\*NET task:** Design, implement, or maintain fraud detection tools or procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Retune a trucking company's fuel card fraud alert rules on 13 weeks of purchases, then update the rule workbook and the investigators' alert review procedure. |
|:---|:---|
| Employer (invented) | Finley River Transport, Inc., Springfield, MO |
| To hand over | Excel rule workbook (v4.3) and Word alert review procedure (Rev G) |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rebecca Guerrero <rguerrero@finleyrivertransport.com>  
> **To:** Nathan Grant <ngrant@finleyrivertransport.com>  
> **Cc:** Tyrone Patel <tpatel@finleyrivertransport.com>  
> **Date:** Tuesday, September 15, 2026, 8:12 AM  
> **Subject:** Fuel card rules, Q4 tuning
>
> Nathan,
>
> It's time to tune the fuel card rules for October 1. Please build v4.3 from the June 1 to August 30 purchases.
>
> We averaged about 135 alerts a week over that stretch. Josiah and Latoya can work about 20 a week properly, so 20 is the ceiling for the new set. Every confirmed case on Josiah's list has to trip at least one rule, including the three we found some other way (059, 061 and 062). Add a rule if you need one. If a rule isn't earning its place, retire it.
>
> Two things changed since v4.2 went in on April 1. We took delivery of 42 Kenworths with 300 gallon tanks. And Susan says Roadhaven put a \$500 limit on each diesel swipe starting July 6, so drivers there now swipe twice to fill up.
>
> Please send me:
>
> 1. The rule workbook as v4.3 (.xlsx), same tabs and layout as v4.2. Tyrone codes straight from the Rules tab, so the logic and settings have to be exact. Replace the Backtest tab with this quarter's and add to the Change log.
> 2. LP-114 as Rev G (.docx), with the checks in section 5 matching the new rules. Josiah and Latoya will work from it starting October 1.
>
> I need both by end of day Monday, September 21. George signs off Wednesday, so leave his approval blank. Tyrone needs the week after that to code and test.
>
> Attached:
> - fuel_card_rules_v4.2.xlsx
> - LP-114_Fuel_Card_Alert_Review_rev_F.docx
> - fuel_txns_2026-06-01_to_2026-08-30.csv
> - alert_log_2026-06-01_to_2026-08-30.csv
> - fuel_card_cases_Jun-Aug_2026.xlsx
> - unit_master.csv
>
> Thanks,  
> Rebecca
>
> Rebecca Guerrero  
> Director of Loss Prevention  
> Finley River Transport, Inc., Springfield, MO

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LP-114\_Fuel\_Card\_Alert\_Review\_rev\_F.docx](inputs/LP-114_Fuel_Card_Alert_Review_rev_F.docx) · Word document, 40 KB
- [alert\_log\_2026-06-01\_to\_2026-08-30.csv](inputs/alert_log_2026-06-01_to_2026-08-30.csv) · CSV table, 128 KB
- [fuel\_card\_cases\_Jun-Aug\_2026.xlsx](inputs/fuel_card_cases_Jun-Aug_2026.xlsx) · Excel workbook, 15 KB
- [fuel\_card\_rules\_v4.2.xlsx](inputs/fuel_card_rules_v4.2.xlsx) · Excel workbook, 15 KB
- [fuel\_txns\_2026-06-01\_to\_2026-08-30.csv](inputs/fuel_txns_2026-06-01_to_2026-08-30.csv) · CSV table, 1.8 MB
- [unit\_master.csv](inputs/unit_master.csv) · CSV table, 22 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [fuel\_card\_rules\_v4.3.xlsx](output/fuel_card_rules_v4.3.xlsx) · Excel workbook, 17 KB
- [LP-114\_Fuel\_Card\_Alert\_Review\_rev\_G.docx](output/LP-114_Fuel_Card_Alert_Review_rev_G.docx) · Word document, 41 KB

LP-114\_Fuel\_Card\_Alert\_Review\_rev\_G.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LP-114_Fuel_Card_Alert_Review_rev_G.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LP-114_Fuel_Card_Alert_Review_rev_G.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rebecca,
>
> The v4.3 rule workbook and LP-114 Rev G are done. Re-run on the June 1 to August 30 purchases, v4.3 gives 194 alerts, or 14.9 a week against 134.8 under v4.2. All 17 confirmed cases trip at least one rule, including 059, 061 and 062. My copy of the v4.2 rules matched the alert log exactly, all 1,752 alerts.
>
> | Rule | v4.2 | v4.3 | Alerts before | Alerts after |
> |---|---|---|---|---|
> | R01 Over-tank fill | 250 gal | Over 105% of that truck's own tank | 236 | 18 |
> | R02 Repeat fill | Any two fills in 12 hr | Fills in 12 hr add up to over 105% of the tank | 528 | 36 |
> | R03 Truck not at pump | 2 mi | 15 mi | 277 | 42 |
> | R04 Cash advance total | \$300 in 7 days | \$500 in 7 days | 254 | 48 |
> | R05 Gasoline | Any | No change | 13 | 13 |
> | R06 Night fill | 150 gal | Retired; no case of its own two tunings running | 365 | 0 |
> | R07 Over-tank reefer fill | 50 gal | 55 gal | 79 | 7 |
> | R08 Reefer fuel, no reefer trailer | None | New; catches 061 and 062 | 0 | 30 |
>
> - **Kenworths:** R01 now reads each truck's tank size, so normal fills on the 300 gallon trucks no longer alert. The same change catches the day cab in 059.
> - **Roadhaven:** R02 adds the swipes together instead of ignoring repeat swipes at one stop. One purchase in case 055 was a third Roadhaven swipe within 24 minutes, and ignoring those swipes would have missed it.
>
> **Please look at these**
> 1. **Unit 4480 needs a review now.** It bought reefer diesel five times with a dry van on (136 gallons, \$431), all under the same driver ID. That is the same pattern as 061 and 062, and it is not on the case list. It could still be trailer records posted late. Six other units did this once each. Nobody has reviewed any of the 11 purchases, so the Backtest tab shows them separately and does not count them as false alarms.
> 2. **The average is under 20, but two weeks were not.** The weeks of August 3 and August 10 had 25 and 29 alerts. More than half of those were on confirmed case purchases.
>
> **For Tyrone**
> - R01 and R02 now need the tank size from the unit master, and a truck with no tank size there will not alert. All 336 units have one today. I added a line to LP-114 section 6.2 to check this when tractors are added.
> - R08 alerts when the trailer type is blank. No reefer purchase had a blank this quarter, so that part is untested.
>
> **Also changed**
> - I added two lines to the Fields tab, for tractor tank sizes and the Roadhaven limit.
> - In LP-114, the R07 "gallon or two over" reason for closing as a false alarm is gone, because it can't happen at 55 gallons.
> - George's approval is blank in both files. The Change log shows N. Grant under "Made by", as in past versions.
>
> **Question for you**
> - Is \$500 right for R04? It produces 39 alerts outside the cases, about three a week. At \$600 that falls to 4 and both cases are still caught, but both reached only \$625 on the second advance. I chose \$500 because LP-114 says to leave room for a thief who takes a little less.
>
> Files are in output/:
> - fuel_card_rules_v4.3.xlsx
> - LP-114_Fuel_Card_Alert_Review_rev_G.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 18 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The rules recalculate correctly, catch all 17 cases and average 15 alerts a week, and the procedure matches. But one note explains away a likely ongoing theft that the purchase records point to.
  - Correct the workbook note that explains 11 unreviewed trailer-fuel alerts as late paperwork, and flag truck 4480's five purchases to the investigators as a likely theft. (15 minutes)
- **18 minutes** (counts). The rules are exact, re-running them gives the same counts, all 17 cases are caught and alerts average 15 a week. But one note explains away a likely theft that nobody is told to investigate.
  - Refer truck 4480 to the investigators now: five trailer-fuel purchases by one driver with no refrigerated trailer attached, the same pattern as two confirmed thefts. (10 minutes)
  - In the workbook, replace the line telling staff to expect late trailer paperwork behind the 11 unreviewed alerts; purchase records do not support it, and truck 4480 looks suspicious. (8 minutes)
- **18 minutes**. The rules are exact, catch all 17 cases and average 15 alerts a week, and the procedure matches them. But one note explains away a likely theft that nobody has been asked to investigate.
  - Tell the investigators to look into truck 4480 now: the same driver bought trailer fuel five times with no refrigerated trailer, matching two confirmed thefts. (10 minutes)
  - Rewrite the workbook note that tells readers to expect late paperwork behind the 11 unreviewed alerts, because the purchase records do not support it. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook says to expect the 11 unreviewed reefer-fuel alerts to be late-posted trailer swaps. Purchase records show no swap around any of them. Truck 4480 has five, same driver, matching two confirmed thefts, yet nobody is told to investigate it. *(reasoning or advice)*

The verdict: The rules are exact, cut alerts from about 135 to 15 a week and catch all 17 confirmed cases, and the procedure matches them. The one real fault is explaining away unreviewed reefer-fuel alerts, including a likely theft pattern on truck 4480.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Its exact, codable rules catch all 17 confirmed cases at about 15 alerts a week, and re-running the purchases reproduces its alert counts exactly. | The new rules catch all 17 confirmed cases at about 15 alerts a week, and my re-run of the purchases matched every alert count. | The rules are exact enough to code, catch all 17 cases at about 15 alerts a week, and every re-run count I checked reproduces. |
| What holds it back | It guesses the 11 unreviewed reefer alerts are late trailer postings and never tells anyone to investigate truck 4480, which looks like a third theft. | It explains away unreviewed reefer-fuel alerts as late trailer swaps and never says truck 4480's five purchases look like theft needing investigation. | It explains away the unreviewed reefer-fuel alerts as late trailer swaps and never tells anyone to investigate truck 4480, which looks like a live theft. |
| Why this grade | Both documents are ready to use: alerts fall from 135 to 15 a week, every known theft is caught, and the procedure matches the rules. Underplaying one suspicious truck is a real miss, though the new rule flags it. | Both documents can be used as delivered: the rules are exact, meet the alert ceiling and catch every case, and the procedure matches. It falls short by noting a likely new theft only in passing. | Both files are usable as sent: the rules meet the 20-a-week ceiling on average, catch every case, and match the procedure. It noticed truck 4480's five suspicious purchases but did not push for an investigation. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Re-running the new rules on the purchase data gave the same 194 alerts, about 15 a week. All 17 cases are caught, the rule logic is exact enough to code from, and the procedure matches it.
- **Nothing** (counts). Re-running the new rules on the purchase data gave the same 194 alerts, about 15 a week, with all 17 cases caught. The written procedure matches the rules, and the judgment calls are openly flagged.
- **Nothing**. Re-running the new rules on the purchase data gave the same 194 alerts, about 15 a week, and caught all 17 cases. The procedure matches the rules, approvals are blank as asked, and the open judgement calls are flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The new rules cut alerts from about 135 to 15 a week and catch all 17 confirmed cases. Every count checked matches the purchase data, the procedure matches the rules, and open points are raised plainly. No mistakes were found.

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
| What it does best | Alerts fall to 14.9 a week while all 17 cases are caught, with exact logic whose counts I reproduced from the raw purchases. | The rules are exact enough to code, catch all 17 cases at 14.9 alerts a week, and every re-run count reproduces from the raw purchases. | The new rules cut alerts to 14.9 a week, catch all 17 cases, and the figures reproduce exactly from the raw purchases. |
| What holds it back | The \$500 cash advance setting still yields about three non-case alerts a week, and two August weeks run over the 20 ceiling. | The \$500 cash advance setting leaves 39 alerts outside the cases, and a middle value such as \$550 is never offered. | The \$500 cash advance setting still produces 39 alerts outside the cases, and two weeks run above the 20-alert ceiling, though both are disclosed. |
| Why this grade | Every target is met and the numbers check out when re-run. The rules can be coded as written, the procedure matches them, and it flags an unreviewed truck that looks like a new fraud case. | My own re-run matched its alert counts exactly. It meets the ceiling, catches every confirmed case, updates both documents consistently, and flags an unreviewed suspicious truck and two over-limit weeks that many analysts would miss. | Re-running the rules gave the same counts for every rule. It meets the ceiling, catches every case, gives IT exact logic, matches the procedure to it, and flags an unreviewed suspicious truck most would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all seven v4.2 rules from the purchase file. Every rule matched the alert log transaction for transaction (1,752 alerts), as the message claims.
- Coded the v4.3 Rules tab as written and re-ran the quarter: R01 18, R02 36, R03 42, R04 48, R05 13, R07 7, R08 30. Total 194, or 14.9 a week. Matches the workbook and the message.
- Case capture: all 17 confirmed cases trip at least one v4.3 rule. Case 059 trips R01 on 9 purchases, 061 trips R08 on 11, and 062 trips R08 on 8.
- Backtest left block: C/P/F/O counts, yields, cases touched and cases only one rule caught all recalculate correctly. The total and per-week formulas are sound.
- Backtest right block: the 80 alerts outside the cases split 14 P, 52 F, 3 open (all R04) and 11 unreviewed (all R08). Correct.
- Weekly counts run from 8 to 29, with only 8/3 (25) and 8/10 (29) over 20. 29 of those 54 alerts are on case purchases. Correct and disclosed.
- Threshold evidence: late pings reach 11.2 mi and the nearest case purchase is 22.8 mi; full reefer tanks reach 52.97 gal and the smallest case purchase is 68.13 gal; the second cash advance reaches \$625 in both cases. All correct.
- R04 alternatives: \$500 gives 39 alerts outside the cases and \$600 gives 4, with both cases still caught. Correct.
- R01 and R02 reasons: all 227 R01 alerts outside the cases are on 300 gal Kenworths. 306 R02 alerts are Roadhaven same-stop swipes (one of them is the case 055 purchase) and 173 are team trucks.
- Case 055 at Roadhaven on 8/2: diesel swipes at 14:53, 15:03 and 15:17, so the 'third swipe within 24 minutes' claim is correct.
- Unit 4480: five reefer diesel purchases with a dry van on, 135.56 gal and \$431.09, one driver ID. Six other units did it once each. Correct.
- Unit master: all 336 units have a tank size, and the 42 Kenworths are 5001-5042 at 300 gal. The tank sizes on the Fields tab are correct.
- LP-114 Rev F compared with Rev G: section 5 matches the v4.3 rules and settings, the gallon limits in 5.1 are right, and the header, revision table and rule set are updated. Approval is blank.
- Workbook: same four tabs and columns as v4.2, old Change log lines intact, one new line for each changed, added or retired rule, R06 kept as Retired, and approvals blank.
- Page images: no text in the procedure or workbook pages is cut off, overlapping or unreadable.

Inspector 2:

- Rebuilt all seven v4.2 rules on the purchase file: every rule matched the alert log purchase for purchase (1,752 alerts)
- Coded v4.3 from the Rules tab wording: R01 18, R02 36, R03 42, R04 48, R05 13, R07 7, R08 30, total 194 or 14.9 a week, matching the Backtest tab and the message
- Case capture: all 17 cases trip at least one v4.3 rule, including 059 (R01), 061 and 062 (R08); 14 of 17 under v4.2, as stated
- Backtest left block (C/P/F/O, cases touched, cases only this rule caught) matches the alert log and case list; formulas and totals are right
- Backtest right block: C counts, cases touched, and the split of the other 80 alerts (14 P, 52 F, 3 open, 11 not reviewed) all match
- Weekly counts by purchase week run 8 to 29; only the weeks of 8/3 (25) and 8/10 (29) are over 20, and 29 of those 54 alerts are case purchases, as stated
- Settings margins confirmed: late pings up to 11.2 mi, nearest case purchase 22.8 mi; full reefer tanks up to 52.97 gal, smallest case purchase 68.13 gal; both cash cases reach \$625 on the second advance
- R04 at \$600 leaves 4 alerts outside the cases and still catches both cases; at \$500 it leaves 39, as the message says
- R02: the third Roadhaven swipe in case 055 came 24 minutes after the first and is caught; non-case R02 alerts drop to 4
- Unit 4480: five reefer diesel purchases with a dry van, 135.56 gal, \$431.09, one driver ID; six other units once each, as stated
- Unit master: all 336 units have a tank size; day cabs 100/120/150, sleepers 240, 42 Kenworths at 300; no reefer purchase had a blank trailer type
- Roadhaven diesel swipes never exceed \$500 from 7/6 onward
- LP-114 Rev G section 5 matches the v4.3 logic and settings; gallon limits by tank size are right; header, rule set, revision history and blank approval are correct
- Change log keeps all old rows and adds one line per changed, new or retired rule; R06 is kept as Retired and its retirement meets the two-tunings rule in 6.2
- Page images and a fresh render of the workbook: same four tabs and layout, no text cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. v4.2 baseline, from alert log and reproducible from the purchases: 1,752 alerts over 13 weeks = 134.8 a week (R01 236, R02 528, R03 277, R04 254, R05 13, R06 365, R07 79). 90 C, 14 P, 1,526 F, 122 open; yield 90/1,630 closed = 5.5%. 14 of 17 confirmed cases alerted; FC-26-059, 061 and 062 did not.
   - The work **agrees**
2. R01 must use each unit's TANK\_GAL from unit\_master instead of a fixed 250 gal, with a tolerance of about 5% (3% is normal overfill; lowest confirmed over-tank purchase is about 10% over). 227 of the 236 old alerts are 300 gal tractors. At 105%: 18 alerts, all confirmed, and it now catches the 100 gal day cab in FC-26-059.
   - The work **agrees**
3. R02 should require the two fills together to exceed tank size, with the window near 8 hours. This clears 305 or so same-pump split swipes caused by the Roadhaven \$500 cap (all since July 6) and the team truck top-offs (173 alerts). At 8 hr and 105% of tank: 29 alerts, 25 confirmed, 4 false, all 7 cases still touched. Simply excluding same-site pairs without a gallons test is weaker.
   - The work **differs, and the work is right**: Keeps 12 hours with the same tank test: 36 alerts, 32 confirmed, 4 false, all 7 cases. Re-run confirms it.
4. Looser settings: R03 from 2 mi to about 15 mi (ordinary late pings stop at about 11 mi, lowest confirmed is 22.8): 42 alerts (21 C, 9 P, 12 F). R04 from \$300 to about \$600 in 7 days: 13 alerts, 9 C, both cases kept (\$500 also works). R07 from 50 to about 55 gal (legitimate top is 53.0, lowest confirmed is 68): 7 alerts, all C. R05 stays as is: 13 alerts, 8 C, 5 P.
   - The work **differs, and the work is right**: Only R04 differs: \$500 gives 48 alerts, keeps both cases, leaves room below \$625, and is flagged for decision.
5. R06 Night fill is retired: 365 alerts, 3 confirmed, 0.9% yield of closed alerts, and no case that another rule did not also catch, for the second tuning in a row (LP-114 section 6.2).
   - The work **agrees**
6. New rule R08: PRODUCT = ULSR while TRL\_TYPE is V or F. 30 alerts: 19 confirmed purchases in FC-26-061 and FC-26-062, plus 11 never reviewed. Five of those 11 are on unit 4480 and deserve a look. They go in the Not reviewed before column, not under false alarms.
   - The work **agrees**
7. With those settings v4.3 gives 152 alerts in 13 weeks = 11.7 a week (ceiling 20) and alerts all 17 of 17 cases. Nearby round settings also pass, so exact values may differ if the backtest supports them.
   - The work **differs, and the work is right**: Its settings reproduce at 194 alerts, 14.9 a week, 17 of 17 cases, under the ceiling of 20.
8. LP-114 Rev G: section 5 rewritten for changed R01, R02, R03, R04 and R07, R06 checks removed, R08 checks added (trailer at purchase time, pattern on the unit, single wrong-pump mistake versus repeat), header shows v4.3 effective 10/1/2026, revision history line added. Change log has one line per changed, added or retired rule, with G. Hunter's approval left blank.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
