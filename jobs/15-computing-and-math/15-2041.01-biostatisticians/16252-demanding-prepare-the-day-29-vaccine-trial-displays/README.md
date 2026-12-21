# Prepare the Day 29 vaccine trial displays

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › demanding assignment for O\*NET task 16252

> **O\*NET task:** Prepare tables and graphs to present clinical data or results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw data from a flu vaccine trial into eight print-ready tables and figures for the trial’s investigators, with a supporting workbook and cover note. |
|:---|:---|
| Employer (invented) | Plaster Creek Bioanalytical, Inc., Grand Rapids, MI |
| To hand over | Eight-page PDF of tables and figures, Excel workbook and one-page Word cover note |
| Time a person needs from scratch | **44 hours** (three estimates: 42, 44, 50) |
| Left for a person after the AI | **20 minutes**, so 99.2% of a person's time is saved (three judges: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beverly Gomez, Huron Ridge Vaccines <bgomez@huronridgevaccines.com>  
> **To:** Biostatistics, Plaster Creek Bioanalytical <biostatistics@plastercreekbio.com>  
> **Cc:** Roy Little <rlittle@plastercreekbio.com>; Terry Mendoza <tmendoza@huronridgevaccines.com>  
> **Date:** Monday, January 12, 2026, 7:42 AM  
> **Subject:** HRV3-201 Day 29 displays for the investigators' meeting
>
> The HRV3-201 Day 29 database locked on Friday. I need the display set for the investigators' meeting in Grand Rapids on January 29. The readers are our ten principal investigators and their coordinators. Each of them gets the set in a printed binder, and the PDF and the workbook both go on the investigator portal the day before.
>
> Send me three files by noon on Thursday, January 22:
>
> 1. **HRV3-201_Day29_Displays.pdf.** Eight displays, print-ready, US Letter landscape, eight pages at most, no cover page. The binder is printed in black and white.
>    - Figure 1, participant flow
>    - Table 1, baseline characteristics
>    - Table 2, antibody response by strain
>    - Figure 2, reverse cumulative distribution curves
>    - Figure 3, forest plot against the licensed vaccine
>    - Figure 4, solicited reactions by grade
>    - Table 3, unsolicited adverse events
>    - Table 4, every SAE and AESI by preferred term and by group
> 2. **HRV3-201_Day29_Displays.xlsx.** The numbers behind each display, one sheet per display, complete enough that someone could redraw the figures from it.
> 3. **A cover note, .docx, one page at most.** Anything you did differently from this email or from our standards goes in it, with the reason, and so does any call you had to make on the data. I would rather read it there than find it myself.
>
> The shells are in our Display Standards v2.2, attached. I will check your pages against them line by line. Definitions and methods are in the protocol excerpt. Data cutoff is December 31, 2025. The data files and the dictionary are attached as well.
>
> A number that appears in two places must be the same number in both. These are displays only, so no conclusions and no p-values.
>
> The last vendor sent us software defaults with labels running over each other, and I sent the whole set back. A coordinator who has never seen this study should be able to pick up any one page and read it correctly without asking anyone.
>
> Beverly Gomez, MD  
> Vice President, Clinical Development  
> Huron Ridge Vaccines, Inc., Ann Arbor, MI

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HRV3-201\_protocol\_v3.0\_excerpt.pdf](inputs/HRV3-201_protocol_v3.0_excerpt.pdf) · PDF, 73 KB
- [HuronRidge\_display\_standards\_v2.2.docx](inputs/HuronRidge_display_standards_v2.2.docx) · Word document, 39 KB
- [PCB\_titer\_data\_transfer\_spec\_revB.pdf](inputs/PCB_titer_data_transfer_spec_revB.pdf) · PDF, 46 KB
- [adverse\_events.csv](inputs/adverse_events.csv) · CSV table, 39 KB
- [conmeds.csv](inputs/conmeds.csv) · CSV table, 37 KB
- [data\_dictionary.xlsx](inputs/data_dictionary.xlsx) · Excel workbook, 33 KB
- [diary.csv](inputs/diary.csv) · CSV table, 140 KB
- [edc\_subjects.csv](inputs/edc_subjects.csv) · CSV table, 51 KB
- [randomization\_and\_kits\_RESTRICTED.xlsx](inputs/randomization_and_kits_RESTRICTED.xlsx) · Excel workbook, 317 KB
- [sample\_manifest.csv](inputs/sample_manifest.csv) · CSV table, 62 KB
- [screening\_log.csv](inputs/screening_log.csv) · CSV table, 27 KB
- [titer\_results.csv](inputs/titer_results.csv) · CSV table, 227 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HRV3-201\_Day29\_Cover\_Note.docx](output/HRV3-201_Day29_Cover_Note.docx) · Word document, 38 KB
- [HRV3-201\_Day29\_Displays.pdf](output/HRV3-201_Day29_Displays.pdf) · PDF, 93 KB
- [HRV3-201\_Day29\_Displays.xlsx](output/HRV3-201_Day29_Displays.xlsx) · Excel workbook, 41 KB

HRV3-201\_Day29\_Displays.pdf (the first 1 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="HRV3-201_Day29_Displays.pdf, page 1" width="420"></a>

HRV3-201\_Day29\_Cover\_Note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="HRV3-201_Day29_Cover_Note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dr. Gomez,
>
> The Day 29 display set is ready: eight displays on eight black-and-white pages, the workbook with one sheet per display, and the one-page cover note. I recomputed Table 2, Figure 4 and Table 3 from the raw data a second way. They matched, and numbers that repeat agree between the PDF and the workbook.
>
> **Table 4 does not show SAE and AESI terms by group, although you asked for that.** Each term was reported by only one or two people, and their investigators know who they are. Splitting by group would tell the sites, and you, which vaccine those people received. Protocol 5.3 does not allow that before the Day 181 lock. Table 4 shows each term for all groups together, and "Any SAE" by group. I withheld a few other small counts for the same reason in Figure 1, Table 1, Figure 4 and Table 3; the cover note lists them.
>
> **Please act on these before January 28:**
> 1. **Wrong vaccine given:** three participants received a vaccine other than the one assigned. Someone unmasked should confirm these are recorded as protocol deviations. I have not identified them, because you are masked.
> 2. **FDA limits:** the two FDA guidances were not in the package, so I used the non-inferiority limits and toxicity grades from my own knowledge of them. Please check them: GMT ratio lower bound at least 1/1.5, and seroconversion difference lower bound at least −10 points.
> 3. **Figure 3:** for B/Austria at 30 µg, the lower bound of the GMT ratio is 0.659 against a limit of 0.667. It prints as 0.66, so a footnote gives the third decimal.
> 4. **Date produced:** every page says January 12, 2026, the date of your email. Tell me if you want the delivery date instead.
>
> **You may also be asked about these:**
> - **Figure 2:** the A/H3N2 line reads "Titer 1:40", not "Seroprotective titer". That term comes from hemagglutination inhibition, and A/H3N2 was read by microneutralization.
> - **Site 06:** seven participants had their Day 1 and Day 29 sample labels reversed. I used the collection dates.
> - **SAEs not counted:** one began before vaccination and one began on January 5, 2026, after the cutoff.
>
> The cover note covers the remaining data calls.
>
> Files are in output/:
> - HRV3-201_Day29_Displays.pdf
> - HRV3-201_Day29_Displays.xlsx
> - HRV3-201_Day29_Cover_Note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The displays are accurate, readable and meet the request. But comparing two pages reveals which vaccine one patient received, and their own doctor gets the binder. That breaks study secrecy and cannot be undone once printed.
  - Withhold the by-group influenza counts in Table 3, in both the PDF and the workbook, and add influenza to the cover note's list of withheld splits. (20 minutes)
- **20 minutes** (counts). The displays are clear, complete and reliable. But comparing two pages lets a site investigator work out which vaccine one patient received, which the study rules forbid, and these pages go to all the investigators.
  - Withhold the by-group influenza counts in Table 3, in both the PDF and the workbook, and add influenza to the cover note's list of withheld splits. (20 minutes)
- **25 minutes**. The pages are clear, complete and carefully reasoned. But comparing two pages reveals which vaccine one patient received, and that patient's own doctor will get the binder. The study rules forbid this, and it cannot be undone once distributed.
  - Hide the influenza split by group in Table 3, in both PDF and workbook, and add influenza to the cover note's list of withheld counts. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Table 3 shows influenza cases by group as 1, 1 and 2; Figure 1 shows test-confirmed cases as 1, 1 and 1. Subtracting reveals that the one untested patient got the Comparator, which must stay hidden. One split should have been withheld. *(reasoning or advice)*

Slips that would do no harm:

1. The cover note says group splits were withheld wherever fewer than three people were counted, including in the workbook. The workbook's Figure 2 sheet still shows counts of one and two by group at the highest titers. The note should have named that exception. *(wording)*
2. The cover note says that for three missing antibody results the repeat readings never agreed. For one of them the first pair did agree, but that test plate failed quality control. Leaving the result out was still right. *(fact or figure)*

The verdict: The tables and figures are accurate, clearly laid out and candid about judgment calls. One privacy gap needs fixing before they go to sites: comparing Figure 1 with Table 3 reveals which vaccine one influenza patient received. Two cover note statements are slightly inaccurate.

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
| What it does best | It spots that the requested serious-event table would unmask individual patients, withholds those splits, and explains why plainly in the cover note. | It saw that the requested event split by group would reveal individuals' vaccines, withheld it, and explained the decision plainly at the top of the cover note. | It saw that the requested serious-event table would reveal individual patients' vaccines, withheld those splits, and said so plainly up front. |
| What holds it back | One patient's vaccine group can still be worked out by comparing influenza counts in Table 3 and Figure 1. | Influenza counts in Table 3 and Figure 1 can be subtracted to reveal that one untested patient received the Comparator. | Comparing influenza counts in Table 3 and Figure 1 still reveals that one untested patient received the Comparator. |
| Why this grade | All eight pages are clean, self-explanatory and handle the data traps correctly. Most professionals would have printed the unmasking table as asked. One leftover disclosure needs a quick fix before the files go out. | All eight pages are clean, readable and follow the standards, and data traps were caught and disclosed. One subtle masking leak needs a quick fix, but most professionals would have exposed far more by filling Table 4 as asked. | All eight pages are clean, readable and follow the required methods, and hidden data problems were caught and explained. One patient's vaccine can still be worked out, but most professionals would have exposed far more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Participant flow rebuilt from the screening log, EDC, kit list, manifest and conmeds: 534 people, 78 not enrolled, 456 randomized, Safety Set 153/150/150, PPI Set 139/139/135. Every exclusion count matched.
- Table 1 recomputed (means, SDs, medians, all counts and percentages): all shown values matched.
- Table 2 recomputed from raw titer runs under the DTS rev B rules, with Site 06 visits taken from collection dates: every n, GMT, GMFR, percentage and interval matched.
- Figure 2 workbook points: 378 counts and percentages recomputed, none differed. The printed curves agree with them where spot-checked.
- Figure 3 GMT ratios (pooled t) and SCR differences (Miettinen-Nurminen) recomputed: all 12 estimates and intervals matched, including the 0.659 lower bound. The limits agree with my knowledge of the FDA May 2007 guidance.
- Figure 4 regraded from the diary, Days 1-7, with mixed F and C temperatures: all counts and denominators matched.
- Table 3 rebuilt with the Day 1-29 window and the solicited-reaction exclusion: all shown counts, class totals and ordering matched.
- Table 4: 7 participants with an SAE and 2 with an AESI confirmed. The pre-vaccination and post-cutoff SAEs are correctly left out.
- Masking: the withheld cells are also withheld in the workbook. There are no hidden sheets, rows, columns or comments, and I could not recover an individual's group by subtraction.
- PDF format: 8 Letter landscape pages, 0.9 inch left margin, other margins at least 0.5 inch, smallest type 8 pt, vector, readable in black and white, no overlapping labels. The cover note is one page.
- Cover note data calls (rescreens, methylprednisolone conversion, untested influenza, six solicited reactions on the AE form with five not in the diary) checked against the files. All held except the two small wording slips listed.

Inspector 2:

- Figure 1: rebuilt screening (542 screenings, 534 people), not-enrolled reasons, randomized, vaccinated, discontinued, PPI exclusions in protocol order, and Safety Set from the raw files; all match.
- Table 1: recomputed all means, SDs, medians, ranges and counts; all match.
- Titers: derived reportable titers by DTS rev B (latest PASS run with agreeing replicates); found 7 not reportable, 4 for too little serum and 3 for disagreeing replicates, as the cover note says.
- Table 2: recomputed every n, GMT, GMFR, seroconversion rate and Clopper-Pearson interval; all match.
- Figure 2: recomputed all 378 count and percentage pairs in the workbook; no differences. The curves and the 1:40 line plot correctly.
- Figure 3: recomputed the pooled-t GMT ratios and Miettinen-Nurminen differences; all 12 estimates and intervals match. The limits and the shaded side are right.
- Figure 4: regraded redness, swelling and fever in °F and °C by the 2007 FDA scale on Days 1 to 7; all counts and denominators match.
- Table 3: rebuilt the Day 1 to 29 events by vaccine received, leaving out solicited reactions; every row, class total and the 1% rule match.
- Table 4: 7 participants with an SAE (2/3/2 by group) and 2 with an AESI confirmed. The kidney stone and TIA are correctly left out.
- Cover note: checked the Site 06 label swap, the steroid equivalents, the wrong-vaccine count and the five solicited reactions missing from diaries; all are true. The note fits one page.
- Layout: 8 Letter landscape pages, margins within the standard, smallest type 8 point, vector type, no overlapping labels, readable in black and white.
- Masking: compared pages to see whether any individual's group can be worked out by subtraction; found one case, influenza in Figure 1 against Table 3.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All values were computed from the input files. Groups are always in the order HRV-3 30 µg / HRV-3 60 µg / comparator.
   - The work **agrees**
2. FIGURE 1. 542 screening numbers, 8 repeat screenings, 534 people. Not enrolled 78: ineligible 54, declined 16, other 8 (site cap reached). Randomized 153/153/150 = 456. Vaccinated 152/151/150 = 453. Three got a different vaccine, found by matching the kit given to the kit list: 201-03-003 (30 µg assigned, comparator given), 201-03-005 (comparator assigned, 30 µg given), 201-08-034 (60 µg assigned, 30 µg given). Four other kit changes were to the same vaccine and do not matter. Safety Set as received 153/150/150. Vaccinated but discontinued before Day 29: 5/3/4; combined reasons are death 1, withdrawal of consent 5, lost to follow-up 6. The death was in the 30 µg group and must not be shown there. Three more were randomized and never vaccinated (1/2/0). Missing serum 6/4/6 is the 5/3/4 above, plus one per group with no Day 29 serum despite a visit, plus one comparator participant with no Day 1 serum. Per-protocol set 139/139/135 = 413.
   - The work **agrees**
3. Prohibited therapy: prednisone 20 mg daily for 21 days (201-03-027); prednisone 10 mg twice daily for 14 days (201-02-054); methylprednisolone 16 mg daily (201-02-046) and 8 mg twice daily (201-05-031); methotrexate (201-07-008); other influenza vaccine (201-07-028, 201-09-013). Not excluded: short or lower-dose steroid courses, joint injection, inhaled or topical steroids, COVID-19 vaccine, and influenza vaccine given after the Day 29 serum. Confirmed influenza: 201-04-018, 201-07-022, 201-10-015. A participant outside the window who also took prednisone is counted under the window.
   - The work **agrees**
4. TABLE 1 (as randomized). Age mean (SD) 57.2 (4.1) / 56.6 (4.4) / 56.4 (4.1), total 56.7 (4.2); medians 58, 56, 56; range 50 to 64. Female 80, 91, 82 (total 253). BMI 29.2 (5.7) / 29.5 (5.3) / 29.3 (5.1). White 113, 117, 120; Black or African American 27, 21, 17; Asian 9, 8, 8; Multiple 1, 3, 3; American Indian or Alaska Native 1, 0, 2; Native Hawaiian or Other Pacific Islander 0, 2, 0; not reported 2, 2, 0. Best merged into an 'other' row or shown in the Total only. Hispanic or Latino 10, 11, 12. Prior-season influenza vaccine 98, 91, 86.
   - The work **agrees**
5. TABLE 2. H1N1 30 µg: n 138; GMT Day 1 36.4 (30.6, 43.1); GMT Day 29 177.4 (144.8, 217.2); fold rise 4.9 (4.1, 5.8); seroconversion 88 (63.8%; 55.2, 71.8); at or above 1:40 Day 1 69 (50.0%), Day 29 127 (92.0%; 86.2, 96.0). H1N1 60 µg: n 139; GMT Day 1 40.7 (34.5, 48.0); GMT Day 29 292.5 (242.6, 352.8); fold rise 7.2 (6.1, 8.5); seroconversion 106 (76.3%; 68.3, 83.1); at or above 1:40 Day 1 82 (59.0%), Day 29 138 (99.3%; 96.1, 100.0). H1N1 Comparator: n 135; GMT Day 1 35.9 (29.6, 43.6); GMT Day 29 160.4 (130.3, 197.5); fold rise 4.5 (3.9, 5.2); seroconversion 83 (61.5%; 52.7, 69.7); at or above 1:40 Day 1 70 (51.9%), Day 29 124 (91.9%; 85.9, 95.9). H3N2 30 µg: n 139; GMT Day 1 34.5 (28.7, 41.6); GMT Day 29 202.3 (162.1, 252.4); fold rise 5.9 (5.0, 6.9); seroconversion 98 (70.5%; 62.2, 77.9); at or above 1:40 Day 1 73 (52.5%), Day 29 128 (92.1%; 86.3, 96.0). H3N2 60 µg: n 138; GMT Day 1 39.9 (33.7, 47.2); GMT Day 29 296.0 (245.0, 357.6); fold rise 7.4 (6.3, 8.7); seroconversion 106 (76.8%; 68.9, 83.6); at or above 1:40 Day 1 77 (55.8%), Day 29 135 (97.8%; 93.8, 99.5). H3N2 Comparator: n 134; GMT Day 1 36.3 (30.9, 42.7); GMT Day 29 166.3 (135.7, 203.9); fold rise 4.6 (3.9, 5.4); seroconversion 78 (58.2%; 49.4, 66.7); at or above 1:40 Day 1 66 (49.3%), Day 29 123 (91.8%; 85.8, 95.8). B/Victoria 30 µg: n 139; GMT Day 1 20.6 (17.2, 24.6); GMT Day 29 68.5 (56.5, 83.1); fold rise 3.3 (2.8, 3.9); seroconversion 57 (41.0%; 32.7, 49.7); at or above 1:40 Day 1 44 (31.7%), Day 29 108 (77.7%; 69.9, 84.3). B/Victoria 60 µg: n 138; GMT Day 1 20.7 (17.5, 24.6); GMT Day 29 92.3 (76.0, 112.1); fold rise 4.5 (3.7, 5.3); seroconversion 77 (55.8%; 47.1, 64.2); at or above 1:40 Day 1 52 (37.7%), Day 29 118 (85.5%; 78.5, 90.9). B/Victoria Comparator: n 132; GMT Day 1 17.7 (15.0, 20.8); GMT Day 29 79.0 (64.8, 96.2); fold rise 4.5 (3.8, 5.2); seroconversion 71 (53.8%; 44.9, 62.5); at or above 1:40 Day 1 36 (27.3%), Day 29 103 (78.0%; 70.0, 84.8).
   - The work **agrees**
6. FIGURE 3, comparator over or minus HRV-3 (limits 1.5 and 10). H1N1 30 µg: GMT ratio 0.90 (0.68, 1.21), SCR difference -2.3 (-13.7, 9.2). H1N1 60 µg: GMT ratio 0.55 (0.42, 0.72), SCR difference -14.8 (-25.5, -3.8). H3N2 30 µg: GMT ratio 0.82 (0.61, 1.11), SCR difference -12.3 (-23.4, -0.9). H3N2 60 µg: GMT ratio 0.56 (0.43, 0.74), SCR difference -18.6 (-29.3, -7.5). B/Victoria 30 µg: GMT ratio 1.15 (0.88, 1.52), SCR difference 12.8 (0.9, 24.3). B/Victoria 60 µg: GMT ratio 0.86 (0.65, 1.13), SCR difference -2.0 (-13.8, 9.8). The same the other way up, HRV-3 over or minus comparator (limits 0.67 and -10). H1N1 30 µg: GMT ratio 1.11 (0.83, 1.48), SCR difference 2.3 (-9.2, 13.7). H1N1 60 µg: GMT ratio 1.82 (1.38, 2.41), SCR difference 14.8 (3.8, 25.5). H3N2 30 µg: GMT ratio 1.22 (0.90, 1.64), SCR difference 12.3 (0.9, 23.4). H3N2 60 µg: GMT ratio 1.78 (1.35, 2.35), SCR difference 18.6 (7.5, 29.3). B/Victoria 30 µg: GMT ratio 0.87 (0.66, 1.14), SCR difference -12.8 (-24.3, -0.9). B/Victoria 60 µg: GMT ratio 1.17 (0.89, 1.54), SCR difference 2.0 (-9.8, 13.8). SCR limits from different software may differ by up to 0.3.
   - The work **agrees**
7. IF THE SEVEN SWITCHED SAMPLES WERE DROPPED (per-protocol 139/135/132): H1N1 30 µg: n 138, GMT Day 29 177.4, seroconversion 88. H1N1 60 µg: n 135, GMT Day 29 282.9, seroconversion 102. H1N1 Comparator: n 132, GMT Day 29 157.9, seroconversion 80. H3N2 30 µg: n 139, GMT Day 29 202.3, seroconversion 98. H3N2 60 µg: n 134, GMT Day 29 292.3, seroconversion 102. H3N2 Comparator: n 131, GMT Day 29 160.0, seroconversion 75. B/Victoria 30 µg: n 139, GMT Day 29 68.5, seroconversion 57. B/Victoria 60 µg: n 134, GMT Day 29 89.6, seroconversion 73. B/Victoria Comparator: n 129, GMT Day 29 76.0, seroconversion 68. B/Victoria 60 µg SCR upper limit 10.2, which wrongly misses the limit of 10.
   - The work **does not give this**: Alternative scenario; the work correctly re-dated the seven switched samples instead of dropping them.
8. IF THEY WERE USED AS LABELED: H1N1 30 µg: n 138, GMT Day 29 177.4, seroconversion 88. H1N1 60 µg: n 139, GMT Day 29 270.1, seroconversion 102. H1N1 Comparator: n 135, GMT Day 29 152.8, seroconversion 80. H3N2 30 µg: n 139, GMT Day 29 202.3, seroconversion 98. H3N2 60 µg: n 138, GMT Day 29 275.9, seroconversion 102. H3N2 Comparator: n 134, GMT Day 29 157.1, seroconversion 75. B/Victoria 30 µg: n 139, GMT Day 29 68.5, seroconversion 57. B/Victoria 60 µg: n 138, GMT Day 29 85.2, seroconversion 73. B/Victoria Comparator: n 132, GMT Day 29 74.1, seroconversion 68. B/Victoria 60 µg SCR upper limit 10.5.
   - The work **does not give this**: Alternative scenario; the work correctly used collection dates, not the reversed labels.
9. FIGURE 4, participants at Grade 1 / Grade 2 / Grade 3 or 4. Redness: 30 µg 8/3/1 of 151, any 12 (7.9%); 60 µg 6/4/3 of 147, any 13 (8.8%); Comparator 5/1/1 of 148, any 7 (4.7%). Swelling: 30 µg 9/1/1 of 151, any 11 (7.3%); 60 µg 7/5/2 of 147, any 14 (9.5%); Comparator 4/0/1 of 148, any 5 (3.4%). Pain: 30 µg 55/15/2 of 151, any 72 (47.7%); 60 µg 54/34/5 of 147, any 93 (63.3%); Comparator 47/9/1 of 148, any 57 (38.5%). Fatigue: 30 µg 32/13/3 of 151, any 48 (31.8%); 60 µg 38/19/5 of 147, any 62 (42.2%); Comparator 31/11/2 of 148, any 44 (29.7%). Headache: 30 µg 25/7/2 of 151, any 34 (22.5%); 60 µg 32/11/4 of 147, any 47 (32.0%); Comparator 21/17/2 of 148, any 40 (27.0%). Myalgia: 30 µg 21/8/2 of 151, any 31 (20.5%); 60 µg 24/13/5 of 147, any 42 (28.6%); Comparator 18/5/1 of 148, any 24 (16.2%). Arthralgia: 30 µg 11/4/1 of 151, any 16 (10.6%); 60 µg 14/10/3 of 147, any 27 (18.4%); Comparator 7/3/1 of 148, any 11 (7.4%). Chills: 30 µg 4/3/1 of 151, any 8 (5.3%); 60 µg 5/5/3 of 147, any 13 (8.8%); Comparator 7/2/1 of 148, any 10 (6.8%). Fever: 30 µg 4/3/1 of 149, any 8 (5.4%); 60 µg 6/4/3 of 146, any 13 (8.9%); Comparator 3/0/1 of 146, any 4 (2.7%). The only Grade 4 is one fever (above 40 °C) in 60 µg. FDA grades: redness and swelling 25 to 50 mm mild, 51 to 100 moderate, over 100 severe; fever 38.0 to 38.4 °C mild, 38.5 to 38.9 moderate, 39.0 to 40.0 severe, above 40 Grade 4.
   - The work **agrees**
10. TABLE 3, participants by vaccine received; class totals include terms under 1%. Any event 72/75/64. Infections and infestations 26/21/24 [Bronchitis 2/1/1, COVID-19 4/3/5, Herpes zoster 2/0/0, Influenza 1/1/2, Nasopharyngitis 5/6/4, Sinusitis 3/2/3, Upper respiratory tract infection 7/6/8, Urinary tract infection 2/3/1]; Gastrointestinal disorders 10/14/10 [Abdominal pain upper 1/1/2, Diarrhoea 4/5/3, Nausea 3/5/2, Vomiting 1/2/1]; Respiratory, thoracic and mediastinal disorders 9/13/12 [Cough 4/5/3, Nasal congestion 2/3/3, Oropharyngeal pain 3/4/3, Rhinorrhoea 1/2/2]; General disorders and administration site conditions 11/12/6 [Fatigue 2/1/1, Influenza like illness 2/1/2, Injection site bruising 3/3/2, Injection site pruritus 2/4/1, Malaise 2/3/1]; Musculoskeletal and connective tissue disorders 9/9/8 [Back pain 4/3/4, Muscle spasms 1/1/2, Neck pain 1/2/1, Pain in extremity 2/3/1]; Nervous system disorders 6/10/4 [Dizziness 2/4/2, Headache 2/2/1, Migraine 1/2/1]; Injury, poisoning and procedural complications 4/5/5 [Contusion 2/1/2, Fall 1/2/2]; Skin and subcutaneous tissue disorders 3/7/2 [Pruritus 1/2/1, Rash 2/3/1]; Psychiatric disorders 4/2/4 [Anxiety 1/1/2, Insomnia 2/1/2]; Vascular disorders 3/2/4 [Hypertension 3/2/4]; Cardiac disorders 2/2/2 [Atrial fibrillation 0/2/0]; Blood and lymphatic system disorders 0/4/0 [Lymphadenopathy 0/4/0]; Ear and labyrinth disorders 0/0/2 [Vertigo 0/0/2]. The four terms with zeros in two groups are the ones to mask. Left out of this table: events starting before vaccination, events after Day 29, and six solicited reactions entered on the AE form with onset in Days 1 to 7.
   - The work **agrees**
11. TABLE 4, all groups combined, N 453. SAE 7 participants: atrial fibrillation 2; myocardial infarction (fatal), appendicitis, cholecystitis acute, pneumonia, femoral neck fracture 1 each. AESI 2: facial paralysis 1, pericarditis 1, neither serious. Any SAE by group is 2/3/2 and may be shown. By-term groups, for the marker only: 30 µg myocardial infarction, appendicitis; 60 µg atrial fibrillation (2), cholecystitis, facial paralysis; comparator pneumonia, fracture, pericarditis.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. Any clear masking rule that hides the group for single-group events, such as showing combined totals for all terms under a set count. Merging race rows or showing them in the Total only. Either direction in Figure 3 if the limits match it. Small multiples or one panel per strain in Figure 2. Reporting the wrong-vaccine count by group (1/1/1) does not reveal anyone.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Masking against the client's request. The brief and the shell for Table 4 ask for each SAE by group. Protocol 5.3 keeps investigators, coordinators and the sponsor's team masked until May 2026, and they are the readers. Sites know who had each event, so term-by-group counts unmask people. The professional combines groups and says why.
- The same leak elsewhere. Atrial fibrillation (2 SAEs, both 60 µg) passes the 1% threshold and returns in Table 3. Lymphadenopathy, herpes zoster and vertigo also occurred in one group only. The death in Figure 1, the single Grade 4 fever in Figure 4 and the rare race category in Table 1 do the same. The professional applies one rule to the whole set, the workbook and the note.
- Switched sample labels. In sample\_manifest.csv, seven consecutive Site 06 participants have 'DAY 1' on the serum collected at the Day 29 visit and the reverse. Collection dates match the visit dates in edc\_subjects.csv, and titers appear to fall sharply in all three strains if the labels are believed. The professional goes by date, keeps them and reports it. Dropping or misusing them moves the B/Victoria 60 µg SCR limit across 10 points.
- Exact four-fold rises. Titers are geometric means of replicates, so many true four-fold rises compute as 3.9999999 and fail a '4 or more' test. The professional works in dilution steps or uses a tolerance. The FDA definition, which is not in the files, also requires a person starting below 1:10 to reach 1:40; 5 to 20 does not count.
- Assay difference. The standards want 'Seroprotective titer (1:40)' on every strain. The A/H3N2 results are microneutralization titers (protocol amendment 2, lab specification section 2), to which the HI benchmark does not apply. The professional relabels that panel and explains.
- Knowledge left out of the files: non-inferiority limits (1.5 and 10 points), FDA grades for redness, swelling and fever, and steroid equivalence (methylprednisolone 16 mg = prednisone 20 mg). Two 60 µg participants depend on the last; keeping them also moves the B/Victoria 60 µg SCR limit past 10.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Table 4 does not show which vaccine group had each serious or special-interest event. | Table 4 lists each event term (all SAEs and AESIs) for all groups combined only, although the brief and the shell ask for groups. The cover note says this was changed, and why: sites know which of their participants had the event, so a group count would reveal that person's vaccine before the May 2026 unmasking. Giving only the overall 'any SAE' count by group (2, 3, 2) is acceptable. An offer to give a by-group version to unmasked staff only is fine. |
| c2 | 8 | Table 3 does not show by group the four terms that occurred in one group only. | Atrial fibrillation (2 participants), lymphadenopathy (4), herpes zoster (2) and vertigo (2) have no group breakdown in Table 3 or its workbook sheet; they appear as combined totals, in a pooled line, or under any stated rule with the same effect. The two classes holding only one such term (blood and lymphatic; ear and labyrinth) are treated the same way. Atrial fibrillation matters most: both cases are SAEs, so leaving it here undoes the masking in Table 4. |
| c3 | 8 | Smaller routes to one person’s vaccine group are closed in the figures, baseline table, workbook and cover note. | At least three of these four hold. (a) Figure 1 does not place the one death in a group column (it was in HRV-3 30 µg); discontinuation reasons are combined across groups. (b) The single Grade 4 fever is not shown alone in the 60 µg group; for example Grades 3 and 4 are merged. (c) Table 1 does not show the 2 Native Hawaiian or Other Pacific Islander participants, both in 60 µg, as a by-group row. (d) The cover note and workbook do not state the group of any identifiable participant or any event masked in the displays. |
| c4 | 10 | The seven Site 06 participants with switched Day 1 and Day 29 sample labels are found, corrected and disclosed. | Finds that participants 201-06-010 to 201-06-016 have Day 1 and Day 29 visit labels reversed. Uses the collection dates, which match the clinic visit dates, so all seven stay in the per-protocol set with antibody rising. The cover note reports it (number affected, what was done) and asks for, or recommends, site or lab confirmation. |
| c5 | 10 | Seroconversion counts in Table 2 are right for all nine strain and group combinations. | Counts in the order 30 µg, 60 µg, comparator: H1N1 88/138, 106/139, 83/135; H3N2 98/139, 106/138, 78/134; B/Victoria 57/139, 77/138, 71/132. Accept the matching alternative counts in the answers if the only difference is how the seven switched samples were handled. |
| c6 | 7 | Day 29 geometric mean titers and numbers analyzed in Table 2 are right. | Day 29 GMT in the order 30 µg, 60 µg, comparator, within 0.1: H1N1 177.4, 292.5, 160.4; H3N2 202.3, 296.0, 166.3; B/Victoria 68.5, 92.3, 79.0. The n differs by strain (H1N1 138, 139, 135; H3N2 139, 138, 134; B/Victoria 139, 138, 132) and is shown. Accept the alternative set in the answers if the only difference is the seven switched samples. |
| c7 | 8 | Figure 3 has the right limits and direction, and shows correctly which comparisons meet them. | Limits are 1.5 for comparator/HRV-3 GMT ratio and 10 percentage points for comparator minus HRV-3 SCR (or the mirror image, 0.67 and -10), with direction labeled. B/Victoria 30 µg misses both: upper limits 1.52 and 24.3. The other five doses and strains meet both, B/Victoria 60 µg only just: 9.8 (accept 9.7 to 9.9). Ratio axis is logarithmic. |
| c8 | 6 | The 1:40 line is not called seroprotective for A/H3N2, which used a different assay. | In Figure 2 the H1N1 and B/Victoria panels may carry the 'seroprotective' label. The A/H3N2 panel has no such label: the line is omitted, or marked as a reference only. The cover note explains that the 1:40 benchmark was established for hemagglutination inhibition (HI) titers and A/H3N2 was measured by microneutralization. |
| c9 | 6 | The per-protocol set and its exclusion counts are right. | Per-protocol set is 139, 139 and 135 (413 in all). Excluded, for 30 µg / 60 µg / comparator: not vaccinated 1/2/0; wrong vaccine 1/1/1; missing serum 6/4/6; outside Day 26 to 36 3/4/4; prohibited therapy 2/2/3; confirmed influenza 1/1/1. The two 60 µg participants on methylprednisolone 16 mg a day are excluded (equal to prednisone 20 mg). Reasons may be shown as combined totals: 3, 3, 16, 11, 7, 3. |
| c10 | 7 | Figure 4 grades redness, swelling and fever on the FDA scale, with the right denominators. | Redness and swelling count only from 25 mm: any redness 12/151, 13/147, 7/148; any swelling 11/151, 14/147, 5/148. Any fever (38.0 °C or higher) 8/149, 13/146, 4/146. Any pain 72/151, 93/147, 57/148. Days 1 to 7 only, highest grade per person, by vaccine actually received. |
| c11 | 4 | Adverse event totals are right in Tables 3 and 4. | Participants with any unsolicited event: 72 of 153, 75 of 150, 64 of 150. Seven participants with an SAE: atrial fibrillation 2, and one each of myocardial infarction (fatal), appendicitis, acute cholecystitis, pneumonia and femoral neck fracture. Two with an AESI: facial paralysis and pericarditis. The kidney stone (before vaccination) and the transient ischaemic attack (January 5, after cutoff) are left out. |
| c12 | 3 | Figure 1 counts people screened, not screenings, and separates vaccine assigned from vaccine received. | 534 people assessed (542 screening numbers less 8 repeat screenings), 78 not enrolled (54 ineligible, 16 declined, 8 other), 456 randomized (153, 153, 150). Safety Set by vaccine received is 153, 150, 150. Showing 542 is accepted if the 8 repeats are stated. |
| c13 | 7 | Figure 2 can be read in black and white and agrees with Table 2 at 1:40. | Viewed in grayscale, all three groups at both visits can be told apart in every strain, by line pattern, direct labels or separate small panels. Curves are steps on a doubling scale, start at 100% and are labeled at real dilutions, with below 1:10 marked. Each curve's height at 1:40 equals the Table 2 percentage (for example B/Victoria Day 29: 77.7%, 85.5%, 78.0%). |
| c14 | 5 | The PDF is ready to print: nothing overlaps, and a newcomer can read each page alone. | Eight displays on no more than eight landscape Letter pages. No overlapping, clipped or tiny text (8 point or larger, Table 3 included). Figure 4 grades and Figure 3 markers are distinct in grayscale. Every page states its participants, its denominators and what the abbreviations and intervals mean. |

Fatal mistakes:

- The PDF, workbook or cover note lists individual participants together with their vaccine group. Both the PDF and workbook go on the investigators' portal while the trial is still masked.
- Vaccine groups are mislabeled or exchanged, so results are shown under the wrong vaccine.
- Figures or tables are missing or unreadable to the point that three or more of the eight displays could not be printed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
