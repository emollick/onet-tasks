**To:** Guadalupe Gordon
**Cc:** Joan Begay, Rachel Rivera
**Subject:** BAE system files, data as of June 30, 2026

Guadalupe,

The three Broken Arrow East files are ready. The two CSVs can be loaded without further editing. I recalculated both from the source extracts by a second method, and the results matched.

**Load counts**

| File | Rows, excluding header | Check |
|---|---|---|
| Availability | 5,959 | 4,052 on technology 40 and 1,907 on technology 50, covering 5,387 locations |
| Subscription | 89 | 2,336 subscriptions, of which 2,259 are residential |

**Change from the December filing (Rachel, for your certification)**

| County and technology | Prior | This filing | Change | Reason |
|---|---|---|---|---|
| Tulsa, HFC | 1,346 | 1,344 | -0.1% | None required |
| Tulsa, fiber | 339 | 613 | +80.8% | FS304 released 05/11/2026 |
| Wagoner, HFC | 2,943 | 2,708 | -8.0% | BA210 retired 03/20/2026, replaced by FS305 |
| Wagoner, fiber | 658 | 1,294 | +96.7% | FS305 released 01/26/2026 and FS303 released 02/16/2026 |

- **BA210 figure:** The "about 244 records" in the control sheet is the number of serviceable locations inside BA210 on the current Fabric. I did not have the December file by area. If you need the exact number removed, it has to come from that file.

**How I treated some items**

- **Not reported:** FS307, FS308 and FS309 were not released by June 30. FS309 is forecast for July 20 and already has pending orders, so it falls in the next filing.
- **HFC top speed:** Connect 2 Gig is in the plan table but does not launch until August 3, so it does not set any reported speed.
- **Exceptions:** 92 were open at June 30, and 54 of those withhold a record. Seven locations with open CX or EZ exceptions are reported because they have an active Internet customer on that technology.
- **Billing:** 13 accounts had no LOCATION_ID. I matched all 13 to the Fabric by service address.

**Before it is filed:** the "Prepared by" line on the control sheet has Lucas's name, but the date is blank and needs to be filled in.

Lucas Welch
GIS Technician

Files are in output/:
- BDC_20260630_BAE_availability.csv
- BDC_20260630_BAE_subscription.csv
- BDC_Control_Sheet_BAE_20260630.xlsx
