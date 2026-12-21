R32 TRIP EXPORT - FIELD NOTES
Scheduling / K. Martin ext. 2214
Booking SC26-06, effective Sun 06/07/2026. Pulled 05/11/2026 4:52 PM.

One line per trip per timepoint. The file comes out in block order (the order
each bus does its work), service key by service key. That is how the garage
needs it.

TRIP_NO   Unique in the booking. Weekday 1xxx, Saturday 6xxx, Sunday 7xxx.
SVC_KEY   WKD = Monday-Friday   SAT = Saturday   SUN = Sunday
BLOCK     One bus's day.
VARIANT   32A  Laurel St - Hopkins via Garners Ferry Rd
          32B  Laurel St - Leesburg Rd Park & Ride
          32X  Express, Laurel St - Hopkins
          32   Garners Ferry Rd only, does not go past the Transfer Center
          DH   Deadhead
DIR       OB = outbound, away from downtown   IB = inbound, toward downtown
SEQ       Order of timepoints within the trip.
TP_CODE   See the timepoint workbook. GARG = the garage.
ARR DEP   Arrive and depart, 24-hour, whole minutes. The clock keeps going past
          midnight so a service day stays together: 24:15 is 12:15 AM.
          First timepoint has no ARR, last timepoint has no DEP. If the two
          match, the bus doesn't wait there.
REV       1 = in service   0 = not in service
NOTE      SCH = school days only (Richland calendar, next in session Mon 08/17)
          FRI = Friday service day only
