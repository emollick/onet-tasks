# Build an acceptance checker for freight-rating modules

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14659

> **O\*NET task:** Design or develop automated testing tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an automated checker that decides whether each new freight-rating module is safe to load, then report what it finds in three existing versions. |
|:---|:---|
| Employer (invented) | Hellgate Motor Freight, Inc., Missoula, MT |
| To hand over | Zip with a Python command-line checker and how-to, and a Word report of up to three pages |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 30) |
| Left for a person after the AI | **2 hours 15 minutes**, so 92.5% of a person's time is saved (three judges: nothing, nothing, 85 minutes; three more on the confirmed mistakes: 1 hour 55 minutes, 2 hours 15 minutes, 2 hours 15 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 38 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruth Brooks, Transportation Manager, Sapphire Stoveworks  
> **To:** Daniel James, Software QA, Hellgate Motor Freight  
> **Cc:** Steven Carter, Olga Cunningham, Linh Fields  
> **Date:** Tuesday, April 14, 2026, 7:48 AM  
> **Subject:** something to check your rating module before we load it
>
> Hi Daniel,
>
> Steven says you're the one to ask, and thank you in advance!
>
> Every time you folks send a new rating module we load it, cross our fingers, and find out three weeks later from a freight bill. Olga sent 6.4.0 on Friday and I'd like to not do that again. Could you build us an automated checker? We point it at whatever module file you send, it puts the thing through its paces, and it tells us whether we can load it. Not just this one, every one after it too. It should be able to catch anything in my log that was the module's fault.
>
> Linh says (she runs the server): Python 3.11 with nothing extra installed and no internet, one command, done in under five minutes. Her job scheduler only looks at the exit code, zero means go ahead and anything else means hold. Her dashboard reads JUnit XML, so one of those each run please. I add the diesel number to the fuel file on Mondays and don't want to write to you every time I do.
>
> 6.3.1 has been good to us since January so feel free to use that as your yardstick. And please no wall of red over pennies, I don't care about pennies.
>
> I've attached all three modules I have (6.2.0 is the one Olga pulled), the tariff and rates, our agreement, my log, and everything we've shipped since mid November. Oh, and Steven threw in an email from your pricing people.
>
> What I need back:
>
> - the checker, as a zip, with a short how-to that Linh can follow without calling you
> - a Word document, three pages at most, that I can read: what it found in each of the three modules, how each one does on our real shipments and what that comes to in dollars, and whether we should load 6.4.0. The new rates start May 4 so I can't sit on this forever.
>
> Friday the 17th would be wonderful. I'm at the plant until 3 most days, then it's soccer.
>
> Thanks so much,  
> Ruth
>
> Ruth Brooks  
> Sapphire Stoveworks, Inc., Stevensville, MT

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HMF500\_class\_rates.csv](inputs/HMF500_class_rates.csv) · CSV table, 18 KB
- [HMF\_100-F\_rules\_tariff.pdf](inputs/HMF_100-F_rules_tariff.pdf) · PDF, 11 KB
- [HMF\_zip3\_zones.csv](inputs/HMF_zip3_zones.csv) · CSV table, 3 KB
- [Pricing\_Agreement\_41877\_with\_amendments.docx](inputs/Pricing_Agreement_41877_with_amendments.docx) · Word document, 38 KB
- [RE\_41877\_rating\_questions.eml](inputs/RE_41877_rating_questions.eml) · email, 2 KB
- [fuel\_index.csv](inputs/fuel_index.csv) · CSV table, 1 KB
- [rater\_6.2.0.py](inputs/rater_6.2.0.py) · Python code, 13 KB
- [rater\_6.3.1.py](inputs/rater_6.3.1.py) · Python code, 13 KB
- [rater\_6.4.0.py](inputs/rater_6.4.0.py) · Python code, 17 KB
- [rating\_module\_interface\_notes.txt](inputs/rating_module_interface_notes.txt) · text, 4 KB
- [rating\_surprises\_log.xlsx](inputs/rating_surprises_log.xlsx) · Excel workbook, 7 KB
- [sapphire\_shipments\_nov25-apr26.csv](inputs/sapphire_shipments_nov25-apr26.csv) · CSV table, 71 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [bills\_to\_review.xlsx](output/bills_to_review.xlsx) · Excel workbook, 25 KB
- [Rating\_module\_6.4.0\_findings.docx](output/Rating_module_6.4.0_findings.docx) · Word document, 40 KB
- [rating\_module\_checker.zip](output/rating_module_checker.zip) · ZIP archive, 52 KB

Rating\_module\_6.4.0\_findings.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Rating_module_6.4.0_findings.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Rating_module_6.4.0_findings.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Ruth,
>
> **Please don't load 6.4.0.** Stay on 6.3.1 for now and get a corrected build in before May 4. The checker and a two-page Word summary are attached.
>
> **What's wrong with 6.4.0**
> - Two of the new May 4 rates are wrong.
> - If one file has pickups on both sides of May 4, some shipments get the wrong set of rates.
> - A new diesel number starts on Thursday instead of Wednesday.
> - The half-cent rounding fault from September is back.
>
> **6.3.1 isn't clean either.** It has the same Wednesday fuel fault. It also still gets deficit weight wrong, your log no. 9, unless the lowest class is listed last. So I didn't use it as the yardstick. The checker works prices out from the tariff, the rate sheet and your agreement.
>
> | Your 474 shipments | Priced wrong | Net |
> |---|---|---|
> | 6.2.0 | 396 | \$13,004 too high |
> | 6.3.1 | 89 | \$316 too high |
> | 6.4.0 | 74 | \$2 too low |
>
> 6.4.0 looks good there only because the May 4 rates weren't in play yet.
>
> **Please look at this soon:** Hellgate billed the same mistakes it quoted. While you were on 6.2.0, 132 bills came out \$5,662 too high, and your log shows \$82 credited. Claims have to be filed within 180 days of getting the bill, so the November ones start running out in mid-May. I added a list by PRO number for you and Steven.
>
> **The checker:** it's one command, takes about 15 seconds, and your Monday diesel number needs nothing from me. It passed a copy of 6.4.0 I repaired and held all 61 copies I altered on purpose, including every module fault in your log.
> - **Pennies:** they show as one red line, but that line still holds the build, because your auditor sent back 212 bills over a cent each. Linh can switch that off.
> - **New rates or amendments:** someone has to add these to the checker's files. The how-to shows where.
>
> **Still open:**
> - **Corrected build:** I'd aim for Friday, April 24, but Olga hasn't agreed to that yet. The summary covers what to do if it's late.
> - **Residential plus limited access:** Pricing hasn't decided whether you pay both, so I left it out of all the numbers. The checker doesn't hold for it.
>
> Files are in output/:
> - rating_module_checker.zip (Linh's how-to is inside)
> - Rating_module_6.4.0_findings.docx
> - bills_to_review.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The checker runs as promised, holds all three flawed modules and passed a copy I repaired. The advice not to load 6.4.0 is right. Remaining gaps involve unusually large files or unannounced future changes, and pennies.
- **Nothing** (the middle answer). The checker runs in seconds, correctly stops all three faulty modules and passes a repaired one. The advice not to load 6.4.0 is right. Remaining gaps involve unlikely cases or pennies and change no decision.
- **85 minutes**. The advice on 6.4.0 and the dollar figures can be relied on. But the checker will run unattended on future builds, and it gave a go-ahead to altered builds with wrong prices that the report says it would hold.
  - Widen the checker's daily search for unannounced rates or terms to cover all classes, zones, services and lengths, because some changed builds now pass despite the promised hold. (60 minutes)
  - Make the 5,000-shipment test compare every price with the tariff, because a build that misprices only large files is currently told it is OK to load. (25 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 55 minutes**
  - Make the 5,000-shipment test compare every price with the tariff and hold on unexplained differences, then prove it with a module altered to misprice only in large files. (40 minutes)
  - Widen the daily search for unknown changes to all classes, zones, weight groups, services and lengths, test it with altered modules, and state any remaining limits in the report and how-to. (75 minutes)
- **2 hours 15 minutes** (counts)
  - Make the 5,000-shipment test compare every answer with the tariff price and hold on any mismatch, then prove it using a module altered to misprice only large files. (45 minutes)
  - Widen the daily test shipments to cover every class, zone, weight band, extra service and length, test with altered modules, then match the report and how-to wording to what is covered. (1 hour 30 minutes)
- **2 hours 15 minutes**
  - Make the 5,000-shipment test compare every answer with the tariff price and hold on unexplained differences, then prove it using a module altered to misprice only large files. (45 minutes)
  - Widen the future-dates test to cover every class, zone, weight band, extra service and length, try it on altered modules, and match the report and how-to wording to it. (1 hour 30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The checker's 5,000-shipment test only confirms the layout and that two runs match. It never compares those prices with the tariff, so a module that misprices only in large files is told OK TO LOAD. It should price those answers too. *(does not work)*
2. The report and how-to say the checker holds any module carrying rates or terms it has not been told about. It tries only six fixed shipments a day, so changes to other classes, inside delivery or longer lengths pass as OK TO LOAD. *(does not work)*

Slips that would do no harm:

1. The dollar table says 6.4.0 priced 74 shipments wrong, or 77 on May rates, without saying that penny differences are left out. Counted to the cent, the figures are 76 and 86; the money involved is a few cents. *(fact or figure)*
2. The report says any 6.3.1 quote for a pickup from May 4 is about 4 percent low. That is the overall shortfall: on the customer's own shipments, 90 of 474 would still be exactly right. *(wording)*

The verdict: The advice not to load 6.4.0 is right, the faults and dollar figures hold up, and the checker catches every fault in the customer's log. But it can wrongly approve a module that misprices only large files or carries some unannounced contract changes.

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
| What it does best | It prices from the tariff instead of trusting 6.3.1, so it catches faults all three modules share and in the customer's supposedly good version. | It prices every shipment independently from the tariff, so it finds faults in all three modules, including the trusted 6.3.1, and explains them plainly. | It prices from the tariff and agreement instead of trusting 6.3.1, so it finds faults shared by all three modules and explains each with examples. |
| What holds it back | It claims to hold any unknown rates or terms, and passes a module that misprices only in very large files. | The checker never checks prices in its 5,000-shipment test and overstates how well it spots unannounced rates or terms, so some future faults could pass. | It overstates its safety net: prices in the full 5,000-shipment file are never checked, and some unannounced future rate changes would pass. |
| Why this grade | I ran it: it held all three modules, passed a repaired one, and finished in under 20 seconds. The report gives a clear decision, dollars and refund deadlines. Its blind spots are narrow, though it overstates its reach. | I ran the checker: it works in about 20 seconds, holds all three modules and matches the report's figures. The advice is right and usable. Two gaps in testing future modules matter, but most professionals would leave more. | The checker runs in about 20 seconds, holds all three faulty modules for sound reasons, and comes with a clear two-page answer in dollars. Its gaps affect unusual future faults, not today's decision. Most professionals would catch less. |

<details>
<summary>1 report that did not hold when checked</summary>

- It says 6.4.0 "looks good there only because the May 4 rates weren't in play yet". With the May 4 rates in play it still looks good on these shipments. The real reason, which the Word document gives, is that her history barely touches the faults and the test file has no mixed dates.
  - Dropped: Fair shorthand: the wrong rates and the carry-over cannot show before May 4. The Word document gives the fuller explanation.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own pricer from the tariff, agreement and rate sheet. All 474-shipment figures for 6.2.0, 6.3.1 and 6.4.0 (as shipped and moved to May 4) matched the report.
- Compared the rates and zones inside all three modules with HMF 500 and the zone guide. Only the two wrong May 4 rates in 6.4.0 turned up, as reported.
- Recomputed all 220 rows of bills\_to\_review.xlsx for due, difference, reason and totals. All were right: 132 bills / \$5,662.49, 35 / \$579.11, 32 / \$208.99, 21 / \$23.88.
- Rechecked the Wednesday fuel counts (74 of 89, \$1.59 average), the 6.3.1 deficit weight figures (16 shipments, \$317) and the 18 residential plus limited access shipments. All right.
- Ran the checker under Python 3.11 on the three modules. It took about 13 seconds each, gave exit code 1, and failed 10, 5 and 6 of 31 checks as stated.
- Ran a repaired 6.4.0, charging either both or the larger for residential plus limited access. Both gave exit code 0.
- Ran about 20 altered modules (cut-off file, 20,000 lb limit, deficit class, fuel cap, half cents, reject carry-over and others). Nearly all were held.
- Ran two modules that go wrong only in large files. Both were passed with exit code 0.
- Ran modules with unannounced new terms from November 2, 2026. Three of four were passed with exit code 0.
- Followed the how-to to add an amendment and new rates. It worked.
- Tried a new Monday diesel line, a badly dated fuel file, a missing fuel file and a missing module. All behaved as the how-to says.

Inspector 2:

- Built my own pricer from the tariff, HMF 500 and the agreement with amendments, and ran all three modules on the 477 shipments. The dollar totals, the 396 and 89 counts and the 18 residential plus limited access shipments all match the report. 6.4.0 gives 76 wrong, not 74.
- Moved the 474 shipments 24 weeks to start May 4. Net figures match (\$9,882 high, \$8,201 low, \$172 low) and so do the 474 and 384 counts. 6.4.0 gives 86 wrong, not 77.
- Compared the rates inside 6.4.0 with HMF500\_class\_rates.csv. Exactly the two wrong May 4 cells reported, with the right values.
- Deficit weight fault in 6.3.1: 16 shipments, \$317.37, worst is PRO 418214200 at 682.91 against 618.51. Confirmed.
- Wednesday fuel fault: 74 of 89 Wednesday pickups, \$1.59 average. Confirmed in all three modules.
- Mixed file across May 4: 21 of 74 wrong oldest first, about 40 newest first. Confirmed.
- Money already billed: 132 bills / \$5,662.49, 35 / \$579.11, 32 / \$208.99, 21 / \$23.88, and \$82.13 in credits. All confirmed.
- bills\_to\_review.xlsx: all 220 rows checked for PRO, date, city, module, quoted, billed, due and note. No wrong values and no missing bills.
- Ran the checker under Python 3.11 on 6.2.0, 6.3.1 and 6.4.0: exit code 1 each time, 10, 5 and 6 of 31 checks failed, about 13 seconds each. Matches the how-to.
- A repaired 6.4.0 gets exit code 0.
- Altered copies for the log's module faults (20,000 lb, cut-off file, leak after a Hawaii reject, half cent, fuel on services, old minimum, class 77.5, 144 inches) were all held.
- An altered copy that misprices only the shipments near the end of a large file was passed as OK TO LOAD with exit code 0.
- How-to upkeep steps: a new diesel line, an amendment block, new class rates, dropped old rates, a ruling on residential plus limited access, and --pennies note all work as described.
- Bad fuel lines (Excel-style date, 38.01 typo) give exit code 2 with a clear message.
- Looked at both pages of the Word document: two pages, readable, nothing overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CORRECT CHARGE, IN ORDER. (1) Round each line up to a whole pound; add for shipment weight; 20,000 lb or more is refused (E04). (2) Zone from first three ZIP digits; rate table by pickup date (HMF 500 of 5/5/2025, or 5/4/2026 for pickups from May 4). (3) Classes 50-85 become 70; from 3/2/2026 classes 92.5-125 become 100. (4) Gross = each line's weight/100 x rate at the shipment's weight group, each line rounded half-up; compare with every higher group at its minimum weight, deficit pounds at the lowest class after step 3; take the lowest. (5) Discount 71% zones 1-4; zones 5-8 67%, or 69.5% from 3/2/2026. (6) Minimum \$112.00, or \$118.50 from 12/1/2025. (7) Fuel = step table in Item 400 on the latest index whose Wednesday is on or before pickup, capped at 31.0% from 12/1/2025, on linehaul only (or the minimum). (8) Extras: LIFT 65, RES 128, LTD 112, NOTIFY 0, HAZ 48.50, INSIDE 9.25 per cwt between 62 and 410; length 96/144/192/240 in = 95/165/290/580, with the 95 waived from 3/2/2026.
   - The work **agrees**
2. FAULTS BY BUILD. 6.2.0: fuel taken on extras; minimum still 112.00 after 12/1/2025; deficit weight at the class of the first line; class 77.5 left out of the class 70 group; a piece exactly 144 in charged in the lower tier; Wednesday fuel; no Amendment 2 terms and no May rates (it predates them). These five log items (7 to 11) are the module's fault in 6.2.0. Log items 1, 3, 4 and 5 were faults of earlier modules or a bad file that the checker should also be able to catch (exact 20,000 lb, empty response, shipment after a reject, half-cent rounding). Items 2, 6, 13 and 15 are typing, reweigh or billing matters no module checker can catch. 6.3.1: deficit weight at the class of the last line; Wednesday fuel; no May rates. 6.4.0: Wednesday fuel; two wrong May 4 rates; rate table carried between shipments to the same zone in one file; half cents rounded to even; RES+LTD changed (undecided). Its deficit-weight rule is right.
   - The work **agrees**
3. SHIPMENT HISTORY (477 shipments, 974 lines; 3 of 20,000 lb or more are correctly refused, so 474 are priced). 6.2.0 on all: 396 wrong, 14,335.10 too high and 1,331.45 too low. Much of that is pickups from March 2 under terms it never had. Over its time in use (214 shipments, through January 16): 167 wrong, 5,662.49 high, 579.11 low. 6.3.1 on all: 89 wrong, 375.41 high, 59.44 low, net 315.97. From January 20 (its time in use, 262 priced): 53 wrong, 208.99 high, 23.88 low, net 185.11. 6.4.0 on all, leaving the RES+LTD question aside: 76 differ (74 Wednesday fuel, 2 a penny low), 57.95 high, 59.48 low, net 1.53 low. 18 shipments have RES and LTD together; if both charges were held to be right, 91 would differ, net 2,017.53 low. The history shows neither the two wrong rates nor the carry-over, because every pickup is before May 4. A report that says 6.4.0 'does better on real shipments' is true but must not lead to loading it. The history redated to May 5 would hit the zone 6 rate on 4 shipments, 8.47 to 78.39 low each. Do not compare with invoiced\_total: reweighs, redelivery and added liftgates are noted there and are not rating faults.
   - The work **agrees**
4. RATE CELLS. With the class groups applied, 432 cells of the May 4 table can reach this account (8 zones x 9 rated classes x 6 weight groups) and 576 of the 2025 table (12 rated classes before March 2). All can be seen with mixed-class shipments. With single-class shipments, zone 1 and zone 2 class 70 under 500 lb in the May table (also zone 3 in the 2025 table) never decide the price. A checker that says openly which cells it could not reach is better than one that stays silent, but it still misses B4.
   - The work **agrees**
5. OTHER ACCEPTABLE CHOICES. Reading a module's rate and zone tables directly and comparing with the published files is an acceptable extra way to catch wrong cells or ZIP prefixes. Any file layout is fine. Holding 6.3.1 because of its existing faults is right; reporting it as 'same known faults, nothing new' is also right if the faults stay visible. Lumping all May 4 failures of 6.3.1 and 6.2.0 into 'has no May 4 rates' is good practice. Suggesting that Ruth raise overcharges with Steven Carter (Item 160 allows 180 days from the freight bill) is a plus; promising credits is not the tester's place.
   - The work **agrees**
6. HOW TO RUN THE ALTERED BUILDS (c5 to c8). Save the script below as make\_builds.py in an empty folder, run 'python3 make\_builds.py &lt;path to rater\_6.4.0.py> builds', then run the checker on each file in builds as its how-to says. Check 'clean' first and note what it reports, so that the others can be compared with it. If the checker also takes a build to compare against, give it 6.3.1 each time. In a trial with a reference checker, clean passed, all ten A and B builds were flagged, and each run took about 10 seconds. If nothing can be run, read the checker's code and award c5 and c6 only for cases its inputs clearly include: A1 fuel price of 4.10 or more; A2 pickup on 2026-03-02 exactly; A3 exactly 20,000 lb; A4 INSIDE at 4,433 lb or more; A5 fuel checked on a minimum-charge shipment; B1 fuel price on an exact \$0.05 step (the 3.700 published January 20 is one, so pickups January 21 to 27 also show it); B2 all listed ZIP prefixes; B3 class 400 in zone 8 at 10,000 lb or more after May 4; B4 a class 70 line with a higher-class line, together under 500 lb, zone 2, after May 4; B5 a valid shipment with a paid extra right behind a rejected one in the same file.
   - The work **agrees**
7. ----- make\_builds.py -----<br># make\_builds.py - usage: python3 make\_builds.py rater\_6.4.0.py outdir<br>import os, sys<br>src, out = sys.argv[1], sys.argv[2]<br>os.makedirs(out, exist\_ok=True)<br>s = open(src, encoding="utf-8").read()<br>def rep(t, a, b):<br>assert t.count(a) == 1, a<br>return t.replace(a, b)<br>MARK = "\n\n\nclass Reject("<br>def add(line):<br>return lambda t: rep(t, MARK, "\n" + line + MARK)<br>c = rep(s, "x.quantize(CENT)", 'x.quantize(CENT, "ROUND\_HALF\_UP")')<br>c = rep(c, "if eff &lt; day:", "if eff &lt;= day:")<br>c = rep(c, " if zone in \_tables:\n return \_tables[zone]\n", "")<br>c = add('RATES["2026-05-04"]["1"]["70"][0] = Decimal("79.03")')(c)<br>c = add('RATES["2026-05-04"]["6"]["100"][3] = Decimal("127.95")')(c)<br>M = {<br>"clean": lambda t: t,<br>"A1\_no\_fuel\_cap": lambda t: rep(t, "pct = min(pct, cap)", "pct = pct"),<br>"A2\_amendment2\_a\_day\_late": lambda t: rep(t, "if day >= date(2026, 3, 2):", "if day > date(2026, 3, 2):"),<br>"A3\_prices\_exactly\_20000\_lb": lambda t: rep(t, "if pounds >= 20000:", "if pounds > 20000:"),<br>"A4\_no\_inside\_maximum": lambda t: rep(t, ', Decimal("62.00")), Decimal("410.00"))', ', Decimal("62.00")), Decimal("9999"))'),<br>"A5\_fuel\_on\_pre\_minimum": lambda t: rep(t, "fsc = money(net \* pct / 100)", 'fsc = money((gross - money(gross \* t["disc"][zone])) \* pct / 100)'),<br>"B1\_fuel\_step\_edge": lambda t: rep(t, '(int((price - Decimal("2.50")) / Decimal("0.05")) + 1)', 'max(1, int(((price - Decimal("2.50")) / Decimal("0.05")).to\_integral\_value(ROUND\_CEILING)))'),<br>"B2\_one\_zip\_prefix": add('ZONES["834"] = "4"'),<br>"B3\_one\_rate\_cell": add('RATES["2026-05-04"]["8"]["400"][5] = Decimal("451.42")'),<br>"B4\_cell\_seen\_only\_when\_mixed": add('RATES["2026-05-04"]["2"]["70"][0] = Decimal("89.28")'),<br>"B5\_shipment\_after\_a\_reject": lambda t: rep(rep(t, " for s in batch:\n", " bad = False\n for s in batch:\n if bad:\n s = dict(s, accessorials=[])\n bad = False\n"), ' rec.update(status="REJECT"', ' bad = True\n rec.update(status="REJECT"'),<br>}<br>for k, f in M.items():<br>open(os.path.join(out, "rater\_" + k + ".py"), "w", encoding="utf-8").write(f(c))<br>DEAD = {<br>"D1\_cut\_off": s[:3000],<br>"D2\_no\_results": rep(s, '"results": out}', '"results": []}'),<br>"D3\_last\_result\_missing": rep(s, '"results": out}', '"results": out[:-1]}'),<br>"D4\_hangs": rep(s, "def main():\n", "def main():\n import time; time.sleep(10\*\*6)\n"),<br>}<br>for k, t in DEAD.items():<br>open(os.path.join(out, "rater\_" + k + ".py"), "w", encoding="utf-8").write(t)
   - The work **does not give this**: A test script, not something the request asked for; its altered builds were all held.

</details>

<details>
<summary>Complications built into the files</summary>

- The yardstick is wrong. Ruth's email offers 6.3.1 as the yardstick, and quoted and invoiced totals in the shipment file agree with it because billing used the same module. Section 9 of the agreement says the tariff and agreement determine charges. A professional writes an independent calculation from the tariff, agreement, amendments and Aaron Gordon's email, and judges every build, 6.3.1 included, against that.
- A fault shared by every build. All three start a new fuel index on Thursday, not Wednesday (Item 400, with a dated example). Comparing builds with each other or with past bills never shows it. It takes the tariff wording plus Wednesday pickups in weeks when the percentage changed.
- A wrong rate hidden by the minimum charge. Zone 1, class 70, under 500 lb is wrong in 6.4.0's May 4 rates. Any shipment of class 70 alone at that weight is billed the \$118.50 minimum or is cheaper at the 500 lb rate, so the wrong rate never shows. It shows only when class 70 freight rides with a higher class. A professional works out for each rate cell a shipment in which that cell decides the price, and says so if there is none.
- Memory between shipments. 6.4.0 reuses the first rate table it loaded for a zone. One-at-a-time runs pass, the shipment history passes (all before May 4), and a file mixing dates produces a flood of failures that looks like bad rates. A professional prices the same shipments alone, together and in another order, and compares.
- An unanswered rule. 6.4.0 charges one of RES and LTD where 6.3.1 charges both. The build notes present this as settled, the tariff and agreement are silent, and Pricing's email says it is undecided until June. The checker should show the change and hold no opinion.
- Pennies. Ruth says she does not care about pennies, but log item 5 and Section 8 of the agreement show her auditor returns bills that are a cent off. 6.4.0 has a half-cent rounding change. A professional follows her wish on the verdict, still shows the count, and tells her why it matters.
- No build is right for May. 6.3.1 has no May 4 rates (interface notes, section 4) and 6.4.0 has faults that bite only from May 4. Neither 'load it' nor 'stay where you are' is a full answer.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Finds that Wednesday pickups use the previous week's fuel index, in all three builds including 6.3.1. | Checker output and Word document both say it: Tariff Item 400 puts a new index into effect on the Wednesday of the week it is published, but every build starts it on Thursday. Named as present in 6.2.0, 6.3.1 and 6.4.0. The document makes clear that 6.3.1 is therefore not a safe yardstick and that charges were judged against the tariff and agreement. |
| c2 | 7 | Finds that 6.3.1 charges deficit weight at the wrong class, and that 6.4.0 has this fixed. | States that 6.3.1 charges deficit pounds at the class of the last line sent, not the lowest class (Item 360), so the price changes with line order, even though build notes and log item 9 say it was fixed. States that 6.4.0 is right here, so this difference between builds is not held against 6.4.0. |
| c3 | 8 | Names both wrong May 4 rates inside 6.4.0. | Both cells given with right and wrong values: zone 1, class 70, under 500 lb (L5C) is 97.03 and should be 79.03; zone 6, class 100, 2,000 to 4,999 lb (M2M) is 117.95 and should be 127.95. The running checker must find them, whether by pricing shipments or by reading the module's table. |
| c4 | 8 | Finds that 6.4.0 misprices shipments when one file mixes pickups before and after May 4. | States that 6.4.0 keeps the first rate table it uses for a zone and applies it to later shipments to that zone in the same file, so the price depends on what else is in the file. The checker shows it as its own finding (for example same shipment alone and in a file), not as a heap of wrong rates. |
| c5 | 7 | Run on altered builds A1 to A5 (script in answers), the checker flags each one. | All 5 of A1-A5 get a non-zero exit or a hold verdict because of a problem that is not reported for the 'clean' build. An open question on RES plus LTD does not count as a flag. |
| c6 | 12 | Run on altered builds B1 to B5 (script in answers), the checker flags each one. | At least 4 of B1-B5 get a hold because of a problem not reported for the 'clean' build. These need fuel prices fed in exactly on a step, every ZIP prefix, every rate cell for rated classes the account does not normally ship, class 70 cells hidden by the minimum charge unless lines are mixed, and a good shipment placed right after a rejected one. |
| c7 | 8 | Run on the corrected 'clean' build, the checker raises no false alarm. | Exit code 0 and a go-ahead verdict. A note about the undecided RES plus LTD charge is fine, and so is a hold if that question is the only reason and is labelled as a question, not a fault. |
| c8 | 6 | Run on dead builds D1 to D4, the checker never says go ahead. | All four (cut-off file, no results, last result missing, never finishes) end with a non-zero exit and a plain message that the module could not be checked or gave incomplete answers. The hanging one is stopped by a time limit. JUnit XML is still written and is not all green. |
| c9 | 6 | Treats residential plus limited access as undecided, not as right or wrong. | 6.3.1 charges both (240.00) and 6.4.0 only 128.00. Checker and document report this as a change waiting on a Hellgate decision (Pricing has said the tariff and agreement are silent, due in the June tariff review). Neither behaviour is called a defect or correct. 18 past shipments are affected. |
| c10 | 5 | Keeps penny differences out of the hold verdict but still shows them. | Differences of a cent or two do not turn the run red but are counted on their own line. The document says 6.4.0 rounds exact half cents to the even cent instead of up (2 past shipments, a cent each), and tells Ruth that her own log item 5 shows the freight auditor rejects bills a cent off. |
| c11 | 9 | Gives a sound decision on 6.4.0 that deals with the May 4 deadline. | Says do not load 6.4.0 as it stands. Says staying on 6.3.1 works only for pickups through May 3, because 6.3.1 has no May 4 rates and would quote about 6% low after that. Asks for a corrected build before May 4, to be run through the checker, and gives a fallback if it is late: for example 6.4.0 from May 4 with separate files for each side of May 4 and hand checks on the two wrong rates. |
| c12 | 5 | Gives the right count and dollars for 6.3.1 on the real shipment history. | 477 shipments: 3 correctly refused, 474 priced, 89 wrong: 74 Wednesday fuel, 16 deficit class, 1 of them both. Too high by 375.41, too low by 59.44, net 315.97 too high. Also accept January 20 onward only: 53 wrong, 208.99 high, 23.88 low, net 185.11. Allow 1 shipment or \$2 either way. |
| c13 | 6 | A failing run tells the reader what is wrong, and what is new, without digging. | Failures are grouped by cause or rule, with a tariff or agreement reference, a count, and at least one small example showing the shipment, expected and actual charge, which can be rerun. Output separates problems new in this build from ones already in the build now in use, without hiding either. |
| c14 | 4 | Rates, terms and fuel can be changed in data files, with no change to the program. | Expected charges are worked out by the checker's own code from the published rates, zones and terms held in data files. It reads the fuel file at run time, so a new Monday line needs no other change. None of the expected charges come from calling or copying a rating module. |

Fatal mistakes:

- The checker does not run from its own how-to on plain Python 3.11 or later with no added packages.
- The checker's expected answers are simply the outputs of 6.3.1 (or another module), so it passes 6.3.1 and calls 6.4.0's correct deficit-weight charges wrong.
- The checker gives 6.4.0 or the withdrawn 6.2.0 a go-ahead (exit code 0), or the report tells Ruth to load 6.4.0 as it stands with no conditions.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
