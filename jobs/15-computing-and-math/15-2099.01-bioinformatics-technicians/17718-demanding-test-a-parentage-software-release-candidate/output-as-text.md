# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## memo\_to\_GW.docx

[Open the file](output/memo_to_GW.docx) · Word document, 39 KB

**MEMO**  
**To:** Guadalupe Whitfield **From:** Bioinformatics Technician **Date:** May 18, 2026  
**Re:** SireLine 3.0.0rc2, and the Consortium job (PO MAPC-2026-031)

**Use rc2 for all three commands, but only with the input changes below.** As delivered it fails QP-07 on all three. 2.4.1 fails on freq and kin. **One report we have already sent is wrong: see action 1.**

| **Command** | **Decision**                    | **Why**                                                                                                                                         |
|-------------|---------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| freq        | Accept rc2 with change A        | As delivered, HE is out at 5 of 12 loci. With A, all 12 match the reference. 2.4.1 is out at 8.                                                 |
| assign      | Accept rc2 with changes A, B, C | As delivered, 1 wrong parent at 95% and 4 true parents lost. With A to C, 28 of 28 right and none wrong. 2.4.1 passes, but it got AP0357 wrong. |
| kin         | Accept rc2 with changes D, E    | As delivered, 77 of 139 living birds are out. With D and E, all match. 2.4.1 has 32 out, and changing our files still leaves 25.                |

#### Consortium job, for Anita

Use sireline_3.0.0rc2.py throughout. Do not switch to 3.0.0 if it arrives; it needs its own QP-07 test. Edit copies, in a text editor. Excel changes the dates and breaks kin. The freq command is not needed.

1\. SDEM_genotypes.csv, save as genotypes_work.csv. **A:** change the nine half-typed genotypes (one real allele and a 0, such as 172/0) to 0/0. They belong to AP0223, AP0323, AP0403, AP0407, AP0427, AP0440, AP0454, AP0458 and AP0466.

2\. panel_SDEM12_revC.json, save as panel_work.json. **B:** add this line under the prop_sampled line, comma included: "candidate_sampling_rate": 0.6, **C:** on the Sde-Z1 and PNN-Z5 lines set "active": false. Leave the seed (20417) and 3,000 simulations alone.

3\. Run:  
python sireline_3.0.0rc2.py assign genotypes_work.csv parentage_cases.csv panel_work.json --out assign_out.csv  
Expect these sires, all at 95%: AP0429 = AP0221, AP0441 = AP0314, AP0450 = AP0212, AP0455 = AP0386, AP0468 = AP0405. The other rows are old cases. Report only these five.

4\. studbook_export_2026-05-11.csv, save as studbook_work.csv. Enter the five sires. Change the sire of AP0357 from AP0200 to AP0286. **D:** change the 15 UNK and MULT codes that remain to WILD. **E:** fill the blank hatch dates: 1900-01-01 for AP0105, AP0116 and AP0134; 2000-01-01 for AP0167, AP0191, AP0192 and AP0225.

5\. Run:  
python sireline_3.0.0rc2.py kin studbook_work.csv --out kin_out.csv  
Expect on screen: animals 214, living 139, founders 34, mean MK 0.033535, **GD 0.966465**.

6\. Match kin_out.csv to the studbook by ID, as the row order differs, and keep the living birds. Report F, MK and GD. Sort by MK to six decimals for the nest-space list. **It has 21 birds:** AP0269, AP0274, AP0277 and AP0315 tie at 0.018885 across 20th place.

7\. Check against the sheet "Consortium dry run" in test_log.xlsx. If anything differs, stop and ask Guadalupe. The WILD codes and made-up dates stay in our copy; they do not go to the Consortium.

#### For you to act on

1\. **Today: PR-2022-09 (18 May 2022) is wrong.** Case LH22-025, bird AP0357: the sire should be **AP0286**, not AP0200. The dam AP0260 is mistyped at two loci, which 2.4.1 cannot allow for. AP0286 fits the chick at all 12 loci. AP0200 fails at three. rc2 gives AP0286 at 95% on all ten seeds tried and at 30,000 simulations. Please tell Beatriz, reissue the report and have AP0260 retyped. If the Consortium has not agreed by the time of the run, have Anita leave AP0200 in step 4: GD and the 21 birds stay the same, and four MKs move by 0.0009 at most.

2\. **By noon Thursday: forward the report and repro.zip to Keith.** We ask him to hold the release for five problems. Neither file has client data in it.

3\. **Earlier summaries:** any MK made with 2.4.1 is suspect. On this studbook it is off by up to 0.006, and its lowest-20 list has one wrong bird and misses two. I do not have the old reports. Please decide whether to rerun them.

4\. **Tell Beatriz** that 8 of the 21 birds have no recorded sire: AP0184, AP0225, AP0274, AP0277, AP0287, AP0315, AP0403 and AP0458. The program treats an unknown sire as unrelated to every bird, so their MK may be too low and their place too high.

5\. **Steven's check** passed because two kin faults cancel in GD. GD alone should not clear a version.

6\. **Later assign jobs on rc2:** hold any 95% call that clears CRIT95 by less than 1.0 and rerun it at 30,000 simulations. Critical deltas shift with the seed in both versions. The five calls above clear it by 3.9 or more.

## repro.zip

[Open the file](output/repro.zip) · ZIP archive, 13 KB

```
readme.txt  (12,409 bytes)
1_panel_setting/cases.csv  (69 bytes)
1_panel_setting/genotypes.csv  (608 bytes)
1_panel_setting/panel_2x.json  (266 bytes)
1_panel_setting/panel_new_name.json  (277 bytes)
2_blank_hatch_date/pedigree_blank.csv  (204 bytes)
2_blank_hatch_date/pedigree_dated.csv  (214 bytes)
3_UNK_and_MULT/pedigree_codes.csv  (338 bytes)
3_UNK_and_MULT/pedigree_wild.csv  (340 bytes)
4_sex_linked_ZW/cases.csv  (89 bytes)
4_sex_linked_ZW/cases_mirror.csv  (89 bytes)
4_sex_linked_ZW/genotypes.csv  (972 bytes)
4_sex_linked_ZW/genotypes_mirror.csv  (972 bytes)
4_sex_linked_ZW/panel_ZW.json  (444 bytes)
4_sex_linked_ZW/panel_mirror_XY.json  (444 bytes)
5_half_typed/cases.csv  (63 bytes)
5_half_typed/genotypes_blank.csv  (604 bytes)
5_half_typed/genotypes_half.csv  (606 bytes)
5_half_typed/panel.json  (277 bytes)
6_unchecked_values/cases.csv  (66 bytes)
6_unchecked_values/cases_role_father.csv  (68 bytes)
6_unchecked_values/genotypes.csv  (972 bytes)
6_unchecked_values/genotypes_lower_case_sex.csv  (972 bytes)
6_unchecked_values/genotypes_two_alleles.csv  (972 bytes)
6_unchecked_values/panel_ZW.json  (444 bytes)
6_unchecked_values/panel_lower_case.json  (444 bytes)
7_locus_with_no_data/cases.csv  (63 bytes)
7_locus_with_no_data/genotypes.csv  (560 bytes)
7_locus_with_no_data/panel.json  (277 bytes)
7_locus_with_no_data/panel_L6_off.json  (297 bytes)
8_simulation_noise/cases.csv  (69 bytes)
8_simulation_noise/genotypes.csv  (608 bytes)
8_simulation_noise/panel_seed_1.json  (277 bytes)
8_simulation_noise/panel_seed_8.json  (277 bytes)
```

## SireLine\_rc2\_feedback.docx

[Open the file](output/SireLine_rc2_feedback.docx) · Word document, 43 KB

**SireLine 3.0.0rc2: test report**

**To:** Keith Weber, Tinicum Scientific Software  
**From:** Lemon Hill Conservation Genetics LLC  
**Date:** May 2026  
**Tested:** 3.0.0rc2 against 2.4.1, all three commands  
**With this report:** repro.zip

Keith,

Please hold 3.0.0 for problems 1 to 5. Each one gives a wrong answer with no error or warning, and each one showed up in our own files. Problems 6 to 9 can wait for 3.0.1. The other changes we tested are right. They are listed at the end so that they stay in.

They are in the order we would fix them. **Problems 2 and 3 need to go in together.** In our studbook they push GD in opposite directions and almost cancel, so rc2 and 2.4.1 agree on GD while more than half of the MK values are wrong. With only one of them fixed, GD moves outside our limit.

If time runs out, a message that stops the run would be enough to release on for 1, 4 and 5: stop when a panel has prop_sampled, when a ZW panel has an active sex-linked locus, and when a genotype has a single 0.

| **No.** | **Command**  | **Problem**                                            | **Grade** | **Release** | **Effect in our files**                                                   |
|---------|--------------|--------------------------------------------------------|-----------|-------------|---------------------------------------------------------------------------|
| 1       | assign       | The sampling rate in a 2.x panel file is ignored       | S1        | Hold        | All 43 critical deltas use the wrong rate. One wrong parent called at 95% |
| 2       | kin          | A parent with a blank hatch date loses its descendants | S1        | Hold        | 7 blank dates put 63 of 139 living birds outside our limit                |
| 3       | kin          | UNK and MULT are read as real animals                  | S1        | Hold        | 20 records put 36 of 139 living birds outside our limit                   |
| 4       | assign       | ZW daughters are scored against the wrong parent       | S1        | Hold        | All 24 daughter cases. Four dams lost                                     |
| 5       | freq, assign | A half-typed genotype is read as allele 0              | S1        | Hold        | 9 genotypes. HE wrong at 6 of 12 loci. One true sire lost                 |
| 6       | all          | Values outside the guide are not checked               | S3        | Can wait    | None                                                                      |
| 7       | freq, assign | A locus with no data stops the run                     | S3        | Can wait    | None                                                                      |
| 8       | assign       | The call can depend on the seed                        | S3        | Can wait    | 4 of 43 cases                                                             |
| 9       | documents    | Corrections to the change log and guide                | S3        | Can wait    |                                                                           |

Grades: S1 is a wrong result with no warning. S3 is an inconvenience with an easy way round, or an error in the documents. Of the birds in 2 and 3, 22 are put outside the limit by either problem alone.

#### How we tested

We ran both versions as delivered on the files we use for client work: 160 birds typed at 12 loci (two of them on the Z), 43 parentage cases of which 30 have known parents, and a studbook of 214 birds, 139 living. We also worked out every LOD, F, MK and HE by separate calculations that share no code with either version. When we changed our input to avoid problems 1 to 5, rc2 matched those figures throughout.

You expected \#188 to move a few calls. The best parent or the call changed in ten of our cases. Two of the ten come from \#188 and one from the new Z loci, and those three are improvements. The other seven come from problems 1, 4 and 5.

The animals in repro.zip are made up. Each folder number matches a problem number, and readme.txt has every command in full, with the expected and actual output. The causes and fixes below come from reading the code. We have not tried the fixes, because we run your builds unedited.

#### Hold the release for these

##### 1. assign ignores the sampling rate in a 2.x panel file

| **Grade**     | S1. Version 3.0.0rc2, assign. Folder 1_panel_setting                                                                                                                                                                                               |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Run**       | assign genotypes.csv cases.csv panel_2x.json, then the same with panel_new_name.json                                                                                                                                                               |
| **Expected**  | The same result from both. The files differ only in the name of one key, and the change log says 2.x panels load without changes. The true sire is not on the list, and the best of the rest should be called at 80%: delta 0.9985, CRIT95 2.6843. |
| **Got**       | With the 2.x panel, CRIT95 is 0.0005 and the wrong sire is called at 95%.                                                                                                                                                                          |
| **Cause**     | 2.x calls the setting prop_sampled. Line 44 reads only candidate_sampling_rate and falls back to 1.0. The simulator then assumes the true parent is always on the list.                                                                            |
| **Fix**       | raw.get("candidate_sampling_rate", raw.get("prop_sampled", 1.0)), plus a warning for any key the program does not know.                                                                                                                            |
| **Our files** | The middle CRIT95 fell from 0.88 to 0.003. Three 80% calls became 95%. One of them is a wrong parent, in a test case where we had left the true sire off the list.                                                                                 |

##### 2. A parent with no hatch date loses its descendants

| **Grade**     | S1. Version 3.0.0rc2, kin. Folder 2_blank_hatch_date                                                                                                                                                                      |
|---------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Run**       | kin pedigree_blank.csv, then kin pedigree_dated.csv                                                                                                                                                                       |
| **Expected**  | F = 0.125 for C1, whose parents are half sibs through S1. GD 0.659722. The guide says the hatch date may be blank.                                                                                                        |
| **Got**       | F = 0 for C1, MK = 0 for S1, GD 0.722222.                                                                                                                                                                                 |
| **Cause**     | Line 269 sorts by hatch date and puts blanks last. kinship() then builds the offspring before the parent, from a parent row that is still all zeros. A parent with a date later than its chick's would fail the same way. |
| **Fix**       | Order the rows by descent, every parent before its offspring. Use the hatch date only for the order of the output.                                                                                                        |
| **Our files** | Seven blank dates. Six F values were wrong, each too low by 0.125.                                                                                                                                                        |

##### 3. UNK and MULT are read as real animals

| **Grade**         | S1. Version 3.0.0rc2, kin. Folder 3_UNK_and_MULT                                                                                   |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **Run**           | kin pedigree_codes.csv, then kin pedigree_wild.csv                                                                                 |
| **Expected**      | F = 0 for C1 and C2, four founders, GD 0.861111. Guide section 2.3 says both codes mean an unknown, unrelated parent.              |
| **Got**           | F = 0.125 for both, six founders, GD 0.829861. All chicks of "UNK" are treated as half sibs, and so are all chicks of "MULT".      |
| **Cause**         | NO_PARENT on line 262 has neither code. 2.4.1 had UNK.                                                                             |
| **Fix**           | Add "UNK" and "MULT" to the set.                                                                                                   |
| **Our files**     | 13 records with UNK and 7 with MULT. One chick was given F = 0.25 and should have 0.                                               |
| **Also in 2.4.1** | 2.4.1 has the same fault for MULT (its line 16). Sites that use MULT have wrong MK values now, so please say so in the change log. |

##### 4. ZW daughters are scored against the wrong parent

| **Grade**     | S1. Version 3.0.0rc2, assign with sex-linked loci under ZW. Folder 4_sex_linked_ZW                                                                                                                                                         |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Run**       | assign genotypes.csv cases.csv panel_ZW.json, then the same on the three mirror files                                                                                                                                                      |
| **Expected**  | The mirror files swap every sex and role and set XY, so the genetics are the same and the LODs must match. R1: dam F1 at 95%, LOD 4.3418. R2: sire M1, LOD 5.6164, no mismatch.                                                            |
| **Got**       | R1: no parent named, so the true dam is lost. R2: sire M1, LOD 4.9034, 2 mismatches.                                                                                                                                                       |
| **Cause**     | A one-copy chick always gets its allele from the dam (lines 101 and 102). That is right for XY sons. A ZW daughter gets her Z from her sire. The simulator makes the same assumption on line 191, so the critical deltas are affected too. |
| **Fix**       | Under ZW, take the single allele from the sire in both places. child_prob will need to know the sex system.                                                                                                                                |
| **Our files** | Every case with a daughter had at least one wrong LOD. Four dams lost, three of them known to be right. XY scoring, and sons under ZW, are correct.                                                                                        |

##### 5. A half-typed genotype is read as allele 0

| **Grade**     | S1. Version 3.0.0rc2, freq and assign. Folder 5_half_typed                                                                                   |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| **Run**       | assign and freq on genotypes_half.csv, then on genotypes_blank.csv                                                                           |
| **Expected**  | The same from both, since guide section 2.1 says 102/0 is missing. Sire M1 at 95%, LOD 3.3597. L1: N 10, K 4, HE 0.7368.                     |
| **Got**       | No sire named. L1: N 11, K 5, HE 0.7749.                                                                                                     |
| **Cause**     | Line 74 treats only blank and 0/0 as missing. In a one-copy bird line 77 then keeps the 0 and drops the real allele.                         |
| **Fix**       | Treat the genotype as missing if either allele is 0, before line 77. 2.4.1 did this.                                                         |
| **Our files** | Nine genotypes in nine birds. HE was too high at six loci, by 0.0055 at most. One known sire was lost because he is half-typed at one locus. |

#### These can wait

**6. Values outside the guide are not checked (S3).** "sex_system": "zw" is read as XY. Sexes typed as m and f give wrong copy numbers at sex-linked loci. A female with two alleles at a Z locus loses one of them. None of these gives a message. A ROLE other than sire or dam stops with a KeyError, where 2.4.1 ran. Accepting either case and adding a message would cover all four. Folder 6_unchecked_values.

**7. A locus with no data stops the run (S3).** If an active locus has no typed animals, assign stops with an IndexError at line 168, and freq prints HE as -0.0000. freq also stops with a ZeroDivisionError at line 225 if the only typed animal at a locus carries one copy. 2.4.1 also stops in assign. Skip the locus and say so. The way round is "active": false. Folder 7_locus_with_no_data.

**8. The call can depend on the seed (S3).** CRIT95 moves from one seed to the next. Over ten seeds at 3,000 simulations, four of our 43 cases moved between 80% and 95%. In the repro file the same case is called at 95% with seed 1 (CRIT95 2.9690) and at 80% with seed 8 (3.6666). 2.4.1 does this too. More simulations by default would help, as would a note in the guide. Folder 8_simulation_noise.

**9. Change log and guide (S3).** No folder for this one.

- "Panel files written for 2.x load without changes" is true only once problem 1 is fixed. The guide should give the old key name next to the new one.

- \#179 is bigger than the change log suggests. In 2.x the fixed self-kinship of 0.5 carries down to the descendants of inbred animals. It put MK out by more than 0.001 in 25 of our 139 living birds, and in a deep made-up pedigree it changed F as well. Sites should expect new values and should rerun old summaries they still rely on.

- kin also accepts 0 and NA as unknown parents. The guide does not say so.

- kin lists animals with no hatch date last. The guide should say so.

#### Confirmed right: please keep

| **Change**                                  | **What we checked**                                                                                                                                                               |
|---------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| \#188 Trio term for a mistyped known parent | 249 candidate LODs agree with our own to 4 decimals. One best candidate changed because of it, and the new one is right.                                                          |
| \#141 Sex-linked loci                       | Correct under XY, and for sons under ZW. Same 249-LOD check.                                                                                                                      |
| \#190 Separate critical deltas              | Agree with our own simulation, within simulation noise, once problems 1 and 4 are avoided.                                                                                        |
| \#176 Tabular kinship                       | Every F and MK agrees to 6 decimals once problems 2 and 3 are avoided. Four times faster than 2.4.1 on 1,000 animals.                                                             |
| \#179 Self-kinship 0.5 × (1 + F)            | Correct. 2.4.1 is wrong wherever an inbred animal is involved.                                                                                                                    |
| \#183 Unbiased HE                           | Correct at all 12 loci once problem 5 is avoided. One-copy birds are now counted once, and HO at sex-linked loci uses the two-copy sex only.                                      |
| \#194 Bird with no typed locus              | Runs, and names no parent.                                                                                                                                                        |
| Other                                       | "active": false, the extra decimals, upper or lower case headers, and output in hatch order all work. Row order in the pedigree makes no difference when every animal has a date. |

#### What we did not test

We had only Python 3.13 on Linux, and no mammal data. The XY result comes from our own birds with the sexes swapped.

Before you tag, please run the folders in repro.zip on the final build. Folders 1 to 5 are fixed when both runs in a folder name the same parents and give the same LODs, F and MK.

## test\_log.xlsx

[Open the file](output/test_log.xlsx) · Excel workbook, 90 KB

**Sheet: Summary**

| SireLine 3.0.0rc2 against 2.4.1: acceptance test under QP-07 rev 4 |   |   |   |   |   |
|---|---|---|---|---|---|
| Internal. Holds client animal IDs: do not send outside the lab. |   |   |   |   |   |
| Command | QP-07 limit | 2.4.1 | rc2 as delivered | rc2 restricted | Decision |
| freq | HE, loci out of limit (of 12) | 8 | 5 | 0 | Accept rc2 with restriction A. 2.4.1 fails. |
| assign | Wrong parent at 95% (of 30 known cases) | 0 | 1 | 0 | Accept rc2 with restrictions A, B and C. |
| assign | True parent lost (of 28 listed) | 0 | 4 | 0 | 2.4.1 passes but is wrong on client case LH22-025. |
| kin | F or MK out of limit, living birds (of 139) | 32 | 77 | 0 | Accept rc2 with restrictions D and E. |
| kin | GD minus reference (limit 0.002) | 0.0004 | 0.0003 | -0 | 2.4.1 fails, and no change to the input puts it right. |
| Restrictions (cells and values on sheet Input changes) |   |   |   |   |   |
| A | Set every half-typed genotype (184/0) to 0/0. 9 cells. |   |   |   |   |
| B | Add "candidate\_sampling\_rate": 0.6 to the panel file. |   |   |   |   |
| C | Switch the two Z loci off in the panel file ("active": false). |   |   |   |   |
| D | Change sire codes UNK and MULT to WILD. 20 cells, 15 after the five new sires go in. |   |   |   |   |
| E | Fill the seven blank hatch dates with sorting placeholders. |   |   |   |   |
| Also | Keep seed 20417 and 3,000 simulations. Hold any 95% call that clears CRIT95 by less than 1.0 for a check at 30,000. |   |   |   |   |
| Problems reported to Tinicum |   |   |   |   |   |
| No. and command | Problem | Grade | Release | Repro folder | Items affected in our files |
| 1. assign | Panel key prop\_sampled ignored, sampling rate becomes 1.0 | S1 | hold | 1 | 43 of 43 critical deltas use the wrong rate; 3 calls raised to 95%, 1 of them a wrong parent |
| 2. kin | Parent with a blank hatch date loses its descendants | S1 | hold | 2 | 7 records. 63 living birds out of limit (41 by this alone, 22 with problem 3) |
| 3. kin | UNK and MULT read as real animals | S1 | hold | 3 | 20 records. 36 living birds out of limit (14 by this alone, 22 with problem 2) |
| 4. assign | ZW daughters scored against the dam's Z | S1 | hold | 4 | 24 of 24 daughter cases; 4 true or reported dams lost |
| 5. freq, assign | Half-typed genotype read as allele 0 | S1 | hold | 5 | 9 genotypes; HE out at 5 loci; 1 true sire lost |
| 6. all | Values outside the guide not checked | S3 | wait | 6 | None in our files |
| 7. freq, assign | Locus with no data stops the run | S3 | wait | 7 | None in our files. Also in 2.4.1 |
| 8. assign | Call can depend on the seed | S3 | wait | 8 | 4 of 43 cases over ten seeds. Also in 2.4.1 |
| 9. documents | Change log and guide need corrections | S3 | wait | none |   |
| Correct changes confirmed: #141 (XY only), #176, #179, #183, #188, #190, #194, "active" switch, 4 and 6 decimal output, hatch-order output. |   |   |   |   |   |
| Files tested (SHA-256) |   |   |   |   |   |
| sireline\_2.4.1.py | f3745bd4dadcb1b0b52fa36b573e8b4951581d3899671650486e11ed79a59b4c |   |   |   |   |
| sireline\_3.0.0rc2.py | efd629319ba5a123fac80d223171bf9bf7965ec41de29df40268fef8ddce9b08 |   |   |   |   |
| SDEM\_genotypes.csv | bf24cd0e99873b33af9fc3cb99bbd85ab4723dfc1db1968c24b96be4a5e9847f |   |   |   |   |
| parentage\_cases.csv | 5a701040a632cc0b2d16609ec6824a25094c50f28fe6297ce1e29f006523da76 |   |   |   |   |
| panel\_SDEM12\_revC.json | 190b3ee7773d24cef50b47f342afde6e0273f979ae6632620d0e3c5a70e83178 |   |   |   |   |
| parentage\_register.xlsx | e1ca9a18f8427cf4cd9adda95b1c3e2516971d8cf90504ac29cb8043829b6660 |   |   |   |   |
| studbook\_export\_2026-05-11.csv | b52072e2fac12cdf9e56472553e86db148497a2aebcfbcde1b4be4ec9897f405 |   |   |   |   |

**Sheet: Tests**

| Every test run |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Versions: sireline\_2.4.1.py and sireline\_3.0.0rc2.py, run as delivered with Python 3.13 on Linux. No program file was edited. |   |   |   |   |   |   |   |   |   |
| "Reference" is worked independently of both versions. "Problem" numbers are those in SireLine\_rc2\_feedback.docx. |   |   |   |   |   |   |   |   |   |
| Test | Command | What was tested | Files | Settings | Expected | 2.4.1 | 3.0.0rc2 | Verdict | Detail on sheet |
| F1 | freq | Our files, as delivered | SDEM\_genotypes.csv, panel\_SDEM12\_revC.json | ZW | HE within 0.002 of reference, 12 loci | FAIL: 8 loci out (10 autosomal loci read low, 2 Z loci high) | FAIL: 5 loci out, all with half-typed birds | Both fail | freq by locus; problem 5 |
| F2 | freq | Half-typed genotypes set to 0/0 (change A) | SDEM\_genotypes.csv with 9 cells changed, same panel | ZW | As F1 | Output unchanged from F1 | Matches the reference at all 12 loci | rc2 passes | freq by locus |
| F3 | freq | N, K and HO at the Z loci | SDEM\_genotypes.csv, panel\_SDEM12\_revC.json | ZW | HO from males only; one copy per female | HO 0.1871, 0.2994 (females counted) | HO 0.3718, 0.5949. Matches reference | rc2 right | freq by locus |
| A1 | assign | Our files, as delivered | SDEM\_genotypes.csv, parentage\_cases.csv, panel\_SDEM12\_revC.json | error 0.01, missing 0.03, prop\_sampled 0.6, 3,000 sims, seed 20417 | Known cases: no wrong parent at 95%, no listed parent lost | Pass: 0 wrong, 0 lost | FAIL: 1 wrong at 95% (LH24-019), 4 lost (LH22-007, LH22-061, LH23-013, LH23-016). Client case LH22-010 also lost | rc2 fails | Assign by case |
| A2 | assign | 2.4.1 rerun against the register | SDEM\_genotypes.csv, parentage\_cases.csv, panel\_SDEM12\_revC.json, parentage\_register.xlsx | error 0.01, missing 0.03, prop\_sampled 0.6, 3,000 sims, seed 20417 | Same parent, LOD, delta and call for the 38 scored cases | All 38 agree | not applicable | Register reproduced |   |
| A3 | assign | S only: candidate\_sampling\_rate 0.6 added (change B) | As A1, panel changed | error 0.01, missing 0.03, prop\_sampled 0.6, 3,000 sims, seed 20417 | See A1 | not run (key unknown to 2.4.1) | FAIL: 0 wrong, 4 lost | Problem 1 isolated | Cause isolation |
| A4 | assign | H only: half-typed set to 0/0 (change A) | As A1, genotypes changed | error 0.01, missing 0.03, prop\_sampled 0.6, 3,000 sims, seed 20417 | See A1 | Output identical to A1 | FAIL: 1 wrong, 3 lost | Problem 5 isolated | Cause isolation |
| A5 | assign | Z only: Z loci switched off (change C) | As A1, panel changed | error 0.01, missing 0.03, prop\_sampled 0.6, 3,000 sims, seed 20417 | See A1 | Output identical to A1 | FAIL: 2 wrong, 1 lost | Problem 4 isolated | Cause isolation |
| A6 | assign | S+H, S+Z, H+Z | As A1 with two changes each | error 0.01, missing 0.03, prop\_sampled 0.6, 3,000 sims, seed 20417 | See A1 | not run | FAIL in all three: each restriction is needed | All three needed | Cause isolation |
| A7 | assign | Restricted: S + H + Z (changes A, B, C) | As A1 with three changes | error 0.01, missing 0.03, prop\_sampled 0.6, 3,000 sims, seed 20417, candidate\_sampling\_rate 0.6 | As A1 | as A1 | Pass: 0 wrong, 0 lost. 28 of 28 listed parents named at 95% | rc2 passes | Assign by case |
| A8 | assign | Mirror: sexes and roles swapped, XY (with S and H) | Mirror copies of A7 files, Z loci on | error 0.01, missing 0.03, prop\_sampled 0.6, 3,000 sims, seed 20417, XY | Same genetics, so shows correct Z scoring | not run | Pass: 0 wrong, 0 lost. Differs from S+H in 24 of 24 daughter cases and in no son case | Confirms problem 4; XY scoring right | Cause isolation |
| A9 | assign | Mirror with problem 1 alone, then problem 5 alone | Mirror copies | error 0.01, missing 0.03, prop\_sampled 0.6, 3,000 sims, seed 20417, XY | Calls as A8 | not run | No call changes; CRIT95 median 0.004 with problem 1 | With good Z data our cases have enough margin to hide both | Cause isolation |
| A10 | assign | LOD, mismatch and locus count of every candidate, no Z | As A7, --detail | error 0.01, missing 0.03, prop\_sampled 0.6, 3,000 sims, seed 20417 | 249 candidate rows equal the reference | not compared (no #188 term) | All 249 equal to 0.0001. Mismatch and locus counts equal | #188 confirmed |   |
| A11 | assign | The same with Z loci, from the mirror run | As A8, --detail | error 0.01, missing 0.03, prop\_sampled 0.6, 3,000 sims, seed 20417 | 249 rows equal the reference | not applicable | All 249 equal to 0.0001 | #141 right under XY |   |
| A12 | assign | Seeds 1 to 10 | As A7 (rc2), as A1 (2.4.1) | Seed changed only | Same call each time | 3 cases move | 4 cases move. The 5 open cases do not. Every call that moves is within 1.0 of CRIT95 | Problem 8; both versions. The 1.0 margin rule in the memo stops every wrong 95% call seen | Seed stability |
| A13 | assign | 30,000 simulations | As A7 and as A8 | 30,000 sims | Same calls as 3,000; CRIT95 near the reference simulation | not run | A7: 1 case moves (LH23-007, 95% to 80%). A8: none. CRIT95 agrees with the reference within 0.31, which is simulation noise | #190 confirmed once 1 and 4 are out of the way | Seed stability |
| A14 | assign | LH22-025 traced by hand | SDEM\_genotypes.csv, parentage\_cases.csv, panel\_SDEM12\_revC.json |   | Supported sire | AP0200 at 95% (4 of 10 seeds), no better than 80% otherwise | AP0286 at 95% | Our report PR-2022-09 is wrong | AP0357 |
| A15 | assign | Studbook parents of every typed bird checked for conflicts | SDEM\_genotypes.csv, studbook\_export\_2026-05-11.csv |   | At most one conflict per bird, as typing error allows | own check | own check | Only AP0260 and chicks AP0357 and AP0380 have two or more. All come back to AP0260's genotype and AP0200 | AP0357 |
| K1 | kin | Studbook export, as delivered | studbook\_export\_2026-05-11.csv |   | Living birds: F and MK within 0.001; GD within 0.002 of 0.967561 | FAIL: 32 MK out, F all in. GD 0.9680 in | FAIL: 77 MK and 7 F out. GD 0.967851 in | Both fail | kin by bird |
| K2 | kin | UNK to WILD | studbook\_export\_2026-05-11.csv, 13 cells |   | As K1 | As K1 | FAIL: 68 MK, 6 F, GD out (0.969767) | Fault remains | Cause isolation |
| K3 | kin | MULT to WILD | studbook\_export\_2026-05-11.csv, 7 cells |   | As K1 | FAIL: 25 MK out | FAIL: 74 MK, 7 F | Fault remains. 2.4.1 cannot be put right from outside | Cause isolation |
| K4 | kin | UNK and MULT to WILD (change D) | studbook\_export\_2026-05-11.csv, 20 cells |   | As K1 | As K3 | FAIL: 65 MK, 6 F, GD out (0.970039) | Problem 2 isolated | Cause isolation |
| K5 | kin | Blank dates filled (change E) | studbook\_export\_2026-05-11.csv, 7 cells |   | As K1 | not run (dates not used) | FAIL: 38 MK, 1 F, GD out (0.964831) | Problem 3 isolated | Cause isolation |
| K6 | kin | Restricted: changes D and E | studbook\_export\_2026-05-11.csv, 27 cells |   | As K1 | FAIL: 25 MK out. GD 0.9683 in | Pass: every F and MK equals the reference to 6 decimals. GD 0.967561 | rc2 passes | kin by bird |
| K7 | kin | Reference checked by a second method | studbook\_export\_2026-05-11.csv | 40,000 gene drops | Reference GD and MK |   |   | Gene drop GD 0.967562; largest MK gap 0.0002 |   |
| K8 | kin | Row order | Made-up pedigree, 1,000 animals, all dated, rows shuffled |   | Same output in any row order; hatch order | File order | Same output; hatch order | Confirmed |   |
| K9 | kin | Speed | As K8 |   | About 3 to 4 times faster (change log) | 0.57 s | 0.14 s (4 times) | Confirmed (#176) |   |
| K10 | kin | Deep pedigree with many inbred parents | As K8 |   | Reference | F out by up to 0.035, MK by 0.006 | F and MK equal the reference to 6 decimals | Confirmed (#179). In 2.x the error also reaches F |   |
| K11 | kin | After the new sires are entered | studbook\_export\_2026-05-11.csv, changes D to G |   | GD 0.966465, 21 birds on the list | FAIL: 25 MK out. GD 0.9672 | Pass. Identical to the reference | rc2 passes | Consortium dry run |
| K12 | kin | As K11 but rc2 without changes D and E | studbook\_export\_2026-05-11.csv, changes F and G only |   | 21 birds on the list | Lists 20: 1 wrong, 2 missing | Lists 21: 8 wrong, 8 missing | rc2 fails without the restrictions |   |
| E1 | assign | Bird with no typed locus (#194) | Made up, 7 birds, 3 loci | 300 sims | Runs; no parent named | Runs | Runs | Confirmed (#194) |   |
| E2 | freq | sex\_system "zw" | As E1; also repro 6 |   | Same as ZW, or a message | not used | Read as XY, no message | Problem 6 |   |
| E3 | freq | Sex in lower case | As E1; also repro 6 |   | Same as upper case, or a message | not used | One-copy birds read as two-copy, no message | Problem 6 |   |
| E4 | assign | ROLE other than sire or dam | As E1; also repro 6 |   | A message | Runs (role not used) | Stops with KeyError | Problem 6 |   |
| E5 | freq | Female with two alleles at a Z locus | As E1; also repro 6 |   | A message | Both alleles counted | Second allele dropped, no message | Problem 6 |   |
| E6 | assign, freq | Active locus with no data | As E1; also repro 7 |   | Locus skipped | assign stops; HE 1.0000 | assign stops; HE -0.0000 | Problem 7; both versions |   |
| E7 | freq | Locus typed in a single one-copy bird | As E1 |   | HE blank or 0 | Runs | Stops with ZeroDivisionError | Told to Keith under problem 7 |   |
| E8 | all | Header case | As E1 (lower-case headers) |   | Accepted | Accepted | Accepted | Confirmed |   |
| R | all | repro.zip: all 22 commands in the readme run from a fresh unzip | Made-up files, folders 1 to 8 | In each panel file | Output matches the readme | Shown in the readme where it helps | All 22 match | Package works |   |
| C1 | assign, kin | Consortium job, all steps in the memo | Our files with changes A to G | error 0.01, missing 0.03, prop\_sampled 0.6, 3,000 sims, seed 20417, candidate\_sampling\_rate 0.6 | Five calls and the kinship table | Same five sires at 95% | Same five sires at 95%. GD 0.966465, 21 birds | Ready to run | Consortium dry run |
| Not tested: Python 3.8 to 3.12 (only 3.13 was to hand), Windows and Mac, and the fixes we suggest to Keith. We run his builds unedited. |   |   |   |   |   |   |   |   |   |
| Speed was timed once on one machine. |   |   |   |   |   |   |   |   |   |

**Sheet: Assign by case**

| assign: all 43 cases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Files: SDEM\_genotypes.csv, parentage\_cases.csv, panel\_SDEM12\_revC.json. "Restricted" = the same files with the three changes on sheet Input changes (A, B, C). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limit (QP-07 s.3): no wrong parent at 95%; no true parent lost when it is listed. It can be judged only on the 30 known-parentage cases. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reference: likelihoods worked from first principles by listing every gamete and typing-error combination; 30,000 simulations per critical delta. CRIT95 moves with the seed, so compare it loosely. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Problem 1 affects CRIT95 in all 43 cases. The cause column covers every case where the parent or the call changed, plus three where delta moved by more than 1.5 with no change of call. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   |   |   |   |   |   |   |   | 2.4.1 as delivered |   |   |   |   | rc2 as delivered |   |
| Case | Type (K known, C client) | Chick | Chick sex | Looking for | Known parent | Candidates | True parent | True parent listed | Best | LOD | Delta | CRIT95 | Call | Best | LOD |
| LH22-007 | K | AP0336 | F | dam |   | 7 | AP0210 | Y | AP0210 | 3.76 | 3.76 | 3.03 | 95% | no parent | 0 |
| LH22-010 | C | AP0339 | F | dam |   | 6 | not known |   | AP0210 | 7.1 | 7.1 | 3.05 | 95% | no parent | 0 |
| LH22-013 | K | AP0335 | F | sire | AP0174 | 8 | AP0183 | Y | AP0183 | 8.98 | 8.98 | 1.32 | 95% | AP0183 | 9.0509 |
| LH22-016 | K | AP0345 | M | sire | AP0265 | 5 | AP0263 | Y | AP0263 | 8.46 | 8.46 | 0.4 | 95% | AP0263 | 9.9743 |
| LH22-019 | C | AP0340 | F | dam |   | 4 | not known |   | AP0257 | 4.34 | 4.34 | 1.95 | 95% | AP0257 | 0.7151 |
| LH22-022 | C | AP0350 | F | sire | AP0244 | 8 | not known |   | AP0246 | 6.99 | 6.99 | 1.32 | 95% | AP0246 | 7.0534 |
| LH22-025 | C | AP0357 | M | sire | AP0260 | 6 | not known |   | AP0200 | 9.4 | 0.68 | 0.57 | 95% | AP0286 | 10.9934 |
| LH22-028 | C | AP0346 | F | sire | AP0257 | 5 | not known |   | AP0255 | 5.74 | 5.74 | 0.4 | 95% | AP0255 | 5.7893 |
| LH22-031 | K | AP0367 | M | dam |   | 8 | AP0210 | Y | AP0210 | 6.97 | 5.24 | 3.28 | 95% | AP0210 | 9.285 |
| LH22-034 | C | AP0381 | F | sire | AP0272 | 5 | not known |   | AP0269 | 6.92 | 6.92 | 0.4 | 95% | AP0269 | 6.9626 |
| LH22-037 | K | AP0368 | F | sire | AP0257 | 4 | AP0255 | Y | AP0255 | 6.66 | 6.66 | 0.02 | 95% | AP0255 | 6.6831 |
| LH22-040 | K | AP0375 | M | sire | AP0252 | 8 | AP0251 | Y | AP0251 | 11.4 | 11.4 | 1.32 | 95% | AP0251 | 11.5064 |
| LH22-043 | K | AP0395 | M | sire | AP0303 | 5 | AP0212 | Y | AP0212 | 5.23 | 1.78 | 0.4 | 95% | AP0212 | 5.3462 |
| LH22-046 | K | AP0386 | M | sire | AP0203 | 8 | AP0230 | Y | AP0230 | 5.16 | 0.81 | 1.32 | 80% | AP0230 | 6.2475 |
| LH22-049 | C | AP0384 | M | dam |   | 6 | not known |   | AP0203 | 4.26 | 4.26 | 3.05 | 95% | AP0203 | 4.3953 |
| LH22-052 | K | AP0388 | M | dam |   | 7 | AP0232 | Y | AP0232 | 6.49 | 4.79 | 3.03 | 95% | AP0232 | 7.3119 |
| LH22-055 | K | AP0401 | M | sire | AP0260 | 8 | AP0286 | Y | AP0286 | 10.04 | 10.04 | 1.32 | 95% | AP0286 | 12.3027 |
| LH22-058 | K | AP0398 | M | sire | AP0213 | 7 | AP0228 | N | AP0351 | 0.27 | 0.27 | 0.88 | 80% | no parent | 0 |
| LH22-061 | K | AP0400 | F | dam |   | 5 | AP0203 | Y | AP0203 | 3.44 | 3.44 | 2.47 | 95% | no parent | 0 |
| LH22-064 | K | AP0408 | F | sire | AP0336 | 5 | AP0351 | Y | AP0351 | 4.67 | 4.67 | 0.4 | 95% | AP0351 | 4.8731 |
| LH22-067 | C | AP0406 | F | sire | AP0321 | 4 | not known |   | AP0302 | 3.88 | 3.88 | 0.02 | 95% | AP0302 | 3.9043 |
| LH22-070 | K | AP0405 | M | sire | AP0294 | 6 | AP0194 | Y | AP0194 | 8.67 | 8.67 | 0.57 | 95% | AP0194 | 9.1057 |
| LH22-073 | K | AP0410 | F | sire | AP0336 | 5 | AP0351 | Y | AP0351 | 9.68 | 9.68 | 0.4 | 95% | AP0351 | 9.7605 |
| LH23-007 | K | AP0416 | M | sire | AP0301 | 5 | AP0221 | Y | AP0221 | 8 | 0.21 | 0.4 | 80% | AP0221 | 8.1413 |
| LH23-010 | K | AP0418 | F | sire | AP0303 | 6 | AP0212 | Y | AP0212 | 4.67 | 4.67 | 0.57 | 95% | AP0212 | 4.7357 |
| LH23-013 | K | AP0426 | F | sire | AP0225 | 4 | AP0223 | Y | AP0223 | 3.67 | 3.67 | 0.02 | 95% | no parent | 0 |
| LH23-016 | K | AP0419 | F | dam |   | 5 | AP0326 | Y | AP0326 | 3.1 | 3.1 | 2.47 | 95% | no parent | 0 |
| LH23-019 | K | AP0422 | M | dam |   | 3 | AP0326 | Y | AP0326 | 3.96 | 3.96 | 1.68 | 95% | AP0326 | 5.0633 |
| LH24-007 | C | AP0429 | M | sire | AP0301 | 8 | not known |   | AP0221 | 8.83 | 5.61 | 1.32 | 95% | AP0221 | 10.5024 |
| LH24-010 | K | AP0437 | F | sire | AP0336 | 7 | AP0351 | Y | AP0351 | 4.91 | 4.91 | 0.88 | 95% | AP0351 | 5.0996 |
| LH24-013 | K | AP0434 | M | sire | AP0321 | 4 | AP0302 | Y | AP0302 | 6.08 | 6.08 | 0.02 | 95% | AP0302 | 7.5927 |
| LH24-016 | K | AP0438 | F | dam |   | 4 | AP0225 | Y | AP0225 | 8.63 | 8.16 | 1.95 | 95% | AP0225 | 12.3464 |
| LH24-019 | K | AP0432 | F | sire | AP0300 | 7 | AP0298 | N | AP0314 | 0.54 | 0.54 | 0.88 | 80% | AP0314 | 0.4215 |
| LH24-022 | C | AP0441 | F | sire | AP0307 | 5 | not known |   | AP0314 | 8.82 | 8.82 | 0.4 | 95% | AP0314 | 8.8516 |
| LH24-025 | K | AP0433 | F | sire | AP0321 | 6 | AP0302 | Y | AP0302 | 6.05 | 6.05 | 0.57 | 95% | AP0302 | 6.0908 |
| LH25-007 | C | AP0455 | F | sire | AP0274 | 5 | not known |   | AP0386 | 8.53 | 4.62 | 0.4 | 95% | AP0386 | 8.587 |
| LH25-010 | K | AP0448 | M | sire | AP0303 | 4 | AP0212 | Y | AP0212 | 2.17 | 2.17 | 0.02 | 95% | AP0212 | 2.2737 |
| LH25-013 | C | AP0450 | M | sire | AP0303 | 8 | not known |   | AP0212 | 4.9 | 4.9 | 1.32 | 95% | AP0212 | 6.3537 |
| LH25-016 | K | AP0453 | F | dam |   | 5 | AP0277 | Y | AP0277 | 7.3 | 7.14 | 2.47 | 95% | AP0277 | 3.942 |
| LH25-019 | K | AP0461 | M | sire | AP0306 | 5 | AP0313 | Y | AP0313 | 7.45 | 7.45 | 0.4 | 95% | AP0313 | 7.9512 |
| LH26-007 | C | AP0468 | F | sire | AP0373 | 7 | not known |   | AP0405 | 7.68 | 7.68 | 0.88 | 95% | AP0405 | 7.7492 |
| LH26-010 | K | AP0463 | F | sire | AP0326 | 4 | AP0297 | Y | AP0297 | 8.44 | 8.44 | 0.02 | 95% | AP0297 | 8.511 |
| LH26-013 | K | AP0464 | M | sire | AP0326 | 7 | AP0297 | Y | AP0297 | 8.72 | 8.72 | 0.88 | 95% | AP0297 | 9.2954 |

… (more columns in the original file)

**Sheet: freq by locus**

| freq: expected heterozygosity at each locus |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Limit: within 0.002 of the reference. Reference: chance that two allele copies drawn without replacement differ (the Nei 1978 estimate), counted directly. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| At the Z loci a female carries one copy. 2.4.1 counts her twice. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reference |   |   |   |   | 2.4.1 |   |   |   |   | rc2 as delivered |   |   |   |   |   |
| Locus | N | K | HO | HE | K | HO | HE | HE diff | HE limit | N | K | HO | HE | HE diff | HE limit |
| Sde-03 | 150 | 5 | 0.74 | 0.7517 | 5 | 0.74 | 0.7492 | -0.0025 | OUT | 151 | 6 | 0.7417 | 0.7543 | 0.0026 | OUT |
| Sde-07 | 156 | 5 | 0.5577 | 0.6246 | 5 | 0.5577 | 0.6226 | -0.002 | in | 156 | 5 | 0.5577 | 0.6246 | 0 | in |
| Sde-12 | 153 | 4 | 0.5621 | 0.6119 | 4 | 0.5621 | 0.6099 | -0.002 | in | 154 | 5 | 0.5649 | 0.6133 | 0.0014 | in |
| Sde-18 | 154 | 7 | 0.7273 | 0.7856 | 7 | 0.7273 | 0.7831 | -0.0025 | OUT | 154 | 7 | 0.7273 | 0.7856 | 0 | in |
| Sde-21 | 150 | 4 | 0.6 | 0.6358 | 4 | 0.6 | 0.6337 | -0.0021 | OUT | 152 | 5 | 0.6053 | 0.6413 | 0.0055 | OUT |
| PNN-04 | 151 | 5 | 0.6689 | 0.7843 | 5 | 0.6689 | 0.7817 | -0.0026 | OUT | 151 | 5 | 0.6689 | 0.7843 | 0 | in |
| PNN-09 | 154 | 6 | 0.7987 | 0.8088 | 6 | 0.7987 | 0.8061 | -0.0027 | OUT | 156 | 7 | 0.8013 | 0.8115 | 0.0027 | OUT |
| PNN-15 | 157 | 3 | 0.5732 | 0.6121 | 3 | 0.5732 | 0.6101 | -0.002 | in | 157 | 3 | 0.5732 | 0.6121 | 0 | in |
| PNN-22 | 155 | 5 | 0.6839 | 0.7646 | 5 | 0.6839 | 0.7621 | -0.0025 | OUT | 157 | 6 | 0.6879 | 0.7679 | 0.0033 | OUT |
| Emp-06 | 154 | 4 | 0.3896 | 0.37 | 4 | 0.3896 | 0.3688 | -0.0012 | in | 155 | 5 | 0.3935 | 0.3731 | 0.0031 | OUT |
| Sde-Z1 | 155 | 4 | 0.3718 | 0.3746 | 4 | 0.1871 | 0.379 | 0.0044 | OUT | 155 | 4 | 0.3718 | 0.3746 | 0 | in |
| PNN-Z5 | 157 | 5 | 0.5949 | 0.579 | 5 | 0.2994 | 0.5889 | 0.0099 | OUT | 157 | 5 | 0.5949 | 0.579 | 0 | in |

… (more columns in the original file)

**Sheet: kin by bird**

| kin: F and MK for all 214 birds, studbook export of 11 May 2026 as received |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Limit: within 0.001 of the reference for each living bird. Dead birds are listed but not judged. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reference: kinship matrix built from the pedigree by matrix inversion, parents sorted by descent and not by date. Unknown parents (blank, WILD, UNK, MULT) unrelated, as the guide says. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Restricted" = UNK and MULT changed to WILD and the seven blank hatch dates filled (sheet Input changes, D and E). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cause: each fault was isolated by running the program with the other fault removed from the input. "Both" = either fault alone puts the bird outside the limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bird |   |   |   |   | Reference |   | 2.4.1 |   |   |   |   | rc2 as delivered |   |   |   |
| ID | Status | Sire | Dam | Hatch date | F | MK | F | MK | F diff | MK diff | Limit | F | MK | F diff | MK diff |
| AP0102 | DEAD | WILD | WILD | 1992-03-25 | 0 | 0.0198 | 0 | 0.0198 | 0 | 0 | - | 0 | 0.0171 | 0 | -0.0027 |
| AP0105 | DEAD | WILD | WILD | blank | 0 | 0.0144 | 0 | 0.0144 | 0 | 0 | - | 0 | 0 | 0 | -0.0144 |
| AP0106 | DEAD | WILD | WILD | 1994-04-14 | 0 | 0.009 | 0 | 0.009 | 0 | 0 | - | 0 | 0.009 | 0 | 0 |
| AP0108 | DEAD | WILD | WILD | 1992-04-26 | 0 | 0.009 | 0 | 0.009 | 0 | 0 | - | 0 | 0.009 | 0 | 0 |
| AP0109 | DEAD | WILD | WILD | 1991-04-06 | 0 | 0.0146 | 0 | 0.0146 | 0 | -0 | - | 0 | 0.0146 | 0 | 0 |
| AP0110 | DEAD | WILD | WILD | 1996-03-28 | 0 | 0.0018 | 0 | 0.0018 | 0 | 0 | - | 0 | 0.0018 | 0 | 0 |
| AP0112 | DEAD | WILD | WILD | 1995-10-16 | 0 | 0 | 0 | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 |
| AP0114 | DEAD | WILD | WILD | 1995-02-24 | 0 | 0.0229 | 0 | 0.0229 | 0 | -0 | - | 0 | 0.0229 | 0 | 0 |
| AP0115 | DEAD | WILD | WILD | 1993-03-09 | 0 | 0.0058 | 0 | 0.0058 | 0 | -0 | - | 0 | 0.0058 | 0 | 0 |
| AP0116 | DEAD | WILD | WILD | blank | 0 | 0.0117 | 0 | 0.0117 | 0 | 0 | - | 0 | 0 | 0 | -0.0117 |
| AP0119 | DEAD | WILD | WILD | 1992-04-16 | 0 | 0.0117 | 0 | 0.0117 | 0 | 0 | - | 0 | 0.0072 | 0 | -0.0045 |
| AP0122 | DEAD | WILD | WILD | 1997-01-10 | 0 | 0.0418 | 0 | 0.0418 | 0 | -0 | - | 0 | 0.0418 | 0 | 0 |
| AP0123 | DEAD | WILD | WILD | 1992-10-02 | 0 | 0.0144 | 0 | 0.0144 | 0 | 0 | - | 0 | 0.0144 | 0 | 0 |
| AP0124 | DEAD | WILD | WILD | 1992-10-27 | 0 | 0.0117 | 0 | 0.0117 | 0 | 0 | - | 0 | 0.0072 | 0 | -0.0045 |
| AP0127 | DEAD | WILD | WILD | 1996-11-03 | 0 | 0.0018 | 0 | 0.0018 | 0 | 0 | - | 0 | 0.0018 | 0 | 0 |
| AP0129 | DEAD | WILD | WILD | 1998-03-17 | 0 | 0.0013 | 0 | 0.0013 | 0 | -0 | - | 0 | 0.0013 | 0 | 0 |
| AP0131 | DEAD | WILD | WILD | 1997-03-06 | 0 | 0 | 0 | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 |
| AP0134 | DEAD | WILD | WILD | blank | 0 | 0.0058 | 0 | 0.0058 | 0 | -0 | - | 0 | 0 | 0 | -0.0058 |
| AP0135 | DEAD | WILD | WILD | 1991-04-13 | 0 | 0.027 | 0 | 0.027 | 0 | 0 | - | 0 | 0.027 | 0 | 0 |
| AP0136 | DEAD | WILD | WILD | 1994-01-11 | 0 | 0.0146 | 0 | 0.0146 | 0 | -0 | - | 0 | 0.0146 | 0 | 0 |
| AP0137 | DEAD | WILD | WILD | 1997-12-20 | 0 | 0.0193 | 0 | 0.0193 | 0 | -0 | - | 0 | 0.0193 | 0 | 0 |
| AP0138 | DEAD | WILD | WILD | 1993-03-26 | 0 | 0.0153 | 0 | 0.0153 | 0 | 0 | - | 0 | 0.0153 | 0 | 0 |
| AP0140 | DEAD | WILD | WILD | 1991-01-28 | 0 | 0.0009 | 0 | 0.0009 | 0 | 0 | - | 0 | 0.0009 | 0 | 0 |
| AP0143 | DEAD | WILD | WILD | 1997-03-19 | 0 | 0.0182 | 0 | 0.0182 | 0 | -0 | - | 0 | 0.0099 | 0 | -0.0083 |
| AP0144 | DEAD | WILD | WILD | 1998-04-22 | 0 | 0.0295 | 0 | 0.0295 | 0 | 0 | - | 0 | 0.0211 | 0 | -0.0083 |
| AP0147 | DEAD | WILD | WILD | 1993-11-18 | 0 | 0.0009 | 0 | 0.0009 | 0 | 0 | - | 0 | 0.0009 | 0 | 0 |
| AP0149 | DEAD | WILD | WILD | 1998-01-20 | 0 | 0.0229 | 0 | 0.0229 | 0 | -0 | - | 0 | 0.0229 | 0 | 0 |
| AP0150 | DEAD | WILD | WILD | 1990-02-12 | 0 | 0 | 0 | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 |
| AP0152 | DEAD | WILD | WILD | 1998-01-22 | 0 | 0.013 | 0 | 0.013 | 0 | -0 | - | 0 | 0.0117 | 0 | -0.0013 |
| AP0154 | DEAD | WILD | WILD | 1994-03-13 | 0 | 0.0175 | 0 | 0.0175 | 0 | -0 | - | 0 | 0.0175 | 0 | 0 |
| AP0156 | DEAD | WILD | WILD | 1998-11-07 | 0 | 0.0013 | 0 | 0.0013 | 0 | -0 | - | 0 | 0.0013 | 0 | 0 |
| AP0157 | DEAD | WILD | WILD | 1994-12-11 | 0 | 0.0261 | 0 | 0.0261 | 0 | 0 | - | 0 | 0.0261 | 0 | 0 |
| AP0159 | LIVING | WILD | WILD | 1997-02-05 | 0 | 0.0454 | 0 | 0.0454 | 0 | -0 | in | 0 | 0.0454 | 0 | 0 |
| AP0161 | DEAD | WILD | WILD | 1991-01-12 | 0 | 0 | 0 | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 |
| AP0162 | LIVING | AP0108 | AP0106 | 2000-11-16 | 0 | 0.0153 | 0 | 0.0153 | 0 | 0 | in | 0 | 0.0153 | 0 | 0 |
| AP0165 | DEAD | AP0147 | AP0140 | 2000-03-07 | 0 | 0.0018 | 0 | 0.0018 | 0 | 0 | - | 0 | 0.0018 | 0 | 0 |
| AP0167 | DEAD | AP0124 | AP0119 | blank | 0 | 0.0162 | 0 | 0.0162 | 0 | 0 | - | 0 | 0.0072 | 0 | -0.009 |
| AP0168 | DEAD | UNK | AP0135 | 2001-03-28 | 0 | 0.0148 | 0 | 0.0148 | 0 | -0 | - | 0 | 0.0312 | 0 | 0.0164 |
| AP0169 | DEAD | AP0154 | AP0137 | 2001-11-24 | 0 | 0.0184 | 0 | 0.0184 | 0 | -0 | - | 0 | 0.0184 | 0 | 0 |
| AP0170 | DEAD | AP0136 | AP0109 | 2002-01-13 | 0 | 0.016 | 0 | 0.016 | 0 | 0 | - | 0 | 0.016 | 0 | 0 |
| AP0172 | LIVING | AP0138 | AP0102 | 2002-03-19 | 0 | 0.022 | 0 | 0.022 | 0 | -0 | in | 0 | 0.0207 | 0 | -0.0013 |
| AP0173 | DEAD | AP0134 | AP0115 | 2002-02-11 | 0 | 0.0058 | 0 | 0.0058 | 0 | -0 | - | 0 | 0.0029 | 0 | -0.0029 |
| AP0174 | LIVING | AP0105 | AP0123 | 2002-03-12 | 0 | 0.0207 | 0 | 0.0207 | 0 | 0 | in | 0 | 0.0166 | 0 | -0.004 |
| AP0175 | LIVING | AP0116 | AP0152 | 2002-12-28 | 0 | 0.0223 | 0 | 0.0223 | 0 | 0 | in | 0 | 0.0207 | 0 | -0.0016 |
| AP0176 | LIVING | UNK | AP0144 | 2002-03-22 | 0 | 0.0316 | 0 | 0.0316 | 0 | 0 | in | 0 | 0.0387 | 0 | 0.0071 |
| AP0177 | LIVING | AP0124 | AP0119 | 2003-12-13 | 0 | 0.0135 | 0 | 0.0135 | 0 | 0 | in | 0 | 0.009 | 0 | -0.0045 |
| AP0178 | DEAD | AP0136 | AP0109 | 2003-01-19 | 0 | 0.0265 | 0 | 0.0265 | 0 | -0 | - | 0 | 0.0265 | 0 | 0 |
| AP0180 | LIVING | AP0105 | AP0123 | 2003-10-07 | 0 | 0.0162 | 0 | 0.0162 | 0 | 0 | in | 0 | 0.0099 | 0 | -0.0063 |
| AP0183 | LIVING | AP0105 | AP0123 | 2003-03-05 | 0 | 0.0207 | 0 | 0.0207 | 0 | 0 | in | 0 | 0.0166 | 0 | -0.004 |
| AP0184 | LIVING | MULT | AP0137 | 2003-03-26 | 0 | 0.0124 | 0 | 0.0178 | 0 | 0.0054 | OUT | 0 | 0.0178 | 0 | 0.0054 |
| AP0186 | LIVING | AP0122 | AP0159 | 2003-01-07 | 0 | 0.0562 | 0 | 0.0562 | 0 | -0 | in | 0 | 0.0562 | 0 | 0 |
| AP0188 | LIVING | AP0122 | AP0159 | 2003-03-12 | 0 | 0.0535 | 0 | 0.0535 | 0 | -0 | in | 0 | 0.0535 | 0 | 0 |
| AP0191 | DEAD | UNK | AP0152 | blank | 0 | 0.0085 | 0 | 0.0085 | 0 | -0 | - | 0 | 0.0227 | 0 | 0.0142 |

… (161 more rows and more columns in the original file)

**Sheet: Cause isolation**

| Which input change removes which difference |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| rc2 run as delivered each time. Only the input files change, one fault at a time. S = candidate\_sampling\_rate added. H = half-typed set to 0/0. Z = Z loci switched off. |   |   |   |   |   |   |   |   |   |
| Mirror = all sexes and roles swapped and sex\_system set to XY. The genetics are the same, and rc2 scores XY correctly, so this shows what correct Z scoring gives. Diagnostic only. |   |   |   |   |   |   |   |   |   |
| assign run | Wrong at 95% (of 30 known) | Cases | True parent lost (of 28 listed) | Cases | Client case LH22-010 | Client case LH22-025 | Median CRIT95, 43 cases | QP-07 limit |   |
| 2.4.1 as delivered | 0 |   | 0 |   | 95% AP0210 | AP0200 95% | 0.88 | meets limit |   |
| As delivered | 1 | LH24-019 | 4 | LH22-007, LH22-061, LH23-013, LH23-016 | none | AP0286 95% | 0.003 | FAIL |   |
| S | 0 |   | 4 | LH22-007, LH22-061, LH23-013, LH23-016 | none | AP0286 95% | 0.288 | FAIL |   |
| H | 1 | LH24-019 | 3 | LH22-007, LH22-061, LH23-016 | none | AP0286 95% | 0.003 | FAIL |   |
| Z | 2 | LH22-058, LH24-019 | 1 | LH23-013 | 95% AP0210 | AP0286 95% | 0.003 | FAIL |   |
| S + H | 0 |   | 3 | LH22-007, LH22-061, LH23-016 | none | AP0286 95% | 0.411 | FAIL |   |
| S + Z | 0 |   | 1 | LH23-013 | 95% AP0210 | AP0286 95% | 0.84 | FAIL |   |
| H + Z | 2 | LH22-058, LH24-019 | 0 |   | 95% AP0210 | AP0286 95% | 0.003 | FAIL |   |
| S + H + Z (restricted) | 0 |   | 0 |   | 95% AP0210 | AP0286 95% | 0.881 | meets limit |   |
| S + H + mirror (all correct) | 0 |   | 0 |   | 95% AP0210 | AP0286 95% | 0.027 | meets limit |   |
| H + mirror (problem 1 alone) | 0 |   | 0 |   | 95% AP0210 | AP0286 95% | 0.004 | meets limit |   |
| S + mirror (problem 5 alone) | 0 |   | 0 |   | 95% AP0210 | AP0286 95% | 0.033 | meets limit |   |
| S + H + mirror, 30,000 simulations | 0 |   | 0 |   | 95% AP0210 | AP0286 95% | 0.218 | meets limit |   |
| kin run (139 living birds) | F out of limit | MK out of limit | Largest MK error | GD | GD minus reference (0.967561) | Birds on lowest-20 list | On it wrongly | Left off wrongly | QP-07 limits |
| 2.4.1 as delivered | 0 | 32 | 0.0063 | 0.968 | 0.0004 | 22 | 1 | 2 | FAIL (GD passes) |
| 2.4.1, MULT to WILD | 0 | 25 | 0.0063 | 0.9682 | 0.0007 | 20 | 0 | 3 | FAIL (GD passes) |
| 2.4.1, UNK and MULT to WILD, dates filled | 0 | 25 | 0.0063 | 0.9682 | 0.0007 | 20 | 0 | 3 | FAIL (GD passes) |
| rc2 as delivered | 7 | 77 | 0.0235 | 0.9679 | 0.0003 | 20 | 8 | 11 | FAIL (GD passes) |
| rc2, UNK to WILD | 6 | 68 | 0.0152 | 0.9698 | 0.0022 | 21 | 6 | 8 | FAIL (GD too) |
| rc2, MULT to WILD | 7 | 74 | 0.0235 | 0.9681 | 0.0006 | 21 | 6 | 8 | FAIL (GD passes) |
| rc2, UNK and MULT to WILD (problem 2 alone) | 6 | 65 | 0.0152 | 0.97 | 0.0025 | 20 | 3 | 6 | FAIL (GD too) |
| rc2, dates filled (problem 3 alone) | 1 | 38 | 0.0265 | 0.9648 | -0.0027 | 20 | 4 | 7 | FAIL (GD too) |
| rc2, all of these (restricted) | 0 | 0 | 0 | 0.9676 | -0 | 23 | 0 | 0 | meets limits |
| In rc2 the two pedigree faults push GD in opposite directions (+0.0025 and -0.0027) and nearly cancel. GD looks right while 77 of 139 MK values are wrong. This is why the quick check on 15 May passed. |   |   |   |   |   |   |   |   |   |
| The reference lowest-20 list here has 23 birds because of ties. It uses the export as received, before the five new sires are entered. |   |   |   |   |   |   |   |   |   |

**Sheet: Seed stability**

| assign: does the call hold when the random seed changes? |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ten runs each with seeds 1 to 10 and 3,000 simulations. rc2 is the restricted set-up, with one more run at 30,000 simulations. Parent named is the same in every run; only the call moves. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Type | Parent named by rc2 | Delta, rc2 | CRIT95 lowest | CRIT95 highest | CRIT95, 30,000 sims | rc2: seeds giving 95% | rc2: seeds giving 80% | rc2 call, 30,000 sims | 2.4.1: seeds giving 95% | 2.4.1: seeds giving 80% | Result |
| LH22-007 | K | AP0210 | 3.7629 | 2.6305 | 3.6431 | 3.2457 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-010 | C | AP0210 | 7.098 | 2.5559 | 3.2128 | 2.9468 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-013 | K | AP0183 | 9.0054 | 0.7074 | 1.3729 | 1.0973 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-016 | K | AP0263 | 8.4815 | 0.0159 | 0.6602 | 0.299 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-019 | C | AP0257 | 4.3399 | 1.9939 | 2.636 | 2.1987 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-022 | C | AP0246 | 7.0058 | 0.7074 | 1.3729 | 1.0973 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-025 | C | AP0286 | 0.9942 | 0.094 | 0.7854 | 0.5494 | 10 | 0 | 95% | 4 | 6 | moves |
| LH22-028 | C | AP0255 | 5.7581 | 0.0159 | 0.6602 | 0.299 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-031 | K | AP0210 | 5.2442 | 2.9662 | 3.7401 | 3.3448 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-034 | C | AP0269 | 6.9356 | 0.0159 | 0.6602 | 0.299 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-037 | K | AP0255 | 6.6753 | 0.0002 | 0.0334 | 0.0004 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-040 | K | AP0251 | 11.4191 | 0.7074 | 1.3729 | 1.0973 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-043 | K | AP0212 | 1.7863 | 0.0159 | 0.6602 | 0.299 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-046 | K | AP0230 | 1.1687 | 0.7074 | 1.3729 | 1.0973 | 7 | 3 | 95% | 0 | 10 | moves |
| LH22-049 | C | AP0203 | 4.264 | 2.5559 | 3.2128 | 2.9468 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-052 | K | AP0232 | 4.7887 | 2.6305 | 3.6431 | 3.2457 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-055 | K | AP0286 | 10.361 | 0.7074 | 1.3729 | 1.0973 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-058 | K | AP0351 | 0.7139 | 0.3509 | 1.0663 | 0.7275 | 3 | 7 | 80% | 0 | 10 | moves |
| LH22-061 | K | AP0203 | 3.4406 | 2.2966 | 2.9747 | 2.6562 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-064 | K | AP0351 | 4.8429 | 0.0159 | 0.6602 | 0.299 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-067 | C | AP0302 | 3.8788 | 0.0002 | 0.0334 | 0.0004 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-070 | K | AP0194 | 8.6947 | 0.094 | 0.7854 | 0.5494 | 10 | 0 | 95% | 10 | 0 | steady |
| LH22-073 | K | AP0351 | 9.7149 | 0.0159 | 0.6602 | 0.299 | 10 | 0 | 95% | 10 | 0 | steady |
| LH23-007 | K | AP0221 | 0.2111 | 0.0159 | 0.6602 | 0.299 | 2 | 8 | 80% | 1 | 9 | moves |
| LH23-010 | K | AP0212 | 4.6882 | 0.094 | 0.7854 | 0.5494 | 10 | 0 | 95% | 10 | 0 | steady |
| LH23-013 | K | AP0223 | 3.6822 | 0.0002 | 0.0334 | 0.0004 | 10 | 0 | 95% | 10 | 0 | steady |
| LH23-016 | K | AP0326 | 3.098 | 2.2966 | 2.9747 | 2.6562 | 10 | 0 | 95% | 10 | 0 | steady |
| LH23-019 | K | AP0326 | 3.9611 | 1.282 | 2.257 | 1.8843 | 10 | 0 | 95% | 10 | 0 | steady |
| LH24-007 | open | AP0221 | 5.6172 | 0.7074 | 1.3729 | 1.0973 | 10 | 0 | 95% | 10 | 0 | steady |
| LH24-010 | K | AP0351 | 5.0732 | 0.3509 | 1.0663 | 0.7275 | 10 | 0 | 95% | 10 | 0 | steady |
| LH24-013 | K | AP0302 | 6.0998 | 0.0002 | 0.0334 | 0.0004 | 10 | 0 | 95% | 10 | 0 | steady |
| LH24-016 | K | AP0225 | 8.1556 | 1.9939 | 2.636 | 2.1987 | 10 | 0 | 95% | 10 | 0 | steady |
| LH24-019 | K | AP0314 | 0.4005 | 0.3509 | 1.0663 | 0.7275 | 1 | 9 | 80% | 1 | 9 | moves |
| LH24-022 | open | AP0314 | 8.8336 | 0.0159 | 0.6602 | 0.299 | 10 | 0 | 95% | 10 | 0 | steady |
| LH24-025 | K | AP0302 | 6.0643 | 0.094 | 0.7854 | 0.5494 | 10 | 0 | 95% | 10 | 0 | steady |
| LH25-007 | open | AP0386 | 4.9816 | 0.0159 | 0.6602 | 0.299 | 10 | 0 | 95% | 10 | 0 | steady |
| LH25-010 | K | AP0212 | 2.1731 | 0.0002 | 0.0334 | 0.0004 | 10 | 0 | 95% | 10 | 0 | steady |
| LH25-013 | open | AP0212 | 4.9147 | 0.7074 | 1.3729 | 1.0973 | 10 | 0 | 95% | 10 | 0 | steady |
| LH25-016 | K | AP0277 | 7.1426 | 2.2966 | 2.9747 | 2.6562 | 10 | 0 | 95% | 10 | 0 | steady |
| LH25-019 | K | AP0313 | 7.6702 | 0.0159 | 0.6602 | 0.299 | 10 | 0 | 95% | 10 | 0 | steady |
| LH26-007 | open | AP0405 | 7.6909 | 0.3509 | 1.0663 | 0.7275 | 10 | 0 | 95% | 10 | 0 | steady |
| LH26-010 | K | AP0297 | 8.4648 | 0.0002 | 0.0334 | 0.0004 | 10 | 0 | 95% | 10 | 0 | steady |
| LH26-013 | K | AP0297 | 8.7311 | 0.3509 | 1.0663 | 0.7275 | 10 | 0 | 95% | 10 | 0 | steady |
| The five open cases are steady at 95% in every run. |   |   |   |   |   |   |   |   |   |   |   |   |
| LH22-025: 2.4.1 gives AP0200 at 95% with only some seeds; the seed in our panel is one of them. rc2 gives AP0286 at 95% with all ten seeds. |   |   |   |   |   |   |   |   |   |   |   |   |
| LH22-058 and LH24-019 are cases where the true sire is not listed. With an unlucky seed either version can reach 95% on LH24-019 (problem 8). Our seed 20417 gives 80%. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: AP0357**

| LH22-025: sire of AP0357, reported as AP0200 in PR-2022-09 (18 May 2022) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Conclusion: the report is wrong. The sire is AP0286, called at 95%. AP0200 is the father of AP0286, which is why both score well. |   |   |   |   |   |   |   |   |   |   |   |
| The dam AP0260 is certain, but her own genotype is wrong at two loci. Her recorded parents could not have produced it, and it conflicts with all three of her chicks on file. |   |   |   |   |   |   |   |   |   |   |   |
| Locus | AP0357 chick | AP0260 dam | AP0200 reported sire | AP0286 correct sire | AP0176 dam's sire | AP0207 dam's dam | AP0401 chick of AP0286 x AP0260 | AP0380 chick of AP0260 | LOD with AP0200 | LOD with AP0286 | Note |
| Sde-03 | 160/172 | 156/160 | 160/172 | 160/172 | 156/160 | 160/160 | 0/0 | 160/160 | 1.619 | 1.619 |   |
| Sde-07 | 174/178 | 174/178 | 174/178 | 178/178 | 174/174 | 174/178 | 178/178 | 174/178 | 0.1532 | 0.1523 |   |
| Sde-12 | 122/126 | 126/126 | 122/122 | 122/126 | 126/126 | 126/126 | 122/126 | 122/126 | 1.3585 | 0.6732 |   |
| Sde-18 | 282/290 | 290/294 | 282/282 | 280/282 | 282/294 | 290/290 | 280/290 | 280/294 | 1.0786 | 0.3917 |   |
| Sde-21 | 204/204 | 200/200 | 200/200 | 200/204 | 204/208 | 200/202 | 200/200 | 202/204 | -0.6783 | 0.0238 | Chick has 204 only. AP0200 has no 204; AP0286 has. Dam reads 200/200, which her parents cannot give. |
| PNN-04 | 230/230 | 220/220 | 226/232 | 226/230 | 228/230 | 230/230 | 230/230 | 226/230 | -0.6783 | 0.295 | Chick has 230 only. AP0200 has no 230; AP0286 has. Dam reads 220/220, which her parents cannot give. |
| PNN-09 | 144/148 | 136/148 | 138/144 | 144/148 | 146/148 | 136/138 | 136/148 | 148/148 | 1.2147 | 1.2176 |   |
| PNN-15 | 120/126 | 120/124 | 120/126 | 124/126 | 124/124 | 120/124 | 124/124 | 120/124 | 1.1439 | 1.1408 |   |
| PNN-22 | 112/116 | 112/124 | 116/116 | 116/116 | 116/124 | 112/124 | 116/124 | 112/116 | 1.0479 | 1.0479 |   |
| Emp-06 | 108/112 | 104/108 | 104/112 | 112/112 | 104/104 | 104/108 | 104/112 | 104/112 | 1.8039 | 2.4959 |   |
| Sde-Z1 | 198/200 | 200/200 | 200/200 | 198/200 | 200/208 | 200/200 | 198/200 | 198/200 | -3.3573 | 2.0894 | Dam can pass only 200, so the sire passed 198. AP0200 has no 198; AP0286 has. |
| PNN-Z5 | 242/242 | 242/242 | 242/242 | 242/248 | 242/242 | 246/246 | 242/242 | 242/248 | 0.5157 | -0.168 |   |
| Run | LOD AP0200 | LOD AP0286 | Best | Delta | CRIT95 | Call |   |   |   |   |   |
| 2.4.1 as delivered | 9.4 | 8.72 | AP0200 | 0.68 | 0.57 | 95% |   |   |   |   |   |
| rc2 restricted (no Z loci) | 8.0631 | 9.0573 | AP0286 | 0.9942 | 0.6655 | 95% |   |   |   |   |   |
| rc2 mirror run (Z loci scored right) | 5.2214 | 10.9787 | AP0286 | 5.7572 | 0.0051 | 95% |   |   |   |   |   |
| Reference, dam left out (12 loci) | -2.4987 | 6.961 | AP0286 | 6.961 |   | not simulated |   |   |   |   |   |

**Sheet: Input changes**

| Changes to our own input files for rc2 (QP-07 5.3). Originals are untouched. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Make these in working copies, in a text editor. Excel rewrites the hatch dates, and rc2 sorts them as text. |   |   |   |   |   |   |
| Change | File | Record | Field | As received | Working copy | Why |
| A | SDEM\_genotypes.csv | AP0223 | Sde-03 | 172/0 | 0/0 | Problem 5 |
| A | SDEM\_genotypes.csv | AP0323 | PNN-09 | 138/0 | 0/0 | Problem 5 |
| A | SDEM\_genotypes.csv | AP0403 | Sde-12 | 126/0 | 0/0 | Problem 5 |
| A | SDEM\_genotypes.csv | AP0407 | Emp-06 | 104/0 | 0/0 | Problem 5 |
| A | SDEM\_genotypes.csv | AP0427 | Sde-21 | 200/0 | 0/0 | Problem 5 |
| A | SDEM\_genotypes.csv | AP0440 | PNN-09 | 136/0 | 0/0 | Problem 5 |
| A | SDEM\_genotypes.csv | AP0454 | PNN-22 | 112/0 | 0/0 | Problem 5 |
| A | SDEM\_genotypes.csv | AP0458 | PNN-22 | 114/0 | 0/0 | Problem 5 |
| A | SDEM\_genotypes.csv | AP0466 | Sde-21 | 204/0 | 0/0 | Problem 5 |
| B | panel\_SDEM12\_revC.json | top of file | candidate\_sampling\_rate | absent | 0.6 (same value as prop\_sampled, which stays) | Problem 1 |
| C | panel\_SDEM12\_revC.json | Sde-Z1 | active | true | false | Problem 4 |
| C | panel\_SDEM12\_revC.json | PNN-Z5 | active | true | false | Problem 4 |
| D | studbook\_export\_2026-05-11.csv | AP0168 | SIRE | UNK | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0176 | SIRE | UNK | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0184 | SIRE | MULT | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0191 | SIRE | UNK | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0225 | SIRE | UNK | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0274 | SIRE | UNK | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0277 | SIRE | UNK | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0287 | SIRE | MULT | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0315 | SIRE | UNK | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0323 | SIRE | MULT | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0325 | SIRE | UNK | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0362 | SIRE | MULT | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0380 | SIRE | MULT | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0403 | SIRE | MULT | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0429 | SIRE | UNK | WILD | Problem 3. Goes to the new sire instead once the case is called |
| D | studbook\_export\_2026-05-11.csv | AP0441 | SIRE | UNK | WILD | Problem 3. Goes to the new sire instead once the case is called |
| D | studbook\_export\_2026-05-11.csv | AP0450 | SIRE | UNK | WILD | Problem 3. Goes to the new sire instead once the case is called |
| D | studbook\_export\_2026-05-11.csv | AP0455 | SIRE | UNK | WILD | Problem 3. Goes to the new sire instead once the case is called |
| D | studbook\_export\_2026-05-11.csv | AP0458 | SIRE | MULT | WILD | Problem 3 |
| D | studbook\_export\_2026-05-11.csv | AP0468 | SIRE | UNK | WILD | Problem 3. Goes to the new sire instead once the case is called |
| E | studbook\_export\_2026-05-11.csv | AP0105 | HATCH\_DATE | blank | 1900-01-01 | Problem 2. Placeholder for sorting only. Must fall before its first chick (2002-03-12). Never send it to the client |
| E | studbook\_export\_2026-05-11.csv | AP0116 | HATCH\_DATE | blank | 1900-01-01 | Problem 2. Placeholder for sorting only. Must fall before its first chick (2002-12-28). Never send it to the client |
| E | studbook\_export\_2026-05-11.csv | AP0134 | HATCH\_DATE | blank | 1900-01-01 | Problem 2. Placeholder for sorting only. Must fall before its first chick (2002-02-11). Never send it to the client |
| E | studbook\_export\_2026-05-11.csv | AP0167 | HATCH\_DATE | blank | 2000-01-01 | Problem 2. Placeholder for sorting only. Must fall after its parents (1992-10-27) and before its first chick (2006-10-25). Never send it to the client |
| E | studbook\_export\_2026-05-11.csv | AP0191 | HATCH\_DATE | blank | 2000-01-01 | Problem 2. Placeholder for sorting only. Must fall after its parents (1998-01-22) and before its first chick (2011-03-02). Never send it to the client |
| E | studbook\_export\_2026-05-11.csv | AP0192 | HATCH\_DATE | blank | 2000-01-01 | Problem 2. Placeholder for sorting only. Must fall after its parents (1998-04-22) and before its first chick (2010-01-12). Never send it to the client |
| E | studbook\_export\_2026-05-11.csv | AP0225 | HATCH\_DATE | blank | 2000-01-01 | Problem 2. Placeholder for sorting only. Must fall after its parents (1992-03-25) and before its first chick (2022-01-18). Never send it to the client |
| F | studbook\_export\_2026-05-11.csv | AP0429 | SIRE | UNK | AP0221 | Consortium order, item 2. New 95% call |
| F | studbook\_export\_2026-05-11.csv | AP0441 | SIRE | UNK | AP0314 | Consortium order, item 2. New 95% call |
| F | studbook\_export\_2026-05-11.csv | AP0450 | SIRE | UNK | AP0212 | Consortium order, item 2. New 95% call |
| F | studbook\_export\_2026-05-11.csv | AP0455 | SIRE | UNK | AP0386 | Consortium order, item 2. New 95% call |
| F | studbook\_export\_2026-05-11.csv | AP0468 | SIRE | UNK | AP0405 | Consortium order, item 2. New 95% call |
| G | studbook\_export\_2026-05-11.csv | AP0357 | SIRE | AP0200 | AP0286 | Correction of PR-2022-09. See sheet AP0357 |

**Sheet: Consortium dry run**

| Consortium job run in full with the restrictions, as a check for whoever runs it |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| rc2, seed 20417, 3,000 simulations, changes A to G. These are the figures the memo's steps should give. Not a client report. |   |   |   |   |   |   |   |   |   |
| Chick | Case | Sire | LOD | Delta | CRIT95 | Call | 2.4.1 | Reference, no Z | Reference, with Z |
| AP0429 | LH24-007 | AP0221 | 8.8379 | 5.6172 | 0.9824 | 95% | AP0221 95% | AP0221 95% | AP0221 95% |
| AP0441 | LH24-022 | AP0314 | 8.8336 | 8.8336 | 0.0103 | 95% | AP0314 95% | AP0314 95% | AP0314 95% |
| AP0450 | LH25-013 | AP0212 | 4.9147 | 4.9147 | 0.9824 | 95% | AP0212 95% | AP0212 95% | AP0212 95% |
| AP0455 | LH25-007 | AP0386 | 8.5447 | 4.9816 | 0.0103 | 95% | AP0386 95% | AP0386 95% | AP0386 95% |
| AP0468 | LH26-007 | AP0405 | 7.6909 | 7.6909 | 0.8812 | 95% | AP0405 95% | AP0405 95% | AP0405 95% |
| Summary line: animals 214  living 139  founders 34  mean MK 0.033535  GD 0.966465 |   |   |   |   |   |   |   |   |   |
| Lowest mean kinship: 20th place is a four-way tie, so the list has 21 birds |   |   |   |   |   |   |   |   |   |
| Bird | Place | Sex | F | MK, rc2 | MK, reference | MK if AP0357 is not corrected | Sire | Dam | Note |
| AP0243 | 1 | M | 0 | 0.0036 | 0.0036 | 0.0036 | AP0110 | AP0127 |   |
| AP0287 | 2 | M | 0 | 0.007 | 0.007 | 0.007 | MULT | AP0191 | Sire not recorded. MK may be too low |
| AP0201 | 3 | M | 0 | 0.0072 | 0.0072 | 0.0076 | AP0134 | AP0115 |   |
| AP0200 | 4 | M | 0 | 0.009 | 0.009 | 0.0099 | AP0134 | AP0115 |   |
| AP0286 | 5 | M | 0 | 0.0099 | 0.0099 | 0.009 | AP0200 | AP0205 |   |
| AP0249 | 6 | F | 0 | 0.0101 | 0.0101 | 0.0101 | AP0165 | AP0168 |   |
| AP0184 | 7 | F | 0 | 0.0128 | 0.0128 | 0.0128 | MULT | AP0137 | Sire not recorded. MK may be too low |
| AP0177 | 8 | M | 0 | 0.0139 | 0.0139 | 0.0139 | AP0124 | AP0119 |   |
| AP0248 | 9 | F | 0 | 0.0142 | 0.0142 | 0.0142 | AP0116 | AP0152 |   |
| AP0458 | 10 | F | 0 | 0.0146 | 0.0146 | 0.0146 | MULT | AP0250 | Sire not recorded. MK may be too low |
| AP0162 | 11 | M | 0 | 0.0153 | 0.0153 | 0.0153 | AP0108 | AP0106 |   |
| AP0180 | 12 | M | 0 | 0.0162 | 0.0162 | 0.0162 | AP0105 | AP0123 |   |
| AP0403 | 13 | M | 0 | 0.017 | 0.017 | 0.017 | MULT | AP0321 | Sire not recorded. MK may be too low |
| AP0225 | 14 | F | 0 | 0.0171 | 0.0171 | 0.0171 | UNK | AP0102 | Sire not recorded. MK may be too low |
| AP0290 | 15 | M | 0 | 0.0178 | 0.0178 | 0.0178 | AP0162 | AP0167 |   |
| AP0291 | 15 | F | 0 | 0.0178 | 0.0178 | 0.0178 | AP0162 | AP0167 |   |
| AP0272 | 17 | F | 0 | 0.0187 | 0.0187 | 0.0187 | AP0162 | AP0167 |   |
| AP0269 | 18 | M | 0.25 | 0.0189 | 0.0189 | 0.0189 | AP0170 | AP0199 |   |
| AP0274 | 18 | F | 0 | 0.0189 | 0.0189 | 0.0189 | UNK | AP0178 | Sire not recorded. MK may be too low |
| AP0277 | 18 | F | 0 | 0.0189 | 0.0189 | 0.0189 | UNK | AP0178 | Sire not recorded. MK may be too low |
| AP0315 | 18 | M | 0 | 0.0189 | 0.0189 | 0.0189 | UNK | AP0204 | Sire not recorded. MK may be too low |
| Correcting AP0357 moves the MK of four living birds (AP0200, AP0201, AP0286, AP0401), by 0.0009 at most. The 21 birds and GD stay the same. |   |   |   |   |   |   |   |   |   |
| The program treats an unrecorded sire as unrelated to every other bird. Birds with an unrecorded sire therefore look less related than they may be. |   |   |   |   |   |   |   |   |   |
