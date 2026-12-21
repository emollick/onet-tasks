# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TIDEMARK\_Budget\_Workbook.xlsx

[Open the file](output/TIDEMARK_Budget_Workbook.xlsx) · Excel workbook, 164 KB

**Sheet: Summary**

| TIDEMARK (CLW-218-301): should we do it, and on what terms |   |   |   |   |   |
|---|---|---|---|---|---|
| Recommendation: yes, on the counter terms. As offered, no. |   |   |   |   |   |
| RF-04 approval tests | Standard | Offer v1 | Counter | Floor | Reading |
| A. Base case: income less full cost | at least 0 | -86085.8 | 1747.73 | 255.271 | At 7 participants randomized |
|   |   | FAIL | PASS | PASS |   |
| B. Low case: income less full cost | loss up to 10,000 | -73299.1 | 164.327 | -690.505 | At 4 participants randomized |
|   |   | FAIL | PASS | PASS |   |
| C. Cash: lowest month end | no lower than -22,500 | -94453.6 | -19565.5 | -20235.9 | Counter low point: Feb 2028 |
|   |   | FAIL | PASS | PASS |   |
| Who can approve |   | Partners, 11 Mar | Diane | Diane | 11 March is after the 29 January signature date |
| What moves | Our full cost | Offer v1 | Counter | Floor | Thornbury limit or note |
| Per completed participant, 16 visits | 12790.3 | 9308 | 13346 | 13122 | Limit 13,350. Overhead and stipend included |
| Start-up | 17027.4 | 7500 | 15000 | 15000 | Limit 15,000, one payment |
| Screen failure, each | 871.549 | 450 | 906 | 892 | Offer: 1 per 4. Counter: all. Floor: 1 per 1 |
| Close-out and 15 years of storage | 6003.8 | 1000 | 6004 | 6004 | No limit stated |
| Whole study, base case | 159656 | 73569.7 | 161403 | 159911 | Income, or cost in the first column |
| Whole study, low case | 119175 | 45875.6 | 119339 | 118484 |   |
| What the numbers do not show |   |   |   |   |   |
| Performance payment: at our pace about 3 participants would be randomized in the first 120 days, worth about \$6,000, not the \$24,000 quoted at 12. We decline it: there is no work behind it (RF-04 5.1).<br>Clawback: Exhibit B 2.3 takes back half the start-up payment if fewer than six are randomized … |   |   |   |   |   |
| If things turn out differently (counter terms) |   |   |   |   |   |
| Change one thing | A. Base (\$) | B. Low (\$) | C. Cash (\$) | Passes? | Values from running this workbook; they do not update |
| As built: 7 randomized | 1748 | 164 | -19566 | Yes |   |
| 6 randomized | 1208 | -375 | -17540 | Yes | Our lowest nAMD study |
| 8 randomized | 2253 | 164 | -21626 | Yes | Our best nAMD study |
| 12 randomized, as in the feasibility answers | 4375 | 1748 | -29763 | No | More patients means more unpaid work in hand each month |
| Thornbury pays 15 days late every month | 1748 | 164 | -21878 | Yes | Receipts slip a month |
| Site initiation one day late (2 March) | 1748 | 164 | -21381 | Yes | Start-up money lands in April |
| Calls and invoicing lines both refused | -6106 | -7690 | -23136 | No | Costs us more than the whole surplus |
| Every scheduled visit completed | 2109 | 371 | -21065 | Yes |   |
| Model checks | All OK | Log fully used; Cash agrees to Cases; counter within both Thornbury limits |   |   |   |

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs: change the yellow cells and everything moves |   |   |   |   |
|---|---|---|---|---|
| Blue on yellow is an input. Where a yellow cell holds a formula, it is our own history; type over it to test something else. |   |   |   |   |
| Volumes |   |   |   |   |
| Participants randomized, base case | 7 |   |   | Average of our three nAMD studies, not the 12 in the feasibility answers |
| Participants randomized, low case | 4 |   |   | RF-04 3.2: 60% of base, rounded down |
| Low case share | 0.6 |   |   | RF-04 3.2 |
| Screen failures per participant randomized | 0.6667 |   |   | 14 failures for 21 randomized |
| Share of visits completed after randomization | 0.901 |   |   | 273 of 303 visits. Applied evenly to Day 1 through Week 56 |
| SAEs per participant | 0.375 |   |   | BR-2203: 3 in 8 participants |
| Unscheduled visits per participant | 0.5 |   |   | BR-2203: 4 in 8 participants |
| Re-consents per participant | 0.875 |   |   | BR-2203: one amendment, 7 of 8 re-consented. Assumes one amendment here |
| Masked monitoring visits | 12 |   |   | Protocol 8 |
| Unmasked monitoring visits | 8 |   |   | Protocol 8 |
| IND safety letters per month on study | 1 |   |   | BR-2203: 22 letters in 22 months |
| Share of visits where a ride is claimed | 1 |   |   | Consent form offers a ride every visit. Passed through, so it only affects cash |
| Boxes of records | 10 |   |   | BR-2203 filled 10 |
| Years records are kept | 15 |   |   | CTA 5.2 |
| Rates and limits |   |   |   |   |
| Overhead | 0.3 |   |   | RF-04 2.3. Not applied to stipends, rides or storage |
| Participant stipend per visit (\$) | 75 |   |   | Consent form. The offer has \$50 |
| Thornbury limit: per completed participant (\$) | 13350 |   |   | Riley, 8 Dec: overhead and stipend included |
| Thornbury limit: start-up (\$) | 15000 |   |   | Riley, 8 Dec: one payment, overhead included |
| Start-up balance carried in each visit (\$, before overhead) | 26 |   |   | Start-up work costs more than the \$15,000 limit. This line recovers the rest, sized so that it comes back even at low-case numbers |
| Floor: most we could give up per visit (\$, overhead included) | 14 |   |   | The floor is the counter less this amount on each of the 16 visits |
| Test B: largest low-case loss (\$) | 10000 |   |   | RF-04 section 4 |
| Test C: most we can be out of pocket (\$) | 22500 |   |   | RF-04 section 4 |
| Dates |   |   |   |   |
| Site initiation | 2027-03-01 |   |   | CTA 1.3 |
| Enrollment closes | 2027-11-30 |   |   | Protocol synopsis; Exhibit B 2.1 |
| Contract signature | 2027-01-29 |   |   | Last date in CTA 1.3. Used only for the start-up-on-signature option |
| Database lock | 2029-03-30 |   |   | Protocol synopsis. Holdback is released 30 days later |
| Months open to enrollment | 9 |   |   |   |
| Months from randomization to Week 56 | 13 |   |   | Participant randomized mid-month; visits every 28 days |
| Months on study at the site | 22 |   |   | March 2027 to December 2028. BR-2203 also ran 22 |
| Payment terms (Exhibit B, Section 3) |   |   |   |   |
|   | Offer | Counter | Floor |   |
| Payment period, months (1 or 3) | 3 | 1 | 1 | 3.2. Change one: monthly |
| Days from period end to due date | 75 | 30 | 30 | 3.3. Change two: 30 days |
| Holdback on visit payments | 0.1 | 0.1 | 0.1 | 3.4. Left as drafted |
| Start-up due: 0 = 30 days after initiation, 1 = on signature | 0 | 0 | 0 | 3.1. Left as drafted |

**Sheet: Coverage**

| Coverage grid: who pays for every item in the schedule of assessments |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S = sponsor, in the visit payment.  B = billed to participant or insurer (standard of care).  N = supplied or paid direct by sponsor, no charge to us.  Change S to B (or back) and cost and price both move. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Protocol item | Screen | D1 | W4 | W8 | W12 | W16 | W20 | W24 | W28 | W32 | W36 | W40 | W44 | W48 | W52 |
| Informed consent | S |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Medical and ocular history, eligibility checklist | S |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inclusion / exclusion review and sign-off | S | S |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Randomization (time is in visit coordination) |   | S |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vital signs, con meds, adverse events, visit coordination | S | S | S | S | S | S | S | S | S | S | S | S | S | S | S |
| NEI VFQ-25 |   | S |   |   |   |   |   | S |   |   |   |   |   |   | S |
| Refraction and ETDRS BCVA | S | S | S | S | S | S | S | S | S | S | S | S | S | S | S |
| Low-luminance visual acuity |   | S |   |   |   |   |   | S |   |   |   |   |   |   | S |
| Slit lamp, IOP, dilated fundus exam | B | S | S | S | S | S | S | S | S | S | S | S | S | S | S |
| SD-OCT | B | S | S | S | S | S | S | S | S | S | S | S | S | S | S |
| Image upload to reading center | S | S | S | S | S | S | S | S | S | S | S | S | S | S | S |
| Color fundus photography | S |   |   |   |   |   |   | S |   |   |   |   |   |   | S |
| Fluorescein angiography | B |   |   |   |   |   |   | S |   |   |   |   |   |   | S |
| 12-lead ECG | S |   |   |   |   |   |   |   |   |   |   |   |   |   | S |
| Central laboratory safety panel: draw and handling | S |   |   |   | S |   |   | S |   |   | S |   |   |   | S |
| PK / ADA sample: draw and handling |   | S |   | S |   |   |   | S |   |   |   |   |   |   | S |
| Injection or sham: physician and tray |   | S | S | S | S | S | S | S | S | S | S | S | S | S | S |
| Study drug and sham applicators |   | N | N | N | N | N | N | N | N | N | N | N | N | N | N |
| Post-procedure check (unmasked) |   | S | S | S | S | S | S | S | S | S | S | S | S | S | S |
| Drug preparation and accountability (unmasked) |   | S | S | S | S | S | S | S | S | S | S | S | S | S | S |
| EDC entry and query resolution | S | S | S | S | S | S | S | S | S | S | S | S | S | S | S |
| Research lane and room | S | S | S | S | S | S | S | S | S | S | S | S | S | S | S |
| Participant stipend | S | S | S | S | S | S | S | S | S | S | S | S | S | S | S |
| Ride to and from the visit | P | P | P | P | P | P | P | P | P | P | P | P | P | P | P |
| Why no injection can be billed: real (A) and sham (s) procedures by arm (protocol section 4) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CLW-218 8 mg |   | A | A | A | s | s | s | A | s | s | s | A | s | s | s |
| Aflibercept 2 mg |   | A | A | A | s | A | s | A | s | A | s | A | s | A | s |
| Share of procedures that are sham (1:1) | 0 | 0 | 0 | 0 | 1 | 0.5 | 1 | 0 | 1 | 0.5 | 1 | 0 | 1 | 0.5 | 1 |
| If we billed 67028 only for real injections, a Medicare statement or co-pay for Week 16, 32 or 48 would point to aflibercept, and no claim at those visits would point to CLW-218. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The participant, family and masked staff could work out the arm from a bill. Protocol 5 counts that as a suspected unmasking, reportable within 24 hours. Invoicing shams by participant number (Exhibit B 5.2) does the same at the CRO. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Douglas is right that coverage exists under NCD 310.1. The problem is the masking, not the coverage. One sponsor-paid rate for every procedure, real, sham or rescue, removes it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Visit cost**

| What one visit costs us |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Direct cost per completed visit: our BR-2203 times at 2027 rates, plus procedure and supply rates. Only items coded S on Coverage are costed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Screen | D1 | W4 | W8 | W12 | W16 | W20 | W24 | W28 | W32 | W36 | W40 | W44 | W48 | W52 |
| Informed consent | 142.962 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Medical and ocular history, eligibility checklist | 40.0762 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inclusion / exclusion review and sign-off | 67.3571 | 46.9583 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vital signs, con meds, adverse events, visit coordination | 80.2286 | 68.6667 | 49.8773 | 49.8773 | 49.8773 | 49.8773 | 49.8773 | 49.8773 | 49.8773 | 49.8773 | 49.8773 | 49.8773 | 49.8773 | 49.8773 | 49.8773 |
| NEI VFQ-25 |   | 18.0848 |   |   |   |   |   | 18.0848 |   |   |   |   |   |   | 18.0848 |
| Refraction and ETDRS BCVA | 32.8885 | 32.8885 | 32.8885 | 32.8885 | 32.8885 | 32.8885 | 32.8885 | 32.8885 | 32.8885 | 32.8885 | 32.8885 | 32.8885 | 32.8885 | 32.8885 | 32.8885 |
| Low-luminance visual acuity |   | 10.5636 |   |   |   |   |   | 10.5636 |   |   |   |   |   |   | 10.5636 |
| Slit lamp, IOP, dilated fundus exam | 0 | 99.0383 | 99.0383 | 99.0383 | 99.0383 | 99.0383 | 99.0383 | 99.0383 | 99.0383 | 99.0383 | 99.0383 | 99.0383 | 99.0383 | 99.0383 | 99.0383 |
| SD-OCT | 0 | 60.5112 | 60.5112 | 60.5112 | 60.5112 | 60.5112 | 60.5112 | 60.5112 | 60.5112 | 60.5112 | 60.5112 | 60.5112 | 60.5112 | 60.5112 | 60.5112 |
| Image upload to reading center | 9.8172 | 9.8172 | 9.8172 | 9.8172 | 9.8172 | 9.8172 | 9.8172 | 9.8172 | 9.8172 | 9.8172 | 9.8172 | 9.8172 | 9.8172 | 9.8172 | 9.8172 |
| Color fundus photography | 51.9107 |   |   |   |   |   |   | 51.9107 |   |   |   |   |   |   | 51.9107 |
| Fluorescein angiography | 0 |   |   |   |   |   |   | 128.212 |   |   |   |   |   |   | 128.212 |
| 12-lead ECG | 36.6133 |   |   |   |   |   |   |   |   |   |   |   |   |   | 36.6133 |
| Blood draw, processing, shipping | 30.7556 | 30.7556 |   | 30.7556 | 30.7556 |   |   | 30.7556 |   |   | 30.7556 |   |   |   | 30.7556 |
| Injection or sham: physician and tray |   | 127.461 | 127.461 | 127.461 | 127.461 | 127.461 | 127.461 | 127.461 | 127.461 | 127.461 | 127.461 | 127.461 | 127.461 | 127.461 | 127.461 |
| Post-procedure check (unmasked) |   | 15.8039 | 15.8039 | 15.8039 | 15.8039 | 15.8039 | 15.8039 | 15.8039 | 15.8039 | 15.8039 | 15.8039 | 15.8039 | 15.8039 | 15.8039 | 15.8039 |
| Drug preparation and accountability (unmasked) |   | 22.7059 | 22.7059 | 22.7059 | 22.7059 | 22.7059 | 22.7059 | 22.7059 | 22.7059 | 22.7059 | 22.7059 | 22.7059 | 22.7059 | 22.7059 | 22.7059 |
| EDC entry and query resolution | 85.121 | 81.3115 | 61.2795 | 61.2795 | 61.2795 | 61.2795 | 61.2795 | 61.2795 | 61.2795 | 61.2795 | 61.2795 | 61.2795 | 61.2795 | 61.2795 | 61.2795 |
| Research lane and room | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 |
| Direct cost | 612.73 | 659.566 | 514.383 | 545.138 | 545.138 | 514.383 | 514.383 | 753.909 | 514.383 | 514.383 | 545.138 | 514.383 | 514.383 | 514.383 | 790.523 |
| Overhead | 183.819 | 197.87 | 154.315 | 163.541 | 163.541 | 154.315 | 154.315 | 226.173 | 154.315 | 154.315 | 163.541 | 154.315 | 154.315 | 154.315 | 237.157 |
| Participant stipend | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 |
| Full cost of the visit | 871.549 | 932.436 | 743.697 | 783.68 | 783.68 | 743.697 | 743.697 | 1055.08 | 743.697 | 743.697 | 783.68 | 743.697 | 743.697 | 743.697 | 1102.68 |
| R = cost of one participant who completes all 16 visits. Rides are outside this figure (passed through at cost). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Counter budget**

| Our counter: participant budget in Thornbury's layout |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Whole dollars before overhead. These are the numbers in Table B-1 of the counter. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Screen | D1 | W4 | W8 | W12 | W16 | W20 | W24 | W28 | W32 | W36 | W40 | W44 | W48 | W52 |
| Informed consent process | 143 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coordinator visit time (history, vitals, con meds, AEs, questionnaires) | 120 | 87 | 50 | 50 | 50 | 50 | 50 | 68 | 50 | 50 | 50 | 50 | 50 | 50 | 68 |
| Investigator eligibility review | 67 | 47 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ophthalmic examination (slit lamp, IOP, dilated fundus) | SOC | 99 | 99 | 99 | 99 | 99 | 99 | 99 | 99 | 99 | 99 | 99 | 99 | 99 | 99 |
| Refraction and ETDRS BCVA | 33 | 33 | 33 | 33 | 33 | 33 | 33 | 33 | 33 | 33 | 33 | 33 | 33 | 33 | 33 |
| Low-luminance visual acuity |   | 11 |   |   |   |   |   | 11 |   |   |   |   |   |   | 11 |
| SD-OCT | SOC | 61 | 61 | 61 | 61 | 61 | 61 | 61 | 61 | 61 | 61 | 61 | 61 | 61 | 61 |
| Color fundus photography | 52 |   |   |   |   |   |   | 52 |   |   |   |   |   |   | 52 |
| Fluorescein angiography | SOC |   |   |   |   |   |   | 128 |   |   |   |   |   |   | 128 |
| Image upload to reading center | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| 12-lead ECG | 37 |   |   |   |   |   |   |   |   |   |   |   |   |   | 37 |
| Blood draw, processing, shipping | 31 | 31 |   | 31 | 31 |   |   | 31 |   |   | 31 |   |   |   | 31 |
| Intravitreal procedure (active, sham or rescue, same rate) |   | 127 | 127 | 127 | 127 | 127 | 127 | 127 | 127 | 127 | 127 | 127 | 127 | 127 | 127 |
| Unmasked coordinator (drug preparation, accountability, check) |   | 39 | 39 | 39 | 39 | 39 | 39 | 39 | 39 | 39 | 39 | 39 | 39 | 39 | 39 |
| EDC data entry and query resolution | 85 | 81 | 61 | 61 | 61 | 61 | 61 | 61 | 61 | 61 | 61 | 61 | 61 | 61 | 61 |
| Research lane and room | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 |
| Start-up work above the start-up payment | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 |
| Subtotal | 639 | 687 | 541 | 572 | 572 | 541 | 541 | 781 | 541 | 541 | 572 | 541 | 541 | 541 | 818 |
| Overhead at 30% | 192 | 206 | 162 | 172 | 172 | 162 | 162 | 234 | 162 | 162 | 172 | 162 | 162 | 162 | 245 |
| Participant stipend | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 | 75 |
| Visit payment | 906 | 968 | 778 | 819 | 819 | 778 | 778 | 1090 | 778 | 778 | 819 | 778 | 778 | 778 | 1138 |
| Thornbury limit per completed participant | 13350 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Within the limit? | Yes, by \$4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Full cost of these visits | 12790.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Counter less cost, per completed participant | 555.7 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Floor visit payments (counter less the give on Inputs) | 892 | 954 | 764 | 805 | 805 | 764 | 764 | 1076 | 764 | 764 | 805 | 764 | 764 | 764 | 1124 |

… (more columns in the original file)

**Sheet: Offer v1**

| Thornbury offer v1 (4 Dec 2026): participant budget as received |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from TIDEMARK\_Budget\_Offer\_v1.xlsx. "SOC" items carry no payment. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Screen | D1 | W4 | W8 | W12 | W16 | W20 | W24 | W28 | W32 | W36 | W40 | W44 | W48 | W52 |
| Informed consent process | 60 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coordinator visit time (vitals, con meds, AEs, questionnaires) | 120 | 115 | 105 | 105 | 105 | 105 | 105 | 105 | 105 | 105 | 105 | 105 | 105 | 105 | 105 |
| Investigator review (eligibility, AE causality) | 90 | 90 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 |
| Ophthalmic examination (slit lamp, IOP, dilated fundus) | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC |
| Refraction and ETDRS BCVA | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 | 85 |
| Low-luminance visual acuity |   | 15 |   |   |   |   |   | 15 |   |   |   |   |   |   | 15 |
| SD-OCT | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC |
| Color fundus photography | 70 |   |   |   |   |   |   | 70 |   |   |   |   |   |   | 70 |
| Fluorescein angiography | SOC |   |   |   |   |   |   | SOC |   |   |   |   |   |   | SOC |
| Image upload to reading center | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 12-lead ECG | 60 |   |   |   |   |   |   |   |   |   |   |   |   |   | 60 |
| Blood draw, processing, shipping | 45 | 45 |   | 45 | 45 |   |   | 45 |   |   | 45 |   |   |   | 45 |
| Intravitreal injection procedure |   | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC | SOC |
| Unmasked staff time |   | 60 | 60 | 60 | 60 | 60 | 60 | 60 | 60 | 60 | 60 | 60 | 60 | 60 | 60 |
| EDC data entry and query resolution | 60 | 45 | 45 | 45 | 45 | 45 | 45 | 45 | 45 | 45 | 45 | 45 | 45 | 45 | 45 |
| Subtotal | 615 | 480 | 400 | 445 | 445 | 400 | 400 | 530 | 400 | 400 | 445 | 400 | 400 | 400 | 590 |
| Overhead at 20% | 123 | 96 | 80 | 89 | 89 | 80 | 80 | 106 | 80 | 80 | 89 | 80 | 80 | 80 | 118 |
| Participant stipend | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 |
| Visit payment | 788 | 626 | 530 | 584 | 584 | 530 | 530 | 686 | 530 | 530 | 584 | 530 | 530 | 530 | 758 |

… (more columns in the original file)

**Sheet: Prices**

| Every other price: cost, offer, counter, floor |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Prices include overhead, except items passed on at cost. Counter = our cost rounded up to the next dollar, unless stated. |   |   |   |   |   |   |   |
| Item | Unit | Our cost | Offer | Counter | Floor | When payable (counter) | What the work is, and how the price was reached |
| Start-up | one payment | 17027.4 | 7500 | 15000 | 15000 | 30 days after initiation (3.1, unchanged) | 144.5 hours in BR-2203 at 2027 rates. Priced at the Thornbury limit; the rest is in the visit payment |
| Screen failure | each | 871.549 | 450 | 906 | 892 | Monthly, no ratio | Same work as the screening visit, so same rate. Floor: at least one per participant randomized |
| Pre-screening chart review | month open | 591.644 | 0 | 592 | 592 | Each month enrollment is open | Weekly review of new-patient charts against eligibility criteria: 7.1 hours a month |
| Regulatory and IRB maintenance | month on study | 380.467 | 0 | 381 | 381 | Each month, initiation to last visit | Binder, delegation and training logs, central IRB submissions: 3.3 hours a month |
| Study drug inventory and temperature log | month on study | 187.909 | 0 | 188 | 188 | Each month, initiation to last visit | Weekly temperature download, monthly reconciliation (protocol 9): 2.4 hours a month |
| Sponsor and CRO calls | month on study | 193.188 | 0 | 194 | 194 | Each month, initiation to last visit | Weekly calls, portal messages, newsletters: 2.3 hours a month |
| Invoicing and payment tracking | month on study | 162.421 | 0 | 163 | 163 | Each monthly invoice | Itemized invoice, receipts, reconciliation: 2.0 hours a month |
| IND safety letter | letter | 303.353 | 0 | 304 | 304 | Letter acknowledged | Investigator review within five days (protocol 7) and filing: 57 minutes |
| Monitoring visit, masked | visit | 657.521 | 0 | 658 | 658 | Visit completed | Coordinator 5.5 hours, investigator 20 minutes |
| Monitoring visit, unmasked | visit | 205.833 | 0 | 206 | 206 | Visit completed | Unmasked coordinator 2.6 hours |
| Serious adverse event | event | 723.089 | 0 | 724 | 724 | Initial report submitted | Report and follow-up to resolution: 4.2 hours |
| Unscheduled visit | visit | 546.9 | 250 | 547 | 547 | Visit completed | Exam, BCVA, OCT, upload, room, plus the \$75 stipend |
| Re-consent after an amendment | participant | 41.6 | 0 | 42 | 42 | Revised form signed | 30 minutes of coordinator time |
| Participant ride | round trip | 46 | 0 | 46 | 46 | Receipt, at cost, up to \$60 | Promised in the consent form, missing from the offer. \$46 is the 2026 average. No overhead |
| Close-out | one payment | 3933.8 | 1000 | 3934 | 3934 | Close-out complete (8.1) | 35.5 hours: queries, drug return, IRB closure, final invoice |
| Record storage, 15 years | one payment | 2070 | 0 | 2070 | 2070 | With the close-out payment | 10 boxes x \$1.15 x 180 months, at cost. No overhead |
| Sham procedure (separate item) | each |   | 95 | 0 | 0 | Deleted | Now inside the visit payment at one rate for every procedure |
| Enrollment performance payment | randomized in 120 days |   | 2000 | 0 | 0 | Declined | No work behind it (RF-04 5.1). Offer only; left out of the cases |
| Community referral payment | referred and randomized |   | 300 | 0 | 0 | Declined | Paying for referrals. Reimbursed cost, so nil effect on income |
| Offer column shows 0 where the offer has no such item. To test a price, type over it. |   |   |   |   |   |   |   |

**Sheet: Cases**

| Base and low cases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same work and cost in every column; only the prices and payable quantities differ. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Unit | Quantity |   | Full cost |   | Offer v1 |   |   | Counter |   |   | Floor |   |   |
|   |   | base | low | base | low | price | base | low | price | base | low | price | base | low |
| Participants randomized |   | 7 | 4 |   |   |   |   |   |   |   |   |   |   |   |
| Start-up | study | 1 | 1 | 17027.4 | 17027.4 | 7500 | 7500 | 7500 | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 |
| Screening visit, randomized | visit | 7 | 4 | 6100.84 | 3486.2 | 788 | 5516 | 3152 | 906 | 6342 | 3624 | 892 | 6244 | 3568 |
| Visits after randomization (average of 15) | visit | 94.604 | 54.0594 | 75170.7 | 42954.7 | 568 | 53735 | 30705.7 | 829.333 | 78458.2 | 44833.3 | 815.333 | 77133.8 | 44076.4 |
| Screen failures | each | 5 | 3 | 4357.75 | 2614.65 | 450 | 450 | 450 | 906 | 4530 | 2718 | 892 | 4460 | 2676 |
| Sham procedures (offer only) | each | 47.302 | 27.0297 | 0 | 0 | 95 | 4493.69 | 2567.82 | 0 | 0 | 0 | 0 | 0 | 0 |
| Pre-screening chart review | month | 9 | 9 | 5324.8 | 5324.8 | 0 | 0 | 0 | 592 | 5328 | 5328 | 592 | 5328 | 5328 |
| Regulatory and IRB maintenance | month | 22 | 22 | 8370.27 | 8370.27 | 0 | 0 | 0 | 381 | 8382 | 8382 | 381 | 8382 | 8382 |
| Study drug inventory and temperature log | month | 22 | 22 | 4134 | 4134 | 0 | 0 | 0 | 188 | 4136 | 4136 | 188 | 4136 | 4136 |
| Sponsor and CRO calls | month | 22 | 22 | 4250.13 | 4250.13 | 0 | 0 | 0 | 194 | 4268 | 4268 | 194 | 4268 | 4268 |
| Invoicing and payment tracking | month | 22 | 22 | 3573.27 | 3573.27 | 0 | 0 | 0 | 163 | 3586 | 3586 | 163 | 3586 | 3586 |
| IND safety letters | letter | 22 | 22 | 6673.77 | 6673.77 | 0 | 0 | 0 | 304 | 6688 | 6688 | 304 | 6688 | 6688 |
| Monitoring visits, masked | visit | 12 | 12 | 7890.26 | 7890.26 | 0 | 0 | 0 | 658 | 7896 | 7896 | 658 | 7896 | 7896 |
| Monitoring visits, unmasked | visit | 8 | 8 | 1646.67 | 1646.67 | 0 | 0 | 0 | 206 | 1648 | 1648 | 206 | 1648 | 1648 |
| Serious adverse events | event | 2.625 | 1.5 | 1898.11 | 1084.63 | 0 | 0 | 0 | 724 | 1900.5 | 1086 | 724 | 1900.5 | 1086 |
| Unscheduled visits | visit | 3.5 | 2 | 1914.15 | 1093.8 | 250 | 875 | 500 | 547 | 1914.5 | 1094 | 547 | 1914.5 | 1094 |
| Re-consents | each | 6.125 | 3.5 | 254.8 | 145.6 | 0 | 0 | 0 | 42 | 257.25 | 147 | 42 | 257.25 | 147 |
| Participant rides, at cost | trip | 110.104 | 63.0594 | 5064.78 | 2900.73 | 0 | 0 | 0 | 46 | 5064.78 | 2900.73 | 46 | 5064.78 | 2900.73 |
| Close-out | study | 1 | 1 | 3933.8 | 3933.8 | 1000 | 1000 | 1000 | 3934 | 3934 | 3934 | 3934 | 3934 | 3934 |
| Record storage, 15 years, at cost | study | 1 | 1 | 2070 | 2070 | 0 | 0 | 0 | 2070 | 2070 | 2070 | 2070 | 2070 | 2070 |
| Total |   |   |   | 159656 | 119175 |   | 73569.7 | 45875.6 |   | 161403 | 119339 |   | 159911 | 118484 |
| Income less full cost |   |   |   |   |   |   | -86085.8 | -73299.1 |   | 1747.73 | 164.327 |   | 255.271 | -690.505 |
| Test A: base-case income at least equals full cost |   |   |   |   |   |   | FAIL |   |   | PASS |   |   | PASS |   |
| Test B: low-case loss no more than the limit |   |   |   |   |   |   |   | FAIL |   |   | PASS |   |   | PASS |
| Test C: cash (from the Cash sheet) |   |   |   |   |   |   | FAIL |   |   | PASS |   |   | PASS |   |
| Offer v1 pays screen failures at one per four randomized. Enrollment performance payment left out; see Summary. Nothing billed to insurers is counted, as cost or as income (RF-04 2.5). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Screen failures are rounded to whole people. Safety events and re-consents are expected values, so they can be fractions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cash**

| Cash by month, base case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Costs fall in the month the work is done. Receipts fall in the month the contract makes them due. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Total or rule | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 | 2027-07-01 | 2027-08-01 | 2027-09-01 | 2027-10-01 | 2027-11-01 | 2027-12-01 | 2028-01-01 | 2028-02-01 |
| Month number |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| Site initiation month number | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Last on-study month number | 24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Contract: start-up due date | 2027-03-31 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Holdback release date | 2029-04-29 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Activity (completed visits) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Participants randomized | 7 | 0 | 0 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0 | 0 | 0 |
| Screen failures | 5 | 0 | 0 | 0.5556 | 0.5556 | 0.5556 | 0.5556 | 0.5556 | 0.5556 | 0.5556 | 0.5556 | 0.5556 | 0 | 0 | 0 |
| Screen visits | 0 | 0 | 0 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0 | 0 | 0 |
| D1 visits | 0 | 0 | 0 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0 | 0 | 0 |
| W4 visits | 1 | 0 | 0 | 0 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0 | 0 |
| W8 visits | 2 | 0 | 0 | 0 | 0 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0 |
| W12 visits | 3 | 0 | 0 | 0 | 0 | 0 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 |
| W16 visits | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 |
| W20 visits | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 |
| W24 visits | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 |
| W28 visits | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 |
| W32 visits | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7008 | 0.7008 | 0.7008 | 0.7008 | 0.7008 |
| W36 visits | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7008 | 0.7008 | 0.7008 | 0.7008 |
| W40 visits | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7008 | 0.7008 | 0.7008 |
| W44 visits | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7008 | 0.7008 |
| W48 visits | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7008 |
| W52 visits | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| W56 visits | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Costs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start-up (two months before initiation) | 17027.4 | 8513.7 | 8513.7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Participant visits | 85629.3 | 0 | 0 | 1815.49 | 2336.65 | 2885.83 | 3435.01 | 3956.17 | 4477.33 | 5737.86 | 6259.02 | 6808.2 | 5513.87 | 5513.87 | 5485.85 |
| Pre-screening | 5324.8 | 0 | 0 | 591.644 | 591.644 | 591.644 | 591.644 | 591.644 | 591.644 | 591.644 | 591.644 | 591.644 | 0 | 0 | 0 |
| Site work, safety, monitoring (even over the study) | 40605.4 | 0 | 0 | 1845.7 | 1845.7 | 1845.7 | 1845.7 | 1845.7 | 1845.7 | 1845.7 | 1845.7 | 1845.7 | 1845.7 | 1845.7 | 1845.7 |
| Rides | 5064.78 | 0 | 0 | 100.887 | 133.122 | 165.358 | 197.593 | 229.829 | 262.064 | 326.535 | 358.77 | 391.006 | 329.672 | 329.672 | 329.672 |
| Close-out (two months) and storage | 6003.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total cost | 159656 | 8513.7 | 8513.7 | 4353.72 | 4907.12 | 5488.53 | 6069.95 | 6623.34 | 7176.74 | 8501.74 | 9055.14 | 9636.55 | 7689.25 | 7689.25 | 7661.23 |
| Offer v1, terms as drafted |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Visit payments earned | 59251 | 0 | 0 | 1051.57 | 1422.98 | 1832.23 | 2241.48 | 2612.89 | 2984.29 | 3836.43 | 4207.84 | 4617.09 | 3936.93 | 3936.93 | 3899.08 |
| Screen failures and invoiceables earned | 5818.69 | 0 | 0 | 89.7727 | 89.7727 | 89.7727 | 156.346 | 189.632 | 256.206 | 322.779 | 356.065 | 422.639 | 372.639 | 439.212 | 472.498 |
| Month number when due |   | 6 | 6 | 6 | 9 | 9 | 9 | 12 | 12 | 12 | 15 | 15 | 15 | 18 | 18 |
| Receipts: visits and invoiceables | 59144.6 | 0 | 0 | 0 | 0 | 0 | 1036.19 | 0 | 0 | 5282.91 | 0 | 0 | 9258.87 | 0 | 0 |
| Receipts: start-up, close-out, storage, holdback | 14425.1 | 0 | 0 | 7500 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Position at month end |   | -8513.7 | -17027.4 | -13881.1 | -18788.2 | -24276.8 | -29310.5 | -35933.9 | -43110.6 | -46329.4 | -55384.6 | -65021.1 | -63451.5 | -71140.8 | -78802 |
| Lowest month end / test C | -94453.6 | FAIL | 2029-02-01 | Ends at | -86085.8 | agrees to Cases |   |   |   |   |   |   |   |   |   |
| Counter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Visit payments earned | 84800.2 | 0 | 0 | 1383.01 | 1928.21 | 2502.14 | 3076.07 | 3621.27 | 4166.47 | 5475.51 | 6020.71 | 6594.64 | 5756.83 | 5756.83 | 5728.09 |
| Screen failures and invoiceables earned | 55599 | 0 | 0 | 3045.14 | 3077.38 | 3109.61 | 3141.85 | 3174.08 | 3206.32 | 3270.79 | 3303.02 | 3335.26 | 2178.59 | 2178.59 | 2178.59 |
| Month number when due |   | 3 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 15 | 15 |
| Receipts: visits and invoiceables | 131919 | 0 | 0 | 0 | 4289.85 | 4812.77 | 5361.54 | 5910.31 | 6433.23 | 6956.14 | 8198.75 | 8721.66 | 9270.43 | 7359.74 | 0 |
| Receipts: start-up, close-out, storage, holdback | 29484 | 0 | 0 | 15000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Position at month end |   | -8513.7 | -17027.4 | -6381.12 | -6998.39 | -7674.15 | -8382.56 | -9095.59 | -9839.1 | -11384.7 | -12241.1 | -13156 | -11574.8 | -11904.3 | -19565.5 |
| Lowest month end / test C | -19565.5 | PASS | 2028-02-01 | Ends at | 1747.73 | agrees to Cases |   |   |   |   |   |   |   |   |   |
| Floor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Visit payments earned | 83377.8 | 0 | 0 | 1362.31 | 1897.7 | 2461.82 | 3025.94 | 3561.33 | 4096.72 | 5386.13 | 5921.52 | 6485.64 | 5658.72 | 5658.72 | 5629.99 |
| Screen failures and invoiceables earned | 55529 | 0 | 0 | 3037.36 | 3069.6 | 3101.83 | 3134.07 | 3166.3 | 3198.54 | 3263.01 | 3295.25 | 3327.48 | 2178.59 | 2178.59 | 2178.59 |
| Month number when due |   | 3 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 15 | 15 |
| Receipts: visits and invoiceables | 130569 | 0 | 0 | 0 | 4263.44 | 4777.53 | 5317.47 | 5857.42 | 6371.5 | 6885.59 | 8110.53 | 8624.62 | 9164.56 | 7271.44 | 0 |
| Receipts: start-up, close-out, storage, holdback | 29341.8 | 0 | 0 | 15000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Position at month end |   | -8513.7 | -17027.4 | -6381.12 | -7024.79 | -7735.8 | -8488.27 | -9254.2 | -10059.4 | -11675.6 | -12620.2 | -13632.1 | -12156.8 | -12574.6 | -20235.9 |
| Lowest month end / test C | -20235.9 | PASS | 2028-02-01 | Ends at | 255.271 | agrees to Cases |   |   |   |   |   |   |   |   |   |
| Storage is shown in full at close-out, although the boxes are paid for month by month to 2044. Safety, monitoring and re-consent work is spread evenly. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (41 more rows and more columns in the original file)

**Sheet: Payment timing**

| Which two Section 3 changes? Every pair tested at counter prices, base case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Patrick can accept two changes in Exhibit B Section 3, not three. Four are possible: monthly periods, 30-day terms, no holdback, start-up on signature. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Terms | Period (months) | Days to pay | Holdback | Start-up on signature (1 = yes) | Lowest month end (\$) | In | Test C |   |   |   |   |   |   |   |   |
| As drafted, no changes | 3 | 75 | 0.1 | 0 | -44917.4 | 2028-02-01 | FAIL |   |   |   |   |   |   |   |   |
| Monthly + 30 days   &lt;&lt; our ask | 1 | 30 | 0.1 | 0 | -19565.5 | 2028-02-01 | PASS |   |   |   |   |   |   |   |   |
| Monthly + no holdback | 1 | 75 | 0 | 0 | -28408.7 | 2027-11-01 | FAIL |   |   |   |   |   |   |   |   |
| Monthly + start-up on signature | 1 | 75 | 0.1 | 1 | -30076.4 | 2027-11-01 | FAIL |   |   |   |   |   |   |   |   |
| 30 days + no holdback | 3 | 30 | 0 | 0 | -27351.6 | 2027-12-01 | FAIL |   |   |   |   |   |   |   |   |
| 30 days + start-up on signature | 3 | 30 | 0.1 | 1 | -29566.9 | 2027-12-01 | FAIL |   |   |   |   |   |   |   |   |
| No holdback + start-up on signature (what most sites ask) | 3 | 75 | 0 | 1 | -42702.1 | 2028-02-01 | FAIL |   |   |   |   |   |   |   |   |
| Only monthly periods with 30-day terms keep us inside the cash limit. The two concessions Patrick offered today do not: quarterly payments 75 days in arrears leave us carrying up to five and a half months of work. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month by month | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 | 2027-07-01 | 2027-08-01 | 2027-09-01 | 2027-10-01 | 2027-11-01 | 2027-12-01 | 2028-01-01 | 2028-02-01 | 2028-03-01 |
| due month: As drafted, no changes | 6 | 6 | 6 | 9 | 9 | 9 | 12 | 12 | 12 | 15 | 15 | 15 | 18 | 18 | 18 |
| Month end: As drafted, no changes | -8513.7 | -17027.4 | -6381.12 | -11288.2 | -16776.8 | -18556.9 | -25180.2 | -32356.9 | -24774.1 | -33829.2 | -43465.8 | -29566.9 | -37256.1 | -44917.4 | -27450.3 |
| due month: Monthly + 30 days | 3 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 15 | 15 | 16 |
| Month end: Monthly + 30 days | -8513.7 | -17027.4 | -6381.12 | -6998.39 | -7674.15 | -8382.56 | -9095.59 | -9839.1 | -11384.7 | -12241.1 | -13156 | -11574.8 | -11904.3 | -19565.5 | -12756.7 |
| due month: Monthly + no holdback | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
| Month end: Monthly + no holdback | -8513.7 | -17027.4 | -6381.12 | -11288.2 | -16776.8 | -18418.6 | -20036.3 | -21601.3 | -23885.1 | -26144.9 | -28408.7 | -27351.6 | -25717.1 | -23448.5 | -23397.8 |
| due month: Monthly + start-up on signature | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
| Month end: Monthly + start-up on signature | 6486.3 | -2027.4 | -6381.12 | -11288.2 | -16776.8 | -18556.9 | -20367.4 | -22182.6 | -24774.1 | -27396 | -30076.4 | -29566.9 | -28534.5 | -26925.3 | -27450.3 |
| due month: 30 days + no holdback | 4 | 4 | 4 | 7 | 7 | 7 | 10 | 10 | 10 | 13 | 13 | 13 | 16 | 16 | 16 |
| Month end: 30 days + no holdback | -8513.7 | -17027.4 | -6381.12 | -6860.09 | -12348.6 | -18418.6 | -8206.65 | -15383.4 | -23885.1 | -10025.8 | -19662.4 | -27351.6 | -7851.82 | -15513 | -23397.8 |
| due month: 30 days + start-up on signature | 4 | 4 | 4 | 7 | 7 | 7 | 10 | 10 | 10 | 13 | 13 | 13 | 16 | 16 | 16 |
| Month end: 30 days + start-up on signature | 6486.3 | -2027.4 | -6381.12 | -6998.39 | -12486.9 | -18556.9 | -9095.59 | -16272.3 | -24774.1 | -12241.1 | -21877.6 | -29566.9 | -11904.3 | -19565.5 | -27450.3 |
| due month: No holdback + start-up on signature (what most sites ask) | 6 | 6 | 6 | 9 | 9 | 9 | 12 | 12 | 12 | 15 | 15 | 15 | 18 | 18 | 18 |
| Month end: No holdback + start-up on signature (what most sites ask) | 6486.3 | -2027.4 | -6381.12 | -11288.2 | -16776.8 | -18418.6 | -25041.9 | -32218.6 | -23885.1 | -32940.3 | -42576.8 | -27351.6 | -35040.9 | -42702.1 | -23397.8 |

… (more columns in the original file)

**Sheet: History**

| What we have actually enrolled |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From Study\_History\_2019-2026.xlsx. Base case uses the three completed treatment-naive nAMD studies. |   |   |   |   |   |   |   |
| Study | Forecast | Screened | Randomized | Screen failures | Visits scheduled | Visits completed | Note |
| BR-1904 (nAMD, naive) | 10 | 10 | 6 | 4 | 78 | 70 | Paused Mar to Jun 2020 |
| BR-2106 (nAMD, naive) | 12 | 11 | 7 | 4 | 105 | 95 |   |
| BR-2203 (nAMD, naive) | 14 | 14 | 8 | 6 | 120 | 108 | Same visit pattern as TIDEMARK |
| Total | 36 | 35 | 21 | 14 | 303 | 273 |   |
| Average randomized per study | 7 | Base case. Range 6 to 8. |   |   |   |   |   |
| Randomized as a share of forecast | 0.5833 | We have reached 60%, 58% and 57% of forecast. |   |   |   |   |   |
| That share of the 12 we told Thornbury | 7 | Second route to the same answer: 7. |   |   |   |   |   |
| Screen failures per participant randomized | 0.6667 | Offer pays one per four (0.25). Feasibility said about 20% of those screened. |   |   |   |   |   |
| Screen failures as share of screened | 0.4 |   |   |   |   |   |   |
| Visits completed after randomization | 0.901 |   |   |   |   |   |   |
| Left out: BR-2208 (extension study, patients rolled over, no screening) and the GA, DME and RVO studies (different patients). |   |   |   |   |   |   |   |

**Sheet: Effort**

| BR-2203 effort log, summarized |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Closest completed study: same visit pattern. Minutes are live sums of the Log sheet. |   |   |   |   |   |   |   |   |   |
| Months on study in BR-2203 (Apr 2022 to Jan 2024) |   |   |   | 22 | Months open to enrollment (Apr to Dec 2022) |   |   |   | 9 |
| Task | Role | Visit group | Entries | Minutes | Unit | Units | Minutes per unit | Cost (\$) | \$ per unit |
| Visit coordination, vitals, con meds, AEs | Study coordinator (masked) | Screening | 14 | 1053 | visit | 14 | 75.2143 | 1123.2 | 80.2286 |
| Visit coordination, vitals, con meds, AEs | Study coordinator (masked) | Day 1 | 8 | 515 | visit | 8 | 64.375 | 549.333 | 68.6667 |
| Visit coordination, vitals, con meds, AEs | Study coordinator (masked) | W4 to W56 | 100 | 4676 | visit | 100 | 46.76 | 4987.73 | 49.8773 |
| EDC data entry | Study coordinator (masked) | Screening | 14 | 827 | visit | 14 | 59.0714 | 882.133 | 63.0095 |
| EDC data entry | Study coordinator (masked) | Day 1 | 8 | 444 | visit | 8 | 55.5 | 473.6 | 59.2 |
| EDC data entry | Study coordinator (masked) | W4 to W56 | 100 | 3672 | visit | 100 | 36.72 | 3916.8 | 39.168 |
| Query resolution | Study coordinator (masked) | all | 72 | 2529 | visit (all 122) | 122 | 20.7295 | 2697.6 | 22.1115 |
| Informed consent discussion | Study coordinator (masked) | all | 14 | 597 | visit | 14 | 42.6429 | 636.8 | 45.4857 |
| Informed consent discussion | Investigator (masked) | all | 14 | 178 | visit | 14 | 12.7143 | 1364.67 | 97.4762 |
| Medical history and eligibility checklist | Study coordinator (masked) | all | 14 | 526 | visit | 14 | 37.5714 | 561.067 | 40.0762 |
| Eligibility review and sign-off | Investigator (masked) | Screening | 14 | 123 | visit | 14 | 8.7857 | 943 | 67.3571 |
| Eligibility review and sign-off | Investigator (masked) | Day 1 | 8 | 49 | visit | 8 | 6.125 | 375.667 | 46.9583 |
| Questionnaire (NEI VFQ-25) | Study coordinator (masked) | all | 22 | 373 | visit | 22 | 16.9545 | 397.867 | 18.0848 |
| Refraction and ETDRS visual acuity | Visual acuity examiner | all | 122 | 4299 | visit | 122 | 35.2377 | 4012.4 | 32.8885 |
| Low-luminance visual acuity | Visual acuity examiner | all | 22 | 249 | visit | 22 | 11.3182 | 232.4 | 10.5636 |
| Eye exam (slit lamp, IOP, dilated fundus) | Investigator (masked) | all | 122 | 1576 | visit | 122 | 12.918 | 12082.7 | 99.0383 |
| OCT acquisition | Ophthalmic photographer | all | 122 | 1579 | visit | 122 | 12.9426 | 1526.37 | 12.5112 |
| Image upload to reading center | Ophthalmic photographer | all | 122 | 1239 | visit | 122 | 10.1557 | 1197.7 | 9.8172 |
| Fundus photography | Ophthalmic photographer | all | 28 | 345 | visit | 28 | 12.3214 | 333.5 | 11.9107 |
| Fluorescein angiography | Ophthalmic photographer | all | 28 | 962 | visit | 28 | 34.3571 | 929.933 | 33.2119 |
| 12-lead ECG | Study coordinator (masked) | all | 20 | 274 | visit | 20 | 13.7 | 292.267 | 14.6133 |
| Blood draw, processing, shipping | Study coordinator (masked) | all | 60 | 1730 | visit | 60 | 28.8333 | 1845.33 | 30.7556 |
| Injection or sham procedure | Injecting physician (unmasked) | all | 102 | 1137 | visit | 102 | 11.1471 | 8717 | 85.4608 |
| Study drug prep and accountability | Study coordinator (unmasked) | all | 102 | 2316 | visit | 102 | 22.7059 | 2316 | 22.7059 |
| Post-injection check and unmasked note | Study coordinator (unmasked) | all | 102 | 1612 | visit | 102 | 15.8039 | 1612 | 15.8039 |
| Start-up: regulatory packet and IRB submission | Regulatory manager | all | 22 | 1860 | study | 1 | 1860 | 2728 | 2728 |
| Start-up: budget and contract | Regulatory manager | all | 3 | 300 | study | 1 | 300 | 440 | 440 |
| Start-up: budget and contract | Research finance | all | 13 | 1140 | study | 1 | 1140 | 1178 | 1178 |
| Start-up: protocol and EDC training | Study coordinator (masked) | all | 6 | 660 | study | 1 | 660 | 704 | 704 |
| Start-up: protocol and EDC training | Study coordinator (unmasked) | all | 6 | 420 | study | 1 | 420 | 420 | 420 |
| Start-up: protocol and EDC training | Visual acuity examiner | all | 3 | 300 | study | 1 | 300 | 280 | 280 |
| Start-up: protocol and EDC training | Ophthalmic photographer | all | 2 | 300 | study | 1 | 300 | 290 | 290 |
| Start-up: protocol and EDC training | Investigator (masked) | all | 2 | 210 | study | 1 | 210 | 1610 | 1610 |
| Start-up: protocol and EDC training | Injecting physician (unmasked) | all | 1 | 120 | study | 1 | 120 | 920 | 920 |
| Start-up: source worksheets and visit templates | Study coordinator (masked) | all | 10 | 1200 | study | 1 | 1200 | 1280 | 1280 |
| Start-up: sponsor certification (VA / imaging) | Visual acuity examiner | all | 4 | 480 | study | 1 | 480 | 448 | 448 |
| Start-up: sponsor certification (VA / imaging) | Ophthalmic photographer | all | 4 | 420 | study | 1 | 420 | 406 | 406 |
| Start-up: study drug storage set-up | Study coordinator (unmasked) | all | 3 | 300 | study | 1 | 300 | 300 | 300 |
| Start-up: site initiation visit | Study coordinator (masked) | all | 1 | 330 | study | 1 | 330 | 352 | 352 |
| Start-up: site initiation visit | Study coordinator (unmasked) | all | 1 | 240 | study | 1 | 240 | 240 | 240 |
| Start-up: site initiation visit | Regulatory manager | all | 1 | 240 | study | 1 | 240 | 352 | 352 |
| Start-up: site initiation visit | Investigator (masked) | all | 1 | 150 | study | 1 | 150 | 1150 | 1150 |
| Close-out: final queries and reconciliation | Study coordinator (masked) | all | 9 | 900 | study | 1 | 900 | 960 | 960 |
| Close-out: final queries and reconciliation | Investigator (masked) | all | 1 | 90 | study | 1 | 90 | 690 | 690 |
| Close-out: study drug return | Study coordinator (unmasked) | all | 3 | 300 | study | 1 | 300 | 300 | 300 |
| Close-out: IRB closure and binder archive | Regulatory manager | all | 5 | 480 | study | 1 | 480 | 704 | 704 |
| Close-out: final invoice reconciliation | Research finance | all | 3 | 360 | study | 1 | 360 | 372 | 372 |
| Pre-screening chart review | Study coordinator (masked) | all | 36 | 3840 | month open to enrollment | 9 | 426.667 | 4096 | 455.111 |
| Regulatory binder and IRB maintenance | Regulatory manager | all | 44 | 4390 | month on study | 22 | 199.546 | 6438.67 | 292.667 |
| Study drug inventory and temperature log | Study coordinator (unmasked) | all | 88 | 3180 | month on study | 22 | 144.546 | 3180 | 144.546 |
| Sponsor and CRO calls, newsletters | Study coordinator (masked) | all | 88 | 3065 | month on study | 22 | 139.318 | 3269.33 | 148.606 |
| Study invoicing and payment tracking | Research finance | all | 22 | 2660 | month on study | 22 | 120.909 | 2748.67 | 124.939 |
| IND safety letter review | Study coordinator (masked) | all | 22 | 680 | letter | 22 | 30.9091 | 725.333 | 32.9697 |
| IND safety letter review | Investigator (masked) | all | 22 | 575 | letter | 22 | 26.1364 | 4408.33 | 200.379 |
| Monitoring visit support (masked CRA) | Study coordinator (masked) | all | 14 | 4590 | monitoring visit | 14 | 327.857 | 4896 | 349.714 |
| Monitoring visit support (masked CRA) | Investigator (masked) | all | 14 | 285 | monitoring visit | 14 | 20.3571 | 2185 | 156.071 |

… (10 more rows in the original file)

… (3 more sheets in the original file: Rate card, Assumptions, Log)

## TIDEMARK\_Counter\_Letter\_Thornbury.docx

[Open the file](output/TIDEMARK_Counter_Letter_Thornbury.docx) · Word document, 48 KB

**Bushnell Retina Associates, P.C.**

75 Allyn Place, Hartford, CT 06105

December 18, 2026

Patrick Riley  
Senior Manager, Site Contracts  
Thornbury Clinical Research, LLC, Durham, NC  
By email: p.riley@thornburyclinical.com

**CLW-218-301 (TIDEMARK), site 1047: our counter to budget offer v1**

Dear Patrick,

We want to do this study, and we can sign on the terms attached. The schedule is a full replacement for Exhibit B, so you can drop it straight in. It stays inside the limits in your 8 December email to Joshua Bowman. If it works for you as it stands, please send the signature copy and we will sign ahead of 29 January.

|                                             | **Offer v1**                                        | **Our counter**                                            |
|---------------------------------------------|-----------------------------------------------------|------------------------------------------------------------|
| Completed participant, screening to Week 56 | \$9,308                                             | **\$13,346**, overhead and stipend included                |
| Start-up, one payment                       | \$7,500                                             | **\$15,000**                                               |
| Screen failure                              | \$450, one per four randomized                      | **\$906**, no ratio                                        |
| Injection or sham                           | Injection billed to insurance, sham \$95 on invoice | **Inside the visit payment**, one rate for both            |
| Site, safety and monitoring work            | Unscheduled visits only, \$250                      | **Table B-2**: trigger, unit price and work for each       |
| Close-out and records                       | \$1,000 for both                                    | **\$3,934** close-out, **\$2,070** for 15 years of storage |
| Payment (Section 3)                         | Quarterly, 75 days                                  | **Monthly, 30 days**. Nothing else changes                 |
| Performance and referral payments           | \$2,000 and \$300                                   | **Declined**                                               |
| Enrollment                                  | 12, as a commitment                                 | **7, as an estimate**                                      |

##### Injections, exams and scans have to be sponsor-paid

The offer marks injections and follow-up exams, OCTs and angiograms as standard of care. We cannot bill them, for two reasons.

**Masking.** If we billed only the real injections, the participant's Medicare statement and co-pays would show which visits were real. A claim at Week 16, 32 or 48 would point to aflibercept. The protocol (section 5) treats that as a suspected unmasking. Invoicing shams by participant number and date, as clause 5.2 asks, would put the same information in the payment records. So we have priced one rate per procedure, whether active, sham or rescue, and it sits inside the visit payment.

**The consent form.** It says that after assignment, neither the participant nor their insurer will be charged for exams, OCT scans, photographs or dye tests. We agree with that, so we have priced them. Only the screening exam, OCT and angiogram stay with the participant's insurer.

We have also matched two promises in the consent form that the offer missed: the stipend is \$75 a visit, not \$50, and rides are passed through at cost, up to \$60.

##### We are correcting our enrollment estimate

Our feasibility answers said 12 participants and about 20% screen failures. Our own record does not support either. Our three completed studies in treatment-naive nAMD randomized 21 participants against 36 forecast, and 14 of the 35 people screened failed (40%). Please plan on seven. That is also why we need every screen failure paid: we expect about two for every three randomized, and each takes the same work as any other screening visit.

At that pace we would have four or five participants at six months. Clause 2.3 would then take back half the start-up payment for work already done, so we have removed the repayment. The Sponsor can still close enrollment here if we fall well short.

##### Payment timing: our two changes

**Clause 3.2:** monthly payment periods, not quarterly. **Clause 3.3:** payment 30 days after the period ends, not 75. We are not asking you to drop the holdback or bring start-up forward. Those clauses stay word for word.

##### How we priced the work

Staff times come from the effort log of our last study on this visit pattern, at 2027 rates, with overhead at 30%. We can send the minutes behind any line. No item in Table B-2 repeats work in a visit payment or in start-up. One line in Table B-1 needs explaining. Start-up costs us \$17,027, which is \$2,027 more than your limit. We carry that balance at \$26 a visit before overhead, set so that we recover it even if enrollment is light. It is charged nowhere else.

##### Payments we are declining

Please take out the enrollment performance payment (6.1) and the community referral payment (6.2). Neither pays for study work. Both sit badly with section 4.1 of the agreement, and paying clinicians for referrals raises anti-kickback questions we would rather not have.

##### Contract wording

We have no changes to the body of the agreement. In Exhibit B, anything not listed here is as you drafted it.

| **Clause** | **Change**                                                                                                                                   |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| 1.1, 1.2   | Refers to Tables B-1 and B-2. Names the items that carry no overhead. An amendment that changes our work needs a budget amendment first.     |
| 2.2, 2.3   | Estimate of seven in place of a commitment to 12. Sponsor may close enrollment if fewer than two are randomized in six months. No repayment. |
| 3.2, 3.3   | Calendar month. 30 days.                                                                                                                     |
| 4.2, 4.3   | Every screen failure paid at the screening visit rate. Stipend stated as \$75.                                                               |
| 5.1, 5.2   | Items are in Table B-2. One procedure rate, and no payment record shows which procedure was given.                                           |
| 6.1, 6.2   | Removed.                                                                                                                                     |
| 7.1        | Standard of care limited to the screening exam, OCT and angiogram. All else is sponsor-paid and billed to no one.                            |
| 8.1, 8.2   | Close-out priced. Record storage paid separately, with a plan for the records after 15 years.                                                |

##### Consent form, "What will it cost me?"

The last paragraph of this section says injections may be billed to the participant or their insurance. Please delete it and make these two changes before the form goes to the IRB on 4 January. The rest of the section stays as drafted.

> **Replace the last paragraph with:** "The sponsor pays for every procedure given in your study eye during the study, whether it is an injection or a sham. Neither you nor your insurance will be charged for it."
>
> **Add to the end of the second paragraph** (screening exam, OCT and dye test)**:** "You would be responsible for any co-pay or deductible for these tests. Photographs of the back of your eye at the screening visit are done for the study and are free."

Thank you for being clear about where you had room. It made this much easier to put together. If anything in the schedule gives you a problem, please call Joshua or me before it goes to review.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Diane Pierce  
Practice Administrator, Bushnell Retina Associates, P.C.

Attached: Exhibit B, site 1047 (replacement)  
cc: Elizabeth Hoffman, MD; Joshua Bowman

#### Exhibit B. Budget and payment terms

*Protocol CLW-218-301 (TIDEMARK). Site 1047, Bushnell Retina Associates, P.C. Replaces Exhibit B in CTA draft 1.*

##### 1. Basis

1.1 The participant budget (Table B-1) and the site payments and invoiceable items (Table B-2) form part of this Exhibit. They replace TIDEMARK_Budget_Offer_v1.

1.2 All amounts are in US dollars and include overhead, except participant stipends, participant rides and record storage, which carry none. No other cost is payable unless it is listed in this Exhibit or approved in writing beforehand. If a protocol amendment adds to or changes Institution's work, the parties will agree a budget amendment before that work starts.

##### 2. Enrollment

2.1 Enrollment at the site is planned to run from site initiation to 30 November 2027.

2.2 The site expects to randomize seven participants. This is an estimate and not a commitment.

2.3 If fewer than two participants have been randomized by the end of the sixth month after site initiation, Sponsor may close enrollment at the site on 30 days' written notice. Participants already randomized continue in the Study and are paid for under this Exhibit. No payment made or earned is repayable because of the number of participants randomized.

##### 3. Payment timing

3.1 Start-up. The start-up payment is due 30 days after the site initiation visit.

3.2 Payment period. Completed participant visits and invoiceable items are totaled for each calendar month.

3.3 Payment due date. Payment for each payment period is due 30 days after the period ends.

3.4 Holdback. CRO shall withhold 10% of each payment for participant visits. Amounts withheld are paid within 30 days after database lock.

##### 4. Visits and screen failures

4.1 Visits are paid as completed at the rate for that visit. An early termination visit is paid at the Week 56 rate.

4.2 A participant who is randomized is paid for the screening visit at the visit rate. Each participant who signs the consent form, attends the screening visit and is not randomized is a screen failure and is paid at the same rate. A permitted rescreening is paid as a further screening visit. There is no limit on the number of screen failures paid.

4.3 Participant payments ("stipends") of \$75 a visit are included in the visit rates and the unscheduled visit rate. Institution pays participants.

##### 5. Invoiceable items

5.1 The invoiceable items are listed in Table B-2.

5.2 The intravitreal procedure is paid within the visit payment at one rate, whether it is active, sham or rescue. No invoice, report or payment record under this Exhibit will show which procedure was given.

5.3 Invoices must name the item, the date, the unit price and the number of units.

##### 6. Not used

##### 7. Items billed to the participant or insurer

7.1 The only standard of care items are those marked "SOC" in Table B-1: the ophthalmic examination, SD-OCT and fluorescein angiography at the screening visit. They carry no Study payment, and Institution may bill them to the participant or the participant's insurer in the usual way. Sponsor pays for every other item in the Protocol's schedule of assessments, and Institution will not bill those items to anyone else.

##### 8. Close-out

8.1 A single close-out payment of \$3,934 is due once the close-out visit is complete, all queries are resolved and Study drug has been reconciled. It covers all work after the last participant visit except record storage.

8.2 Storage of Study records for the 15 years required by Section 5.2 of the Agreement is paid as one sum of \$2,070, due with the close-out payment. After 15 years Sponsor will either consent to destruction or take over storage at its own cost.

#### Table B-1. Participant budget (US dollars)

| **Item**                                                                | **Screen** | **D1**  | **W4**  | **W8**  | **W12** | **W16** | **W20** | **W24**   | **W28** | **W32** | **W36** | **W40** | **W44** | **W48** | **W52**   | **W56** | **Total**  |
|-------------------------------------------------------------------------|------------|---------|---------|---------|---------|---------|---------|-----------|---------|---------|---------|---------|---------|---------|-----------|---------|------------|
| Informed consent process                                                | 143        |         |         |         |         |         |         |           |         |         |         |         |         |         |           |         | 143        |
| Coordinator visit time (history, vitals, con meds, AEs, questionnaires) | 120        | 87      | 50      | 50      | 50      | 50      | 50      | 68        | 50      | 50      | 50      | 50      | 50      | 50      | 68        | 50      | 943        |
| Investigator eligibility review                                         | 67         | 47      |         |         |         |         |         |           |         |         |         |         |         |         |           |         | 114        |
| Ophthalmic examination (slit lamp, IOP, dilated fundus)                 | SOC        | 99      | 99      | 99      | 99      | 99      | 99      | 99        | 99      | 99      | 99      | 99      | 99      | 99      | 99        | 99      | 1,485      |
| Refraction and ETDRS BCVA                                               | 33         | 33      | 33      | 33      | 33      | 33      | 33      | 33        | 33      | 33      | 33      | 33      | 33      | 33      | 33        | 33      | 528        |
| Low-luminance visual acuity                                             |            | 11      |         |         |         |         |         | 11        |         |         |         |         |         |         | 11        |         | 33         |
| SD-OCT                                                                  | SOC        | 61      | 61      | 61      | 61      | 61      | 61      | 61        | 61      | 61      | 61      | 61      | 61      | 61      | 61        | 61      | 915        |
| Color fundus photography                                                | 52         |         |         |         |         |         |         | 52        |         |         |         |         |         |         | 52        |         | 156        |
| Fluorescein angiography                                                 | SOC        |         |         |         |         |         |         | 128       |         |         |         |         |         |         | 128       |         | 256        |
| Image upload to reading center                                          | 10         | 10      | 10      | 10      | 10      | 10      | 10      | 10        | 10      | 10      | 10      | 10      | 10      | 10      | 10        | 10      | 160        |
| 12-lead ECG                                                             | 37         |         |         |         |         |         |         |           |         |         |         |         |         |         | 37        |         | 74         |
| Blood draw, processing, shipping                                        | 31         | 31      |         | 31      | 31      |         |         | 31        |         |         | 31      |         |         |         | 31        |         | 217        |
| Intravitreal procedure (active, sham or rescue, same rate)              |            | 127     | 127     | 127     | 127     | 127     | 127     | 127       | 127     | 127     | 127     | 127     | 127     | 127     | 127       |         | 1,778      |
| Unmasked coordinator (drug preparation, accountability, check)          |            | 39      | 39      | 39      | 39      | 39      | 39      | 39        | 39      | 39      | 39      | 39      | 39      | 39      | 39        |         | 546        |
| EDC data entry and query resolution                                     | 85         | 81      | 61      | 61      | 61      | 61      | 61      | 61        | 61      | 61      | 61      | 61      | 61      | 61      | 61        | 61      | 1,020      |
| Research lane and room                                                  | 35         | 35      | 35      | 35      | 35      | 35      | 35      | 35        | 35      | 35      | 35      | 35      | 35      | 35      | 35        | 35      | 560        |
| Start-up work above the start-up payment                                | 26         | 26      | 26      | 26      | 26      | 26      | 26      | 26        | 26      | 26      | 26      | 26      | 26      | 26      | 26        | 26      | 416        |
| **Subtotal**                                                            | **639**    | **687** | **541** | **572** | **572** | **541** | **541** | **781**   | **541** | **541** | **572** | **541** | **541** | **541** | **818**   | **375** | **9,344**  |
| Overhead at 30%                                                         | 192        | 206     | 162     | 172     | 172     | 162     | 162     | 234       | 162     | 162     | 172     | 162     | 162     | 162     | 245       | 113     | 2,802      |
| Participant stipend                                                     | 75         | 75      | 75      | 75      | 75      | 75      | 75      | 75        | 75      | 75      | 75      | 75      | 75      | 75      | 75        | 75      | 1,200      |
| **Visit payment**                                                       | **906**    | **968** | **778** | **819** | **819** | **778** | **778** | **1,090** | **778** | **778** | **819** | **778** | **778** | **778** | **1,138** | **563** | **13,346** |

Total for a participant who completes all 16 visits: **\$13,346**. SOC = standard of care, no Study payment (Section 7). Study drug, sham applicators, laboratory kits and couriers are supplied by Sponsor. Blood draw covers the safety panel and the PK / ADA sample in one draw. Early termination visit: Week 56 rate.

#### Table B-2. Site payments and invoiceable items (US dollars)

| **Item**                                 | **Price**           | **Unit**    | **Payable when**                                      | **Planned** | **What the work is**                                                                                           |
|------------------------------------------|---------------------|-------------|-------------------------------------------------------|-------------|----------------------------------------------------------------------------------------------------------------|
| Start-up                                 | \$15,000            | one payment | 30 days after site initiation (3.1)                   | 1           | Regulatory packet, contract, training, certification, source worksheets, drug storage set-up, initiation visit |
| Screen failure                           | \$906               | each        | Screening visit attended, not randomized (4.2)        | 5           | Full screening visit, \$75 stipend included                                                                    |
| Pre-screening chart review               | \$592               | month       | Each month enrollment is open at the site             | 9           | Weekly review of new-patient charts against the eligibility criteria, before consent                           |
| Regulatory and IRB maintenance           | \$381               | month       | Each month, site initiation to last participant visit | 22          | Regulatory binder, delegation and training logs, central IRB submissions                                       |
| Study drug inventory and temperature log | \$188               | month       | Each month, site initiation to last participant visit | 22          | Weekly temperature download and monthly reconciliation (protocol section 9). Not visit dispensing              |
| Sponsor and CRO calls                    | \$194               | month       | Each month, site initiation to last participant visit | 22          | Scheduled calls, portal messages and newsletters                                                               |
| Invoicing and payment tracking           | \$163               | invoice     | Monthly invoice submitted                             | 22          | Itemized invoice, receipts and reconciliation                                                                  |
| IND safety letter                        | \$304               | letter      | Investigator acknowledges the letter in the portal    | 22          | Investigator review within five working days (protocol section 7) and filing                                   |
| Monitoring visit, masked                 | \$658               | visit       | On-site visit completed                               | 12          | Coordinator and investigator time with the monitor                                                             |
| Monitoring visit, unmasked               | \$206               | visit       | On-site visit completed                               | 8           | Unmasked coordinator time, drug accountability review                                                          |
| Serious adverse event                    | \$724               | event       | Initial report submitted                              | as needed   | 24-hour report and follow-up to resolution                                                                     |
| Unscheduled visit                        | \$547               | visit       | Safety visit completed, Medical Monitor notified      | as needed   | BCVA, examination, OCT and upload (protocol section 7.1), \$75 stipend included                                |
| Re-consent                               | \$42                | participant | Revised consent form signed                           | as needed   | Coordinator discussion with the participant                                                                    |
| Participant ride                         | at cost, up to \$60 | round trip  | Receipt from participant                              | each visit  | Ride promised in the consent form. No overhead                                                                 |
| Close-out                                | \$3,934             | one payment | Close-out complete (8.1)                              | 1           | Final queries, drug return, IRB closure, final invoice                                                         |
| Record storage, 15 years                 | \$2,070             | one payment | With the close-out payment (8.2)                      | 1           | 10 boxes at \$1.15 a month for 180 months, vendor charge at cost. No overhead                                  |

Planned numbers are estimates for budgeting. Payment follows the actual number.

## TIDEMARK\_Memo\_to\_Diane.docx

[Open the file](output/TIDEMARK_Memo_to_Diane.docx) · Word document, 38 KB

**TIDEMARK: yes, on our terms. As offered, no.**

To: Diane Pierce \| From: Research office \| December 2026

**Please sign the counter letter. It must reach Patrick Riley by end of day Friday, December 18.** On those terms the study passes all three RF-04 tests, so you can approve it yourself.

| **RF-04 test**                                    | **Offer**     | **Counter** | **Floor**  |
|---------------------------------------------------|---------------|-------------|------------|
| A. Base case, 7 participants (at least \$0)       | -\$86,086     | \$1,748     | \$255      |
| B. Low case, 4 participants (loss up to \$10,000) | -\$73,299     | \$164       | -\$691     |
| C. Worst month end (no lower than -\$22,500)      | -\$94,454     | -\$19,566   | -\$20,236  |
| **Result**                                        | **Fails all** | **Passes**  | **Passes** |

##### Why

- **We cannot bill the injections.** Billing only the real ones would show patients which drug they are on. The consent form also promises no charge for follow-up exams and scans. Douglas is right that Medicare covers injections, but the sponsor has to pay.

- **The counter covers our costs.** \$13,346 per participant (Patrick's limit is \$13,350, the offer \$9,308), \$15,000 for start-up, and a price for each piece of work the offer leaves out. Start-up costs us \$17,027, so the visit price carries the other \$2,027. The letter says so.

- **Cash decides the payment terms.** Patrick can change two. We ask for monthly payment in 30 days. No other pair passes test C, including the one he suggests.

- **We will enroll about 7, not the 12 we told Thornbury.** Our last three wet AMD studies averaged 7. The letter corrects this.

- **We decline the recruitment bonus.** It pays for no work. At our pace it is about \$6,000, not \$24,000.

##### The least we should accept

- \$13,122 per participant, with everything else as asked. That gives up about \$1,500 over the study. We could give it on another line instead, but not twice.

- Screen failures at the screening rate, at least one for each participant randomized.

- Monthly payment in 30 days, sponsor pays for every injection, the consent form fixed, and no clawback of start-up money.

Below that it fails a test and goes to the partners on March 11. The slot is lost on January 29, so **the answer then is no**.

##### What could go wrong

This study breaks even; it does not make money. We are \$19,566 out of pocket in February 2028, and nine or more participants would take us past the limit. Nadia Bailey already leads three studies, and one starts in February. Dr. Hoffman should confirm Nadia's time before you sign the contract.
