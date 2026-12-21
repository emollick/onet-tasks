Hi Winona,

My recommendation is to hold. ampsort 3.0rc1 has 2 blockers and 4 majors open, and Christopher's release rule allows none of either. I've filled in his workbook and written a six-page Word doc you can forward to Dmitri as is.

Of Christopher's 23 cases, 15 passed and 8 failed. I added 18 tests of my own; 9 passed and 9 failed. Sorting itself is sound: every read it wrote went to the right sample with the right bases. These are the problems that need fixing first:

1. **Blocker: quality scores on reversed reads.** The sequence gets flipped but the scores don't, so about half the MiFish output has wrong quality.
2. **Blocker: reusing an output folder.** New reads are added to the old ones, with no warning. Christopher's plan didn't cover this one.
3. **Major: the 16S reverse primer.** One of its degenerate bases is matched wrongly, which costs good reads.
4. **Major: inserts of exactly the maximum length** are rejected.
5. **Major: samples with no reads** are missing from the summary. In the test that was the field blank and the PCR no-template.
6. **Major: duplicate tag pairs.** The run stops but reports success, so the nightly job would take it as finished.

There are also five minors, which can stay open if the release notes list them.

**Keisha's March 2 job:** 2.3 can't do it, so it depends on the next version. The doc asks Dmitri for that by Friday, February 20, which leaves a week to retest. I chose that date, so please change it if it doesn't suit.

If he's late, there is a stopgap: typing N instead of V in the reverse primer gave exactly the expected 16S counts. It would also need a new folder for every run, and the maximum length set one higher. Using it would mean making an exception to the release rule, so that's your decision.

**Before you forward it:**
- Please send Dmitri the two read files and both sample sheets too, if he doesn't have them. His commands need them.
- I dated the testing February 10, from your email, because the test computer's clock was wrong. Please correct it if needed.
- I haven't seen the nightly script. Its command will have to change when 3.0 goes in, and if it only checks for codes 2 and 3, issue 7 becomes a major.
- I didn't test Python 3.8 or real sequencing data.

I didn't change the script.

Selam

Files are in output/:
- ampsort_3.0_test_plan_filled.xlsx
- ampsort_3.0rc1_feedback_for_Dmitri.docx
