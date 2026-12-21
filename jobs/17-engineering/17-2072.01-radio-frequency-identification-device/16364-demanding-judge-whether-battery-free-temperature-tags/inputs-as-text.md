# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Kelvane\_T3\_datasheet\_rev2.1.pdf

[Open the file](inputs/Kelvane_T3_datasheet_rev2.1.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Kelvane Sensing Ltd   KS-T3-WM rev 2.1
Page 1
T3 Battery-Free Temperature Tag
Datasheet KS-T3-WM, rev 2.1, March 2026. Kelvane Sensing Ltd, Cambridge, UK
The T3 is a passive UHF RFID inlay with an on-chip temperature sensor. It carries a standard EPC identity and
returns a temperature reading to any EPC Gen2 / ISO 18000-63 reader that can issue a Select followed by a
Read. It has no battery and needs no maintenance. The wet white PET version (WM) is intended for reusable
plastic and foam packaging.
1. General
Parameter
Value
Notes
Air interface
EPC Gen2v2 / ISO 18000-63
Frequency
860 to 930 MHz
one inlay for all regions
EPC memory
128 bit
factory programmed, rewritable
TID
96 bit, unique serial
User memory
128 bit
64 bit used for calibration words
Temperature conversion
performed on interrogation
result in RESERVED bank, word 0xE
Conversion time
3 ms continuous carrier after Select
then one Read per tag
Dimensions
94 x 24 x 0.4 mm
dipole, long axis 94 mm
Operating temperature
-40 to +85 °C
Wash
to 75 °C, pH 4 to 10
200 cycles
Mounting surface
plastics, foam, corrugate
adhesive 3 N/cm min
Service life
10 years / 100,000 writes
2. RF performance
Mode
Chip + antenna sensitivity, typ
Free-space range, typ (1)
Identity (EPC) read
-17.0 dBm
11 m
Temperature read
-12.0 dBm
6 m
(1) 2 W ERP, tag facing a linear antenna and co-polarised, on 30 mm EPP foam, 866 MHz.
3. Temperature measurement
Each temperature result is returned with an on-chip RSSI code (0 to 31) showing how much power the chip
had during the conversion. Use the code to accept or reject the reading.
On-chip RSSI code
Use of result
0 to 9
Underpowered. A value may still be returned. Discard.
10 to 20
Valid. Accuracy in table 4 applies.
21 to 31
Overpowered, chip self-heating. Discard.
4. Accuracy and ordering
Order code
Calibration
Accuracy, 0 to 50 °C
Accuracy, -25 to 0 °C
T3-WM-1P
single point, 25 °C, by wafer
±1.5 °C
±2.5 °C
T3-WM-2P
two point, 5 and 45 °C, per tag
±0.5 °C
±1.0 °C
Accuracy is for the chip die temperature with a valid on-chip RSSI code, against a reference in contact with the tag. Supplied on rolls of
500 (1P) or 250 (2P). A calibration data file is supplied with 2P rolls.
5. Reading the sensor
Send Select with the sensor mask, hold carrier for 3 ms, inventory, then Read two words. The second word is
the on-chip RSSI code and the first is the raw temperature code. Kelvane reader software converts the raw

--- page 2 of 2 ---
Kelvane Sensing Ltd   KS-T3-WM rev 2.1
Page 2
code to °C with the calibration words in user memory. Where dwell allows, average at least three valid results.
6. Storage and handling
Store rolls at 15 to 25 °C and 40 to 60 % RH. Apply at 10 °C or above to a clean, dry surface and allow 24
hours before wash. Do not fold across the chip. Minimum bend diameter is 50 mm.
Revision history: 1.0 Oct 2025 first issue. 2.0 Jan 2026 WM version added. 2.1 Mar 2026 table 4 low range added.
```

## Kelvane\_proposal\_KQ-2231.pdf

[Open the file](inputs/Kelvane_proposal_KQ-2231.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Kelvane Sensing Ltd   KQ-2231   Commercial in confidence
Page 1
Temperature on every tote
Proposal KQ-2231 for Ash Creek Thermal Returnables LLC, Bridgeport, CT
Kelvane Sensing Ltd, Applications Engineering. July 10, 2026. Prices in US dollars, valid to July 31, 2026.
1. What we propose
Ash Creek sends a battery temperature logger out with each reusable tote and downloads it when the tote comes
home. We propose to fit a Kelvane T3 battery-free temperature tag to all totes in the fleet, E series and V series,
and to retire the loggers. The T3 reads out temperature each time it passes a reader, so each dock event becomes
a temperature event. Records go straight to the Kelvane Cloud and there is nothing to charge, calibrate, retrieve or
download.
The T3 also carries a full EPC identity. It takes over from your present ID label, so you have one tag per tote,
mounted inside and protected from handling and wash.
2. What the trial showed
We trialed 36 tags together at your Door 2 on June 9 and 10.
Result
Figure
Tote reads through Door 2, walking pace, lids on
237 of 240 (98.8 %)
Mean absolute difference, tag against reference probe
0.2 °C
Tags lost or lifted in wash
0 of 36
We also replayed your second quarter. You issued 43 temperature credits. On all 43 of those trips your own logger
files show the tote outside 2 to 8 °C at a Door 2 read. With T3 tags fitted, every one would have raised an alert.
3. Scope and price
Item
Qty
Unit
Total
T3-WM-1P tags, applied inside tote (640 fleet + spares)
660
$3.40
$2,244
Portal kit for Door 2, as trialed: KR-4 reader, 2 x KV-A9L antenna,
cables, bracket. Set up to the June 9 trial settings
1
$4,850
$4,850
Kelvane Cloud, 12 months
12
$390
$4,680
Installation, tag fitting support and training, 2 days on site
1
$2,900
$2,900
Year one
$14,674
Options, not in the total: T3 driver sled (phone-mounted UHF reader for reading at delivery), $2,350 each, four
vans. KV-D6 desktop antenna and KR-1 single-port reader for bench use, $1,180. T3-WM-2P tags in place of 1P,
$6.10 each. Cloud renews yearly at the same rate.
4. What it saves
Saving, per year
Basis
Amount
Logger replacement
87 loggers a year at $58
$5,046
Logger calibration
260 at $14
$3,640
Logger download labor
4,208 trips, 3 min, $27/h
$5,681
Temperature credits avoided
Q2 credits of $24,255 x 4
$97,020
Total
$111,387
On these figures the system pays for itself in 1.6 months.

--- page 2 of 2 ---
Kelvane Sensing Ltd   KQ-2231   Commercial in confidence
Page 2
5. Next steps
On receipt of your order we ship tags in two weeks and install in the week of August 17. Payment is 50 % with
order and 50 % on installation. The loan reader used in June can stay with you until then.
Kelvane Sensing supplies T3 tags to pharmaceutical, food and blood-service users in the UK and the EU. This is
our first Connecticut installation and we would be glad to have you as a reference site.
```

## RE\_Kelvane\_tags.eml

[Open the file](inputs/RE_Kelvane_tags.eml) · email, 2 KB

```
From: Carmen Porter <carmen@ashcreekthermal.com>
To: Bernice Chavez <bernice@ashcreekthermal.com>
Cc: Emeka Schultz <emeka@ashcreekthermal.com>, Pedro Wang <pedro@ashcreekthermal.com>, Jacqueline Nguyen <jacqueline@ashcreekthermal.com>, Tunde Jenkins <tunde@ashcreekthermal.com>
Date: Mon, 13 Jul 2026 16:41:07 -0400
Subject: RE: RE: RE: Kelvane tags

OK I'm going to put a ticket in so somebody actually works this through
instead of us emailing about it all week. Everything's in the folder.

Carmen

-----Original Message-----
From: Jacqueline Nguyen
Sent: Monday, July 13, 2026 3:22 PM
Subject: RE: RE: Kelvane tags

Numbers sheet is updated. For what it's worth the loggers are the line on
the P&L I get asked about most, and the TEMP credits are the one I like
least. A TEMP credit is whatever we and the account settle on, so they
jump around. I've put Q2 against the trips in Carmen's register. There
were three trips Carmen's team flagged where the account let it go and
we credited nothing.

J.

-----Original Message-----
From: Emeka Schultz
Sent: Monday, July 13, 2026 1:15 PM
Subject: RE: Kelvane tags

I like them. Guys in the vans aren't going to miss handling loggers.
Reminder though, there's no reader in any of the four vans. At the door
the driver scans the QR on the lid with his phone, customer opens the
tote and takes the product out, tote comes back empty whenever we're next
by there. If we want the tags read at the drop, that's the sleds in the
options part of their quote.

-----Original Message-----
From: Pedro Wang
Sent: Monday, July 13, 2026 11:48 AM
Subject: RE: Kelvane tags

Housatonic Pediatrics and Golden Hill have both asked me this year if we
can do something "more live" on temperature. Being able to say every tote
has a temperature chip in it would go over well. Kelvane said on the call
they have a vaccine distributor in the UK using them. I'd be for it.

-----Original Message-----
From: Bernice Chavez
Sent: Monday, July 13, 2026 9:06 AM
Subject: Kelvane tags

Kelvane's quote came Friday and the price is good to the 31st. Carmen sent
them our Q2 register and the logger files last week like they asked, and
they've worked it into the numbers. Tunde says the trial went well. I
would love to never buy another logger. Is there a reason we're not
doing this?

B.
```

## Service\_Agreement\_Schedule\_C.pdf

[Open the file](inputs/Service_Agreement_Schedule_C.pdf) · PDF, 3 KB

```
ACT Service Agreement, Schedule C, issue 4
Page 1
Thermal Packaging Service Agreement
Schedule C: Temperature. Ash Creek Thermal Returnables LLC ("ACT") standard form, issue 4, January 2025.
The same Schedule is attached to all seven current accounts.
C.1 Product range
ACT packs each Shipment to hold Product between 2.0 °C and 8.0 °C.
C.2 Product window
The Product window runs from pack close, when the tote is strapped shut at ACT with Product inside, to proof of
delivery. ACT is not responsible for Product temperature before or after the Product window.
C.3 Excursion
An excursion is any period of more than 30 consecutive minutes within the Product window in which Product
temperature is below 2.0 °C or above 8.0 °C.
C.4 Temperature record
ACT keeps a temperature record for each Shipment for three years and supplies it within one business day of a
request. The device used is calibrated and has a current certificate.
C.5 Notice and release
ACT tells Customer about an excursion as soon as it is known to ACT. Customer decides on the use, quarantine
or disposal of the Product.
C.6 Credits
Where an excursion is shown, the parties agree a credit in good faith having regard to the Product affected. A
credit is the sole remedy under this Schedule, except for gross negligence.
C.7 Changes
ACT gives Customer 60 days' written notice of a change to packaging, conditioning or temperature monitoring.
Customer may object within that time.
C.8 Totes
Totes and gel packs stay the property of ACT. Customer makes empty totes available for collection on the next
scheduled call. Lost totes are charged at replacement cost.
Account
Agreement no.
Signed
Housatonic Pediatrics Group
ACT-A-011
Feb 2025
Naugatuck Valley Health District
ACT-A-012
Mar 2025
Park Avenue Specialty Pharmacy
ACT-A-006
Jan 2025
Golden Hill Infusion
ACT-A-009
Jan 2025
Seaside Veterinary Supply
ACT-A-014
Jun 2025
Elm City Reagents
ACT-A-016
Sep 2025
Stratford LTC Rx
ACT-A-013
Apr 2025
```

## T3\_trial\_notes\_June2026.docx

[Open the file](inputs/T3_trial_notes_June2026.docx) · Word document, 37 KB

#### Kelvane T3 trial, Door 2 and pack bench

Tunde Jenkins. June 9 to 23, 2026. Typed up June 24.

##### Setup at Door 2

| **Reader**                            | Kelvane loan unit, LOAN-01. Our own Door 2 reader was unplugged while theirs was on.                                                                              |
|---------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Antennas**                          | Two KV-A9L panels, one each side of the door, 9 dBi linear, set vertical                                                                                          |
| **Cable**                             | 10 ft LMR-240 each side. Kelvane's engineer put a meter on it, 0.8 dB                                                                                             |
| **Power**                             | Set in the reader menu, per port. See the manifest for what each pass ran at                                                                                      |
| **Our normal setup (for comparison)** | Own reader at 30.0 dBm, two 6 dBi panels, same cable run                                                                                                          |
| **Tags**                              | 36 T3 tags on 36 totes, stuck inside on the short wall just above the gel pack pocket, long side of the tag up and down. The normal ID tags stayed on the outside |

##### What we ran

I pulled 36 totes off the clean rack and made up six carts, six totes to a cart, two high. Same carts all the way through. Lids on and strapped for every pass. Walked through the door at normal pace, one cart per pass.

- "Dry" means the tote was empty apart from a foam block with the reference probe in it.

- "Packed" means gel packs in, conditioned the way the bench does it, plus a box of water-filled vials to stand in for product. Reference probe in the middle of the box.

- June 9 and the morning of June 10: 40 dry passes with Kelvane's engineer here. He set the power.

- June 10 after lunch: 10 packed passes, same setting. He had left for his train by then.

- June 16 and 17: just me. Stepped the power down twice to see how much room we had. I ran extra packed passes at the last setting because the carts were already made up.

P001 to P100 are in the manifest with start and end times. The reader export is everything the loan reader heard in those windows and a bit either side, including other totes standing near the door. I didn't filter it. "oc_rssi_code" is the number the T3 chip sends back with a reading. Our normal ID tags don't send one.

##### Pack bench, June 23

Carmen wanted to know if you could put a T3 on a gel pack, so I stuck 24 of them on 24 packs straight out of the freezer, left the packs on the bench and read them every 15 minutes. Kelvane desktop antenna (6 dBi) about 2 ft above the bench, reader at 24.0 dBm, 5 seconds a go, no lid or tote in the way. Thermocouple taped to each pack next to the tag. Room was 70 F.

Came up nearly every time. Where it says 0 reads, I didn't try again.

##### Other bits

- Adhesive held. Two wash cycles at 160 F, no lifting on any of the 36.

- The sleds were not here, so nothing was tried with a van or at a customer.

- Nothing went to a customer with a T3 as the only temperature record. All the Q2 trips had loggers as usual.

- Kelvane's engineer took home a copy of the reads from June 9 and the morning of the 10th.

## bench\_panel\_readings.csv

[Open the file](inputs/bench_panel_readings.csv) · CSV table, 12 KB

| panel | t3\_epc | time | min\_out\_of\_freezer | thermocouple\_c | oc\_rssi\_code | t3\_temp\_c | reads\_in\_5s |
|---|---|---|---|---|---|---|---|
| GP-B01 | E280F3022000000005C1B000 | 2026-06-23 09:00:12 | 0 | -20.3 | 15 | -20.61 | 15 |
| GP-B02 | E280F3022000000005C1B005 | 2026-06-23 09:02:21 | 0 | -21.2 | 18 | -21.34 | 16 |
| GP-B03 | E280F3022000000005C1B00A | 2026-06-23 09:04:29 | 0 | -20.8 | 13 | -20.42 | 22 |
| GP-B04 | E280F3022000000005C1B00F | 2026-06-23 09:06:18 | 0 | -20.3 | 14 | -20.55 | 10 |
| GP-B05 | E280F3022000000005C1B014 | 2026-06-23 09:08:46 | 0 | -20.6 | 15 | -20.38 | 10 |
| GP-B06 | E280F3022000000005C1B019 | 2026-06-23 09:10:33 | 0 | -20.4 | 12 | -20.57 | 18 |
| GP-B07 | E280F3022000000005C1B01E | 2026-06-23 09:12:29 | 0 | -20.6 | 19 | -20.81 | 15 |
| GP-B08 | E280F3022000000005C1B023 | 2026-06-23 09:14:16 | 0 | -20.0 | 19 | -19.5 | 15 |
| GP-B01 | E280F3022000000005C1B000 | 2026-06-23 09:15:40 | 15 | -9.3 | 14 | -7.95 | 24 |
| GP-B09 | E280F3022000000005C1B028 | 2026-06-23 09:16:24 | 0 | -20.7 | 12 | -21.06 | 11 |
| GP-B02 | E280F3022000000005C1B005 | 2026-06-23 09:17:26 | 15 | -10.1 | 15 | -9.89 | 25 |
| GP-B10 | E280F3022000000005C1B02D | 2026-06-23 09:18:32 | 0 | -20.7 | 12 | -20.64 | 10 |
| GP-B03 | E280F3022000000005C1B00A | 2026-06-23 09:19:00 | 15 | -8.6 |   |   | 0 |
| GP-B11 | E280F3022000000005C1B032 | 2026-06-23 09:20:00 | 0 | -20.6 | 17 | -19.37 | 13 |
| GP-B04 | E280F3022000000005C1B00F | 2026-06-23 09:21:08 | 15 | -8.6 | 18 | -7.97 | 26 |
| GP-B12 | E280F3022000000005C1B037 | 2026-06-23 09:22:33 | 0 | -21.1 | 15 | -21.3 | 11 |
| GP-B05 | E280F3022000000005C1B014 | 2026-06-23 09:23:01 | 15 | -8.3 | 19 | -8.32 | 20 |
| GP-B13 | E280F3022000000005C1B03C | 2026-06-23 09:24:03 | 0 | -20.8 | 13 | -20.35 | 20 |
| GP-B06 | E280F3022000000005C1B019 | 2026-06-23 09:25:30 | 15 | -7.5 | 15 | -7.67 | 15 |
| GP-B14 | E280F3022000000005C1B041 | 2026-06-23 09:26:12 | 0 | -20.7 | 15 | -20.09 | 17 |
| GP-B07 | E280F3022000000005C1B01E | 2026-06-23 09:27:06 | 15 | -9.8 | 12 | -9.83 | 23 |
| GP-B15 | E280F3022000000005C1B046 | 2026-06-23 09:28:07 | 0 | -20.6 | 12 | -20.16 | 13 |
| GP-B08 | E280F3022000000005C1B023 | 2026-06-23 09:29:17 | 15 | -9.3 | 14 | -9.4 | 17 |
| GP-B01 | E280F3022000000005C1B000 | 2026-06-23 09:30:12 | 30 | -4.6 | 18 | -3.92 | 29 |
| GP-B16 | E280F3022000000005C1B04B | 2026-06-23 09:30:45 | 0 | -20.8 | 16 | -20.3 | 26 |
| GP-B09 | E280F3022000000005C1B028 | 2026-06-23 09:31:43 | 15 | -7.8 | 17 | -7.46 | 13 |
| GP-B17 | E280F3022000000005C1B050 | 2026-06-23 09:32:17 | 0 | -20.4 | 17 | -20.24 | 30 |
| GP-B02 | E280F3022000000005C1B005 | 2026-06-23 09:32:22 | 30 | -5.3 | 19 | -5.76 | 22 |
| GP-B10 | E280F3022000000005C1B02D | 2026-06-23 09:33:07 | 15 | -9.7 | 13 | -9.97 | 12 |
| GP-B03 | E280F3022000000005C1B00A | 2026-06-23 09:34:05 | 30 | -3.3 | 16 | -3.12 | 25 |
| GP-B18 | E280F3022000000005C1B055 | 2026-06-23 09:34:30 | 0 | -20.5 | 17 | -20.41 | 15 |
| GP-B11 | E280F3022000000005C1B032 | 2026-06-23 09:35:05 | 15 | -9.9 | 15 | -9.31 | 13 |
| GP-B19 | E280F3022000000005C1B05A | 2026-06-23 09:36:12 | 0 | -20.6 | 19 | -21.03 | 13 |
| GP-B04 | E280F3022000000005C1B00F | 2026-06-23 09:36:49 | 30 | -4.1 | 16 | -3.65 | 12 |
| GP-B12 | E280F3022000000005C1B037 | 2026-06-23 09:37:42 | 15 | -10.4 | 17 | -9.97 | 21 |
| GP-B05 | E280F3022000000005C1B014 | 2026-06-23 09:38:30 | 30 | -3.9 | 19 | -3.58 | 16 |
| GP-B20 | E280F3022000000005C1B05F | 2026-06-23 09:38:45 | 0 | -20.7 | 13 | -21.24 | 25 |
| GP-B13 | E280F3022000000005C1B03C | 2026-06-23 09:39:04 | 15 | -8.2 | 17 | -7.95 | 11 |
| GP-B21 | E280F3022000000005C1B064 | 2026-06-23 09:40:02 | 0 | -20.7 | 15 | -20.88 | 17 |
| GP-B06 | E280F3022000000005C1B019 | 2026-06-23 09:40:10 | 30 | -3.0 | 17 | -3.29 | 23 |
| GP-B14 | E280F3022000000005C1B041 | 2026-06-23 09:41:34 | 15 | -8.2 | 16 | -8.31 | 18 |
| GP-B07 | E280F3022000000005C1B01E | 2026-06-23 09:42:21 | 30 | -4.2 | 19 | -4.85 | 18 |
| GP-B22 | E280F3022000000005C1B069 | 2026-06-23 09:42:38 | 0 | -20.0 | 16 | -19.56 | 10 |
| GP-B15 | E280F3022000000005C1B046 | 2026-06-23 09:43:33 | 15 | -10.1 | 15 | -10.79 | 16 |
| GP-B08 | E280F3022000000005C1B023 | 2026-06-23 09:44:21 | 30 | -3.9 | 15 | -4.02 | 24 |
| GP-B23 | E280F3022000000005C1B06E | 2026-06-23 09:44:45 | 0 | -20.6 | 14 | -19.63 | 20 |
| GP-B01 | E280F3022000000005C1B000 | 2026-06-23 09:45:15 | 45 | -1.7 | 12 | -2.3 | 9 |
| GP-B16 | E280F3022000000005C1B04B | 2026-06-23 09:45:22 | 15 | -10.1 | 19 | -10.67 | 21 |
| GP-B24 | E280F3022000000005C1B073 | 2026-06-23 09:46:28 | 0 | -20.5 | 17 | -20.79 | 18 |
| GP-B09 | E280F3022000000005C1B028 | 2026-06-23 09:46:31 | 30 | -2.8 | 14 | -1.88 | 25 |
| GP-B02 | E280F3022000000005C1B005 | 2026-06-23 09:47:28 | 45 | -2.5 | 13 | -1.84 | 18 |
| GP-B17 | E280F3022000000005C1B050 | 2026-06-23 09:47:32 | 15 | -10.8 | 17 | -10.92 | 27 |
| GP-B10 | E280F3022000000005C1B02D | 2026-06-23 09:48:38 | 30 | -4.3 | 18 | -4.24 | 22 |
| GP-B18 | E280F3022000000005C1B055 | 2026-06-23 09:49:03 | 15 | -8.9 | 13 | -9.27 | 9 |
| GP-B03 | E280F3022000000005C1B00A | 2026-06-23 09:49:41 | 45 | -1.7 | 14 | -1.79 | 28 |
| GP-B11 | E280F3022000000005C1B032 | 2026-06-23 09:50:32 | 30 | -4.9 | 14 | -4.64 | 25 |
| GP-B04 | E280F3022000000005C1B00F | 2026-06-23 09:51:41 | 45 | -1.7 | 15 | -1.93 | 24 |
| GP-B19 | E280F3022000000005C1B05A | 2026-06-23 09:51:43 | 15 | -10.1 | 13 | -9.9 | 16 |
| GP-B12 | E280F3022000000005C1B037 | 2026-06-23 09:52:10 | 30 | -5.2 | 12 | -5.24 | 13 |

… (109 more rows in the original file)

## door2\_reader\_export.csv

[Open the file](inputs/door2_reader_export.csv) · CSV table, 605 KB

| timestamp | reader | antenna | epc | peak\_rssi\_dbm | oc\_rssi\_code | temp\_c |
|---|---|---|---|---|---|---|
| 2026-06-09T10:12:12.209-04:00 | LOAN-01 | 2 | E280F3022000000005C1A40A | -47.0 | 7 |   |
| 2026-06-09T10:12:12.254-04:00 | LOAN-01 | 2 | 3314F4C2A1100000402779DC | -33.9 |   |   |
| 2026-06-09T10:12:12.275-04:00 | LOAN-01 | 1 | 3314F4C2A1000000401FA7E8 | -35.3 |   |   |
| 2026-06-09T10:12:12.284-04:00 | LOAN-01 | 1 | 3314F4C2A1100000402779DC | -37.9 |   |   |
| 2026-06-09T10:12:12.303-04:00 | LOAN-01 | 1 | 3314F4C2A11000004020E838 | -39.7 |   |   |
| 2026-06-09T10:12:12.340-04:00 | LOAN-01 | 1 | E280F3022000000005C1A41D | -40.9 | 13 | 22.59 |
| 2026-06-09T10:12:12.345-04:00 | LOAN-01 | 1 | E280F3022000000005C1A40A | -48.3 | 7 | 20.85 |
| 2026-06-09T10:12:12.352-04:00 | LOAN-01 | 1 | E280F3022000000005C1A412 | -42.6 | 12 | 24.21 |
| 2026-06-09T10:12:12.361-04:00 | LOAN-01 | 2 | 3314F4C2A10000004013D4F4 | -41.3 |   |   |
| 2026-06-09T10:12:12.375-04:00 | LOAN-01 | 1 | 3314F4C2A11000004020E838 | -45.9 |   |   |
| 2026-06-09T10:12:12.402-04:00 | LOAN-01 | 2 | 3314F4C2A1100000402779DC | -36.7 |   |   |
| 2026-06-09T10:12:12.415-04:00 | LOAN-01 | 2 | 3314F4C2A10000004013D4F4 | -42.9 |   |   |
| 2026-06-09T10:12:12.563-04:00 | LOAN-01 | 1 | 3314F4C2A1000000401FA7E8 | -35.9 |   |   |
| 2026-06-09T10:12:12.666-04:00 | LOAN-01 | 1 | 3314F4C2A1000000401FA7E8 | -33.5 |   |   |
| 2026-06-09T10:12:12.735-04:00 | LOAN-01 | 2 | E280F3022000000005C1A424 | -45.9 | 8 |   |
| 2026-06-09T10:12:12.738-04:00 | LOAN-01 | 2 | 3314F4C2A1000000401FA7E8 | -33.5 |   |   |
| 2026-06-09T10:12:12.743-04:00 | LOAN-01 | 1 | E280F3022000000005C1A419 | -47.4 | 7 |   |
| 2026-06-09T10:12:12.796-04:00 | LOAN-01 | 1 | 3314F4C2A1000000401FA7E8 | -33.7 |   |   |
| 2026-06-09T10:12:12.816-04:00 | LOAN-01 | 2 | 3314F4C2A1000000400751D4 | -40.0 |   |   |
| 2026-06-09T10:12:12.876-04:00 | LOAN-01 | 2 | E280F3022000000005C1A419 | -45.4 | 9 | 11.49 |
| 2026-06-09T10:12:12.880-04:00 | LOAN-01 | 1 | 3314F4C2A11000004015E578 | -41.6 |   |   |
| 2026-06-09T10:12:13.003-04:00 | LOAN-01 | 1 | E280F3022000000005C1A41D | -38.9 | 13 | 22.51 |
| 2026-06-09T10:12:13.043-04:00 | LOAN-01 | 2 | E280F3022000000005C1A403 | -42.2 | 12 |   |
| 2026-06-09T10:12:13.053-04:00 | LOAN-01 | 2 | 3314F4C2A1000000401FA7E8 | -37.0 |   |   |
| 2026-06-09T10:12:13.076-04:00 | LOAN-01 | 1 | 3314F4C2A1000000400751D4 | -38.8 |   |   |
| 2026-06-09T10:12:13.138-04:00 | LOAN-01 | 1 | 3314F4C2A1000000400751D4 | -33.3 |   |   |
| 2026-06-09T10:12:13.156-04:00 | LOAN-01 | 2 | 3314F4C2A11000004020E838 | -38.2 |   |   |
| 2026-06-09T10:12:13.190-04:00 | LOAN-01 | 1 | 3314F4C2A1000000400751D4 | -36.6 |   |   |
| 2026-06-09T10:12:13.253-04:00 | LOAN-01 | 2 | E280F3022000000005C1A424 | -47.4 | 5 |   |
| 2026-06-09T10:12:13.292-04:00 | LOAN-01 | 1 | 3314F4C2A1100000402779DC | -35.6 |   |   |
| 2026-06-09T10:12:13.382-04:00 | LOAN-01 | 1 | E280F3022000000005C1A403 | -47.4 | 8 |   |
| 2026-06-09T10:12:13.388-04:00 | LOAN-01 | 2 | 3314F4C2A1100000402779DC | -38.2 |   |   |
| 2026-06-09T10:12:13.394-04:00 | LOAN-01 | 2 | 3314F4C2A1000000400751D4 | -34.6 |   |   |
| 2026-06-09T10:12:13.415-04:00 | LOAN-01 | 1 | E280F3022000000005C1A412 | -42.7 | 11 | 23.87 |
| 2026-06-09T10:12:13.451-04:00 | LOAN-01 | 1 | E280F3022000000005C1A412 | -43.4 | 10 | 23.73 |
| 2026-06-09T10:12:13.469-04:00 | LOAN-01 | 1 | 3314F4C2A11000004015E578 | -43.2 |   |   |
| 2026-06-09T10:12:13.522-04:00 | LOAN-01 | 2 | 3314F4C2A1000000400751D4 | -37.3 |   |   |
| 2026-06-09T10:12:13.543-04:00 | LOAN-01 | 2 | E280F3022000000005C1A419 | -43.0 | 9 |   |
| 2026-06-09T10:12:13.556-04:00 | LOAN-01 | 1 | 3314F4C2A1000000400751D4 | -38.2 |   |   |
| 2026-06-09T10:12:13.565-04:00 | LOAN-01 | 2 | 3314F4C2A1000000400751D4 | -34.5 |   |   |
| 2026-06-09T10:12:13.611-04:00 | LOAN-01 | 2 | 3314F4C2A11000004015E578 | -38.8 |   |   |
| 2026-06-09T10:12:13.677-04:00 | LOAN-01 | 2 | E280F3022000000005C1A403 | -39.4 | 14 | 23.15 |
| 2026-06-09T10:12:13.685-04:00 | LOAN-01 | 2 | E280F3022000000005C1A424 | -44.2 | 8 | 23.15 |
| 2026-06-09T10:12:13.840-04:00 | LOAN-01 | 1 | E280F3022000000005C1A424 | -48.6 | 7 |   |
| 2026-06-09T10:12:13.958-04:00 | LOAN-01 | 2 | 3314F4C2A1100000402779DC | -33.1 |   |   |
| 2026-06-09T10:12:13.999-04:00 | LOAN-01 | 1 | 3314F4C2A1000000400751D4 | -40.1 |   |   |
| 2026-06-09T10:12:14.015-04:00 | LOAN-01 | 2 | E280F3022000000005C1A424 | -47.4 | 6 | 28.2 |
| 2026-06-09T10:12:14.035-04:00 | LOAN-01 | 2 | 3314F4C2A1100000402779DC | -39.1 |   |   |
| 2026-06-09T10:12:14.207-04:00 | LOAN-01 | 2 | 3314F4C2A11000004015E578 | -42.8 |   |   |
| 2026-06-09T10:12:14.241-04:00 | LOAN-01 | 1 | E280F3022000000005C1A41D | -44.5 | 9 | 21.33 |
| 2026-06-09T10:12:14.275-04:00 | LOAN-01 | 1 | 3314F4C2A10000004013D4F4 | -39.5 |   |   |
| 2026-06-09T10:12:14.461-04:00 | LOAN-01 | 2 | 3314F4C2A11000004020E838 | -42.3 |   |   |
| 2026-06-09T10:12:14.502-04:00 | LOAN-01 | 2 | 3314F4C2A1100000402779DC | -36.5 |   |   |
| 2026-06-09T10:12:14.518-04:00 | LOAN-01 | 2 | 3314F4C2A11000004015E578 | -38.4 |   |   |
| 2026-06-09T10:12:14.529-04:00 | LOAN-01 | 1 | E280F3022000000005C1A40A | -48.8 | 6 |   |
| 2026-06-09T10:12:14.563-04:00 | LOAN-01 | 1 | 3314F4C2A1000000401FA7E8 | -34.7 |   |   |
| 2026-06-09T10:12:14.574-04:00 | LOAN-01 | 2 | 3314F4C2A11000004015E578 | -42.0 |   |   |
| 2026-06-09T10:12:14.600-04:00 | LOAN-01 | 1 | E280F3022000000005C1A403 | -40.0 | 14 |   |
| 2026-06-09T10:12:14.618-04:00 | LOAN-01 | 2 | E280F3022000000005C1A419 | -42.5 | 10 | 22.47 |

… (8,243 more rows in the original file)

## fleet\_register.xlsx

[Open the file](inputs/fleet_register.xlsx) · Excel workbook, 29 KB

**Sheet: Totes**

| tote\_id | model | in\_service | id\_tag\_epc | status | last\_wash | note |
|---|---|---|---|---|---|---|
| AC-0001 | V-48 | 2024-06-26 | 3314F4C2A210000040001004 | ACTIVE | 2026-07-08 |   |
| AC-0002 | V-48 | 2023-03-07 | 3314F4C2A210000040002008 | ACTIVE | 2026-07-04 |   |
| AC-0003 | V-48 | 2025-04-16 | 3314F4C2A21000004000300C | ACTIVE | 2026-07-05 |   |
| AC-0004 | E-48 | 2022-04-11 | 3314F4C2A110000040004010 | ACTIVE | 2026-07-04 |   |
| AC-0005 | V-24 | 2023-09-07 | 3314F4C2A200000040005014 | ACTIVE | 2026-07-04 |   |
| AC-0006 | E-48 | 2023-11-16 | 3314F4C2A110000040006018 | ACTIVE | 2026-07-02 |   |
| AC-0007 | V-24 | 2025-04-24 | 3314F4C2A20000004000701C | ACTIVE | 2026-07-09 |   |
| AC-0008 | E-24 | 2022-06-13 | 3314F4C2A100000040008020 | ACTIVE | 2026-07-06 |   |
| AC-0009 | E-24 | 2025-07-13 | 3314F4C2A100000040009024 | ACTIVE | 2026-07-09 |   |
| AC-0010 | E-24 | 2023-10-06 | 3314F4C2A10000004000A028 | ACTIVE | 2026-07-06 |   |
| AC-0011 | V-48 | 2023-12-07 | 3314F4C2A21000004000B02C | ACTIVE | 2026-07-06 |   |
| AC-0012 | V-24 | 2023-06-06 | 3314F4C2A20000004000C030 | ACTIVE | 2026-07-05 |   |
| AC-0013 | V-24 | 2021-12-04 | 3314F4C2A20000004000D034 | ACTIVE | 2026-07-02 |   |
| AC-0014 | E-24 | 2024-11-15 | 3314F4C2A10000004000E038 | ACTIVE | 2026-07-01 |   |
| AC-0015 | V-48 | 2023-12-18 | 3314F4C2A21000004000F03C | ACTIVE | 2026-07-05 |   |
| AC-0016 | V-48 | 2021-01-19 | 3314F4C2A210000040010040 | ACTIVE | 2026-07-04 |   |
| AC-0017 | E-24 | 2024-01-14 | 3314F4C2A100000040011044 | ACTIVE | 2026-07-07 |   |
| AC-0018 | V-24 | 2025-05-22 | 3314F4C2A200000040012048 | ACTIVE | 2026-07-04 |   |
| AC-0019 | V-24 | 2024-03-20 | 3314F4C2A20000004001304C | ACTIVE | 2026-07-01 |   |
| AC-0020 | V-24 | 2021-10-10 | 3314F4C2A200000040014050 | ACTIVE | 2026-07-07 |   |
| AC-0021 | E-24 | 2025-01-25 | 3314F4C2A100000040015054 | ACTIVE | 2026-07-04 |   |
| AC-0022 | V-24 | 2024-03-15 | 3314F4C2A200000040016058 | ACTIVE | 2026-07-10 |   |
| AC-0023 | E-24 | 2025-10-02 | 3314F4C2A10000004001705C | ACTIVE | 2026-07-05 |   |
| AC-0024 | E-24 | 2021-06-18 | 3314F4C2A100000040018060 | ACTIVE | 2026-07-06 |   |
| AC-0025 | E-24 | 2023-06-24 | 3314F4C2A100000040019064 | ACTIVE | 2026-07-10 |   |
| AC-0026 | E-24 | 2025-04-17 | 3314F4C2A10000004001A068 | ACTIVE | 2026-07-06 |   |
| AC-0027 | E-24 | 2025-07-22 | 3314F4C2A10000004001B06C | ACTIVE | 2026-07-10 |   |
| AC-0028 | V-24 | 2025-02-25 | 3314F4C2A20000004001C070 | ACTIVE | 2026-07-02 |   |
| AC-0029 | E-24 | 2025-08-01 | 3314F4C2A10000004001D074 | ACTIVE | 2026-07-03 |   |
| AC-0030 | E-24 | 2021-10-25 | 3314F4C2A10000004001E078 | ACTIVE | 2026-07-09 |   |
| AC-0031 | V-24 | 2022-09-07 | 3314F4C2A20000004001F07C | ACTIVE | 2026-07-06 |   |
| AC-0032 | E-24 | 2022-03-13 | 3314F4C2A100000040020080 | ACTIVE | 2026-07-08 |   |
| AC-0033 | V-24 | 2024-11-04 | 3314F4C2A200000040021084 | ACTIVE | 2026-07-05 |   |
| AC-0034 | E-24 | 2024-12-17 | 3314F4C2A100000040022088 | ACTIVE | 2026-07-01 |   |
| AC-0035 | E-24 | 2022-07-12 | 3314F4C2A10000004002308C | ACTIVE | 2026-07-10 |   |
| AC-0036 | V-24 | 2023-05-21 | 3314F4C2A200000040024090 | ACTIVE | 2026-07-01 |   |
| AC-0037 | V-48 | 2025-09-02 | 3314F4C2A210000040025094 | ACTIVE | 2026-07-08 |   |
| AC-0038 | E-24 | 2025-11-22 | 3314F4C2A100000040026098 | ACTIVE | 2026-07-08 |   |
| AC-0039 | E-24 | 2024-08-09 | 3314F4C2A10000004002709C | ACTIVE | 2026-07-09 |   |
| AC-0040 | V-48 | 2024-02-08 | 3314F4C2A2100000400280A0 | ACTIVE | 2026-07-05 |   |
| AC-0041 | V-24 | 2024-07-15 | 3314F4C2A2000000400290A4 | ACTIVE | 2026-07-05 |   |
| AC-0042 | E-48 | 2022-12-12 | 3314F4C2A11000004002A0A8 | ACTIVE | 2026-07-01 |   |
| AC-0043 | E-24 | 2024-05-23 | 3314F4C2A10000004002B0AC | ACTIVE | 2026-07-01 |   |
| AC-0044 | V-48 | 2023-11-06 | 3314F4C2A21000004002C0B0 | SCRAP |   |   |
| AC-0045 | E-24 | 2021-02-23 | 3314F4C2A10000004002D0B4 | ACTIVE | 2026-07-03 |   |
| AC-0046 | E-24 | 2024-01-16 | 3314F4C2A10000004002E0B8 | ACTIVE | 2026-07-01 |   |
| AC-0047 | V-48 | 2025-09-03 | 3314F4C2A21000004002F0BC | ACTIVE | 2026-07-04 |   |
| AC-0048 | V-24 | 2025-11-05 | 3314F4C2A2000000400300C0 | ACTIVE | 2026-07-09 |   |
| AC-0049 | V-24 | 2023-04-05 | 3314F4C2A2000000400310C4 | ACTIVE | 2026-07-03 |   |
| AC-0050 | V-48 | 2023-06-06 | 3314F4C2A2100000400320C8 | ACTIVE | 2026-07-04 |   |
| AC-0051 | V-48 | 2023-12-20 | 3314F4C2A2100000400330CC | ACTIVE | 2026-07-08 |   |
| AC-0052 | V-48 | 2024-09-19 | 3314F4C2A2100000400340D0 | ACTIVE | 2026-07-02 |   |
| AC-0053 | V-48 | 2024-04-10 | 3314F4C2A2100000400350D4 | ACTIVE | 2026-07-02 |   |
| AC-0054 | V-24 | 2021-04-17 | 3314F4C2A2000000400360D8 | ACTIVE | 2026-07-02 |   |
| AC-0055 | E-24 | 2023-04-08 | 3314F4C2A1000000400370DC | ACTIVE | 2026-07-02 |   |
| AC-0056 | V-24 | 2023-01-26 | 3314F4C2A2000000400380E0 | ACTIVE | 2026-07-07 |   |
| AC-0057 | V-24 | 2022-01-23 | 3314F4C2A2000000400390E4 | ACTIVE | 2026-07-03 |   |
| AC-0058 | V-24 | 2023-01-03 | 3314F4C2A20000004003A0E8 | LOST |   |   |
| AC-0059 | V-48 | 2022-06-23 | 3314F4C2A21000004003B0EC | ACTIVE | 2026-07-08 |   |

… (603 more rows in the original file)

**Sheet: Models**

| model | size | shell | liner | panels per tote | tare lb | hold time (summer profile) | buy price | ID tag position |
|---|---|---|---|---|---|---|---|---|
| E-24 | 24 L | EPP, 35 mm | none | 4 | 6.1 | 26 h | 96 | outside, long side, under label window |
| E-48 | 48 L | EPP, 40 mm | none | 6 | 9.4 | 28 h | 131 | outside, long side, under label window |
| V-24 | 24 L | EPP, 20 mm | VIP, 6-sided incl. lid | 4 | 7.9 | 60 h | 238 | outside, long side, under label window |
| V-48 | 48 L | EPP, 20 mm | VIP, 6-sided incl. lid | 6 | 12.2 | 64 h | 317 | outside, long side, under label window |

## logger\_export\_2026Q2.json

[Open the file](inputs/logger_export_2026Q2.json) · JSON data, 1.3 MB

```
{"export": "session_dump", "account": "ash-creek-thermal", "generated": "2026-07-09T13:22:41Z", "units": "degC", "sessions": [
{"sn":"TL-2000","fw":"2.3.8","started_utc":"2026-04-21T20:30:22Z","interval_s":900,"n":103,"c":[6.5,5.8,5.5,5.7,5.7,5.8,5.5,5.6,5.2,5.3,5.4,5.1,5.0,5.0,5.0,5.1,5.2,5.0,4.9,5.0,4.9,5.1,5.0,4.9,4.9,5.0,5.1,5.0,5.1,5.1,5.1,5.1,5.2,5.0,5.1,5.5,5.6,5.8,5.8,5.9,6.0,6.0,6.0,6.1,6.1,5.9,6.1,5.8,5.8,5.8,6.0,5.8,5.8,5.5,5.6,5.6,5.5,5.4,5.3,5.2,5.2,5.2,5.1,5.0,4.9,5.0,4.9,5.1,5.2,5.1,5.1,5.3,5.3,5.2,5.5,5.5,8.4,11.5,13.7,15.3,16.4,17.3,17.9,18.4,18.8,19.0,19.3,19.4,19.6,19.7,19.8,19.8,19.9,19.9,19.9,19.9,19.9,19.8,19.8,19.7,19.6,19.5,19.4]},
{"sn":"TL-2000","fw":"2.3.8","started_utc":"2026-04-23T19:44:58Z","interval_s":900,"n":472,"c":[7.9,7.0,6.0,4.7,4.1,4.3,4.3,4.3,4.1,4.2,4.2,4.2,4.0,4.0,4.3,4.2,4.3,4.4,4.5,4.6,4.6,4.7,4.7,4.8,4.9,4.9,5.1,5.4,5.2,5.1,5.2,5.1,5.1,5.2,5.2,5.1,5.1,5.0,5.0,5.1,5.0,4.8,4.6,4.6,4.6,4.8,4.7,4.6,4.5,4.4,4.5,4.5,4.7,4.6,4.6,4.6,4.3,4.5,4.5,4.4,4.5,4.5,4.5,4.4,4.4,4.5,4.5,4.5,4.6,4.9,4.7,4.9,4.8,4.8,5.0,4.9,4.8,5.1,4.9,4.9,4.9,5.1,5.3,5.1,5.0,5.0,5.1,5.1,5.2,5.1,5.2,5.1,5.1,5.1,4.9,4.9,4.8,4.5,4.4,4.3,4.2,4.4,6.6,10.2,13.1,15.3,17.0,18.3,19.3,20.1,20.6,21.0,21.3,21.5,21.5,21.6,21.5,21.5,21.4,21.3,21.1,21.0,20.8,20.6,20.5,20.3,20.1,20.0,19.8,19.7,19.5,19.4,19.2,19.1,19.0,18.9,18.8,18.7,18.6,18.5,18.5,18.4,18.4,18.4,18.4,18.4,18.4,18.5,18.5,18.6,18.7,18.7,18.8,19.0,19.1,19.2,19.3,19.5,19.6,19.8,20.0,20.1,20.3,20.5,20.7,20.9,21.1,21.3,21.5,21.7,21.9,22.1,22.3,22.4,22.6,22.8,23.0,23.1,23.3,23.4,23.6,23.7,23.8,23.9,24.0,24.1,24.2,24.3,24.3,24.4,24.4,24.4,24.4,24.4,24.4,24.3,24.3,24.2,24.1,24.1,24.0,23.9,23.7,23.6,23.5,23.3,23.2,23.0,22.8,22.7,22.5,22.3,22.1,21.9,21.7,21.5,21.3,21.1,20.9,20.7,20.6,20.4,20.2,20.0,19.8,19.7,19.5,19.4,19.2,19.1,19.0,18.9,18.8,18.7,18.6,18.5,18.5,18.4,18.4,18.4,18.4,18.4,18.4,18.5,18.5,18.6,18.7,18.7,18.8,19.0,19.1,19.2,19.3,19.5,19.6,19.8,20.0,20.1,20.3,20.5,20.7,20.9,21.1,21.3,21.5,21.7,21.9,22.1,22.3,22.4,22.6,22.8,23.0,23.1,23.3,23.4,23.6,23.7,23.8,23.9,24.0,24.1,24.2,24.3,24.3,24.4,24.4,24.4,24.4,24.4,24.4,24.3,24.3,24.2,24.1,24.1,24.0,23.9,23.7,23.6,23.5,23.3,23.2,23.0,22.8,22.7,22.5,22.3,22.1,21.9,21.7,21.5,21.3,21.1,20.9,20.7,20.6,20.4,20.2,20.0,19.8,19.7,19.5,19.4,19.2,19.1,19.0,18.9,18.8,18.7,18.6,18.5,18.5,18.4,18.4,18.4,18.4,18.4,18.4,18.5,18.5,18.6,18.7,18.7,18.8,19.0,19.1,19.2,19.3,19.5,19.6,19.8,20.0,20.1,20.3,20.5,20.7,20.9,21.1,21.3,21.5,21.7,21.9,22.1,22.3,22.4,22.6,22.8,23.0,23.1,23.3,23.4,23.6,23.7,23.8,23.9,24.0,24.1,24.2,24.3,24.3,24.4,24.4,24.4,24.4,24.4,24.4,24.3,24.3,24.2,24.1,24.1,24.0,23.9,23.7,23.6,23.5,23.3,23.2,23.0,22.8,22.7,22.5,22.3,22.1,21.9,21.7,21.5,21.3,21.1,20.9,20.7,20.6,20.4,20.2,20.0,19.8,19.7,19.5,19.4,19.2,19.1,19.0,18.9,18.8,18.7,18.6,18.5,18.5,18.4,18.4,18.4,18.4,18.4,18.4,18.5,18.5,18.6,18.7,18.7,18.8,19.0,19.1,19.2,19.3,19.5,19.6,19.8,20.0,20.1,20.3,20.5,20.7,20.9,21.1,21.3,21.5,21.7,21.9,22.1,22.3,22.4,22.6,22.8,23.0,23.1,23.3,23.4,23.6,23.7,23.8,23.9]},
{"sn":"TL-2000","fw":"2.3.8","started_utc":"2026-05-07T16:42:59Z","interval_s":900,"n":469,"c":[9.5,7.9,6.3,5.1,5.1,5.4,5.6,5.7,5.5,5.5,5.6,5.6,6.0,6.0,6.0,6.0,6.0,6.1,5.8,5.7,5.8,5.7,5.9,5.7,5.6,5.6,5.4,5.2,5.3,5.4,5.2,5.4,5.5,5.5,5.5,5.5,5.6,5.8,5.9,6.0,5.9,5.8,5.7,5.7,5.8,5.8,5.8,5.7,5.7,5.8,5.7,5.7,5.6,5.7,5.4,5.4,5.0,5.1,5.3,5.1,5.2,5.1,5.4,5.5,5.2,5.5,5.6,5.7,5.7,5.7,5.8,5.6,5.8,6.0,5.9,5.8,5.8,5.7,5.5,5.5,5.5,5.6,5.4,5.2,5.1,5.2,5.2,5.4,5.4,5.4,5.5,5.5,5.5,5.7,5.6,5.8,5.9,6.1,6.2,6.2,5.9,6.1,6.0,5.8,5.7,5.6,5.5,5.6,5.5,5.6,5.5,5.5,5.6,7.5,10.7,13.2,15.2,16.8,17.9,18.8,19.5,20.0,20.3,20.6,20.7,20.8,20.8,20.7,20.7,20.5,20.4,20.3,20.1,20.0,19.8,19.6,19.4,19.3,19.1,18.9,18.8,18.6,18.5,18.3,18.2,18.1,18.0,17.9,17.8,17.7,17.7,17.6,17.6,17.5,17.5,17.5,17.5,17.5,17.6,17.6,17.7,17.8,17.8,17.9,18.0,18.2,18.3,18.4,18.6,18.7,18.9,19.0,19.2,19.4,19.6,19.8,20.0,20.2,20.4,20.5,20.7,20.9,21.1,21.3,21.5,21.7,21.9,22.0,22.2,22.4,22.5,22.7,22.8,22.9,23.0,23.1,23.2,23.3,23.4,23.4,23.5,23.5,23.5,23.5,23.5,23.5,23.4,23.4,23.3,23.3,23.2,23.1,23.0,22.9,22.7,22.6,22.5,22.3,22.1,22.0,21.8,21.6,21.4,21.2,21.1,20.9,20.7,20.5,20.3,20.1,19.9,19.7,19.5,19.3,19.1,19.0,18.8,18.7,18.5,18.4,18.2,18.1,18.0,17.9,17.8,17.7,17.7,17.6,17.6,17.5,17.5,17.5,17.5,17.5,17.6,17.6,17.7,17.8,17.8,17.9,18.0,18.2,18.3,18.4,18.6,18.7,18.9,19.0,19.2,19.4,19.6,19.8,20.0,20.2,20.4,20.5,20.7,20.9,21.1,21.3,21.5,21.7,21.9,22.0,22.2,22.4,22.5,22.7,22.8,22.9,23.0,23.1,23.2,23.3,23.4,23.4,23.5,23.5,23.5,23.5,23.5,23.5,23.4,23.4,23.3,23.3,23.2,23.1,23.0,22.9,22.7,22.6,22.5,22.3,22.1,22.0,21.8,21.6,21.4,21.2,21.1,20.9,20.7,20.5,20.3,20.1,19.9,19.7,19.5,19.3,19.1,19.0,18.8,18.7,18.5,18.4,18.2,18.1,18.0,17.9,17.8,17.7,17.7,17.6,17.6,17.5,17.5,17.5,17.5,17.5,17.6,17.6,17.7,17.8,17.8,17.9,18.0,18.2,18.3,18.4,18.6,18.7,18.9,19.0,19.2,19.4,19.6,19.8,20.0,20.2,20.4,20.5,20.7,20.9,21.1,21.3,21.5,21.7,21.9,22.0,22.2,22.4,22.5,22.7,22.8,22.9,23.0,23.1,23.2,23.3,23.4,23.4,23.5,23.5,23.5,23.5,23.5,23.5,23.4,23.4,23.3,23.3,23.2,23.1,23.0,22.9,22.7,22.6,22.5,22.3,22.1,22.0,21.8,21.6,21.4,21.2,21.1,20.9,20.7,20.5,20.3,20.1,19.9,19.7,19.5,19.3,19.1,19.0,18.8,18.7,18.5,18.4,18.2,18.1,18.0,17.9,17.8,17.7,17.7,17.6,17.6,17.5,17.5,17.5,17.5,17.5,17.6,17.6,17.7,17.8,17.8,17.9,18.0,18.2,18.3,18.4,18.6,18.7,18.9,19.0,19.2,19.4,19.6,19.8,20.0,20.2,20.4,20.5,20.7]},
{"sn":"TL-2000","fw":"2.3.8","started_utc":"2026-05-28T18:12:38Z","interval_s":900,"n":204,"c":[7.6,5.9,5.1,5.0,5.1,5.4,5.5,5.4,5.2,5.2,5.4,5.5,5.7,5.9,5.8,6.0,5.8,5.8,5.8,5.9,5.9,6.0,5.8,5.6,5.5,5.3,5.1,5.1,5.2,5.4,5.4,5.4,5.4,5.1,5.1,5.1,5.0,5.1,5.3,5.4,5.4,5.4,5.3,5.5,5.6,5.5,5.6,5.7,5.8,5.8,5.7,5.7,6.0,6.1,5.9,5.8,5.8,5.8,5.5,5.5,5.3,5.5,5.6,5.5,5.5,5.5,5.6,5.5,5.4,5.2,5.4,5.4,5.5,5.5,5.6,5.4,5.3,5.5,5.7,5.7,5.9,6.0,5.9,6.0,6.0,5.9,5.8,6.1,5.7,5.8,5.7,5.6,5.5,5.5,5.5,5.5,5.5,5.4,5.1,10.5,16.0,19.7,22.3,24.0,25.2,25.9,26.4,26.7,26.9,26.9,26.9,26.9,26.8,26.7,26.6,26.5,26.4,26.2,26.0,25.9,25.7,25.5,25.3,25.1,24.9,24.7,24.5,24.3,24.1,23.9,23.8,23.6,23.4,23.2,23.0,22.9,22.7,22.6,22.4,22.3,22.2,22.1,22.0,21.9,21.8,21.7,21.7,21.7,21.6,21.6,21.6,21.6,21.7,21.7,21.7,21.8,21.9,22.0,22.1,22.2,22.3,22.4,22.6,22.7,22.9,23.0,23.2,23.4,23.5,23.7,23.9,24.1,24.3,24.5,24.7,24.9,25.1,25.3,25.5,25.7,25.8,26.0,26.2,26.4,26.5,26.7,26.8,26.9,27.0,27.2,27.3,27.3,27.4,27.5,27.5,27.6,27.6,27.6,27.6,27.6,27.6,27.5,27.5,27.4]},
{"sn":"TL-2004","fw":"2.4.1","started_utc":"2026-04-01T16:36:52Z","interval_s":900,"n":119,"c":[11.3,9.3,7.6,5.8,5.2,5.1,5.4,5.5,5.2,5.0,4.8,4.9,4.8,4.7,4.5,4.6,4.6,4.9,4.8,4.8,4.8,5.0,5.0,5.1,5.1,5.2,5.1,5.2,5.3,5.3,5.2,5.2,5.1,5.1,5.1,5.1,5.2,4.8,4.9,4.8,4.8,4.6,4.5,4.4,4.4,4.4,4.6,4.5,4.4,4.3,4.3,4.3,4.5,4.3,4.5,4.7,4.7,4.6,4.5,4.5,4.6,4.7,4.7,4.7,4.6,4.9,4.9,4.9,4.8,4.9,4.9,5.1,5.2,4.9,4.7,4.5,4.6,4.4,4.4,4.6,4.5,4.4,4.3,4.3,4.4,4.0,4.0,4.2,4.1,4.1,4.4,4.4,6.7,10.9,14.0,16.3,18.0,19.3,20.3,21.0,21.5,22.0,22.3,22.5,22.7,22.9,23.0,23.0,23.1,23.1,23.1,23.1,23.0,23.0,22.9,22.8,22.7,22.6,22.5]},
{"sn":"TL-2004","fw":"2.4.1","started_utc":"2026-04-03T20:55:04Z","interval_s":900,"n":362,"c":[5.2,4.7,4.8,4.8,4.9,5.0,5.0,5.0,5.1,5.3,5.1,5.1,5.1,5.1,5.1,5.0,5.0,5.0,4.9,5.0,4.9,4.9,4.8,4.6,4.5,4.5,4.4,4.5,4.4,4.6,4.6,4.5,4.6,4.6,4.5,4.3,4.4,4.4,4.5,4.4,4.5,4.4,4.5,4.7,4.7,4.8,4.8,4.8,4.8,4.7,4.7,4.9,4.9,4.8,4.8,4.9,5.0,5.1,5.0,5.0,4.9,4.7,4.6,4.4,4.2,4.2,4.1,4.2,4.2,4.3,4.3,4.3,4.4,4.4,4.2,4.3,4.2,4.3,4.5,4.5,4.2,4.3,4.6,4.6,4.6,4.6,4.4,4.5,4.5,10.6,16.3,19.9,22.0,23.3,24.1,24.5,24.7,24.8,24.9,24.8,24.7,24.6,24.5,24.4,24.2,24.0,23.9,23.7,23.5,23.3,23.1,22.9,22.8,22.6,22.4,22.2,22.0,21.8,21.6,21.4,21.2,21.0,20.9,20.7,20.6,20.4,20.3,20.2,20.0,19.9,19.8,19.8,19.7,19.6,19.6,19.5,19.5,19.5,19.5,19.5,19.6,19.6,19.7,19.7,19.8,19.9,20.0,20.1,20.2,20.4,20.5,20.7,20.8,21.0,21.2,21.3,21.5,21.7,21.9,22.1,22.3,22.5,22.7,22.9,23.1,23.3,23.4,23.6,23.8,24.0,24.2,24.3,24.5,24.6,24.7,24.9,25.0,25.1,25.2,25.3,25.3,25.4,25.5,25.5,25.5,25.5,25.5,25.5,25.5,25.4,25.4,25.3,25.2,25.1,25.0,24.9,24.8,24.7,24.5,24.4,24.2,24.0,23.9,23.7,23.5,23.3,23.1,22.9,22.8,22.6,22.4,22.2,22.0,21.8,21.6,21.4,21.2,21.0,20.9,20.7,20.6,20.4,20.3,20.2,20.0,19.9,19.8,19.8,19.7,19.6,19.6,19.5,19.5,19.5,19.5,19.5,19.6,19.6,19.7,19.7,19.8,19.9,20.0,20.1,20.2,20.4,20.5,20.7,20.8,21.0,21.2,21.3,21.5,21.7,21.9,22.1,22.3,22.5,22.7,22.9,23.1,23.3,23.4,23.6,23.8,24.0,24.2,24.3,24.5,24.6,24.7,24.9,25.0,25.1,25.2,25.3,25.3,25.4,25.5,25.5,25.5,25.5,25.5,25.5,25.5,25.4,25.4,25.3,25.2,25.1,25.0,24.9,24.8,24.7,24.5,24.4,24.2,24.0,23.9,23.7,23.5,23.3,23.1,22.9,22.8,22.6,22.4,22.2,22.0,21.8,21.6,21.4,21.2,21.0,20.9,20.7,20.6,20.4,20.3,20.2,20.0,19.9,19.8,19.8,19.7,19.6,19.6,19.5,19.5,19.5,19.5,19.5,19.6,19.6,19.7,19.7,19.8,19.9,20.0,20.1,20.2,20.4,20.5,20.7,20.8,21.0,21.2,21.3,21.5,21.7,21.9,22.1,22.3,22.5,22.7,22.9,23.1,23.3,23.4,23.6,23.8,24.0]},
{"sn":"TL-2004","fw":"2.4.1","started_utc":"2026-04-13T20:08:59Z","interval_s":900,"n":112,"c":[6.6,5.7,5.6,5.6,5.6,5.5,5.4,5.4,5.4,5.5,5.4,5.5,5.3,5.1,5.0,5.1,5.1,5.2,5.3,5.1,5.3,5.4,5.2,5.4,5.4,5.2,5.2,5.3,5.6,5.7,5.8,5.9,5.9,6.1,6.1,5.9,5.9,5.9,5.6,5.7,5.7,5.6,5.6,5.5,5.8,5.7,5.7,5.6,5.6,5.4,5.4,5.4,5.4,5.2,5.4,5.5,5.6,5.7,5.7,5.8,5.9,6.0,6.0,6.2,6.3,6.3,6.3,5.9,6.1,6.0,6.0,9.7,12.6,14.6,16.1,17.2,18.1,18.7,19.2,19.5,19.9,20.1,20.3,20.5,20.6,20.8,20.9,21.0,21.0,21.1,21.2,21.2,21.2,21.2,21.2,21.2,21.1,21.1,21.0,21.0,20.9,20.8,20.7,20.6,20.4,20.3,20.2,20.0,19.8,19.7,19.5,19.3]},
{"sn":"TL-2004","fw":"2.4.1","started_utc":"2026-04-17T19:35:15Z","interval_s":900,"n":191,"c":[5.2,4.9,4.7,4.8,4.6,4.7,4.9,5.0,4.9,4.9,4.8,4.9,4.8,5.0,4.6,4.6,4.7,4.7,4.5,4.3,4.2,4.2,4.3,4.4,4.1,4.1,4.1,4.0,4.0,4.0,3.9,3.9,3.8,3.8,3.9,3.8,3.9,3.8,4.2,4.3,4.3,4.6,4.5,4.5,4.5,4.6,4.8,4.7,4.7,4.7,4.7,4.6,4.5,4.4,4.4,4.5,4.6,4.3,4.1,4.1,4.0,4.1,4.0,3.8,3.8,3.9,3.8,3.7,3.8,3.7,3.6,3.6,3.7,3.8,3.8,3.9,4.0,4.1,4.2,4.2,4.4,4.5,4.6,4.4,4.2,4.4,4.4,4.4,4.3,4.2,4.3,4.3,4.0,4.0,4.0,3.8,3.8,4.0,3.9,4.0,3.8,3.6,9.1,14.2,17.3,19.1,20.2,20.8,21.1,21.2,21.2,21.1,21.0,20.9,20.7,20.5,20.3,20.1,19.9,19.7,19.6,19.4,19.2,19.0,18.8,18.6,18.4,18.3,18.1,17.9,17.8,17.7,17.5,17.4,17.3,17.2,17.1,17.0,17.0,16.9,16.9,16.9,16.9,16.9,16.9,16.9,16.9,17.0,17.1,17.1,17.2,17.3,17.4,17.5,17.7,17.8,18.0,18.1,18.3,18.5,18.6,18.8,19.0,19.2,19.4,19.6,19.8,20.0,20.2,20.4,20.6,20.7,20.9,21.1,21.3,21.5,21.6,21.8,21.9,22.1,22.2,22.3,22.4,22.5,22.6,22.7,22.7,22.8,22.8,22.8,22.9]},
{"sn":"TL-2004","fw":"2.4.1","started_utc":"2026-05-01T16:47:29Z","interval_s":900,"n":193,"c":[8.3,6.1,4.1,4.0,4.1,4.4,4.4,4.5,4.5,4.4,4.5,4.7,4.7,4.8,4.7,4.9,5.0,5.3,5.2,5.2,5.3,5.1,5.2,5.0,4.9,4.9,4.8,4.6,4.6,4.5,4.4,4.2,4.4,4.5,4.4,4.5,4.3,4.5,4.6,4.7,4.7,4.8,4.6,4.8,4.7,4.8,5.0,5.0,5.1,5.1,5.0,4.9,4.9,5.0,5.0,5.0,5.0,4.9,4.9,4.9,5.0,4.8,4.6,4.6,4.7,4.7,4.7,4.3,4.2,4.4,4.3,4.2,4.2,4.2,4.5,4.5,4.5,4.7,4.7,4.7,4.9,4.8,4.7,4.9,4.8,5.0,5.0,5.2,5.3,5.3,5.2,5.1,5.0,5.0,4.9,4.8,5.0,5.1,5.1,5.0,5.0,4.8,4.6,4.5,4.4,4.4,4.5,10.8,14.3,16.6,18.3,19.4,20.2,20.8,21.2,21.4,21.5,21.5,21.5,21.5,21.4,21.3,21.1,21.0,20.8,20.6,20.5,20.3,20.1,19.9,19.7,19.5,19.3,19.1,18.9,18.7,18.6,18.4,18.2,18.0,17.9,17.7,17.6,17.5,17.3,17.2,17.1,17.0,16.9,16.9,16.8,16.8,16.7,16.7,16.7,16.7,16.8,16.8,16.8,16.9,17.0,17.0,17.1,17.2,17.4,17.5,17.6,17.8,17.9,18.1,18.2,18.4,18.6,18.8,19.0,19.2,19.4,19.5,19.7,19.9,20.1,20.3,20.5,20.7,20.9,21.1,21.2,21.4,21.6,21.7,21.9,22.0,22.1]},

… (the rest is in the original file)
```

## logger\_programme\_costs.xlsx

[Open the file](inputs/logger_programme_costs.xlsx) · Excel workbook, 6 KB

**Sheet: Logger programme**

| Logger programme - what it costs us |   |   |   |   |
|---|---|---|---|---|
| J. Nguyen, July 2026 |   |   |   |   |
| item | qty | unit | rate | basis |
| Temperature loggers in pool (TL-2xxx) | 260 | ea | 58 | last PO, Nov 2025 |
| Logger service life | 3 | yr |   | then battery is done and we replace |
| Calibration certificate, NIST traceable | 260 | ea / yr | 14 | batch of 260 each February |
| Download + file to trip on return | 3 | min / trip | 27 | \$/h loaded, wash room |
| Cloud storage | 12 | mo | 35 | flat |

**Sheet: Other numbers**

| Other numbers people keep asking me for |   |   |   |
|---|---|---|---|
| item | value | unit | note |
| Gel packs in pool (GP-28, water gel, reusable) | 3480 | ea | count from May stock take |
| Gel pack price | 4.1 | \$ / ea |   |
| Gel pack life | 2 | yr | roughly, seams go |
| Pack bench labor | 27 | \$/h loaded | 2 people, 12:30 to 17:30 |
| Current ID tag | 0.38 | \$ / ea | UHF, roll of 1,000 |
| Door 2 reader (ours) | 0 | \$ / yr | paid off 2024, no subscription |
| Freezer | -20 | deg C | walk-in, gel packs only |

## portal\_trial\_manifest.xlsx

[Open the file](inputs/portal_trial_manifest.xlsx) · Excel workbook, 20 KB

**Sheet: Passes**

| pass\_id | start | end | tx\_dbm | load | cart |
|---|---|---|---|---|---|
| P001 | 2026-06-09 10:12 | 2026-06-09 10:12 | 31.5 | dry | C1 |
| P002 | 2026-06-09 10:15 | 2026-06-09 10:15 | 31.5 | dry | C2 |
| P003 | 2026-06-09 10:17 | 2026-06-09 10:17 | 31.5 | dry | C3 |
| P004 | 2026-06-09 10:18 | 2026-06-09 10:18 | 31.5 | dry | C4 |
| P005 | 2026-06-09 10:21 | 2026-06-09 10:22 | 31.5 | dry | C5 |
| P006 | 2026-06-09 10:24 | 2026-06-09 10:24 | 31.5 | dry | C6 |
| P007 | 2026-06-09 10:28 | 2026-06-09 10:28 | 31.5 | dry | C1 |
| P008 | 2026-06-09 10:31 | 2026-06-09 10:31 | 31.5 | dry | C2 |
| P009 | 2026-06-09 10:33 | 2026-06-09 10:33 | 31.5 | dry | C3 |
| P010 | 2026-06-09 10:35 | 2026-06-09 10:35 | 31.5 | dry | C4 |
| P011 | 2026-06-09 10:36 | 2026-06-09 10:37 | 31.5 | dry | C5 |
| P012 | 2026-06-09 10:40 | 2026-06-09 10:40 | 31.5 | dry | C6 |
| P013 | 2026-06-09 10:44 | 2026-06-09 10:44 | 31.5 | dry | C1 |
| P014 | 2026-06-09 10:46 | 2026-06-09 10:46 | 31.5 | dry | C2 |
| P015 | 2026-06-09 10:49 | 2026-06-09 10:49 | 31.5 | dry | C3 |
| P016 | 2026-06-09 10:52 | 2026-06-09 10:52 | 31.5 | dry | C4 |
| P017 | 2026-06-09 10:54 | 2026-06-09 10:54 | 31.5 | dry | C5 |
| P018 | 2026-06-09 10:57 | 2026-06-09 10:57 | 31.5 | dry | C6 |
| P019 | 2026-06-09 11:00 | 2026-06-09 11:00 | 31.5 | dry | C1 |
| P020 | 2026-06-09 11:02 | 2026-06-09 11:02 | 31.5 | dry | C2 |
| P021 | 2026-06-09 11:05 | 2026-06-09 11:05 | 31.5 | dry | C3 |
| P022 | 2026-06-09 11:07 | 2026-06-09 11:07 | 31.5 | dry | C4 |
| P023 | 2026-06-10 09:20 | 2026-06-10 09:20 | 31.5 | dry | C5 |
| P024 | 2026-06-10 09:23 | 2026-06-10 09:23 | 31.5 | dry | C6 |
| P025 | 2026-06-10 09:25 | 2026-06-10 09:25 | 31.5 | dry | C1 |
| P026 | 2026-06-10 09:28 | 2026-06-10 09:28 | 31.5 | dry | C2 |
| P027 | 2026-06-10 09:32 | 2026-06-10 09:32 | 31.5 | dry | C3 |
| P028 | 2026-06-10 09:33 | 2026-06-10 09:33 | 31.5 | dry | C4 |
| P029 | 2026-06-10 09:36 | 2026-06-10 09:36 | 31.5 | dry | C5 |
| P030 | 2026-06-10 09:38 | 2026-06-10 09:38 | 31.5 | dry | C6 |
| P031 | 2026-06-10 09:42 | 2026-06-10 09:42 | 31.5 | dry | C1 |
| P032 | 2026-06-10 09:43 | 2026-06-10 09:43 | 31.5 | dry | C2 |
| P033 | 2026-06-10 09:46 | 2026-06-10 09:46 | 31.5 | dry | C3 |
| P034 | 2026-06-10 09:49 | 2026-06-10 09:49 | 31.5 | dry | C4 |
| P035 | 2026-06-10 09:52 | 2026-06-10 09:52 | 31.5 | dry | C5 |
| P036 | 2026-06-10 09:54 | 2026-06-10 09:54 | 31.5 | dry | C6 |
| P037 | 2026-06-10 09:56 | 2026-06-10 09:56 | 31.5 | dry | C1 |
| P038 | 2026-06-10 09:59 | 2026-06-10 09:59 | 31.5 | dry | C2 |
| P039 | 2026-06-10 10:02 | 2026-06-10 10:02 | 31.5 | dry | C3 |
| P040 | 2026-06-10 10:03 | 2026-06-10 10:03 | 31.5 | dry | C4 |
| P041 | 2026-06-10 13:40 | 2026-06-10 13:40 | 31.5 | packed | C5 |
| P042 | 2026-06-10 13:42 | 2026-06-10 13:43 | 31.5 | packed | C6 |
| P043 | 2026-06-10 13:44 | 2026-06-10 13:44 | 31.5 | packed | C1 |
| P044 | 2026-06-10 13:48 | 2026-06-10 13:48 | 31.5 | packed | C2 |
| P045 | 2026-06-10 13:51 | 2026-06-10 13:51 | 31.5 | packed | C3 |
| P046 | 2026-06-10 13:55 | 2026-06-10 13:55 | 31.5 | packed | C4 |
| P047 | 2026-06-10 13:58 | 2026-06-10 13:58 | 31.5 | packed | C5 |
| P048 | 2026-06-10 14:01 | 2026-06-10 14:01 | 31.5 | packed | C6 |
| P049 | 2026-06-10 14:05 | 2026-06-10 14:05 | 31.5 | packed | C1 |
| P050 | 2026-06-10 14:07 | 2026-06-10 14:07 | 31.5 | packed | C2 |
| P051 | 2026-06-16 09:05 | 2026-06-16 09:05 | 29.5 | dry | C3 |
| P052 | 2026-06-16 09:07 | 2026-06-16 09:07 | 29.5 | dry | C4 |
| P053 | 2026-06-16 09:09 | 2026-06-16 09:09 | 29.5 | dry | C5 |
| P054 | 2026-06-16 09:13 | 2026-06-16 09:13 | 29.5 | dry | C6 |
| P055 | 2026-06-16 09:15 | 2026-06-16 09:15 | 29.5 | dry | C1 |
| P056 | 2026-06-16 09:17 | 2026-06-16 09:17 | 29.5 | dry | C2 |
| P057 | 2026-06-16 09:19 | 2026-06-16 09:19 | 29.5 | dry | C3 |
| P058 | 2026-06-16 09:21 | 2026-06-16 09:21 | 29.5 | dry | C4 |
| P059 | 2026-06-16 09:24 | 2026-06-16 09:24 | 29.5 | dry | C5 |

… (41 more rows in the original file)

**Sheet: Tags fitted**

| tote\_id | cart | t3\_epc | part\_no | lot |
|---|---|---|---|---|
| AC-0117 | C1 | E280F3022000000005C1A403 | T3-WM-2P | K2611-04 |
| AC-0317 | C1 | E280F3022000000005C1A40A | T3-WM-2P | K2611-04 |
| AC-0631 | C1 | E280F3022000000005C1A412 | T3-WM-2P | K2611-04 |
| AC-0506 | C1 | E280F3022000000005C1A419 | T3-WM-2P | K2611-04 |
| AC-0526 | C1 | E280F3022000000005C1A41D | T3-WM-2P | K2611-04 |
| AC-0350 | C1 | E280F3022000000005C1A424 | T3-WM-2P | K2611-04 |
| AC-0145 | C2 | E280F3022000000005C1A42A | T3-WM-2P | K2611-04 |
| AC-0371 | C2 | E280F3022000000005C1A433 | T3-WM-2P | K2611-04 |
| AC-0378 | C2 | E280F3022000000005C1A43B | T3-WM-2P | K2611-04 |
| AC-0132 | C2 | E280F3022000000005C1A442 | T3-WM-2P | K2611-04 |
| AC-0009 | C2 | E280F3022000000005C1A447 | T3-WM-2P | K2611-04 |
| AC-0380 | C2 | E280F3022000000005C1A451 | T3-WM-2P | K2611-04 |
| AC-0027 | C3 | E280F3022000000005C1A455 | T3-WM-2P | K2611-04 |
| AC-0213 | C3 | E280F3022000000005C1A45B | T3-WM-2P | K2611-04 |
| AC-0292 | C3 | E280F3022000000005C1A462 | T3-WM-2P | K2611-04 |
| AC-0517 | C3 | E280F3022000000005C1A46B | T3-WM-2P | K2611-04 |
| AC-0021 | C3 | E280F3022000000005C1A471 | T3-WM-2P | K2611-04 |
| AC-0474 | C3 | E280F3022000000005C1A47A | T3-WM-2P | K2611-04 |
| AC-0063 | C4 | E280F3022000000005C1A482 | T3-WM-2P | K2611-04 |
| AC-0024 | C4 | E280F3022000000005C1A489 | T3-WM-2P | K2611-04 |
| AC-0433 | C4 | E280F3022000000005C1A48E | T3-WM-2P | K2611-04 |
| AC-0610 | C4 | E280F3022000000005C1A495 | T3-WM-2P | K2611-04 |
| AC-0519 | C4 | E280F3022000000005C1A49E | T3-WM-2P | K2611-04 |
| AC-0182 | C4 | E280F3022000000005C1A4A1 | T3-WM-2P | K2611-04 |
| AC-0116 | C5 | E280F3022000000005C1A4AC | T3-WM-2P | K2611-04 |
| AC-0218 | C5 | E280F3022000000005C1A4B3 | T3-WM-2P | K2611-04 |
| AC-0528 | C5 | E280F3022000000005C1A4B9 | T3-WM-2P | K2611-04 |
| AC-0617 | C5 | E280F3022000000005C1A4BF | T3-WM-2P | K2611-04 |
| AC-0635 | C5 | E280F3022000000005C1A4C6 | T3-WM-2P | K2611-04 |
| AC-0662 | C5 | E280F3022000000005C1A4CE | T3-WM-2P | K2611-04 |
| AC-0085 | C6 | E280F3022000000005C1A4D4 | T3-WM-2P | K2611-04 |
| AC-0354 | C6 | E280F3022000000005C1A4DA | T3-WM-2P | K2611-04 |
| AC-0581 | C6 | E280F3022000000005C1A4E2 | T3-WM-2P | K2611-04 |
| AC-0189 | C6 | E280F3022000000005C1A4E8 | T3-WM-2P | K2611-04 |
| AC-0458 | C6 | E280F3022000000005C1A4F0 | T3-WM-2P | K2611-04 |
| AC-0561 | C6 | E280F3022000000005C1A4F9 | T3-WM-2P | K2611-04 |

**Sheet: Ref temps**

| pass\_id | tote\_id | ref\_c |
|---|---|---|
| P001 | AC-0117 | 23.1 |
| P001 | AC-0317 | 21.9 |
| P001 | AC-0631 | 23.7 |
| P001 | AC-0506 | 22.4 |
| P001 | AC-0526 | 22.8 |
| P001 | AC-0350 | 22.3 |
| P002 | AC-0145 | 21.5 |
| P002 | AC-0371 | 22.7 |
| P002 | AC-0378 | 22.4 |
| P002 | AC-0132 | 23.6 |
| P002 | AC-0009 | 22.8 |
| P002 | AC-0380 | 21.9 |
| P003 | AC-0027 | 22 |
| P003 | AC-0213 | 22.4 |
| P003 | AC-0292 | 22.6 |
| P003 | AC-0517 | 23.3 |
| P003 | AC-0021 | 23.4 |
| P003 | AC-0474 | 21.8 |
| P004 | AC-0063 | 23.3 |
| P004 | AC-0024 | 22.5 |
| P004 | AC-0433 | 23.1 |
| P004 | AC-0610 | 21.7 |
| P004 | AC-0519 | 23.2 |
| P004 | AC-0182 | 22.7 |
| P005 | AC-0116 | 22.9 |
| P005 | AC-0218 | 23.4 |
| P005 | AC-0528 | 21.8 |
| P005 | AC-0617 | 21.4 |
| P005 | AC-0635 | 23.2 |
| P005 | AC-0662 | 22 |
| P006 | AC-0085 | 22.2 |
| P006 | AC-0354 | 22.4 |
| P006 | AC-0581 | 22.5 |
| P006 | AC-0189 | 21.9 |
| P006 | AC-0458 | 22.7 |
| P006 | AC-0561 | 23 |
| P007 | AC-0117 | 22.2 |
| P007 | AC-0317 | 22 |
| P007 | AC-0631 | 22.4 |
| P007 | AC-0506 | 21.7 |
| P007 | AC-0526 | 22.2 |
| P007 | AC-0350 | 22.9 |
| P008 | AC-0145 | 22.3 |
| P008 | AC-0371 | 22.2 |
| P008 | AC-0378 | 23 |
| P008 | AC-0132 | 23.7 |
| P008 | AC-0009 | 22.7 |
| P008 | AC-0380 | 23.3 |
| P009 | AC-0027 | 22.3 |
| P009 | AC-0213 | 22.3 |
| P009 | AC-0292 | 22.7 |
| P009 | AC-0517 | 22.5 |
| P009 | AC-0021 | 22.8 |
| P009 | AC-0474 | 22.6 |
| P010 | AC-0063 | 23.9 |
| P010 | AC-0024 | 21.9 |
| P010 | AC-0433 | 22.6 |
| P010 | AC-0610 | 22.9 |
| P010 | AC-0519 | 22.5 |

… (541 more rows in the original file)

## trip\_register\_2026Q2.xlsx

[Open the file](inputs/trip_register_2026Q2.xlsx) · Excel workbook, 76 KB

**Sheet: Q2 2026**

| trip\_no | tote\_id | logger\_sn | account | payload | route | panels\_out | pack\_close | door2\_out | pod | door2\_in | credit\_usd | credit\_code | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T26-03188 | AC-0188 | TL-2142 | Stratford LTC Rx | insulin / Rx | CT-1 | 2026-04-01 11:17 | 2026-04-01 12:42 | 2026-04-01 14:27 | 2026-04-02 14:53 | 2026-04-06 15:37 |   |   |   |
| T26-03189 | AC-0477 | TL-2004 | Housatonic Pediatrics Group | vaccine | CT-2 | 2026-04-01 12:11 | 2026-04-01 13:27 | 2026-04-01 14:53 | 2026-04-02 11:30 | 2026-04-02 17:43 |   |   |   |
| T26-03190 | AC-0618 | TL-2630 | Housatonic Pediatrics Group | vaccine | CT-2 | 2026-04-01 13:12 | 2026-04-01 13:59 | 2026-04-01 14:38 | 2026-04-02 14:42 | 2026-04-03 12:10 |   |   |   |
| T26-03191 | AC-0472 | TL-2760 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-01 12:57 | 2026-04-01 14:24 | 2026-04-01 16:56 | 2026-04-02 10:17 | 2026-04-06 10:30 |   |   |   |
| T26-03192 | AC-0087 | TL-2640 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-01 13:28 | 2026-04-01 14:26 | 2026-04-01 16:21 | 2026-04-02 09:28 | 2026-04-03 09:31 |   |   |   |
| T26-03193 | AC-0528 | TL-2696 | Stratford LTC Rx | insulin / Rx | CT-1 | 2026-04-01 13:36 | 2026-04-01 14:36 | 2026-04-01 15:37 | 2026-04-02 12:14 | 2026-04-02 17:20 |   |   |   |
| T26-03194 | AC-0175 | TL-2550 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-01 13:21 | 2026-04-01 14:36 | 2026-04-01 16:19 | 2026-04-02 16:10 | 2026-04-06 12:22 |   |   |   |
| T26-03195 | AC-0428 | TL-2666 | Housatonic Pediatrics Group | vaccine | CT-2 | 2026-04-01 14:00 | 2026-04-01 14:45 | 2026-04-01 17:19 | 2026-04-02 13:35 | 2026-04-03 10:09 |   |   |   |
| T26-03196 | AC-0286 | TL-2010 | Housatonic Pediatrics Group | vaccine | CT-2 | 2026-04-01 14:32 | 2026-04-01 15:49 | 2026-04-01 16:51 | 2026-04-02 11:54 | 2026-04-02 19:08 |   |   |   |
| T26-03197 | AC-0138 | TL-2330 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-01 14:33 | 2026-04-01 16:00 | 2026-04-01 16:52 | 2026-04-02 16:06 | 2026-04-03 14:37 |   |   |   |
| T26-03198 | AC-0524 | TL-2262 | Golden Hill Infusion | biologics | I95-S | 2026-04-01 15:03 | 2026-04-01 16:08 | 2026-04-01 16:52 | 2026-04-02 11:13 | 2026-04-02 18:58 |   |   |   |
| T26-03199 | AC-0167 | TL-2514 | Housatonic Pediatrics Group | vaccine | CT-2 | 2026-04-01 14:08 | 2026-04-01 16:10 | 2026-04-01 16:49 | 2026-04-02 09:17 | 2026-04-03 15:36 |   |   |   |
| T26-03200 | AC-0384 | TL-2562 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-01 15:27 | 2026-04-01 16:26 | 2026-04-01 18:26 | 2026-04-02 12:28 | 2026-04-02 18:26 |   |   |   |
| T26-03201 | AC-0145 | TL-2706 | Stratford LTC Rx | insulin / Rx | CT-1 | 2026-04-01 15:01 | 2026-04-01 16:36 | 2026-04-01 17:19 | 2026-04-02 17:03 | 2026-04-06 16:23 |   |   |   |
| T26-03202 | AC-0163 | TL-2694 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-01 15:22 | 2026-04-01 16:38 | 2026-04-01 17:17 | 2026-04-02 11:34 | 2026-04-05 13:24 |   |   |   |
| T26-03203 | AC-0281 | TL-2462 | Housatonic Pediatrics Group | vaccine | CT-2 | 2026-04-01 16:11 | 2026-04-01 16:58 | 2026-04-01 18:35 | 2026-04-02 15:54 | 2026-04-04 14:25 |   |   |   |
| T26-03204 | AC-0347 | TL-2586 | Naugatuck Valley Health District | vaccine | CT-2 | 2026-04-01 15:39 | 2026-04-01 17:04 | 2026-04-01 19:12 | 2026-04-02 09:40 | 2026-04-02 18:27 |   |   |   |
| T26-03205 | AC-0041 | TL-2756 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-02 11:48 | 2026-04-02 12:42 | 2026-04-02 15:01 | 2026-04-03 13:25 | 2026-04-03 19:30 |   |   |   |
| T26-03206 | AC-0015 | TL-2336 | Housatonic Pediatrics Group | vaccine | CT-2 | 2026-04-02 11:24 | 2026-04-02 12:56 | 2026-04-02 14:29 | 2026-04-03 17:05 | 2026-04-06 14:02 |   |   |   |
| T26-03207 | AC-0296 | TL-2744 | Golden Hill Infusion | biologics | I95-S | 2026-04-02 12:01 | 2026-04-02 13:07 | 2026-04-02 15:13 | 2026-04-03 14:51 | 2026-04-04 15:26 |   |   |   |
| T26-03208 | AC-0328 | TL-2480 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-02 11:07 | 2026-04-02 13:14 | 2026-04-02 13:50 | 2026-04-03 09:31 | 2026-04-07 11:37 |   |   |   |
| T26-03209 | AC-0340 | TL-2220 | Housatonic Pediatrics Group | vaccine | CT-2 | 2026-04-02 12:37 | 2026-04-02 13:49 | 2026-04-02 14:27 | 2026-04-03 10:22 | 2026-04-03 19:25 |   |   |   |
| T26-03210 | AC-0312 | TL-2582 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-02 13:17 | 2026-04-02 14:03 | 2026-04-02 14:58 | 2026-04-03 10:24 | 2026-04-06 14:32 |   |   |   |
| T26-03211 | AC-0195 | TL-2034 | Stratford LTC Rx | insulin / Rx | CT-1 | 2026-04-02 13:09 | 2026-04-02 14:28 | 2026-04-02 16:41 | 2026-04-03 15:12 | 2026-04-04 10:48 |   |   |   |
| T26-03212 | AC-0495 | TL-2124 | Golden Hill Infusion | biologics | I95-S | 2026-04-02 12:51 | 2026-04-02 14:40 | 2026-04-02 15:08 | 2026-04-03 08:38 | 2026-04-07 12:43 |   |   |   |
| T26-03213 | AC-0168 | TL-2544 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-02 13:20 | 2026-04-02 15:27 | 2026-04-02 17:44 | 2026-04-03 10:24 | 2026-04-07 13:32 |   |   |   |
| T26-03214 | AC-0421 | TL-2510 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-02 14:10 | 2026-04-02 15:31 | 2026-04-02 16:25 | 2026-04-03 08:46 | 2026-04-04 16:53 |   |   |   |
| T26-03215 | AC-0066 | TL-2016 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-02 14:17 | 2026-04-02 15:39 | 2026-04-02 16:22 | 2026-04-03 12:31 | 2026-04-04 16:58 |   |   |   |
| T26-03216 | AC-0018 | TL-2394 | Stratford LTC Rx | insulin / Rx | CT-1 | 2026-04-02 15:34 | 2026-04-02 16:19 | 2026-04-02 18:58 | 2026-04-03 13:11 | 2026-04-05 13:36 |   |   |   |
| T26-03217 | AC-0542 | TL-2180 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-02 15:26 | 2026-04-02 16:28 | 2026-04-02 18:22 | 2026-04-03 16:58 | 2026-04-04 13:25 |   |   |   |
| T26-03218 | AC-0407 | TL-2346 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-02 15:18 | 2026-04-02 16:37 | 2026-04-02 18:15 | 2026-04-03 14:19 | 2026-04-04 11:00 |   |   |   |
| T26-03219 | AC-0645 | TL-2588 | Stratford LTC Rx | insulin / Rx | CT-1 | 2026-04-02 15:53 | 2026-04-02 16:38 | 2026-04-02 18:43 | 2026-04-03 16:27 | 2026-04-06 14:40 |   |   |   |
| T26-03220 | AC-0183 | TL-2120 | Stratford LTC Rx | insulin / Rx | CT-1 | 2026-04-02 15:06 | 2026-04-02 16:46 | 2026-04-02 18:19 | 2026-04-03 10:42 | 2026-04-05 13:12 |   |   |   |
| T26-03221 | AC-0327 | TL-2310 | Golden Hill Infusion | biologics | I95-S | 2026-04-02 16:24 | 2026-04-02 17:09 | 2026-04-02 18:16 | 2026-04-03 13:24 | 2026-04-03 17:50 |   |   |   |
| T26-03222 | AC-0303 | TL-2642 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-03 11:20 | 2026-04-03 13:03 | 2026-04-03 13:42 | 2026-04-04 16:45 | 2026-04-07 11:48 |   |   |   |
| T26-03223 | AC-0554 | TL-2204 | Elm City Reagents | lab reagents | I95-N | 2026-04-03 11:39 | 2026-04-03 13:21 | 2026-04-03 14:12 | 2026-04-04 09:28 | 2026-04-06 14:32 |   |   |   |
| T26-03224 | AC-0037 | TL-2256 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-03 11:43 | 2026-04-03 13:29 | 2026-04-03 13:59 | 2026-04-04 14:32 | 2026-04-06 13:20 |   |   |   |
| T26-03225 | AC-0511 | TL-2202 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-03 12:47 | 2026-04-03 13:58 | 2026-04-03 15:28 | 2026-04-04 15:17 | 2026-04-05 12:07 |   |   |   |
| T26-03226 | AC-0053 | TL-2684 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-03 13:19 | 2026-04-03 14:04 | 2026-04-03 14:43 | 2026-04-04 11:53 | 2026-04-04 19:53 |   |   |   |
| T26-03227 | AC-0501 | TL-2670 | Housatonic Pediatrics Group | vaccine | CT-2 | 2026-04-03 12:44 | 2026-04-03 14:42 | 2026-04-03 16:27 | 2026-04-04 10:39 | 2026-04-04 18:25 |   |   |   |
| T26-03228 | AC-0552 | TL-2052 | Golden Hill Infusion | biologics | I95-S | 2026-04-03 13:16 | 2026-04-03 14:57 | 2026-04-03 16:53 | 2026-04-04 14:47 | 2026-04-05 10:45 |   |   |   |
| T26-03229 | AC-0084 | TL-2198 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-03 14:16 | 2026-04-03 15:36 | 2026-04-03 17:49 | 2026-04-04 09:27 | 2026-04-07 14:35 |   |   |   |
| T26-03230 | AC-0126 | TL-2114 | Naugatuck Valley Health District | vaccine | CT-2 | 2026-04-03 14:12 | 2026-04-03 15:50 | 2026-04-03 16:25 | 2026-04-04 10:40 | 2026-04-07 10:39 |   |   |   |
| T26-03231 | AC-0050 | TL-2192 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-03 14:55 | 2026-04-03 16:14 | 2026-04-03 18:48 | 2026-04-04 15:01 | 2026-04-05 11:34 |   |   |   |
| T26-03232 | AC-0562 | TL-2690 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-03 15:21 | 2026-04-03 16:15 | 2026-04-03 16:54 | 2026-04-04 13:52 | 2026-04-05 13:46 |   |   |   |
| T26-03233 | AC-0412 | TL-2766 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-03 14:33 | 2026-04-03 16:21 | 2026-04-03 18:53 | 2026-04-04 09:53 | 2026-04-04 19:37 |   |   |   |
| T26-03234 | AC-0028 | TL-2004 | Golden Hill Infusion | biologics | I95-S | 2026-04-03 15:55 | 2026-04-03 17:13 | 2026-04-03 19:21 | 2026-04-04 15:00 | 2026-04-07 10:40 |   |   |   |
| T26-03235 | AC-0323 | TL-2666 | Naugatuck Valley Health District | vaccine | CT-2 | 2026-04-06 11:55 | 2026-04-06 12:54 | 2026-04-06 14:25 | 2026-04-07 14:32 | 2026-04-08 12:06 |   |   |   |
| T26-03236 | AC-0376 | TL-2342 | Housatonic Pediatrics Group | vaccine | CT-2 | 2026-04-06 11:46 | 2026-04-06 13:19 | 2026-04-06 15:46 | 2026-04-07 12:29 | 2026-04-08 13:11 |   |   |   |
| T26-03237 | AC-0101 | TL-2690 | Elm City Reagents | lab reagents | I95-N | 2026-04-06 11:22 | 2026-04-06 13:28 | 2026-04-06 15:38 | 2026-04-07 16:46 | 2026-04-11 15:31 |   |   |   |
| T26-03238 | AC-0196 | TL-2702 | Golden Hill Infusion | biologics | I95-S | 2026-04-06 12:17 | 2026-04-06 13:43 | 2026-04-06 15:37 | 2026-04-07 14:23 | 2026-04-11 11:02 |   |   |   |
| T26-03239 | AC-0588 | TL-2468 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-06 12:31 | 2026-04-06 13:46 | 2026-04-06 14:17 | 2026-04-07 10:16 | 2026-04-11 14:26 |   |   |   |
| T26-03240 | AC-0296 | TL-2144 | Elm City Reagents | lab reagents | I95-N | 2026-04-06 13:08 | 2026-04-06 14:10 | 2026-04-06 15:06 | 2026-04-07 13:37 | 2026-04-10 13:23 |   |   |   |
| T26-03241 | AC-0399 | TL-2292 | Housatonic Pediatrics Group | vaccine | CT-2 | 2026-04-06 13:22 | 2026-04-06 14:12 | 2026-04-06 14:58 | 2026-04-07 11:03 | 2026-04-11 08:56 |   |   |   |
| T26-03242 | AC-0302 | TL-2678 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-06 13:20 | 2026-04-06 14:41 | 2026-04-06 15:30 | 2026-04-07 15:20 | 2026-04-10 09:39 |   |   |   |
| T26-03243 | AC-0211 | TL-2634 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-06 14:01 | 2026-04-06 15:01 | 2026-04-06 17:34 | 2026-04-07 14:51 | 2026-04-08 14:55 |   |   |   |
| T26-03244 | AC-0271 | TL-2552 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-06 14:36 | 2026-04-06 15:38 | 2026-04-06 17:46 | 2026-04-07 09:42 | 2026-04-07 19:03 |   |   |   |
| T26-03245 | AC-0423 | TL-2756 | Seaside Veterinary Supply | vet biologics | CT-1 | 2026-04-06 14:38 | 2026-04-06 15:39 | 2026-04-06 16:11 | 2026-04-07 14:47 | 2026-04-08 09:17 |   |   | logger dead on return |
| T26-03246 | AC-0456 | TL-2540 | Park Avenue Specialty Pharmacy | specialty Rx | I95-N | 2026-04-06 14:30 | 2026-04-06 16:15 | 2026-04-06 18:39 | 2026-04-07 13:40 | 2026-04-08 13:48 |   |   |   |

… (993 more rows in the original file)

**Sheet: Columns**

| column | what it is |
|---|---|
| panels\_out | time the gel packs for that tote came out of the freezer (pack bench tablet) |
| pack\_close | lid strapped, payload in (pack bench tablet) |
| door2\_out / door2\_in | Door 2 portal read, ID tag |
| pod | delivery, from the driver's phone (QR on the lid) |
| credit\_usd / credit\_code | from Jacqueline, TEMP / LATE / DAMAGE / SHORT |
| all times | local |
