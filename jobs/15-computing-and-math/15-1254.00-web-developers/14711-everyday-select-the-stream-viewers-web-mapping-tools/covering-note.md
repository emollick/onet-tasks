Theresa,

I've prepared the recommendation for the committee (a five-page Word document) and the fee workbook.

**Recommendation:** build the viewer with MapLibre for the map library and our own copy of OpenStreetMap for the basemap. Use Halyard Maps for address search and Chart.js for charts. Together they meet every "must" requirement except accessibility, which no shortlisted tool provides and we would have to build. The Watch would pay $360 in outside service fees each year.

| Setup | Year 1 | Year 2 | Year 3 | Within $1,200 every year? |
|---|---|---|---|---|
| Staying with Google | $3,637 | $4,349 | $5,144 | No |
| Moving to Mapbox | $574 | $899 | $1,276 | No |
| Halyard for both | $960 | $1,170 | $1,530 | No |
| **Own basemap, Halyard search** | **$360** | **$360** | **$360** | **Yes** |

The grant also rules out the Google and Mapbox map libraries, because neither has an approved open-source license. Halyard for both is the close alternative, and the document explains that trade-off.

**To settle before you sign Halyard's quote, which is open until April 30:**
1. **How does Halyard count a search?** I assumed every suggestion request counts, about 60 units for a typical search. If picking a result counts too, year 3 becomes $420. If a whole search counts as only 10 units, Halyard for both would come in just under the limit in year 3, at $1,170. Our own basemap would still be cheaper.
2. **Can we have a test key from April?** The quote starts July 1, and the price hold runs from that date.

**To finish before building starts:** the grant's component list has the ten main items with exact versions and licenses. We still need to add the smaller libraries bundled inside MapLibre and Chart.js, plus any map icons and file-conversion tools. The finished list has to reach the Fund before building begins in April.

**My additions for the committee:** I ask it to let you move to Halyard's $90 plan in any month when searches may outgrow the $30 one. Even a full year on that plan would cost $1,080. I also suggest the MIT license for the viewer's own code, but that choice is the Watch's.

**For Martha:** the growth figures to change are the blue cells at the top of the Summary sheet, and everything else recalculates. Build cost and support hours are not included.

Files are in output/:
- Stream_Viewer_Tools_Recommendation.docx
- Stream_Viewer_Service_Fees_2026-2029.xlsx
