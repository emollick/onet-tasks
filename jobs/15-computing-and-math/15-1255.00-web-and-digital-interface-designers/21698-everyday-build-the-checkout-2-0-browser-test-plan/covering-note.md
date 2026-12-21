Winona,

The R26.4 test plan is ready for Friday, as one workbook with the same tabs and columns as R26.3. Run sheets and Actuals are blank.

**The stock lookup problem from September still can't be tested.** The spec says slow or failed stock lookups were covered in R26.3. They weren't, and Dwight's catalogue has no stub for them. I've written the case (CO-T54) and held it. If Dwight adds the stub by the morning of Wednesday the 18th, it fits cycle 1 on all six full-test devices. After that, the counter tablet run moves to December 1.

- **Coverage:** there are 13 browser and device combinations, 97.6% of checkouts. Chrome on Mac is now 5.8%, so it moves up to the full set. The lab Mac isn't free until Wednesday the 18th, and the schedule allows for that.
- **Cases:** there are 53, nine of them Core. I checked them against the spec, wireframes and catalogue. Every requirement, stub scenario and message has at least one case in Traceability.
- **Failure cases:** the slow, refused and failed answers run on phones, the counter tablet and desktops. The exception is card failures on the counter tablet, where card fields never load.

| | Runs | Hours planned | Hours agreed |
|---|---|---|---|
| Cycle 1 | 327 | 47.2 | 70 |
| Cycle 2 | 116, plus room for 34 retests | 25.4 | 43 |
| Release morning | 12 | 2.5 | 3 |

Nobody is over their hours on any day. These cases are longer than the Quick Order ones, so runs may take longer than the R26.3 times. Cycle 1 still fits if they take up to about 29% longer. Willie runs out first.

**Questions for Joan on Friday**
1. At the counter, should the card be run before Review? The wireframe shows it that way. If tax is down or stock changes, the customer has already paid for an order that can't be placed yet.
2. Is a Saturday pickup order ready on Monday, and are branches open on Friday, November 27? I assumed yes to both.

**Needed from others**
- **Dwight, before Monday:** do testers signed in to the same account share a cart? If so, we need copies of the accounts.
- **Dwight:** the address and tax stubs only fail at once. We need slow versions to test the 5-second waits.
- **Brian, by December 7:** the counter tablet must be switched from staging to the live site, and we need a live sign-in with terms for the release check.
- **Brian, before Tuesday the 17th:** can Willie edit the web address in counter mode? Two of his cases need it.

The Summary tab has the full list of open points, including two for Jose on the wireframes and the ZIP keypad.

Alejandra

Files are in /work/output:
- R26.4_test_plan_Checkout_2.0.xlsx
