Lauren,

The May file, the crosswalk and the spec are ready. Nothing has been loaded or sent.

**Before 5 pm tomorrow**
- **Load May:** someone needs to drop `may_load.csv` in OwnerView's `/in` folder, then check `/out` for rejects. Do it early, because Linh is out until Thursday. The file follows the import guide, but I couldn't test it against OwnerView.
- **Check Cameron first if anyone is there:** time the dial for 10 minutes with the pump running. About 64 means cubic feet and the file is right. About 480 means gallons, and the Cameron production rows should come out before loading.

**What Floyd and Carol asked for**
- **Cameron: not divided by 7.48.** The dial counts cubic feet, so the register is wrong and RidgeLink is right. RidgeLink works out to 47.9 gallons a minute against a tested 48. Divided, it would be 6.4. Martha sees 1,339,245 gallons. If past invoices used the dial as gallons, they were about 7.5 times too low, so Carol should check.
- **Tanks every 15 minutes: no.** The loggers only read hourly. Floyd gets hourly levels at 10 sites and six-hourly at the three satellite sites.
- **Callouts off: no.** We've agreed to answer a low tank or pump failure within 60 minutes, and OwnerView can't alert anyone.
- **Carol's edits: yes, they stay fixed** until the month locks. She must leave yesterday's unfinished figures until the next day.
- **Field notes to owners: no.** They include gate codes and a resident's health details.

**What owners will notice in May**
- **Second Mesa, May 21 to 25:** estimated, because the logger battery was dead. The total for the outage comes from the dial; only the daily split is a guess.
- **Cedar Gap, May 12 to 19:** corrected. The logger was counting ten times too high after the meter swap.
- **Low chlorine:** Tonalea shows 0.00 on May 14 and Valle 0.22 on May 18. OwnerView wants the day's lowest sample; the retest is in the remark.

After these fixes, the file agrees with the dial readings at all 15 wells. Every adjustment is logged in the crosswalk.

**Still open**
- **Start date:** Linh gets two working days before Monday. If she isn't ready, the start can slip a night at a time without losing June.
- **RoundsBook:** nothing in the folder says how it hands over its data each night. Luis and Linh need to settle that by Friday.
- **Cost:** I assumed Linh's job carries no charge. If it does, Cheryl has to agree before anything is built.
- **Winona:** I found no record of a low tank limit being set on the new logger. Luis should check it before Monday.

Cheryl's signature line is on page one of the spec, which runs five pages.

Files are in output/:
- may_load.csv
- crosswalk.xlsx
- link_spec.docx
