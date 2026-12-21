# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Fall\_feed\_F26-01\_note.docx

[Open the file](output/Fall_feed_F26-01_note.docx) · Word document, 38 KB

#### Fall GTFS feed F26-01: what is in it and what we need from you

**To:** Evelyn Harvey, Selam Yoshida, Miguel Simmons **From:** GIS & Service Data **Date:** September 18, 2026

**mogollon_gtfs_F26-01.zip** is built for the 5:00 AM load on Friday, September 25. It holds the current timetable through Sunday, October 4, then all six routes from Monday, October 5 to Sunday, April 4, 2027, with the holiday schedules in Bulletin 26-31. **October is sound. From November 1, three links at Flagstaff stop working and need an operations decision by Friday, October 2.**

##### Selam to decide: Flagstaff, November 1 to March 13

Navajo Nation clocks go back on November 1; Phoenix, Flagstaff and Hopi clocks do not. Trips that start on the Navajo Nation keep their posted departure, so they reach Flagstaff an hour later by the Flagstaff clock. It reverses on March 14.

[TABLE]

Every trip stays in at its posted time because the bulletin fixes departures for the whole booking. But as blocked, 106 and 401 have no coach in time on those dates, and Flagstaff has no spare before noon. Trip 107, the return of 106, is on the same coach.

##### What we decided

- **Clocks.** Apps should show the local time at each stop. Inside the file every time is on the Phoenix clock, so a 10:15 AM at Tuba City reads 09:15 in October. During daylight time, 602 is filed as 11:10 PM the evening before. Both are correct; please do not adjust them.

- **Times that move on November 1.** Riders down the line will see new times. For example, 402 leaves Second Mesa at 7:25 AM instead of 6:25, and 401 reaches Window Rock at 12:20 PM instead of 1:20.

- **Holbrook.** Stop 3104 is now the Travel Center. Hopi Drive is a separate stop, 3104-HOPI, until October 4. Riders who saved Holbrook will see no departures under it from the load until October 5.

- **Payson.** The stop list coordinates were in the wrong map zone. We corrected them, and they match the pole in the live feed.

- **Wheelchair boarding** at Moenkopi, Keams Canyon and St. Michaels shows as “no information” because those stops have not been assessed.

- **Black Canyon City** shows as phone-ahead pickup. The two-hour notice is not in the file because the house rules list no file for it. The validator may warn about this.

##### Who needs to do what

| **Who**    | **Action**                                                                                                                                                                                                    | **By**             |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| **Evelyn** | Have the web team run the MobilityData validator (we have run our own checks, not that tool) and confirm the trip planner shows 401 reaching Tuba City at 10:15 AM on October 7. Send us anything it reports. | Wed, Sep 23, noon  |
|            | Keep “one-seat ride to Phoenix” off the clinic cards, or limit it to travel through October 31 and from March 14, until Selam decides.                                                                        | Before cards print |
|            | Hold the October 16 load slot for a corrected file, F26-02. We will send it on October 9.                                                                                                                     | Fri, Sep 25        |
| **Selam**  | Decide the three Flagstaff links above. October 16 is the last load slot we know of before November 1.                                                                                                        | Fri, Oct 2         |
|            | Have the Holbrook Travel Center pole ready by Sunday night, October 4. The bulletin names 302 as the first coach, but 602 is due there at 12:40 AM Monday.                                                    | Sun, Oct 4         |
| **Miguel** | Reissue the trip tables and blocks for November 1 to March 13 to match Selam’s decision. The current tables show opening-week times only.                                                                     | Wed, Oct 7         |

## mogollon\_gtfs\_F26-01.zip

[Open the file](output/mogollon_gtfs_F26-01.zip) · ZIP archive, 155 KB

```
agency.txt  (166 bytes)
stops.txt  (1,573 bytes)
routes.txt  (476 bytes)
trips.txt  (4,153 bytes)
stop_times.txt  (20,329 bytes)
calendar.txt  (729 bytes)
calendar_dates.txt  (1,848 bytes)
shapes.txt  (468,945 bytes)
transfers.txt  (402 bytes)
feed_info.txt  (223 bytes)
```
