# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FS-25-04\_LP-5\_communicator.docx

[Open the file](inputs/FS-25-04_LP-5_communicator.docx) · Word document, 37 KB

[TABLE]

**What changed**

The phone company is pulling the copper lines. The LP-5 takes the panel's dialer output and sends it over two cellular carriers. The panel program does not change. The old dialer stays in the panel.

**Where it goes**

| **Panel**                        | **Use**                                                              |
|----------------------------------|----------------------------------------------------------------------|
| Norvane NX-400, NX-1000, NX-3000 | LP-5, capture from the dialer jacks                                  |
| Castellan CS series              | LP-5, capture from the dialer jacks. Set dialer to Contact ID first. |
| Castellan C-8, Norvane NX-200    | LP-5R, three relay inputs: alarm, supervisory, trouble               |

**Before you start**

- Account on test with the monitoring desk, ext. 4417. Check in at the office.

- Walk the signal meter around the room first. You need 3 bars or better on both carriers. If not, use the 25 ft antenna kit, not a splice.

- Write down the account number from the panel, not from the old label on the door.

**Do this**

1.  Mount the LP-5 within 20 ft of the panel, in conduit, same room.

2.  Power from panel AUX, 24 VDC. Red to +, black to -.

3.  Land dialer line 1 on T1/R1 and line 2 on T2/R2. Pull the phone company line off and tag it.

4.  Power up and wait for both carrier lights to go steady green. Takes up to 4 minutes.

5.  Send alarm, supervisory and trouble. Monitoring desk reads back all three.

**Watch for**

- **Blinking green is not done.** Steady green on both or it is only on one carrier.

- **Line 2 trouble.** If the panel shows LINE 2 FAIL after the swap, T2/R2 is open. Do not turn off line 2 supervision to clear it.

- **Elevator phones.** Some sites share the pair. Check for dial tone use before you tag a line.

**When you are done**

- Account off test. Panel normal.

- Log book: LP-5 serial number, signal on both carriers, time of the three test signals.

- Text the serial number and panel ID to the shop for the panel list.

*Sources: LinkPoint LP-5 installation manual Rev D; Shop Standard 07. Questions: Joe Morgan, 951-555-0162.*

## Fire\_Alarm\_Panel\_List\_2026-02-06.xlsx

[Open the file](inputs/Fire_Alarm_Panel_List_2026-02-06.xlsx) · Excel workbook, 15 KB

**Sheet: Panels**

| Fire alarm panel list - Box Springs Unified School District |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Electronics &amp; Life Safety Shop. Loads and firmware as recorded at the 2025 annual test. Exported 2/6/2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Panel ID | Site | Panel location | Make | Model | CPU rev | Firmware | NX-Net | Voice evac | SLC loops | Batt (Ah) | Standby load (A) | Alarm load (A) | Batt date | Last annual | Annual by |
| FA-101-1 | Gage Canal ES | Admin elec rm | Norvane | NX-400 | D | 6.2 |   | N | 1 | 12 | 0.331 | 1.92 | 2024-06-25 | 2025-06-09 | K. Stallworth |
| FA-102-1 | Blaine Street ES | Admin elec rm | Norvane | NX-1000 | D | 6.2 |   | N | 2 | 18 | 0.512 | 2.85 | 2023-07-06 | 2025-06-11 | J. Morgan |
| FA-103-1 | Linden Street ES | Workroom closet | Norvane | NX-200 | - | 3.4 |   | N | 1 | 12 | 0.339 | 1.7 | 2022-12-08 | 2025-06-13 | K. Stallworth |
| FA-104-1 | Navel Grove ES | Admin elec rm | Norvane | NX-400 | C | 5.4 |   | N | 1 | 7 | 0.236 | 1.38 | 2023-01-27 | 2025-06-16 | J. Ferguson |
| FA-105-1 | Monroe Street ES | Boiler rm, bldg B | Norvane | NX-200 | - | 3.1 |   | N | 1 | 12 | 0.329 | 1.65 | 2024-09-18 | 2025-06-17 | J. Morgan |
| FA-106-1 | Tequesquite ES | Admin elec rm | Norvane | NX-400 | D | 6.1 |   | N | 1 | 12 | 0.343 | 2.1 | 2022-12-28 | 2025-06-18 | J. Morgan |
| FA-107-1 | Victoria Ranch ES | MPR stage closet | Norvane | NX-1000 | C | 5.1 |   | N | 2 | 18 | 0.497 | 2.6 | 2023-11-14 | 2025-06-20 | K. Stallworth |
| FA-108-1 | Rancho Loma ES | Admin elec rm | Norvane | NX-200 | - | 3.4 |   | N | 1 | 12 | 0.313 | 1.55 | 2022-11-16 | 2025-06-24 | J. Ferguson |
| FA-109-1 | Spruce Street ES | Admin elec rm | Norvane | NX-400 | B | 5.2 |   | N | 1 | 12 | 0.321 | 1.88 | 2023-02-24 | 2025-07-03 | I. Powell |
| FA-110-1 | Canyon Wren ES | Library workroom | Norvane | NX-1000 | B | 4.8 |   | N | 2 | 18 | 0.505 | 2.44 | 2025-02-05 | 2025-06-26 | J. Ferguson |
| FA-111-1 | Rosewood ES | Admin elec rm | Castellan | CS-640 | - | 8.13 |   | N | 1 | 12 | 0.241 | 1.8 | 2024-09-10 | 2025-06-27 | J. Morgan |
| FA-112-1 | Mockingbird Canyon ES | Admin elec rm | Norvane | NX-400 | E | 6.2 |   | N | 1 | 12 | 0.351 | 1.96 | 2025-01-17 | 2025-06-30 | K. Stallworth |
| FA-113-1 | Arlanza Vista ES | Admin elec rm | Norvane | NX-1000 | D | 6.2 |   | N | 2 | 18 | 0.524 | 2.72 | 2023-05-12 | 2025-07-02 | K. Stallworth |
| FA-114-1 | Wood Road ES | Admin elec rm | Castellan | CS-640 | - | 8.13 |   | N | 1 | 12 | 0.236 | 1.75 | 2024-05-06 | 2025-07-03 | J. Morgan |
| FA-115-1 | Palmyrita ES | Admin elec rm | Norvane | NX-400 | C | 4.6 |   | N | 1 | 12 | 0.308 | 1.74 | 2023-01-05 | 2025-07-08 | K. Stallworth |
| FA-116-1 | Citrus Row ES | Admin elec rm | Norvane | NX-1000 | D | 6.0 |   | N | 2 | 18 | 0.539 | 2.95 | 2024-11-21 | 2025-07-09 | J. Ferguson |
| FA-117-1 | Mission Grade ES | Admin elec rm | Castellan | CS-640 | - | 8.10 |   | N | 1 | 12 | 0.252 | 1.88 | 2024-01-22 | 2025-07-10 | I. Powell |
| FA-118-1 | Sugarloaf ES | MPR elec rm | Norvane | NX-400 | E | 6.2 |   | N | 1 | 7 | 0.236 | 1.52 | 2023-11-27 | 2025-07-11 | I. Powell |
| FA-119-1 | Overlook ES | Admin elec rm | Castellan | CS-1280 | - | 8.13 |   | Y | 2 | 26 | 0.388 | 4.6 | 2023-09-04 | 2025-07-14 | K. Stallworth |
| FA-120-1 | Highgrove Station ES | MPR elec rm | Castellan | CS-640 | - | 8.13 |   | N | 1 | 12 | 0.229 | 1.7 | 2023-02-15 | 2025-07-15 | K. Stallworth |
| FA-201-1 | La Cadena MS | Admin elec rm | Norvane | NX-1000 | D | 6.2 |   | N | 2 | 26 | 0.716 | 3.6 | 2022-12-05 | 2025-07-17 | K. Stallworth |
| FA-202-1 | University Knolls MS | Admin elec rm | Norvane | NX-3000 | - | 21.0 |   | Y | 3 | 33 | 0.931 | 5.8 | 2023-05-31 | 2025-07-18 | J. Morgan |
| FA-203-1 | Pigeon Pass MS | Custodial office | Norvane | NX-1000 | C | 4.9 |   | N | 2 | 26 | 0.695 | 3.35 | 2024-04-16 | 2025-07-21 | K. Stallworth |
| FA-204-1 | Jurupa Bluff MS | Admin elec rm | Norvane | NX-200 | - | 3.4 |   | N | 1 | 18 | 0.496 | 2.2 | 2025-01-06 | 2025-07-22 | J. Morgan |
| FA-205-1 | Sierra Loma MS | Admin elec rm | Norvane | NX-1000 | E | 6.2 |   | N | 2 | 18 | 0.603 | 3.48 | 2023-06-23 | 2025-07-23 | J. Morgan |
| FA-206-1 | Trautwein Creek MS | Admin elec rm | Castellan | CS-1280 | - | 8.13 |   | Y | 2 | 33 | 0.534 | 5.2 | 2024-05-07 | 2025-07-24 | K. Stallworth |
| FA-301-1 | Arroyo Vista HS | Admin elec rm | Norvane | NX-3000 | - | 20.2 | AVHS node 1 | N | 4 | 55 | 1.361 | 5.1 | 2024-05-24 | 2025-07-25 | I. Powell |
| FA-301-2 | Arroyo Vista HS | Gym elec rm | Norvane | NX-1000 | D | 5.2 | AVHS node 2 | N | 2 | 18 | 0.502 | 2.9 | 2023-09-06 | 2025-07-25 | I. Powell |
| FA-302-1 | Palm Canyon HS | Admin elec rm | Norvane | NX-3000 | - | 21.0 | PCHS node 1 | Y | 3 | 55 | 1.524 | 7.4 | 2023-03-31 | 2025-07-29 | I. Powell |
| FA-302-2 | Palm Canyon HS | Gym elec rm | Norvane | NX-400 | E | 6.2 | PCHS node 2 | Y | 1 | 18 | 0.426 | 4.2 | 2023-09-20 | 2025-07-29 | I. Powell |
| FA-303-1 | Hawarden HS | Admin elec rm | Norvane | NX-3000 | - | 20.4 | HHS node 1 | N | 3 | 55 | 1.458 | 5.6 | 2024-10-02 | 2025-06-27 | J. Ferguson |
| FA-303-2 | Hawarden HS | Gym elec rm | Norvane | NX-1000 | B | 5.4 | HHS node 2 | N | 2 | 18 | 0.482 | 2.75 | 2023-10-27 | 2025-06-27 | J. Ferguson |
| FA-304-1 | Martin Grove HS | Admin elec rm | Norvane | NX-3000 | - | 18.1 |   | Y | 3 | 33 | 1.058 | 6.9 | 2025-06-13 | 2025-08-01 | I. Powell |
| FA-305-1 | Alessandro Heights HS | Bldg 100 elec rm | Norvane | NX-3000 | - | 20.4 |   | N | 3 | 55 | 1.538 | 5.25 | 2025-01-23 | 2025-08-05 | J. Ferguson |
| FA-306-1 | Orangecrest Hills HS | Admin elec rm | Castellan | CS-1280 | - | 8.13 |   | Y | 4 | 55 | 0.912 | 7.1 | 2025-06-10 | 2025-08-07 | J. Morgan |
| FA-401-1 | District Office / Warehouse | Elec rm 1 | Norvane | NX-3000 | - | 21.0 |   | N | 2 | 26 | 0.879 | 3.9 | 2024-06-05 | 2025-08-08 | J. Morgan |
| FA-402-1 | Magnolia Adult Ed Ctr | Admin elec rm | Norvane | NX-400 | D | 5.4 |   | N | 1 | 12 | 0.328 | 1.83 | 2025-04-11 | 2025-08-11 | J. Ferguson |
| FA-403-1 | Corporation Yard | Elec shop | Norvane | NX-200 | - | 3.1 |   | N | 1 | 12 | 0.277 | 1.2 | 2025-03-17 | 2025-08-12 | K. Stallworth |
| FA-404-1 | Transportation Yard | Dispatch | Castellan | C-8 | - | - |   | N | 0 | 7 | 0.118 | 0.95 | 2024-04-12 | 2025-08-13 | K. Stallworth |
| FA-405-1 | Nutrition Services | Dock office | Castellan | CS-640 | - | 8.10 |   | N | 1 | 12 | 0.205 | 1.62 | 2025-07-15 | 2025-08-15 | K. Stallworth |

… (more columns in the original file)

**Sheet: Norvane SLC loops**

| Norvane SLC loop counts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Device counts from panel program printouts, 2025 annual. All 40-series heads are on B-40 bases unless counted under B-30. PD-40R heads are in DH-40 duct housings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Panel ID | Site | Loop | Loop mode | PD-40 | PD-40T | HD-40 | HD-40H | ID-40 | PD-40R | 30-series det. | Modules &amp; pulls | 30-series modules | Total points | Heads on B-30 bases | Notes |
| FA-101-1 | Gage Canal ES | 1 | Native | 46 | 0 | 12 | 2 | 0 | 3 | 0 | 31 | 0 | 94 | 0 |   |
| FA-102-1 | Blaine Street ES | 1 | Native | 58 | 0 | 14 | 2 | 0 | 4 | 0 | 38 | 0 | 116 | 0 |   |
| FA-102-1 | Blaine Street ES | 2 | Native | 41 | 6 | 9 | 0 | 0 | 2 | 0 | 24 | 0 | 82 | 0 | Bldgs E-G and portables |
| FA-103-1 | Linden Street ES | 1 | Legacy | 38 | 0 | 9 | 2 | 11 | 2 | 7 | 27 | 4 | 100 | 38 |   |
| FA-104-1 | Navel Grove ES | 1 | Native | 39 | 0 | 8 | 2 | 14 | 2 | 0 | 26 | 0 | 91 | 0 | ID-40s are corridor heads, bldg A |
| FA-105-1 | Monroe Street ES | 1 | Legacy | 44 | 0 | 11 | 1 | 6 | 0 | 4 | 29 | 9 | 104 | 56 |   |
| FA-106-1 | Tequesquite ES | 1 | Native | 52 | 4 | 13 | 2 | 0 | 4 | 0 | 35 | 0 | 110 | 0 |   |
| FA-107-1 | Victoria Ranch ES | 1 | Native | 55 | 0 | 12 | 2 | 0 | 3 | 0 | 33 | 0 | 105 | 0 |   |
| FA-107-1 | Victoria Ranch ES | 2 | Legacy | 36 | 0 | 8 | 0 | 5 | 0 | 0 | 19 | 0 | 68 | 0 | Last 30-series devices removed 8/24, mode never changed |
| FA-108-1 | Rancho Loma ES | 1 | Legacy | 41 | 0 | 8 | 2 | 0 | 2 | 9 | 22 | 3 | 87 | 0 |   |
| FA-109-1 | Spruce Street ES | 1 | Native | 48 | 0 | 10 | 2 | 0 | 2 | 0 | 30 | 0 | 92 | 60 |   |
| FA-110-1 | Canyon Wren ES | 1 | Native | 49 | 0 | 11 | 2 | 8 | 3 | 0 | 30 | 0 | 103 | 0 |   |
| FA-110-1 | Canyon Wren ES | 2 | Native | 34 | 0 | 7 | 0 | 0 | 0 | 0 | 17 | 0 | 58 | 0 |   |
| FA-112-1 | Mockingbird Canyon ES | 1 | Native | 57 | 0 | 12 | 2 | 0 | 4 | 0 | 36 | 0 | 111 | 71 |   |
| FA-113-1 | Arlanza Vista ES | 1 | Native | 61 | 0 | 13 | 2 | 0 | 4 | 0 | 40 | 0 | 120 | 0 |   |
| FA-113-1 | Arlanza Vista ES | 2 | Native | 33 | 0 | 8 | 0 | 0 | 2 | 0 | 18 | 0 | 61 | 41 | Original wing, old bases |
| FA-115-1 | Palmyrita ES | 1 | Native | 43 | 0 | 9 | 2 | 0 | 2 | 0 | 28 | 0 | 84 | 0 |   |
| FA-116-1 | Citrus Row ES | 1 | Native | 60 | 0 | 15 | 2 | 0 | 4 | 0 | 42 | 0 | 123 | 0 |   |
| FA-116-1 | Citrus Row ES | 2 | Native | 47 | 5 | 10 | 0 | 0 | 3 | 0 | 26 | 0 | 91 | 0 |   |
| FA-118-1 | Sugarloaf ES | 1 | Native | 50 | 6 | 11 | 2 | 0 | 3 | 0 | 33 | 0 | 105 | 0 |   |
| FA-201-1 | La Cadena MS | 1 | Native | 78 | 4 | 18 | 2 | 0 | 5 | 0 | 47 | 0 | 154 | 0 |   |
| FA-201-1 | La Cadena MS | 2 | Legacy | 37 | 0 | 9 | 2 | 0 | 1 | 11 | 21 | 6 | 87 | 0 | Shops and locker rms still on 30-series |
| FA-202-1 | University Knolls MS | 1 | Native | 88 | 6 | 17 | 2 | 0 | 6 | 0 | 55 | 0 | 174 | 0 |   |
| FA-202-1 | University Knolls MS | 2 | Native | 71 | 0 | 15 | 0 | 0 | 4 | 0 | 41 | 0 | 131 | 0 |   |
| FA-202-1 | University Knolls MS | 3 | Native | 52 | 0 | 11 | 2 | 0 | 2 | 0 | 30 | 0 | 97 | 0 | Gym / locker |
| FA-203-1 | Pigeon Pass MS | 1 | Native | 74 | 0 | 16 | 2 | 0 | 5 | 0 | 44 | 0 | 141 | 92 |   |
| FA-203-1 | Pigeon Pass MS | 2 | Native | 53 | 0 | 12 | 2 | 0 | 3 | 0 | 29 | 0 | 99 | 67 |   |
| FA-204-1 | Jurupa Bluff MS | 1 | Legacy | 52 | 0 | 13 | 4 | 0 | 3 | 6 | 34 | 8 | 120 | 69 |   |
| FA-205-1 | Sierra Loma MS | 1 | Native | 92 | 8 | 21 | 4 | 0 | 6 | 0 | 58 | 0 | 189 | 0 |   |
| FA-205-1 | Sierra Loma MS | 2 | Native | 81 | 0 | 17 | 2 | 0 | 4 | 0 | 46 | 0 | 150 | 0 |   |
| FA-301-1 | Arroyo Vista HS | 1 | Native | 96 | 0 | 22 | 4 | 0 | 7 | 0 | 61 | 0 | 190 | 0 |   |
| FA-301-1 | Arroyo Vista HS | 2 | Native | 84 | 6 | 18 | 2 | 0 | 5 | 0 | 52 | 0 | 167 | 0 |   |
| FA-301-1 | Arroyo Vista HS | 3 | Native | 77 | 0 | 16 | 2 | 0 | 4 | 0 | 43 | 0 | 142 | 0 |   |
| FA-301-1 | Arroyo Vista HS | 4 | Native | 49 | 0 | 12 | 6 | 0 | 2 | 0 | 31 | 0 | 100 | 0 | Shops |
| FA-301-2 | Arroyo Vista HS | 1 | Native | 38 | 0 | 12 | 8 | 0 | 6 | 0 | 33 | 0 | 97 | 0 |   |
| FA-301-2 | Arroyo Vista HS | 2 | Native | 29 | 0 | 7 | 0 | 0 | 2 | 0 | 18 | 0 | 56 | 0 | Pool bldg and weight rm |
| FA-302-1 | Palm Canyon HS | 1 | Native | 102 | 8 | 21 | 2 | 0 | 8 | 0 | 66 | 0 | 207 | 0 |   |
| FA-302-1 | Palm Canyon HS | 2 | Native | 94 | 0 | 19 | 2 | 0 | 6 | 0 | 57 | 0 | 178 | 0 |   |
| FA-302-1 | Palm Canyon HS | 3 | Native | 83 | 0 | 18 | 4 | 0 | 5 | 0 | 49 | 0 | 159 | 0 |   |
| FA-302-2 | Palm Canyon HS | 1 | Native | 44 | 0 | 14 | 6 | 0 | 6 | 0 | 38 | 0 | 108 | 0 |   |
| FA-303-1 | Hawarden HS | 1 | Native | 91 | 0 | 20 | 4 | 0 | 6 | 0 | 58 | 0 | 179 | 0 |   |
| FA-303-1 | Hawarden HS | 2 | Native | 87 | 4 | 17 | 2 | 0 | 6 | 0 | 50 | 0 | 166 | 0 |   |
| FA-303-1 | Hawarden HS | 3 | Native | 64 | 0 | 14 | 4 | 0 | 3 | 0 | 37 | 0 | 122 | 0 |   |
| FA-303-2 | Hawarden HS | 1 | Native | 36 | 0 | 11 | 8 | 0 | 5 | 0 | 30 | 0 | 90 | 0 |   |
| FA-303-2 | Hawarden HS | 2 | Native | 22 | 0 | 6 | 2 | 0 | 1 | 0 | 14 | 0 | 45 | 0 |   |
| FA-304-1 | Martin Grove HS | 1 | Native | 98 | 0 | 22 | 4 | 0 | 7 | 0 | 63 | 0 | 194 | 0 |   |
| FA-304-1 | Martin Grove HS | 2 | Native | 89 | 5 | 18 | 2 | 0 | 6 | 0 | 54 | 0 | 174 | 0 |   |
| FA-304-1 | Martin Grove HS | 3 | Native | 72 | 0 | 15 | 4 | 0 | 4 | 0 | 42 | 0 | 137 | 0 |   |
| FA-305-1 | Alessandro Heights HS | 1 | Native | 94 | 0 | 20 | 4 | 0 | 7 | 0 | 60 | 0 | 185 | 0 |   |
| FA-305-1 | Alessandro Heights HS | 2 | Native | 76 | 0 | 17 | 2 | 12 | 5 | 0 | 48 | 0 | 160 | 0 |   |
| FA-305-1 | Alessandro Heights HS | 3 | Legacy | 45 | 0 | 11 | 6 | 0 | 2 | 14 | 28 | 9 | 115 | 45 | 300 bldg, 30-series detectors and modules |
| FA-401-1 | District Office / Warehouse | 1 | Native | 86 | 12 | 14 | 2 | 0 | 8 | 0 | 57 | 0 | 179 | 0 |   |
| FA-401-1 | District Office / Warehouse | 2 | Native | 63 | 0 | 28 | 10 | 0 | 4 | 0 | 49 | 0 | 154 | 0 | Warehouse |
| FA-402-1 | Magnolia Adult Ed Ctr | 1 | Native | 49 | 0 | 9 | 2 | 0 | 3 | 0 | 29 | 0 | 92 | 0 |   |
| FA-403-1 | Corporation Yard | 1 | Legacy | 19 | 0 | 14 | 6 | 0 | 0 | 3 | 18 | 2 | 62 | 0 |   |

## Norvane\_I-0612\_60-Series\_install.pdf

[Open the file](inputs/Norvane_I-0612_60-Series_install.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
NORVANE FIRE SYSTEMS
Installation Sheet I-0612 Rev B | December 2025
Norvane Fire Systems technical documentation. For trained personnel.
Page 1
60-Series detectors: installation and maintenance
PD-60, PD-60T, HD-60, HD-60H. Check that the panel firmware and loop mode support the 60-Series before installing.
See Product Bulletin PB-26-01.
LED (2)
Base
TEST mark (magnet)
Figure 1. Head on base, ceiling mount
0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
TENS 0-15
0
1
2
3
4
5
6
7
8
9
ONES 0-9
Figure 2. Address dials, set to 47
1
2
3
SLC -
SLC +
Remote LED
Figure 3. B-60 base terminals
Installing the head
1
Disable the point at the panel.
2
Set the address with the two dials on the back of the head, before it goes on the base. Heads ship at 00, which the
panel does not poll. When replacing a head, copy the address from the old head. The address is in the head, not the
base.
3
Line up the notch on the head with the mark on the base and turn clockwise. On a B-60 base the head seats on the
first click. On a B-40 base it clicks twice. At the first click the head is held up but the contacts are not made.
4
If the B-40 base has the tamper tab fitted, snap the tab off. It stops a 60-Series head at the first click.
5
Leave the yellow dust cover on until the area is clean, then take it off. A covered smoke head will not detect smoke.
6
Enable the point. The panel recognizes the head within 60 seconds.
7
Test the head and record its sensitivity.
Changing a B-30 base to a B-60
Take the loop out of service first. The SLC terminals on the two bases are reversed. Move wires by polarity, not by
terminal number. Keep in and out conductors as separate wires under the clamp plate, not looped.
Terminal
B-30
B-40 and B-60
1
SLC +
SLC -
2
SLC -
SLC +
3
Shield tie point
Remote LED. Do not land shield here.
On a B-60, join the shield drain wires with a listed connector inside the box and insulate them. A reversed base shows
as NO ANSWER at that address.
LED indications
Condition
40-Series
60-Series
Normal, being polled
Red, short blink
Green, short blink
Alarm
Red, steady
Red, steady
Dirty or internal fault
No indication at head
Amber, short blink
Not seated, wrong address, or not recognized
Off
Off

--- page 2 of 2 ---
NORVANE FIRE SYSTEMS
Installation Sheet I-0612 Rev B | December 2025
Norvane Fire Systems technical documentation. For trained personnel.
Page 2
Testing
•
Smoke (PD-60, PD-60T). Use a listed aerosol and pole tester. The 60-Series checks the signal before it alarms, so
alarm can take up to 30 seconds of steady aerosol. A 40-Series head takes about 10. Clear the chamber before
you reset.
•
Magnet. Hold a test magnet at the TEST mark for 3 seconds. This checks the electronics and reporting. It is not a
smoke entry test.
•
Heat (HD-60, PD-60T thermal). Use a heat tester, not an open flame. HD-60 restores by itself. For HD-60H use the
high-range tip.
Sensitivity
Factory setting is level 5, 2.0 %/ft. Listed range is 0.5 to 2.35 %/ft, panel levels 1 to 7. A head outside that range is
replaced. Read it at the panel under Maintenance, Detector Status. Levels 8 and 9 were available on the PD-40 only. If
a point is programmed at 8 or 9, the panel runs the PD-60 at level 7 and logs SENS ADJ. This is normal and is not a
trouble.
Cleaning
An amber blink with DIRTY at the panel means the head has used up its drift compensation. Take the head down,
vacuum it and blow out the chamber with clean dry air. If it does not clear, replace the head. Do not paint any part of the
head or base.
Specifications
PD-60
PD-60T
HD-60
HD-60H
Voltage
15 to 32 VDC
15 to 32 VDC
15 to 32 VDC
15 to 32 VDC
Standby current
0.30 mA
0.34 mA
0.26 mA
0.26 mA
Operating temperature
32 to 120°F
32 to 100°F
-4 to 100°F
-4 to 150°F
Height on B-60
2.0 in
2.2 in
2.0 in
2.0 in
Listed spacing
Per NFPA 72
Per NFPA 72
50 ft
50 ft
```

## Norvane\_PB-26-01\_60-Series.pdf

[Open the file](inputs/Norvane_PB-26-01_60-Series.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
NORVANE FIRE SYSTEMS
Product Bulletin PB-26-01 | January 12, 2026
Norvane Fire Systems technical documentation. For trained personnel.
Page 1
60-Series detectors replace the 40-Series
The 60-Series is now Norvane's standard addressable detector line. The smoke detectors are listed to UL 268, 7th
Edition. Production of 40-Series smoke detectors stopped when that edition took effect in June 2024, and orders since
then have been filled from stock. The last order date for 40-Series heads is April 30, 2026, or earlier if stock runs out.
PD-40R is excepted, see below.
Replacement heads
40-Series
Replace
with
Description
CSFM listing
Standby,
40-Series
(mA)
Standby,
60-Series (mA)
PD-40
PD-60
Photoelectric smoke
7272-2187:0231
0.20
0.30
PD-40T
PD-60T
Photo smoke with 135°F heat
7272-2187:0232
0.22
0.34
HD-40
HD-60
Heat, 135°F fixed and rate of rise
7270-2187:0233
0.18
0.26
HD-40H
HD-60H
Heat, 190°F fixed
7270-2187:0234
0.18
0.26
ID-40
PD-60
Ionization smoke. No ionization model in
the 60-Series.
7272-2187:0231
0.20
0.30
PD-40R
PD-60R
Photo head for DH-40 duct housing
Pending
0.20
0.30
Standby figures are per head, normal condition, LED polling. Current in alarm is the same as the 40-Series, so panel
alarm load is unchanged.
PD-60 replacing PD-40, and the same for PD-40T, HD-40 and HD-40H: the new head reports under the same type code
at the same address. No program edit is needed. PD-60 replacing ID-40: change the point's type code from
SMOKE(ION) to SMOKE(PHOTO).
PD-60R is not released for sale in California until its CSFM listing is issued. Do not fit a PD-60 in a duct housing.
PD-40R remains available until PD-60R is listed.
Panel compatibility
Panel
60-Series supported
Minimum firmware
CPU board
Battery range of charger
(Ah)
NX-200
No. Legacy protocol only.
None
Any
7 to 18
NX-400
Yes
6.2
Rev C or later
7 to 18
NX-1000
Yes
6.2
Rev C or later
7 to 26
NX-3000
Yes
21.0
Any
12 to 55
Warning. Below the minimum firmware the panel shows UNKNOWN TYPE at the address and the head will not
report an alarm. On an NX-200 the address shows INVALID RESPONSE. Do not leave a 60-Series head on a panel
in either condition.
Loop mode
60-Series heads talk Native protocol only. The loop must be set to Native mode. 40-Series heads and modules run in
either mode, and 40-Series and 60-Series heads can share a Native loop.
30-Series detectors and modules talk Legacy protocol only. A loop with even one 30-Series detector or module on it has
to stay in Legacy mode, and 60-Series heads cannot be used on that loop until every 30-Series device is gone. Other
loops on the same panel are not affected. A Legacy loop with no 30-Series devices left on it can be switched to Native in
programming.

--- page 2 of 2 ---
NORVANE FIRE SYSTEMS
Product Bulletin PB-26-01 | January 12, 2026
Norvane Fire Systems technical documentation. For trained personnel.
Page 2
Bases
Base
60-Series head fits?
B-60
Yes. Standard base for new work.
B-40
Yes. Head seats on the second click.
B-30 (flanged)
No. Replace with B-60. Terminals are in a different order, see I-0612.
Loop capacity
A 60-Series head takes one detector address, same as a 40-Series head. A Native loop holds 159 detectors and 159
modules. Wire limits are the same, and a loop full of 60-Series heads is within the loop card rating.
Heads held for NX-200 owners
Norvane will hold a service stock of 40-Series heads for installed NX-200 panels through December 2028. Contact your
distributor with the installed count by model and site.
```

## Norvane\_RN-62\_Firmware\_6.2\_21.0.pdf

[Open the file](inputs/Norvane_RN-62_Firmware_6.2_21.0.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
NORVANE FIRE SYSTEMS
Release Notes RN-62 Rev 1 | November 2025
Norvane Fire Systems technical documentation. For trained personnel.
Page 1
Firmware 6.2 (NX-400, NX-1000) and 21.0 (NX-3000)
This release adds the 60-Series detectors. It is the current release for all three panels. UL and CSFM listings for the
panels are unchanged. There is no release for the NX-200.
What is new
•
Support for PD-60, PD-60T, HD-60 and HD-60H on Native loops.
•
Detector Status screen shows model, sensitivity and drift for 60-Series heads.
•
Corrects a clock error on panels after a daylight saving change (6.0 and 6.1).
•
Corrects slow response on the NX-Net display with more than 400 points in trouble (20.x).
Getting to this release
Panel
Firmware in panel
Path
NX-400, NX-1000
5.0 through 6.1
Load 6.2 directly
NX-400, NX-1000
4.x
Load 5.4, confirm the panel is normal, then load 6.2
NX-3000
20.0 through 20.4
Load 21.0 directly
NX-3000
18.x and 19.x
Load 20.4, confirm the panel is normal, then load 21.0
The 5.4 and 20.4 step converts the program file. Skipping it erases the program.
CPU boards
On the NX-400 and NX-1000, 6.x needs a CPU board of rev C or later. Rev A and B boards stop at 5.4. To go further,
replace the board. Current boards ship with 6.2 loaded, and NX-Load converts a program saved from 5.0 or later. If the
panel is on 4.x, load 5.4 on the old board first and save the program from there. Any NX-3000 CPU can take 21.0.
Networked panels
All nodes on an NX-Net must run matching releases. 6.2 matches 21.0 only. A network with mixed releases drops to
local operation, and nodes stop passing alarms to each other. Load every node on the same visit. If one node cannot
take the release, leave the whole network where it is until that node is fixed.
Loading
1
Use NX-Load version 8 or later. Save the program and print it.
2
Put the monitoring account on test. The panel gives no fire protection while it loads.
3
Connect USB to the CPU board. Load time is about 25 minutes on an NX-400 or NX-1000 and 45 minutes on an
NX-3000, for each step.
4
After restart, check the program checksum against the printout, set the clock, and clear any troubles.
5
Test as required by NFPA 72 for a change to system executive software. When a load takes two steps, test once,
after the second.
After loading
•
40-Series heads keep working as before. No head has to be changed because of the load.
•
Standby and alarm load of the panel itself do not change.
•
Loop mode does not change by itself. A Legacy loop stays Legacy until it is switched in programming.
•
Type codes, labels and control logic carry over.

--- page 2 of 2 ---
NORVANE FIRE SYSTEMS
Release Notes RN-62 Rev 1 | November 2025
Norvane Fire Systems technical documentation. For trained personnel.
Page 2
Known items
Ref
Description
What to do
NX-1187
After a load, the first Detector Status report can show 60-Series
drift as blank.
Wait 24 hours or run the report twice.
NX-1203
The printed program lists HD-60H as HD-60.
Display is correct. Fixed in a later release.
NX-1210
USB connection drops on some laptops when they go to sleep.
Turn sleep off before loading.
```

## RE\_40-series\_heads.eml

[Open the file](inputs/RE_40-series_heads.eml) · email, 2 KB

```
From: William Black <wblack@inlandsignalsupply.com>
To: Judith Morrison <jmorrison@boxspringsusd.org>
Date: Thu, 05 Feb 2026 15:22:08 -0800
Subject: RE: 40-series heads

Judith,

The three Norvane documents are what we talked about: the bulletin, the
60-series install sheet and the 6.2 / 21.0 release notes. They are the
current versions as of this week.

On your questions:

- Duct heads. The PD-60R still has no CSFM number. Norvane is telling us
  third quarter. They will keep shipping PD-40R until it is listed, so the
  April 30 cutoff doesn't apply to that one.

- CPU boards. The rev letter is on the white sticker at the lower left of
  the board. Anything C or later takes 6.2. A and B boards don't have the
  memory and there is no way around it. The current board is rev E and it
  drops into the same cabinet.

- NX-200s. Nothing new is coming for that panel. Norvane is setting aside
  40-series heads for NX-200 owners through December 2028, but they
  allocate by what is actually installed. Send me your installed count by
  model for each NX-200 site by February 27 and I'll get you on the list.
  Include the duct heads.

- NX-Load. Version 8 is the one you need for these loads. Kai and Joe both
  have it on their laptops already, I checked the license list.

William Black
Inland Signal Supply, Riverside
951-555-0138


On Tue, Feb 3, 2026 at 8:05 AM Judith Morrison wrote:
> William, send me whatever Norvane has out on the 60-series. Also need to
> know: is the duct head listed yet, which CPU boards take the new firmware,
> and what happens to the NX-200 sites. Judith
```

## Shop\_Standard\_07\_Rev6.docx

[Open the file](inputs/Shop_Standard_07_Rev6.docx) · Word document, 38 KB

**Box Springs Unified School District**

**Shop Standard 07: Fire alarm device change-outs and panel firmware**

Electronics & Life Safety Shop, Maintenance & Operations. Rev 6, January 8, 2026. Replaces Rev 5. Owner: J. Morrison

**1. What can go on a system**

1.1 A device goes on a district fire alarm system only if it has a current CSFM listing and the panel maker shows it as compatible with that panel at the firmware that is loaded. If the listing is pending, it waits.

1.2 Replacing a head, base, battery or panel board with the maker's listed replacement in the same spot is repair work and stays in this shop. Adding or moving devices, or changing a panel to another model, goes to Cynthia Pruitt in Facilities Planning first for DSA.

1.3 No splicing in adapters and no field modification of bases.

**2. Before you touch anything**

2.1 Check in at the site office. Call the monitoring desk (Joan Fox, ext. 4417) and put the account on test. Give a time you will call back.

2.2 Disable only the points you are working on. Enable them again before you leave the room.

2.3 Panel firmware loads and board swaps are done with no students on site. The panel is down during a load, so one person walks the buildings until it is back in service. Monitoring desk tells the fire department when it goes down and when it is back.

2.4 Save the panel program and print it before any load or program change.

**3. Batteries**

3.1 Recheck the battery any time the standby load goes up. Required Ah = \[(standby A x 24 h) + (alarm A x alarm time)\] x 1.20. Alarm time is 5 minutes, or 15 minutes on voice evac panels.

3.2 The standby and alarm loads on the panel list are whole-panel figures from the last annual, detectors included.

3.3 Stock sizes (12 V pairs): 7, 12, 18, 26, 33, 55 Ah. If the set in the panel is under the required figure, go to the next stock size that covers it, inside the panel's charger range.

**4. Testing (NFPA 72 as adopted by California)**

| **What changed**                                           | **What gets tested**                                                                                                                                                       |
|------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Head swapped, same type                                    | Function test every head swapped, at the head. On smokes, read the sensitivity at the panel and record it.                                                                 |
| Panel program edited (type code, loop mode, labels, logic) | Every point and function the edit touches, plus 10% of the initiating devices it does not touch, up to 50.                                                                 |
| Panel firmware loaded, or CPU board swapped                | 10% of the total points on the panel, rounded up, with at least one on every SLC loop and every NAC. Confirm alarm, supervisory and trouble all reach the monitoring desk. |

**5. Closing out**

5.1 Account off test with the monitoring desk. Panel normal, no disables. Tell the site office.

5.2 Write it up in the site fire alarm log book: date, address, old model, new model, test result, sensitivity, initials.

5.3 Send the change to the shop so the panel list gets updated the same week.

**6. Field sheets**

6.1 One page. It is read on a ladder or in an electrical room, so keep it to what the tech needs to do the job right the first time.

6.2 Use the headings on the last sheet. Number them FS-yy-nn and put the source documents at the bottom.

6.3 Field sheets go in the van binder and stay current until replaced.
