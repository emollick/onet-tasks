# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FS-26-01\_Norvane\_60-series\_heads.docx

[Open the file](output/FS-26-01_Norvane_60-series_heads.docx) · Word document, 37 KB

[TABLE]

**What changed**

Norvane is ending the 40-series. The 60-series takes its place at the same address, but **only on panels that are ready.** On the wrong panel it looks fitted and **will not report an alarm.** Swap like for like: PD-40 to PD-60, PD-40T to PD-60T, HD-40 to HD-60, HD-40H to HD-60H.

**Where it goes**

[TABLE]

**Before you start**

- Check in at the office. Account on test with the monitoring desk, ext. 4417. Give a call-back time.

- Read the panel screen. NX-400 and NX-1000 must show **6.2**, NX-3000 must show **21.0**. If not, stop and fit a 40-series. At La Cadena the screen says 6.2, so check the **loop number** as well.

- Bring aerosol and pole, heat tester (high-range tip for HD-60H), and B-60 bases if the table says so.

**Do this**

1.  Disable the point at the panel. Take the old head down and read its address.

2.  Set that address on the two dials on the back of the new head. Tens dial goes 0 to 15: 47 is 4 and 7, 112 is 11 and 2. New heads come set to 00 and the panel does not see 00.

3.  Look at the base. **B-60:** turn clockwise to the first click. **B-40:** snap off the tamper tab if there is one, then turn to the **second click**. **B-30 (flanged):** will not fit, change it to a B-60 (see below).

4.  Take the yellow dust cover off once the area is clean. Enable the point. Within 60 seconds the LED blinks **green**.

5.  Test at the head. Smoke: steady aerosol for **up to 30 seconds** (old heads took 10). Heat: heat tester, no flame. PD-60T gets both. Clear the chamber, then reset.

6.  Smokes: read sensitivity at the panel, Maintenance, Detector Status. Good is 0.5 to 2.35 %/ft (ships at 2.0). Outside that, replace the head.

**Watch for**

- **First click on a B-40.** The head stays up but is not connected. LED off means not seated, wrong address or not recognized.

- **B-30 to B-60.** Take the loop out of service first. The terminals are reversed: **SLC + goes from 1 to 2, SLC - goes from 2 to 1.** Move by polarity, not by number. In and out stay separate wires under the clamp. Join the shields in the box with a listed connector and insulate. Nothing from the shield on terminal 3. NO ANSWER means it is reversed.

- **UNKNOWN TYPE or INVALID RESPONSE.** This panel cannot use the head. Take it down and put a 40-series back.

- **LED colors.** Green blink is normal (old heads blink red). Steady red is alarm. Amber blink is dirty: vacuum and blow out, or replace.

- **Magnet test** (TEST mark, 3 seconds) checks the electronics only. It does not count as the smoke test.

- **ID-40 ion heads.** None at the YES sites. Never swap one for a PD-60 on your own, the program has to change too.

**When you are done**

- All points enabled, loop back in service, panel normal. Account off test. Tell the office.

- Log book: date, address, old model, new model, test result, sensitivity, initials.

- Send the same to the shop this week, with the panel ID and any base changed, for the panel list.

*Sources: Norvane PB-26-01, I-0612 Rev B, RN-62 Rev 1; Inland Signal email 2/5/2026; panel list 2/6/2026; Shop Standard 07 Rev 6. Questions: Kai Stallworth, kstallworth@boxspringsusd.org.*

## Norvane\_60-Series\_Panel\_Survey.xlsx

[Open the file](output/Norvane_60-Series_Panel_Survey.xlsx) · Excel workbook, 39 KB

**Sheet: Summary**

| Where we can use Norvane 60-series heads |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Box Springs USD, Norvane panels only. February 12, 2026. Panel list of 2/6/2026, Norvane PB-26-01, I-0612, RN-62, Inland Signal email of 2/5/2026, Shop Standard 07 Rev 6. |   |   |   |   |   |   |   |
| Will the panel take them? | Panels | Sites | Heads that can change | B-30 bases to take down | Heads that stay 40-series | Duct heads (PD-40R), not yet | Which |
| Now | 11 | 10 | 1670 | 112 | 48 | 87 | Gage Canal, Blaine Street, Mockingbird Canyon, Arlanza Vista, Sugarloaf, La Cadena (loop 1 only), University Knolls, Sierra Loma, Palm Canyon (both panels), District Office / Warehouse |
| After a firmware load | 11 | 10 | 1706 | 159 | 62 | 86 | Navel Grove, Tequesquite, Victoria Ranch, Palmyrita, Citrus Row, Pigeon Pass, Arroyo Vista (both panels), Martin Grove, Alessandro Heights (loops 1 and 2 only), Magnolia Adult Ed |
| After something bigger | 4 | 3 | 563 | 60 | 0 | 26 | New CPU board: Spruce Street, Canyon Wren, Hawarden Gym. Hawarden Admin has to wait for the Gym panel, they are networked. |
| Not at all | 5 | 5 | 0 | 0 | 281 | 7 | NX-200 panels: Linden Street, Monroe Street, Rancho Loma, Jurupa Bluff, Corporation Yard |
| All Norvane panels | 31 | 28 | 3939 | 331 | 391 | 206 | "Heads that stay 40-series" is 281 on the NX-200s plus 110 on two loops that still carry 30-series devices (La Cadena loop 2, Alessandro Heights loop 3). |
| What has to be settled |   |   |   |   |   |   |   |
| Inside the Now group | Nothing first, every head that can change is free to go: Gage Canal, Blaine Street, La Cadena loop 1, University Knolls, Palm Canyon (both), 6 panels and 973 heads. B-30 bases come down as you go: Mockingbird Canyon (all) and Arlanza Vista (loop 2), 188 heads, 112 of them on B-30. Battery before a … |   |   |   |   |   |   |
| 40-series spares, by April 30 | 20 of the 31 panels cannot take a 60-series head today. The 5 NX-200s are covered by Norvane's hold. The other 15, plus La Cadena loop 2, are not: 2,379 heads installed, duct heads aside. Until each one is loaded, a failed head there still needs a 40-series, and the last order date is April 30 or … |   |   |   |   |   |   |
| Batteries, 5 panels | Too small once every head is changed: Sugarloaf ES 7 to 12 Ah, Sierra Loma MS 18 to 26 Ah, District Office / Warehouse 26 to 33 Ah, Navel Grove ES 7 to 12 Ah, Martin Grove HS 33 to 55 Ah. All five pass today, and one-for-one replacement can go on at Sugarloaf (up to 16 heads), Sierra Loma (up to … |   |   |   |   |   |   |
| CPU boards, 3 panels | Spruce Street, Canyon Wren and Hawarden Gym. Two of the stickers were read last summer. Canyon Wren has no note that anyone read it, so look before a board is ordered. Navel Grove, Victoria Ranch, Palmyrita and Pigeon Pass are listed as rev C, also with no note. If one turns out to be B, it needs a … |   |   |   |   |   |   |
| Networked sites | Arroyo Vista and Hawarden: both panels on one visit, or the two stop passing alarms to each other. Palm Canyon already matches. |   |   |   |   |   |   |
| The two blocked loops | La Cadena loop 2 (11 detectors, 6 modules) and Alessandro Heights loop 3 (14 detectors, 9 modules). Every 30-series device has to be gone before the loop can go Native. None of Norvane's papers say what replaces a 30-series, so that is a question for William. |   |   |   |   |   |   |
| Duct heads | None anywhere yet. PD-60R has no CSFM listing; Norvane says third quarter. PD-40R keeps shipping until then. |   |   |   |   |   |   |
| Ion heads (ID-40) | 39 on four panels that get a load or board: Navel Grove 14, Victoria Ranch 5, Canyon Wren 8, Alessandro Heights 12. They go to PD-60, and each needs a type code change and the edit test on the Loads and tests tab. |   |   |   |   |   |   |
| NX-200 count | Last tab, ready to forward. William needs it by February 27. It counts 40-series heads only, as he asked. These sites also have 29 detectors that are 30-series. If you want Norvane to cover those as well, ask him. |   |   |   |   |   |   |
| How the groups were set |   |   |   |   |   |   |   |
| Now | NX-400 or NX-1000 on 6.2, or NX-3000 on 21.0, and at least one Native loop. A panel that only needs a B-30 base or a battery changed is in this group, with the step shown on its row. |   |   |   |   |   |   |
| After something bigger | Needs a new CPU board, or is networked to a panel that does. |   |   |   |   |   |   |
| Head counts | Heads that can change are PD-40, PD-40T, HD-40, HD-40H and ID-40. Duct heads, pulls, modules and 30-series detectors are not counted. |   |   |   |   |   |   |
| B-30 bases | Counted only where a 60-series will go. Alessandro Heights loop 3 has 45 more that come down if that loop is ever cleared. The 163 on NX-200 panels stay. |   |   |   |   |   |   |

**Sheet: Panels**

| Norvane panels: will they take 60-series heads? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per panel, 31 panels, grouped by answer. Firmware and CPU rev are as recorded at the 2025 annual test. Look at the panel screen before the first head goes up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Panel ID | Site | Model | CPU rev | Firm-ware | Takes 60-series? | What has to be done first, in order | Loop that is different | Heads that can change | B-30 bases to take down | Heads that stay 40-series | Duct heads (PD-40R), not yet | Battery in panel (Ah) | Ah needed, all changed | Battery result | Points to test after load or swap |
| FA-101-1 | Gage Canal ES | NX-400 | D | 6.2 | NOW | Nothing. Ready today. |   | 60 | 0 | 0 | 3 | 12 | 9.8895 | OK | No load |
| FA-102-1 | Blaine Street ES | NX-1000 | D | 6.2 | NOW | Nothing. Ready today. |   | 130 | 0 | 0 | 6 | 18 | 15.3941 | OK | No load |
| FA-112-1 | Mockingbird Canyon ES | NX-400 | E | 6.2 | NOW | Every head is on a B-30 base. At each head:<br>1. Change the B-30 base to a B-60.<br>2. Fit the head. |   | 71 | 71 | 0 | 4 | 12 | 10.5012 | OK | No load |
| FA-113-1 | Arlanza Vista ES | NX-1000 | D | 6.2 | NOW | Loop 1: nothing, ready today.<br>Loop 2, at each head:<br>1. Change the B-30 base to a B-60.<br>2. Fit the head. | Loop 2 (original wing): all 41 heads are on B-30 bases. Loop 1 has none. | 117 | 41 | 0 | 6 | 18 | 15.6869 | OK | No load |
| FA-118-1 | Sugarloaf ES | NX-400 | E | 6.2 | NOW | One failed head: nothing first.<br>Whole site:<br>1. Change the battery set, 7 to 12 Ah.<br>2. Change the heads. |   | 69 | 0 | 0 | 3 | 7 | 7.1435 | Too small. Needs 12 Ah | No load |
| FA-201-1 | La Cadena MS | NX-1000 | D | 6.2 | NOW<br>loop 1 only | Loop 1: nothing, ready today.<br>Loop 2:<br>1. Replace the 11 detectors and 6 modules that are 30-series.<br>2. Switch the loop from Legacy to Native.<br>3. Test all 87 points on the loop plus 10% of the devices on loop 1. | LOOP 2: NO. 30-series devices keep it on Legacy (shops and locker rooms). Its 48 heads stay 40-series. | 102 | 0 | 48 | 6 | 26 | 21.2653 | OK | No load |
| FA-202-1 | University Knolls MS | NX-3000 | - | 21.0 | NOW | Nothing. Ready today. |   | 264 | 0 | 0 | 12 | 33 | 29.2895 | OK | No load |
| FA-205-1 | Sierra Loma MS | NX-1000 | E | 6.2 | NOW | One failed head: nothing first.<br>Whole site:<br>1. Change the battery set, 18 to 26 Ah.<br>2. Change the heads. |   | 225 | 0 | 0 | 10 | 18 | 18.3417 | Too small. Needs 26 Ah | No load |
| FA-302-1 | Palm Canyon HS | NX-3000 | - | 21.0 | NOW | Nothing. Ready today. Both panels on this network already match (21.0 and 6.2). |   | 353 | 0 | 0 | 19 | 55 | 47.0944 | OK | No load |
| FA-302-2 | Palm Canyon HS | NX-400 | E | 6.2 | NOW | Nothing. Ready today. Both panels on this network already match (21.0 and 6.2). |   | 64 | 0 | 0 | 6 | 18 | 13.7016 | OK | No load |
| FA-401-1 | District Office / Warehouse | NX-3000 | - | 21.0 | NOW | One failed head: nothing first.<br>Whole site:<br>1. Change the battery set, 26 to 33 Ah.<br>2. Change the heads. |   | 215 | 0 | 0 | 12 | 26 | 26.3002 | Too small. Needs 33 Ah | No load |
| FA-104-1 | Navel Grove ES | NX-400 | C | 5.4 | AFTER A LOAD | 1. Read the CPU sticker (lower left of board). Must be C or later; list says C.<br>2. Save and print the program.<br>3. Load 6.2.<br>4. Test 10 points and every NAC.<br>5. Before a whole-site change: battery set, 7 to 12 Ah.<br>6. Change the heads. On the 14 ID-40 points change the type code to … |   | 63 | 0 | 0 | 2 | 7 | 7.1105 | Too small. Needs 12 Ah | 10 |
| FA-106-1 | Tequesquite ES | NX-400 | D | 6.1 | AFTER A LOAD | 1. Save and print the program.<br>2. Load 6.2.<br>3. Test 11 points and every NAC. |   | 71 | 0 | 0 | 4 | 12 | 10.2865 | OK | 11 |
| FA-107-1 | Victoria Ranch ES | NX-1000 | C | 5.1 | AFTER A LOAD | 1. Read the CPU sticker (lower left of board). Must be C or later; list says C.<br>2. Save and print the program.<br>3. Load 6.2. Loop 1 is ready once tested.<br>4. Switch loop 2 from Legacy to Native. No 30-series is left on it.<br>5. Test 18 points and every NAC. The loop 2 switch has its own … | Loop 2: still set to Legacy. The last 30-series came off in 8/24, so it can be switched. | 118 | 0 | 0 | 3 | 18 | 14.9008 | OK | 18 |
| FA-115-1 | Palmyrita ES | NX-400 | C | 4.6 | AFTER A LOAD | 1. Read the CPU sticker (lower left of board). Must be C or later; list says C.<br>2. Save and print the program.<br>3. Load 5.4 and confirm the panel is normal. Skipping this step erases the program.<br>4. Load 6.2.<br>5. Test 9 points and every NAC. |   | 54 | 0 | 0 | 2 | 12 | 9.1936 | OK | 9 |
| FA-116-1 | Citrus Row ES | NX-1000 | D | 6.0 | AFTER A LOAD | 1. Save and print the program.<br>2. Load 6.2.<br>3. Test 22 points and every NAC. |   | 139 | 0 | 0 | 7 | 18 | 16.2058 | OK | 22 |
| FA-203-1 | Pigeon Pass MS | NX-1000 | C | 4.9 | AFTER A LOAD | 1. Read the CPU sticker (lower left of board). Must be C or later; list says C.<br>2. Save and print the program.<br>3. Load 5.4 and confirm the panel is normal. Skipping this step erases the program.<br>4. Load 6.2.<br>5. Test 24 points and every NAC.<br>6. At each head, change the B-30 base to a … |   | 159 | 159 | 0 | 8 | 26 | 20.7905 | OK | 24 |
| FA-301-1 | Arroyo Vista HS | NX-3000 | - | 20.2 | AFTER A LOAD | 1. Do both Arroyo Vista panels on one visit.<br>2. Save and print the program.<br>3. Load 21.0 here and 6.2 on FA-301-2.<br>4. Test 60 points and every NAC. 16 more on FA-301-2. |   | 394 | 0 | 0 | 18 | 55 | 40.7977 | OK | 60 |
| FA-301-2 | Arroyo Vista HS | NX-1000 | D | 5.2 | AFTER A LOAD | 1. Do both Arroyo Vista panels on one visit.<br>2. Read the CPU sticker (lower left of board). Must be C or later; list says D.<br>3. Save and print the program.<br>4. Load 6.2 here and 21.0 on FA-301-1.<br>5. Test 16 points and every NAC. 60 more on FA-301-1. |   | 94 | 0 | 0 | 8 | 18 | 15.0028 | OK | 16 |
| FA-304-1 | Martin Grove HS | NX-3000 | - | 18.1 | AFTER A LOAD | 1. Save and print the program.<br>2. Load 20.4 and confirm the panel is normal. Skipping this step erases the program.<br>3. Load 21.0.<br>4. Test 51 points and every NAC.<br>5. Before a whole-site change: battery set, 33 to 55 Ah. |   | 329 | 0 | 0 | 17 | 33 | 33.4534 | Too small. Needs 55 Ah | 51 |
| FA-305-1 | Alessandro Heights HS | NX-3000 | - | 20.4 | AFTER A LOAD<br>loops 1 and 2 only | 1. Save and print the program.<br>2. Load 21.0.<br>3. Test 46 points and every NAC. Loops 1 and 2 are then ready.<br>4. On the 12 ID-40 points (loop 2) change the type code to SMOKE(PHOTO) as the heads change.<br>Loop 3 after that:<br>1. Replace the 14 detectors and 9 modules that are … | LOOP 3: NO. 30-series devices keep it on Legacy (300 bldg). Its 62 heads stay 40-series. | 225 | 0 | 62 | 14 | 55 | 45.4426 | OK | 46 |
| FA-402-1 | Magnolia Adult Ed Ctr | NX-400 | D | 5.4 | AFTER A LOAD | 1. Read the CPU sticker (lower left of board). Must be C or later; list says D.<br>2. Save and print the program.<br>3. Load 6.2. Night classes run to 9:30 Mon-Thu, so pick a Friday evening or a break.<br>4. Test 10 points and every NAC. |   | 60 | 0 | 0 | 3 | 12 | 9.7959 | OK | 10 |
| FA-109-1 | Spruce Street ES | NX-400 | B | 5.2 | AFTER SOMETHING BIGGER | 1. Get a rev E CPU board. The rev B in the panel stops at 5.4 (sticker was read in July).<br>2. Save and print the program. It is on 5.2, so it converts as is.<br>3. Swap the board (comes with 6.2) and load the saved program.<br>4. Test 10 points and every NAC.<br>5. At each head, change the B-30 … |   | 60 | 60 | 0 | 2 | 12 | 9.5987 | OK | 10 |
| FA-110-1 | Canyon Wren ES | NX-1000 | B | 4.8 | AFTER SOMETHING BIGGER | 1. Read the CPU sticker before ordering. List says B, with no note that anyone read it. If it is C or later, no board is needed.<br>2. Save and print the program.<br>3. Load 5.4 on the old board, confirm normal, save the program again.<br>4. Swap in a rev E board (comes with 6.2) and load the saved … |   | 111 | 0 | 0 | 3 | 18 | 15.0962 | OK | 17 |
| FA-303-1 | Hawarden HS | NX-3000 | - | 20.4 | AFTER SOMETHING BIGGER | 1. Do not load this panel by itself. It can take 21.0, but the Gym panel (FA-303-2) cannot follow until its board is replaced, and mixed releases stop the two panels passing alarms.<br>2. Get the board for FA-303-2.<br>3. Save and print the program.<br>4. Load 21.0 here on the same visit as the Gym … |   | 307 | 0 | 0 | 15 | 55 | 43.4017 | OK | 47 |
| FA-303-2 | Hawarden HS | NX-1000 | B | 5.4 | AFTER SOMETHING BIGGER | 1. Get a rev E CPU board. The rev B in the panel stops at 5.4 (sticker was read in June).<br>2. Save and print the program.<br>3. Swap the board (comes with 6.2) and load the saved program, same visit as 21.0 on FA-303-1.<br>4. Test 14 points and every NAC. 47 more on FA-303-1. |   | 85 | 0 | 0 | 6 | 18 | 14.3858 | OK | 14 |
| FA-103-1 | Linden Street ES | NX-200 | - | 3.4 | NOT AT ALL | Nothing will make this panel take them. Keep it on 40-series heads. A new panel model goes to Cynthia Pruitt first for DSA. |   | 0 | 0 | 60 | 2 | 12 | n/a | n/a | n/a |
| FA-105-1 | Monroe Street ES | NX-200 | - | 3.1 | NOT AT ALL | Nothing will make this panel take them. Keep it on 40-series heads. A new panel model goes to Cynthia Pruitt first for DSA. |   | 0 | 0 | 62 | 0 | 12 | n/a | n/a | n/a |
| FA-108-1 | Rancho Loma ES | NX-200 | - | 3.4 | NOT AT ALL | Nothing will make this panel take them. Keep it on 40-series heads. A new panel model goes to Cynthia Pruitt first for DSA. |   | 0 | 0 | 51 | 2 | 12 | n/a | n/a | n/a |
| FA-204-1 | Jurupa Bluff MS | NX-200 | - | 3.4 | NOT AT ALL | Nothing will make this panel take them. Keep it on 40-series heads. A new panel model goes to Cynthia Pruitt first for DSA. Already on the 2027 modernization list. |   | 0 | 0 | 69 | 3 | 18 | n/a | n/a | n/a |
| FA-403-1 | Corporation Yard | NX-200 | - | 3.1 | NOT AT ALL | Nothing will make this panel take them. Keep it on 40-series heads. A new panel model goes to Cynthia Pruitt first for DSA. |   | 0 | 0 | 39 | 0 | 12 | n/a | n/a | n/a |
| Total |   |   |   |   |   |   |   | 3939 | 331 | 391 | 206 |   |   |   | 365 |

**Sheet: Loops**

| Norvane SLC loops |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts from the panel list exported 2/6/2026. The last five columns are worked out here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Panel ID | Site | Loop | Loop mode now | PD-40 | PD-40T | HD-40 | HD-40H | ID-40 | PD-40R (duct) | 30-series det. | Modules &amp; pulls | 30-series modules | Total points | Heads on B-30 | 40-series heads, no duct |
| FA-101-1 | Gage Canal ES | 1 | Native | 46 | 0 | 12 | 2 | 0 | 3 | 0 | 31 | 0 | 94 | 0 | 60 |
| FA-102-1 | Blaine Street ES | 1 | Native | 58 | 0 | 14 | 2 | 0 | 4 | 0 | 38 | 0 | 116 | 0 | 74 |
| FA-102-1 | Blaine Street ES | 2 | Native | 41 | 6 | 9 | 0 | 0 | 2 | 0 | 24 | 0 | 82 | 0 | 56 |
| FA-103-1 | Linden Street ES | 1 | Legacy | 38 | 0 | 9 | 2 | 11 | 2 | 7 | 27 | 4 | 100 | 38 | 60 |
| FA-104-1 | Navel Grove ES | 1 | Native | 39 | 0 | 8 | 2 | 14 | 2 | 0 | 26 | 0 | 91 | 0 | 63 |
| FA-105-1 | Monroe Street ES | 1 | Legacy | 44 | 0 | 11 | 1 | 6 | 0 | 4 | 29 | 9 | 104 | 56 | 62 |
| FA-106-1 | Tequesquite ES | 1 | Native | 52 | 4 | 13 | 2 | 0 | 4 | 0 | 35 | 0 | 110 | 0 | 71 |
| FA-107-1 | Victoria Ranch ES | 1 | Native | 55 | 0 | 12 | 2 | 0 | 3 | 0 | 33 | 0 | 105 | 0 | 69 |
| FA-107-1 | Victoria Ranch ES | 2 | Legacy | 36 | 0 | 8 | 0 | 5 | 0 | 0 | 19 | 0 | 68 | 0 | 49 |
| FA-108-1 | Rancho Loma ES | 1 | Legacy | 41 | 0 | 8 | 2 | 0 | 2 | 9 | 22 | 3 | 87 | 0 | 51 |
| FA-109-1 | Spruce Street ES | 1 | Native | 48 | 0 | 10 | 2 | 0 | 2 | 0 | 30 | 0 | 92 | 60 | 60 |
| FA-110-1 | Canyon Wren ES | 1 | Native | 49 | 0 | 11 | 2 | 8 | 3 | 0 | 30 | 0 | 103 | 0 | 70 |
| FA-110-1 | Canyon Wren ES | 2 | Native | 34 | 0 | 7 | 0 | 0 | 0 | 0 | 17 | 0 | 58 | 0 | 41 |
| FA-112-1 | Mockingbird Canyon ES | 1 | Native | 57 | 0 | 12 | 2 | 0 | 4 | 0 | 36 | 0 | 111 | 71 | 71 |
| FA-113-1 | Arlanza Vista ES | 1 | Native | 61 | 0 | 13 | 2 | 0 | 4 | 0 | 40 | 0 | 120 | 0 | 76 |
| FA-113-1 | Arlanza Vista ES | 2 | Native | 33 | 0 | 8 | 0 | 0 | 2 | 0 | 18 | 0 | 61 | 41 | 41 |
| FA-115-1 | Palmyrita ES | 1 | Native | 43 | 0 | 9 | 2 | 0 | 2 | 0 | 28 | 0 | 84 | 0 | 54 |
| FA-116-1 | Citrus Row ES | 1 | Native | 60 | 0 | 15 | 2 | 0 | 4 | 0 | 42 | 0 | 123 | 0 | 77 |
| FA-116-1 | Citrus Row ES | 2 | Native | 47 | 5 | 10 | 0 | 0 | 3 | 0 | 26 | 0 | 91 | 0 | 62 |
| FA-118-1 | Sugarloaf ES | 1 | Native | 50 | 6 | 11 | 2 | 0 | 3 | 0 | 33 | 0 | 105 | 0 | 69 |
| FA-201-1 | La Cadena MS | 1 | Native | 78 | 4 | 18 | 2 | 0 | 5 | 0 | 47 | 0 | 154 | 0 | 102 |
| FA-201-1 | La Cadena MS | 2 | Legacy | 37 | 0 | 9 | 2 | 0 | 1 | 11 | 21 | 6 | 87 | 0 | 48 |
| FA-202-1 | University Knolls MS | 1 | Native | 88 | 6 | 17 | 2 | 0 | 6 | 0 | 55 | 0 | 174 | 0 | 113 |
| FA-202-1 | University Knolls MS | 2 | Native | 71 | 0 | 15 | 0 | 0 | 4 | 0 | 41 | 0 | 131 | 0 | 86 |
| FA-202-1 | University Knolls MS | 3 | Native | 52 | 0 | 11 | 2 | 0 | 2 | 0 | 30 | 0 | 97 | 0 | 65 |
| FA-203-1 | Pigeon Pass MS | 1 | Native | 74 | 0 | 16 | 2 | 0 | 5 | 0 | 44 | 0 | 141 | 92 | 92 |
| FA-203-1 | Pigeon Pass MS | 2 | Native | 53 | 0 | 12 | 2 | 0 | 3 | 0 | 29 | 0 | 99 | 67 | 67 |
| FA-204-1 | Jurupa Bluff MS | 1 | Legacy | 52 | 0 | 13 | 4 | 0 | 3 | 6 | 34 | 8 | 120 | 69 | 69 |
| FA-205-1 | Sierra Loma MS | 1 | Native | 92 | 8 | 21 | 4 | 0 | 6 | 0 | 58 | 0 | 189 | 0 | 125 |
| FA-205-1 | Sierra Loma MS | 2 | Native | 81 | 0 | 17 | 2 | 0 | 4 | 0 | 46 | 0 | 150 | 0 | 100 |
| FA-301-1 | Arroyo Vista HS | 1 | Native | 96 | 0 | 22 | 4 | 0 | 7 | 0 | 61 | 0 | 190 | 0 | 122 |
| FA-301-1 | Arroyo Vista HS | 2 | Native | 84 | 6 | 18 | 2 | 0 | 5 | 0 | 52 | 0 | 167 | 0 | 110 |
| FA-301-1 | Arroyo Vista HS | 3 | Native | 77 | 0 | 16 | 2 | 0 | 4 | 0 | 43 | 0 | 142 | 0 | 95 |
| FA-301-1 | Arroyo Vista HS | 4 | Native | 49 | 0 | 12 | 6 | 0 | 2 | 0 | 31 | 0 | 100 | 0 | 67 |
| FA-301-2 | Arroyo Vista HS | 1 | Native | 38 | 0 | 12 | 8 | 0 | 6 | 0 | 33 | 0 | 97 | 0 | 58 |
| FA-301-2 | Arroyo Vista HS | 2 | Native | 29 | 0 | 7 | 0 | 0 | 2 | 0 | 18 | 0 | 56 | 0 | 36 |
| FA-302-1 | Palm Canyon HS | 1 | Native | 102 | 8 | 21 | 2 | 0 | 8 | 0 | 66 | 0 | 207 | 0 | 133 |
| FA-302-1 | Palm Canyon HS | 2 | Native | 94 | 0 | 19 | 2 | 0 | 6 | 0 | 57 | 0 | 178 | 0 | 115 |
| FA-302-1 | Palm Canyon HS | 3 | Native | 83 | 0 | 18 | 4 | 0 | 5 | 0 | 49 | 0 | 159 | 0 | 105 |
| FA-302-2 | Palm Canyon HS | 1 | Native | 44 | 0 | 14 | 6 | 0 | 6 | 0 | 38 | 0 | 108 | 0 | 64 |
| FA-303-1 | Hawarden HS | 1 | Native | 91 | 0 | 20 | 4 | 0 | 6 | 0 | 58 | 0 | 179 | 0 | 115 |
| FA-303-1 | Hawarden HS | 2 | Native | 87 | 4 | 17 | 2 | 0 | 6 | 0 | 50 | 0 | 166 | 0 | 110 |
| FA-303-1 | Hawarden HS | 3 | Native | 64 | 0 | 14 | 4 | 0 | 3 | 0 | 37 | 0 | 122 | 0 | 82 |
| FA-303-2 | Hawarden HS | 1 | Native | 36 | 0 | 11 | 8 | 0 | 5 | 0 | 30 | 0 | 90 | 0 | 55 |
| FA-303-2 | Hawarden HS | 2 | Native | 22 | 0 | 6 | 2 | 0 | 1 | 0 | 14 | 0 | 45 | 0 | 30 |
| FA-304-1 | Martin Grove HS | 1 | Native | 98 | 0 | 22 | 4 | 0 | 7 | 0 | 63 | 0 | 194 | 0 | 124 |
| FA-304-1 | Martin Grove HS | 2 | Native | 89 | 5 | 18 | 2 | 0 | 6 | 0 | 54 | 0 | 174 | 0 | 114 |
| FA-304-1 | Martin Grove HS | 3 | Native | 72 | 0 | 15 | 4 | 0 | 4 | 0 | 42 | 0 | 137 | 0 | 91 |
| FA-305-1 | Alessandro Heights HS | 1 | Native | 94 | 0 | 20 | 4 | 0 | 7 | 0 | 60 | 0 | 185 | 0 | 118 |
| FA-305-1 | Alessandro Heights HS | 2 | Native | 76 | 0 | 17 | 2 | 12 | 5 | 0 | 48 | 0 | 160 | 0 | 107 |
| FA-305-1 | Alessandro Heights HS | 3 | Legacy | 45 | 0 | 11 | 6 | 0 | 2 | 14 | 28 | 9 | 115 | 45 | 62 |
| FA-401-1 | District Office / Warehouse | 1 | Native | 86 | 12 | 14 | 2 | 0 | 8 | 0 | 57 | 0 | 179 | 0 | 114 |
| FA-401-1 | District Office / Warehouse | 2 | Native | 63 | 0 | 28 | 10 | 0 | 4 | 0 | 49 | 0 | 154 | 0 | 101 |
| FA-402-1 | Magnolia Adult Ed Ctr | 1 | Native | 49 | 0 | 9 | 2 | 0 | 3 | 0 | 29 | 0 | 92 | 0 | 60 |
| FA-403-1 | Corporation Yard | 1 | Legacy | 19 | 0 | 14 | 6 | 0 | 0 | 3 | 18 | 2 | 62 | 0 | 39 |
| Total |   |   |   | 3297 | 74 | 754 | 149 | 56 | 206 | 54 | 2074 | 41 | 6705 | 539 | 4330 |

… (more columns in the original file)

**Sheet: Battery check**

| Battery check with every head that can change changed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shop Standard 07 sec. 3: Ah needed = \[(standby A x 24 h) + (alarm A x alarm time)\] x 1.20. Alarm time 5 min, or 15 min on voice evac. The 5 NX-200 panels are left out, they never take these heads. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Panel ID | Site | Model | PD-60 going in (+0.10 mA) | PD-60T going in (+0.12 mA) | HD-60 / 60H going in (+0.08 mA) | Added standby (mA) | Standby now (A) | Standby after (A) | Alarm (A) | Alarm time (min) | Ah needed today | Ah needed after | Set in panel (Ah) | Result after | Size it needs (Ah) |
| FA-101-1 | Gage Canal ES | NX-400 | 46 | 0 | 14 | 5.72 | 0.331 | 0.3367 | 1.92 | 5 | 9.7248 | 9.8895 | 12 | OK |   |
| FA-102-1 | Blaine Street ES | NX-1000 | 99 | 6 | 25 | 12.62 | 0.512 | 0.5246 | 2.85 | 5 | 15.0306 | 15.3941 | 18 | OK |   |
| FA-112-1 | Mockingbird Canyon ES | NX-400 | 57 | 0 | 14 | 6.82 | 0.351 | 0.3578 | 1.96 | 5 | 10.3048 | 10.5012 | 12 | OK |   |
| FA-113-1 | Arlanza Vista ES | NX-1000 | 94 | 0 | 23 | 11.24 | 0.524 | 0.5352 | 2.72 | 5 | 15.3632 | 15.6869 | 18 | OK |   |
| FA-118-1 | Sugarloaf ES | NX-400 | 50 | 6 | 13 | 6.76 | 0.236 | 0.2428 | 1.52 | 5 | 6.9488 | 7.1435 | 7 | TOO SMALL | 12 |
| FA-201-1 | La Cadena MS | NX-1000 | 78 | 4 | 20 | 9.88 | 0.716 | 0.7259 | 3.6 | 5 | 20.9808 | 21.2653 | 26 | OK |   |
| FA-202-1 | University Knolls MS | NX-3000 | 211 | 6 | 47 | 25.58 | 0.931 | 0.9566 | 5.8 | 15 | 28.5528 | 29.2895 | 33 | OK |   |
| FA-205-1 | Sierra Loma MS | NX-1000 | 173 | 8 | 44 | 21.78 | 0.603 | 0.6248 | 3.48 | 5 | 17.7144 | 18.3417 | 18 | TOO SMALL | 26 |
| FA-302-1 | Palm Canyon HS | NX-3000 | 279 | 8 | 66 | 34.14 | 1.524 | 1.5581 | 7.4 | 15 | 46.1112 | 47.0944 | 55 | OK |   |
| FA-302-2 | Palm Canyon HS | NX-400 | 44 | 0 | 20 | 6 | 0.426 | 0.432 | 4.2 | 15 | 13.5288 | 13.7016 | 18 | OK |   |
| FA-401-1 | District Office / Warehouse | NX-3000 | 149 | 12 | 54 | 20.66 | 0.879 | 0.8997 | 3.9 | 5 | 25.7052 | 26.3002 | 26 | TOO SMALL | 33 |
| FA-104-1 | Navel Grove ES | NX-400 | 53 | 0 | 10 | 6.1 | 0.236 | 0.2421 | 1.38 | 5 | 6.9348 | 7.1105 | 7 | TOO SMALL | 12 |
| FA-106-1 | Tequesquite ES | NX-400 | 52 | 4 | 15 | 6.88 | 0.343 | 0.3499 | 2.1 | 5 | 10.0884 | 10.2865 | 12 | OK |   |
| FA-107-1 | Victoria Ranch ES | NX-1000 | 96 | 0 | 22 | 11.36 | 0.497 | 0.5084 | 2.6 | 5 | 14.5736 | 14.9008 | 18 | OK |   |
| FA-115-1 | Palmyrita ES | NX-400 | 43 | 0 | 11 | 5.18 | 0.308 | 0.3132 | 1.74 | 5 | 9.0444 | 9.1936 | 12 | OK |   |
| FA-116-1 | Citrus Row ES | NX-1000 | 107 | 5 | 27 | 13.46 | 0.539 | 0.5525 | 2.95 | 5 | 15.8182 | 16.2058 | 18 | OK |   |
| FA-203-1 | Pigeon Pass MS | NX-1000 | 127 | 0 | 32 | 15.26 | 0.695 | 0.7103 | 3.35 | 5 | 20.351 | 20.7905 | 26 | OK |   |
| FA-301-1 | Arroyo Vista HS | NX-3000 | 306 | 6 | 82 | 37.88 | 1.361 | 1.3989 | 5.1 | 5 | 39.7068 | 40.7977 | 55 | OK |   |
| FA-301-2 | Arroyo Vista HS | NX-1000 | 67 | 0 | 27 | 8.86 | 0.502 | 0.5109 | 2.9 | 5 | 14.7476 | 15.0028 | 18 | OK |   |
| FA-304-1 | Martin Grove HS | NX-3000 | 259 | 5 | 65 | 31.7 | 1.058 | 1.0897 | 6.9 | 15 | 32.5404 | 33.4534 | 33 | TOO SMALL | 55 |
| FA-305-1 | Alessandro Heights HS | NX-3000 | 182 | 0 | 43 | 21.64 | 1.538 | 1.5596 | 5.25 | 5 | 44.8194 | 45.4426 | 55 | OK |   |
| FA-402-1 | Magnolia Adult Ed Ctr | NX-400 | 49 | 0 | 11 | 5.78 | 0.328 | 0.3338 | 1.83 | 5 | 9.6294 | 9.7959 | 12 | OK |   |
| FA-109-1 | Spruce Street ES | NX-400 | 48 | 0 | 12 | 5.76 | 0.321 | 0.3268 | 1.88 | 5 | 9.4328 | 9.5987 | 12 | OK |   |
| FA-110-1 | Canyon Wren ES | NX-1000 | 91 | 0 | 20 | 10.7 | 0.505 | 0.5157 | 2.44 | 5 | 14.788 | 15.0962 | 18 | OK |   |
| FA-303-1 | Hawarden HS | NX-3000 | 242 | 4 | 61 | 29.56 | 1.458 | 1.4876 | 5.6 | 5 | 42.5504 | 43.4017 | 55 | OK |   |
| FA-303-2 | Hawarden HS | NX-1000 | 58 | 0 | 27 | 7.96 | 0.482 | 0.49 | 2.75 | 5 | 14.1566 | 14.3858 | 18 | OK |   |
| Stock sizes (Ah, 12 V pairs) |   | 7 | 12 | 18 | 26 | 33 | 55 |   |   |   |   |   |   |   |   |
| Standby and alarm loads are whole-panel figures from the 2025 annual, detectors included, so only the added current goes on top. Alarm load does not change with 60-series (PB-26-01). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Heads the present set will carry" is how many can change, any mix, before the present set falls under the required figure. One-for-one replacement is fine up to that number. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Before ordering, check that the bigger set fits the cabinet. The panel list does not give cabinet sizes. The 55 Ah at Martin Grove is the one to look at first. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If the two blocked loops are ever cleared of 30-series and their 40-series heads change too |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FA-201-1 | La Cadena MS, loop 2 | Adds mA | 4.58 | Ah needed | 21.3972 | Set (Ah) | 26 | OK |   |   |   |   |   |   |   |
| FA-305-1 | Alessandro Heights HS, loop 3 | Adds mA | 5.86 | Ah needed | 45.6114 | Set (Ah) | 55 | OK |   |   |   |   |   |   |   |
| Does not include whatever replaces the 30-series devices themselves. Their standby current is not in Norvane's papers. Recheck then. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Loads and tests**

| Firmware loads, board swaps and the testing after each |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shop Standard 07 sec. 4. Test once per panel, after the last step. Alarm, supervisory and trouble must each reach the monitoring desk, ext. 4417. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Panel ID | Site | Firmware now | What gets done | Panel down for loading (min) | Total points | SLC loops | Points to test (10%, rounded up) | Minimum on each loop | NACs | Program edit that goes with it | Points touched by the edit | Others to test, 10% | Edit test total | Notes |
| FA-104-1 | Navel Grove ES | 5.4 | Load 6.2 | 25 | 91 | 1 | 10 | 1 | Every NAC | 14 ID-40 type codes | 14 | 8 | 22 |   |
| FA-106-1 | Tequesquite ES | 6.1 | Load 6.2 | 25 | 110 | 1 | 11 | 1 | Every NAC |   |   |   |   |   |
| FA-107-1 | Victoria Ranch ES | 5.1 | Load 6.2 | 25 | 173 | 2 | 18 | 1 | Every NAC | Loop 2 switched to Native, with its 5 ID-40 type codes | 68 | 11 | 79 | If the 5 ion heads are changed the same day as the loop switch, one edit test covers both. |
| FA-115-1 | Palmyrita ES | 4.6 | Load 5.4, then 6.2 | 50 | 84 | 1 | 9 | 1 | Every NAC |   |   |   |   |   |
| FA-116-1 | Citrus Row ES | 6.0 | Load 6.2 | 25 | 214 | 2 | 22 | 1 | Every NAC |   |   |   |   |   |
| FA-203-1 | Pigeon Pass MS | 4.9 | Load 5.4, then 6.2 | 50 | 240 | 2 | 24 | 1 | Every NAC |   |   |   |   |   |
| FA-301-1 | Arroyo Vista HS | 20.2 | Load 21.0 | 45 | 599 | 4 | 60 | 1 | Every NAC |   |   |   |   | Same visit as FA-301-2. |
| FA-301-2 | Arroyo Vista HS | 5.2 | Load 6.2 | 25 | 153 | 2 | 16 | 1 | Every NAC |   |   |   |   | Same visit as FA-301-1. |
| FA-304-1 | Martin Grove HS | 18.1 | Load 20.4, then 21.0 | 90 | 505 | 3 | 51 | 1 | Every NAC |   |   |   |   |   |
| FA-305-1 | Alessandro Heights HS | 20.4 | Load 21.0 | 45 | 460 | 3 | 46 | 1 | Every NAC | 12 ID-40 type codes | 12 | 45 | 57 |   |
| FA-402-1 | Magnolia Adult Ed Ctr | 5.4 | Load 6.2 | 25 | 92 | 1 | 10 | 1 | Every NAC |   |   |   |   | Night classes to 9:30 Mon-Thu. |
| FA-109-1 | Spruce Street ES | 5.2 | Board swap (rev E, 6.2 on it) | Swap time | 92 | 1 | 10 | 1 | Every NAC |   |   |   |   |   |
| FA-110-1 | Canyon Wren ES | 4.8 | Load 5.4, then board swap (rev E, 6.2 on it) | 25 + swap time | 161 | 2 | 17 | 1 | Every NAC | 8 ID-40 type codes | 8 | 16 | 24 |   |
| FA-303-1 | Hawarden HS | 20.4 | Load 21.0 | 45 | 467 | 3 | 47 | 1 | Every NAC |   |   |   |   | Same visit as FA-303-2. |
| FA-303-2 | Hawarden HS | 5.4 | Board swap (rev E, 6.2 on it) | Swap time | 135 | 2 | 14 | 1 | Every NAC |   |   |   |   | Same visit as FA-303-1. |
| Total |   |   |   |   | 3576 |   | 365 |   |   |   |   |   |   |   |
| NACs: every one gets tested after a load or board swap, on top of the points. The panel list does not carry NAC counts, so read the number off the program printout. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Edit test: every point the edit touches, plus 10% of the initiating devices it does not touch, up to 50. The list does not split pulls from modules, so I took 10% of all other points. The real number is the same or a little lower. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loads and swaps are done with no students on site, one person walking the buildings until the panel is back (sec. 2.3). Kai and Joe have NX-Load 8. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every head changed also gets its own function test at the head, plus a sensitivity reading on smokes. Those are not in these counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Panels that are ready now need no load, so no load test. Minutes are Norvane's figures for the load only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: NX-200 head count**

| Box Springs Unified School District |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Installed Norvane 40-series heads on NX-200 panels, by site and model |   |   |   |   |   |   |   |   |   |
| For the Norvane service stock held for NX-200 owners. Counts from panel program printouts, 2025 annual tests. Five sites, one NX-200 panel at each. |   |   |   |   |   |   |   |   |   |
| Panel ID | Site | Panel | PD-40 | PD-40T | HD-40 | HD-40H | ID-40 | PD-40R (duct) | Total heads |
| FA-103-1 | Linden Street ES | NX-200 | 38 | 0 | 9 | 2 | 11 | 2 | 62 |
| FA-105-1 | Monroe Street ES | NX-200 | 44 | 0 | 11 | 1 | 6 | 0 | 62 |
| FA-108-1 | Rancho Loma ES | NX-200 | 41 | 0 | 8 | 2 | 0 | 2 | 53 |
| FA-204-1 | Jurupa Bluff MS | NX-200 | 52 | 0 | 13 | 4 | 0 | 3 | 72 |
| FA-403-1 | Corporation Yard | NX-200 | 19 | 0 | 14 | 6 | 0 | 0 | 39 |
| Total |   |   | 194 | 0 | 55 | 15 | 17 | 7 | 288 |
| 40-series heads only. 30-series detectors are not counted. |   |   |   |   |   |   |   |   |   |
| Contact: Judith Morrison, jmorrison@boxspringsusd.org |   |   |   |   |   |   |   |   |   |
