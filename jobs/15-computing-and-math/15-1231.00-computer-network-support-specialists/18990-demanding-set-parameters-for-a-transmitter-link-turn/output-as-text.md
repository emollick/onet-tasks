# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_Cedar\_Hill\_link.docx

[Open the file](output/Memo_Cedar_Hill_link.docx) · Word document, 38 KB

**Bluestem Public Radio**

To: Donna Walsh  
From: Jason Wilson  
Date: May 18, 2026  
Re: Cedar Hill link: what is settled, what I need from you, what to tell Leticia

What we bought can do what Leticia asked, with one exception: if the leased circuit is down during a severe storm, News stays on and Classical drops out for a few minutes. There is nothing more to buy. This is on paper until the tests finish on June 10, so the T1 stays ready until then.

##### What I settled

- Both programs travel uncompressed over the leased circuit and the microwave at the same time. If one fails, the other is already playing.

- Mic to headphones works out to 29.8 milliseconds. Leticia's limit is 30, and today it is 25.4.

- I did not follow two of Nicholas's suggestions. His codec setting overruns the carrier's audio allowance once encryption is added. His automatic rerouting would pile everything onto the surviving path and break it too.

- The codec maker's recommended clock setting would work until June 12, then start ticking, because our studio clock takes its timing from the T1. I chose another.

- Sophia's 2.5 millisecond average is right but hides three and a half hours on May 10 when delay more than doubled, apparently on the carrier's backup route. I sized the settings for that.

##### What I need from you

1.  **Today: send Sophia the one-page test sheet.** It asks for our tests, a 72-hour hold, and two turns on the backup route. Miss today and we get her standard 15-minute test, which is too short to prove what Leticia needs.

2.  **By Tuesday morning: approve "News first" on the microwave in the worst storms.** I recommend yes. The radio maker's setting would take both programs off at that moment. If you say no, Kenneth changes one setting (minimum modulation, sheet 5, back to 16QAM). Please tell Leticia first.

3.  **Do not sign Blackland's acceptance until I say the tests passed.** Signing starts the billing. The hold ends Saturday, May 23, at 10 pm.

4.  **Approve about three more trips to Cedar Hill, May 22 to June 1.** Kenneth's form covers only Tuesday and Wednesday. I have no price for more of his time; I can go if you prefer.

##### What to tell Leticia

- **Will hosts notice?** They should not. It is 4.4 milliseconds more than today and inside her limit, but only by 0.2. We measure it at the headphones before the T1 goes. If it reads high we can trim one millisecond, at some cost in safety margin.

- **Will listeners hear a route fail?** No, as long as the other is up. If we are already on the leased circuit alone and the carrier reroutes it, there is one gap of about a twentieth of a second.

- **One tick an hour on either route alone?** The carrier's survey says the leased circuit can do it. The microwave is untested until this week. The carrier's contract would allow 1,800 an hour, so our tests and alarms protect us, not the contract.

- **Is Classical second class?** Same sound, same delay, same treatment on the leased circuit. In the heaviest rain the microwave has room for only one program. That is about 24 minutes a year, and it matters only if the circuit is also down. News goes first because eleven stations take warnings from it. Classical has its own alert receiver at the transmitter. For about 6 of those minutes the microwave carries neither.

- **The network feed?** Uncompressed 24-bit, with error repair, about a quarter second late.

## Parameter\_form\_Cedar\_Hill\_link.xlsx

[Open the file](output/Parameter_form_Cedar_Hill_link.xlsx) · Excel workbook, 37 KB

**Sheet: Start here**

| Parameter form: Cedar Hill link |   |
|---|---|
| K. Drummond, contract engineer. Form revision 2, May 11, 2026 |   |
| 1 | I will key in exactly what is written here, at the bench on Tuesday May 19 and on site Wednesday May 20. Yellow cells are yours. |
| 2 | If a cell is blank I leave the maker's default in place. |
| 3 | One value per cell, with no ranges and no "as required". Put your reasoning in the Basis column, short enough to read off a laptop in a rack room. |
| 4 | IP addresses, encryption keys and passwords are already loaded and are not on this form. |
| 5 | Path A is the leased circuit, through router port P1. Path B is the microwave link, through router port P2. Both routers get the same settings unless you tell me otherwise. |
| 6 | Add rows where you need them. |
|   | Completed by: Jason Wilson |
|   | Date: May 18, 2026 |
|   | Checked by: |
|   | Read first |
|   | Three rules matter more than any other cell: audio routes are pinned and never move to the other path (sheet 4); decoders run on REC, not EXT (sheet 1); radio modulation lock is off when you leave (sheet 5). |
|   | On site, start the codecs only when both paths are up, Path A is on its short route and the radio is at 256QAM. The decoder learns its timing then and keeps it. |
|   | Settings that stay at the maker's default are written in, so a blank cell here is an oversight. Please ask about it at the bench on Tuesday. |
|   | The arithmetic behind every number is on sheet 10. The dates are at the foot of sheet 8. |

**Sheet: 1 Codecs**

| NX-2 codecs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| News and Classical: encoder at studio, decoder at Cedar Hill. Network feed: the other way |   |   |   |   |   |   |
| Encoder |   |   |   |   |   |   |
| Parameter | Values allowed | Maker's default | News program | Classical program | Network feed | Basis |
| Audio format | Linear 16, 20 or 24 bit | 24 bit | 24 bit | 24 bit | 24 bit | Programming asked for uncompressed 24-bit on all three. Units are licensed for linear only. |
| Packet time | 1, 2, 4 or 5 ms | 5 ms | 2 | 2 | 4 | News, Classical: 1 ms needs 6.50 Mb/s once encrypted, over the 6.00 Premium limit. 4 ms arrives too late for the 30 ms headphone limit. 5 ms makes a 1,536-byte packet, over 1,500, so it fragments. Feed: delay does not matter, 4 ms costs least. |
| FEC | Off, 4+1, 10+1 | Off | Off | Off | 4+1 | News, Classical: either FEC setting breaks both the 6.00 Mb/s limit and the 30 ms limit. Feed: one stream only, so there is room, and it repairs single losses when one path is down. |
| Copies | 1 or 2 | 2 | 2 | 2 | 2 | One copy to each path. A dead path is then silent on air. |
| DSCP | 0 to 63 | 46 | 46 | 44 | 40 | Three values so Path B can queue News ahead of Classical. All three ride Premium on Path A. |
| Encoder clock | AES IN, INT | AES IN | AES IN | AES IN | AES IN | Follows the source, no rate conversion. News, Classical follow SG-1. Feed follows the satellite receiver. |
| Decoder |   |   |   |   |   |   |
| Parameter | Values allowed | Maker's default | News program | Classical program | Network feed | Basis |
| Receive buffer | 1 to 500 ms | 20 ms | 8 | 8 | 200 | News, Classical: 7.3 ms is the least that covers Path A on its long route, 8.2 the most that fits 30 ms. Link 11.8 ms, mic to headphones 29.8. Feed: about 0.22 s in all, 1 s allowed. |
| Decoder clock | EXT, REC, INT | EXT | REC | REC | REC | NOT EXT. SG-1 loses its reference with the T1 and is up to 10 ppm away from the GPS 10 MHz: 36 ms an hour through an 8 ms buffer. EXT will look fine until June 12. Studio has no 10 MHz at all. |
| Copy-loss alarm | Off, or 1 to 60 s | Off | 10 | 10 | 10 | Silent failover hides a dead path. 10 s ignores the 50 ms ring switch. Contact and trap: sheet 9. |

**Sheet: 2 Router ports, tunnels**

| R220 ports and tunnels |   |   |   |   |   |
|---|---|---|---|---|---|
| Same at both ends |   |   |   |   |   |
| Parameter | Values allowed | Maker's default | Path A | Path B | Basis |
| Port speed | auto, 10, 100, 1000 | auto | 100 | auto | A: carrier port is fixed at 100, auto-negotiation off. B: radio is gigabit with auto-negotiation on. |
| Port duplex | auto, half, full | auto | full | auto | A left on auto would fall to half duplex against a fixed port and drop packets under load. Carry a crossover cable: fixed ports may not swap pairs by themselves. |
| VLAN | 1 to 4094 | none | 2140 | 310 | A: carrier schedule, section 1. B: path study, section 1. |
| Subinterface IP MTU | 576 to 1500 | 1500 | 1500 | 1500 | Default. 1,500 + 22 bytes of Ethernet = 1,522, exactly the largest frame the carrier takes. |
| Tunnel IP MTU | 576 to 1500 | 1500 | 1446 | 1446 | 1,446 + 54 encryption = 1,500. One byte more and the packet splits after encryption. |
| Tunnel TCP MSS | off, 536 to 1460 | off | 1406 | 1406 | 1,446 less 40 bytes of IP and TCP header. Keeps the library copy and web from fragmenting. |
| Anti-replay window | 64 to 4096 packets | 64 | 4096 | 4096 | Audio overtakes bulk after packets are numbered. At the default 64, bulk packets held back for 60 ms or so are thrown away as replays. At 16QAM about 250 can overtake. |
| Copy DSCP to outer header | on, off | on | on | on | Row added. Default, and must stay on: classes are matched on the outer header. |

**Sheet: 3 Marking, classes**

| R220 marking and traffic classes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Same at both ends |   |   |   |   |   |   |
| 3a. Marking |   |   |   |   |   |   |
| Traffic | DSCP | PCP on Path A | PCP on Path B | Basis |   |   |
| News program | 46 | 5 | 6 | A: Premium. B: Q4, first. |   |   |
| Classical program | 44 | 5 | 5 | A: Premium, same as News. B: Q3, second. |   |   |
| Network feed | 40 | 5 | 5 | Travels the other way, so it never meets Classical. |   |   |
| Site controller | 24 | 5 | 6 | 41 kb/s. Must survive a storm. |   |   |
| Phone ext. 118 | 32 | 5 | 6 | 111 kb/s. Must survive a storm. |   |   |
| Router's own keepalives and key exchange | 48 | 5 | 6 | Maker does not state the marking; 48 is usual. Check 1 proves it. |   |   |
| Web, SNMP and anything not listed | 0 | 3 | 3 | Carrier Standard. Radio Q2. |   |   |
| Cameras, 3 | 10 | 1 | 1 | Carrier Standard. Radio Q1. |   |   |
| Library copy | 8 | 1 | 1 | Carrier Standard. Radio Q1. |   |   |
| 3b. Classes |   |   |   |   |   |   |
| Path | Class type (priority, shaped, default) | Traffic in the class | Rate, kb/s | Burst, bytes | Overhead, bytes | Basis |
| A | priority | News, Classical, Network feed, site controller, phone, DSCP 48. Sends PCP 5 | 6000 | 12000 | 79 | Carrier Premium limits exactly. Real load 5.70 Mb/s to Cedar Hill, 3.33 back. Default burst would be 18,750 and the carrier drops anything over 12,000. |
| A | shaped | Cameras, library copy. Sends PCP 1 | 13200 | 16000 | 79 | Cameras need 12.7. Library 18 GB takes 3 h 20 min, done by 04:00. Default burst 41,250 is over the carrier's 32,000. |
| A | shaped | Web, SNMP, anything not listed (DSCP 0). Sends PCP 3 | 600 | 4000 | 79 | With the row above: 13,800 of 14,000 kb/s and 20,000 of 32,000 bytes. Keeps alarms out of the library queue. |
| A | default | Nothing expected. Sends PCP 0 | none | none | 79 | Every DSCP in 3a is matched above. This counter should stay at zero. |
| B | priority | News, site controller, phone, DSCP 48. Sends PCP 6 | 3300 | 12000 | 79 | Load 2.93 Mb/s. Fits the radio even at QPSK, 4.8. |
| B | priority | Classical, Network feed. Sends PCP 5 | 3300 | 12000 | 79 | Classical 2.78, Feed 3.18 Mb/s. Own class so it gets its own PCP and radio queue. |
| B | shaped | Cameras, library copy. Sends PCP 1 | 19000 | 16000 | 79 | Used only when Path A is down. All four B classes total 26,200, the radio at 256QAM. |
| B | shaped | Web, SNMP, anything not listed (DSCP 0). Sends PCP 3 | 600 | 4000 | 79 | Used only when Path A is down. Below 256QAM the radio drops from Q1 first. |
| B | default | Nothing expected. Sends PCP 0 | none | none | 79 | As Path A. |
| Overhead 79 on every row: the router counts the packet before encryption, the carrier counts the finished frame. Encryption and Ethernet add 76 to 79 bytes. |   |   |   |   |   |   |
| 3c. Whole subinterface |   |   |   |   |   |   |
| Path | Subinterface rate, kb/s | Burst, bytes | Overhead, bytes | Basis |   |   |
| A | none | none | 0 | Carrier limits each class by itself, so one overall rate protects neither and delays audio. |   |   |
| B | none | none | 0 | Class rates already add up to the radio. |   |   |

**Sheet: 4 Path selection**

| R220 path selection |   |   |   |   |
|---|---|---|---|---|
| Which tunnel each kind of traffic uses, and what it does when that tunnel is down |   |   |   |   |
| Traffic | Normal path | When that path is down | Route type | Basis |
| News program, copy 1 | A | Drop | static, pin | Pinned. If it moved, B would carry 11.1 Mb/s of audio and fail at 16QAM. |
| News program, copy 2 | B | Drop | static, pin | Pinned. If it moved, 11.1 Mb/s would hit the 6.0 Premium limit and break both programs. |
| Classical program, copy 1 | A | Drop | static, pin | As News. |
| Classical program, copy 2 | B | Drop | static, pin | As News. |
| Network feed, copy 1 | A | Drop | static, pin | As News. |
| Network feed, copy 2 | B | Drop | static, pin | As News. |
| Site controller | A | Move to B | static, no pin | Moves in about 3 s. Controller waits 60 s before going to local control. |
| Phone ext. 118 | A | Move to B | static, no pin | A call in progress loses about 3 s. |
| Cameras, 3 | A | Move to B | static, no pin | A has room for it apart from audio. On B it queues last and cannot hurt audio. |
| Library copy | A | Move to B | static, no pin | As cameras. |
| Web, SNMP and anything not listed | A | Move to B | static, no pin | As cameras, one queue higher. |
| Do not run OSPF or any other routing protocol on these tunnels. It would move audio copies to the surviving path, and that path would then fail too. |   |   |   |   |
| For each "no pin" line enter two static routes: A preferred, B as the next best. |   |   |   |   |

**Sheet: 5 Microwave**

| TR-11 microwave link |   |   |   |   |
|---|---|---|---|---|
| Same at both ends |   |   |   |   |
| Parameter | Values allowed | Maker's default | Set to | Basis |
| Max modulation | QPSK, 16QAM, 64QAM, 256QAM | 256QAM | 256QAM | Default. 26.2 Mb/s in normal weather. |
| Min modulation | QPSK, 16QAM, 64QAM, 256QAM | 16QAM | QPSK | Not the 16QAM default. Below 16QAM that setting drops the link and both programs. At QPSK (4.8 Mb/s) News, control and phone need 2.93 and still get through. Classical does not fit. |
| Modulation lock, in service | off, or one modulation | off | off | Default. Sheet 7 locks it for two tests. Confirm it reads off at both ends before you leave. |
| PCP 7 goes to queue | Q1 to Q4 | Q4 | Q4 | Default. Not used. |
| PCP 6 goes to queue | Q1 to Q4 | Q4 | Q4 | Default. News, site controller, phone, keepalives. |
| PCP 5 goes to queue | Q1 to Q4 | Q3 | Q3 | Default. Classical and Network feed. |
| PCP 4 goes to queue | Q1 to Q4 | Q3 | Q3 | Default. Not used. |
| PCP 3 goes to queue | Q1 to Q4 | Q2 | Q2 | Default. Web and SNMP. |
| PCP 2 goes to queue | Q1 to Q4 | Q2 | Q2 | Default. Not used. |
| PCP 1 goes to queue | Q1 to Q4 | Q1 | Q1 | Default. Cameras and library copy. |
| PCP 0 goes to queue | Q1 to Q4 | Q1 | Q1 | Default. Nothing expected. |

**Sheet: 6 Test, Path A**

| ET-40 test, Path A |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Order E-40718, studio to Cedar Hill, Wednesday May 20, 2026, 22:00. Sent from studio NID, looped at the Cedar Hill NID. Three runs, same services in each. |   |   |   |   |   |   |   |   |   |   |
| Services |   |   |   |   |   |   |   |   |   |   |
| Service | VLAN | PCP | Frame size, bytes | Rate wanted, Layer 2 Mb/s | Key in: 25% | Key in: 50% | Key in: 75% | Key in: 100% | Key in: policing step | Basis |
| 1  Premium | 2140 | 5 | 694 | 6 | 1.54 | 3.08 | 4.62 | 6.17 | 7.72 | 694 bytes is our real encrypted audio frame. Column E is Layer 2, as the carrier counts. The ET-40 counts line rate, 20 bytes more a frame, so key F to J. Keying 6.00 would test only 5.83. |
| 2  Standard | 2140 | 1 | 1522 | 14 | 3.54 | 7.09 | 10.63 | 14.18 | 17.73 | 1,522 bytes is the largest frame the carrier takes and we will send it. The carrier's own test stops at 1,518. |
| Not used |   |   |   |   |   |   |   |   |   |   |
| Not used |   |   |   |   |   |   |   |   |   |   |
| Run 1. Short route, configuration test and quick look. Run settings and pass limits |   |   |   |   |   |   |   |   |   |   |
| Setting | Service 1 | Service 2 | Service 3 | Basis |   |   |   |   |   |   |
| Conditions to hold during the run | Circuit on its 43 km working route: lowest round trip reads about 4.2 ms. Tester port fixed 100 full. One test set sends at a time. |   |   | About 11 ms would mean it is on the long route. Call the NOC before starting. |   |   |   |   |   |   |
| Step time, configuration test | 60 s | 60 s | not used | Longest the tester allows. Policing step runs last; extra frames should be dropped in that step only. |   |   |   |   |   |   |
| Performance test: duration | 15 min | 15 min | not used | Quick look before the route change. Too short to prove the loss figure. |   |   |   |   |   |   |
| Performance test: sequential or concurrent | CONCURRENT | CONCURRENT | not used | Both classes are busy together in real use. The carrier's test runs them in turn. |   |   |   |   |   |   |
| Pass limit: frame loss ratio | 0 | 0.005 | not used | Premium: one packet an hour on each program is 1 in 1.8 million. The contract's 0.10% would allow 1,800 an hour. Standard: contract figure. |   |   |   |   |   |   |
| Pass limit: frame delay, max, as keyed (ms) | 15.6 | 50 | not used | Loop doubles it. Premium: audio must reach the far NID within 7.8 ms one way to make the 8 ms buffer. The contract's 10 ms is too late for us. Survey worst is 7.1 + 6.9 = 14.0. |   |   |   |   |   |   |
| Pass limit: frame delay variation, max, as keyed (ms) | 4.4 | 50 | not used | Premium: 7.8 less 5.6 lowest on the long route = 2.2, doubled. Standard: nothing there is delay-sensitive; the figure is set not to decide. |   |   |   |   |   |   |
| After the run | Save PDF and CSV. Leave the loop on. Ask the NOC for the protect route. |   |   | NOC allows 30 minutes on request at turn-up. |   |   |   |   |   |   |
| Run 2. Long route. Run settings and pass limits |   |   |   |   |   |   |   |   |   |   |
| Setting | Service 1 | Service 2 | Service 3 | Basis |   |   |   |   |   |   |
| Conditions to hold during the run | Circuit on its 690 km protect route: lowest round trip reads about 11.1 ms. Start after the NOC confirms the switch, stop before it switches back. |   |   | The buffer was sized for this route. The survey shows it was in use May 10, 00:12 to 03:41. |   |   |   |   |   |   |
| Step time, configuration test | Off | Off | not used | Done in Run 1. |   |   |   |   |   |   |
| Performance test: duration | 25 min | 25 min | not used | Custom. Leaves 5 of the 30 minutes for switching. |   |   |   |   |   |   |
| Performance test: sequential or concurrent | CONCURRENT | CONCURRENT | not used | As Run 1. |   |   |   |   |   |   |
| Pass limit: frame loss ratio | 0 | 0.005 | not used | Premium sends 1.62 million frames, so a single lost frame fails. If just one is lost and delay passes, log it and go on: Run 3 is the loss test. |   |   |   |   |   |   |
| Pass limit: frame delay, max, as keyed (ms) | 15.6 | 50 | not used | The figure that matters most tonight. Expect about 14. |   |   |   |   |   |   |
| Pass limit: frame delay variation, max, as keyed (ms) | 4.4 | 50 | not used | As Run 1. |   |   |   |   |   |   |
| After the run | Save PDF and CSV. Have the NOC return the circuit to its working route. Check the round trip is back near 4.2 ms. |   |   | If Premium delay reads over 15.60, do not accept the circuit. |   |   |   |   |   |   |
| Run 3. Short route, 24 hours. Run settings and pass limits |   |   |   |   |   |   |   |   |   |   |
| Setting | Service 1 | Service 2 | Service 3 | Basis |   |   |   |   |   |   |
| Conditions to hold during the run | Circuit on its working route. Circuit not yet accepted. Start Wednesday night, ends Thursday night. |   |   | Contract allows up to 72 hours under test before acceptance. |   |   |   |   |   |   |
| Step time, configuration test | Off | Off | not used | Done in Run 1. |   |   |   |   |   |   |
| Performance test: duration | 24 h | 24 h | not used | 93 million Premium frames. Fifteen minutes is under 1 million, too few to show 1 in 1.8 million. |   |   |   |   |   |   |
| Performance test: sequential or concurrent | CONCURRENT | CONCURRENT | not used | As Run 1. |   |   |   |   |   |   |
| Pass limit: frame loss ratio | 0 | 0.005 | not used | As Run 1. Premium may lose 51 frames in the run, counted out and back. |   |   |   |   |   |   |
| Pass limit: frame delay, max, as keyed (ms) | 15.6 | 50 | not used | As Run 1. Expect under 7. |   |   |   |   |   |   |
| Pass limit: frame delay variation, max, as keyed (ms) | 4.4 | 50 | not used | As Run 1. |   |   |   |   |   |   |
| After the run | Save PDF and CSV. Loop off. If the NOC logs a route switch during the run, repeat the run: each switch can lose 50 ms of frames. |   |   | Do not sign acceptance until checks 2 and 6 on sheet 8 have also passed. |   |   |   |   |   |   |
| Requests to Blackland with this sheet |   |   |   |   |   |   |   |   |   |   |
| 1. Please run these three runs in place of the standard turn-up test and issue the birth certificate on them (Service Schedule section 5). Enter column E if your set counts Layer 2, F to J if it counts line rate. |   |   |   |   |   |   |   |   |   |   |
| 2. Please hold the circuit under test, not accepted, for the full 72 hours: to 22:00 Saturday May 23. If your test set cannot stay for Run 3, our ET-40 will take over with the same figures. |   |   |   |   |   |   |   |   |   |   |
| 3. Please have the NOC put the circuit on its protect route twice: 30 minutes on Wednesday night for Run 2, and 30 minutes on Friday May 22, time to be agreed, with our own traffic on it. |   |   |   |   |   |   |   |   |   |   |
| 4. Please confirm what happened on Sunday May 10, 00:12 to 03:41. Your survey shows average delay going from 2.4 to 6.0 ms (worst 7.1), with one frame lost at each end. We read it as the protect route. |   |   |   |   |   |   |   |   |   |   |

**Sheet: 7 Test, Path B**

| ET-40 test, Path B |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Sent from the studio radio port, looped at the Cedar Hill radio port. Three runs, same services in each. ET-40 port on AUTO. |   |   |   |   |   |   |   |   |   |   |
| Services |   |   |   |   |   |   |   |   |   |   |
| Service | VLAN | PCP | Frame size, bytes | Rate wanted, Layer 2 Mb/s | Key in: 25% | Key in: 50% | Key in: 75% | Key in: 100% | Key in: policing step | Basis |
| 1  News, control, phone | 310 | 6 | 694 | 3 | 0.77 | 1.54 | 2.31 | 3.08 | Off | Real load 2.93. No carrier limit here, so no policing step. Key-in again adds 20 bytes a frame. |
| 2  Classical or Feed | 310 | 5 | 694 | 3.2 | 0.82 | 1.64 | 2.46 | 3.29 | Off | Classical 2.78, Feed 3.18. |
| 3  Bulk | 310 | 1 | 1522 | 19 | 4.81 | 9.62 | 14.43 | 19.24 | Off | Router rate for bulk on B. All three total 25.2, the radio carries 26.2. |
| Not used |   |   |   |   |   |   |   |   |   |   |
| Run 1. Radio locked at 16QAM. Run settings and pass limits |   |   |   |   |   |   |   |   |   |   |
| Setting | Service 1 | Service 2 | Service 3 | Basis |   |   |   |   |   |   |
| Conditions to hold during the run | Modulation lock 16QAM at both ends. Receive level within 2 dB of -43.3 dBm. |   |   | 10.4 Mb/s. Offered 25.2, so bulk must lose and audio must not. |   |   |   |   |   |   |
| Step time, configuration test | Off | Off | Off | Run 3 does it. The steps would fail with the radio locked low. |   |   |   |   |   |   |
| Performance test: duration | 60 min | 60 min | 60 min | Custom. About one hour of real audio packets. |   |   |   |   |   |   |
| Performance test: sequential or concurrent | CONCURRENT | CONCURRENT | CONCURRENT | The point is that bulk must not hurt audio. |   |   |   |   |   |   |
| Pass limit: frame loss ratio | 0 | 0 | 1 | One packet an hour. Services 1 and 2 may each lose one frame. Service 3 is meant to lose, so it is not judged. |   |   |   |   |   |   |
| Pass limit: frame delay, max, as keyed (ms) | 14.4 | 14.4 | 1000 | Loop doubles it. Audio must arrive within 7.2 ms one way, after allowing for control and phone frames ahead of it. Expect about 5 for service 1 and 6 for service 2. |   |   |   |   |   |   |
| Pass limit: frame delay variation, max, as keyed (ms) | 10 | 10 | 1000 | 7.2 less 2.2, the lowest at QPSK, doubled. |   |   |   |   |   |   |
| After the run | Save PDF and CSV. Set the lock to QPSK at both ends. |   |   | If services 1 or 2 lose frames, check PCP and the queue map on sheet 5. |   |   |   |   |   |   |
| Run 2. Radio locked at QPSK. Run settings and pass limits |   |   |   |   |   |   |   |   |   |   |
| Setting | Service 1 | Service 2 | Service 3 | Basis |   |   |   |   |   |   |
| Conditions to hold during the run | Modulation lock QPSK at both ends. |   |   | 4.8 Mb/s, the worst storm setting. News fits. Classical does not. |   |   |   |   |   |   |
| Step time, configuration test | Off | Off | Off | Run 3 does it. The steps would fail with the radio locked low. |   |   |   |   |   |   |
| Performance test: duration | 60 min | 60 min | 60 min | As Run 1. |   |   |   |   |   |   |
| Performance test: sequential or concurrent | CONCURRENT | CONCURRENT | CONCURRENT | The point is that bulk must not hurt audio. |   |   |   |   |   |   |
| Pass limit: frame loss ratio | 0 | 1 | 1 | Only service 1 is judged. Service 2 is expected to lose nearly half. |   |   |   |   |   |   |
| Pass limit: frame delay, max, as keyed (ms) | 14.4 | 1000 | 1000 | As Run 1. Expect about 10. |   |   |   |   |   |   |
| Pass limit: frame delay variation, max, as keyed (ms) | 10 | 1000 | 1000 | As Run 1. |   |   |   |   |   |   |
| After the run | Save PDF and CSV. Set the lock to OFF at both ends and read it back. |   |   | A lock left on would drop or starve the link in service. |   |   |   |   |   |   |
| Run 3. Radio as it will be in service. Run settings and pass limits |   |   |   |   |   |   |   |   |   |   |
| Setting | Service 1 | Service 2 | Service 3 | Basis |   |   |   |   |   |   |
| Conditions to hold during the run | Modulation lock OFF at both ends. Reads 256QAM at the start. |   |   | Rain during the run is welcome: services 1 and 2 should ride through it down to 16QAM. |   |   |   |   |   |   |
| Step time, configuration test | 60 s | 60 s | 60 s | One service at a time. Proves bulk can reach 19.0. |   |   |   |   |   |   |
| Performance test: duration | 24 h | 24 h | 24 h | About 47 million frames on service 1. |   |   |   |   |   |   |
| Performance test: sequential or concurrent | CONCURRENT | CONCURRENT | CONCURRENT | The point is that bulk must not hurt audio. |   |   |   |   |   |   |
| Pass limit: frame loss ratio | 0 | 0 | 1 | One packet an hour. Service 3 is not judged here because rain would fail it; its 60 s steps must show no loss. If the radio log shows QPSK, ignore service 2 for that time. |   |   |   |   |   |   |
| Pass limit: frame delay, max, as keyed (ms) | 14.4 | 14.4 | 1000 | As Run 1. Expect 2 to 3 in clear weather. |   |   |   |   |   |   |
| Pass limit: frame delay variation, max, as keyed (ms) | 10 | 10 | 1000 | As Run 1. |   |   |   |   |   |   |
| After the run | Save PDF and CSV. Remove the loop at Cedar Hill. Plug P2 back into the radio at both ends. |   |   | Tester is due back Wednesday May 27. |   |   |   |   |   |   |

**Sheet: 8 Whole-link checks**

| Checks with program audio on the new link |   |   |   |   |   |
|---|---|---|---|---|---|
| The old T1 stays on the air until these pass. Checks 1 to 9 do not touch the air. For the timed checks put a 1 kHz tone into the NX-2 and record its outputs: each mute is a clean gap you can count. |   |   |   |   |   |
| No. | Conditions to set up | What to watch or measure | How long | Pass if | Basis |
| 1 | Bench. Routers back to back, P1 to P1 and P2 to P2. Codecs running, then off. Nothing else on the LAN ports. | Class counters on both paths. Pings with Don't Fragment set, 1,446 then 1,447 bytes. How the decoder clears its learned timing. | Tuesday | With codecs off, only the priority counters climb. 1,446 passes, 1,447 is refused, on both tunnels. | Finds how the router marks its own keepalives. If another class climbs, stop and tell me Tuesday: in a storm the radio could lose the tunnel. The codec guide does not say how to clear timing; ask Halyard. |
| 2 | Both paths up. A on short route, B at 256QAM, no bulk running. Clear decoder timing, restart codecs. Then pull P2, restore, pull P1, restore. | Copy status on each decoder. Alarm contact and trap. | 10 min settle, then 1 min each pull | Both copies present on all three streams. Alarm within 15 s of each pull, at the studio. | Sets the decoder's timing from B's 0.6 ms. Learned on A alone it would add 1.5 ms and break the 30 ms limit. |
| 3 | Both paths up. SG-1 on internal, reference cable off. Library copy, three cameras and a phone call running. | Mutes on News, Classical, Feed. Drops in the priority classes. | 24 h | No mutes. No priority drops. | The clock test. With the T1 reference connected a wrong decoder clock would pass now and fail June 12. If the on-air T1 ticks with the cable off, put it back and do this right after check 10. |
| 4 | Path B only: P1 unplugged at the studio. Library, cameras, phone running. | Mutes on each stream. Radio modulation log. | 24 h | No more than one mute in any hour on News or Classical. None on Feed. | Programming's limit: one tick an hour on either route alone. Leave out hours when the radio fell below 16QAM for Classical. |
| 5 | Path A only: P2 unplugged at the studio. Library, cameras, phone running. | Mutes on each stream. Drops in the priority class. | 24 h | No more than one mute in any hour on News or Classical. None on Feed. | As check 4. A ring switch during the run costs one 50 ms gap; note it and do not count it. |
| 6 | NOC moves A to its long route with both paths up. Then pull P2 at the studio so only the long route is left. Restore P2, then NOC moves A back. | Mutes on each stream. | 25 min, 20 of it on A alone | No mutes on News, Classical or Feed. | The tightest moment for the 8 ms buffer. Must be done Friday May 22, inside the 72-hour hold, because the NOC does this only at turn-up. |
| 7 | P1 unplugged. Radio locked at 16QAM both ends. Library, cameras, phone running. | Mutes. Tunnel B state. Site controller polls. | 1 h | No more than one mute each on News and Classical. Tunnel stays up. No missed polls. | Heavy rain with the circuit out. 5.7 Mb/s needed, 10.4 there. |
| 8 | As check 7, radio locked at QPSK. Then lock OFF at both ends and read it back. | Mutes on News. Tunnel B state. Site controller polls. | 30 min | News: no mutes. Tunnel stays up. No missed polls. Classical going silent is expected, not a fail. | The worst storm. 4.8 Mb/s carries News, control and phone only. |
| 9 | Library, phone call running. Pull and restore P1 five times, then P2 five times, 1 min apart. | Mutes. Where each kind of traffic goes. Path B priority counters. | 25 min | No mutes. Controller, phone, library move to B in about 5 s and come back. Audio on B stays at 5.6 Mb/s or below with P1 out. | Proves the pins. If audio on B doubles when A goes down, a route is not pinned. |
| 10 | Overnight. Put the new link on the air, News then Classical, with the T1 patched for instant return. Click at the mic, scope at the headphone jack. | Mic to headphones, as measured March 12. | 10 min each | 30.0 ms or less on each service. | Expect 29.8; Classical may read 0.2 more. If over 30.0, set that buffer to 7 ms, repeat, and tell me: 7 gives up the spare time on the long route. Under 29.0 means old timing; redo check 2. |
| 11 | Everything else the T1 carries today, moved to the new link. | Call to and from ext. 118. Transmitter remote commands. Main/standby changeover. Tower light alarm. Feed recorded at the studio. Library copy. | One night | Each works from the studio end. Library finished by 04:30. | Channel plan, slots 19 to 21. None of these show up in an audio test. |
| 12 | New link on the air, both services. SG-1 on internal. T1 still lit and patched for return. | Off-air recording. Copy-loss alarms. Headphone comments from hosts. | 7 days | No dropout heard on air. Every alarm explained. No return to the T1. | Covers a full week of shifts. After this the T1 can go. |
|   | Order and dates |   |   |   |   |
|   | Date | What |   | Where |   |
|   | Tue May 19 | Check 1 |   | Bench |   |
|   | Wed May 20, from 22:00 | Path A runs 1 and 2, start run 3 (carrier sends). Path B runs 1 and 2, start run 3 (ET-40 sends) |   | Both ends |   |
|   | Thu May 21, late | Both 24-hour runs end |   | Studio |   |
|   | Fri May 22 | Loops off, patch in. Checks 2 and 6 |   | Both ends |   |
|   | Sat May 23, 22:00 | 72-hour hold ends. Sign acceptance only if Path A runs 1 to 3 and checks 2 and 6 passed |   | - |   |
|   | Sat May 23 to Wed May 27 | Checks 3, 4, 5. ET-40 back by Wednesday |   | Studio |   |
|   | Thu May 28 to Mon June 1 | Checks 7, 8, 9, 11, then 10 overnight |   | Both ends |   |
|   | Wed June 3 to Wed June 10 | Check 12. New link on the air. Latest start is Thursday June 4 |   | - |   |
|   | Fri June 12, 05:00 | T1 goes dark |   | - |   |

**Sheet: 9 Other equipment**

| Anything else that has to change |   |   |   |   |   |
|---|---|---|---|---|---|
| Equipment at either end that is not on sheets 1 to 8 |   |   |   |   |   |
| Tag | Item | Setting | From | To | Basis |
| BPR-0388 | SG-1 sync generator | Reference, and cable from MX-24 CLK OUT | External, T1 clock | Internal, cable removed | That clock dies with the T1. Grade 2 free running is good enough: everything in the studio follows SG-1 and the far decoders follow the stream. Do it at check 3, not June 12. |
| BPR-0467 | GPS 10 MHz standard | Output 3, cable "NX-2 REF" | Cabled to NX-2 | Unplugged and capped | Not used with the decoder on REC. Unplugged so nobody sets EXT later. Outputs 1 and 2 to the exciters stay. |
| BPR-0544 | IP camera, gate | Network MTU | 1500 | 1446 | Don't Fragment is set, so at 1500 the tunnel discards every full packet and the picture fails. |
| BPR-0545 | IP camera, generator | Network MTU | 1500 | 1446 | As 0544. |
| BPR-0546 | IP camera, tower base | Network MTU | 1500 | 1446 | As 0544. |
| BPR-0531 | NX-2 codec, Cedar Hill | Copy-loss contact | Not connected | Site controller 0540, spare input | News and Classical alarms are raised at this end. Needs one free input; confirm on site. |
| BPR-0530 | NX-2 codec, studio | Copy-loss SNMP trap | Not set | Same monitor as 0531's trap | Feed alarm is raised at the studio, so it needs no contact. |
| BPR-0540 | Site controller | Main/standby changeover and tower light alarm | MX-24 relay card, slot 21 | Site controller inputs | Must be moved and tested before June 12 (check 11). |
| BPR-0530 | NX-2 codec, studio | AES out 1 (Feed) | Not stated | Console digital input | Assumed. It must go to an input with a rate converter: the feed runs on the satellite receiver's clock. Consoles have one; the automation is not listed as having one. |

**Sheet: 10 Arithmetic**

| Bandwidth and delay arithmetic |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue figures are inputs copied from the source named beside them. Black figures are formulas. Section 1 also reads packet times and buffers from sheet 1, so a change there shows up here. |   |   |   |   |   |   |   |   |
| 1. Settings and limits used below |   |   |   |   |   |   |   |   |
| Packet time, News and Classical | 2 | ms | Sheet 1 |   |   |   |   |   |
| Packet time, Network feed | 4 | ms | Sheet 1 |   |   |   |   |   |
| Receive buffer, News and Classical | 8 | ms | Sheet 1 |   |   |   |   |   |
| Receive buffer, Network feed | 200 | ms | Sheet 1 |   |   |   |   |   |
| Mic to headphones limit | 30 | ms | Programming memo, April 21 |   |   |   |   |   |
| Premium rate | 6 | Mb/s | Carrier schedule, section 2. Counted from destination MAC to FCS, tag included |   |   |   |   |   |
| Standard rate | 14 | Mb/s | Same |   |   |   |   |   |
| Premium burst | 12000 | bytes | Same |   |   |   |   |   |
| Standard burst | 32000 | bytes | Same |   |   |   |   |   |
| Fixed encryption bytes: outer IP 20, ESP header 8, IV 8, check value 16 | 52 | bytes | Router reference, section 7: ESP tunnel mode, AES-256-GCM. Standard ESP sizes |   |   |   |   |   |
| Ethernet bytes: header 14, tag 4, FCS 4 | 22 | bytes | Same count the carrier uses |   |   |   |   |   |
| Line-rate extra: preamble 7, delimiter 1, gap 12 | 20 | bytes | ET-40 guide: included in every rate keyed or shown |   |   |   |   |   |
| 2. From audio packet to carrier frame, by packet time |   |   |   |   |   |   |   |   |
| Encryption also adds 2 trailer bytes and pads to a multiple of 4. Frame = IP packet + 2 + pad + 52 + 22. Two programs at 24-bit stereo, 48 kHz. |   |   |   |   |   |   |   |   |
| Packet time, ms | IP packet, bytes | Pad, bytes | Encrypted packet | Frame, bytes | Packets a second | One program, Mb/s | Two programs, Mb/s | Usable for News, Classical? |
| 1 | 328 | 2 | 384 | 406 | 1000 | 3.248 | 6.496 | No: over Premium |
| 2 | 616 | 2 | 672 | 694 | 500 | 2.776 | 5.552 | Yes |
| 4 | 1192 | 2 | 1248 | 1270 | 250 | 2.54 | 5.08 | No: too late |
| 5 | 1480 | 2 | 1536 | 1558 | 200 | 2.4928 | 4.9856 | No: fragments |
| "Too late" uses section 5: 18.0 ms of air chain, and 7.3 ms as the least buffer that covers the long route. At 4 ms that comes to 31.1 ms. The proposal's 5.25 Mb/s for 1 ms left out encryption and Ethernet. |   |   |   |   |   |   |   |   |
| Audio frame in use | 694 | bytes | Used as the test frame size |   |   |   |   |   |
| One program in use | 2.776 | Mb/s |   |   |   |   |   |   |
| Network feed without FEC | 2.54 | Mb/s |   |   |   |   |   |   |
| Network feed with 4+1 FEC | 3.175 | Mb/s | One parity packet, same size, for every four |   |   |   |   |   |
| News and Classical if FEC 10+1 were on | 6.1072 | Mb/s | Over 6.000 before anything else is added. 4+1 is worse. Neither can be used |   |   |   |   |   |
| 3. Load by class |   |   |   |   |   |   |   |   |
| Traffic | IP packet, bytes | Packets a second | Frame, bytes | Layer 2, Mb/s | Router count, Mb/s |   |   |   |
| Site controller, each way | 128 | 25 | 206 | 0.0412 | 0.0414 |   |   |   |
| Phone, each way | 200 | 50 | 278 | 0.1112 | 0.1116 |   |   |   |
| Cameras, 3 at 4.0 Mb/s, full packets | 1446 | 1037.34 | 1522 | 12.6307 | 12.6556 |   |   |   |
| Premium, to Cedar Hill | 5.7044 | Mb/s | Two programs, controller, phone |   |   |   |   |   |
| Room left in Premium, to Cedar Hill | 0.2956 | Mb/s | Enough for a second phone call (0.11), not for FEC |   |   |   |   |   |
| Premium, to studio | 3.3274 | Mb/s | Feed with FEC, controller, phone |   |   |   |   |   |
| Standard, shaped total | 13.8 | Mb/s | Sheet 3. Must be under 14.000. The gap of 0.2 covers stray and router traffic |   |   |   |   |   |
| Standard, burst total | 20000 | bytes | Must be under 32,000. Router default at 13,200 kb/s would be 41,250 |   |   |   |   |   |
| Cameras against their 13.2 class | 0.5444 | Mb/s | Spare, counted the router's way |   |   |   |   |   |
| Library copy on Path A | 3.3151 | hours | 18 GB, 1,394 data bytes in each 1,525 counted. Allowed 4.0 hours, 00:30 to 04:30 |   |   |   |   |   |
| Library copy on Path B at 256QAM | 2.3031 | hours | When Path A is down, fair weather |   |   |   |   |   |
| 4. Largest packet |   |   |   |   |   |   |   |   |
| Tunnel IP MTU | 1446 | bytes | Sheet 2 |   |   |   |   |   |
| After encryption | 1500 | bytes | Must be 1,500 or less |   |   |   |   |   |
| On the wire | 1522 | bytes | Carrier takes up to 1,522 |   |   |   |   |   |
| One byte larger, on the wire | 1526 | bytes | Too large, so 1,446 is the most |   |   |   |   |   |
| TCP MSS | 1406 | bytes | IP 20, TCP 20 |   |   |   |   |   |
| Most bytes added to any packet | 79 | bytes | Overhead setting on sheet 3. Audio adds 78, so 79 never under-counts |   |   |   |   |   |
| 5. Delay, mic to headphones, News and Classical |   |   |   |   |   |   |   |   |
| Mic preamp and console | 1.8 | ms | Inventory, Air chain delay |   |   |   |   |   |
| FM processor | 11.5 | ms | Same |   |   |   |   |   |
| Exciter and transmitter | 3.5 | ms | Same |   |   |   |   |   |
| Studio tuner and headphone amp | 1.2 | ms | Same |   |   |   |   |   |
| Air chain without the link | 18 | ms | Today's link is 7.4, so today's total is 25.4 |   |   |   |   |   |
| Encoder processing | 0.5 | ms | Codec guide, section 2. Filling the packet takes one packet time on top |   |   |   |   |   |
| Routers, two at 0.1 | 0.2 | ms | Router reference, section 7 |   |   |   |   |   |
| Path B, best case | 0.6 | ms | Path study, 256QAM, low. The faster path, so the buffer counts from here |   |   |   |   |   |
| Decoder after playout | 0.5 | ms | Codec guide, section 5 |   |   |   |   |   |
| Link, encoder in to decoder out | 11.8 | ms |   |   |   |   |   |   |
| Mic to headphones | 29.8 | ms | Classical can read up to 0.2 more if its packet always follows News on the radio |   |   |   |   |   |

… (43 more rows in the original file)

## Path\_A\_test\_sheet\_for\_Blackland.pdf

[Open the file](output/Path_A_test_sheet_for_Blackland.pdf) · PDF, 4 KB

```
Path A turn-up test parameters, order E-40718
Customer: Bluestem Public Radio. Turn-up Wednesday, May 20, 2026, 22:00. Test set at the studio NID, loopback at the Cedar Hill NID. Test port fixed 100 Mb/s full duplex.
Requests
1. Please run these three runs in place of the standard turn-up test and issue the birth certificate on them (Service Schedule section 5). Enter the Layer 2 rates if your set counts
Layer 2, the line-rate figures if it includes preamble and gap.
2. Please hold the circuit under test, not accepted, for the full 72 hours: to 22:00 Saturday May 23. If your test set cannot stay for Run 3, our ET-40 will take over with the same
figures.
3. Please have the NOC put the circuit on its protect route twice: 30 minutes on Wednesday night for Run 2, and 30 minutes on Friday May 22, time to be agreed, with our own
traffic on it.
4. Please confirm what happened on Sunday May 10, 00:12 to 03:41. Your survey shows average delay going from 2.4 to 6.0 ms (worst 7.1), with one frame lost at each end.
We read it as the protect route.
Services, the same in all three runs
Service
VLAN
PCP
Frame,
bytes
Counting
25%
50%
75%
100%
Policing step (125%)
Premium
2140
5
694
Layer 2, Mb/s
1.500
3.000
4.500
6.000
7.500
Line rate, Mb/s
1.54
3.08
4.62
6.17
7.72
Standard
2140
1
1,522
Layer 2, Mb/s
3.500
7.000
10.500
14.000
17.500
Line rate, Mb/s
3.54
7.09
10.63
14.18
17.73
Runs and pass limits. Delay limits are out and back, as a looped test reads them
Setting
Run 1: short route
Run 2: protect route
Run 3: short route, long run
Route
43 km working route. Lowest round trip
about 4.2 ms
690 km protect route, placed by your
NOC. Lowest round trip about 11.1 ms
43 km working route. Starts Wednesday
night
Configuration test
60 s a step, then policing step, each
service alone
Off
Off
Performance test
15 min, both services together
25 min, both services together
24 h, both services together
Frame loss ratio, no more than
Premium 5.5E-07
Standard 5.0E-03
Premium 5.5E-07
Standard 5.0E-03
Premium 5.5E-07
Standard 5.0E-03
Frame delay, max
Premium 15.60 ms
Standard 50.00 ms
Premium 15.60 ms
Standard 50.00 ms
Premium 15.60 ms
Standard 50.00 ms
Frame delay variation, max
Premium 4.40 ms
Standard 50.00 ms
Premium 4.40 ms
Standard 50.00 ms
Premium 4.40 ms
Standard 50.00 ms
Why these limits: our Premium traffic is live uncompressed audio with a short buffer. It must arrive within 7.8 ms one way on either route, and each program can lose no more
than one frame an hour. If a route switch happens during Run 3, please note the time and repeat the run. One test set sends at a time.
```
