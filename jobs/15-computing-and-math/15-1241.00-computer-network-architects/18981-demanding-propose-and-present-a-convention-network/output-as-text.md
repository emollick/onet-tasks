# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CRSP26\_Finalist\_Presentation.pptx

[Open the file](output/CRSP26_Finalist_Presentation.pptx) · PowerPoint slides, 139 KB

**Slide 1**

A network that works for every member in the room

Network services for CRSP26, Sand Lake Convention Center  
Finalist presentation to the CRSP review panel, Thursday, March 26, 2026

*Speaker notes:* RONALD OPENS (1 minute). The whole talk is planned at 18 and a half minutes, which leaves some room inside the 20.<br>Good morning, and thank you for having us. Ann, Roy, Priya, it's good to see you, and good to meet your technical colleague.<br>Your RFP asked for a partner who will tell you plainly what will work. So we'll tell you what we recommend, what it will be like for your members, the four things you asked for that we can't promise and what you get in their place, and what we need you to decide.<br>We run the network at Sand Lake every day. Our network architect designed this and will take you through it.<br>\[Hand over to the network architect.\]

---

**Slide 2**

Wireless under the seats, and two fully separate Internet paths

CRSP26 network services  \|  2

8,560

devices online at once in Hall D  
Sixty small pods under the seats, sized for a full house of 6,200

2

separate Internet paths  
Fiber from the west, a radio link from the east roof. Either one carries everything paid for or credit-bearing

\$319,930

for everything required  
\$2,070 below your limit of \$322,000, excluding tax

4

requests we cannot meet as written  
Each has an alternative you can measure

*Speaker notes:* 1 minute 30 seconds<br>Here is the whole recommendation on one page.<br>First, the general session. We put sixty small wireless pods under the chairs in Hall D. Together they hold 8,560 devices at the same time. That is a full house of 6,200, at the number of devices your own members carried in Denver.<br>Second, the Internet. Webcast, check-in, credit kiosks, lead retrieval and polling get two ways out of the building. One is fiber from the west. The other is a radio link from the east tower roof. Nothing connects them outside, so one accident cannot take both.<br>Third, the price. Everything required is in, for 319,930 dollars. That is 2,070 under your limit.<br>And fourth, there are four things in the RFP we have not agreed to as written. I'll go through each one, because you deserve to hear them from us now and not in October.<br>But first, what happened in Denver. It explains most of the design.

---

**Slide 3**

In Denver, phones failed because the network ran out of addresses

CRSP26 network services  \|  3

(chart)

“No Internet” tickets

Sunday

138

Monday

79

Tuesday

4

The list was enlarged on Monday at 21:35.  
CRSP26 has about 65,000 addresses for the 47,000 devices we expect over four days.

*Speaker notes:* 1 minute 45 seconds<br>Before a phone can do anything online, the network has to give it an address. Think of coat-check tickets. Denver had 4,054 tickets.<br>Look at the two flat lines. By eight on Sunday morning every ticket was out, and it stayed that way until a quarter to four in the afternoon. A phone could often get on only when another one left. Monday was nearly the same.<br>On Monday night at 9:35 the provider doubled the list. Tuesday is the amber line. The keynote was smaller, but the network rose to 5,666 devices. And complaints of "no Internet" went from 138 on Sunday and 79 on Monday to 4 on Tuesday.<br>In the opening keynote alone, we estimate about 2,200 devices were in the room with no address. So your members were right, and their phones were fine. The report put this down to device settings. The numbers don't support that.<br>I should be straight about the limits. We did not see the address server's own log, and some complaints were about the welcome page, a separate and smaller problem.<br>For CRSP26 we set aside about 65,000 addresses. We expect about 47,000 different devices over four days, so everyone can have one and keep it.

---

**Slide 4**

A full house on Sunday means 8,560 devices at once

CRSP26 network services  \|  4

6,200  
seats, all filled

1.38  
devices per person, measured on Tuesday and Wednesday in Denver

8,560  
devices connected at once in Hall D

x

=

| Which Denver day you use | Devices per person | For 6,200 seats | What it tells you |
|---|---|---|---|
| Tuesday and Wednesday | 1.38 | 8,560 | Addresses were no longer short |
| Sunday | 0.84 | About 5,200 | The address list was full, so many phones are missing |

*Speaker notes:* 1 minute 15 seconds<br>Everything in Hall D depends on one number: how many devices will be connected at the same time.<br>We took it from your own members. On Tuesday in Denver, after the address problem was fixed, there were 3,961 devices in the hall and 2,870 people. That is 1.38 each: a phone, and for about two in five, something else as well. Wednesday gives the same answer, 1.38. Two days that agree is why I trust it.<br>Multiply by all 6,200 seats and you get 8,560.<br>There is a trap here. If you take the number from Denver's opening day, you get about 5,200. That looks like a saving, and it would let you buy a much cheaper system. But Sunday was the day a lot of phones could not get on. You would be designing the problem back in. So when you compare proposals, ask each firm which day they used.<br>\[Technical reviewer: the split is 34 percent able to use 6 gigahertz. The full working is Table 1 in the proposal and the first backup slide.\]

---

**Slide 5**

Sixty small pods under the seats hold a full house, with twelve to spare

CRSP26 network services  \|  5

Stage

620 seats

620 seats

Kit 1

620 seats

620 seats

Kit 2

620 seats

620 seats

Kit 3

620 seats

620 seats

Kit 4

620 seats

620 seats

Kit 5

8,560 devices supported with every seat filled  
48 pods needed, 60 installed. Six in each block, one for about 103 seats  
5 GHz and 6 GHz. Newer phones move to the emptier band  
Five cable crossings, all in the cross aisle, each under an accessible ramp  
Tested overnight in the final layout. Written results by 06:30 on Sunday

*Speaker notes:* 1 minute 45 seconds<br>This is Hall D from above: the stage, your ten blocks of 620 seats, and the cross aisle in the middle. Each dot is a wireless pod, a low vented box under a chair. There are six in every block, about one for every hundred seats. Most people will never notice one.<br>Why under the seats? Because people and chairs soak up wireless signals. From the ceiling that works against you. From under the chairs it helps: pods across the room don't hear each other, so they can share the same channels, and we fit far more into one hall.<br>The sums need 48. We install 60. If one is kicked or unplugged, its neighbors help, and a technician is in the hall for every keynote.<br>The amber bars are the only places a cable crosses a walkway. There are five, all in the cross aisle, each under a low ramp that a wheelchair can roll over, with a yellow edge.<br>\[Technical reviewer: 22 channels at 5 gigahertz, reused three times, caps us at 66 radios. We leave out the three channels where the venue logged 170 of its 178 radar events last year. At 6 gigahertz the cap is 58, so two pods have that radio off.\]

---

**Slide 6**

Overhead systems run out at about 62 percent of the seats

CRSP26 network services  \|  6

(chart)

Full house: 8,560

Our choice. Works on both bands. Needs one night to install

5 GHz only in October. Its 6 GHz software is due in 2027

5 GHz only. Already in place

Why height hurts: from 52 feet, each radio is heard across the hall, so each channel can be used only twice. Under the seats it can be used three times.  
A fair question for any overhead proposal: how many of its devices rely on 6 GHz, and can that equipment lawfully transmit in October 2026?

*Speaker notes:* 1 minute 30 seconds<br>You may well see overhead systems proposed for this hall, so let me show you why we didn't choose one. Believe me, nobody picks an overnight installation for fun.<br>There is a system already on the catwalk. It's the cheapest choice, 11,200 dollars, with nothing on the floor. But from 52 feet up, each radio is heard across the hall, so channels can be shared only twice. It stops at 5,280 devices. The dashed line is your full house.<br>We could hang a brand new system up there for 88,600. It stops at the same place. The newer 6 gigahertz band should help, but overhead equipment for that band has to check with an FCC-approved system before it transmits. The software for that is planned for early 2027. So in October, that half of the system would be dark.<br>The pods cost 66,250 installed. They hold up to 10,900 with every pod working. We commit to 8,560.<br>If you hear a bigger number for an overhead system, two good questions are: how many of those devices are on 6 gigahertz, and is that equipment authorized to transmit in October 2026?

---

**Slide 7**

For a member, Sunday morning should feel ordinary

CRSP26 network services  \|  7

| When | What she does | What is different from Denver |
|---|---|---|
| 07:40 | Picks “CRSP26” on her phone. No password, no app | An address for every device |
| 07:41 | Sees your welcome page and sponsor, once | Sign-in lasts the whole Congress |
| 08:25 | Takes a seat among 6,200 people and stays connected | A pod under about every hundredth chair |
| 09:00 | Answers a live poll. Her credit is recorded | Polling goes ahead of all browsing |
| 10:00 | Walks to the exhibition, still on the same network | One name in every hall and corridor |

At home, a colleague is watching the webcast. If the fiber is cut, it moves to the second path within a minute.

*Speaker notes:* 1 minute 15 seconds<br>Let me leave the engineering and walk in with one of your members. Call her Dr. Lopez.<br>She arrives at twenty to eight and picks CRSP26 on her phone. No password, no app. She sees your welcome page and your sponsor, once, and that's it for the week.<br>She finds her seat among 6,200 people. Her phone gets an address straight away, because there are plenty.<br>At nine the speaker opens a poll. She taps an answer. Polling goes ahead of everybody's browsing, so it isn't stuck behind somebody's photos. Her credit is recorded.<br>At ten everyone stands up and heads for the exhibition. Same name, same connection.<br>What I can't offer her is a guaranteed speed for a video at every seat at once. I'll come back to that. What I can offer is that her phone connects, her answer counts, and the webcast her colleague paid for at home stays up.<br>If members don't talk about the Wi-Fi at all, we have done it right.

---

**Slide 8**

Two Internet paths that share nothing outside the building

CRSP26 network services  \|  8

Sand Lake Convention Center

West core room  
switch, firewall,  
router

East core room  
switch, firewall,  
router

joined by two fiber routes

Path 1  
Lumenor fiber  
10 Gbps

Universal Blvd:  
cable, manholes,  
west entrance

Not used  
Gulfline, 10 Gbps

It rents two strands inside the Lumenor cable.  
One cut on Universal Blvd stops both.

Path 2  
Microwave link  
1.5 Gbps

East tower roof:  
4.3 miles by radio  
to downtown hub

Shares no cable, conduit,  
manhole or entrance with Path 1.

| If the fiber is cut |   | What members and viewers notice |
|---|---|---|
| Services you named need | 324 Mbps | They carry on after a switch of under 60 seconds |
| Backup in the heaviest rain | 600 Mbps | General browsing slows until the fiber is back |

*Speaker notes:* 2 minutes 15 seconds. This is the slide to slow down on.<br>This is the part of the design that protects what people have paid for: the webcast, credits, check-in and lead retrieval.<br>On the left, in navy: a 10 gigabit fiber under Universal Boulevard into the west side. That is the everyday path.<br>On the right, in teal: a licensed radio link from the east tower roof to a hub downtown, four miles away. It comes in through the roof, into a different room, with its own switch and firewall. If the fiber is cut, traffic moves across by itself within 60 seconds.<br>Now the red box, and it's one I want you to hear from us. The building already has a second circuit from a different company, Gulfline. It lands in a different room. On the standard network diagram it looks like the perfect backup, and it would have been 13,300 dollars cheaper. But we went through the cable records. Between the street and the building, Gulfline has no cable of its own. It rents two strands inside the Lumenor cable. One backhoe stops both. You asked for two paths that don't share a cable, so we can't honestly offer you that one.<br>The radio link is smaller, and it feels heavy rain. In the worst of it, it slows to about 600 megabits. Everything you listed needs about 324. So on the backup, browsing slows down. Webcast, check-in, kiosks, lead retrieval and polling do not.<br>We looked at brand new fiber into the east side as well. It would not be finished until about December.

---

**Slide 9**

Hall D is built in one night, with three hours to spare

CRSP26 network services  \|  9

23:00

01:00

02:30

05:30

07:30

Floor open to us

Crews place five kits

Walk test and tuning

Spare time

Clean, checks, doors

Hall D floor open: 6.5 hours

5 crews, 2 h

90 min

3 hours in hand

Sweep

Doors

Final clean 05:30  
Fire Marshal 06:00

If rehearsal runs late: we can start as late as 02:00 and still finish.  
If two crews cannot come: three crews still finish testing by 04:30.  
What we need: no other trade on the Hall D floor from 01:00 to 02:30.

*Speaker notes:* 1 minute 15 seconds<br>The pods have one real cost: a night's work. This is how we've planned it.<br>Your own schedule gives other trades the Hall D floor from eleven on Saturday night until half past five on Sunday morning. Pods go in after the chairs are set, so this is the only window.<br>One crew would need ten hours. So we bring five crews, one for each section, working side by side. They're done by one in the morning. Then 90 minutes of walking the hall, testing 60 seats across all ten blocks. That takes us to half past two.<br>That leaves three hours in hand. If rehearsal runs late, we can start as late as two in the morning and still finish. If two crews didn't show up at all, we would still be done by half past four. The price is the same.<br>Priya has written results by 6:30, an hour before doors.<br>We need one thing from you: the floor to ourselves for that window, and above all for the 90 minutes of testing.

---

**Slide 10**

Four things we cannot do as you asked, and what you get in their place

CRSP26 network services  \|  10

| You asked for | Why we cannot | What you get | How you check it |
|---|---|---|---|
| 5 Mbps at every seat at once (R‑03) | That is 31 Gbps. The hall can carry about 12, the circuit 10 | 8,560 devices connected, with 25% more room than Denver’s busiest quarter hour used | 60-seat test before doors; counts by noon each day |
| Disable other networks (R‑13) | Federal law forbids it, for you and for us | We find them, visit within 30 minutes and ask. Clear rules in the exhibitor manual | A log every evening |
| Overnight staff on site (R‑22) | \$18,200 would exceed your limit | Monitoring all night, with an engineer on call | Overnight alert log each morning |
| Track phones by booth (R‑25) | Location is only good to 16 to 33 feet, and people would not have agreed | Device counts by hall, every quarter hour, with no identities | In the report by November 4 |

*Speaker notes:* 2 minutes 30 seconds<br>You asked us to be plain about this, so here are all four.<br>Five megabits at every seat, all at once. That adds up to 31 gigabits. The hall can carry about 12, and the circuit is 10. I don't believe anyone can do this in that room, and if a firm tells you they can, please ask to see the arithmetic. What we commit to is every one of 8,560 devices connected, with room for a quarter more use than Denver's busiest fifteen minutes. You can check it: a seat test before doors, and a count by noon every day.<br>Shutting down other people's hotspots. Federal law doesn't allow it, for us or for you, and the FCC has fined venues and network companies. We find them, we go and talk to them within 30 minutes, and we give you a log every evening. Better still, we help you write the rule into the exhibitor manual in July.<br>Overnight staff. Roy, you wanted to see this by itself. It's 18,200 dollars for seven nights, and it would take us over your limit. My honest view is that you don't need it. The network is watched all night from our operations center, and an engineer is on call.<br>Tracking every phone by booth. We do sell this. We're not offering it, because the numbers would be wrong. Phones that haven't joined disguise their identity: Denver logged 31,000 identities for 7,900 people. And it can only place a phone to within 16 to 33 feet, in a hall of ten-foot booths. Those people also never agreed to it. You'll have counts by hall, every fifteen minutes, with no personal data. For booths, use lead-retrieval scans. Those people chose to be counted.

---

**Slide 11**

Everything required for \$319,930, under your \$322,000 limit

CRSP26 network services  \|  11

| Line | Description | Price |
|---|---|---|
| 1 | Base network, venue-wide wireless and device counts | \$98,300 |
| 2 | Hall D wireless, installed and tested | \$73,650 |
| 3 | Two Internet paths | \$48,800 |
| 4 | 148 wired connections | \$43,660 |
| 5 | Webcast network | \$6,500 |
| 6 | On-site staff, 36 person-days | \$40,920 |
| 7 | Round-the-clock monitoring | \$4,200 |
| 8 | Welcome page | \$3,900 |
|   | Total offer, excluding tax | \$319,930 |

Unit prices and quantities are in Attachment A and on a backup slide.  
Not in the total: overnight staff on site (R‑22). \$18,200 for seven nights, or \$2,600 a night. We do not recommend it.  
Adding all seven nights would bring the total to \$338,130, above your limit.

*Speaker notes:* 1 minute<br>Roy, this follows your price form line by line, and the quantities and unit prices are in Attachment A.<br>Three lines to point out. Hall D, at 73,650, is where the opening keynote succeeds or fails. The Internet line, 48,800, includes 27,800 for the second path. Wired connections are 148, with the eight extra registration counters from Addendum 2.<br>The total is 319,930 dollars, excluding tax. These are our standard rates for the building, the same for every customer.<br>The only thing outside the total is overnight staff, 18,200 for all seven nights, or 2,600 for any one night. If you ever wanted just the three show nights, that would be 7,800. We don't recommend it, and it would need your approval above the limit.

---

**Slide 12**

Five decisions we need from you, starting on April 17

CRSP26 network services  \|  12

| By | Your decision | Why then |
|---|---|---|
| April 17 | Accept the four alternatives. Yes or no on overnight staff | So the contract says what we will do |
| May 1 | Sign the contract | The second path takes 60 days from order |
| July 6 | Approve the wireless wording for exhibitors | That is the day the manual goes out |
| September 18 | Send the seating drawing, polling and webcast details, artwork | We plan each pod around your seats |
| September 25 | Reserve the Hall D floor for us overnight on October 17, and agree that pods come out before chairs on October 21 | Crews are booked three weeks ahead |

*Speaker notes:* 1 minute 30 seconds<br>To finish, here is what we need you to decide, and when.<br>With the award, on April 17, we'd like your agreement to the four alternatives, and a yes or no on overnight staff.<br>By May 1, a signed contract. We know your board meets on April 30. The second Internet path takes 60 days, and we can't order it before you sign. If you sign by May 1 it's ready to install on June 30 and tested by the end of July. That leaves more than ten weeks in hand.<br>By July 6, your approval of the wireless wording in the exhibitor manual. You'll have our draft on June 12.<br>By September 18, the final seating drawing, the polling and webcast details, and the sponsor's artwork.<br>And by September 25, your production partner and general contractor confirm that Hall D is ours overnight on October 17, and that our pods come out before the chairs do on the 21st.<br>If you do those five things, your members can walk into the opening keynote, open their phones and take part. That is what we would like to do for you.<br>Thank you. Ronald and I are glad to take your questions.

---

**Slide 13**

How the 60 pods were sized

Backup  \|  CRSP26 network services  \|  13

|   | 5 GHz | 6 GHz |
|---|---|---|
| Devices, full house | 5,650 (66 percent) | 2,910 (34 percent) |
| Needed at 120 devices per radio | 48 radios | 25 radios |
| Needed for traffic, 0.375 Mbps each | 29 radios (75 Mbps per radio) | 9 radios (130 Mbps per radio) |
| Plus 10 percent, in kits of 12 | 53, so 60 pods in five kits | Covered by the same pods |
| Channels and reuse | 22 x 20 MHz, used 3 times | 29 x 40 MHz, used 2 times |
| Most radios the hall can use | 66 | 58 |
| Installed and on | 60 | 58 |
| Load on each, full house | 94 devices, 35 Mbps | 50 devices, 19 Mbps |

*Speaker notes:* Use this if the technical reviewer asks for the working. It matches Table 1 in the proposal. The planning values come from our own measurements at 31 events from 2022 to 2025. They are shared by everyone on a radio and are not a speed for one phone.<br>Sensitivity: 60 pods hold 7,200 devices at 5 GHz. That means the design still holds 8,560 if only 16 percent of devices use 6 GHz. In Denver 34 percent could.<br>Why not a sixth kit: 72 radios would exceed the limit of 66, and the extra ones would interfere.

---

**Slide 14**

The second Internet path: four choices compared

Backup  \|  CRSP26 network services  \|  14

| Choice | Separate from the fiber? | Ready by October 14? | Enough? | Price |
|---|---|---|---|---|
| Licensed microwave (chosen) | Yes. East tower roof | Yes. June 30 | Yes. At least 600 Mbps in heavy rain; 324 needed | \$27,800 |
| Existing Gulfline circuit | No. Inside the Lumenor cable | Yes | Yes, until that cable is cut | \$14,500 |
| New fiber, east side | Yes | No. About December 1 | Yes | \$71,400 |
| Bonded cellular | Yes | Yes | No. 150 to 300 Mbps at best, no guarantee | \$6,900 |

*Speaker notes:* Use this if asked about the Gulfline circuit, about fiber, or about cellular.<br>Fiber timing: 25 business days for the county permit, then 120 business days to build, from a May 1 order. That is about December 1. The carrier offers no faster option.<br>The 324 Mbps is 72 webcast, 102 registration, check-in and kiosks, 64 lead retrieval and 86 polling. The webcast figure comes from the RFP. The rest are our planning allowances.<br>If asked whether both paths could fail together: yes, it is possible, and Internet service would stop. They share no route, entrance or carrier, so we know of no single event that would do it.

---

**Slide 15**

What keeps running when something fails

Backup  \|  CRSP26 network services  \|  15

| If this fails | What happens | What people notice |
|---|---|---|
| Fiber, path 1 | Traffic moves to the radio link within 60 seconds | Browsing is slower |
| Radio link, path 2 | The fiber carries everything | Nothing |
| One core switch | Every area is also wired to the other | Nothing lasting |
| One firewall or router | The other takes over, already in step | If it is the west one, browsing is slower |
| One pod in Hall D | Nearby pods take its devices; technician alerted | Little or nothing |

*Speaker notes:* Use this for questions on R-17, R-18 and R-19.<br>Failover at the venue was last tested on September 3, 2025, in 11 seconds, between the two existing circuits. It has not yet been tested with the microwave link, which is not built. We commit to 60 seconds and will test by July 31 and again on October 16. CRSP is welcome to watch.<br>Equipment rooms have 45 minutes of battery and a generator.

---

**Slide 16**

Radar drives us off three channels, so we leave them out from the start

Backup  \|  CRSP26 network services  \|  16

(chart)

170 of 178 radar events were on channels 120, 124 and 128  
Each one makes a radio move and drops everyone on it  
We use the other 22 channels, which sets a limit of 66 pods. We install 60

*Speaker notes:* For the technical reviewer.<br>When a radio hears radar it must leave the channel at once, and everyone connected to it is dropped. The venue controller logged 178 of these in the 12 months to February 2026. 170 were on channels 120, 124 and 128, which share spectrum with airport weather radar. 39 of the 41 in Hall D were on those three.<br>Leaving them out takes us from 25 channels to 22, and the ceiling from 75 pods to 66. We would rather plan on 22 that stay up.

---

**Slide 17**

Price detail

Backup  \|  CRSP26 network services  \|  17

| Line | Item | Quantity | Unit price | Price |
|---|---|---|---|---|
| 1 | Base network | 1 event | \$92,500 | \$92,500 |
| 1 | Device counts by area and quarter hour | 1 event | \$5,800 | \$5,800 |
| 2 | In-seat pod kits, 12 pods each | 5 kits | \$9,850 | \$49,250 |
| 2 | Overnight installation and daytime removal | 5 kits | \$3,400 | \$17,000 |
| 2 | Capacity model, walk test in final layout, written results | 1 event | \$7,400 | \$7,400 |
| 3 | Path 1: Lumenor Fiber, 10 Gbps | 1 event | \$21,000 | \$21,000 |
| 3 | Path 2: Citrus Ridge Wireless licensed microwave, 1.5 Gbps, installed and removed | 1 event | \$27,800 | \$27,800 |
| 4 | Wired connection, installed and removed | 148 | \$295 | \$43,660 |
| 5 | Webcast network, with engineer at rehearsal | 1 event | \$6,500 | \$6,500 |
| 6 | Network engineers: 4 days x 1, then 4 days x 2 | 12 person-days | \$1,450 | \$17,400 |
| 6 | Network technicians: 4 days x 2, then 4 days x 4 | 24 person-days | \$980 | \$23,520 |
| 7 | Round-the-clock monitoring, October 14 to 21 | 1 event | \$4,200 | \$4,200 |
| 8 | Welcome page | 1 event | \$3,900 | \$3,900 |
|   | Total offer |   |   | \$319,930 |

*Speaker notes:* Use this for questions on quantities and unit prices. It matches Attachment A in the proposal. Prices exclude tax and hold through May 10, 2026.

## CRSP26\_Network\_Services\_Proposal.docx

[Open the file](output/CRSP26_Network_Services_Proposal.docx) · Word document, 732 KB

(picture: Calloway Exposition Technologies logo)

**Proposal**

Network Services for CRSP26

A network that works for every member in the room, and a plain account of what it will and will not do

[TABLE]

**Contents**

Cover letter [2](#letter)

1\. Executive summary [3](#executive-summary)

2\. Proposed design [4](#proposed-design)

3\. Alternatives considered [9](#alternatives-considered)

4\. Operating plan and schedule [11](#operating-plan-and-schedule)

5\. Compliance matrix [14](#compliance-matrix)

Attachment A. Price form [16](#attachment-a.-price-form)

Attachment B. Exceptions schedule [18](#attachment-b.-exceptions-schedule)

(picture: Calloway Exposition Technologies logo)

March 19, 2026

Priya Wheeler  
Director of Meetings and Exhibits  
Congress of Respiratory and Sleep Professionals

Dear Priya,

Thank you for including us in your final three, and for sharing the Denver files so openly. Your board asked for a partner who will tell you plainly what will work. That is what we have tried to do here.

Your members were not imagining it last year. On Sunday and Monday the Denver network ran out of addresses, the numbers every phone needs before it can do anything online. From 8:00 on Sunday morning, a phone could often join only when another phone left. Restarting it did not help. We explain the evidence in Section 2, and we have designed CRSP26 so it cannot happen the same way again.

For a full house of 6,200 in Hall D, we propose small wireless pods under the seats, sized for 8,560 devices at once. For the services your members and exhibitors pay for, we propose two Internet paths that share nothing between the street and the building. One of them is new. The two circuits already in the building look separate on paper but run in the same cable, so we are not offering them as your two paths.

Our offer is **\$319,930**, excluding tax, which is \$2,070 below your not-to-exceed amount. It meets 22 of your 26 requirements, some with a clarification. We cannot do four as they are written, and we say so in Attachment B with something measurable in place of each: 5 Mbps for every seat at once, disabling other people’s wireless networks, overnight staffing within the price, and tracking phones booth by booth.

Two dates matter. The new Internet path takes 60 days to arrive, so we will order it the day you sign, by May 1. And we need the Hall D floor to ourselves from 23:00 on Saturday, October 17. Section 4 lists everything we need from you and when.

We run the network at Sand Lake every day, and we would be proud to run it for your members. I look forward to seeing you and the panel on March 26.

Sincerely,

**Ronald Hicks**  
Calloway Exposition Technologies  
rhicks@callowayexpotech.com

#### 1. Executive summary

**We recommend in-seat wireless for the general session and two truly separate Internet paths for everything that is paid for or carries credit.** The whole offer is \$319,930, against a limit of \$322,000.

##### What will be different from Denver

In Denver the address list had room for 4,054 devices. It was full from 8:00 to 15:45 on Sunday and for nearly the same hours on Monday. It was enlarged on Monday night, and “no Internet” tickets fell from 79 on Monday to 4 on Tuesday. CRSP26 will have about 65,000 addresses, more than the 47,000 different devices we expect over four days.

##### What we will provide

|                     | **Our commitment**                                                                                                                                                                                                                         |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **General session** | 60 wireless pods under the seats in Hall D, supporting **8,560 devices at once**: 1.38 devices for each of 6,200 seats, the rate measured in Denver. Tested overnight in the final layout, with written results to you by 06:30 on Sunday. |
| **Attendee Wi-Fi**  | One open network name everywhere. No password, no app. In Hall D it is on both 5 GHz and 6 GHz.                                                                                                                                            |
| **Internet**        | 10 Gbps fiber from the west. 1.5 Gbps licensed microwave from the East tower roof. Automatic failover within 60 seconds. Either path alone carries webcast, registration, check-in, CME kiosks, lead retrieval and polling.                |
| **Operations**      | The staffing you specified, round-the-clock monitoring, and the post-event report in 10 business days rather than 15.                                                                                                                      |

##### Where we cannot do what you asked

| **Requirement**                       | **What we offer in its place**                                                                                                        |
|---------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| **R-03 5 Mbps at every seat at once** | Room for all 8,560 devices at 25 percent more than the average device used in Denver’s busiest quarter hour. Seat tests before doors. |
| **R-13 Disabling other networks**     | Federal rules forbid it. We find them, visit the booth and ask, and help you set the rule in the exhibitor manual.                    |
| **R-22 Overnight staff on site**      | Not in the total. Remote monitoring and an engineer on call are. Seven nights would cost \$18,200 as an option.                       |
| **R-25 Tracking phones by booth**     | The numbers would be wrong, and the people counted would not have agreed. You get device counts by hall and quarter hour.             |

**What we need from CRSP:** your agreement to these four alternatives, a signed contract by May 1, and the Hall D floor reserved for us overnight on October 17.

#### 2. Proposed design

Figure 1 shows the whole network. We operate the Sand Lake network, so most of it is in place and in daily use. What we add for CRSP26 is the wireless system in Hall D, the second Internet path, your wired connections and the webcast network.

(picture: Diagram: two Internet paths enter two core rooms, which are joined by two fiber routes and each connect to Hall D, Halls A to C, Level 2 and the North Concourse.)

**Figure 1.** The CRSP26 network. Either core room can carry the building.

##### 2.1 What went wrong in Denver, and what changes (R-09)

Every device needs an address from the network before it can load a page. Denver’s list had room for 4,054. The provider’s own export shows that limit being reached and held.

(picture: Line chart: Sunday and Monday are flat at about 4,050 devices from morning until 15:45, at the 4,054 address limit. Tuesday rises to 5,666 after the list was enlarged.)

**Figure 2.** CRSP25 devices holding an address, all areas, by quarter hour. Source: last year’s provider’s export.

- **It stopped at the limit.** From 8:00 to 15:45 on Sunday, all 32 readings fell between 4,042 and 4,051. Crowds do not behave that evenly. A full list does.

- **The change fixed it.** The list was doubled at 21:35 on Monday. On Tuesday the keynote was smaller, yet the network held 5,666 devices at its peak. Tickets for “no Internet” or “no IP address” went from 138 and 79 to 4 and 2.

- **The keynote was hit hardest.** On Tuesday and Wednesday there were 1.38 devices connected for each person in the hall. On Sunday there were 0.84. We estimate that about 2,200 devices in the opening keynote had no address.

The provider’s report puts these tickets down to personal device settings. The data does not support that. We did not receive the address server’s own log, so we cannot account for every ticket, and a smaller number (31 on Sunday, 22 on Monday) concerned the welcome page instead.

**What we do differently.** The attendee range for CRSP26 is set to about 65,000 addresses. Denver saw 31,460 different device addresses in four days; scaled to 11,800 attendees that is about 47,000, so there is an address for every one of them even if none is ever handed back. The building’s normal setting, about 8,200, would not have been enough for your opening keynote, so this is a change we make for you. We watch the count live and commit that the list will never be more than half full. The welcome page sign-in is set to last the whole Congress, so most members see it once.

##### 2.2 How many devices Hall D must support (R-02)

**8,560 devices at the same time, with every seat filled.** Table 1 shows how we got there. We used Tuesday’s figures because Sunday’s and Monday’s were held down by the full address list.

| **Step**                                       | **Figures**                                                                                               | **Result**    |
|------------------------------------------------|-----------------------------------------------------------------------------------------------------------|---------------|
| **Devices per person**                         | 3,961 devices ÷ 2,870 people, Tuesday 09:15. Wednesday gives the same: 3,050 ÷ 2,210                      | 1.38          |
| **Full house on Sunday**                       | 6,200 seats x 1.38, rounded up                                                                            | 8,560 devices |
| **Able to use 6 GHz**                          | 34 percent of devices, from Denver’s records                                                              | 2,910         |
| **On 5 GHz**                                   | The other 66 percent                                                                                      | 5,650         |
| **Traffic**                                    | 0.300 Mbps average per device in the busiest quarter hour, plus 25 percent for growth: 0.375 Mbps x 8,560 | 3.2 Gbps      |
| **5 GHz radios needed**                        | 5,650 ÷ 120 devices per radio. (For traffic alone: 29.)                                                   | 48            |
| **6 GHz radios needed**                        | 2,910 ÷ 120 devices per radio. (For traffic alone: 9.)                                                    | 25            |
| **With 10 percent spare, in whole kits of 12** | 48 x 1.1 = 53, rounded up to five kits                                                                    | 60 pods       |

Table 1. Sizing Hall D. The planning values (120 devices per radio; 75 Mbps shared per 5 GHz radio and 130 Mbps per 6 GHz radio) come from our own measurements at 31 events between 2022 and 2025. They are shared by everyone on the radio and are not a speed for one phone.

With 60 pods installed and 48 needed, we have room for error. If fewer people than expected use 6 GHz, the design still holds 8,560 devices as long as at least 16 percent do. In Denver 34 percent had phones that could.

##### 2.3 Wireless under the seats (R-01, R-05)

(picture: Plan of Hall D: stage at top, two ranks of five seating blocks, six pods in each block, five kits each covering one front and one back block, and five ramps across the cross aisle.)

**Figure 3.** Hall D in ten blocks of 620 seats. Dots are pods, six to a block; dashed lines are kits of 12; amber bars are cable ramps across the 20-foot cross aisle. Positions are indicative until your final seating drawing.

Each pod is a low, vented enclosure under a chair, about one for every 103 seats. Bodies and chairs soak up the signal. Overhead that is a problem; under the seats it helps, because pods in different parts of the hall can use the same channel without hearing each other. That is how we get enough capacity into one room.

Each kit covers a front block and the back block behind it, and plugs into a floor pocket with its own fiber and power. That leaves one cable crossing per kit, all in the cross aisle, each under a ramp with a 1:12 slope and a yellow edge. Side aisles and exits stay clear. One technician stays with Hall D through every keynote.

[TABLE]

##### 2.4 One open network, kept private (R-04, R-07, R-08, R-10, R-26)

Members see one name, for example “CRSP26”, choose it, and see your welcome page with the sponsor’s artwork and your terms. There is no password and no app.

There is one clarification. Industry rules do not allow a completely unencrypted network on 6 GHz. There we use **Enhanced Open**, which needs no password and shows the member nothing different, but encrypts the connection in the background. Phones that support it use it automatically. Older phones join the same name on 5 GHz in the ordinary way. 6 GHz is offered in Hall D, as you asked; the rest of the building is on 2.4 and 5 GHz.

- **Polling first.** Live polling shares the second priority level with registration and check-in, below webcast and above all browsing. We need your polling supplier’s server addresses so we can recognize its traffic.

- **Kept apart.** Attendee devices cannot reach one another, and the firewall blocks them from every CRSP system.

- **Not kept.** Connection records are deleted 30 days after the Congress, by November 20, 2026, and are never sold or shared. We will confirm the deletion to you in writing.

[TABLE]

##### 2.5 Exhibition and wired connections (R-11, R-12, R-13)

**Lead retrieval** has its own WPA2 network in Halls A to C on 2.4 and 5 GHz, with room for about 1,000 devices against your 640 handhelds. **Wired connections** total 148, with registration raised to 52 as in Addendum 2; each port is labeled and tested. **House wireless** in Halls A to C is rated for 10,500 devices. Denver’s busiest exhibition reading, 4,191, scaled to your larger attendance is about 6,300.

**Other people’s networks.** You asked us to detect and disable unauthorized networks, including personal hotspots. We can detect them. We may not disable them: jamming or disconnecting someone else’s Wi-Fi breaks federal law (Section 333 of the Communications Act), and the FCC has fined hotels and convention network operators for it. That risk would reach CRSP too. Section 4.4 sets out what we do instead.

##### 2.6 Internet and resilience (R-16 to R-19)

(picture: Diagram: Lumenor fiber enters from Universal Blvd on the west. Microwave enters from the East tower roof. The Gulfline circuit is not used because it runs in the Lumenor cable.)

**Figure 4.** Two paths that share nothing between the street and the equipment rooms, and why the second existing circuit is not one of them.

**Path 1** is a 10 Gbps fiber circuit from Lumenor. It carries everything in normal running. **Path 2** is a 1.5 Gbps licensed microwave link from the East tower roof to a hub 4.3 miles away. That hub buys its Internet from two carriers, neither of them Lumenor. The two paths arrive at opposite ends of the building, in separate core rooms.

In very heavy rain the microwave link slows to about 600 Mbps before it would drop. Even then it carries every service you named, with room to spare:

| **Service on one path**                   | **Basis**                                                                                     | **Allowance** |
|-------------------------------------------|-----------------------------------------------------------------------------------------------|---------------|
| **Webcast**                               | Two general session streams at 12 Mbps, each sent twice, plus four breakout streams at 6 Mbps | 72 Mbps       |
| **Registration, check-in, CME kiosks**    | 102 connections, 1 Mbps each                                                                  | 102 Mbps      |
| **Lead retrieval**                        | 640 handhelds, 0.1 Mbps each                                                                  | 64 Mbps       |
| **Live polling**                          | 8,560 devices, 0.01 Mbps each                                                                 | 86 Mbps       |
| **Total, against 600 Mbps in heavy rain** |                                                                                               | **324 Mbps**  |

Table 2. Load on Path 2 if Path 1 fails. The webcast figure is yours; the others are our planning allowances.

| **If this fails**          | **What happens**                                                                                                               |
|----------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| **Path 1, fiber**          | Traffic moves to Path 2 within 60 seconds. Browsing slows; the services above do not.                                          |
| **Path 2, microwave**      | Members notice nothing. Path 1 carries everything.                                                                             |
| **One core switch**        | Every area is wired to both core rooms. The other switch carries on.                                                           |
| **One firewall or router** | The other takes over with its records already in step. If it is the west one, browsing slows because traffic leaves by Path 2. |
| **One pod in Hall D**      | Nearby pods take its devices. The Hall D technician is alerted and replaces or reseats it at the next break.                   |

Both paths failing at once would stop Internet service. We do not claim otherwise. With separate routes, entrances and carriers, no single event that we know of would cause it.

[TABLE]

##### 2.7 Webcast (R-14, R-15)

Webcast has its own wired network and switches, shared with nothing else, and the top priority on every link at all times, including during a failover. An engineer attends the Saturday rehearsal.

You send each general session stream twice. In normal running we plan to send one copy over each path, so that a fiber cut would not interrupt viewers even for the failover period. We will confirm with your production partner that its platform can take the two copies this way. If it cannot, both copies use Path 1 and fail over with everything else.

#### 3. Alternatives considered

##### 3.1 General session wireless

We compared three systems using the same 22 channels, the same planning values and a full house.

(picture: Bar chart: in-seat pods 10,900 devices, new overhead system 5,280, existing overhead system 5,280, against a need of 8,560.)

**Figure 5.** Devices each system can hold at once, with Denver’s mix of phones. The pod figure is with all 60 working; our commitment is 8,560.

[TABLE]

Prices exclude the \$7,400 capacity model and walk test that any of the three would need. Adding a sixth kit of pods would not help: 72 radios would exceed the 66 that the channels support, and the extra ones would only get in each other’s way.

##### 3.2 Internet resilience

We looked at four ways to provide the second path.

[TABLE]

The Gulfline circuit deserves a word, because it is the obvious answer. It comes from a different carrier and reaches a different room, and it has failed over well in tests. But between the street and the building it has no cable of its own. One dig on Universal Boulevard could stop both circuits, which is what R-17 is there to prevent. We would rather tell you now than explain it in October.

The new fiber is the strongest long-term answer and may suit a future congress. It cannot be ready for this one from a May 1 signature.

#### 4. Operating plan and schedule

##### 4.1 From award to close-out

| **Date (2026)**        | **Milestone**                                                                                       | **Who**  |
|------------------------|-----------------------------------------------------------------------------------------------------|----------|
| **Fri, Apr 17**        | Award                                                                                               | CRSP     |
| **By Fri, May 1**      | Contract signed. We order the microwave link the same day                                           | Both     |
| **Fri, Jun 12**        | Draft exhibitor wireless wording to CRSP, for the manual issued on July 6                           | Calloway |
| **Tue, Jun 30**        | Microwave link ready to install: 60 days from order, including FCC filing                           | Carrier  |
| **Fri, Jul 31**        | Link installed and tested; first failover test; results to CRSP. This leaves over ten weeks in hand | Calloway |
| **Fri, Sep 18**        | Final seating drawing, polling and webcast addresses, welcome page artwork and terms                | CRSP     |
| **Fri, Sep 25**        | Five overnight crews confirmed. Hall D pod and channel plan to CRSP and the Fire Marshal            | Calloway |
| **Wed, Oct 14**        | Services, staff and monitoring start. Attendee network live outside Hall D                          | Calloway |
| **Fri, Oct 16**        | Second failover test and one-switch, one-firewall test, with CRSP welcome to watch                  | Calloway |
| **Sat, Oct 17, 23:00** | Hall D installation begins                                                                          | Calloway |
| **Sun, Oct 18, 06:30** | Written Hall D test results to Priya Wheeler                                                        | Calloway |
| **Wed, Oct 21, 12:00** | Pods removed from Hall D before chairs are struck. Other services run to 18:00                      | Calloway |
| **Wed, Nov 4**         | Post-event report, with device counts by area and quarter hour                                      | Calloway |
| **Fri, Nov 20**        | Attendee connection records deleted; confirmed in writing                                           | Calloway |

##### 4.2 Hall D overnight (R-05, R-06)

Your schedule gives other trades one window on the Hall D floor: 23:00 on Saturday to 05:30 on Sunday. Pods can only go in once the chairs are set, so this is when it must happen. One three-person crew takes two hours per kit and would run out of time. Five crews, one per kit, work side by side.

(picture: Timeline: five crews place kits from 23:00 to 01:00, walk test from 01:00 to 02:30, three hours spare until 05:30, then final clean, Fire Marshal walk at 06:00, security sweep, and doors at 07:30.)

**Figure 6.** Hall D, Saturday, October 17 to Sunday, October 18.

- **If rehearsal runs late,** we can start as late as 02:00 and still finish. **If two crews cannot come,** three crews finish the kits by 03:00 and the test by 04:30. The price does not change.

- **The walk test** covers at least one seat in each pod’s area, 60 seats in all, in all ten blocks. At each we join the network, open the welcome page and load the polling page, and we record signal and speed. Any seat that fails is fixed and tested again. You have the written results by 06:30, an hour before doors.

- **Before the Fire Marshal’s walk,** we check every ramp and aisle with your floor manager. We give the pod map to the security team, so that 60 small boxes under the chairs are no surprise in the sweep.

- **At 07:15 and before each later keynote,** we confirm from the control screen that all 60 pods are online.

##### 4.3 People and response (R-20 to R-23)

|                   | **Oct 14 to 17**    | **Oct 18 to 21**                            | **Overnight, all nights**                          |
|-------------------|---------------------|---------------------------------------------|----------------------------------------------------|
| **Engineers**     | 1 each day          | 2 each day                                  | On call                                            |
| **Technicians**   | 2 each day          | 4 each day, one with Hall D during keynotes | None on site (option in Attachment A, line 10)     |
| **On-site hours** | 07:00 to 19:00      | 05:30 to 19:00, in two overlapping shifts   | Orlando operations center watches around the clock |
| **Response**      | 15 minutes, on site | 15 minutes, on site, throughout show hours  | Operations center alerts the on-call engineer      |

The overnight installation crews and the test engineer are extra to these numbers and are included in the Hall D price. No one works the night and then the opening day.

**Each show day:** checks before registration opens at 07:00; a Hall D technician in place by 08:00; a short written summary to you by noon, with the morning’s device counts and any faults. Any fault affecting registration, check-in, kiosks, lead retrieval, polling or webcast is also reported to you in person, at once.

##### 4.4 Other wireless networks on the floor (R-13)

Interference is best dealt with before anyone arrives. Exhibitors can use the official exhibitor network, so few need to bring their own. During show hours in Halls A to D we watch for other networks. If one is interfering with the official network, a technician visits within 30 minutes of our confirming it, explains the problem and helps the exhibitor change channel or move to ours. We log every case and give you the log each evening.

[TABLE]

##### 4.5 What could go wrong, and what we have planned

| **Risk**                         | **What we do**                                                                                                                        |
|----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| **The microwave link is late**   | It is due on June 30 and the Congress needs it on October 14. We tell you at once if the July 31 test date will slip.                 |
| **A storm during the Congress**  | Only the microwave is exposed to rain. The fiber carries everything. Equipment rooms have battery and generator.                      |
| **The seating plan changes**     | We can adjust until September 25. After that, tell us at once: pods follow the chairs, and a large change means a new capacity check. |
| **A pod is kicked or unplugged** | Twelve more pods are installed than the numbers need. Each is monitored.                                                              |

##### 4.6 What we need from CRSP

| **By**            | **Decision or information**                                                                                                                                                                                       |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Award, Apr 17** | Agreement to the alternative commitments in Attachment B, and a yes or no on overnight staff (\$18,200, outside the total)                                                                                        |
| **May 1**         | Signed contract. Every week after this comes out of the time we have to test the second path                                                                                                                      |
| **Jul 6**         | Exhibitor wireless wording approved and in the manual                                                                                                                                                             |
| **Sep 18**        | Final seating drawing, polling and webcast server addresses, sponsor artwork                                                                                                                                      |
| **Sep 25**        | Hall D reserved for us from 23:00 on October 17, with no other trade on the floor from 01:00 to 02:30, and your general services contractor’s agreement that pods come out on October 21 before chairs are struck |

#### 5. Compliance matrix

M is Mandatory, D is Desired. We have answered every requirement. “Comply” is a commitment we accept under Section 4.4 of the RFP.

| **No.**                      | **M/D** | **Requirement**                                                     | **Answer**                | **How we meet it**                                                                                                                                                                                      |
|------------------------------|---------|---------------------------------------------------------------------|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **General session (Hall D)** |         |                                                                     |                           |                                                                                                                                                                                                         |
| **R-01**                     | M       | Wi-Fi coverage at every seat                                        | Comply                    | 60 pods, six in each of the ten 620-seat blocks in Addendum 2. Every pod’s area is walk-tested in the final layout. Section 2.3.                                                                        |
| **R-02**                     | M       | State the devices supported at once, and show how                   | Comply                    | 8,560 devices: 6,200 seats x 1.38 devices per person, measured in Denver on Tuesday and Wednesday. Section 2.2, Table 1.                                                                                |
| **R-03**                     | M       | 5 Mbps for every seat at the same time                              | **Exception**             | 6,200 seats at 5 Mbps is 31 Gbps, more than twice what 60 pods can carry and three times the Internet circuit. See Attachment B.                                                                        |
| **R-04**                     | M       | Polling has priority over browsing                                  | Comply with clarification | Polling is in the second of four priority levels; browsing is in the last. We need the polling supplier’s server addresses by September 18 to recognize its traffic.                                    |
| **R-05**                     | M       | Floor equipment clear of aisles, ramped, ready for the Fire Marshal | Comply                    | One crossing per kit, all in the cross aisle, under 1:12 ramps with yellow edges. Complete by 02:30; the Fire Marshal walks at 06:00.                                                                   |
| **R-06**                     | M       | Test in final layout; written results before doors                  | Comply with clarification | Walk test from 01:00 to 02:30 on October 18; written results by 06:30. We need the floor clear of other trades for those 90 minutes.                                                                    |
| **Attendee network**         |         |                                                                     |                           |                                                                                                                                                                                                         |
| **R-07**                     | M       | One open name; 5 and 6 GHz in Hall D                                | Comply with clarification | One name, no password, no app. On 6 GHz, industry rules require background encryption (Enhanced Open). Members see no difference. Section 2.4.                                                          |
| **R-08**                     | M       | Welcome page with terms and sponsor artwork                         | Comply                    | Included. We need artwork and terms by September 18. Sign-in lasts the whole Congress.                                                                                                                  |
| **R-09**                     | M       | Explain Denver, and what will be different                          | Comply                    | The address list was full on Sunday and Monday. Ours has about 65,000 addresses and will never be more than half full. Section 2.1.                                                                     |
| **R-10**                     | M       | Attendee devices isolated                                           | Comply                    | Device-to-device traffic is blocked, and the firewall denies access from the attendee network to all CRSP systems.                                                                                      |
| **Exhibition**               |         |                                                                     |                           |                                                                                                                                                                                                         |
| **R-11**                     | M       | Wired connections per Table A-2                                     | Comply                    | 148 connections, including 52 registration counters as in Addendum 2. Each is labeled and tested.                                                                                                       |
| **R-12**                     | M       | Secured network for 640 handhelds                                   | Comply                    | Separate WPA2 network on 2.4 and 5 GHz in Halls A to C, with room for about 1,000 devices.                                                                                                              |
| **R-13**                     | M       | Detect and disable unauthorized networks                            | **Exception**             | We detect, locate and visit. Disabling another party’s Wi-Fi is prohibited by federal law. See Attachment B.                                                                                            |
| **Webcast**                  |         |                                                                     |                           |                                                                                                                                                                                                         |
| **R-14**                     | M       | Wired, dedicated webcast network                                    | Comply                    | Separate network and switches, sized for all 72 Mbps of your streams. Engineer at the Saturday rehearsal.                                                                                               |
| **R-15**                     | M       | Webcast apart and first at all times                                | Comply                    | Own network, and top priority on every link including Path 2 during a failover.                                                                                                                         |
| **Internet and resilience**  |         |                                                                     |                           |                                                                                                                                                                                                         |
| **R-16**                     | M       | Primary Internet of at least 8 Gbps                                 | Comply                    | 10 Gbps Lumenor fiber.                                                                                                                                                                                  |
| **R-17**                     | M       | Two physically diverse paths                                        | Comply                    | Fiber from Universal Blvd at the west; licensed microwave from the East tower roof. Nothing shared. Either carries all the services listed: 324 Mbps needed, at least 600 Mbps available in heavy rain. |
| **R-18**                     | M       | Automatic failover within 60 seconds                                | Comply                    | Automatic. Tested by July 31 and again on October 16, with results to CRSP.                                                                                                                             |
| **R-19**                     | M       | No stop if one core switch or firewall fails                        | Comply                    | Two of each, in separate rooms. Every area is wired to both. Tested on October 16.                                                                                                                      |
| **Operations**               |         |                                                                     |                           |                                                                                                                                                                                                         |
| **R-20**                     | M       | On-site staff as specified                                          | Comply                    | One engineer and two technicians each day October 14 to 17; two and four each day October 18 to 21.                                                                                                     |
| **R-21**                     | M       | Round-the-clock monitoring                                          | Comply                    | Our Orlando operations center, October 14 through 21, with an engineer on call.                                                                                                                         |
| **R-22**                     | D       | Staffed overnight presence, seven nights                            | **Exception**             | Not in the total. Offered as an option at \$18,200. See Attachment B and Attachment A, line 10.                                                                                                         |
| **R-23**                     | M       | 15-minute on-site response in show hours                            | Comply                    | Engineers and technicians are in the building from 07:00, when registration opens, to the close of each day’s program. Times are logged and reported.                                                   |
| **R-24**                     | M       | Post-event report in 15 business days                               | Comply                    | Within 10 business days, by November 4, with device counts by area and by quarter hour.                                                                                                                 |
| **Data**                     |         |                                                                     |                           |                                                                                                                                                                                                         |

… (the rest is in the original file)
