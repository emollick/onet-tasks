**From:** Marilyn Griffin, Manager, GIS and Location Services
**To:** Luis Palmer, GIS Applications Specialist
**Cc:** Abebe Myers; Randy Howard
**Date:** Monday, August 24, 2026
**Subject:** Dig ticket screening routine

Mr. Palmer,

Please build the routine that will sort the Authority's incoming dig tickets. It replaces the buffer button in the desk viewer. From September each ticket will be marked CLEAR, LOCATE or REVIEW as defined in procedure DP-14, and CLEAR tickets will be answered automatically with no one looking at them.

I need four things by Wednesday:

1. **The routine**, in Python, with its settings in a separate file so that Locating can change a distance without touching the code. One command should take a week's ticket file and the facility files and produce items 2 and 3. The desk machines have Python 3 with pandas, openpyxl, shapely and pyproj. Please include a short note on how to run it.

2. **The results for August 17 to 21**, as a CSV with one row per live ticket and these columns: TICKET_NO, REV, DISPOSITION, REASON, FACILITY_ID, DISTANCE_FT.

3. **A map page for the desk**, as a single HTML file. Mr. Howard's two technicians will work from it all day. They need to find a ticket, see its work area against our pipes and structures, see why it was sorted as it was, and work through the REVIEW list. The desk machines cannot reach the internet. Please keep the disposition colors from the present viewer.

4. **A memo to Brittany Wallace**, Director of Field Operations, as a Word document of no more than two pages. She will sign the new screening distances into DP-14 on the strength of it. Tell her what distances you recommend and why, how they perform against last year's tickets, what share of tickets we can expect to clear automatically, and what that leaves for the field crews and the desk. The budget request told the Board that 60 percent would clear automatically, and she will have to report against that figure.

The folder holds last week's tickets, a year of closed tickets, the facility layers, the crews' offset readings, the damage log, the as-built posting log, DP-14 and the present viewer's configuration. Mr. Myers has written a field guide to the extracts. Mr. Howard's note of August 20 gives his staffing limits and his own view on the distance.

Thank you for your attention to this.

Marilyn Griffin
Manager, GIS and Location Services
Straits Regional Water Authority
mgriffin@straitsregionalwater.org
