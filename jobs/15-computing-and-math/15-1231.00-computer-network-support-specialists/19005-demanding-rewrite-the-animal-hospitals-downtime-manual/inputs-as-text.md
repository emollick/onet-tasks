# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Clearfork\_settings\_export\_2026-05-04.json

[Open the file](inputs/Clearfork_settings_export_2026-05-04.json) · JSON data, 9 KB

```
{
  "export": {
    "provider": "Clearfork Voice",
    "account": "Rimrock AEC",
    "generated": "2026-05-04T13:52:07Z",
    "generated_by": "zford@rimrockanimalemergency.com",
    "format": "2.1"
  },
  "numbers": [
    {
      "number": "+16055550100",
      "label": "Main",
      "route": "hours:main"
    },
    {
      "number": "+16055550104",
      "label": "Pharmacy direct",
      "route": "ext:112"
    },
    {
      "number": "+16055550106",
      "label": "East Building direct",
      "route": "ext:401"
    }
  ],
  "hours": {
    "main": {
      "timezone": "America/Denver",
      "day": "06:00-22:00",
      "day_route": "group:frontdesk",
      "night_route": "group:night"
    }
  },
  "groups": [
    {
      "id": "frontdesk",
      "members": [
        "101",
        "102",
        "103",
        "104"
      ],
      "ring": "all",
      "no_answer_after_rings": 6,
      "then": "voicemail:main"
    },
    {
      "id": "night",
      "members": [
        "101",
        "102",
        "205",
        "206"
      ],
      "ring": "all",
      "no_answer_after_rings": 6,
      "then": "voicemail:main"
    },
    {
      "id": "doorbell",
      "members": [
        "101",
        "102",
        "205",
        "206"
      ],
      "ring": "all",
      "no_answer_after_rings": 6,
      "then": "hangup"
    }
  ],
  "unreachable": {
    "applies_when": "all members of the group are unregistered",
    "action": "forward",
    "to": "+16055550187",
    "last_changed": "2022-01-20T17:03:44Z",
    "changed_by": "ahicks@rimrockanimalemergency.com"
  },
  "voicemail": [
    {
      "id": "main",
      "greeting": "after-hours-2025-12.wav",
      "deliver_to": [
        "app"
      ],
      "messages_waiting": 0
    }
  ],
  "app_devices": [
    {
      "label": "Emergency phone",
      "number": "+16055550119",
      "signed_in": true,
      "quick_actions": [
        {
          "label": "Send all calls to this phone",
          "applies_to": [
            "+16055550100",
            "+16055550104",
            "+16055550106"
          ],
          "forward_to": "+16055550119",
          "method": "carrier call",
          "excludes": [
            "internal calls",
            "ext 190"
          ],
          "takes_effect_within_s": 60,
          "turns_off": "manually",
          "max_simultaneous": 1,
          "if_busy": "voicemail:main"
        }
      ]
    }
  ],
  "extensions": [
    {
      "ext": "101",
      "label": "Front desk 1",
      "model": "D20",
      "mac": "00:1B:6C:01:01:C3",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:42:41Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "102",
      "label": "Front desk 2",
      "model": "D20",
      "mac": "00:1B:6C:01:02:CA",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:43:42Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "103",
      "label": "Front desk 3",
      "model": "D20",
      "mac": "00:1B:6C:01:03:D1",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:44:43Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "104",
      "label": "Front desk check-out",
      "model": "D20",
      "mac": "00:1B:6C:01:04:D8",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:45:44Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "110",
      "label": "Manager's office",
      "model": "D20",
      "mac": "00:1B:6C:01:0A:02",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:42:50Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "111",
      "label": "Records office",
      "model": "D20",
      "mac": "00:1B:6C:01:0B:09",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:43:51Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "112",
      "label": "Pharmacy",
      "model": "D20",
      "mac": "00:1B:6C:01:0C:10",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:44:52Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "201",
      "label": "ICU 1",
      "model": "D20",
      "mac": "00:1B:6C:02:01:7F",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:43:21Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "202",
      "label": "ICU 2",
      "model": "D20",
      "mac": "00:1B:6C:02:02:86",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:44:22Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "203",
      "label": "Treatment east wall",
      "model": "D20",
      "mac": "00:1B:6C:02:03:8D",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:45:23Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "204",
      "label": "Treatment west wall",
      "model": "D20",
      "mac": "00:1B:6C:02:04:94",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:46:24Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "205",
      "label": "Treatment station",
      "model": "D20",
      "mac": "00:1B:6C:02:05:9B",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:47:25Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "206",
      "label": "Treatment station",
      "model": "D20",
      "mac": "00:1B:6C:02:06:A2",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:48:26Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "207",
      "label": "Surgery prep",
      "model": "D20",
      "mac": "00:1B:6C:02:07:A9",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:40:27Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "208",
      "label": "Doctors' office",
      "model": "D20",
      "mac": "00:1B:6C:02:08:B0",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:41:28Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "209",
      "label": "Lab",
      "model": "D20",
      "mac": "00:1B:6C:02:09:B7",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:42:29Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "401",
      "label": "East reception",
      "model": "D20",
      "mac": "00:1B:6C:04:01:F7",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:45:41Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "402",
      "label": "CT control",
      "model": "D20",
      "mac": "00:1B:6C:04:02:FE",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:46:42Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "403",
      "label": "X-ray",
      "model": "D20",
      "mac": "00:1B:6C:04:03:05",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:47:43Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "404",
      "label": "Rehab floor",
      "model": "D20",
      "mac": "00:1B:6C:04:04:0C",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:48:44Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "405",
      "label": "Rehab office",
      "model": "D20",
      "mac": "00:1B:6C:04:05:13",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:40:45Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "406",
      "label": "East break room",
      "model": "D20",
      "mac": "00:1B:6C:04:06:1A",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:41:46Z",
      "emergency_location": "2140 COTTONWOOD DRAW RAPID CITY SD 57702",
      "emergency_callback": "+16055550100"
    },
    {
      "ext": "190",
      "label": "Night bell",
      "model": "Door station",
      "mac": "00:1B:6C:01:5A:32",
      "registration_expires_s": 600,
      "last_seen": "2026-05-04T13:44:10Z",
      "emergency_location": null,
      "emergency_callback": null
    }
  ]
}
```

## Contacts\_and\_shifts\_2026-05.xlsx

[Open the file](inputs/Contacts_and_shifts_2026-05.xlsx) · Excel workbook, 8 KB

**Sheet: Contacts**

| Who | Number | When | Notes |
|---|---|---|---|
| Emergency phone (front desk dock) | 605-555-0119 | 24 h | High Plains Cellular. Give this number to clients in downtime |
| Main number | 605-555-0100 | 24 h |   |
| Records fax | 605-555-0108 |   | Voice calls work both ways on this line |
| IT on call | 605-555-0142 | 24 h, answers within 15 min, on site within 45 min | One number, whoever is on call carries it |
| Badlands Fiber support | 800-555-0127 | 24 h | Account BF-220418 |
| Clearfork Voice support | 800-555-0164 | 24 h | Account "Rimrock AEC". They ask for the support PIN (envelope in the lockbox). Can point the main number anywhere we ask |
| Corral support | 800-555-0139 | 6 am to 10 pm Mountain; urgent line option 9 overnight | Hospital code 5571 |
| Tillpoint support | 800-555-0171 | 24 h | Merchant no. ends 8830 |
| Box Elder Valley Electric, outages | 605-555-0176 | 24 h, recorded updates | Account at 2140 Cottonwood Draw |
| Randy Adams, facilities | 605-555-0131 | Days, and nights for power or generator trouble | Generator holds about 30 h of fuel |
| Elizabeth Wang, practice administrator | 605-555-0112 | Call for anything over 1 hour |   |
| Nicole Rios, client services lead | 605-555-0125 | Days |   |
| Kelly Jenkins, pharmacy and inventory | 605-555-0136 | Days, and nights for drug or fridge problems |   |
| Lars Weber, medical director | 605-555-0117 | Days, and nights for medical decisions |   |
| Keisha Marquez, overnight lead technician | 605-555-0149 | Nights | Carrier: Summit Mobile |
| Outside image readers, Northern Veterinary Imaging | 800-555-0183 | 24 h | Will take a call before a study arrives |

**Sheet: Shifts**

| Shift | Hours | Doctors | Technicians | Client service | Shift lead | Front door |
|---|---|---|---|---|---|---|
| Weekday day | 06:00 to 14:00 | 3 | 4 | 5 | Nicole. Elizabeth, Kelly and Randy also in 08:00 to 17:00 | Unlocked |
| Weekday evening | 14:00 to 22:00 | 2 | 3 | 4 | Senior client service rep | Unlocked |
| Overnight, every night | 22:00 to 06:00 | 1 | 1 | 1 | Keisha, or the technician on duty | Locked, night bell |
| Weekend day | 06:00 to 14:00 | 2 | 3 | 3 | Senior client service rep | Unlocked |
| Weekend evening | 14:00 to 22:00 | 2 | 2 | 2 | Senior client service rep | Unlocked |
| 46 on payroll. East Building (rehab, CT, X-ray): staffed 08:00 to 18:00 weekdays. Outside those hours the overnight or evening team walks over for imaging. |   |   |   |   |   |   |

**Sheet: Places**

| Building | Street address | Notes |
|---|---|---|
| Main building | 2140 Cottonwood Draw, Rapid City, SD 57702 | Front door faces the street |
| East Building | 2152 Cottonwood Draw, Rapid City, SD 57702 | Own driveway, about 60 yards east |

## Corral\_help\_60\_downtime.pdf

[Open the file](inputs/Corral_help_60_downtime.pdf) · PDF, 35 KB

```
Corral 11 Help   Topic 60
Page 1
Working without Corral
Corral Practice Software, version 11. Help topic 60, printed from the Help menu 2 April 2026.
60.1 Downtime Report
A printed picture of every inpatient: treatment sheet for the next 24 hours, medicines and doses, last weights, alerts,
owner phone numbers.
1.  Open Corral on any computer that still has it.
2.  Choose Reports > Downtime Report > Print all inpatients.
3.  Pick the printer and choose Print. You can leave it running. Allow about 15 seconds for each patient.
The report needs the Corral server until the last page has been sent. If the server stops partway, the rest does not print.
60.2 Corral Reader
Corral Reader keeps a read-only copy of current inpatients and today's appointments on one laptop. It copies from the
server every 30 minutes while the laptop is on, awake and on your network. If it cannot reach the server it shows the last
copy it has.
The bottom right corner shows Data as of with a date and time. Anything done after that time is not in the copy. Corral
Reader can print to a printer set up on the laptop itself. You cannot write in it.
60.3 Turning the server off and on
Corral keeps its records in a database on your server. The server must close by itself. If it loses power first, the database
may be damaged.
1.  Close Corral on the computers if you can. It is not essential.
2.  Press and let go of the server's power button once. Holding the button cuts the power straight away. Do not hold it.
3.  Wait for the power light to go out.
4.  To start again, press and let go once. Corral opens when the server has finished starting.
A server turned off with its button stays off until someone presses the button again. A server that lost power while
running starts by itself when power returns. After an unclean stop Corral checks the database first. This can take from ten
minutes to several hours, and a damaged database has to be repaired by Corral Support.
60.4 Catching up from paper
1.  Enter one patient at a time, oldest entry first. One person per patient.
2.  For each treatment use Add > Late entry and type the time it was actually given, not the time now.
3.  Enter controlled drugs from the paper drug log. Then compare with the cabinet count.
4.  Write the initials of the person who entered it, and "entered", on the paper page.
5.  Keep the paper. Scan to the patient record once everything is in.
Nobody should chart live in Corral on a patient whose paper has not been entered. Doses charted on paper still show as
due.
60.5 What needs the server
Works without the server
Needs the server
Corral Reader (last copy)
Corral on every PC
Printing from the Corral Reader laptop to its own printer
Corral labels, all shared printers
Image viewing inside Corral
```

## Downtime\_Manual\_v2.3.docx

[Open the file](inputs/Downtime_Manual_v2.3.docx) · Word document, 61 KB

What to do when the network, Corral, phones or power go down. Keep this manual on the S: drive so everyone always has the current copy.

| Version | Date     | Who      | What changed                           |
|---------|----------|----------|----------------------------------------|
| 1.0     | Aug 2017 | A. Hicks | First version                          |
| 2.0     | Nov 2019 | A. Hicks | Corral moved to our own server         |
| 2.2     | May 2021 | A. Hicks | Added East Building                    |
| 2.3     | Mar 2022 | A. Hicks | New Clearfork phones, new battery unit |

#### 1. Who to call

| For              | Call                                             |
|------------------|--------------------------------------------------|
| IT, day or night | Austin Hicks, 605-555-0187                       |
| Internet         | Badlands Fiber, 800-555-0127, account BF-220418  |
| Phones           | Clearfork Voice, 800-555-0164. Support PIN 60913 |
| Corral           | Corral support, 800-555-0139, hospital code 5571 |
| Power            | Box Elder Valley Electric, 605-555-0176          |

You can also email IT or put in a ticket on the help desk page. Include your computer name and IP address (Start \> Run \> cmd \> ipconfig /all).

#### 2. First steps for any problem

Most problems clear up with these steps. Do them in order before calling IT.

**1.** Restart your computer. Ask others to restart theirs.

**2.** If that does not help, go to the network closet (next to Records, door code 4471#) and check the link LEDs on the firewall WAN interface.

**3.** Unplug the blue box. Count to ten. Plug it back in.

**4.** Wait five minutes. If there is still no WAN link, hold the reset pin on the blue box for ten seconds.

**5.** If it is still down, turn off everything in the rack, wait a minute and turn it all on again.

**6.** Call IT.

#### 3. Internet down

Signs: web pages do not load, Corral says "Lost connection to server", email stops.

**1.** Do the first steps in section 2.

**2.** Call Badlands Fiber and give the account number. Ask for an estimated repair time.

**3.** Corral will not work until the internet is back. Use paper treatment sheets.

**4.** Tell everyone by email that the internet is down.

#### 4. Phones down

The phones use the internet. If a phone has dial tone, the phones are working.

**1.** Pick up a phone and listen for dial tone.

**2.** If there is none, restart the phone by unplugging its data cable.

**3.** You do not need to do anything about incoming calls. When our phones are off, Clearfork sends calls to the IT cell automatically, and IT will pass on messages.

#### 5. Power cut

The generator starts by itself in about ten seconds. The network closet is on the generator, with a battery unit to carry it over the gap, so phones, Wi-Fi and Corral stay on for the whole outage.

**1.** Carry on as normal. Front desk computers will be off. Use a computer on a red outlet.

**2.** If the generator does not start, the battery unit keeps the closet going for about 25 minutes. When it gives its long beep, press the round button on the front of the server to shut it down.

**3.** When the power comes back, turn everything on again in any order.

#### 6. Corral down

Signs: "Lost connection to server" but the internet still works.

**1.** Restart your computer.

**2.** Sign out of Windows and sign in again, or try a different computer.

**3.** Open Corral Reader on the downtime laptop. Ask a technician where it is.

**4.** Call Corral support.

#### 7. Taking payments

If the card terminals are down:

**1.** Try the sale anyway. The terminal will save it.

**2.** If the bill is too large for the terminal, run it as two or three smaller sales.

**3.** If the terminal will not take it at all, fill in the card slip in Appendix A. Put the slip in the cash drawer.

**4.** Type the cards in when the terminals are back.

#### 8. Drugs, fridges and doors

**1.** The drug cabinet still opens with your PIN. Write what you take in the paper drug log, two signatures.

**2.** Fridge alarms come by text. No text means the fridges are fine.

**3.** The night buzzer is wired and always works.

#### 9. Emergency calls

Dial 911 from any phone. The operator can see our address.

#### 10. When everything is back

**1.** Restart every computer.

**2.** Sign out of each card terminal and sign back in to refresh it.

**3.** Enter the paper sheets into Corral when you have time.

**4.** Shred the paper.

**5.** Email IT to say what happened.

#### 11. Wi-Fi

| Network     | Password        |
|-------------|-----------------|
| Guest Wi-Fi | pawprints       |
| RAEC-Staff  | Cottonwood!2140 |

#### Appendix A. Card slip

Use when the terminals are down. Keep in the cash drawer until typed in.

| Client name              |     |
|--------------------------|-----|
| Patient                  |     |
| Card number              |     |
| Expires                  |     |
| 3 digit code on the back |     |
| ZIP code                 |     |
| Amount                   |     |
| Signature                |     |

#### Appendix B. Paper treatment sheet

| Patient / cage | Time | Treatment or drug, dose | Given by |
|----------------|------|-------------------------|----------|
|                |      |                         |          |
|                |      |                         |          |
|                |      |                         |          |
|                |      |                         |          |
|                |      |                         |          |
|                |      |                         |          |
|                |      |                         |          |
|                |      |                         |          |
|                |      |                         |          |

## Downtime\_tickets\_2023-2026.csv

[Open the file](inputs/Downtime_tickets_2023-2026.csv) · CSV table, 7 KB

| Ticket | Opened | Type | Reported by | What they said | What staff did first | What it turned out to be | Minutes down | IT notes |
|---|---|---|---|---|---|---|---|---|
| 1220 | 2023-02-11 04:16 | Power | Night desk | Lights blinked, clocks flashing | Nothing | Utility cut | 2 |   |
| 1238 | 2023-03-06 09:12 | Printer | Front desk | Front printer jam | Cleared jam | Paper tray | 15 |   |
| 1250 | 2023-04-03 10:40 | Corral | Nicole Rios | Corral slow after update | Waited | Vendor fixed overnight | 300 |   |
| 1282 | 2023-05-17 14:22 | Internet | Nicole Rios | No internet, phones dead too | Unplugged the blue box, plugged it back in | Firewall had locked up | 8 | Came back after restart |
| 1303 | 2023-06-24 19:31 | Power | Evening desk | Storm, power out | Carried on, red lights on in closet | Utility cut | 62 | Phones and Corral stayed up the whole time |
| 1327 | 2023-07-19 23:05 | Power | Night desk | Quick flicker | Nothing | Utility cut | 1 |   |
| 1340 | 2023-08-02 11:30 | Phones | Kelly Jenkins | Pharmacy phone crackles | Swapped handset | Bad handset | 30 |   |
| 1351 | 2023-09-18 07:00 | Planned | Randy Adams | Remodel: closet moved to new room by Treatment | Planned work | Closet, rack and wiring moved. New electrical panel | 540 | Done over two nights, finished 20 Sep |
| 1362 | 2023-11-08 08:15 | Internet | Front desk | Internet down, phones down | Restarted the blue box | Firewall had locked up | 9 | Came back after restart |
| 1371 | 2023-12-13 06:48 | Power | Night desk | Power off then on | Nothing | Utility cut | 3 |   |
| 1392 | 2024-01-22 13:10 | Sign-in | Front desk | New hire cannot sign in | Called IT | Account not made yet | 45 |   |
| 1418 | 2024-03-12 16:05 | Internet | Nicole Rios | Nothing works at the desk, phones out | Restarted the blue box | Firewall had locked up | 7 | Came back after restart |
| 1436 | 2024-04-30 02:20 | Payments | Night desk | Terminal says update needed | Let it update | Tillpoint update | 12 |   |
| 1470 | 2024-05-09 17:44 | Power | Evening desk | Blip | Nothing | Utility cut | 1 | Treatment PCs restarted themselves |
| 1503 | 2024-06-20 18:57 | Power | Evening desk | Power out, storm | Kept working until everything in the closet went quiet | Utility cut | 88 | Phones lost about 26 min in. Corral check next morning, 2 h |
| 1513 | 2024-08-06 09:33 | Internet | Front desk | Internet and phones gone again | Restarted the blue box | Firewall had locked up | 10 | Third party says unit is failing. Replacement quoted |
| 1529 | 2024-08-21 05:12 | Power | Night desk | Flicker | Nothing | Utility cut | 2 |   |
| 1554 | 2024-09-10 10:05 | Wi-Fi | Keisha Marquez | Tablet drops in ICU | Moved ceiling unit | Coverage | 60 |   |
| 1580 | 2024-10-17 21:00 | Planned | Zachary Ford | New firewall and backup internet fitted | Planned work | Marlin 60 replaced Marlin 40. Backup box added | 75 |   |
| 1600 | 2024-11-04 12:00 | Planned | Zachary Ford | Emergency phone set up at front desk | Planned work | Replaced the old flip phone | 30 |   |
| 1617 | 2024-12-03 03:38 | Power | Night desk | Blink | Nothing | Utility cut | 2 |   |
| 1650 | 2025-01-14 07:20 | Internet | Nicole Rios | Internet is down, Corral down | Rang Badlands, then restarted the blue box twice | Server had stopped after a Windows update. Badlands found no fault | 131 | 95 min before IT was called. Phones went off about 8 min each time the box was restarted |
| 1664 | 2025-02-03 15:15 | Payments | Front desk | Chip reader on Terminal 2 sticky | Cleaned | Dirty reader | 5 |   |
| 1699 | 2025-03-04 01:52 | Power | Night desk | Power out, snow | Waited for the battery to beep like the manual says, then pressed the server button | Utility cut | 47 | Rack went off at 21 min with the server still closing. Corral check 3 h 40 min |
| 1711 | 2025-04-22 11:08 | Internet | Front desk | Terminals say OFFLINE, internet slow | Restarted the blue box | Fiber trouble at Badlands. Was already running on the backup | 64 | Two client calls cut off by the restart. Backup took 12 min to come back after it |
| 1728 | 2025-05-13 09:40 | Scanner | Records | Scan to S: fails | Reset password on scanner | Expired password | 25 |   |
| 1743 | 2025-06-11 16:30 | Corral | Evening desk | Corral frozen at all desks | Restarted the blue box | Corral service hung. IT restarted it from home | 52 | Restart of the box did nothing for Corral and delayed IT getting in |
| 1752 | 2025-07-08 18:12 | Power | Evening desk | Storm, power out | Pressed the server button when the battery screamed | Utility cut | 41 | Rack went off at 20 min, server unclean. Corral up again 19:35 |
| 1787 | 2025-07-08 20:35 | Power | Evening desk | Power out again | Same as before | Utility cut | 73 | Rack gone in about 5 min this time. Server went down hard, database repair 6 h 30 min |
| 1816 | 2025-08-05 06:10 | Internet | Night desk | Web pages not loading, Corral lost connection. PCs all restarted, now nobody can sign in | Restarted all PCs, rang Badlands | Server disk fault | 185 | Phones were fine throughout |
| 1850 | 2025-08-19 13:25 | Payments | Nicole Rios | Two stored card payments never reached the bank | Signed out of Terminal 1 and back in after the internet came back, as per manual | Signing out cleared them. \$1,240 not recovered |   | Clients called back, one paid |
| 1867 | 2025-09-16 10:50 | Internet | Front desk | Website for lab results would not load | Held the reset pin on the blue box for 10 seconds | Lab website was down. Firewall wiped to factory settings | 255 | Rebuilt from backup by IT. Phones, terminals, internet all out until then |
| 1901 | 2025-10-02 04:05 | Power | Night desk | Flicker | Nothing | Utility cut | 1 |   |
| 1918 | 2025-10-21 14:45 | Phones | Front desk | Caller ID wrong | Called Clearfork | Provider change | 90 |   |
| 1933 | 2025-11-19 23:34 | Internet | Jin Espinoza | No internet, phones will not call out. Emergency phone says no data, then SOS only | Borrowed Keisha's cell to ring IT | Fiber cut near Box Elder. High Plains tower was fed by the same fiber | 196 | Desk phones, backup internet and emergency phone all out together |
| 1947 | 2025-11-20 08:30 | Complaint | Elizabeth Wang | Owner with a bloated dog says they rang the bell for ten minutes around 1 am and nobody came | Phoned the owner | Bell tested fine in the morning |   | Dog was seen, did well |
| 1965 | 2025-11-22 10:15 | Phones | Nicole Rios | Hardly any calls today or yesterday | Looked at phones, all fine | Main number was still going to the emergency phone in the dock, set that way early on the 20th once it had signal |   | 33 voicemails |
| 1983 | 2025-12-09 12:20 | Phones | Front desk | New after-hours greeting | Planned work | Uploaded | 10 |   |
| 2012 | 2026-01-08 05:27 | Power | Night desk | Off and on | Nothing | Utility cut | 3 |   |
| 2048 | 2026-01-27 09:10 | Printer | Keisha Marquez | Label printer blank labels | New roll | Wrong labels | 10 |   |
| 2080 | 2026-02-10 17:50 | Payments | Evening desk | Terminals OFFLINE, everything else fine | Restarted the blue box | Tillpoint outage nationwide | 80 | Restart dropped 3 calls, no effect on terminals |
| 2116 | 2026-02-26 20:18 | Power | Evening desk | Ice storm, power out | Called Randy. Waited for long beep, pressed server button | Utility cut | 55 | Rack went off at 19 min. Corral check 2 h 15 min |
| 2152 | 2026-03-18 06:35 | Internet | Front desk | Internet down on every PC | Rang Badlands, held 40 min | Server not answering, needed a restart by IT | 98 | Phones working the whole time, that is how they rang Badlands |
| 2172 | 2026-03-29 21:09 | Power | Evening desk | Blink | Nothing | Utility cut | 2 |   |
| 2183 | 2026-04-14 20:00 | Planned | Zachary Ford | Downtime drill, tests 1 and 2 | Planned work | See drill log |   |   |
| 2219 | 2026-04-15 05:00 | Planned | Zachary Ford | Downtime drill, tests 3 and 4 | Planned work | See drill log |   |   |
| 2247 | 2026-04-28 11:35 | Phones | Nicole Rios | Headset pairing | Paired |   | 10 |   |
| 2266 | 2026-05-01 08:05 | Sign-in | Front desk | Two new client service reps start 1 June | Accounts requested | Open |   |   |

## Drill\_log\_2026-04.xlsx

[Open the file](inputs/Drill_log_2026-04.xlsx) · Excel workbook, 15 KB

**Sheet: Read me**

| Downtime drill, 14 and 15 April 2026 |   |
|---|---|
| Run by | Zachary Ford (ZF) |
| Helpers | Nicole Rios (NR), Jin Espinoza (JE), Keisha Marquez (KM), Randy Adams (RA) |
| How it was done | Four tests. Each one starts at 0:00 when the thing was switched off. Everyone carried a clipboard and a watch; I typed it up afterwards in time order. |
| What we were following | Downtime manual v2.3, from a paper copy, because that is what people would do. |
| Emergency phone | The cell that lives in the dock at the front desk, 605-555-0119. |
| Test 3 and 4 | Quiet nights on purpose. Lars agreed both start times. 12 and 14 inpatients. |
| After test 4 | Ran the Corral database check by hand. Clean, 50 minutes. |
| Not done | Did not test: a second power cut the same night, or the East Building on its own. |
| Where this stands | Raw notes only. I am on leave from 8 May and have not pulled this together or changed anything yet. ZF, 6 May 2026 |

**Sheet: Log**

| No. | Test | Clock | Into test (min:sec) | Where | Who | What we did | What happened |
|---|---|---|---|---|---|---|---|
| 1 | Test 1: fiber unplugged | Tue 14 Apr 20:05:00 | +0:00 | Network closet | ZF | Pulled the fiber lead out of the Badlands box | FIBER light went from green to red |
| 2 | Test 1: fiber unplugged | Tue 14 Apr 20:05:20 | +0:20 | Front desk | NR | Was mid-call on ext 101 with a test caller | Call went silent, then dropped |
| 3 | Test 1: fiber unplugged | Tue 14 Apr 20:05:40 | +0:40 | Front desk | NR | Watched the two counter terminals | Both put up a grey OFFLINE bar across the top |
| 4 | Test 1: fiber unplugged | Tue 14 Apr 20:05:45 | +0:45 | Network closet | ZF | Watched the backup box | BACKUP light went from white to amber |
| 5 | Test 1: fiber unplugged | Tue 14 Apr 20:06:10 | +1:10 | Front desk | NR | Refreshed the weather page on FD-PC1 | Loaded, a bit slow |
| 6 | Test 1: fiber unplugged | Tue 14 Apr 20:06:20 | +1:20 | Front desk | NR | Opened a patient in Corral | Normal, never blinked |
| 7 | Test 1: fiber unplugged | Tue 14 Apr 20:06:40 | +1:40 | Front desk | NR | Called Zachary's cell from ext 101 | Rang, clear both ways |
| 8 | Test 1: fiber unplugged | Tue 14 Apr 20:07:10 | +2:10 | Parking lot | ZF | Called the main number from my cell | Front desk phones rang as usual |
| 9 | Test 1: fiber unplugged | Tue 14 Apr 20:08:00 | +3:00 | Treatment | KM | Called ext 101 from ext 205 | Fine |
| 10 | Test 1: fiber unplugged | Tue 14 Apr 20:09:00 | +4:00 | Treatment | KM | Corral, treatment sheet for cage 6 | Fine, could chart |
| 11 | Test 1: fiber unplugged | Tue 14 Apr 20:10:00 | +5:00 | Front door | JE | Pressed the night bell | Rang at the desk and on 205/206, Keisha let me in |
| 12 | Test 1: fiber unplugged | Tue 14 Apr 20:11:00 | +6:00 | Front desk | NR | Looked at the terminals again | Both still say OFFLINE even though web pages load |
| 13 | Test 1: fiber unplugged | Tue 14 Apr 20:11:30 | +6:30 | Front desk | NR | Terminal 1: Menu &gt; Connection &gt; Go online | Bar cleared in about 5 seconds. \$1.00 test sale approved |
| 14 | Test 1: fiber unplugged | Tue 14 Apr 20:14:00 | +9:00 | Lab | ZF | Held the vaccine fridge probe in my hand until it alarmed | Text alert reached the emergency phone in under a minute |
| 15 | Test 1: fiber unplugged | Tue 14 Apr 20:16:00 | +11:00 | Front desk | NR | Terminal 2, not touched since the start | Bar cleared on its own |
| 16 | Test 1: fiber unplugged | Tue 14 Apr 20:17:00 | +12:00 | Front desk | ZF | Speed test on FD-PC1, nothing else going on | 16.2 Mbps down, 1.9 Mbps up. (Fiber normally gives 300 / 300) |
| 17 | Test 1: fiber unplugged | Tue 14 Apr 20:20:00 | +15:00 | East Building | ZF | Sent a full test CT study (612 MB) to the outside readers | Progress bar moving slowly |
| 18 | Test 1: fiber unplugged | Tue 14 Apr 20:21:00 | +16:00 | Front desk | NR | Called Jin's cell from ext 101 | Jin could hear about every third word. I could hear him fine |
| 19 | Test 1: fiber unplugged | Tue 14 Apr 20:22:00 | +17:00 | Front desk | NR | Second call at the same time, ext 102 | Both callers said we were breaking up |
| 20 | Test 1: fiber unplugged | Tue 14 Apr 20:23:00 | +18:00 | East Building | ZF | Checked the CT send, then cancelled it | 7% after 3 minutes |
| 21 | Test 1: fiber unplugged | Tue 14 Apr 20:24:30 | +19:30 | Front desk | NR | Called Jin's cell again | Clear |
| 22 | Test 1: fiber unplugged | Tue 14 Apr 20:27:00 | +22:00 | East Building | ZF | Sent a 3-view X-ray set (28 MB) to the outside readers | Finished in 2 min 5 s |
| 23 | Test 1: fiber unplugged | Tue 14 Apr 20:28:00 | +23:00 | Front desk | NR | On a call while the X-rays were going | Little choppy, got better |
| 24 | Test 1: fiber unplugged | Tue 14 Apr 20:32:00 | +27:00 | Front desk | NR | Three calls at once, nothing being sent | All clear |
| 25 | Test 1: fiber unplugged | Tue 14 Apr 20:36:00 | +31:00 | Treatment | KM | Corral label printer | Fine |
| 26 | Test 1: fiber unplugged | Tue 14 Apr 20:40:00 | +35:00 | Network closet | ZF | Plugged the fiber lead back in | FIBER light green after 40 s. BACKUP light stayed amber |
| 27 | Test 1: fiber unplugged | Tue 14 Apr 20:49:00 | +44:00 | Front desk | NR | On a call with Jin's cell | Clear |
| 28 | Test 1: fiber unplugged | Tue 14 Apr 20:50:10 | +45:10 | Front desk | NR | Same call | Dropped |
| 29 | Test 1: fiber unplugged | Tue 14 Apr 20:50:30 | +45:30 | Network closet | ZF | Watched the backup box | BACKUP light back to white |
| 30 | Test 1: fiber unplugged | Tue 14 Apr 20:53:00 | +48:00 | Front desk | NR | Both terminals, web, phones | All normal |
| 31 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:10:00 | +0:00 | Network closet | ZF | Pulled the fiber lead, then the power lead on the backup box | FIBER red, BACKUP off |
| 32 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:10:15 | +0:15 | Front desk | NR | Mid-call on ext 101 | Dropped |
| 33 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:10:50 | +0:50 | Front desk | NR | Watched the terminals | Both OFFLINE |
| 34 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:11:00 | +1:00 | Front desk | NR | Picked up ext 101 | Dial tone, screen looks normal. Dialed Zachary's cell: 20 seconds of nothing, then "Call failed" |
| 35 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:11:30 | +1:30 | Parking lot | ZF | Called the main number from my cell | Six rings, then our after-hours voicemail greeting. Nobody inside heard it ring |
| 36 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:12:00 | +2:00 | Front desk | NR | Web page on FD-PC1 | No page |
| 37 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:12:20 | +2:20 | Front desk | NR | Corral on FD-PC1: opened a patient, saved a note | Normal |
| 38 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:14:00 | +4:00 | Treatment | KM | Picked up ext 205 | Dial tone, screen normal |
| 39 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:15:00 | +5:00 | Front door | JE | Pressed the night bell, twice | Button lit up. Stood there. Nobody came |
| 40 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:16:00 | +6:00 | Treatment | KM | Asked if the bell rang back here | No |
| 41 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:17:00 | +7:00 | Parking lot | ZF | Called the main number again | Same as before, voicemail |
| 42 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:19:40 | +9:40 | Front desk | NR | Ext 101 screen | Changed to "No service" |
| 43 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:20:20 | +10:20 | Treatment | KM | Ext 205 screen | "No service" |
| 44 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:20:30 | +10:30 | Parking lot | ZF | Called the main number from my cell | Different this time, a recording: "The number you have dialed is not in service" |
| 45 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:22:00 | +12:00 | Front desk | JE | Took the emergency phone out of its dock | 41% battery |
| 46 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:22:20 | +12:20 | Front desk | JE | Emergency phone: opened the Clearfork app &gt; Phones &gt; slid "Send all calls to this phone" to on | Slider green, banner says "Calls are coming to this phone" |
| 47 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:23:30 | +13:30 | Parking lot | ZF | Called the main number from my cell | Emergency phone rang, Jin answered |
| 48 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:25:00 | +15:00 | Parking lot | ZF, RA | Two of us called the main number at once | First got Jin. Second rang five times, then voicemail |
| 49 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:26:00 | +16:00 | Front desk | JE | Looked for the voicemail | It is in the Clearfork app under Messages, playable |
| 50 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:27:00 | +17:00 | Front desk | JE | Called Badlands support from the emergency phone | Got through to the menu, hung up |
| 51 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:28:00 | +18:00 | Front desk | NR | Terminal 1, \$1.00 test sale with chip | "Stored. Not yet approved." Counter at bottom: Stored 1 |
| 52 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:30:00 | +20:00 | Front desk | NR | Terminal 1, \$900.00 test sale | "Over offline limit", would not take it |
| 53 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:32:00 | +22:00 | Lab | ZF | Held the vaccine fridge probe again, 6 minutes | No text arrived |
| 54 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:34:00 | +24:00 | Pharmacy | KM | Drug cabinet, my PIN | Opened. Screen says "Working offline" |
| 55 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:36:00 | +26:00 | Records | ZF | Picked up the handset on the fax machine | Dial tone. Called my cell, fine |
| 56 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:37:00 | +27:00 | Front desk | ZF | Joined my cell to Guest Wi-Fi | Joins, no internet |
| 57 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:40:00 | +30:00 | Network closet | ZF | Plugged both back in | FIBER green, BACKUP white inside 2 minutes |
| 58 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:43:00 | +33:00 | Front desk | NR | Ext 101: called Zachary's cell | Fine |
| 59 | Test 2: fiber and backup both unplugged | Tue 14 Apr 21:44:00 | +34:00 | Parking lot | ZF | Called the main number from my cell | Emergency phone rang, desk phones did not |

… (66 more rows in the original file)

## Equipment\_list.xlsx

[Open the file](inputs/Equipment_list.xlsx) · Excel workbook, 11 KB

**Sheet: Equipment**

| Rimrock Animal Emergency Center: equipment list |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Kept by IT. Last walked 30 April 2026 (ZF). "Red outlet" = on the generator. "From switch" = powered through the data cable. Watts are measured where shown, per unit. |   |   |   |   |   |   |   |   |   |
| Tag | Item | Make and model | Location | Connected to | Power | Address from | Installed | Watts | Notes |
| NET-01 | Badlands Fiber box | Badlands ONT-1G | Network closet | Fiber from street | Battery unit A |   | 2023-09-19 | 10 | Light: FIBER |
| NET-02 | Firewall (the "blue box") | Marlin 60 | Network closet | NET-01, NET-03 | Battery unit A |   | 2024-10-17 | 28 | Replaced the 2017 Marlin 40. Same blue case. Gives out addresses to phones, terminals, Guest Wi-Fi |
| NET-03 | Backup internet box | Kestrel 5G gateway | Network closet | Firewall, second internet port | Battery unit A |   | 2024-10-17 | 12 | High Plains Cellular data plan, 50 GB/month. Light: BACKUP. White = standing by, amber = in use |
| NET-04 | Main switch (SW-A) | Arden 48-port PoE | Network closet | Firewall | Battery unit A |   | 2023-09-19 | 60 | Powers main building phones, Wi-Fi, cameras, night bell through the data cable. Own load only; devices listed separately |
| NET-05 | East Building switch (SW-B) | Arden 24-port PoE | East Building, rear cupboard | SW-A by buried fiber | Battery unit B |   | 2021-05-04 | 41 |   |
| NET-06 | Battery unit A | Voltera SL-1500 with one XB pack | Network closet | Circuit N-14 | Normal outlet |   | 2022-03-08 |   | Batteries original. Data lead to server not fitted |
| NET-07 | Battery unit B | Voltera SL-600 | East Building, rear cupboard | Circuit E-3 | Normal outlet |   | 2018-08-21 |   |   |
| SRV-01 | Server (RAEC-SRV1) | Dunmore T440 | Network closet | SW-A port 1 | Battery unit A | Fixed | 2022-06-14 | 260 | Corral, S: drive, printing, Windows sign-in, DNS and DHCP for staff PCs |
| SRV-02 | Camera recorder | Optiview 16 | Network closet | SW-A port 3 | Battery unit A | Fixed | 2023-09-20 | 65 |   |
| SRV-03 | Closet screen and keyboard | Generic 19" | Network closet | SRV-01 | Battery unit A |   | 2019-02-11 | 15 |   |
| PH-101 | Desk phone, ext 101 | Clearfork D20 | Front desk 1 | SW-A port 5 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-102 | Desk phone, ext 102 | Clearfork D20 | Front desk 2 | SW-A port 6 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-103 | Desk phone, ext 103 | Clearfork D20 | Front desk 3 | SW-A port 7 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-104 | Desk phone, ext 104 | Clearfork D20 | Front desk check-out | SW-A port 8 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-110 | Desk phone, ext 110 | Clearfork D20 | Manager's office | SW-A port 9 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-111 | Desk phone, ext 111 | Clearfork D20 | Records office | SW-A port 10 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-112 | Desk phone, ext 112 | Clearfork D20 | Pharmacy | SW-A port 11 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-201 | Desk phone, ext 201 | Clearfork D20 | ICU 1 | SW-A port 12 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-202 | Desk phone, ext 202 | Clearfork D20 | ICU 2 | SW-A port 13 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-203 | Desk phone, ext 203 | Clearfork D20 | Treatment east wall | SW-A port 14 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-204 | Desk phone, ext 204 | Clearfork D20 | Treatment west wall | SW-A port 15 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-205 | Desk phone, ext 205 | Clearfork D20 | Treatment station | SW-A port 16 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-206 | Desk phone, ext 206 | Clearfork D20 | Treatment station | SW-A port 17 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-207 | Desk phone, ext 207 | Clearfork D20 | Surgery prep | SW-A port 18 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-208 | Desk phone, ext 208 | Clearfork D20 | Doctors' office | SW-A port 19 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-209 | Desk phone, ext 209 | Clearfork D20 | Lab | SW-A port 20 | From switch | Firewall | 2022-01-18 | 5 |   |
| PH-401 | Desk phone, ext 401 | Clearfork D20 | East reception | SW-B port 3 | From switch | Firewall | 2021-05-06 | 5 |   |
| PH-402 | Desk phone, ext 402 | Clearfork D20 | CT control | SW-B port 4 | From switch | Firewall | 2021-05-06 | 5 |   |
| PH-403 | Desk phone, ext 403 | Clearfork D20 | X-ray | SW-B port 5 | From switch | Firewall | 2021-05-06 | 5 |   |
| PH-404 | Desk phone, ext 404 | Clearfork D20 | Rehab floor | SW-B port 6 | From switch | Firewall | 2021-05-06 | 5 |   |
| PH-405 | Desk phone, ext 405 | Clearfork D20 | Rehab office | SW-B port 7 | From switch | Firewall | 2021-05-06 | 5 |   |
| PH-406 | Desk phone, ext 406 | Clearfork D20 | East break room | SW-B port 8 | From switch | Firewall | 2021-05-06 | 5 |   |
| PH-190 | Night bell, front door | Clearfork door station | Front door | SW-A port 22 | From switch | Firewall | 2023-10-02 | 6 | Rings exts 101, 102, 205, 206. Replaced the old wired buzzer at the remodel |
| AP-1 | Wi-Fi ceiling unit | Arden W6 | Front lobby | SW-A port 25 | From switch | Firewall | 2023-09-21 | 12 |   |
| AP-2 | Wi-Fi ceiling unit | Arden W6 | Treatment | SW-A port 26 | From switch | Firewall | 2023-09-21 | 12 |   |
| AP-3 | Wi-Fi ceiling unit | Arden W6 | ICU | SW-A port 27 | From switch | Firewall | 2023-09-21 | 12 |   |
| AP-4 | Wi-Fi ceiling unit | Arden W6 | Pharmacy hallway | SW-A port 28 | From switch | Firewall | 2023-09-21 | 12 |   |
| AP-5 | Wi-Fi ceiling unit | Arden W6 | East Building rehab | SW-B port 12 | From switch | Firewall | 2023-09-21 | 12 |   |
| AP-6 | Wi-Fi ceiling unit | Arden W6 | East Building imaging | SW-B port 13 | From switch | Firewall | 2023-09-21 | 12 |   |
| CAM-1 | Camera | Optiview dome | Front door | SW-A port 31 | From switch | Fixed | 2023-09-22 | 7 |   |
| CAM-2 | Camera | Optiview dome | Lobby | SW-A port 32 | From switch | Fixed | 2023-09-22 | 7 |   |
| CAM-3 | Camera | Optiview dome | Pharmacy | SW-A port 33 | From switch | Fixed | 2023-09-22 | 7 |   |
| CAM-4 | Camera | Optiview dome | Treatment | SW-A port 34 | From switch | Fixed | 2023-09-22 | 7 |   |
| CAM-5 | Camera | Optiview dome | ICU | SW-A port 35 | From switch | Fixed | 2023-09-22 | 7 |   |
| CAM-6 | Camera | Optiview dome | Rear door | SW-A port 36 | From switch | Fixed | 2023-09-22 | 7 |   |
| CAM-7 | Camera | Optiview dome | Ambulance bay | SW-A port 37 | From switch | Fixed | 2023-09-22 | 7 |   |
| CAM-8 | Camera | Optiview dome | Parking lot | SW-A port 38 | From switch | Fixed | 2023-09-22 | 7 |   |
| FD-PC1 | Staff PC | Dunmore 3000 | Front desk 1 | SW-A wall port | Normal outlet | Server | 2022-03-04 |   |   |
| FD-PC2 | Staff PC | Dunmore 3000 | Front desk 2 | SW-A wall port | Normal outlet | Server | 2023-04-05 |   |   |
| FD-PC3 | Staff PC | Dunmore 3000 | Check-out | SW-A wall port | Normal outlet | Server | 2024-05-06 |   |   |
| MG-PC1 | Staff PC | Dunmore 3000 | Manager's office | SW-A wall port | Normal outlet | Server | 2025-06-07 |   |   |
| RC-PC1 | Staff PC | Dunmore 3000 | Records office | SW-A wall port | Normal outlet | Server | 2022-07-08 |   |   |
| PH-PC1 | Staff PC | Dunmore 3000 | Pharmacy | SW-A wall port | Red outlet | Server | 2023-08-09 |   |   |
| TR-PC1 | Staff PC | Dunmore 3000 | Treatment station | SW-A wall port | Red outlet | Server | 2024-03-10 |   |   |
| TR-PC2 | Staff PC | Dunmore 3000 | Treatment station | SW-A wall port | Red outlet | Server | 2025-04-11 |   |   |
| TR-PC3 | Staff PC | Dunmore 3000 | ICU | SW-A wall port | Red outlet | Server | 2022-05-12 |   |   |
| DR-PC1 | Staff PC | Dunmore 3000 | Doctors' office | SW-A wall port | Normal outlet | Server | 2023-06-13 |   |   |

… (21 more rows in the original file)

## Fwd\_What\_do\_you\_need\_from\_the\_downtime\_book.eml

[Open the file](inputs/Fwd_What_do_you_need_from_the_downtime_book.eml) · email, 5 KB

```
From: Elizabeth Wang <ewang@rimrockanimalemergency.com>
To: IT Help Desk <helpdesk@rimrockanimalemergency.com>
Date: Mon, 11 May 2026 16:48:12 -0600
Subject: Fwd: What do you need from the downtime book?

Here is everything people sent back, pasted in one place so you don't have to chase it. Thank you for taking this on.

Elizabeth


---------- My question, Tuesday 5 May ----------
To: Nicole Rios, Lars Weber, Keisha Marquez, Kelly Jenkins, Randy Adams, Jin Espinoza

Hi all. Zachary's drill showed the downtime book needs redoing before storm season gets going. What do you each need it to do for your people? Short answers are fine.


---------- Nicole Rios, Tuesday 5 May 11:12 ----------
Big type. Please, no computer words. My people don't know what a firewall is and neither do I.

Please keep "unplug the blue box and plug it back in" as step one. I have been here nine years and that is the thing that brings us back. People like having something they can do, and it's quicker than waiting on a call back.

The card will be taped to the counter next to Terminal 1, so clients can read it too. Bear that in mind.

Also they need to know what to say to a client on the phone or standing in front of them, in actual words. And money. Our average deposit is a bit over $1,100 and that is when it gets tense.


---------- Elizabeth Wang, Tuesday 5 May 11:40 ----------
On money, so it's written down somewhere: we never hold up an emergency because we can't take a card. If the terminal can't take it, get the estimate signed and a good phone number, and we collect when we're back up. I'll stand behind anyone who does that.


---------- Lars Weber, Tuesday 5 May 19:27 ----------
Two things.

When the power goes, my doctors and technicians are checking oxygen, pumps and anesthesia. For the first five minutes do not give them any job in this book. Not "if they have a moment". None. After five minutes I can usually spare a technician for something short, but the doctor stays with patients.

Second, I will not sign anything that tells us we can't send a CT out for a stat read because the internet is limping. Maybe two or three a week are like that. Most X-rays can wait an hour; a CT on a bleeding spleen can't. The doctor on duty decides. Tell us how to do it, not whether.

Also, treatments come off the printed report. Nobody works from memory.


---------- Keisha Marquez, Wednesday 6 May 05:51 ----------
Nights is three of us. The doctor, me and Jin. Whatever you write has to work with that, because the day version with six people reading it out loud to each other is not us.

Front door is locked from ten. People ring the night bell and we hear it on the phones in back. Jin is often back here helping me lift, so that is the only way we know someone's there.

We do use the East Building at night for CT and X-ray. One of us walks over, usually me.


---------- Jin Espinoza, Wednesday 6 May 06:02 ----------
What Keisha said. I'm fine with the closet, Zachary showed me the server button. It would help to know what I'm meant to do first, because in the drill I had three people telling me three things.


---------- Kelly Jenkins, Wednesday 6 May 10:15 ----------
Drug log: the paper log is in the red binder on the cabinet. Two signatures, every time, same as usual. I do the count afterwards.

Fridges: if we aren't getting texts, or a fridge has no power, someone reads the fridge thermometer and writes it on the door sheet every 30 minutes. It should be between 36 and 46 F. A fridge with no power for 30 minutes, move what's in it to the one that's running. Keep the door shut otherwise. If anything goes over 46, put it to one side, don't throw it out, and call me.


---------- Randy Adams, Thursday 7 May 07:33 ----------
Generator does the red outlets, the oxygen, emergency lights and the ICU heat and air. It does not do the front desk, the lab, the East Building or the network closet. The closet came off it when we moved it in the remodel. I asked about putting it back and the electrician says the generator panel is full until someone does a load study, so please don't have people running cords to red outlets. Fire inspector wrote us up for that last year too.

Closet key is in the lockbox inside Treatment, by the closet door. Shift leads and Jin have the code. The old keypad code is dead.

When the power comes back, it often drops again. Give it ten minutes before you trust it.


---------- Elizabeth Wang, Friday 8 May 14:20 ----------
Thanks everyone. Zachary has started his leave, so this goes to the help desk on Tuesday.
```

## Rack\_front.png

[Open the file](inputs/Rack_front.png) · picture, 147 KB

Picture, 1556 x 1362 pixels (147 KB).

## Site\_plan\_and\_rack.pdf

[Open the file](inputs/Site_plan_and_rack.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
Rimrock Animal Emergency Center: site plan
Not to scale. After the September 2023 remodel. Drawn by R. Adams, checked 30 April 2026.
Surgery prep
ICU
Doctors' office
Lab
Treatment
Network closet
Pharmacy
Lobby and front desk
Exam rooms
Records office
Manager's office
Electrical,
staff break
Hallway
Front door, night bell at right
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
East Building
2152 Cottonwood Draw
Rehab
CT
X-ray
11
60 yards
Main building, 2140 Cottonwood Draw
Key
1  Emergency phone dock
2  Treatment printer
3  Downtime laptop shelf
4  Key lockbox (closet key)
5  Rack
6  Fax machine with handset
7  Card terminals
8  Drug cabinet, pharmacy fridge
9  Vaccine fridge
10  Main electrical panel
11  East Building cupboard (SW-B)
Red outlet (generator)
Walking times: front desk to Treatment 20 s; Treatment to network closet 15 s; front desk to Records 20 s; main to East Building 2 min.

--- page 2 of 2 ---
Network closet: front of the rack
Lights as they look on a normal day. Labels are the printed tape on each unit.
FIBER BOX
FIBER
Badlands Fiber box
FIBER light: green = good, red = lost
BACKUP INTERNET
BACKUP
Backup internet box
BACKUP light: white = standing by,
amber = in use, off = no power
FIREWALL
reset
Firewall, the "blue box"
Small hole at right: factory reset
SW-A
Main switch
Phones, Wi-Fi, cameras, PCs
CAMERAS
Camera recorder
SERVER
POWER
Server power light
On, blinking (starting or stopping), off
Server button, round
BATTERY UNIT A
LOAD 640 W
BATTERY 100%
Battery unit A
Screen shows load and battery level
```

## Tillpoint\_offline\_payments\_4417.pdf

[Open the file](inputs/Tillpoint_offline_payments_4417.pdf) · PDF, 35 KB

```
Tillpoint Merchant Help   Article 4417
Page 1
Taking cards when you are offline
Tillpoint C5 and M2. Merchant help article 4417, updated January 2026. Settings shown are for merchant ending 8830.
How it works
When a terminal cannot reach Tillpoint it shows a grey OFFLINE bar. You can keep taking chip and tap cards. Each sale is
kept in the terminal and the screen reads Stored. Not yet approved. The number at the bottom shows how many are
stored.
The terminal sends stored sales when it is back online. That is when the bank says yes or no. If the bank says no, or the
card was stolen or empty, you are not paid and Tillpoint cannot recover the money.
Your limits
Setting
Limit
One offline sale
$750.00
All stored sales on one terminal
$4,000.00
Time to get back online
48 hours from the first stored sale. After that stored sales are dropped
Cards accepted
Chip and tap. No swipe, no typed numbers, no debit with PIN
Refunds
Not while offline
Splitting one bill into several offline sales to stay under the limit is not allowed. The cardholder's bank can reverse all of
them.
Going back online
Most terminals go back by themselves within 15 minutes of the internet returning. To go sooner, tap Menu > Connection
> Go online.
1.  Check the OFFLINE bar has gone.
2.  Wait for Stored to count down to 0. Allow about a minute for ten sales.
3.  Open Menu > Reports > Sent later. Call any customer whose sale says Declined.
What clears stored sales
Action
Stored sales
Power cut, flat battery or unplugging
Kept
Turning off and on
Kept
Signing out
Cleared
Menu > Reset terminal
Cleared
Software update
Update waits until Stored is 0
We cannot bring back sales once they are cleared.
M2 portable
Battery lasts about 8 hours. The M2 works anywhere your Wi-Fi reaches, and takes offline sales when it does not.
```

## Voltera\_SL-1500\_sheet2.pdf

[Open the file](inputs/Voltera_SL-1500_sheet2.pdf) · PDF, 47 KB

```
Voltera Power   88-2041-F   Sheet 2 of 3
Page 1
Voltera SL-1500 with XB battery pack
Owner's reference, sheet 2 of 3. Part 88-2041 rev F.
Running time on battery
Typical minutes with new, fully charged batteries at 77 F (25 C). One SL-1500 and one XB pack.
Load (watts)
Minutes
100
150
200
88
300
60
400
43
500
33
600
26
700
22
800
18
900
15
1000 (maximum)
12
The "minutes left" figure on the screen is worked out from this table and the present load. Running time
falls as batteries age and in warm rooms. Expected battery life is 3 to 5 years.
Sounds
You hear
It means
4 beeps, then about 30 seconds quiet, repeating
Running on battery
Steady tone
Battery is low. Output will stop soon
1 beep every 5 seconds
Needs a new battery
Silence, screen lit
Running on building power
Recharging
After a full discharge
Battery level
1 hour
about 15%
3 hours
about 45%
6 hours
about 80%
8 hours
about 90%
24 hours
100%
The unit turns its outlets on again by itself when building power returns, at any battery level.
Automatic shutdown of computers
Fit data lead 88-0031 between the unit and the computer and install Voltera Agent. Without both, the unit
cannot tell the computer to close.
Front button
Press briefly to silence the beeps. Holding it for 4 seconds turns the outlets off.
Do not
Do not plug a power strip, heater or laser printer into the unit. Do not plug the unit into an extension cord.
```
