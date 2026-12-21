# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Email\_Alexander\_SCADA\_2026-10-08.eml

[Open the file](inputs/Email_Alexander_SCADA_2026-10-08.eml) · email, 2 KB

```
From: Christian Alexander <calexander@bayouridgecontrols.example>
To: Roger Little <rlittle@ridgeanddelta.example>
Cc: Lawrence Mendez <lmendez@otterslough-pwa.example>
Date: Thu, 08 Oct 2026 09:47:05 -0500
Subject: RE: OSPWA - what security can and can't hook to on SCADA

Hi Roger,

Went through the panels with Lawrence on Tuesday. Here is where we land.

SPARE DISCRETE INPUTS (24 VDC, we supply the wetting voltage)

  Site   PLC cabinet        Spare DI   What Lawrence wants to see
  PL     PL-02 control rm   5          1 intrusion
                                       2 security system trouble
                                       3 either chlorine door open
  BS     BS-02 elec rm      2          1 intrusion
                                       2 security system trouble
  W5     W5-01 well house   3          1 intrusion
                                       2 security system trouble
  T1     pedestal RTU       1          1 intrusion or trouble, combined
  T2     RTU on pole        1          1 intrusion or trouble, combined
  OF     no PLC             -          nothing

That is 9 signals all together.

Ground rules, please pass along to whoever bids:

- Dry contacts only, isolated, closed when normal, open on alarm or loss of
  power. Hold the change at least 5 seconds so the poll catches it.
- No network connection of any kind between security and SCADA. Separate
  switches, separate firewall port at the plant. Security does not go on the
  SCADA workstation.
- No security traffic on the 900 MHz SCADA radios. They run 115 kbps on a
  good day.
- At Tank 2 the solar panel and battery are sized for the RTU and radio and
  nothing else. Security brings its own.
- Security contractor runs the pair to our terminal strip, labels it and
  stops. Bayou Ridge lands the wires and does the programming under our
  service agreement with OSPWA, so there is no charge to the bidder. I need
  10 working days' notice per site.

Operators already get SCADA alarms by text. These 9 are a back-up to the
security system's own alarm, not a substitute.

Thanks,
Christian

Christian Alexander
Bayou Ridge Controls, Paragould
```

## Email\_Washington\_2026-10-14.eml

[Open the file](inputs/Email_Washington_2026-10-14.eml) · email, 2 KB

```
From: Kenneth Washington <kwashington@otterslough-pwa.example>
To: Roger Little <rlittle@ridgeanddelta.example>
Cc: Jeanette Cunningham <jcunningham@otterslough-pwa.example>
Date: Wed, 14 Oct 2026 16:22:41 -0500
Subject: Changes to the security notes after board meeting

Roger,

Took your 9/29 notes to the board last night. They are good with all of it
except these, so please use these in place of what the notes say.

1. Video. Sharon asked for 45 days in place of 30, every site. Payment
   disputes usually come in with the next bill and 30 days is gone by then.

2. Duress. Add a fourth button at Jeanette's desk in the back office. Same
   as the other three.

3. Warranty stays at two years, but start it at final acceptance, after the
   30 days of running, not when they finish the install.

Some things Lawrence and I have nailed down since:

- Our own crew is fixing the plant fence. The electric co-op is putting in
  the new yard lights at PL and W5 and a solar light at T2, done by the
  middle of January. Neither one is in this bid.
- Office internet and plant fiber are ours and we will keep paying for them.
  Cellular at the other four is on the contractor to furnish, with the
  monthly cost shown.
- The office alarm company is paid through June 30, 2027, so there is room
  to overlap.
- Working hours for the contractor at the office are 7:30 to 5:00, Monday
  to Friday. Noisy work after 4:30 or by arrangement. Plant is 7:00 to 5:00
  any weekday.

Looking forward to the 29th. Lawrence is bringing coffee.

Kenneth
```

## OSPWA\_2026-03\_Advertisement\_for\_Bids.pdf

[Open the file](inputs/OSPWA_2026-03_Advertisement_for_Bids.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
OSPWA 2026-03  Advertisement for Bids  Page 1
ADVERTISEMENT FOR BIDS
Otter Slough Public Water Authority
Site Security Improvements, OSPWA Project No. 2026-03
1. Receipt of bids
Sealed bids will be received by Otter Slough Public Water Authority (the Owner) at 118 Cobb Street, Lake
City, Arkansas, until 2:00 pm, Thursday, November 19, 2026, then opened and read aloud.
2. Work
Furnish, install, program, test and warrant an integrated access control, video surveillance and alarm system
at the Owner's facilities in eastern Craighead County. Base Bid: Treatment Plant and Business Office.
Additive Alternate No. 1: Booster Station and Well 5. Additive Alternate No. 2: Elevated Tank 1 and
Ground Storage Tank 2. Alternates will be accepted in numerical order only. The low bid will be determined
on the Base Bid plus the alternates accepted.
3. Basis of bidding
The work is bid on performance criteria. The Pre-Bid Security Criteria Outline will be given out at the
pre-bid meeting and becomes part of the Bidding Documents. The successful bidder prepares shop drawings
for the Owner's review before ordering equipment.
4. Mandatory pre-bid meeting and site walk
10:00 am, Thursday, October 29, 2026, Treatment Plant, 2140 County Road 333. Bids will be accepted
only from firms that sign in. The walk follows the meeting in this order: Treatment Plant, Well 5, Booster
Station, Tank 2, Tank 1, Business Office. Wear closed-toe shoes; vehicles with clearance are advised for
Well 5.
5. Questions
Written questions to Ridge & Delta Utility Services, bids@ridgeanddelta.example, until 5:00 pm, Thursday,
November 5, 2026. Cite the criterion number. Answers are by addendum only, the last to be issued no later
than Thursday, November 12, 2026.
6. Licenses
Bidders must hold a current Arkansas contractor's license with a classification covering the work, and the
alarm systems company license required by the State of Arkansas. Electrical work over 50 volts is to be
done by an Arkansas-licensed electrical contractor.
7. Bonds
Bid security of 5 percent of the Base Bid plus all alternates. Performance and payment bonds of 100 percent
of the contract amount.
8. Funding conditions
The project is funded in part by a federally assisted Drinking Water State Revolving Fund loan. The
following apply to the Base Bid and all alternates:
(a) Davis-Bacon wage rates. The wage decision is bound in the Bidding Documents.
(b) American Iron and Steel, and Build America, Buy America. Certifications are due with submittals.
(c) 2 CFR 200.216, prohibition on certain telecommunications and video surveillance equipment and
services. A signed certification is due with the bid.
(d) Debarment and suspension certification, due with the bid.

--- page 2 of 2 ---
OSPWA 2026-03  Advertisement for Bids  Page 2
9. Time
Substantial completion within 120 calendar days of Notice to Proceed, expected the week of January 11,
2027.
10. Sensitive information
Site plans and opening information are released only to firms that sign the Owner's Nondisclosure Form at
the pre-bid meeting. They may not be posted, shared beyond named subcontractors and suppliers, or kept by
unsuccessful bidders.
11. Due with the bid
Bid form with Base Bid, Alternates 1 and 2, and 5-year recurring cost schedule by site; bid security; license
numbers; certifications under 8(c) and 8(d); three references for completed water, wastewater or similar
utility work; manufacturer and model list; name of the central station; signed acknowledgment of addenda.
By order of the Board of Directors, Sharon Richardson, Chair
Published October 11 and October 18, 2026
```

## OSPWA\_RRA\_2026\_extract\_CONFIDENTIAL.pdf

[Open the file](inputs/OSPWA_RRA_2026_extract_CONFIDENTIAL.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
CONFIDENTIAL - NOT FOR BIDDERS
CONFIDENTIAL - NOT FOR BIDDERS    Page 1
Risk and Resilience Assessment 2026: extract for project 2026-03
Otter Slough Public Water Authority. Assessment certified to EPA June 24, 2026. Extract prepared by Ridge &
Delta Utility Services, September 21, 2026, for design of the security improvements. Population served 6,900.
Handling. This extract is for OSPWA, its engineer and Ridge & Delta. Findings, incident history and response
times (Table A) are not to be given to bidders in any form. The requirements in Table B may be restated as project
criteria without reference to the assessment.
Table A. Findings behind the project
Asset
Finding
Priority
Finished-water hatches and
tank ladders (PL, T1, T2)
Padlocks only, no detection. Cut lock found at Tank 2 vault in March 2025;
not noticed for two days.
High
Gas chlorine rooms (PL)
Key-in-lever and rim cylinders on the old key system. Four keys on that
system are unaccounted for.
High
Control room (PL)
Same key as the front entry. Any key holder can reach the SCADA
workstation.
High
Well 5 (W5)
Copper stripped from transformer ground twice, August 2024 and May 2026.
Sheriff response 25 to 40 minutes.
High
Plant perimeter (PL)
Main gate stands open 6:00 am to 6:00 pm. South fence has a 3 ft washout
gap.
Medium
Pay counter and drive-up (OF)
Threat against staff at counter, January 2026. No way to call for help without
picking up a phone.
Medium
Booster Station (BS)
No alarm. Door found unlocked on 3 of 20 spot checks.
Medium
Table B. Countermeasures and who carries them
No.
Requirement
Carried by
CM-1
Electronic access control with individual credentials and a log at treatment,
chemical, pumping, well, electrical and control spaces and at the business office
Project 2026-03
CM-2
Two-factor entry at gas chlorine rooms and control room
Project 2026-03
CM-3
Prompt removal of a lost card or former employee at all sites
Project 2026-03
CM-4
Detection at every finished-water hatch, vault and tank ladder, active at all hours
Project 2026-03
CM-5
Video at all sites, day and night, linked to alarms so that a person can check an
alarm before responding
Project 2026-03
CM-6
Silent duress at customer payment positions
Project 2026-03
CM-7
Reporting of tamper, power loss and communication loss. Loss of communication
to be reported within 5 minutes at PL and OF and within 30 minutes at BS, W5, T1
and T2
Project 2026-03
CM-8
Plant fence repair
OSPWA crew
CM-9
Yard lighting at PL, W5 and T2
Electric cooperative
CM-10
Rekey to a restricted keyway, key log
OSPWA, separate purchase
CM-11
Main gate closed at all times except for a vehicle passing, with controlled entry
Project 2026-03
CM-12
SCADA network separation and remote access controls
OSPWA and SCADA
integrator
CM-13
Security systems to ride through extended loss of utility power
Project 2026-03
CM-14
Emergency Response Plan update, due December 2026
Ridge & Delta

--- page 2 of 2 ---
CONFIDENTIAL - NOT FOR BIDDERS
CONFIDENTIAL - NOT FOR BIDDERS    Page 2
No.
Requirement
Carried by
CM-15
Visitor and contractor sign-in
OSPWA procedure
```

## OSPWA\_criteria\_meeting\_notes\_2026-09-29.docx

[Open the file](inputs/OSPWA_criteria_meeting_notes_2026-09-29.docx) · Word document, 40 KB

#### Meeting notes: site security criteria

Otter Slough Public Water Authority (OSPWA), Site Security Improvements, OSPWA 2026-03  
Tuesday, September 29, 2026, 1:30-4:10 pm, Treatment Plant lab  
Notes by Roger Little, Ridge & Delta Utility Services. Internal and client use.

| Present             | Organization             | Role                       |
|---------------------|--------------------------|----------------------------|
| Kenneth Washington  | OSPWA                    | General manager            |
| Jeanette Cunningham | OSPWA                    | Office manager             |
| Lawrence Mendez     | OSPWA                    | Chief operator             |
| Sharon Richardson   | OSPWA                    | Board chair (left at 3:00) |
| Monique Webb, PE    | Webb Civil & Water, PLLC | District engineer          |
| Roger Little        | Ridge & Delta            | Project coordinator        |

##### 1. How it is being bid

- Monique confirmed this goes out on performance criteria. We say what the system has to do; each bidder proposes equipment and layout and prepares the shop drawings. No brand names. OSPWA has no equipment it needs to match.

- Base bid: Treatment Plant (PL) and Business Office (OF). Additive Alternate 1: Booster Station (BS) and Well 5 (W5). Additive Alternate 2: Tank 1 (T1) and Tank 2 (T2). Taken in that order as money allows.

- It has to work as one system. If an alternate is awarded, it comes up on the same software, same credentials and same alarm list as the base sites. If it is not awarded, the base system still has to have room for it later.

- The board set \$185,000 for everything. That number stays in the room.

##### 2. Doors, gates, hatches

- Card readers go on every door into treatment, chemicals, pumps, wells, controls, electrical rooms or the server closet, on both staff entrances, on the office public entry, on the lobby-to-back-office door and on the plant main gate. Every one of them also reports if it is forced or held open.

- Control room, chlorine cylinder room and chlorinator room take a card and a PIN. Card alone everywhere else.

- Anything else of ours that opens (generator building, shop, overhead doors, hatches, ladder guards, site gates at BS, W5 and T2) keeps its present lock and gets a position switch only.

- Two openings are left out of the project: PL-G2, which is the farmer's easement gate, and T1-G1, where the wireless carriers come and go at all hours under their leases.

- Lawrence: nobody is ever to need a card, a button or electricity to get out of a room. He was firm on the chlorine rooms. Those two doors keep their exit devices and outward swing, and no security equipment goes inside either room. The last exit sign in there lasted a year.

- Doors stay locked from outside if power fails. Every reader door keeps a key override for operators. OSPWA is rekeying separately and will furnish the cylinders.

- Held-open alarm at 60 seconds. The shop overhead stays open all day, so overhead doors should only alarm outside 6:00 am-6:00 pm.

- Hatches and ladder guards are armed all the time, whether or not the building is. An operator has to be able to bypass one for a set time from the app or a keypad, with the name logged, and it has to re-arm by itself. Same at the Tank 1 ladder for carrier crews, who call the standby operator first.

- Office public entry runs on a schedule, 8:00-4:30 M-F, but it must not unlock until a staff member has carded in. Jeanette does not want the lobby opening itself on an ice day.

- A card that is canceled has to stop working at every connected site within 15 minutes. If a site loses its connection, its doors keep working from the last list and keep their own log.

##### 3. Main gate (PL-G1)

- Motorize the existing slide gate if the bidder finds it sound, otherwise replace the leaf. Card reader in. Free exit for vehicles going out.

- Longest truck is the bulk chemical truck at 40 ft. The gate is 45 ft off the road so it can wait clear of traffic. Drivers need a way to call the operator from the cab: intercom to the lab phone and the standby cell, and the operator can open it from there.

- Fire department keeps its own way in (key switch, they will provide the key standard).

- If the operator quits, one person has to be able to open the gate by hand, without tools.

##### 4. Cameras

- Views are on the inventory sheet with what each picture is for. Roger and Lawrence will walk and measure them this week.

- Keep 30 days of video. Around-the-clock recording at plant and office. Motion or event recording is fine at the other four sites.

- Pictures have to be usable at night at all six sites. New yard lights are being done by others, but cameras should not depend on them.

- No audio anywhere. No cameras in the break area, restroom or lab.

- Video is recorded on equipment OSPWA owns. An off-site copy is not needed.

- An operator at home needs to pull up live and recorded video on a phone.

##### 5. Alarms

- Central station monitoring by a UL-listed station, all sites. Replaces the keypad burglar alarm at the office.

- Interior motion detection in the office and in the plant lab/control room, armed when the last person leaves. The other buildings only need their doors covered.

- Silent duress buttons: pay counter 1, pay counter 2, drive-up window. Those go straight to dispatch with no call-back. Everything else: standby operator first with a clip to look at, then the call list.

- Alarm on the operator's phone within 60 seconds. Video clip or snapshot with it, within 2 minutes at the remote sites.

- Loss of power, low battery, tamper and loss of communication also report.

##### 6. Power

- We all remember the 2009 ice storm. Doors and alarms run 24 hours on battery at every site with utility power, plant included. Cameras and recorders run at least 4 hours.

- Tank 2 has no power, so it is solar and battery, 5 days without sun.

##### 7. People and data

- At the start: 9 employees, 5 board members, about 15 regular contractors and vendors. Size it for 100 cardholders. Contractor cards expire on a date.

- Who goes where: operators everywhere; office staff at the office and plant front entry only; board members at the office and plant front entry; contractors only the doors and hours they are given.

- Encrypted cards or fobs. Nothing that can be copied at a hardware-store kiosk. 50 to be furnished.

- OSPWA holds the top administrator login, owns the data and can change service companies without replacing equipment.

##### 8. Working at the sites

- Plant stays in service. Chlorine room exteriors, hatches and tank sites only with an operator present, 2 working days' notice.

- No holes through any tank, hatch cover or hatch curb, and no welding or drilling on Tank 1 (coating warranty). Clamp or bonded mounts only. Anything touching a finished-water hatch must be suited to potable water contact areas and must not spoil the gasket seal.

- Existing office alarm stays live until the new one is accepted.

##### 9. After it is in

- Every point tested with OSPWA watching: every reader, switch, button, camera view day and night, battery run, communication loss. Nothing accepted on a sample. Then 30 days of running without a major fault before final acceptance.

- Two training sessions for operators (they work opposite shifts) and one for the office.

- Two years parts and labor. Phone answer within 4 hours. On site next business day, or same day if the main gate, a chlorine door or the control room door will not secure or will not open.

- Show yearly costs (monitoring, software, cellular, service) for 5 years, priced separately from the installation.

- Hand over as-builts, device list, software licenses, network settings and all passwords.

## OSPWA\_site\_opening\_inventory.xlsx

[Open the file](inputs/OSPWA_site_opening_inventory.xlsx) · Excel workbook, 14 KB

**Sheet: Sites**

| Otter Slough PWA - Site list and utilities |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Field check by R. Little and L. Mendez, 10/01/2026 and 10/02/2026. RSRP is the best of two carriers, measured at the likely panel location. |   |   |   |   |   |   |   |   |   |
| Site | Name | Location | What is there | AC power for security | Standby power | Communications | LTE signal (RSRP) | Night lighting | Notes |
| PL | Treatment Plant | 2140 CR 333 | Iron/manganese filters, gas chlorine, fluoride, high-service pumps, clearwell, Wells 3 and 4, shop | Panel LP-1 in filter room, 5 spare 20A/1P | Yes, 150 kW diesel, about 10 sec transfer, carries whole plant | Fiber, 100/100 Mbps | -84 dBm | Pole lights at shop and front; west and north yard dark until new lights go in | Staffed 6a-6p every day. Operator on standby overnight. |
| OF | Business Office | 118 Cobb St, Lake City | Lobby, 2 pay counters, drive-up window, billing, records/server closet | Panel A in back hall, 3 spare 20A/1P | None | Cable, 200 down/10 up Mbps | -79 dBm | Street light front, one wall pack rear | M-F 8:00-4:30. Existing burglar alarm: 1 keypad, 3 contacts, 2 motions. |
| BS | Booster Station | CR 505 at Hwy 18 | 2 booster pumps, MCC, hydropneumatic tank | Panel in BS-02, 2 spare 20A/1P | Receptacle for portable generator only | No wireline service | -88 dBm | Dusk-to-dawn wall pack | Visited daily |
| W5 | Well 5 | CR 516, 0.4 mi off pavement | Well house, vertical turbine, pole-mount transformer bank | Panel in well house, 2 spare 20A/1P | None | No wireline service | -97 dBm | None until new light goes in | Visited daily. Lane floods, park on road if wet. |
| T1 | Elevated Tank 1 | Cobb St Extension, Lake City | 250,000 gal multi-leg tank, 2 wireless carriers on handrail, carrier cabinets at grade | Panel on OSPWA pedestal, 1 spare 20A/1P | None (carriers have their own) | No wireline service for OSPWA | -81 dBm | Street light at gate | Recoated 2021, coating warranty through 10/2031 |
| T2 | Ground Storage Tank 2 | CR 445 | 500,000 gal welded steel tank, 32 ft sidewall, altitude valve vault | None on site. Nearest pole about 1,900 ft | n/a | SCADA radio only | -101 dBm | None until new solar light goes in | SCADA runs on its own solar panel and battery. Visited M/W/F. |

**Sheet: Openings**

| Otter Slough PWA - Opening inventory |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every gate, door, hatch and ladder guard at the six sites. Existing conditions only. |   |   |   |   |   |   |   |   |   |   |
| ID | Site | Opening | Leads to | Type / material | Size | Swing / operation | Existing hardware | Who uses it | Normal use | Field notes |
| PL-G1 | PL | Main vehicle gate | Plant yard from CR 333 | Chain link cantilever slide gate | 20 ft x 7 ft | Manual, slides east | Chain, 2 padlocks (OSPWA, fire dept.) | Operators, deliveries | Daily, about 30 cycles/day | 45 ft from edge of road to gate. Conduit stub (1 in., pull string) from treatment bldg to west gate post. |
| PL-G2 | PL | North field gate | Farm lane | Chain link double swing | 14 ft | Manual | Chain, padlock | Adjoining farmer, by easement | 2-3 times a year | Opens to strip outside the yard fence line. Nothing of ours back there. |
| PL-01 | PL | Front entry | Operator room / lab | HM, half lite | 3-0 x 7-0 | Out, RHR | Cyl. lever, deadbolt | Operators, visitors | 6a-6p daily | Main staff entrance |
| PL-02 | PL | Control room | SCADA workstation, PLC cabinet | Solid wood, HM frame | 3-0 x 7-0 | In, LH | Cyl. lever | Operators, SCADA contractor | 6a-6p daily | Interior door off lab |
| PL-03 | PL | Filter room, east door | Filters, LP-1 | HM | 3-0 x 7-0 | Out, RHR | Rim exit device, pull | Operators | Daily | Frame rusted at sill, sound above 12 in. |
| PL-04 | PL | Filter room, overhead door | Filters | Steel coiling | 10 x 10 | Chain hoist | Slide bolts inside | Operators | Media and equipment deliveries | Only worked from inside |
| PL-05 | PL | High-service pump room | Pumps 1-3, MCC | HM pair | 6-0 x 7-0 | Out | Vert. rod exit devices, active leaf has key cyl. | Operators | Daily | Inactive leaf opened for pump pulls only |
| PL-06 | PL | Chlorine cylinder room | 150-lb gas cylinders | FRP, FRP frame, view window | 3-6 x 7-0 | Out | Rim exit device, SS | Operators, chlorine vendor | Daily check, delivery every 3 wks | Exterior door only, no interior door. Leak detector and fan switch outside. |
| PL-07 | PL | Chlorinator room | Gas feeders | FRP, FRP frame, view window | 3-0 x 7-0 | Out | Rim exit device, SS | Operators | Daily | Exterior door only |
| PL-08 | PL | Chemical storage | Fluoride, phosphate | FRP, FRP frame | 3-0 x 7-0 | Out | Rim exit device, SS | Operators | Daily | Exterior door only |
| PL-09 | PL | Generator building | 150 kW generator, ATS | HM | 3-0 x 7-0 | Out | Cyl. lever | Operators | Weekly, Mondays | Vibration: existing closer arm has come loose twice |
| PL-10 | PL | Shop, man door | Shop, parts | HM | 3-0 x 7-0 | Out | Cyl. lever, deadbolt | Operators | 6a-6p daily | Parts and tools only |
| PL-11 | PL | Shop, overhead door | Shop | Sectional steel | 12 x 12 | Electric operator | Operator, slide bolt | Operators | Often open all day |   |
| PL-12 | PL | Well 3 building | Well 3 motor, starter | HM | 3-0 x 7-0 | Out | Cyl. lever | Operators | Daily | Direct-buried conduit to treatment bldg, 1 in., half full |
| PL-13 | PL | Well 4 building | Well 4 motor, starter | HM | 3-0 x 7-0 | Out | Cyl. lever | Operators | Daily | Same as Well 3 |
| PL-H1 | PL | Clearwell hatch, west | Finished water | Aluminum, gasketed, raised curb | 36 x 36 | Lift | Padlock under cover | Operators | Monthly | Was "H-A" on the 1998 drawings |
| PL-H2 | PL | Clearwell hatch, east | Finished water | Aluminum, gasketed, raised curb | 36 x 36 | Lift | Padlock under cover | Operators | Monthly | Was "H-B" on the 1998 drawings |
| OF-01 | OF | Public entry | Lobby | Alum. storefront, narrow stile | 3-0 x 7-0 | Out | MS deadbolt, push/pull | Public | M-F 8:00-4:30 | Only public way in or out |
| OF-02 | OF | Staff rear entry | Back hall | HM | 3-0 x 7-0 | Out | Cyl. lever, deadbolt | Office staff, operators | M-F 7:30-5:00 | Main staff entrance |
| OF-03 | OF | Lobby to back office | Billing, cash drawers | Solid wood, HM frame | 3-0 x 7-0 | In, RH | Passage lever, no lock | Office staff | M-F |   |
| OF-04 | OF | Records / server closet | Records, server, cable modem | Solid wood, HM frame | 3-0 x 7-0 | Out | Cyl. lever | Office manager, IT contractor | Weekly | Best place for the office security panel |
| BS-G1 | BS | Site gate | Yard | Chain link swing | 12 ft | Manual | Chain, padlock | Operators | Daily |   |
| BS-01 | BS | Pump room | Booster pumps | HM | 3-0 x 7-0 | Out | Cyl. lever, deadbolt | Operators | Daily |   |
| BS-02 | BS | Electrical room | MCC, PLC, radio | HM | 3-0 x 7-0 | Out | Cyl. lever | Operators, SCADA contractor | Daily | Exterior door, no connection to pump room |
| W5-G1 | W5 | Site gate | Yard | Chain link swing | 12 ft | Manual | Chain, padlock | Operators | Daily | Post leans, gate drags |
| W5-01 | W5 | Well house | Well motor, starter, PLC | HM | 3-0 x 7-0 | Out | Cyl. lever, deadbolt | Operators | Daily |   |
| W5-H1 | W5 | Roof hatch | Over well motor | Aluminum | 48 x 48 | Lift | Inside slide bolts | Well contractor | Pump pulls only |   |
| T1-G1 | T1 | Site gate | Tank yard | Chain link swing | 12 ft | Manual | Chain, 3 padlocks (OSPWA, 2 carriers) | Operators, carrier crews | Any hour | Shared with carriers under tower leases |
| T1-L1 | T1 | Ladder guard | Leg ladder | Hinged steel guard, 8 ft | 8 ft | Side hinge | Padlock | Operators, carrier crews | As needed |   |
| T1-H1 | T1 | Roof hatch | Finished water | Steel, gasketed | 30 in. round | Lift | Padlock | Operators | Quarterly |   |
| T1-VV | T1 | Valve vault hatch | Altitude valve | Aluminum, flush | 36 x 48 | Lift | Recessed padlock | Operators | Monthly | Holds water after rain |
| T2-G1 | T2 | Site gate | Tank yard | Chain link swing | 12 ft | Manual | Chain, padlock | Operators | M/W/F |   |
| T2-L1 | T2 | Ladder guard | Shell ladder | Hinged steel guard, 8 ft | 8 ft | Side hinge | Padlock | Operators | As needed |   |
| T2-H1 | T2 | Roof hatch | Finished water | Steel, gasketed | 30 x 30 | Lift | Padlock | Operators | Quarterly |   |
| T2-VV | T2 | Valve vault hatch | Altitude valve | Aluminum, flush | 36 x 48 | Lift | Recessed padlock | Operators | Monthly | Dry |

**Sheet: Camera views**

| Otter Slough PWA - Views wanted |   |   |   |   |   |
|---|---|---|---|---|---|
| From the 9/29 meeting, walked 10/01 and 10/02. Width is the scene width at the point where the person or vehicle will be. |   |   |   |   |   |
| View | Site | Looking at | What OSPWA needs from the picture | Scene width at target (ft) | Mounting available |
| PL-V1 | PL | Main gate, vehicle coming in | Read the plate on every vehicle coming in, day or night | 14 | New gate post or pole, 25 ft inside gate |
| PL-V2 | PL | Main gate, person at the reader | Show a deputy who it was, even a stranger | 10 | Gate reader pedestal or post |
| PL-V3 | PL | Front entry PL-01 | Show a deputy who it was, even a stranger | 12 | Soffit, 10 ft |
| PL-V4 | PL | Chlorine and chemical doors PL-06, 07, 08 | Tell whether it is one of our people | 36 | West yard pole or eave. Vent discharge is at 8 ft, north end. |
| PL-V5 | PL | East side: PL-03, PL-04, PL-09 | See what people are doing | 60 | East eave, 14 ft |
| PL-V6 | PL | North yard: PL-05 and both clearwell hatches | See what people are doing | 70 | North eave, 14 ft |
| PL-V7 | PL | West yard, Wells 3 and 4 | See that someone is there | 150 | West eave, 14 ft |
| PL-V8 | PL | Shop front PL-10, PL-11 | Tell whether it is one of our people | 45 | Shop eave or pole |
| OF-V1 | OF | Public entry OF-01, people coming in | Show a deputy who it was, even a stranger | 8 | Lobby ceiling, 9 ft. Afternoon sun behind the door. |
| OF-V2 | OF | Pay counters 1 and 2, customer side | Show a deputy who it was, and see cash change hands | 12 | Ceiling, 9 ft |
| OF-V3 | OF | Drive-up window, driver | Show a deputy who it was, even a stranger | 9 | Canopy, 9 ft |
| OF-V4 | OF | Rear entry OF-02 and staff parking | Tell whether it is one of our people | 30 | Rear eave, 11 ft |
| BS-V1 | BS | Gate and both doors | Tell whether it is one of our people | 40 | Wall or pole |
| W5-V1 | W5 | Well house door and transformer bank | See what people are doing | 45 | Pole |
| T1-V1 | T1 | Ladder guard, gate, carrier cabinets | See what people are doing | 50 | OSPWA pedestal or new pole. Nothing on the tank. |
| T2-V1 | T2 | Ladder guard, vault, gate | See what people are doing | 55 | New pole with solar |

**Sheet: Abbreviations**

| ATS | Automatic transfer switch |
|---|---|
| CR | County road |
| FRP | Fiberglass reinforced plastic |
| HM | Hollow metal |
| LH / RH / RHR | Door handing |
| MCC | Motor control center |
| MS | Narrow-stile swing-bolt deadlock |
| RSRP | LTE reference signal received power |
| SS | Stainless steel |

## OSPWA\_site\_plans\_SP-1\_SP-2.pdf

[Open the file](inputs/OSPWA_site_plans_SP-1_SP-2.pdf) · PDF, 52 KB

```
--- page 1 of 2 ---
COUNTY ROAD 333
ASPHALT DRIVE
FARM LANE (easement)
45'
N
OPERATOR
ROOM / LAB
CONTROL
ROOM
FILTER ROOM
LP-1
HIGH
SERVICE
PUMPS
CHEM STOR.
CHLORINATOR
CL2
CYLINDERS
CLEARWELL (buried)
GENERATOR
SHOP / PARTS
WELL 3
WELL 4
PL-G1
PL-G2
PL-01
PL-02
PL-03
PL-04
PL-05
PL-06
PL-07
PL-08
PL-09
PL-10
PL-11
PL-12
PL-13
PL-H1
PL-H2
PL-V1
PL-V2
PL-V3
PL-V4
PL-V5
PL-V6
PL-V7
PL-V8
LEGEND
■ blue: door or hatch, inventory ID
■ red: gate
▲ green: view wanted (direction only,
   not a camera location)
-x- chain link fence, 7 ft
WEBB CIVIL & WATER, PLLC
Jonesboro, Arkansas
OTTER SLOUGH PWA  SITE SECURITY IMPROVEMENTS  2026-03
SP-1  TREATMENT PLANT (PL) SITE PLAN   Scale approximate, grid ticks 50 ft
SENSITIVE: release only with signed Nondisclosure Form
Drawn M. Webb   Date 10/09/2026
SP-1

--- page 2 of 2 ---
PAY COUNTERS 1, 2 (brown)
DRIVE-UP
WINDOW
STAFF PARKING
COBB STREET
OF  BUSINESS OFFICE, 118 COBB ST, LAKE CITY
LOBBY
BILLING
BACK OFFICE
RECORDS /
SERVER
BACK HALL, PANEL A
REST
ROOM
2
1
OFFICE MGR'S DESK
OF-01
OF-03
OF-04
OF-02
OF-V1
OF-V2
OF-V3
OF-V4
BS  BOOSTER STATION
PUMP ROOM
ELEC. RM
BS-G1
BS-01
BS-02
BS-V1
XFMR
BANK
W5  WELL 5
WELL HOUSE
PLC
W5-G1
W5-01
W5-H1
W5-V1
OSPWA PED.
T1  ELEVATED TANK 1
CARRIERS
T1-L1
T1-H1
T1-VV
T1-G1
T1-V1
500,000 GAL
SCADA
POLE
T2  GROUND STORAGE TANK 2
T2-L1
T2-H1
T2-VV
T2-G1
T2-V1
WEBB CIVIL & WATER, PLLC
Jonesboro, Arkansas
OTTER SLOUGH PWA  SITE SECURITY IMPROVEMENTS  2026-03
SP-2  OFFICE PLAN AND REMOTE SITES   Not to scale
SENSITIVE: release only with signed Nondisclosure Form
Drawn M. Webb   Date 10/09/2026
SP-2
```
