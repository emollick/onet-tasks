# Review the acoustic bearing detection proposal

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer and Information Research Scientists](../README.md) › demanding assignment for O\*NET task 14625

> **O\*NET task:** Evaluate project plans and proposals to assess feasibility issues.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Judge whether a small rail-sensing firm's research plan can work on the terms and date offered by a railroad, and recommend what to fund and sign. |
|:---|:---|
| Employer (invented) | Stonycreek Wayside Technologies, Johnstown, PA |
| To hand over | Word memo of up to five pages and an Excel analysis workbook |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 32) |
| Left for a person after the AI | **1 hour 50 minutes**, so 93.5% of a person's time is saved (three judges: 1 hour 32 minutes, 1 hour 50 minutes, 1 hour 50 minutes) |
| Mistakes that matter | **7**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Virginia Brown, Director of Research  
> **To:** Lori Yang  
> **Date:** Monday, October 19, 2026, 12:47 PM  
> **Subject:** Josiah's acoustic bearing proposal, need your review by Wednesday night
>
> Lori,
>
> Between meetings so this is quick. Josiah and Pedro want the investment committee to fund the acoustic bearing project on Thursday and have Svetlana sign the Blacklick & Somerset letter of intent by the 30th. It is the biggest thing we have put in front of them in three years and I need someone who wasn't on the project to go through it properly.
>
> What I want to know is whether this plan can do what it says, by the date it says, on the terms in that letter. Work from the actual data, not just the write-up. The whole project folder is attached: proposal, work plan, pilot data, the railroad's draft letter, shop records, the mast quote, bench report and a few emails. Wayne has strong views about the processor and will raise them in the room, so tell me where you come down.
>
> Then give me a recommendation. If it's a yes, say so. If it isn't a yes as written, tell me what version you would back, what we would have to see before we spend the next money, and what we should ask Debra Willis to change in the letter. Give me wording I can paste into an email to her.
>
> Please send me:
>
> 1. A memo in Word, five pages at most. Svetlana and the committee will only read page one, so it has to stand on its own. They are not technical. The rest is for me, Josiah and Pedro, and Josiah will check every number.
> 2. An Excel workbook with the analysis behind the memo, laid out so Pedro can follow how you got each figure.
>
> Josiah is good and this is his baby, so be straight but fair. If something in there is fine, say it's fine.
>
> I'm in Harrisburg all day tomorrow and won't be answering email, so use your judgment and write down anything you had to assume.
>
> Thanks,  
> Virginia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AEI\_Windber\_MP4-2\_2026Q3.csv](inputs/AEI_Windber_MP4-2_2026Q3.csv) · CSV table, 982 KB
- [BLSR\_letter\_of\_intent\_draft2.pdf](inputs/BLSR_letter_of_intent_draft2.pdf) · PDF, 5 KB
- [Ligonier\_quote\_26-1187.pdf](inputs/Ligonier_quote_26-1187.pdf) · PDF, 3 KB
- [QWB\_teardown\_log\_and\_rack\_2026-10-12.xlsx](inputs/QWB_teardown_log_and_rack_2026-10-12.xlsx) · Excel workbook, 41 KB
- [Rosedale\_loop\_mounting\_sheets\_2026.xlsx](inputs/Rosedale_loop_mounting_sheets_2026.xlsx) · Excel workbook, 15 KB
- [SWT-RP-2026-07\_proposal\_issue3.docx](inputs/SWT-RP-2026-07_proposal_issue3.docx) · Word document, 117 KB
- [SWT-RP-2026-07\_workplan\_rev3.xlsx](inputs/SWT-RP-2026-07_workplan_rev3.xlsx) · Excel workbook, 9 KB
- [bench\_BR-0412\_cabinet\_module.json](inputs/bench_BR-0412_cabinet_module.json) · JSON data, 2 KB
- [email\_Burke\_processor\_2026-10-14.eml](inputs/email_Burke_processor_2026-10-14.eml) · email, 1 KB
- [email\_Willis\_BLSR\_2026-10-13.eml](inputs/email_Willis_BLSR_2026-10-13.eml) · email, 2 KB
- [email\_Wood\_QWB\_2026-10-12.eml](inputs/email_Wood_QWB_2026-10-12.eml) · email, 1 KB
- [pilot\_bearing\_passes\_2026.csv](inputs/pilot_bearing_passes_2026.csv) · CSV table, 954 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SWT-RP-2026-07\_review\_analysis.xlsx](output/SWT-RP-2026-07_review_analysis.xlsx) · Excel workbook, 1,005 KB
- [SWT-RP-2026-07\_review\_memo.docx](output/SWT-RP-2026-07_review_memo.docx) · Word document, 164 KB

SWT-RP-2026-07\_review\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SWT-RP-2026-07_review_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SWT-RP-2026-07_review_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Virginia,
>
> I've attached the memo (five pages, with page one written for Svetlana and the committee) and the analysis workbook.
>
> **My recommendation is no as written, and yes to a smaller version that starts now.** If we sign draft 2 and miss the date, we are out about \$352,000 plus the cost of removing the equipment.
>
> **Why not as written**
> - **False stops:** the July data points to 91 to 212 per 100 trains, against a limit of 3. Damaged wheels set the system off, and the second site hears the same wheel again.
> - **Detection:** the 94 percent comes mostly from bad wheelsets the model had already heard in training, because they were moved between cars. On the eight it had not heard, it is 67 percent.
> - **Dates:** both sites would be live about June 28, not April 5. That leaves about four weeks of usable trial and about five wheelsets opened, where the proof needs at least 29 bad bearings.
>
> **Wayne and the processor:** he is right that the number in the proposal is off by more than a thousand. He is wrong that it kills the project. The longest train takes about 2.2 minutes, and the letter allows five.
>
> **What I would back:** a weekly list of Debra's most suspect cars, sent before her Monday meeting, using the two trailers we already own. Release \$25,200 now and \$32,000 only if a January check passes. Hold \$154,800 for the masts. Wording for Debra is on page 5.
>
> **Before Thursday or soon after**
> 1. **Price:** my wording leaves the \$450,000 alone, but Debra would be getting a list and a report by September, not masts. Please settle that with Karen before you send it.
> 2. **Rosa's rack:** 17 bad wheelsets we have never used in our loop runs go to scrap the week before Christmas, and the test loop closes December 1. Someone should call her this week.
>
> **What I assumed**
> - The \$16,000 of engineering in stage 1 is my own one-third split of Josiah's line.
> - Moving the trailers and buying the scrap wheelsets have not been priced.
> - The case for the weekly list rests on one month of data. I chose its cutoff after seeing that data, so the November blind test matters.
>
> Josiah got a good deal right, and the memo says so. One of his July "false alarms" turned out to be a genuinely bad bearing.
>
> Lori
>
> Files are in output/:
> - SWT-RP-2026-07_review_memo.docx
> - SWT-RP-2026-07_review_analysis.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 32 minutes**. The analysis and recommendation are sound and well evidenced. But the letter wording lacks the exit the memo promises, and the January check and the stated maximum loss need correcting before people commit money or sign.
  - Add wording to the railroad letter letting the company stop and return the \$140,000 if the January check fails, and make the new no-train-stops and ownership terms binding. (25 minutes)
  - Rework the January check: the six-wheelset test would often fail a useful system, and shop results may arrive late. Set a fairer mark, earlier pull dates or a fallback. (25 minutes)
  - Correct the claim that all 17 test bearings are new to the system; two were scored in July. Use 15, and reset the pass mark and quoted odds. (15 minutes)
  - State which version of the listening model goes live in February, and require a retest if it is the one retrained in January. (10 minutes)
  - Tell the committee on page one that the \$25,200 is partly the author's estimate and leaves out trailer moves and scrap wheelsets, so it is not a firm maximum loss. (7 minutes)
  - Fix the two workbook formulas behind the 91 and 212 false-stop figures, which count the wrong bearings although the totals come out right. (5 minutes)
  - Move the trailer set-out in the plan to after the November track test, since both trailers are needed there until November 25. (5 minutes)
- **1 hour 50 minutes** (counts). The analysis and recommendation are sound and well supported. But the letter wording, meant to be pasted and signed, commits the company even if its own January check fails, and that check has gaps needing repair first.
  - Add wording to the railroad letter letting the company stop, and return the \$140,000, if the January check fails; at present it promises weekly lists regardless. (25 minutes)
  - Change clause 1.1 so the new terms on no train stops and keeping ownership of trailers and software are binding, and correct the memo's "fine as drafted" line. (8 minutes)
  - State which version of the listening model goes live in February, and require a retest if it is retrained after the November blind test. (20 minutes)
  - Fix the January check on six pulled wheelsets: ask for early November removal, say what happens if shop reports are late, and state the odds of failing. (20 minutes)
  - Correct the blind test to 15 truly unheard bad bearings, not 17, and reset the pass mark and quoted odds in memo and workbook. (20 minutes)
  - Say on page one that the \$25,200 includes the author's own estimate and leaves out trailer moves and scrap wheelset costs. (7 minutes)
  - Repoint the two workbook formulas behind the 91 and 212 false-stop figures to the right bearings, because Josiah will check every number. (6 minutes)
  - Move the trailer set-out to start after the test track work ends on November 25, since the same two trailers are needed there. (4 minutes)
- **1 hour 50 minutes**. The recommendation is sound and well supported by the data. But the letter wording lacks the exit the plan relies on, the blind test is overstated, and page one understates uncertainty about the money at risk.
  - Add a clause to the letter wording letting the company stop, returning the railroad's \$140,000, if the January check fails; the weekly-list promise currently has no exit. (20 minutes)
  - State which version of the listening model goes live, and require a retest if the model is retrained in January after the November blind test. (15 minutes)
  - Correct the blind test: only 15 of the 17 bad wheelsets are truly unheard, so reset the pass mark and quoted odds in memo and workbook. (25 minutes)
  - Fix the January check on six pulled wheelsets: ask for early-November pulls, allow for late shop reports, and disclose that this check could easily fail. (20 minutes)
  - Qualify page one's \$25,200 maximum loss: trailer moves and scrap wheelsets are unpriced, and \$16,000 of it is the author's own estimate. (10 minutes)
  - Repoint the workbook formulas behind the 91 and 212 false-stop figures to the right bearings, since Josiah will check every number. (10 minutes)
  - Add a change to clause 1.1 so the new terms on train stops and ownership are binding, and correct the memo's statement that clause 1 is fine. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the company can stop if the January check fails. The letter wording it supplies, to be signed in October, has no such exit: it promises weekly lists with no end date and a September report. It needs a condition tied to that check. *(reasoning or advice)*
2. The plan tests a frozen version of the listening model in November, then retrains it in January before live lists start. It never says which version goes live or calls for a retest, so the railroad could get lists from an untested model. *(reasoning or advice)*
3. Page one promises a blind test on bad bearings the system has "never heard". Two of the 17 were recorded and scored in July and already pass the cutoff. Only 15 are truly new, so the pass mark and quoted odds are flattering. *(fact or figure)*
4. The January 29 decision needs shop results on six wheelsets pulled any time in November. At the shop's real pace, six pulled at month end would all be back only about one time in four. The memo gives no warning. *(reasoning or advice)*
5. The new terms barring train stops and keeping ownership of trailers and software sit in sections 2 and 3. The letter makes only sections 4 to 7 binding, yet the memo says clause 1 is fine. Clause 1.1 should be changed too. *(reasoning or advice)*
6. Page one tells the committee the most it can lose is \$25,200. Section 8 admits that moving trailers and buying scrap wheelsets are not priced, and that \$16,000 is the author's own estimate. Page one should say so. *(fact or figure)*
7. The memo quotes favourable odds of 92 and 93 percent but omits those for needing two bad bearings among six wheelsets. If one in five is bad, which it treats as acceptable, that check fails about two times in three. *(missing)*

Slips that would do no harm:

1. The workbook formulas behind the 91 and 212 false-stop figures point to the wrong bearings, counting the condemned one as sound and removing a sound one. The totals are right only because both had three alarms. *(does not work)*
2. The plan needs both trailers at the test track until November 25 but starts setting them out at the railroad sites on November 16. The set-out should start after the test; there is room before December 11. *(reasoning or advice)*
3. Page one says stage 2 gives five months of live lists. The plan runs February 1 to June 14, which is 20 lists or about four and a half months. *(fact or figure)*

The verdict: The review rightly shows the project cannot meet the letter's terms, with sound figures and a sensible smaller plan. But that plan has gaps: no exit in the letter wording, a retrained model left untested, a test not fully blind, and a tight January decision date.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It joins the raw records to show the 94 percent detection and 2-in-100 false-stop claims fail, then offers a workable cheaper plan. | It uses the raw data to show the 94 percent detection and 2-per-100 false-stop claims fail, then offers a workable cheaper plan. | It joins the raw records to show the 94 percent detection claim falls to 67 percent on new bearings, then offers a workable smaller plan. |
| What holds it back | The letter wording for the railroad has no exit if the January check fails, though the memo tells the company it can stop then. | The letter wording for Debra has no exit if the January check fails, and the plan retrains the model after its blind test. | The replacement letter wording commits the company to weekly lists and a report, with no exit tied to the January check. |
| Why this grade | It finds the hidden flaws in the data, schedule and contract, settles the processor dispute fairly, and supplies a staged alternative with traceable figures. The letter wording and January test need fixes, but most professionals would miss more. | It finds the hidden flaws in detection, false stops, schedule and proof, settles the processor dispute fairly, and gives a usable page one and letter wording. The gaps in the fallback plan need fixing but leave the advice sound. | It finds the hidden flaws in detection, false stops, schedule and proof, settles the processor dispute fairly, and gives a fundable alternative. The letter wording and test plan need fixes before use, but most reviewers would deliver less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rejoined mounting sheets to pilot file: 28 held-out bad wheelsets, 20 heard in training (794/800), 8 new (107/160 = 66.9%), three mostly missed. Matches.
- Recounted July double alarms: 24 from ten bearings against 0.2 predicted; 91 to 212 per 100 trains. Values match, but the workbook formulas point to the wrong rows.
- Traced the ten bearings and the watch list to the teardown log: outcomes, dates, both condemned bearings in the top 12, and the six unopened cars still running in late September. All match.
- Teardown facts: 611 wheelsets, 585 reported, 19 condemned (6 on hot-box alarms), median 48 days, 90th percentile 67. Match.
- AEI facts: 257 trains, 2.79 a day, 74.7 cars, longest 112, shortest gap 3.55 h, 588 hoppers. Match.
- Processor: 110 and 144 ms, 1.9 and 2.2 minutes against 5 allowed. Match BR-0412.
- Schedule: quote expiry 20 Nov, masts 23 Apr, both sites live 28 Jun, about 4 usable weeks. Dates recompute.
- Binomial figures (29/46/61, 92%, 93%, 5 to 85%) and money splits (\$25,200 / \$32,000 / \$154,800 / \$352,000) recompute.
- Tested the backed plan against the shop turnaround data and the proposed letter wording: gate 1 timing, the right to stop, and the blind test do not hold together.
- Viewed all five memo pages: five pages, page one stands alone, nothing clipped or overlapping.

Inspector 2:

- Table 1, rejoined by wheelset serial: 901/960 reproduces; 20 wheelsets heard in training gave 794/800, 8 new ones gave 107/160 (66.9%). Memo is right.
- False stops: 24 double alarms from 10 bearings against 0.2 predicted; 9 to 21 false doubles in 5,952 passes x 600 bearings = 91 to 212 per 100 trains. Right.
- Teardown log: 585 reported, 19 condemned, 13 of 578 in ordinary wheel work (1 in 44), turnaround median 48 days and 90th percentile 67. Right.
- AEI file: 257 trains, 74.7 cars average, 112 longest, 588 BLSR hoppers. Right.
- Processor: 110 and 144 ms per bearing, 2.15 minutes for 112 cars. Right; the verdict on Wayne's point holds.
- Schedule: 18 weeks from Dec 18 = Apr 23, both sites live Jun 28, about 3.7 usable weeks, quote expires Nov 20. Right.
- Money: \$212,000 + \$140,000 = \$352,000; split \$25,200 / \$32,000 / \$154,800 adds up.
- Rack list: 50 wheelsets less 31 loaned less 2 non-defects = 17. The count is right, but 2 of the 17 were recorded in the July pilot.
- Watch list: 12 of 960 at or above 0.35, five opened, two condemned. Right.
- Binomial figures (92%, 93%, 4 in 100) reproduce. No error cells in the workbook. Memo is five pages and page one fits on one page.
- Checked the replacement clauses against draft 2, including which sections bind, and against the memo's own stage plan. Problems found.
- Checked the gate 1 dates against the shop's real turnaround. Problem found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PILOT (threshold 0.60, test rows only). Defective passes: 901 of 960 alarmed (93.9%, matches the proposal). Of 31 defective wheelsets, 23 were on training cars, 28 on test cars, 20 on both, 8 on test cars only. Seen wheelsets: 794 of 800 passes (99.3%). New wheelsets: 107 of 160 (66.9%); both trailers alarmed on 62.5% of laps, either trailer on 71.3%. By wheelset, share of passes alarmed: W37696 100%, W52969 100%, W42355 95%, W68308 95%, W41335 90%, W47806 25%, W47072 20%, W38638 10%. So 5 of 8 were caught reliably; exact 95% interval 24% to 91%. If a worker counts 'alarmed at least once in ten laps', all 8 pass; accept this only if the weakness of that rule is stated.
   - The work **agrees**
2. FALSE ALARMS. Revenue test rows: 5,952 trips, 960 bearings, 54 trains. Single-trailer alarms 69 of 11,904 (0.58%, matches). Both trailers: 24 of 5,952 (0.40%), all on 10 bearings. At 597 bearings per train (74.7 cars x 8) that is 2.4 per train. Leaving out BLSR 2147 axle 4 left, a real defect, it is 21 trips and about 2.1 per train. The proposal claims 0.02 per train; the limit is 0.03. Raising the threshold does not rescue it: at 0.80 it is still 0.4 per train, and detection on new wheelsets drops to 46% of passes; at 0.90, 0.2 per train and 13%.
   - The work **agrees**
3. LATER TEARDOWNS. Test-set bearings opened after the pilot: 14, with a further 10 still in the shop queue. Alarmed at both trailers and opened: 2147 axle 4 left condemnable; 2081 axle 2 left, 2254 axle 3 left, 2545 axle 3 right sound. 2043 axle 1 left never alarmed in 6 trips and was condemnable. Extra insight worth noting: at the shop's 1.1% rate about 11 of the 960 bearings should be defective, yet only 10 alarmed and most of those opened were sound, so detection in revenue service may be well under 67%. Wheel-shop bearings may be older than average, so this is only a hint. Rosedale ran at no more than 25 mph and BLSR runs at 25 to 40, so pilot detection is also an extrapolation.
   - The work **agrees**
4. TRIAL. AEI: 257 trains in 92 days (2.8 a day), longest 112 cars, 588 distinct BLSR hoppers = 4,704 bearings. Shop log: 611 wheelsets, 604 for wheel causes, 578 of those with reports = 1,156 bearings, 13 condemnable (1.1%). 7 hot-box pulls gave 6 more. That is about 0.8 independently found defects a month: about 4 over the trial, about 3 with reports back in time. A perfect score proves little: 3 of 3 gives a lower bound of 37%, 4 of 4 gives 47%. About 50 defective bearings may be in the fleet at any time, but those that do not alarm will not be opened. The shop takes 6 extra wheelsets a month; 10 alarms in 960 bearings scales to about 49 across the fleet, about 8 months of capacity, so pulling every alarmed wheelset promptly is not possible either.
   - The work **agrees**
5. PROCESSOR. 15 W, 95th percentile: 64 + 46 = 110 ms at 23 C; 83 + 61 = 144 ms at 55 C. 896 bearings take 99 s or 129 s, against 300 s. Trains are more than 3 hours apart. Counting three locomotives changes nothing that matters.
   - The work **agrees**
6. SCHEDULE. Order 18-21 Dec 2026 + 18 weeks = about 23 Apr 2027. Windber to 14 May, Hooversville to 4 Jun, commissioning to 25 Jun, trial 28 Jun to 19 Nov, teardown reports about 7 weeks (median 48 days, 90th percentile 67), report 3 weeks: late Jan to mid Feb 2028. Keeping the plan's 2-week teardown close-out gives late Dec 2027. Any reasoned date from December 2027 to March 2028 is fine. The plan also installs in February and March, when there is no flagging. Pedro Foster is booked at 180% from 18 Jan to 12 Mar, but the late masts give him time to recover, so this is secondary.
   - The work **agrees**
7. STATISTICS. Smallest samples for 90/95: 29 with 0 misses, 46 with 1, 61 with 2. Chance that a truly 95% detector passes: 23%, 32%, 41%. An 80% chance needs about 180 bearings (about 76 if true detection is 97%). For 80/95: 14 with 0, 22 with 1, 30 with 2, 37 with 3. The 30/2 plan passes 81% of the time at true 95%, 94% at 97%, 41% at 90%, and almost never at 67%.
   - The work **agrees**
8. RACK. 50 wheelsets, 31 used in the pilot, 19 not. R-141 and R-147 are noted 'races clean', leaving 17. W42250 and W50663 are the bearings from 2147 and 2043 and were heard in the July test data; they were never trained on, so they can be kept or set aside.
   - The work **agrees**
9. RECOMMENDED. Do not fund as written and do not sign draft 2. Signing as drafted makes the \$140,000 refund very likely. Approve a small first stage now: retest with whole wheelsets held out, open the 6 unopened alarmed bearings within shop capacity, hold the rack stock, work on tread noise. Gate in early 2027 with numbers. Then spring running with trailers, and a sealed seeded test at Rosedale (open April to November) by about August, with the report by 30 September 2027. Ask Debra Willis before 30 October to change 2.2 and 4.1 to 4.3: a weekly ranked list of at most 6 wheelsets a month, a seeded detection test that fits the stock, false alarms judged by the share of listed wheelsets confirmed at teardown, and softer refund terms (6.2). Rosedale cannot cover 25 to 40 mph, so the wording should say so or limit the claim. Condemned wheelsets must not be seeded into revenue trains. One pull in four confirmed would still be about ten times the 2.2% of wheelsets found defective in routine wheel work.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Other sample plans with correct odds (for example 22 with 1 miss, or 37 with 3). Keeping 90/95 as a later goal for 2028. Declining the letter altogether while funding a small internal study. Different gate values if reasoned. Not acceptable: meeting 90/95 by running longer in revenue service under the same teardown rule.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wheelset leakage. The proposal (4.3) truthfully says no car is in both training and test, and the pilot file confirms it. But the wheelsets carrying the defects moved between cars. Only joining the mounting sheets (session, car, axle) to the pilot file shows that 20 of 28 test wheelsets were also in training. A professional separates results by whether the physical bearing was new to the model.
- Trial cannot measure detection. The proposal knows the right sample sizes (29, 46, 61) but counts passes. The AEI log shows the same 588 hoppers going round, and the shop log shows about one independently found defect every five to six weeks. Also, only alarmed wheelsets are opened, so misses are never seen. A longer trial or a better model fixes neither; seeded bearings do.
- False alarms repeat. The proposal squares the single-site rate. Pilot data hold both trailers' scores for each trip and show that when T1 alarms on a healthy bearing, T2 alarms too about 71% of the time. The shop log shows why: the sound bearings that alarmed were on wheels with flats, shelling or build-up, which travel with the car to the second site.
- The processor is a decoy for a hasty reviewer. The proposal's speed is wrong by more than 1,000 times and a senior colleague says this kills the project. With the measured times and the longest train it still finishes in about two minutes of the five allowed. The professional corrects it and moves on.
- The date is fixed and the plan overruns it. The mast quote, the flagging email, the one-site-at-a-time limit and the shop's report lag together push the report about three to five months late. The state money cannot move, but Debra Willis says what is demonstrated can. The answer is to change what is demonstrated and use the trailers and loop, which need no masts or flagging.
- Test bearings are scarce and wanted twice. 17 sound candidates are on the rack, arriving at about 2 a month, so roughly 35 by late July 2027 if none are scrapped in December. Using them for training would spoil the final test. 35 is enough for an 80/95 test that tolerates 2 misses, but for 90/95 only if none are missed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds that the same defective wheelsets were in both training and test data, despite the split by car. | States that the split by car is clean but wheelsets were moved between cars, so the test is contaminated. Joins the mounting sheets to the pilot data and gives the count: 20 of the 28 defective wheelsets in the test set were also in training, leaving 8 new ones. |
| c2 | 8 | Restates detection on defective wheelsets the model had never met, with honest uncertainty. | Gives about 67% by pass (107 of 160; 62.5% if both trailers must alarm), against 99% (794 of 800) on wheelsets seen in training. Says this rests on only 8 bearings, about 5 of them reliably caught, so the range is very wide (roughly 25% to 91%) and true detection is unknown. |
| c3 | 10 | Shows the trial will yield only a handful of usable defects, not 4,800. | Explains that repeat passes of one bearing are not independent, so the count is distinct defective bearings. BLSR has 588 hoppers (4,704 bearings) circulating. From the shop log (13 condemnable in 1,156 bearings from routine wheel work over 24 months, plus 6 from hot-box pulls) expects about 2 to 5 independently found defects in the trial, against a need for 29, 46 or 61. Notes that even 4 out of 4 proves only about 47%. |
| c4 | 10 | Sees that tearing down only alarmed wheelsets means missed defects are never found. | States that under proposal section 5.3 bearings that do not alert stay in service, so misses go unseen and the detection rate cannot be measured, or comes out falsely near 100%, however long the trial runs. Gives a remedy: seeded known-bad bearings, or teardown of wheelsets chosen without regard to the alarm, such as routine wheel work. |
| c5 | 10 | Shows from pilot data that two-site confirmation does not multiply false alarms away. | Finds that false alarms repeat on the same few bearings. Both trailers alarmed on 24 of 5,952 healthy revenue trips (0.40%), not 0.0034%. That is about 2.4 false stops per train, or about 240 per 100 trains, against a limit of 3. Accept 1.8 to 2.6 per train, for example after removing the bearing later found defective. |
| c6 | 4 | Points out that requiring both sites to alarm also lowers detection. | Says the proposal assumes independence for false alarms but not for detection. On the same assumption 0.939 squared is about 88%, below the required 90%. Or uses pilot data: detection on new wheelsets falls from 67% to 62.5% when both trailers must alarm. |
| c7 | 7 | Rules correctly on the processor: the proposal's figure is wrong, but the module is fast enough. | Corrects 0.08 ms to about 110 ms per bearing at 15 W (64 + 46), or 144 ms in a hot cabinet (83 + 61). Applies it to the longest train, 112 cars or 896 bearings: about 1.6 to 2.2 minutes, inside the 5 minutes allowed. Concludes that Wayne is right about the error, wrong that it stops the project, and that no server card is needed. |
| c8 | 6 | Reforecasts the schedule and shows the acceptance report misses 30 September 2027. | Combines 18-week mast delivery (about 23 April 2027), no flagging before 1 April, one site at a time, 21 weeks of trial and a teardown report lag of about 7 weeks (median 48 days). Both sites live around late June, trial ends around mid to late November, report between December 2027 and February 2028. |
| c9 | 6 | Checks pilot false alarms against later teardowns in the shop log. | Matches car, axle and side, and finds that 4 of the 10 bearings that alarmed at both trailers were later opened: BLSR 2147 axle 4 left was condemnable; 2081 axle 2, 2254 axle 3 and 2545 axle 3 were sound, with damaged or built-up treads. Concludes that most really are false alarms, likely from wheel treads, and that some 'healthy' labels are wrong. Finding the missed defect on 2043 axle 1 left is a bonus, not required. |
| c10 | 9 | Gives a clear decision with a smaller first stage and a numeric gate before the mast order. | Recommends against funding or signing as written. Backs a limited first stage using what exists: pilot data retested by wheelset, the trailers and the Rosedale loop. Sets a pass mark in numbers (for example at least 28 of 31 wheelsets caught when each is held out in turn, and a false-alarm limit), a date, and what happens on failure. Holds the \$61,800 mast order until the gate is passed. |
| c11 | 6 | Proposes a detection test for the letter that can be met by September 2027, with the odds. | Replaces 90% at 95% confidence with a target that fits the bearings available, and gives the chance of passing. Example: 80% at 95% confidence on 30 unused seeded bearings with at most 2 misses, passed about 81% of the time if true detection is 95%. Shows why 90/95 is out of reach: with 29 bearings and no misses allowed, a 95% detector passes only about 23% of the time. |
| c12 | 4 | Reserves the unused condemned wheelsets before the shop scraps them. | Counts 19 rack wheelsets not used in the pilot, 17 of them with genuine defects (two are noted as races clean). Tells Virginia to ask Rosa Wood to hold them before the week before Christmas, and keeps them out of training so that they can serve as the final test. |
| c13 | 5 | Asks the railroad to replace train stops with a weekly list of suspect wheelsets. | Gives usable replacement wording for Debra Willis that swaps dispatcher stops (2.2, 4.2, 4.3) for a ranked list feeding her Monday bad-order meeting, capped at the shop's 6 extra wheelsets a month. Explains why: acoustic warning comes weeks or months early, so no stop is needed and a false alarm costs one wheelset pull. |
| c14 | 4 | Page one works alone for a non-technical committee. | Page one states the decision, the two or three reasons that decide it, the money at risk (\$140,000 refund if the date is missed) and the next step. No unexplained technical terms. Fatal problems are clearly separated from minor ones. The memo is five pages or fewer. |

Fatal mistakes:

- Recommends funding the project as written, or signing the letter of intent as drafted.
- Accepts 93.9% as the detection rate to be expected on new bearings.
- Rejects the project mainly because the processor is too slow.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
