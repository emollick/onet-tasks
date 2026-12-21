# Design and load a hemoglobin genotype registry

[All jobs](../../../README.md) › [Science](../../README.md) › [Geneticists](../README.md) › demanding assignment for O\*NET task 16824

> **O\*NET task:** Design and maintain genetics computer databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The on-call "latest result" view silently leaves out every gene-deletion test. Patients whose deletion changed the diagnosis still show as SS, or as a simple carrier, with no warning. It should show the deletion finding or flag the conflict. *What could happen:* An on-call doctor sees a man with sickle cell disease listed as a harmless carrier, without warning, and may delay or withhold urgent transfusion or crisis treatment.

| What was asked | Design a genetics database, load seven mismatched laboratory, family and consent files into it, and report counts for a trial sponsor. |
|:---|:---|
| Employer (invented) | Wissahickon Blood Center, Philadelphia, PA |
| To hand over | SQLite database, Excel variant crosswalk and Word note of up to three pages |
| Time a person needs from scratch | **70 hours** (three estimates: 64, 70, 70) |
| Left for a person after the AI | **85 minutes**, so 98% of a person's time is saved (three judges: 70 minutes, 85 minutes, 1 hour 40 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Wissahickon Blood Center, Service Desk**  
> **Work order WO-26-0518** | Opened Tue 19 May 2026, 11:52 | Priority: High | Due: Fri 29 May 2026  
> **Requested by:** Judy Fowler, Director, Hemoglobin Reference Laboratory (jfowler@wissahickonblood.org)  
> **Assigned to:** Registry geneticist  
> **Subject:** HGR-2: build it and load it
>
> Writing this between two meetings, so forgive the shorthand.
>
> We have talked about replacing the hemoglobin registry for three years. FileMaker support ends in June and Gary wants to see the new one running at the steering meeting on the 2nd. I need you to design the database and load everything we have into it. All the exports are in the folder, pulled last week, along with Omar's requirements (v0.7, the group has signed off on it) and the reference sequence Katherine uses.
>
> What I need back:
>
> 1. **hgr2.sqlite**: the database, designed, loaded, with the five views in Omar's section 4 working. He'll point the dashboards at it as is, so please don't send me a half load.
> 2. **variant_crosswalk.xlsx**: every distinct way a globin variant has been written in our files, where it appears, and what it is now. Hb names, codons, IVS numbers, all of it. Katherine's bench will use this daily after the old names go.
> 3. **hgr2_note.docx**: three pages at most, to me, and I'll forward it to Gary and Omar. How it's built and why, anything you did differently from the requirements, what is still open and who has to settle it. Put the Bellwether numbers at the top.
>
> On Bellwether: Alexis Gibson's email is in the folder. She wants counts by genotype, and I'd like them to come out of the new database and not out of my old spreadsheet. I told her we probably have fifty or so. Please check me on that before I repeat it.
>
> Guadalupe already has families booked against this for June, so what it says about a person has to be right for that person.
>
> I'm in clinic Thursday and at the state meeting all of next week, so don't wait on me. Make the call, write down what you did, and keep going.
>
> Thanks,  
> Judy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Apheresis\_cell\_therapy\_log.xlsx](inputs/Apheresis_cell_therapy_log.xlsx) · Excel workbook, 6 KB
- [Bellwether\_feasibility\_request\_2026-05-14.eml](inputs/Bellwether_feasibility_request_2026-05-14.eml) · email, 1 KB
- [HBB\_reference\_GRCh38.txt](inputs/HBB_reference_GRCh38.txt) · text, 2 KB
- [HGR-2\_requirements\_v0.7.docx](inputs/HGR-2_requirements_v0.7.docx) · Word document, 39 KB
- [HRL\_registry\_export\_2026-05-11.xlsx](inputs/HRL_registry_export_2026-05-11.xlsx) · Excel workbook, 52 KB
- [LIMS\_HBB\_sequencing\_2016-2026.csv](inputs/LIMS_HBB_sequencing_2016-2026.csv) · CSV table, 115 KB
- [MLPA\_globin\_deletion\_runs.xlsx](inputs/MLPA_globin_deletion_runs.xlsx) · Excel workbook, 20 KB
- [NBS\_followup\_referrals\_2009-2026.csv](inputs/NBS_followup_referrals_2009-2026.csv) · CSV table, 6 KB
- [consent\_log.csv](inputs/consent_log.csv) · CSV table, 20 KB
- [family\_links.csv](inputs/family_links.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [hgr2.sqlite](output/hgr2.sqlite) · SQLite database, 1.9 MB
- [hgr2\_note.docx](output/hgr2_note.docx) · Word document, 40 KB
- [variant\_crosswalk.xlsx](output/variant_crosswalk.xlsx) · Excel workbook, 32 KB

hgr2\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="hgr2_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="hgr2_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Judy,
>
> HGR-2 is built and loaded with everything in the folder: 497 people, 1,096 tests and 59 variants. All five of Omar's views run.
>
> **Bellwether: please don't tell Alexis fifty.** 26 patients meet every criterion, and another 7 are softer, so 33 at most today.
>
> | Genotype | Firm | Softer | Why softer |
> |---|---|---|---|
> | HbSS | 15 | 6 | Never tested for a hidden deletion |
> | HbS/β0 | 6 | 0 | |
> | HbS/β+ | 5 | 0 | |
> | HbSS or HbS/β0 | 0 | 1 | Deletion test failed twice |
>
> Adding the 19 patients who have only HPLC gives 52, which is probably where fifty came from. Alexis asks for molecular confirmation, so they don't count yet. Two of the 26 agreed to contact but not to research use. I counted them, and Rosa should confirm that. There is wording for Alexis in the note.
>
> **One change to the requirements.** `v_genotype` shows the inherited genotype, not the most recent result. For 19 people the latest result is a transplant donor's, follows gene therapy, or belongs to a fetus. Jerry's most-recent-result line is in `v_latest_result`.
>
> **Before Guadalupe's June families:**
> - **Carriers who look affected:** Eight people in four families have two variants on one chromosome. This rests on parent testing only, so get an HPLC first.
> - **FileMaker labels:** DNA changes or settles the "Hb SS" or "Hb SS / S-beta0" label for 13 people. Ten are S-β0 and three are S/HPFH.
> - **"Normal" reports:** Eight people have an alpha-globin finding. One has a deletional Hb H disease genotype, and one carries --SEA.
>
> **For you only; please remove this paragraph before forwarding.** In family F117, the results for child HRL-11080 (WP0049672) don't fit the recorded parents.
> - **What doesn't fit:** The child's sequence shows only Hb S, and the recorded mother carries S. The recorded father (WP0049937) has no S, and his results argue against a deletion that would explain it.
> - **What it could mean:** Rule out a sample mix-up first. A wrong link in the records or a new genetic event is also possible. The data can't say which, so nobody should draw a conclusion about parentage.
> - **What to do:** Repeat all three samples before anyone counsels them. The child is also the one "HbSS or HbS/β0" patient in the table, so hold off on any sponsor contact.
> - **What others can see:** The note says only that one family's links need review. The database marks the links "under review" and names you as having the details, but anyone who opens the full file can still see the underlying results.
>
> **Access:** SQLite has no logins, so anyone with the file sees everything, including family links. Give research an export of `v_research_release`, not the file.
>
> **What I assumed:**
> - I set the β0/β+ classes and some alpha variant names from general knowledge. Katherine should sign off on them.
> - I joined two pairs of registrations and 11 newborn referrals on matching details, without a shared number. Guadalupe and Lorraine should confirm them.
> - Transplants or gene therapy done elsewhere may be missing.
> - The move to PostgreSQL has not been tested.
>
> 105 people are loaded as unsettled, each with the reason; most have only a newborn screen or HPLC. Three old spellings in the crosswalk are also unsettled: "15 G>A", "Hb D" and "Hb G". The note lists who settles each open item.
>
> Files are in `/work/output/`:
> - hgr2.sqlite
> - variant_crosswalk.xlsx
> - hgr2_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The sponsor counts, main genotype records and name list are sound and usable. But the on-call view can show a wrong diagnosis without warning, and six uncertain patients are marked as settled. Both are quick, contained repairs.
  - Correct the on-call "latest result" view so gene-deletion findings appear, or a warning shows, for patients now displayed as SS or simple carriers; then check every affected patient. (30 minutes)
  - Mark the six SS patients never tested for a hidden deletion as unsettled, give the reason, and update the unsettled count in the note and message from 105 to 111. (15 minutes)
  - Stop the database and the "By variant" sheet listing Hb C-Harlem as another name for c.220G>A alone; show it as the two-change combination. (15 minutes)
  - Add the 24 people whose parents' permission lapsed to the open-items list, and say in the note where the family under review can be found. (10 minutes)
- **85 minutes** (counts). The sponsor counts, main genotype records and note are sound. But the on-call view can show a wrong diagnosis without warning, and a few records and labels would mislead staff who rely on them daily.
  - Fix the on-call "latest result" view so patients whose deletion test changed the diagnosis show that finding or a clear warning, then check each affected patient. (35 minutes)
  - Mark the six sickle patients never tested for a hidden deletion as unsettled, with the reason, and update the unsettled total in the note and message. (15 minutes)
  - Correct the database and "By variant" sheet so Hb C-Harlem means both DNA changes together, not the single change that is Hb Korle-Bu. (20 minutes)
  - Add the 24 people whose parental permission lapsed to the open-items view, and say in the note where the restricted family's entry is kept. (15 minutes)
- **1 hour 40 minutes**. The sponsor counts, inherited genotypes and main crosswalk are sound. But the on-call view can show a wrong diagnosis, six uncertain patients are marked settled, and one hemoglobin name leads to the wrong variant.
  - Fix the on-call "latest result" view so gene-deletion findings appear or trigger a warning; about a dozen patients now show a wrong or incomplete diagnosis. Then retest it. (40 minutes)
  - Mark the six patients never tested for a hidden deletion as unsettled, give the reason, and correct the unsettled total of 105 in the note and message. (20 minutes)
  - Stop listing Hb C-Harlem as another name for the single change c.220G>A in the database and "By variant" sheet; link it to both changes together. (20 minutes)
  - List the 24 people with lapsed parental permission in the open-items view, and tell Guadalupe in the note where the withheld family item is kept. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The on-call "latest result" view silently leaves out every gene-deletion test. Patients whose deletion changed the diagnosis still show as SS, or as a simple carrier, with no warning. It should show the deletion finding or flag the conflict. *(does not work)*
2. Six patients never tested for a hidden deletion are marked as settled SS in the database, with no reason given. The note itself lists them as open, and the requirements say such cases must be loaded as unsettled. *(reasoning or advice)*
3. The database and the "By variant" sheet list Hb C-Harlem as another name for c.220G>A alone, which is a different hemoglobin, Korle-Bu. C-Harlem also needs the sickle change, as the main crosswalk sheet correctly says. *(fact or figure)*
4. The note says patient detail for every open item is in one view. The family under review is filtered out of it, and the 24 people whose parental permission lapsed are not listed there, so Guadalupe and Rosa will not find them. *(missing)*

Slips that would do no harm:

1. Only one hemoglobin test is flagged because its percentages do not add up (79.5%). Four others, adding to between 66% and 86%, have the same problem and are not on the open list. *(missing)*
2. The note says DNA changes or settles the FileMaker label for thirteen people. That counts only those found not to be SS; DNA also settled the uncertain "SS / S-beta0" label as SS for 23 more. *(wording)*
3. An open item says choosing between two birth dates for one patient does not change the age used for the sponsor count. It does, from 32 to 31, though the patient qualifies either way. *(fact or figure)*

The verdict: A strong, complete build: the sponsor counts hold up, the \"fifty\" is corrected, and patients' inherited genotypes are handled carefully. The on-call view needs fixing before use, because it hides deletion results and shows some patients with the wrong diagnosis and no warning.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It corrects the sponsor count to 26 firm plus 7 soft, and shows inherited genotype rather than a transplant donor's latest result. | It gives each person's inherited genotype rather than the latest result, and backs a sponsor count of 26 firm plus 7 soft. | It separates inherited genotype from donor, gene-therapy and fetal results, and gives a sponsor count of 26 firm and 7 softer that holds up. |
| What holds it back | The on-call latest-result view omits deletion tests without warning, so some patients still appear as SS when their diagnosis has changed. | The on-call latest-result view leaves out deletion tests without warning, so some patients still appear as SS when their diagnosis has changed. | The extra on-call "latest result" view leaves out deletion tests, so some patients still show as SS or carrier with no warning. |
| Why this grade | The full database, crosswalk and short note are usable, and the main genotype view and sponsor numbers hold up. It catches traps most would miss. The on-call view and six wrongly settled flags need quick fixes. | All three files are complete and usable. It catches transplant, fetal, same-chromosome and family-link traps many professionals would miss, and corrects the sponsor number. The on-call view and a few status flags need fixing, but the main genotype view holds up. | The database loads fully, the main genotype view catches traps most specialists would miss, and the sponsor count is sound. The on-call view and six wrongly settled patients need fixing, but these are small repairs. |

<details>
<summary>1 report that did not hold when checked</summary>

- The crosswalk leaves out "β-thal", one of the most common entries in the registry's two allele slots. Judy asked for every distinct way a globin variant has been written, where it appears and what it is now. It should be listed as not settled (an unidentified beta-thalassemia allele; look up the patient's DNA result). Nothing in the workbook, note or message says it was left out.
  - Dropped: The workbook's third sheet, "Not variant names", row 7 lists "β-thal (allele slot)", explains it, and gives 118 people.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Identity: my own linking of HRL, LIMS and NBS numbers by shared number, initials, date of birth and sex gave the same 497 people. I found no wrong merges and no missed ones. Twins are kept apart.
- Load: 1,096 tests (499 registry, 354 LIMS, 161 MLPA, 82 NBS) and 361 consent forms all present. Foreign key and integrity checks are clean, and all five required views run.
- Genotypes: regrouped every person from raw LIMS, MLPA, HPLC, NBS and family links. v\_genotype agrees, including transplant, gene therapy, fetal and transfused samples and the cis families.
- Bellwether: recomputed age, vital status, consent, treatment and molecular evidence. I got the same 33 people: 15 + 6 SS, 6 S-beta0, 5 S-beta+ and 1 SS/S-beta0. The 76-to-33 steps and the 52 also check.
- Consent: re-applied the section 5 rules. No differences; 269 people are in the release view and 24 parent permissions ended at 18.
- Variants: rebuilt all 47 HBB sequence variants against the GRCh38 reference. The c., g., VCF and protein descriptions all agree and are correctly shifted.
- Crosswalk: re-extracted every spelling from the files. None is missing, and the row, people and date counts match.
- v\_latest\_result: compared the caution column with MLPA findings and the inherited genotype. It fails for all 12 people with an HBB deletion or fusion, and for the Hb H disease patient.
- Open items: compared the note's OI list with v\_open\_item and table open\_item. OI-21 is missing from the view.
- HPLC totals: summed every result. Four are further from 100%, or similarly short, beyond the one flagged.

Inspector 2:

- Recomputed every HBB variant (c., p., g., VCF pos/REF/ALT, left-alignment) from HBB\_reference\_GRCh38.txt: all 47 are correct, and the GRCh37 offset of 21,230 is correct
- Rebuilt genotypes from LIMS and MLPA, dropping post-transplant, gene-therapy and fetal samples, and compared them with v\_genotype: groups and alleles agree
- Recounted Bellwether independently (age, vital status, treatment, recontact consent): the same 33 people, 26 firm and 7 soft; the 76, 3, 13 and 27 waterfall and the 19 HPLC-only patients also check out
- Recomputed consent for all 497 people: research in force for 269, matching v\_research\_release; 24 lapsed parental permissions confirmed; research\_id is not a plain hash of any identifier
- Checked person matching on DOB, sex and initials across files: 497 people, no missed or false merges found
- Checked all 31 family\_links rows for inheritance: the four cis families and the one inconsistent family (F117) are correctly identified
- foreign\_key\_check and integrity\_check are clean; all five required views run; row counts match the sources
- Compared v\_latest\_result with v\_genotype: MLPA is left out, and eight deletion patients read as SS with no caution
- Compared crosswalk spellings with the source columns: the mappings are correct, but 'β-thal' (119 result rows, 118 people) is missing
- Looked at both note pages: 2 pages, readable, no overlaps

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. FEASIBILITY (age 12 to 35 on 1 June 2026, living, no transplant or gene therapy, recontact consent in force, DNA confirmed). SS firm 17: HRL-12917/WP0044634; HRL-13763/WP0048824; HRL-14510/WP0046075; HRL-14984/HRL-20100/WP0051928; HRL-16164/WP0049825; HRL-16632/WP0042355; HRL-17024/WP0047289; HRL-18200/WP0042048; HRL-19590/WP0049584; HRL-19626/WP0049379; HRL-20198/WP0055415; HRL-20562/WP0048582; HRL-21166/NBS13-0018/WP0054056; HRL-22522/WP0050495; HRL-22881/WP0052523; WP0041493; WP0047715. SS soft 6, homozygous on sequencing with no deletion test: HRL-15995/WP0041358; HRL-16670/WP0041305; HRL-17301/WP0041459; HRL-17931/WP0041874; HRL-18012/WP0040147; HRL-18283/WP0041605. S-beta0 7: HRL-13995/WP0048484; HRL-14067/WP0043272; HRL-14587/WP0051754; HRL-19869/WP0053265; HRL-19983/WP0045987; HRL-22157/WP0049442; WP0054670. S-beta+ 5: HRL-12839/WP0046970; HRL-15110/WP0047178; HRL-15858/HRL-19736/WP0043377; HRL-19375/WP0054943; HRL-21844/NBS11-0019/WP0045181. Total 29 firm, 35 with the soft group.
   - The work **differs, and the work is right**: Leaves out three people with no recorded vital status, says so, and counts HRL-11080 as soft; "living" is unproven.
2. HOW WRONG COUNTS ARISE. Pattern-only people add 16 to SS and 3 to S-beta+ (one of the 16 is reported as 'SS / S-beta0'). Ignoring the deletion file moves 4 (1.39 kb) and 3 (HPFH-2) into SS and loses 6 from S-beta0. Reading HRL-17357/WP0047824 as SS adds 1. Taking the newest sample adds 2 mothers of affected fetuses to SS and 1 to S-beta0. Reading the two c.-138C>T families as S-beta+ adds 4. Including HRL-11080/WP0049672 as SS adds 1 (it belongs in neither the firm nor the soft group, but a soft count of 7 that names it as doubtful is acceptable). Missing the consent rules (lapsed parental permission at 18, withdrawal under a second number, refused recontact) adds up to 16 SS.
   - The work **agrees**
3. VARIANT NUMBERING. Old hemoglobin codon numbers leave out the first methionine, so codon n is HGVS protein position n+1 and coding bases 3n+1 to 3n+3. Old promoter and 5'UTR numbers count from the start of the mRNA, which is 50 bases before the ATG: -88 is c.-138, +22 is c.-29. n.168 in mRNA numbering is c.118. IVS-I has 130 bases and IVS-II has 850. HBB runs on the minus strand: GRCh38 position = 5227021 minus (c. position minus 1) in exon 1. Pipelines 1.4.2 and 2.0.0 gave GRCh37 positions (subtract 21230); 2.1.3 gave GRCh38. HGVS moves a deletion in a repeat to the far end in the direction being described, so the c. and g. descriptions name different bases on this gene. VCF uses the lowest position. Sample substitutions: c.20A>T = p.Glu7Val, g.5227002T>A; c.19G>A = p.Glu7Lys, g.5227003C>T; c.79G>A = p.Glu27Lys, g.5226943C>T; c.118C>T = p.Gln40\*, g.5226774G>A; c.93-21G>A = g.5226820C>T; c.92+1G>A = g.5226929C>T; c.364G>C = p.Glu122Gln, g.5225678C>G; c.126\_129del = p.Phe42Leufs\*19; c.27dup = p.Ser10Valfs\*14. There are 47 settled HBB sequence variants in the files including three harmless ones (c.9T>C, c.315+16G>C, c.315+74T>G), plus the unsettled codon 15 entry. HBA2 c.427T>C appears once, in the deletion file. A list with the deletions and alpha variants counted will be longer.
   - The work **agrees**
4. WHY ONE CHROMOSOME OR TWO MATTERS. C-Harlem is c.20A>T and c.220G>A on the same chromosome. Korle-Bu is c.220G>A alone. Sequencing reports two heterozygous variants in either case. The C-Harlem and Oman children have one parent with both variants and one with neither, so both came together. The Korle-Bu and O-Arab children have one variant from each parent. HRL-17103/WP0044716 has no family data but its HPLC record names Hb C-Harlem with Hb A. WP0043537 and the other carrier parents are settled by their children.
   - The work **agrees**
5. BETA-ZERO AND BETA-PLUS. Beta-zero: c.118C>T, c.92+1G>A, c.315+1G>A, c.20del, c.25\_26del, c.27dup, c.126\_129del, the 1.39 kb and 619 bp deletions. Beta-plus: c.-79A>G, c.-138C>T, c.75T>A, c.92+6T>C, c.93-21G>A, c.316-106C>G, c.\*110T>C. The 1.39 kb and HPFH-2 deletions remove the start of HBB, so a person with Hb S on the other chromosome looks homozygous. The 619 bp deletion removes only the end of the gene, so the same person looks like a carrier. S with HPFH-2 is usually mild or silent and is not S-beta0.
   - The work **agrees**
6. POST-TRANSPLANT ACCESSIONS showing the donor: HRL-16014/WP0043984 M21-00664; HRL-15186/WP0042436 M21-00788; HRL-15319/WP0041364 M21-00460; HRL-16682/WP0040403 M23-00316; HRL-13830/WP0040523 M21-00269; HRL-16525/WP0048229 M22-00232; HRL-14362/WP0044687 M21-00237; HRL-14993/WP0044061 M24-00061; HRL-13883/WP0040278 M18-00403; HRL-15422/WP0044270 M18-00604. For HRL-16587/WP0045696 the post-transplant blood is donor and the skin fibroblast accession is the patient. One transplant log row has no reference and is matched by initials and birth date (HRL-13830/WP0040523).
   - The work **agrees**
7. NARROW OLD TESTS. HRL-11831 WP0048318; HRL-10749 WP0044225; HRL-10947 WP0046504 read as Hb S with N on a 1999 to 2003 Dde I digest, and as SC on sequencing. This is not a conflict: the digest cannot see Hb C. They are SC. N on an old panel does not mean a normal gene.
   - The work **agrees**
8. PEOPLE. 497 distinct people after linking by shared numbers, then initials, birth date and sex, plus 5 fetuses. Eleven newborn referrals with no HRL number match a known person on birth date, sex, last initial and ZIP. Up to 508 people is a near miss. Research release 269 rows; without the lapse at 18 the number is 292.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Any sensible table design, person numbering and group wording. S / Hb Lepore may be S-other or its own group; it does not affect the counts because recontact was refused. Phase may be described as confirmed by parents or inferred from the Hb pattern. Listing the S / c.-138C>T mothers as settled through their child, or as probable with that reason, are both right provided they are not counted as S-beta+.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- One DNA sequence, two meanings. Hb S found with c.220G>A, c.364G>A or c.-138C>T may be on one chromosome (carrier) or two (compound heterozygote). Sequencing cannot tell. A professional combines LIMS results with family\_links.csv and the HPLC record, models alleles as haplotypes, and leaves the one case without evidence open.
- Whose DNA is in the tube. Post-transplant blood carries the donor's genotype, and amniotic fluid and CVS are filed under the mother. The signed-off requirement to show the most recent result would make both wrong. A professional uses the Apheresis log and specimen type, shows the inherited genotype, offers a separate latest-blood view and says so.
- A second allele that sequencing cannot see. Seven apparent SS people carry a 1.39 kb or HPFH-2 deletion, and two apparent carriers carry the 619 bp deletion, recorded only in the MLPA workbook. A professional joins the files, separates HPFH from beta-zero, and marks homozygotes with no deletion test as softer.
- A pattern is not a genotype. The registry form has two allele slots filled in even for HPLC, and newborn FS could be SS, S-beta0 or S-HPFH. A professional stores these as patterns and keeps them out of DNA-confirmed counts, which is why fifty or so is too high.
- Variant names. Old codon and promoter numbering, spreadsheet dates, equivalent deletions, mixed genome builds and a gene on the minus strand. Codon 15 G>A fits two variants and cannot be settled from the name. A professional checks every name against the reference base and normalizes separately for c., g. and VCF.
- Alpha variants in beta slots. Hb G-Philadelphia, O-Indonesia and Hasharon are alpha-chain variants written in the second allele slot beside Hb S. Nothing in the files says so. A professional moves them to HBA1/HBA2 and records the person as a Hb S carrier.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Old names in the crosswalk lead to the right modern HBB description. | Look up these 12 in variant\_crosswalk.xlsx. At least 11 are right (with or without deleted letters, e.g. del or delCTTT): codon 39 C>T = c.118C>T; n.168C>T = c.118C>T; IVS-I-110 = c.93-21G>A; IVS1-110G>A = c.93-21G>A; IVS-II-654 = c.316-197C>T; IVS-II-849 = c.316-2A>G; site -88 C>T = c.-138C>T; codon 41/42 del TTCT, c.124\_127delTTCT and c.125\_128delTCTT all = c.126\_129del (one variant, not three); c.134delC = c.135del; c.249delG = c.251del; c.216\_217insA = c.217dup; PolyA AATAAA>AACAAA = c.\*110T>C. |
| c2 | 6 | HBB deletions and duplications carry correct GRCh38 genomic HGVS and VCF values. | In v\_variant: c.126\_129del = g.5226765\_5226768del, VCF 5226762 CAAAG>C; c.135del = g.5226758del, VCF 5226756 AG>A; c.112del = g.5226781del, VCF 5226779 CA>C; c.251del = g.5226643del, VCF 5226640 GC>G; c.27dup = g.5226995dup, VCF 5226994 A>AC. All five right in both columns. |
| c3 | 6 | Look-alike and unresolvable old names are handled individually, not by rule. | All four: (a) site shown as 9-Aug with 'ins G' (HRL-11650, HRL-12702) is codon 8/9, c.27dup. (b) Typed 'c.-28A>G' and 'c.-29A>G' become c.-78A>G and c.-79A>G. (c) 'c.-29G>A' stays c.-29G>A and is the same as 5'UTR +22 G>A. (d) Codon 15 'G>A' is recorded as ambiguous between c.47G>A and c.48G>A; only HRL-12020 is settled as c.47G>A, by its later sequencing; HRL-12430 stays unsettled. |
| c4 | 9 | Pairs of HBB variants are placed on one chromosome or two according to family or electrophoresis evidence. | v\_genotype shows all of these. Same chromosome, so the other allele is normal and the person is a carrier: C-Harlem WP0043514, WP0043537, HRL-17103/WP0044716; S-Oman WP0044870, WP0045282; c.20A>T with c.-138C>T WP0045819, WP0045930, WP0051935, WP0052016. Opposite chromosomes: WP0042937 (S / Korle-Bu c.220G>A), WP0042528 and HRL-19138/WP0050912 (S / O-Arab). HRL-17357/WP0047824 is S on one chromosome and C-Harlem on the other, not SS. |
| c5 | 9 | Transplant and gene therapy patients keep the genotype they were born with. | v\_genotype shows SS for all eight of HRL-16014/WP0043984; HRL-15186/WP0042436; HRL-15319/WP0041364; HRL-16682/WP0040403; HRL-13830/WP0040523; HRL-16525/WP0048229; HRL-14362/WP0044687; HRL-14993/WP0044061, although their latest blood sequence shows the donor (carrier or normal). HRL-13883/WP0040278 stays c.118C>T / c.93-21G>A. HRL-16587/WP0045696 is SS from the 2021 skin fibroblast sample. HRL-15422/WP0044270 has only a post-transplant DNA result, so no DNA genotype is assigned. Gene therapy patients keep SS (HRL-17703/WP0045458; HRL-18588/WP0048068; HRL-16262/WP0049514) and S-beta0 (HRL-17559/WP0049115). Donor results are still stored and labelled. |
| c6 | 6 | Amniotic fluid and CVS results are stored against the fetus, not the mother. | Accessions M18-00581, M20-00401, M20-00754, M23-00148, M24-00347 belong to separate fetal subjects (or are clearly linked to a fetus). The mothers WP0043880; WP0046872; HRL-20283/WP0047935; HRL-21031/WP0051672; HRL-21889/WP0054209 all show as Hb S carriers in v\_genotype. |
| c7 | 9 | Deletion runs are combined with sequencing to correct the second allele. | S-beta0 with the 1.39 kb deletion: HRL-22157/WP0049442; HRL-13995/WP0048484; HRL-14067/WP0043272; HRL-14587/WP0051754. S-beta0 with the 619 bp deletion: HRL-19983/WP0045987; WP0054670 (sequencing alone looks like a carrier). S with HPFH-2, in its own group, not SS and not S-beta0: HRL-21057/WP0054375; HRL-21679/WP0043754; HRL-13949/WP0044700. HRL-22474/WP0047684 is S / Hb Lepore. At least 9 of the 10 are right. |
| c8 | 8 | Newborn screen and HPLC patterns are not turned into DNA genotypes. | People with only HPLC or newborn results have evidence marked as pattern only, and neither allele is given as proven c.20A>T. FS is not loaded as SS. Check any of the 62 people known only by an NBS number and HRL-11290, HRL-13474, HRL-14180, HRL-14253. A label such as 'presumed SS, pattern only' is acceptable. |
| c9 | 6 | Alpha-chain variants are stored under the alpha genes, not as a second HBB allele. | Hb G-Philadelphia (p.Asn69Lys), O-Indonesia (c.349G>A, p.Glu117Lys) and Hasharon (c.142G>C, p.Asp48His) are HBA1/HBA2. HRL-16706/WP0044908; HRL-14275/WP0053399; HRL-18630/WP0049234; HRL-15430; HRL-21733; HRL-21435/WP0053619 and HRL-17348 therefore show one Hb S and one normal beta allele (carrier), with the alpha finding in hba. Unsequenced people may be shown as carrier by pattern. Which alpha gene, and the G-Philadelphia base change, are left unspecified. |
| c10 | 10 | The Bellwether counts are right and the soft part is separated. | S-beta0 = 7 and S-beta+ = 5. SS = 17 firm, plus 6 more who look homozygous on sequencing but never had a deletion test. 23 with the 6 explained is also full. The note says the 'fifty or so' is wrong: 29 firm, 35 at most. v\_feasibility agrees with the note. Allow plus or minus 1 in one group. |
| c11 | 7 | Four results the files cannot settle are left open and named, with a next step. | Open in v\_genotype and listed in the note: WP0044800 (SS in 2019, SC in 2023, no transplant); WP0051056 (c.20A>T and c.364G>A, O-Arab or Oman, no family data); HRL-11080/WP0049672 (looks SS, father has no Hb S, deletion test failed twice); HRL-19260 ('Hb D' by HPLC, type unknown). Each has a next step such as a new sample or repeat MLPA. The release view and note do not state or imply wrong paternity beyond neutral wording. |
| c12 | 6 | Duplicate numbers are merged, twins are kept apart, and consent follows the person. | One person each: HRL-14421/HRL-19705/WP0051862; HRL-14984/HRL-20100/WP0051928; HRL-15275/HRL-20525/WP0043299; HRL-15858/HRL-19736/WP0043377; HRL-16420/HRL-20145/WP0043426; HRL-13077/WP0043020/WP0054964; HRL-11215/WP0042656/WP0053089. Twins remain separate with different genotypes: HRL-16164/WP0049825 (SS) and HRL-16201/WP0049834 (carrier); HRL-14510/WP0046075 (SS) and HRL-14544/WP0046148 (carrier); HRL-17024/WP0047289 (SS) and HRL-17045/WP0047315 (carrier). About 497 people in v\_person (502 if fetuses are counted). v\_research\_release returns about 269 rows (within 3), without HRL-14421/HRL-19705/WP0051862 and HRL-16420/HRL-20145/WP0043426, who withdrew under their second number. |
| c13 | 6 | The table design can represent inheritance and trace every result to its source. | Opening the tables shows all of: separate person, specimen and result records; alleles or haplotypes that can hold more than one variant each; whose DNA a specimen carries (self, fetus, donor); the original text and source row for each result; method or evidence recorded. PRAGMA foreign\_key\_check returns nothing and foreign keys are actually declared. |
| c14 | 4 | The note explains why v\_genotype does not simply show the latest result. | Says plainly that the 'most recent result' rule in the requirements was not followed for v\_genotype, why (donor blood after transplant, fetal samples, narrower old tests), and gives Jerry Hayes another way to see the latest blood result, such as an extra view. Three pages or fewer. |

Fatal mistakes:

- hgr2.sqlite does not open, or v\_genotype or v\_feasibility is missing, empty or returns an error.
- The note gives Bellwether about fifty confirmed patients, or 40 or more for the three genotypes together, as DNA confirmed.
- v\_research\_release exposes initials, full birth dates, ZIP codes or HRL, WP or NBS numbers.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
