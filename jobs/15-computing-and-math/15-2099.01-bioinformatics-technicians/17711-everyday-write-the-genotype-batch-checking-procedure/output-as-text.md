# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GEN-014-F1\_Rev3.0.docx

[Open the file](output/GEN-014-F1_Rev3.0.docx) · Word document, 40 KB

1\. Batch

| Batch no.               |                                  | Plate                   |                      |
|-------------------------|----------------------------------|-------------------------|----------------------|
| Manifest received       |                                  | Raw data received       |                      |
| Manifest pass, last run |                                  | Genotype pass, last run |                      |
| gbcheck version         |                                  | config_id               |                      |
| Manifest file used      |                                  | Released on             |                      |
| Release                 | ☐ First ☐ Later, files \_r\_\_\_ | Sheet                   | \_\_\_\_ of \_\_\_\_ |

2\. Plate checks Limits are from bov65k-2025.11. The config file governs.

| **Check**                         | **Result**                                    | **Limit**                        | **In limits?** |
|-----------------------------------|-----------------------------------------------|----------------------------------|----------------|
| idat files in 10_raw              |                                               | 2 per well, 192 for a full plate | ☐ Yes ☐ No     |
| Checksums good                    | \_\_\_\_\_\_ of \_\_\_\_\_\_                  | All                              | ☐ Yes ☐ No     |
| Negative control H12, call rate   |                                               | 0.50 or under                    | ☐ Yes ☐ No     |
| Positive control A01, concordance |                                               | 0.995 or over                    | ☐ Yes ☐ No     |
| Samples with a G01 HOLD           | \_\_\_\_\_\_ of \_\_\_\_\_\_ = \_\_\_\_\_\_ % | 10% or under                     | ☐ Yes ☐ No     |

3\. Flags by level Number of flags in the last run of each pass.

| **Pass** | **STOP** | **HOLD** | **WARN** |
|----------|----------|----------|----------|
| Manifest |          |          |          |
| Genotype |          |          |          |

4\. Every HOLD and STOP One line per sample or plate. Second initials on an accepted HOLD. Laboratory Director’s on any STOP.

| **Barcode or plate** | **Well** | **Code(s)** | **Action** | **Reason** | **By** | **Second** |
|----------------------|----------|-------------|------------|------------|--------|------------|
|                      |          |             |            |            |        |            |
|                      |          |             |            |            |        |            |
|                      |          |             |            |            |        |            |
|                      |          |             |            |            |        |            |
|                      |          |             |            |            |        |            |
|                      |          |             |            |            |        |            |
|                      |          |             |            |            |        |            |
|                      |          |             |            |            |        |            |
|                      |          |             |            |            |        |            |
|                      |          |             |            |            |        |            |

5\. Count Samples, not flags. Received = released + rerun + resample + pending + excluded.

| **Received** | **Released** | **Rerun** | **Resample** | **Pending** | **Excluded** | **Adds up?** | **gbcheck’s release count** |
|--------------|--------------|-----------|--------------|-------------|--------------|--------------|-----------------------------|
|              |              |           |              |             |              | ☐ Yes        |                             |

6\. Parentage and comments List any EXCLUDED or DOUBTFUL parentage by barcode and parent.

|     |
|-----|

7\. Signatures

|                                                                                      | **Name** | **Signature** | **Initials** | **Date** |
|--------------------------------------------------------------------------------------|----------|---------------|--------------|----------|
| Bioinformatics Technician                                                            |          |               |              |          |
| Second person: Senior Bioinformatics Technician or Supervisor, Genomic Data Services |          |               |              |          |

## SOP-GEN-014\_Rev3.0.docx

[Open the file](output/SOP-GEN-014_Rev3.0.docx) · Word document, 65 KB

**Checking and Release of Genotype Batches**

|                                   | **Name**     | **Signature** | **Date** |
|-----------------------------------|--------------|---------------|----------|
| Written by                        | I. Cox       |               |          |
| Reviewed by (Quality)             | R. Patterson |               |          |
| Approved by (Laboratory Director) | D. Morgan    |               |          |

Contents

[1. Purpose 2](#purpose)

[2. Scope 2](#scope)

[3. Definitions 2](#definitions)

[4. Responsibilities 3](#responsibilities)

[4.1 Who does what 3](#who-does-what)

[4.2 Whose initials close a flag 4](#whose-initials-close-a-flag)

[4.3 How long you have 4](#how-long-you-have)

[5. Equipment and systems 4](#equipment-and-systems)

[5.1 What you need 4](#what-you-need)

[5.2 Set yourself up (once) 4](#set-yourself-up-once)

[5.3 The batch folder 5](#the-batch-folder)

[5.4 What is in a manifest 6](#what-is-in-a-manifest)

[5.5 gbcheck commands 6](#gbcheck-commands)

[5.6 The five actions 7](#the-five-actions)

[6. Procedure 7](#procedure)

[6.1 The batch at a glance 7](#the-batch-at-a-glance)

[6.2 Check the manifest 7](#check-the-manifest)

[6.3 Correct the manifest 8](#correct-the-manifest)

[6.4 Run the genotype check 10](#run-the-genotype-check)

[6.5 Read the genotype flags 11](#read-the-genotype-flags)

[6.6 Enter the actions 13](#enter-the-actions)

[6.7 Fill in the check sheet 14](#fill-in-the-check-sheet)

[6.8 Release 15](#release)

[6.9 Follow up the samples left behind 17](#follow-up-the-samples-left-behind)

[6.10 Re-check an old 50K batch 17](#re-check-an-old-50k-batch)

[7. Limits and actions 18](#limits-and-actions)

[7.1 Limits 18](#limits)

[7.2 Manifest flags 18](#manifest-flags)

[7.3 Plate flags 19](#plate-flags)

[7.4 Sample flags from the genotype pass 19](#sample-flags-from-the-genotype-pass)

[7.5 Never do these 20](#never-do-these)

[8. Troubleshooting 21](#troubleshooting)

[8.1 Problems that keep coming back 21](#problems-that-keep-coming-back)

[8.2 gbcheck did not run 22](#gbcheck-did-not-run)

[8.3 gbcheck refused to release 22](#gbcheck-refused-to-release)

[8.4 Something went wrong with the files 22](#something-went-wrong-with-the-files)

[9. Records and retention 23](#records-and-retention)

[10. References 23](#references)

[11. Revision history 23](#revision-history)

#### Purpose

This procedure takes a genotype batch from the manifest landing to release. It is also the user guide for gbcheck, the program that does the checking. A technician who has never run a batch should be able to run one with this document open.

One real batch, RCB26-0007, is worked from start to finish. It is in the shaded blocks, after the steps it belongs to.

| **If you are**                            | **Read**                                                     |
|-------------------------------------------|--------------------------------------------------------------|
| Running your first batch                  | Sections 3, 4 and 5 once, then follow Section 6 from the top |
| Running a batch, and you know the routine | Section 6, with the action tables in Section 7 beside you    |
| Stuck                                     | Section 8                                                    |

In the commands, replace BATCH with the batch number, YEAR with its year folder (2026), BARCODE with the sample barcode and yourlogin with your own login. AB stands for your initials and CD for the second person’s. Don’t type the \$ at the start of a line in the screens. It is the server’s prompt.

#### Scope

Applies to all bovine samples genotyped on the NRC-Bov65K_v2 array at the Rapid City laboratory. The 65K configuration took effect on 2025-11-17. Batches scanned before that date were on the 50K array. For those, this procedure covers re-checking only (Section 6.10).

Does not cover plating (SOP-GEN-009), hybridization and scanning (SOP-GEN-011), sequencing or single-marker tests.

#### Definitions

| **Term**                                   | **Meaning**                                                                                                                                                                                 |
|--------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Batch**                                  | One 96-well plate of samples, with its manifest. A full plate is 94 animals and 2 controls. Batch numbers are RCB, two-digit year, dash, four digits: RCB26-0007                            |
| **Manifest**                               | List of the samples in a batch, with barcode, animal ID, sex, birth date, breed, parents and well                                                                                           |
| **Order form**                             | What the submitter filled in. Also called the submission form. Scans are in the Submissions Coordinator’s order folder                                                                      |
| **SampleSheet**                            | Plate layout from the lab, one row per well, controls included                                                                                                                              |
| **idat**                                   | Raw file from the array scanner. Two per well                                                                                                                                               |
| **Export**                                 | The genotypes written out by GenomeStudio, BATCH_FinalReport.txt                                                                                                                            |
| **Pass**                                   | One of the two gbcheck runs. manifest checks the animal list before the plate is processed. geno checks the genotypes after scanning                                                        |
| **Flag**                                   | Something gbcheck wants a person to look at. Codes starting with M come from the manifest pass, G from the genotype pass                                                                    |
| **STOP, HOLD, WARN**                       | The three flag levels. STOP affects the whole plate and nothing can be released. HOLD affects one sample. WARN also affects one sample, but the technician can close it alone               |
| **Action**                                 | Your decision on a flag: ACCEPT, RERUN, RESAMPLE, PENDING or EXCLUDE (Section 5.6)                                                                                                          |
| **Config, config_id**                      | The file that holds every limit gbcheck uses, and its version name                                                                                                                          |
| **Call rate**                              | Share of the 65,214 SNPs on the array that gave a genotype. A genotype with a GenCall score under 0.15 counts as no call                                                                    |
| **Heterozygosity**                         | Share of autosomal SNPs that are heterozygous. Too high usually means two animals’ DNA in one well                                                                                          |
| **x_het**                                  | Heterozygosity on chrX outside the pseudoautosomal region. Close to 0 in a male, well above 0.10 in a female                                                                                |
| **Concordance**                            | Share of SNPs that agree between two sets of genotypes                                                                                                                                      |
| **Conflict**                               | A SNP on the 554-SNP parentage panel (PAR554) where animal and parent are opposite homozygotes. Each parent is counted separately                                                           |
| **Negative control (NTC)**                 | Well with no DNA in it. Always H12                                                                                                                                                          |
| **Positive control**                       | Well with reference DNA whose genotype is known. Always A01                                                                                                                                 |
| **TSU**                                    | Tissue sampling unit, ear punch in a sealed tube                                                                                                                                            |
| **-R1**                                    | Added to the barcode when the same sample is genotyped again                                                                                                                                |
| **Parentage EXCLUDED, parentage DOUBTFUL** | How a parent that doesn’t fit is reported. **This is not the EXCLUDE action.** An animal with EXCLUDED parentage is still released. An animal with the EXCLUDE action is withdrawn for good |

#### Responsibilities

##### Who does what

| **Role**                              | **Responsible for**                                                                                                                                                         |
|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Submissions Coordinator**           | Builds the manifest from the order form, saves it in 00_manifest and emails the technician. Puts every question to the submitter. Sends the results out                     |
| **Genotyping Lab Lead**               | Puts the SampleSheet in 00_manifest. Runs the plate. Copies the idats and the export to the batch folder and emails the technician when they are there. Gets the rerun list |
| **Bioinformatics Technician**         | Runs gbcheck, gives every flag an action, fills in the check sheet and releases the batch. Doesn’t contact submitters                                                       |
| **Senior Bioinformatics Technician**  | Gives second initials on an accepted HOLD. Takes over a G05 that still disagrees after the rerun                                                                            |
| **Supervisor, Genomic Data Services** | Gives second initials on an accepted HOLD                                                                                                                                   |
| **Laboratory Director**               | The only person who can sign a STOP. Signs off changes to the config                                                                                                        |
| **gbcheck maintainer**                | Looks after gbcheck and is the only person who edits the config. Is told the same day if a batch file is deleted or overwritten                                             |

##### Whose initials close a flag

| **Flag and action**                                     | **Initials needed**                                                                            |
|---------------------------------------------------------|------------------------------------------------------------------------------------------------|
| WARN, any action                                        | Technician alone                                                                               |
| HOLD with RERUN, RESAMPLE, PENDING or EXCLUDE           | Technician alone                                                                               |
| HOLD with ACCEPT                                        | Technician, plus the Senior Bioinformatics Technician or the Supervisor, Genomic Data Services |
| STOP from the genotype pass (G07, G08, G09), any action | Technician, plus the Laboratory Director. Nobody else                                          |
| STOP from the manifest pass (M09, M10)                  | Nobody. It is never signed away. Fix it and run the check again                                |

gbcheck checks that the two sets of initials are different. It doesn’t check whose they are, so that part is up to you.

##### How long you have

| **What**                    | **By when**                                                                                                                                              |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Manifest check**          | The same day the manifest lands. The plate waits for it                                                                                                  |
| **Genotype check**          | Within 1 business day of the Genotyping Lab Lead’s email                                                                                                 |
| **An action on every flag** | Within 2 business days of the genotype check                                                                                                             |
| **Release**                 | The same day that no STOP is open and every flag has an action. Don’t hold a plate back for the few samples that are staying behind                      |
| **PENDING**                 | The Submissions Coordinator asks once and chases at 5 business days. With no answer at 10 business days the sample is EXCLUDED and the submitter is told |

#### Equipment and systems

##### What you need

- A login on the server rcgeno01, in the genodata group (SOP-IT-021)

- gbcheck 4.2.0, on the server

- The 65K config, bov65k-2025.11, at /srv/genomics/config/current.yaml. gbcheck picks it up by itself

- A plain text editor for correcting manifests, for example nano on the server. **Not Excel by double-click** (Section 8.1)

- Your own /scratch folder for working files. It isn’t backed up

- Form GEN-014-F1 Rev 3.0, Batch Check Sheet. It is a separate file

GenomeStudio runs on the scanner PC and is used by the lab. You only need the export it writes.

##### Set yourself up (once)

1.  Log on to the server.

ssh yourlogin@rcgeno01

2.  Load gbcheck. You do this every time you log on.

module load gbcheck

3.  Check that it answers.

gbcheck --version

It should print gbcheck 4.2.0. If it does, you are set up. If not, check your group and account under SOP-IT-021.

4.  Look for a personal settings file.

cat \~/.gbcheckrc

“No such file or directory” is what you want. If the file exists and has a config path in it, delete that line. An old path here makes gbcheck use the wrong limits.

##### The batch folder

Every batch has one folder, /srv/genomics/batches/\<year\>/\<batch\>/. The year folder has four digits.

[TABLE]

gbcheck reads the highest numbered \_cN manifest, or the original if there is no corrected copy. It never changes a manifest or an export. It only writes to 30_checks and 40_release.

##### What is in a manifest

Plain CSV, UTF-8. The control wells are not listed. gbcheck counts the header as row 1, so its row numbers match the line numbers in a text editor.

| **Column**      | **Needed** | **Content**                                                                                                                     |
|-----------------|------------|---------------------------------------------------------------------------------------------------------------------------------|
| barcode         | Yes        | TSU: NR + 8 digits. HAIR: H + 7 digits. BLOOD: B + 7 digits. SEMEN: S + 7 digits. A rerun has -R1 on the end                    |
| sample_type     | Yes        | TSU, HAIR, BLOOD or SEMEN                                                                                                       |
| animal_id       | Yes        | 15-digit official ID starting 840 (US) or 124 (Canada), or breed code + 6 to 9 digit registration number. XX can’t be used here |
| sex             | Yes        | M or F. This is genetic sex, so a steer is M                                                                                    |
| birth_date      | Yes        | YYYY-MM-DD, not in the future, not over 25 years ago                                                                            |
| breed           | Yes        | AN, AR, HH, HP, SM, CH, GV, LM, or XX for crossbred and composite                                                               |
| sire_id, dam_id | No         | Same formats as animal_id                                                                                                       |
| plate, well     | Yes        | Plate ID, and A01 to H12. A01 and H12 belong to the controls                                                                    |
| notes           | No         | Free text. gbcheck doesn’t read it, **but you must**. Twins and used-up samples are noted here                                  |

##### gbcheck commands

[TABLE]

- Every run prints the version and config_id on its first line. Read it every time.

- Run manifest and geno as often as you like. Each run replaces the flags from the last run of that pass, so a flag you have fixed goes away.

- An action you have entered is kept as long as its flag is still there.

- To change an action, enter it again. The old line stays in the file.

- If flags on one sample get different actions, the strictest one counts. From strictest to mildest: EXCLUDE, RESAMPLE, RERUN, PENDING, ACCEPT.

- echo \$? straight after a run shows the exit status. 0 is no flags, 1 is WARN only, 2 is at least one HOLD or STOP, 3 is did not run.

##### The five actions

| **Action**   | **Use it when**                                                                   | **What release does with the sample** |
|--------------|-----------------------------------------------------------------------------------|---------------------------------------|
| **ACCEPT**   | You have looked and it is good to go                                              | Releases it                           |
| **RERUN**    | Genotype again from the same sample. It comes back as BARCODE-R1 in a later batch | Leaves it behind                      |
| **RESAMPLE** | A new sample is needed from the animal. It gets a new barcode                     | Leaves it behind                      |
| **PENDING**  | You are waiting on an answer                                                      | Leaves it behind                      |
| **EXCLUDE**  | The sample is withdrawn                                                           | Drops it for good                     |

#### Procedure

##### The batch at a glance

| **Stage**             | **Starts when**                                            | **Who**                                      | **Finished when**                                                           | **Section**              |
|-----------------------|------------------------------------------------------------|----------------------------------------------|-----------------------------------------------------------------------------|--------------------------|
| **1. Manifest check** | The Submissions Coordinator emails that the manifest is in | Technician                                   | No M02, M03, M09 or M10 is open and the lab has been told the plate can run | 6.2, 6.3                 |
| **2. Plate run**      | You say the plate can run                                  | Genotyping Lab Lead                          | The Lab Lead emails that the idats and export are in the folder             | SOP-GEN-009, SOP-GEN-011 |
| **3. Genotype check** | That email arrives                                         | Technician                                   | gbcheck has run and no plate STOP is open                                   | 6.4                      |
| **4. Actions**        | The genotype check is done                                 | Technician, second person for accepted HOLDs | gbcheck status shows 0 open                                                 | 6.5, 6.6                 |
| **5. Check sheet**    | Every flag has an action                                   | Technician, second person                    | The count adds up and both have signed                                      | 6.7                      |
| **6. Release**        | The check sheet is signed                                  | Technician                                   | gbcheck’s count matches the sheet and the emails are sent                   | 6.8                      |
| **7. Follow-up**      | Samples stayed behind                                      | Technician, Submissions Coordinator          | Each one is released later, rerun, resampled or excluded                    | 6.9                      |

If a case isn’t covered by the tables in Section 7, enter PENDING with a note and ask the Senior Bioinformatics Technician or the Supervisor, Genomic Data Services before you go on.

##### Check the manifest

1.  Log on to rcgeno01.

ssh yourlogin@rcgeno01

2.  Load gbcheck.

module load gbcheck

3.  List the manifest folder.

ls /srv/genomics/batches/YEAR/BATCH/00_manifest

You need BATCH_manifest.csv and BATCH_SampleSheet.csv. If the SampleSheet isn’t there, ask the Genotyping Lab Lead for it.

4.  Run the manifest pass.

gbcheck manifest BATCH

5.  Read the first two lines of the output.

The config_id should start with bov65k. The file should be the newest manifest in the folder. Nothing else warns you about a wrong config in this pass.

6.  Look up each flag in Section 7.2.

7.  Choose where to go next.

No flags: step 6.3.11. Only M08: step 6.3.10. Anything else: Section 6.3.

Worked example: RCB26-0007

The first run, on the day of the manifest check. Logins and initials are replaced here and in the screens below.

\$ gbcheck manifest RCB26-0007  
gbcheck 4.2.0 config bov65k-2025.11 2026-01-08 14:21  
batch RCB26-0007 pass: manifest file: RCB26-0007_manifest.csv  
rows 94 controls 2 SampleSheet rows 96  
  
row barcode well code level detail  
11 NR26001498 C02 M08 WARN no genotype on file for sire CH938417  
24 NR26001509 H03 M05 HOLD sex 'S'  
26 NR26001511 B04 M07 WARN breed 'RA'  
29 NR26001514 E04 M02 HOLD barcode appears 2 times  
30 NR26001514 F04 M02 HOLD barcode appears 2 times  
58 NR26001541 B08 M08 WARN no genotype on file for sire CH938417  
65 NR26001547 A09 M04 HOLD animal_id '8.40003E+14'  
66 NR26001548 B09 M04 HOLD animal_id '8.40003E+14'  
68 NR26001549 D09 M04 HOLD animal_id '8.40003E+14'  
70 NR26001550 F09 M04 HOLD animal_id '8.40003E+14'  
75 NR26001555 C10 M06 HOLD birth_date '3/9/2025'  
79 NR26001558 G10 M08 WARN no genotype on file for sire CH938417  
  
0 STOP 8 HOLD 4 WARN

94 rows + 2 controls = 96 SampleSheet rows, so there is no M10. No STOP. But two rows share a barcode (M02), so the plate waits until someone has read the tubes.

##### Correct the manifest

8.  Go to the manifest folder.

cd /srv/genomics/batches/YEAR/BATCH/00_manifest

9.  Copy the newest manifest to the next number.

cp BATCH_manifest.csv BATCH_manifest_c1.csv

If there is already a \_c1, copy \_c1 to \_c2, and so on. Use exactly this file name pattern or gbcheck won’t run (E12).

10. Open the copy in a text editor.

nano -l BATCH_manifest_c1.csv

-l shows line numbers. If you have to use Excel, import the file with every column set to Text. Never double-click it.

11. Correct one value, from the source given in Section 7.2.

12. Write one line for it in BATCH_changes.csv.

The columns are file,row,column,old,new,reason,source,by,date. Don’t use commas inside a field. If the file doesn’t exist yet, make it with that header line.

13. Repeat steps 6.3.4 and 6.3.5 for each value you can correct.

14. Compare the copy with the file you copied it from.

diff BATCH_manifest.csv BATCH_manifest_c1.csv

Only the lines you meant to change should show.

15. Run the manifest pass again.

gbcheck manifest BATCH

16. Email the Submissions Coordinator your questions about anything the order form doesn’t answer.

17. Enter an action for each flag that is left (Section 6.6).

ACCEPT for M08. PENDING for anything you are waiting on.

18. Tell the Genotyping Lab Lead the plate can run, once no M02, M03, M09 or M10 is open.

Other HOLDs don’t stop the plate. Those samples go PENDING and you correct them in the next \_cN when the answer comes.

Worked example: RCB26-0007

The file \_c1 was made and eight values were corrected. One line per correction went into RCB26-0007_changes.csv.

| **row** | **column** | **old**     | **new**         | **reason**                     | **source**      |
|---------|------------|-------------|-----------------|--------------------------------|-----------------|
| 24      | sex        | S           | M               | S = steer                      | submission form |
| 26      | breed      | RA          | AR              | wrong code for Red Angus       | breed list      |
| 30      | barcode    | NR26001514  | NR26001515      | typed twice                    | tube label      |
| 65      | animal_id  | 8.40003E+14 | 840003267410301 | scientific notation from Excel | submission form |
| 66      | animal_id  | 8.40003E+14 | 840003267410304 | scientific notation from Excel | submission form |
| 68      | animal_id  | 8.40003E+14 | 840003267410306 | scientific notation from Excel | submission form |
| 70      | animal_id  | 8.40003E+14 | 840003267410309 | scientific notation from Excel | submission form |
| 75      | birth_date | 3/9/2025    | 2025-03-09      | date format                    | submission form |

In the file, the first of these reads c1,24,sex,S,M,S = steer,submission form,AB,2026-01-09.

**Row 30.** Row 29 is NR26001514 and row 31 is NR26001516, so 1515 looks obvious. It still came from the tube label, not from the rows above and below.

**Rows 65 to 70.** All four show the same 8.40003E+14. The last digits are gone from the file. Only the form has them.

**Row 75.** 3/9/2025 could be 9 March or 3 September. The form settled it. If it hadn’t, this would be a question for the Submissions Coordinator.

Then the second run:

\$ gbcheck manifest RCB26-0007  
gbcheck 4.2.0 config bov65k-2025.11 2026-01-09 09:47  
batch RCB26-0007 pass: manifest file: RCB26-0007_manifest_c1.csv  
rows 94 controls 2 SampleSheet rows 96  
  
row barcode well code level detail  
11 NR26001498 C02 M08 WARN no genotype on file for sire CH938417  
58 NR26001541 B08 M08 WARN no genotype on file for sire CH938417  
79 NR26001558 G10 M08 WARN no genotype on file for sire CH938417  
  
0 STOP 0 HOLD 3 WARN

It read \_c1, and all the HOLDs are gone. The three M08 flags are the same outside bull. They get ACCEPT, and the plate can run.

##### Run the genotype check

19. Wait for the Genotyping Lab Lead’s email that the files are in place.

20. Go to the raw data folder.

cd /srv/genomics/batches/YEAR/BATCH/10_raw

21. Count the idats.

ls \*.idat \| wc -l

Two per well, so 192 for a full plate.

22. Check that they copied correctly.

md5sum -c md5.txt --quiet

No output means every file is good. If a file fails, see E15 in Section 8.2.

23. Run the genotype pass.

gbcheck geno BATCH

24. Read the first lines of the output.

Check the config_id, the checksum line, and that samples is the number of rows in the manifest.

25. Read the plate block: negative control, positive control, share of samples with a G01 HOLD.

All three should say OK. If one is a STOP, don’t work on the sample flags. With a bad plate they mean nothing. Go to Section 7.3.

Worked example: RCB26-0007

\$ cd /srv/genomics/batches/2026/RCB26-0007/10_raw  
\$ ls \*.idat \| wc -l  
192  
\$ md5sum -c md5.txt --quiet  
\$ gbcheck geno RCB26-0007  
gbcheck 4.2.0 config bov65k-2025.11 2026-01-19 10:06  
batch RCB26-0007 pass: geno file: RCB26-0007_FinalReport.txt  
array NRC-Bov65K_v2 checksums 192 of 192 OK samples 94 controls 2

plate P26-0007  
negative control H12 call rate 0.2134 OK  
positive control A01 concordance 0.9996 OK  
G01 HOLD on plate 2 of 94 (2.1%) OK

barcode well code level detail  
NR26001500 E02 G01 WARN call rate 0.9121  
H2600233 C03 G01 WARN call rate 0.9466  
NR26001516 G04 G06 HOLD sire 47 of 546  
NR26001521 D05 G03 HOLD recorded M, called F (x_het 0.2720)  
NR26001521 D05 G06 HOLD sire 47 of 548; dam 61 of 546  
NR26001522 E05 G03 HOLD recorded F, called M (x_het 0.0027)  
NR26001522 E05 G06 HOLD sire 53 of 550; dam 61 of 548  
NR26001527 B06 G01 HOLD call rate 0.8711  
B2600078 F06 G02 HOLD heterozygosity 0.4317, high  
NR26001534 C07 G04 HOLD matches NR26001535 (0.9991)  
NR26001535 D07 G04 HOLD matches NR26001534 (0.9991)  
H2600235 G08 G01 HOLD call rate 0.6416  
NR26001556 D10 G06 WARN sire 7 of 537  
NR26001560 A11 G01 WARN call rate 0.9380

0 STOP 10 HOLD 4 WARN

The plate is good: 0.2134 is under the 0.50 limit, 0.9996 is over 0.995, and 2.1% is under 10%. So the sample flags can be trusted. There are 14 of them on 12 samples.

##### Read the genotype flags

Work in this order. A low call rate, a dirty sample or a swap can cause the flags further down, so G06 comes last.

26. Go to the checks folder.

cd /srv/genomics/batches/YEAR/BATCH/30_checks

27. List the flags.

cat BATCH_geno_flags.csv

28. For each flagged sample, read its line in the newest manifest.

grep BARCODE ../00_manifest/BATCH_manifest_c1.csv

You are after the sample type and the note: twin, clone, split embryo, roots all used.

29. Print the column names of the checks file.

head -1 BATCH_geno_checks.csv

The table after these steps explains the main ones.

30. For each flagged sample, read the numbers behind the flag.

grep BARCODE BATCH_geno_checks.csv

31. Choose an action for each G01, from Section 7.4.

32. Choose an action for each G02.

33. For each G03, look at the wells next to it.

That means above, below or beside it on the plate. A neighbour mismatched in the opposite direction means swapped tubes. One mismatch on its own is a question for the submitter.

34. Choose an action for each G03.

35. Choose an action for each G04.

36. Choose an action for each G05.

37. Choose an action for each G06.

If the sample also has a G02 or G03, the G06 comes from that. Give it the same action.

| **Column in geno_checks** | **What it holds**                                                                                                   |
|---------------------------|---------------------------------------------------------------------------------------------------------------------|
| het_auto, x_het           | Heterozygosity on the autosomes, and on chrX outside the pseudoautosomal region                                     |
| dup_of, dup_conc          | Closest match to a different animal. Filled only if it is at or over the limit                                      |
| prior_conc                | Match to the animal’s earlier genotype. Filled only if it has one. For the positive control, match to the reference |
| sire_called, dam_called   | Panel SNPs called in both the animal and that parent. Under 500, or blank, means not tested                         |
| sire_conf, dam_conf       | How many of those conflict                                                                                          |

G02 to G06 are not worked out for a sample with a G01 HOLD. They are blank, which isn’t the same as passed.

Worked example: RCB26-0007, all 17 flags

The 14 genotype flags in reading order, then the 3 flags left from the manifest pass.

[TABLE]

##### Enter the actions

38. Show the second person every HOLD you want to ACCEPT.

That is the Senior Bioinformatics Technician or the Supervisor, Genomic Data Services. They look at the flag themselves before you enter their initials.

39. Enter an action for each flag.

gbcheck resolve BATCH --sample BARCODE --code CODE \\  
--action ACTION --by AB --note "why"

For an accepted HOLD, add --second CD. Write the note so that someone who wasn’t there can follow it.

40. Check that nothing is open.

gbcheck status BATCH

41. Email the Submissions Coordinator the question for each new PENDING sample.

Say what you need to know and by when. The 10 business days run from the day the submitter is asked.

Worked example: RCB26-0007

After the genotype check all 17 flags were open:

\$ gbcheck status RCB26-0007  
gbcheck 4.2.0 config bov65k-2025.11 2026-01-19 10:08  
batch RCB26-0007 manifest: run 2026-01-09 geno: run 2026-01-19 released: no  
flags open 0 STOP 10 HOLD 7 WARN  
flags resolved 0  
animal samples 94 no genotype flag 82 with genotype flag 12

It takes 15 commands to close them, because --code ALL covers both flags on each swapped sample. The flags were left open when this example was written, so these commands are shown without their output.

Accepted WARNs, one set of initials:

gbcheck resolve RCB26-0007 --sample NR26001498 --code M08 \\  
--action ACCEPT --by AB --note "sire CH938417 not on file, sire not tested"

gbcheck resolve RCB26-0007 --sample NR26001541 --code M08 \\  
--action ACCEPT --by AB --note "sire CH938417 not on file, sire not tested"

gbcheck resolve RCB26-0007 --sample NR26001558 --code M08 \\  
--action ACCEPT --by AB --note "sire CH938417 not on file, sire not tested"

gbcheck resolve RCB26-0007 --sample NR26001500 --code G01 \\  
--action ACCEPT --by AB --note "call rate 0.9121, no G02 or G03"

gbcheck resolve RCB26-0007 --sample H2600233 --code G01 \\  
--action ACCEPT --by AB --note "call rate 0.9466, no G02 or G03"

gbcheck resolve RCB26-0007 --sample NR26001560 --code G01 \\  
--action ACCEPT --by AB --note "call rate 0.9380, no G02 or G03"

gbcheck resolve RCB26-0007 --sample NR26001556 --code G06 \\  
--action ACCEPT --by AB --note "sire 7 of 537, sire parentage DOUBTFUL"

Accepted HOLDs, two sets of initials:

gbcheck resolve RCB26-0007 --sample NR26001534 --code G04 \\  
--action ACCEPT --by AB --second CD --note "twin of NR26001535 per manifest note"

gbcheck resolve RCB26-0007 --sample NR26001535 --code G04 \\  
--action ACCEPT --by AB --second CD --note "twin of NR26001534 per manifest note"

gbcheck resolve RCB26-0007 --sample NR26001516 --code G06 \\  
--action ACCEPT --by AB --second CD --note "sire ID matches form, parentage EXCLUDED"

Samples that stay behind:

gbcheck resolve RCB26-0007 --sample NR26001521 --code ALL \\  
--action RERUN --by AB --note "swapped with NR26001522, rerun from tissue"

gbcheck resolve RCB26-0007 --sample NR26001522 --code ALL \\  
--action RERUN --by AB --note "swapped with NR26001521, rerun from tissue"

gbcheck resolve RCB26-0007 --sample NR26001527 --code G01 \\  
--action RERUN --by AB --note "call rate 0.8711, first failure"

gbcheck resolve RCB26-0007 --sample H2600235 --code G01 \\  
--action RESAMPLE --by AB --note "call rate 0.6416, no roots left"

gbcheck resolve RCB26-0007 --sample B2600078 --code G02 \\  
--action RESAMPLE --by AB --note "blood from a twin, ask for hair or tissue"

gbcheck status should now show 0 open and 17 resolved.

##### Fill in the check sheet

42. Open a blank GEN-014-F1 Rev 3.0.

43. Fill in parts 1 to 3 from the gbcheck output.

Use the last run of each pass.

44. List every HOLD and STOP in part 4, with its action and initials.

One line per sample. If you need more than ten lines, use a second sheet. Flags fixed in a corrected manifest are gone from the last run and don’t go here. They are in the changes file. A G07, G08 or G09 does go here even if a later run cleared it, with the Laboratory Director’s initials.

45. Count samples, not flags, under each action in part 5.

A sample with no flag counts as released. If its flags have different actions, the strictest counts.

46. Check that the count adds up.

Received = released + rerun + resample + pending + excluded. If it doesn’t, find the missing sample before you go on.

47. List any EXCLUDED or DOUBTFUL parentage in part 6.

48. Sign and date it.

49. Have the second person sign and date it.

Worked example: RCB26-0007

What goes on the sheet. Dates of receipt come from the two emails.

| **On the form**                    | **RCB26-0007**                                                                                                                 |
|------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| Batch, plate                       | RCB26-0007, P26-0007                                                                                                           |
| Manifest pass, genotype pass       | 2026-01-09, 2026-01-19 (last run of each)                                                                                      |
| gbcheck version, config_id         | 4.2.0, bov65k-2025.11                                                                                                          |
| Manifest file used                 | RCB26-0007_manifest_c1.csv                                                                                                     |
| idats, checksums                   | 192\. 192 of 192 OK                                                                                                            |
| Negative control, positive control | 0.2134, 0.9996                                                                                                                 |
| G01 HOLD share                     | 2 of 94, 2.1%                                                                                                                  |
| Flags, manifest pass               | 0 STOP, 0 HOLD, 3 WARN                                                                                                         |
| Flags, genotype pass               | 0 STOP, 10 HOLD, 4 WARN                                                                                                        |
| HOLD and STOP lines                | 8 lines for the 10 HOLDs: NR26001516, 1521 (two flags), 1522 (two flags), 1527, 1534, 1535, B2600078, H2600235                 |
| Count                              | 94 received = 89 released + 3 rerun + 2 resample + 0 pending + 0 excluded                                                      |
| Parentage and comments             | NR26001516 sire AN20051147 EXCLUDED. NR26001556 sire AN20116409 DOUBTFUL. Sire CH938417 not on file for NR26001498, 1541, 1558 |

The 89: 82 samples with no genotype flag (the three M08 samples are among them), 4 accepted on a genotype WARN, and 3 accepted on a HOLD.

##### Release

50. Run the release.

gbcheck release BATCH --by AB --partial

Leave off --partial if every sample is going out. If gbcheck refuses, it gives a code from R01 to R04 (Section 8.3).

51. Compare the number gbcheck says it released with the check sheet.

If they differ, don’t send the emails. Tell the Supervisor, Genomic Data Services. The genotypes are already in the database.

52. Check that the files are there.

ls /srv/genomics/batches/YEAR/BATCH/40_release

53. Write the release date and gbcheck’s count on the check sheet.

54. Save the signed sheet as a PDF in 30_checks, named BATCH_GEN-014-F1.pdf.

scp BATCH_GEN-014-F1.pdf yourlogin@rcgeno01:/srv/genomics/batches/YEAR/BATCH/30_checks/

Run this on your own computer, in the folder where you saved the PDF. It is one line.


… (the rest is in the original file)
