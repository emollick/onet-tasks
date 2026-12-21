# Design self-monitoring for an aerator gear drive

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › everyday assignment for O\*NET task 19654

> **O\*NET task:** Design self-monitoring mechanical systems, such as gear systems that monitor loading or condition of systems to detect and prevent failures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose sensors, set alarm and trip levels, and draw sensor locations so three wastewater aerator gear drives can detect trouble and protect themselves. |
|:---|:---|
| Employer (invented) | Chiwapa Process Equipment, Inc., Tupelo, MS |
| To hand over | Excel monitoring design sheet and one-page sensor location drawing (PDF) |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **35 minutes**, so 97.8% of a person's time is saved (three judges: 25 minutes, 35 minutes, 42 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order ENG-26-0417**
>
> **Opened:** Monday, 10 August 2026  
> **Requested by:** Patricia Foster, Engineering Manager (pfoster@chiwapaprocess.com)  
> **Assigned to:** Mechatronics Engineering  
> **Order:** SO-26118, Luxapalila Paperboard LLC, three CPD-3350 aerator drives with Option CM  
> **Required by:** Friday, 14 August 2026, 12:00
>
> **Subject:** Monitoring design for the CPD-3350 drives on SO-26118
>
> The first drive, serial 3350-118, has passed its loaded run. Please complete the monitoring design so that Assembly can fit the sensors and the panel shop can load the DM-4 monitors. One design will cover all three drives.
>
> The design is to follow ES-417 Rev D. The gear data sheet, general arrangement, run test record, stock list and order data sheet are attached.
>
> Please issue the following:
>
> 1. **Form A, Monitored Drive Design Sheet (.xlsx).** Complete every sheet of the attached blank. Add rows where they are needed, and leave the calculations live. Edward Castillo's panel shop will key the values straight into the monitors.
> 2. **Sensor location drawing (.pdf, one sheet).** Build it on 3350-GA-01 Rev B. The GA is attached in DXF and PDF. Assembly will work from a D-size print on the floor.
>
> Devices are to come from the stock list. We ship on 18 September, and there is no time for a special order.
>
> Please give particular care to the runback decisions. Doris Spencer at Luxapalila has asked which conditions will slow the drive, which will stop it, and why. Her comments are in section 5 of the order data sheet. Adaeze Dixon will send her the completed Form A, so the reasons must be clear to a controls engineer who does not work with gearboxes.
>
> Please leave the "Checked by" line open. Tuan Begay will check the package before release.
>
> P. Foster
>
> **Attachments**
>
> - ES-417_RevD_Monitored_Drives.docx
> - ES-417_Form_A_blank.xlsx
> - GDS-3350_RevE_Gear_Data_Sheet.pdf
> - 3350-GA-01_RevB.dxf
> - 3350-GA-01_RevB.pdf
> - TR-26-0804_Loaded_Run_Test.xlsx
> - Monitoring_Stock_List_2026-07.xlsx
> - SO-26118_Order_Data_Sheet.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [3350-GA-01\_RevB.dxf](inputs/3350-GA-01_RevB.dxf) · CAD drawing (DXF), 101 KB
- [3350-GA-01\_RevB.pdf](inputs/3350-GA-01_RevB.pdf) · PDF, 379 KB
- [ES-417\_Form\_A\_blank.xlsx](inputs/ES-417_Form_A_blank.xlsx) · Excel workbook, 14 KB
- [ES-417\_RevD\_Monitored\_Drives.docx](inputs/ES-417_RevD_Monitored_Drives.docx) · Word document, 42 KB
- [GDS-3350\_RevE\_Gear\_Data\_Sheet.pdf](inputs/GDS-3350_RevE_Gear_Data_Sheet.pdf) · PDF, 8 KB
- [Monitoring\_Stock\_List\_2026-07.xlsx](inputs/Monitoring_Stock_List_2026-07.xlsx) · Excel workbook, 10 KB
- [SO-26118\_Order\_Data\_Sheet.pdf](inputs/SO-26118_Order_Data_Sheet.pdf) · PDF, 4 KB
- [TR-26-0804\_Loaded\_Run\_Test.xlsx](inputs/TR-26-0804_Loaded_Run_Test.xlsx) · Excel workbook, 54 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [3350-GA-01-CM-SO-26118\_RevA\_Sensor\_Locations.dxf](output/3350-GA-01-CM-SO-26118_RevA_Sensor_Locations.dxf) · CAD drawing (DXF), 182 KB
- [3350-GA-01-CM-SO-26118\_RevA\_Sensor\_Locations.pdf](output/3350-GA-01-CM-SO-26118_RevA_Sensor_Locations.pdf) · PDF, 670 KB
- [SO-26118\_Form\_A\_Monitored\_Drive\_Design\_Sheet\_RevA.xlsx](output/SO-26118_Form_A_Monitored_Drive_Design_Sheet_RevA.xlsx) · Excel workbook, 102 KB

3350-GA-01-CM-SO-26118\_RevA\_Sensor\_Locations.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="3350-GA-01-CM-SO-26118_RevA_Sensor_Locations.dxf, page 1" width="420"></a>

3350-GA-01-CM-SO-26118\_RevA\_Sensor\_Locations.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="3350-GA-01-CM-SO-26118_RevA_Sensor_Locations.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Patricia,
>
> Form A and the sensor location drawing for SO-26118 are complete at Rev A, issued for check. One design covers all three drives. Every monitoring device is in stock in the quantity needed, with no special orders. The levels come from the STEADY scans only, so voided scan 86 is out. All overall-vibration Alerts are under the 0.250 in/s limit.
>
> **For Doris Spencer**
>
> | Result | Conditions | Why |
> |---|---|---|
> | **Slows to 36 Hz** | High torque Alert, sump or bearing B temperature Alert, any one vibration channel or band at Danger, ferrous count Danger | Lower speed takes load and heat off the part at risk. |
> | **Stops** | Torque at 150 %, overall vibration Danger on two channels, sump 200 °F, bearing B 225 °F, lube pressure below 10.3 psi, broken input coupling, loss of monitor power | Damage would be quick, or low speed would not help. |
> | **Must not slow** | Lube pressure Alert, low oil level, water in oil | The oil pump is gear driven. Pressure falls from 37.9 psi at 60 Hz to 20.6 psi at 36 Hz. Cooler oil also holds less dissolved water. |
> | **Alert only** | Low torque, vibration Alerts, ferrous count Alert, sensor faults | There is no load to take off, or the sign is too early to give up oxygen. |
>
> Her dissolved-oxygen loop should not slow a drive that has a lube pressure Alert. The full reasons are on sheet 5, with a summary below the table. Sheet 1 also shows our stock counts, so Adaeze may want to look at that before she sends the form.
>
> **For Tuan to decide at check**
> 1. **Is the low-speed trip logic acceptable?** A failed speed pickup looks the same as a broken coupling, and the DM-4 cannot tell them apart. ES-417 says a failed sensor must not trip the drive. I therefore made the trip need low output torque as well. After a start it cannot act for 40 s. A bench check for the panel shop is on sheet 5.
> 2. **Where does the torque receiver mount?** The GA shows no place for it. I drew a bracket on the front of the base above the gauge section.
>
> **Before fitting**
> - **Monitor pad (J1):** Measure the holes. The GA draws them 12 x 10 in, but its schedule and the enclosure call for 14 x 12.
> - **Parts not on the stock list:** The shops need to find conduit and fittings, the receiver bracket, and pipe nipples for the debris counter.
>
> **Limits to know about**
> - **Lube pressure:** There is one fixed Alert for all speeds. At 60 Hz, pressure must fall by more than half before it alarms.
> - **Lost impeller blade:** One lost blade may leave about 75 % torque, which is above the 70 % Alert.
> - **Shaft 3 vibration (1X band):** It may read higher on site, because the test stand had no impeller. Check it at commissioning.
>
> "Prepared by", "Checked by", the drawing sign-offs and the dates are blank for you to fill in. I added the drawing's DXF in case Tuan wants changes.
>
> Files are in output/:
> - SO-26118_Form_A_Monitored_Drive_Design_Sheet_RevA.xlsx
> - 3350-GA-01-CM-SO-26118_RevA_Sensor_Locations.pdf
> - 3350-GA-01-CM-SO-26118_RevA_Sensor_Locations.dxf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 2 | 0 |
| Without it | 40 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. Sensors, alarm levels and drawing are sound and usable. But the customer asked that the drive never slow when that worsens damage, and the logic can still slow a drive short of oil. The documents are also unsigned.
  - Block the automatic slowdown while oil pressure is low, and correct the relay logic, reasons, summary and failure table so they all say the same. (30 minutes)
  - Fill in the preparer's name and date on the form, and the drawn-by name and issue date on the drawing, then reissue the PDF. (5 minutes)
- **40 minutes** (counts). The sensors, alarm levels and drawing are sound and follow the company standard. But the relay logic can still slow a drive short of oil, which the customer asked to avoid, and the panel shop would copy it directly.
  - Block the automatic slowdown while oil pressure is low, and correct the relay instructions, reasons and summary so the customer and panel shop see one consistent rule. (25 minutes)
  - State that a broken input coupling will normally show first as an oil pressure stop, and tell the operator to check the coupling as well as filter and pump. (10 minutes)
  - Fill in the preparer's name and date on the form, and the drawn-by name and issue date on the drawing. (5 minutes)
- **47 minutes**. Sensors, alarm levels and drawing are sound and well explained. But the settings can still slow a drive short of oil, which the customer asked to avoid, and one fault would send the operator to the wrong part.
  - Change the relay logic so low oil pressure or low oil level blocks the automatic slowdown, then correct the matching reasons, summary and failure entries. (30 minutes)
  - State that a broken input coupling will probably show first as an oil pressure trip, and tell the operator to check the coupling as well as the filter and pump. (12 minutes)
  - Fill in the preparer's name and date on the form, and the drawn-by name and issue date on the drawing. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The form promises no slowdown when oil pressure is low, but the relay logic still slows the drive if the starved bearings then run hot or noisy. That cuts oil further and can force a stop. The slowdown should be blocked, or this outcome stated plainly. *(reasoning or advice)*
2. For a broken input coupling, the form expects the low-speed trip after 10 seconds. The oil pump stops too, so the oil pressure trip acts first, after about 3 seconds. The operator would be sent to check the filter and pump instead of the coupling. *(reasoning or advice)*

Slips that would do no harm:

1. The preparer's name and date on the form, and the drawn-by entry and issue date on the drawing, are blank. Only the 'Checked by' line was to be left open, and no note points out the gap. *(missing)*

The verdict: The sensor choices, alarm levels, calculations and drawing are sound and follow the standard. The protective logic has two gaps: an oil-starved drive can still be slowed, and a broken coupling will show up as an oil pressure fault.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Alarm levels trace live to the test data, and every slow-down or stop decision has a plain reason the customer's engineer can follow. | Every alarm level traces live to the test data, and each slow, stop or hold decision has a plain reason the customer can follow. | Every alarm level traces live to the test data, and each slow-or-stop decision has a plain reason a non-gearbox engineer can follow. |
| What holds it back | With oil pressure low, a hot or noisy bearing can still trigger the slowdown the form says must not happen, cutting oil further. | The relay logic can still slow an oil-starved drive if its bearings run hot or noisy, against the form's own low-pressure rule. | Low oil pressure can still lead to a slowdown through the heat and vibration alarms, and a broken coupling will first show as an oil-pressure trip. |
| Why this grade | Devices, settings and drawing are right and ready for the shops, with traps in the source files caught. Two gaps in how faults interact need fixing at check, but most engineers would miss these and more. | Devices, levels and scales check out against the standard and test record, and the drawing is usable on the floor. Two interactions between alarms were missed, but most engineers would miss them too, and a checker can fix them quickly. | Sensors, levels and drawing are right and usable, and it catches traps many would miss, such as a failed speed pickup falsely stopping the drive. Two alarm-interaction gaps need fixing at check, but the drive still stops safely. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. Sensors, alarm levels and drawing are sound and usable. But the customer is told a drive short of oil will not slow down, while the logic to be keyed in can still slow it.
  - Stop the temperature, vibration and debris alarms from slowing a drive while its low oil pressure alarm is active, and correct the matching explanations in the form and message. (25 minutes)
- **35 minutes** (counts). The sensors, alarm levels and drawing are sound and can be used. But the slowdown logic, the part the customer asked about, contradicts its own promise on low oil pressure and would be keyed straight into the monitors.
  - Block the automatic slowdown while the low oil pressure alert is on, and correct the relay logic, reasons and summary to match. (25 minutes)
  - State that a broken input coupling will normally trip on low oil pressure first, and tell the operator to check the coupling before the filter and pump. (10 minutes)
- **42 minutes**. The sensors, alarm levels and drawing are sound. But the relay logic can slow a drive short of oil, which the form tells the customer must not happen, and those settings go straight into the monitors.
  - Block the automatic slowdown while the low oil pressure alert is active, and correct the relay logic, reasons, summary and cover message to match. (30 minutes)
  - State that a broken input coupling will normally show first as an oil pressure trip, and tell the operator to check the coupling before the filter and pump. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The form and message say a drive with low oil pressure must not slow. The relay logic still slows it once the starved bearings or oil run hot, cutting oil flow further. It should block slowdown during that alert, or say plainly that slowdown will happen. *(reasoning or advice)*
2. For a broken input coupling, the form says the low-speed trip acts after 10 seconds. The oil pump stops too, so the 3-second oil pressure trip normally acts first. The form never says this, so an operator would be sent to the filter and pump. *(reasoning or advice)*

The verdict: The sensor choices, frequencies, alarm levels and drawing are correct and traceable, and the slow-or-stop reasons are clear. However, the logic can still slow an oil-starved drive the form says must not slow, and a broken coupling would show as an oil pressure trip.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Every alarm level is traceable through live formulas, and each slow, stop or hold decision carries a plain reason a non-gearbox engineer can follow. | Every alarm level traces to the test data with live formulas, and each slow-or-stop decision has a plain reason the customer can follow. | Every alarm level traces to the test data with live formulas, and each slow-or-stop decision has a plain reason the customer can follow. |
| What holds it back | The relay logic can still slow a drive with low oil pressure once it runs hot, contradicting the summary's flat "must not slow". | A drive already short of oil can still be slowed by a hot-bearing or hot-oil alert, which contradicts its own "must not slow" promise. | The relay logic can still slow a drive already short of oil once it runs hot, contradicting the form's own "must not slow" rule. |
| Why this grade | Devices, levels and drawing follow the company standard and are ready to check. It spots traps most would miss, such as mismatched bolt holes. The oil-pressure logic conflict needs a fix, but the stop protection still works. | The right sensors, correct levels from the test data, a clean floor drawing and honest open questions. The oil-pressure logic gap needs fixing at check, but most engineers would leave more to correct. | Sensors, levels and drawing are right and ready for the shops, and it catches a bolt-pattern conflict. The low-oil slowdown gap is real, but the pressure trip still protects the drive and checking comes before release. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated shaft, mesh and bearing orders from GDS-3350: all match. Only shaft 4 falls below 100 rpm.
- Recalculated mean + 3s for every band at bosses B, D, E and H, STEADY scans only with scan 86 excluded: every Alert and Danger matches. DYN2 GM is correctly set by the 80 % run.
- Checked Fmax and line counts against the ES-417 rule and the DM-4 menus: 100/1600, 25/800, 10/1600 and 10/6400 are correct.
- Recalculated the torque bridge (0.357 mV/V at rated torque, CM-3002, 479,974 lb-in at 20 mA), the high torque levels and the five-point low torque curve: all correct.
- Recalculated sump 187 °F, bearing B 205 °F and lube pressure 15.5 / 10.3 psi from the run test: correct.
- Compared the copied test data cell by cell with TR-26-0804: no differences. A LibreOffice recalculation showed no broken formulas in the sheets reviewed.
- Checked stock numbers, signal types, ranges and on-hand quantities for three drives: all suitable and in stock.
- Checked the drawing against the GA: bosses, ports, sensing directions, stock numbers, D-size sheet and the J1 12 x 10 versus 14 x 12 conflict are all correct as stated.
- Checked delays, bypasses, latching and relay states against ES-417 Table 3. The low-speed trip change is disclosed for check.
- Traced the K3 runback logic against the 'must not slow' conditions: nothing blocks runback while a lube pressure Alert is active.

Inspector 2:

- Shaft orders, rpm, mesh orders and BPFO/BPFI/BSF/FTF for bearings A to H recomputed from GDS-3350: all match sheet 2
- Band limits, Fmax, line counts and resolution recomputed to ES-417 section 4: all match sheet 3
- Mean + 3s recomputed from the STEADY scans, with scan 86 excluded: every Alert and Danger matches, including DYN2 GM set by the 80 % run
- Embedded test data compared cell by cell with TR-26-0804: no differences. Blank-form headings kept and formulas live
- Torque bridge (0.357 mV/V, 479,974 lb-in at 20 mA), 110 % and 150 % levels, and five-point low-torque curve: match
- Sump 187 °F, bearing B 205 °F, pressure 15.5 and 10.3 psi, and mA conversions: match
- Stock numbers, quantities, on-hand counts, thread and signal compatibility checked against the stock list: all suitable and in stock
- Drawing checked for tags, bosses, sensing directions, conduit route, device table and drawing number: complete and consistent with Form A. PT-1 run of about 14 ft is reasonable
- GA J1 hole pattern measured: drawn 12 x 10 against 14 x 12 in the schedule, as the work reports
- Cause and effect table, K1 to K4 logic and failure coverage traced against ES-417 Table 3 and the customer's comments: two problems found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Accelerometers go on bosses B, D, E and H (higher-loaded bearing of each shaft, GDS section 4). Shafts 1-3 use a 10 kHz+ general-purpose unit (CM-1001 or CM-1002, stock favors 1001); shaft 4 runs 43.9 rpm (26.3 at 36 Hz) so it needs low-frequency CM-1010. Shaft 3 stays above 100 rpm (116.8 at 36 Hz).
   - The work **agrees**
2. Shaft orders 1 / 0.36170 / 0.10908 / 0.02458. Mesh orders 17.000 / 6.8723 / 1.7454, which are 505.75 / 204.45 / 51.92 Hz at 1785 rpm. GM bands: 15.5-18.5, 6.330-7.415, 1.582-1.909 orders. 2GM bands: 32.5-35.5, 13.202-14.287, 3.327-3.654. LSB band 0.173-0.290 orders.
   - The work **agrees**
3. Bearing BPFO/BPFI in input orders: A 8.246/10.754, B 6.634/9.366, C 2.575/3.574, D 2.400/3.387, E 0.956/1.226, F 1.009/1.282, G 0.204/0.263, H 0.192/0.250.
   - The work **agrees**
4. Fmax and lines: DYN1 100 orders/1600, DYN2 25/800, DYN3 10/1600, DYN4 10/6400 (Fmax at least 3.25 x mesh order; resolution no coarser than 0.1 x own shaft order).
   - The work **agrees**
5. Alert levels, Danger is twice each. B: OV 0.150, 1X 0.055, 2X 0.030 (floor), GM 0.075, 2GM 0.025, HFE 1.10. D: OV 0.115, 1X 0.040, GM 0.085 (worst at 80 % speed), 2GM 0.025, HFE 0.70. E: OV 0.110, 1X 0.040, GM 0.070, 2GM 0.025, HFE 0.55. H: OV 0.080, GM 0.050, 2GM 0.020 (floor), LSB 0.010. From STEADY scans only, void scan 86 left out.
   - The work **agrees**
6. Torque: rated 171,460 lb-in on the 6.000 in shaft gives 4,043 psi, 174.3 microstrain, 0.357 mV/V; 200 % is 0.714 mV/V, so the 1.0 mV/V collar CM-3002 with two CM-3101 steel rosettes. 20 mA = about 480,000 lb-in. Alert 188,600 lb-in (10.29 mA), trip 257,200 lb-in (12.57 mA). Low torque alert at 60/70/80/90/100 % speed: 39,100 / 53,200 / 69,500 / 88,000 / 108,600 lb-in (70 % of 155,120 lb-in x speed squared).
   - The work **agrees**
7. Sump alert 187 °F, trip 200 °F (rise 72.7 + 104 + 10). Bearing B alert 205 °F, trip 225 °F (rise 90.6 + 104 + 10). Lube header alert 15.5 psi (6.48 mA), trip 10.3 psi (5.65 mA), from the 20.6 psi mean at 60 % speed, 0-100 psi transmitter CM-5002 at P5 after the filter. Debris counter CM-5101 at P4 before the filter.
   - The work **agrees**
8. Runback is right for high torque, sump temperature and bearing B temperature, and defensible for gear or bearing vibration. It must not be called by low lube pressure, because the pump is driven from shaft 2 and slowing down cuts oil flow further; it is also no help for low oil level, water in oil, lost coupling, low torque or sensor faults. Trips: torque 150 %, pressure, sump, bearing B, OV two of four, underspeed with RUN on.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
