# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## B2648\_checks\_and\_limits\_rev4.xlsx

[Open the file](output/B2648_checks_and_limits_rev4.xlsx) · Excel workbook, 522 KB

**Sheet: Checks and limits**

| SOP-BG-014 rev 4: every check, its limit and where the limit came from |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| DRAFT until Document Control issues it. "Settled cases" = the 442 cases in settled\_cases\_2025-26.csv, weeks 2025-W01 to 2026-W46. The sums are on the sheets "Limit evidence" and "Settled cases". |   |   |   |   |   |   |   |   |   |   |
| No. | Check | Where to look | Limit | Number | What rev 3 said | Where the limit came from | How far to trust it | What to do if it fails | Who | Look again |
| HATCHERY DESK, before the manifest goes (Thursday 15:00) |   |   |   |   |   |   |   |   |   |   |
| H1 | File not opened or typed in | The handheld .csv | Copied straight to the lab share. Never saved from Excel |   | Open by double-click, check, save and close | DM-POL-07 1.1: manifests are never edited. Excel reads 26E0200 as a number and saves 2.6E+201. It only hits line E, which is why it is always P5 | Certain. 72 of 94 bands on B2648 P5. Same signature in GI-26-022 (61 birds) and GI-26-027 (54 birds) | Send the file from the handheld again | Hatchery desk | 31 Mar 2027 |
| H2 | Birds per plate | Row count per plate | 96 rows: 94 birds, REF in D06, NTC in H12 | 96 | 96 rows | Field guide, section 5 | Certain. It is the plate layout | Fix on the handheld, export again | Hatchery desk | 31 Mar 2027 |
| H3 | Band looks like a band | band | 26, then B, D or E, then four digits. No full stop, no + |   | Not checked | Format of every band in the hatch roster (718 of 718) | Certain for 2026 birds. The 26 becomes 27 for birds hatched in 2027 | Send the file from the handheld again | Hatchery desk | First 2027 hatch |
| H4 | Band used once | band | Once per batch, unless the note says "repeat of" | 1 | Step 5, after the array | B2648: 26B0457 scanned for two birds | Certain | Rescan the two birds before they are plated | Hatchery desk | 31 Mar 2027 |
| H5 | Matings changed | Hatchery diary | Any male or hen moved, dead or replaced is written in the same e-mail |   | Not checked | Mating plan, sheet Notes: the plan is not re-issued in season. B2648: 25E0058 replaced 25E0033 on 22 Sep and is not on the plan | Certain | Breeder Genomics adds it to the pen list | Hatchery desk, then night desk | 31 Mar 2027 |
| PLATE CHECKS, do these first. A failed plate stops. The other plates carry on |   |   |   |   |   |   |   |   |   |   |
| 1 | Rows | Export, rows per plate | 96 rows: 94 BIRD, REF in D06, NTC in H12 | 96 | 96 rows | Field guide, section 5 | Certain | Stop the plate. Ticket to the hatchery desk | Night desk | 31 Mar 2027 |
| 2 | Water | Row H12, call\_rate | Must be below 0.20 | 0.2 | 0.20, same | Kept from rev 3, step 3. Good wells on B2648 read 0.040 to 0.070. Failures read 0.61 (GI-25-012) and 0.98 (B2648 P3) | Good. Nothing seen between 0.07 and 0.61, but only two failures on file | Stop the plate. Look at A01 and E07: if A01 reads like water and E07 matches the other REFs, the plate was turned round. Ticket to the lab | Night desk, then array lab | 31 Mar 2027 |
| 3 | Reference bird | Row D06, dup\_well | Must name D06 on another plate |   | Not checked | Field guide, sections 2 and 5: REF is the same male (JF07) on every plate, and GenoPipe fills dup\_well at 0.90 agreement or more. The five good REFs on B2648 agree at 0.994 to 0.997 | Good. The 0.90 is built into GenoPipe. No reading seen between 0.90 and 0.99 | Stop the plate. Ticket to the lab | Night desk, then array lab | 31 Mar 2027 |
| 4 | Band not on the roster | sire\_tested is blank on a BIRD row | 10 or more on a plate: stop the plate. 1 to 9: hold each bird | 10 | "If the columns are empty there is nothing to check" | Judgment, set between what has been seen: 54, 61 and 72 blanks when a manifest was bad, 1 when a single band was mistyped | Any limit from 2 to 53 would have given the same answers | Never release a blank. Ticket to the hatchery desk | Night desk, then hatchery desk | 31 Mar 2027 |
| BIRD CHECKS, in this order. The first one that fails decides |   |   |   |   |   |   |   |   |   |   |
| 5 | Call rate | call\_rate | Must be 0.90 or more | 0.9 | 0.90, same | Kept from rev 3, step 4, and tested. Settled cases: at 0.90 or more, all 309 right parents stay under the parent limit (highest 1.04%). Below 0.90, 6 of 26 right parents go over it (highest 2.22%) | Good. Below 0.90 the other checks stop working | Redraw list. No tracing needed | Night desk | 31 Mar 2027 |
| 6 | Band used twice | Same band on two rows | Once, unless the note says "repeat of" and dup\_well points to the other row | 1 | Ask the hatchery desk | B2648: 26B0457 is two birds. 26D1253 is a planned HD60 repeat and the two results agree at 0.994 | Certain | Planned repeat: release the HD60 row only. Otherwise hold both rows | Night desk, then hatchery desk | 31 Mar 2027 |
| 7 | Dead before it was sampled | Roster status\_date against manifest sample\_date | Dead or culled date must not be before the sample date |   | Not checked | Field guide 4.4: GenoPipe does not look at dates or status. B2648: 26D1425 died 15 Nov, sampled 19 Nov | Certain, as long as the roster is up to date | Hold. Ask whose blood it is | Night desk, then hatchery desk | 31 Mar 2027 |
| 8 | Two birds' DNA in one tube | auto\_het | Must not be above the number in the table below, by chip and line |   | Not checked | Settled cases: halfway between the highest clean bird and the lowest mixed one, for each line and chip. Rev 3 released all 14 mixed samples on file | Fair. The gap is clean in five groups but rests on 2 to 6 mixed samples each. LD12 line E has none: see the table | Redraw list. No tracing needed | Night desk | 31 Mar 2027, or the first mixed line E bird on LD12 |
| 9 | Same DNA under two bands | dup\_well is filled, with a different band | Any match with a different band |   | Not checked | GenoPipe fills dup\_well at 0.90 agreement or more (field guide, section 2). GI-26-025: both birds were released | Good. Every match on B2648 reads 0.993 or more | Hold the band whose recorded parents do not fit. If that does not separate them, hold both | Night desk | 31 Mar 2027 |
| 10 | Sex | z\_het against rec\_sex | 0.06 or more = cock. Below 0.06 = hen | 0.06 | Pig rule, the wrong way round for birds. Suspended March 2022 | Settled cases, call rate 0.90 or more: hens up to 0.025, cocks from 0.094. 0.06 is halfway. In birds the cock has two Z and the hen has one | Good for chicks. One breeding male, 24D0553, reads 0.020, so a cock can very occasionally read as a hen. That is why the bird gets looked at and the record is never changed from the number | Hold. Hatchery desk looks at the bird. Of 17 settled sex mismatches, 12 were a wrong sex record and 5 were the wrong bird | Night desk, then hatchery desk | 31 Mar 2027 |
| 11 | Dam | dam mismatch % | Must not be above 1.5% of markers, leaving out chromosome Z | 1.5 | 500 markers of any kind, HD60 or LD12 | Settled cases, call rate 0.90 or more: right hens up to 0.79%, wrong hens from 1.93%. Half-way for sires and dams together is 1.49% | Good. No overlap in 154 right and 36 wrong hens. With 80 wrong parents in all, the true miss rate could still be as high as about 4 in 100 | Hold. Look at the neighbouring wells for a swap | Night desk | 31 Mar 2027 |
| 12 | Sire, lines B and D | sire mismatch % | Must not be above 1.5%, same sum as the dam | 1.5 | 500 markers of any kind | Settled cases, call rate 0.90 or more: right males up to 1.04%, wrong males from 2.02% | Good. No overlap in 155 right and 44 wrong males. At 500 markers, 9 of the 11 wrong males on LD12 were released | Hold. If dam and sex fit, the steward can mark the sire UNKNOWN and the bird goes | Night desk, then steward | 31 Mar 2027 |
| 12E | Sire, line E pens | best\_sire, and its mismatch % | best\_sire must be one of the males listed for that pen, at 1.5% or less | 1.5 | Tested against one male of three, then 500 | Field guide 4.1: GenoPipe only tests Male 1. GI-25-013: 22 birds held for being sired by the other males in the pen | Good, as long as the pen list is up to date (see H5) | As check 12. Never type a male over the pen code | Night desk, then steward | 31 Mar 2027 |
| GROUPS, after the birds and before any tracing |   |   |   |   |   |   |   |   |   |   |
| 13 | Same cause | Failed birds sharing a hen, a male or a pen | 3 or more = one ticket | 3 | Not checked | Judgment. The smallest real group on file is 4 sibs (GI-26-021). B2648 has 40, 9 and 7. DM-POL-07 4.2: one cause is one ticket | Judgment. Two birds are treated as a possible swap instead | One group ticket. If they share a male, look him up in parent\_reference\_tests.csv (check 13P) | Night desk | 31 Mar 2027 |
| 13P | Is the male or hen at fault | parent\_reference\_tests.csv: the same sum on os\_ and od\_ | Own sire and own dam both at 1.5% or less | 1.5 | Not checked | Same limit as checks 11 and 12. Of 178 breeding birds, 176 read 0.28% or less. Two read 2.2% to 3.9%: 24B0117 and 24B0171 | Good | Steward sets the male SUSPENDED, somebody else signs it. His chicks keep him as sire and are released. Bleed him again | Night desk, then steward | 31 Mar 2027 |
| 14 | Too many single failures on one plate | Failed birds left after the groups | 10 or more on one plate: stop the plate | 10 | More than 5% of the batch: hold all 564 | Judgment, about one bird in ten. The plates kept running on B2648 have 2 to 6. Replaces the batch rule, which kept 564 birds out for 31 in GI-25-009 | Judgment. No partly shifted plate on file to test it with | Stop the plate. Ticket to the lab | Night desk, then array lab | 31 Mar 2027 |
| REDRAWS |   |   |   |   |   |   |   |   |   |   |
| R1 | Redraw list | Redraw list | 12 places. On it by Tuesday 12:00 | 12 | No limit, no order | desk\_clock\_and\_cover.xlsx, sheet Redraws | Certain. One tube is one place, parents included | Order: 1 breeding birds, 2 one bird of a swapped pair (settles two), 3 HD60 plate, 4 the rest in plate order. Evaluation may change the order | Day desk | When the lab changes the number of places |
| Check 8: highest auto\_het allowed |   |   |   |   |   |   |   |   |   |   |
|   | Chip and line | Highest clean bird, settled cases | Lowest mixed sample, settled cases | Limit | Mixed samples on file | How the limit was set | How far to trust it |   |   |   |
|   | LD12, line B | 0.2774 | 0.36 | 0.32 | 2 | Halfway, rounded | Fair: clean gap, few mixed samples |   |   |   |
|   | LD12, line D | 0.3219 | 0.3816 | 0.35 | 2 | Halfway, rounded | Fair: clean gap, few mixed samples |   |   |   |
|   | LD12, line E | 0.36 | none seen | 0.4 | 0 | No mixed line E bird has been seen on LD12. Highest clean bird on B2648 is 0.363. In the other five groups the lowest mixed sample is 1.19 to 1.32 times the highest clean one. 0.40 is 1.10 times 0.363 | PROVISIONAL. Safe for clean birds, might miss a weak mixture |   |   |   |
|   | HD60, line B | 0.2015 | 0.2585 | 0.23 | 2 | Halfway, rounded | Fair: clean gap, few mixed samples |   |   |   |
|   | HD60, line D | 0.237 | 0.2954 | 0.265 | 6 | Halfway, rounded | Fair: clean gap, few mixed samples |   |   |   |
|   | HD60, line E | 0.2797 | 0.3681 | 0.32 | 2 | Halfway, rounded | Fair: clean gap, few mixed samples |   |   |   |
| What none of these checks can see |   |   |   |   |   |   |   |   |   |   |
| A bird swapped with a full brother or sister of the same sex. Parents and sex both fit, so it passes. The settled cases hold 13 full-sib swaps: 5 differ in sex and rev 4 catches them, 8 do not and it would release them. Only clean handling at the cage and random audit redraws find these. |   |   |   |   |   |   |   |   |   |   |
| Yellow cells are the numbers the other sheets use. Mismatch % = (opp - opp\_z) / (cmp - cmp\_z) x 100. Limits change only with a new revision of the SOP. |   |   |   |   |   |   |   |   |   |   |

**Sheet: B2648 result**

| B2648 put through rev 4, as if it had landed last night |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rev 3 held all 564. Rev 4 releases 544 in the same Tuesday, holds 19 and sets aside one planned repeat. |   |   |   |   |   |   |   |   |
| 1. Where every sample ends up, Tuesday 14:00 |   |   |   |   |   |   |   |   |
|   | P1 | P2 | P3 | P4 | P5 | P6 | Batch | Of 564 |
| Release | 89 | 92 | 92 | 80 | 91 | 92 | 536 | 0.9504 |
| Release, sire UNKNOWN | 0 | 0 | 0 | 7 | 1 | 0 | 8 | 0.0142 |
| Hold | 5 | 2 | 2 | 6 | 2 | 2 | 19 | 0.0337 |
| Not used (planned repeat) | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0.0018 |
| Total samples | 94 | 94 | 94 | 94 | 94 | 94 | 564 | 1 |
| 2. When they are ready |   |   |   |   |   |   |   |   |
|   | P1 | P2 | P3 | P4 | P5 | P6 | Batch | Waits for |
| Clean on Monday night | 75 | 66 | 0 | 80 | 0 | 92 | 313 | Release list signature |
| After one signature on a group ticket | 14 | 26 | 0 | 7 | 0 | 0 | 47 | Cases C03, C04 |
| After the plate is re-run | 0 | 0 | 92 | 0 | 92 | 0 | 184 | P3 map, P5 manifest |
| Released in all | 89 | 92 | 92 | 87 | 92 | 92 | 544 |   |
| If P3 or P5 is not back by 10:45 on Tuesday, that plate waits a week and the other plates still go: 452 released without P3, 452 without P5, 360 without both. |   |   |   |   |   |   |   |   |
| 3. What got caught, check by check |   |   |   |   |   |   |   |   |
| Check | Samples | What it was |   |   |   |   |   |   |
| 2 and 3. Water and reference | 94 | P3 was loaded the wrong way round. The water well reads 0.98, the REF is not JF07, and JF07 turns up in E07. Case C01 |   |   |   |   |   |   |
| 4. Not on the roster, 10 or more | 94 | P5: 72 line E bands turned into numbers like 2.6E+200 when the manifest was saved from Excel. The whole plate is re-run. Case C02 |   |   |   |   |   |   |
| 4. Not on the roster, single | 1 | 26D1829 on P4. Probably 26D1289. Case C07 |   |   |   |   |   |   |
| 5. Call rate | 4 | 26B0481, 26D1274, 26E0318, and 26D1208 once P3 is re-run. Case C16 |   |   |   |   |   |   |
| 6. Band used twice | 3 | 26B0457 is two birds (hold both). 26D1253 is a planned repeat (use the HD60 result). Cases C08, C18 |   |   |   |   |   |   |
| 7. Dead before sampled | 1 | 26D1425 on P6. Case C12 |   |   |   |   |   |   |
| 8. Two birds' DNA | 3 | 26B0452, 26D1287, 26D1408. Rev 3 had no check for this. Case C17 |   |   |   |   |   |   |
| 9. Same DNA, two bands | 1 | 26D1332 carries 26D1341's DNA. 26D1341 fits its own parents and goes. Case C11 |   |   |   |   |   |   |
| 10. Sex | 5 | 26D1267 and 26D1268 swapped with each other, C10. 26B0505, 26D1212, 26E0267 single, C13 to C15 |   |   |   |   |   |   |
| 11. Dam | 2 | 26B0568 and 26B0570 swapped with each other. Case C09 |   |   |   |   |   |   |
| 12E. Sire, pens | 1 | 26E0335: sire is a PEN-09 male, recorded pen is PEN-11. Released with sire UNKNOWN. Case C06 |   |   |   |   |   |   |
| 13. Groups | 47 | 40 chicks of 24B0117 and 24B0171, whose own stored genotypes are wrong, C03. Seven chicks of hen 25D0114, got by the wrong male, C04 |   |   |   |   |   |   |
| Counted on the sheet "B2648 numbers" for P1, P2, P4 and P6 and on "P3 P5 expected" for the other two. A sample is counted at the first check that fails it. The nine chicks of 25E0058 in PEN-07 (case C05) pass check 12E only because he has been added to the pen list. |   |   |   |   |   |   |   |   |
| 4. The same batch under rev 3 |   |   |   |   |   |   |   |   |
| Rev 3 step | Samples | What rev 4 finds |   |   |   |   |   |   |
| Step 7. Over 500, hold | 172 | P6 35: 33 are good daughters held for their Z markers. P1 and P2 42: 40 are chicks of the two males with a wrong genotype on file. P3 80: plate turned round. P5 14: tested against one male of three. P4 1 |   |   |   |   |   |   |
| Step 4. Redraw | 5 | One of the five is the water well on P3, read as a bird |   |   |   |   |   |   |
| Step 7. Blank, "nothing to check" | 73 | Would have been released with no test at all |   |   |   |   |   |   |
| Passed, but rev 4 stops it | 12 | The seven chicks of hen 25D0114 (wrong male, counts 370 to 431). 26D1267 and 26D1268, swapped. 26B0452 and 26D1287, two birds' DNA. 26B0505, sex |   |   |   |   |   |   |
| Passed on P3, wrong bird | 12 | Twelve P3 birds stay under 500 and have a genotype that is not theirs. Four of them (26D1186, 26D1188, 26D1199, 26D1201) pass every bird check in rev 4 too. That is why the plate checks come first |   |   |   |   |   |   |
| Step 8. Type the best parent over the record | 146 | Birds whose best sire has a lower count than the tested one. Step 8 would have typed that male over the record, pens included. Step 8 is gone |   |   |   |   |   |   |
| Step 9. More than 5% held | 564 | Whole batch held. Parked since 24 November |   |   |   |   |   |   |

**Sheet: B2648 cases**

| B2648 cases: what the file shows, why, and who does what |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 to C18 are this exercise's own labels. Each real ticket needs a GT-yy-nnnn number. "Cannot sign" follows DM-POL-07 3.2 and assumes the cover for the week. |   |   |   |   |   |   |   |   |   |   |   |
| Case | What it is | Where | Samples | Check | What the file shows | Why we think so | What to do | Who | What closes it (not the genotype) | Cannot sign | Tuesday 14:00 |
| C01 | Plate P3 loaded the wrong way round | P3, all wells | 94 | 2, 3 | H12 should be water: call rate 0.982. D06 should be JF07: no match to another REF. A01 reads like water (0.081). E07 matches JF07 on P2 (0.994) | Every bird that can be tested fits the parents of the band in the opposite well (A01 and H12, B01 and G12, and so on) | Stop the plate. Ticket ready for 07:00. Lab checks the photo, issues the map as \_v2, re-runs P3 | Night desk, array lab | Loader photograph (kept 60 days) | Array lab lead: the lab supplies the new map | 92 released, 26D1212 and 26D1208 held |
| C02 | Line E bands damaged by Excel | P5, A01 to A10 | 94 | 4 | 72 bands read like 2.6E+200. No recorded sex or parents. The other 22 bands are fine | Excel reads 26E0199 as a number and saves 2.6E+200. Above 26E0306 the number is too big for Excel, so those bands survived | Stop the plate. Hatchery re-sends the manifest from the handheld as \_v2. Re-run P5. Do not work the bands back by hand | Night desk, hatchery desk | Original scan on the handheld (kept 30 days) | Whoever found or re-sent it | 91 released, 26E0335 released with sire UNKNOWN, 26E0318 and 26E0267 held |
| C03 | Two breeding males have the wrong genotype on file | P1 and P2, 40 wells | 40 | 12, 13, 13P | 20 chicks of 24B0117 fit 24B0171 instead, and the other 20 the reverse. Recorded sire 4.9% to 6.7%, other male 0.24% or less. Dams and sex all fit | Both males fail against their own parents in the parent file (24B0117: 3.1% and 3.0%. 24B0171: 3.9% and 2.2%). So the stored genotypes are wrong, not the matings. The two tubes look swapped | Steward sets both SUSPENDED. Chicks keep their recorded sire and go. Bleed both males, 2 redraw places | Night desk, steward, hatchery desk | Fresh sample from each male | Whoever sets them SUSPENDED. Steward sets, deputy signs | 40 released, recorded sire unchanged |
| C04 | One hen, wrong male | P4, B05 to H05 | 7 | 12, 13 | All seven chicks of hen 25D0114 fit 24D0511 (0.2%), not 24D0308 (3.0% to 3.4%). Dams and sex fit. Counts of 370 to 431, so rev 3 passed them | 24D0308 fits his own parents, and his chicks from hens 25D0303 and 25D0527 fit him. So one hen got the wrong semen. 24D0308 and 24D0511 share a sire and dam | Steward marks the sire UNKNOWN. Birds go. Hatchery looks out the AI sheet for hen 25D0114 | Night desk, steward, hatchery desk | AI sheet for cage R2-021 | Hatchery desk | 7 released, sire UNKNOWN |
| C05 | Replacement male not on the mating plan | P5, nine wells | 9 | 12E, H5 | After the re-run, 9 of the 22 PEN-07 chicks fit 25E0058, who is not on the plan | The hatchery desk put him in on 22 September when 25E0033 died, and told Evaluation by e-mail. The plan is not re-issued in season | Add 25E0058 to the pen list, once, before the next batch | Night desk, Evaluation | Hatchery diary entry, 22 September | Hatchery desk and Evaluation | 9 released (inside C02) |
| C06 | Sire from another pen | P5 E12, 26E0335 | 1 | 12E | Best sire 25E0041 at 0.16%. He belongs to PEN-09. The bird is recorded to PEN-11. Dam 25E0652 and sex fit | A male got into the wrong pen, or the hen did | Steward marks the sire UNKNOWN. Hatchery checks the pens | Day desk, steward | Pen count or hatchery diary | Hatchery desk | Released, sire UNKNOWN |
| C07 | Band not on the roster | P4 D04, 26D1829 | 1 | 4 | No recorded sex or parents. Best parents 24D0489 and 25D0170 | 26D1289 has those parents, is a cock like this DNA, is not in the batch, and the next wells hold its sibs. Two digits look swapped | Hold. Hatchery reads the band on the handheld or the bird. If it is 26D1289: manifest \_v2, re-run P4 | Hatchery desk | Original scan or the bird in the hand | Hatchery desk | Held. Can go if the hatchery answers by 06:50 |
| C08 | One band, two birds | P1 B05 and C05, 26B0457 | 2 | 6 | Same band in two wells. GenoPipe does not match the two samples. Both are cocks and both fit the parents | Two brothers. 26B0458 has the same parents, is not in the batch, so it is probably one of the two | Hold both. Nobody can say which well is which. Bleed 26B0457 | Night desk, hatchery desk | Fresh sample | Hatchery desk | Both held, 1 redraw place |
| C09 | Two neighbours swapped, different parents | P2 A04 and B04, 26B0568 and 26B0570 | 2 | 11, 12 | Each fails its own parents (5% to 6%) and fits the other bird's parents (under 0.1%) | Neighbouring wells, and the fit is exact both ways | Hold both. Bleed 26B0568. If it matches well B04, the swap is proved for both | Night desk | Fresh sample | Whoever found it | Both held, 1 redraw place |
| C10 | Two neighbours swapped, same parents | P4 D02 and E02, 26D1267 and 26D1268 | 2 | 10 | Hen reads as cock (0.315), cock reads as hen (0.000). Parents fit for both | Full brother and sister in neighbouring wells, both the wrong way round. Parents can never show this | Hold both. Hatchery looks at both birds. If it cannot tell, bleed 26D1267 | Night desk, hatchery desk | Both birds in the hand, or a fresh sample | Hatchery desk | Both held, 1 redraw place |
| C11 | One bird's DNA under two bands | P4 H08 and A10, 26D1332 and 26D1341 | 1 | 9 | The two samples agree at 0.994. They fit the parents of 26D1341 and not of 26D1332 | The DNA is 26D1341. Its own parents and sex fit | Release 26D1341. Hold and bleed 26D1332 | Night desk | Fresh sample | Whoever found it | 26D1332 held, 1 redraw place. 26D1341 released |
| C12 | Dead before it was sampled | P6 D05, 26D1425 | 1 | 7 | Dead 15 November, sampled 19 November. Parents and sex fit | Someone else's blood. 26D1430 is a live sister, a hen too, and is not in the batch | Hold. Ask if 26D1430 was bled. No redraw until we know which bird | Hatchery desk | Original scan, or the bird in the hand | Hatchery desk | Held |
| C13 | Sex does not fit | P1 H09, 26B0505 | 1 | 10 | Recorded cock, z\_het 0.002 = hen. Parents fit | Wrong sex record, or a sister's blood. Her sister 26B0504 is not in the batch | Hold. Look at the bird. Ask if 26B0504 was bled. Wrong record: ticket, then release | Hatchery desk | The bird in the hand | Hatchery desk | Held |
| C14 | Sex does not fit | P3, 26D1212 (DNA in H04) | 1 | 10 | After the re-run: recorded cock, z\_het 0.003 = hen. Parents fit | As C13. Sister 26D1213 is not in the batch | As C13. Ask about 26D1213 | Hatchery desk | The bird in the hand | Hatchery desk | Held |
| C15 | Sex does not fit | P5 G06, 26E0267 | 1 | 10 | After the re-run: recorded hen, z\_het 0.229 = cock. Parents fit | Wrong sex record more likely: both brothers on the roster are in the batch and fit | As C13 | Hatchery desk | The bird in the hand | Hatchery desk | Held |
| C16 | Low call rate | 26B0481, 26D1274, 26D1208, 26E0318 | 4 | 5 | 0.868, 0.793, 0.841 and 0.887 | Not enough DNA read. The other checks cannot be trusted below 0.90 | Redraw list. No tracing | Day desk | Not a record change. A new sample replaces it | None needed to hold | 4 held: 3 on the redraw list, 26E0318 first reserve |
| C17 | Two birds' DNA in one tube | 26B0452, 26D1287, 26D1408 | 3 | 8 | auto\_het 0.349, 0.403 and 0.315. Limits 0.32, 0.35 and 0.265. Parents fit all three | Blood from two sibs on one card still fits both parents, so only auto\_het shows it | Redraw list. No tracing | Day desk | Not a record change. A new sample replaces it | None needed to hold | 3 held, 3 redraw places |
| C18 | Planned repeat, not a fault | P4 D01 and P6 G12, 26D1253 | 1 | 6 | Note says "repeat of P4 D01 - HD upgrade". The two samples agree at 0.994 | It was planned and it matches | Release the HD60 row (P6 G12). Leave P4 D01 off the list | Night desk | Nothing to close | None | P6 G12 released, P4 D01 not used |

**Sheet: B2648 every bird**

| B2648: where every sample ends up |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 564 samples. "Monday night" is what the export alone supports. "Tuesday 14:00" assumes the lab re-issues the P3 map by 09:00, the hatchery re-sends the P5 manifest by 06:50 and the group tickets are signed. |   |   |   |   |   |   |   |   |   |   |   |   |
| Plate | Well in manifest | Band in manifest | Band after correction | Well the DNA is in | Chip | Line | Monday night | Tuesday 14:00 | Case | Check | Why | Redraw place |
| P1 | A01 | 26B0414 | 26B0414 | A01 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | B01 | 26B0417 | 26B0417 | B01 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | C01 | 26B0418 | 26B0418 | C01 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | D01 | 26B0420 | 26B0420 | D01 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | E01 | 26B0421 | 26B0421 | E01 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | F01 | 26B0422 | 26B0422 | F01 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | G01 | 26B0423 | 26B0423 | G01 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | H01 | 26B0424 | 26B0424 | H01 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | A02 | 26B0425 | 26B0425 | A02 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | B02 | 26B0426 | 26B0426 | B02 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | C02 | 26B0427 | 26B0427 | C02 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | D02 | 26B0428 | 26B0428 | D02 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | E02 | 26B0429 | 26B0429 | E02 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | F02 | 26B0430 | 26B0430 | F02 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | G02 | 26B0431 | 26B0431 | G02 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | H02 | 26B0433 | 26B0433 | H02 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | A03 | 26B0434 | 26B0434 | A03 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | B03 | 26B0436 | 26B0436 | B03 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | C03 | 26B0437 | 26B0437 | C03 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | D03 | 26B0438 | 26B0438 | D03 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | E03 | 26B0439 | 26B0439 | E03 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | F03 | 26B0441 | 26B0441 | F03 | LD12 | B | Group ticket | Release | C03 | 13 | The male's own reference genotype is wrong, not the chick. Recorded sire stays |   |
| P1 | G03 | 26B0442 | 26B0442 | G03 | LD12 | B | Group ticket | Release | C03 | 13 | The male's own reference genotype is wrong, not the chick. Recorded sire stays |   |
| P1 | H03 | 26B0443 | 26B0443 | H03 | LD12 | B | Group ticket | Release | C03 | 13 | The male's own reference genotype is wrong, not the chick. Recorded sire stays |   |
| P1 | A04 | 26B0444 | 26B0444 | A04 | LD12 | B | Group ticket | Release | C03 | 13 | The male's own reference genotype is wrong, not the chick. Recorded sire stays |   |
| P1 | B04 | 26B0445 | 26B0445 | B04 | LD12 | B | Group ticket | Release | C03 | 13 | The male's own reference genotype is wrong, not the chick. Recorded sire stays |   |
| P1 | C04 | 26B0447 | 26B0447 | C04 | LD12 | B | Group ticket | Release | C03 | 13 | The male's own reference genotype is wrong, not the chick. Recorded sire stays |   |
| P1 | D04 | 26B0448 | 26B0448 | D04 | LD12 | B | Group ticket | Release | C03 | 13 | The male's own reference genotype is wrong, not the chick. Recorded sire stays |   |
| P1 | E04 | 26B0450 | 26B0450 | E04 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | F04 | 26B0452 | 26B0452 | F04 | LD12 | B | Hold | Hold | C17 | 8 | Two birds' DNA. auto\_het 0.349, limit 0.32 | 7 |
| P1 | G04 | 26B0454 | 26B0454 | G04 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | H04 | 26B0455 | 26B0455 | H04 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | A05 | 26B0456 | 26B0456 | A05 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | B05 | 26B0457 | 26B0457 | B05 | LD12 | B | Hold | Hold | C08 | 6 | Same band in B05 and C05, two different birds | 5 |
| P1 | C05 | 26B0457 | 26B0457 | C05 | LD12 | B | Hold | Hold | C08 | 6 | Same band in B05 and C05, two different birds | 5 |
| P1 | D05 | 26B0459 | 26B0459 | D05 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | E05 | 26B0461 | 26B0461 | E05 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | F05 | 26B0462 | 26B0462 | F05 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | G05 | 26B0463 | 26B0463 | G05 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | H05 | 26B0464 | 26B0464 | H05 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | A06 | 26B0467 | 26B0467 | A06 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | B06 | 26B0469 | 26B0469 | B06 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | C06 | 26B0470 | 26B0470 | C06 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | E06 | 26B0472 | 26B0472 | E06 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | F06 | 26B0473 | 26B0473 | F06 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | G06 | 26B0474 | 26B0474 | G06 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | H06 | 26B0475 | 26B0475 | H06 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | A07 | 26B0476 | 26B0476 | A07 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | B07 | 26B0477 | 26B0477 | B07 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | C07 | 26B0478 | 26B0478 | C07 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | D07 | 26B0479 | 26B0479 | D07 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | E07 | 26B0480 | 26B0480 | E07 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | F07 | 26B0481 | 26B0481 | F07 | LD12 | B | Hold | Hold | C16 | 5 | Call rate 0.868 | 8 |
| P1 | G07 | 26B0482 | 26B0482 | G07 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | H07 | 26B0483 | 26B0483 | H07 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | A08 | 26B0484 | 26B0484 | A08 | LD12 | B | Ready | Release |   |   | Nothing caught |   |
| P1 | B08 | 26B0485 | 26B0485 | B08 | LD12 | B | Ready | Release |   |   | Nothing caught |   |

… (507 more rows in the original file)

**Sheet: B2648 redraws**

| B2648 redraw list, closes Tuesday 12:00 |   |   |   |   |   |
|---|---|---|---|---|---|
| 12 places, one tube each, birds and breeding birds alike. Result lands Monday 13 days later, in time for that week's evaluation and Thursday selection handling. |   |   |   |   |   |
| Place | Band | Kind | Case | Why this sample | Settles |
| 1 | 24B0117 | Parent | C03 | Fresh blood from the male himself. Proves which male the stored genotype belongs to | 27 chicks on the roster |
| 2 | 24B0171 | Parent | C03 | Same, the other male of the pair | 26 chicks on the roster |
| 3 | 26B0568 | Pair | C09 | One sample settles both 26B0568 and 26B0570 | 2 birds |
| 4 | 26D1267 | Pair | C10 | One sample settles both 26D1267 and 26D1268. Not needed if the hatchery can sex both birds by hand | 2 birds |
| 5 | 26B0457 | Pair | C08 | Bleed the bird wearing 26B0457. It will match one of the two wells. The other well is then the bird that was not scanned, probably 26B0458 | 2 birds |
| 6 | 26D1408 | Single, HD60 plate | C17 | Two birds' DNA in the tube | 1 bird |
| 7 | 26B0452 | Single | C17 | Two birds' DNA in the tube | 1 bird |
| 8 | 26B0481 | Single | C16 | Call rate 0.868 | 1 bird |
| 9 | 26D1208 | Single | C16 | Call rate 0.841. Only known after the P3 re-run, about 10:00 | 1 bird |
| 10 | 26D1274 | Single | C16 | Call rate 0.793 | 1 bird |
| 11 | 26D1287 | Single | C17 | Two birds' DNA in the tube | 1 bird |
| 12 | 26D1332 | Single | C11 | Same DNA as 26D1341. Its own blood has not been read | 1 bird |
| Reserve | 26E0318 | Single, reserve | C16 | Call rate 0.887. Takes the first place that comes free | 1 bird |
| Order used: breeding birds first, because one wrong genotype there touches every chick. Then one bird of each pair, because one tube settles two. Then the HD60 plate, which holds the top-ranked birds. Then plate order. Evaluation can change the order before 12:00. |   |   |   |   |   |
| Not on the list: 26D1425 is dead and the right bird is not known yet. 26B0505, 26D1212 and 26E0267 need someone to look at them, not a new tube. 26D1829 needs its band read. |   |   |   |   |   |
| 26E0318 moves up if the hatchery can sex 26D1267 and 26D1268 by hand on Tuesday morning. |   |   |   |   |   |
| This is the exercise. For the real B2648, selection handling was Thursday 10 December, so a redraw now would not reach it. |   |   |   |   |   |

**Sheet: B2648 Tuesday**

| Does it fit the clock? |   |   |   |   |   |
|---|---|---|---|---|---|
| Minutes per job are from desk\_clock\_and\_cover.xlsx, sheet Minutes, unless marked (est). |   |   |   |   |   |
| Night desk, Monday 22:00 to Tuesday 06:00 |   |   |   |   |   |
| Who | Job | Count | Minutes each | Minutes | Remark |
| Night desk | Pass over six plates | 6 | 10 | 60 | P3 and P5 stop after the plate checks, so this is the most it takes |
| Night desk | Plate and group tickets: C01, C02, C03, C04 | 4 | 30 | 120 | Biggest first: 94, 94, 40, 7 samples |
| Night desk | Single birds written on the hold or redraw list, no tracing | 17 | 1 | 17 | 16 held samples visible on Monday night, 15 on the running plates and 26E0318 on P5, and 26E0335 |
| Night desk | Print and finish the handover sheet | 1 | 10 | 10 | (est) The check sheet fills in most of it |
|   | Total |   |   | 207 |   |
|   | Time available |   |   | 210 |   |
|   | Left over |   |   | 3 |   |
| Day desk, Tuesday 10:00 to 11:00 |   |   |   |   |   |
| Who | Job | Count | Minutes each | Minutes | Remark |
| Day desk | Check P3 and P5 after the re-run | 2 | 10 | 20 | P5 ready 07:35, P3 ready 09:45 |
| Day desk | Trace single birds that can still go today | 3 | 10 | 30 | 26E0335 first, then 26D1829 and 26B0505 if the hatchery has answered |
| Day desk | Finish the redraw list and the release list | 1 | 10 | 10 | (est) |
|   | Total |   |   | 60 |   |
|   | Time available |   |   | 60 |   |
|   | Left over |   |   | 0 |   |
| Steward or deputy, 08:30 to 09:00 |   |   |   |   |   |
| Who | Job | Count | Minutes each | Minutes | Remark |
| Steward | Sign group changes: C02, C03, C04 | 3 | 10 | 30 | C03 is signed by the deputy or the named signer if the steward sets the males SUSPENDED |
|   | Total |   |   | 30 |   |
|   | Time available |   |   | 30 |   |
|   | Left over |   |   | 0 |   |
| Steward or deputy, 12:30 to 13:15 |   |   |   |   |   |
| Who | Job | Count | Minutes each | Minutes | Remark |
| Named signer | Sign C01, the P3 map | 1 | 10 | 10 | Not the array lab lead: his lab supplied the map |
| Steward | Sign C05, the pen list | 1 | 10 | 10 | Should be done once, before the next batch. Then it drops out of here |
| Steward | Sign single changes: C06, C07 | 2 | 3 | 6 | C07 only if the hatchery has answered |
| Steward | Read and sign the release list | 1 | 15 | 15 | Two signers when a plate map was re-issued: one for that plate, one for the rest |
|   | Total |   |   | 41 |   |
|   | Time available |   |   | 45 |   |
|   | Left over |   |   | 4 |   |
| The old way: 177 birds at 10 minutes each is 29.5 hours of tracing and 8.9 hours of signing. |   |   |   |   |   |
| Writing a bird on the hold list is taken as 1 minute, the same as the redraw list. A re-run takes 45 minutes by itself and is started by whoever sends the new file. |   |   |   |   |   |

**Sheet: B2648 numbers**

| B2648 as it landed: every row, with the rev 4 sums and checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grey columns are copied from the export, manifest and roster. White columns are formulas that use the limits on the first sheet. P3 and P5 fail the plate checks, so their bird checks do not count until the re-run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| plate | well | band | sample\_type | chip | line | call\_rate | auto\_het | z\_het | rec\_sex | sire\_tested | sire\_cmp | sire\_opp | sire\_cmp\_z | sire\_opp\_z | dam\_tested |
| P1 | A01 | 26B0414 | BIRD | LD12 | B | 0.9837 | 0.2586 | 0 | F | 24B0394 | 11701 | 7 | 643 | 0 | 25B0762 |
| P1 | B01 | 26B0417 | BIRD | LD12 | B | 0.9777 | 0.2603 | 0.2279 | M | 24B0394 | 11631 | 8 | 641 | 0 | 25B0762 |
| P1 | C01 | 26B0418 | BIRD | LD12 | B | 0.9779 | 0.2647 | 0 | F | 24B0394 | 11632 | 9 | 642 | 0 | 25B0762 |
| P1 | D01 | 26B0420 | BIRD | LD12 | B | 0.99 | 0.2605 | 0 | F | 24B0394 | 11779 | 7 | 653 | 1 | 25B0762 |
| P1 | E01 | 26B0421 | BIRD | LD12 | B | 0.9858 | 0.2505 | 0 | F | 24B0394 | 11726 | 4 | 639 | 0 | 25B0762 |
| P1 | F01 | 26B0422 | BIRD | LD12 | B | 0.9845 | 0.2623 | 0.0077 | F | 24B0394 | 11713 | 30 | 649 | 2 | 25B0762 |
| P1 | G01 | 26B0423 | BIRD | LD12 | B | 0.9869 | 0.2645 | 0.2561 | M | 24B0394 | 11743 | 11 | 648 | 1 | 25B0762 |
| P1 | H01 | 26B0424 | BIRD | LD12 | B | 0.9898 | 0.2306 | 0.2692 | M | 24B0542 | 11727 | 10 | 636 | 0 | 25B0981 |
| P1 | A02 | 26B0425 | BIRD | LD12 | B | 0.9846 | 0.2263 | 0.1323 | M | 24B0542 | 11663 | 14 | 636 | 0 | 25B0981 |
| P1 | B02 | 26B0426 | BIRD | LD12 | B | 0.9848 | 0.2271 | 0.1772 | M | 24B0542 | 11667 | 6 | 635 | 1 | 25B0981 |
| P1 | C02 | 26B0427 | BIRD | LD12 | B | 0.9887 | 0.2198 | 0.1784 | M | 24B0542 | 11713 | 5 | 642 | 1 | 25B0981 |
| P1 | D02 | 26B0428 | BIRD | LD12 | B | 0.9882 | 0.2373 | 0 | F | 24B0542 | 11708 | 6 | 641 | 0 | 25B0981 |
| P1 | E02 | 26B0429 | BIRD | LD12 | B | 0.9842 | 0.2419 | 0.2145 | M | 24B0542 | 11660 | 3 | 634 | 0 | 25B0981 |
| P1 | F02 | 26B0430 | BIRD | LD12 | B | 0.9815 | 0.2228 | 0.2657 | M | 24B0542 | 11629 | 11 | 637 | 0 | 25B0981 |
| P1 | G02 | 26B0431 | BIRD | LD12 | B | 0.9912 | 0.243 | 0.2465 | M | 24B0542 | 11741 | 12 | 635 | 1 | 25B0981 |
| P1 | H02 | 26B0433 | BIRD | LD12 | B | 0.9918 | 0.2257 | 0.0046 | F | 24B0259 | 11730 | 14 | 642 | 1 | 25B0960 |
| P1 | A03 | 26B0434 | BIRD | LD12 | B | 0.9818 | 0.2108 | 0.0031 | F | 24B0259 | 11613 | 1 | 641 | 0 | 25B0960 |
| P1 | B03 | 26B0436 | BIRD | LD12 | B | 0.9896 | 0.2258 | 0.0015 | F | 24B0259 | 11703 | 9 | 645 | 1 | 25B0960 |
| P1 | C03 | 26B0437 | BIRD | LD12 | B | 0.9907 | 0.2165 | 0.2885 | M | 24B0259 | 11717 | 8 | 643 | 1 | 25B0960 |
| P1 | D03 | 26B0438 | BIRD | LD12 | B | 0.9878 | 0.224 | 0.1884 | M | 24B0259 | 11682 | 3 | 641 | 0 | 25B0960 |
| P1 | E03 | 26B0439 | BIRD | LD12 | B | 0.9715 | 0.2156 | 0.234 | M | 24B0259 | 11490 | 7 | 629 | 1 | 25B0960 |
| P1 | F03 | 26B0441 | BIRD | LD12 | B | 0.9891 | 0.2613 | 0 | F | 24B0117 | 11742 | 680 | 643 | 83 | 25B1257 |
| P1 | G03 | 26B0442 | BIRD | LD12 | B | 0.9846 | 0.264 | 0.0031 | F | 24B0117 | 11686 | 634 | 648 | 34 | 25B1257 |
| P1 | H03 | 26B0443 | BIRD | LD12 | B | 0.9863 | 0.2623 | 0.0015 | F | 24B0117 | 11708 | 724 | 643 | 70 | 25B1257 |
| P1 | A04 | 26B0444 | BIRD | LD12 | B | 0.9886 | 0.2626 | 0.2496 | M | 24B0117 | 11734 | 653 | 646 | 20 | 25B1257 |
| P1 | B04 | 26B0445 | BIRD | LD12 | B | 0.9822 | 0.259 | 0.0015 | F | 24B0117 | 11657 | 700 | 645 | 88 | 25B1257 |
| P1 | C04 | 26B0447 | BIRD | LD12 | B | 0.9865 | 0.2689 | 0.2345 | M | 24B0117 | 11708 | 601 | 637 | 13 | 25B1257 |
| P1 | D04 | 26B0448 | BIRD | LD12 | B | 0.9768 | 0.2604 | 0.0031 | F | 24B0117 | 11594 | 668 | 630 | 68 | 25B1257 |
| P1 | E04 | 26B0450 | BIRD | LD12 | B | 0.9868 | 0.2626 | 0.0015 | F | 24B0470 | 11706 | 11 | 639 | 1 | 25B0792 |
| P1 | F04 | 26B0452 | BIRD | LD12 | B | 0.9701 | 0.3494 | 0.1682 | F | 24B0470 | 11509 | 26 | 630 | 1 | 25B0792 |
| P1 | G04 | 26B0454 | BIRD | LD12 | B | 0.9905 | 0.2653 | 0.0015 | F | 24B0470 | 11749 | 6 | 642 | 0 | 25B0792 |
| P1 | H04 | 26B0455 | BIRD | LD12 | B | 0.987 | 0.2499 | 0.2527 | M | 24B0470 | 11706 | 6 | 632 | 0 | 25B0792 |
| P1 | A05 | 26B0456 | BIRD | LD12 | B | 0.9852 | 0.2518 | 0.0015 | F | 24B0470 | 11688 | 10 | 638 | 1 | 25B0792 |
| P1 | B05 | 26B0457 | BIRD | LD12 | B | 0.9717 | 0.2559 | 0.277 | M | 24B0470 | 11523 | 6 | 626 | 0 | 25B0792 |
| P1 | C05 | 26B0457 | BIRD | LD12 | B | 0.9905 | 0.2579 | 0.2561 | M | 24B0470 | 11748 | 11 | 639 | 1 | 25B0792 |
| P1 | D05 | 26B0459 | BIRD | LD12 | B | 0.9723 | 0.2643 | 0 | F | 24B0542 | 11522 | 14 | 632 | 1 | 25B0780 |
| P1 | E05 | 26B0461 | BIRD | LD12 | B | 0.9843 | 0.2646 | 0.282 | M | 24B0542 | 11664 | 6 | 635 | 0 | 25B0780 |
| P1 | F05 | 26B0462 | BIRD | LD12 | B | 0.9891 | 0.2611 | 0.0031 | F | 24B0542 | 11718 | 12 | 635 | 0 | 25B0780 |
| P1 | G05 | 26B0463 | BIRD | LD12 | B | 0.9871 | 0.2565 | 0.1185 | M | 24B0542 | 11694 | 9 | 636 | 1 | 25B0780 |
| P1 | H05 | 26B0464 | BIRD | LD12 | B | 0.9906 | 0.2571 | 0.0046 | F | 24B0542 | 11735 | 11 | 640 | 0 | 25B0780 |
| P1 | A06 | 26B0467 | BIRD | LD12 | B | 0.9896 | 0.267 | 0 | F | 24B0542 | 11722 | 11 | 640 | 1 | 25B0780 |
| P1 | B06 | 26B0469 | BIRD | LD12 | B | 0.9876 | 0.2709 | 0.0015 | F | 24B0362 | 11685 | 9 | 650 | 0 | 25B0412 |
| P1 | C06 | 26B0470 | BIRD | LD12 | B | 0.9812 | 0.2603 | 0.2229 | M | 24B0362 | 11611 | 19 | 640 | 2 | 25B0412 |
| P1 | D06 | REF-JF07 | REF | LD12 |   | 0.9901 | 0.2386 | 0.2107 |   |   |   |   |   |   |   |
| P1 | E06 | 26B0472 | BIRD | LD12 | B | 0.982 | 0.2694 | 0.2663 | M | 24B0362 | 11619 | 9 | 640 | 0 | 25B0412 |
| P1 | F06 | 26B0473 | BIRD | LD12 | B | 0.981 | 0.2607 | 0.2295 | M | 24B0362 | 11607 | 5 | 639 | 1 | 25B0412 |
| P1 | G06 | 26B0474 | BIRD | LD12 | B | 0.9908 | 0.269 | 0 | F | 24B0362 | 11722 | 5 | 651 | 0 | 25B0412 |
| P1 | H06 | 26B0475 | BIRD | LD12 | B | 0.9885 | 0.2598 | 0.2423 | M | 24B0362 | 11697 | 8 | 646 | 0 | 25B0412 |
| P1 | A07 | 26B0476 | BIRD | LD12 | B | 0.9805 | 0.2713 | 0.0016 | F | 24B0259 | 11596 | 9 | 632 | 0 | 25B0709 |
| P1 | B07 | 26B0477 | BIRD | LD12 | B | 0.9784 | 0.2741 | 0.0031 | F | 24B0259 | 11575 | 5 | 642 | 0 | 25B0709 |
| P1 | C07 | 26B0478 | BIRD | LD12 | B | 0.9721 | 0.2719 | 0.2593 | M | 24B0259 | 11503 | 17 | 637 | 0 | 25B0709 |
| P1 | D07 | 26B0479 | BIRD | LD12 | B | 0.983 | 0.2712 | 0.2595 | M | 24B0259 | 11626 | 8 | 643 | 1 | 25B0709 |
| P1 | E07 | 26B0480 | BIRD | LD12 | B | 0.9849 | 0.2747 | 0.2604 | M | 24B0259 | 11649 | 5 | 637 | 0 | 25B0709 |
| P1 | F07 | 26B0481 | BIRD | LD12 | B | 0.8678 | 0.2495 | 0.0313 | F | 24B0542 | 10285 | 108 | 562 | 3 | 25B1340 |
| P1 | G07 | 26B0482 | BIRD | LD12 | B | 0.9897 | 0.2633 | 0 | F | 24B0542 | 11724 | 12 | 637 | 1 | 25B1340 |
| P1 | H07 | 26B0483 | BIRD | LD12 | B | 0.9878 | 0.2726 | 0.0015 | F | 24B0542 | 11703 | 2 | 637 | 0 | 25B1340 |
| P1 | A08 | 26B0484 | BIRD | LD12 | B | 0.9844 | 0.265 | 0.2897 | M | 24B0542 | 11662 | 8 | 636 | 0 | 25B1340 |

… (519 more rows and more columns in the original file)

**Sheet: P3 P5 expected**

| P3 and P5: what the re-run should show |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worked out from the files on hand, NOT a GenoPipe result. P3: each band is paired with the DNA from the opposite well. P5: each damaged band is read back to its number. The real re-run replaces this sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| plate | well in manifest | band in manifest | band after correction | well the DNA is in | chip | line | call\_rate | auto\_het | z\_het | recorded sex | recorded dam | best\_dam | dam mismatch % | recorded sire or pen | best\_sire |
| P3 | A01 | 26D1131 | 26D1131 | H12 | LD12 | D | 0.9822 | 0.2608 | 0.0046 | F | 25D0207 | 25D0207 | 0.146 | 24D0120 | 24D0120 |
| P3 | B01 | 26D1132 | 26D1132 | G12 | LD12 | D | 0.9884 | 0.2702 | 0.2945 | M | 25D0207 | 25D0207 | 0.1 | 24D0120 | 24D0120 |
| P3 | C01 | 26D1134 | 26D1134 | F12 | LD12 | D | 0.9879 | 0.2533 | 0.2129 | M | 25D0207 | 25D0207 | 0.145 | 24D0120 | 24D0120 |
| P3 | D01 | 26D1135 | 26D1135 | E12 | LD12 | D | 0.9861 | 0.2726 | 0.321 | M | 25D0207 | 25D0207 | 0.1 | 24D0120 | 24D0120 |
| P3 | E01 | 26D1136 | 26D1136 | D12 | LD12 | D | 0.9841 | 0.2584 | 0.2643 | M | 25D0207 | 25D0207 | 0.155 | 24D0120 | 24D0120 |
| P3 | F01 | 26D1137 | 26D1137 | C12 | LD12 | D | 0.989 | 0.2731 | 0.2997 | M | 25D0207 | 25D0207 | 0.109 | 24D0120 | 24D0120 |
| P3 | G01 | 26D1139 | 26D1139 | B12 | LD12 | D | 0.9775 | 0.2935 | 0.3008 | M | 25D1335 | 25D1335 | 0.109 | 24D0399 | 24D0399 |
| P3 | H01 | 26D1141 | 26D1141 | A12 | LD12 | D | 0.9899 | 0.2976 | 0 | F | 25D1335 | 25D1335 | 0.072 | 24D0399 | 24D0399 |
| P3 | A02 | 26D1142 | 26D1142 | H11 | LD12 | D | 0.9855 | 0.3062 | 0.3057 | M | 25D1335 | 25D1335 | 0.054 | 24D0399 | 24D0399 |
| P3 | B02 | 26D1145 | 26D1145 | G11 | LD12 | D | 0.9821 | 0.2949 | 0 | F | 25D1335 | 25D1335 | 0.082 | 24D0399 | 24D0399 |
| P3 | C02 | 26D1146 | 26D1146 | F11 | LD12 | D | 0.9882 | 0.2967 | 0.0047 | F | 25D1335 | 25D1335 | 0.171 | 24D0399 | 24D0399 |
| P3 | D02 | 26D1147 | 26D1147 | E11 | LD12 | D | 0.9904 | 0.2979 | 0.0015 | F | 25D1335 | 25D1335 | 0.117 | 24D0399 | 24D0399 |
| P3 | E02 | 26D1148 | 26D1148 | D11 | LD12 | D | 0.9883 | 0.2958 | 0.0015 | F | 25D1335 | 25D1335 | 0.09 | 24D0399 | 24D0399 |
| P3 | F02 | 26D1149 | 26D1149 | C11 | LD12 | D | 0.9853 | 0.2953 | 0.2986 | M | 25D1335 | 25D1335 | 0.099 | 24D0399 | 24D0399 |
| P3 | G02 | 26D1150 | 26D1150 | B11 | LD12 | D | 0.9887 | 0.3058 | 0.3146 | M | 25D0553 | 25D0553 | 0.144 | 24D0479 | 24D0479 |
| P3 | H02 | 26D1151 | 26D1151 | A11 | LD12 | D | 0.9894 | 0.2957 | 0.317 | M | 25D0553 | 25D0553 | 0.225 | 24D0479 | 24D0479 |
| P3 | A03 | 26D1152 | 26D1152 | H10 | LD12 | D | 0.9883 | 0.3061 | 0.3098 | M | 25D0553 | 25D0553 | 0.063 | 24D0479 | 24D0479 |
| P3 | B03 | 26D1153 | 26D1153 | G10 | LD12 | D | 0.9818 | 0.2924 | 0.28 | M | 25D0553 | 25D0553 | 0.218 | 24D0479 | 24D0479 |
| P3 | C03 | 26D1154 | 26D1154 | F10 | LD12 | D | 0.9895 | 0.3039 | 0.0015 | F | 25D0553 | 25D0553 | 0.09 | 24D0479 | 24D0479 |
| P3 | D03 | 26D1156 | 26D1156 | E10 | LD12 | D | 0.984 | 0.2962 | 0.3147 | M | 25D0553 | 25D0553 | 0.136 | 24D0479 | 24D0479 |
| P3 | E03 | 26D1157 | 26D1157 | D10 | LD12 | D | 0.9878 | 0.3098 | 0 | F | 25D0854 | 25D0854 | 0.162 | 24D0489 | 24D0489 |
| P3 | F03 | 26D1158 | 26D1158 | C10 | LD12 | D | 0.9874 | 0.3048 | 0.0031 | F | 25D0854 | 25D0854 | 0.108 | 24D0489 | 24D0489 |
| P3 | G03 | 26D1159 | 26D1159 | B10 | LD12 | D | 0.9862 | 0.3145 | 0.3164 | M | 25D0854 | 25D0854 | 0.163 | 24D0489 | 24D0489 |
| P3 | H03 | 26D1160 | 26D1160 | A10 | LD12 | D | 0.9877 | 0.3099 | 0 | F | 25D0854 | 25D0854 | 0.144 | 24D0489 | 24D0489 |
| P3 | A04 | 26D1161 | 26D1161 | H09 | LD12 | D | 0.9858 | 0.3097 | 0.3232 | M | 25D0854 | 25D0854 | 0.172 | 24D0489 | 24D0489 |
| P3 | B04 | 26D1162 | 26D1162 | G09 | LD12 | D | 0.9858 | 0.3071 | 0.0046 | F | 25D0854 | 25D0854 | 0.19 | 24D0489 | 24D0489 |
| P3 | C04 | 26D1163 | 26D1163 | F09 | LD12 | D | 0.9858 | 0.3078 | 0.0015 | F | 25D0854 | 25D0854 | 0.127 | 24D0489 | 24D0489 |
| P3 | D04 | 26D1165 | 26D1165 | E09 | LD12 | D | 0.9774 | 0.3049 | 0.3185 | M | 25D0854 | 25D0854 | 0.192 | 24D0489 | 24D0489 |
| P3 | E04 | 26D1168 | 26D1168 | D09 | LD12 | D | 0.9848 | 0.3131 | 0.0046 | F | 25D0893 | 25D0893 | 0.154 | 24D0335 | 24D0335 |
| P3 | F04 | 26D1170 | 26D1170 | C09 | LD12 | D | 0.9844 | 0.3085 | 0 | F | 25D0893 | 25D0893 | 0.1 | 24D0335 | 24D0335 |
| P3 | G04 | 26D1171 | 26D1171 | B09 | LD12 | D | 0.9783 | 0.3043 | 0.0031 | F | 25D0893 | 25D0893 | 0.173 | 24D0335 | 24D0335 |
| P3 | H04 | 26D1173 | 26D1173 | A09 | LD12 | D | 0.9833 | 0.3021 | 0.0015 | F | 25D0893 | 25D0893 | 0.154 | 24D0335 | 24D0335 |
| P3 | A05 | 26D1174 | 26D1174 | H08 | LD12 | D | 0.9866 | 0.3146 | 0.2804 | M | 25D0893 | 25D0893 | 0.118 | 24D0335 | 24D0335 |
| P3 | B05 | 26D1175 | 26D1175 | G08 | LD12 | D | 0.9875 | 0.307 | 0 | F | 25D0893 | 25D0893 | 0.063 | 24D0335 | 24D0335 |
| P3 | C05 | 26D1176 | 26D1176 | F08 | LD12 | D | 0.9845 | 0.3146 | 0.0031 | F | 25D0762 | 25D0762 | 0.176 | 24D0404 | 24D0404 |
| P3 | D05 | 26D1178 | 26D1178 | E08 | LD12 | D | 0.9832 | 0.3192 | 0.0031 | F | 25D0762 | 25D0762 | 0.158 | 24D0404 | 24D0404 |
| P3 | E05 | 26D1180 | 26D1180 | D08 | LD12 | D | 0.9862 | 0.323 | 0.3021 | M | 25D0762 | 25D0762 | 0.231 | 24D0404 | 24D0404 |
| P3 | F05 | 26D1181 | 26D1181 | C08 | LD12 | D | 0.9875 | 0.3135 | 0.3231 | M | 25D0762 | 25D0762 | 0.111 | 24D0404 | 24D0404 |
| P3 | G05 | 26D1182 | 26D1182 | B08 | LD12 | D | 0.9865 | 0.3253 | 0.0015 | F | 25D0762 | 25D0762 | 0.203 | 24D0404 | 24D0404 |
| P3 | H05 | 26D1184 | 26D1184 | A08 | LD12 | D | 0.9784 | 0.3198 | 0.3025 | M | 25D0762 | 25D0762 | 0.158 | 24D0404 | 24D0404 |
| P3 | A06 | 26D1185 | 26D1185 | H07 | LD12 | D | 0.9897 | 0.3192 | 0.3095 | M | 25D0762 | 25D0762 | 0.111 | 24D0404 | 24D0404 |
| P3 | B06 | 26D1186 | 26D1186 | G07 | LD12 | D | 0.989 | 0.2868 | 0 | F | 25D0153 | 25D0153 | 0.081 | 24D0558 | 24D0558 |
| P3 | C06 | 26D1188 | 26D1188 | F07 | LD12 | D | 0.9847 | 0.2925 | 0.2794 | M | 25D0153 | 25D0153 | 0.1 | 24D0558 | 24D0558 |
| P3 | E06 | 26D1189 | 26D1189 | D07 | LD12 | D | 0.9842 | 0.2827 | 0.0046 | F | 25D0153 | 25D0153 | 0.091 | 24D0558 | 24D0558 |
| P3 | F06 | 26D1190 | 26D1190 | C07 | LD12 | D | 0.9872 | 0.288 | 0.0015 | F | 25D0153 | 25D0153 | 0.063 | 24D0558 | 24D0558 |
| P3 | G06 | 26D1191 | 26D1191 | B07 | LD12 | D | 0.9898 | 0.3004 | 0 | F | 25D0153 | 25D0153 | 0.099 | 24D0558 | 24D0558 |
| P3 | H06 | 26D1192 | 26D1192 | A07 | LD12 | D | 0.9849 | 0.2817 | 0.0031 | F | 25D0153 | 25D0153 | 0.054 | 24D0558 | 24D0558 |
| P3 | A07 | 26D1194 | 26D1194 | H06 | LD12 | D | 0.9872 | 0.2955 | 0.2914 | M | 25D0153 | 25D0153 | 0.199 | 24D0558 | 24D0558 |
| P3 | B07 | 26D1195 | 26D1195 | G06 | LD12 | D | 0.9893 | 0.2828 | 0.2676 | M | 25D0153 | 25D0153 | 0.117 | 24D0558 | 24D0558 |
| P3 | C07 | 26D1196 | 26D1196 | F06 | LD12 | D | 0.9825 | 0.3014 | 0.2928 | M | 25D0153 | 25D0153 | 0.173 | 24D0558 | 24D0558 |
| P3 | D07 | 26D1197 | 26D1197 | E06 | LD12 | D | 0.9788 | 0.3034 | 0.289 | M | 25D0153 | 25D0153 | 0.091 | 24D0558 | 24D0558 |
| P3 | E07 | 26D1198 | 26D1198 | D06 | LD12 | D | 0.9892 | 0.2857 | 0.003 | F | 25D0153 |   |   | 24D0558 |   |
| P3 | F07 | 26D1199 | 26D1199 | C06 | LD12 | D | 0.9858 | 0.2921 | 0.2565 | M | 25D0153 | 25D0153 | 0.199 | 24D0558 | 24D0558 |
| P3 | G07 | 26D1201 | 26D1201 | B06 | LD12 | D | 0.9854 | 0.2913 | 0 | F | 25D0153 | 25D0153 | 0.054 | 24D0558 | 24D0558 |
| P3 | H07 | 26D1202 | 26D1202 | A06 | LD12 | D | 0.9823 | 0.3066 | 0.321 | M | 25D1255 | 25D1255 | 0.154 | 24D0448 | 24D0448 |
| P3 | A08 | 26D1203 | 26D1203 | H05 | LD12 | D | 0.9882 | 0.3023 | 0 | F | 25D1255 | 25D1255 | 0.154 | 24D0448 | 24D0448 |
| P3 | B08 | 26D1205 | 26D1205 | G05 | LD12 | D | 0.9801 | 0.3071 | 0.0016 | F | 25D1255 | 25D1255 | 0.146 | 24D0448 | 24D0448 |

… (131 more rows and more columns in the original file)

**Sheet: Limit evidence**

| What the limits rest on |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Live sums on the 442 settled cases. Change a yellow cell on the first sheet and these move. |   |   |   |   |   |   |   |
| 1. Parent limit: 1.5% of markers, chromosome Z left out (call rate 0.90 or more) |   |   |   |   |   |   |   |
| Chip and parent | Right: cases | Right: highest % | Wrong: cases | Wrong: lowest % | Right, over 500 (rev 3 holds) | Wrong, 500 or under (rev 3 releases) | Wrong, over 1.5% (rev 4 holds) |
| HD60, sire | 113 | 1.0427 | 33 | 2.0162 | 1 | 0 | 33 |
| HD60, dam | 104 | 0.7893 | 25 | 1.9322 | 38 | 0 | 25 |
| LD12, sire | 42 | 0.7267 | 11 | 2.9796 | 0 | 9 | 11 |
| LD12, dam | 50 | 0.6753 | 11 | 2.1761 | 0 | 7 | 11 |
| All | 309 | 1.0427 | 80 | 1.9322 | 39 | 16 | 80 |
| 2. Why not 3% of all markers for the dam |   |   |   |   |   |   |   |
| Dam cases, any call rate | HD60 | LD12 | Both |   |   |   |   |
| Wrong hens on file | 25 | 11 | 36 |   |   |   |   |
| Wrong hens under 3% of all markers: would be released | 7 | 3 | 10 |   |   |   |   |
| Wrong hens under the rev 4 limit: would be released | 0 | 0 | 0 |   |   |   |   |
| A hen gives her Z chromosome to her sons only. Her daughters always show a few hundred Z markers that "do not fit" her, so every daughter looks half wrong and the good and bad hens run into each other. HD60 has four times as many Z markers as LD12, which is why the holds come back with every HD60 … |   |   |   |   |   |   |   |
| 3. Sex: 0.06 on z\_het (call rate 0.90 or more, mixed samples left out) |   |   |   |   |   |   |   |
| DNA sex | Cases | Lowest z\_het | Highest z\_het |   |   |   |   |
| Hens | 190 | 0 | 0.0252 |   |   |   |   |
| Cocks | 212 | 0.0943 | 0.388 |   |   |   |   |
| 4. Call rate: what happens to right parents below 0.90 |   |   |   |   |   |   |   |
| Call rate | Right parents | Over 1.5% | Highest % |   |   |   |   |
| 0.95 and over | 297 | 0 | 0.3157 |   |   |   |   |
| 0.90 to 0.95 | 12 | 0 | 1.0427 |   |   |   |   |
| Below 0.90 | 26 | 6 | 2.2215 |   |   |   |   |
| 5. All 442 settled cases: rev 3 against rev 4 |   |   |   |   |   |   |   |
| What the case turned out to be | Cases | Rev 3 released | Rev 3 held or redrew | Rev 4 releases | Rev 4 holds or redraws |   |   |
| Right parent | 335 | 270 | 65 | 297 | 38 |   |   |
| Wrong parent | 80 | 16 | 64 | 0 | 80 |   |   |
| Two birds' DNA | 14 | 14 | 0 | 0 | 14 |   |   |
| Wrong bird, full brother or sister | 13 | 9 | 4 | 8 | 5 |   |   |
| All | 442 | 309 | 133 | 305 | 137 |   |   |
| Of the right parents rev 4 stops, 26 are low call rate and 12 have a wrong sex on the record. The 8 full-sib swaps it releases are the same sex as the right bird. No check on this list can see them. |   |   |   |   |   |   |   |
| These are cases somebody settled, mostly because they were held. They are good for setting limits. They do not tell you how often each fault happens. |   |   |   |   |   |   |   |
| 6. Breeding birds against their own parents (parent\_reference\_tests.csv) |   |   |   |   |   |   |   |
| Band | Own sire % | Own dam % | Result |   |   |   |   |
| 24B0117 | 3.13 | 2.99 | Not this male's DNA |   |   |   |   |
| 24B0171 | 3.86 | 2.21 | Not this male's DNA |   |   |   |   |
| The other 176 | 0.18 | 0.28 | Highest. All fit |   |   |   |   |

**Sheet: Settled cases**

| Settled cases 2025-26, with the rev 4 sums |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grey columns are settled\_cases\_2025-26.csv as supplied. White columns are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| case | week | bird | line | chip | rec\_sex | call\_rate | auto\_het | z\_het | tested | parent | cmp | opp | cmp\_z | opp\_z | rev3\_result |
| C25-0001 | 2025-W01 | 24B1962 | B | HD60 | M | 0.9853 | 0.1896 | 0.1434 | DAM | 23B0710 | 52322 | 63 | 2636 | 1 | released |
| C25-0002 | 2025-W01 | 24D1674 | D | HD60 | M | 0.9866 | 0.2041 | 0.1182 | DAM | 23D0612 | 52781 | 1395 | 2643 | 384 | held |
| C25-0003 | 2025-W01 | 24D1205 | D | HD60 | M | 0.9861 | 0.2254 | 0.2255 | DAM | 23D1165 | 52591 | 44 | 2636 | 4 | released |
| C25-0004 | 2025-W01 | 24D1759 | D | HD60 | M | 0.9873 | 0.2317 | 0.2283 | SIRE | 22D0494 | 52350 | 48 | 2614 | 4 | released |
| C25-0005 | 2025-W01 | 24D1062 | D | HD60 | F | 0.9803 | 0.2323 | 0.0008 | DAM | 23D0905 | 52085 | 644 | 2606 | 615 | held |
| C25-0006 | 2025-W02 | 24D1142 | D | HD60 | F | 0.9898 | 0.1804 | 0.0011 | DAM | 23D0995 | 52450 | 527 | 2611 | 485 | held |
| C25-0007 | 2025-W02 | 24D1447 | D | HD60 | F | 0.9881 | 0.1656 | 0.0019 | SIRE | 22D0350 | 52709 | 97 | 2640 | 2 | released |
| C25-0008 | 2025-W02 | 24D1632 | D | HD60 | M | 0.9184 | 0.2224 | 0.1876 | DAM | 23D0941 | 48424 | 388 | 2436 | 25 | released |
| C25-0009 | 2025-W02 | 24D1546 | D | HD60 | F | 0.991 | 0.2129 | 0.0015 | DAM | 23D0538 | 52796 | 623 | 2646 | 570 | held |
| C25-0010 | 2025-W02 | 24B0223 | B | HD60 | F | 0.9715 | 0.1858 | 0.0008 | SIRE | 22B0346 | 51932 | 67 | 2596 | 1 | released |
| C25-0011 | 2025-W03 | 24B1542 | B | HD60 | F | 0.9909 | 0.1806 | 0.0022 | DAM | 23B0376 | 52995 | 362 | 2651 | 308 | released |
| C25-0012 | 2025-W03 | 24D0934 | D | HD60 | M | 0.9808 | 0.2316 | 0.2285 | SIRE | 22D0086 | 52414 | 73 | 2640 | 4 | released |
| C25-0013 | 2025-W03 | 24D0799 | D | HD60 | M | 0.8812 | 0.2308 | 0.2438 | SIRE | 22D0644 | 46998 | 340 | 2345 | 17 | redraw |
| C25-0014 | 2025-W03 | 24B0263 | B | HD60 | M | 0.989 | 0.165 | 0.1975 | SIRE | 22B0304 | 52778 | 43 | 2643 | 1 | released |
| C25-0015 | 2025-W04 | 24D0580 | D | HD60 | M | 0.9868 | 0.2342 | 0.2222 | SIRE | 22D0494 | 52702 | 38 | 2631 | 3 | released |
| C25-0016 | 2025-W04 | 24B1887 | B | HD60 | F | 0.9787 | 0.1976 | 0.0004 | SIRE | 22B0686 | 52306 | 51 | 2601 | 3 | released |
| C25-0017 | 2025-W04 | 24B1904 | B | HD60 | M | 0.9877 | 0.1939 | 0.204 | SIRE | 22B0686 | 52407 | 53 | 2626 | 4 | released |
| C25-0018 | 2025-W04 | 24B1657 | B | HD60 | M | 0.8704 | 0.1912 | 0.1865 | SIRE | 22B0686 | 46242 | 562 | 2323 | 27 | redraw |
| C25-0019 | 2025-W04 | 24E0865 | E | HD60 | F | 0.9872 | 0.269 | 0.0004 | SIRE | 22E0792 | 52785 | 49 | 2640 | 4 | released |
| C25-0020 | 2025-W05 | 24E1188 | E | HD60 | M | 0.9851 | 0.2679 | 0.2138 | DAM | 23E1212 | 52443 | 2882 | 2632 | 426 | held |
| C25-0021 | 2025-W05 | 24B0771 | B | HD60 | F | 0.9869 | 0.1923 | 0.0019 | SIRE | 22B0407 | 51884 | 48 | 2590 | 3 | released |
| C25-0022 | 2025-W05 | 24B0619 | B | HD60 | M | 0.9858 | 0.1689 | 0.1905 | SIRE | 22B0407 | 52366 | 52 | 2626 | 1 | released |
| C25-0023 | 2025-W05 | 24D1013 | D | HD60 | F | 0.9833 | 0.2354 | 0.0011 | DAM | 23D0800 | 52547 | 2248 | 2633 | 599 | held |
| C25-0024 | 2025-W06 | 24D0519 | D | HD60 | F | 0.985 | 0.1815 | 0.0008 | SIRE | 22D0350 | 52599 | 36 | 2636 | 1 | released |
| C25-0025 | 2025-W06 | 24D1312 | D | HD60 | F | 0.9701 | 0.209 | 0.0019 | DAM | 23D0800 | 51534 | 647 | 2572 | 611 | held |
| C25-0026 | 2025-W06 | 24B0861 | B | HD60 | F | 0.9866 | 0.188 | 0.003 | DAM | 23B0745 | 52584 | 582 | 2625 | 536 | held |
| C25-0027 | 2025-W06 | 24D1644 | D | HD60 | M | 0.9889 | 0.2075 | 0.16 | SIRE | 22D0199 | 52746 | 49 | 2623 | 1 | released |
| C25-0028 | 2025-W06 | 24B0597 | B | HD60 | M | 0.9769 | 0.1825 | 0.197 | DAM | 23B1293 | 52168 | 46 | 2602 | 5 | released |
| C25-0029 | 2025-W07 | 25B1468 | B | HD60 | M | 0.9892 | 0.1923 | 0.0954 | DAM | 24B0699 | 52602 | 34 | 2639 | 0 | released |
| C25-0030 | 2025-W07 | 25D1108 | D | HD60 | F | 0.9881 | 0.2222 | 0.0004 | DAM | 24D0995 | 52878 | 1859 | 2642 | 613 | held |
| C25-0031 | 2025-W07 | 25D1057 | D | HD60 | F | 0.9752 | 0.2276 | 0.0011 | DAM | 24D1342 | 51397 | 647 | 2586 | 594 | held |
| C25-0032 | 2025-W07 | 25B0609 | B | HD60 | F | 0.9841 | 0.1613 | 0.1336 | DAM | 24B0059 | 52555 | 29 | 2632 | 2 | released |
| C25-0033 | 2025-W08 | 25B1804 | B | HD60 | F | 0.9834 | 0.2005 | 0.0015 | SIRE | 23B0473 | 52469 | 54 | 2614 | 2 | released |
| C25-0034 | 2025-W08 | 25B1391 | B | HD60 | M | 0.9906 | 0.1979 | 0.1942 | DAM | 24B0611 | 52976 | 44 | 2659 | 4 | released |
| C25-0035 | 2025-W08 | 25B0990 | B | HD60 | F | 0.9894 | 0.1596 | 0.0008 | DAM | 24B0745 | 52104 | 556 | 2596 | 505 | held |
| C25-0036 | 2025-W08 | 25D0116 | D | HD60 | F | 0.9886 | 0.1852 | 0.0008 | SIRE | 23D0264 | 52256 | 31 | 2586 | 3 | released |
| C25-0037 | 2025-W08 | 25D1988 | D | HD60 | M | 0.9825 | 0.232 | 0.23 | SIRE | 23D0203 | 51787 | 1262 | 2598 | 45 | held |
| C25-0038 | 2025-W09 | 25D1433 | D | HD60 | M | 0.9704 | 0.2954 | 0.2147 | DAM | 24D0397 | 51310 | 102 | 2565 | 4 | released |
| C25-0039 | 2025-W09 | 25E1220 | E | HD60 | M | 0.9818 | 0.2678 | 0.2668 | SIRE | 23E0375 | 51911 | 57 | 2589 | 1 | released |
| C25-0040 | 2025-W09 | 25D1216 | D | HD60 | F | 0.9906 | 0.1978 | 0.0019 | DAM | 24D0905 | 52957 | 372 | 2647 | 271 | released |
| C25-0041 | 2025-W09 | 25D0795 | D | HD60 | F | 0.9368 | 0.2068 | 0.0154 | DAM | 24D0497 | 49682 | 779 | 2492 | 575 | held |
| C25-0042 | 2025-W10 | 25D0554 | D | HD60 | F | 0.9873 | 0.2116 | 0.1472 | DAM | 24D1165 | 52385 | 39 | 2632 | 3 | released |
| C25-0043 | 2025-W10 | 25D1405 | D | HD60 | M | 0.9869 | 0.2355 | 0.2326 | DAM | 24D0213 | 52487 | 76 | 2635 | 3 | released |
| C25-0044 | 2025-W10 | 25D1464 | D | HD60 | F | 0.9787 | 0.2361 | 0.0008 | DAM | 24D0767 | 51802 | 646 | 2578 | 588 | held |
| C25-0045 | 2025-W10 | 25B0450 | B | HD60 | F | 0.9837 | 0.1794 | 0.0015 | DAM | 24B0095 | 52395 | 425 | 2608 | 381 | released |
| C25-0046 | 2025-W10 | 25B0509 | B | HD60 | M | 0.9853 | 0.17 | 0.1905 | SIRE | 23B0304 | 52595 | 86 | 2632 | 4 | released |
| C25-0047 | 2025-W11 | 25E0839 | E | HD60 | F | 0.9888 | 0.2726 | 0.0022 | DAM | 24E0738 | 52830 | 843 | 2648 | 745 | held |
| C25-0048 | 2025-W11 | 25D1793 | D | HD60 | M | 0.9909 | 0.2355 | 0.2369 | DAM | 24D0213 | 52920 | 62 | 2646 | 3 | released |
| C25-0049 | 2025-W11 | 25D0928 | D | HD60 | M | 0.9682 | 0.3262 | 0.2912 | DAM | 24D0213 | 51670 | 110 | 2552 | 9 | released |
| C25-0050 | 2025-W11 | 25E0848 | E | HD60 | M | 0.8872 | 0.2521 | 0.2567 | SIRE | 23E0500 | 47467 | 359 | 2349 | 13 | redraw |
| C25-0051 | 2025-W12 | 25B1320 | B | HD60 | F | 0.9769 | 0.1798 | 0.0011 | SIRE | 23B0346 | 52218 | 50 | 2610 | 3 | released |
| C25-0052 | 2025-W12 | 25D1007 | D | HD60 | M | 0.9866 | 0.2344 | 0.227 | DAM | 24D0213 | 52704 | 75 | 2625 | 1 | released |
| C25-0053 | 2025-W12 | 25B0730 | B | HD60 | F | 0.9886 | 0.1642 | 0.0011 | SIRE | 23B0407 | 52731 | 69 | 2623 | 11 | released |
| C25-0054 | 2025-W12 | 25D1567 | D | HD60 | M | 0.9901 | 0.2139 | 0.1926 | DAM | 24D0397 | 52883 | 69 | 2647 | 5 | released |
| C25-0055 | 2025-W12 | 25E0362 | E | HD60 | F | 0.9881 | 0.2727 | 0.0004 | SIRE | 23E0141 | 52862 | 38 | 2652 | 1 | released |
| C25-0056 | 2025-W13 | 25D1727 | D | HD60 | M | 0.9854 | 0.2058 | 0.2334 | DAM | 24D0497 | 52342 | 68 | 2616 | 4 | released |
| C25-0057 | 2025-W13 | 25B1969 | B | HD60 | M | 0.9765 | 0.1878 | 0.1887 | SIRE | 23B0407 | 52120 | 45 | 2595 | 2 | released |

… (385 more rows and more columns in the original file)

## Cover\_note\_SOP-BG-014\_rev4.docx

[Open the file](output/Cover_note_SOP-BG-014_rev4.docx) · Word document, 39 KB

**To:** Patricia Kowalski **About:** SOP-BG-014 rev 4, draft for your approval

**Rev 4 is ready for you to read, and it fits a Tuesday, just.** I put B2648 through it. Rev 3 held all 564. Rev 4 releases 544 the same day and holds 19. The last one is a planned repeat. To reach 544, the hatchery has to re-send P5 and the lab has to re-issue P3 by 10:00. Without both it is 360. There is no slack: nights use 207 of 210 minutes, days 60 of 60, signing 71 of 75. If a batch is worse than B2648, the smallest group waits for the morning.

##### What changed and why

- **Parents: 1.5% of markers with chromosome Z left out, not 500 markers.** Hens do not pass Z to their daughters, so rev 3 held good daughters on every HD60 plate and let most wrong parents through on LD12. The new limit separates all 389 settled cases with a usable call rate.

- **A bad plate stops, not the batch.** On B2648, P3 was loaded turned round and P5 lost 72 line E bands.

- **Nobody opens the manifest in Excel.** That is what turns 26E0200 into 2.6E+201.

- **The sex check is back, the right way round for birds.** Typing the best parent over the record is gone. New checks catch blanks, mixed DNA, dead birds and one bird under two bands.

##### Where I did not go along

- **Arjun, 3% for dams and leave sires alone.** That would release 10 of the 36 wrong hens on file, and 9 of the 11 wrong sires on LD12. He still gets his good daughters back.

- **Angela, none under the wrong name.** I cannot promise it. Full brothers or sisters of the same sex pass every check: 8 of the 13 sib swaps on file would.

- **Josiah, covering for Thuy.** He cannot sign for a map his own lab re-issued. Internal audit already found that once (26-31).

- **Betty, tidying dates in Excel.** The file now goes straight from the handheld.

##### What has to be decided or signed

| **What**                                                                                                                                                                                                         | **Who**                                                            | **By**                |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|-----------------------|
| **Name a third signer in writing** (Form C), filed with Diana. Thuy is away 4 to 15 January. I suggest Arjun, for everything except pen changes he supplied. He would need both Tuesday signing blocks           | You                                                                | 18 Dec                |
| **Save the B2648 evidence.** The handheld drops those scans from 18 December, and the spare DNA goes about 20 December. Re-send P5, keep the DNA, pull the P3 photo                                              | Betty, Josiah                                                      | 17 Dec                |
| **Suspend males 24B0117 and 24B0171.** Their stored genotypes are not theirs and are in the evaluation now. 40 B2648 chicks showed it. Re-bleed both, log it                                                     | Thuy sets, Josiah signs. Thuy out: Josiah sets, third signer signs | Before Tue 15 Dec run |
| **Approve and issue rev 4.** The manifest for the 4 January batch leaves on Thursday 31 December                                                                                                                 | You, Diana                                                         | 30 Dec                |
| **Confirm 25E0058 in PEN-07** and any other mating change since 1 September                                                                                                                                      | Arjun, Betty                                                       | 18 Dec                |
| **Will the lab take dates as the handheld writes them? Is anyone plating on Friday 1 January?**                                                                                                                  | Josiah                                                             | 18 Dec                |
| **Release B2648 or leave it?** It missed selection handling on 10 December. I would release the 313 clean birds once signed, and the rest as the tickets close. Rev 3 is still in force, so this needs your word | You                                                                | Your call             |

**My assumptions.** The limits for blanks, groups and plate failures are judgment, and the mixed-DNA limit for line E on LD12 is provisional. P3 and P5 results are my forecast until GenoPipe is re-run. I added one file you did not ask for: a blank check sheet with plain formulas and no macros. Section 13 of the SOP does the same by hand.

## SOP-BG-014\_rev4\_check\_sheet\_BLANK.xlsx

[Open the file](output/SOP-BG-014_rev4_check_sheet_BLANK.xlsx) · Excel workbook, 439 KB

**Sheet: Start**

| Genotype check sheet, SOP-BG-014 rev 4 |   |   |   |
|---|---|---|---|
| DRAFT. Plain formulas, no macros. Keep this file blank: save a copy for every batch, named like B2701\_checks.xlsx. |   |   |   |
| What to do |   |   |   |
| 1 | Save a copy under the batch name. |   |   |
| 2 | In the copy: Data, From Text/CSV. Pick the export. Set "Data Type Detection" to "Do not detect data types". Load. |   |   |
| 3 | Click in the loaded table, Ctrl+A, Ctrl+C. Go to tab Export, click A1, Paste Special, Values. "batch" must land in A1. |   |   |
| 4 | Do the same for the manifest (tab Manifest) and the hatch roster (tab Roster). |   |   |
| 5 | Come back here. All five tests below must say OK. The sheet takes a few seconds to work everything out. |   |   |
| 6 | Tab Plates: do what it says. Tab Birds: filter Result. Tab Handover: finish it and print it. |   |   |
| 7 | When a ticket is signed, pick the outcome in the yellow column on tab Birds. The column Final is what goes on the release list. |   |   |
| Was it pasted right? |   |   |   |
|   | Test | Result | If it is not OK |
| 1 | Headings are in row 1 on all three tabs | NOT OK | Paste again with A1 selected |
| 2 | Export has 576 rows | 0 rows | A short export: do check 1 on tab Plates |
| 3 | Manifest is in the same order as the export | empty | Wrong manifest version. Use the one the lab ran |
| 4 | Roster bands came in as text | empty | The roster was opened by double-click. Import it again |
| 5 | Dates can be read | empty | Dates should look like 11/19/2026 or 2026-11-19 |
| Batch count |   |   |   |
|   | Result now | Samples |   |
|   | Release | 0 |   |
|   | Hold | 0 |   |
|   | Redraw | 0 |   |
|   | Not used (planned repeat) | 0 |   |
|   | On a stopped plate | 0 |   |
|   | Total birds | 0 |   |
| If this file breaks, use section 9 of the manual: the same checks with filters and two typed sums. |   |   |   |

**Sheet: Export**

(empty)

**Sheet: Manifest**

(empty)

**Sheet: Roster**

(empty)

**Sheet: Pens**

| Pen list, line E: every male that could be the sire |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Add a replacement male the day you hear of him. Do not take the old one out until chicks from his eggs have all hatched. Needs a signed ticket. |   |   |   |   |   |   |
| Pen | Male 1 | Male 2 | Male 3 | Male 4 | Male 5 | Note |
| PEN-05 | 25E0012 | 25E0019 | 25E0026 |   |   | Mating plan 2026-F2 |
| PEN-07 | 25E0033 | 25E0037 | 25E0040 | 25E0058 |   | 25E0033 found dead 22 Sep 2026. 25E0058 put in the same afternoon (hatchery desk e-mail, 10 Dec 2026). Ticket still to be signed |
| PEN-09 | 25E0041 | 25E0046 | 25E0049 |   |   | Mating plan 2026-F2 |
| PEN-11 | 25E0052 | 25E0055 | 25E0057 |   |   | Mating plan 2026-F2 |
| PEN-14 | 25E0063 | 25E0066 | 25E0071 |   |   | Mating plan 2026-F2 |

**Sheet: Limits**

| Limits, SOP-BG-014 rev 4 |   |   |
|---|---|---|
| Do not change these. They change only with a new revision of the SOP. |   |   |
| Check | Limit | Rule |
| 2 Water: call\_rate below | 0.2 | At or above: stop the plate |
| 4 Blanks on one plate | 10 | This many or more: stop the plate |
| 5 call\_rate | 0.9 | Below: redraw |
| 10 z\_het | 0.06 | This or more = cock. Below = hen |
| 11, 12 mismatch % | 1.5 | Above: hold |
| 13 Same cause | 3 | This many or more: one group ticket |
| 14 Single failures on one plate | 10 | This many or more: stop the plate |
| 8 LD12 B | 0.32 | auto\_het above: redraw |
| 8 LD12 D | 0.35 | auto\_het above: redraw |
| 8 LD12 E | 0.4 | auto\_het above: redraw. Provisional |
| 8 HD60 B | 0.23 | auto\_het above: redraw |
| 8 HD60 D | 0.265 | auto\_het above: redraw |
| 8 HD60 E | 0.32 | auto\_het above: redraw |

**Sheet: Plates**

| Plate checks. Do these first |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| STOP = nothing on that plate is released tonight. The other plates carry on. |   |   |   |   |   |   |   |   |   |
| Plate | 1 Rows | Birds | 2 Water: call\_rate in H12 | 3 REF D06 matches | 4 Blanks | Looks turned round? | Single failures (check 14) | Result | Why |
| P1 | 0 | 0 |   |   | 0 |   | 0 |   |   |
| P2 | 0 | 0 |   |   | 0 |   | 0 |   |   |
| P3 | 0 | 0 |   |   | 0 |   | 0 |   |   |
| P4 | 0 | 0 |   |   | 0 |   | 0 |   |   |
| P5 | 0 | 0 |   |   | 0 |   | 0 |   |   |
| P6 | 0 | 0 |   |   | 0 |   | 0 |   |   |

**Sheet: Birds**

| plate | well | band | type | chip | line | call\_rate | auto\_het | z\_het | recorded sex | recorded hen | recorded male or pen | best\_sire | dam mismatch % | sire mismatch % | 4 not on roster |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   | 0 |

… (517 more rows and more columns in the original file)

**Sheet: Handover**

| Night to day handover, genotype checks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Batch |   | Night of | \_\_\_\_\_\_\_\_\_\_\_\_ | Finished at | \_\_\_\_\_\_\_\_ |   |
| 1. Plates |   |   |   |   |   |   |
| Plate | Result | Why |   | Ticket no. | Sent to | Back by |
| P1 |   |   |   |   |   |   |
| P2 |   |   |   |   |   |   |
| P3 |   |   |   |   |   |   |
| P4 |   |   |   |   |   |   |
| P5 |   |   |   |   |   |   |
| P6 |   |   |   |   |   |   |
| 2. Groups (3 or more birds, one cause) |   |   |   |   |   |   |
| No. | Failing for | Birds | Most of them fit | Ticket no. | To | Done? |
| 1 |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |
| 3. Single birds held or for redraw |   |   |   |   |   |   |
| No. | Plate, well | Band | Result | Number seen | Question for | Answer |
| More than 26? Print tab Birds filtered on Result and staple it on. |   |   |   |   |   |   |
| 4. Not finished tonight. Start here |   |   |   |   |   |   |
| 5. Expect between 06:50 and 10:00 (new files, re-runs) |   |   |   |   |   |   |
| 6. Places used on the redraw list:  \_\_\_\_\_\_ of 12 |   |   |   |   |   |   |
| Night desk (sign) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Day desk (read, time) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |

**Sheet: Contacts**

| Contact list for SOP-BG-014 |   |   |   |   |   |
|---|---|---|---|---|---|
| From desk\_clock\_and\_cover.xlsx, sheet Desk cover. May be changed without a new revision. Fill in the empty cells. |   |   |   |   |   |
| Role in the SOP | Week of 4 Jan 2027 | Week of 11 Jan 2027 | Week of 18 Jan 2027 | Phone or e-mail | When reachable |
| Night desk | Austin Tran | Austin Tran | Austin Tran |   | 22:00 to 06:00 |
| Day desk | Nancy Davis | Nancy Davis | Nancy Davis |   | Genotype checks Tue 10:00 to 11:00 |
| Hatchery desk | Betty Campbell | Betty Campbell | Betty Campbell |   | From 06:30 |
| Array lab | Josiah Peterson | Josiah Peterson | Josiah Peterson | ext. 4417 | From 07:00 |
| Data steward | On leave | On leave | Thuy Moreno |   | Tue 08:30 to 09:00, 12:30 to 13:15 |
| Deputy data steward | Josiah Peterson | Josiah Peterson | Josiah Peterson | ext. 4417 | As the steward |
| Named signer (DM-POL-07 3.3) |   |   |   |   | Manager to name in writing. Tue, same two blocks |
| Evaluation team | Arjun Ramos | Arjun Ramos | Arjun Ramos |   | Lock is Tue 14:00 |
| Manager, Breeder Genomics | Patricia Kowalski | Patricia Kowalski | Patricia Kowalski |   |   |
| Document Control | Diana Johnson | Diana Johnson | Diana Johnson |   |   |

## SOP-BG-014\_rev4\_genotype\_checks\_DRAFT.docx

[Open the file](output/SOP-BG-014_rev4_genotype_checks_DRAFT.docx) · Word document, 278 KB

**GENOTYPE CHECKS: WALL CARD**

**In doubt, hold it.** Holding needs no signature. A held bird is still evaluated, on its pedigree. A wrong genotype does more harm than none.

[TABLE]

**Never** open a .csv by double-click. **Never** type over a sire, a dam or a band. **Never** release a blank.

| **Mon 22:00**     | **Tue 05:30**    | **06:30**         | **07:00**         | **08:30**       | **10:00**        | **12:00**          | **12:30**       | **14:00** |
|-------------------|------------------|-------------------|-------------------|-----------------|------------------|--------------------|-----------------|-----------|
| Night desk starts | Handover printed | Hatchery re-sends | Lab re-issues map | Signing, 30 min | Day desk, 60 min | Redraw list closes | Signing, 45 min | **LOCK**  |

Tonight: plates, then groups with the most birds, then list the single birds. Nothing here needs a phone call at night.

Genotype checks before release

Procedure and user manual, from the manifest leaving the hatchery desk to the signed release list.

| **Document**         | SOP-BG-014                                                                                      |
|----------------------|-------------------------------------------------------------------------------------------------|
| **Revision**         | 4, DRAFT until Document Control issues it                                                       |
| **Effective**        | Proposed Thursday 31 December 2026, before the manifest for the 4 January batch goes to the lab |
| **Owner**            | Manager, Breeder Genomics                                                                       |
| **Replaces**         | Rev 3, 12 April 2021                                                                            |
| **Read with**        | DM-POL-07 rev 2. GenoPipe 4.2 field guide. Check sheet SOP-BG-014_rev4_check_sheet_BLANK.xlsx   |
| **Limits**           | First review 31 March 2027. See section 15                                                      |
| **Names and phones** | Contact list, last tab of the check sheet. It can change without a new revision                 |

| **Approval**                      | **Name** | **Signature** | **Date** |
|-----------------------------------|----------|---------------|----------|
| Manager, Breeder Genomics (owner) |          |               |          |
| Data steward or deputy            |          |               |          |
| Document Control (issue)          |          |               |          |

##### Change history

[TABLE]

##### What is where

| **If you are**          | **Read**              |
|-------------------------|-----------------------|
| Hatchery desk           | Section 3 (one page)  |
| Night desk              | Sections 4 to 8       |
| Day desk                | Sections 9, 11 and 12 |
| Signing                 | Sections 10 and 12    |
| Without the check sheet | Section 13            |

#### 1. What this is for

A genotype is only useful if it belongs to the bird it is filed under. These checks find the ones that do not, or might not, before the evaluation file locks on Tuesday at 14:00. Everything that is right goes. Everything in doubt waits, bird by bird or plate by plate. The rest of the batch is never held back for it.

This covers every pedigree hatch batch, on the LD12 and HD60 chips.

| **Who**                 | **Does what**                                                                                                              |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------|
| **Hatchery desk**       | Sends the manifest unopened. Answers questions about bands and birds. Owns the manifest, the roster and the mating records |
| **Array lab**           | Plates and loads. Re-issues a plate map when it was wrong. Owns the plate map                                              |
| **Night desk**          | Runs the checks, stops plates, writes group tickets, lists single birds, hands over                                        |
| **Day desk**            | Checks re-run plates, traces what can still go today, makes the redraw list and the release list                           |
| **Data steward**        | Signs changes and the release list. Sets breeding birds SUSPENDED                                                          |
| **Deputy data steward** | The same when the steward is away                                                                                          |
| **Named signer**        | Signs when neither of them may. Named in writing beforehand (Form C)                                                       |
| **Evaluation team**     | Takes the signed list. May change the order of the redraw list                                                             |

**Words used here.** Hold: the bird stays off this week's release list. Stop a plate: hold all 94. Redraw: take a fresh sample. Release: goes on the list. Sire UNKNOWN: the bird goes, without a sire. Check sheet: the Excel file that does the sums. Share: the folder the lab and GenoPipe write to.

#### 2. The week

| **When**               | **What**                                                                           | **Who**            |
|------------------------|------------------------------------------------------------------------------------|--------------------|
| Wed and Thu            | Birds sampled, bands scanned                                                       | Hatchery crew      |
| Thu 15:00              | Manifest on the lab share                                                          | Hatchery desk      |
| Fri                    | DNA plated, plates loaded and photographed                                         | Array lab          |
| Mon 21:30              | Export lands on the share                                                          | Automatic          |
| Mon 22:00 to Tue 06:00 | Genotype checks, 210 minutes set aside                                             | Night desk         |
| Tue 06:30              | Hatchery can re-send a manifest, 20 minutes. It starts the re-run itself           | Hatchery desk      |
| Tue 07:00              | Lab can re-issue a plate map, 2 hours from the ticket. It starts the re-run itself | Array lab          |
| Tue 08:30 to 09:00     | Signing, first block                                                               | Steward or deputy  |
| Tue 10:00              | Last moment for a new file. A re-run takes 45 minutes                              | Hatchery desk, lab |
| Tue 10:00 to 11:00     | Re-run plates and last single birds                                                | Day desk           |
| Tue 12:00              | Redraw list closes                                                                 | Day desk           |
| Tue 12:30 to 13:15     | Signing, second block, with the release list                                       | Steward or deputy  |
| Tue 14:00              | Evaluation file locks                                                              | Evaluation team    |

A plate that is not back by 10:45 goes on next week's list. The other plates go today.

#### 3. Hatchery desk: sending the manifest

**By Thursday 15:00. Do not open the .csv by double-click, and do not change the dates.** Excel reads band 26E0200 as a number and saves it as 2.6E+201. The bird is then lost. It only happens to line E, and it has cost us plate P5 three times this year.

##### Send it

1.  Put the handheld in the cradle. It drops the .csv.

2.  Copy the .csv to the lab share. Do not open it first. Leave the dates as the handheld writes them.

3.  In the same e-mail, write down any male or hen that died, moved or was replaced this week, with the date. Write "no changes" if there were none.

##### Look at it, without harming it

1.  Open Excel with an empty sheet. **Data**, then **From Text/CSV**. Pick the file on the share.

2.  Set **Data Type Detection** to **Do not detect data types**. Click **Load**. The file itself is not touched.

3.  Check the five things below.

4.  Close Excel. If it asks to save, say **Don't Save**.

|        | **Check**                                                   | **Good**                                      | **Bad**                                                                  |
|--------|-------------------------------------------------------------|-----------------------------------------------|--------------------------------------------------------------------------|
| **H1** | The file went straight from the handheld                    | Nobody saved it in Excel                      | Send it again from the handheld                                          |
| **H2** | Rows for each plate (filter on plate, count is bottom left) | 96: 94 birds, REF in D06, NTC in H12          | 93 birds, or 95                                                          |
| **H3** | Every band                                                  | 26, then B, D or E, then four digits. 26E0200 | 2.6E+201                                                                 |
| **H4** | The same band twice                                         | Only if the note says "repeat of"             | 26B0457 in B05 and in C05. Scan both birds again before they are plated  |
| **H5** | Matings                                                     | Any change is in the e-mail                   | 25E0058 went into PEN-07 in September and never got onto the mating plan |

Found something wrong? Put it right on the handheld and export again as **\_v2**. Never type in the file. The handheld keeps its copy for 30 days.

##### Tuesday 06:30

Open the night desk's message first. It tells you what is needed and for which plate.

- **Manifest to re-send:** from the handheld, as \_v2, then start the GenoPipe re-run for that plate. Done by 06:50, the plate is back by 07:35.

- **Bird to look at:** read the band on the leg. Say what sex it is. Say if you cannot tell. Answer by 10:00.

- **Was it bled?** Say yes, no or don't know. "Don't know" is a fine answer, the bird just waits.

#### 4. Night desk: the order of work

| **When** | **What**                                                                                           | **Minutes** |
|----------|----------------------------------------------------------------------------------------------------|-------------|
| 22:00    | Load the files into the check sheet. Plate checks 1 to 4. Bird checks 5 to 12. Ten minutes a plate | 60          |
| 23:00    | Tickets for stopped plates, so the hatchery and the lab find them at opening                       | 30 each     |
| Then     | Group tickets, most birds first                                                                    | 30 each     |
| Then     | Single birds: check they are on the list, write who to ask. **No tracing**                         | 1 each      |
| By 05:30 | Finish the handover sheet, print it, send the tickets                                              | 10          |

B2648 (two stopped plates, two groups, 17 single birds) comes to 207 of the 210 minutes. If you run short, stop tracing at 05:00 and write the handover.

##### Load the files

1.  Save a copy of the blank check sheet under the batch name, for example B2701_checks.xlsx.

2.  In the copy: **Data**, **From Text/CSV**, pick the export. **Data Type Detection: Do not detect data types**. **Load**.

3.  Click in the loaded table. Ctrl+A, Ctrl+C. Go to the tab Export, click A1, **Paste Special, Values**. The word "batch" must be in A1.

4.  Do the same with the manifest and with today's hatch roster.

5.  Tab Start: all five tests must say OK. If one does not, paste again.

The tab **Plates** gives checks 1 to 4 and 14. The tab **Birds** gives checks 5 to 12, with the result in one column. The tab **Handover** fills itself in.

##### What can wait for the morning

- Every single bird. Hold it and list it.

- Every question for the hatchery or the lab. Send the ticket, they open at 06:30 and 07:00.

- Any group you did not get to. Write it under "Not finished".

- Anything you are not sure of. Hold it and say why.

**What cannot wait:** the tickets for stopped plates. Without them at opening, the plate does not make it by 14:00.

##### The export is late

Look again every hour. Do plate checks and plate tickets first, whatever time it lands. If it is not there by 05:30, write that on the handover sheet. The day desk does the plate checks at 10:00 and releases the plates it can finish.

#### 5. Plate checks

Do these before you look at a single bird. On a bad plate some birds still pass by luck. On B2648, four birds on the turned plate passed every bird check with another bird's DNA.

##### Check 1. Rows

| **Look at**          | Tab Plates, columns Rows and Birds          |
|----------------------|---------------------------------------------|
| **Fine if**          | 96 rows and 94 birds on each plate          |
| **If not, it means** | The file is cut short or rows were lost     |
| **Do**               | Stop the plate. Ticket to the hatchery desk |
| **Who**              | Night desk                                  |
| **From B2648**       | All six plates have 96 and 94               |

##### Check 2. Water

| **Look at**          | Row H12, call_rate                                                                                   |
|----------------------|------------------------------------------------------------------------------------------------------|
| **Fine if**          | Below 0.20                                                                                           |
| **If not, it means** | H12 is plain water. If it reads like a bird, DNA got into it, or the wells are not what the map says |
| **Do**               | Stop the plate. Ticket to the array lab. First look at A01 and E07, see the picture                  |
| **Who**              | Night desk, then array lab                                                                           |
| **From B2648**       | P3 H12 reads 0.982. The other five read 0.040 to 0.070                                               |

##### Check 3. Reference bird

| **Look at**          | Row D06, dup_well                                                                                           |
|----------------------|-------------------------------------------------------------------------------------------------------------|
| **Fine if**          | It names D06 on another plate                                                                               |
| **If not, it means** | The same cock, JF07, sits in D06 on every plate. If D06 does not match, the wells are not what the map says |
| **Do**               | Stop the plate. Ticket to the array lab                                                                     |
| **Who**              | Night desk, then array lab                                                                                  |
| **From B2648**       | P3 D06 matches nothing. P3 E07, filed as hen 26D1198, matches JF07 at 0.994                                 |

(picture)

**Turned round.** The robot takes a plate either way and only reads the barcode. The REF then shows up in E07 and the water in A01. Every bird carries the DNA from the opposite well. Tell the lab exactly this:

| Ticket to the lab, B2648 P3. H12 should be water and reads 0.982. D06 should be JF07 and matches nothing. A01 reads 0.081, like water. E07 matches JF07 on P2 at 0.994. Looks turned round. Please check the loader photo and re-issue the map. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### Check 4. Band not on the roster

[TABLE]

#### 6. Bird checks

In this order. The first check that fails decides, and you stop there for that bird. The tab Birds shows it in the column Result.

##### Check 5. Call rate

| **Look at**          | call_rate                                                              |
|----------------------|------------------------------------------------------------------------|
| **Fine if**          | 0.90 or more                                                           |
| **If not, it means** | Too little DNA was read. Below 0.90 the other checks cannot be trusted |
| **Do**               | Redraw list. No tracing                                                |
| **Who**              | Night desk lists it, day desk books it                                 |
| **From B2648**       | 26D1274 at 0.793: redraw. 26B0662 at 0.915: fine                       |

##### Check 6. Band used twice

[TABLE]

##### Check 7. Dead before it was sampled

| **Look at**          | Roster status and status_date, against sample_date in the manifest                                                               |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **Fine if**          | Alive, or died after the sample date                                                                                             |
| **If not, it means** | The blood is from another bird                                                                                                   |
| **Do**               | Hold. Ask whose blood it is. No redraw until you know                                                                            |
| **Who**              | Night desk, then hatchery desk                                                                                                   |
| **From B2648**       | 26D1425 died 15 November, sampled 19 November. Parents and sex fit, so nothing else shows it. Ask if her sister 26D1430 was bled |

##### Check 8. Two birds' DNA in one tube

[TABLE]

##### Check 9. Same DNA under two bands

| **Look at**          | dup_well filled, and the other well has a different band                                                                                |
|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| **Fine if**          | Blank, or a planned repeat (check 6)                                                                                                    |
| **If not, it means** | One bird was put in twice. The other was never put in                                                                                   |
| **Do**               | Hold and redraw the bird whose recorded parents do not fit. Release the one whose parents do. If that does not separate them, hold both |
| **Who**              | Night desk                                                                                                                              |
| **From B2648**       | P4 H08 (26D1332) and P4 A10 (26D1341) agree at 0.994. The DNA fits the parents of 26D1341. So 26D1341 goes and 26D1332 is redrawn       |

##### Check 10. Sex

[TABLE]

##### Check 11. Dam

| **Look at**          | Dam mismatch %. The check sheet works it out                                                              |
|----------------------|-----------------------------------------------------------------------------------------------------------|
| **Fine if**          | 1.5 or less                                                                                               |
| **If not, it means** | The hen on record is not the mother, or it is the wrong bird                                              |
| **Do**               | Hold. Look at the wells next to it: if each bird fits the other's parents, they were swapped              |
| **Who**              | Night desk                                                                                                |
| **From B2648**       | 26B0568 (P2 A04) reads 5.2, 26B0570 (P2 B04) reads 5.6. Each fits the other's parents. Swapped, both held |

##### Check 12. Sire

| **Look at**          | Sire mismatch %. Line E also: best_sire                                                                                                                        |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Fine if**          | 1.5 or less. Line E: best_sire is also one of the males on the pen list                                                                                        |
| **If not, it means** | The male on record is not the father                                                                                                                           |
| **Do**               | Hold. Are there 3 or more with the same male? Go to check 13. One or two, with dam and sex right: ask the steward to mark the sire UNKNOWN. Then the bird goes |
| **Who**              | Night desk, then steward                                                                                                                                       |
| **From B2648**       | 26E0335: dam and sex fit, best sire 25E0041 is a PEN-09 male, the record says PEN-11. Released with sire UNKNOWN                                               |

##### Why the old count of 500 went wrong

A hen passes her Z chromosome to her sons only. So every daughter shows hundreds of Z markers that do not fit her own mother. Rev 3 counted those. It held good daughters every time HD60 was in the batch. On LD12, with far fewer markers, 500 was so high that most wrong parents got through. Rev 4 leaves Z out and uses a percentage, so one limit works for both chips.

| **Bird**                  | **Rev 3 count** | **Rev 4 sum**                        | **Reads** | **Rev 3** | **Rev 4** |
|---------------------------|-----------------|--------------------------------------|-----------|-----------|-----------|
| 26D1499, HD60, right hen  | 607             | (607 - 547) / (52,511 - 2,639) x 100 | 0.12%     | Held      | Released  |
| 26D1297, LD12, wrong male | 377             | (377 - 17) / (11,628 - 640) x 100    | 3.28%     | Released  | Caught    |

#### 7. Groups: one cause, one ticket

Before you trace anyone, look for what the failed birds share. Chicks of one hen sit side by side on the plate, so groups are easy to see.

##### Check 13. Three or more birds with the same hen, male or pen

| **Look at**          | Tab Birds, columns Group and Group size. Tab Handover lists them       |
|----------------------|------------------------------------------------------------------------|
| **Fine if**          | Fewer than 3                                                           |
| **If not, it means** | One cause behind all of them                                           |
| **Do**               | One ticket with a list of birds. Use the table below to find the cause |
| **Who**              | Night desk                                                             |
| **From B2648**       | 40 birds on P1 and P2 came down to one ticket. So did 7 birds on P4    |

[TABLE]

**The parent file** is parent_reference_tests.csv. Import it like the others. The sum is the same: (os_opp - os_opp_z) / (os_cmp - os_cmp_z) x 100 for his sire, and the od\_ columns for his dam. If only one of the two is above 1.5%, write that on the ticket and let the steward decide.

**Best sire is a hint, never a correction.** Nobody types it over the record. In B2648 it would have put the wrong male on all 40 chicks of 24B0117 and 24B0171.

##### Check 14. Too many single failures on one plate

| **Look at**          | Tab Plates, column Single failures                                   |
|----------------------|----------------------------------------------------------------------|
| **Fine if**          | Fewer than 10, after the groups are taken out                        |
| **If not, it means** | Something is wrong with the plate that the controls did not show     |
| **Do**               | Stop the plate. Ticket to the array lab with the wells               |
| **Who**              | Night desk, then array lab                                           |
| **From B2648**       | P1 has 5, P4 has 6. Both carry on, and the birds are held one by one |

#### 8. Handover, night to day

Print the tab **Handover** by 05:30 and leave it on the desk. E-mail the file to the day desk, the hatchery desk and the lab. Plates, groups and single birds are filled in for you. Write in the ticket numbers, who you asked, and what is not finished. This is B2648, filled in:

| **Night to day handover. Batch B2648. Finished at 01:30** |                                                               |                     |                                           |
|-----------------------------------------------------------|---------------------------------------------------------------|---------------------|-------------------------------------------|
| **1. Plates**                                             |                                                               |                     |                                           |
| P1, P2, P4, P6                                            | OK                                                            |                     |                                           |
| P3                                                        | STOP. Turned round                                            | Ticket 1, array lab | Map by 09:00, re-run by 09:45             |
| P5                                                        | STOP. 72 bands not on roster                                  | Ticket 2, hatchery  | Manifest by 06:50, re-run by 07:35        |
| **2. Groups**                                             |                                                               |                     |                                           |
| 24B0117, 24B0171                                          | 40 birds, P1 and P2                                           | Ticket 3, steward   | Suspend both males. Chicks go             |
| 24D0308, hen 25D0114                                      | 7 birds, P4                                                   | Ticket 4, steward   | Sire UNKNOWN. Chicks go                   |
| **3. Single birds**                                       |                                                               |                     |                                           |
| For redraw                                                | 26B0452, 26B0481, 26D1274, 26D1287, 26D1408, 26D1332, 26E0318 | Day desk            |                                           |
| Swapped pairs                                             | 26B0568 and 26B0570. 26D1267 and 26D1268                      | Hatchery            | Can you sex 1267 and 1268 by hand?        |
| Band questions                                            | 26B0457 twice. 26D1829 not on roster                          | Hatchery            | Was 26B0458 bled? Is 1829 really 26D1289? |
| Bird questions                                            | 26B0505 sex. 26D1425 dead                                     | Hatchery            | Cock or hen? Was 26D1430 bled?            |
| **4. Not finished**                                       |                                                               |                     |                                           |
| 26E0335                                                   | Sire from another pen. Dam and sex fit                        | Day desk            | Single ticket, sire UNKNOWN               |
| **5. Look at first**                                      |                                                               |                     |                                           |
| 10:00                                                     | P3 and P5 after the re-run                                    | Day desk            | 20 minutes                                |
| **6. Redraw places**                                      |                                                               |                     |                                           |
| 11 of 12                                                  | 2 males, 1 from each pair, 26B0457, and 6 of the 7 above      | Day desk            | 26E0318 waits. Keep one place for P3      |

#### 9. Day desk, Tuesday 10:00 to 11:00

1.  Read the handover. Collect the answers from the hatchery desk and the lab.

2.  **Re-run plates first.** Save the check sheet as \_v2. Paste the new rows over the old rows of that plate in the tabs Export and Manifest. Do plate checks and bird checks again. 10 minutes a plate.

3.  **Then single birds that can still go today**, 10 minutes each. First those that only need a signature, then those the hatchery has answered. Leave the rest on hold.

4.  Write the redraw list and send it to the hatchery desk **before 12:00** (section 11).

5.  Make the release list and take it to the signer **by 12:30** (section 12).

6.  After each signature, pick the outcome in the yellow column on the tab Birds.

On B2648 the P3 re-run shows two new birds: 26D1208 at call rate 0.841 (redraw) and 26D1212, a cock on record that reads hen (hold). P5 shows 26E0267, a hen on record that reads cock (hold).

**The plate is not back by 10:45?** Leave it off. It can go on next Tuesday's list.

#### 10. Signing

You sign what is on the ticket, and the ticket must carry the evidence. If it does not, send it back. A genotype is enough to open a ticket. It is never enough to close one.

| **Ticket**                    | **What you need to see**                                                        | **What closes it**                                                 | **Who cannot sign**                            | **Min.** |
|-------------------------------|---------------------------------------------------------------------------------|--------------------------------------------------------------------|------------------------------------------------|----------|
| New plate map                 | The control wells, before and after                                             | Loader photograph (kept 60 days)                                   | The deputy, when he or she leads the array lab | 10       |
| New manifest                  | The bad bands, and the list after the re-run                                    | Original scan (kept 30 days on the handheld)                       | Anyone who found it or re-sent it              | 10       |
| Breeding bird SUSPENDED       | Own-sire and own-dam %. The list of chicks and who they fit                     | Fresh sample from that bird                                        | Whoever sets it. Steward sets, deputy signs    | 10       |
| Sire UNKNOWN, group or single | Sire %, dam %, sex. The bird itself must not be in doubt                        | AI sheet or pen record. Stays open until then, the bird still goes | Whoever found it or asked for it               | 10 or 3  |
| Male added to a pen           | Hatchery diary or e-mail with the date                                          | The same                                                           | Whoever supplied it                            | 10       |
| Sex or band corrected         | The number, and what the hatchery saw                                           | The bird in the hand, or the original scan                         | Anyone who found it or looked                  | 3        |
| Release list                  | Count per plate. Every sire UNKNOWN has a signed ticket. No stopped plate on it | Your signature                                                     | See below                                      | 15       |

**Nobody signs a change they found, asked for, supplied or carried out** (DM-POL-07 3.2). There is no verbal delegation.

- **Steward here:** the steward signs. The deputy signs suspensions, because the steward sets them.

- **Steward away:** the deputy signs. If the deputy leads the array lab and the lab re-issued a map, the **named signer** signs that map and the release list for that plate. The deputy signs the list for the other plates.

- **Deputy sets a breeding bird SUSPENDED:** the named signer signs it.

- **Sire UNKNOWN:** the day desk types it in after the steward has signed.

- **Nobody left who may sign:** it waits. The birds stay on hold and the rest go.

The named signer needs the same two blocks on Tuesday. The Manager names one in writing with Form C before the steward goes on leave.

##### First block or second?

08:30: plates and groups, they free the most birds. 12:30: late maps, single birds, then the release list. B2648 takes 30 of the 30 minutes and 41 of the 45.

#### 11. Redraw list

12 places, birds and breeding birds together. One tube, one place. On the list by Tuesday 12:00, the result is in the Monday export 13 days later, in time for selection handling that Thursday. After 12:00 it comes a week later, which is too late for that hatch.

Fill the places in this order:

1.  Breeding birds. One wrong genotype there goes into every chick.

2.  **One** bird from each swapped pair, or from a band used twice. One tube settles two birds.

3.  Birds on the HD60 plate. They are the top-ranked ones.

4.  The rest, in plate order.

More than 12? Tell the evaluation team before 11:30, they may change the order. The bird that misses out is first next time. Do not book a bird that only needs looking at, or one that is dead. B2648 needed 13: 26E0318 was left as first reserve.

#### 12. Release list

1.  In the tab Birds, filter **Final** on RELEASE and RELEASE sire UNKNOWN.

2.  Copy plate, well and band into Form B or a new sheet, as values. After a re-issued map, use the well on the new map.

3.  Leave out: anything on hold or redraw, stopped plates, the LD12 row of a planned repeat.

4.  Count per plate. The count must match the check sheet: released + held + redraw + not used = 94.

5.  Signer reads and signs. One list for the batch, or one for each signer.

6.  Day desk sends it to the evaluation team before 14:00, with the list of birds released as sire UNKNOWN.

B2648: 544 released (8 of them sire UNKNOWN), 19 held, 1 planned repeat not used. That is 564.

#### 13. Without the check sheet

If the Excel file breaks, all checks can be done with filters. Import the export as in section 4, then:

1.  Add a column **dam %** and type next to the first sample (row 3 after the import): **=(R3-T3)/(Q3-S3)\*100** Fill it down.

2.  Add a column **sire %** and type in the same row: **=(M3-O3)/(L3-N3)\*100** For line E use **=(W3-Y3)/(V3-X3)\*100** Fill it down. The REF, NTC and blank rows give an error. That is fine.

3.  Filter sample_type on REF and NTC: checks 2 and 3. Filter sire_tested on blanks: check 4.

4.  Filter call_rate below 0.90: check 5. Conditional Formatting, Duplicate Values on band: check 6. Filter dup_well on not blank: check 9.

5.  Filter chip and line, then auto_het above the limit: check 8.

6.  Filter rec_sex on F and z_het 0.06 or more. Then M and below 0.06: check 10.

7.  Filter dam % and sire % above 1.5: checks 11 and 12. Line E: filter best_sire and compare with the pen list.

8.  In the roster, filter status on DEAD and CULL. Look each one up in the manifest: check 7.

These sums use the column letters of the GenoPipe 4.2 export: L to O are the sire counts, Q to T the dam counts, V to Y the best sire counts. If the filters on numbers do not work, select the column, then **Data**, **Text to Columns**, **Finish**. Do not do that to the band column.

#### 14. What these checks cannot see

A bird swapped with a full brother or sister **of the same sex** passes everything. Both parents fit and the sex fits. Of the 13 swaps of this kind we have settled, 5 differed in sex and would be caught, 8 would not. Only care at the cage, and the random audit redraws, find these. So a released bird is very likely right. It is not certain.

##### Something released turns out wrong

Write it in the incident log within one working day and tell the evaluation team. Say which batches it was in. This goes for breeding birds too.

**Keep:** tickets seven years. Export, manifest, check sheet, handover and signed lists two years, with the old versions next to the new ones.

#### 15. Where the limits come from

All limits are looked at again by **31 March 2027** by the owner and the data steward, and sooner if a check lets a wrong bird through. The workbook behind this SOP has the cases and the sums.

| **Check**           | **Limit**        | **Where it came from**                                                                                                                                                                 |
|---------------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2 Water             | 0.20             | Rev 3. Good wells 0.04 to 0.07, failures 0.61 and 0.98                                                                                                                                 |
| 3 REF, 9 same DNA   | 0.90 agreement   | Built into GenoPipe. Matches on B2648 read 0.993 or more                                                                                                                               |
| 4 Blanks            | 10               | Judgment. 54, 61 and 72 when a manifest was bad, 1 for a single slip                                                                                                                   |
| 5 Call rate         | 0.90             | Rev 3, tested on 335 right parents. Below 0.90 the parent check gives false alarms, 6 in 26. At 0.90 or more, none in 309                                                              |
| 8 auto_het          | By chip and line | Halfway between clean and mixed in 442 settled cases. Only 2 to 6 mixed ones in each group. **LD12 line E, 0.40, is provisional:** no mixed case seen yet. Look again at the first one |
| 10 z_het            | 0.06             | Settled cases: hens up to 0.025, cocks from 0.094                                                                                                                                      |
| 11, 12, 13 mismatch | 1.5%             | Settled cases at call rate 0.90 or more: 309 right parents up to 1.04%, 80 wrong parents from 1.93%                                                                                    |
| 13 Group            | 3 birds          | Judgment. Smallest real group so far is 4                                                                                                                                              |
| 14 Single failures  | 10 a plate       | Judgment, about one in ten. B2648 plates that carried on have 2 to 6                                                                                                                   |
| Redraws             | 12 places        | Array lab, next array run                                                                                                                                                              |

#### Form A. Ticket

One cause, one ticket. Number: next free GT-yy-nnnn.

[TABLE]

#### Form B. Release list, cover

Attach the list: batch, plate, well, band, and sire UNKNOWN where it applies.

… (the rest is in the original file)
