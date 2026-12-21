Patricia,

Form A and the sensor location drawing for SO-26118 are complete at Rev A, issued for check. One design covers all three drives. Every monitoring device is in stock in the quantity needed, with no special orders. The levels come from the STEADY scans only, so voided scan 86 is out. All overall-vibration Alerts are under the 0.250 in/s limit.

**For Doris Spencer**

| Result | Conditions | Why |
|---|---|---|
| **Slows to 36 Hz** | High torque Alert, sump or bearing B temperature Alert, any one vibration channel or band at Danger, ferrous count Danger | Lower speed takes load and heat off the part at risk. |
| **Stops** | Torque at 150 %, overall vibration Danger on two channels, sump 200 °F, bearing B 225 °F, lube pressure below 10.3 psi, broken input coupling, loss of monitor power | Damage would be quick, or low speed would not help. |
| **Must not slow** | Lube pressure Alert, low oil level, water in oil | The oil pump is gear driven. Pressure falls from 37.9 psi at 60 Hz to 20.6 psi at 36 Hz. Cooler oil also holds less dissolved water. |
| **Alert only** | Low torque, vibration Alerts, ferrous count Alert, sensor faults | There is no load to take off, or the sign is too early to give up oxygen. |

Her dissolved-oxygen loop should not slow a drive that has a lube pressure Alert. The full reasons are on sheet 5, with a summary below the table. Sheet 1 also shows our stock counts, so Adaeze may want to look at that before she sends the form.

**For Tuan to decide at check**
1. **Is the low-speed trip logic acceptable?** A failed speed pickup looks the same as a broken coupling, and the DM-4 cannot tell them apart. ES-417 says a failed sensor must not trip the drive. I therefore made the trip need low output torque as well. After a start it cannot act for 40 s. A bench check for the panel shop is on sheet 5.
2. **Where does the torque receiver mount?** The GA shows no place for it. I drew a bracket on the front of the base above the gauge section.

**Before fitting**
- **Monitor pad (J1):** Measure the holes. The GA draws them 12 x 10 in, but its schedule and the enclosure call for 14 x 12.
- **Parts not on the stock list:** The shops need to find conduit and fittings, the receiver bracket, and pipe nipples for the debris counter.

**Limits to know about**
- **Lube pressure:** There is one fixed Alert for all speeds. At 60 Hz, pressure must fall by more than half before it alarms.
- **Lost impeller blade:** One lost blade may leave about 75 % torque, which is above the 70 % Alert.
- **Shaft 3 vibration (1X band):** It may read higher on site, because the test stand had no impeller. Check it at commissioning.

"Prepared by", "Checked by", the drawing sign-offs and the dates are blank for you to fill in. I added the drawing's DXF in case Tuan wants changes.

Files are in output/:
- SO-26118_Form_A_Monitored_Drive_Design_Sheet_RevA.xlsx
- 3350-GA-01-CM-SO-26118_RevA_Sensor_Locations.pdf
- 3350-GA-01-CM-SO-26118_RevA_Sensor_Locations.dxf
