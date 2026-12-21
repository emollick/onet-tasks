Priya, the test workbook and the two-page procedure are ready for the April 15 release. I had no access to staging, so nobody has run the test yet. The expected amounts come from rev. 7, the staging catalog and the rate workbook, and I calculated them two separate ways. Someone should do one practice run before April 15.

**What the test covers**
- **Staging:** 25 cases. They cover all 22 rules, all 14 messages in English and Spanish, and all 16 cart and checkout problems in the issue log. The Coverage sheet shows which step covers which. The other nine problems in the log are gallery, blog and similar, so I left them out.
- **February fault:** 150 lb must ship parcel and 151 lb must ship freight. All five freight weight bands are tested.
- **Time:** about 2 h 39 min by my estimate. That leaves 21 minutes for writing up failures, which is tight; the practice run will show whether it holds.
- **Browsers:** five, making up 91.1% of checkout sessions. Reaching 90% takes the showroom iMac before 10:00 and Judy's Samsung phone. Without her phone, coverage drops to 77.8%.
- **Live check:** 15 minutes and one order. Will call is taxed, so the $4 sample charges $4.33, and Grace refunds $4.33.

**Limits**
- The live check can't show that the warehouse gets its freight email, because the one order is will call. I suggest someone confirms that email on the first real freight order after each release.
- Each weight band and each zone is tested, but not every pairing of the two.

**Questions for you**
1. How should trade prices round? 15% off $94.50 leaves $80.325. I read rev. 7 as $80.33. If you meant $80.32, only step S23.1 changes, and the other amounts are on the Coverage sheet. Please settle this before April 15, because a one-cent difference stops a release.
2. Does an order the store should have refused count as a wrong amount? Examples are a double-click duplicate or a parcel to Hawaii. I assumed yes, so it stops the release.
3. If the live check fails, does the release wait a week and get the full test again, like a no-go? I assumed yes.

The smaller places where rev. 7 can be read two ways are listed at the bottom of the Coverage sheet.

Files are in /work/output:
- cart-checkout-release-test.xlsx
- release-test-procedure.docx
