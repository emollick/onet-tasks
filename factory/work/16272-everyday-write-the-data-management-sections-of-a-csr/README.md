# Write the data management sections of a CSR: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-2051.02-clinical-data-managers/16272-everyday-write-the-data-management-sections-of-a-csr/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-2051.02-clinical-data-managers/16272-everyday-write-the-data-management-sections-of-a-csr/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [CBT-1120-301\_CSR\_sections\_9.6\_10.1\_10.2\_v0.4.docx](output/CBT-1120-301_CSR_sections_9.6_10.1_10.2_v0.4.docx) · Word document, 273 KB

## The covering note the AI wrote with it

Hi Grace,

Sections 9.6, 10.1 and 10.2 are finished in the working file, now saved as v0.4. The flow figure and all five tables are in place, your blue notes are gone, the abbreviation list is updated and there are no tracked changes. Your 9.1 text is unchanged. I updated the status table on page 1 and the version in the footer; the footer date is still 10 Feb 2026.

**Main counts for Otis to check**

| Item | Count |
|---|---|
| Screened | 68 people (70 screening numbers; 2 people were rescreened) |
| Enrolled / treated | 57 / 56 |
| Entered Efficacy Period | 53 |
| Completed / discontinued | 45 / 11 |
| Deviations | 127 (24 important, in 21 subjects; 103 not important) |
| Per Protocol Set | 47 |

The relock moved subject 106-002 from "Withdrawal by subject" to "Adverse event". Any table still showing 2 adverse event discontinuations instead of 3 was run on the November data.

**Please settle before or during Friday's review**

The first two points could change the deviation counts. The report follows the final log as it stands.

1. **Subject 108-001, missed infusions (Yuki, Kavita, Christian):** The last infusion was on 18 Jan 2024 (Week 29) and the subject was discontinued on 04 Mar 2024 (Week 35). That means more than 3 weekly infusions in a row were missed, so withdrawal criterion 6.1(e) was met around Week 33. The log has no entry for this subject, although the same situation in 105-001 was logged (PD-0013). Should it be logged, and in which group?
   - Group 2 (important): 25 important events in 22 subjects, 128 in total. Tables 10-4 and 10-5 change, and the Per Protocol Set needs a decision for this subject.
   - Group 3 (not important, like 105-001): 104 not important, 128 in total. Only Table 10-4 and the text change.
2. **Missed safety follow-up (Yuki):** Five treated subjects had no safety follow-up contact: 103-006, 104-005, 105-001, 107-002 and 108-001. The log has no entry for any of these. I reported the missed contacts in 10.1 and did not add deviations. Should they be logged, or is there a reason they are not?
3. **Wrong discontinuation reason for 106-002 (Kavita, Yuki):** The report says end-of-study data had 100% source verification and a 100% QC check, yet this error was found only after lock. An FDA reviewer will ask why. How was it missed, and were the other 10 discontinuation reasons compared with the AE forms? I found no record of such a check. If there is one, 9.6.5 needs a sentence on it.
4. **Training at Centers 113 and 114 (Yuki):** They were activated on 18 Jan and 08 Feb 2024, after the investigator meeting and the Amendment 1 web training. Center 113 went on to treat a subject. How were their staff trained before they started? 9.6.1 does not say; it needs one sentence once we know.
5. **Paper back-up diaries (Yuki, Kavita):** In 5 of the 15 eDiary deviations the subject used a paper diary for 10 to 21 days because the app was down. The report says so in 9.6.2 and 10.2. How did those entries reach the database? Infection data support the efficacy endpoints, so a reviewer may ask.
6. **Statements that rest only on the Data Management Plan (Kavita):** I found no record in the folder that these were done as planned. Please confirm them, ideally from the release, validation and QC records:
   - 9.6.2: Rave validation and Part 11 compliance, what the audit trail records, and access only after training
   - 9.6.2: go-live dates of eCRF versions 2.0 (06 Nov 2023) and 3.0 (08 Jul 2024; still a future date when the plan took effect)
   - 9.6.2: the eDiary vendor validation and our acceptance test, and the single validated PK assay
   - 9.6.2: which items were compared when external data were reconciled
   - 9.6.3: the types of edit check, the comparisons made in the listing review, and the medical monitor's review
   - 9.6.4: the starting dictionaries (MedDRA 25.1, WHODrug September 2022), and review by a second coder and the medical monitor
   - 9.6.5: which fields counted as critical, and what the EDC data were compared with in QC
7. **Amendment 1 timing (Yuki, Matthew):** Three children under 12 were screened from 16 Oct 2023, and two of them had their first infusion on 06 Nov 2023. According to the plan, the updated eCRF went live that same day; the web training was on 08 Nov. The report gives the eCRF and training dates without comment, but an FDA reviewer could make the connection, so it helps to have an answer ready.
8. **Subject 106-001 (Otis, Christian):** The suspected pneumonia cannot be classified as SBI or not SBI. The subject is out of the Per Protocol Set but still in the Efficacy Set. Section 11 should say how the episode is counted in the primary analysis.

**Choices I made**
- The deviation groups follow the log categories. Documents filed late and short courses of medication within protocol limits therefore sit in groups 1 and 4 as "not important", with a footnote.
- For 111-003 and 104-003 the text mentions the parent, because the decision or signature was the parent's. No age is given.
- The statement that there have been no inspections is dated 06 Feb 2026, the date of Yuki's email. Please refresh it before the report is final.

The file is `output/CBT-1120-301_CSR_sections_9.6_10.1_10.2_v0.4.docx` (11 pages).
