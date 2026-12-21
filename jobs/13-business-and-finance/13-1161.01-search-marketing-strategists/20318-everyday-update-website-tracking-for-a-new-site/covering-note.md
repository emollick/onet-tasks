Monique,

The Tag Manager import file and the updated tracking plan are ready. I checked the import file offline against the sample events in Omar's notes and every link on his three saved pages. Each one set off the right tags once, with the right branch, product line and document type. I couldn't load it into Tag Manager itself, so Omar's staging test is the first real run.

**Why the counts doubled**
- **Page views:** Lamplight's LinkedIn work on March 10 added a second page view tag. I removed it.
- **File downloads:** our PDF tag, added June 2, counts the same clicks GA4 already counts by itself. I kept ours, and you turn off GA4's automatic one.
- **After launch:** expect about 27,000 page views and 675 downloads a month at current traffic. That is the true level, not a drop. To compare with past months, halve page views for April to September and downloads for June to September. March is only partly doubled.

**What you need to do in GA4** (details are in the GA4 Settings tab)
1. **By Friday, October 30:** create the seven new custom dimensions. GA4 won't fill them in for earlier dates.
2. **Launch morning, right after Omar publishes:**
   - Turn off the automatic Site search and File downloads.
   - Unmark `chat_open` as a key event.
   - Archive Chat agent.
3. **Before Omar tests:** turn off automatic File downloads in the dev property too, if it is on there. Otherwise he will see every download twice.

**For Omar**
- Overwrite wipes out anything changed in the container since his October 13 export, so nobody should edit it before he imports.
- He should publish at the same moment the site switches over. The new quote tracking doesn't work on the old site, and the old tracking doesn't work on the new one. A gap would cost Wanda conversions.
- The Google Ads and LinkedIn tags use their live IDs on staging too. He should test in a private window that didn't come from an ad.

**What the reports won't show**
- **Builder opens by hose type:** the site sends no hose type until an assembly is finished. Homer will get total opens, then finishes and quote requests by hose type.
- **New or existing customer:** that question isn't marked required on the saved quote page, so some quotes may show "(not set)". Please ask Omar whether the form enforces it.
- **Quotes with several items:** they count under the first item's product line.
- **Past calls by branch:** the old setup didn't have Baytown's new number, Freeport or the after-hours line. Any clicks on those were counted as "Other".

I made two small additions. Reporting Needs has a new column showing where to find each answer in GA4. There is also an extra event for Add to quote in the builder. The plan uses November 2 as the change date, so update it if launch moves.

Files are in output/:
- GTM-WK7B4NQ_container_import.json
- BBH_tracking_plan.xlsx
