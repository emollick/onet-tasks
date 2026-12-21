Brenda,

Both files are ready: the form for Frank to import, and Andrea's test script. I can't open Larkfield from here, so the import itself is untested. I checked the form against the import guide's rules and ran every scored check in the script through its formulas in a simulation. The totals and alerts matched NP-07.

**The nurse must sign the check before charting the first dose.** If the dose goes on the MAR first:
- The open check turns into an "after" check.
- The precipitated withdrawal alert then has no score to compare with for that visit.
- The recheck task closes early.

The "time and score met" banner tells the nurse to sign first, and cases 12.7 to 12.9 show Andrea what happens. Please cover it with Andrea and Gregory before March 23.

**Four February totals were wrong:**

| Sheet | On paper | Correct | Effect under rev. 4 |
|---|---|---|---|
| 26-012, check 2 | 11 | 12 | 12 meets the starting score; 11 would not |
| 26-015, check 1 | 16 | 15 | None; pulse 100 scores 1, not 2 |
| 26-018, check 1 | 12 | No total | Tremor was left blank |
| 26-019, check 3 | 17 | 18 | Up 5 from before the dose, so it sets off the precipitated withdrawal alert; 17 hides it |

The term list says paper totals are typed into Larkfield after the visit, so these charts may need correcting too.

**For Dennis on Friday**
- At 25 or more with the wait met, the nurse sees both "Get the provider" and the "time and score met" banner, as section 6 is written. Sheet 26-017, check 2 is a real example. Is that what he wants?
- A check can't be signed until every required field, including all 11 items, is filled. If a patient leaves by 911 partway through, that check can't be signed. Where should the nurse chart it?

**For Frank**
- There are 14 new terms: items 2 to 11, the check time, the kind of opioid, whether last use is an estimate, and alcohol/benzo. Everything else uses existing terms.
- I set the lowest allowed respiratory rate and SpO2 to 0. The existing terms refuse a rate under 4 or an SpO2 under 50, which would block the breathing alert when it matters most. Case 7.9 tests this.
- Andrea needs a test provider sign-in to see the provider pop-ups, and buprenorphine orders on the patients listed on her first page.

The other alerts wait until respiratory rate, SpO2 and alertness are entered, so that nothing else shows with the breathing alert.

The script has 97 cutoff steps, then the 23 February checks and their 9 doses. Its last sheet shows which cases cover each alert and cutoff.

Files are in output/:
- FRM-0044_COWS_import.xlsx
- FRM-0044_COWS_test_script.xlsx
