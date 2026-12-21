RentalDB extract for the Thursday, June 11, 2026 close
Pulled Friday 06/12/2026, 09:10 - 09:40. Comma separated, header row, times are local (Pacific).

Customer, RentalOrder, OrderLine, Asset and EquipType come from a point-in-time
restore to Fri 06/12 02:00:00. LEGACY_CLOSE was taken out of the replay for the
night of the 11th, so the last close in these tables is the one for Wed 06/10
(ran 23:30 on the 10th). Anything that run billed is already in OpenBalance and
DaysBilledThisWk, and so is everything the counter keyed up to 02:00.

ScanStaging comes from the live table at 09:00 Friday and holds every scan since
the 06/10 close. ProcessedFlag is shown as it would stand with no close on the 11th.

File              Rows   Which rows
Customer.csv       412   all
RentalOrder.csv    685   orders with a line out, plus Friday 06/12 pickups still in RES
OrderLine.csv     4982   serialized lines in status OUT. RES lines not included
Asset.csv         4958   items on those lines, plus items scanned
EquipType.csv     3480   all
ScanStaging.csv   1624   06/10 23:30 to 06/12 09:00
