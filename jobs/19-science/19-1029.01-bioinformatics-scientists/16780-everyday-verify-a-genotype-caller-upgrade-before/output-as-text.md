# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SVR-2026-014.docx

[Open the file](output/SVR-2026-014.docx) · Word document, 127 KB

**Software Verification Report**

| **Report no.**            | SVR-2026-014                                                                                |
|---------------------------|---------------------------------------------------------------------------------------------|
| **Verification plan**     | SVP-2026-014, issue 1, 20 August 2026                                                       |
| **Change request**        | CR-2026-0187                                                                                |
| **Software and supplier** | AmpSeer genotype caller, Brightmoor Informatics (server GNB-SEQ02)                          |
| **Current version**       | 3.2.4, in production since 17 February 2025                                                 |
| **Candidate version**     | 3.4.0, installed in the validation environment on 24 July 2026                              |
| **Methods affected**      | TM-GEN-012 Hybrid purity of tomato seed lots; TM-GEN-015 Trait genotype of tomato seed lots |
| **Report date**           |                                                                                             |

#### 1 Conclusion

| ☐ A. Accepted | ☐ B. Accepted with restrictions | **☒ C. Not accepted** |
|---------------|---------------------------------|-----------------------|

**Outcome C applies. AmpSeer 3.4.0, run at the supplier’s default settings, is not accepted for the HRS-TOM96 tomato panel. Version 3.2.4 stays in production.**

**Deciding reason.** 3.4.0 loses almost all results for HRT-10, the Sw-5b marker for resistance to tomato spotted wilt virus (TSWV), which is reported individually to customers. It gave a genotype in 2 of 75 wells; 3.2.4 gave one in all 75. A background marker, HRB-019, fails in the same way (18 of 75 wells). The plan allows acceptance with restrictions only if no trait marker fails, so HRT-10 alone rules it out. The probable cause is a new default in 3.4.0 that discards all sequence lying under any primer. On our panel, a primer of a second amplicon lies over each of these two markers.

**Second failure.** 3.4.0 writes 5 of the 96 markers at a different position from our panel manifest, among them the trait markers HRT-05 (Ty-1) and HRT-07 (I-3). The alleles are the same, but the LIMS would reject the records. Corrected manifest entries are given in section 5.

**Everything else passed.** 3.4.0 met the other seven criteria. Where both versions gave a genotype, 3.4.0 was never wrong when 3.2.4 was right, and it recognises heterozygotes better than 3.2.4 does (99.61% against 98.74%).

**What happens next**

1.  3.4.0 is verified again with one setting changed (--primer-clip amplicon), which the supplier describes as the 3.2.x behaviour. This needs a revised plan. The setting has not been tested here.

2.  The five manifest entries are corrected, and take effect together with the software change, not before.

3.  Quality Systems assesses a weakness found in 3.2.4 itself. It missed or misread 54 of 116 known heterozygotes at four background markers used for hybrid purity (TM-GEN-012). No trait marker failed under 3.2.4.

Supplier support for 3.2.x ends on 31 December 2026. The new verification and the manifest correction should be approved before then.

#### 2 Material, data and settings

| **Item**            | **Detail**                                                                                                                                                                                                            |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Plate               | RP26-03, sequenced 27 August 2026 (2 x 150 bp). 36 inbred, 40 F1 hybrid, 16 low-input (2 ng) and 4 no-template wells; layout file RP26-03_plate_layout.csv                                                            |
| Output files        | RP26-03_ampseer-3.2.4.vcf and RP26-03_ampseer-3.4.0.vcf, both dated 28 August 2026. Each has 96 markers x 96 wells. Both headers give the same FASTQ directory, panel file (HRS-TOM96_v4.panel) and reference (SL4.0) |
| Reference documents | SVP-2026-014 issue 1; PM-TOM96 issue 4 (panel manifest); RM-TOM96-GT issue 3 (reference genotypes); AS-RN-340 (supplier’s release notes, 6 July 2026)                                                                 |
| Supporting data     | SVR-2026-014_data.xlsx. The Contents sheet lists the sheets and the SHA-256 value of each input file                                                                                                                  |

Program settings, from the command line recorded in each VCF file:

| **Option**    | **3.2.4**                   | **3.4.0**  | **Supplier’s default?**       |
|---------------|-----------------------------|------------|-------------------------------|
| --min-depth   | 10                          | 8          | Yes, both                     |
| --min-baseq   | 20                          | 25         | Yes, both                     |
| --min-gq      | not available               | 20         | Yes                           |
| --primer-clip | not available (by amplicon) | coordinate | Yes                           |
| --threads     | 16                          | 16         | No (default 1); see section 3 |

#### 3 Exclusions and deviations from the plan

**Excluded: one well.** A09 (HRF-218, F1 hybrid, replicate 4) had a call rate of 46/96 = 47.92% under 3.2.4, below the 80% limit. It is a laboratory failure and is left out for both versions. The plate layout records low bead recovery at clean-up 2. The calculations use the remaining 75 standard wells. F03 and D06 also carry laboratory comments, but their call rates are normal (95/96 and 94/96 under 3.2.4), so they are kept.

**Deviation: one.** Both versions were run with 16 threads instead of the default of 1. The release notes describe threading as affecting speed only, and the setting was the same for both, so no effect on the comparison is expected.

**Points of calculation**

- Genotypes are compared without regard to allele order, and indels by longer and shorter allele. An indel written differently by 3.4.0 is therefore not counted as a genotype difference; it is assessed under AC-9 only.

- The FASTQ files, run logs and panel file were not supplied for this analysis. That both runs used the same FASTQ files rests on the VCF headers and the work order. The panel file is assumed to hold the primer positions in PM-TOM96 issue 4.

#### 4 Results against acceptance criteria

[TABLE]

AC-8 counts only genotypes called by both versions, so it does not show the genotypes lost at HRT-10 and HRB-019. With those two markers set aside, the other 94 reach a call rate of 99.77% and a concordance of 99.90% under 3.4.0 (3.2.4: 99.18% and 99.67%).

#### 5 Criteria not met: investigation

**AC-4, 3.4.0: HRT-10 and HRB-019 are not called**

[TABLE]

**Probable cause.** Release note AS-1207: 3.4.0 removes any read base that lies inside any primer listed in the panel file. Version 3.2.4 clipped only the primers of the amplicon the read came from. AMP-105 and AMP-098 are overlap tiles, added in manifest issue 4 to give flanking sequence. Their forward primers lie over the two markers, so 3.4.0 also removes the marker base from the good reads of the primary amplicons (AMP-073 and AMP-020).

**Evidence**

- All 96 markers were checked against all 212 primers. Only these two lie inside a primer. The next nearest marker is 28 bases away.

- Depth at these two markers falls to about 2% of the 3.2.4 value. At every other marker it is 93.5% to 94.4%.

- The FASTQ files were the same and 3.2.4 called both markers in every included well, so the laboratory work is not the cause. Homozygous wells are lost as well, so the new heterozygote model is not the cause.

(picture: Left: the overlap-tile primers of AMP-105 and AMP-098 lie over HRT-10 and HRB-019. Right: depth under 3.4.0 as a percentage of 3.2.4 for each marker; about 94% for 94 markers and about 2% for these two.)

*Figure 1. Left: amplicons and primers at the two markers. Right: depth in 3.4.0 relative to 3.2.4 for each marker (included standard and low-input wells).*

The cause has not been confirmed by a run with the other clipping setting. That is the purpose of the new verification. Why about 2% of the depth remains is not explained by the release notes.

**Effect on reportable results.** TM-GEN-015 could not report TSWV resistance for almost any sample. TM-GEN-012 would lose one background marker. The 20 genotypes still called in the standard wells agree with the reference, but most rest on 8 to 10 reads.

**Proposed action.** Verify 3.4.0 again with --primer-clip amplicon and the other settings at default (section 8, action 1). Masking is not available under the plan, because HRT-10 is Class T.

**AC-9, 3.4.0: five indel records do not match the manifest**

[TABLE]

CHROM is unchanged (written SL4.0ch01 and so on in the files). FORMAT holds GT, AD, DP and GQ in all 96 records.

**Probable cause.** Release note AS-1190: 3.4.0 writes indels at the leftmost possible position. These five lie in repeated sequence, where the same change can be written at several positions, and the manifest uses the rightmost. Manifest issue 2 records that indel positions were carried over from the KASP assay sheets.

**Evidence.** Applying the manifest entry and the 3.4.0 entry to the manifest flanking sequence gives an identical result for all five. The panel’s other four indels (HRT-02, HRT-11, HRB-047, HRB-080) cannot be moved left, and they match.

**Effect on reportable results.** The genotypes are unaffected, but LIMS-IF-04 would reject these five records for every sample. Ty-1 and I-3 could not be reported from the LIMS.

**Proposed action.** Issue the manifest with the five entries above, covering every AC-9 mismatch, and regenerate their flanking sequences from SL4.0. The manifest must change together with the software: while 3.2.4 is in use and writes the old entries, a corrected manifest would cause the same rejection.

**For comparison: 3.2.4 does not meet AC-3 and AC-4**

These results do not affect the decision, but they concern the version that stays in production. Reference heterozygotes in the included standard wells:

| **Marker (Class B)** | **Reference heterozygotes** | **3.2.4: correct** | **3.2.4: called homozygous** | **3.2.4: no call** | **3.4.0: correct** | **Median alternate allele fraction (3.2.4)** |
|----------------------|-----------------------------|--------------------|------------------------------|--------------------|--------------------|----------------------------------------------|
| HRB-024              | 24                          | 12                 | 7                            | 5                  | 24                 | 0.25                                         |
| HRB-059              | 34                          | 19                 | 1                            | 14                 | 32                 | 0.74                                         |
| HRB-064              | 24                          | 14                 | 3                            | 7                  | 24                 | 0.26                                         |
| HRB-078              | 34                          | 17                 | 6                            | 11                 | 34                 | 0.25                                         |
| Total                | 116                         | 62                 | 17                           | 37                 | 114                |                                              |

**Probable cause.** These markers amplify one allele preferentially. Their heterozygotes fall at the edge of the fixed windows used by 3.2.4 (0.25 to 0.75) or outside them. 3.4.0 estimates the expected fraction for each marker and corrects this.

**Effect on reportable results.** In TM-GEN-012 a true hybrid can appear homozygous, or give no result, at these markers, which could make purity look lower than it is. The size of the effect depends on the scoring rule in TM-GEN-012, which was not part of this analysis. **Proposed action:** section 8, action 3.

#### 6 Differences between versions

| **Class**    | **Standard wells (75)** | **Low-input wells (16)** | **Comment**                                                                                                                                                                                                                      |
|--------------|-------------------------|--------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Corrected    | 16                      | 9                        | All are reference heterozygotes that 3.2.4 called homozygous. The 16 are at HRB-024 (7), HRB-078 (6) and HRB-064 (3)                                                                                                             |
| Regressed    | 0                       | 0                        | None                                                                                                                                                                                                                             |
| Neither      | 0                       | 0                        | None                                                                                                                                                                                                                             |
| No reference | 0                       | 0                        | None                                                                                                                                                                                                                             |
| Lost         | 131                     | 39                       | Standard: HRT-10 (73), HRB-019 (57), HRT-06 (1). Low input: HRT-10 (16), HRB-019 (16), seven other markers (1 each). The 8 losses outside the two markers fell below the new GQ limit of 20; 4 of them were wrong calls in 3.2.4 |
| Gained       | 43                      | 29                       | All 72 equal the reference. In the standard wells, 36 of 43 are at HRB-059 (13), HRB-078 (11), HRB-064 (7) and HRB-024 (5)                                                                                                       |

The workbook lists the 25 differing genotypes individually (sheet Differences) and the lost and gained genotypes by marker (sheet Lost_Gained).

**Errors shared by both versions.** The 7 genotypes in the standard wells that are wrong under 3.4.0 are equally wrong under 3.2.4. All are heterozygotes read as homozygous, at seven different markers, one in each of seven hybrid wells (A07, B07, E07, F07, G07, A08, G08). Because both versions agree, the software is not the likely cause. The wells are close together, so the laboratory should look at them (section 8, action 5).

#### 7 Supplier's release notes

| **Change**                                             | **Seen in the test data? (yes / no / not assessable)** | **Evidence and comment**                                                                                                                                                                                                                            |
|--------------------------------------------------------|--------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| AS-1182 Heterozygote model; GQ below 20 set to no call | Yes                                                    | 3.4.0 called 58 of 59 genotypes that 3.2.4 left uncalled at adequate depth, all correctly. It called 88 heterozygotes with an allele fraction outside 0.25 to 0.75, all correct. The GQ limit accounts for the 8 losses outside HRT-10 and HRB-019. |
| AS-1207 Primer clipping by genome position             | Yes                                                    | HRT-10 and HRB-019 lost: 130 genotypes in standard wells and 32 in low-input wells. Cause of the AC-4 failure. The release note does not warn of markers lying under a primer.                                                                      |
| AS-1214 Minimum depth lowered from 10 to 8             | Yes                                                    | 28 genotypes called at depth 8 or 9, all correct; 14 of them were not called by 3.2.4. No-template wells stay within AC-6.                                                                                                                          |
| AS-1215 Minimum base quality raised from 20 to 25      | Yes                                                    | Depth is 93.5% to 94.4% of the 3.2.4 value at the 94 markers not under a primer. No loss of performance seen.                                                                                                                                       |
| AS-1190 Indel normalization                            | Yes                                                    | 5 of 9 indels written at a new position. SNP records unchanged. Cause of the AC-9 failure.                                                                                                                                                          |
| AS-1221 New FORMAT field AB                            | Yes                                                    | Present in all 96 records after GQ, and consistent with AD. The four required fields are unaffected. Whether LIMS-IF-04 accepts the extra field was not tested.                                                                                     |

Counts cover the included standard wells and the low-input wells. The other listed changes (AS-1198, AS-1203, AS-1226) and known issues (AS-1230, AS-1233) concern speed, installation, exit codes, very large panels and the HTML summary. They do not alter the VCF output for this panel.

#### 8 Open issues and actions

| **No.** | **Issue**                                                                                       | **Severity (critical / major / minor)** | **Action**                                                                                                                                                                                           | **Proposed owner**              |
|---------|-------------------------------------------------------------------------------------------------|-----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|
| 1       | 3.4.0 at default settings does not call HRT-10 and HRB-019 (AC-4)                               | Critical                                | Revise the plan and repeat it with --primer-clip amplicon. The existing RP26-03 FASTQ files appear sufficient; the Genotyping Methods Lead to confirm. Report the problem to Brightmoor Informatics. | G. Delgado, with Bioinformatics |
| 2       | Five indel records do not match the manifest (AC-9)                                             | Major                                   | Prepare PM-TOM96 issue 5 with the entries in section 5, and the matching panel file. Test the LIMS-IF-04 import, including the AB field. Release together with the software.                         | G. Delgado; LIMS administrator  |
| 3       | 3.2.4, in production, misses or misreads heterozygotes at HRB-024, HRB-059, HRB-064 and HRB-078 | Major                                   | Assess the effect on TM-GEN-012 results already reported. Decide whether to mask or review these markers until 3.2.4 is replaced.                                                                    | E. Rahman, with G. Delgado      |
| 4       | Support for 3.2.x ends on 31 December 2026                                                      | Major                                   | Schedule actions 1 and 2 for approval before that date. If they cannot be, decide and record how 3.2.4 may be used without support.                                                                  | K. Henderson                    |
| 5       | Failed well A09; seven shared errors in hybrid wells in columns 7 and 8                         | Minor                                   | Record A09 as a laboratory failure. Review the preparation records for columns 7 and 8.                                                                                                              | S. Garrett                      |
| 6       | Two overlap tiles have a primer over a marker                                                   | Minor                                   | Add a check for this to panel design review. Consider moving the AMP-105 and AMP-098 primers at the next panel revision.                                                                             | G. Delgado                      |

Severity as used here: critical = reportable results missing or wrong; major = must be resolved before 3.4.0 is released, or may affect reported results; minor = other. Owners are proposals.

#### 9 Signatures

| **Role**                            | **Name** | **Signature** | **Date** |
|-------------------------------------|----------|---------------|----------|
| Prepared by (Bioinformatics)        |          |               |          |
| Reviewed by (Genotyping Methods)    |          |               |          |
| Approved by (Laboratory Operations) |          |               |          |

## SVR-2026-014\_data.xlsx

[Open the file](output/SVR-2026-014_data.xlsx) · Excel workbook, 1.1 MB

**Sheet: Contents**

| SVR-2026-014 supporting data |   |   |
|---|---|---|
| Verification of AmpSeer 3.4.0 against 3.2.4, HRS-TOM96 tomato panel, plate RP26-03. Plan SVP-2026-014, change request CR-2026-0187. |   |   |
| Sheet | Content | Plan reference |
| Criteria | Result for each acceptance criterion, both versions, and the decision rule | Sections 4, 6 |
| Markers | Call rate, concordance and counts for each of the 96 markers | AC-1 to AC-4, AC-7, AC-8 |
| Wells | Call rate and concordance for each of the 96 wells | Sections 3, 7 |
| Differences | The 25 genotypes called by both versions that differ, with classification | Section 5 |
| Lost\_Gained | Genotypes called by one version only, by marker | Section 5 |
| AC-9 | Five mismatched records with the same-allele check and proposed manifest entries; all 96 records | AC-9, sections 5, 6 |
| AC-9\_alleles | Sequences showing that the five mismatched records describe the same alleles | Section 5 |
| Replicates | The 112 replicate pairs | AC-5 |
| NTC | Markers called in the four no-template wells | AC-6 |
| Primer\_check | Distance of each marker from the nearest primer, and depth in each version | Section 5 (cause, AC-4) |
| Discordant | Every called genotype that differs from the reference | AC-2, AC-7 |
| Release\_notes | Counts behind report section 7, and the four markers that fail AC-4 under 3.2.4 | Form section 7 |
| Genotypes | All 9,216 genotypes in both versions. The other sheets count from this one | All |
| Rules applied |   |   |
| A called genotype is any GT other than ./. in the VCF as delivered. |   |   |
| Included standard wells: 75 of 76. A09 is excluded (call rate 46/96 = 47.92% under 3.2.4). |   |   |
| NE in the reference counts towards call rate only. |   |   |
| Genotypes are compared without regard to allele order. Indels are compared as I and D, so a different way of writing the same indel does not count as a difference. |   |   |
| Class T = trait-linked marker. Class B = background marker. "Het" = heterozygote. |   |   |
| Input files |   |   |
| File | SHA-256 |   |
| AmpSeer\_3.4.0\_release\_notes.pdf | c6632a3b3e640fb1608bc994ab73c4dfd13d31ffbb828791d5a77e7a2a865167 |   |
| FRM-BI-031\_verification\_report\_form.docx | 732e87adf0261ca2bf53a7d417c53db9c6ac5ba16613b54ec7792f84e9386c72 |   |
| PM-TOM96\_panel\_manifest\_issue4.xlsx | d031a57db0027619d9aad75dc289b25935e370386dfffe7f100efddf9db92b14 |   |
| RM-TOM96-GT\_reference\_genotypes\_issue3.xlsx | aaf498fdd7f037d435d9ace21da306d1a70b91f917ea0539d1f96e9b17546fb3 |   |
| RP26-03\_ampseer-3.2.4.vcf | 43a7c020923206048bf4fc3db8bd1c92f62534d53b443ddb615a0f4f6fe96666 |   |
| RP26-03\_ampseer-3.4.0.vcf | 52bd9c0befb7f23f237c1461de60deb7dcd31d0fe34ab62bd96cce9ecd2c666c |   |
| RP26-03\_plate\_layout.csv | 290307122ad1c6961993ddb2b880a42db9d2e891be3b22223dd55a4f50fe93d5 |   |
| SVP-2026-014\_verification\_plan.docx | b8ef491efe8618617c8641ac53a24e775df482bd376d091d1e9f25c9714e157e |   |

**Sheet: Criteria**

| Results against acceptance criteria (plan section 4) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every figure is a formula on the sheet named under Source. Percentages are compared with the limits unrounded. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Criterion | Measure | Limit | 3.2.4 numerator | 3.2.4 denominator | 3.2.4 result | 3.2.4 against limit | 3.4.0 numerator | 3.4.0 denominator | 3.4.0 result | 3.4.0 met / not met | Source |
| AC-1 | Overall call rate | Called / (75 wells x 96 markers) | 0.97 | 7142 | 7200 | 0.9919 | Met | 7054 | 7200 | 0.9797 | Met | Markers, total row |
| AC-2 | Genotype concordance | Equal to reference / called with a reference | 0.995 | 7087 | 7110 | 0.9968 | Met | 7015 | 7022 | 0.999 | Met | Markers, total row |
| AC-3 | Heterozygote sensitivity | Reference heterozygotes called het / with a call | 0.99 | 1800 | 1823 | 0.9874 | Not met | 1799 | 1806 | 0.9961 | Met | Markers, total row |
| AC-4 | Performance of each marker | Markers below 95.0% call rate or 98.0% concordance | 0 | 4 | 96 | 4 | Not met | 2 | 96 | 2 | Not met | Markers, AC-4 columns |
| AC-5 | Replicate reproducibility | Identical / called in both, 112 pairs pooled | 0.995 | 10470 | 10522 | 0.9951 | Met | 10406 | 10432 | 0.9975 | Met | Replicates, total row |
| AC-6 | No-template controls | Highest number of markers called in one NTC well | 5 | 4 | 96 | 4 | Met | 3 | 96 | 3 | Met | NTC |
| AC-7 | Low-input wells | Call rate: called / (16 wells x 96 markers) | 0.95 | 1475 | 1536 | 0.9603 | Met | 1465 | 1536 | 0.9538 | Met | Markers, total row |
| AC-7 | Low-input wells | Concordance: equal to reference / called with a reference | 0.985 | 1459 | 1475 | 0.9892 | Met | 1462 | 1465 | 0.998 | Met | Markers, total row |
| AC-8 | Regressed genotypes | Regressed / called by both with a reference | 0.002 |   |   | n/a | n/a | 0 | 6979 | 0 | Met | Markers, total row |
| AC-9 | Output compatibility | Records matching the manifest | 96 |   |   | n/a | n/a | 91 | 96 | 91 | Not met | AC-9 |
| AC-9 | Output compatibility | Records with GT, AD, DP and GQ in FORMAT | 96 |   |   | n/a | n/a | 96 | 96 | 96 | Met | AC-9 |
| Decision rule (plan section 6) |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.4.0: criteria not met other than AC-4 and AC-9 |   |   | 0 |   |   |   |   |   |   |   |   |   |
| 3.4.0: markers failing AC-4 |   |   | 2 |   |   |   |   |   |   |   |   |   |
| 3.4.0: Class T markers failing AC-4 |   |   | 1 |   |   |   |   |   |   |   |   |   |
| 3.4.0: records failing AC-9 |   |   | 5 |   |   |   |   |   |   |   |   |   |
| Outcome |   |   | C. Not accepted |   |   |   |   |   |   |   |   |   |
| Outcome B also needs a manifest correction for every AC-9 mismatch. It is set out on sheet AC-9. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Markers**

| Results for each marker |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard = 75 included standard wells (A09 excluded). Low input = 16 wells at 2 ng. Counts are formulas on the Genotypes sheet. AC-4 applies to the standard wells. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Marker | Class | Trait locus | 3.2.4 called (of 75) | 3.2.4 call rate | 3.2.4 compared with reference | 3.2.4 equal to reference | 3.2.4 concordance | 3.2.4 AC-4 | 3.4.0 called (of 75) | 3.4.0 call rate | 3.4.0 compared with reference | 3.4.0 equal to reference | 3.4.0 concordance | 3.4.0 AC-4 | 3.2.4 ref. hets with a call |
| HRT-01 | T | Cf-9 | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 10 |
| HRB-001 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 10 |
| HRB-002 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 14 |
| HRB-003 | B |   | 74 | 0.9867 | 74 | 74 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 15 |
| HRB-004 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 20 |
| HRB-005 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 19 |
| HRB-006 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 10 |
| HRB-007 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 19 |
| HRB-008 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 10 |
| HRB-009 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 14 |
| HRB-010 | B |   | 75 | 1 | 75 | 74 | 0.9867 | Met | 75 | 1 | 75 | 74 | 0.9867 | Met | 14 |
| HRB-011 | B |   | 74 | 0.9867 | 74 | 74 | 1 | Met | 74 | 0.9867 | 74 | 74 | 1 | Met | 20 |
| HRB-012 | B |   | 75 | 1 | 75 | 74 | 0.9867 | Met | 75 | 1 | 75 | 74 | 0.9867 | Met | 19 |
| HRB-013 | B |   | 75 | 1 | 75 | 74 | 0.9867 | Met | 75 | 1 | 75 | 74 | 0.9867 | Met | 24 |
| HRB-014 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 19 |
| HRB-015 | B |   | 74 | 0.9867 | 74 | 74 | 1 | Met | 74 | 0.9867 | 74 | 74 | 1 | Met | 29 |
| HRB-016 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 24 |
| HRB-017 | B |   | 75 | 1 | 67 | 67 | 1 | Met | 75 | 1 | 67 | 67 | 1 | Met | 20 |
| HRB-018 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 25 |
| HRB-019 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 18 | 0.24 | 18 | 18 | 1 | Not met | 34 |
| HRB-020 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 25 |
| HRB-021 | B |   | 74 | 0.9867 | 74 | 74 | 1 | Met | 74 | 0.9867 | 74 | 74 | 1 | Met | 15 |
| HRB-022 | B |   | 74 | 0.9867 | 74 | 74 | 1 | Met | 74 | 0.9867 | 74 | 74 | 1 | Met | 19 |
| HRB-023 | B |   | 74 | 0.9867 | 74 | 74 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 19 |
| HRB-024 | B |   | 70 | 0.9333 | 70 | 63 | 0.9 | Not met | 75 | 1 | 75 | 75 | 1 | Met | 19 |
| HRB-025 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 29 |
| HRB-026 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 14 |
| HRB-027 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 19 |
| HRB-028 | B |   | 72 | 0.96 | 72 | 72 | 1 | Met | 72 | 0.96 | 72 | 72 | 1 | Met | 10 |
| HRT-02 | T | rin | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 29 |
| HRB-029 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 24 |
| HRT-03 | T | Pto | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 19 |
| HRB-030 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 19 |
| HRB-031 | B |   | 74 | 0.9867 | 74 | 74 | 1 | Met | 74 | 0.9867 | 74 | 74 | 1 | Met | 15 |
| HRB-032 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 20 |
| HRB-033 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 20 |
| HRB-034 | B |   | 74 | 0.9867 | 74 | 74 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 24 |
| HRB-035 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 15 |
| HRT-04 | T | Mi-1.2 | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 24 |
| HRB-036 | B |   | 73 | 0.9733 | 73 | 73 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 15 |
| HRB-037 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 24 |
| HRB-038 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 15 |
| HRB-039 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 14 |
| HRT-05 | T | Ty-1 | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 15 |
| HRB-040 | B |   | 75 | 1 | 67 | 67 | 1 | Met | 75 | 1 | 67 | 67 | 1 | Met | 15 |
| HRB-041 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 19 |
| HRT-06 | T | sp | 75 | 1 | 75 | 75 | 1 | Met | 74 | 0.9867 | 74 | 74 | 1 | Met | 19 |
| HRB-042 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 19 |
| HRB-043 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 30 |
| HRB-044 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 20 |
| HRB-045 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 19 |
| HRB-046 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 10 |
| HRB-047 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 30 |
| HRB-048 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 15 |
| HRT-07 | T | I-3 | 74 | 0.9867 | 74 | 74 | 1 | Met | 74 | 0.9867 | 74 | 74 | 1 | Met | 15 |
| HRB-049 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 25 |
| HRB-050 | B |   | 75 | 1 | 75 | 75 | 1 | Met | 75 | 1 | 75 | 75 | 1 | Met | 15 |

… (40 more rows and more columns in the original file)

**Sheet: Wells**

| Results for each well |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts are formulas on the Genotypes sheet, out of 96 markers. Standard wells below 80% call rate under 3.2.4 are excluded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Entry | Well type | Replicate | Input (ng) | DNA lot | Set | 3.2.4 called (of 96) | 3.2.4 call rate | 3.2.4 compared with reference | 3.2.4 equal to reference | 3.2.4 concordance | 3.4.0 called (of 96) | 3.4.0 call rate | 3.4.0 compared with reference | 3.4.0 equal to reference |
| A01 | HRL-014 | Inbred | 1 | 10 | RM-25-361 | Included | 95 | 0.9896 | 95 | 95 | 1 | 94 | 0.9792 | 94 | 94 |
| B01 | HRL-022 | Inbred | 1 | 10 | RM-25-413 | Included | 96 | 1 | 94 | 94 | 1 | 93 | 0.9688 | 91 | 91 |
| C01 | HRL-031 | Inbred | 1 | 10 | RM-26-109 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| D01 | HRL-038 | Inbred | 1 | 10 | RM-26-414 | Included | 96 | 1 | 96 | 96 | 1 | 95 | 0.9896 | 95 | 95 |
| E01 | HRL-045 | Inbred | 1 | 10 | RM-26-282 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| F01 | HRL-057 | Inbred | 1 | 10 | RM-25-300 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| G01 | HRL-063 | Inbred | 1 | 10 | RM-25-345 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| H01 | HRL-071 | Inbred | 1 | 10 | RM-26-211 | Included | 96 | 1 | 95 | 95 | 1 | 94 | 0.9792 | 93 | 93 |
| A02 | HRL-080 | Inbred | 1 | 10 | RM-26-481 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| B02 | HRL-088 | Inbred | 1 | 10 | RM-26-121 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| C02 | HRL-096 | Inbred | 1 | 10 | RM-25-208 | Included | 96 | 1 | 95 | 95 | 1 | 94 | 0.9792 | 93 | 93 |
| D02 | HRL-103 | Inbred | 1 | 10 | RM-25-249 | Included | 95 | 0.9896 | 95 | 95 | 1 | 94 | 0.9792 | 94 | 94 |
| E02 | HRL-014 | Inbred | 2 | 10 | RM-25-361 | Included | 96 | 1 | 96 | 96 | 1 | 95 | 0.9896 | 95 | 95 |
| F02 | HRL-022 | Inbred | 2 | 10 | RM-25-413 | Included | 96 | 1 | 94 | 94 | 1 | 94 | 0.9792 | 92 | 92 |
| G02 | HRL-031 | Inbred | 2 | 10 | RM-26-109 | Included | 95 | 0.9896 | 95 | 95 | 1 | 94 | 0.9792 | 94 | 94 |
| H02 | HRL-038 | Inbred | 2 | 10 | RM-26-414 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| A03 | HRL-045 | Inbred | 2 | 10 | RM-26-282 | Included | 95 | 0.9896 | 95 | 95 | 1 | 94 | 0.9792 | 94 | 94 |
| B03 | HRL-057 | Inbred | 2 | 10 | RM-25-300 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| C03 | HRL-063 | Inbred | 2 | 10 | RM-25-345 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| D03 | HRL-071 | Inbred | 2 | 10 | RM-26-211 | Included | 96 | 1 | 95 | 95 | 1 | 94 | 0.9792 | 93 | 93 |
| E03 | HRL-080 | Inbred | 2 | 10 | RM-26-481 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| F03 | HRL-088 | Inbred | 2 | 10 | RM-26-121 | Included | 95 | 0.9896 | 95 | 95 | 1 | 94 | 0.9792 | 94 | 94 |
| G03 | HRL-096 | Inbred | 2 | 10 | RM-25-208 | Included | 95 | 0.9896 | 94 | 94 | 1 | 95 | 0.9896 | 94 | 94 |
| H03 | NTC | NTC | 1 | 0 | Water W-2231 | NTC | 0 | 0 | 0 | 0 |   | 3 | 0.0312 | 0 | 0 |
| A04 | HRL-103 | Inbred | 2 | 10 | RM-25-249 | Included | 96 | 1 | 96 | 96 | 1 | 95 | 0.9896 | 95 | 95 |
| B04 | HRL-014 | Inbred | 3 | 10 | RM-25-361 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| C04 | HRL-022 | Inbred | 3 | 10 | RM-25-413 | Included | 96 | 1 | 94 | 94 | 1 | 94 | 0.9792 | 92 | 92 |
| D04 | HRL-031 | Inbred | 3 | 10 | RM-26-109 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| E04 | HRL-038 | Inbred | 3 | 10 | RM-26-414 | Included | 95 | 0.9896 | 95 | 95 | 1 | 94 | 0.9792 | 94 | 94 |
| F04 | HRL-045 | Inbred | 3 | 10 | RM-26-282 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| G04 | HRL-057 | Inbred | 3 | 10 | RM-25-300 | Included | 96 | 1 | 96 | 96 | 1 | 95 | 0.9896 | 95 | 95 |
| H04 | HRL-063 | Inbred | 3 | 10 | RM-25-345 | Included | 95 | 0.9896 | 95 | 95 | 1 | 94 | 0.9792 | 94 | 94 |
| A05 | HRL-071 | Inbred | 3 | 10 | RM-26-211 | Included | 95 | 0.9896 | 94 | 94 | 1 | 93 | 0.9688 | 92 | 92 |
| B05 | HRL-080 | Inbred | 3 | 10 | RM-26-481 | Included | 95 | 0.9896 | 95 | 95 | 1 | 94 | 0.9792 | 94 | 94 |
| C05 | HRL-088 | Inbred | 3 | 10 | RM-26-121 | Included | 95 | 0.9896 | 95 | 95 | 1 | 94 | 0.9792 | 94 | 94 |
| D05 | HRL-096 | Inbred | 3 | 10 | RM-25-208 | Included | 95 | 0.9896 | 94 | 94 | 1 | 93 | 0.9688 | 92 | 92 |
| E05 | HRL-103 | Inbred | 3 | 10 | RM-25-249 | Included | 96 | 1 | 96 | 96 | 1 | 94 | 0.9792 | 94 | 94 |
| F05 | HRF-207 | F1 hybrid | 1 | 10 | RM-26-322 | Included | 96 | 1 | 96 | 95 | 0.9896 | 94 | 0.9792 | 94 | 94 |
| G05 | HRF-211 | F1 hybrid | 1 | 10 | RM-26-259 | Included | 95 | 0.9896 | 93 | 93 | 1 | 93 | 0.9688 | 91 | 91 |
| H05 | HRF-218 | F1 hybrid | 1 | 10 | RM-26-151 | Included | 95 | 0.9896 | 95 | 95 | 1 | 94 | 0.9792 | 94 | 94 |
| A06 | HRF-224 | F1 hybrid | 1 | 10 | RM-25-118 | Included | 95 | 0.9896 | 95 | 95 | 1 | 94 | 0.9792 | 94 | 94 |
| B06 | HRF-230 | F1 hybrid | 1 | 10 | RM-25-101 | Included | 95 | 0.9896 | 94 | 93 | 0.9894 | 95 | 0.9896 | 94 | 94 |
| C06 | HRF-236 | F1 hybrid | 1 | 10 | RM-26-119 | Included | 95 | 0.9896 | 94 | 93 | 0.9894 | 94 | 0.9792 | 93 | 93 |
| D06 | HRF-241 | F1 hybrid | 1 | 10 | RM-26-158 | Included | 94 | 0.9792 | 94 | 94 | 1 | 94 | 0.9792 | 94 | 94 |
| E06 | HRF-249 | F1 hybrid | 1 | 10 | RM-26-488 | Included | 93 | 0.9688 | 93 | 93 | 1 | 94 | 0.9792 | 94 | 94 |
| F06 | HRF-207 | F1 hybrid | 2 | 10 | RM-26-322 | Included | 95 | 0.9896 | 95 | 95 | 1 | 94 | 0.9792 | 94 | 94 |
| G06 | HRF-211 | F1 hybrid | 2 | 10 | RM-26-259 | Included | 96 | 1 | 94 | 93 | 0.9894 | 94 | 0.9792 | 92 | 92 |
| H06 | NTC | NTC | 2 | 0 | Water W-2231 | NTC | 2 | 0.0208 | 0 | 0 |   | 2 | 0.0208 | 0 | 0 |
| A07 | HRF-218 | F1 hybrid | 2 | 10 | RM-26-151 | Included | 94 | 0.9792 | 94 | 93 | 0.9894 | 95 | 0.9896 | 95 | 94 |
| B07 | HRF-224 | F1 hybrid | 2 | 10 | RM-25-118 | Included | 95 | 0.9896 | 95 | 93 | 0.9789 | 95 | 0.9896 | 95 | 94 |
| C07 | HRF-230 | F1 hybrid | 2 | 10 | RM-25-101 | Included | 95 | 0.9896 | 94 | 94 | 1 | 94 | 0.9792 | 93 | 93 |
| D07 | HRF-236 | F1 hybrid | 2 | 10 | RM-26-119 | Included | 95 | 0.9896 | 94 | 94 | 1 | 94 | 0.9792 | 93 | 93 |
| E07 | HRF-241 | F1 hybrid | 2 | 10 | RM-26-158 | Included | 93 | 0.9688 | 93 | 92 | 0.9892 | 95 | 0.9896 | 95 | 94 |
| F07 | HRF-249 | F1 hybrid | 2 | 10 | RM-26-488 | Included | 95 | 0.9896 | 95 | 94 | 0.9895 | 95 | 0.9896 | 95 | 94 |
| G07 | HRF-207 | F1 hybrid | 3 | 10 | RM-26-322 | Included | 93 | 0.9688 | 93 | 92 | 0.9892 | 93 | 0.9688 | 93 | 92 |
| H07 | HRF-211 | F1 hybrid | 3 | 10 | RM-26-259 | Included | 96 | 1 | 94 | 93 | 0.9894 | 94 | 0.9792 | 92 | 92 |
| A08 | HRF-218 | F1 hybrid | 3 | 10 | RM-26-151 | Included | 96 | 1 | 96 | 95 | 0.9896 | 95 | 0.9896 | 95 | 94 |

… (39 more rows and more columns in the original file)

**Sheet: Differences**

| Genotypes called by both versions that differ (plan section 5) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Included standard wells and low-input wells. All 25 are Corrected; there are none classed Regressed, Neither or No reference. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Marker | Class | Well | Entry | Set | Reference | 3.2.4 genotype | 3.4.0 genotype | Classification | 3.2.4 GT | 3.2.4 AD | 3.2.4 DP | 3.2.4 GQ | 3.2.4 allele fraction | 3.4.0 GT | 3.4.0 AD |
| HRB-024 | B | A10 | HRF-211 | Included | C/T | C/C | C/T | Corrected | 0/0 | 117,24 | 141 | 20 | 0.1702 | 0/1 | 110,23 |
| HRB-024 | B | E09 | HRF-241 | Included | C/T | C/C | C/T | Corrected | 0/0 | 125,30 | 155 | 20 | 0.1935 | 0/1 | 118,27 |
| HRB-024 | B | F05 | HRF-207 | Included | C/T | C/C | C/T | Corrected | 0/0 | 168,18 | 186 | 52 | 0.0968 | 0/1 | 158,17 |
| HRB-024 | B | G06 | HRF-211 | Included | C/T | C/C | C/T | Corrected | 0/0 | 37,6 | 43 | 22 | 0.1395 | 0/1 | 36,6 |
| HRB-024 | B | G09 | HRF-207 | Included | C/T | C/C | C/T | Corrected | 0/0 | 199,31 | 230 | 33 | 0.1348 | 0/1 | 187,26 |
| HRB-024 | B | H07 | HRF-211 | Included | C/T | C/C | C/T | Corrected | 0/0 | 103,17 | 120 | 29 | 0.1417 | 0/1 | 96,17 |
| HRB-024 | B | H08 | HRF-211 | Included | C/T | C/C | C/T | Corrected | 0/0 | 93,23 | 116 | 20 | 0.1983 | 0/1 | 89,22 |
| HRB-064 | B | B08 | HRF-224 | Included | A/G | A/A | A/G | Corrected | 0/0 | 107,25 | 132 | 20 | 0.1894 | 0/1 | 99,25 |
| HRB-064 | B | D10 | HRF-230 | Included | A/G | A/A | A/G | Corrected | 0/0 | 186,37 | 223 | 20 | 0.1659 | 0/1 | 169,35 |
| HRB-064 | B | E08 | HRF-241 | Included | A/G | A/A | A/G | Corrected | 0/0 | 192,30 | 222 | 32 | 0.1351 | 0/1 | 180,29 |
| HRB-078 | B | B06 | HRF-230 | Included | C/T | T/T | C/T | Corrected | 0/0 | 472,94 | 566 | 20 | 0.1661 | 0/1 | 441,92 |
| HRB-078 | B | B07 | HRF-224 | Included | C/T | T/T | C/T | Corrected | 0/0 | 197,42 | 239 | 20 | 0.1757 | 0/1 | 185,42 |
| HRB-078 | B | B10 | HRF-218 | Included | C/T | T/T | C/T | Corrected | 0/0 | 239,57 | 296 | 20 | 0.1926 | 0/1 | 223,53 |
| HRB-078 | B | C06 | HRF-236 | Included | C/T | T/T | C/T | Corrected | 0/0 | 159,37 | 196 | 20 | 0.1888 | 0/1 | 148,36 |
| HRB-078 | B | D08 | HRF-236 | Included | C/T | T/T | C/T | Corrected | 0/0 | 279,50 | 329 | 24 | 0.152 | 0/1 | 258,44 |
| HRB-078 | B | G10 | HRF-249 | Included | C/T | T/T | C/T | Corrected | 0/0 | 149,36 | 185 | 20 | 0.1946 | 0/1 | 135,34 |
| HRB-005 | B | A12 | HRF-224 | Low input | D/I | D/D | D/I | Corrected | 0/0 | 24,5 | 29 | 20 | 0.1724 | 0/1 | 23,5 |
| HRB-016 | B | G11 | HRF-224 | Low input | C/T | C/C | C/T | Corrected | 0/0 | 28,6 | 34 | 20 | 0.1765 | 0/1 | 25,6 |
| HRB-033 | B | G11 | HRF-224 | Low input | A/G | G/G | A/G | Corrected | 1/1 | 19,105 | 124 | 23 | 0.8468 | 0/1 | 19,102 |
| HRB-047 | B | A12 | HRF-224 | Low input | D/I | I/I | D/I | Corrected | 0/0 | 18,4 | 22 | 20 | 0.1818 | 0/1 | 16,4 |
| HRB-064 | B | C11 | HRF-224 | Low input | A/G | A/A | A/G | Corrected | 0/0 | 39,9 | 48 | 20 | 0.1875 | 0/1 | 38,9 |
| HRB-078 | B | E11 | HRF-224 | Low input | C/T | T/T | C/T | Corrected | 0/0 | 41,10 | 51 | 20 | 0.1961 | 0/1 | 41,9 |
| HRB-078 | B | G11 | HRF-224 | Low input | C/T | T/T | C/T | Corrected | 0/0 | 77,18 | 95 | 20 | 0.1895 | 0/1 | 72,17 |
| HRB-082 | B | G12 | HRF-224 | Low input | C/G | G/G | C/G | Corrected | 1/1 | 8,36 | 44 | 20 | 0.8182 | 0/1 | 8,31 |
| HRT-11 | T | C11 | HRF-224 | Low input | D/I | I/I | D/I | Corrected | 1/1 | 4,18 | 22 | 20 | 0.8182 | 0/1 | 4,16 |
| Total |   |   |   | Standard wells | Low-input wells |   |   |   |   |   |   |   |   |   |   |
| Corrected |   |   |   | 16 | 9 |   |   |   |   |   |   |   |   |   |   |
| Regressed |   |   |   | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| Neither |   |   |   | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| No reference |   |   |   | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| Well A09 (excluded) holds one further Corrected genotype, HRB-064. It is not counted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Lost\_Gained**

| Genotypes called by one version only, by marker (plan section 5) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lost = called by 3.2.4 only. Gained = called by 3.4.0 only. Markers with none are not listed. Counts are formulas on the Genotypes sheet. |   |   |   |   |   |   |   |
| Marker | Class | Lost, standard wells | Gained, standard wells | Lost, low input | Gained, low input | Gained and equal to reference (both sets) | Comment |
| HRT-10 | T | 73 | 0 | 16 | 0 | 0 | Marker inside AMP-105 forward primer; primer clipping (AS-1207) |
| HRB-019 | B | 57 | 0 | 16 | 0 | 0 | Marker inside AMP-098 forward primer; primer clipping (AS-1207) |
| HRB-064 | B | 0 | 7 | 1 | 3 | 10 | Lost in F11: depth sufficient, GQ below 20 in 3.4.0 (AS-1182). Amplifies one allele preferentially; heterozygotes recovered (AS-1182) |
| HRB-033 | B | 0 | 0 | 1 | 2 | 2 | Lost in C12: depth sufficient, GQ below 20 in 3.4.0 (AS-1182) |
| HRB-016 | B | 0 | 0 | 1 | 1 | 1 | Lost in H10: depth sufficient, GQ below 20 in 3.4.0 (AS-1182) |
| HRB-040 | B | 0 | 0 | 1 | 1 | 1 | Lost in E11: depth sufficient, GQ below 20 in 3.4.0 (AS-1182) |
| HRT-11 | T | 0 | 0 | 1 | 1 | 1 | Lost in A12: depth sufficient, GQ below 20 in 3.4.0 (AS-1182) |
| HRB-074 | B | 0 | 0 | 1 | 0 | 0 | Lost in B11: depth sufficient, GQ below 20 in 3.4.0 (AS-1182) |
| HRT-05 | T | 0 | 0 | 1 | 0 | 0 | Lost in A12: depth sufficient, GQ below 20 in 3.4.0 (AS-1182) |
| HRT-06 | T | 1 | 0 | 0 | 0 | 0 | Lost in B01: depth sufficient, GQ below 20 in 3.4.0 (AS-1182) |
| HRB-059 | B | 0 | 13 | 0 | 4 | 17 | Amplifies one allele preferentially; heterozygotes recovered (AS-1182) |
| HRB-078 | B | 0 | 11 | 0 | 1 | 12 | Amplifies one allele preferentially; heterozygotes recovered (AS-1182) |
| HRB-024 | B | 0 | 5 | 0 | 0 | 5 | Amplifies one allele preferentially; heterozygotes recovered (AS-1182) |
| HRB-036 | B | 0 | 2 | 0 | 1 | 3 |   |
| HRT-03 | T | 0 | 0 | 0 | 2 | 2 |   |
| HRB-003 | B | 0 | 1 | 0 | 0 | 1 |   |
| HRB-005 | B | 0 | 0 | 0 | 1 | 1 |   |
| HRB-006 | B | 0 | 0 | 0 | 1 | 1 |   |
| HRB-013 | B | 0 | 0 | 0 | 1 | 1 |   |
| HRB-017 | B | 0 | 0 | 0 | 1 | 1 |   |
| HRB-023 | B | 0 | 1 | 0 | 0 | 1 |   |
| HRB-034 | B | 0 | 1 | 0 | 0 | 1 |   |
| HRB-035 | B | 0 | 0 | 0 | 1 | 1 |   |
| HRB-042 | B | 0 | 0 | 0 | 1 | 1 |   |
| HRB-043 | B | 0 | 0 | 0 | 1 | 1 |   |
| HRB-048 | B | 0 | 0 | 0 | 1 | 1 |   |
| HRB-057 | B | 0 | 0 | 0 | 1 | 1 |   |
| HRB-058 | B | 0 | 1 | 0 | 0 | 1 |   |
| HRB-065 | B | 0 | 0 | 0 | 1 | 1 |   |
| HRB-075 | B | 0 | 1 | 0 | 0 | 1 |   |
| HRB-084 | B | 0 | 0 | 0 | 1 | 1 |   |
| HRT-02 | T | 0 | 0 | 0 | 1 | 1 |   |
| HRT-08 | T | 0 | 0 | 0 | 1 | 1 |   |
| Total |   | 131 | 43 | 39 | 29 | 72 |   |
| Well A09 (excluded): 5 lost and 10 gained, not counted here. They can be filtered on the Genotypes sheet. |   |   |   |   |   |   |   |

**Sheet: AC-9**

| Candidate records against the panel manifest, PM-TOM96 issue 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 96 records of the 3.4.0 VCF. Records that do not match are listed first with the same-allele check and the proposed manifest correction. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Records that do not match, with same-allele check and proposed manifest entry |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Marker | Class | Locus | CHROM | Issue 4 POS | Issue 4 REF | Issue 4 ALT | 3.4.0 POS | 3.4.0 REF | 3.4.0 ALT | Bases moved left | Same alleles? | Proposed POS | Proposed REF | Proposed ALT |   |
| HRB-005 | B |   | SL4.0ch01 | 57051748 | T | TAT | 57051738 | C | CAT | 10 | Yes | 57051738 | C | CAT |   |
| HRB-026 | B |   | SL4.0ch04 | 40473637 | TT | T | 40473631 | AT | A | 6 | Yes | 40473631 | AT | A |   |
| HRT-05 | T | Ty-1 | SL4.0ch06 | 30959466 | T | TCT | 30959458 | G | GCT | 8 | Yes | 30959458 | G | GCT |   |
| HRT-07 | T | I-3 | SL4.0ch07 | 60901995 | TATT | T | 60901986 | GATT | G | 9 | Yes | 60901986 | GATT | G |   |
| HRB-061 | B |   | SL4.0ch09 | 45143000 | GAG | G | 45142994 | CAG | C | 6 | Yes | 45142994 | CAG | C |   |
| The same-allele check is shown in full on sheet AC-9\_alleles. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The Flanking sequence column of the manifest must be regenerated from SL4.0 for these five markers, because the 40 bases on each side move with POS. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. All 96 records |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Marker | Class | Variant type | CHROM | Manifest POS | Manifest REF | Manifest ALT | 3.2.4 POS | 3.2.4 REF | 3.2.4 ALT | 3.4.0 CHROM | 3.4.0 POS | 3.4.0 REF | 3.4.0 ALT | 3.4.0 FORMAT | Record matches manifest |
| HRB-005 | B | Insertion | SL4.0ch01 | 57051748 | T | TAT | 57051748 | T | TAT | SL4.0ch01 | 57051738 | C | CAT | GT:AD:DP:GQ:AB | No |
| HRB-026 | B | Deletion | SL4.0ch04 | 40473637 | TT | T | 40473637 | TT | T | SL4.0ch04 | 40473631 | AT | A | GT:AD:DP:GQ:AB | No |
| HRT-05 | T | Insertion | SL4.0ch06 | 30959466 | T | TCT | 30959466 | T | TCT | SL4.0ch06 | 30959458 | G | GCT | GT:AD:DP:GQ:AB | No |
| HRT-07 | T | Deletion | SL4.0ch07 | 60901995 | TATT | T | 60901995 | TATT | T | SL4.0ch07 | 60901986 | GATT | G | GT:AD:DP:GQ:AB | No |
| HRB-061 | B | Deletion | SL4.0ch09 | 45143000 | GAG | G | 45143000 | GAG | G | SL4.0ch09 | 45142994 | CAG | C | GT:AD:DP:GQ:AB | No |
| HRT-01 | T | SNP | SL4.0ch01 | 3156126 | C | T | 3156126 | C | T | SL4.0ch01 | 3156126 | C | T | GT:AD:DP:GQ:AB | Yes |
| HRB-001 | B | SNP | SL4.0ch01 | 8296419 | C | T | 8296419 | C | T | SL4.0ch01 | 8296419 | C | T | GT:AD:DP:GQ:AB | Yes |
| HRB-002 | B | SNP | SL4.0ch01 | 20152571 | C | T | 20152571 | C | T | SL4.0ch01 | 20152571 | C | T | GT:AD:DP:GQ:AB | Yes |
| HRB-003 | B | SNP | SL4.0ch01 | 33107692 | T | C | 33107692 | T | C | SL4.0ch01 | 33107692 | T | C | GT:AD:DP:GQ:AB | Yes |
| HRB-004 | B | SNP | SL4.0ch01 | 43892158 | G | T | 43892158 | G | T | SL4.0ch01 | 43892158 | G | T | GT:AD:DP:GQ:AB | Yes |
| HRB-006 | B | SNP | SL4.0ch01 | 72978130 | T | A | 72978130 | T | A | SL4.0ch01 | 72978130 | T | A | GT:AD:DP:GQ:AB | Yes |
| HRB-007 | B | SNP | SL4.0ch01 | 83636914 | G | A | 83636914 | G | A | SL4.0ch01 | 83636914 | G | A | GT:AD:DP:GQ:AB | Yes |
| HRB-008 | B | SNP | SL4.0ch02 | 5252047 | A | G | 5252047 | A | G | SL4.0ch02 | 5252047 | A | G | GT:AD:DP:GQ:AB | Yes |
| HRB-009 | B | SNP | SL4.0ch02 | 12603669 | C | T | 12603669 | C | T | SL4.0ch02 | 12603669 | C | T | GT:AD:DP:GQ:AB | Yes |
| HRB-010 | B | SNP | SL4.0ch02 | 17108939 | T | G | 17108939 | T | G | SL4.0ch02 | 17108939 | T | G | GT:AD:DP:GQ:AB | Yes |
| HRB-011 | B | SNP | SL4.0ch02 | 26628157 | T | C | 26628157 | T | C | SL4.0ch02 | 26628157 | T | C | GT:AD:DP:GQ:AB | Yes |
| HRB-012 | B | SNP | SL4.0ch02 | 34541600 | A | G | 34541600 | A | G | SL4.0ch02 | 34541600 | A | G | GT:AD:DP:GQ:AB | Yes |
| HRB-013 | B | SNP | SL4.0ch02 | 41886380 | G | A | 41886380 | G | A | SL4.0ch02 | 41886380 | G | A | GT:AD:DP:GQ:AB | Yes |
| HRB-014 | B | SNP | SL4.0ch02 | 48081246 | T | C | 48081246 | T | C | SL4.0ch02 | 48081246 | T | C | GT:AD:DP:GQ:AB | Yes |
| HRB-015 | B | SNP | SL4.0ch03 | 5542105 | C | G | 5542105 | C | G | SL4.0ch03 | 5542105 | C | G | GT:AD:DP:GQ:AB | Yes |
| HRB-016 | B | SNP | SL4.0ch03 | 13024352 | C | T | 13024352 | C | T | SL4.0ch03 | 13024352 | C | T | GT:AD:DP:GQ:AB | Yes |
| HRB-017 | B | SNP | SL4.0ch03 | 22725142 | C | T | 22725142 | C | T | SL4.0ch03 | 22725142 | C | T | GT:AD:DP:GQ:AB | Yes |
| HRB-018 | B | SNP | SL4.0ch03 | 32316829 | A | G | 32316829 | A | G | SL4.0ch03 | 32316829 | A | G | GT:AD:DP:GQ:AB | Yes |
| HRB-019 | B | SNP | SL4.0ch03 | 41170293 | T | A | 41170293 | T | A | SL4.0ch03 | 41170293 | T | A | GT:AD:DP:GQ:AB | Yes |
| HRB-020 | B | SNP | SL4.0ch03 | 51120420 | T | C | 51120420 | T | C | SL4.0ch03 | 51120420 | T | C | GT:AD:DP:GQ:AB | Yes |
| HRB-021 | B | SNP | SL4.0ch03 | 61986085 | C | T | 61986085 | C | T | SL4.0ch03 | 61986085 | C | T | GT:AD:DP:GQ:AB | Yes |
| HRB-022 | B | SNP | SL4.0ch04 | 4476869 | G | A | 4476869 | G | A | SL4.0ch04 | 4476869 | G | A | GT:AD:DP:GQ:AB | Yes |
| HRB-023 | B | SNP | SL4.0ch04 | 14774676 | A | G | 14774676 | A | G | SL4.0ch04 | 14774676 | A | G | GT:AD:DP:GQ:AB | Yes |
| HRB-024 | B | SNP | SL4.0ch04 | 24731484 | C | T | 24731484 | C | T | SL4.0ch04 | 24731484 | C | T | GT:AD:DP:GQ:AB | Yes |
| HRB-025 | B | SNP | SL4.0ch04 | 31103698 | T | G | 31103698 | T | G | SL4.0ch04 | 31103698 | T | G | GT:AD:DP:GQ:AB | Yes |
| HRB-027 | B | SNP | SL4.0ch04 | 50879668 | C | T | 50879668 | C | T | SL4.0ch04 | 50879668 | C | T | GT:AD:DP:GQ:AB | Yes |
| HRB-028 | B | SNP | SL4.0ch04 | 58607248 | G | A | 58607248 | G | A | SL4.0ch04 | 58607248 | G | A | GT:AD:DP:GQ:AB | Yes |
| HRT-02 | T | Deletion | SL4.0ch05 | 5212508 | CACGG | C | 5212508 | CACGG | C | SL4.0ch05 | 5212508 | CACGG | C | GT:AD:DP:GQ:AB | Yes |
| HRB-029 | B | SNP | SL4.0ch05 | 5420244 | T | A | 5420244 | T | A | SL4.0ch05 | 5420244 | T | A | GT:AD:DP:GQ:AB | Yes |
| HRT-03 | T | SNP | SL4.0ch05 | 6429728 | A | G | 6429728 | A | G | SL4.0ch05 | 6429728 | A | G | GT:AD:DP:GQ:AB | Yes |
| HRB-030 | B | SNP | SL4.0ch05 | 14668359 | T | C | 14668359 | T | C | SL4.0ch05 | 14668359 | T | C | GT:AD:DP:GQ:AB | Yes |
| HRB-031 | B | SNP | SL4.0ch05 | 24025211 | T | G | 24025211 | T | G | SL4.0ch05 | 24025211 | T | G | GT:AD:DP:GQ:AB | Yes |
| HRB-032 | B | SNP | SL4.0ch05 | 34421217 | A | G | 34421217 | A | G | SL4.0ch05 | 34421217 | A | G | GT:AD:DP:GQ:AB | Yes |
| HRB-033 | B | SNP | SL4.0ch05 | 41655123 | A | G | 41655123 | A | G | SL4.0ch05 | 41655123 | A | G | GT:AD:DP:GQ:AB | Yes |
| HRB-034 | B | SNP | SL4.0ch05 | 52974411 | G | A | 52974411 | G | A | SL4.0ch05 | 52974411 | G | A | GT:AD:DP:GQ:AB | Yes |
| HRB-035 | B | SNP | SL4.0ch05 | 62508668 | G | A | 62508668 | G | A | SL4.0ch05 | 62508668 | G | A | GT:AD:DP:GQ:AB | Yes |
| HRT-04 | T | SNP | SL4.0ch06 | 2330645 | A | G | 2330645 | A | G | SL4.0ch06 | 2330645 | A | G | GT:AD:DP:GQ:AB | Yes |
| HRB-036 | B | SNP | SL4.0ch06 | 4896620 | C | T | 4896620 | C | T | SL4.0ch06 | 4896620 | C | T | GT:AD:DP:GQ:AB | Yes |
| HRB-037 | B | SNP | SL4.0ch06 | 9339849 | G | A | 9339849 | G | A | SL4.0ch06 | 9339849 | G | A | GT:AD:DP:GQ:AB | Yes |
| HRB-038 | B | SNP | SL4.0ch06 | 15135528 | C | A | 15135528 | C | A | SL4.0ch06 | 15135528 | C | A | GT:AD:DP:GQ:AB | Yes |
| HRB-039 | B | SNP | SL4.0ch06 | 25071588 | G | A | 25071588 | G | A | SL4.0ch06 | 25071588 | G | A | GT:AD:DP:GQ:AB | Yes |
| HRB-040 | B | SNP | SL4.0ch06 | 32127376 | C | T | 32127376 | C | T | SL4.0ch06 | 32127376 | C | T | GT:AD:DP:GQ:AB | Yes |

… (49 more rows and more columns in the original file)

**Sheet: AC-9\_alleles**

| Same-allele check for the five mismatched records |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The manifest entry and the 3.4.0 entry are each applied to the manifest flanking sequence (40 bases each side). REF bases of the manifest entry are in lower case. |   |   |   |   |   |   |
| Marker | Reference sequence (manifest) | 3.4.0 REF | Manifest bases at 3.4.0 POS | Alternate sequence from the manifest entry | Alternate sequence from the 3.4.0 entry | Same alleles? |
| HRB-005 | TGCACGTCGAGGTGTTGCTTTTTATCAGTACATATATATAtGTGAGGGGGCCCGGGAACGGGGTGATGTGTCGAACACGTG | C | C | TGCACGTCGAGGTGTTGCTTTTTATCAGTACATATATATATATGTGAGGGGGCCCGGGAACGGGGTGATGTGTCGAACACGTG | TGCACGTCGAGGTGTTGCTTTTTATCAGTACATATATATATATGTGAGGGGGCCCGGGAACGGGGTGATGTGTCGAACACGTG | Yes |
| HRB-026 | GGGGGAGATAGTATCACCCCTCACATGGCGCCGCATTTTTttATATTGATTCAATGTTGACGGACGCTATAGAGGTAGCCTC | AT | AT | GGGGGAGATAGTATCACCCCTCACATGGCGCCGCATTTTTTATATTGATTCAATGTTGACGGACGCTATAGAGGTAGCCTC | GGGGGAGATAGTATCACCCCTCACATGGCGCCGCATTTTTTATATTGATTCAATGTTGACGGACGCTATAGAGGTAGCCTC | Yes |
| HRT-05 | TACTCCGCTGCCTGATAGCGGCGGCGATTTGGGCTCTCTCtACTGTCCTTGAGTTTTAGAGAGCCGCGGTCCCAGGGTGGA | G | G | TACTCCGCTGCCTGATAGCGGCGGCGATTTGGGCTCTCTCTCTACTGTCCTTGAGTTTTAGAGAGCCGCGGTCCCAGGGTGGA | TACTCCGCTGCCTGATAGCGGCGGCGATTTGGGCTCTCTCTCTACTGTCCTTGAGTTTTAGAGAGCCGCGGTCCCAGGGTGGA | Yes |
| HRT-07 | GCGAAACACGGCCACCGAGCCATCCGACGATGATTATTATtattGAGGTGGGAAGAGCGTTTCCCCTTGCCGAGATCTGACTAC | GATT | GATT | GCGAAACACGGCCACCGAGCCATCCGACGATGATTATTATTGAGGTGGGAAGAGCGTTTCCCCTTGCCGAGATCTGACTAC | GCGAAACACGGCCACCGAGCCATCCGACGATGATTATTATTGAGGTGGGAAGAGCGTTTCCCCTTGCCGAGATCTGACTAC | Yes |
| HRB-061 | GCCCTTGCTTCCCACAATCAAGGTCACATCATTGCAGAGAgagTTGTAGGCTCCATAACGTGTCAGTATCGGGAACTAAGTAT | CAG | CAG | GCCCTTGCTTCCCACAATCAAGGTCACATCATTGCAGAGAGTTGTAGGCTCCATAACGTGTCAGTATCGGGAACTAAGTAT | GCCCTTGCTTCCCACAATCAAGGTCACATCATTGCAGAGAGTTGTAGGCTCCATAACGTGTCAGTATCGGGAACTAAGTAT | Yes |
| Same alleles = the two alternate sequences are identical, and the 3.4.0 REF bases agree with the manifest sequence at that position. |   |   |   |   |   |   |

**Sheet: Replicates**

| Replicate pairs (AC-5) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All pairs of included standard wells of the same entry. Markers NE for the entry are left out. |   |   |   |   |   |   |   |   |   |
| Entry | Well type | Well 1 | Well 2 | 3.2.4 called in both | 3.2.4 identical | 3.2.4 markers differing | 3.4.0 called in both | 3.4.0 identical | 3.4.0 markers differing |
| HRF-207 | F1 hybrid | F05 | F06 | 95 | 95 |   | 94 | 94 |   |
| HRF-207 | F1 hybrid | F05 | G07 | 93 | 91 | HRB-013 (A/G, G/G); HRB-024 (C/C, C/T) | 93 | 92 | HRB-013 (A/G, G/G) |
| HRF-207 | F1 hybrid | F05 | G08 | 94 | 93 | HRB-010 (G/T, G/G) | 94 | 93 | HRB-010 (G/T, G/G) |
| HRF-207 | F1 hybrid | F05 | G09 | 95 | 95 |   | 93 | 93 |   |
| HRF-207 | F1 hybrid | F06 | G07 | 92 | 91 | HRB-013 (A/G, G/G) | 93 | 92 | HRB-013 (A/G, G/G) |
| HRF-207 | F1 hybrid | F06 | G08 | 94 | 93 | HRB-010 (G/T, G/G) | 94 | 93 | HRB-010 (G/T, G/G) |
| HRF-207 | F1 hybrid | F06 | G09 | 94 | 94 |   | 93 | 93 |   |
| HRF-207 | F1 hybrid | G07 | G08 | 92 | 90 | HRB-010 (G/T, G/G); HRB-013 (G/G, A/G) | 93 | 91 | HRB-010 (G/T, G/G); HRB-013 (G/G, A/G) |
| HRF-207 | F1 hybrid | G07 | G09 | 92 | 90 | HRB-013 (G/G, A/G); HRB-024 (C/T, C/C) | 92 | 91 | HRB-013 (G/G, A/G) |
| HRF-207 | F1 hybrid | G08 | G09 | 93 | 92 | HRB-010 (G/G, G/T) | 93 | 92 | HRB-010 (G/G, G/T) |
| HRF-211 | F1 hybrid | G05 | G06 | 93 | 92 | HRB-024 (C/T, C/C) | 91 | 91 |   |
| HRF-211 | F1 hybrid | G05 | H07 | 93 | 92 | HRB-024 (C/T, C/C) | 91 | 91 |   |
| HRF-211 | F1 hybrid | G05 | H08 | 93 | 92 | HRB-024 (C/T, C/C) | 91 | 91 |   |
| HRF-211 | F1 hybrid | G05 | A10 | 91 | 90 | HRB-024 (C/T, C/C) | 89 | 89 |   |
| HRF-211 | F1 hybrid | G06 | H07 | 94 | 94 |   | 92 | 92 |   |
| HRF-211 | F1 hybrid | G06 | H08 | 94 | 94 |   | 92 | 92 |   |
| HRF-211 | F1 hybrid | G06 | A10 | 92 | 92 |   | 90 | 90 |   |
| HRF-211 | F1 hybrid | H07 | H08 | 94 | 94 |   | 92 | 92 |   |
| HRF-211 | F1 hybrid | H07 | A10 | 92 | 92 |   | 90 | 90 |   |
| HRF-211 | F1 hybrid | H08 | A10 | 92 | 92 |   | 90 | 90 |   |
| HRF-218 | F1 hybrid | H05 | A07 | 93 | 92 | HRT-12 (A/G, A/A) | 94 | 93 | HRT-12 (A/G, A/A) |
| HRF-218 | F1 hybrid | H05 | A08 | 95 | 94 | HRB-059 (A/G, G/G) | 94 | 93 | HRB-059 (A/G, G/G) |
| HRF-218 | F1 hybrid | H05 | B10 | 94 | 93 | HRB-078 (C/T, T/T) | 94 | 94 |   |
| HRF-218 | F1 hybrid | A07 | A08 | 94 | 93 | HRT-12 (A/A, A/G) | 94 | 92 | HRB-059 (A/G, G/G); HRT-12 (A/A, A/G) |
| HRF-218 | F1 hybrid | A07 | B10 | 93 | 91 | HRT-12 (A/A, A/G); HRB-078 (C/T, T/T) | 94 | 93 | HRT-12 (A/A, A/G) |
| HRF-218 | F1 hybrid | A08 | B10 | 95 | 93 | HRB-059 (G/G, A/G); HRB-078 (C/T, T/T) | 94 | 93 | HRB-059 (G/G, A/G) |
| HRF-224 | F1 hybrid | A06 | B07 | 94 | 92 | HRB-012 (A/G, A/A); HRB-078 (C/T, T/T) | 94 | 93 | HRB-012 (A/G, A/A) |
| HRF-224 | F1 hybrid | A06 | B08 | 94 | 93 | HRB-064 (A/G, A/A) | 94 | 94 |   |
| HRF-224 | F1 hybrid | A06 | B09 | 94 | 94 |   | 94 | 94 |   |
| HRF-224 | F1 hybrid | A06 | C10 | 94 | 94 |   | 94 | 94 |   |
| HRF-224 | F1 hybrid | B07 | B08 | 94 | 93 | HRB-012 (A/A, A/G) | 95 | 94 | HRB-012 (A/A, A/G) |
| HRF-224 | F1 hybrid | B07 | B09 | 94 | 93 | HRB-012 (A/A, A/G) | 95 | 94 | HRB-012 (A/A, A/G) |
| HRF-224 | F1 hybrid | B07 | C10 | 94 | 93 | HRB-012 (A/A, A/G) | 94 | 93 | HRB-012 (A/A, A/G) |
| HRF-224 | F1 hybrid | B08 | B09 | 95 | 94 | HRB-064 (A/A, A/G) | 95 | 95 |   |
| HRF-224 | F1 hybrid | B08 | C10 | 95 | 94 | HRB-064 (A/A, A/G) | 94 | 94 |   |
| HRF-224 | F1 hybrid | B09 | C10 | 95 | 95 |   | 94 | 94 |   |
| HRF-230 | F1 hybrid | B06 | C07 | 93 | 92 | HRB-078 (T/T, C/T) | 93 | 93 |   |
| HRF-230 | F1 hybrid | B06 | C08 | 94 | 93 | HRB-078 (T/T, C/T) | 93 | 93 |   |
| HRF-230 | F1 hybrid | B06 | C09 | 94 | 93 | HRB-078 (T/T, C/T) | 93 | 93 |   |
| HRF-230 | F1 hybrid | B06 | D10 | 94 | 92 | HRB-064 (A/G, A/A); HRB-078 (T/T, C/T) | 93 | 93 |   |
| HRF-230 | F1 hybrid | C07 | C08 | 94 | 94 |   | 93 | 93 |   |
| HRF-230 | F1 hybrid | C07 | C09 | 94 | 94 |   | 93 | 93 |   |
| HRF-230 | F1 hybrid | C07 | D10 | 94 | 93 | HRB-064 (A/G, A/A) | 93 | 93 |   |
| HRF-230 | F1 hybrid | C08 | C09 | 95 | 95 |   | 93 | 93 |   |
| HRF-230 | F1 hybrid | C08 | D10 | 95 | 94 | HRB-064 (A/G, A/A) | 93 | 93 |   |
| HRF-230 | F1 hybrid | C09 | D10 | 95 | 94 | HRB-064 (A/G, A/A) | 93 | 93 |   |
| HRF-236 | F1 hybrid | C06 | D07 | 93 | 93 |   | 93 | 93 |   |
| HRF-236 | F1 hybrid | C06 | D08 | 94 | 94 |   | 93 | 93 |   |
| HRF-236 | F1 hybrid | C06 | D09 | 92 | 92 |   | 93 | 93 |   |
| HRF-236 | F1 hybrid | C06 | E10 | 93 | 92 | HRB-078 (T/T, C/T) | 93 | 93 |   |
| HRF-236 | F1 hybrid | D07 | D08 | 94 | 94 |   | 93 | 93 |   |
| HRF-236 | F1 hybrid | D07 | D09 | 92 | 92 |   | 93 | 93 |   |
| HRF-236 | F1 hybrid | D07 | E10 | 93 | 93 |   | 93 | 93 |   |
| HRF-236 | F1 hybrid | D08 | D09 | 92 | 92 |   | 93 | 93 |   |
| HRF-236 | F1 hybrid | D08 | E10 | 94 | 93 | HRB-078 (T/T, C/T) | 93 | 93 |   |
| HRF-236 | F1 hybrid | D09 | E10 | 92 | 92 |   | 93 | 93 |   |
| HRF-241 | F1 hybrid | D06 | E07 | 93 | 92 | HRB-074 (A/G, G/G) | 94 | 93 | HRB-074 (A/G, G/G) |

… (56 more rows in the original file)

**Sheet: NTC**

| Markers called in no-template wells (AC-6) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every marker with a called genotype in an NTC well, in either version. |   |   |   |   |   |   |   |   |   |   |
| NTC well | 3.2.4 markers called | 3.4.0 markers called |   |   |   |   |   |   |   |   |
| H03 | 0 | 3 |   |   |   |   |   |   |   |   |
| H06 | 2 | 2 |   |   |   |   |   |   |   |   |
| H09 | 1 | 1 |   |   |   |   |   |   |   |   |
| H12 | 4 | 3 |   |   |   |   |   |   |   |   |
| Well | Marker | Class | 3.2.4 GT | 3.2.4 AD | 3.2.4 DP | 3.2.4 GQ | 3.4.0 GT | 3.4.0 AD | 3.4.0 DP | 3.4.0 GQ |
| H03 | HRB-014 | B | ./. | 0,9 | 9 |   | 1/1 | 0,8 | 8 | 22 |
| H03 | HRB-036 | B | ./. | 4,5 | 9 |   | 0/1 | 4,5 | 9 | 50 |
| H03 | HRB-066 | B | ./. | 0,8 | 8 |   | 1/1 | 0,8 | 8 | 21 |
| H06 | HRB-043 | B | 0/0 | 18,0 | 18 | 30 | 0/0 | 16,0 | 16 | 43 |
| H06 | HRB-069 | B | 0/0 | 16,0 | 16 | 27 | 0/0 | 16,0 | 16 | 41 |
| H09 | HRT-03 | T | ./. | 8,0 | 8 |   | 0/0 | 8,0 | 8 | 20 |
| H09 | HRT-10 | T | 0/0 | 12,0 | 12 | 20 | ./. | 0,0 | 0 |   |
| H12 | HRB-005 | B | 0/1 | 9,9 | 18 | 30 | 0/1 | 9,7 | 16 | 75 |
| H12 | HRB-039 | B | 0/1 | 9,3 | 12 | 20 | 0/1 | 9,3 | 12 | 25 |
| H12 | HRB-043 | B | 0/1 | 5,5 | 10 | 20 | 0/1 | 5,5 | 10 | 60 |
| H12 | HRB-064 | B | 0/0 | 17,0 | 17 | 28 | ./. | 16,0 | 16 |   |

**Sheet: Primer\_check**

| Position of each marker against all primers on its chromosome |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 106 amplicons, 212 primers (manifest issue 4, Amplicons sheet). Distance 0 = marker lies inside the primer. Depth is summed over the 91 included standard and low-input wells. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Marker | Class | CHROM | Marker POS | Primary amplicon | Nearest primer: amplicon | Amplicon role | Primer | Primer start | Primer end | Distance (bases) | 3.2.4 depth | 3.4.0 depth | 3.4.0 / 3.2.4 | 3.2.4 median depth, standard wells | 3.4.0 median depth, standard wells |
| HRB-019 | B | SL4.0ch03 | 41170293 | AMP-020 | AMP-098 | Overlap tile | forward | 41170279 | 41170303 | 0 | 19756 | 446 | 0.0226 | 223 | 5 |
| HRT-10 | T | SL4.0ch09 | 67343499 | AMP-073 | AMP-105 | Overlap tile | forward | 67343489 | 67343512 | 0 | 11725 | 257 | 0.0219 | 148 | 3 |
| HRB-006 | B | SL4.0ch01 | 72978130 | AMP-007 | AMP-007 | Primary | forward | 72978082 | 72978102 | 28 | 22281 | 20957 | 0.9406 | 272 | 258 |
| HRB-081 | B | SL4.0ch12 | 34891229 | AMP-093 | AMP-093 | Primary | forward | 34891177 | 34891201 | 28 | 15453 | 14482 | 0.9372 | 181 | 169 |
| HRT-04 | T | SL4.0ch06 | 2330645 | AMP-039 | AMP-039 | Primary | forward | 2330595 | 2330617 | 28 | 20374 | 19114 | 0.9382 | 246 | 230 |
| HRB-004 | B | SL4.0ch01 | 43892158 | AMP-005 | AMP-005 | Primary | forward | 43892106 | 43892129 | 29 | 14564 | 13693 | 0.9402 | 163 | 152 |
| HRB-026 | B | SL4.0ch04 | 40473637 | AMP-027 | AMP-027 | Primary | forward | 40473585 | 40473606 | 31 | 19367 | 18215 | 0.9405 | 220 | 203 |
| HRB-065 | B | SL4.0ch10 | 14139510 | AMP-076 | AMP-076 | Primary | forward | 14139454 | 14139478 | 32 | 16485 | 15494 | 0.9399 | 201 | 188 |
| HRB-046 | B | SL4.0ch07 | 33574216 | AMP-052 | AMP-052 | Primary | forward | 33574162 | 33574183 | 33 | 15756 | 14821 | 0.9407 | 183 | 169 |
| HRT-08 | T | SL4.0ch09 | 60793 | AMP-064 | AMP-103 | Overlap tile | forward | 60827 | 60848 | 34 | 14229 | 13369 | 0.9396 | 176 | 165 |
| HRT-09 | T | SL4.0ch09 | 13655818 | AMP-067 | AMP-067 | Primary | forward | 13655765 | 13655784 | 34 | 7835 | 7357 | 0.939 | 96 | 90 |
| HRB-036 | B | SL4.0ch06 | 4896620 | AMP-040 | AMP-040 | Primary | forward | 4896561 | 4896585 | 35 | 30208 | 28398 | 0.9401 | 359 | 337 |
| HRB-072 | B | SL4.0ch11 | 10948389 | AMP-083 | AMP-083 | Primary | forward | 10948330 | 10948354 | 35 | 16154 | 15225 | 0.9425 | 175 | 167 |
| HRT-05 | T | SL4.0ch06 | 30959466 | AMP-044 | AMP-100 | Overlap tile | forward | 30959502 | 30959526 | 36 | 15608 | 14648 | 0.9385 | 179 | 166 |
| HRB-023 | B | SL4.0ch04 | 14774676 | AMP-024 | AMP-024 | Primary | forward | 14774619 | 14774639 | 37 | 17892 | 16791 | 0.9385 | 215 | 202 |
| HRT-11 | T | SL4.0ch10 | 2294827 | AMP-074 | AMP-074 | Primary | reverse | 2294864 | 2294888 | 37 | 11418 | 10759 | 0.9423 | 132 | 121 |
| HRB-001 | B | SL4.0ch01 | 8296419 | AMP-002 | AMP-002 | Primary | reverse | 8296457 | 8296479 | 38 | 12286 | 11552 | 0.9403 | 144 | 136 |
| HRB-028 | B | SL4.0ch04 | 58607248 | AMP-029 | AMP-029 | Primary | reverse | 58607286 | 58607309 | 38 | 10137 | 9475 | 0.9347 | 120 | 109 |
| HRB-040 | B | SL4.0ch06 | 32127376 | AMP-045 | AMP-045 | Primary | forward | 32127319 | 32127338 | 38 | 17063 | 16056 | 0.941 | 205 | 192 |
| HRB-080 | B | SL4.0ch12 | 24732640 | AMP-092 | AMP-092 | Primary | reverse | 24732678 | 24732702 | 38 | 14064 | 13184 | 0.9374 | 166 | 154 |
| HRB-024 | B | SL4.0ch04 | 24731484 | AMP-025 | AMP-025 | Primary | reverse | 24731524 | 24731548 | 40 | 14924 | 14065 | 0.9424 | 176 | 169 |
| HRB-074 | B | SL4.0ch11 | 25870873 | AMP-085 | AMP-085 | Primary | reverse | 25870913 | 25870937 | 40 | 7548 | 7101 | 0.9408 | 96 | 90 |
| HRB-010 | B | SL4.0ch02 | 17108939 | AMP-011 | AMP-011 | Primary | reverse | 17108981 | 17109005 | 42 | 17611 | 16572 | 0.941 | 201 | 190 |
| HRB-016 | B | SL4.0ch03 | 13024352 | AMP-017 | AMP-017 | Primary | reverse | 13024394 | 13024413 | 42 | 19750 | 18594 | 0.9415 | 228 | 216 |
| HRB-020 | B | SL4.0ch03 | 51120420 | AMP-021 | AMP-021 | Primary | reverse | 51120462 | 51120485 | 42 | 20281 | 19063 | 0.9399 | 234 | 221 |
| HRB-042 | B | SL4.0ch06 | 44480038 | AMP-048 | AMP-048 | Primary | reverse | 44480080 | 44480104 | 42 | 21028 | 19777 | 0.9405 | 260 | 244 |
| HRB-052 | B | SL4.0ch08 | 23502021 | AMP-059 | AMP-059 | Primary | forward | 23501955 | 23501979 | 42 | 12518 | 11725 | 0.9367 | 150 | 140 |
| HRB-073 | B | SL4.0ch11 | 19947815 | AMP-084 | AMP-084 | Primary | reverse | 19947857 | 19947875 | 42 | 11676 | 11015 | 0.9434 | 145 | 132 |
| HRT-01 | T | SL4.0ch01 | 3156126 | AMP-001 | AMP-097 | Overlap tile | forward | 3156168 | 3156192 | 42 | 10296 | 9679 | 0.9401 | 114 | 107 |
| HRT-07 | T | SL4.0ch07 | 60901995 | AMP-055 | AMP-055 | Primary | reverse | 60902040 | 60902058 | 42 | 18946 | 17842 | 0.9417 | 220 | 211 |
| HRT-12 | T | SL4.0ch11 | 51902305 | AMP-089 | AMP-089 | Primary | forward | 51902239 | 51902263 | 42 | 21468 | 20209 | 0.9414 | 261 | 246 |
| HRB-012 | B | SL4.0ch02 | 34541600 | AMP-013 | AMP-013 | Primary | reverse | 34541643 | 34541667 | 43 | 19685 | 18480 | 0.9388 | 239 | 225 |
| HRB-056 | B | SL4.0ch08 | 58229638 | AMP-063 | AMP-063 | Primary | reverse | 58229681 | 58229702 | 43 | 17641 | 16553 | 0.9383 | 214 | 202 |
| HRB-083 | B | SL4.0ch12 | 52578002 | AMP-095 | AMP-095 | Primary | forward | 52577938 | 52577959 | 43 | 17741 | 16734 | 0.9432 | 228 | 217 |
| HRB-084 | B | SL4.0ch12 | 62770419 | AMP-096 | AMP-096 | Primary | forward | 62770356 | 62770376 | 43 | 13380 | 12598 | 0.9416 | 143 | 132 |
| HRT-02 | T | SL4.0ch05 | 5212508 | AMP-030 | AMP-030 | Primary | forward | 5212442 | 5212465 | 43 | 17854 | 16799 | 0.9409 | 224 | 211 |
| HRB-079 | B | SL4.0ch12 | 12627136 | AMP-091 | AMP-091 | Primary | reverse | 12627180 | 12627202 | 44 | 20685 | 19470 | 0.9413 | 243 | 228 |
| HRB-003 | B | SL4.0ch01 | 33107692 | AMP-004 | AMP-004 | Primary | forward | 33107626 | 33107647 | 45 | 13636 | 12838 | 0.9415 | 160 | 151 |
| HRB-037 | B | SL4.0ch06 | 9339849 | AMP-041 | AMP-041 | Primary | reverse | 9339894 | 9339916 | 45 | 29745 | 27966 | 0.9402 | 342 | 320 |
| HRB-057 | B | SL4.0ch09 | 6323344 | AMP-065 | AMP-065 | Primary | forward | 6323279 | 6323299 | 45 | 9482 | 8946 | 0.9435 | 113 | 107 |
| HRB-013 | B | SL4.0ch02 | 41886380 | AMP-014 | AMP-014 | Primary | forward | 41886315 | 41886333 | 47 | 13603 | 12815 | 0.9421 | 148 | 136 |
| HRB-062 | B | SL4.0ch09 | 51913000 | AMP-071 | AMP-071 | Primary | reverse | 51913047 | 51913071 | 47 | 18973 | 17836 | 0.9401 | 219 | 204 |
| HRT-06 | T | SL4.0ch06 | 42421893 | AMP-047 | AMP-047 | Primary | forward | 42421823 | 42421846 | 47 | 18379 | 17331 | 0.943 | 220 | 206 |
| HRB-044 | B | SL4.0ch07 | 16032718 | AMP-050 | AMP-050 | Primary | reverse | 16032766 | 16032784 | 48 | 15692 | 14724 | 0.9383 | 186 | 174 |
| HRB-055 | B | SL4.0ch08 | 51126470 | AMP-062 | AMP-062 | Primary | forward | 51126399 | 51126422 | 48 | 21549 | 20257 | 0.94 | 228 | 213 |
| HRB-082 | B | SL4.0ch12 | 43272019 | AMP-094 | AMP-094 | Primary | reverse | 43272067 | 43272091 | 48 | 11935 | 11189 | 0.9375 | 143 | 131 |
| HRB-063 | B | SL4.0ch09 | 62631065 | AMP-072 | AMP-072 | Primary | reverse | 62631114 | 62631138 | 49 | 17040 | 16041 | 0.9414 | 200 | 187 |
| HRB-064 | B | SL4.0ch10 | 6410452 | AMP-075 | AMP-075 | Primary | reverse | 6410501 | 6410525 | 49 | 16761 | 15766 | 0.9406 | 199 | 186 |
| HRB-002 | B | SL4.0ch01 | 20152571 | AMP-003 | AMP-003 | Primary | forward | 20152499 | 20152521 | 50 | 12811 | 12048 | 0.9404 | 149 | 143 |
| HRT-03 | T | SL4.0ch05 | 6429728 | AMP-032 | AMP-032 | Primary | forward | 6429659 | 6429678 | 50 | 20420 | 19169 | 0.9387 | 251 | 234 |
| HRB-059 | B | SL4.0ch09 | 24064600 | AMP-068 | AMP-068 | Primary | reverse | 24064651 | 24064670 | 51 | 14861 | 13946 | 0.9384 | 170 | 159 |
| HRB-070 | B | SL4.0ch10 | 59840682 | AMP-081 | AMP-081 | Primary | reverse | 59840733 | 59840753 | 51 | 12717 | 11946 | 0.9394 | 158 | 150 |
| HRB-078 | B | SL4.0ch12 | 6421529 | AMP-090 | AMP-090 | Primary | forward | 6421455 | 6421478 | 51 | 22855 | 21500 | 0.9407 | 263 | 249 |
| HRB-017 | B | SL4.0ch03 | 22725142 | AMP-018 | AMP-018 | Primary | forward | 22725072 | 22725090 | 52 | 20770 | 19509 | 0.9393 | 248 | 232 |
| HRB-041 | B | SL4.0ch06 | 36459603 | AMP-046 | AMP-046 | Primary | reverse | 36459655 | 36459679 | 52 | 11826 | 11125 | 0.9407 | 153 | 144 |
| HRB-066 | B | SL4.0ch10 | 21680602 | AMP-077 | AMP-077 | Primary | forward | 21680530 | 21680549 | 53 | 19613 | 18435 | 0.9399 | 224 | 208 |
| HRB-007 | B | SL4.0ch01 | 83636914 | AMP-008 | AMP-008 | Primary | reverse | 83636968 | 83636988 | 54 | 23656 | 22195 | 0.9382 | 275 | 257 |

… (39 more rows in the original file)

**Sheet: Discordant**

| Called genotypes that differ from the reference, either version |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Included standard wells and low-input wells. |   |   |   |   |   |   |   |   |   |   |   |   |
| Marker | Class | Well | Entry | Set | Reference | 3.2.4 genotype | 3.4.0 genotype | Wrong in | 3.2.4 AD | 3.2.4 GQ | 3.4.0 AD | 3.4.0 GQ |
| HRB-010 | B | G08 | HRF-207 | Included | G/T | G/G | G/G | Both | 13,208 | 71 | 12,196 | 81 |
| HRB-012 | B | B07 | HRF-224 | Included | A/G | A/A | A/A | Both | 184,7 | 82 | 169,7 | 99 |
| HRB-013 | B | G07 | HRF-207 | Included | A/G | G/G | G/G | Both | 156,2 | 94 | 148,2 | 99 |
| HRB-059 | B | A08 | HRF-218 | Included | A/G | G/G | G/G | Both | 190,4 | 90 | 179,4 | 99 |
| HRB-074 | B | E07 | HRF-241 | Included | A/G | G/G | G/G | Both | 43,1 | 65 | 42,0 | 84 |
| HRB-079 | B | F07 | HRF-249 | Included | A/G | G/G | G/G | Both | 9,223 | 81 | 9,211 | 99 |
| HRT-12 | T | A07 | HRF-218 | Included | A/G | A/A | A/A | Both | 166,3 | 91 | 159,3 | 99 |
| HRB-034 | B | A11 | HRF-224 | Low input | A/G | G/G | G/G | Both | 14,0 | 23 | 13,0 | 33 |
| HRB-068 | B | G12 | HRF-224 | Low input | C/T | C/C | C/C | Both | 3,22 | 20 | 2,22 | 21 |
| HRT-02 | T | G11 | HRF-224 | Low input | D/I | I/I | I/I | Both | 99,4 | 81 | 93,4 | 76 |
| HRB-024 | B | A10 | HRF-211 | Included | C/T | C/C | C/T | 3.2.4 only | 117,24 | 20 | 110,23 | 79 |
| HRB-024 | B | E09 | HRF-241 | Included | C/T | C/C | C/T | 3.2.4 only | 125,30 | 20 | 118,27 | 91 |
| HRB-024 | B | F05 | HRF-207 | Included | C/T | C/C | C/T | 3.2.4 only | 168,18 | 52 | 158,17 | 29 |
| HRB-024 | B | G06 | HRF-211 | Included | C/T | C/C | C/T | 3.2.4 only | 37,6 | 22 | 36,6 | 33 |
| HRB-024 | B | G09 | HRF-207 | Included | C/T | C/C | C/T | 3.2.4 only | 199,31 | 33 | 187,26 | 53 |
| HRB-024 | B | H07 | HRF-211 | Included | C/T | C/C | C/T | 3.2.4 only | 103,17 | 29 | 96,17 | 60 |
| HRB-024 | B | H08 | HRF-211 | Included | C/T | C/C | C/T | 3.2.4 only | 93,23 | 20 | 89,22 | 89 |
| HRB-064 | B | B08 | HRF-224 | Included | A/G | A/A | A/G | 3.2.4 only | 107,25 | 20 | 99,25 | 94 |
| HRB-064 | B | D10 | HRF-230 | Included | A/G | A/A | A/G | 3.2.4 only | 186,37 | 20 | 169,35 | 90 |
| HRB-064 | B | E08 | HRF-241 | Included | A/G | A/A | A/G | 3.2.4 only | 192,30 | 32 | 180,29 | 64 |
| HRB-078 | B | B06 | HRF-230 | Included | C/T | T/T | C/T | 3.2.4 only | 472,94 | 20 | 441,92 | 99 |
| HRB-078 | B | B07 | HRF-224 | Included | C/T | T/T | C/T | 3.2.4 only | 197,42 | 20 | 185,42 | 99 |
| HRB-078 | B | B10 | HRF-218 | Included | C/T | T/T | C/T | 3.2.4 only | 239,57 | 20 | 223,53 | 99 |
| HRB-078 | B | C06 | HRF-236 | Included | C/T | T/T | C/T | 3.2.4 only | 159,37 | 20 | 148,36 | 99 |
| HRB-078 | B | D08 | HRF-236 | Included | C/T | T/T | C/T | 3.2.4 only | 279,50 | 24 | 258,44 | 81 |
| HRB-078 | B | G10 | HRF-249 | Included | C/T | T/T | C/T | 3.2.4 only | 149,36 | 20 | 135,34 | 99 |
| HRB-005 | B | A12 | HRF-224 | Low input | D/I | D/D | D/I | 3.2.4 only | 24,5 | 20 | 23,5 | 21 |
| HRB-016 | B | G11 | HRF-224 | Low input | C/T | C/C | C/T | 3.2.4 only | 28,6 | 20 | 25,6 | 32 |
| HRB-033 | B | C12 | HRF-224 | Low input | A/G | A/A | no call | 3.2.4 only | 33,5 | 22 | 32,5 |   |
| HRB-033 | B | G11 | HRF-224 | Low input | A/G | G/G | A/G | 3.2.4 only | 19,105 | 23 | 19,102 | 28 |
| HRB-040 | B | E11 | HRF-224 | Low input | C/T | T/T | no call | 3.2.4 only | 7,49 | 35 | 7,44 |   |
| HRB-047 | B | A12 | HRF-224 | Low input | D/I | I/I | D/I | 3.2.4 only | 18,4 | 20 | 16,4 | 24 |
| HRB-064 | B | C11 | HRF-224 | Low input | A/G | A/A | A/G | 3.2.4 only | 39,9 | 20 | 38,9 | 54 |
| HRB-078 | B | E11 | HRF-224 | Low input | C/T | T/T | C/T | 3.2.4 only | 41,10 | 20 | 41,9 | 53 |
| HRB-078 | B | G11 | HRF-224 | Low input | C/T | T/T | C/T | 3.2.4 only | 77,18 | 20 | 72,17 | 77 |
| HRB-082 | B | G12 | HRF-224 | Low input | C/G | G/G | C/G | 3.2.4 only | 8,36 | 20 | 8,31 | 41 |
| HRT-05 | T | A12 | HRF-224 | Low input | D/I | D/D | no call | 3.2.4 only | 33,6 | 20 | 32,6 |   |
| HRT-11 | T | A12 | HRF-224 | Low input | D/I | D/D | no call | 3.2.4 only | 34,3 | 37 | 31,3 |   |
| HRT-11 | T | C11 | HRF-224 | Low input | D/I | I/I | D/I | 3.2.4 only | 4,18 | 20 | 4,16 | 21 |

… (2 more sheets in the original file: Release\_notes, Genotypes)
