# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-12-18\_HIP-2026-04\_comment\_letter.docx

[Open the file](output/2026-12-18_HIP-2026-04_comment_letter.docx) · Word document, 47 KB

December 18, 2026

Alexander Barnes, Rules Coordinator  
Division of Health Information Policy  
Tennessee Department of Health  
710 James Robertson Parkway  
Nashville, TN 37243  
  
By electronic mail: hip.rules@tn-dhip.gov

**Re: Docket HIP-2026-04, Proposed Chapter 1200-38-01, Electronic Care Transition Notices by Home Care Organizations**

Dear Alexander Barnes:

Cumberland Home Care and Hospice Alliance represents 68 licensed home health agencies and hospices across Tennessee. We file these comments on their behalf. Most are small businesses, and more than half have their main office in a rural county.

**We support the rule with amendments.** Hospitals and physicians should know when a patient is receiving care at home and what medications the patient is taking there. Our changes keep every type of notice in the rule, both message formats, and a medication list for every start and resumption of care. They fit the deadlines, content and cost to what happens in the home.

**Our data.** In November we surveyed all 68 members and 39 answered, 26 of them small. In this letter, “small” means 50 or fewer employees. Six agencies also timed 246 starts and resumptions of care from September and October. Neither group is a random sample, so we describe these agencies and do not project to all 148 licensed organizations. Attachment A, an Excel workbook, shows the cost calculation with live formulas.

##### Answers to the Department's questions

| **Question**                      | **Short answer**                                                                                                                                                                                    | **Comment**                                                                                                                             |
|-----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| Q1. Two-hour notice               | No, not for any type of transition. Use 24 hours after the transition or, for an inpatient transfer, a death or a discharge the agency did not arrange, 24 hours after the agency learns of it.     | [*1*](#rule-.031-and-3-notices-and-corrections-question-1)                                                                              |
| Q2. Medication list in four hours | Rarely. The reconciled list was signed within 4 hours at 8 percent of timed visits and within 72 hours at 91 percent.                                                                               | [*2*](#rule-.032-medication-list-question-2)                                                                                            |
| Q3. Data elements                 | Remove the Social Security number, the full assessment and the household list. Add allergies, advance directive status and one emergency contact. Protect substance use disorder treatment records. | [*3*](#rule-.041-and-2-content-of-the-notice-question-3), [*4*](#rule-.041e-and-new-3-substance-use-disorder-records-questions-3-and-6) |
| Q4. Certified technology          | 14 of the 39 agencies that answered use it. The others could comply with any system that passes the Exchange’s conformance test or, if small, with a web form.                                      | [*5*](#rule-.05-transmission-standards-question-4)                                                                                      |
| Q5. Cost                          | For the 22 small agencies with a vendor price, a mean of \$34,005 in the first year, against \$7,920 in Part V.                                                                                     | [*8*](#rule-.08-exchange-fees-question-5), [*9*](#part-v-cost-of-compliance-question-5)                                                 |
| Q6. Use, disclosure, retention    | Not sufficient. Limit the uses, keep data 24 months, require notice of a breach, and provide for records under 42 C.F.R. Part 2.                                                                    | [*4*](#rule-.041e-and-new-3-substance-use-disorder-records-questions-3-and-6), [*6*](#rule-.06-use-disclosure-and-retention-question-6) |
| Q7. July 1, 2027                  | No. Allow 12 months from the final implementation guide, and 18 months for small agencies.                                                                                                          | [*10*](#rule-.091-compliance-date-question-7)                                                                                           |

##### Summary of recommendations

| **Rule**             | **Recommendation**                                                                                                                                                                     | **Comment**                                                                   |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| .03(1), (3)          | Send notices within 24 hours; send corrections within 24 hours after an error is found.                                                                                                | [*1*](#rule-.031-and-3-notices-and-corrections-question-1)                    |
| .03(2)               | Send the first-visit list with the notice, marked as not yet reconciled. Replace it with the reconciled list within 72 hours.                                                          | [*2*](#rule-.032-medication-list-question-2)                                  |
| .04(1), (2)          | Strike the Social Security number, full assessment and household list. Add allergies, advance directive status and one emergency contact. Allow free text where no RxNorm code exists. | [*3*](#rule-.041-and-2-content-of-the-notice-question-3)                      |
| .04(1)(e), new (3)   | Keep diagnoses, with a carve-out for records covered by 42 C.F.R. Part 2.                                                                                                              | [*4*](#rule-.041e-and-new-3-substance-use-disorder-records-questions-3-and-6) |
| .05                  | Keep the HL7 formats. Replace certification with a conformance test. Provide a web form for small agencies.                                                                            | [*5*](#rule-.05-transmission-standards-question-4)                            |
| .06(2), (3), new (6) | Limit uses; keep data 24 months; tell agencies of a breach within 5 business days.                                                                                                     | [*6*](#rule-.06-use-disclosure-and-retention-question-6)                      |
| .07                  | Stop the deadlines during an outage and for 24 hours after. Report by the next business day.                                                                                           | [*7*](#rule-.07-downtime)                                                     |
| .08, new (3)         | Waive both fees for small agencies.                                                                                                                                                    | [*8*](#rule-.08-exchange-fees-question-5)                                     |
| .09(1)               | Comply 12 months after the final guide; 18 months for small agencies.                                                                                                                  | [*10*](#rule-.091-compliance-date-question-7)                                 |
| .09(2), new (3)      | No penalties in the first 12 months. After that, notice and 30 days to correct.                                                                                                        | [*11*](#rule-.092-penalties)                                                  |

##### Comments

In the recommended wording, text we would remove is struck and text we would add is underlined.

##### 1. Rule .03(1) and (3), notices and corrections (Question 1)

**What the rule says.** Notice is due within two hours after every transition, at any hour, and a correction within two hours after an error is found.

**Why it matters.** Agencies cannot report what they do not yet know. Part V assumes that they learn of inpatient transfers promptly. In the 39 agencies’ 2025 quality logs, the typical time to learn of an unplanned admission ran from 6 to 43 hours, with a median of 25. No agency typically learned within two hours. One member wrote that it learns of most emergency visits when an aide arrives and nobody is home.

Routine visits can miss the deadline too. Field tablets hold the visit until they find a signal, and nothing can be sent before then. Two hours after the visit ended, 62 of the 246 timed visits (25 percent) had not reached the office system. All had within 24 hours. And 30 of the 39 agencies, including all 26 small ones, have no one on nights or weekends who could send a notice.

Twenty-four hours is still faster than the pace federal rules set for this work. They allow 48 hours for the first visit (42 C.F.R. 484.55(a), 418.54(a)) and give a home health agency two business days after it learns of an unplanned transfer to send a summary (484.110(a)(6)).

**Recommended wording.**

> \(1\) An organization shall transmit a care transition notice to the Exchange within ~~two (2)~~ *twenty-four (24)* hours after each care transition, at any hour and on any day. *For a transfer to an inpatient facility, a death, or a discharge that the organization did not arrange, the twenty-four (24) hours run from the time the organization learns of it.*
>
> \(3\) The organization shall transmit a corrected notice within ~~two (2)~~ *twenty-four (24)* hours after it finds an error in a notice.

##### 2. Rule .03(2), medication list (Question 2)

**What the rule says.** A list that a nurse has compared with every available source, with discrepancies resolved with the prescriber, is due four hours after the first visit ends.

**Why it matters.** That work is rarely finished in four hours. This is what the chart timing showed:

| **Hours after the visit ended** | **2**     | **4**     | **24**     | **48**     | **72**     |
|---------------------------------|-----------|-----------|------------|------------|------------|
| Visit in office system (246)    | 184 (75%) | 192 (78%) | 246 (100%) | 246 (100%) | 246 (100%) |
| Reconciled list signed (241)\*  | 9 (4%)    | 19 (8%)   | 157 (65%)  | 203 (84%)  | 220 (91%)  |

\* Leaves out five visits where the patient left service before reconciliation was finished. Median: 19.7 hours.

The nurse found at least one discrepancy at 165 of the 246 visits (67 percent). Hospital discharge lists are often wrong by the time the patient is home. The nurse has to look at the bottles and then reach a prescriber. A list signed at hour four has usually not had that call, and calling it “reconciled” could mislead an emergency physician. Federal rules allow five calendar days for the home health assessment and its drug regimen review (42 C.F.R. 484.55(b), (c)) and for the hospice comprehensive assessment (418.54(b)).

Two steps serve the patient better: a first-visit list within a day, plainly labeled, then the reconciled list. An EHR vendor told us its medication list can carry a “not yet reconciled” note. We ask for 72 hours because at 48 hours only 84 percent of lists were signed.

**Recommended wording.**

> \(2\) For a start or resumption of care, the organization shall transmit *to the Exchange: (a) with the notice under paragraph (1), the medication list as taken at the first visit, marked as not yet reconciled if reconciliation is not finished; and (b)* the patient’s reconciled medication list ~~to the Exchange within four (4)~~*, which replaces the first list, within seventy-two (72)* hours after the care transition.

##### 3. Rule .04(1) and (2), content of the notice (Question 3)

**What the rule says.** A notice must carry, among other things, the full Social Security number, the full text of the latest comprehensive assessment, and the name and telephone number of every household member who helps with care.

**Why it matters.** Items (a), (c), (d) and (f) are the right ones. Three others should change.

> **Social Security number, (b).** Name, date of birth, sex, address, telephone number and member ID are enough to match on. Adding the number to every notice makes any breach far more harmful. One member stopped printing it on anything in 2019.
>
> **Full assessment, (g).** At the start of care it may not exist yet, because federal rules allow five days to complete it. Nor is it what an emergency department needs first. Allergies and advance directive status are, and the rule leaves both out.
>
> **Household members, (h).** These people are not our patients. One emergency contact, named by the patient, serves the purpose.
>
> **Coding, paragraph (2).** Items a nurse must type in, mostly herbals and store-brand over-the-counter products, may have no RxNorm code. They still belong on the list.

**Recommended wording.**

> (1)(b) ~~the patient’s full Social Security number;~~
>
> (1)(g) ~~the full text of the patient’s most recent comprehensive assessment~~ *the patient’s allergies and advance directive status*; and
>
> (1)(h) the name~~s~~ and telephone number~~s of all persons living in the household who assist in the patient’s care~~ *of one emergency contact named by the patient*.
>
> \(2\) Diagnoses shall be coded in ICD-10-CM and medications in RxNorm*, except that a product with no RxNorm code may be entered as free text*.

##### 4. Rule .04(1)(e) and new (3), substance use disorder records (Questions 3 and 6)

**What the rule says.** Every notice must list all diagnoses, including substance use disorder diagnoses. A notice that leaves one out is incomplete and can draw a \$500 penalty.

**Why it matters.** We would keep diagnoses in the notice. But one member told us that some of its patients come from a substance use treatment program, and records from such a program may be covered by 42 C.F.R. Part 2. Part 2 generally requires the patient’s written consent to disclose them, and no state law may compel a disclosure that it prohibits (42 C.F.R. 2.20). As proposed, an agency could have to choose between a federal violation and a state penalty.

The exception must also work with the software agencies have. An EHR vendor told us its product can hold back a whole document, such as the medication list, and can send a notice with no diagnosis on it. It cannot drop one diagnosis or one drug and send the rest. A rule that allowed only line-by-line withholding would fail those agencies.

**Recommended wording.**

> (1)(e) all of the patient’s diagnoses, including mental health and substance use disorder diagnoses*, except as paragraph (3) allows*;
>
> *(3) An organization may withhold from a notice or medication list any substance use disorder treatment information that 42 C.F.R. Part 2 does not permit it to disclose. If its system cannot separate that information from the rest, the organization may omit all diagnoses from the notice, withhold the whole medication list, or both. It shall send the rest of the notice by the deadline in Rule .03. It may state that information is incomplete, and need not state why. A notice or list that is incomplete or not sent because of this paragraph is not a violation of these rules and is not subject to a penalty under Rule .09.*

##### 5. Rule .05, transmission standards (Question 4)

**What the rule says.** Notices must be HL7 Version 2.5.1 ADT messages and lists must be C-CDA documents, all from certified technology. A web form does not count.

**Why it matters.** We accept the HL7 formats. The certification requirement is the problem. Part V assumes that about 90 percent of home care organizations use certified technology. Of the 39 agencies that answered, 14 do (36 percent), 23 do not, and 2 do not know. Among the 26 small agencies, 9 do.

Certification also does not show that a system can send a notice. Only 6 of those 14 agencies can send an ADT message today; the other 8 would have to buy an add-on. Meanwhile, an EHR vendor that is not certified told us it already sends both formats to exchanges in two other states. It has no plan to certify, because the criteria were written around hospitals and physician offices and federal incentive payments never covered home health or hospice. The Exchange’s own conformance test is the better measure.

Some of our smallest members chart on paper. One priced three record systems this year and found none under \$30,000 to start. A secure web form would bring these agencies in.

**Recommended wording.**

> \(1\) Notices shall be sent as HL7 Version 2.5.1 ADT messages. Medication lists ~~and assessments~~ shall be sent as HL7 C-CDA documents.
>
> \(2\) Notices~~, lists and assessments~~ *and lists* shall be generated and sent by ~~certified health information technology~~ *a system that has passed the Exchange’s conformance test*.
>
> \(3\) *The Exchange shall provide a secure web form by which an organization with 50 or fewer employees may send notices and medication lists. Use of that form satisfies these rules, and paragraphs (1) and (2) do not apply to it.* Notice by *any other* web form, facsimile, telephone or electronic mail does not satisfy these rules.

Striking “assessments” conforms to comment 3. The definition of certified technology in Rule .02(2) would no longer be needed.

##### 6. Rule .06, use, disclosure and retention (Question 6)

**What the rule says.** The Department and the Exchange may use the information for any purpose the Commissioner finds to be in the public interest and may keep it indefinitely. The rule does not require the Exchange to tell an agency about a breach.

**Why it matters.** Patients give this information to a nurse in order to be cared for. An open-ended purpose could reach sale, or law enforcement use without a court’s involvement, and it cannot be squared with the federal limits on Part 2 records. A transition notice is useful for months, not decades, and the agency keeps the clinical record. The longer the Exchange holds a copy, the more a breach exposes. Agencies also have their own duty to notify patients of a breach, within 60 days at most (45 C.F.R. 164.404), and cannot meet it if nobody tells them.

**Recommended wording.**

> \(2\) The Department and the Exchange may use and disclose information received under these rules ~~for any other purpose the Commissioner finds to be in the public interest~~ *only for treatment, care coordination, and public health activities authorized by law. Neither may sell it. Neither may disclose it to a law enforcement agency unless a court order or other legal process compels the disclosure. Information covered by 42 C.F.R. Part 2 may be used and disclosed only as that Part permits*.
>
> \(3\) The Exchange shall retain information received under these rules ~~indefinitely~~ *for twenty-four (24) months after receipt and shall then securely destroy it*.
>
> *(6) The Exchange shall notify each affected organization in writing within five (5) business days after it finds a breach of information received under these rules. The notice shall identify the patients and the information involved, so far as known, and shall be updated as the Exchange learns more.*

On Rule .06(5), our members are divided on whether a patient should be able to decline, and we take no position.

##### 7. Rule .07, downtime

**What the rule says.** An agency that cannot transmit must telephone the Exchange within one hour. The deadlines keep running, even when the Exchange itself is down.

**Why it matters.** An agency should not be penalized for an outage it cannot fix. The one-hour call would also fall on whoever is on duty for patients. At one member, after the office closes, that is a single on-call nurse who is usually driving.

**Recommended wording.**

> \(1\) An organization that cannot transmit because of a failure of its system, its internet service or the Exchange shall report the failure to the Exchange by telephone ~~within one (1) hour~~ *by the end of the next business day after the failure begins*.
>
> \(2\) ~~A failure under paragraph (1) does not extend any deadline in Rule .03.~~ *The deadlines in Rule .03 do not run from the time a failure under paragraph (1) begins until twenty-four (24) hours after service returns. The organization shall keep a record of when the failure began and ended.*

##### 8. Rule .08, Exchange fees (Question 5)

**What the rule says.** Every agency pays \$1,500 to join and \$1,200 a year.

**Why it matters.** The fees are flat, so an agency with nine employees pays what one with more than 200 pays: \$2,700 in the first year, before its vendor sends a bill. Larger agencies accept the fees.

**Recommended wording.**

> *(3) Paragraphs (1) and (2) do not apply to an organization with 50 or fewer employees.*

##### 9. Part V, cost of compliance (Question 5)

**What Part V says.** A typical organization will spend \$5,500 once and \$2,420 a year, or \$7,920 in the first year.

**What our members report.** The table covers the 34 agencies that have a price from their vendor, 22 of them small. Size is counted in full-time equivalents.

| **Cost for one agency**      | **One-time, mean** | **One-time, median** | **Each year, mean** | **Each year, median** | **First year, mean** | **First year, median** |
|------------------------------|--------------------|----------------------|---------------------|-----------------------|----------------------|------------------------|
| Part V, typical organization | \$5,500            |                      | \$2,420             |                       | \$7,920              |                        |
| As proposed, all 34          | \$15,022           | \$15,125             | \$21,317            | \$19,124              | \$36,339             | \$34,281               |
| As proposed, 22 small        | \$14,466           | \$13,500             | \$19,539            | \$19,029              | \$34,005             | \$34,281               |
| With our changes, all 34     | \$14,051           | \$14,375             | \$11,805            | \$8,784               | \$25,857             | \$23,025               |
| With our changes, 22 small   | \$12,966           | \$12,000             | \$7,739             | \$8,014               | \$20,705             | \$19,838               |

Each median is taken separately, so medians do not add across. We used the Department’s \$31.00 an hour and first-year method, with each agency’s own volumes, minutes and vendor price.

**Why the figures differ.** All 34 agencies come out above \$7,920; the lowest is \$18,577. Three items explain the gap. The vendor interface has a mean price of \$13,522 and \$5,797 a year, where Part V uses \$4,000 and \$600 drawn from physician practices. Night and weekend coverage for a two-hour deadline costs a mean of \$8,735 a year, and \$10,600 at small agencies, where Part V assumes nothing. And staff time is higher: these agencies have a mean of 1,451 notices a year and 7.8 minutes for each (713 and 8.2 at small agencies), where Part V assumes 400 and 3.

**What our changes do.** A 24-hour deadline removes the after-hours cost, and the waiver removes the Exchange fees for small agencies. Together they cut the mean first-year cost by 29 percent for all 34 and 39 percent for small agencies. It would still be well above Part V. The web form should save small agencies more, but we have no figure for it and have not counted it.

##### 10. Rule .09(1), compliance date (Question 7)

**What the rule says.** Agencies must comply beginning July 1, 2027. The Exchange’s implementation guide may come out as late as May 1, 2027.

**Why it matters.** That could leave two months. An EHR vendor told us it needs five to seven months from the final guide to build, test and roll out, and cannot start from a draft. A member that already sends discharge notices to the Exchange needed eight months. Another member’s vendor will not quote a price until the specification is published. Small agencies have further to go: 24 of the 26 that answered cannot send an ADT message without an add-on or a new system. Part V says the Department will weigh a later date for small organizations, and we urge it to adopt one. If the guide came out on May 1, 2027, our wording would set dates of May 1, 2028 and, for small agencies, November 1, 2028.

**Recommended wording.**

> \(1\) Each organization shall comply with these rules beginning ~~July 1, 2027~~ *twelve (12) months after the Exchange publishes its final implementation guide for home care organizations, or eighteen (18) months after that publication if the organization has 50 or fewer employees*.

##### 11. Rule .09(2), penalties

**What the rule says.** The Department may assess \$500 for each notice or list that is late, incomplete or not sent, from the first day.

**Why it matters.** New interfaces fail in ways nobody sees until messages are flowing. An agency that is told of a problem and fixes it has done what the rule wants. Because a late notice cannot be made timely, the wording says what counts as a correction.

**Recommended wording.**

> \(2\) The Department may assess a civil penalty of \$500 for each notice or medication list that is late, incomplete or not sent*, except that no penalty may be assessed for a failure that occurs in the first twelve (12) months after the organization’s compliance date under paragraph (1)*.
>
> *(3) Before it assesses a penalty, the Department shall give the organization written notice of the failure and thirty (30) days to correct it. A failure is corrected when the organization has sent the missing or complete notice or list or, if it was sent late, has told the Department in writing what it has done to prevent another late one. No penalty may be assessed for a failure corrected within that time.*

Thank you for the chance to comment. We want this rule to work, and we would be glad to walk Department staff through the workbook or arrange a call with member agencies.

Sincerely,

Rosemary Castillo  
Executive Director  
Cumberland Home Care and Hospice Alliance  
2200 Charlotte Avenue, Suite 310, Nashville, TN 37203  
(615) 555-0148 \| rcastillo@chhalliance-tn.org

Attachment A: cost workbook (Excel)

## Attachment\_A\_cost\_workbook.xlsx

[Open the file](output/Attachment_A_cost_workbook.xlsx) · Excel workbook, 36 KB

**Sheet: Read me**

| Attachment A: cost workbook |   |
|---|---|
| Docket HIP-2026-04, Proposed Chapter 1200-38-01. Comments of Cumberland Home Care and Hospice Alliance, December 18, 2026. |   |
| What each tab holds |   |
| Summary | The cost figures in comment 9 of our letter, beside the Department's Part V table, with the reasons they differ. |
| Assumptions | Every rate, fee and size limit used. Change a shaded cell and the whole workbook recalculates. |
| Member data | Survey answers by member code, one row per agency. Typed values. All cost formulas start here. |
| Cost by agency | One row per agency: the rule as proposed, then with our changes. |
| Survey counts | The counts and percentages from the survey that appear in the letter. |
| Chart timing totals | Totals from the chart pull behind comments 1 and 2. |
| Where the data come from |   |
| Survey | Sent November 9, 2026 to all 68 members; closed November 20. 39 agencies answered. One sent a second form when its quote arrived, and only the second is used. Volumes are calendar year 2025. Employees are full-time equivalents on October 31, 2026. |
| Vendor prices | 34 of the 39 agencies had a price from their vendor: 27 written quotes and 7 estimates by phone or email. The other five are left out of every cost figure and kept in every other count. A zero is a real zero. |
| Chart pull | 246 starts and resumptions of care, visits September 8 to October 22, 2026, drawn at random within each of six volunteer agencies. |
| How cost is figured |   |
| Notices | Starts + resumptions + transfers + discharges. Deaths are counted in discharges. |
| Staff time | Notices x the agency's own minutes per notice / 60 x \$31.00, the Department's hourly rate in Part V. |
| One-time | Vendor interface price + Exchange onboarding fee, Rule .08(1). |
| Each year | Vendor yearly charge + Exchange participation fee, Rule .08(2) + staff time + after-hours cost. |
| First year | One-time + one full year of yearly cost, the same method as Part V. |
| After-hours cost | Each agency's own estimate of the added yearly cost to cover nights and weekends under a two-hour deadline. Agencies were told to count nothing if the deadline were 24 hours. |
| With our changes | Two things change: after-hours cost goes to zero for every agency, and both Exchange fees go to zero for agencies with 50 or fewer employees. Nothing else changes. |
| Limits |   |
| Not a projection | These agencies chose to answer; they are not a random sample. The figures describe them and should not be multiplied up to all 148 licensed organizations. |
| Web form not counted | The web form we ask for in Rule .05(3) should lower cost for small agencies. We have no figure for it, so none is included. |
| Size test | The survey measured full-time equivalents. An agency just under 50 may have more than 50 people on its payroll. |
| Mean and median | Medians are taken separately for each column, so the one-time and yearly medians do not add to the first-year median. |
| How to rerun it |   |
| To test a change | Type over a shaded cell in Assumptions or Member data. Cells in blue type are inputs; cells in black type are formulas or labels. Median formulas are array formulas; in older versions of Excel, press Ctrl+Shift+Enter after editing one. |

**Sheet: Summary**

| Compliance cost: the Department's estimate beside our members' figures |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All figures are formulas. They draw on Cost by agency and Assumptions. |   |   |   |   |   |   |   |
| Table 1. Cost for one agency |   |   |   |   |   |   |   |
|   | Agencies | One-time, mean | One-time, median | Each year, mean | Each year, median | First year, mean | First year, median |
| Department estimate, Part V ("typical organization") | n/a | 5500 |   | 2420 |   | 7920 |   |
| Rule as proposed: all agencies with a price | 34 | 15022.1 | 15125 | 21317.2 | 19123.6 | 36339.3 | 34281.2 |
| Rule as proposed: 50 or fewer employees | 22 | 14465.9 | 13500 | 19538.9 | 19028.9 | 34004.8 | 34281.2 |
| With our changes: all agencies with a price | 34 | 14051.5 | 14375 | 11805.5 | 8783.98 | 25856.9 | 23024.5 |
| With our changes: 50 or fewer employees | 22 | 12965.9 | 12000 | 7738.86 | 8014.4 | 20704.8 | 19837.8 |
| Medians are taken separately for each column, so one-time and yearly medians do not add to the first-year median. |   |   |   |   |   |   |   |
| Table 2. Why the figures differ: the rule as proposed, by item |   |   |   |   |   |   |   |
| Item | Part V | All priced, mean | All priced, median | 50 or fewer, mean | 50 or fewer, median |   |   |
| Vendor interface, one time | 4000 | 13522.1 | 13625 | 12965.9 | 12000 |   |   |
| Exchange onboarding fee | 1500 | 1500 | 1500 | 1500 | 1500 |   |   |
| Vendor interface, each year | 600 | 5797.06 | 5550 | 4663.64 | 4980 |   |   |
| Exchange participation fee, each year | 1200 | 1200 | 1200 | 1200 | 1200 |   |   |
| Staff time, each year | 620 | 5584.88 | 3478.2 | 3075.22 | 2818.42 |   |   |
| After-hours cost, each year | 0 | 8735.29 | 9850 | 10600 | 10600 |   |   |
| Notices a year | 400 | 1451.21 | 908.5 | 713.409 | 789 |   |   |
| Minutes per notice | 3 | 7.8235 | 7 | 8.2273 | 8 |   |   |
| Table 3. First-year cost against the Department's estimate |   |   |   |   |   |   |   |
|   | All priced | 50 or fewer |   |   |   |   |   |
| Agencies above Part V, rule as proposed | 34 | 22 |   |   |   |   |   |
| Lowest first year, rule as proposed | 18577.1 | 25572.3 |   |   |   |   |   |
| Highest first year, rule as proposed | 72018.8 | 48153.8 |   |   |   |   |   |
| Mean first year as a multiple of Part V, as proposed | 4.5883 | 4.2935 |   |   |   |   |   |
| Mean first year as a multiple of Part V, with our changes | 3.2648 | 2.6142 |   |   |   |   |   |
| Mean first-year saving from our changes | 10482.4 | 13300 |   |   |   |   |   |
| Saving as a share of first-year cost | 0.2885 | 0.3911 |   |   |   |   |   |

**Sheet: Assumptions**

| Assumptions |   |   |
|---|---|---|
| Shaded cells are inputs. Everything else in the workbook follows from them and from Member data. |   |   |
| Used for every agency |   |   |
| Item | Value | Source |
| Staff time, dollars per hour with benefits | 31 | Part V |
| Exchange onboarding fee, one time | 1500 | Proposed Rule .08(1) |
| Exchange participation fee, each year | 1200 | Proposed Rule .08(2) |
| Small agency: employees at or below | 50 | Part V and Q5 |
| What our changes do |   |   |
| Item | Value | Source |
| Share of after-hours cost that remains with a 24-hour deadline | 0 | Our amendment to Rule .03(1). Survey told agencies to count nothing at 24 hours. |
| Share of Exchange fees paid by small agencies | 0 | Our amendment to Rule .08: waived |
| Share of Exchange fees paid by larger agencies | 1 | No change asked |
| The Department's estimate, Part V |   |   |
| Item | Value | Source |
| Vendor interface, one time | 4000 | Part V |
| Vendor interface, each year | 600 | Part V |
| Notices a year | 400 | Part V |
| Minutes per notice | 3 | Part V |
| After-hours cost, each year | 0 | Part V: "Two-hour notice will not require added staff" |
| Share of organizations using certified technology | 0.9 | Part V |
| Staff time, each year | 620 | Formula. Part V shows \$620. |
| Total one time | 5500 | Formula. Part V shows \$5,500. |
| Total each year | 2420 | Formula. Part V shows \$2,420. |
| First year | 7920 | Formula. Part V shows \$7,920. |

**Sheet: Member data**

| Member survey answers, by member code |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 39 agencies. Blank dollars: the agency has no vendor price. These are the values as reported. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Member code | Service line | Rural | Employees (FTE) | Starts of care | Resump-tions | Transfers | Discharges | Certified EHR | Can send ADT | Exchange now | Vendor one-time \$ | Vendor each year \$ | Minutes per notice | After-hours staff now | After-hours \$ each year |
| M-101 | HH | Y | 31 | 352 | 37 | 53 | 333 | N | ADDON | NONE | 18250 | 5580 | 6 | N | 8700 |
| M-102 | HH | N | 44 | 618 | 81 | 125 | 569 | Y | ADDON | VIEW | 10500 | 3900 | 6 | N | 12200 |
| M-103 | HOS | Y | 14 | 112 | 3 | 7 | 104 | N | ADDON | VIEW | 14500 | 5640 | 7 | N | 12100 |
| M-104 | BOTH | N | 43 | 420 | 32 | 47 | 398 | UNK | ADDON | VIEW |   |   | 10 | N | 8700 |
| M-107 | HH | N | 90 | 1002 | 158 | 197 | 961 | N | ADDON | NONE | 15250 | 7080 | 8 | N | 15500 |
| M-108 | HH | Y | 26 | 337 | 36 | 50 | 323 | N | ADDON | VIEW | 15500 | 6420 | 8 | N | 7900 |
| M-109 | HOS | Y | 12.5 | 94 | 2 | 7 | 89 | Y | ADDON | VIEW | 8000 | 3420 | 8 | N | 12300 |
| M-110 | HH | Y | 41 | 456 | 75 | 107 | 399 | N | ADDON | NONE | 12250 | 4800 | 10 | N | 11100 |
| M-111 | BOTH | Y | 21 | 239 | 24 | 35 | 216 | Y | ADDON | NONE |   |   | 6 | N | 7800 |
| M-112 | HH | Y | 11 | 127 | 14 | 23 | 115 | N | N | NONE |   |   | 12 | N | 8500 |
| M-114 | HOS | N | 49 | 397 | 15 | 27 | 364 | N | ADDON | NONE | 14750 | 6060 | 6 | N | 11700 |
| M-115 | HH | Y | 18.5 | 218 | 22 | 32 | 199 | N | ADDON | VIEW | 11750 | 3720 | 7 | N | 9400 |
| M-117 | HOS | Y | 9 | 71 | 3 | 6 | 68 | N | N | NONE |   |   | 15 | N | 11200 |
| M-118 | HH | N | 183 | 1846 | 188 | 241 | 1755 | N | ADDON | VIEW | 21500 | 8700 | 9 | Y | 0 |
| M-121 | BOTH | Y | 46 | 396 | 41 | 55 | 365 | Y | ADDON | NONE | 11000 | 3840 | 8 | N | 8000 |
| M-124 | HH | Y | 68 | 826 | 90 | 141 | 788 | N | N | VIEW | 26500 | 7020 | 15 | N | 21500 |
| M-125 | BOTH | Y | 74 | 869 | 72 | 101 | 779 | Y | Y | NONE | 10000 | 7380 | 5 | Y | 0 |
| M-127 | BOTH | Y | 15 | 131 | 13 | 24 | 114 | Y | Y | VIEW | 9000 | 2880 | 5 | N | 10400 |
| M-132 | HOS | N | 61 | 488 | 18 | 24 | 468 | Y | ADDON | NONE | 13000 | 4560 | 6 | N | 26800 |
| M-134 | HH | Y | 17 | 208 | 27 | 41 | 198 | UNK | ADDON | VIEW | 15500 | 5340 | 8 | N | 12800 |
| M-135 | HH | Y | 36 | 389 | 39 | 56 | 366 | N | ADDON | NONE | 18000 | 5640 | 7 | N | 13400 |
| M-138 | HH | Y | 38.5 | 398 | 67 | 100 | 379 | N | ADDON | NONE | 14250 | 4980 | 7 | N | 9600 |
| M-139 | HH | N | 34 | 449 | 61 | 98 | 411 | N | ADDON | NONE | 15000 | 5580 | 8 | N | 12500 |
| M-142 | HH | Y | 82 | 891 | 99 | 131 | 867 | N | ADDON | NONE | 16250 | 6600 | 7 | Y | 0 |
| M-143 | HH | Y | 56 | 515 | 61 | 80 | 460 | N | ADDON | NONE |   |   | 9 | N | 26500 |
| M-144 | HH | N | 27 | 358 | 54 | 82 | 330 | Y | ADDON | NONE | 7250 | 5280 | 8 | N | 8900 |
| M-145 | HH | Y | 29 | 389 | 49 | 70 | 365 | Y | ADDON | VIEW | 7500 | 5340 | 6 | N | 11900 |
| M-148 | HH | Y | 19 | 178 | 27 | 43 | 155 | Y | ADDON | VIEW | 8250 | 3300 | 10 | N | 9900 |
| M-149 | HH | N | 214 | 2449 | 400 | 560 | 2276 | N | ADDON | NONE | 21250 | 8220 | 10 | Y | 0 |
| M-151 | BOTH | N | 141 | 1384 | 149 | 197 | 1346 | Y | Y | TWO-WAY | 2500 | 7020 | 4 | Y | 0 |
| M-153 | HH | Y | 33 | 434 | 63 | 95 | 393 | N | N | NONE | 22500 | 5520 | 15 | N | 9800 |
| M-154 | HH | N | 126 | 1813 | 266 | 361 | 1697 | Y | Y | TWO-WAY | 3000 | 9000 | 4 | Y | 0 |
| M-159 | HH | Y | 22 | 267 | 44 | 62 | 260 | Y | Y | VIEW | 7750 | 2760 | 6 | N | 10400 |
| M-160 | HOS | Y | 47.5 | 400 | 15 | 25 | 377 | N | N | NONE | 22000 | 4980 | 15 | N | 10800 |
| M-163 | HH | N | 158 | 1807 | 301 | 471 | 1674 | Y | Y | TWO-WAY | 0 | 10800 | 4 | Y | 0 |
| M-164 | HH | Y | 24.5 | 254 | 35 | 49 | 224 | N | ADDON | NONE | 10750 | 3660 | 10 | N | 11100 |
| M-165 | HH | Y | 24 | 244 | 25 | 38 | 222 | N | ADDON | VIEW | 11000 | 3960 | 10 | N | 8300 |
| M-166 | BOTH | N | 112 | 971 | 76 | 114 | 940 | N | ADDON | VIEW | 26250 | 11340 | 6 | Y | 0 |
| M-167 | HOS | N | 97 | 706 | 18 | 29 | 641 | N | ADDON | NONE | 19000 | 6780 | 7 | Y | 0 |
| Service line: HH = home health, HOS = hospice, BOTH = licensed for both.   Rural: Y = base office in a non-metro county. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Certified EHR: certified under the ONC program. UNK = agency does not know.   Can send ADT: Y = can send HL7 ADT messages now, ADDON = vendor sells it as an extra, N = cannot. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Exchange now: NONE, VIEW = staff can log in and look, TWO-WAY = sends and receives.   After-hours staff: someone on nights and weekends now who could send a notice. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours to learn: the agency's typical (median) hours before it learns of an unplanned hospital admission, from its 2025 quality log. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Cost by agency**

| Cost by agency: the rule as proposed, and with our changes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Formulas throughout. Agencies without a vendor price show no cost. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Agency |   |   |   |   |   | Rule as proposed |   |   |   |   |   |   |   |   | With our changes |
| Member code | Employees (FTE) | Small? 1 = yes | Vendor price? 1 = yes | Notices a year | Minutes per notice | Vendor one time | Exchange fee, one time | Total one time | Vendor each year | Exchange fee, each year | Staff time each year | After-hours each year | Total each year | First year | Exchange fee, one time |
| M-101 | 31 | 1 | 1 | 775 | 6 | 18250 | 1500 | 19750 | 5580 | 1200 | 2402.5 | 8700 | 17882.5 | 37632.5 | 0 |
| M-102 | 44 | 1 | 1 | 1393 | 6 | 10500 | 1500 | 12000 | 3900 | 1200 | 4318.3 | 12200 | 21618.3 | 33618.3 | 0 |
| M-103 | 14 | 1 | 1 | 226 | 7 | 14500 | 1500 | 16000 | 5640 | 1200 | 817.367 | 12100 | 19757.4 | 35757.4 | 0 |
| M-104 | 43 | 1 | 0 | 897 | 10 |   |   |   |   |   |   |   |   |   |   |
| M-107 | 90 | 0 | 1 | 2318 | 8 | 15250 | 1500 | 16750 | 7080 | 1200 | 9581.07 | 15500 | 33361.1 | 50111.1 | 1500 |
| M-108 | 26 | 1 | 1 | 746 | 8 | 15500 | 1500 | 17000 | 6420 | 1200 | 3083.47 | 7900 | 18603.5 | 35603.5 | 0 |
| M-109 | 12.5 | 1 | 1 | 192 | 8 | 8000 | 1500 | 9500 | 3420 | 1200 | 793.6 | 12300 | 17713.6 | 27213.6 | 0 |
| M-110 | 41 | 1 | 1 | 1037 | 10 | 12250 | 1500 | 13750 | 4800 | 1200 | 5357.83 | 11100 | 22457.8 | 36207.8 | 0 |
| M-111 | 21 | 1 | 0 | 514 | 6 |   |   |   |   |   |   |   |   |   |   |
| M-112 | 11 | 1 | 0 | 279 | 12 |   |   |   |   |   |   |   |   |   |   |
| M-114 | 49 | 1 | 1 | 803 | 6 | 14750 | 1500 | 16250 | 6060 | 1200 | 2489.3 | 11700 | 21449.3 | 37699.3 | 0 |
| M-115 | 18.5 | 1 | 1 | 471 | 7 | 11750 | 1500 | 13250 | 3720 | 1200 | 1703.45 | 9400 | 16023.5 | 29273.5 | 0 |
| M-117 | 9 | 1 | 0 | 148 | 15 |   |   |   |   |   |   |   |   |   |   |
| M-118 | 183 | 0 | 1 | 4030 | 9 | 21500 | 1500 | 23000 | 8700 | 1200 | 18739.5 | 0 | 28639.5 | 51639.5 | 1500 |
| M-121 | 46 | 1 | 1 | 857 | 8 | 11000 | 1500 | 12500 | 3840 | 1200 | 3542.27 | 8000 | 16582.3 | 29082.3 | 0 |
| M-124 | 68 | 0 | 1 | 1845 | 15 | 26500 | 1500 | 28000 | 7020 | 1200 | 14298.8 | 21500 | 44018.8 | 72018.8 | 1500 |
| M-125 | 74 | 0 | 1 | 1821 | 5 | 10000 | 1500 | 11500 | 7380 | 1200 | 4704.25 | 0 | 13284.2 | 24784.2 | 1500 |
| M-127 | 15 | 1 | 1 | 282 | 5 | 9000 | 1500 | 10500 | 2880 | 1200 | 728.5 | 10400 | 15208.5 | 25708.5 | 0 |
| M-132 | 61 | 0 | 1 | 998 | 6 | 13000 | 1500 | 14500 | 4560 | 1200 | 3093.8 | 26800 | 35653.8 | 50153.8 | 1500 |
| M-134 | 17 | 1 | 1 | 474 | 8 | 15500 | 1500 | 17000 | 5340 | 1200 | 1959.2 | 12800 | 21299.2 | 38299.2 | 0 |
| M-135 | 36 | 1 | 1 | 850 | 7 | 18000 | 1500 | 19500 | 5640 | 1200 | 3074.17 | 13400 | 23314.2 | 42814.2 | 0 |
| M-138 | 38.5 | 1 | 1 | 944 | 7 | 14250 | 1500 | 15750 | 4980 | 1200 | 3414.13 | 9600 | 19194.1 | 34944.1 | 0 |
| M-139 | 34 | 1 | 1 | 1019 | 8 | 15000 | 1500 | 16500 | 5580 | 1200 | 4211.87 | 12500 | 23491.9 | 39991.9 | 0 |
| M-142 | 82 | 0 | 1 | 1988 | 7 | 16250 | 1500 | 17750 | 6600 | 1200 | 7189.93 | 0 | 14989.9 | 32739.9 | 1500 |
| M-143 | 56 | 0 | 0 | 1116 | 9 |   |   |   |   |   |   |   |   |   |   |
| M-144 | 27 | 1 | 1 | 824 | 8 | 7250 | 1500 | 8750 | 5280 | 1200 | 3405.87 | 8900 | 18785.9 | 27535.9 | 0 |
| M-145 | 29 | 1 | 1 | 873 | 6 | 7500 | 1500 | 9000 | 5340 | 1200 | 2706.3 | 11900 | 21146.3 | 30146.3 | 0 |
| M-148 | 19 | 1 | 1 | 403 | 10 | 8250 | 1500 | 9750 | 3300 | 1200 | 2082.17 | 9900 | 16482.2 | 26232.2 | 0 |
| M-149 | 214 | 0 | 1 | 5685 | 10 | 21250 | 1500 | 22750 | 8220 | 1200 | 29372.5 | 0 | 38792.5 | 61542.5 | 1500 |
| M-151 | 141 | 0 | 1 | 3076 | 4 | 2500 | 1500 | 4000 | 7020 | 1200 | 6357.07 | 0 | 14577.1 | 18577.1 | 1500 |
| M-153 | 33 | 1 | 1 | 985 | 15 | 22500 | 1500 | 24000 | 5520 | 1200 | 7633.75 | 9800 | 24153.8 | 48153.8 | 0 |
| M-154 | 126 | 0 | 1 | 4137 | 4 | 3000 | 1500 | 4500 | 9000 | 1200 | 8549.8 | 0 | 18749.8 | 23249.8 | 1500 |
| M-159 | 22 | 1 | 1 | 633 | 6 | 7750 | 1500 | 9250 | 2760 | 1200 | 1962.3 | 10400 | 16322.3 | 25572.3 | 0 |
| M-160 | 47.5 | 1 | 1 | 817 | 15 | 22000 | 1500 | 23500 | 4980 | 1200 | 6331.75 | 10800 | 23311.8 | 46811.8 | 0 |
| M-163 | 158 | 0 | 1 | 4253 | 4 | 0 | 1500 | 1500 | 10800 | 1200 | 8789.53 | 0 | 20789.5 | 22289.5 | 1500 |
| M-164 | 24.5 | 1 | 1 | 562 | 10 | 10750 | 1500 | 12250 | 3660 | 1200 | 2903.67 | 11100 | 18863.7 | 31113.7 | 0 |
| M-165 | 24 | 1 | 1 | 529 | 10 | 11000 | 1500 | 12500 | 3960 | 1200 | 2733.17 | 8300 | 16193.2 | 28693.2 | 0 |
| M-166 | 112 | 0 | 1 | 2101 | 6 | 26250 | 1500 | 27750 | 11340 | 1200 | 6513.1 | 0 | 19053.1 | 46803.1 | 1500 |
| M-167 | 97 | 0 | 1 | 1394 | 7 | 19000 | 1500 | 20500 | 6780 | 1200 | 5041.63 | 0 | 13021.6 | 33521.6 | 1500 |

… (more columns in the original file)

**Sheet: Survey counts**

| Survey counts used in the letter |   |   |   |   |
|---|---|---|---|---|
| Formulas on Member data. All 39 agencies that answered, priced or not. |   |   |   |   |
|   | All | Percent | 50 or fewer | Percent |
| Members sent the survey | 68 |   |   |   |
| Agencies that answered (percent of members) | 39 | 0.5735 | 26 |   |
| Base office in a rural county | 25 | 0.641 | 21 | 0.8077 |
| Certified EHR: yes | 14 | 0.359 | 9 | 0.3462 |
| Certified EHR: no, or no EHR | 23 | 0.5897 | 15 | 0.5769 |
| Certified EHR: agency does not know | 2 | 0.0513 | 2 | 0.0769 |
| Can send ADT messages now | 6 | 0.1538 | 2 | 0.0769 |
| Vendor sells ADT as an add-on | 28 | 0.7179 | 20 | 0.7692 |
| Cannot send ADT | 5 | 0.1282 | 4 | 0.1538 |
| Certified and can send ADT now | 6 | 0.1538 | 2 | 0.0769 |
| Certified but ADT is an add-on | 8 | 0.2051 | 7 | 0.2692 |
| Exchange: sends and receives now | 3 | 0.0769 | 0 | 0 |
| Exchange: view only | 15 | 0.3846 | 12 | 0.4615 |
| Exchange: no connection | 21 | 0.5385 | 14 | 0.5385 |
| No one on nights and weekends who could send a notice | 30 | 0.7692 | 26 | 1 |
| Has a vendor price | 34 | 0.8718 | 22 | 0.8462 |
| Typically learns of an unplanned admission within 2 hours | 0 | 0 | 0 | 0 |
| Typically takes more than 24 hours to learn | 20 | 0.5128 | 14 | 0.5385 |
|   | Median | Lowest | Highest |   |
| Hours before the agency learns of an unplanned admission | 25 | 6 | 43 |   |
| Staff minutes per notice | 8 | 4 | 15 |   |
| Part V assumption: share using certified technology | 0.9 |   |   |   |

**Sheet: Chart timing totals**

| Chart timing totals |   |   |   |   |
|---|---|---|---|---|
| Starts and resumptions of care at six volunteer agencies, visits September 8 to October 22, 2026. Counts are typed; percentages are formulas. |   |   |   |   |
| Hours after the first visit ended | Visits in office system | Percent | Reconciled list signed | Percent |
| Within 2 hours | 184 | 0.748 | 9 | 0.0373 |
| Within 4 hours | 192 | 0.7805 | 19 | 0.0788 |
| Within 24 hours | 246 | 1 | 157 | 0.6515 |
| Within 48 hours | 246 | 1 | 203 | 0.8423 |
| Within 72 hours | 246 | 1 | 220 | 0.9129 |
| Within 96 hours | 246 | 1 | 234 | 0.971 |
| Within 120 hours | 246 | 1 | 239 | 0.9917 |
| Visits counted | 246 |   | 241 |   |
| Median hours | 0.6 |   | 19.7 |   |
| "Reconciled list signed" means the nurse had compared the list with all sources, settled discrepancies with the prescriber, and signed. Five of the 246 visits are left out of that column because the patient left service before it was finished. |   |   |   |   |
| Medication discrepancies |   |   |   |   |
|   | Visits | Percent |   |   |
| Visits where the nurse found at least one discrepancy | 165 | 0.6707 |   |   |
| Visits were drawn at random within each agency, but the six agencies volunteered. Visit-level rows are not included; this tab gives totals only. |   |   |   |   |
