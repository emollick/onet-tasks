# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## freeze3\_decisions.docx

[Open the file](output/freeze3_decisions.docx) · Word document, 43 KB

To: Marisol Woods, Peggy Burke, Walter Henry. Date: 13 April 2026. Sections 1 to 4 name samples and participants. Stephen gets section 5 only; Arjun gets only the parts listed in section 4.

**Of 384 tubes, 372 are released (Tables 1, 2, 5) and 353 of those form the unrelated set (Tables 3, 4).** The main risk is library plate P07, which carries false variants and holds 34 of the 43 released Indian genomes. The preview VCF must not go public as it stands.

#### 1. The 12 genomes left out

| **Tube**  | **Participant** | **Why**                                                                                                                                                 | **What would bring it back**            |
|-----------|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| CC3-20163 | CCP-1953        | Coverage 19.84x (minimum 25x); call rate 0.9412 (minimum 0.97)                                                                                          | New sequencing that passes              |
| CC3-20931 | CCP-1433        | Coverage 22.61x; call rate 0.9655                                                                                                                       | Same                                    |
| CC3-23883 | CCP-1294        | Coverage 24.37x                                                                                                                                         | Same                                    |
| CC3-25327 | CCP-1999        | Call rate 0.9583                                                                                                                                        | Same                                    |
| CC3-22949 | CCP-1729        | Contamination 0.0382 (maximum 0.02)                                                                                                                     | Clean library that passes               |
| CC3-26803 | CCP-1762        | Contamination 0.0271                                                                                                                                    | Same                                    |
| CC3-29608 | CCP-1509        | Contamination 0.0614                                                                                                                                    | Same                                    |
| CC3-21626 | CCP-1856        | Withdrew 3 February 2026                                                                                                                                | Nothing                                 |
| CC3-29071 | CCP-1201        | Withdrew 6 April 2026                                                                                                                                   | Nothing                                 |
| CC3-22025 | CCP-1484        | Withdrew 19 March 2026: “nothing of theirs in any future release”                                                                                       | Nothing                                 |
| CC3-27306 | CCP-1367        | Same person as CCP-1484, so the withdrawal covers it. Kinship 0.498; same sex, birth year, group, ZIP3; no twin declared; he recalled an earlier sample | Peggy showing that these are two people |
| CC3-26964 | CCP-2038        | Recorded female, genome male. No other tube fits as its swap partner                                                                                    | Proof of whose it is, or a new sample   |

**Left out of Tables 3 and 4 only (19),** each related at second degree or closer to one that stays. Lower coverage of a pair, with the one kept in brackets: CC3-21459 (20409), 21440 (26272), 21959 (22364), 22193 (27608), 22826 (21078), 23171 (23592), 23881 (22276), 23922 (29184), 24840 (25963), 24953 (25805), 27336 (24942), 27396 (24861), 27961 (24421), 29219 (26328), 29339 (28412). Linking two relatives who can then both stay: CC3-20847 (22886, 22947), 24497 (23026, 28170), 24836 (20970, 25174), 28674 (28278, 28622). Unrelated set by group: Mexican 102, Vietnamese 92, European 70, Indian 41, Black or African American 27, combined 21.

#### 2. Genomes checked and kept

**Swap corrected.** CC3-24942 and CC3-24953 (P05, wells E01 and F01) were exchanged. Each genome’s sex fits the other record. CC3-24942 is parent or child of CCP-1308, declared son of CCP-1888; CC3-24953 is full sibling of CCP-1601, declared sibling of CCP-1657. So CC3-24942 is CCP-1888 and CC3-24953 is CCP-1657. Group and sex follow the person.

**Sex call differs, identity sound.** CC3-28852 (CCP-1202) and CC3-20508 (CCP-1306) are recorded male, both carry a Y, and both stay as recorded. Follow-up is for Peggy under GOV-007 section 5. She gets the detail separately.

**Twins.** CC3-23922 and CC3-29184 are declared identical twins: two people, both released. **Rescinded withdrawal.** CC3-24777 (CCP-2099) signed again on 8 January 2026 and stays.

#### 3. Decisions about the data, and departures from SSP-014 (for Walter to accept or overrule)

| **Decision**                                                                                                                                                                                                             | **SSP-014 says**                                            | **Why, and what it changes**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Plate P07: false SNVs removed from Tables 3 and 4.** Rule: C\>A or G\>T, one copy, P07 carrier, under 25% of reads                                                                                                     | PASS and callable only                                      | Looks like oxidation in library preparation. The two windows hold 598 such sites over all 384 tubes, 510 of them in callable regions; none of this kind off P07. In the 353, removing them takes 222 and 182 variants out, and lifts singleton Ti/Tv from 1.45 to 2.12 (chr20) and 1.50 to 2.01 (chrX). Table 3 shows both versions.                                                                                                                                                                                                                     |
| **P07: Indian Ti/Tv and singletons withheld in Table 2.** SNVs and het:hom shown, flagged about 1% high                                                                                                                  | Report for each group                                       | The metrics file allows no whole-genome fix, and only 9 Indian genomes are off P07. I withheld group medians moved by over 2%, with their ranges. As measured, Ti/Tv is 2.00 (2.06 elsewhere) and singletons 92,000; without the damage I estimate about 56,000. The 14 other P07 genomes move no group median by 2%, but move two singleton quartiles: Mexican lower (about 3%) and combined upper (about 4%). Table 2 warns of this. P07 passes section 2, so it stays.                                                                                |
| **Indels by group: PCR-free libraries only**                                                                                                                                                                             | All genomes                                                 | The older kit gives about 11% more indels in the same group, and groups differ in kit. The all-library median (560,000) is in Tables 2 and 5.                                                                                                                                                                                                                                                                                                                                                                                                            |
| **Whole-genome singletons: one copy among 384 tubes.** Peggy must rule                                                                                                                                                   | One copy in the released set. GOV-007 section 2 applies too | The metrics file has no other count. It draws on the 12 left out, four of them from withdrawn participants (CC3-21626, 29071, 22025, 27306). A withdrawal covers everything the person gave, in every later release, so consent is at stake too. In the windows, the 12 change it by about 2%. Used, labelled, in Tables 2 and 5 and the note; landing line 4 rests on it. With no recount and no yes from Peggy, I withhold it.                                                                                                                         |
| **chrX beyond PAR1: one allele for anyone with one X**                                                                                                                                                                   | Silent                                                      | The caller gave males two. In the 353, singletons in the chrX window go from 1,529 to 1,904, and 189 heterozygous calls in people with one X are set to missing.                                                                                                                                                                                                                                                                                                                                                                                         |
| **Table 4: 20 genomes per group;** combined group left out                                                                                                                                                               | “More diverse and less”                                     | Raw counts follow group size. The combined group is a mixture.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Combined group:** Pacific Islander (7) and Prefer not to say (14) become “Other or not stated” (21)                                                                                                                    | Groups as named by participants                             | GOV-007 asks for at least 20 people per group statistic. The public files thank Pacific Islander participants by name, without a number.                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Small numbers:** sex split held back for the combined group and the total. Number of genomes not given for the indel columns and kit rows (Table 2), the re-called Freeze 2 column (Table 5) and the groups in Table 4 | Number of genomes in every table                            | GOV-007 bars counts of 1 to 10. The combined group has 10 women, and Table 1 minus Table 4 would give counts of 0 to 7. The indel columns rest on 233 PCR-free genomes, not 372: Mexican 80 of 109, Vietnamese 33 of 97, European 36 of 74, Indian 43 of 43, Black or African American 20 of 28, combined 21 of 21. That would reveal 8 Black or African American genomes on the older kit. The re-called column rests on 139; beside the 141 in Freeze 2, that would reveal a drop of 2. Both tables say the number is held back. Peggy can relax this. |

#### 4. To do before 30 April

| **Who**             | **What**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | **By**                          |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|
| **Arjun**           | **Do not post freeze3_preview_windows.vcf.gz.** It has tube numbers, and genotypes for all 384 including withdrawn people. Send me a sites-only file from the 372: no sites seen only in the 12 left out, counts redone, other values worked out over all 384 dropped, chrX as in section 3, all 598 P07 sites flagged. Check: at PASS sites in callable regions I get 4,650 variants (chr20) and 5,027 (chrX), P07 sites included. Give counts for the 372 only: the 353 as well would expose the other 19 by subtraction. | Wed 22 April                    |
| **Marisol**         | Send section 5 to Peggy. Send Arjun his two rows here, the 12 tube numbers (section 1), the swap paragraph (section 2) and the first P07 row and chrX row (section 3). Nothing else.                                                                                                                                                                                                                                                                                                                                        | Mon 13 April                    |
| **Peggy**           | Review the landing page lines; the page is built Thursday. Line 4 rests on the count that includes withdrawn participants. If you do not clear it by then, Stephen leaves that tile out.                                                                                                                                                                                                                                                                                                                                    | Wed 15 April                    |
| **Statistics (me)** | Give Peggy the readings for CCP-1202 and CCP-1306, and what they may mean, in a note to her alone.                                                                                                                                                                                                                                                                                                                                                                                                                          | Wed 15 April                    |
| **Arjun**           | Recount whole-genome singletons within the 372, and filter P07 for oxidation genome-wide. That would replace the singleton figures and fill the withheld cells. Correct the P05 swap in the LIMS. Trace CC3-26964 (P06, well C05) in the lab records and tell Peggy what you find.                                                                                                                                                                                                                                          | Wed 22 April                    |
| **Walter**          | Accept or overrule section 3. SSP-014 needs rules for chrX and for mixed library kits.                                                                                                                                                                                                                                                                                                                                                                                                                                      | Wed 22 April                    |
| **Peggy**           | Confirm that CCP-1367 and CCP-1484 are one person. Decide any follow-up on CCP-1202 and CCP-1306 (from my note to you); on CCP-2038, whose tube holds the genome of a man we cannot name; and on two undeclared close relationships: CCP-1639 and CCP-2035 (full siblings), CCP-1683 and CCP-1968 (parent and child).                                                                                                                                                                                                       | Wed 22 April                    |
| **Peggy**           | If Arjun has no singleton recount: decide whether figures that draw on four tubes from withdrawn participants may be published (GOV-007 section 2). Without a yes, I withhold them and line 4 goes.                                                                                                                                                                                                                                                                                                                         | Thu 23 April                    |
| **Peggy**           | Check the consent log again; I have it to 10 April. Tell Marisol and me of any withdrawal the same day.                                                                                                                                                                                                                                                                                                                                                                                                                     | Thu 23, Mon 27 and Thu 30 April |
| **Statistics (me)** | I re-run the tables and update the workbook, release note and this memo with Arjun’s recount, the rulings from Walter and Peggy, and any withdrawal. I check that figures agree across the files and the landing page lines still hold. Marisol to name someone else if I am not available.                                                                                                                                                                                                                                 | Fri 24 April                    |
| **Statistics (me)** | **Small groups.** One withdrawal can mean withholding a cell, not just recalculating it. Black or African American indels rest on 20 genomes and the combined group on 21: below 20, I withhold those figures and fix Table 2’s ‡ note. Table 1 shows 11 Black or African American women: at 10, I hold back the split.                                                                                                                                                                                                     | Fri 24 April                    |
| **Statistics (me)** | **Preview file.** I check Arjun’s file against the 372, the counts above and Table 3’s last note. If it is not ready or not right, we publish without it: I remove that note (A24), the last sentence of A21, and the download sentence in the release note.                                                                                                                                                                                                                                                                | Fri 24 April                    |
| **Marisol**         | Send the updated workbook, release note and preview file to Peggy. A withdrawal found that morning goes in first: I re-run the files and Arjun rebuilds the preview file.                                                                                                                                                                                                                                                                                                                                                   | Mon 27 April                    |
| **Peggy**           | Finish the review of all three (two working days).                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Wed 29 April                    |
| **Marisol**         | If a withdrawal arrives after the files go to Peggy, hold the release. I re-run the files, Arjun rebuilds the preview file, Peggy’s two working days start again, and the release date moves.                                                                                                                                                                                                                                                                                                                               | 27 to 30 April                  |

#### 5. Landing page lines (Stephen: paste the final wording as written, once Peggy has cleared it)

| **Line** | **Ruling and reason**                                                                                                                                                                                                                                               | **Final wording**                                                                                                                                                                  |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1        | **Keep.** The median over the 372 released genomes is 3,597,000.                                                                                                                                                                                                    | A typical participant’s genome differs from the reference genome at about 3.6 million single-letter positions.                                                                     |
| 2        | **Drop; use this new line instead.** The gap comes from the lab kit: most Vietnamese genomes used the older one. On the same kit the order reverses (548,000 Vietnamese, 557,000 Mexican). The new line also says who the panel describes, as GOV-007 requires.     | Freeze 3 holds more than 350 whole genomes from volunteers in Santa Clara County and nearby. They describe the people who took part, not any wider population.                     |
| 3        | **Change.** Mexican participants lead a raw count because they are the largest group. At equal numbers the order is Black or African American (1,411), then Mexican (1,120).                                                                                        | Compared at 20 genomes per group, our Black or African American participants carry the most variation in one small stretch of chromosome 20, followed by our Mexican participants. |
| 4        | **Change.** The fall per person is real but the reason is wrong. The same Freeze 2 genomes went from 51,000 to 28,000 once there were more genomes to compare. The count includes withdrawn participants, so if Peggy does not clear this line, leave the tile out. | The more genomes we compare, the fewer variants in each person’s genome look one of a kind. That is why the count per person fell between Freeze 2 and Freeze 3.                   |
| 5        | **Drop.** No rs number means not in dbSNP build 138, an old edition. It does not mean never seen. The 44% also includes filtered sites and false variants. A check against current catalogues could change this.                                                    | None.                                                                                                                                                                              |

## freeze3\_release\_note.docx

[Open the file](output/freeze3_release_note.docx) · Word document, 122 KB

Coyote Creek Community Biobank, San Jose, California. Release date 30 April 2026. This note replaces the Freeze 2 note of 29 February 2024.

Freeze 3 holds 372 whole genomes from adults who joined the Biobank between 2022 and 2025. Freeze 2 held 141. A typical genome in the release differs from the reference genome, the standard human sequence used for comparison, at about 3.6 million single-letter positions. That is much the same as in Freeze 2.

Two other figures per genome have dropped since Freeze 2: the number of small insertions and deletions, and the number of variants seen in no other genome. Both dropped because of how the genomes were processed and counted, and not because of anything about the people. This note explains why.

#### Who is in the release

Participants chose their own group name when they enrolled. The names are not genetic categories. Each person is counted once.

| **Self-described group**  | **Female**    | **Male**      | **All** |
|---------------------------|---------------|---------------|---------|
| Mexican                   | 56            | 53            | 109     |
| Vietnamese                | 54            | 43            | 97      |
| European                  | 39            | 35            | 74      |
| Indian                    | 24            | 19            | 43      |
| Black or African American | 11            | 17            | 28      |
| Other or not stated       | not shown     | not shown     | 21      |
| **All**                   | **not shown** | **not shown** | **372** |

**Table A.** The 372 released genomes by group and reported sex. We do not publish counts of 1 to 10 people. Where one is held back, the total that would reveal it is held back too.

We thank everyone who gave a sample. We thank our Pacific Islander participants by name here. They are counted in “Other or not stated”, together with participants who preferred not to state a group, because we combine small groups to protect privacy. Their genomes are part of every total in this note.

#### A typical genome, and what changed since Freeze 2

| **Per genome**                          | **Freeze 2 median** | **Freeze 3 median** | **Freeze 3 interquartile range** | **Change** |
|-----------------------------------------|---------------------|---------------------|----------------------------------|------------|
| Mean coverage                           | 33.5x               | 35.0x               | 33.0x to 37.1x                   | +4.5%      |
| SNVs (single-letter variants)           | 3,552,000           | 3,597,000           | 3,548,000 to 3,630,000           | +1.3%      |
| Indels (small insertions and deletions) | 610,000             | 560,000             | 552,000 to 610,000               | −8.2%      |
| Het:hom ratio                           | 1.58                | 1.58                | 1.39 to 1.62                     | 0.0%       |
| Ti/Tv                                   | 2.06                | 2.06                | 2.06 to 2.07                     | 0.0%       |
| Singletons (seen once)                  | 51,000              | 29,000              | 26,000 to 38,000                 | −43.1%     |

**Table B.** Whole-genome figures for 141 genomes in Freeze 2 and 372 in Freeze 3. The median is the middle genome; the interquartile range holds the middle half. Coverage is how many times each position was read, on average. Het:hom is SNVs carried in one copy divided by SNVs carried in two. Ti/Tv compares two kinds of single-letter change and is a check on quality; about 2.0 to 2.1 is expected. Singletons are variants with one copy among all 141 genomes in Freeze 2, and among all 384 samples sequenced in Freeze 3.

**Coverage** rose because the new genomes were read more deeply, at a median of 36.1x, on a newer instrument.

**Indels** fell because of a change in laboratory method. A library is a person’s DNA prepared for sequencing. Freeze 2 libraries were made with a kit that copies DNA by PCR, and copying introduces small errors that look like insertions and deletions. The new genomes were made without PCR. The old kit gives a median of 610,000 indels per genome and the new one 553,000. Within the same group, the old kit gives about 11% more. Comparisons of indels should stay within one kit.

**Singletons** fell because there are more genomes to compare. A variant that looks unique among 141 genomes often turns up again among 384. The Freeze 2 genomes in this release show it directly: the Freeze 2 median was 51,000 when those genomes were counted on their own, and it is 28,000 now that they are counted with everyone else. This is not a sign that the data became cleaner.

#### Comparing groups

Most human genetic variation is shared between groups. Groups do differ in how much variation they contain, but a fair comparison needs equal numbers, because the more genomes you look at, the more variants you find. The figure compares five groups at 20 genomes each, in one stretch of chromosome 20.

(picture: Dot plot of SNVs expected among 20 genomes in the chr20 window: Black or African American 1,411; Mexican 1,120; Indian 962; European 937; Vietnamese 905, each with a 95% interval.)

**Figure 1.** SNVs expected among 20 genomes drawn from each group, chr20:35,400,001-35,800,000, 341,838 callable bases. The genomes come from a set of 353 people with no close relatives among them. Bars are 95% intervals from resampling stretches of the window.

Black or African American participants show the most variation in this window, and Mexican participants the next most. This fits what is widely found: populations with African ancestry hold more variation, because modern humans have lived in Africa longest. The Mexican bar overlaps the Indian and European bars, but every group is measured on the same stretches of DNA. Compared stretch by stretch, Mexican participants stay ahead, by about 110 to 210 SNVs over Indian participants and 140 to 230 over European participants. The same comparison does not clearly separate Indian, European and Vietnamese participants, so this window cannot settle their order. More or less variation says nothing about health or about any one person. The combined group is left out because its figure would describe a mixture.

#### A fault in one library batch

One batch of 48 libraries, the prepared DNA of 48 people, carries false SNVs, all of one type (C to A, or G to T on the other strand), in a pattern expected from oxidation of DNA during preparation. The batch passed our standard quality checks. Most of the Indian participants’ genomes are in it. We have therefore withheld the Ti/Tv ratio and singleton count for the Indian group in the workbook; the group’s SNV count and het:hom ratio are shown, and are about 1% too high. Across all 372 genomes the fault moves the medians in Table B by less than 1%, though it raises the upper end of the singleton range.

We also report on two preview windows. These are two short stretches of DNA, one on chromosome 20 (the one in Figure 1) and one on the X chromosome (chrX:2,600,001-3,100,000). Anyone can download the list of variants found in them. In these windows the false variants can be recognised, and we removed them from our figures. What remains, among the 353 people with no close relatives in the set, is 4,397 variants in the chromosome 20 window and 4,791 in the X chromosome window. Of these, 58.8% and 59.8% have an rs number, which means they are listed in dbSNP, a public catalogue of known variants. Calling used build 138 of the catalogue. That edition is old, so a variant without a number is not necessarily new to science.

#### How the figures were made

All 384 samples, including those in Freeze 2, were aligned to GRCh38 and called together with GATK HaplotypeCaller and joint genotyping, then filtered with VQSR. Freeze 2 genomes were sequenced on the NovaSeq 6000 from TruSeq Nano DNA libraries, and new genomes on the NovaSeq X Plus from TruSeq DNA PCR-Free libraries. A genome is released if it has at least 25x mean coverage, no more than 2% contamination and at least a 97% call rate, if consent is in force, and if the record and the genome agree on whose it is. Twelve samples did not meet these conditions.

Per-genome figures count sites that passed the filters across the whole genome. The workbook, freeze3_summary_statistics.xlsx, holds the full tables, every definition, and the places where we departed from our usual method.

#### Who this describes

Participants are volunteers from Santa Clara County and nearby. They are not a sample of any population. The figures describe the people in this release and should not be read as estimates for San Jose, for California or for any community.

#### Access and taking part

Researchers may apply for individual-level data through the access committee: access@coyotecreekbiobank.org. Participants may withdraw at any time, by any route, without giving a reason. A withdrawal applies to every release dated after we receive it.

## freeze3\_summary\_statistics.xlsx

[Open the file](output/freeze3_summary_statistics.xlsx) · Excel workbook, 20 KB

**Sheet: Table 1 Participants**

| Table 1. Participants in Freeze 3 |   |   |   |   |
|---|---|---|---|---|
| Sample set: released set, 372 genomes, one per person. Counts of people by self-described group and reported sex. |   |   |   |   |
| Self-described group | Female | Male | All | Share of release |
| Mexican | 56 | 53 | 109 | 0.293 |
| Vietnamese | 54 | 43 | 97 | 0.2608 |
| European | 39 | 35 | 74 | 0.1989 |
| Indian | 24 | 19 | 43 | 0.1156 |
| Black or African American | 11 | 17 | 28 | 0.0753 |
| Other or not stated | not shown | not shown | 21 | 0.0565 |
| All | not shown | not shown | 372 | 1 |
| Not shown: the Biobank does not publish counts of 1 to 10 people. The split by sex is held back for the combined group, and for the total as well, because the one could be worked out from the other. |   |   |   |   |
| "Other or not stated" combines Pacific Islander participants with participants who preferred not to state a group. Biobank policy is to combine small groups. |   |   |   |   |
| Shares are rounded and may not add to exactly 100%. |   |   |   |   |
| Groups are self-described at enrolment and are not genetic categories. Participants are volunteers from Santa Clara County and nearby, not a sample of any population. |   |   |   |   |

**Sheet: Table 2 Per genome**

| Table 2. Per-genome statistics, whole genome |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sample set: released set, 372 genomes. Each cell pair gives the median genome and the interquartile range (the middle half of genomes). Build GRCh38, sites passing filters. The indel columns (‡) use PCR-free libraries only, so most rows rest on fewer genomes than the Genomes column shows. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Self-described group | Genomes | Coverage, x median | Interquartile range | SNVs median | Interquartile range | Indels, PCR-free libraries‡ median | Interquartile range | Het:hom ratio median | Interquartile range | Ti/Tv median | Interquartile range | Singletons\* median | Interquartile range |
| Mexican | 109 | 35.3 | 33.3 to 37.7 | 3618000 | 3,607,000 to 3,629,000 | 557000 | 554,000 to 558,000 | 1.61 | 1.59 to 1.63 | 2.06 | 2.06 to 2.07 | 27000 | 25,000 to 29,000 |
| Vietnamese | 97 | 34.3 | 31.9 to 36.3 | 3551000 | 3,544,000 to 3,562,000 | 548000 | 545,000 to 551,000 | 1.36 | 1.34 to 1.37 | 2.06 | 2.06 to 2.07 | 27000 | 24,000 to 29,000 |
| European | 74 | 34.5 | 32.6 to 37.2 | 3536000 | 3,523,000 to 3,547,000 | 546000 | 543,000 to 548,000 | 1.61 | 1.59 to 1.62 | 2.06 | 2.06 to 2.07 | 31000 | 28,000 to 33,000 |
| Indian† | 43 | 36.5 | 35.4 to 37.9 | 3635000 | 3,622,000 to 3,648,000 | 553000 | 550,000 to 555,000 | 1.54 | 1.53 to 1.56 | withheld | withheld | withheld | withheld |
| Black or African American | 28 | 34.8 | 33.5 to 37.2 | 4230000 | 4,203,000 to 4,248,000 | 632000 | 626,000 to 636,000 | 1.95 | 1.92 to 1.97 | 2.06 | 2.06 to 2.07 | 85000 | 78,000 to 90,000 |
| Other or not stated | 21 | 35.1 | 34.3 to 37.6 | 3646000 | 3,577,000 to 3,707,000 | 556000 | 552,000 to 572,000 | 1.53 | 1.34 to 1.55 | 2.06 | 2.06 to 2.07 | 39000 | 32,000 to 43,000 |
| All | 372 | 35 | 33.0 to 37.1 | 3597000 | 3,548,000 to 3,630,000 | 553000 | 549,000 to 558,000 | 1.58 | 1.39 to 1.62 | 2.06 | 2.06 to 2.07 | 29000 | 26,000 to 38,000 |
| Indels by library method, all groups together |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Library method |   |   | Indels‡ median |   | Interquartile range |   |   |   |   |   |   |   |   |
| PCR-based kit, used for Freeze 2 |   |   | 610000 |   | 607,000 to 616,000 |   |   |   |   |   |   |   |   |
| PCR-free kit, new in Freeze 3 |   |   | 553000 |   | 549,000 to 558,000 |   |   |   |   |   |   |   |   |
| Both, all 372 genomes |   |   | 560000 |   | 552,000 to 610,000 |   |   |   |   |   |   |   |   |
| SNV: one base replaced by another. Indel: a small insertion or deletion. Het:hom: heterozygous SNV genotypes divided by homozygous alternate SNV genotypes. Ti/Tv: transitions divided by transversions, SNVs only. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ‡ Indels: the PCR-based kit yields about 11% more indel calls per genome than the PCR-free kit when the same group is compared on both. The two kits are spread unevenly across groups, so a comparison that mixed them would show the kit and not the people. The upper table therefore uses PCR-free … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| \* Singletons: variants with one copy among all 384 samples sequenced for Freeze 3, not only the 372 released. A group's figure depends partly on how many of its genomes are in the collection, as well as on how varied the group is, so this column should not be used to compare groups. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| † Indian row: most of these genomes come from one library batch with chemical damage that adds false SNVs of one type (C to A, or G to T on the other strand). It changes the Ti/Tv ratio and the singleton count for this group by more than 2%, so both are withheld. SNVs and het:hom are raised by … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The same batch contributes to the "All" row. It moves the medians by less than 1% but raises the upper end of the singleton range. A few genomes in some other groups also come from this batch. It moves those groups' medians by less than 2%, but their singleton ranges may be slightly high. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Other or not stated" combines Pacific Islander participants with participants who preferred not to state a group. Biobank policy is to combine small groups. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Groups are self-described at enrolment and are not genetic categories. Participants are volunteers from Santa Clara County and nearby, not a sample of any population. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Table 3 Preview windows**

| Table 3. Variation in the two preview windows |   |   |   |   |
|---|---|---|---|---|
| Sample set: unrelated set, 353 genomes. Eligible positions pass all filters and lie in callable regions. Damage artefacts from one library batch are removed; the figures before removal are in the last two columns. |   |   |   |   |
|   | chr20 window | chrX window | chr20 window, before removal | chrX window, before removal |
| Window, GRCh38 | 35,400,001 to 35,800,000 | 2,600,001 to 3,100,000 | same | same |
| Callable bases | 341838 | 437344 | 341838 | 437344 |
| Variants | 4397 | 4791 | 4619 | 4973 |
| SNVs | 3809 | 4166 | 4031 | 4348 |
| Indels | 588 | 625 | 588 | 625 |
| Variants per 1,000 callable bases | 12.86 | 10.95 | 13.51 | 11.37 |
| Ti/Tv, all SNVs | 2.13 | 2.04 | 1.8 | 1.8 |
| Ti/Tv, singleton SNVs | 2.12 | 2.01 | 1.45 | 1.5 |
| Number of variants in each frequency class |   |   |   |   |
| Singletons | 1754 | 1904 | 1976 | 2086 |
| Two or more copies, below 1% | 1379 | 1433 | 1379 | 1433 |
| 1% to below 5% | 501 | 588 | 501 | 588 |
| 5% and above | 763 | 866 | 763 | 866 |
| Known variants (rs number), share | 0.588 | 0.598 | 0.561 | 0.576 |
| Each alternate allele counts as one variant. The four frequency classes add up to the number of variants. Frequency is the number of copies divided by the number of alleles called; missing genotypes are not counted as reference. |   |   |   |   |
| Why two sets of columns: one library batch carries false SNVs of one type (C to A, or G to T), each seen once and in a small share of reads. Left in, they pull the Ti/Tv of singleton SNVs well below that of all SNVs. Anyone who counts the preview file using only the filter flag and the callable … |   |   |   |   |
| The chrX window runs across the end of the first pseudoautosomal region (PAR1, which ends at 2,781,479). Beyond that point a person with one X chromosome is counted as having one allele, not two, and heterozygous calls in such a person are treated as missing. |   |   |   |   |
| Known variant: the record carries an rs number from dbSNP build 138, the edition used in calling. That edition is old. A variant without an rs number here may well be listed in later catalogues. |   |   |   |   |
| This table counts the 353 unrelated genomes. The public preview file covers all 372 released genomes, so its totals will not match this table exactly, even after the flagged false SNVs are removed: it holds slightly more variants and slightly fewer singletons. |   |   |   |   |

**Sheet: Table 4 Group comparison**

| Table 4. Variation within groups, chr20 window |   |   |   |   |   |
|---|---|---|---|---|---|
| Sample set: unrelated set, 353 genomes. SNVs only, eligible positions, damage artefacts removed, 341,838 callable bases. Groups are compared at an equal number of genomes (20 each) and listed from most to least varied. |   |   |   |   |   |
| Self-described group | SNVs expected in 20 genomes | 95% interval | SNVs per 1,000 callable bases, 20 genomes | Nucleotide diversity per 1,000 bases | 95% interval |
| Black or African American | 1411 | 1,307 to 1,520 | 4.13 | 0.81 | 0.72 to 0.91 |
| Mexican | 1120 | 1,029 to 1,217 | 3.28 | 0.73 | 0.64 to 0.84 |
| Indian | 962 | 860 to 1,069 | 2.82 | 0.68 | 0.57 to 0.81 |
| European | 937 | 848 to 1,037 | 2.74 | 0.68 | 0.59 to 0.78 |
| Vietnamese | 905 | 824 to 993 | 2.65 | 0.65 | 0.57 to 0.74 |
| How to read it: Black or African American participants show the most variation in this window and Mexican participants the next most. The Mexican interval overlaps the Indian and European ones, but every group is measured on the same stretches of DNA. Compared stretch by stretch, Mexican … |   |   |   |   |   |
| Why 20 genomes each: the more genomes are examined, the more variants are found. Simply counting every SNV in a group would mostly rank the groups by size. "Expected in 20 genomes" is the average number of SNVs that a random draw of 40 chromosomes (20 genomes) from the group would contain. Every … |   |   |   |   |   |
| Nucleotide diversity is the average number of differences, per 1,000 bases, between two chromosomes drawn at random from the group. It does not depend on group size. On this measure the Mexican lead over Indian participants is less certain (stretch by stretch, a difference of 0.00 to 0.11). |   |   |   |   |   |
| Intervals come from resampling the 40 callable stretches of the window. They show how far the figure depends on which stretch of DNA is examined. One window of about 340,000 bases is a very small part of a genome. |   |   |   |   |   |
| The combined group "Other or not stated" is not shown: its figure would describe the mixture, not a group. Its genomes are in the unrelated set. |   |   |   |   |   |
| Group sizes within the unrelated set are not shown, because subtracting them from Table 1 would give counts of 10 people or fewer. |   |   |   |   |   |
| Groups are self-described at enrolment and are not genetic categories. Participants are volunteers from Santa Clara County and nearby, not a sample of any population. |   |   |   |   |   |

**Sheet: Table 5 Freeze to freeze**

| Table 5. Freeze 3 beside Freeze 2, whole genome |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sample sets: Freeze 2, 141 genomes, as published on 29 February 2024; Freeze 3, released set, 372 genomes. Medians, with the interquartile range beside each. |   |   |   |   |   |   |   |
| Per genome | Freeze 2 median | Freeze 2 interquartile range | Freeze 3 median | Freeze 3 interquartile range | Change | Freeze 2 genomes re-called in Freeze 3, median | Explanation where the change is over 2% |
| Mean coverage, x | 33.5 | 31.7 to 34.9 | 35 | 33.0 to 37.1 | 0.0448 | 33.4 | New genomes were sequenced on a newer instrument (NovaSeq X Plus) and more deeply, at a median of 36.1x. The Freeze 2 genomes show 33.4x. |
| SNVs | 3552000 | 3,538,000 to 3,597,000 | 3597000 | 3,548,000 to 3,630,000 | 0.0127 | 3551000 | Under 2%. |
| Indels | 610000 | 607,000 to 616,000 | 560000 | 552,000 to 610,000 | -0.082 | 610000 | Library method. New genomes used a PCR-free kit, which avoids errors that PCR introduces; the PCR-based kit used for Freeze 2 gives about 11% more calls for the same group. The Freeze 2 genomes still show 610,000. See Table 2. |
| Het:hom ratio | 1.58 | 1.36 to 1.61 | 1.58 | 1.39 to 1.62 | 0 | 1.58 | No change. |
| Ti/Tv | 2.06 | 2.06 to 2.07 | 2.06 | 2.06 to 2.07 | 0 | 2.06 | No change. |
| Singletons | 51000 | 45,000 to 56,000 | 29000 | 26,000 to 38,000 | -0.4314 | 28000 | Size of the collection. Freeze 2 counted variants with one copy among 141 genomes; Freeze 3 counts them among 384 samples. The more genomes there are to compare, the fewer variants in each genome appear only once. The Freeze 2 genomes themselves fall from 51,000 to 28,000. It is not a sign of … |
| Change is worked out from the rounded figures shown. |   |   |   |   |   |   |   |
| "Freeze 2 genomes re-called" are the genomes first sequenced for Freeze 2 that are in the Freeze 3 release. They were called again with everyone else in Freeze 3. Their library, sequencing and donors are the same as before, so this column shows what the larger collection alone does to each figure. … |   |   |   |   |   |   |   |
| Indels here are for all libraries together, to match Freeze 2. Table 2 gives them by library method. |   |   |   |   |   |   |   |
| Singletons: one copy among all 384 samples sequenced for Freeze 3, not only the 372 released. |   |   |   |   |   |   |   |
| One library batch in Freeze 3 has chemical damage that adds false SNVs. It moves the Freeze 3 medians by less than 1% but raises the upper end of the singleton range. See Table 2. |   |   |   |   |   |   |   |

**Sheet: Notes and definitions**

| Notes and definitions |   |
|---|---|
| Coyote Creek Community Biobank, San Jose, California. Freeze 3 summary statistics, release date 30 April 2026. Definitions follow Biobank standard SSP-014, version 2.1; the differences are listed below. |   |
| Which genomes are in the release |   |
| Samples sequenced | 384, all called together, including the genomes first released in Freeze 2. |
| Released set | 372 genomes, one per person. Used for Tables 1, 2 and 5. Each has mean coverage of at least 25x, estimated contamination of no more than 2% and a call rate of at least 97%; consent in force; and an identity on which the record and the genome agree. |
| Unrelated set | 353 genomes. The largest subset of the released set in which no two people are related at second degree or closer (kinship above 0.0884, estimated from the genomes). Used for Tables 3 and 4. |
| Definitions |   |
| Variant | An alternate allele seen at least once in the sample set. A site with two alternate alleles counts as two variants. The spanning-deletion symbol (\*) is not counted. |
| SNV | Single nucleotide variant: one base replaced by another. |
| Indel | A small insertion or deletion. |
| Eligible position | Passes all filters (FILTER is PASS) and lies in a callable region. Tables 3 and 4. |
| Coverage | The average number of times each position in the genome was read. |
| Allele frequency | Copies of the alternate allele divided by the number of alleles called in the sample set. Missing genotypes are not treated as reference. |
| Singleton | Tables 3 and 4: a variant with one copy in the sample set. Tables 2 and 5: a variant with one copy among all 384 samples sequenced. |
| Ti/Tv | Transitions (A to G, C to T and the reverse) divided by transversions (all other single-base changes). About 2.0 to 2.1 is expected across a whole human genome; a lower value suggests false calls. |
| Het:hom ratio | SNVs carried in one copy divided by SNVs carried in two copies, per genome. |
| Known variant | The record carries an rs number, from dbSNP build 138. |
| Per-kilobase rate | Per 1,000 callable bases in the window. |
| Median, interquartile range | The median is the middle genome when all are ranked. The interquartile range holds the middle half. |
| Nucleotide diversity | The average number of differences per base between two chromosomes drawn at random from a group. Shown per 1,000 bases. |
| Where these tables differ from the standard, and why |   |
| Damaged library batch | One batch of 48 libraries carries false C to A (G to T) SNVs, a pattern expected from oxidation of DNA during library preparation. Tables 3 and 4 leave out SNVs of this type that were seen once, in that batch, in fewer than 25% of reads: 222 in the chr20 window and 182 in the chrX window. Table 2 … |
| Indels by group | Table 2 gives indels by group for PCR-free libraries only, so that groups are compared on one method. |
| Singletons, whole genome | Counted among all 384 samples and not the released set, because that is how the whole-genome counts were made. |
| chrX | Beyond PAR1, people with one X chromosome contribute one allele. |
| Equal numbers | Table 4 compares groups at 20 genomes each and leaves out the combined group. |
| Small numbers | Counts of 1 to 10 people are not published, nor are figures from which they could be worked out. Group statistics rest on at least 20 people. For that reason Table 2 (indels), Table 4 (groups) and Table 5 (re-called Freeze 2 genomes) do not give the number of genomes behind those figures. |
| How the data were made |   |
| Sequencing | Freeze 2 genomes: TruSeq Nano DNA libraries (PCR-based) on the NovaSeq 6000. New genomes: TruSeq DNA PCR-Free libraries on the NovaSeq X Plus. |
| Calling | Aligned to GRCh38. GATK HaplotypeCaller with joint genotyping of all 384 samples, filtered with VQSR. Genotypes with quality below 20 set to missing. |
| Rounding | Counts per genome to the nearest thousand, ratios to two decimals, percentages to one decimal. |
| Who this describes |   |
| Groups are self-described at enrolment and are not genetic categories. Participants are volunteers from Santa Clara County and nearby, not a sample of any population. The figures describe the people in this release. They should not be read as estimates for San Jose, for California or for any … |   |
| We thank every participant, and by name our Pacific Islander participants, who are counted here in "Other or not stated". |   |
| Researchers may apply for individual-level data through the access committee: access@coyotecreekbiobank.org. |   |
