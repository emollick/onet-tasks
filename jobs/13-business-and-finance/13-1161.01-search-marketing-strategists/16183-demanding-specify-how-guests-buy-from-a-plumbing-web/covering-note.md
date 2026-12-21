Joshua,

The specification and the load workbook are ready. Each rule has an ID and a pass test, and section 1.2 lists every design 0.6 section that changes. Of the 171 pilot items, 143 open to guests. The other 28 stay account-only, with reasons in Appendix A.

**The five open points**
1. **Price:** one guest price everywhere, shown without a ZIP. Google has to see on the page the same price as in the feed, and your zones cover only seven states.
2. **Kelthorne:** the same price on the page and in the cart. Kelthorne allows a cart discount, but Google would not list the items. It would also breach the Schools Council agreement on two models.
3. **Free shipping:** $149, on 104 marked items. That is the lowest amount that passes Gerald's 14% test, at 15.5%; $99 gives 13.0%. Wexcombe and Schools Council items never ship free.
4. **Card details:** Option B, the Corbel hosted page. Option C would move us off SAQ A, which Judy will not sign.
5. **Tags:** none in checkout. Your server reports the checkout steps instead, so the media and UX teams still see where shoppers leave.

**Dates that affect your plan**
- **October 19:** the WELCOME10 cards go out three weeks before we open and say "see site." The exclusions page has to be live that day.
- **November 2:** I propose putting guest pages and a working checkout live then. Google needs time to review items, so pages that first appear on November 9 are unlikely to be listed that day. You and Yolanda need to agree this by October 12.

**For testing:** set the store date to November 9 and load the September 11 stock. With live stock, QA-14 will probably come out differently.

**Still to confirm (section 12 has names, dates and what to build meanwhile)**
- Gerald has to sign the $149, and Judy has to confirm SAQ A with the card bank.
- I wrote the legal, PCI and Google requirements without looking them up. Sophia should check the legal citations before product pages are final.
- Some required page content was not in the folder, including EnergyGuide labels, warranty terms, pump curves and California warnings. Add to Cart stays off for any item that is missing a required field.

**My assumptions**
- The "first web order" check for WELCOME10 matches on email or delivery address.
- Discounts round to the nearest cent on each line.
- I wrote the page and feed titles from the item descriptions, so Merchandising should look them over.

The files are in `output/`:
- `commerce_specification_v1.0.docx`
- `commerce_load_workbook_v1.0.xlsx`
