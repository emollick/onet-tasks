# Recommend 2027 ride reminders to a health plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › everyday assignment for O\*NET task 21836

> **O\*NET task:** Recommend data-driven solutions to key stakeholders.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a three-month ride reminder pilot into a slide deck telling a health plan committee which reminder each group of members should get in 2027. |
|:---|:---|
| Employer (invented) | Marquam Mobility, Portland, OR |
| To hand over | PowerPoint deck of up to eight slides plus backup slides |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 26) |
| Left for a person after the AI | **50 minutes**, so 96.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 45 minutes, 50 minutes, 57 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Emma Gibson, Transportation Program Manager, Larch Mountain Health Plan  
> **To:** Maxine Jones, Data Scientist, Marquam Mobility (maxine.jones@marquammobility.com)  
> **Cc:** Joyce Santos (joyce.santos@marquammobility.com)  
> **Date:** Tuesday, October 13, 2026  
> **Subject:** Ride reminders for 2027: deck for our October 27 committee
>
> Hi Maxine,
>
> The reminder pilot is closed, and our Transportation Oversight Committee votes on October 27. I need a recommendation from you that I can put in front of them.
>
> The question they have to settle is which reminder each group of our members should get in 2027: the recorded call we use now, the two-way text, or the live call. Tell us what you would do, what it will cost for the year, and what we get for it. The budget for reminders is confirmed at \$70,000.
>
> Please send a PowerPoint deck. I will present it myself and I have 20 minutes with questions, so keep the main part to eight slides or fewer. Put the recommendation up front and finish with the exact wording you want the committee to vote on. None of them are statisticians. If there is something the pilot can't tell us, say so plainly.
>
> The committee told us in July what they each want to know. Those minutes are attached, and I'd like the deck to answer them. Arthur Williamson, our finance director, will check the math, so add backup slides at the end with the results by group and how you got to the yearly dollars.
>
> Attached:
> - the trip file from the pilot
> - the pilot plan, with the file layout at the back
> - 2027 rates and trip forecast from Beatriz Hall
> - minutes of the July 28 committee meeting
>
> I need it by end of day Thursday, October 22, so I can send it out with the agenda.
>
> Thank you,  
> Emma

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LMHP\_2027\_rates\_and\_trip\_forecast.xlsx](inputs/LMHP_2027_rates_and_trip_forecast.xlsx) · Excel workbook, 10 KB
- [RP-2026-02\_reminder\_pilot\_plan\_v1.3.docx](inputs/RP-2026-02_reminder_pilot_plan_v1.3.docx) · Word document, 39 KB
- [TOC\_minutes\_2026-07-28.pdf](inputs/TOC_minutes_2026-07-28.pdf) · PDF, 5 KB
- [reminder\_pilot\_trips\_2026-06\_2026-08.csv](inputs/reminder_pilot_trips_2026-06_2026-08.csv) · CSV table, 2.6 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Ride\_reminders\_2027\_committee\_deck.pptx](output/Ride_reminders_2027_committee_deck.pptx) · PowerPoint slides, 119 KB

Ride\_reminders\_2027\_committee\_deck.pptx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Ride_reminders_2027_committee_deck.pptx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Ride_reminders_2027_committee_deck.pptx, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="Ride_reminders_2027_committee_deck.pptx, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="Ride_reminders_2027_committee_deck.pptx, page 4" width="420"></a> <a href="preview/5.webp"><img src="preview/5.webp" alt="Ride_reminders_2027_committee_deck.pptx, page 5" width="420"></a>

Covering note. The graders had it too.

> Emma,
>
> The deck for October 27 is ready: eight main slides, seven backup slides for Arthur, and speaking notes under each slide. The main part should take about 12 of your 20 minutes.
>
> **Recommendation**
> - **Live call:** single rides (booked one at a time) for members with no mobile number. It also covers single rides for members with a mobile who prefer a language other than English or Spanish.
> - **Two-way text:** everyone else with a mobile, including all their standing-order rides.
> - **Recorded call, as now:** standing-order rides for members with no mobile.
>
> **Cost and return for 2027**
>
> | | Amount |
> |---|---|
> | Reminders, against the \$70,000 budget | \$61,482 |
> | Recorded call for everyone, at 2027 rates | \$12,007 |
> | Missed rides avoided | about 3,250, or one in three |
> | Net saving after missed-ride fees | about \$60,500 (likely range \$37,000 to \$83,000) |
>
> Live calls would average 324 trips a week, against the 400 Darnell said regular staff can handle.
>
> **Points likely to come up**
> - **Not in the net saving:** about 1,970 more rides would be completed and paid from the medical transport budget. I did not have those mileage rates, so please warn Arthur before the meeting.
> - **Texts and care:** texts clearly cut missed rides, mostly through early cancellations. The pilot does not show that they get more members to appointments. Live calls do.
> - **Least certain choice:** live calls for members who prefer other languages. They cost about \$10 net per missed ride avoided compared with a text, but the group is small and the true figure could be above Andrea's \$30.
> - **What the pilot can't tell us:** how reminders work in winter, with regular staff, or with texts in other languages. Slide 7 says so.
>
> **Please check before you send it**
> - **Reporting back:** I added a line to the motion asking Marquam to report results at your April and July 2027 meetings. I assumed you will keep meeting quarterly. Strike it if you don't want it.
> - **English texts:** standing-order riders who prefer another language would move from an English recording to an English text. They miss only 3 to 4 percent of rides on any reminder, but Cheryl may ask. Translated texts cost \$640 per language and would fit the budget. I left them out because they were not tested.
> - **Members texts don't reach:** about 4 percent of pilot texts were undelivered or went to members who had opted out. Please ask Joyce how those members will be reminded from January.
>
> The deck is in `output/Ride_reminders_2027_committee_deck.pptx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 3 | 4 |
| Without it | 28 minutes | 3 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation, yearly cost and savings hold up, and every committee member's question is answered. The remaining slips are small wording or caveat gaps, mostly covered elsewhere in the deck, and would not change the vote.
- **Nothing** (the middle answer). It answers each committee member's question, the costs and savings add up, and the motion is ready with a spending cap. The small slips in wording and caveats would not change the vote or the budget.
- **Nothing**. The recommendation, yearly cost and saving hold up, every committee member's question is answered, and the limits are stated plainly. The remaining slips are small wording points that would not change the vote or the budget.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **27 minutes**
  - On slide 5 and in its speaker notes, say about 1,330 extra completed rides are well supported and about 640 more, from texts, could be chance. (10 minutes)
  - On slides 2 and 3, mark the 17.4% to 14.5% text result as possibly chance, and limit slide 2's headline about texts to English and Spanish speakers. (10 minutes)
  - On slide 3 and in its notes, say the 3% to 4% figure rests on only 19, 14 and 8 members, too few to rely on. (7 minutes)
- **28 minutes** (counts)
  - On slide 5 and in its speaker notes, say about 1,330 more completed rides are well supported, and a further 640 or so from texts could be chance. (10 minutes)
  - Mark the 17.4% to 14.5% gap as possibly chance beside the charts on slides 2 and 3, and limit slide 2's headline claim for texts to English and Spanish speakers. (10 minutes)
  - Recount the members from the trip file, then say in slide 3's table and notes that the 3% to 4% rests on only 19, 14 and 8 members, too few to rely on. (8 minutes)
- **29 minutes**
  - On slide 5 and in its speaker notes, say about 1,330 more completed rides are well supported, and a further 640 or so from texts could be chance. (12 minutes)
  - Add a short note beside the charts on slides 2 and 3, and adjust slide 2's headline, saying the text result for other-language members could be chance. (10 minutes)
  - In slide 3's table and speaker notes, say the 3% to 4% figure rests on only 19, 14 and 8 members, too few to rely on. (7 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Slide 5 says about 1,970 more rides "will be completed". About 640 of those come from texts, a gain the deck itself says could be chance. Only about 1,330 are well supported, so the finance director could over-budget transport costs. *(reasoning or advice)*
2. Slides 2 and 3 show texts cutting missed single rides for members who prefer other languages, from 17.4% to 14.5%. That gap could be chance, but the slides do not say so; only the speaker notes and backup do. *(reasoning or advice)*
3. Slide 3 says members with a mobile who prefer another language miss 3% to 4% of standing-order rides on every reminder. It never says this rests on only 19, 14 and 8 members, too few to rely on. *(missing)*

Slips that would do no harm:

1. The motion covers all outbound rides booked a day ahead. It omits the exclusion of stretcher trips and hospital discharges, which were neither piloted nor included in the \$61,482 cost. *(wording)*
2. Slide 4 says texts cut missed rides "for 9 cents a trip". Adding the monthly platform fee, which the deck charges to this same group, makes it about 20 cents. The conclusion does not change. *(fact or figure)*
3. Slide 2's source line says 24,257 trips by 4,445 members. Those trips belong to 4,436 members; 4,445 is the count before provider-missed trips were removed. *(fact or figure)*

The verdict: The recommendation is sound, within budget, and its costs and savings check out against the files. A few main slides sound surer than the pilot allows, chiefly on extra completed rides and on results for members who prefer other languages.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It picks the right reminder for each group by testing every step up in cost against the committee's \$30 limit and the staff limit. | It picks the right reminder for each group by testing every step up in cost against the \$30 limit, staff capacity and the budget. | It picks the right reminder for each group by testing each step up in cost against the committee's \$30, staffing and budget limits. |
| What holds it back | A few main slides state weak results too firmly, notably 1,970 more completed rides and the text gain for other-language members. | A few main slides state uncertain results too firmly, notably 1,970 more completed rides that "will" happen, with the caution left to notes or backup. | Some main slides state uncertain gains flatly, notably 1,970 more completed rides, about a third of which could be chance. |
| Why this grade | The recommendation is right, within budget and staffing, and the group rates match the trip file. It answers each committee member, with a ready motion and checkable backup. The overstated lines are small and don't change the vote. | The recommendation is sound, affordable and ready to vote on. It answers each committee member's question, shows the math and admits limits. The overstated figures don't change the decision, and most professionals would miss some of these traps. | The recommendation, yearly cost and motion are sound and ready to present, and each committee member's question is answered. The dollars can be traced step by step. The overstated points are few and don't change the decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The pilot results match the trip file, the yearly costs add up, and each committee member's question is answered. The main uncertainties are stated openly. The remaining slips are small and would not change the recommendation or vote.
- **Nothing** (the middle answer). It answers each committee member's question, stays within budget and staffing, shows its math and admits what is uncertain. The confirmed faults are small wording or emphasis points that would not change the recommendation or the vote.
- **Nothing**. The recommendation, costs and savings hold up, each committee member's question is answered, and the weakest choice is openly flagged. The remaining slips are small wording or side-figure points that would not change the vote.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**
  - Work out the chance margin for live call against text, add the text result to slide 6, and soften the claim there, in the notes and in the message. (30 minutes)
  - Add wording to the slide 8 motion that leaves out stretcher trips and hospital discharges, so it covers only the rides that were tested and costed. (5 minutes)
  - Replace 1,970 with about 1,330 well-supported extra completed rides on slide 5, in its notes and in the message, mentioning the 640 from texts only as unproven. (10 minutes)
- **50 minutes** (counts)
  - Work out the live-call-versus-text difference and its margin, show the text result on slide 6, and say in title, label, notes and message that this gain could be chance. (30 minutes)
  - Add to the motion on slide 8 that stretcher trips and hospital discharges are not covered and keep their current arrangements, and check the scope wording elsewhere matches. (8 minutes)
  - Recalculate extra completed rides by group, then state about 1,330 as well supported and the texts' 640 as possibly chance on slide 5, in its notes and in the message. (12 minutes)
- **57 minutes**
  - Work out the live-call gain over the text and its chance margin, add the text to slide 6's chart, and soften the claim there, in the notes and message. (35 minutes)
  - Reword the slide 8 motion to exclude stretcher trips and hospital discharges, say they stay as they are today, and note the same limit on slide 1. (10 minutes)
  - Replace 1,970 with about 1,330 well-supported extra completed rides on slide 5, its notes and the message, mentioning the texts' possible 640 separately as unproven. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For mobile members who prefer other languages, slide 6 and the message say live calls clearly get more people to care, but compare them only with the recorded call. Against the text, the real alternative, the gain (84.0% against 79.6% completed) could be chance. *(reasoning or advice)*
2. The motion covers all outbound rides booked a day ahead. The pilot and the cost forecast both left out stretcher trips and hospital discharges, so the committee would approve reminders for rides nobody tested or costed. *(missing)*
3. Slide 5 and the message say about 1,970 more rides will be completed. About 640 of those come from texts, a gain the deck itself says could be chance and should not be counted on. Only about 1,330 are well supported. *(reasoning or advice)*

Slips that would do no harm:

1. Slide 14 says texting other-language members would save \$3,900 more than the recommendation. That counts a text effect the deck calls within chance, while similar effects on standing orders are set to zero. Treated alike, the option saves slightly less. *(reasoning or advice)*
2. Slide 4 says the text costs 9 cents a trip for English and Spanish speakers. With the monthly platform fee, which the deck charges to this group elsewhere, it is about 20 cents. The conclusion does not change. *(fact or figure)*
3. The notes price translated texts at \$3,200 one time. They omit that texts in four of the five languages are billed at 14 cents each, not 9. The extra is at most about \$240 a year on standing orders. *(missing)*
4. Slide 2 credits 24,257 trips to 4,445 members. That member count is for the full file; the trips actually counted come from 4,436 members. No result changes. *(fact or figure)*

The verdict: The recommendation is sound, within budget and staffing limits, and its rates and yearly dollars check out against the files. It overstates how well live calls are proven to get other-language members to care, and the motion's wording covers rides never tested or costed.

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
| What it does best | It picks the right reminder for each group by testing every step up against the \$30 limit, the budget and the staff limit. | It picks the right reminder for each group by testing each step up in price against the committee's \$30 limit, staffing and budget. | It compares each reminder with the next best option, so the recommendation fits the \$30 limit, the staff limit and the budget, with traceable math. |
| What holds it back | It overstates the care gain, counting about 640 extra completed rides from texts that the deck itself says could be chance. | It overstates the gain in completed rides, and the motion's wording covers stretcher and discharge trips that were never tested or costed. | It overstates gains in completed rides, and the motion's wording covers stretcher and discharge trips that were never tested or costed. |
| Why this grade | The recommendation is sound and fits budget and staffing. Each committee member's question is answered, the dollars can be traced, and limits are stated plainly. The overstated completed rides and loose motion scope are quick fixes that don't change the choice. | The recommendation is sound, fits the budget and staffing, answers each committee member and shows its math. The overstated completed-ride claims and loose motion wording are quick fixes that do not change the decision. | The recommendation, yearly cost and savings hold up, every committee member's question is answered, and limits are stated plainly. The overclaims and loose motion wording need small edits and do not change the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all five groups' missed, early-cancelled and completed rates from the 24,435-row trip file, leaving out 178 provider-missed trips: every rate and count on slides 2, 3, 6, 9 and 10 matches
- Recomputed member-clustered 95% margins: slide 9 margins match to rounding
- Rebuilt reminder cost from 2027 rates and forecast: \$61,482.40 against \$12,007.20, matches slides 5 and 11
- Rebuilt fees avoided, net saving and missed rides avoided: about \$110,000, \$60,500 and 3,250, matches; one-ride differences are rounding and are disclosed
- Recomputed the \$30 test for each step, including the vehicle split: matches slide 13
- Recomputed options A to F and the sensitivity rows on slide 15: match to rounding
- Checked live-call load: 324 a week, with the busiest pilot week 11% above average, within the 400 limit
- Checked the 95% range for the net saving: about \$37,000 to \$84,000, agrees with the deck
- Tested live call against text on completed rides for members who prefer other languages: +4.4 points ± 5.0, not clear of chance and not shown in the deck
- Counted members behind the 24,257 trips: 4,436, not 4,445
- Checked the brief: eight main slides, recommendation first, motion last in the main part, limits slide, committee members' questions and finance backup are all there
- Looked at all 15 rendered slides: no unreadable or overlapping content

Inspector 2:

- Recomputed missed, early-cancelled and completed rates for all five groups and the 14 plan groups from the trip file: they match slides 2, 3, 6, 9 and 10, apart from last-digit rounding
- Recomputed the 95% margins allowing for repeat riders: they match slide 9
- Rebuilt reminder cost from the rates and forecast: \$61,482.40 recommended, \$12,007.20 for recorded call for all, matches slides 5 and 11
- Rebuilt fees avoided (\$109,980), net saving (\$60,505) and missed rides avoided (3,249): matches slides 5 and 12
- Rebuilt the \$30 test, including the split by vehicle, and options A to F: the arithmetic matches slides 13 and 14
- Re-ran the sensitivity cases and a 4,000-draw member bootstrap: \$58.4k, \$67.8k, \$59.7k and \$62.6k confirmed; my range was about \$37k to \$85k, close to the stated \$37k to \$83k
- Checked live-call load: 324 a week on average, busiest pilot week 11% above average, under the 400 limit
- Checked data claims: no duplicates, no blanks, one reminder per member, 178 provider-missed and 186 not-sent trips all confirmed; the member count on slide 2 is wrong
- Checked the brief: eight main slides, recommendation first, motion last, limits slide, backup by group and dollars, and each committee member's July question are all present
- Viewed all 15 slides rendered: nothing unreadable or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommended plan, by group: two-way text for members with a mobile who read English or Spanish (single rides) and for mobile standing orders; live call for single rides of members with only a landline and of mobile members whose language is not English or Spanish; recorded call stays for landline standing orders. Leaving the small mobile, other-language standing-order group on the recorded call instead of text is equally defensible.
   - The work **agrees**
2. Missed ride = NO SHOW + CANCEL LATE, divided by trips excluding PROVIDER MISSED, by assigned arm. Single rides, mobile, English or Spanish: recorded call 13.1%, text 8.6%, live 7.0%. Text cuts 4.5 points (95% CI about 2.8 to 6.2, clustered by member). Live beats text by only 1.6 points, at about \$144 net per further missed ride avoided, above the \$30 limit.
   - The work **agrees**
3. Single rides, mobile, other languages: recorded call 17.4%, text 14.5%, live 7.6%. The text gain (2.9 points, CI about -2 to 8) is not established; texts went out in English only to these members. Live cuts 9.7 points (plus or minus 4.4). Translated texts (\$640 per language) were not tested, so they are a next step and not a proven option.
   - The work **agrees**
4. Single rides, landline only: recorded call 18.0%, live 7.7%, a cut of 10.3 points (plus or minus 2.6). Landline members had no text arm, so raw arm totals across all members (9.8% / 7.1% / 5.8%) are not like for like. Text must be compared within mobile members.
   - The work **agrees**
5. Standing orders: little room to improve. Mobile 4.8% recorded, 4.6% text, 3.6% live; landline 5.4% recorded, 4.7% live; none of the differences is clear of chance. Live calls would cost over \$200 net (mobile) and about \$375 net (landline) per missed ride avoided.
   - The work **agrees**
6. 2027 reminder cost of the plan: texts 69,400 trips x \$0.09 = \$6,246, platform 12 x \$325 = \$3,900, live 16,840 x \$2.95 = \$49,678, recorded 13,820 x \$0.12 = \$1,658; total about \$61,480, under the \$70,000 budget. Today's approach would cost 100,060 x \$0.12 = about \$12,010, so the added cost is about \$49,480.
   - The work **agrees**
7. Expected result against recorded calls for everyone: about 3,300 fewer missed rides a year (about 9,900 down to 6,600) and about \$112,000 less in missed-ride fees (AMB \$24.00, WC \$61.50; roughly \$110,000 to \$119,000 depending on whether rates are split by vehicle), for a net saving of about \$63,000. About 1,800 more rides are completed; with texts much of the gain is rides cancelled in time.
   - The work **differs, and the work is right**: Work counts unproven standing-order effects as zero and says so: 3,249 rides, \$109,980 fees, \$60,505 net.
8. Live call load is 16,840 trips a year, about 324 a week (332 in the busiest quarter), within the 400 a week limit. Live calls for everyone would cost about \$295,000 and run about 1,924 a week; adding landline standing orders would reach about \$100,600 and 590 a week. Both break the budget and the staffing limit.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
