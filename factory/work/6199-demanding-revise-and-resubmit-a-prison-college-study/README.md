# Revise and resubmit a prison college study: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/25-education/25-1111.00-criminal-justice-and-law-enforcement/6199-demanding-revise-and-resubmit-a-prison-college-study/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/25-education/25-1111.00-criminal-justice-and-law-enforcement/6199-demanding-revise-and-resubmit-a-prison-college-study/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [SJC-25-041R1\_analysis.R](output/SJC-25-041R1_analysis.R) · R code, 43 KB
- [SJC-25-041R1\_manuscript.docx](output/SJC-25-041R1_manuscript.docx) · Word document, 101 KB · marked "simulated" for this repository
- [SJC-25-041R1\_response\_to\_reviewers.docx](output/SJC-25-041R1_response_to_reviewers.docx) · Word document, 44 KB

## The covering note the AI wrote with it

The revised manuscript, the response to reviewers and the analysis script for SJC-25-041 are finished. The main finding has changed. One notice to the Department is probably overdue, and five other things need a person before the paper goes to the journal.

**Send now: the notice to the Department.** The Department was given the old results in October 2025. The agreement (section 6.4) requires a written correction within ten business days of finding the error. Counted from 10 February, that was 24 February. It should go to Carl Armstrong, Chief of Research, without waiting for the journal. I have not drafted it. Item 2 on page 1 of the response lists the errors it needs to cover. When it has gone, **fill in the highlighted [date] in item 4 on that page**. The sentence there says the notice has been sent, so the response cannot go to Judy before it has.

**What changed**
- **The lottery.** From Fall 2015 to Spring 2019 the program filled most new seats by drawing numbers. The submitted draft never said so. I rebuilt the paper on those draws.
- **The result.** Within 36 months of release, 36 percent of men offered a seat were back in custody, against 40 percent of those not offered one. The difference is −3.9 points (95% CI −14.1 to 6.3). The paper now says we cannot tell whether a seat lowers returns.
- **The old claim.** "Cut by more than half" is gone.

**What I decided**
- I followed Reviewer 2: a participant is a man who enrolled, not one who finished.
- I declined 1.1 to 1.6, 2.5, 2.6 and part of 3.2, with reasons given. The data agreement bars showing any count from 1 to 10, so the race table combines groups.
- I set aside two of the 16 drawn intakes because the numbers run exactly in order of arrival. The log admits this for Fall 2018 at Facility S. For Spring 2017 at Facility S I inferred it (see item 1). Putting both back gives −2.4 points, and the conclusion does not change.

**Before it goes to the journal**
1. **Ask Mark Gibson about Spring 2017 at Facility S.** The paper will say in print that this was not a real draw. The log has no remark, but it shows he entered that intake, so he can say how the numbers were given out. If they were drawn, the intake has to go back in. That alone gives −2.8 points (95% CI −12.8 to 7.1). The conclusion would hold, but the numbers in the paper, response and script would need redoing.
2. **Run the script once in R and check two lines.** It has been run in R 4.3.3 on the supplied files, and the output matches the listing at its foot. The exceptions are two lines in section 8 that have not yet been run in R. I worked their values out in Python, so check that R prints the same:
   - the gap between the two race estimates: 0.8 [-20.0, 21.6]
   - applications failing the diploma or GED rule: 12 / 16
3. **Read the references, or take them out.** The journal's rule is: "We check all of them. Do not cite anything you have not read." I had no library access. Any source you cannot read before sending must come out, along with whatever relies on it. Response 3.1 also describes the reviews, so change it to match.
   - **Bozick et al. 2018** (Prior Research): the "28 percent less likely" wording matches the published abstract, which gives it for the best-designed studies. The abstract does not say whether it means odds or risk. The paper should not compare it with the 43 percent lower odds in Davis et al. (2013) unless the measures match.
   - **Stickle and Schuster 2023** (Prior Research): cited for the largest associations being in vocational and college programs.
   - **Angrist et al. 1996** (Methods, "Offer and Enrollment").
   - **The two Pell sources** (Discussion, "Implications for Policy").
   - **Hoenig and Heisey 2001** (response 2.6 only).
   - **The studies the draft already cited**: check my descriptions of them too.
4. **Samuel Murphy.** He must approve this version, the author order and his contribution statement. Page 1 of the response, item 8, says his approval is still to come. Update it if he has given it.
5. **Statements made in your name.** Confirm the plan to send the Department the full article by 8 April, and the wording on funding and competing interests. The Practice Note also tells readers that both authors have worked for the program.

The manuscript is 6,991 words against the limit of 7,000, so anything added will need a matching cut. It has five tables and one figure. The data cannot be shared, so the checker will have to work from the expected output in the script.

Files are in output/:
- SJC-25-041R1_manuscript.docx
- SJC-25-041R1_response_to_reviewers.docx
- SJC-25-041R1_analysis.R
