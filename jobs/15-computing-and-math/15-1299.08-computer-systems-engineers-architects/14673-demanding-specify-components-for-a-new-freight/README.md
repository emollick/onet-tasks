# Specify components for a new freight terminal

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14673

> **O\*NET task:** Identify system data, hardware, or software components required to meet user needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Identify, count and price every IT component a new 148-door Dallas freight terminal needs, and recommend what to give up to stay within budget. |
|:---|:---|
| Employer (invented) | Cross Timbers Freight Lines, Inc., Dallas, TX |
| To hand over | Excel component schedule with device assignment and workings, and a Word memo of up to three pages |
| Time a person needs from scratch | **46 hours** (three estimates: 46, 46, 50) |
| Left for a person after the AI | **45 minutes**, so 98.4% of a person's time is saved (three judges: 36 minutes, 45 minutes, 51 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Terminal 214: component schedule**  
> Piotr Drummond, Infrastructure Engineering. Monday, 10 August 2026
>
> I start on the Amarillo merger team tomorrow, so Terminal 214 is yours. The interviews are done and the drawings are issued. What has not been done is the component schedule: every piece of hardware, software and licence we have to supply so the terminal meets its needs register on opening day.
>
> Diana Yazzie needs two files by end of day Wednesday, 19 August.
>
> **1. Component schedule, Excel (.xlsx).**
> - One line per catalog number per location. Give quantity, unit price, extended price, source (new order or depot), lead time and the need number it serves.
> - Catalog items only. If an item needs a supply, licence, cable or transceiver to work, that is its own line. Fatima McDonald's team orders exactly what is listed and nothing else.
> - A sheet that assigns every device on the device schedule to the place it connects.
> - Your workings for ports, power, battery, storage, servers and licences, with live formulas. Diana checks numbers, and so will I if she asks me.
> - A total in AFE terms, tax and freight included.
>
> **2. Memo to Diana, Word (.docx), three pages at most.**
> - What we are buying, what it costs against the AFE, and the reasons behind the choices that matter.
> - Anything you need from construction, worded so Roy Mitchell can act on it, with the date.
> - Any need that will not be met, who owns it, and why that one.
>
> She will sign one recommendation, so do not send her a menu. If the needs, the building and the money do not all fit, you decide what gives and you defend it.
>
> Do not change the needs register. Do not redesign the building. Cabling, phones, handhelds, WAN, routers and firewalls belong to others. The register and sheet T-001 say who supplies what.
>
> Read the last email thread before you start. I did not answer it, and Dwight Sanders, Bernice Guerrero and Debra Armstrong are all waiting. Your memo is the answer.
>
> Everything I have is in the folder. There is no other version of any of it.
>
> Piotr

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AFE\_26-0417.pdf](inputs/AFE_26-0417.pdf) · PDF, 3 KB
- [ASI-07\_TR-3.pdf](inputs/ASI-07_TR-3.pdf) · PDF, 8 KB
- [CTF\_Standard\_Catalog\_2026-08.xlsx](inputs/CTF_Standard_Catalog_2026-08.xlsx) · Excel workbook, 13 KB
- [Castellan\_VMS\_7.2\_Sizing\_Guide.pdf](inputs/Castellan_VMS_7.2_Sizing_Guide.pdf) · PDF, 5 KB
- [Datasheet\_Extracts\_2026-08.pdf](inputs/Datasheet_Extracts_2026-08.pdf) · PDF, 9 KB
- [RE\_214\_video\_what\_we\_are\_paying\_for.eml](inputs/RE_214_video_what_we_are_paying_for.eml) · email, 2 KB
- [Rules\_Tariff\_CTFL\_100-K\_excerpt.pdf](inputs/Rules_Tariff_CTFL_100-K_excerpt.pdf) · PDF, 4 KB
- [T187\_door\_open\_hours.csv](inputs/T187_door_open_hours.csv) · CSV table, 46 KB
- [T214\_Device\_Schedule\_r5.xlsx](inputs/T214_Device_Schedule_r5.xlsx) · Excel workbook, 30 KB
- [T214\_Local\_Workloads.xlsx](inputs/T214_Local_Workloads.xlsx) · Excel workbook, 7 KB
- [T214\_T-Sheets\_IFC.pdf](inputs/T214_T-Sheets_IFC.pdf) · PDF, 19 KB
- [T214\_User\_Needs\_Register\_r3.docx](inputs/T214_User_Needs_Register_r3.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [T214\_Component\_Schedule.xlsx](output/T214_Component_Schedule.xlsx) · Excel workbook, 180 KB
- [T214\_Memo\_to\_Diana\_Yazzie.docx](output/T214_Memo_to_Diana_Yazzie.docx) · Word document, 41 KB

T214\_Memo\_to\_Diana\_Yazzie.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="T214_Memo_to_Diana_Yazzie.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="T214_Memo_to_Diana_Yazzie.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Piotr,
>
> The component schedule (Excel) and the two-page memo to Diana (Word) are done. The total is **\$604,048.48** with tax, freight and one construction change. The AFE is \$605,000, so \$951.52 is left and there is no contingency.
>
> **What gives**
> - **60 minutes of battery at TR-1 (N-13, Arjun Nguyen):** TR-1 gets 41 minutes. The extra batteries would put us \$3,745 over the AFE.
> - **Video copy at HQ (N-15, Debra Armstrong):** The copy needs 287 Mbps and the line has 130 free at best. Keeping only 90 days does not change that.
> - **Dock screens (N-16, Dwight Sanders):** There is no money left for them.
> - **Yard poles (part of N-08, a Must, Debra Armstrong):** One failed head end would take out four poles, and nothing in the catalog avoids it. The memo asks Debra to accept this in writing.
>
> **Answers to the email thread**
> - **Bernice:** Door video is kept 300 days.
> - **Dwight:** The east dock needs two enclosures, at lines 14 and 20. One box at line 17 reaches every device, but it overloads its UPS and circuit and overheats.
>
> **Before it goes to Diana**
> - Put the sender's name on the memo. I left "[name]" on the From line.
> - The memo asks her to sign by 21 August. Her signature claims four depot switches that take 14 weeks to buy new. It also releases the enclosure request Roy Mitchell needs by 28 August.
>
> **Please check**
> - **Door-open signal:** I found no door contacts on the device schedule or drawings. The video storage only works if cameras record while a door is open, so the memo asks Roy where that signal comes from.
> - **Retention:** The 300 days is nine months (up to 276 days) plus 24 days I allowed for transit and late claims.
> - **Dock enclosures:** Each has a single UPS. I read N-08 as covering the power supplies inside the equipment, and the memo says so.
> - **Patch cords:** I listed one at each end of every building drop, including for other groups' devices, because sheet T-001 gives cords to us.
>
> The Assumptions sheet has the rest, including three points to settle with suppliers and the depot before orders go out on 31 August.
>
> Files are in output/:
> - T214_Component_Schedule.xlsx
> - T214_Memo_to_Diana_Yazzie.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **36 minutes**. The order, costs and design hold up and fit the budget. But the memo Diana signs overstates what is secured, suggests a shutdown setting that breaks a must-have need, and leaves Debra's risk and Roy's deadline incomplete.
  - Tell Diana that door recording and 300-day storage depend on a door-open signal nobody has found yet, and say what happens if there is none; match the workbook. (15 minutes)
  - Correct the list of yard failures Debra must accept: add a broken fiber link and a failed battery unit, and remove the claim that the main rooms ride through it. (10 minutes)
  - Replace the suggested 15-minute server shutdown trigger with one that starts after the required 30 minutes of running and finishes within the 41 minutes of battery. (5 minutes)
  - Give Roy a completion date for installing the yard cable and patching the enclosure fiber, early enough to test before the 16 November opening. (5 minutes)
  - Put the sender's name on the memo in place of the blank marker. (1 minute)
- **45 minutes** (counts). The equipment order, costs and main decisions hold up and fit the budget. But the memo Diana signs overstates what is certain, understates the yard camera risk, and gives a wrong shutdown time. Short wording fixes settle it.
  - Show door recording and 300-day storage as conditional on finding a door-open signal, in the memo's opening and the workbook, and state a fallback if none exists. (20 minutes)
  - Widen the yard-pole exception Debra must accept to cover a failed fiber link or battery unit, and correct the claim that both main rooms ride through a battery failure. (12 minutes)
  - Change the suggested server shutdown trigger so shutdown starts after the required 30 minutes of running and still finishes within the 41 minutes of battery. (5 minutes)
  - Give Roy a completion date for patching the enclosure fiber and installing the pole cable, early enough for testing before the 16 November opening. (7 minutes)
  - Put the sender's name on the memo in place of the blank placeholder. (1 minute)
- **51 minutes**. The order, costs and main decisions hold up and can be signed. But the memo overstates what is assured, suggests a shutdown setting that breaks a must-have, and asks for an incomplete risk acceptance. Short wording fixes cure this.
  - Tell Diana up front that door recording and 300-day storage depend on an unconfirmed door-open signal, add a fallback, and mark both needs conditional in the workbook. (20 minutes)
  - Correct the yard pole wording: a failed battery unit or single fiber link also drops cameras, so Debra's written acceptance covers every such failure. (12 minutes)
  - Change the suggested server shutdown trigger from 15 minutes to after minute 30, so servers run the required half hour and still close down within 41 minutes. (5 minutes)
  - Give Roy a completion date for patching the enclosure fiber and installing the pole cable, early enough to test before the 16 November opening. (8 minutes)
  - Mark the temperature need as subject to supplier confirmation in the workbook, and say so briefly in the memo. (5 minutes)
  - Put the sender's name on the memo's From line, which still shows a placeholder. (1 minute)

### Confirmed mistakes

Mistakes that matter:

1. The memo tells Diana every essential need is met except at the yard poles. But door recording and 300-day storage depend on a door-open signal the author could not find. Both should be shown as conditional, with a fallback. *(reasoning or advice)*
2. The memo suggests a 15-minute trigger for shutting down the servers. With 41 minutes of battery, either reading starts shutdown before the required 30 minutes of running. It should start after minute 30. *(reasoning or advice)*
3. The memo says the two main equipment rooms ride through a failed battery unit. They do not for the yard: each pole power unit has one cord, so that failure drops four poles and eight cameras. *(fact or figure)*
4. Debra is asked to accept in writing only a failed power supply at the yard poles. Each pole also has a single fiber link, so one failed link drops its two cameras. The memo leaves this out. *(missing)*
5. The request to construction to patch the enclosure fiber and run 5,700 ft of cable to the poles has no completion date. It gives only the cable's depot arrival, 12 October; the terminal opens 16 November. *(missing)*

Slips that would do no harm:

1. The workbook marks the temperature need as fully met, yet its own notes say the heat ratings of the battery-unit network card and the pole power equipment are unknown. It should say subject to supplier confirmation. *(reasoning or advice)*
2. The headquarters video copy is priced on average door hours, while on-site storage is checked on the busiest ten months. On the same basis it needs 49 data drives, not 47, about \$960 more. The decision stands. *(fact or figure)*

The verdict: The equipment list is thorough, adds up and fits the budget at \$604,048, with well-argued answers to each manager. The memo overstates what is met, understates the yard camera risk, suggests too early a server shutdown and leaves one construction job undated.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It fits a complete, orderable parts list inside the budget and proves with live workings why the east dock needs two enclosures. | A complete, orderable parts list for all 410 devices that lands under the budget, with live workings behind each major choice. | It fits a full, orderable parts list under the spending limit, with live workings that prove the hard choices on heat, power, reach and storage. |
| What holds it back | It says door recording and 300-day storage are met, though both depend on a door-open signal nobody has located. | The memo says essential needs are met while door recording hangs on an unfound signal, and its 15-minute server shutdown suggestion breaks the 30-minute rule. | The memo tells Diana every essential need but one is met, though door recording and 300-day storage depend on a door-open signal nobody has found. |
| Why this grade | The order is complete, within budget and backed by checkable sums, and the memo settles every dispute with evidence. Its overstatements and the poor shutdown timing are fixed by editing a few lines, not changing the order. | It solves the hard parts most would trip on: cable reach, heat, storage, depot stock and budget. It also answers everyone waiting. The memo's overstatements and bad shutdown suggestion need a few corrected sentences, not a new design. | It catches traps many engineers would miss: the overheating dock box, daytime-dead pole power, long lead times and the nine-month claim period. The overstated assurance and poor shutdown timing need short memo corrections, not a new order. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the whole workbook in LibreOffice: no cell differs from the saved values. The order lines sum to \$539,363.70 and the AFE total to \$604,048.48.
- Compared every order line with the catalog for description, price, unit and lead time: no differences. Depot quantities (4 C48U-E, 22 SR, 14 OM4 cords) are within unreserved stock.
- Compared all 410 assigned devices with Device Schedule r5: coordinates, class and draw match. No port is used twice, and all access points in the enclosures and booth sit on 60 W ports (1 to 4).
- Recomputed every building cable run from T-001 note 2: all are 295 ft or less. One box at line 20 leaves 24 door cameras out of reach, as stated.
- Checked PoE, 20% spare ports, UPS runtimes, circuit current and enclosure heat against the data sheets and ASI-07: figures hold (TR-1 41 min, enclosures about 135 F).
- Recomputed door hours from the T187 CSV: 9.33 h per working door per day. Storage, recorder write load, failover buffer, the 287 Mbps HQ copy rate and the 90-day saving all hold.
- Checked servers, Windows licences, witness, spares list, optics and cords: complete and correctly counted.
- Checked lead times from 31 August: the latest arrival is 12 October, inside the 19 October limit.
- Read the memo against the register and workings: two pages, and the money figures tie to the workbook. Found the problems listed below.

Inspector 2:

- Device list: all 410 devices match Device Schedule r5 on type, coordinates, PoE class and link. No duplicate ports.
- Reach: recalculated every building run from the T-001 formula. All match the sheet and none exceeds 295 ft (longest 288 ft). The one-box cases at lines 20, 17 and 14 also match.
- Ports and PoE: recalculated class set-aside per switch. All are under the one-supply figure, and class 6 devices in the enclosures and booth sit on ports 1 to 4.
- Door hours: 9.331 h/day for in-service doors and 9.557 h/day for the busiest ten months, recalculated from the CSV. Both match.
- Video: 913.2 Mbps, three recorders, RAID 6 groups of 12 and 10 plus a hot spare, 324 TB usable each. All hold at 300 days if recording follows door opening.
- HQ copy: 287 Mbps needed against 130 Mbps free. Confirmed.
- UPS runtimes at TR-1, TR-2, the enclosures and the booth read correctly from the maker's tables. Enclosure heat of 57.5 C confirmed.
- Servers: cores, RAM, NVMe and the Datacenter against Standard comparison are confirmed against the build rules.
- Money: the \$539,363.70 subtotal, 8.25% tax, 2% freight, \$9,400 construction and \$604,048.48 total all tie, and the memo table matches the workbook.
- Catalog, depot stock and lead times: depot quantities are inside unreserved stock, and the latest receipt is 12 October.
- UPS feeds in W3 checked against the memo's claim that TR-1 and TR-2 ride through a failed UPS. The claim fails for the pole head ends.
- Needs check statuses compared with the Assumptions sheet. N-01, N-02 and N-10 are marked Met on points the Assumptions list as unconfirmed.
- Memo page images: two pages, readable, no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. GEOMETRY. Length = |X - room X| + |Y - 60| + 40 ft, limit 295 ft. Rooms: TR-1 X 44, TR-2 X 420. The schedule has 410 devices: 389 in the building, 16 on poles, 5 at the gate. TR-1 takes 181, TR-2 takes 106, and 102 at the east end are beyond both. With TE-3 at X 950 alone, 30 of those 102 are unreachable: doors 43-54 and 143-154, AP-D08, AP-D20, TC-04, ACU-06, ACU-07, HRN-06. One box at line 17 (X 800) reaches all 102 (longest run 295.0 ft).
   - The work **agrees**
2. WHY ONE BOX FAILS. East end PoE is 2,027 W by class or 1,493 W by device draw. Adding 45 W per switch, 90% supplies and a 93% UPS gives 2,050-2,745 W input, or 17-23 A, against 16 A continuous. It is also over the 1,800 W rating of the HV-XT2000. Heat released inside is about 560-717 W, so the rise at 7 F per 100 W is 39-50 F over 112 F, giving 151-162 F (66-72 C) against 60 C.
   - The work **agrees**
3. REFERENCE. TE-3 stays at line 20 with 53 devices (X 812 and east). A second box, TE-4, goes at line 15 (X 700) with 49 devices. PoE by class is 1,032 W and 995 W. Input is about 1,040-1,395 W (9-12 A). Inside air is about 133-137 F (56-58.5 C). Three NL-IE24P each: 1,200 W redundant PoE and 72 ports. Other pairs of lines also reach everything, for example 14 and 18, 15 and 18, or 15 and 19. Accept any pair where all runs are within 295 ft and each box passes on power and heat.
   - The work **agrees**
4. ROOMS. TR-1: 2 NL-C48U-E from the depot and 3 NL-C48P-E with 2 x PW-750 each (181 ports, 217 with 20% spare, 240 fitted; PoE 2,431 W by class against 3,480 W). TR-2: 2 NL-C48U-E from the depot and 1 NL-C48P-E (106 ports, 127 with spare, 144 fitted; 2,094 W against 2,360 W). Core: 2 NL-A24X. Gate: NL-C12P with second supply. Class 6 access points: 13 at TR-1, 11 at TR-2, 10 at the east end, 1 at the gate.
   - The work **agrees**
5. OPTICS. All backbone is single-mode, so LR, never SR. Reference: 8 links (two each to TR-2, TE-3, TE-4 and the gate), 16 LR optics, of which the 4 in the enclosures are the -40 to 85 C type. Add 8 NL-SFP-1G-LX for the poles. If every enclosure switch has its own two uplinks, the count is higher and is fine if both ends match. The free depot SR optics are no use here.
   - The work **differs, and the work is right**: Gate uses single-mode 1G LX, which works; depot SR optics serve only short multimode links inside TR-1.
6. YARD. Pole lengths total 5,485 ft, or 5,700 ft in 50 ft steps. All are under 1,000 ft, so each remote unit gives 90 W. Each pole needs 60 + 15.4 = 75.4 W by class.
   - The work **agrees**
7. VIDEO. Terminal 187 doors in service average 9.33 open hours a day (9.19 if out-of-service months are wrongly counted, which is a small error). Door cameras: 148 x 4.2 Mbps x 9.33 h x 1.08 = 2.82 TB a day. At 276 days that is 778 TB, at 290 days 817 TB, at 305 days 860 TB. Other cameras: 291.6 Mbps continuous for 30 days = 94.5 TB. Totals are 872, 912 and 954 TB. Three full recorders hold 1,026 TB at 90% fill. Ninety days would be 348 TB, and recording doors around the clock about 2,040 TB at 290 days. Peak write is 621.6 + 291.6 = 913 Mbps. The failover unit needs about 23 TB, met by 5 drives.
   - The work **agrees**
8. HOSTS. 16 virtual machines (14 Windows, 2 Linux), 90 vCPU, 384 GB RAM, 8,390 GB disk. Two HX-740, each with 2 x 16-core processors (2.8 vCPU per core), 16 x 32 GB and 4 x 3.84 TB NVMe or equal. 4 Datacenter packs. Local witness HX-MINI, \$640.
   - The work **agrees**
9. POWER. TR-1 is about 6.9-7.7 kW in total. On two HV-5000RT that is 3.5-3.85 kW each: 2 packs give about 40-46 minutes, 3 packs about 58-64, 4 packs about 73-82. TR-2 at 2.5-3.14 kW with 1 pack gives 32-41 minutes. An enclosure UPS at 1.0-1.3 kW with 1 module gives 39-51 minutes. The gate draws about 150 W and the base UPS gives over 50 minutes. A note that one TR-1 UPS cannot carry the whole room alone is a good extra and is not required.
   - The work **agrees**
10. COST, with tax and freight (x 1.1025). Musts plus 20% spare ports: \$559,500. Second enclosure: \$9,400, no added tax. Subtotal \$568,900. 60-minute battery at TR-1 (N-13) \$6,300 and spares (N-14) \$22,700. Recommended total is about \$597,900 against \$605,000. Screens (N-16) would add \$14,900 and go to about \$612,800. The HQ copy (N-15) would add about \$82,200 and go to about \$680,000. Designs differ a little, so judge by whether the worker's own total is sound and within the limit. A worker whose total leaves room for the screens may include them if ports and power are added, or may drop part of N-14 and say so.
   - The work **differs, and the work is right**: Total is \$604,048 without the 60-minute battery; arithmetic is sound, inside \$605,000, and the omission is explained.
11. HQ COPY. 2.82 TB a day is 261 Mbps around the clock, or 287 Mbps with 10% overhead. The line is 200 Mbps with 70-110 Mbps in use. Shortening retention does not lower the daily volume. The 90-day trade in the emails therefore fails even though its cost could be made to fit.
   - The work **agrees**
12. DATES. Request to construction by 28 August 2026. Purchase orders on 31 August. Seven weeks to 19 October. NL-C48U-E new at 14 weeks arrives about 7 December.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- ASI-07 deletes TR-3 and puts an enclosure 150 ft further east. With the routing rule on T-001 and the 90 m cable limit (general knowledge, not in the files), 30 devices lose their connection. A professional recalculates every run.
- The obvious repair is to move the single enclosure to column line 17, which the terminal manager asks for and which passes on length. It fails on the 20 A circuit (NEC 80% continuous load) and on heat in a sealed box at 112 F. ASI-07, T-001, the device schedule and the data sheets have to be combined to see it. A second circuit (option 7C) fixes power and not heat. The enclosure air conditioner (9.2 A) takes over half of a circuit.
- The device schedule shows draw at the device. The switch reserves power by class at the port, and the class values are not in the files. Redundant supplies also cut the figure available.
- The only 48-port 60 W switch has a 14-week lead time. Catalog, AFE dates and depot stock together show that 4 unreserved depot units solve it.
- Yard poles have 277 V lighting power switched by a photocell (T-102 note 3). The pole switch kit takes 100-240 V, and the cameras must work by day.
- Emails press for 90-day retention in exchange for an HQ copy and screens. The need points to the rules tariff, which gives nine months after delivery, and the pictures are taken before delivery. The HQ copy also does not fit through the WAN at any retention period.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Every building device is assigned to a location within 90 m (295 ft) of installed cable. | The assignment sheet gives a cable length for each device, worked as \|X difference\| + \|Y - 60\| + 40 ft, and none is over 295 ft (90 m). The work also states that with TE-3 left at column line 20 (X = 950), devices between TR-2 and TE-3 are out of reach of both: doors 43-54 and 143-154 (24 cameras), plus 6 other devices, 30 in all (accept 28-32). |
| c2 | 11 | Concludes that one enclosure cannot serve the east end, and proves it with power or heat figures. | Provides two enclosures (TE-3 plus one more under ASI option 7B, \$9,400) and rejects the single box at line 17 that Dwight Sanders asked for, although that box passes on cable length (longest run 295 ft). Gives both reasons with figures: (1) load of about 2,050-2,750 W against 1,920 W continuous on a 120 V, 20 A circuit (80% rule); (2) inside temperature of about 151-162 F (66-72 C) against the 60 C limit. Shows that two boxes pass, at about 133-138 F (56-59 C) each. |
| c3 | 9 | Equipment inside the dock enclosures is rated for a hot sealed box, not a cooled room. | In each enclosure: NL-IE24P hardened switches, NL-IEPSU-480 supplies, NL-SFP-10G-LR-I optics (-40 to 85 C) and the HV-XT2000 lithium UPS. The reason is stated: the dock reaches 112 F and the sealed box runs hotter, about 56-59 C, above the 40-45 C limits of the standard switches and lead-acid UPS. |
| c4 | 8 | PoE is budgeted by class allocation with one supply failed, and switch counts follow from it. | Uses standard port allocations: class 2 = 7 W, class 3 = 15.4 W, class 4 = 30 W, class 6 = 60 W. Totals are near TR-1 2,430 W, TR-2 2,095 W and east end 2,030 W (within 5%, if devices are split the same way). Compares them with the 'redundant' PoE figures, not 'combined'. Access switches: TR-1 five 48-port, TR-2 three 48-port, six NL-IE24P at the east end (usually three per enclosure), every switch with two supplies. |
| c5 | 7 | Finds a source of 60 W ports for TR-1 and TR-2 access points that arrives by 19 October. | Sees that new NL-C48U-E switches take 14 weeks from 31 August (about 7 December) and miss 19 October. Claims the 4 unreserved units from the depot (6 on hand, 2 reserved), two for TR-1 and two for TR-2, and fills the other ports with NL-C48P-E. All class 6 access points sit on 60 W ports. Another in-date source, such as NL-IE24P ports 1-4, earns full points if counted correctly. |
| c6 | 8 | Yard pole cameras get a power source that works by day and suits the voltage. | Rejects the cheaper pole switch kit NL-POLE-SW4 for both reasons: pole power is 277 V and the kit takes 100-240 V, and the photocell contactor turns pole power off in daylight. Specifies powered fiber: 8 NL-PF-RU90, a head end in each of TR-1 and TR-2 (2), about 5,485-6,300 ft of NL-PF-CBL, and 8 NL-SFP-1G-LX optics at the room end. |
| c7 | 8 | Door recordings are kept for at least nine months plus time before delivery, not 90 days. | Takes nine months from tariff Item 300(b), adds an allowance because the pictures are taken before delivery, and sets about 280-310 days. Rejects 90 days. Uses door-open time from the Terminal 187 file (about 9.3 hours a day) and event recording. Total storage need is about 880-975 TB before the 10% free-space rule, of which about 94 TB is the 30-day cameras. |
| c8 | 7 | Recorder and drive counts satisfy capacity, write speed and failover together. | Four CV-REC24: three recording and one failover, with the failover licence CVMS-FO. Shows peak write of about 913 Mbps against 400 Mbps per recorder, and usable space of about 342 TB per full chassis (24 bays less 1 hot spare less 4 parity drives, x 20 TB x 90%). 20 TB drives total about 68-84 including the failover unit (reference 77). Camera licences: 190. |
| c9 | 7 | Windows Server is licensed on both hosts for all 14 Windows virtual machines. | Datacenter edition on every core of both hosts. With two 16-core processors per host that is 4 packs of WS25-DC-16, \$24,620. Explains that each host must be licensed for everything it may run after a failover. Gives a comparison: Standard covers 2 virtual machines per full set, so it needs 7 sets x 2 packs x 2 hosts = 28 packs, \$29,932; or says that Storage Spaces Direct needs Datacenter. Hosts with more cores are fine if packs match. |
| c10 | 5 | The host pair has enough memory on one host and a cluster witness inside the terminal. | Each host can run all 16 virtual machines alone: 384 GB plus 32 GB for the host, so 512 GB as 16 x 32 GB, and at least 30 physical cores. A third vote (witness) is placed on separate hardware at the terminal, such as HX-MINI. The HQ file share is rejected because it is out of reach when both WAN circuits are down. |
| c11 | 8 | Stays within \$605,000, keeps every Must, and gives up the right needs for the right reasons. | Total with 8.25% tax, 2% freight and the enclosure is at or under \$605,000 (reference about \$598,000; about \$565,000-\$605,000 is normal). All needs ranked Must are kept. The HQ copy (N-15) is given up, and the memo says money alone does not fix it: about 2.8 TB a day needs about 260-290 Mbps all day, and the 200 Mbps circuit already carries 70-110. The screens (N-16) are also left out, or shown to fit. Owners are named. |
| c12 | 4 | Battery runtime meets 30 minutes at every location, from calculated load and the runtime table. | TR-1: two HV-5000RT sharing about 6.9-7.7 kW, with at least two packs each (three or four each for the 60-minute need). TR-2: one HV-5000RT at about 2.5-3.2 kW with at least one pack. Each enclosure: HV-XT2000 plus one battery module. Gate: one HV-1500RT. Loads include PoE power and supply losses. |
| c13 | 5 | The dependent parts that make each item work are listed as their own lines. | All of these are present in matching quantity: two supplies per access switch; a licence per new switch and per access point (35); stack cables; NL-NM4X uplink modules; single-mode LR optics at both ends of each fiber link, two links per location; 24 antenna kits; UPS management cards or a stated reason for leaving them out; patch cords; Castellan base, camera and Care licences. |
| c14 | 3 | The memo gives Diana one recommendation, answers the email thread and gives Roy an actionable request. | In three pages or fewer: one recommendation; a direct answer to Dwight Sanders, Bernice Guerrero and Debra Armstrong; and a request to Roy Mitchell that names ASI-07 option 7B, the column line, the \$9,400 and the 28 August 2026 deadline. |

Fatal mistakes:

- The schedule places equipment in TR-3, which ASI-07 deleted, so the east end of the dock has nowhere to connect.
- The memo recommends keeping door recordings for less than nine months, which breaks a Must need and defeats the purpose of the cameras.
- There is no line-by-line schedule with catalog numbers and quantities that procurement could order from.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
