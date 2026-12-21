# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Broadcast\_Systems\_Review\_Jun-Jul2026\_clips.pdf

[Open the file](inputs/Broadcast_Systems_Review_Jun-Jul2026_clips.pdf) · PDF, 92 KB

```
--- page 1 of 3 ---
BROADCAST SYSTEMS REVIEW
June/July 2026  |  Issue 214
12
Broadcast Systems Review  |  June/July 2026  |  Issue 214
Hybrid fiber, made up overnight
Tri-State Cable & Connector, Long Island City
SMPTE 304M and tactical fiber assemblies, tested and tagged. Repairs by the next
morning.
OUTSIDE BROADCAST
Regional sports truck drops SDI for all-IP
A 14-camera trailer built in Pennsylvania runs SMPTE ST 2110 from the camera base
stations to the multiviewer.
Staff report
The first all-IP truck from Lehigh Mobile Television went
out for a minor-league baseball series in May. There is
no SDI router on board. Fourteen camera channels, two
replay servers and the production switcher sit on a
redundant pair of 100-gigabit switches and exchange
uncompressed ST 2110 streams.
The owner’s argument is about growth. An SDI router
has a fixed number of ports, and the old trailer had
filled its 288-square. On the network, adding a source
means adding a switch port.
The camera crew noticed very little. Cables to the
camera heads are still SMPTE hybrid fiber, the
viewfinder and returns look as they did, and shading is
unchanged. What changed is who gets called when
something fails. The truck now carries a network
engineer on every show, and the first two dates were
held up by timing faults that turned out to be a
misconfigured PTP clock.
“We lost a feed to the scoreboard for four minutes
and the cameras were fine the whole time,” the
engineer in charge said. “In the old truck I would have
walked to the patch bay. Here I opened a laptop.”
The company put the premium over an equivalent
SDI build at about 20 percent. It thinks that will close as
more 2110 gateways reach the market, but says a fixed
studio with a working SDI plant and no plan to expand
has no reason to hurry.
A second truck is on order for spring 2027.

--- page 2 of 3 ---
BROADCAST SYSTEMS REVIEW
June/July 2026  |  Issue 214
18
Broadcast Systems Review  |  June/July 2026  |  Issue 214
ROBOTICS
Three months with auto-tracking
Halden’s free 3.0 software lets a PT20 II follow a speaker by itself. We put it in a lecture hall
and a council chamber to see when to trust it.
BSR test lab
Auto-tracking has been sold as a way to lose an
operator. After a semester in a 300-seat lecture hall and
eleven meetings of a town council, we think it is better
understood as a way to give one operator a spare hand.
The software is version 3.0 for the PT20 II, and it costs
nothing. It finds a head and shoulders, holds them at
the size and position you set, and pans and tilts to keep
them there.
Check which PT20 you own
Tracking runs on a processor that only the PT20 II has.
The original PT20, sold until early 2023, stays on the 1.x
software and will get security fixes only. The two heads
look the same from across a room. The rating plate on
the base says “PT20 II” if you have the newer one.
Cameras on 2.2 or later update directly, in about ten
minutes.
Where it works
One person at a podium is the easy case, and it handled
that nearly perfectly. In the council chamber it held the
chair for two hours with no visible hunting. A lecturer
who strolled was followed well as long as we ran the
slow tracking speed and kept the shot at waist or wider.
The work is in the setup. Draw a track zone around
the podium. Then mask everything else that moves: the
front rows, the aisle, the door the staff use. Unmasked,
the camera went after a latecomer twice in the first
week.
Zone setup for a single podium. Anything outside the dashed box is ignored.
Where it doesn’t
It lost the subject when two people crossed or stood
shoulder to shoulder, and it doesn’t always pick the
right one when they part. It lost people who bent down
behind the lectern, and then drifted to the last place it
had seen them. Raised arms in front of the face
confused it, though it came back inside two seconds.
A tight close-up is asking for trouble. The camera is
always reacting, so a sudden lean takes the face to the
edge of frame before the head moves. Loosen off a size
from what you would hold by hand.
It also can’t anticipate. An operator knows that the
speaker is about to turn to the screen. The camera
doesn’t.
Taking it back
Touch the joystick, or recall a preset, and tracking stops
at once. It doesn’t start again until you tell it to. That is
the right way around, and it makes the feature safe to
have on a live show with someone at the desk.
Tracking is switched on from the camera’s web page
or an IP controller. A controller on an RS-422 serial line
can’t start it, but the joystick and presets on that line
work as they always have and will still override it. If
your desk is serial, keep a laptop beside it.
BSR’s advice
Use it for one person in one place, on a medium shot, with
an operator within reach of the joystick.
Rehearse with the real podium and the real person, or
somebody the same height.
Don’t put it on a shot where several people share the frame.

--- page 3 of 3 ---
BROADCAST SYSTEMS REVIEW
June/July 2026  |  Issue 214
30
Broadcast Systems Review  |  June/July 2026  |  Issue 214
STANDARDS
Signed at the lens: where Content Credentials
stand
Cameras can now seal a file with proof of where it came from. Keeping that seal intact as
far as the viewer is another matter.
Staff report
The idea behind Content Credentials is simple. The
camera signs each clip as it is written, with a certificate
that says which device made it and when. Every later
tool adds its own signed entry. Anyone with the finished
file can open the record and see whether the picture
has been altered since, and by what. The specification
behind it, C2PA, is open, and camera makers have been
adding it to bodies at a steady pace.
What it proves is narrower than people assume. A
credential says the file came from this camera and
hasn’t been changed without a note. It doesn’t say that
what was in front of the lens was genuine.
The camera end
Support is uneven. Arvane put signing into the K2 with
version 4 firmware, but it stays off until a license is
loaded. The license is $240 a year for each body, and for
now Arvane sells it to news organizations only. It says
other customers can apply from early 2027. The K3, due
this fall, has it built in.
The middle
Editing is where the chain usually breaks. If an
application doesn’t support the standard, its export has
no credential at all, however carefully the rushes were
signed. The big editing packages now support it to some
degree, but plug-ins, transcodes and stand-alone
graphics tools are patchy. A facility has to walk one real
job through its whole workflow to find the gaps.
The viewer’s end
Many platforms still strip metadata when they
re-encode an upload. Some have started to show a
label. Until most of them do, a credential is mainly
useful to people who can get hold of the original file: a
newsroom, a court, an insurer, an archive.
That may be enough. For organizations whose
business rests on showing that an object was in a given
condition on a given day, a signed master kept on the
server has value even if no viewer ever sees it.
What to do now
Nothing that costs money, unless you are a news desk.
Keep camera originals untouched, with their
checksums. Ask your editing and asset-management
vendors when they will pass credentials through. And if
it matters to your legal team, have that talk before the
licenses open up rather than after.
Issue 215
Intercom over Wi-Fi: who has it working. Small
studios and the case for staying on SDI. Out in
September.
```

## Camera\_Cage\_Register\_2026-07-13.xlsx

[Open the file](inputs/Camera_Cage_Register_2026-07-13.xlsx) · Excel workbook, 14 KB

**Sheet: Cameras**

| Cameras |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Thornbury Vail, Video Production, New York. Checked by S. King, Monday July 13, 2026 |   |   |   |   |   |   |   |   |   |
| Tag | Name | Make / model | Serial | Firmware | Mount | Acquired | Location | Status | Notes |
| CAM-01 | K2-A | Arvane K2 | K2-204117 | 3.62 | L | 2023-09-01 | Cage | In service | Main interview and lot-film body |
| CAM-02 | K2-B | Arvane K2 | K2-204118 | 3.62 | L | 2023-09-01 | Cage | In service | Also the room / color camera on big sale nights |
| CAM-03 | K2-C | Arvane K2 | K2-198840 | 3.20 | L | 2023-04-01 | Cage | In service | Transferred from London Feb 2026. Still on London user buttons. Not updated since it arrived. |
| CAM-04 | K2c-1 | Arvane K2c | KC-071553 | 2.14 | L | 2024-06-01 | Cage | In service | Gimbal body |
| CAM-05 | K2c-2 | Arvane K2c | KC-071560 | 2.14 | L | 2024-06-01 | Studio 2 | In service | Overhead rig, jewelry table |
| CAM-06 | HS-1 | Dorval HS40 studio channel | HS40-3312 | 5.1 | B4 | 2022-03-01 | Main saleroom | In service | Rear center, long lens |
| CAM-07 | HS-2 | Dorval HS40 studio channel | HS40-3313 | 5.1 | B4 | 2022-03-01 | Main saleroom | In service | House left |
| CAM-08 | HS-3 | Dorval HS40 studio channel | HS40-3319 | 5.1 | B4 | 2022-03-01 | Main saleroom | In service | House right. Fan noisy at start-up, reported May. |
| CAM-09 | PTZ-1 | Halden PT20 II | PT2-11874 | 2.4 | fixed | 2024-10-01 | Main saleroom | In service | Rostrum. Replaced the PT20 hit by a ladder in Sept 2024. |
| CAM-10 | PTZ-2 | Halden PT20 | PT1-06221 | 1.9 | fixed | 2022-03-01 | Main saleroom | In service | Phone bank |
| CAM-11 | PTZ-3 | Halden PT20 | PT1-06224 | 1.9 | fixed | 2022-03-01 | Main saleroom | In service | Wide, over the main door |
| CAM-12 | PTZ-old | Halden PT20 | PT1-06219 | 1.7 | fixed | 2022-03-01 | Shelf 9 | Retired | Ladder damage. Parts only. |
| CAM-13 | S1-A | Arvane S1 | S1-88213 | 1.08 | EF | 2017-05-01 | Shelf 9 | Retired | Sensor fault. Awaiting disposal form. |
| CAM-14 | Pocket | Action camera | AC-5519 | n/a | fixed | 2025-01-01 | Cage | In service | Behind-the-scenes only |

**Sheet: Lenses**

| Lenses and adapters |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Thornbury Vail, Video Production, New York. Checked by S. King, Monday July 13, 2026 |   |   |   |   |   |   |   |   |
| Tag | Lens | Mount | Covers | Image circle (mm) | Max magnification | Acquired | Status | Notes |
| LEN-01 | Orlin CP 24 T2.1 | L | Full frame | 46 | 1:6 | 2023-09-01 | In service | Rear group sits 4 mm behind the flange |
| LEN-02 | Orlin CP 35 T2.1 | L | Full frame | 46 | 1:6 | 2023-09-01 | In service |   |
| LEN-03 | Orlin CP 50 T2.1 | L | Full frame | 46 | 1:7 | 2023-09-01 | In service |   |
| LEN-04 | Orlin CP 85 T2.1 | L | Full frame | 46 | 1:8 | 2023-09-01 | In service |   |
| LEN-05 | Orlin Zoom 28-100 T2.9 | PL | Full frame | 46.3 | 1:5 | 2024-02-01 | In service | Interview default. Lives with adapter ADP-1. |
| LEN-06 | Orlin Servo 19-90 T2.9 | PL | Super 35 | 31.4 | 1:6 | 2019-06-01 | In service | Use with Super 35 crop on the K2 |
| LEN-07 | Orlin Servo 18-80 T4.4 | EF | Super 35 | 31 | 1:5 | 2017-05-01 | In service | Use with Super 35 crop on the K2. Run-and-gun zoom, popular. |
| LEN-08 | 70-200 f/2.8 stills zoom | EF | Full frame | 43.5 | 1:4.7 | 2018-10-01 | In service | Follow-focus gear fitted |
| LEN-09 | 100 f/2.8 macro, stills | EF | Full frame | 43.5 | 1:1 | 2018-10-01 | In service | Jewelry and watches. Follow-focus gear fitted. Short throw. |
| LEN-10 | 60 f/2.8 macro, stills | EF | APS-C | 28.5 | 1:1 | 2017-05-01 | In service | Overhead rig, Super 35 crop on |
| LEN-11 | Orlin B4 22x servo | B4 | 2/3 inch | 11 | n/a | 2022-03-01 | In service | On HS-2 |
| LEN-12 | Orlin B4 22x servo | B4 | 2/3 inch | 11 | n/a | 2022-03-01 | In service | On HS-3 |
| LEN-13 | Orlin B4 60x box | B4 | 2/3 inch | 11 | n/a | 2022-03-01 | In service | On HS-1 |
| LEN-14 | 28 f/1.8 stills | EF | Full frame | 43.5 | 1:5 | 2016-03-01 | Out of service | Sticky aperture. Not worth repair. |
| ADP-1 | Adapter PL to L | L |   |   |   | 2024-02-01 | In service | With LEN-05 |
| ADP-2 | Adapter PL to L | L |   |   |   | 2024-02-01 | In service |   |
| ADP-3 | Adapter EF to L, powered | L |   |   |   | 2023-09-01 | In service |   |
| ADP-4 | Adapter EF to L, powered | L |   |   |   | 2024-06-01 | In service | Studio 2 overhead |

**Sheet: Power**

| Batteries and chargers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Thornbury Vail, Video Production, New York. Checked by S. King, Monday July 13, 2026 |   |   |   |   |   |   |   |
| Tag | Item | Wh | Serial | Date code | Location | Status | Notes |
| BAT-01 | Corvolt V98 | 98 | V98-77413 | 2433 | Charger wall A | In service |   |
| BAT-02 | Corvolt V98 | 98 | V98-77416 | 2433 | Charger wall A | In service |   |
| BAT-03 | Corvolt V98 | 98 | V98-77419 | 2433 | Charger wall A | In service |   |
| BAT-04 | Corvolt V98 | 98 | V98-77422 | 2433 | Charger wall A | In service |   |
| BAT-05 | Corvolt V98 | 98 | V98-77425 | 2433 | Charger wall B | In service |   |
| BAT-06 | Corvolt V98 | 98 | V98-77428 | 2433 | Charger wall B | In service |   |
| BAT-07 | Corvolt V98 | 98 | V98-77431 | 2510 | Charger wall B | In service |   |
| BAT-08 | Corvolt V98 | 98 | V98-77434 | 2510 | Charger wall B | In service |   |
| BAT-09 | Corvolt V98 | 98 | V98-77437 | 2510 | Charger wall B | In service |   |
| BAT-10 | Corvolt V98 | 98 | V98-77440 | 2510 | Charger wall B | In service |   |
| BAT-11 | Corvolt V98 | 98 | V98-77443 | 2510 | Travel case 1 | In service |   |
| BAT-12 | Corvolt V98 | 98 | V98-77446 | 2510 | Travel case 1 | In service |   |
| BAT-13 | Corvolt V98 | 98 | V98-77449 | 2510 | Travel case 1 | In service |   |
| BAT-14 | Corvolt V98 | 98 | V98-77452 | 2510 | Travel case 1 | In service |   |
| BAT-15 | Corvolt V150 | 150 | V150-30117 | 2418 | Charger wall A | In service |   |
| BAT-16 | Corvolt V150 | 150 | V150-30121 | 2418 | Charger wall A | In service |   |
| BAT-17 | Corvolt V150 | 150 | V150-34862 | 2440 | Charger wall A | In service |   |
| BAT-18 | Corvolt V150 | 150 | V150-34865 | 2440 | Travel case 1 | In service |   |
| BAT-19 | Corvolt V150 | 150 | V150-35590 | 2447 | Travel case 2 | In service | Runs warm, reported by Kayla in May |
| BAT-20 | Corvolt V150 | 150 | V150-38204 | 2509 | Charger wall B | In service |   |
| BAT-21 | Older V-mount, 95 Wh | 95 | no label | n/a | Shelf 9 | Retired | Swollen. Waiting for hazmat pickup. |
| CHG-1 | Corvolt 4-bay charger |   | C4-2207 | n/a | Charger wall A | In service |   |
| CHG-2 | Corvolt 4-bay charger |   | C4-2208 | n/a | Charger wall B | In service |   |
| CHG-3 | Corvolt 2-bay travel charger |   | C2-0419 | n/a | Travel case 1 | In service |   |

**Sheet: Media**

| Media |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Thornbury Vail, Video Production, New York. Checked by S. King, Monday July 13, 2026 |   |   |   |   |   |   |
| Tag | Item | Size (GB) | Rating | Qty | Status | Notes |
| CFX-01 to 08 | CFexpress Type B | 512 | VPG400 | 8 | In service | K2 slot 1 |
| SDA-01 to 10 | SD UHS-II | 256 | V90 | 10 | In service | K2 slot 2, second copy |
| SDB-01 to 06 | SD UHS-II | 128 | V60 | 6 | In service | Yellow sticker since June. Proxy and behind-the-scenes only. |
| SDC-01 to 04 | SD UHS-I | 64 | V30 | 4 | In service | Setup files, firmware, audio recorder |
| SSD-01 to 06 | Shuttle SSD, USB-C | 2000 | n/a | 6 | In service | Two per job, A and B |
| RDR-1, 2 | Card reader, CFexpress and SD | n/a | n/a | 2 | In service |   |

**Sheet: Light and saleroom**

| Light, saleroom and other fixed kit |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Thornbury Vail, Video Production, New York. Checked by S. King, Monday July 13, 2026 |   |   |   |   |   |   |   |
| Tag | Item | Qty | CRI | R9 | SSI | Location | Notes |
| LT-01 to 04 | Brightmoor P2 LED panel, 2x1, bi-color | 4 | 97 | 95 | 88 | Studio 2 | SSI from maker, at 3200 K |
| LT-05 to 10 | Brightmoor P1 LED panel, 1x1, bi-color | 6 | 95 | 62 | 72 | Cage | Older. Interviews and everything else. |
| LT-11 to 14 | Brightmoor Dot LED spot, 40 W | 4 | 96 | 92 | 86 | Studio 2 | Sparkle light for stones |
| LT-15 to 18 | Tungsten fresnel, 650 W | 4 | 100 | 100 | 100 | Cage |   |
| LT-19 to 21 | Tungsten fresnel, 300 W | 3 | 100 | 100 | 100 | Cage |   |
| SR-01 | LED wall, 1.9 mm pitch, 18 x 10 ft | 1 |   |   |   | Main saleroom | Installed Mar 2025. Belongs to AV. Runs at 6500 K. Processor has a reference input, not connected. |
| SR-02 | Halden RC10 controller, RS-422 serial | 1 |   |   |   | Saleroom control room | Runs PTZ-1, 2 and 3 |
| SR-03 | House sync generator | 1 |   |   |   | Saleroom control room | Feeds switcher and the three HS40s. Spare outputs 5 and 6. |
| SR-04 | SDI router, 40 x 40 | 1 |   |   |   | Saleroom control room | 12 inputs and 9 outputs spare |
| WV-01 | Relay One RX3 wireless video, 5 GHz | 1 |   |   |   | Cage | One transmitter, two receivers. Fine in the building. |
| TC-01 to 04 | Timecode boxes | 4 |   |   |   | Cage | Jam at call. K2s jam over BNC. |

## Crew\_Tech\_Notes\_17\_June2026.docx

[Open the file](inputs/Crew_Tech_Notes_17_June2026.docx) · Word document, 39 KB

No. 17 \| June 2026 \| Video Production, Thornbury Vail New York \| Put together by Diane Kealoha, June 9

| **This month**                                                                      | **Who**  | **By**            |
|-------------------------------------------------------------------------------------|----------|-------------------|
| Yellow-sticker the V60 cards. They are not for slot 2 any more.                     | Sandra   | Fri June 12       |
| Don’t load K2 firmware 4.10 when it lands. I’ll come back to it in July.            | Everyone | Until you hear    |
| Put the polarizer kit in the Studio 1 drawer and try it on the next glazed picture. | Tyler    | Tues June 16      |
| Check back focus on all three HS40s once the saleroom is up to temperature.         | Ravi     | Before every sale |

#### Do this

##### V60 cards are for proxies from now on

Our house setting writes 60 MB a second to each slot. A V60 card promises 60 and not a byte more, and a full or warm card dips. That is very likely what stopped slot 2 on the April Prints interviews. The V90s promise 90, so use those for the second copy. The six V60s get a yellow sticker and go to proxies and behind-the-scenes.

Broadcast Systems Review, April/May 2026, p. 31. Sandra has the stickers.

##### Back focus moves as the saleroom warms up

The long lens on HS-1 was soft at the wide end by lot 40 in May. BSR measured the same thing on three makes of box lens over a ten-degree rise. Set it an hour after the lights come on, not at rig, and check it again at the interval.

Broadcast Systems Review, April/May 2026, p. 22. Ravi.

#### Hold

##### K2 firmware 4.10: not yet

It is due mid-June and promises open gate, which we want. Frame & Field says to let other people go first and so do I. We have no slack before the summer sales and there is no way back to 3.x. I’ll look again for the July Notes once there are real user reports.

Frame & Field, June 2026, p. 14. Everyone.

#### Try it

##### Crossed polarizers on glazed pictures

Film over the lights, polarizer on the lens, turn the lens one until the reflections go. It works on glass and on heavy varnish. You lose a good two stops and the varnish can look dead, so shoot one pass without it and let the specialist choose. The film marks easily, so hold it by the edges.

The Camera Department, Spring 2026, p. 9. Kit in the Studio 1 drawer from June 16.

#### Worth knowing

##### Cameras that sign their own files

You will hear a lot about Content Credentials this year. The camera seals the file so that anyone can check where it came from and whether it has been changed. You can see why a house like ours would care. BSR has a longer piece coming, so more next month on whether it is any use to us yet.

Frame & Field, June 2026, p. 12.

#### Leave it for now

##### 8K PTZ heads

Two makers have them. Our stream is 1080p and our controller is serial. Nothing here for us.

Broadcast Systems Review, April/May 2026, p. 8.

#### You asked

**Kayla: can the gimbal take the 28-100?** No. The zoom with its adapter is over the limit for the gimbal before you add a battery. Use the 35 or the 50.

**Tyler: can I charge the V-mounts off a laptop charger?** Slowly, on the ones with a USB-C port, and ours don’t have one. Take the travel charger.

#### House settings (no change)

K2 and K2c: UHD, 23.98p, All-Intra, both slots. Anything we can’t shoot again is always double-recorded. In the studio, where we can, one card plus a proxy is fine. Saleroom stream: 1080p59.94.

## Frame\_and\_Field\_Jul2026\_clips.pdf

[Open the file](inputs/Frame_and_Field_Jul2026_clips.pdf) · PDF, 193 KB

```
--- page 1 of 4 ---
FRAME & FIELD
July 2026  |  Vol. 19 No. 7
10
Frame & Field  |  July 2026  |  Vol. 19 No. 7
NEWS
Arvane shows K3 with global shutter; first
units late October
By the Frame & Field news desk
Arvane used a press morning in Burbank on June 25 to
show the K3, its first full-frame body built around a global
shutter. Every line of the sensor is read at once, so the
half-bright frames that a stills flash leaves on a
rolling-shutter camera don’t happen, and verticals stay
vertical on a fast pan. It records 8K at up to 60p and UHD
at up to 120p.
Body-only price is $8,995. The K2 stays in the line at
$5,495. First units go to dealers in late October, and a
product manager told us to expect a queue into the new
year.
There is a cost. Arvane’s own dynamic range figure is 14
stops, against 15 for the K2, and the K3’s two base
sensitivities are ISO 500 and 2500 where the K2 has 800
and 4000. On the pre-production body we handled, the
shadows got noisy sooner than a K2’s do, by about what
those numbers suggest.
The 8K modes need CFexpress 4.0 Type B cards rated
VPG800. UHD and below will run on the VPG400 cards
most K2 owners already have. The mount is still L, and K2
cages and V-mount plates carry over. Content Credentials
signing is built in at no charge.
A working K3 will be on Arvane’s stand at the Northeast
Camera Expo in Brooklyn on September 22 and 23.
RECALL: Corvolt V150 V-mount batteries
Corvolt is recalling V150 packs (150 Wh, 14.4 V) with date
codes 2436 through 2451, after nine reports of packs
overheating on charge. Two caught fire. Nobody was hurt.
The code is four digits, year then week, laser-etched under
the plate beside the serial number. V150s outside that
range, and the 98 Wh V98, use cells from a different supplier
and are not affected.
Stop using and stop charging affected packs now. Tape over
the contacts, keep them apart from other batteries and
away from anything that burns, and don’t put them in the
trash or the e-waste bin. Recalled lithium packs may not be
shipped loose or taken on an aircraft.
Register the serial numbers with Corvolt (800-555-0142) and
it sends a hazmat-approved return carton. Replacements are
running three to four weeks.
Moiré filter sits behind the L-mount
Stillwater Optics has put its drop-in low-pass filter into an
L-mount version, which fits behind the lens mount of
full-frame bodies including the Arvane K2 and K2c. It is
aimed at people who shoot LED walls and fine fabric. Price
is $420, with a 14-day return.
We had one for a week. It takes the worst of the
shimmer out of a wall, not all of it, and you lose a little fine
detail along with it, as with any low-pass filter. We saw no
light loss. It does nothing for rolling bars, which are a
shutter and scan problem. Any lens whose rear group
reaches back past the mount flange will hit it, which rules
out some wide L-mount primes. PL and EF glass on an
adapter clears it. Check your wide end at infinity before
you trust the witness marks.
In brief
Northeast Camera Expo returns to Brooklyn on
September 22 and 23, 10 a.m. to 5 p.m. Registration is free
until August 28, then $45.
Relay One is shipping its RX6 wireless video link,
which moves to the 6 GHz band. The older 5 GHz RX3 can’t
be upgraded and won’t pair with RX6 units. Kits start at
$3,200.
Dorval will stop making parts for its HS30 camera
channels on December 31, 2027. The HS40 is not affected.
Northeast Camera Expo
Brooklyn, New York
September 22 and 23, 2026
10 a.m. to 5 p.m.
Free registration until August 28

--- page 2 of 4 ---
FRAME & FIELD
July 2026  |  Vol. 19 No. 7
26
Frame & Field  |  July 2026  |  Vol. 19 No. 7
FIELD TEST
Arvane K2 4.11: open gate, at the second
attempt
The update everyone wanted in June was pulled after ten days. The replacement has been on
our two bodies since the day it came out, and it can stay there.
By the Frame & Field test bench
When we covered version 4.10 last month we suggested
waiting for the first user reports. They came quickly. A
4.10 body that had been jam-synced lost its timecode at
every battery change and quietly went back to free run,
and Arvane withdrew the update on June 22.
Version 4.11 came out on July 2 and replaces it. We
jammed two K2s together, swapped batteries on both six
times over a working day, and they were still
frame-accurate at wrap. We have also had four owners
running it on paying jobs. None has reported a lost clip or
a lost clock.
What you get
The headline is open gate. The K2 can now record the
whole 36 × 24 mm sensor as a 6048 × 4032 file, at up to
29.97p. The old UHD modes used the full width but threw
away the top and bottom.
The reason to care is delivery. Cut a 9:16 vertical out of a
UHD frame and you have 1215 pixels of width to work
with. Cut it from an open-gate frame and you have 2268, so
a vertical master in full UHD comes from the same take as
the widescreen one, with no second setup. The monitor
can show 16:9 and 9:16 framelines together, in different
colors.
One take, two deliveries. Frame for both and keep anything that matters
inside the overlap.
The habit to learn is headroom. The 16:9 frame loses a
strip top and bottom, the 9:16 frame loses both sides, and
only the block in the middle is safe in both. Keep mic
booms and flags clear of the full sensor height, since the
vertical uses all of it.
4.11 also adds fine shutter sync, which trims the shutter
in very small steps until the rolling bars on an LED screen
stand still. It works in every mode. Set it on the day, by
eye, on the screen you are shooting.
What it costs you in cards
Open gate All-Intra is a big file. At 23.98p it runs at 960
megabits a second, which is 120 megabytes. A V90 SD card
is only guaranteed to hold 90. So the camera grays out slot
2 in that mode, and dual recording goes with it. Slot 2 can
still take a proxy.
If you need two full copies, use open gate Long GOP. It
runs at 400 megabits and writes to both slots. We graded
the two side by side on interviews and product shots and
could only separate them on confetti. It is harder work for
the edit machine, and that was the only complaint our
editor had.
K2 recording modes, firmware 4.11
Mode
Codec, 10-bit
4:2:2
Mb/s at
23.98p
Mb/s at
29.97p
Slot 1 CFx
B
Slot 2 SD
Open gate 6048
× 4032
All-Intra
960
1,200
Yes,
VPG400
Proxy
only
Open gate 6048
× 4032
Long GOP
400
400
Yes
Yes, V60
up
UHD 3840 ×
2160
All-Intra
480
600
Yes
Yes, V90
UHD 3840 ×
2160
Long GOP
200
200
Yes
Yes, V60
up
1080p proxy
Long GOP
16
16
Yes
Yes
Open gate tops out at 29.97p. UHD modes go to 59.94p at higher rates.

--- page 3 of 4 ---
FRAME & FIELD
July 2026  |  Vol. 19 No. 7
27
Frame & Field  |  July 2026  |  Vol. 19 No. 7
Twelve issues. One crew bag.
Subscribe to Frame & Field in print and online. $48 a year in the U.S.
Group rates for five or more.
Lenses
Open gate is where Super 35 glass gives up. The full sensor
is 43.3 mm corner to corner, so a lens needs an image
circle of at least that. Super 35 zooms, at around 31 mm,
show hard black corners. In UHD most owners run those
with the camera’s Super 35 crop turned on, and the crop
isn’t offered in open gate. Full-frame primes and zooms
are fine.
Before you load it
The update goes on from an SD card and takes about 20
minutes a body. Bodies on 3.50 or later go straight to 4.11.
Anything older has to have 3.50 installed first, so allow
two passes and 40 minutes.
It wipes user buttons, custom looks and network
settings. Save a setup file to card first and load it back
afterward. Setup files from 3.50 onward load into 4.11. Files
saved on earlier versions do not, so on an older body save
again after the 3.50 step. Files made on 4.11 won’t load on a
body still running 3.x, which is a good reason to do every
camera in a multi-camera kit in the same week.
Run it on mains power. There is no way back to 3.x once
4.11 is on.
What still isn’t right
In open gate the SDI output sends the whole 3:2 picture
inside a 16:9 raster, with black at the sides. Tell whoever is
on the monitor, or send framelines down the SDI, which is
a separate menu switch and is off by default. There is no
slow motion in open gate. The taller frame also takes
longer to read, 24 milliseconds against 20 for UHD, so a
whip pan leans a little more.
And this is for the K2 only. Arvane says the compact K2c
gets open gate in its own 2.30 update, in the fourth
quarter.
Verdict
Load it. The timecode fault is gone, open gate is worth
having, and nothing we used on 3.x has got worse. Pick a
quiet week, do all your bodies together, and shoot a test
before a job depends on it.

--- page 4 of 4 ---
FRAME & FIELD
July 2026  |  Vol. 19 No. 7
44
Frame & Field  |  July 2026  |  Vol. 19 No. 7
LENS REVIEW
Orlin Macro 100 T2.8 2×
A cine macro that goes to twice life size without tubes or diopters, and matches the CP
primes while it’s at it.
By the Frame & Field test bench
Most of the macro lenses on cine carts are stills lenses
with a gear ring. They stop at life size, 1:1, and their focus
throw is short enough that a nudge takes you from the
crown of a watch to the strap. Orlin’s new 100 mm goes to
2:1 and spreads the close range over a 270-degree throw.
What 2:1 buys you is easy to see on a watch. At 1:1 a
full-frame sensor sees a patch 36 × 24 mm, which is most
of a dial. At 2:1 it sees 18 × 12 mm. A seconds subdial just
about fills the height of the frame, and so does a single
large stone.
Field of view on a full-frame sensor, drawn over a 40 mm watch.
Light is the price
Every macro lens loses light as it racks out, and one that
goes to 2:1 loses more. Wide open at infinity this is a T2.8.
At 1:1 you are down two stops, and at 2:1 a little over three,
so plan on it behaving like a T8. Depth of field at 2:1 is a
fraction of a millimeter. You’ll want a locked-off camera or
a motorized slider, a solid table and more light than you
think.
The front of the lens is 78 mm from the subject at 2:1.
That is enough to get a small spot in from the side, but a
big soft source overhead will put the lens’s shadow in the
shot. A black card around the barrel keeps the lens out of
polished cases.
On the chart and off it
Sharpness holds to the corners from T4. There is next to
no breathing between infinity and 1:1. Color sits with the
rest of the Orlin CP set, and we cut it against the 50 and 85
without touching the grade. The image circle is 46 mm, so
it covers open gate on a full-frame camera. The rear group
doesn’t protrude.
It’s heavy, at 1.6 kg, and the 95 mm front means most
people will need a new matte box ring.
Buy or rent
It costs $1,890 in L-mount or PL. Rental houses in New
York and Los Angeles list it at $85 a day, and most do a
week for three days’ money. If you shoot watches, jewelry
or food every month it will pay for itself. If you need it
twice a year, rent.
At a glance
Orlin Macro 100 T2.8 2×
Mount
L or PL
Maximum magnification
2:1
Working distance at 2:1
78 mm from front element
Image circle
46 mm
Front diameter
95 mm
Weight
1.6 kg
Price
$1,890
Next month
Six tripods under 20 lb. Wireless timecode boxes
compared. What a focus puller wants from a
monitor.
```

## Shoot\_Calendar\_Jul-Oct\_2026.xlsx

[Open the file](inputs/Shoot_Calendar_Jul-Oct_2026.xlsx) · Excel workbook, 7 KB

**Sheet: Jul-Oct 2026**

| Shoot calendar, July to October 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Video Production. Updated Tuesday July 14, 2026. Nothing booked on dates not shown. |   |   |   |   |   |   |   |
| From | To | Job | Where | Crew | Cameras | Deliver | Notes |
| 2026-07-20 | 2026-07-22 | Contemporary online sale, lot films | Studio 1 | Tyler | K2-A | 16:9 |   |
| 2026-07-23 | 2026-07-23 | Specialist interviews, Prints | 5th floor library | Tyler, Ravi | K2-A, K2-B | 16:9, 9:16 |   |
| 2026-07-27 | 2026-07-31 | Collector interviews | Southampton | Tyler, Kayla | K2-A, K2-B, K2c-1 | 16:9, 9:16 | V-mounts and travel cases 1 and 2 go with them |
| 2026-08-03 | 2026-08-07 | Cage maintenance week | Cage and main saleroom | Sandra, all hands Wed | none out | n/a | No bookings. Saleroom dark all week. |
| 2026-08-10 | 2026-08-13 | Photographs, lot films | Studio 1 | Kayla | K2-C | 16:9 |   |
| 2026-08-14 | 2026-08-14 | Studio 2 build and test day | Studio 2 | Tammy, Tyler | as needed | n/a | For watches the week after |
| 2026-08-17 | 2026-08-21 | Watches, lot films (38 lots) | Studio 2 | Tammy, Tyler | K2-A, K2c-2 | 16:9, 9:16 | First week where social wants both from everything |
| 2026-08-24 | 2026-08-28 | Jewels, lot films (44 lots) | Studio 2 | Tammy, Kayla | K2-A, K2c-2 | 16:9, 9:16 | Colored stones Mon to Wed |
| 2026-09-02 | 2026-09-03 | Asian Art, object films | Studio 1 | Kayla | K2-B | 16:9, 9:16 |   |
| 2026-09-09 | 2026-09-09 | Saleroom rehearsal | Main saleroom | all | HS-1 to 3, PTZ-1 to 3 | n/a | 2 p.m., with auctioneer |
| 2026-09-10 | 2026-09-10 | Contemporary evening sale, live | Main saleroom | all | HS-1 to 3, PTZ-1 to 3, K2-B | stream, 16:9 | First live sale of the season. 7 p.m. |
| 2026-09-15 | 2026-09-17 | Asian Art sales, live | Main saleroom | Ravi, Tyler, Tammy | HS-1 to 3, PTZ-1 to 3 | stream |   |
| 2026-09-24 | 2026-09-24 | Impressionist preview film | 3rd floor galleries | Tyler, Kayla | K2-A, K2-B | 16:9, 9:16 |   |
| 2026-09-27 | 2026-10-03 | Hong Kong highlights preview | Hong Kong | Tyler, Kayla | K2-B, K2-C | 16:9, 9:16 | Fly Sun 27 Sept, back Sat 3 Oct. Hand-carry cameras and batteries. |
| 2026-10-07 | 2026-10-07 | Photographs sale, live | Main saleroom | Ravi, Tyler | HS-1 to 3, PTZ-1 to 3 | stream |   |
| 2026-10-14 | 2026-10-14 | Watches sale, live | Main saleroom | all | HS-1 to 3, PTZ-1 to 3, K2-B | stream, 16:9 |   |
| 2026-10-20 | 2026-10-21 | Prints and Multiples, live | Main saleroom | Ravi, Tammy | HS-1 to 3, PTZ-1 to 3 | stream |   |
| 2026-10-27 | 2026-10-30 | November marquee lots, films | Studio 1 | Tyler, Tammy | K2-A, K2-C | 16:9, 9:16 |   |

## The\_Camera\_Department\_Summer2026\_clips.pdf

[Open the file](inputs/The_Camera_Department_Summer2026_clips.pdf) · PDF, 294 KB

```
--- page 1 of 3 ---
THE CAMERA DEPARTMENT
Summer 2026  |  Quarterly for working crews
6
The Camera Department  |  Summer 2026  |  Quarterly for working crews
WORKING METHODS
Living with the wall
LED walls have moved out of the volume and into boardrooms, churches and lecture halls.
Most of what goes wrong can be fixed from the camera position.
From the technique pages
Two separate things go wrong when you point a camera
at an LED wall, and people mix them up. Moiré is the
shimmering pattern of curves and blobs. Banding is the
dark bars that roll or sit across the picture. They have
different causes and the cure for one does nothing for
the other.
Moiré
The wall is a grid of dots and so is your sensor. When the
image of the wall’s grid lands at close to the same
spacing as the sensor’s, the two beat against each other.
It only happens when the wall is sharp enough for the
camera to see the dots.
So the first cure is focus. Keep people well forward of
the wall, hold focus on them and open up until the wall
goes soft. Twelve feet of separation and a longer lens will
do more than any menu setting. If the wall has to be
sharp, because what’s on it is the point of the shot,
change the size of the dots in frame: a step closer, a step
back, or a slightly different focal length. Moving a few
feet off the perpendicular helps too. Then look at it on a
monitor showing the picture one-to-one. A small
viewfinder makes moiré of its own and will lie to you.
Same wall and same camera position. On the left the lens is focused on the
wall.
Low-pass filters that sit in front of the sensor take the
edge off, and they are useful on a camera that lives in
front of a wall. They cost you some detail in everything
else.
Banding
LED walls don’t glow steadily. The rows are lit in turn
and pulsed many times a second, and the camera’s
shutter catches an uneven number of pulses. If the
wall’s processor and the cameras aren’t locked together,
the bars crawl.
Ask whether the processor has a reference input, and
whether anyone has ever connected it. Feed it the same
sync as the cameras and the bars stop moving. After
that, trim the shutter with the camera’s fine sync
control until they disappear. If you have several
cameras on the wall, set each one.
Dimming can make banding worse. Most walls dim by
shortening the pulses, so a wall at 15 percent is harder to
shoot than the same wall at 40. If the wall is too bright
for the room, try darker content or bring your key up to
meet it before you ask for the wall to come down.
Color
Walls usually ship at around 6500 K or colder. If your
key is at 3200 the wall will look blue. Ask for the wall to
be set to match the room. It is usually one slider, and
nobody minds being asked.
Write for us
We pay for methods that worked on a real job.
600 words and a drawing. Tell us what went wrong
first.

--- page 2 of 3 ---
THE CAMERA DEPARTMENT
Summer 2026  |  Quarterly for working crews
14
The Camera Department  |  Summer 2026  |  Quarterly for working crews
LIGHT
Red, blue and the LED
Colored stones and old pigments find the gaps in a light before a face does. How to choose a
fixture when the color of the thing is the whole point.
From the technique pages
Put a ruby under the wrong LED panel and it goes
brown. The meter says the light is fine, the skin tones in
the last shot were fine, and the client is holding the
stone up to the window and looking at you.
The trouble is in the red. A cheap white LED is a blue
chip with a yellow phosphor over it. It has a spike in the
blue, a dip after that, and it runs out of energy just
where a ruby, a garnet or a vermilion needs it. White
still looks white because the eye and the camera average
it out. A saturated color can’t be averaged.
Three sources at the same color temperature on the meter, more or less.
Look right of 620 nm.
Which number to read
CRI is an average over eight pale samples, and none of
them is a strong red. A panel can score 95 and still make
a mess of one. The extra sample that matters is R9,
saturated red, which the maker will usually give you if
you ask. We look for 90 or better.
SSI, the Spectral Similarity Index, is the more useful
one for cameras. It compares the fixture’s spectrum
directly with tungsten or daylight on a scale to 100.
Because it doesn’t assume any particular sensor, it
warns you when two cameras are going to disagree.
Above about 85 we stop worrying. In the 70s, shoot a test
with the actual object and a chart.
Tungsten is the reference and still wins for warm
gems. It is also hot, so keep it away from pearls, opals
and anything with wax or glue in it.
One family of light
Don’t mix a good fixture with a poor one on the same
object. The grade can fix one cast across a frame. It can’t
fix a ruby that is right on its left side and brown on its
right. Put the older panels on the background, where
nobody is buying anything.
Some stones change with the light. Alexandrite goes
from green in daylight to red under tungsten, and some
sapphires shift from blue toward violet. Ask the
specialist which look is the right one, and light for that.
Sparkle needs a point
A big soft source makes metal look rich and kills a
diamond. The flashes of color come from small, hard
light hitting the facets as the stone or the light moves.
Light the setting soft, then bring in one or two small
spots from high and to the side and turn the stone
slowly. Leave the softbox for the gold.
Back issues
Glass cases and reflections, Spring 2026. Shooting
white on white, Winter 2025. $9 each, post free in
the U.S.

--- page 3 of 3 ---
THE CAMERA DEPARTMENT
Summer 2026  |  Quarterly for working crews
22
The Camera Department  |  Summer 2026  |  Quarterly for working crews
The Camera Department
Four times a year, for the people who carry the camera. $32 a year.
ON THE ROAD
Batteries in the cabin: a refresher
Summer is when the gate agents start asking. The basic rule has not moved.
From the kit-room pages
Spare lithium-ion batteries go in the cabin, never in
checked bags. That covers every camera battery that
isn’t fitted to the camera. What you may carry depends
on watt-hours, which are printed on the pack.
100 Wh or less. Allowed without asking the airline,
in reasonable quantity for your own work. This is why
so many V-mounts are 98 Wh.
101 to 160 Wh. You need the airline’s approval, and
the limit is two spares for each traveler. Get the approval
in writing before the day. This is where 150 Wh packs
sit.
Over 160 Wh. Not on a passenger aircraft. Send by
cargo through a company that handles dangerous goods.
Two people can carry two each. One person can’t
carry four because a colleague is meeting them at the
other end.
Cover the contacts or put each pack in its own pouch.
A key across the terminals is how the fires start. Don’t
fly with a pack that is swollen, damaged or under recall.
No airline will take it, and it isn’t a close call.
Carriers can be stricter than the rule, and several in
Asia now want spare packs kept out of the overhead bin
and limit how many you bring. Read your airline’s page
the week you fly, and print it. If you can, travel on 98s
and rent the big packs when you land.
Carry in the cabin bag
Packs in pouches, contacts covered
Printed airline approval for anything over 100 Wh
A list of packs with watt-hours and serial numbers
One charger. The rest can be checked.
```

## camera-crew\_channel\_Jul6-14.txt

[Open the file](inputs/camera-crew_channel_Jul6-14.txt) · text, 2 KB

```
#camera-crew   (export, Mon July 6 to Tue July 14, 2026)

Mon Jul 6
09:12  Sandra King      Morning. Cage is open till 4 all week. Whoever has SDA-07, I want it back.
09:40  Tyler Hart       me, sorry. in my bag
11:05  Kayla Jenkins    Is the K2 open gate update real this time? If I can shoot once and give Kathryn the wide and the vertical I'm in
11:07  Kathryn Tucker   Yes please. Right now the verticals off the wide look soft and I'm cropping people's ears off
11:31  Kayla Jenkins    and which of our lenses can I use for it? I'd want the 18-80 on the shoulder

Tue Jul 7
10:15  Tyler Hart       If we go open gate can I still record to both cards? House rule is double-record and I'm not doing a collector interview on one card
10:18  Tyler Hart       also how long does a 512 last in that mode
14:50  Sandra King      Timecode box 3 is fixed, it was the cable

Wed Jul 8
16:22  Ravi Phillips    Halden have put auto-tracking out for free. Can we have it on all three saleroom PTZs? On a big night I'm riding three heads and the HS40 iris. Would love the auctioneer to look after himself

Thu Jul 9
09:58  Tammy Hernandez  There's a new Orlin 2x macro. Is it worth it for watches or do we stay on the old 100? The throw on that thing is a nightmare
10:02  Tammy Hernandez  And last year's rubies. Marketing sent two films back because the stones looked brown on one side. I had two P2s on the stone and a P1 filling. Has anyone read anything sensible about that

Fri Jul 10
13:37  Ravi Phillips    The K2-B shot from the May evening sale has that crawling pattern all over the LED wall whenever it's wide, and faint bars too. Can we do anything before September
13:44  Tyler Hart       it looked fine in the viewfinder!!

Mon Jul 13
08:55  Sandra King      Register is done as of today. Serials, date codes, the lot. When do I get the K2s to do firmware? I need them all at once and I don't want to do it twice
15:20  Tyler Hart       Hong Kong. How many of the big batteries can Kayla and I carry between us? We had to leave one at the airport in March

Tue Jul 14
09:30  Diane Kealoha    Off from tomorrow until after Labor Day. Clippings are in the folder, page numbers are on them. Be nice to whoever does the Notes
```
