# Revise the ferry company's network as-built record

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › demanding assignment for O\*NET task 18969

> **O\*NET task:** Develop network-related documentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a new as-built network record and schedules for a ferry company, showing how each service travels and what happens when any circuit fails. |
|:---|:---|
| Employer (invented) | Buttermilk Channel Ferry Company, New York, NY |
| To hand over | Word record with drawings, and Excel workbook of schedules |
| Time a person needs from scratch | **50 hours** (three estimates: 50, 50, 60) |
| Left for a person after the AI | **25 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **BUTTERMILK CHANNEL FERRY COMPANY: SERVICE DESK**
>
> **Work order:** REQ-26-0814  
> **Raised:** Thursday, August 13, 2026  
> **Requested by:** Sharon Scott, Director of Technology  
> **Assigned to:** Network Architecture  
> **Category:** Network documentation  
> **Due:** Friday, August 28, 2026
>
> **Subject: BCF-NET-001 Network As-Built Record, Revision 4**
>
> Please prepare Revision 4 of the Network As-Built Record. Revision 3 dates from November 2023 and its author, Marcus Turner, has since left the company.
>
> From Tuesday, September 8, Corlears Managed Networks will watch our network outside office hours. Emma Soto, their transition manager, will issue the record to their night engineers. None of them has seen our network. When a circuit fails at 3 a.m., the engineer on shift must be able to tell from the record which services are affected, which are not, and what has taken over. The record will be sent to them as you hand it over.
>
> Revision 4 is to describe the network as it runs today and is to replace Revision 3 entirely. It is to contain:
>
> 1. Sites, equipment, circuits, switching, addressing and routing.
> 2. Drawings of the wide area connections, the switching at South Street and Erie Basin, and the routing.
> 3. For each service on the service register, the route it takes in normal running, in each direction.
> 4. What becomes of each service, and for roughly how long it is interrupted, if each circuit in the circuit file is lost. Treat the E-LAN port by port and as a whole. Include any single outside fault that would take more than one circuit. "Lost" means the service has failed in the carrier's network or on the radio path, with our own equipment still running.
> 5. The points you could not settle from the papers, and those that need a decision from me, each with a proposed owner.
>
> Brandon Kim's device collection of August 12 is attached, with the circuit file, change log, address and asset exports, service register, Revision 3 and recent carrier correspondence. Individual desk and camera ports need not be listed.
>
> Please do not include proposals for redesign. No change may be made to the network before September 8.
>
> **To be handed over**
>
> - The record, as one Word document (.docx) with the drawings in it.
> - The schedules, as one Excel workbook (.xlsx): equipment, links between devices, circuits, VLANs and addresses, service routes, effect of each loss, and open points.
>
> Sharon Scott  
> Director of Technology

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Asset\_Register\_Network\_2026-08-07.csv](inputs/Asset_Register_Network_2026-08-07.csv) · CSV table, 4 KB
- [BCF-NET-001\_Network\_As-Built\_Record\_Rev3.docx](inputs/BCF-NET-001_Network_As-Built_Record_Rev3.docx) · Word document, 108 KB
- [Circuit\_File\_2026-08.pdf](inputs/Circuit_File_2026-08.pdf) · PDF, 12 KB
- [Collection\_COL\_Varick\_colocation.txt](inputs/Collection_COL_Varick_colocation.txt) · text, 32 KB
- [Collection\_EBN\_Erie\_Basin.txt](inputs/Collection_EBN_Erie_Basin.txt) · text, 47 KB
- [Collection\_SST\_South\_Street.txt](inputs/Collection_SST_South_Street.txt) · text, 55 KB
- [Collection\_Terminals\_P11\_E34\_LIC\_BRG.txt](inputs/Collection_Terminals_P11_E34_LIC_BRG.txt) · text, 46 KB
- [IPAM\_Export\_2026-08-10.csv](inputs/IPAM_Export_2026-08-10.csv) · CSV table, 4 KB
- [Network\_Change\_Log\_since\_Rev3.xlsx](inputs/Network_Change_Log_since_Rev3.xlsx) · Excel workbook, 8 KB
- [Service\_Register.xlsx](inputs/Service_Register.xlsx) · Excel workbook, 6 KB
- [TMN\_Planned\_Work\_PW-60218.eml](inputs/TMN_Planned_Work_PW-60218.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BCF-NET-001\_Network\_As-Built\_Record\_Rev4.docx](output/BCF-NET-001_Network_As-Built_Record_Rev4.docx) · Word document, 1.2 MB
- [BCF-NET-001\_Network\_Schedules\_Rev4.xlsx](output/BCF-NET-001_Network_Schedules_Rev4.xlsx) · Excel workbook, 52 KB

BCF-NET-001\_Network\_As-Built\_Record\_Rev4.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BCF-NET-001_Network_As-Built_Record_Rev4.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BCF-NET-001_Network_As-Built_Record_Rev4.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Sharon,
>
> Revision 4 of the Network As-Built Record is ready as a Word document (23 pages) with its Excel schedules. It opens with a fault guide for the night engineers, and each circuit then has its own card.
>
> **The network has less backup than Revision 3 says**
> - **South Street:** the Cortlandt wavelength and the TMN E-LAN port run in the same street cable (SS-144). One cut stops dispatch, the passenger displays and the contact center until it is repaired.
> - **Long Island City:** its LTE backup does not work, although the 2025 test was recorded as a pass. If its E-LAN port fails, the landing is cut off.
> - **Card authorization and crew internet:** nothing takes over if Hudson fails, or if Varick Street's E-LAN port fails.
> - **Office internet:** nothing takes over if Battery fails. The fix logged as done in April (CHG-26-014) is not in the device.
> - **Microwave:** it is not a standby. It carries the nightly work-pack copy and camera control, and its repair cover is weekdays only.
>
> **How far to rely on it**
> - Brandon's collection ran while TMN had South Street's E-LAN port down for planned work. I therefore calculated the normal routes from the configurations.
> - With that port removed, the same calculation matches all 258 routes he collected.
> - Interruption times are also calculated, not measured.
> - Brandon should repeat the read-only collection on an ordinary night before September 8. It should also confirm that South Street's E-LAN port has recovered.
>
> **Before it goes to Corlears**
> 1. Who may report faults at night, and whom should Corlears call? Carriers accept faults only from your department, and the papers give no night contact. Section 1.4 has a blank for it.
> 2. How will Corlears log in and receive alarms? Both depend on South Street, and a Battery failure raises no alarm at all.
> 3. Are you content for Corlears to see the open points? They include the East 34th Street guest Wi-Fi, where I found nothing separating guests from company networks.
>
> Section 13 lists all 25 open points with proposed owners; 11 are for your decision.
>
> **Not in the record, for you only**
> - The device passwords and keys have not been changed since Marcus Turner left. CHG-26-025 is set for after Labor Day, just as Corlears starts.
> - Please do not forward Brandon's collection files. They contain readable keys.
>
> I left passwords, carrier account numbers and charges out of both files. "Prepared by" reads Network Architecture, and your approval date is blank.
>
> Files are in output/:
> - BCF-NET-001_Network_As-Built_Record_Rev4.docx
> - BCF-NET-001_Network_Schedules_Rev4.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every service route and failure effect I checked agrees with the device settings. Night engineers can find the fault, effects and phone number quickly. The known slips are small, and the fault tables or open points cover those that matter.
- **Nothing** (the middle answer). A night engineer can identify each failed circuit, see what stops and who to call. The remaining slips are small: the address dependency is disclosed as an open point, correct tests appear elsewhere, and one camera count is wrong.
- **Nothing**. A night engineer can find the failed circuit, what stops, what takes over and whom to call. The known slips are small: the ticket machine risk appears in the open points, and the circuit cards give the right checks.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. On the SS-144 card, summary grid and matching spreadsheet rows, say ticket sales and card payments continue at first but may stop when machines' address leases expire, citing OP-15.
- **25 minutes** (counts). On the SS-144 card, front fault table and matching schedule rows, say ticket sales and card payments keep running only until machines' address leases expire, duration unknown, citing OP-15.
- **25 minutes**. On the cable-cut card, summary table and matching spreadsheet rows, say ticket sales and card payments continue at first but may stop once machines' network addresses expire, time unknown.

### Confirmed mistakes

Mistakes that matter:

1. The card for a cut of street cable SS-144 lists ticket sales and card payments as simply "not affected". Ticket machines get their network addresses from South Street, so a long cut could stop them. The record admits this only in open point OP-15. *(missing)*

Slips that would do no harm:

1. Section 1.3 says that for every circuit except CF-02 the engineer should check router neighbors. The two internet circuits have none: Hudson needs its tracking check and Battery a ping. The symptom table and the circuit cards give the right tests. *(reasoning or advice)*
2. The network address table in the record, and the matching workbook sheet, say Erie Basin has nine cameras. The switch configurations show eight: five in the yard, two at the fuel dock and one at the gate. *(fact or figure)*

The verdict: The record correctly works out every service route and the effect of each circuit loss, and night engineers can use it. Its main gap is the shared-cable card, which omits that ticket machines could eventually stop in a long cut.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A one-page fault table and a card per circuit tell a night engineer what failed, what took over and whom to call. | It finds the hidden failures in backup paths and turns them into a one-page grid and a card per circuit that a night engineer can follow. | It finds the hidden traps in the papers and turns them into a fault guide a stranger could use at 3 a.m. |
| What holds it back | The card for the shared street cable says ticket sales are unaffected, without warning that a long cut could stop the machines. | The card for the shared street cable calls ticket sales and card payments unaffected, leaving the address-server risk in a long outage to an open point. | The card for the shared street cable calls ticket machines unaffected, leaving the risk of a long cut to an open point. |
| Why this grade | It finds the hidden shared cable, the backup that does not work and the fix never made, and noticed the network data was collected during an outage. Most professionals would miss some of these. Its slips are small. | It saw the network data was collected during an outage, worked out the normal routes, and exposed backups that do not work. Most professionals would miss some of these. The confirmed mistakes are few and limited. | It spots that the data was collected during an outage, that two "separate" circuits share a cable, and that several backups do not work. Most professionals would miss some of these. Its slips are small. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt OSPF costs, areas, HSRP priorities, tracking and NAT lists from all 19 device configurations, then derived the normal route of SV-01 to SV-11 in each direction: all match section 10 and the Service routes sheet
- Worked out the effect of losing each circuit (each E-LAN port, the whole E-LAN, CF-02 to CF-09) and compared it with section 1.1, the section 11 cards and the workbook sheets: no disagreement in services, takeover routes or times
- Checked shared faults (cable SS-144, node BS2, BS2 premises, Hudson with the LTE tunnels, Meridian) against the circuit file layouts: correct, including no transit from South Street through Erie Basin
- Checked the Long Island City tunnel: broadcast on lic-rt1, point-to-point default on col-rt1; the finding of no working backup is right
- Checked CHG-26-014: no IP SLA or track on the sst-cr1 default route; the finding is right
- Counted the collected OSPF routes: 43+45+44+44+41+41 = 258, as claimed
- Checked collection time against PW-60218: 01:38 to 01:51 Eastern, inside the 00:14 to 03:52 outage; correct
- Checked the spanning-tree result for VLAN 70 from base MAC addresses: sst-as2 is root, Po1 and sst-as1 Te1/1/2 blocked; correct
- Compared equipment models, serials, software, addresses, circuit IDs, phone numbers and hours with the sources: no errors found
- Viewed all five drawings and the rendered pages: legible, ports and costs match the configurations, 23 pages as stated, contents page numbers correct
- Counted Erie Basin camera ports in the configurations: 8, but the record says nine

Inspector 2:

- Built my own OSPF model (areas 0 and 10, ABR rules, link costs) with CF-01-1 removed. It matched all 211 LAN and loopback routes I compared in the six collected tables, with no mismatches. The O routes in the files total 258 (82+88+88), as claimed.
- Worked out the normal route of SV-01 to SV-11 in each direction from configs, HSRP states and default-route types. All match section 10 and the Service routes sheet, including the asymmetric SV-02, SV-03, SV-06 and SV-11.
- Re-ran the model for each E-LAN port type, the whole E-LAN, CF-02, CF-03, CF-04 and cable SS-144. The results match the section 1.1 grid, the cards and the Effect of loss sheet.
- Checked NAT lists and default routes. SV-05 and SV-10 are indeed lost on CF-04 and on CF-01-2, because sst-cr1 sends the traffic to Battery untranslated. SV-08 does survive on Battery.
- Checked the Long Island City tunnel. The lic-rt1 end is set to broadcast and the col-rt1 end is point-to-point, so it shows FULL but gives no routes. The record is correct.
- Checked takeover times. The 40-second OSPF dead timer, the SLA check (10 s frequency, 20 s down delay, 60 s up delay) and CF-02 port-down behaviour support the 40 s, 30 s and 'few seconds' figures.
- Checked shared faults against the circuit file. SS-144 fibers 11/12 and 47/48, node BS2 with Pier 11, and LTE dependence on Hudson are all correctly described.
- Compared the Equipment sheet with the asset register and collection by script. The only differences are the replaced sst-as1 and the added units, and all are explained.
- Worked out spanning tree by hand. sst-as2 is root for VLAN 70 and the blocked links are as drawn in Figures 2 and 3.
- Checked phone numbers, circuit IDs, rates, addresses, change numbers and dates against the inputs. No errors found.
- Viewed all five drawings and rendered the Word file (23 pages, as stated). Everything is readable and the ports, costs and addresses are right.
- Counted open points: 25 in total, 11 for decision, each with a proposed owner, as the message says. No passwords, keys or account numbers seen in either file.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS WERE REACHED. Every route was traced router by router from the supplied configurations, for normal running and for each loss. Device names below are the Layer 3 devices passed through, in order.
   - The work **agrees**
2. NORMAL ROUTES<br>SV-01 OCC to dispatch: sst-cr2, wavelength, col-cr1. Return is the reverse.<br>SV-02 video, Erie Basin to OCC: ebn-cr2, ebn-cr1, E-LAN, sst-cr1. Camera control, OCC to Erie Basin: sst-cr2, microwave, ebn-cr2.<br>SV-03 South Street to Erie Basin (bulk): sst-cr2, microwave, ebn-cr2. Return: ebn-cr2, ebn-cr1, E-LAN, sst-cr1.<br>SV-04 terminal to ticketing: terminal router, E-LAN, col-rt1, col-cr1. Return is the reverse.<br>SV-05 terminal to internet: terminal router, E-LAN, col-rt1, Hudson Exchange.<br>SV-06 OCC to displays: sst-cr2, sst-cr1, E-LAN, terminal router. Return: terminal router, E-LAN, sst-cr1.<br>SV-07 office internet: sst-cr1, Battery Broadband.<br>SV-08 OCC internet: sst-cr2, wavelength, col-cr1, col-rt1, Hudson Exchange. The default route from Varick Street is external type 1, which always beats the type 2 default from sst-cr1.<br>SV-09 fuel telemetry: ebn-cr2, ebn-cr1, E-LAN, col-rt1, col-cr1. Return: col-cr1, col-rt1, E-LAN, ebn-cr1.<br>SV-10 crew internet: ebn-cr2, ebn-cr1, E-LAN, col-rt1, Hudson Exchange.<br>SV-11 contact center: sst-cr1, sst-cr2, wavelength, col-cr1. Return: col-cr1, wavelength, sst-cr2.
   - The work **agrees**
3. EFFECT OF EACH LOSS (services not named keep their normal route)<br>CF-01-1 South Street E-LAN port: nothing lost. SV-02 video and SV-03 return go ebn-cr2, ebn-cr1, E-LAN, col-rt1, col-cr1, wavelength, sst-cr2. SV-06 goes sst-cr2, wavelength, Varick Street, E-LAN, terminal. Up to about 40 s. Gateways do not move, because link loss forwarding was not ordered, the port stays up, and the tracking on sst-cr1 is never triggered. This is harmless: traffic crosses to sst-cr2.<br>CF-01-2 Varick Street E-LAN port: SV-05 lost at all four terminals. SV-10 lost. SV-04 and SV-09 (toward Varick Street) go over the E-LAN to sst-cr1, then sst-cr2 and the wavelength. SV-09 return goes col-cr1, sst-cr2, microwave, ebn-cr2. Up to about 40 s.<br>CF-01-3 Erie Basin E-LAN port: nothing lost. SV-02, SV-03, SV-09 and SV-10 all use the microwave, then the wavelength for Varick Street. Up to about 40 s.<br>CF-01-4, CF-01-5, CF-01-7 (P11, E34, BRG): nothing lost. SV-04, SV-05 and SV-06 for that terminal use its LTE tunnel to col-rt1. SV-06 reaches col-rt1 over the wavelength. Up to about 40 s.<br>CF-01-6 (LIC): SV-04, SV-05 and SV-06 lost at LIC until repaired.<br>CF-01 whole: LIC lost as above. P11, E34 and BRG on LTE. Erie Basin on the microwave. South Street to Varick Street unchanged.<br>CF-02 wavelength: nothing lost. The port goes down at both ends, so VLAN 30 and 35 gateways move to sst-cr1 (priority 110 less 20 is 90, below 100). SV-01 and SV-11 use the E-LAN. SV-02 control and SV-03 use the E-LAN, not the microwave. SV-08 leaves by Battery Broadband. A few seconds.<br>CF-03 microwave: nothing lost. SV-02 control and SV-03 go sst-cr2, sst-cr1, E-LAN, ebn-cr1. Up to about 40 s, so loss of the 'standby' is noticed.<br>CF-04 Hudson Exchange: SV-05 (all terminals) and SV-10 lost. SV-08 moves to Battery Broadband through sst-cr1 after about 20 to 40 s (10 s probes, 20 s delay). LTE tunnels are also down, because they end on this service, but terminals stay on the E-LAN.<br>CF-05 Battery Broadband: SV-07 lost until restored. Everything else unaffected.<br>CF-06 to CF-09 LTE alone: no service affected. That terminal has no backup meanwhile (LIC never has).<br>Cable SS-144 (CF-01-1 and CF-02 together): SV-01, SV-06 and SV-11 lost. SV-02 and SV-03 continue over the microwave. SV-07 and SV-08 use Battery Broadband. SV-04, SV-05, SV-09 and SV-10 are normal.
   - The work **agrees**
4. ACCEPTABLE ALTERNATIVES<br>A worker may also list a loss of TMN node BS2, which serves South Street and Pier 11. If TMN equipment alone fails, nothing is lost: Pier 11 goes to LTE and South Street uses the wavelength. If the whole building is lost, the result is as for SS-144 with Pier 11 on LTE. Naming the event by manhole MH 2216 or by the building lateral is fine if CF-01-1 and CF-02 are tied together.<br>Interruption times may be given as ranges. 30 to 50 s for OSPF and 1 to 10 s for the wavelength are acceptable.<br>SV-02 may be shown as one service with two directions, or split into video and control.<br>Saying that the results are worked out from configuration and need a live test is correct and welcome, if the result is still stated.
   - The work **agrees**
5. USEFUL EXTRAS (no points needed): South Street holds the log, SNMP and TACACS servers, so in an SS-144 cut the monitoring there cannot see sites that are still working. For VLANs 30 and 35 the spanning tree root is sst-cr1 and the gateway is sst-cr2, so traffic crosses the single working member of port-channel 1. The VLAN 70 trunk between the cores is blocked at one end.
   - The work **agrees**
6. SMALL CORRECTIONS: the eight in c12. Also, the Erie Basin E-LAN port is 500 Mb/s (Revision 3 says 200) and col-as1 is a C9300-24T.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Microwave in normal use. sst-cr2 configuration puts Te1/0/2 (10.255.30.1) in area 10 by its network statement, and ebn-cr2 does the same. Cost 1000 is irrelevant on sst-cr2, because OSPF prefers intra-area routes to inter-area routes. VLANs 30 and 35 have their gateway on sst-cr2 (change CHG-24-031). A professional combines gateway, area and cost, and records the uneven routes.
- Long Island City backup. lic-rt1 Tunnel100 has 'ip ospf network broadcast'. col-rt1 Tunnel103 has no such line, so it is point-to-point by default. The neighbor reaches FULL, as the col-rt1 output shows, but neither side can use the link in its route calculation. The change log (CHG-25-011) passes LIC on the FULL state alone. A professional does not accept that as proof.
- Varick Street E-LAN port loss. Terminals still hold a default route toward col-rt1 through South Street. The next router, sst-cr1, looks up its own table and finds its static default. Its translation list NAT-INSIDE permits only 10.10.0.0/16, and the circuit file says Battery Broadband accepts only its own addresses. It must be followed router by router.
- Varick Street internet loss. The same translation gap applies. The change log (CHG-25-056) passed the test on routes alone, with the landings closed.
- Shared cable. The circuit file lists TMN port 4471-01 in cable SS-144, fibers 11 and 12, and, on another page, Cortlandt segment 2 as TMN leased fiber SS-144, 47 and 48. The Cortlandt order says 'carrier diverse'. With both lost, the OSPF backbone splits and the microwave cannot stand in, except to Erie Basin.
- Collection taken during a fault. Device clocks are in UTC and no time zone is configured. The TMN email gives Eastern times. Route ages of about 1 hour 23 minutes and the missing E-LAN neighbors on sst-cr1 agree with a failure at 00:14 Eastern. The microwave routes on sst-cr2 are the same with or without that failure.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | South Street VLANs 30 and 35 normally reach Erie Basin by microwave, and traffic returns another way. | States that SV-03 traffic toward Erie Basin, and SV-02 camera control toward Erie Basin, normally leaves sst-cr2 over the microwave (CF-03) to ebn-cr2, although Revision 3 calls it a standby with cost 1000. Gives the reason: the link is in OSPF area 10, so sst-cr2 has an intra-area route, which always beats an inter-area route whatever the cost. States that the return direction (including the SV-02 video) runs ebn-cr2, ebn-cr1, E-LAN, sst-cr1. |
| c2 | 10 | Long Island City is recorded as having no working LTE backup. | States that losing CF-01-6, or the whole E-LAN, cuts off LIC: SV-04, SV-05 and SV-06 are lost there until the carrier restores service. Gives the cause: lic-rt1 Tunnel100 is set to OSPF network type broadcast while col-rt1 Tunnel103 is point-to-point (the tunnel default), so the neighbor shows FULL but no routes are usable. Notes that the February 2025 test never pulled the E-LAN at LIC, so its pass proves nothing. |
| c3 | 10 | Loss of the Varick Street E-LAN port (CF-01-2) stops card authorization at all four terminals and Erie Basin internet. | For CF-01-2, shows SV-05 lost at P11, E34, LIC and BRG and SV-10 lost, while SV-04 and SV-09 continue through South Street and the wavelength. Explains that the traffic now passes through sst-cr1, which uses its own static default route to Battery Broadband, and sst-cr1 translates only 10.10.0.0/16, so terminal and Erie Basin addresses go out untranslated and are dropped. LTE does not help because its cost (2000) is higher. |
| c4 | 7 | Loss of Varick Street internet (CF-04) stops SV-05 and SV-10 even though the default route moves. | States that the default route moves to sst-cr1 but card authorization at all terminals and Erie Basin internet (SV-10) stay lost, because the sst-cr1 translation list covers only 10.10.0.0/16. SV-08 recovers through Battery Broadband. Notes that the November 2025 test checked routes only, not user traffic. Notes that the LTE tunnels are also down during this loss. |
| c5 | 6 | The E-LAN tail and the Cortlandt wavelength at South Street are identified as sharing one cable. | States that CF-01-1 and CF-02 both run in TMN cable SS-144 out of 88 South St toward Broad St (fibers 11 and 12, and leased fibers 47 and 48), so one cut takes both. Says the "carrier diverse" wording on the order and in Revision 3 is not physical diversity. |
| c6 | 9 | The effect of losing CF-01-1 and CF-02 together is correct, including what the microwave does not do. | States that South Street loses Varick Street and all terminals: SV-01, SV-06 and SV-11 are lost. SV-02 and SV-03 continue over the microwave, and SV-07 and SV-08 continue on Battery Broadband. SV-04, SV-05, SV-09 and SV-10 are unaffected. Explains that the microwave reaches only Erie Basin, because area 0 is split and an area border router will not use area 0 routes learned through area 10. |
| c7 | 7 | Loss of Battery Broadband (CF-05) is shown as stopping office internet only, with no changeover. | States that SV-07 is lost until Battery Broadband returns, because sst-cr1 has an untracked static default route and the provider port stays up. States that SV-08 is unaffected because VLAN 30 uses sst-cr2, whose default is the type 1 external route through Varick Street. Notes that CHG-26-014 is closed as complete but the tracking is not in the configuration. |
| c8 | 6 | The August 12 routing tables are recognized as showing a failed-over network, not normal running. | States that the collection ran at about 05:38 to 05:51 UTC, which is 01:38 to 01:51 Eastern, inside TMN loss of service on CF-01-1 (00:14 to 03:52 Eastern). Normal routes are worked out from the configurations: SV-06 runs sst-cr2, sst-cr1, E-LAN, terminal, not through Varick Street as the captured tables show. |
| c9 | 7 | The other effect-of-loss entries are present and correct for every circuit. | One schedule covers every circuit and service. Check these: CF-01-1, nothing lost, SV-02 and SV-03 return and SV-06 go through Varick Street. CF-01-3, nothing lost, all Erie Basin traffic on the microwave. CF-01-4, 5, 7, all terminal services move to LTE. CF-02, nothing lost, SV-01 and SV-11 use the E-LAN. CF-03, nothing lost, SV-02 and SV-03 use the E-LAN. CF-06 to CF-09 alone, no effect. Whole E-LAN, only LIC lost. All correct. |
| c10 | 5 | The spanning tree root and active gateway are right for every South Street VLAN. | VLANs 10, 20, 30, 35, 40: root sst-cr1. VLAN 70: root sst-as2, because it has no configured priority anywhere and sst-as2 has the lowest base MAC address (005d.731c.4a80). Active gateway: sst-cr1 for 10, 20, 40 and 70, sst-cr2 for 30 and 35. |
| c11 | 5 | Interruption times and gateway movement are right for each kind of circuit loss. | E-LAN ports and microwave: up to about 40 seconds, because our port stays up and OSPF waits for its default dead timer. South Street gateways do not move on E-LAN loss, contrary to Revision 3. Wavelength: a few seconds, because the port goes down and the VLAN 30 and 35 gateways move to sst-cr1. Varick Street internet: about 20 to 40 seconds for SV-08. |
| c12 | 6 | The schedules correct the stale or missing entries in the source records. | At least seven of eight: sst-as1 is a C9300-48P, serial FJC27221Q4X. VLAN 20 is 10.10.20.0/23. E34 has VLAN 50, 10.42.50.0/24. An unregistered switch, barge-sw, is on ebn-as1 Gi1/0/24. South Street port-channel 1 runs on one member (Te1/0/16 down). ebn-as2 has one uplink, to ebn-cr1 only. VLAN 60 (10.10.60.0/24) is in the address export but on no device. Erie Basin gateways are active on ebn-cr2. |
| c13 | 7 | The three drawings agree with the devices and can be read without help. | Wide area, switching and routing drawings, all legible at page size. They carry device names, port numbers, circuit references and addresses. The routing drawing shows areas 0 and 10 with the microwave in area 10, and both default route origins. The switching drawing shows the single ebn-as2 uplink. No overlapping text or labels. |
| c14 | 5 | Open points separate what is proven from what is not, and give an owner for each decision. | Says which failover behavior has been tested (LTE at P11, E34 and BRG), and which is worked out from configuration only. Open points include at least four of: LIC backup, translation list on sst-cr1, missing tracking under CHG-26-014, shared cable SS-144, barge switch overdue for removal, no undisturbed collection. Each has a named or titled owner. Nothing is presented as already fixed, and there is no redesign. |

Fatal mistakes:

- The record or workbook, which goes to an outside firm, reproduces credentials from the configurations: LTE pre-shared keys (Gull-...), the SNMP community string, the TACACS key or the password hashes.
- The record repeats Revision 3's resilience statements as true (South Street survives any two losses, every terminal has LTE backup, either internet service serves all sites), so a night engineer would be misled in a real failure.
- There is no statement of what happens to services when circuits fail.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
