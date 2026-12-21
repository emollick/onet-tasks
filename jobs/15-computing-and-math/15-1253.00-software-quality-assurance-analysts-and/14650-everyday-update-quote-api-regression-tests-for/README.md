# Update quote API regression tests for release 26.9

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14650

> **O\*NET task:** Update automated test scripts to ensure currency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a freight carrier's automated rate-quote and pickup test scripts and test data up to date for a new software release and tariff. |
|:---|:---|
| Employer (invented) | Fort Industry Motor Freight, Toledo, OH |
| To hand over | Updated pytest suite (three Python files and a CSV of test cases) with a one-page change log |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **12 minutes**, so 98.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 12 minutes, 12 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Rate Quote regression sync, Tuesday, September 15, 2026**  
> Notes by Priya Weber (priya.weber@fortindustryfreight.com)  
> There: Priya, Ruben Jackson, Elijah Santos, Ann Salazar
>
> Thanks, everyone, for a quick and cheerful half hour.
>
> - Elijah's 26.9 build went onto QA yesterday. It goes to production Sunday, September 27.
> - The nightly went red as expected: 45 failed, 2 passed, 3 skipped. The service is fine. Our scripts are still written for 26.6, and some of the dates in them have gone by.
> - Ann confirmed the 500-L tariff extract is final.
> - Elijah kindly made us a local build, so nobody has to queue for QA.
>
> **Action item (you, please, by Friday the 18th)**
>
> Bring the Rate Quote & Pickup regression suite up to date for 26.9, so we can put it back on the nightly and trust it.
>
> - Update the four files we have: `conftest.py`, `test_quotes.py`, `test_pickups.py` and `quote_cases.csv`. Keep the names and layout, since the nightly job picks them up as they are.
> - Take expected prices from the tariff, not from whatever the service answers. That's how we'd catch a bad rate.
> - Where 26.9 brings in a rule no script covers yet, add a test in the same style.
> - Please sort out the dates so we aren't bumping them by hand every month.
> - It should run clean against the local build with plain `pytest`.
>
> Ruben will review and merge. He'd like a short `CHANGES.md` with it: what was updated, retired, added or left on hold, and the ticket behind each. A page or so is plenty.
>
> So, back to Ruben and me: the four updated files plus `CHANGES.md`.
>
> Everything is in the folder: the current suite, Elijah's release notes and API spec, Ann's tariff workbook and the local build. Thank you for taking this one. I know it's a fiddly release, and I'm really glad it's with you!
>
> Priya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FIMF\_500-L\_QA\_tariff\_extract.xlsx](inputs/FIMF_500-L_QA_tariff_extract.xlsx) · Excel workbook, 13 KB
- [Release\_26.9\_notes.docx](inputs/Release_26.9_notes.docx) · Word document, 39 KB
- [conftest.py](inputs/conftest.py) · Python code, 3 KB
- [quote\_cases.csv](inputs/quote_cases.csv) · CSV table, 3 KB
- [quote\_service\_26\_9\_local.py](inputs/quote_service_26_9_local.py) · Python code, 16 KB
- [rate\_quote\_api\_26\_9.yaml](inputs/rate_quote_api_26_9.yaml) · YAML, 10 KB
- [test\_pickups.py](inputs/test_pickups.py) · Python code, 2 KB
- [test\_quotes.py](inputs/test_quotes.py) · Python code, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHANGES.md](output/CHANGES.md) · text, 4 KB
- [conftest.py](output/conftest.py) · Python code, 6 KB
- [quote\_cases.csv](output/quote_cases.csv) · CSV table, 3 KB
- [test\_pickups.py](output/test_pickups.py) · Python code, 3 KB
- [test\_quotes.py](output/test_quotes.py) · Python code, 9 KB

Covering note. The graders had it too.

> Priya, Ruben,
>
> The Rate Quote & Pickup suite is updated for 26.9. With Elijah's local build running, plain `pytest` gives **89 passed, 1 skipped**. I had no access to QA, so please do one run there before it goes back on the nightly.
>
> - **Prices:** I worked out every expected price from Ann's tariff workbook, separately from the service, then compared the two. They agree.
> - **Same freight, new classes:** I kept the weights and dimensions of the existing cases. Density rating moves 14 of the 25 remaining cases to a different class; Q-001, for example, goes from 70 to 92.5.
> - **Dates:** They are now worked out from today, so there is nothing to bump. I ran the suite on simulated dates, including weekends, New Year and a leap day, and it passed each time.
> - **On hold:** Only the second-cancel test (RQ-2240) is still skipped, until 26.11. The two RQ-2188 cases are back on and pass.
> - **Does it catch mistakes?** I put about 40 deliberate faults into a copy of the local build, such as old fees, a wrong rate and shifted limits. The suite failed on every one.
>
> **Before you merge**
> 1. **Rate coverage is partial.** The nightly prices about 30 of the 260 tariff rates, so a wrong rate elsewhere would not show. I checked all 260 once on the local build and they match the workbook.
> 2. **CSV columns changed.** `class` is gone because 26.9 refuses it. `exp_class`, `exp_break` and `exp_deficit` are new, and `exp_accessorial` now lists each charge. File names and layout are the same.
> 3. **The history line in `conftest.py` has no name or exact date.** Please fill those in.
>
> **Question for Elijah**
> - Which error should a quote get when the origin or destination has no postal code? The service answers LANE_NOT_SERVED, but the notes and spec point to FIELD_REQUIRED. It has no ticket, and I added no test for it.
>
> `CHANGES.md` lists what was updated, retired, added and held, with the ticket for each.
>
> Files are in output/:
> - conftest.py
> - test_quotes.py
> - test_pickups.py
> - quote_cases.csv
> - CHANGES.md

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The tests run clean, every expected price matches the tariff, dates look after themselves, and deliberately planted faults were caught. The loosely worded defect note still leads the developer to the right place.
- **Nothing** (counts). The updated tests run clean on the local build, prices follow the tariff, the new rules are covered and dates look after themselves. One loosely worded remark about a possible defect changes nothing in the tests.
- **Nothing**. I ran the tests against the local build: 89 passed, with one skipped for a known defect. The new rules are covered and dates now set themselves. One loosely worded note about a possible defect changes nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The change note says any quote whose origin or destination lacks a postal code gets the wrong error. A completely empty origin or destination gets the right one; only a partly filled or blank one fails. The note should give the exact request. *(fact or figure)*

The verdict: The updated tests run clean, every expected price matches the tariff, and the dates no longer go stale. The only flaw is a side note in the change summary that describes a possible service defect slightly too broadly.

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
| What it does best | Every price is worked out from the tariff, every new rule is tested at its exact limits, and the suite runs clean with self-adjusting dates. | Runs clean on any date, takes its prices from the tariff, and catches small planted faults at every new 26.9 rule boundary I tried. | Every price comes from the tariff, boundaries of each new rule are tested, and the suite runs clean with dates that never need bumping. |
| What holds it back | The possible-defect note describes the missing postal code case a little too broadly and does not give the exact request that triggers it. | The possible missing-postal-code defect is described loosely, without the exact request that triggers it, and no held test was left for it. | The note on a possible missing-postal-code defect is slightly loose about which request triggers it, and the change note is dense. |
| Why this grade | I ran it: 89 passed, 1 rightly on hold. It covers each release change, keeps the file layout, fixes the dates for good, and gives the reviewer a short, candid note that flags a possible new defect. | All four files work unchanged in the nightly job, passing on weekends and at year end. Every new rule is tested at its edges, and the one-page note is honest about gaps and flags a likely new defect. | I ran it: 89 passed, one properly on hold. It covers every service change in the release, fixes the dates for good, flags a likely new defect and admits its gaps. Most testers would cover fewer edge cases. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The updated tests ran clean against the local build, and every expected price in the case file matched my own calculation from the tariff. Dates now roll forward automatically. The loosely worded possible-defect note changes nothing in the tests.
- **Nothing** (the middle answer). The updated tests run clean on the local build, and recalculating every listed price case from the tariff matched. New rules are covered and dates look after themselves. The loosely worded defect note is still clear enough to act on.
- **Nothing**. The tests run clean against the local build, and every expected price matches my own calculation from the tariff. Dates now update themselves and the new rules are covered. The loosely worded defect note still leads to the right question.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Send the empty and blank-postal-code variants to the local build, then correct the defect note and the message to Elijah, adding one exact request and its reply.
- **12 minutes** (counts). Send the empty, blank and other-fields-only address variants, then correct the note and the question to Elijah to say exactly which fail, with one sample request and reply.
- **12 minutes**. Re-send the variants, then reword the note and the message's question to say exactly which blank or incomplete addresses get the wrong error, adding one sample request and reply.

### Confirmed mistakes

Mistakes that matter:

1. The possible-defect note says any quote whose origin or destination lacks a postal code gets the wrong error. A completely empty origin or destination gets the right one; only a blank postal code or other fields alone trigger it. No exact request is given. *(fact or figure)*

The verdict: The updated test suite is sound: it runs clean, every expected price matches the tariff, dates maintain themselves and the new rules are covered. One possible-defect note is too broad, so the developer could try the simplest case and not see the problem.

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
| What it does best | Every expected price matches the tariff workbook, and the suite runs clean with self-updating dates and strong tests at each new limit. | The suite runs clean, takes prices from the tariff rather than the service, and tests nearly every new 26.9 rule right at its limits. | The suite runs clean on the local build, with tariff-derived prices, self-updating dates, and boundary tests for nearly every new 26.9 rule. |
| What holds it back | The possible postal-code defect is described loosely in the message, with no exact request to reproduce it and no held test. | The possible-defect note about missing postal codes is slightly too broad and gives no exact request to reproduce it. | The possible-defect note about missing postal codes is slightly too broad and gives no exact request to reproduce it. |
| Why this grade | I ran it: 89 passed, 1 rightly skipped. My own recalculation from the tariff matched all 32 priced cases. New rules are tested at their limits, and gaps are stated openly. The loosely worded defect note costs little. | I ran it: 89 passed, 1 rightly skipped. Dates update themselves, new rules are tested at their limits, and the change note is short and honest about gaps. The one loose defect note barely affects use. | I ran it and got 89 passed, 1 skipped, as claimed. It covers the new rules thoroughly, fixes the dates for good and states its limits honestly. The only confirmed error is one loosely worded side note. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran plain `pytest` against the local build: 89 passed, 1 skipped (RQ-2240), as claimed. The original suite gives 45 failed, 2 passed, 3 skipped, as stated.
- Repriced all 32 CSV cases and both two-class tests from Ann's workbook with my own code: class, break, deficit, linehaul, fuel, accessorials, total and transit all match.
- Compared all 260 rates in the workbook with the local build: 0 differences. (My first report stated this before the comparison had finished; the completed output confirms it.) The suite prices 31 of them, so 'about 30' is fair.
- Compared old and new CSV: freight is unchanged in the 25 cases kept, and exactly 14 change class, as claimed.
- Ran suite and service together on 21 simulated dates covering every weekday, weekends, New Year and 29 February 2028: 89 passed, 1 skipped every time.
- Put 34 faults into a copy of the service (old fees, shifted limits, rounding, minimum, fuel, validation and others): 29 caught, 5 survived. The survivors do not contradict the claim, which was about the author's own faults. They were: width left out of the longest-side check, token expiry ignored (disclosed as uncovered), break test changed to 'over' instead of 'at least' (same results), a `freightClass` field accepted, and no deficit weight into M5M.
- Checked CHANGES.md against the release notes tickets and the code: updated, retired, added and held entries are accurate.
- Tried to reproduce the 'possible defect' on missing postalCode: the result depends on how it is missing, and the simplest case does not behave as described.

Inspector 2:

- Ran the submitted suite with plain pytest against the local build: 89 passed, 1 skipped, as claimed. The old suite gives 45 failed, 2 passed, 3 skipped, as stated.
- Recalculated all 32 priced CSV rows (class, break, deficit, linehaul, fuel, accessorials, total, transit) from the tariff workbook with separate code: all match.
- Recalculated both two-class tests (1046.93 and 506.01): both match.
- Compared the kept cases with the original CSV: 25 kept, freight unchanged, 14 change class, as claimed.
- Counted the tariff rates exercised by the priced tests: 31 of 260, which fits the disclosed 'about 30'.
- Ran the suite on nine simulated dates (Friday, weekend, New Year, leap day, midweek): 89 passed, 1 skipped each time.
- Put 38 faults into copies of the local build: 29 caught, 9 missed. Missed: ship date of today refused, pickup date of today refused, Sunday pickup accepted, expired token accepted (disclosed in CHANGES.md), unserved origin accepted, wrong code for an unreadable ship date, freightClass accepted, and two changes with almost no effect. None contradicts a claim in the work.
- Could not check the author's own claim of about 40 faults all caught, because that set was not handed in.
- Checked CHANGES.md ticket numbers, retired, added and held lists against the release notes and the test files: consistent.
- Tried quotes with the postal code missing in four ways: an empty origin or destination object behaves differently from what the defect note says.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Re-baselined priced cases from the 500-L workbook, class by density (case, class, net linehaul / fuel / total): Q-001 cl 92.5 238.15/67.87/306.02; Q-002 cl 125 411.08/117.16/528.24; Q-003 cl 70 109.00/31.07/140.07; Q-004 cl 50 627.23/178.76/805.99; Q-005 cl 55 725.29/206.71/932.00; Q-006 cl 60 294.02/83.80/377.82; Q-007 cl 60 1174.94/334.86/1509.80; Q-008 cl 92.5 333.38/95.01/546.39; Q-009 cl 175 442.84/126.21/791.05; Q-010 cl 100 334.78/95.41/526.69; Q-011 cl 100 500.65/142.69/813.34; Q-012 cl 250 738.84/210.57/949.41; Q-013 cl 300 596.74/170.07/766.81; Q-015 cl 100 309.98/88.34/398.32; Q-016 cl 100 422.29/120.35/542.64; Q-017 cl 175 109.00/31.07/178.07; Q-018 cl 92.5 497.12/141.68/638.80; Q-019 cl 92.5 331.21/94.39/550.60; Q-020 cl 70 355.77/101.39/697.16; Q-021 cl 100 258.68/73.72/332.40; Q-022 cl 92.5 443.65/126.44/570.09; Q-023 cl 92.5 615.90/175.53/791.43; Q-024 cl 70 718.01/204.63/922.64; Q-025 cl 400 443.35/126.35/798.70; Q-026 cl 400 222.00/63.27/285.27. 28.5% fuel, 62% discount, \$109 minimum. Each figure was computed from the workbook and matches the local build.
   - The work **agrees**
2. Q-014 (12,400 lb, M10M) can no longer be priced: 10,000 lb and over returns 422 VOLUME\_REFERRAL. It leaves the priced cases and becomes a limit check (9,999 lb gives 201, 10,000 lb gives 422), replacing the old 20,000 lb test.
   - The work **agrees**
3. Two-line tests: 480 lb + 710 lb to Pittsburgh with LGD rates at classes 100 and 175, linehaul 722.90, fuel 206.03, total 1046.93. 620 lb + 290 lb to Chicago rates at 70 and 175 with 90 lb deficit at class 70, linehaul 393.78, fuel 112.23, total 506.01.
   - The work **agrees**
4. Q-003 and Q-017 come off hold because RQ-2188 is fixed; fuel on the \$109.00 minimum is 31.065, rounded half up to 31.07. test\_cancel\_twice\_refused stays skipped because RQ-2240 is open until 26.11.
   - The work **agrees**
5. Quotes move to /v3/quotes with a bearer token, renamed fields, charges[] and total.amount, 422 error codes, FQ##-####### numbers and 15-day validity. Pickups stay on /v2 with X-API-Key and 400 single-string errors.
   - The work **agrees**
6. Pickup window boundary moves from 60 to 120 minutes: exactly 2 hours gives 201, 119 minutes gives 400 with 'pickup window must be at least 120 minutes'. Fixed dates (Sept 9, 10, 12 and 14, 2026) become dates computed from today, skipping weekends.
   - The work **agrees**
7. Class tests are retired (class is no longer sent). New coverage: class sent gives FIELD\_NOT\_ALLOWED, missing dimension gives DIMENSIONS\_REQUIRED, /v2/quotes gives 410, API key on v3 gives 401, density tiers including classes 65 and 85 that no current case reaches, weekend ship date, and overlength at 96 in (\$125) and 144 in (\$240).
   - The work **agrees**
8. Q-019 (100 in crate) now carries OVL \$125.00 and Q-020 (150 in) and Q-025 (96 in) carry \$240.00 and \$125.00. Descriptions naming an old class or 'no overlength' need rewording to match.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
