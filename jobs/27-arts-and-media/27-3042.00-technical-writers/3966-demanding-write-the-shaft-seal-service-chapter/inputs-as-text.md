# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CN-0461\_RB\_Panel\_Controls\_Note.pdf

[Open the file](inputs/CN-0461_RB_Panel_Controls_Note.pdf) · PDF, 4 KB

```
LARRABEE PROCESS EQUIPMENT CO.  |  4417 W. Carroll Ave., Chicago, IL 60624
CN-0461
Released 2026-08-31
Page 1
Controls Note CN-0461   RB-Series Control Panel: Isolation, Interlocks
and Gate
A. Boudreaux, Controls Engineering. Released 2026-08-31. Applies to panel E-1 on RB-30, RB-60 and RB-100, S/N
2100 and up.
1. Power
Main disconnect DS-1 is on the door of panel E-1 and takes a padlock in OFF. It feeds everything in the panel: drive,
PLC, operator screen, 24 VDC control power and all output solenoids. There is no second supply.
VT-1 is a permanently mounted absence-of-voltage tester on the panel door, wired to the load side of DS-1. It has its
own battery. Press TEST: steady green = no voltage on any phase. No light, or red = voltage present or test not
completed. Standard on every RB panel in this serial range. The door stays shut.
2. Air
Main air valve MAV-1 is a three-way ball valve and takes a padlock in CLOSED. In CLOSED it blocks plant air and
vents everything downstream through its exhaust. Downstream pressure is zero in about 10 seconds. PSL-1 is an
indicating switch; its dial reads the pressure downstream of MAV-1.
The gate circuit (SV-1) and the purge header (PR-1, FI-1, FI-2) both come off downstream of MAV-1. The purge has
no valve of its own.
3. Agitator START
START is ignored by the PLC unless every permissive below is true. Loss of any one while running stops the agitator.
Permissive
Device
True when
Cover closed
ZS-1
Cover fully down
Air pressure
PSL-1
60 psi or more, falling setpoint
E-stop healthy
ES-1, ES-2
Both pulled out
Drive ready
VFD-1
No fault, speed reference above minimum
Control power
PS-1
24 VDC present
Not in the permissive string: gate position, shaft guards, purge flow.
4. Discharge gate
Tag
Device
Notes
SV-1
5-port, 2-position, single solenoid, spring return
Energized: cylinder drives gate OPEN. De-energized: cylinder
drives gate CLOSED.
CYL-1
Double-acting, 3-1/4 bore
Full stroke in about 1 second at 80 psi
SS-2
Gate selector, CLOSE / OPEN, maintained
After any power-up SV-1 stays off until SS-2 is turned to
CLOSE and then to OPEN.
ES-1, ES-2
E-stop
Drops the drive enable and SV-1
Slide is horizontal. With no air in the cylinder it stays where it was left, but it can be pushed by hand.
5. Speeds
Low 12 rpm, normal 28 rpm, selected on the operator screen. Agitator stops within 4 seconds of STOP.
6. Drive capacitor note
VFD-1 holds a charge after DS-1 is off. Wait time is on the drive label. Matters only if the panel is opened.
```

## Castro\_floor\_packing\_notes\_2026-09-01.eml

[Open the file](inputs/Castro_floor_packing_notes_2026-09-01.eml) · email, 2 KB

```
From: Tyler Castro <tcastro@larrabeeprocess.com>
To: Vikram Kelly <vkelly@larrabeeprocess.com>
Cc: Bryan Ellis <bellis@larrabeeprocess.com>
Date: Tue, 01 Sep 2026 06:52:14 -0500
Subject: RE: how the floor packs a seal

Vikram,

Here's how we do it at final assembly. Same on both ends.

1. Collar goes on first with the bearing. 22 lb-ft on both set screws, then
   paint-mark it. After that nobody loosens the collar for any reason. It is
   what keeps the ribbon off the end plates. If somebody slides the collar they
   will be chasing a scrape for a week.
2. Wipe the bore and the sleeve. Dry. No grease, the packing's slick already
   and half our customers are food.
3. One ring all the way in. Tamping tool, dead blow, a couple of taps till it
   sounds solid.
4. Lantern ring. Flashlight down the purge port, make sure you see the bleed
   hole and not the edge.
5. Rest of the rings, one at a time. That's 4 more on a 60 or a 100, 3 more on
   a 30. Cuts staggered. When they're all in, the last one sits about 1/4 down
   from the face so the gland has something to start in.
6. Gland halves, nuts, 5 on the wrench.
7. Guard on. 30 minutes on the test stand, empty, purge on. Shut down, lock,
   re-torque, done.

Couple of other things since you asked.

- It's one ring then the lantern. I know Marvin says two. I've packed every
  machine that's gone out of here since the spring of '23 and it's one. Tried it
  his way once on a 60 and got no purge at all.

- Gate pin: I had one go out the door with the pin still in. Customer hooked up
  air, hadn't even turned the power on yet, and it bent the pin and cocked the
  slide. So tell them to take it out. Pin hangs on a chain by the gate now.

- On the gate itself a CAUTION is plenty. The worst anybody here ever got was a
  finger.

- Kits: one kit does one end. People order one and call us mad.

Tyler Castro
Final Assembly Lead
Larrabee Process Equipment Co.
```

## ECN-2217\_Seal\_Housing.pdf

[Open the file](inputs/ECN-2217_Seal_Housing.pdf) · PDF, 4 KB

```
LARRABEE PROCESS EQUIPMENT CO.  |  4417 W. Carroll Ave., Chicago, IL 60624
ECN-2217
Form ENG-11 Rev 4
Page 1
Engineering Change Notice   ECN-2217
ECN
2217
Issued
2023-01-18
Originator
B. Ellis
Product line
RB-30, RB-60, RB-100
Class
II (interchangeable)
Disposition of stock
Use up 73120, then 73121
Effectivity
S/N 3350 and up, production
Spares
73121 fills all orders for 73120 from
2023-02-13
Title
Seal housing: move purge port toward the trough.
Reason
Customers running fine product (powdered sugar, 10X; cocoa) report product in the packing next to the trough.
Moving the purge inboard puts clean air closer to the product and shortens the length of sleeve that sees fines.
Change
Characteristic
Model
WAS (73120-xx)
IS (73121-xx)
Purge port centerline, from inner shoulder of
bore
RB-30
1.375
0.875
RB-60
1.375
0.875
RB-100
1.625
1.000
Bore, depth, stud pattern, mounting flange
All
-
No change
Identification
All
Plain outer flange
V-groove, 1/8 wide, machined all
around the OD of the outer (gland)
flange. For shop and stockroom
identification.
Affected items
Item
Affected?
Remarks
Packing ring sets 88410
No
Same section, same ring count
Lantern ring 73140
No
Same part
Gland follower 73150, studs, nuts
No
-
Purge tubing
Production only
Field: existing tube reaches. Re-bend by hand.
Publications
None
Parts interchange. No manual affected.
Field retrofit
Not required
Replace on failure only
Approvals
Engineering
B. Ellis
2023-01-16
Manufacturing
T. Castro
2023-01-17
Service parts
D. Brooks
2023-01-18
Product safety
J. Aguilar
2023-01-18
```

## EDS-7312\_RevD\_Shaft\_Seal\_Data\_Sheet.pdf

[Open the file](inputs/EDS-7312_RevD_Shaft_Seal_Data_Sheet.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
LARRABEE PROCESS EQUIPMENT CO.  |  4417 W. Carroll Ave., Chicago, IL 60624
EDS-7312 Rev D
Released 2026-03-24. Printed copies are for reference.
Page 1
EDS-7312   Engineering Data Sheet: Shaft Seal, RB-Series
Rev
Date
By
Description
A
2014-05-06
B. Ellis
First release
B
2017-10-11
B. Ellis
RB-100 added
C
2023-01-18
B. Ellis
Seal housing 73121 per ECN-2217
D
2026-03-24
B. Ellis
Run-in limits restated as rise over room temperature; gland nut maximum added
1. General
Packed, air-purged shaft seal. One at each end of the agitator shaft (drive end and non-drive end), same parts both
ends. The knife gate, cover and drive are on other sheets. Dimensions in inches, at room temperature, unless noted.
Values are for the current seal housing (73121).
2. Dimensions and quantities, per seal
RB-30
RB-60
RB-100
Shaft sleeve OD (new)
2.500
3.000
3.500
Seal housing bore
3.500
4.000
4.750
Bore depth, housing face to inner shoulder
3.00
3.50
4.125
Packing, square section
1/2
1/2
5/8
Packing rings
4
5
5
Lantern ring width (split, 316 SS)
0.75
0.75
0.75
Purge port centerline, from inner shoulder
0.875
0.875
1.000
Lantern ring radial bleed holes
at mid-width
at mid-width
at mid-width
Gland studs / nuts
2, 1/2-13
4, 1/2-13
4, 1/2-13
Tamping tool
73195-30
73195-60
73195-100
Inner shoulder = trough-side end of the bore. At assembly the centerline of the lantern ring must be within 1/8 of the
purge port centerline. No air gets to the sleeve if the ring covers the port with its solid outer lip or sits past it.
3. Assembly values
Item
Value
Notes
Gland nuts, initial setting
5 lb-ft
Cold. Each nut. Bring up evenly.
Gland nuts, maximum
12 lb-ft
More than this crushes the packing and scores the
sleeve.
Gland nut adjustment
1 flat (1/6 turn)
Each nut, each adjustment.
Follower squareness
1/32 max. difference
Measure the gap at each stud.
Gap, housing face to follower flange, new
packing
1/2 nominal
After the initial setting.
Gap, service limit
1/8
At the limit, no adjustment is left. Replace all packing
in that housing.
Bearing lock collar set screws
22 lb-ft
Set at the factory. Fixes the axial position of the
agitator (ribbon-to-end-plate clearance 1/8). Not
disturbed for seal work.
Sleeve wear limit
0.010 groove depth
Deeper: replace the sleeve (bearing-off job, Chapter
9).
Packing material
Braided PTFE, 21 CFR
177.1550
Self-lubricating. No lubricant or sealant.

--- page 2 of 2 ---
LARRABEE PROCESS EQUIPMENT CO.  |  4417 W. Carroll Ave., Chicago, IL 60624
EDS-7312 Rev D
Released 2026-03-24. Printed copies are for reference.
Page 2
4. Purge air
Item
Value
Plant air supply
80 to 100 psi
Purge regulator PR-1, setting
10 psi (15 psi max.)
Flow at each meter (FI-1 drive end, FI-2 non-drive end)
3 to 5 scfm
Low flow: not acceptable for service
below 2 scfm with PR-1 at 10 psi
Purge must be flowing before product goes in the trough and stay on until the trough is empty and the agitator has
stopped. Without it, fines pack into the seal within minutes. A slight, steady escape of clean air at the follower is
normal. Product at the follower is not.
5. Run-in after packing is replaced
Trough empty. Purge on. Agitator at low speed (12 rpm), 30 minutes continuous. Read the seal housing with an
infrared thermometer at the start and every 10 minutes.
Limit: housing not more than 70°F rise over room temperature. Over the limit: stop, loosen each gland nut 1 flat, let the
housing cool to within 20°F of room temperature, and start the 30 minutes again.
When the run-in is complete and the housing is back within 20°F of room temperature, re-set the gland nuts to the
initial setting. New packing takes a set in the first half hour and the nuts will be loose.
In normal service the housing can reach 160°F surface temperature.
6. Checks in service
Check
Interval
Accept
PR-1 pressure and FI-1 / FI-2 flow
Start of each shift, before loading
Section 4
Product at follower, both ends, seen through guard
Each shift
None
Follower gap and squareness
250 operating hours
Section 3
Sleeve under packing
Each time packing is out
Section 3
7. Notes
7.1 Shaft guards SG-1 and SG-2 are mesh with two captive screws each. The follower, nuts and lock collar are behind
them and cannot be reached with the guard on. The housing can be sighted with an infrared thermometer through the
mesh. Guards are fixed. They are not interlocked.
7.2 Trough cleaning. The grate under the cover is welded. A vacuum nozzle will not reach the bottom of the trough
from above. The bottom is cleaned from below through the open knife gate with the discharge sock off (two band
clamps).
7.3 Gate pin 73190. Holds the knife gate in the open position for the cleaning in 7.2. Positioning pin only. It is not rated
for cylinder thrust (approx. 660 lbf, 3-1/4 bore at 80 psi).
7.4 Packing and lantern ring are split and are replaced with the shaft, bearings and seal housing in place. The seal
housing and sleeve are not split.
```

## Fig\_8-1\_shaft\_seal\_section.png

[Open the file](inputs/Fig_8-1_shaft_seal_section.png) · picture, 126 KB

Picture, 1400 x 1060 pixels (126 KB).

## Fig\_8-2\_isolation\_points.png

[Open the file](inputs/Fig_8-2_isolation_points.png) · picture, 98 KB

Picture, 1400 x 730 pixels (98 KB).

## HS-088\_Hazard\_Summary\_Seal\_Service.pdf

[Open the file](inputs/HS-088_Hazard_Summary_Seal_Service.pdf) · PDF, 4 KB

```
LARRABEE PROCESS EQUIPMENT CO.  |  4417 W. Carroll Ave., Chicago, IL 60624
HS-088
Released 2026-09-02
Page 1
HS-088   Hazard Summary: RB-Series Shaft Seal Service
J. Aguilar, Product Safety. Released 2026-09-02. Source: risk assessment RA-RB-2025, seal service tasks only.
#
Hazard
Where / when
Worst credible harm
If not avoided
1
Contact with agitator while
it turns
Reaching through open discharge
gate, or under cover with ZS-1
defeated
Death; amputation of arm or
hand
Harm will occur
2
Entanglement in agitator
shaft, follower or collar
Shaft guard off, shaft turning
Death; loss of limb
Harm could occur
3
Discharge gate closing
Hand in gate opening when the
cylinder moves
Amputation of fingers or hand
Harm could occur
4
Air-fuel dust cloud ignites
Product dust suspended in air near an
ignition source. Most flours, starches,
sugars, cocoa and many spices are
combustible.
Death; severe burns
Harm could occur
5
Trough entry
Any entry. Engulfment, entrapment,
agitator.
Death
Harm could occur
6
Hot seal housing
During run-in and after operation. To
160°F.
Minor burn
Harm could occur
7
Packing hook slips
Pulling old rings
Puncture or cut to hand, first
aid
Harm could occur
8
Product dust
Opening seal or trough with residue
present
Short-term irritation of eyes,
nose and throat
Harm could occur
9
Electric shock, arc flash
Inside panel E-1. Not opened for seal
work.
Death
Harm could occur
10
Sleeve scored
Hook or metal tool on the sleeve; nuts
over maximum
None. Sleeve replacement.
Damage will occur
11
Gate pin left in
Air put on with pin 73190 in place
None. Bent pin, cylinder rod or
slide.
Damage will occur
12
Foreign material in product
Packing fragments, tools or hardware
left in trough
Customer product loss or
recall. See note 3.
Could occur
Notes
1. Signal words are not assigned here. Publications assigns them per LPE-STD-07.
2. Hazard 5: LPE does not publish entry procedures. The owner decides whether the trough is a permit-required
confined space under 29 CFR 1910.146. No LPE maintenance task needs entry.
3. Hazard 12: many owners run under a food safety plan. They decide cleaning and release of the equipment after
maintenance.
4. Lockout is the owner's program under 29 CFR 1910.147. Our manual gives the energy sources and the
machine-specific steps.
5. Any new safety instruction in a customer manual needs my signature before release.
```

## Interview\_M\_Gardner\_2026-08-27.docx

[Open the file](inputs/Interview_M_Gardner_2026-08-27.docx) · Word document, 40 KB

#### Interview transcript: replacing shaft packing, RB-60

Date: Thursday 27 August 2026, rebuild bay, Carroll Ave.  
With: Marvin Gardner (MG), Senior Field Service Technician  
Interviewer: Vikram Kelly (VK), Technical Publications  
Machine: RB-60, S/N 2874, in for a gearmotor. Marvin repacked the non-drive end while we talked.  
Auto-transcribed, lightly cleaned up. Times are from the recording.

\[00:00:40\] VK: OK, we're recording. Just talk me through it the way you'd do it at a customer's.

\[00:00:47\] MG: All right. So this is a sixty, this is an older one, came out of a spice house in Cicero. Nobody's ever been in this end, you can tell, the paint's still on the nuts. So what I do, I get my light down here, I look at the collar, and I see how much travel's left. This one's all the way home. See, there's nothing between the collar and the housing. You could keep cranking on those nuts till Christmas and you won't squeeze anything.

\[00:01:22\] VK: So that's how you know it needs packing.

\[00:01:25\] MG: That, or it's dusting and you've already tightened it and it's still dusting. Some guys change it every six months no matter what. I'd say six months is about right for a place running two shifts. You want me to just start pulling?

\[00:01:41\] VK: Yeah, go ahead. Well, what about before? Shutting it down.

\[00:01:45\] MG: Right, right. So you run it empty first. Get all the product out, gate open, let the ribbon push it out. Leave your air on while you're doing that, don't shut the air off with product still in there or you'll pack the seal with flour. Then stop it. Kill the disconnect, lock on it, then your air, lock on that. You'll hear a bang from underneath when you throw the disconnect, that's normal, don't let it scare you. Then always, always hit the start button. That's how you prove it's dead. I've been doing this twenty-six years and I hit the button every single time.

\[00:02:31\] VK: And if it doesn't turn over, you're good.

\[00:02:33\] MG: You're good.

\[00:02:38\] MG: Then the guard, two screws, they stay in the guard so you can't lose them. And now you've got all this in front of you. So. Nuts. You back the nuts off, all four. The thirty's only got two. Take them all the way off, put them in your pocket, or in a cup, somewhere that's not the top of the machine. Because they will end up in the product.

\[00:03:10\] MG: And then loosen the collar, slide it back toward the bearing, and it's two halves, so take the two little cap screws out of the split and lift it off. People don't know it's two halves. They call me up, "Marvin, do I have to pull the bearing to get the collar off?" No.

\[00:03:34\] VK: Is that the same size on all of them, the little cap screws?

\[00:03:37\] MG: Quarter-twenty I think. Whatever. Little Allen.

\[00:03:52\] MG: Now the hook. This is a packing hook, it's a corkscrew on a flexible shaft. You want two of them, one on each side. Screw it into the ring, into the middle of the ring, not along the shaft. Because if you drag that across the sleeve, you're done. You've made a groove and it'll leak forever. You should put a big red DANGER on that. That's a eleven-hundred-dollar sleeve and I've seen more of those wrecked by the hook than by anything else. DANGER, do not scratch the sleeve.

\[00:04:33\] VK: Got it. How hard do you pull?

\[00:04:35\] MG: Pretty hard. And your knuckles are right there by the studs, so when it lets go, it lets go. I've got a scar.

\[00:04:50\] MG: OK so there's one. Two. Three. These are cooked. You see it's black? That's not from the product, that's heat. Somebody ran these nuts down with an impact or something. So three, and then here's your lantern ring. It's metal, it's got the little holes. Also two halves. There's a tapped hole in the face of each half, 10-32, you can run a screw in and pull it straight out.

\[00:05:31\] MG: And people stop here. This is the mistake. They see the lantern ring come out and they figure that's it. There's two more behind it. Way in the back. If you leave those in, they're hard as a rock, your new ones don't go in all the way, and nothing lines up. So you count. However many the book says, you lay them on the bench and you count. Five and a lantern on this one.

\[00:06:02\] VK: So three, then the lantern, then two behind it.

\[00:06:05\] MG: Three, lantern, two. That's what comes out, so that's how it goes back. Two in the back, lantern, three in front. I've done hundreds of these. Two, lantern, whatever's left.

\[00:06:20\] MG: On the hundred, with the last two, they're tough to get from out here because the box is deep. So on a hundred I'll go in from the inside. Get the lid up, get in there under the ribbon with a brass rod and a hammer, and you knock them out from behind. Takes five minutes. Versus an hour with the hook.

\[00:06:44\] VK: You get in the trough.

\[00:06:45\] MG: On the hundred there's room. It's locked out. I mean, I'm not telling you to write that. Well, write it how you want. That's how it gets done.

\[00:07:03\] MG: OK, now blow it out. Shop air, get the gun in there and blow all the old junk out of the box, blow it into the tub, blow out the purge hole while you're there. Then a rag. Want it so clean you'd eat off it.

\[00:07:20\] VK: What about all the stuff that goes in the tub?

\[00:07:23\] MG: It falls down to the gate. You open the gate, get up in there from underneath with the vacuum. I had a place get a piece of packing in a batch of pancake mix and that was a very bad week for everybody. So, yeah, get it all out.

\[00:07:41\] VK: So the gate has to be open.

\[00:07:43\] MG: The gate's got to be open, yeah. It's shut now, because, well, it shuts. What I do is turn the air and the power back on, open the gate, and stick a two-by-four in it. There's a pin for it, but the pin always goes missing, or it's bent.

\[00:08:10\] VK: OK. I'll sort that out later.

\[00:08:14\] MG: Now look at the sleeve. Run your fingernail across it. If it catches, that's a groove, and you want to think about a sleeve. But that's the bearing off, that's a whole other day. This one's all right. A little shiny line, that's nothing.

\[00:08:40\] MG: OK, new ones. The kit's precut, they come with the cut in them already. Don't pull it open like this, straight apart. It'll crack, or it'll never close up again. You go sideways, like a key ring. Twist it, over the shaft, twist it back. One at a time. I can't say it enough. People put all five on the shaft and shove them in with the collar. Then the back ones are loose, the front one's crushed, and it leaks in a week. So, one ring. Push it in with the tool. Tamp it, till you feel it stop. Then the next one.

\[00:09:31\] MG: And stagger 'em. The cuts. Don't line 'em up or you've just built a little road for the powder.

\[00:09:40\] VK: Does it need grease?

\[00:09:42\] MG: I put a smear of white grease on the inside. Whatever's on the truck. Helps it slide.

\[00:09:55\] MG: So that's one, that's two. Now lantern ring. Look in the purge hole, with the light. You ought to see the lantern ring in there, the holes. If you're looking at solid metal or at packing, you're wrong. On the tube, you take this fitting off, look right down the hole. There. See it? That's right in the middle.

\[00:10:24\] MG: And then three more. One. Two. Three. And that's flush-ish. And then the collar, both halves, and the nuts. Finger tight. Then I go ten foot-pounds, go around crossways, so it goes in straight. If it's crooked, it'll rub and get hot.

\[00:10:58\] VK: Ten. OK.

\[00:11:00\] MG: Ten. Fifteen on the hundred, because it's bigger.

\[00:11:12\] MG: Then you turn everything back on and you run it. Nothing in it. And I leave the guard off for this part, because you've got to get at it. You're going to see it dusting a little or you're going to feel it getting warm. Put your hand on the box. If you can't hold your hand on it, it's too tight. And you just give the nuts a little, with it turning, one flat, one flat. Keep your sleeves out of there. That's the only way you get it just right, with it turning, because you can feel it.

\[00:11:51\] VK: How long?

\[00:11:52\] MG: Half hour. Forty-five minutes. Have a coffee. Then I hit the nuts again at the end because it always settles.

\[00:12:10\] VK: And hot is what, do you have a number?

\[00:12:13\] MG: I don't know. Sixty over the room, maybe. If I had to give you a number.

\[00:12:25\] MG: And then if it's still dusting I'll turn the purge up. Run it up to twenty, twenty-five pounds. That'll stop anything. Uses a lot of air.

\[00:12:40\] VK: What's it normally at?

\[00:12:42\] MG: Ten. The little regulator there. And then the meters, you want to see the ball up off the bottom, three or so.

\[00:12:58\] VK: What do people get wrong the most?

\[00:13:01\] MG: The most? They don't turn the purge on. Or it's on, but not till after they load, which is the same as off. Then they tighten it till it smokes. And then, I'll tell you, the last couple of years, I get these ones where everything's right. I go out there and I packed it myself, by the book, purge is on, and it's dusting in a week, and the meter's on the bottom. And I can't figure it. I pull it and do it over and move the ring some and it comes right up. I told Bryan about it. I figured it was a bad batch of lantern rings.

\[00:13:44\] VK: Any particular machines?

\[00:13:46\] MG: All over. I had two at the same place, one end was fine, the other end I fought all day. Same machine. You tell me.

\[00:14:02\] VK: Anything else? Two people on it, one on each end?

\[00:14:06\] MG: Sure, we do that, we both put a lock on. Takes about two hours an end, call it, and then the run time. If you do one end and the other end's got an inch of travel or whatever, leave it alone.

\[00:14:24\] VK: And then at the end, guard on, done.

\[00:14:27\] MG: Guard on, everybody out of the way, done. Oh, and tell the operators. I had one start up a machine on me once. Not on me, but, you know. Tell them when you start and tell them when you're finished.

\[00:14:45\] VK: Great. Thanks, Marvin.

\[00:14:47\] MG: You going to make it sound like English?

\[00:14:50\] \[end\]

## LPE-STD-07\_Rev5\_Technical\_Publications\_Standard.docx

[Open the file](inputs/LPE-STD-07_Rev5_Technical_Publications_Standard.docx) · Word document, 40 KB

LPE-STD-07, Rev 5. Owner: Technical Publications (G. Coleman). Applies to all operation, maintenance and installation manuals.

#### 1 Purpose and use

1.1 This standard sets the order, style and terms for LPE manuals. Reviewers check against it.

1.2 You may deviate from a rule when following it would make an instruction unsafe or wrong, or would stop the reader doing the job. Record each deviation in the release note (section 11).

1.3 Write for the person who does the job. Assume a trained industrial mechanic who does not know the machine and may read English as a second language.

#### 2 Order of a service chapter

2.1 A service chapter has these sections, in this order, with these titles:

| **Section** | **Title**                   | **Contents**                                    |
|-------------|-----------------------------|-------------------------------------------------|
| 1           | Description                 | What the assembly is, where it is, how it works |
| 2           | Safety                      | Messages for the full chapter                   |
| 3           | Service Schedule            | Checks and intervals                            |
| 4           | Parts, Tools, and Materials | Part numbers, quantities, special tools         |
| 5           | Procedures                  | See 2.2                                         |
| 6           | Troubleshooting             | See section 10                                  |
| 7           | Specifications              | Dimensions, torques, limits                     |

2.2 In section 5, put procedures in the order the job is done. Start with the machine in normal operation. End with the machine ready for normal operation.

2.3 Number sections to two levels (8.5) and procedures to three (8.5.1). Do not go deeper. Number tables and figures by chapter (Table 8-1, Figure 8-1).

#### 3 Sentences and words

3.1 Use the active voice and the present tense.

3.2 Keep each step to 20 words or fewer. Keep each sentence of description to 25 words or fewer. Keep paragraphs to 6 sentences or fewer.

3.3 Give one topic to each paragraph and one idea to each sentence.

3.4 Use "must" for a requirement. Use "can" for ability or possibility. Do not use "should", "shall", or "may" in customer text.

3.5 Do not use contractions, slang, shop names or company names for people. Do not describe how a person was told something.

3.6 Do not use these words: ensure, utilize, prior to, in order to, proper, properly, adequate, sufficient, as required, as necessary, carefully, simply. If the reader needs a limit, give the limit.

3.7 Do not use noun strings of more than three words.

3.8 Define an abbreviation the first time it appears in a chapter. Device tags (for example, DS-1) go in parentheses after the name.

#### 4 Say it once

4.1 Give each instruction, value and warning in one place. Refer to it from other places by section, table or figure number.

4.2 Do not refer to page numbers.

4.3 If another chapter gives the instruction, refer to that chapter. Do not repeat it.

4.4 If a task is done more than once in a chapter, write it as its own procedure and refer to it each time.

#### 5 Procedures

5.1 Start the title with a verb: "Replace the drive belt", not "Drive belt replacement".

5.2 Before step 1, give the condition the machine must be in and the parts and tools that the procedure uses.

5.3 One action in each step. Two actions can share a step only if they are done at the same time.

5.4 Put the condition before the action: "If the gap is less than ..., replace ...".

5.5 Put the result of a step on its own line below the step. Do not number it.

5.6 No more than 12 steps in a procedure. If there are more, divide the job at a point where it is safe to stop.

5.7 Give limits and acceptance values in the step where the reader needs them, or name the table.

5.8 If models or versions differ only in a value or a quantity, write one procedure and put the differences in a table. If they differ in an action, write the choice as a step. Tell the reader how to know which one is in front of them.

5.9 After the name of a part, give its item number from the figure in parentheses the first time the part appears in each procedure.

#### 6 Safety messages

6.1 Safety messages follow ANSI Z535.6: choice of signal word, content and placement.

6.2 Put messages that apply to the full chapter in section 2. Put a message that applies to one step immediately before that step.

6.3 Do not put an instruction that is part of the job only in a safety message. It must also be a step.

6.4 Do not use a signal word to add emphasis. Too many messages hide the ones that matter.

#### 7 Numbers and units

7.1 Give US customary units first, then SI in parentheses: 22 lb-ft (30 N·m).

7.2 SI units are mm, N·m, kPa, °C and L/min. Round torque, pressure, temperature and flow to the nearest whole unit. Round millimeters to one decimal place, or to two if the inch value has three decimals.

7.3 Fractions in inches stay as fractions. Do not convert nominal thread sizes.

#### 8 Sources

8.1 Values and limits come from released engineering documents: data sheets (EDS), change notices (ECN), controls notes (CN), and hazard summaries (HS).

8.2 Interviews, e-mail and service records are good sources for how a job is done and what goes wrong. They are not a source for a value.

8.3 If a value that the reader needs has no released source, do not print it and do not print a placeholder. List it in the release note.

#### 9 Terms

9.1 Use the approved terms in the RB termbase. One term for one thing, one thing for one term.

9.2 If there is no approved term for a thing that must be named, choose one, define it, use it the same way throughout, and list it in the release note.

9.3 Source documents do not always use approved terms. Find out what the source means before you change the word.

#### 10 Troubleshooting and layout

10.1 A troubleshooting table has three columns: Problem, Possible cause, What to do. For each problem, list causes in order of how often service finds them, most frequent first. "What to do" names a procedure or gives one action.

10.2 Count causes from service records. Count a problem once, by what finally fixed it.

10.3 Page: letter, portrait. Body type 10 point minimum, Arial or Calibri. Margins 0.75 inch minimum. Chapter and page number in the footer (8-1, 8-2). Document number and revision in the header.

10.4 Keep a safety message on the same page as its step. Keep a table row on one page. Repeat header rows.

10.5 Caption every figure and table. Refer to each one in the text before it appears.

#### 11 Release note

11.1 A release note goes to the Technical Publications Manager with each new or revised chapter. One page. It is not part of the manual.

11.2 List what a reviewer must approve or answer before release, the person who must do it, and what the chapter says now. List deviations and new terms.

## OM-4120\_RevF\_Ch2\_extract\_2.4-2.6.pdf

[Open the file](inputs/OM-4120_RevF_Ch2_extract_2.4-2.6.pdf) · PDF, 3 KB

```
LARRABEE PROCESS EQUIPMENT CO.  |  4417 W. Carroll Ave., Chicago, IL 60624
OM-4120 Rev. F
2-5 to 2-6
Page 1
OM-4120 Rev. F   RB-Series Operation and Maintenance Manual
Chapter 2: General Safety (extract, sections 2.4 to 2.6)
APPROVED FOR REV. F, 2026-08-07. Text unchanged from Rev. E.
2.4 Lockout
Lock out the blender before all cleaning, maintenance, and repair. Only an authorized employee may do this
procedure.
1.  Press STOP. Wait until the agitator stops.
2.  Turn the main disconnect (DS-1) to OFF.
3.  Attach your lock and tag to the main disconnect.
4.  Turn the main air valve (MAV-1) to CLOSED.
5.  Attach your lock and tag to the main air valve.
6.  Press START. The agitator must not start.
The blender is now safe to work on. To return the blender to service, remove the locks and tags, open the main air
valve, and turn the main disconnect to ON.
2.5 Personal protective equipment
Wear safety glasses and safety shoes at all times near the blender. Wear cut-resistant gloves when you handle the
agitator or sharp tools. Do not wear gloves, loose clothing, or jewelry near a turning shaft. If dust is present, wear the
respirator that your employer specifies.
2.6 Trough entry
Do not enter the trough. The trough can be a permit-required confined space. Larrabee does not supply entry
procedures. If your employer decides that entry is necessary, your employer's confined space program applies.
```

## RB\_Seal\_Parts\_and\_Service\_Calls.xlsx

[Open the file](inputs/RB_Seal_Parts_and_Service_Calls.xlsx) · Excel workbook, 18 KB

**Sheet: Seal parts**

| Fig. 8-1 item | Part number | Description | RB-30 | RB-60 | RB-100 | Unit | Qty per seal | Stock | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 73121-xx | SEAL HOUSING, SHAFT | 73121-30 | 73121-60 | 73121-100 | ea | 1 | Stock | Supersedes 73120, see ECN-2217 |
|   | 73120-xx | SEAL HOUSING, SHAFT | 73120-30 | 73120-60 | 73120-100 | ea | 1 | Obsolete | Order 73121 |
| 2 | 88410-xx | PACKING RING SET, PTFE, PRECUT | 88410-30 | 88410-60 | 88410-100 | set | 1 | Stock | One set = all the rings for one seal. Lantern ring not included. |
|   | 88400-xx | PACKING RING SET, GRAPHITE | 88400-30 | 88400-60 | 88400-100 | set | 1 | Obsolete | Not for food. Order 88410 |
| 3 | 73140-xx | LANTERN RING, SPLIT, 316 SS | 73140-30 | 73140-60 | 73140-100 | ea | 1 | Stock | Reuse if not bent or cracked |
| 4 | 73150-xx | GLAND FOLLOWER, SPLIT, W/ 2 CAP SCREWS | 73150-30 | 73150-60 | 73150-100 | ea | 1 | Stock |   |
| 5 | 11-0813 | NUT, HEX, 1/2-13, 316 SS | 11-0813 | 11-0813 | 11-0813 | ea | 2 (RB-30), 4 (RB-60, -100) | Stock |   |
| 6 | 11-0844 | STUD, 1/2-13 X 3, 316 SS | 11-0844 | 11-0844 | 11-0844 | ea | 2 (RB-30), 4 (RB-60, -100) | Stock |   |
| 7 | 40-2206 | FITTING, PURGE, 1/4 TUBE X 1/8 NPT | 40-2206 | 40-2206 | 40-2206 | ea | 1 | Stock |   |
| 8 | 73160-xx | SLEEVE, SHAFT, HARDENED | 73160-30 | 73160-60 | 73160-100 | ea | 1 | Stock | Bearing-off job, Ch. 9. List \$1,118 (RB-60) |
| 9 | 72000-xx | SHAFT, AGITATOR | 72000-30 | 72000-60 | 72000-100 | ea | - | Order | Factory |
| 10 | 71010-xx | END PLATE, TROUGH | 71010-30 | 71010-60 | 71010-100 | ea | - | Order | Factory |
| 11 | 60187-xx | COLLAR, LOCK, BEARING, W/ 2 SET SCREWS | 60187-30 | 60187-60 | 60187-100 | ea | 1 | Stock | With bearing |
| 12 | 60180-xx | BEARING, PILLOW BLOCK | 60180-30 | 60180-60 | 60180-100 | ea | 1 | Stock |   |
|   | 73195-xx | TOOL, TAMPING, SPLIT, NYLON | 73195-30 | 73195-60 | 73195-100 | ea | 1 per blender | Stock |   |
|   | 90-0031 | HOOK, PACKING, FLEXIBLE | 90-0031 | 90-0031 | 90-0031 | ea | 2 per blender | Stock |   |
|   | 73190 | PIN, GATE, W/ CHAIN | 73190 | 73190 | 73190 | ea | 1 per blender | Stock | On the machine |
|   | 90-0040 | KIT, LOCKOUT, 2 PADLOCKS + TAGS | 90-0040 | 90-0040 | 90-0040 | ea | - | Stock |   |

**Sheet: 73121 shipped as spares**

| Ship date | Sales order | Part number | Qty | For S/N | End | Ordered as |
|---|---|---|---|---|---|---|
| 2023-06-22 | 48264 | 73121-100 | 1 | 3217 | NDE | 73120-100 |
| 2023-06-26 | 48397 | 73121-30 | 1 | 2363 | DE | 73121-30 |
| 2023-07-06 | 48448 | 73121-30 | 1 | 2191 | NDE | 73121-30 |
| 2024-02-01 | 48565 | 73121-60 | 1 | 2387 | NDE | 73120-60 |
| 2024-03-08 | 48637 | 73121-30 | 1 | 3313 | NDE | 73120-30 |
| 2024-07-19 | 48785 | 73121-60 | 1 | 2619 | NDE | 73120-60 |
| 2024-08-28 | 48850 | 73121-30 | 1 | 2159 | NDE | 73120-30 |
| 2024-10-09 | 48948 | 73121-100 | 1 | 3093 | NDE | 73120-100 |
| 2025-03-21 | 49040 | 73121-60 | 1 | 2623 | DE | 73121-60 |
| 2025-04-08 | 49107 | 73121-100 | 1 | 2834 | NDE | 73120-100 |
| 2025-04-23 | 49236 | 73121-30 | 1 | 3491 | DE | 73121-30 |
| 2025-05-06 | 49270 | 73121-30 | 1 | 3417 | DE | 73121-30 |
| 2025-06-18 | 49303 | 73121-60 | 1 | 2489 | NDE | 73120-60 |
| 2025-06-20 | 49406 | 73121-100 | 1 | 2352 | NDE | 73121-100 |
| 2025-07-07 | 49519 | 73121-60 | 1 | 3357 | DE | 73121-60 |
| 2025-11-06 | 49559 | 73121-60 | 1 | 2344 | DE | 73120-60 |
| 2025-11-10 | 49652 | 73121-30 | 1 | 2370 | DE | 73120-30 |
| 2025-12-19 | 49724 | 73121-30 | 1 | 2603 | DE | 73120-30 |
| 2026-01-08 | 49758 | 73121-60 | 1 | 2275 | DE | 73120-60 |
| 2026-02-09 | 49807 | 73121-100 | 1 | 2481 | DE | 73120-100 |
| 2026-04-29 | 49874 | 73121-30 | 1 | 2663 | NDE | 73120-30 |

**Sheet: Service calls**

| Call no. | Date | Customer | Location | Model | S/N | End | Reported | Tech | Found / done | Prev. call |
|---|---|---|---|---|---|---|---|---|---|---|
| SC-23-001 | 2023-09-05 | Tri-County Ingredients | Joliet, IL | PB-40 | 5311 | NDE | Seal leaking liquid | MG | Mechanical seal faces worn. Replaced 91200 cartridge. |   |
| SC-23-002 | 2023-10-11 | Pilsen Tortilla Mix | Chicago, IL | RB-30 | 3419 |   | Will not start | MG | E-stop 2 pushed in. |   |
| SC-23-003 | 2023-10-12 | Great Bend Flour | Great Bend, KS | RB-60 | 3408 | NDE | Dusting one week after new packing | MG | Gland nuts loose. Took up 2 flats. Leak stopped before I left. |   |
| SC-23-005 | 2023-10-12 | Great Bend Flour | Great Bend, KS | RB-30 | 2363 | DE | Dusting one week after new packing | MG | Took up nuts 1 flat each. Dry after 20 min. |   |
| SC-23-007 | 2023-10-19 | Sandusky Confection | Sandusky, OH | RB-100 | 3415 | DE | Repacked last month, leaking again | MG | Tightened nuts. No dust on a test batch. |   |
| SC-23-010 | 2023-10-26 | Great Bend Flour | Great Bend, KS | RB-60 | 3408 | NDE | Same leak, back again. | MG | Pulled packing. Lantern ring not lined up with purge hole. Repacked with ring moved one place. FI came up to 4. | SC-23-003 |
| SC-23-013 | 2023-10-27 | Marquette Gelatin | Milwaukee, WI | RB-30 | 2674 | NDE | Seal leaking product | RL | Follower bottomed out. 4 years on this set. Repacked. |   |
| SC-23-014 | 2023-10-30 | Great Bend Flour | Great Bend, KS | RB-30 | 2363 | DE | Return. Still dusting at same end. | MG | Looked down purge port, all packing. Moved lantern ring. Dry since. | SC-23-005 |
| SC-23-016 | 2023-10-30 | Sandusky Confection | Sandusky, OH | RB-100 | 3415 | DE | Same leak, back again. | MG | Second time out. Pulled it all, lantern ring sat off the port by half an inch. Moved it. | SC-23-007 |
| SC-23-017 | 2023-11-09 | Wexler Nutrition | Elk Grove Village, IL | RB-30 | 3420 | NDE | No purge flow at one end | RL | Port caked with sugar. Cleaned port and tube. |   |
| SC-23-018 | 2023-11-21 | Hiawatha Pet Foods | Cedar Rapids, IA | RB-30 | 2525 | NDE | Seal leaking product | MG | Sleeve scored, hook marks. Sleeve and packing replaced in rebuild. |   |
| SC-23-021 | 2023-12-15 | Ozark Breading | Springdale, AR | RB-100 | 3217 | NDE | Low purge at one end, other end OK | MG | Port was looking at packing. Restacked. 3.5. |   |
| SC-23-022 | 2023-12-18 | Wexler Nutrition | Elk Grove Village, IL | RB-100 | 3230 |   | VFD fault F004 | DS | Undervoltage, utility dip. Reset. |   |
| SC-24-003 | 2024-01-17 | Great Bend Flour | Great Bend, KS | RB-30 | 2191 | NDE | New packing already leaking | MG | Took up 1 flat all round. OK. |   |
| SC-24-005 | 2024-01-22 | Tri-County Ingredients | Joliet, IL | RB-60 | 2549 |   | Gate slow to close | RL | SV-1 muffler plugged. Replaced. |   |
| SC-24-006 | 2024-02-08 | Great Bend Flour | Great Bend, KS | RB-30 | 2191 | NDE | Not fixed. Dust on floor at same end. | MG | Repacked, moved lantern ring till I could see holes. Leak gone. | SC-24-003 |
| SC-24-008 | 2024-02-19 | Kettle Moraine Soup Base | Waukesha, WI | RB-60 | 2289 | DE | Burning smell at shaft | MG | Nuts too tight. Loosened 1 flat x 2. Runs 25 over room. |   |
| SC-24-011 | 2024-02-28 | Pilsen Tortilla Mix | Chicago, IL | RB-100 | 3456 | NDE | Box too hot to touch | DS | Gland cranked down to stop a leak. Loosened, replaced packing. |   |
| SC-24-012 | 2024-02-29 | St. Croix Cocoa | Hudson, WI | RB-60 | 3439 | NDE | Smoke from seal on startup | DS | Somebody used an impact. Packing cooked. Repacked, set to 5. |   |
| SC-24-014 | 2024-03-01 | Hiawatha Pet Foods | Cedar Rapids, IA | RB-30 | 3008 | DE | Leaking at the collar | RL | Gland nuts loose, never re-set after run-in. Set to 5. OK. |   |
| SC-24-017 | 2024-03-01 | Hiawatha Pet Foods | Cedar Rapids, IA | RB-60 | 3174 | DE | Burning smell at shaft | MG | Over-tight. Loosened 2 flats, cooled off OK. |   |
| SC-24-018 | 2024-03-11 | St. Croix Cocoa | Hudson, WI | RB-60 | 3432 | DE | FI-1 on the bottom | MG | Repacked by customer in May, no flow since. Lantern ring in wrong slot. Restacked. |   |
| SC-24-021 | 2024-03-26 | Ozark Breading | Springdale, AR | RB-60 | 2605 | NDE | Seal dusting worse each week | DS | Gland loose, re-set to spec. Ran one batch clean. |   |
| SC-24-024 | 2024-04-01 | Bluegrass Batter Co. | Louisville, KY | RB-60 | 3380 |   | Gate will not open | MG | Low plant air, 50 psi. Their compressor. |   |
| SC-24-026 | 2024-04-10 | Oconto Dairy Powders | Green Bay, WI | RB-60 | 3451 | DE | Cannot get flow above 1 | MG | Purge tube plugged with product at fitting. Cleaned. |   |
| SC-24-027 | 2024-04-15 | Ozark Breading | Springdale, AR | RB-60 | 2605 | NDE | Not fixed. Dust on floor at same end. | DS | Nice new packing, dusting like crazy. Lantern ring was blanking the port. Restacked. | SC-24-021 |
| SC-24-028 | 2024-05-07 | Ozark Breading | Springdale, AR | RB-30 | 3313 | NDE | Flour on floor under shaft | MG | Nuts backed off. Re-set to 5. OK on test. |   |
| SC-24-029 | 2024-05-24 | Marquette Gelatin | Milwaukee, WI | RB-100 | 3499 |   | Startup assistance | RL | Commissioned. Trained 4. |   |
| SC-24-030 | 2024-05-24 | Ozark Breading | Springdale, AR | RB-30 | 3313 | NDE | Not fixed. Dust on floor at same end. | MG | Meter on the bottom. Repacked, shifted lantern ring over one. Flow 3.5, dry. | SC-24-028 |
| SC-24-031 | 2024-05-31 | Tri-County Ingredients | Joliet, IL | RB-60 | 3405 |   | Annual inspection | RL | Guard SG-2 screw stripped. Replaced. |   |
| SC-24-032 | 2024-07-12 | Wexler Nutrition | Elk Grove Village, IL | RB-60 | 2624 |   | Agitator trips on start | MG | Started under full load. Trained. |   |
| SC-24-035 | 2024-07-29 | Bluegrass Batter Co. | Louisville, KY | RB-60 | 3046 | DE | Flour on floor under shaft | MG | Nuts loose after startup. Re-set. Customer reports OK. |   |
| SC-24-038 | 2024-08-16 | Pilsen Tortilla Mix | Chicago, IL | RB-30 | 3114 |   | Ribbon scraping end plate | DS | Lock collar had been moved. Re-set clearance. |   |
| SC-24-039 | 2024-08-20 | Delmarva Seasonings | Salisbury, MD | RB-30 | 3441 | DE | Burning smell at shaft | MG | Tightened every shift "just in case". Packing black. Repacked. |   |
| SC-24-042 | 2024-09-04 | Great Bend Flour | Great Bend, KS | RB-60 | 3502 | DE | Dust around shaft guard, QA wrote it up | DS | Purge was off. They open it after loading. Showed operator. |   |
| SC-24-043 | 2024-09-11 | Hiawatha Pet Foods | Cedar Rapids, IA | RB-30 | 3463 | NDE | Seal leaking product | MG | Gland loose. Snugged. Good when I left. |   |
| SC-24-045 | 2024-09-20 | Hiawatha Pet Foods | Cedar Rapids, IA | RB-30 | 3463 | NDE | Same leak, back again. | MG | Packing was new. Ring in wrong spot, no air getting in. Re-did it, 4 scfm. | SC-24-043 |
| SC-24-046 | 2024-10-09 | Kettle Moraine Soup Base | Waukesha, WI | RB-100 | 2954 | NDE | Product dusting out at shaft | MG | Purge regulator at zero. Somebody saving air. Set 10. |   |
| SC-24-047 | 2024-10-28 | Ozark Breading | Springdale, AR | RB-30 | 2159 | NDE | Meter ball not moving | MG | Other end fine. This end ring was one off. Moved. 4 scfm. |   |
| SC-24-049 | 2024-11-11 | Pilsen Tortilla Mix | Chicago, IL | RB-60 | 2619 | NDE | Leaks since we repacked it | DS | Lantern ring one ring out of place. Restacked. 3.5 scfm. |   |
| SC-24-052 | 2024-11-25 | Northland Detergents | Duluth, MN | RB-30 | 2706 | NDE | Squeal at shaft then hot | DS | Follower cocked, 1/8 difference side to side. Evened up. |   |
| SC-24-053 | 2024-11-26 | St. Croix Cocoa | Hudson, WI | RB-60 | 3097 |   | Gearmotor noisy | MG | Low oil. Filled. |   |
| SC-24-056 | 2024-12-02 | Great Bend Flour | Great Bend, KS | RB-100 | 3394 | DE | Product on the guard every morning | DS | Loading with no purge. Trained second shift. |   |
| SC-24-059 | 2024-12-20 | Bluegrass Batter Co. | Louisville, KY | RB-30 | 3564 | NDE | Dust around shaft guard, QA wrote it up | RL | Operators turning air off at night with product still in. Explained, cleaned up. |   |
| SC-25-001 | 2025-01-06 | St. Croix Cocoa | Hudson, WI | RB-100 | 3376 | DE | Product on the guard every morning | DS | PR-1 at 2 psi. Set to 10. Dry. |   |
| SC-25-002 | 2025-01-22 | Kettle Moraine Soup Base | Waukesha, WI | RB-100 | 2508 | NDE | Hot seal, they shut it down | MG | Old ring left in. New set would not seat. Cleaned out, repacked. |   |
| SC-25-003 | 2025-01-30 | Hiawatha Pet Foods | Cedar Rapids, IA | RB-60 | 2708 | DE | Dust around shaft guard, QA wrote it up | MG | No travel left. Repacked. |   |
| SC-25-004 | 2025-02-17 | Northland Detergents | Duluth, MN | RB-60 | 2222 | NDE | FI-2 on the bottom | DS | Wet plant air, flour paste in the tube. Cleaned. They are adding a dryer. |   |
| SC-25-006 | 2025-02-27 | Great Bend Flour | Great Bend, KS | RB-100 | 2128 | both | Both purge meters low | MG | Gauge read 10, actual 3. Replaced regulator, set 10. |   |
| SC-25-008 | 2025-03-11 | Tri-County Ingredients | Joliet, IL | RB-100 | 3104 | DE | Paint discolored at seal | MG | 30+ lb-ft on nuts. New packing. |   |
| SC-25-010 | 2025-03-12 | Pilsen Tortilla Mix | Chicago, IL | RB-60 | 2158 | DE | Product dusting out at shaft | MG | Purge not on till mixing starts. Explained. OK now. |   |
| SC-25-011 | 2025-03-14 | Calumet Spice &amp; Seasoning | Hammond, IN | RB-30 | 2147 |   | Bearing noise NDE | RL | Bearing dry. Greased. Quoted replacement. |   |
| SC-25-012 | 2025-03-14 | Calumet Spice &amp; Seasoning | Hammond, IN | PB-40 | 5116 | NDE | Leaking at shaft | RL | Mech seal O-ring. Replaced. |   |
| SC-25-015 | 2025-04-16 | Kettle Moraine Soup Base | Waukesha, WI | RB-60 | 2643 | DE | Seal running hot | MG | Nuts uneven. Squared follower. Temp normal. |   |
| SC-25-018 | 2025-04-23 | Delmarva Seasonings | Salisbury, MD | RB-60 | 3388 | NDE | Powder coming past the seal | DS | Air valve closed during load. Told them purge first, then load. |   |
| SC-25-019 | 2025-05-09 | Oconto Dairy Powders | Green Bay, WI | RB-30 | 3434 | NDE | Burning smell at shaft | MG | Too tight right after repack. Backed off, re-ran 30 min. |   |
| SC-25-020 | 2025-05-22 | Lone Star Fry Coatings | Waco, TX | RB-100 | 3431 | DE | Dust around shaft guard, QA wrote it up | RL | Groove in sleeve, 0.020 deep. Quoted sleeve. |   |
| SC-25-023 | 2025-05-27 | Northland Detergents | Duluth, MN | RB-30 | 2214 | DE | No purge flow at one end | RL | Lantern ring blocking port since last repack. Restacked. |   |
| SC-25-026 | 2025-06-11 | Kettle Moraine Soup Base | Waukesha, WI | RB-60 | 3509 | DE | Flour on floor under shaft | MG | Took up 1 flat twice. Dry. Closed after 2 week call. |   |

… (34 more rows in the original file)

## RB\_Termbase\_EN-US.xlsx

[Open the file](inputs/RB_Termbase_EN-US.xlsx) · Excel workbook, 9 KB

**Sheet: EN-US**

| Approved term | Part of speech | Definition | Do not use | Note |
|---|---|---|---|---|
| agitator | n | The rotating shaft and ribbons that mix the product. | ribbon, auger, screw, blades, paddle | "Ribbon" only when the ribbon itself is meant. |
| agitator shaft | n | The shaft that carries the ribbons. | main shaft, mixer shaft |   |
| authorized employee | n | A person trained and permitted by the employer to lock out the blender. | qualified mechanic, LOTO person | OSHA term. Keep. |
| affected employee | n | A person who operates the blender or works in the area. | operator (when other people are also meant) | OSHA term. Keep. |
| attach | v | To put on a lock, tag or label. | apply, hang |   |
| bearing | n | The pillow block bearing that holds the agitator shaft. | pillow block, block |   |
| bearing lock collar | n | The ring with two set screws that holds the bearing to the agitator shaft. | collar, shaft collar, set collar | "Collar" alone is not approved. See gland follower. |
| bleed hole | n | One of the radial holes in the lantern ring. | weep hole, port |   |
| blender | n | The complete RB-series machine. | mixer, unit, machine, equipment | "Machine" OK in a general statement. |
| clean | v | To remove product, dust or packing fragments. | blow out, wipe down | Name the method. |
| close | v | To move a valve, gate or cover to its closed position. | shut, shut off |   |
| control panel | n | Enclosure E-1. | box, cabinet, MCC |   |
| cover | n | The hinged lid of the trough. | lid, top |   |
| discharge connector | n | The flexible tube between the discharge gate and the customer's container. | sock, boot, sleeve |   |
| discharge gate | n | The sliding plate at the bottom of the trough. | slide, knife gate, valve, slide gate |   |
| drive end | n | The end of the blender with the gearmotor. | DE, motor end |   |
| end plate | n | The flat plate at each end of the trough. | head, end wall |   |
| follower gap | n | The distance between the stuffing box face and the gland follower flange. | travel, take-up, gap |   |
| gate pin | n | The pin that holds the discharge gate open during cleaning. | lock pin, two-by-four, prop |   |
| gate selector | n | The CLOSE/OPEN switch for the discharge gate. | gate switch, SS-2 (alone) |   |
| gearmotor | n | The motor and gear reducer. | drive, motor |   |
| gland follower | n | The split part that pushes the packing into the stuffing box. | collar, gland, packing gland, pusher | Shop and field use "collar" for this part and for the bearing lock collar. |
| gland nut | n | The nut on a gland stud. | follower nut, collar nut |   |
| gland stud | n | The stud that holds the gland follower. | bolt |   |
| grate | n | The welded bars below the cover. | grid, screen |   |
| infrared thermometer | n | - | temp gun, heat gun, IR gun |   |
| install | v | To put a part in its position. | fit, put on, mount |   |
| lantern ring | n | The split metal ring that lets purge air into the packing. | seal cage, spacer, purge ring |   |
| lock out | v | To isolate and lock all energy sources. | tag out, kill, LOTO | Noun: lockout. |
| loosen | v | To turn a fastener so that it holds less tightly. | back off, crack, slack off |   |
| main air valve | n | The valve that isolates plant air from the blender (MAV-1). | air dump, ball valve, dump valve |   |
| main disconnect | n | The switch that isolates electrical power from the blender (DS-1). | breaker, main, the disconnect |   |
| make sure | v | To check that a condition is true. | ensure, verify, confirm, check that |   |
| non-drive end | n | The end of the blender opposite the gearmotor. | NDE, tail end, far end |   |
| operator screen | n | The touch screen on the control panel. | HMI, display |   |
| packing | n | All the packing rings in one stuffing box. | seal, rope, stuffing |   |
| packing fragment | n | A piece of old packing. | junk, debris |   |
| packing hook | n | The flexible tool that removes packing rings. | corkscrew, puller |   |
| packing ring | n | One ring of packing. | ring (alone), coil |   |
| product | n | The material that the blender mixes. | powder, batch, flour, material |   |
| purge air | n | Low-pressure air that keeps product out of the shaft seal. | purge, seal air |   |
| purge flow meter | n | The flow meter for purge air at each end (FI-1, FI-2). | rotameter, the ball |   |
| purge port | n | The hole in the stuffing box where purge air enters. | purge hole, air hole |   |
| purge regulator | n | The regulator that sets purge air pressure (PR-1). | little regulator |   |
| remove | v | To take a part out of its position. | pull, take off, yank |   |
| replace | v | To remove a part and install a new part. | change, change out, swap | Not for putting the same part back. Use install. |
| run-in | n | Operation at low speed, with the trough empty, after packing is replaced. | break-in, burn-in |   |
| shaft guard | n | The mesh guard at each end of the shaft (SG-1, SG-2). | cage, screen |   |
| shaft seal | n | The stuffing box, packing, lantern ring and gland follower as an assembly. | seal (alone), gland |   |
| shaft sleeve | n | The replaceable hard tube on the agitator shaft under the packing. | sleeve (alone), liner |   |
| stop | v | - | shut down, kill | Button name is STOP. |
| stuffing box | n | The housing that holds the packing. | seal housing, box, housing |   |
| tamping tool | n | The split tool that pushes packing rings into the stuffing box. | pusher, driver |   |
| tighten | v | To turn a fastener so that it holds more tightly. | snug, crank, torque (v) | With a torque value: "Tighten to ...". |
| trough | n | The U-shaped tank that holds the product. | tub, tank, bowl, vessel |   |
| voltage tester | n | The absence-of-voltage tester on the control panel (VT-1). | AVT, light |   |
