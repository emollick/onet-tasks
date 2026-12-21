Brenda,

The revised note and the response to reviewers are ready for you to read. The hosting finding holds up, though it is smaller. The small-congregation finding does not, so I cut it.

**Results**

| | February version | Revision |
|---|---|---|
| Congregations compared | all 321 | 193 that own their building |
| Programs, hosts vs. non-hosts | 1.29 more | 0.95 more (95% CI 0.26 to 1.63), or 1.26 times as many |

- **Your February numbers:** I reproduced them exactly from the survey file before changing anything.
- **Small congregations:** The gap between hosts and non-hosts is 1.03 programs at 50 attenders and 0.85 at 300. Those two don't differ (p = .80).
- **Space-lending items:** Without the two items Reviewer 2 questioned, the gap falls to 0.63 programs. It is still significant (p = .03), but this is the weakest point, and both files say so.
- **Other checks:** Dropping income or adding attendance trend barely changes the estimate.
- **Response rate:** It is now 51.4 percent (AAPOR RR1), replacing 48.

**Please check these as you read**

1. **Income includes tenants' rent.** The codebook counts rent from other users of the building as income, so controlling for it could hide some of what goes with hosting. I followed Donald's model and disclosed this in both files. The ratio is 1.27 without income and 1.26 with it, on the same congregations.
2. **Passage on sharing arrangements.** I removed the lines about written agreements and terms "settled years ago," because the survey didn't ask about either. If they came from fieldwork, we could restore them with a source.
3. **New citations.** I didn't have Small, McRoberts or Mize at hand. What we say about them, and their reference entries, rest on Reviewer 2's account, so please check them against the originals.
4. **Policy advice.** It is gone entirely. The note now says the results don't support any.

The manuscript is about 3,200 words with three tables, within the limits, and both files are blinded. The page numbers in the response match my copy, so check them once more if you edit the manuscript.

I ran the models in Python, with clustered standard errors computed by the formula Stata uses. I didn't run them in Stata itself. The script is included for our records and is not for upload.

Minh

Files are in output/:
- RUS-26-041_manuscript_revised.docx
- RUS-26-041_response_to_reviewers.docx
- under_one_roof_models.py
