# Write a phone-line disaster recovery plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Telecommunications Engineering Specialists](../README.md) › everyday assignment for O\*NET task 16060

> **O\*NET task:** Develop, maintain, or implement telecommunications disaster recovery plans to ensure business continuity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the disaster recovery plan for a gas company's ten phone numbers, answered by an outside call center, including a one-page sheet for its control desk. |
|:---|:---|
| Employer (invented) | Halvorsen Contact Services, Las Cruces, NM |
| To hand over | Telecommunications disaster recovery plan (Word document) with a one-page Gas Control sheet as its last page |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **35 minutes**, so 97.6% of a person's time is saved (three judges: 30 minutes, 35 minutes, 37 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Pamela Wheeler, Tres Hermanas Gas Company  
> **To:** Telecom Engineering, Halvorsen Contact Services, Las Cruces  
> **Cc:** Jessica Rodriguez  
> **Date:** Tuesday, October 13, 2026  
> **Subject:** DR plan for our phone lines
>
> Hi there,
>
> Now that the new contract's signed, it's time for the disaster recovery plan for our phone lines, the one Exhibit F asks for. Skip last year's. It was all about the old phone system in your Las Cruces building, and you've moved since. Fresh start.
>
> What I'm after is the plan itself, as a Word doc, finished enough that I can drop it into our emergency plan before it gets cold. It should cover all ten of our numbers and what happens to each one if the building, the network, the phone platform or a carrier goes away. Section F.4 has the list of what needs to be in there.
>
> Two sets of people will really use it: your NOC at 2 in the morning, and Richard Carroll's crew on our Gas Control desk. So keep the steps short and say who does what. Richard's folks only need their one page. Make it the last page so they can print it and tape it up by the phones.
>
> A few other things:
>
> - January is what we plan for. The storm weekend of the 23rd was the worst I've seen here, and I'd like to see that you could have carried it from the other sites. If it's thin anywhere, just say so and tell me what you're doing about it.
> - Our Las Cruces office number (575-555-0158) only came over to you in September, so it isn't in the January calls. It gets about 20 calls a day.
> - Please put the fall test in with an actual date. Any weekday works for us except Mondays and Veterans Day.
>
> Jessica says she's put everything from your side in the folder along with the exhibit: the number list, circuits, winter staffing, January calls, the April test, contacts and some notes from Sean.
>
> Friday the 23rd would be great if you can swing it.
>
> Thanks!  
> Pam

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Circuit\_and\_equipment\_inventory.xlsx](inputs/Circuit_and_equipment_inventory.xlsx) · Excel workbook, 10 KB
- [Contacts\_2026-10.xlsx](inputs/Contacts_2026-10.xlsx) · Excel workbook, 8 KB
- [Exhibit\_F\_Continuity\_of\_Telephone\_Service.pdf](inputs/Exhibit_F_Continuity_of_Telephone_Service.pdf) · PDF, 6 KB
- [Recovery\_site\_staffing\_winter\_2026-27.xlsx](inputs/Recovery_site_staffing_winter_2026-27.xlsx) · Excel workbook, 7 KB
- [Sean\_Harper\_failover\_notes.eml](inputs/Sean_Harper_failover_notes.eml) · email, 3 KB
- [THGC\_failover\_test\_results\_Apr2026.docx](inputs/THGC_failover_test_results_Apr2026.docx) · Word document, 38 KB
- [THGC\_interval\_calls\_Jan2026.csv](inputs/THGC_interval_calls_Jan2026.csv) · CSV table, 410 KB
- [THGC\_numbers\_and\_routing.xlsx](inputs/THGC_numbers_and_routing.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [THGC\_Telephone\_DR\_Plan\_2026-10-23.docx](output/THGC_Telephone_DR_Plan_2026-10-23.docx) · Word document, 127 KB

THGC\_Telephone\_DR\_Plan\_2026-10-23.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="THGC_Telephone_DR_Plan_2026-10-23.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="THGC_Telephone_DR_Plan_2026-10-23.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Pam,
>
> The plan is attached as an 18-page Word document. It covers all ten numbers, and everything on the F.4 list is in there. Richard's page is the last one, ready to print and tape up.
>
> **Could we have carried the January storm?** Yes. This winter's staff at the other sites could have covered every hour of January 23 to 25 at the Exhibit F level. It is thin in three places:
> - **Storm weekends, daytime:** Saturday's peak needed 10 emergency agents and we have 11. Four of those 11 work from home in Las Cruces, in the same storm. If one can't sign in we still meet the level; if two can't, we miss it.
> - **Monday to Thursday, after 11 p.m.:** A storm like January's needs five agents, and five are on shift. There is no spare.
> - **Your four local numbers:** The phone system moved out of our Las Cruces building, but these numbers still come in through it. If the building goes, they redirect over 10 lines. January's peak was 8, and your office number adds one or two.
>
> Section 5 has the fixes. The owners and dates are ones I set, and those people haven't confirmed them yet. The extra staffing, extra lines and new cabling route also need Kyle Bishop's approval.
>
> **Fall test:** Tuesday, November 10, 9:00 to 11:30 a.m. and 8:00 to 10:00 p.m. The backup dates are November 12 and 13, and the plan serves as your written notice. The evening part tries the last-resort route for the first time, so real emergency calls will ring at Gas Control for up to 10 minutes. Richard will need extra people on.
>
> **What I need from you by November 6:**
> 1. **Can your IT add our Pueblo office to the LeakDesk allow list?** It's been with them since May 11. Until it's done, two of Pueblo's six emergency agents have to phone their tickets to Gas Control. The address range is in open item 2.
> 2. **Who is the phone company for Gas Control's 575-555-0190?** If it's Border Valley, one switch failure could take out that line along with your local numbers. Please send a mobile number for the desk too.
> 3. **What email addresses should the hourly updates go to,** for you and for Gas Control?
> 4. **How many people can answer at Gas Control at once, and how would they handle Spanish calls?** In a last resort they have six lines for everything. At January's storm peak, about 3 in 10 callers wouldn't get through on the first try.
> 5. **Who can put the 888 emergency number on your website at night?**
>
> The plan includes account numbers and the conference code, so please limit who gets copies.
>
> Telecom Engineering, Halvorsen Contact Services
>
> Attached: `output/THGC_Telephone_DR_Plan_2026-10-23.docx`

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 5 | 2 |
| Without it | 33 minutes | 5 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **33 minutes**. The plan is complete, well organised and honest about weak spots. But a few emergency steps would send night staff the wrong way or leave local gas-leak lines dead, so those lines need correcting before it is filed.
  - Where the local phone circuit fails and automatic forwarding doesn't work, tell staff to ask Border Valley to forward the numbers by hand, before concluding nothing can be done. (8 minutes)
  - In the building-lost steps, add a Dallas outage as a reason not to shut the local circuit, unless forwarding already points to Phoenix. (5 minutes)
  - Correct the evacuation steps: customer service agents' home kits are in the building by day, so say to carry them out if safe, and note the risk of losing them. (10 minutes)
  - Settle the two conflicting rules on when emergency calls may return to Las Cruces while it is running on its last backup link. (6 minutes)
  - Raise the pass mark for the cellular backup test to about 30 Mbps down and 13 up, so a link that is too slow isn't approved. (4 minutes)
- **33 minutes** (counts). The plan is complete, clear and well supported, and the Gas Control page is ready to print. But a few emergency steps could send night staff the wrong way and leave local gas-leak lines dead, so those need correcting first.
  - Where the local circuit fails and automatic forwarding does not work, tell staff to ask Border Valley to forward the numbers by hand before assuming nothing can be done. (8 minutes)
  - In the building-lost steps, add an exception for a Dallas outage: keep the local circuit up, or confirm forwarding goes to Phoenix, before shutting it. (7 minutes)
  - Say what happens to home-working kits in a daytime evacuation: carry them out only if safe, and warn that customer service recovery is weaker if they are lost. (12 minutes)
  - Settle the two conflicting rules on when emergency calls may return to Las Cruces while it is running on its last backup link. (6 minutes)
- **36 minutes**. The plan is complete, clear and well worked out, and the Gas Control page is ready. But a few emergency steps could send night staff the wrong way and leave gas-leak callers stranded, so those need short corrections first.
  - In the local-circuit failure steps, add: if automatic forwarding fails, phone Border Valley and ask for forwarding by hand, before concluding their switch is down. (8 minutes)
  - In the building-lost steps, add an exception: while Dallas is down, leave the local circuit on unless forwarding already points to Phoenix. (6 minutes)
  - Make the two rules agree on when emergency calls may return to Las Cruces while it runs only on its cellular backup link. (8 minutes)
  - Tell evacuating customer service agents to take their home-working kits only if safe, and note that a daytime fire could destroy kits the recovery relies on. (10 minutes)
  - Raise the November test's pass mark for the cellular backup link to about 30 Mbps down and 13 up, so a too-slow link is not approved. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. If the local circuit fails and automatic forwarding does not work, the plan sends staff to a page saying nothing can be done. They should ask Border Valley to forward the numbers by hand, which takes about 34 minutes. *(reasoning or advice)*
2. The building-lost steps say to shut the local circuit even if it works, without excepting a Dallas outage. Local emergency calls would then forward to a dead site. The circuit should stay up, or forwarding should go to the Phoenix spare number. *(missing)*
3. With both main links down, step 8 lets emergency calls return to Las Cruces on its last backup link. The going-back section also requires the cause fixed, 60 steady minutes, Kyle Bishop's approval and no cold snap. Staff get two conflicting rules. *(reasoning or advice)*
4. The cellular backup test passes at 24 Mbps down and 10 up, which is just the expected load. Under the company's 80% loading rule it should measure about 30 down and 13 up, so a too-slow link could be approved. *(fact or figure)*
5. Evacuating customer service agents are sent home to their kits, but agents only take the kits home at night. The plan should tell them to carry kits out if safe, and warn that a daytime fire could destroy equipment the recovery depends on. *(missing)*

Slips that would do no harm:

1. The page 1 summary says only two pieces are unproved. The installed cellular backup unit has also never been tested in a failover, as the plan admits later. *(fact or figure)*
2. The outcome table says office-number callers will be told to use the customer service line, 888-555-0150, if Border Valley's switch fails. No step tells anyone to do this; every instruction gives only the emergency line. *(missing)*
3. The power-loss table promises a gap of a few seconds on local numbers during a planned move. The only test took 40 seconds, and the plan elsewhere says about one minute. *(fact or figure)*

The verdict: A thorough, well-organized plan: its staffing, fuel and line figures check out, it admits its thin spots, and the test date is valid. A few emergency steps need correcting first, because in less common failures they could leave local gas-leak numbers unanswered.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Turns scattered records into short, timed, named steps for every failure, with an honest hour-by-hour check against the January storm. | It covers every event Exhibit F lists with short, timed, named steps, and proves January staffing hour by hour while openly naming the thin spots. | Short, timed, named steps for every failure, backed by an honest hour-by-hour check against the January storm and a tape-up Gas Control page. |
| What holds it back | A few fallback branches mislead, notably sending staff to a "nothing can be done" page when a manual redirect would restore local emergency numbers. | A few emergency branches mislead, notably a failed local-circuit redirect sending staff to a page saying nothing can be done. | If the local circuit fails and automatic forwarding does not work, staff are sent to a dead-end page instead of requesting manual forwarding. |
| Why this grade | It covers everything the contract lists, is easy to use at 2 a.m., and openly names weak spots. The errors sit in rarer double-failure branches and need a short correction, not a rewrite. | Everything asked for is there, the storm figures match the call data, and the gas desk page is ready to tape up. Some rare combined failures have wrong or conflicting steps, fixable with short edits. | It covers everything the contract lists, is easy to follow at 2 a.m., and openly shows where capacity is thin. A few emergency steps conflict or miss a fallback, but these are quick corrections most professionals' plans would also need. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The plan is complete, and its January staffing case is clear. But one night-time instruction could send emergency calls to a dead number, and the November test needs safer wording and a correct pass mark. These are short edits.
  - In the lost-building steps, and the fuel-outage steps that reuse them, tell the night team not to shut the local phone circuit while Dallas is down, unless forwarding already points to Phoenix. (10 minutes)
  - Add to the November test a warning that the morning circuit shutdown and the night network unplugging can cut off real emergency calls, with a check for live calls first. (10 minutes)
  - Raise the November pass mark for the cellular backup link to about 30 Mbps down and 13 up, so a link that is too weak cannot be approved. (5 minutes)
  - Change the evacuation step so customer service agents take their home-working kits with them if safe, and say what happens if kits are left inside. (5 minutes)
- **35 minutes** (counts). The plan is complete, clear and well grounded, covering all ten numbers and the January storm. But one emergency step could send gas leak calls to a dead number, and a few test and evacuation instructions need short corrections.
  - In the lost-building and fuel-shortage steps, tell the night team not to shut the local phone circuit while the Dallas data center is down, unless forwarding has been moved. (10 minutes)
  - Warn the client that the morning circuit shutdown and evening link test can cut off real emergency calls, and have staff check lines are clear first. (10 minutes)
  - Raise the November pass mark for the cellular backup link to about 30 Mbps down and 13 up, so a weak link is not approved. (5 minutes)
  - Correct the daytime evacuation step so customer service agents take their laptop kits with them if safe, and say what happens if kits stay inside. (10 minutes)
- **37 minutes**. The plan is complete, clear and well worked out, including January staffing. But a few emergency and test instructions could strand or cut off gas emergency calls, so those lines need short corrections before it is filed.
  - In the lost-building steps, tell the night team not to shut the local phone circuit when the Dallas data center is down, or emergency calls forward to a dead number. (8 minutes)
  - Fix the evacuation steps so customer service agents take their laptop kits when safe, and say what happens if the kits are left inside. (12 minutes)
  - Warn the client that the morning and late-evening tests can also cut off real emergency calls, and have staff check the lines are quiet first. (12 minutes)
  - Raise the November pass mark for the cellular backup link to about 30 Mbps down and 13 up, matching the plan's own loading rule. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The lost-building steps tell the night team to shut the local phone circuit even if it works, with no exception for when the Dallas data center is down. Emergency calls would then forward to a dead number. Section 2.4 says to leave the circuit up. *(reasoning or advice)*
2. The November test passes the cellular backup link at 24 Mbps down and 10 up. That is the bare load. Under the plan's own 80% loading rule it needs about 30 down and 13 up, so an inadequate link could be signed off. *(fact or figure)*
3. The client is warned about live calls only for the last-resort part of the test. Shutting the local circuit in the morning and unplugging both network links at night can also cut off real emergency calls in progress, and neither carries a warning. *(missing)*
4. Evacuated customer service agents are sent "home to their at-home kits", but the staffing sheet says they take the kits home each night. In a daytime evacuation the kits may be left inside, and customer service cannot meet its target without at least five. *(reasoning or advice)*
5. If the local phone company's switch fails, the plan says office-number callers are told to use 888-555-0150. No step or Gas Control instruction has anyone tell them; only the emergency number is publicized, so office callers get no direction or ring the emergency line. *(missing)*

Slips that would do no harm:

1. For a planned move during a long power cut, the plan promises a gap of a "few seconds" on local numbers. The only test took 40 seconds, and the plan says about a minute elsewhere. It is still well within the limit. *(fact or figure)*
2. The lost-building results mark the office number, 575-555-0158, as "Met in April". It only moved to Halvorsen in September and has never been tested, as the footnote admits. It should read "Expected to meet". *(fact or figure)*

The verdict: A thorough, usable plan: the January staffing figures hold up, weak spots are disclosed and the test date is valid. Before filing, fix the building-loss steps for when Dallas is down, the cellular test's pass mark and the missing warnings about dropped emergency calls.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Short, timed, named steps for every failure, plus an honest hour-by-hour check of whether the other sites could have carried the January storm. | Short, timed, named steps for every failure, backed by an honest hour-by-hour check that the other sites could have carried the January storm. | It gives short, timed, named steps for every failure and an honest hour-by-hour check that other sites could have carried the January storm. |
| What holds it back | The lost-building steps omit the exception for Dallas already being down, and the November cellular test would pass a link that is too small. | The lost-building steps omit the exception for Dallas already being down, so following them could forward local emergency calls to a dead number. | The lost-building steps shut the local circuit with no exception for Dallas being down, which could send emergency calls to a dead number. |
| Why this grade | It covers all ten numbers and every contract item, admits where cover is thin, and gives each crew usable pages. The confirmed mistakes mostly affect rare double failures or test details and need only short corrections. | It covers all ten numbers and every contract item, proves storm capacity, admits thin spots and gives Gas Control a usable page. The faults mostly involve rare double failures or test details, fixable with a few added lines. | It covers all ten numbers and every required event, with sound capacity figures and a usable Gas Control page. A few gaps in rare double failures and in the test's safeguards need quick corrections before filing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the Tier 1 busy hours from the January CSV (85, 73, 51 and 25 calls): all match the plan
- Ran Erlang C for every Tier 1 window and every hour of Jan 23-25: agents needed, % answered, the 11 hours Lubbock alone falls short, and the one- and two-absent cases all match
- Recalculated Tier 2: 248+3 calls weekday needs 21 agents, 105 calls Saturday needs 10, and 16 agents carry about 45%: all match
- Gas Control blocking with six lines at 85 calls an hour: about 31%, matches '3 in 10'
- Generator fuel: 34 h run time, 390 gal left at hour 12, about 160 gal at hour 25: correct
- WAN-2 and WAN-3 loads against NS-114: section 5 is correct, but the WAN-3 test pass mark in section 6 is not
- Checked every phone number, email address and circuit ID against inputs/: no mismatches
- Fall test date, 10-business-day notice, barred hours, backup dates and results date: comply with F.6 and the brief
- Event steps against Sean Harper's notes and F.3/F.5 (redirect targets, Corvane dependency, last-resort order, authority): consistent apart from the items listed
- Rendered the document: 18 pages, page references correct, Gas Control page is last and fits one page, chart matches the data
- All F.4 items (a) to (g) are present

Inspector 2:

- Recomputed the January busy hours by tier and window from the CSV: 85, 73, 51 and 25 for Tier 1, and 248 and 105 for Tier 2. All match the plan.
- Re-ran Erlang C on window-average handling times. Agents needed (11/10/8/5 for Tier 1, 21/10 for Tier 2), service percentages and the 85%/72%/76%/45% thin-spot figures all reproduce.
- Replayed January 23-25 hour by hour. The total is 2,247 calls, need never exceeds available agents, and Lubbock alone falls short for 11 hours. The chart and text are right.
- Checked trunks, redirect paths, WAN-2, WAN-3, Lubbock and Pueblo links, and Gas Control line blocking (about 3 in 10). All reproduce from the inventory and NS-114.
- Checked generator run time (34 h), fuel-call deadline, and the gallons left at hours 12 and 25. All correct.
- Compared phone numbers, circuit IDs, account numbers, tiers, hours and routes with the inputs. No errors found.
- Checked the test dates: November 10, 2026 is a Tuesday, gives at least 10 business days' notice, avoids the barred hours, and the December 1 report date fits 15 business days.
- Checked F.4 (a) to (g): every section is present. The document renders at 18 pages, the page references are right, and the Gas Control sheet is one page and last.
- Walked each event procedure against Sean Harper's notes and the other procedures. Found a conflict when Dallas is down, and a 0158 instruction that nobody carries out.
- Viewed all 18 rendered pages. No overlaps, clipping or unreadable parts.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tier 1 Busy Hours (0142, 0121, 0147 and 0170 added by clock hour) and agents needed by Erlang C for 80% in 30 seconds: weekday day 85 calls (Fri Jan 23, 17:00), 11 agents; weekend day 73 (Sat Jan 24, 08:00), 10; evening 51 (Fri Jan 23, 19:00), 7 with that hour's handle time or 8 with the month average; overnight 25 (Sat Jan 24, 06:00), 5.
   - The work **agrees**
2. Tier 1 staffing against need: weekday day 15 (Lubbock 9 + Pueblo 6), enough only with both sites; weekend day Lubbock 7 is short of 10 until the 4 at-home standby agents sign in (12 minutes in test), then 11; evening 9 against 7 to 8; overnight 5 against 5, with no spare on Monday to Thursday nights. Weekend days and overnight are the thin spots to disclose, with an action.
   - The work **agrees**
3. Tier 2 Busy Hour: weekday 248 calls (Mon Jan 26, 09:00); 60% is about 149, about 18 erlangs, so 21 agents for an average wait within 2 minutes. Lubbock 9 + Pueblo 7 = 16 is not enough; at least 5 of the 24 at-home agents are needed (2 h 35 min in test, inside 4 hours). Saturday 105 calls (Jan 24, 09:00); 60% is 63, so 9 to 10 agents against 14 (Lubbock 4 + at-home 10).
   - The work **agrees**
4. Local numbers 0121, 0147, 0170 and 0158 land on the PRI in the Las Cruces building, so toll-free changes do not move them. Recovery is the Border Valley redirect to 214-555-0131: about 40 seconds when the PRI drops or the NOC shuts controller T1 0/1/0, but 34 minutes if requested by phone, which misses the 15-minute target. The January local Busy Hour is 40 calls, about 3.5 erlangs, needing about 9 paths at 1% blocking against 10 ordered.
   - The work **agrees**
5. Las Cruces on cellular WAN-3 at 80% load: down 40 / 0.40 = 100 seats, up 16 / 0.15 = 106 seats, so about 100 seats. The 54 THGC seats fit (21.6 Mbps down, 8.1 up); all 236 building seats would not. WAN-1 and WAN-2 share a 0.4-mile pole line, so one event can take both.
   - The work **agrees**
6. Trunks: the company-wide peak of 518 sessions fits on one data center's 700 TransWest sessions (74%). For loss of TransWest, 90 Corvane sessions are held for THGC (45 per site); toll-free Busy Hour traffic is about 30 erlangs of talk time, about 41 sessions at 1% blocking. Activating THGC-ALT took 11 minutes in the September 9 retest, inside 15.
   - The work **agrees**
7. Generator: 600 gallons / 17.5 gallons per hour = about 34 hours. With delivery guaranteed within 24 hours, fuel must be ordered within about 10 hours of the outage, and best at once. The UPS covers 30 minutes.
   - The work **agrees**
8. Both data centers down: 888-555-0142 moves by TW-THGC-LAST (about 5 minutes) and the local numbers by a Border Valley repoint (34 minutes) to Gas Control 575-555-0190, inside the 60-minute last-resort limit but on only 6 lines. Fall test: with notice on Friday October 23 the earliest date is November 6 and the latest weekday November 13, not Monday the 9th or Veterans Day the 11th, and outside 06:00-09:00 and 16:00-20:00. Scope includes the last-resort route, several redirected calls at once, 575-555-0158, and Pueblo LeakDesk access once the allow list is fixed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
