# Prepare CLEAR-LID trial results for ClinicalTrials.gov: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-2041.01-biostatisticians/16244-demanding-prepare-clear-lid-trial-results-for/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-2041.01-biostatisticians/16244-demanding-prepare-clear-lid-trial-results-for/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [CLEAR-LID\_CTgov\_results\_data.xlsx](output/CLEAR-LID_CTgov_results_data.xlsx) · Excel workbook, 47 KB
- [CLEAR-LID\_note\_to\_Jesse.docx](output/CLEAR-LID_note_to_Jesse.docx) · Word document, 39 KB

## The covering note the AI wrote with it

Hi Patricia,

The workbook and the two-page note to Jesse are ready.

**Results are due Thursday, January 22, not the end of February.** The record gives February 28, 2025 as primary completion, but that was the Month 3 database lock. The last participant was examined for the primary outcome on January 22, 2025, and results are due a year after that. The end of next week would be a day late, so Jesse should start now.

The differences from the CSR tables you are most likely to be asked about:

- **OSDI response:** Table 14.2.4 uses the 30% definition adopted after the topline review. I posted the registered definition, a drop of at least 10 points, as the secondary outcome. The result is 62.8% vs 41.9%, a difference of 21.0 points (95% CI 8.3 to 33.6), p=0.0018. The 30% result is posted separately, labeled post hoc.
- **Lipid layer thickness:** It was dropped in Amendment 2 but is still registered, and 33 participants have Month 3 data. It is reported as mean and SD only.
- **Enrollment:** The record should say 244 randomized, not 230. Participant flow and baseline demographics use all 244.
- **Adverse events:** Crossover CalorLid is its own group instead of being pooled. All serious events are listed, and there are three deaths, not two. The third was found at the Month 12 vital status check.
- **5% cutoff:** PRS wants events above 5%, so three terms at exactly 5.0% are left out.

The model results for MGS, TBUT, OSDI change and the 30% response are Kyle's, unchanged. I calculated the rest from the extract, and the same code reproduces his efficacy and adverse event tables. No second person has checked the new numbers. If Kyle has time before the 22nd, the 10-point OSDI analysis is the one to check first.

Questions for you:

1. Are you happy with the primary completion correction and with posting the 30% result as post hoc? Jesse will key both unless you stop him, and he will check with me before he releases. If you would rather not post the 30% result, he can skip the OM9 tab.
2. Can Linh confirm October 14, 2025 as study completion? It is the last visit in the database, but a later vital status call might not be in the extract. The extract shows no vital status result for 20 participants who left the extension early, so please ask her whether those calls were made and whether they found any other deaths. Jesse will key the date now and knows it is not yet confirmed.
3. Can Oscar look at two safety records? Neither holds up the posting.
   - Participant 02-022 stopped for a "lid burn", but no burn is recorded as an adverse event.
   - The third death (03-018) has no cause and no adverse event record.

Four Warm Compress eyelid burns were recorded without an eye, so under the SAP they are not counted as ocular. Counting them would raise that group's treatment-related ocular total from 26 to 29. The posted description says they are left out.

I also filled in the optional Limitations and Caveats field with two sentences, on the site 07 closure and the halted lipid layer measurement. Please read them, as they will be public.

Files are in output/:
- CLEAR-LID_CTgov_results_data.xlsx
- CLEAR-LID_note_to_Jesse.docx
