# Build a hospice referral diagnosis reference workbook: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/29-healthcare/29-2072.00-medical-records-specialists/22879-everyday-build-a-hospice-referral-diagnosis-reference/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/29-healthcare/29-2072.00-medical-records-specialists/22879-everyday-build-a-hospice-referral-diagnosis-reference/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [Troupville\_HR-02\_corrected\_codes\_FY2026.xlsx](output/Troupville_HR-02_corrected_codes_FY2026.xlsx) · Excel workbook, 22 KB

## The covering note the AI wrote with it

Andrea,

The workbook is ready: all 42 items in your numbering, looked up in the FY 2026 extract. 26 need a code change (counting item 22, where one of its two meanings changes) and 16 stay as they are. New codes alone won't stop the returns: 6 of your 11 came from wordings the doctors have to change.

**The three tabs**
1. **Not on line 1** is your page to tape up (one page). It lists vascular dementia, senile dementia, cachexia, failure to thrive, debility, and old age/frailty, with what to write instead.
2. **Codes to load** is for Tiffany and Dr. Ellis (4 pages). It has old and new codes, book titles, keep or change, terminal line yes or no, and extract pages.
3. **What to write** is for the exam rooms (7 pages). It has the wording for a better code, what goes ahead or along, and what the book counts as the same or a different disease.

**Before Tiffany loads**
- **Split items 22 and 34 into two picks each.** Each wording means two things, so I coded both, as A and B.
  - "COPD / emphysema" is COPD with emphysema (22A, J43.9) or COPD without it (22B, J44.9).
  - "Metastatic lung ca" is cancer that started in the lung (34A) or spread to it (34B).
- **Take the six "NO" items off the line 1 list.** Offer them only for lines 2 to 4.
- **Add a second cachexia pick, "Cachexia due to ___," loaded as E88.A,** also for lines 2 to 4. The book's title is "Wasting disease (syndrome) due to underlying condition." The code loaded now, R64, is only for cachexia with no cause given. Without the new pick, a doctor who follows the taped page still sends the wrong code.
- **Items 18 and 21 need three codes, and your export shows two slots.** If Tiffany can't add a third, type the last code on line 3 by hand: N18.4 for item 18, J44.1 for item 21.

**How I read the unclear ones**
- **Item 8, "Parkinson's with dementia":** Parkinson's disease. Lewy body dementia, or dementia with parkinsonism, is G31.83 with F02.80.
- **Item 11, right hemiplegia:** right side dominant, which is the book's default. A left-handed patient is I69.353.
- **Item 12, dysphagia after stroke:** R13.10 stays on line 2 only until the provider names the swallowing phase.
- **Items 34B and 37, spread to the lung or brain with the primary not known:** the metastasis goes first because I assumed care is for the metastasis. The usual order is primary first, so Dr. Ellis may ask; the rule is on extract page 2.

**For Friday's meeting**
- **Hypertension changes the first code.** For heart failure (14, 16, 17) and ESRD (26), a hypertension code goes ahead. For ESRD, so does a diabetes code. Providers should write yes or no for each. For ESRD they should also say whether there is heart failure, because that changes the hypertension code.
- **Vascular dementia needs its cause named.** If there was no stroke, or it left no deficit, the doctor should name the cerebrovascular disease and call us for the code. Those codes are not in the extract.
- **The examples show wording only.** The physician decides the terminal diagnosis, and the chart has to support it.

These codes are from the October 2025 edition. Have the list rechecked when the new one takes effect October 1, 2026, and ask us about any mid-year update before then.

Questions on any code: Coding Desk, 229-555-0171.

Attached: Troupville_HR-02_corrected_codes_FY2026.xlsx

Adaeze Bishop
Coding Desk, Alapaha Hospice & Home Care
