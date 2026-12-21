# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## check\_validation.xlsx

[Open the file](output/check_validation.xlsx) · Excel workbook, 51 KB

**Sheet: Summary**

| MAINSTAY-HD (PBKC-2025-02): validation of the programmed checks |   |   |   |   |
|---|---|---|---|---|
| Conclusion | Version 1.0 works as the protocol requires and can go live. Version 0.9 should not. |   |   |   |
| File validated | edit\_checks\_v1.0.sql, run by run\_checks.py unchanged |   |   |   |
| SHA-256 of that file | 6be5c74b01b48d1dbaa3fc62e060af0d3a18bb60973900519a4c16db8ec6562a |   |   |   |
| Data | mainstay\_test\_2026-02-06.db: 44 real participants and 12 made-up casebooks, as of 6 February 2026 |   |   |   |
| Blinding | This workbook can be read by blinded staff. Findings about masked iron results or doses not given are counted only, with no participant or clinic. |   |   |   |
| Conclusion on each check | Checks |   |   |   |
| Passes, unchanged | 31 |   |   |   |
| Passes, small change | 3 |   |   |   |
| Passes, query text changed | 1 |   |   |   |
| Passes, sent to a different role | 1 |   |   |   |
| Corrected | 19 |   |   |   |
| Corrected and sent to a different role | 3 |   |   |   |
| Retired | 5 |   |   |   |
| New | 6 |   |   |   |
| Total | 69 |   |   |   |
| Active checks by role | 0.9 | 1.0 | Limit | Who |
| CRC | 49 | 45 | 46 | Clinic research coordinator |
| UBN | 7 | 9 | None set | Dosing nurse (unblinded for own clinic) |
| MM | 3 | 2 | None set | Medical monitor (blinded) |
| DM | 3 | 3 | 5 | In-house data desk (blinded) |
| UDM | 1 | 5 | None set | Research pharmacist, unblinded data desk |
| Total | 63 | 64 |   |   |
| Queries on the 44 real participants | 0.9 | 1.0 |   |   |
| Raised | 248 | 78 |   |   |
| Right | 42 | 78 |   |   |
| Not a real problem, or a retired repeat | 206 | 0 |   |   |
| Real problems missed | 36 | None known |   |   |
| "Right" means the record breaks the rule as the protocol states it. The clinic still has to say whether the data or the entry is at fault. |   |   |   |   |
| How it was tested |   |   |   |   |
| 1. Scripted tests | 261 made-up casebooks, each with one thing wrong or a value exactly at a limit. Every check has tests. All 261 gave exactly the expected findings. See Tests. |   |   |   |
| 2. Second version | Every active check was written a second time in Python from the protocol and the spec, and the two sets of results compared. They agree on all 225 findings in the test copy. |   |   |   |
| 3. Scrambled copies | Both versions were run on 60 copies of the database with random errors put in: 47,230 findings, no disagreement. |   |   |   |
| 4. Bonnie's log | Her 38 Pass results were looked at again, record by record. 36 hold. SC-03 and HD-09 do not (see Checks). Her open item, RN-03, is explained and fixed. The 24 checks she had not run are now tested. |   |   |   |
| 5. Blinding | The query text and fields of every active check sent to CRC, MM or DM were read for masked data. None carries it after randomization. |   |   |   |
| Sign-off | Name |   | Date | Signature |
| Validation prepared by |   |   |   |   |
| Reviewed by |   |   |   |   |

**Sheet: Checks**

| Every check, with the conclusion and the test that shows it works |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per check: 63 from version 0.9 and 6 new. "Real findings" are counts on the 44 participants already enrolled, in the 6 February copy, without the 12 made-up casebooks. Test numbers refer to the Tests sheet. Each test also shows that every check not named in it stayed quiet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check | Form | Finding when (version 1.0) | Protocol | Conclusion | Status in 1.0 | Went to (0.9) | Goes to (1.0) | What was wrong or changed | Reason or note | Bonnie's test of 0.9 | Test that shows it works in 1.0 | Test numbers | Tests passed | Real findings, 0.9 | Real findings, 1.0 |
| SC-01 | Demographics | Under 18 in completed years at consent, or date of birth blank | 4.1 | Corrected | Active | CRC | CRC | 0.9 subtracted the years only, so someone who turned 18 later in the consent year was passed. Now counts completed years. A blank date of birth is also a finding. | Protocol 4.1: 18 or older on the day of consent. | Pass | Found: Consent 2025-12-09, born 2007-12-10: 18 the next day; Date of birth blank. Not found: Consent on the 18th birthday. | T007 to T009 | 3 of 3 | 0 | 0 |
| SC-02 | Consent | Consent date or time is blank | 4.3 | Passes, unchanged | Active | CRC | CRC | No change. |   | Not run | Found: Consent time blank; Consent date blank. | T010, T011 | 2 of 2 | 0 | 0 |
| SC-03 | Consent | Consent version signed is not the one in use at that clinic on that day, or is blank | 4.3 | Corrected | Active | CRC | CRC | 0.9 switched every clinic to version 2.0 on 24 November, the approval date. Now uses each clinic's activation date from Debra's spreadsheet. Broken Bow stays on 1.0 until a date is entered. | Protocol 4.3 and cover page: version 2.0 starts at each clinic on its activation date. 0.9 raised 8 false findings and missed 1 real one. | Pass, but the test was wrong. Broken Bow is still on version 1.0, so a 1.0 form signed on 8 December is correct and should not be listed. It no longer is. | Found: 1.0 signed after activation, 2.0 signed before it, 2.0 at Broken Bow, blank. Not found: 1.0 the day before activation, 1.0 at Broken Bow. | B01, B02, T012 to T017 | 8 of 8 | 9 | 2 |
| SC-04 | Lab - screening | Screening labs more than 30 days before consent, or dated after randomization | 4.2 | Corrected | Active | CRC | CRC | 0.9 queried any lab drawn before consent, which the protocol allows. The limit is now 30 days. A draw after randomization is also a finding. The query text gives the rule. | Protocol 4.2. 0.9 queried all 44 participants; 1 is a real finding. | Not run | Found: Screening labs 31 days before consent; Screening labs dated the day after randomization. Not found: Screening labs 30 days before consent. | T018 to T020 | 3 of 3 | 44 | 1 |
| SC-05 | Randomization | Randomization is earlier than consent, both in Central time | 4.3 | Corrected | Active | CRC | CRC | Consent is on the clinic clock and the randomization stamp is Central. Ogallala, Sidney and Scottsbluff are an hour behind, so consent is moved to Central before comparing. | Protocol 4.3. 0.9 missed a real case at a Mountain-time clinic. | Pass | Found: Sidney: consent 07:45 Mountain, randomized 08:30 Central the same day (15 minutes before consent); Grand Island: consent 07:45, randomized 07:30 the same day. Not found: Sidney: consent 07:15 Mountain, randomized 08:30 Central the same day (15 minutes after consent). | T021 to T023 | 3 of 3 | 0 | 1 |
| SC-06 | Lab - screening | Screening ferritin above the limit in use at the clinic on the day of consent: 500 under version 1.0, 400 under 2.0 | 4.1 | Corrected | Active | CRC | CRC | 0.9 used 400 for everyone. "&gt;1650" was also read as 0 and would have passed. | Protocol 4.1, 4.3 and Appendix A. Stays with the coordinator: screening results are reported to the clinic in the ordinary way (4.2). | Pass | Found: 401 under version 2.0, 501 under 1.0, &gt;1650. Not found: 400 under 2.0, 500 under 1.0. | B03, T024 to T028 | 6 of 6 | 8 | 2 |
| SC-07 | Lab - screening | Screening TSAT is 30% or higher | 4.1 | Passes, unchanged | Active | CRC | CRC | No change. | Screening result, so it can go to the coordinator (protocol 4.2). | Pass | Found: Screening TSAT 30 (iron 75). Not found: Screening TSAT 29 (iron 72). | T029, T030 | 2 of 2 | 0 | 0 |
| SC-08 | Lab - screening | Screening hemoglobin is outside 9.0 to 12.0 g/dL | 4.1 | Passes, unchanged | Active | CRC | CRC | No change. |   | Pass | Found: Screening hemoglobin 8.9; Screening hemoglobin 12.1. Not found: Screening hemoglobin 9.0; Screening hemoglobin 12.0. | T031 to T034 | 4 of 4 | 0 | 0 |
| SC-09 | Demographics | First hemodialysis less than 90 days before consent, or blank | 4.1 | Corrected | Active | CRC | CRC | The 90-day test was right. A blank first-dialysis date now gives a finding; 0.9 passed it. | Protocol 9.2 item 2: every randomized participant. | Pass | Found: First hemodialysis 89 days before consent; First hemodialysis blank. Not found: First hemodialysis 90 days before consent. | T035 to T037 | 3 of 3 | 0 | 0 |
| RN-01 | Eligibility | Randomized and the eligibility form is missing, is not Yes, has no confirmation date, or was confirmed after randomization | 4.3 | Corrected | Active | CRC | CRC | 0.9 found only a recorded No. A missing form gave nothing, because the test on a blank is never true. The confirmation date was in the spec and was not used. | Protocol 4.3 and 9.2 item 2. One real participant has no eligibility form; 0.9 did not report it. | Pass | Found: no form, N, confirmed the day after randomization, confirmation date blank. Not found: confirmed on the day of randomization. | T038 to T042 | 5 of 5 | 0 | 1 |
| RN-02 | Randomization | Participant has more than one randomization number | 4.3 | Passes, unchanged | Active | DM | DM | No change. |   | Pass | Found: Two randomization numbers. | T043 | 1 of 1 | 0 | 0 |
| RN-03 | Study dose | Dose recorded under an ID that was never randomized | 6.1 | Corrected | Active | UBN | UBN | This is Bonnie's open item. Her casebook loaded correctly. The randomization export holds three released numbers with no participant, and NOT IN returns nothing once the list contains a blank. Now uses NOT EXISTS. | Protocol 9.2 item 3. In 0.9 this check could never fire. It now finds her casebook and one real mistyped ID (03-070, probably 03-007). | Open. Explained and fixed. | Found: Doses on record, never randomized (released numbers with no participant are in the export). | T044 | 1 of 1 | 0 | 1 |
| RN-04 | Study dose | A dose was given before randomization, both in Central time, or on the day of randomization with no time recorded | 6.1 | Corrected | Active | UBN | UBN | Dose time is moved from clinic time to Central before comparing. Looks at every dose given, not only dose 1. A blank time on the day of randomization is also a finding. | Protocol 9.2 item 3. 7 of the 9 real findings in 0.9 were only the hour's difference. | Not run | Found: one minute before at Grand Island; 15 minutes before at Sidney after the clock change; blank time. Not found: 15 minutes after at Sidney, although the clinic time reads earlier. | T045 to T048 | 4 of 4 | 9 | 2 |
| VS-01 | Visit | Visit is more than 7 days from its target date | 5.1 | Passes, small change | Active | CRC | CRC | The test is the same. It now counts from the first randomization number, so a participant with two numbers gives one finding, not two. |   | Pass | Found: 8 days late; the same with two randomization numbers (one finding); and W8 dated before W4 (taken over from VS-06). Not found: exactly 7 days late. | T049 to T051, T062 | 4 of 4 | 1 | 1 |
| VS-02 | Visit | Visit marked not done and no reason given | 5.1 | Passes, unchanged | Active | CRC | CRC | No change. |   | Pass | Found: W4 not done, no reason. Not found: W4 not done, reason given. | T052, T053 | 2 of 2 | 1 | 1 |
| VS-03 | Visit | Visit was not at the mid-week session: Wednesday (MWF) or Thursday (TTS), and in a holiday week Tuesday (MWF) or Wednesday (TTS) | 5.2 | Corrected | Active | CRC | CRC | 0.9 did not know about the three holiday weeks. They are now in the file, from Debra's spreadsheet. | Protocol 5.2. 0.9 raised 17 false findings and missed 1 real one, a visit on a normal Wednesday in a holiday week. | Pass | Found: Wednesday in a holiday week (MWF), Friday in a normal week, and both Sundays taken over from VS-05. Not found: Tuesday in a holiday week (MWF), Wednesday in a holiday week (TTS). | T054 to T057, T060, T061 | 6 of 6 | 19 | 3 |
| VS-04 | Visit | Visit date is in the future | 5.1 | Passes, unchanged | Active | CRC | CRC | No change. |   | Pass | Found: W8 dated the day after the extract. Not found: W8 dated the day of the extract. | T058, T059 | 2 of 2 | 0 | 0 |
| VS-05 | Visit | (Visit dated on a Sunday) | 5.2 | Retired | Retired | CRC | None | VS-03 finds every one of these. A Sunday is never the mid-week session, in a normal or a holiday week. | Frees a coordinator check. No cover is lost. | Pass | With this check off: W4 on Sunday 4 January; W4 on Sunday 28 December, a holiday-week run day but not the mid-week one. VS-03 found each one. | T060, T061 | 2 of 2 | 0 | Off |
| VS-06 | Visit | (Visits out of date order) | 5.1 | Retired | Retired | CRC | None | VS-01 finds every one of these. Visits are planned 28 days apart with 7 days either side, so two cannot change places unless one is outside its window. | Frees a coordinator check. No cover is lost. | Pass | With this check off: W8 dated before W4. VS-01 found it. | T062 | 1 of 1 | 0 | Off |
| VS-07 | Visit | No visit record 8 days or more after the target date, up to end of study | 5.1 | New | Active | None | CRC | New. Nothing in 0.9 could find a visit that was never entered. | Protocol 9.2 item 8: a visit record for every scheduled visit. Finds 2 in the real casebooks. | New check | Found: W4 missing 8 days after target. Not found: 7 days after target; participant left first; W4 recorded as not done. | T063 to T067 | 5 of 5 | None | 2 |
| HD-01 | Dialysis session | (Session end is not after start) | 5.3 | Retired | Retired | CRC | None | In 0.9 this queried every overnight session at the nocturnal shifts. HD-02 now finds every day session that ends at or before its start. | 20 of its 22 real findings were normal overnight runs. The other 2 are now reported by HD-02. | Pass | With this check off: Day shift, start 07:00, end 06:50; Day shift, start 22:00, end 02:00 (4 hours on paper, impossible on days). HD-02 found each one. | T068, T069 | 2 of 2 | 22 | Off |
| HD-02 | Dialysis session | Day session outside 2 to 6 hours, or ending at or before its start; nocturnal session outside 6 to 10 hours | 5.3 | Corrected | Active | CRC | CRC | 0.9 used 2 to 6 hours for everyone and gave overnight runs a negative length. Runs past midnight are now counted correctly, and shift N has its own range. | Protocol 5.3. 19 false findings gone. | Pass | Found: day 1 h 59 and 6 h 01, nocturnal 5 h 59 and 10 h 01, and both cases taken over from HD-01. Not found: day 2 h and 6 h, nocturnal 6 h and 10 h across midnight. | T068 to T077 | 10 of 10 | 23 | 4 |
| HD-03 | Dialysis session | Post-dialysis weight is higher than pre-dialysis weight | 5.3 | Passes, unchanged | Active | CRC | CRC | No change. |   | Not run | Found: Post-dialysis weight 80.1, pre 80.0. Not found: Post-dialysis weight equal to pre. | T078, T079 | 2 of 2 | 0 | 0 |
| HD-04 | Dialysis session | Fluid removed and weight change disagree by more than 1.5 kg | 5.3 | Passes, unchanged | Active | CRC | CRC | No change. |   | Not run | Found: Weight change 2.5 kg, fluid removed 4,100 mL (1.6 apart). Not found: Weight change 2.5 kg, fluid removed 1,000 mL (1.5 apart). | T080, T081 | 2 of 2 | 1 | 1 |
| HD-05 | Dialysis session | Pre- or post-dialysis weight is blank | 5.3 | Passes, unchanged | Active | CRC | CRC | No change. |   | Pass | Found: Post-dialysis weight blank; Pre-dialysis weight blank. | T082, T083 | 2 of 2 | 1 | 1 |
| HD-06 | Dialysis session | Pre-dialysis weight changed 10% or more since the previous visit | 5.3 | Passes, unchanged | Active | CRC | CRC | No change. | One wrong weight gives two findings, at that visit and the next. Both clear when it is corrected. | Not run | Found: Pre-dialysis weight 80.0 then 88.0 (10%). Not found: Pre-dialysis weight 80.0 then 87.9 (9.9%). | T084, T085 | 2 of 2 | 2 | 2 |
| HD-07 | Dialysis session | (Post-dialysis BUN is not lower than pre) | 5.3 | Retired | Retired | CRC | None | HD-08 finds every one of these: the urea reduction is 0% or less. | Frees a coordinator check. No cover is lost. | Pass | With this check off: Pre and post BUN swapped; Post BUN equal to pre. HD-08 found each one. | T086, T087 | 2 of 2 | 0 | Off |
| HD-08 | Dialysis session | Urea reduction ratio is outside 50 to 90% | 5.3 | Passes, small change | Active | CRC | CRC | The test is the same. One condition added so that it also covers HD-07 when the pre-dialysis BUN is 0. |   | Pass | Found: 49% and 91%, and both cases taken over from HD-07. Not found: 50% and 90%. | T086 to T091 | 6 of 6 | 0 | 0 |
| HD-09 | Dialysis session | Kt/V reported from the BUNs (method 1) differs by more than 0.10 from the value worked out with the second-generation Daugirdas formula | 5.3 | Corrected | Active | CRC | CRC | The formula was wrong in four ways: BUNs divided as whole numbers (giving 0), time in minutes and not hours, fluid in mL and not L, and machine clearance values (method 2) compared as well. Day sessions with impossible times wait until HD-02 is answered. The query text now shows the recalculated … | Protocol 5.3. 0.9 returned nothing for a normal day session. Bonnie's Pass came from a different error in the same casebook: 03-904 was listed for W4, not for the 3.40 at W0. | Pass, but for the wrong record. 0.9 listed W4, not the 3.40 at W0. 1.0 lists W0. | Found: 1.52 and 3.40 where the form gives 1.41; nocturnal 1.99 where it gives 2.10. Not found: 1.50 where it gives 1.41; a machine value of 1.10. | T092 to T096 | 5 of 5 | 22 | 3 |
| HD-10 | Dialysis session | Kt/V is outside 0.80 to 3.00 | 5.3 | Passes, unchanged | Active | CRC | CRC | No change. |   | Pass | Found: Kt/V 0.79, machine value; Kt/V 3.01, machine value. Not found: Kt/V 0.80, machine value; Kt/V 3.00, machine value. | T097 to T100 | 4 of 4 | 0 | 0 |
| HD-11 | Dialysis session | Fluid removal rate is above 13 mL/kg/h | 5.3 | Corrected | Active | MM | MM | The query is the same. It reads the session length corrected under HD-02, so overnight sessions are now checked. 0.9 gave them a negative rate. | Protocol 6.5. | Not run | Found: 4,100 mL in 4 h at 77.5 kg (13.2); Nocturnal, 8,200 mL in 8 h at 77.5 kg (13.2), across midnight. Not found: 4,000 mL in 4 h at 77.5 kg (12.9). | T101 to T103 | 3 of 3 | 2 | 2 |
| LB-01 | Lab | Hemoglobin is outside 4.0 to 18.0 g/dL | 5.4 | Passes, unchanged | Active | CRC | CRC | No change. | Takes over from LB-02. | Pass | Found: 3.9, 18.1, and 105 in g/L (taken over from LB-02). Not found: 4.0 and 18.0. | T104 to T108 | 5 of 5 | 0 | 0 |
| LB-02 | Lab | (Hemoglobin above 25, probably g/L) | 5.4 | Retired | Retired | CRC | None | LB-01 finds every one of these and already asks for the unit to be checked. | Frees a coordinator check. No cover is lost. | Pass | With this check off: Hemoglobin 105, in g/L. LB-01 found it. | T108 | 1 of 1 | 0 | Off |
| LB-03 | Lab | Ferritin is outside 5 to 3,000 ng/mL | 5.4, 8 | Corrected and sent to a different role | Active | CRC | UDM | Goes to the research pharmacist, not the coordinator. The lab reports very high ferritin as "&gt;1650", which 0.9 read as 0 and called implausible. The shared lab view now reads it as 1,650, and ignores a result with no number in it. | Protocol 8: ferritin is masked from coordinators. | Pass on the test itself; the route was wrong. | Found: Ferritin 4; Ferritin 3001. Not found: Ferritin 5; Ferritin &gt;1650, as the lab reports it (LB-09 only). | T109 to T112 | 4 of 4 | 1 | 0 |
| LB-04 | Lab | TSAT differs by more than 2 points from iron divided by TIBC | 5.4, 8 | Passes, sent to a different role | Active | CRC | UDM | Goes to the research pharmacist, not the coordinator. The test is the same. | Protocol 8: TSAT, iron and TIBC are masked from coordinators. | Pass on the test itself; the route was wrong. | Found: TSAT 23, iron 50, TIBC 250 (20%). Not found: TSAT 22, iron 50, TIBC 250 (20%). | T113, T114 | 2 of 2 | 1 | 1 |
| LB-05 | Lab | Hemoglobin is above 13.0 g/dL | 6.5 | Passes, small change | Active | MM | MM | The test is the same. A result loaded twice now gives one finding, not two. | Hemoglobin is not masked. | Pass | Found: Hemoglobin 13.1; Hemoglobin 13.6 loaded twice: one finding, plus LB-08. Not found: Hemoglobin 13.0. | T115 to T117 | 3 of 3 | 1 | 1 |
| LB-06 | Lab | Lab draw date is not the visit date | 5.4 | Passes, unchanged | Active | CRC | CRC | No change. |   | Not run | Found: W4 labs dated the day after the visit. | T118 | 1 of 1 | 1 | 1 |
| LB-07 | Lab | Fewer than six usable results at a scheduled visit from week 4 (14 days after the visit), or in the screening panel of a randomized participant | 5.4 | Corrected | Active | CRC | CRC | 0.9 queried extra draws (UNS), which are not full panels, and queried a new visit before its results could have been loaded. It did not look at screening. A result with no number in it now counts as missing. | Protocol 5.4 and 9.2 item 2. Without screening results SC-06 to SC-08 have nothing to test, so a missing one has to be found here. 14 days allows two working days at the lab plus the weekly load. | Not run | Found: albumin missing, ferritin HEMOLYZED, no screening ferritin, panel missing 14 days after the visit. Not found: 13 days after the visit, 2 days after, extra draw (UNS). | T119 to T125 | 7 of 7 | 1 | 1 |
| LB-08 | Lab | Same test loaded twice for the same draw date | 5.4 | Passes, unchanged | Active | DM | DM | No change. | Names the test but not the result, so it can stay with the in-house desk. | Not run | Found: Ferritin loaded twice for the same draw. | T126 | 1 of 1 | 0 | 0 |
| LB-09 | Lab | Ferritin is above 1,000 ng/mL | 6.5, 8 | Corrected and sent to a different role | Active | MM | UDM | Goes to the research pharmacist, not the medical monitor. "&gt;1650" was read as 0, so the highest results would be missed. | Protocol 6.5 gives this review to the research pharmacist. Protocol 8: the medical monitor is blinded. | Pass on the test itself; the route was wrong. | Found: Ferritin 1001. Not found: Ferritin 1000. | T127, T128 | 2 of 2 | 1 | 2 |
| DS-01 | Study dose | Dose given when the latest ferritin or TSAT reported before that day was over the hold limit in use at the clinic on the day of the dose | 6.3, 8 | Corrected and sent to a different role | Active | CRC | UBN | Goes to the dosing nurse, not the coordinator. Four errors corrected: it used the draw date and not the report date; it used the 2.0 limits at every clinic from the start; TSAT of exactly 40% passed; "&gt;1650" was read as 0. It also needed ferritin and TSAT from the same draw. | Protocol 6.3, 8 and 9.2 item 5. 0.9 raised 9 false findings on real participants and missed 3 real ones. | Pass, and a fair test. The route and the limits were wrong. | Version 2.0: found ferritin 701, TSAT 40, &gt;1650; not found ferritin 700, TSAT 39. Version 1.0 (Broken Bow): found 801 and 46; not found 800 and 45. Not found when the high result was reported on or after the dose day, or a later result was back within limits. At Sidney, the limits change over on … | B04, T129 to T141 | 14 of 14 | 12 | 6 |
| DS-02 | Study dose | Dose marked not given and no reason recorded | 6.2 | Passes, unchanged | Active | UBN | UBN | No change. | Goes to the dosing nurse, who is unblinded. | Pass | Found: Dose not given, no reason. Not found: Dose not given, reason recorded. | T142, T143 | 2 of 2 | 1 | 1 |
| DS-03 | Study dose | Consecutive doses are less than 11 or more than 17 days apart | 6.2 | Passes, unchanged | Active | UBN | UBN | No change. | When a dose record is missing in the middle, DS-08 asks for the record and this check reports the long gap. Both clear together. | Not run | Found: Dose 5 moved to 9 days after dose 4; Dose 4 moved to 18 days after dose 3 and 10 before dose 5 (also not a dialysis day). Not found: Dose 5 moved to 12 days after dose 4. | T144 to T146 | 3 of 3 | 3 | 3 |
| DS-04 | Study dose | Volume given is not 5.0 mL | 6.1 | Passes, unchanged | Active | UBN | UBN | No change. |   | Pass | Found: Volume 4.5 mL; Volume blank, dose given. | T147, T148 | 2 of 2 | 1 | 1 |
| DS-05 | Study dose | Same kit number recorded for more than one dose | 6.1 | Passes, unchanged | Active | UDM | UDM | No change. |   | Pass | Found: Same kit for doses 2 and 4. | T149 | 1 of 1 | 0 | 0 |
| DS-06 | Study dose | Dose is dated after the end-of-study date | 7.1 | Passes, unchanged | Active | UBN | UBN | No change. |   | Pass | Found: Dose dated the day after end of study. Not found: Dose dated on the day of end of study. | T150, T151 | 2 of 2 | 0 | 0 |
| DS-07 | Study dose | Dose is dated on a day the participant does not dialyze; in a holiday week the holiday runs apply | 6.2 | Corrected | Active | UBN | UBN | 0.9 did not know about the holiday runs (MWF: Sunday, Tuesday, Friday. TTS: Monday, Wednesday, Saturday). | Protocol 5.2 and 6.2. 46 of the 47 real findings in 0.9 were false, and it missed 1. | Not run | Found: a Thursday for MWF in a normal week; a Monday (MWF) and a Thursday (TTS) in a holiday week. Not found: holiday runs on Sunday (MWF) and Wednesday (TTS). | T152 to T156 | 5 of 5 | 47 | 2 |
| DS-08 | Study dose | No dose record more than 3 days after the dose was due, up to dose 12, 24 weeks or end of study | 6.2 | New | Active | None | UBN | New. Nothing in 0.9 could find a dose record that was never entered. | Protocol 9.2 item 5: a dose record for every scheduled dose. Finds 4 in the real casebooks. | New check | Found: dose 3 missing in the middle; doses stopped; no dose record at all; dose 4 missing 4 days after it was due. Not found: 3 days after it was due; left the study first; all 12 doses on record. | T157 to T163 | 7 of 7 | None | 4 |
| ES-01 | ESA weekly | ESA dose is blank and the week is not marked as no ESA | 5.5 | Passes, unchanged | Active | CRC | CRC | No change. | Finds a blank dose in a record. ES-04 finds a missing record. | Not run | Found: Dose blank, not marked none. Not found: Dose blank, marked none. | T164, T165 | 2 of 2 | 0 | 0 |
| ES-02 | ESA weekly | Product, dose and unit do not fit each other: epoetin 500 to 60,000 U, darbepoetin 10 to 300 mcg, methoxy PEG-epoetin 30 to 360 mcg; or a dose is entered in a week marked as none | 5.5 | Corrected | Active | CRC | CRC | 0.9 looked at epoetin only and never at the unit. Darbepoetin and methoxy PEG-epoetin could hold any number in any unit. | Protocol 9.2 item 4. This feeds the primary endpoint. The spec has no range for the other two products, so I set working limits. Dr. Pierce needs to confirm them. | Not run | All three products tested at each limit and just outside it. Found: epoetin in mcg, darbepoetin and methoxy PEG-epoetin in U, darbepoetin 6,000 mcg, blank product, blank unit, dose in a week marked none. Not found: every in-range value. | T166 to T184 | 19 of 19 | 1 | 4 |
| ES-03 | ESA weekly | More than one ESA record for the same week | 5.5 | Passes, unchanged | Active | DM | DM | No change. |   | Not run | Found: Week 3 entered twice. | T185 | 1 of 1 | 0 | 0 |
| ES-04 | ESA weekly | No ESA record more than seven days after the study week ended, up to end of study | 5.5 | New | Active | None | CRC | New. Nothing in 0.9 could find a week that was never entered. | Protocol 5.5 and 9.2 item 4: an ESA record for every study week. Finds 4 in the real casebooks. | New check | Found: weeks 3 and 4 missing; a week that ended 8 days ago; last full week before leaving; week 24 for a completer. Not found: a week that ended 7 days ago; a part week when the participant left. | T186 to T191, T249 | 7 of 7 | None | 4 |
| AE-01 | Adverse event | End date is before start date, allowing for UN in either date | 7.2 | Corrected | Active | CRC | CRC | 0.9 compared the dates as text, and any number sorts before "UN". An event that started on an unknown day and ended in the same month was queried. | Protocol 7.2 allows UN. 3 of 5 real findings were false. | Pass | Found: end the day before start; start 2025-12-UN with end in November; end 2025-UN-UN with start in January 2026. Not found: start 2025-12-UN with end 19 December; end 2026-01-UN with start 10 January. | T192 to T196 | 5 of 5 | 5 | 2 |
| AE-02 | Adverse event | Marked ongoing but has an end date | 7.2 | Passes, unchanged | Active | CRC | CRC | No change. |   | Not run | Found: Ongoing with an end date. Not found: Ongoing, no end date. | T197, T198 | 2 of 2 | 0 | 0 |
| AE-03 | Adverse event | Serious (yes/no) is blank | 7.2 | Passes, unchanged | Active | CRC | CRC | No change. |   | Pass | Found: Serious blank. | T199 | 1 of 1 | 0 | 0 |
| AE-04 | Adverse event | Event led to hospital admission but is not marked serious | 7.3 | Passes, query text changed | Active | CRC | CRC | The test is the same. 0.9 told the clinic to change serious to Yes. A query should ask, not give the answer, so the text now asks for both answers to be checked. | Protocol 7.3. | Pass | Found: Hospital yes, serious no. Not found: Hospital yes, serious yes, reported in an hour. | T200, T201 | 2 of 2 | 1 | 1 |
| AE-05 | Adverse event | Serious event reported more than 24 hours after the clinic became aware, never reported, or with no aware time | 7.3 | Corrected | Active | CRC | CRC | 0.9 compared dates, so a report sent almost 48 hours after the clinic knew could pass. A report never received gave nothing. Now counts 24 hours by the clock, with the aware time moved to Central. | Protocol 7.3 and 9.2 item 6. 0.9 missed 2 of the 3 real cases. | Pass | Found: 24 h 1 min, 32 h, 24 h 01 from Mountain time, never received, blank aware time. Not found: exactly 24 h, 23 h 59 from Mountain time, report not yet due. | T202 to T209 | 8 of 8 | 1 | 3 |

… (12 more rows in the original file)

**Sheet: Critical items**

| Protocol 9.2: is every critical item covered? |   |   |   |   |
|---|---|---|---|---|
| No. | Critical item | Active checks in 1.0 | Covered in 0.9? | Covered in 1.0? |
| 1 | Consent on the right version, and before randomization | SC-02, SC-03, SC-05 | Right version: no, wrong date for all clinics. Before randomization: not at the three Mountain-time clinics. | Yes |
| 2 | Entry criteria met, and eligibility confirmed, for every randomized participant | RN-01, SC-01, SC-04, SC-06, SC-07, SC-08, SC-09, LB-07 | No. A missing eligibility form or missing screening result was not found. | Yes |
| 3 | Randomization before the first study dose | RN-03, RN-04 | No. RN-03 could never fire; RN-04 mixed two time zones. | Yes |
| 4 | An ESA record for every study week, with a product, dose and unit that fit each other | ES-01, ES-02, ES-03, ES-04 | No. A missing week was not found. Fit was checked for epoetin only. | Yes |
| 5 | A dose record for every scheduled dose, and doses held when the hold rule is met | DS-01, DS-08 | No. A missing dose record was not found. The hold rule used the wrong date and limits. | Yes |
| 6 | Every serious adverse event reported within 24 hours; every death matched by a fatal serious adverse event | AE-04, AE-05, AE-06, AE-09 | No. A report never sent was not found, nor a death with no event. | Yes |
| 7 | A transfusion record for every red cell transfusion noted at a visit | TX-01 | No check at all. | Yes |
| 8 | A visit record for every scheduled visit | VS-07 | No check at all. | Yes |
| 9 | No iron from outside the study after randomization | CM-01 | In part. Found 2 of 7 real cases. | Yes |
| 10 | Masked data kept from blinded staff | BL-01, and the routes of LB-03, LB-04, LB-09 and DS-01 | No. Four checks would have sent masked results to blinded staff. | Yes |

**Sheet: Real findings**

| What version 1.0 finds in the 44 real casebooks, as of 6 February |   |   |   |   |
|---|---|---|---|---|
| 57 findings that blinded staff may see. Another 21 go to the dosing nurses or the research pharmacist and are counted in the Checks sheet only, because they concern masked results or doses not given. The research pharmacist can get the list by running version 1.0. |   |   |   |   |
| Participant | Check | Goes to | Record | Query text |
| 01-002 | AE-05 | CRC | 1 | Cellulitis left leg: clinic aware 2025-12-01 09:40 (clinic clock), report received 2025-12-04 11:15 (Central). The report is due within 24 hours. Please check the times and explain any delay. |
| 01-003 | VS-03 | CRC | W4 | Visit W4 on 2025-11-21 is not the mid-week session for a TTS schedule. Please check the visit date. |
| 01-004 | VS-03 | CRC | W4 | Visit W4 on 2025-11-26 is not the mid-week session for a MWF schedule. Please check the visit date. |
| 01-004 | LB-06 | CRC | W8 | Labs for visit W8 are dated 2025-12-24 and the visit is dated 2025-12-23. Please check both dates. |
| 01-004 | ES-04 | CRC | 6 | There is no ESA record for week 6 (2025-12-03 to 2025-12-09). Please enter the dose or mark the week as no ESA given. |
| 01-004 | AE-01 | CRC | 1 | Headache: end date 2025-12-04 is before start date 2025-12-14. Please check both dates. |
| 01-004 | CM-01 | CRC | 5 | Venofer 100 mg IV x1 is listed from 2025-12-10 to 2025-12-10, and randomization was 2025-10-29. No iron from outside the study is allowed from randomization to end of study. Please check the medication and dates. |
| 01-006 | TX-01 | CRC | W8 | Visit W8 on 2026-01-07: red cells transfused since the last visit is Y, and there is no transfusion record from 2025-12-10 to 2026-01-07. Please check both forms. |
| 01-007 | HD-02 | CRC | W4 | Session on 2025-12-31 works out at 1133 minutes (06:12 to 01:05), outside the range for shift 1. Please check the start and end times. |
| 01-009 | SC-03 | CRC | Participant | Consent form version 1.0 was signed 2025-12-16. The version in use at the clinic that day was 2.0. Please check the signed form. |
| 02-001 | VS-07 | CRC | W12 | There is no record for visit W12, due 2026-01-01. Please enter the visit, or record it as not done with the reason. |
| 02-002 | HD-02 | CRC | W4 | Session on 2025-12-03 works out at 952 minutes (10:48 to 02:40), outside the range for shift 2. Please check the start and end times. |
| 02-002 | CM-01 | CRC | 4 | Nu-Iron 150 is listed from 2025-12-02 to no stop date, and randomization was 2025-11-05. No iron from outside the study is allowed from randomization to end of study. Please check the medication and dates. |
| 02-003 | SC-04 | CRC | 2025-09-25 | Screening labs are dated 2025-09-25, consent 2025-11-06 and randomization 2025-11-13. Labs can be up to 30 days before consent and no later than randomization. Please check the dates. |
| 02-003 | AE-09 | CRC | Participant | End of study records a death on 2026-01-14, and there is no serious adverse event with a fatal outcome. Every death is reported as one. Please check both forms. |
| 02-004 | ES-02 | CRC | 4 | Week 4: product EPO, dose 40.0, unit MCG, no-ESA box N. These do not fit each other, or the dose is outside the usual weekly range for the product. Please check them against source. |
| 02-005 | HD-04 | CRC | W4 | Fluid removed 340 mL does not fit the weight change 101.3 to 97.6 kg. Please check all three values. |
| 02-005 | AE-05 | CRC | 1 | Clotted fistula, admitted for declot: clinic aware 2026-01-12 08:15 (clinic clock), report received 2026-01-13 16:40 (Central). The report is due within 24 hours. Please check the times and explain any delay. |
| 03-001 | HD-02 | CRC | W8 | Session on 2025-12-10 works out at 255 minutes (20:32 to 00:47), outside the range for shift N. Please check the start and end times. |
| 03-001 | CM-01 | CRC | 5 | Ferrous sulfate 325 mg is listed from 2025-06-01 to no stop date, and randomization was 2025-10-15. No iron from outside the study is allowed from randomization to end of study. Please check the medication and dates. |
| 03-002 | RN-04 | UBN | 1 | Dose 1 is recorded 2025-10-30 15:52 (clinic clock) and randomization is stamped 2025-10-30 16:20:15 (Central). Please check the dose date and time. |
| 03-003 | HD-09 | CRC | W4 | Recorded Kt/V is 1.89 and the values on the form give 1.47. Please check the Kt/V, BUNs, post-dialysis weight, fluid removed and session times. |
| 03-004 | VS-07 | CRC | W8 | There is no record for visit W8, due 2026-01-14. Please enter the visit, or record it as not done with the reason. |
| 03-005 | ES-02 | CRC | 3 | Week 3: product DARBE, dose 8000.0, unit U, no-ESA box N. These do not fit each other, or the dose is outside the usual weekly range for the product. Please check them against source. |
| 03-006 | SC-06 | CRC | 2025-12-10 | Screening ferritin is above the entry limit in use at the clinic on the day of consent. Please check the result and eligibility. |
| 03-006 | AE-04 | CRC | 1 | Chest pain, observed two nights: admitted to hospital is Yes and serious is N. Please check both answers. If the event is serious, an SAE report is due within 24 hours. |
| 03-070 | RN-03 | UBN | 2 | Dose 2 dated 2026-01-29 is recorded for a participant ID with no randomization. Please check the ID. |
| 04-001 | ES-04 | CRC | 8 | There is no ESA record for week 8 (2025-12-25 to 2025-12-31). Please enter the dose or mark the week as no ESA given. |
| 04-001 | ES-04 | CRC | 9 | There is no ESA record for week 9 (2026-01-01 to 2026-01-07). Please enter the dose or mark the week as no ESA given. |
| 04-001 | AE-01 | CRC | 1 | Back pain: end date 2025-11-20 is before start date 2025-12-UN. Please check both dates. |
| 04-001 | CM-01 | CRC | 3 | Injectafer 750 mg is listed from 2025-12-18 to 2025-12-18, and randomization was 2025-11-06. No iron from outside the study is allowed from randomization to end of study. Please check the medication and dates. |
| 04-002 | RN-01 | CRC | Participant | Participant was randomized 2025-12-10 06:29:39. Eligibility is recorded as blank, confirmed blank. The form has to be complete, with every criterion met, before randomization. Please review the eligibility form. |
| 05-001 | HD-05 | CRC | W12 | Pre- or post-dialysis weight is blank (pre 102.0, post blank). Please complete from the run sheet. |
| 05-001 | TX-01 | CRC | W12 | Visit W12 on 2025-12-31: red cells transfused since the last visit is Y, and there is no transfusion record from 2025-12-04 to 2025-12-31. Please check both forms. |
| 05-002 | SC-06 | CRC | 2025-10-24 | Screening ferritin is above the entry limit in use at the clinic on the day of consent. Please check the result and eligibility. |
| 05-002 | HD-09 | CRC | W8 | Recorded Kt/V is 1.51 and the values on the form give 2.09. Please check the Kt/V, BUNs, post-dialysis weight, fluid removed and session times. |
| 05-002 | AE-05 | CRC | 1 | Bacteremia: clinic aware 2026-01-20 10:00 (clinic clock), report received blank (Central). The report is due within 24 hours. Please check the times and explain any delay. |
| 05-002 | CM-01 | CRC | 3 | Iron sucrose 200 mg (given inpatient) is listed from 2026-01-21 to 2026-01-23, and randomization was 2025-10-29. No iron from outside the study is allowed from randomization to end of study. Please check the medication and dates. |
| 05-004 | SC-03 | CRC | Participant | Consent form version 2.0 was signed 2025-12-16. The version in use at the clinic that day was 1.0. Please check the signed form. |
| 05-005 | HD-02 | CRC | W4 | Session on 2026-02-05 works out at 95 minutes (06:02 to 07:37), outside the range for shift 1. Please check the start and end times. |
| 06-001 | HD-11 | MM | W8 | Fluid removal rate on 2025-12-18 works out at 14.6 mL/kg/h. For medical review. |
| 06-001 | CM-01 | CRC | 5 | Ferrlecit 125 mg is listed from 2025-11-24 to 2025-11-28, and randomization was 2025-10-23. No iron from outside the study is allowed from randomization to end of study. Please check the medication and dates. |
| 06-002 | RN-04 | UBN | 1 | Dose 1 is recorded 2025-11-05 06:25 (clinic clock) and randomization is stamped 2025-11-05 07:55:02 (Central). Please check the dose date and time. |
| 06-002 | VS-03 | CRC | W12 | Visit W12 on 2026-01-26 is not the mid-week session for a MWF schedule. Please check the visit date. |
| 06-003 | ES-02 | CRC | 2 | Week 2: product DARBE, dose 6000.0, unit MCG, no-ESA box N. These do not fit each other, or the dose is outside the usual weekly range for the product. Please check them against source. |
| 07-001 | HD-06 | CRC | W8 | Pre-dialysis weight 103.8 kg differs from 93.8 kg at the previous visit. Please check the weight. |
| 07-001 | HD-06 | CRC | W12 | Pre-dialysis weight 93.4 kg differs from 103.8 kg at the previous visit. Please check the weight. |
| 07-001 | LB-07 | CRC | W12 | The lab panel for visit W12 has a result for 5 of 6 tests. Please check whether all six were drawn. |
| 07-002 | VS-02 | CRC | W8 | Visit W8 is marked not done. Please give the reason. |
| 07-003 | ES-04 | CRC | 3 | There is no ESA record for week 3 (2025-12-31 to 2026-01-06). Please enter the dose or mark the week as no ESA given. |
| 08-002 | HD-09 | CRC | W4 | Recorded Kt/V is 1.24 and the values on the form give 1.53. Please check the Kt/V, BUNs, post-dialysis weight, fluid removed and session times. |
| 08-002 | CM-01 | CRC | 3 | Auryxia 210 mg tabs w/ meals is listed from 2025-12-11 to no stop date, and randomization was 2025-10-30. No iron from outside the study is allowed from randomization to end of study. Please check the medication and dates. |
| 08-003 | VS-01 | CRC | W8 | Visit W8 on 2026-01-22 is 14 days from the target date. Please check the visit date. |
| 08-003 | LB-05 | MM | W4 \| 2025-12-11 | Hemoglobin of 13.4 g/dL on 2025-12-11 is above 13.0. For medical review of ESA dosing. |
| 08-004 | HD-11 | MM | W4 | Fluid removal rate on 2025-12-30 works out at 16.0 mL/kg/h. For medical review. |
| 08-004 | ES-02 | CRC | 3 | Week 3: product MIRC, dose 120.0, unit U, no-ESA box N. These do not fit each other, or the dose is outside the usual weekly range for the product. Please check them against source. |
| 08-005 | SC-05 | CRC | Participant | Randomization is stamped 2026-01-07 10:52:33 (Central) and consent is 2026-01-07 10:20 (clinic clock), which is later. Please check the consent date and time. |

**Sheet: Calls and limits**

| Calls made without asking, and what the checks cannot do |   |   |
|---|---|---|
| Subject | What was decided, or the limit | To do |
| Clocks | Ogallala, Sidney and Scottsbluff are treated as Mountain time, one hour behind Grand Island. None of the documents say so; it is where those towns are. The test copy agrees: dialysis start to randomization is typically 7 to 14 minutes at the Central clinics and 67 to 73 at these three. | Tell us if any of the three keeps its records on Central time. |
| ESA ranges | Darbepoetin 10 to 300 mcg a week and methoxy PEG-epoetin 30 to 360 mcg. The spec gives a range for epoetin only. Doses entered so far in the right unit run from 25 to 100 and from 75 to 150. | Dr. Pierce to confirm. |
| Broken Bow | Stays on version 1.0 until its activation date is typed into the v\_clinic line of the check file. Until then SC-03, SC-06 and DS-01 use the 1.0 limits there. The edit has been tried out with 23 February (tests B01 to B04) and changes nothing else. | Enter the date on the day the clinic activates. |
| Holiday weeks | The three weeks on Debra's sheet are in v\_holiday. The last one ends on 3 January 2026. | Add each new holiday week before it starts. |
| ESA after leaving | A week is expected if it ended on or before the end-of-study date. The part week in which someone leaves is not asked for, except for a participant who completed, because weeks 21 to 24 are the primary endpoint. |   |
| When missing records are asked for | Visits: the day after the 7-day window closes. Doses: 4 days after the due date. ESA: 8 days after the week ends. Lab panels: 14 days after the visit. |   |
| Dose and visit on a regular day in a holiday week | Reported, because the clinics ran the holiday schedule that week. |   |
| Retired checks | Five checks are fully covered by another check and are switched off. They stay in the file marked RETIRED, with the reason. | One coordinator slot is free: 45 of 46. |
| Names of iron products | Medications are free text. CM-01 knows the products named in the file. A new brand name would be missed until it is added. | Review new medication names each month. |
| Text that gives away masked data (BL-01) | Looks for set words. It cannot catch every way of writing it. The form name in the file is "Free text", because the check reads several forms. | Confirm at the server trial run that this query opens. |
| Who can see a query | LB-03, LB-04, LB-09, DS-01 and BL-01 carry masked information. The check file decides who they are sent to. It cannot control who else can open the form in REDCap. | Confirm at the server trial run that coordinators cannot see queries sent to UBN or UDM. |
| Clock change on 8 March | AE-05 counts by the clock. A serious event that spans the night of 7 to 8 March will look one hour longer than it was. | Allow for it when answering. |
| Session record missing | No check asks for a dialysis session record when the visit is marked done. None is missing now. It is not a 9.2 item on its own, but the transfusion question is on that form. | A candidate for the free slot. |
| Report dates after the extract | 24 lab results drawn on 5 February carry a report date of 9 February, three days after the copy was frozen. They do not change any finding. | The lab load should be asked about this. |
| Made-up casebooks | The 12 casebooks numbered 901 to 912 give 147 findings in version 1.0. | They must not move to the live database. |
| Second reader | I wrote the corrections and tested them. The second version used for comparison was also mine. Nobody else has read the file. | A second person should read the changed checks if one can be found. |

**Sheet: Tests**

| Scripted tests of version 1.0 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each test is a made-up casebook with nothing wrong in it except what is described, added to a working copy of the test database and run through run\_checks.py. The expected result lists every finding for that casebook, so an extra finding would fail the test. A finding shows the check and the visit, … |   |   |   |   |   |   |
| Test | Check | What was set up | Expected | What came out of 1.0 | Result | What came out before |
| T001 | All checks | Clean casebook, Grand Island, MWF, day shift | No finding | No finding | Pass | DS-07 2; SC-04 2025-12-01 |
| T002 | All checks | Clean casebook, Grand Island, MWF, nocturnal | No finding | No finding | Pass | DS-07 2; HD-01 W0; HD-01 W4; HD-01 W8; HD-02 W0; HD-02 W4; HD-02 W8; HD-09 W0; HD-09 W4; HD-09 W8; SC-04 2025-12-01 |
| T003 | All checks | Clean casebook, Hastings, TTS, day shift, darbepoetin | No finding | No finding | Pass | DS-07 2; SC-04 2025-12-02 |
| T004 | All checks | Clean casebook, Broken Bow, still on version 1.0 | No finding | No finding | Pass | DS-07 2; SC-03; SC-04 2025-12-01 |
| T005 | All checks | Clean casebook, Sidney (Mountain time), version 1.0, MIRC | No finding | No finding | Pass | DS-07 2; SC-03; SC-04 2025-12-01 |
| T006 | All checks | Clean casebook followed for all 24 weeks to completion | No finding | No finding | Pass | SC-04 2025-07-07; VS-03 W24 |
| T007 | SC-01 | Consent 2025-12-09, born 2007-12-10: 18 the next day | SC-01 | SC-01 | Pass | DS-07 2; SC-04 2025-12-01 |
| T008 | SC-01 | Consent on the 18th birthday | No finding | No finding | Pass | DS-07 2; SC-04 2025-12-01 |
| T009 | SC-01 | Date of birth blank | SC-01 | SC-01 | Pass | DS-07 2; SC-04 2025-12-01 |
| T010 | SC-02 | Consent time blank | SC-02 | SC-02 | Pass | DS-07 2; SC-02; SC-04 2025-12-01 |
| T011 | SC-02 | Consent date blank | SC-02 | SC-02 | Pass | DS-07 2; SC-02; SC-03 |
| T012 | SC-03 | Version 1.0 signed the day after Grand Island went to 2.0 | SC-03 | SC-03 | Pass | DS-07 2; SC-03; SC-04 2025-12-01 |
| T013 | SC-03 | Version 1.0 signed at Grand Island the day before activation | No finding | No finding | Pass | DS-07 2; SC-03; SC-04 2025-12-01 |
| T014 | SC-03 | Version 2.0 signed at Grand Island the day before activation | SC-03 | SC-03 | Pass | DS-07 2; SC-04 2025-12-01 |
| T015 | SC-03 | Version 1.0 signed at Broken Bow on 9 December (as casebook 04-911) | No finding | No finding | Pass | DS-07 2; SC-03; SC-04 2025-12-01 |
| T016 | SC-03 | Version 2.0 signed at Broken Bow, not yet active | SC-03 | SC-03 | Pass | DS-07 2; SC-04 2025-12-01 |
| T017 | SC-03 | Version blank | SC-03 | SC-03 | Pass | DS-07 2; SC-04 2025-12-01 |
| T018 | SC-04 | Screening labs 31 days before consent | SC-04 2025-11-08 | SC-04 2025-11-08 | Pass | DS-07 2; SC-04 2025-11-08 |
| T019 | SC-04 | Screening labs 30 days before consent | No finding | No finding | Pass | DS-07 2; SC-04 2025-11-09 |
| T020 | SC-04 | Screening labs dated the day after randomization | SC-04 2025-12-11 | SC-04 2025-12-11 | Pass | DS-07 2 |
| T021 | SC-05 | Sidney: consent 07:45 Mountain, randomized 08:30 Central the same day (15 minutes before consent) | SC-05 | SC-05 | Pass | DS-07 2; SC-03; SC-04 2025-12-01 |
| T022 | SC-05 | Sidney: consent 07:15 Mountain, randomized 08:30 Central the same day (15 minutes after consent) | No finding | No finding | Pass | DS-07 2; SC-03; SC-04 2025-12-01 |
| T023 | SC-05 | Grand Island: consent 07:45, randomized 07:30 the same day | SC-05 | SC-05 | Pass | DS-07 2; SC-04 2025-12-01; SC-05 |
| T024 | SC-06 | Version 2.0 clinic, screening ferritin 401 | SC-06 2025-12-01 | SC-06 2025-12-01 | Pass | DS-07 2; SC-04 2025-12-01; SC-06 2025-12-01 |
| T025 | SC-06 | Version 2.0 clinic, screening ferritin 400 | No finding | No finding | Pass | DS-07 2; SC-04 2025-12-01 |
| T026 | SC-06 | Version 1.0 clinic, screening ferritin 500 | No finding | No finding | Pass | DS-07 2; SC-03; SC-04 2025-12-01; SC-06 2025-12-01 |
| T027 | SC-06 | Version 1.0 clinic, screening ferritin 501 | SC-06 2025-12-01 | SC-06 2025-12-01 | Pass | DS-07 2; SC-03; SC-04 2025-12-01; SC-06 2025-12-01 |
| T028 | SC-06 | Screening ferritin &gt;1650 | DS-01 1; DS-01 2; DS-01 3; LB-09 SCR 2025-12-01; SC-06 2025-12-01 | DS-01 1; DS-01 2; DS-01 3; LB-09 SCR 2025-12-01; SC-06 2025-12-01 | Pass | DS-07 2; LB-03 SCR 2025-12-01; SC-04 2025-12-01 |
| T029 | SC-07 | Screening TSAT 30 (iron 75) | SC-07 2025-12-01 | SC-07 2025-12-01 | Pass | DS-07 2; SC-04 2025-12-01; SC-07 2025-12-01 |
| T030 | SC-07 | Screening TSAT 29 (iron 72) | No finding | No finding | Pass | DS-07 2; SC-04 2025-12-01 |
| T031 | SC-08 | Screening hemoglobin 8.9 | SC-08 2025-12-01 | SC-08 2025-12-01 | Pass | DS-07 2; SC-04 2025-12-01; SC-08 2025-12-01 |
| T032 | SC-08 | Screening hemoglobin 9.0 | No finding | No finding | Pass | DS-07 2; SC-04 2025-12-01 |
| T033 | SC-08 | Screening hemoglobin 12.0 | No finding | No finding | Pass | DS-07 2; SC-04 2025-12-01 |
| T034 | SC-08 | Screening hemoglobin 12.1 | SC-08 2025-12-01 | SC-08 2025-12-01 | Pass | DS-07 2; SC-04 2025-12-01; SC-08 2025-12-01 |
| T035 | SC-09 | First hemodialysis 89 days before consent | SC-09 | SC-09 | Pass | DS-07 2; SC-04 2025-12-01; SC-09 |
| T036 | SC-09 | First hemodialysis 90 days before consent | No finding | No finding | Pass | DS-07 2; SC-04 2025-12-01 |
| T037 | SC-09 | First hemodialysis blank | SC-09 | SC-09 | Pass | DS-07 2; SC-04 2025-12-01 |
| T038 | RN-01 | Randomized, no eligibility form at all | RN-01 | RN-01 | Pass | DS-07 2; SC-04 2025-12-01 |
| T039 | RN-01 | Eligibility = N | RN-01 | RN-01 | Pass | DS-07 2; RN-01; SC-04 2025-12-01 |
| T040 | RN-01 | Eligibility = Y, confirmed the day after randomization | RN-01 | RN-01 | Pass | DS-07 2; SC-04 2025-12-01 |
| T041 | RN-01 | Eligibility = Y, confirmed on the day of randomization | No finding | No finding | Pass | DS-07 2; SC-04 2025-12-01 |
| T042 | RN-01 | Eligibility = Y, confirmation date blank | RN-01 | RN-01 | Pass | DS-07 2; SC-04 2025-12-01 |
| T043 | RN-02 | Two randomization numbers | RN-02 | RN-02 | Pass | DS-07 2; RN-02; SC-04 2025-12-01 |
| T044 | RN-03 | Doses on record, never randomized (released numbers with no participant are in the export) | RN-03 1 | RN-03 1 | Pass | SC-04 2025-12-01 |
| T045 | RN-04 | Grand Island: dose 1 at 07:29, randomized 07:30 | RN-04 1 | RN-04 1 | Pass | DS-07 2; RN-04 1; SC-04 2025-12-01 |
| T046 | RN-04 | Sidney: dose 1 at 07:45 Mountain, randomized 08:30 Central (dose is 15 minutes after) | No finding | No finding | Pass | DS-07 2; RN-04 1; SC-03; SC-04 2025-12-01 |
| T047 | RN-04 | Sidney: dose 1 at 07:15 Mountain, randomized 08:30 Central (dose is 15 minutes before) | RN-04 1 | RN-04 1 | Pass | DS-07 2; RN-04 1; SC-03; SC-04 2025-12-01 |
| T048 | RN-04 | Dose 1 given on the day of randomization, time blank | RN-04 1 | RN-04 1 | Pass | DS-07 2; SC-04 2025-12-01 |
| T049 | VS-01 | W4 8 days late (also the wrong weekday) | VS-01 W4; VS-03 W4 | VS-01 W4; VS-03 W4 | Pass | DS-07 2; SC-04 2025-12-01; VS-01 W4; VS-03 W4 |
| T050 | VS-01 | W4 exactly 7 days late | No finding | No finding | Pass | DS-07 2; SC-04 2025-12-01 |
| T051 | VS-01 | Two randomization numbers and W4 8 days late: one VS-01 finding, plus RN-02 | RN-02; VS-01 W4; VS-03 W4 | RN-02; VS-01 W4; VS-03 W4 | Pass | DS-07 2; RN-02; SC-04 2025-12-01; VS-01 W4; VS-03 W4 |
| T052 | VS-02 | W4 not done, no reason | VS-02 W4 | VS-02 W4 | Pass | DS-07 2; SC-04 2025-12-01; VS-02 W4 |
| T053 | VS-02 | W4 not done, reason given | No finding | No finding | Pass | DS-07 2; SC-04 2025-12-01 |
| T054 | VS-03 | Holiday week, MWF, W4 on Tuesday 30 December | No finding | No finding | Pass | DS-07 3; SC-03; SC-04 2025-11-24; VS-03 W4 |
| T055 | VS-03 | Holiday week, MWF, W4 on Wednesday 31 December | VS-03 W4 | VS-03 W4 | Pass | DS-07 3; SC-03; SC-04 2025-11-24 |
| T056 | VS-03 | Holiday week, TTS, W4 on Wednesday 31 December | No finding | No finding | Pass | DS-07 3; SC-03; SC-04 2025-11-25; VS-03 W4 |
| T057 | VS-03 | Normal week, MWF, W4 on a Friday | VS-03 W4 | VS-03 W4 | Pass | DS-07 2; SC-04 2025-12-01; VS-03 W4 |

… (204 more rows in the original file)

**Sheet: Query text**

| Query text in 1.0, and what it was in 0.9 |   |   |   |
|---|---|---|---|
| Words in braces are filled in from the record. This sheet and the Checks sheet can be used to bring the specification up to version 1.0. |   |   |   |
| Check | Goes to (1.0) | Query text in 1.0 | Query text in 0.9 |
| SC-01 | CRC | Age at consent works out under 18, or cannot be worked out (born {brthdt}, consent {icdt}). Please check both dates against source. | Age at consent works out under 18 (born {brthdt}, consent {icdt}). Please check both dates against source. |
| SC-02 | CRC | Consent date or time is blank (date {icdt}, time {ictm}). Please complete from the signed form. | Same |
| SC-03 | CRC | Consent form version {icver} was signed {icdt}. The version in use at the clinic that day was {usever}. Please check the signed form. | Consent form version {icver} was signed {icdt}. Please check which version the participant signed. |
| SC-04 | CRC | Screening labs are dated {lbdt}, consent {icdt} and randomization {randdt}. Labs can be up to 30 days before consent and no later than randomization. Please check the dates. | Screening labs are dated {lbdt} and consent is dated {icdt}. Please check both dates. |
| SC-05 | CRC | Randomization is stamped {rand\_dtm} (Central) and consent is {icdt} {ictm} (clinic clock), which is later. Please check the consent date and time. | Randomization is stamped {rand\_dtm} and consent is {icdt} {ictm}. Please check the consent date and time. |
| SC-06 | CRC | Screening ferritin is {orres} ng/mL. The entry limit at the clinic on the day of consent was {lim}. Please check the result and eligibility. | Screening ferritin is {orres} ng/mL, above the entry limit. Please check the result and eligibility. |
| SC-07 | CRC | Screening TSAT is {orres}%, which does not meet the entry criterion. Please check the result and eligibility. | Same |
| SC-08 | CRC | Screening hemoglobin is {orres} g/dL, outside the entry range. Please check the result and eligibility. | Same |
| SC-09 | CRC | First hemodialysis {hdstdt} is blank or less than 90 days before consent {icdt}. Please check both dates. | First hemodialysis {hdstdt} is less than 90 days before consent {icdt}. Please check both dates. |
| RN-01 | CRC | Participant was randomized {rand\_dtm}. Eligibility is recorded as {allmet}, confirmed {confdt}. The form has to be complete, with every criterion met, before randomization. Please review the eligibility form. | Participant was randomized {rand\_dtm} but eligibility is recorded as {allmet}. Please review the eligibility form. |
| RN-02 | DM | Participant has {n} randomization numbers. Check with the randomization system. | Same |
| RN-03 | UBN | Dose {doseno} dated {dosdt} is recorded for a participant ID with no randomization. Please check the ID. | Same |
| RN-04 | UBN | Dose {doseno} is recorded {dosdt} {dostm} (clinic clock) and randomization is stamped {rand\_dtm} (Central). Please check the dose date and time. | Dose 1 is recorded {dosdt} {dostm} and randomization is stamped {rand\_dtm}. Please check the dose date and time. |
| VS-01 | CRC | Visit {visit} on {visdt} is {off} days from the target date. Please check the visit date. | Same |
| VS-02 | CRC | Visit {visit} is marked not done. Please give the reason. | Same |
| VS-03 | CRC | Visit {visit} on {visdt} is not the mid-week session for a {sched} schedule. Please check the visit date. | Same |
| VS-04 | CRC | Visit {visit} is dated {visdt}, which is after the date of entry. Please check the visit date. | Same |
| VS-05 | Retired | Retired | Visit {visit} is dated {visdt}, a Sunday. Please check the visit date. |
| VS-06 | Retired | Retired | Visit {visit} on {visdt} is not later than visit {pv} on {pd}. Please check both dates. |
| VS-07 | CRC | There is no record for visit {visit}, due {target}. Please enter the visit, or record it as not done with the reason. | New check |
| HD-01 | Retired | Retired | Session start {sttm} and end {entm} on {hddt} do not run in order. Please check both times. |
| HD-02 | CRC | Session on {hddt} works out at {dur\_min} minutes ({sttm} to {entm}), outside the range for shift {shift}. Please check the start and end times. | Session on {hddt} ran {dur\_min} minutes ({sttm} to {entm}). Please confirm the start and end times. |
| HD-03 | CRC | Post-dialysis weight {postwt} kg is higher than pre-dialysis weight {prewt} kg. Please check both weights. | Same |
| HD-04 | CRC | Fluid removed {uf\_ml} mL does not fit the weight change {prewt} to {postwt} kg. Please check all three values. | Same |
| HD-05 | CRC | Pre- or post-dialysis weight is blank (pre {prewt}, post {postwt}). Please complete from the run sheet. | Same |
| HD-06 | CRC | Pre-dialysis weight {prewt} kg differs from {pw} kg at the previous visit. Please check the weight. | Same |
| HD-07 | Retired | Retired | Post-dialysis BUN {bunpost} is not lower than pre-dialysis BUN {bunpre}. Please check both results. |
| HD-08 | CRC | BUN {bunpre} before and {bunpost} after gives a urea reduction of {urr}%. Please check both results. | Same |
| HD-09 | CRC | Recorded Kt/V is {ktv} and the values on the form give {calc}. Please check the Kt/V, BUNs, post-dialysis weight, fluid removed and session times. | Recorded Kt/V {ktv} does not agree with the BUNs, weight, fluid removed and session time on the form. Please check these values. |
| HD-10 | CRC | Recorded Kt/V is {ktv}. Please check the value. | Same |
| HD-11 | MM | Fluid removal rate on {hddt} works out at {ufr} mL/kg/h. For medical review. | Same |
| LB-01 | CRC | Hemoglobin of {orres} g/dL on {lbdt} is outside the plausible range. Please check the result and unit. | Same |
| LB-02 | Retired | Retired | Hemoglobin of {orres} on {lbdt} may be in g/L. Please check the unit. |
| LB-03 | UDM | Ferritin of {orres} ng/mL on {lbdt} is outside the plausible range. Please check the result. | Same |
| LB-04 | UDM | TSAT of {tsat}% on {lbdt} does not agree with iron {iron} and TIBC {tibc}. Please check the three results. | Same |
| LB-05 | MM | Hemoglobin of {orres} g/dL on {lbdt} is above 13.0. For medical review of ESA dosing. | Same |
| LB-06 | CRC | Labs for visit {visit} are dated {lbdt} and the visit is dated {visdt}. Please check both dates. | Same |
| LB-07 | CRC | The lab panel for visit {visit} has a result for {n} of 6 tests. Please check whether all six were drawn. | The lab panel for visit {visit} has {n} of 6 tests. Please check whether all six were drawn. |
| LB-08 | DM | {testcd} on {lbdt} is loaded {n} times. Check the lab load. | Same |
| LB-09 | UDM | Ferritin of {orres} ng/mL on {lbdt} is above 1,000. For safety review. | Same |
| DS-01 | UBN | Dose {doseno} was given {dosdt}. The latest results reported before that day were ferritin {ferr} ng/mL and TSAT {tsat}%. The hold limits in use at the clinic were {lim}. Please check the dose record against the results used. | Dose {doseno} was given {dosdt} with ferritin {ferr} and TSAT {tsat}%. Please confirm the dose should not have been held. |
| DS-02 | UBN | Dose {doseno} on {dosdt} is marked not given. Please give the reason. | Same |
| DS-03 | UBN | Dose {doseno} on {dosdt} is {gap} days after the previous dose on {pd}. Please check both dates. | Same |
| DS-04 | UBN | Volume given for dose {doseno} is {vol\_ml} mL. Please check the volume. | Same |
| DS-05 | UDM | Kit {kitno} is recorded for more than one dose, including dose {doseno}. Check against the pharmacy log. | Same |
| DS-06 | UBN | Dose {doseno} is dated {dosdt}, after end of study on {eosdt}. Please check the dose date. | Same |
| DS-07 | UBN | Dose {doseno} is dated {dosdt}, not a dialysis day for a {sched} schedule. Please check the dose date. | Same |
| DS-08 | UBN | There is no record for dose {doseno}, due about {due}. Please enter the dose record, given or not given. If it was entered under another participant ID, please correct the ID. | New check |
| ES-01 | CRC | ESA dose for week {weekno} is blank. Please enter the dose or mark the week as no ESA given. | Same |
| ES-02 | CRC | Week {weekno}: product {prod}, dose {dose}, unit {unit}, no-ESA box {noneyn}. These do not fit each other, or the dose is outside the usual weekly range for the product. Please check them against source. | Epoetin alfa dose for week {weekno} is {dose}. Please check the dose. |
| ES-03 | DM | Week {weekno} has {n} ESA records. Check for a duplicate entry. | Same |
| ES-04 | CRC | There is no ESA record for week {weekno} ({wkstart} to {wkend}). Please enter the dose or mark the week as no ESA given. | New check |
| AE-01 | CRC | {term}: end date {endt} is before start date {stdt}. Please check both dates. | Same |
| AE-02 | CRC | {term}: marked ongoing with an end date of {endt}. Please check. | Same |
| AE-03 | CRC | {term}: the serious question is blank. Please complete. | Same |
| AE-04 | CRC | {term}: admitted to hospital is Yes and serious is {ser}. Please check both answers. If the event is serious, an SAE report is due within 24 hours. | {term}: participant was hospitalized. Please change serious to Yes and send an SAE report. |
| AE-05 | CRC | {term}: clinic aware {awaredtm} (clinic clock), report received {rptdtm} (Central). The report is due within 24 hours. Please check the times and explain any delay. | {term}: clinic aware {awaredtm}, report received {rptdtm}. Please check the times and explain any delay. |

… (12 more rows in the original file)

## edit\_checks\_v1.0.sql

[Open the file](output/edit_checks_v1.0.sql) · SQL code, 41 KB

```
-- MAINSTAY-HD (PBKC-2025-02)  programmed checks, version 1.0
-- February 2026. Replaces version 0.9 of 2026-01-28 (A. Moreno).
-- Run by run_checks.py every night at 02:00 against the REDCap extract (SQLite).
-- The job reads the @ lines, so keep them exactly as laid out.
-- What changed from 0.9, why, and the tests: check_validation.xlsx.
--
-- Active checks by route: CRC 45 (limit 46), UBN 9, MM 2, DM 3 (limit 5), UDM 5. Total 64.
-- Retired, kept here for the record: VS-05, VS-06, HD-01, HD-07, LB-02.
--
-- BLINDING. Ferritin, iron, TIBC, TSAT and dose holds are masked after randomization
-- (protocol section 8). Any check that shows them goes to UBN or UDM only, never to
-- CRC, MM or DM.
--
-- TO UPDATE BY HAND (none of this is in the database; the source is Clinics_and_activation.xlsx):
--   1. v_clinic   Broken Bow (04) has no version 2.0 date yet. Put it in the day the clinic activates.
--   2. v_holiday  Add each new holiday week before it starts.

-- @setup v_clinic - version 2.0 activation date and clock for each clinic
-- v2dt     first day the clinic works under protocol 2.0. NULL = still on version 1.0.
-- to_ctl   what to add to a clinic time to get Grand Island (Central) time. Ogallala, Sidney and
--          Scottsbluff keep Mountain time. The randomization system and safety mailbox stamp Central.
DROP VIEW IF EXISTS v_clinic;
CREATE TEMP VIEW v_clinic AS
          SELECT '01' AS siteid, '2025-12-08' AS v2dt, '+0 minutes' AS to_ctl   -- Grand Island
UNION ALL SELECT '02', '2025-12-10', '+0 minutes'                               -- Hastings
UNION ALL SELECT '03', '2025-12-15', '+0 minutes'                               -- Kearney
UNION ALL SELECT '04', NULL,         '+0 minutes'                               -- Broken Bow: ENTER DATE WHEN ACTIVE, e.g. '2026-02-23'
UNION ALL SELECT '05', '2026-01-05', '+0 minutes'                               -- North Platte
UNION ALL SELECT '06', '2025-12-17', '+60 minutes'                              -- Ogallala (Mountain)
UNION ALL SELECT '07', '2026-01-12', '+60 minutes'                              -- Sidney (Mountain)
UNION ALL SELECT '08', '2025-12-11', '+60 minutes';                             -- Panhandle, Scottsbluff (Mountain)

-- @setup v_holiday - weeks on the holiday run schedule, Sunday to Saturday
-- In these weeks MWF patients run Sunday, Tuesday, Friday and TTS patients run Monday, Wednesday, Saturday.
DROP VIEW IF EXISTS v_holiday;
CREATE TEMP VIEW v_holiday AS
          SELECT '2025-11-23' AS d1, '2025-11-29' AS d2
UNION ALL SELECT '2025-12-21', '2025-12-27'
UNION ALL SELECT '2025-12-28', '2026-01-03';

-- @setup v_rand - one row for every randomization number given to a participant (RN-02 only)
DROP VIEW IF EXISTS v_rand;
CREATE TEMP VIEW v_rand AS
SELECT subjid, randno, rand_dtm, date(rand_dtm) AS randdt
FROM rand
WHERE subjid IS NOT NULL;

-- @setup v_rand1 - one row per randomized participant, first randomization
DROP VIEW IF EXISTS v_rand1;
CREATE TEMP VIEW v_rand1 AS
SELECT subjid, MIN(rand_dtm) AS rand_dtm, date(MIN(rand_dtm)) AS randdt
FROM rand
WHERE subjid IS NOT NULL
GROUP BY subjid;

-- @setup v_num - the numbers 0 to 24 (study weeks, visits, dose numbers)
DROP VIEW IF EXISTS v_num;
CREATE TEMP VIEW v_num AS
WITH RECURSIVE k(n) AS (SELECT 0 UNION ALL SELECT n + 1 FROM k WHERE n < 24)
SELECT n FROM k;

-- @setup v_labn - lab results with the result as a number (used by SC, LB and DS checks)
-- The lab reports high ferritin as >1650. The sign is dropped, so >1650 counts as 1650.
-- A result with no number in it (for example HEMOLYZED) gives val NULL, not 0.
-- DISTINCT: a result loaded twice gives one finding. LB-08 reports the double load.
DROP VIEW IF EXISTS v_labn;
CREATE TEMP VIEW v_labn AS
SELECT DISTINCT subjid, visit, lbdt, rptdt, testcd, orres, unit,
       CASE WHEN num GLOB '[0-9]*' THEN CAST(num AS REAL) END AS val
FROM (SELECT l.*, TRIM(REPLACE(REPLACE(REPLACE(REPLACE(orres,'>',''),'<',''),'=',''),',','')) AS num FROM lab l);

-- @setup v_hd - dialysis sessions with length in minutes (used by HD checks)
-- The session date is the day the run started, so an end time at or before the start time is the next day.
DROP VIEW IF EXISTS v_hd;
CREATE TEMP VIEW v_hd AS
SELECT h.*, COALESCE(s.shift,'?') AS shift,
       CAST(ROUND((julianday(h.hddt || ' ' || h.entm) - julianday(h.hddt || ' ' || h.sttm)) * 1440) AS INTEGER)
       + CASE WHEN h.entm <= h.sttm THEN 1440 ELSE 0 END AS dur_min
FROM hd h
JOIN subj s ON s.subjid = h.subjid;


-- ======================================================================
-- SCREENING AND CONSENT
-- ======================================================================
-- @check  SC-01
-- @form   Demographics
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Age at consent works out under 18, or cannot be worked out (born {brthdt}, consent {icdt}). Please check both dates against source.
-- 1.0: Age in completed years. A blank date of birth is also a finding.
SELECT subjid, brthdt, icdt
FROM subj
WHERE CAST(strftime('%Y',icdt) AS INTEGER) - CAST(strftime('%Y',brthdt) AS INTEGER)
      - (strftime('%m-%d',icdt) < strftime('%m-%d',brthdt)) < 18
   OR brthdt IS NULL;

-- @check  SC-02
-- @form   Consent
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Consent date or time is blank (date {icdt}, time {ictm}). Please complete from the signed form.
SELECT subjid, icdt, ictm
FROM subj
WHERE icdt IS NULL OR ictm IS NULL;

-- @check  SC-03
-- @form   Consent
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Consent form version {icver} was signed {icdt}. The version in use at the clinic that day was {usever}. Please check the signed form.
-- 1.0: Version in use at that clinic on the day of consent, from v_clinic. A blank version is also a finding.
SELECT subjid, icver, icdt, usever
FROM (SELECT s.subjid, s.icver, s.icdt, CASE WHEN s.icdt >= c.v2dt THEN '2.0' ELSE '1.0' END AS usever
      FROM subj s
      JOIN v_clinic c ON c.siteid = s.siteid)
WHERE icdt IS NOT NULL AND (icver IS NULL OR icver <> usever);

-- @check  SC-04
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening labs are dated {lbdt}, consent {icdt} and randomization {randdt}. Labs can be up to 30 days before consent and no later than randomization. Please check the dates.
-- 1.0: Protocol 4.2: routine labs may be used if drawn no more than 30 days before consent.
SELECT DISTINCT s.subjid, l.lbdt, s.icdt, r.randdt
FROM subj s
JOIN lab l ON l.subjid = s.subjid AND l.visit = 'SCR'
LEFT JOIN v_rand1 r ON r.subjid = s.subjid
WHERE julianday(s.icdt) - julianday(l.lbdt) > 30 OR l.lbdt > r.randdt;

-- @check  SC-05
-- @form   Randomization
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Randomization is stamped {rand_dtm} (Central) and consent is {icdt} {ictm} (clinic clock), which is later. Please check the consent date and time.
-- 1.0: Consent is on the clinic clock and randomization is stamped Central, so consent is moved to Central first.
SELECT s.subjid, r.rand_dtm, s.icdt, s.ictm
FROM subj s
JOIN v_clinic c ON c.siteid = s.siteid
JOIN v_rand1 r ON r.subjid = s.subjid
WHERE datetime(r.rand_dtm) < datetime(s.icdt || ' ' || s.ictm, c.to_ctl);

-- @check  SC-06
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening ferritin is {orres} ng/mL. The entry limit at the clinic on the day of consent was {lim}. Please check the result and eligibility.
-- 1.0: Limit by the version in use at the clinic on the day of consent: 500 under version 1.0, 400 under 2.0.
SELECT subjid, lbdt, orres, lim
FROM (SELECT l.subjid, l.lbdt, l.orres, l.val, CASE WHEN s.icdt >= c.v2dt THEN 400 ELSE 500 END AS lim
      FROM v_labn l
      JOIN subj s ON s.subjid = l.subjid
      JOIN v_clinic c ON c.siteid = s.siteid
      WHERE l.visit = 'SCR' AND l.testcd = 'FERR')
WHERE val > lim;

-- @check  SC-07
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening TSAT is {orres}%, which does not meet the entry criterion. Please check the result and eligibility.
SELECT subjid, lbdt, orres
FROM v_labn
WHERE visit = 'SCR' AND testcd = 'TSAT' AND val >= 30;

-- @check  SC-08
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening hemoglobin is {orres} g/dL, outside the entry range. Please check the result and eligibility.
SELECT subjid, lbdt, orres
FROM v_labn
WHERE visit = 'SCR' AND testcd = 'HGB' AND (val < 9.0 OR val > 12.0);

-- @check  SC-09
-- @form   Demographics
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    First hemodialysis {hdstdt} is blank or less than 90 days before consent {icdt}. Please check both dates.
-- 1.0: A blank first-dialysis date is also a finding.
SELECT subjid, hdstdt, icdt
FROM subj
WHERE julianday(icdt) - julianday(hdstdt) < 90 OR hdstdt IS NULL;


-- ======================================================================
-- RANDOMIZATION
-- ======================================================================
-- @check  RN-01
-- @form   Eligibility
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Participant was randomized {rand_dtm}. Eligibility is recorded as {allmet}, confirmed {confdt}. The form has to be complete, with every criterion met, before randomization. Please review the eligibility form.
-- 1.0: Finds a missing form, a blank answer, and a form confirmed after randomization, as well as a No.
SELECT r.subjid, r.rand_dtm, e.allmet, e.confdt
FROM v_rand1 r
LEFT JOIN elig e ON e.subjid = r.subjid
WHERE e.allmet IS NULL OR e.allmet <> 'Y' OR e.confdt IS NULL OR e.confdt > r.randdt;

-- @check  RN-02
-- @form   Randomization
-- @route  DM
-- @status ACTIVE
-- @key    subjid
-- @msg    Participant has {n} randomization numbers. Check with the randomization system.
SELECT subjid, COUNT(*) AS n
FROM v_rand
GROUP BY subjid
HAVING COUNT(*) > 1;

-- @check  RN-03
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} dated {dosdt} is recorded for a participant ID with no randomization. Please check the ID.
-- 1.0: NOT EXISTS, because NOT IN finds nothing once the export holds a released number with no participant.
SELECT d.subjid, d.doseno, d.dosdt
FROM dose d
WHERE NOT EXISTS (SELECT 1 FROM v_rand1 r WHERE r.subjid = d.subjid);

-- @check  RN-04
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} is recorded {dosdt} {dostm} (clinic clock) and randomization is stamped {rand_dtm} (Central). Please check the dose date and time.
-- 1.0: Dose time is on the clinic clock, so it is moved to Central first. Looks at every dose given, not only dose 1.
-- A dose on the day of randomization with no time is also a finding, because the order cannot be shown.
SELECT d.subjid, d.doseno, d.dosdt, d.dostm, r.rand_dtm
FROM dose d
JOIN v_rand1 r ON r.subjid = d.subjid
JOIN subj s ON s.subjid = d.subjid
JOIN v_clinic c ON c.siteid = s.siteid
WHERE d.given = 'Y'
  AND (datetime(d.dosdt || ' ' || d.dostm, c.to_ctl) < datetime(r.rand_dtm)
       OR (d.dostm IS NULL AND d.dosdt <= r.randdt));


-- ======================================================================
-- VISITS
-- ======================================================================
-- @check  VS-01
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} on {visdt} is {off} days from the target date. Please check the visit date.
-- 1.0: Counts from the first randomization, so a participant with two numbers (RN-02) gives one finding.
SELECT v.subjid, v.visit, v.visdt,
       CAST(julianday(v.visdt) - julianday(r.randdt) - 7*CAST(SUBSTR(v.visit,2) AS INTEGER) AS INTEGER) AS off
FROM visit v
JOIN v_rand1 r ON r.subjid = v.subjid
WHERE v.visit GLOB 'W[0-9]*' AND v.done = 'Y'
  AND ABS(julianday(v.visdt) - julianday(r.randdt) - 7*CAST(SUBSTR(v.visit,2) AS INTEGER)) > 7;

-- @check  VS-02
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} is marked not done. Please give the reason.
SELECT subjid, visit
FROM visit
WHERE done = 'N' AND (ndreas IS NULL OR TRIM(ndreas) = '');

-- @check  VS-03
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} on {visdt} is not the mid-week session for a {sched} schedule. Please check the visit date.
-- 1.0: In a holiday week the mid-week session is the middle holiday run: Tuesday for MWF, Wednesday for TTS.
SELECT v.subjid, v.visit, v.visdt, s.sched
FROM visit v
JOIN subj s ON s.subjid = v.subjid
LEFT JOIN v_holiday h ON v.visdt BETWEEN h.d1 AND h.d2
WHERE v.visit GLOB 'W[0-9]*' AND v.done = 'Y'
  AND strftime('%w', v.visdt) <> CASE WHEN h.d1 IS NULL THEN CASE s.sched WHEN 'MWF' THEN '3' ELSE '4' END
                                      ELSE CASE s.sched WHEN 'MWF' THEN '2' ELSE '3' END END;

-- @check  VS-04
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} is dated {visdt}, which is after the date of entry. Please check the visit date.
SELECT subjid, visit, visdt
FROM visit
WHERE visdt > :asof;

-- @check  VS-05
-- @form   Visit
-- @route  CRC
-- @status RETIRED
-- @key    subjid, visit
-- @msg    Visit {visit} is dated {visdt}, a Sunday. Please check the visit date.
-- Retired in 1.0: VS-03 finds every one of these. A Sunday is never the mid-week session, in a normal or a holiday week.
SELECT subjid, visit, visdt
FROM visit
WHERE visit GLOB 'W[0-9]*' AND done = 'Y' AND strftime('%w', visdt) = '0';

-- @check  VS-06
-- @form   Visit
-- @route  CRC
-- @status RETIRED
-- @key    subjid, visit
-- @msg    Visit {visit} on {visdt} is not later than visit {pv} on {pd}. Please check both dates.
-- Retired in 1.0: VS-01 finds every one of these. Two scheduled visits cannot be out of order unless one is more than 7 days off target.
SELECT v.subjid, v.visit, v.visdt, p.visit AS pv, p.visdt AS pd
FROM visit v
JOIN visit p ON p.subjid = v.subjid AND p.done = 'Y' AND p.visit GLOB 'W[0-9]*'
 AND CAST(SUBSTR(p.visit,2) AS INTEGER) < CAST(SUBSTR(v.visit,2) AS INTEGER)
WHERE v.visit GLOB 'W[0-9]*' AND v.done = 'Y' AND v.visdt <= p.visdt;

-- @check  VS-07
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    There is no record for visit {visit}, due {target}. Please enter the visit, or record it as not done with the reason.
-- New in 1.0. Protocol 9.2 item 8. Opens the day after the visit window closes (target + 7 days). Stops at end of study.
SELECT t.subjid, t.visit, t.target
FROM (SELECT r.subjid, 'W' || k.n AS visit, date(r.randdt, '+' || (7*k.n) || ' days') AS target
      FROM v_rand1 r
      JOIN v_num k ON k.n % 4 = 0) t
LEFT JOIN eos e ON e.subjid = t.subjid
WHERE date(t.target, '+7 days') < :asof
  AND (e.eosdt IS NULL OR t.target <= e.eosdt)
  AND NOT EXISTS (SELECT 1 FROM visit v WHERE v.subjid = t.subjid AND v.visit = t.visit);


-- ======================================================================
-- DIALYSIS SESSIONS
-- ======================================================================
-- @check  HD-01
-- @form   Dialysis session
-- @route  CRC
-- @status RETIRED
-- @key    subjid, visit
-- @msg    Session start {sttm} and end {entm} on {hddt} do not run in order. Please check both times.
-- Retired in 1.0: HD-02 now finds every one of these on a day shift, and overnight runs are meant to end after midnight.
SELECT subjid, visit, hddt, sttm, entm
FROM hd
WHERE entm <= sttm;

-- @check  HD-02
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Session on {hddt} works out at {dur_min} minutes ({sttm} to {entm}), outside the range for shift {shift}. Please check the start and end times.
-- 1.0: Day shift 2 to 6 hours, nocturnal (shift N) 6 to 10 hours. A day session that ends at or before its start is always a finding.
SELECT subjid, visit, hddt, sttm, entm, dur_min, shift
FROM v_hd
WHERE (shift = 'N' AND dur_min NOT BETWEEN 360 AND 600)
   OR (shift <> 'N' AND (dur_min NOT BETWEEN 120 AND 360 OR entm <= sttm));

-- @check  HD-03
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Post-dialysis weight {postwt} kg is higher than pre-dialysis weight {prewt} kg. Please check both weights.
SELECT subjid, visit, prewt, postwt
FROM hd
WHERE postwt > prewt;

-- @check  HD-04
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Fluid removed {uf_ml} mL does not fit the weight change {prewt} to {postwt} kg. Please check all three values.
SELECT subjid, visit, uf_ml, prewt, postwt
FROM hd
WHERE ABS((prewt - postwt) - uf_ml / 1000.0) > 1.5;

-- @check  HD-05
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Pre- or post-dialysis weight is blank (pre {prewt}, post {postwt}). Please complete from the run sheet.
SELECT subjid, visit, prewt, postwt
FROM hd
WHERE prewt IS NULL OR postwt IS NULL;

-- @check  HD-06
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Pre-dialysis weight {prewt} kg differs from {pw} kg at the previous visit. Please check the weight.
SELECT subjid, visit, prewt, pw
FROM (SELECT subjid, visit, prewt, LAG(prewt) OVER (PARTITION BY subjid ORDER BY hddt) AS pw FROM hd)
WHERE ABS(prewt - pw) / pw >= 0.10;

-- @check  HD-07
-- @form   Dialysis session
-- @route  CRC
-- @status RETIRED
-- @key    subjid, visit
-- @msg    Post-dialysis BUN {bunpost} is not lower than pre-dialysis BUN {bunpre}. Please check both results.
-- Retired in 1.0: HD-08 finds every one of these. A post-dialysis BUN that is not lower gives a urea reduction of 0% or less.
SELECT subjid, visit, bunpre, bunpost
FROM hd
WHERE bunpost >= bunpre;

-- @check  HD-08
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    BUN {bunpre} before and {bunpost} after gives a urea reduction of {urr}%. Please check both results.
-- 1.0: Also takes over from HD-07.
SELECT subjid, visit, bunpre, bunpost, ROUND(100.0 * (bunpre - bunpost) / bunpre) AS urr
FROM hd
WHERE 100.0 * (bunpre - bunpost) / bunpre NOT BETWEEN 50 AND 90 OR bunpost >= bunpre;

-- @check  HD-09
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Recorded Kt/V is {ktv} and the values on the form give {calc}. Please check the Kt/V, BUNs, post-dialysis weight, fluid removed and session times.
-- 1.0: Daugirdas second generation: -ln(R - 0.008 t) + (4 - 3.5 R) UF/W, with R = post/pre BUN, t in hours, UF in L, W = post weight in kg.
-- Only Kt/V worked out from the BUNs (method 1); a machine clearance value (method 2) is not comparable.
-- Left out while a day session ends at or before its start: HD-02 asks about the times, and this check looks again once they are fixed.
SELECT subjid, visit, ktv, ROUND(calc, 2) AS calc
FROM (SELECT subjid, visit, ktv,
             -ln(1.0*bunpost/bunpre - 0.008*dur_min/60.0)
             + (4 - 3.5*bunpost/bunpre) * (uf_ml/1000.0)/postwt AS calc
      FROM v_hd
      WHERE ktvmeth = 1 AND NOT (shift <> 'N' AND entm <= sttm))
WHERE ABS(ktv - calc) > 0.10;

-- @check  HD-10
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Recorded Kt/V is {ktv}. Please check the value.
SELECT subjid, visit, ktv
FROM hd
WHERE ktv NOT BETWEEN 0.80 AND 3.00;

-- @check  HD-11
-- @form   Dialysis session
-- @route  MM
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Fluid removal rate on {hddt} works out at {ufr} mL/kg/h. For medical review.
SELECT subjid, visit, hddt, ROUND(uf_ml / (dur_min/60.0) / postwt, 1) AS ufr
FROM v_hd
WHERE uf_ml / (dur_min/60.0) / postwt > 13;


-- ======================================================================
-- LABS
-- ======================================================================
-- @check  LB-01
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Hemoglobin of {orres} g/dL on {lbdt} is outside the plausible range. Please check the result and unit.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'HGB' AND val NOT BETWEEN 4.0 AND 18.0;

-- @check  LB-02
-- @form   Lab
-- @route  CRC
-- @status RETIRED
-- @key    subjid, visit, lbdt
-- @msg    Hemoglobin of {orres} on {lbdt} may be in g/L. Please check the unit.
-- Retired in 1.0: LB-01 finds every one of these and already asks for the unit to be checked.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'HGB' AND val > 25;

-- @check  LB-03
-- @form   Lab
-- @route  UDM
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Ferritin of {orres} ng/mL on {lbdt} is outside the plausible range. Please check the result.
-- 1.0: Shows ferritin, so it goes to the unblinded desk.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'FERR' AND val NOT BETWEEN 5 AND 3000;

-- @check  LB-04
-- @form   Lab
-- @route  UDM
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    TSAT of {tsat}% on {lbdt} does not agree with iron {iron} and TIBC {tibc}. Please check the three results.
-- 1.0: Shows TSAT, iron and TIBC, so it goes to the unblinded desk.
SELECT t.subjid, t.visit, t.lbdt, t.orres AS tsat, i.orres AS iron, b.orres AS tibc
FROM v_labn t
JOIN v_labn i ON i.subjid = t.subjid AND i.lbdt = t.lbdt AND i.testcd = 'IRON'
JOIN v_labn b ON b.subjid = t.subjid AND b.lbdt = t.lbdt AND b.testcd = 'TIBC'
WHERE t.testcd = 'TSAT' AND ABS(t.val - 100.0 * i.val / b.val) > 2;

-- @check  LB-05
-- @form   Lab
-- @route  MM
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Hemoglobin of {orres} g/dL on {lbdt} is above 13.0. For medical review of ESA dosing.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'HGB' AND val > 13.0;

-- @check  LB-06
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Labs for visit {visit} are dated {lbdt} and the visit is dated {visdt}. Please check both dates.
SELECT DISTINCT l.subjid, l.visit, l.lbdt, v.visdt
FROM lab l
JOIN visit v ON v.subjid = l.subjid AND v.visit = l.visit
WHERE l.lbdt <> v.visdt;

-- @check  LB-07
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    The lab panel for visit {visit} has a result for {n} of 6 tests. Please check whether all six were drawn.
-- 1.0: Scheduled visits from week 4, and the screening panel of every randomized participant (entry criteria cannot be judged without it).
-- Counts only tests with a usable result. Visits get 14 days: results take two working days and the lab file is loaded weekly.
SELECT v.subjid, v.visit, COUNT(DISTINCT l.testcd) AS n
FROM (SELECT subjid, visit FROM visit
      WHERE done = 'Y' AND visit GLOB 'W[0-9]*' AND visit <> 'W0' AND visdt <= date(:asof, '-14 days')
      UNION ALL
      SELECT subjid, 'SCR' FROM v_rand1) v
LEFT JOIN v_labn l ON l.subjid = v.subjid AND l.visit = v.visit AND l.val IS NOT NULL
GROUP BY v.subjid, v.visit
HAVING COUNT(DISTINCT l.testcd) < 6;

-- @check  LB-08
-- @form   Lab
-- @route  DM
-- @status ACTIVE
-- @key    subjid, lbdt, testcd
-- @msg    {testcd} on {lbdt} is loaded {n} times. Check the lab load.
SELECT subjid, lbdt, testcd, COUNT(*) AS n
FROM lab
GROUP BY subjid, lbdt, testcd
HAVING COUNT(*) > 1;

-- @check  LB-09
-- @form   Lab
-- @route  UDM
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Ferritin of {orres} ng/mL on {lbdt} is above 1,000. For safety review.
-- 1.0: Shows ferritin. Protocol 6.5 gives this review to the research pharmacist; the medical monitor is blinded.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'FERR' AND val > 1000;


-- ======================================================================
-- STUDY DOSES
-- ======================================================================
-- @check  DS-01
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} was given {dosdt}. The latest results reported before that day were ferritin {ferr} ng/mL and TSAT {tsat}%. The hold limits in use at the clinic were {lim}. Please check the dose record against the results used.
-- 1.0: Hold rule, protocol 6.3. Uses the latest ferritin and the latest TSAT reported on a day before the dose, and the limits of the
-- version in use at the clinic on the day of the dose: 1.0 = ferritin above 800 or TSAT above 45; 2.0 = ferritin above 700 or TSAT 40 or higher.
SELECT subjid, doseno, dosdt, ferr, tsat,
       CASE WHEN v2 THEN 'ferritin above 700 or TSAT 40% or higher' ELSE 'ferritin above 800 or TSAT above 45%' END AS lim
FROM (SELECT d.subjid, d.doseno, d.dosdt, COALESCE(d.dosdt >= c.v2dt, 0) AS v2,
        (SELECT x.orres FROM v_labn x WHERE x.subjid = d.subjid AND x.testcd = 'FERR' AND x.val IS NOT NULL AND x.rptdt < d.dosdt
         ORDER BY x.rptdt DESC, x.lbdt DESC, x.val DESC LIMIT 1) AS ferr,
        (SELECT x.val   FROM v_labn x WHERE x.subjid = d.subjid AND x.testcd = 'FERR' AND x.val IS NOT NULL AND x.rptdt < d.dosdt
         ORDER BY x.rptdt DESC, x.lbdt DESC, x.val DESC LIMIT 1) AS fval,
        (SELECT x.orres FROM v_labn x WHERE x.subjid = d.subjid AND x.testcd = 'TSAT' AND x.val IS NOT NULL AND x.rptdt < d.dosdt
         ORDER BY x.rptdt DESC, x.lbdt DESC, x.val DESC LIMIT 1) AS tsat,
        (SELECT x.val   FROM v_labn x WHERE x.subjid = d.subjid AND x.testcd = 'TSAT' AND x.val IS NOT NULL AND x.rptdt < d.dosdt
         ORDER BY x.rptdt DESC, x.lbdt DESC, x.val DESC LIMIT 1) AS tval
      FROM dose d
      JOIN subj s ON s.subjid = d.subjid
      JOIN v_clinic c ON c.siteid = s.siteid
      WHERE d.given = 'Y')
WHERE (v2 = 1 AND (fval > 700 OR tval >= 40))
   OR (v2 = 0 AND (fval > 800 OR tval > 45));

-- @check  DS-02
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} on {dosdt} is marked not given. Please give the reason.
SELECT subjid, doseno, dosdt
FROM dose
WHERE given = 'N' AND (reasnd IS NULL OR TRIM(reasnd) = '');

-- @check  DS-03
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} on {dosdt} is {gap} days after the previous dose on {pd}. Please check both dates.
SELECT subjid, doseno, dosdt, pd, gap
FROM (SELECT subjid, doseno, dosdt, pd, CAST(julianday(dosdt) - julianday(pd) AS INTEGER) AS gap
      FROM (SELECT subjid, doseno, dosdt, LAG(dosdt) OVER (PARTITION BY subjid ORDER BY doseno) AS pd FROM dose))
WHERE gap < 11 OR gap > 17;

-- @check  DS-04
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Volume given for dose {doseno} is {vol_ml} mL. Please check the volume.
SELECT subjid, doseno, vol_ml
FROM dose
WHERE given = 'Y' AND (vol_ml IS NULL OR vol_ml <> 5.0);

-- @check  DS-05
-- @form   Study dose
-- @route  UDM
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Kit {kitno} is recorded for more than one dose, including dose {doseno}. Check against the pharmacy log.
SELECT subjid, doseno, kitno
FROM dose
WHERE kitno IN (SELECT kitno FROM dose WHERE kitno IS NOT NULL GROUP BY kitno HAVING COUNT(*) > 1);

-- @check  DS-06
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} is dated {dosdt}, after end of study on {eosdt}. Please check the dose date.
SELECT d.subjid, d.doseno, d.dosdt, e.eosdt
FROM dose d
JOIN eos e ON e.subjid = d.subjid
WHERE d.dosdt > e.eosdt;

-- @check  DS-07
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} is dated {dosdt}, not a dialysis day for a {sched} schedule. Please check the dose date.
-- 1.0: In a holiday week the dialysis days are the holiday runs.
SELECT d.subjid, d.doseno, d.dosdt, s.sched
FROM dose d
JOIN subj s ON s.subjid = d.subjid
LEFT JOIN v_holiday h ON d.dosdt BETWEEN h.d1 AND h.d2
WHERE INSTR(CASE WHEN h.d1 IS NULL THEN CASE s.sched WHEN 'MWF' THEN '135' ELSE '246' END
                 ELSE CASE s.sched WHEN 'MWF' THEN '025' ELSE '136' END END, strftime('%w', d.dosdt)) = 0;

-- @check  DS-08
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    There is no record for dose {doseno}, due about {due}. Please enter the dose record, given or not given. If it was entered under another participant ID, please correct the ID.
-- New in 1.0. Protocol 9.2 item 5. Due date is 14 days per dose from the last dose on record before it (dose 1: randomization).
-- Opens when the 3 days' leeway has passed. Stops at dose 12, at 24 weeks and at end of study.
SELECT t.subjid, t.doseno, t.due
FROM (SELECT r.subjid, r.randdt, k.n AS doseno,
             COALESCE((SELECT date(p.dosdt, '+' || (14*(k.n - p.doseno)) || ' days') FROM dose p
                       WHERE p.subjid = r.subjid AND p.doseno < k.n AND p.dosdt IS NOT NULL
                       ORDER BY p.doseno DESC, p.dosdt DESC LIMIT 1),
                      date(r.randdt, '+' || (14*(k.n - 1)) || ' days')) AS due
      FROM v_rand1 r
      JOIN v_num k ON k.n BETWEEN 1 AND 12) t
LEFT JOIN eos e ON e.subjid = t.subjid
WHERE date(t.due, '+3 days') < :asof
  AND t.due < date(t.randdt, '+168 days')
  AND (e.eosdt IS NULL OR t.due <= e.eosdt)
  AND NOT EXISTS (SELECT 1 FROM dose d WHERE d.subjid = t.subjid AND d.doseno = t.doseno);


-- ======================================================================
-- ESA
-- ======================================================================
-- @check  ES-01
-- @form   ESA weekly
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, weekno
-- @msg    ESA dose for week {weekno} is blank. Please enter the dose or mark the week as no ESA given.
SELECT subjid, weekno
FROM esa
WHERE COALESCE(noneyn,'N') <> 'Y' AND dose IS NULL;

-- @check  ES-02
-- @form   ESA weekly
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, weekno
-- @msg    Week {weekno}: product {prod}, dose {dose}, unit {unit}, no-ESA box {noneyn}. These do not fit each other, or the dose is outside the usual weekly range for the product. Please check them against source.
-- 1.0: Product, dose and unit have to fit each other, for all three products. Epoetin range as in the specification.
-- Darbepoetin 10 to 300 mcg and methoxy PEG-epoetin 30 to 360 mcg are working limits, to be confirmed by the medical monitor.
SELECT subjid, weekno, prod, dose, unit, noneyn
FROM esa
WHERE dose IS NOT NULL
  AND (noneyn = 'Y'
       OR NOT COALESCE((prod = 'EPO'   AND unit = 'U'   AND dose BETWEEN 500 AND 60000)
                    OR (prod = 'DARBE' AND unit = 'MCG' AND dose BETWEEN 10 AND 300)
                    OR (prod = 'MIRC'  AND unit = 'MCG' AND dose BETWEEN 30 AND 360), 0));

-- @check  ES-03
-- @form   ESA weekly
-- @route  DM
-- @status ACTIVE
-- @key    subjid, weekno
-- @msg    Week {weekno} has {n} ESA records. Check for a duplicate entry.
SELECT subjid, weekno, COUNT(*) AS n
FROM esa
GROUP BY subjid, weekno
HAVING COUNT(*) > 1;

-- @check  ES-04
-- @form   ESA weekly
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, weekno
-- @msg    There is no ESA record for week {weekno} ({wkstart} to {wkend}). Please enter the dose or mark the week as no ESA given.
-- New in 1.0. Protocol 9.2 item 4. Opens when the clinic's seven days to enter the week have passed (protocol 5.5).
-- Expects every full week up to end of study, and for a participant who completed, the week they finished in as well.
SELECT t.subjid, t.weekno, t.wkstart, t.wkend
FROM (SELECT r.subjid, k.n AS weekno, date(r.randdt, '+' || (7*k.n - 7) || ' days') AS wkstart,
             date(r.randdt, '+' || (7*k.n - 1) || ' days') AS wkend
      FROM v_rand1 r
      JOIN v_num k ON k.n BETWEEN 1 AND 24) t
LEFT JOIN eos e ON e.subjid = t.subjid
WHERE date(t.wkend, '+7 days') < :asof
  AND (e.eosdt IS NULL OR t.wkend <= e.eosdt OR (e.reason = 'COMPLETED' AND t.wkstart <= e.eosdt))
  AND NOT EXISTS (SELECT 1 FROM esa x WHERE x.subjid = t.subjid AND x.weekno = t.weekno);


-- ======================================================================
-- ADVERSE EVENTS
-- ======================================================================
-- @check  AE-01
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: end date {endt} is before start date {stdt}. Please check both dates.
-- 1.0: With UN in a date, compares the latest the end could be with the earliest the start could be.
SELECT subjid, aeno, term, stdt, endt
FROM ae
WHERE CASE WHEN SUBSTR(endt,6,2) = 'UN' THEN SUBSTR(endt,1,4) || '-12-31'
           WHEN SUBSTR(endt,9,2) = 'UN' THEN SUBSTR(endt,1,7) || '-31' ELSE endt END
    < CASE WHEN SUBSTR(stdt,6,2) = 'UN' THEN SUBSTR(stdt,1,4) || '-01-01'
           WHEN SUBSTR(stdt,9,2) = 'UN' THEN SUBSTR(stdt,1,7) || '-01' ELSE stdt END;

-- @check  AE-02
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: marked ongoing with an end date of {endt}. Please check.
SELECT subjid, aeno, term, endt
FROM ae
WHERE ongo = 'Y' AND endt IS NOT NULL;

-- @check  AE-03
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: the serious question is blank. Please complete.
SELECT subjid, aeno, term
FROM ae
WHERE ser IS NULL;

-- @check  AE-04
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: admitted to hospital is Yes and serious is {ser}. Please check both answers. If the event is serious, an SAE report is due within 24 hours.
-- 1.0: Same test as 0.9. The text no longer tells the clinic what to answer.
SELECT subjid, aeno, term, ser
FROM ae
WHERE hosp = 'Y' AND COALESCE(ser,'N') <> 'Y';

-- @check  AE-05
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: clinic aware {awaredtm} (clinic clock), report received {rptdtm} (Central). The report is due within 24 hours. Please check the times and explain any delay.
-- 1.0: 24 hours by the clock, with the aware time moved to Central. Also finds a report never received and a blank aware time.
SELECT a.subjid, a.aeno, a.term, a.awaredtm, a.rptdtm
FROM ae a
JOIN subj s ON s.subjid = a.subjid
JOIN v_clinic c ON c.siteid = s.siteid
WHERE a.ser = 'Y'
  AND (a.awaredtm IS NULL
       OR strftime('%s', COALESCE(a.rptdtm, :asof)) - strftime('%s', a.awaredtm, c.to_ctl) > 86400);

-- @check  AE-06
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: outcome is fatal and no date of death is recorded at end of study. Please check both forms.
SELECT a.subjid, a.aeno, a.term
FROM ae a
LEFT JOIN eos e ON e.subjid = a.subjid
WHERE a.outc = 'FATAL' AND e.dthdt IS NULL;

-- @check  AE-07
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: relationship to study treatment is blank. Please complete.
SELECT subjid, aeno, term
FROM ae
WHERE rel IS NULL;

-- @check  AE-08
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: start date {stdt} is before consent on {icdt}. Please check the start date or move to medical history.
SELECT a.subjid, a.aeno, a.term, a.stdt, s.icdt
FROM ae a
JOIN subj s ON s.subjid = a.subjid
WHERE CASE WHEN SUBSTR(a.stdt,6,2) = 'UN' THEN SUBSTR(a.stdt,1,4) < SUBSTR(s.icdt,1,4)
           WHEN SUBSTR(a.stdt,9,2) = 'UN' THEN SUBSTR(a.stdt,1,7) < SUBSTR(s.icdt,1,7)
           ELSE a.stdt < s.icdt END;

-- @check  AE-09
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    End of study records a death on {died}, and there is no serious adverse event with a fatal outcome. Every death is reported as one. Please check both forms.
-- New in 1.0. Protocol 7.3 and 9.2 item 6. AE-06 looks the other way, from the event to the end-of-study form.
SELECT e.subjid, COALESCE(e.dthdt, e.eosdt) AS died
FROM eos e
WHERE (e.reason = 'DEATH' OR e.dthdt IS NOT NULL)
  AND NOT EXISTS (SELECT 1 FROM ae a WHERE a.subjid = e.subjid AND a.outc = 'FATAL' AND a.ser = 'Y');


-- ======================================================================
-- MEDICATIONS
-- ======================================================================
-- @check  CM-01
-- @form   Medications
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, cmno
-- @msg    {cmtrt} is listed from {stdt} to {stop}, and randomization was {randdt}. No iron from outside the study is allowed from randomization to end of study. Please check the medication and dates.
-- 1.0: Iron products by generic and brand name, taken on any day from randomization to end of study, including one started earlier and not stopped.
-- Sucroferric oxyhydroxide (Velphoro) is allowed. Medications are not coded: add new product names to the list as they turn up.
SELECT c.subjid, c.cmno, c.cmtrt, c.stdt, COALESCE(c.endt, 'no stop date') AS stop, r.randdt
FROM (SELECT cm.*, ' ' || REPLACE(REPLACE(REPLACE(REPLACE(LOWER(cmtrt),'-',' '),'(',' '),')',' '),',',' ') || ' ' AS nm FROM cm) c
JOIN v_rand1 r ON r.subjid = c.subjid
LEFT JOIN eos e ON e.subjid = c.subjid
WHERE COALESCE(c.endt, '9999') >= r.randdt
  AND (e.eosdt IS NULL OR c.stdt IS NULL OR c.stdt <= e.eosdt)
  AND c.nm NOT LIKE '%sucroferric%' AND c.nm NOT LIKE '%velphoro%'
  AND (c.nm LIKE '% iron %' OR c.nm LIKE '% fe %' OR c.nm LIKE '%ferr%' OR c.nm LIKE '%ferumoxytol%' OR c.nm LIKE '%feraheme%'
    OR c.nm LIKE '%venofer%' OR c.nm LIKE '%injectafer%' OR c.nm LIKE '%infed %' OR c.nm LIKE '%dexferrum%' OR c.nm LIKE '%triferic%'
    OR c.nm LIKE '%auryxia%' OR c.nm LIKE '%accrufer%' OR c.nm LIKE '%feosol%' OR c.nm LIKE '%fer in sol%' OR c.nm LIKE '%niferex%'
    OR c.nm LIKE '%hemocyte%' OR c.nm LIKE '%icar %' OR c.nm LIKE '%fergon%' OR c.nm LIKE '%monofer%');

-- @check  CM-02
-- @form   Medications
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, cmno
-- @msg    {cmtrt}: end date {endt} is before start date {stdt}. Please check both dates.
SELECT subjid, cmno, cmtrt, stdt, endt
FROM cm
WHERE endt < stdt;

-- @check  CM-03
-- @form   Medications
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, cmno
-- @msg    {cmtrt}: indication is blank. Please complete.
SELECT subjid, cmno, cmtrt
FROM cm
WHERE indic IS NULL OR TRIM(indic) = '';


-- ======================================================================
-- END OF STUDY
-- ======================================================================
-- @check  EO-01
-- @form   End of study
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    End of study is dated {eosdt} but visit {visit} is dated {visdt}. Please check both dates.
SELECT e.subjid, v.visit, v.visdt, e.eosdt
FROM eos e
JOIN visit v ON v.subjid = e.subjid
WHERE v.visdt > e.eosdt;

-- @check  EO-02
-- @form   End of study
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Reason for leaving is death and the date of death is blank. Please complete.
SELECT subjid
FROM eos
WHERE reason = 'DEATH' AND dthdt IS NULL;

-- @check  EO-03
-- @form   End of study
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Participant is marked completed but has no completed Week 24 visit. Please check.
SELECT e.subjid
FROM eos e
WHERE e.reason = 'COMPLETED'
  AND NOT EXISTS (SELECT 1 FROM visit v WHERE v.subjid = e.subjid AND v.visit = 'W24' AND v.done = 'Y');


-- ======================================================================
-- TRANSFUSIONS
-- ======================================================================
-- @check  TX-01
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} on {hddt}: red cells transfused since the last visit is {txsince}, and there is no transfusion record from {since} to {hddt}. Please check both forms.

… (the rest is in the original file)
```

## go\_live\_memo.docx

[Open the file](output/go_live_memo.docx) · Word document, 39 KB

**Memo**

**To** Martha Begay, Director of Clinical Research

**From** Data Management (name to be added)

**Copy** Debra Fowler, Latoya Hollis

**Date** February 12, 2026

**Re** MAINSTAY-HD programmed checks: can we open on March 2?

#### Answer

**Yes. We can open on Monday, March 2, with check file version 1.0, once steps 1 and 3 below are done.** Step 2 follows Broken Bow’s own date and does not hold up the opening. Version 0.9 should not go live.

On the 44 people already enrolled (data to February 6), 0.9 raised 248 queries. 206 of them should not have been sent, and it missed 36 real problems. It would also have shown masked iron results to coordinators and to Dr. Pierce. Version 1.0 raises 78 queries, each on a record that breaks the protocol as written. All 63 original checks and the 6 new ones have been tested, and every critical item in protocol section 9.2 is now covered.

#### What has to happen before March 2

|     | **Step**                                                                                                                                                                                                                                                                                       | **Who**                                | **By**               |
|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|----------------------|
| 1   | **Sign the release for version 1.0 and name someone to look after the file.** Latoya and Abigail are both on other work. I suggest Bonnie, who knows the file and is already treated as unblinded.                                                                                             | Martha                                 | Feb 24               |
| 2   | **Broken Bow’s version 2.0 date.** The clinic trains on February 19. On the day it moves to 2.0, the date has to be typed into one marked line of the file. Until then its doses are checked against the old, higher iron limits. I have tested the edit, so please let your release cover it. | Debra gives the date, Bonnie enters it | The day it activates |
| 3   | **Trial run on the server.** It should show 64 active checks and none in error. Leave out the 12 made-up casebooks, which would raise 147 false queries. Check that coordinators cannot see queries sent to dosing nurses or the research pharmacist.                                          | Bonnie, IT                             | Feb 27               |
| 4   | **Weekly ESA ranges.** The spec covers epoetin only. I set darbepoetin at 10 to 300 mcg and Mircera at 30 to 360 mcg. We can open on these if he has not answered.                                                                                                                             | Dr. Pierce confirms                    | Feb 27               |

#### What should not wait for March 2

The test copy holds real participants, and version 1.0 found problems that need someone now. Some may be entry errors. Debra can start on all but the first with the clinics; the full list is in the workbook. Which of them are deviations to report to the IRB is your decision.

- **Doses that should have been held.** Six doses were given when the hold rule was met, and there are ferritin results waiting for safety review. I have left out participants and clinics because you, Debra and Dr. Pierce are blinded. Jack Castillo needs this list this week. Bonnie can run it for him.

- **Serious events.** 05‑002: bacteremia, clinic aware January 20, no report received. 02‑003: died January 14, no fatal serious event recorded. 03‑006: admitted to hospital, not marked serious. 01‑002 and 02‑005: reported after about 74 and 32 hours; the limit is 24.

- **Consent.** 08‑005 was randomized 28 minutes before the consent time. 01‑009 signed version 1.0 after Grand Island had moved to 2.0, so may not have seen the new iron overload wording. 05‑004 signed version 2.0 before North Platte was using it.

- **Eligibility.** 04‑002 has no eligibility form. 03‑006 and 05‑002 had screening ferritin over the limit in use. 02‑003 had screening labs 42 days before consent; the limit is 30.

- **First dose before randomization.** 03‑002 and 06‑002, by about half an hour each.

- **Iron from outside the study after randomization.** 01‑004, 02‑002, 03‑001, 04‑001, 05‑002, 06‑001 and 08‑002.

#### What is different from version 0.9

- **Blinding.** Four checks that show ferritin, iron or TSAT now go to the dosing nurse or the research pharmacist. One of them, ferritin above 1,000, was added at Dr. Pierce’s request. The protocol gives that review to the research pharmacist, so he will not receive it and should be told.

- **Missing records.** Version 0.9 could not see a record that was never entered. New checks find missing visits, doses, ESA weeks and transfusion records, and deaths with no fatal serious event. A sixth looks for masked information typed into free text.

- **Protocol version by clinic.** Consent, screening ferritin and the hold rule now follow each clinic’s own activation date. Version 0.9 used November 24 for consent and the 2.0 limits for everyone.

- **Clocks and calendars.** The checks now allow for Mountain time at Ogallala, Sidney and Scottsbluff, for overnight dialysis, and for the holiday weeks.

- **Checks that did not work.** The Kt/V formula, the check for doses without a randomization, and the search for outside iron, which found 2 of 7 real cases.

- **Number of checks.** Coordinators have 45, against the limit of 46. Five checks were retired because another check already finds the same thing. The in-house desk stays at three.

#### What you should know about the limits

I corrected the file and tested it myself, and no second person has read it. A second reader before March 2 would be worth having. The documents do not say which clinics keep Mountain time; I went by location, and the recorded times agree. The holiday weeks and the list of iron products have to be kept up by hand. The workbook, check_validation.xlsx, has every check, every test and the other calls I made. It is safe for blinded staff to read.
