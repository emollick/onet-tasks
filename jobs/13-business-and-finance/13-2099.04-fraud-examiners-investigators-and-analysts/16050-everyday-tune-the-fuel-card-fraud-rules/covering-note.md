Rebecca,

The v4.3 rule workbook and LP-114 Rev G are done. Re-run on the June 1 to August 30 purchases, v4.3 gives 194 alerts, or 14.9 a week against 134.8 under v4.2. All 17 confirmed cases trip at least one rule, including 059, 061 and 062. My copy of the v4.2 rules matched the alert log exactly, all 1,752 alerts.

| Rule | v4.2 | v4.3 | Alerts before | Alerts after |
|---|---|---|---|---|
| R01 Over-tank fill | 250 gal | Over 105% of that truck's own tank | 236 | 18 |
| R02 Repeat fill | Any two fills in 12 hr | Fills in 12 hr add up to over 105% of the tank | 528 | 36 |
| R03 Truck not at pump | 2 mi | 15 mi | 277 | 42 |
| R04 Cash advance total | $300 in 7 days | $500 in 7 days | 254 | 48 |
| R05 Gasoline | Any | No change | 13 | 13 |
| R06 Night fill | 150 gal | Retired; no case of its own two tunings running | 365 | 0 |
| R07 Over-tank reefer fill | 50 gal | 55 gal | 79 | 7 |
| R08 Reefer fuel, no reefer trailer | None | New; catches 061 and 062 | 0 | 30 |

- **Kenworths:** R01 now reads each truck's tank size, so normal fills on the 300 gallon trucks no longer alert. The same change catches the day cab in 059.
- **Roadhaven:** R02 adds the swipes together instead of ignoring repeat swipes at one stop. One purchase in case 055 was a third Roadhaven swipe within 24 minutes, and ignoring those swipes would have missed it.

**Please look at these**
1. **Unit 4480 needs a review now.** It bought reefer diesel five times with a dry van on (136 gallons, $431), all under the same driver ID. That is the same pattern as 061 and 062, and it is not on the case list. It could still be trailer records posted late. Six other units did this once each. Nobody has reviewed any of the 11 purchases, so the Backtest tab shows them separately and does not count them as false alarms.
2. **The average is under 20, but two weeks were not.** The weeks of August 3 and August 10 had 25 and 29 alerts. More than half of those were on confirmed case purchases.

**For Tyrone**
- R01 and R02 now need the tank size from the unit master, and a truck with no tank size there will not alert. All 336 units have one today. I added a line to LP-114 section 6.2 to check this when tractors are added.
- R08 alerts when the trailer type is blank. No reefer purchase had a blank this quarter, so that part is untested.

**Also changed**
- I added two lines to the Fields tab, for tractor tank sizes and the Roadhaven limit.
- In LP-114, the R07 "gallon or two over" reason for closing as a false alarm is gone, because it can't happen at 55 gallons.
- George's approval is blank in both files. The Change log shows N. Grant under "Made by", as in past versions.

**Question for you**
- Is $500 right for R04? It produces 39 alerts outside the cases, about three a week. At $600 that falls to 4 and both cases are still caught, but both reached only $625 on the second advance. I chose $500 because LP-114 says to leave room for a thief who takes a little less.

Files are in output/:
- fuel_card_rules_v4.3.xlsx
- LP-114_Fuel_Card_Alert_Review_rev_G.docx
