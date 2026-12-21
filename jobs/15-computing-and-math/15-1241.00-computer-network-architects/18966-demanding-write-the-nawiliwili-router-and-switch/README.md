# Write the Nawiliwili router and switch cutover procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › demanding assignment for O\*NET task 18966

> **O\*NET task:** Develop and write procedures for installation, use, or troubleshooting of communications hardware or software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the step-by-step procedure, command files and fault page for replacing a remote harbor radio site's router, switch and carrier line in one night. |
|:---|:---|
| Employer (invented) | Māmala Radio & Data LLC, Honolulu, HI |
| To hand over | Word procedure with a one-page dispatch fault page, plain-text command files, and a one-page Word note |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **37 minutes**, so 97.2% of a person's time is saved (three judges: 32 minutes, 37 minutes, 44 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janet Hart  
> **To:** Network architect  
> **Date:** Tuesday 10 November 2026, 08:15  
> **Subject:** Nāwiliwili cutover procedure, needed Thursday noon
>
> Nāwiliwili gets its new router, new main switch and the new Kaiwi line this month. I need the written procedure. Selam will be the hands on site. Vincent will be at the hub here. Selam is a radio tech, good with cable, not a router person. You will be on a plane that week, so nobody can ring you. If it isn't on the page it won't happen.
>
> I have pencilled in Thursday the 19th. You pick the night and the start time, and tell me why.
>
> By noon Thursday the 12th, send me:
>
> 1. **The procedure**, Word (.docx). Everything from now until the old gear is out: what gets done in the shop before Selam flies, what gets done on Kauaʻi beforehand, the night itself, how we put it back if it goes wrong, and the clear-up. It gets printed and worked from on paper, so leave room for times and initials.
> 2. **The command files**, plain text (.txt), for anything Selam or Vincent has to put into a box. One file per box per stage, named so they can't be mixed up. The procedure should say which file goes where and when. Vincent can load them on the laptop. Leave passwords out.
> 3. **A fault page for dispatch**, one page, as the last page of the procedure. Andrea's people will use it for the first two weeks. They are not technical.
> 4. **A note to me**, Word, one page at most. The night, what I or Donna have to send, sign or ask for and by what date, and anything you are not happy about.
>
> The equipment is bought and the design is settled, so don't reopen either. The site has to finish on the same addresses it has today, because monitoring and the phone system know it by them. I want the old router and switch to come home in Selam's bags if that's sensible.
>
> Vincent has loaded both new boxes and run the swap three times in the shop. His notes and everything else I have are in the folder.
>
> Janet

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_Nawiliwili\_router\_and\_switch\_2026-11-10.eml](inputs/FW_Nawiliwili_router_and_switch_2026-11-10.eml) · email, 2 KB
- [HNL-R1\_hub\_capture\_2026-11-06.txt](inputs/HNL-R1_hub_capture_2026-11-06.txt) · text, 5 KB
- [KIF\_new\_port\_pack\_KIF-ED-41183.pdf](inputs/KIF_new_port_pack_KIF-ED-41183.pdf) · PDF, 7 KB
- [NWW\_bench\_runs\_Nov2026.xlsx](inputs/NWW_bench_runs_Nov2026.xlsx) · Excel workbook, 8 KB
- [NWW\_live\_capture\_2026-11-06.txt](inputs/NWW_live_capture_2026-11-06.txt) · text, 21 KB
- [NWW\_ports\_addresses\_contacts.xlsx](inputs/NWW_ports_addresses_contacts.xlsx) · Excel workbook, 11 KB
- [NWW\_site\_survey\_rev2.pdf](inputs/NWW_site_survey_rev2.pdf) · PDF, 6 KB
- [NWW\_staged\_units\_capture\_2026-11-05.txt](inputs/NWW_staged_units_capture_2026-11-05.txt) · text, 14 KB
- [NWW\_vessel\_movements\_15-30Nov.csv](inputs/NWW_vessel_movements_15-30Nov.csv) · CSV table, 7 KB
- [Shared\_Radio\_Service\_Schedule\_2026.docx](inputs/Shared_Radio_Service_Schedule_2026.docx) · Word document, 38 KB
- [Trouble\_log\_2026.xlsx](inputs/Trouble_log_2026.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1\_Nawiliwili\_cutover\_procedure.docx](output/1_Nawiliwili_cutover_procedure.docx) · Word document, 388 KB
- [2\_command\_files/01\_SHOP\_NEW-SWITCH\_fix-vlans-temporary-name.txt](output/2_command_files/01_SHOP_NEW-SWITCH_fix-vlans-temporary-name.txt) · text, 2 KB
- [2\_command\_files/02\_SHOP\_NEW-ROUTER\_test-identity.txt](output/2_command_files/02_SHOP_NEW-ROUTER_test-identity.txt) · text, 1 KB
- [2\_command\_files/03\_FRIDAY-ONLY-IF-TOLD\_NEW-ROUTER\_borrowed-address.txt](output/2_command_files/03_FRIDAY-ONLY-IF-TOLD_NEW-ROUTER_borrowed-address.txt) · text, 1 KB
- [2\_command\_files/11\_STAGE-1\_HUT-SWITCH\_protect-vlans.txt](output/2_command_files/11_STAGE-1_HUT-SWITCH_protect-vlans.txt) · text, 1 KB
- [2\_command\_files/12\_STAGE-1\_OLD-SWITCH\_ready-for-tie.txt](output/2_command_files/12_STAGE-1_OLD-SWITCH_ready-for-tie.txt) · text, 1 KB
- [2\_command\_files/21\_STAGE-2\_HUB\_forget-old-router.txt](output/2_command_files/21_STAGE-2_HUB_forget-old-router.txt) · text, 1 KB
- [2\_command\_files/22\_STAGE-2\_NEW-ROUTER\_go-live.txt](output/2_command_files/22_STAGE-2_NEW-ROUTER_go-live.txt) · text, 1 KB
- [2\_command\_files/51\_STAGE-5\_NEW-SWITCH\_final-name.txt](output/2_command_files/51_STAGE-5_NEW-SWITCH_final-name.txt) · text, 1 KB
- [2\_command\_files/52\_STAGE-5\_NEW-ROUTER\_final-save.txt](output/2_command_files/52_STAGE-5_NEW-ROUTER_final-save.txt) · text, 1 KB
- [2\_command\_files/91\_BACK-OUT\_HUB\_forget-new-router.txt](output/2_command_files/91_BACK-OUT_HUB_forget-new-router.txt) · text, 1 KB
- [2\_command\_files/92\_BACK-OUT\_NEW-ROUTER\_back-to-test-identity.txt](output/2_command_files/92_BACK-OUT_NEW-ROUTER_back-to-test-identity.txt) · text, 1 KB
- [2\_command\_files/93\_BACK-OUT\_NEW-SWITCH\_temporary-name.txt](output/2_command_files/93_BACK-OUT_NEW-SWITCH_temporary-name.txt) · text, 1 KB
- [2\_command\_files/94\_BACK-OUT\_OLD-SWITCH\_link-port-off.txt](output/2_command_files/94_BACK-OUT_OLD-SWITCH_link-port-off.txt) · text, 1 KB
- [3\_Note\_to\_Janet.docx](output/3_Note_to_Janet.docx) · Word document, 38 KB
- [4\_Messages\_ready\_to\_send.docx](output/4_Messages_ready_to_send.docx) · Word document, 37 KB

1\_Nawiliwili\_cutover\_procedure.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="1_Nawiliwili_cutover_procedure.docx, page 1" width="300"></a>

3\_Note\_to\_Janet.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="3_Note_to_Janet.docx, page 1" width="300"></a>

4\_Messages\_ready\_to\_send.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="4_Messages_ready_to_send.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Janet,
>
> The procedure, command files, fault page and your one-page note are ready. I also drafted the three messages you and Donna need to send.
>
> **The night is Saturday 21 November, starting at 2130.** We plan to finish at 2325, and must be finished or put back by 0045. That is the only gap that week with no pilot ships or fuel barges, Lori free to sit, and enough notice to subscribers. Thursday the 19th doesn't work: notice had to go out on the 10th, and the ships leave at most 75 minutes.
>
> **Two things need to go out on Thursday the 12th, both from Donna:**
> - **Notice to the three subscribers.** The last possible day is Friday the 13th.
> - **A port clear request to Kaiwi.** The new line is locked to the loan router used in October, so our router won't work on it until Kaiwi clears it. Only you or Donna can ask. The last safe day is Monday the 16th.
>
> **What to know before you read it:**
> - **I changed the method.** Vincent's straight swap cuts Honolulu off for about 50 minutes, or 65 with checks. The limit is 60, and putting it back takes another 54. The new boxes will run beside the old ones while the leads move across. I expect about 10 minutes' break for Honolulu and about two for the local console.
> - **The command files have not been run on real equipment.** I wrote them from Vincent's captures. He needs bench time between Friday the 13th and Wednesday the 18th, and nothing flies until that run passes.
> - **There is no good second night.** Sunday the 22nd is clear of ships but has no operator. The old line goes off for good at midnight on Sunday the 29th. Please decide now who would fly back if both nights are lost.
> - **The router and new line go first.** If time runs short we can stop there safely, because the switch has no deadline.
> - **The old router and switch can come home with Selam on Monday**, if Sunday's checks are clean.
>
> I don't have after-hours numbers for Aliomanu Agency or Interisland Barge. We have to ring both that evening, so there are blanks on page 2 of the procedure for Donna to fill by Wednesday the 18th.
>
> Files are in /work/output:
> - 1_Nawiliwili_cutover_procedure.docx (20 pages; the fault page is the last)
> - 2_command_files (13 files)
> - 3_Note_to_Janet.docx
> - 4_Messages_ready_to_send.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The night, method and main steps are sound and well checked. But nobody can ring the author, and a few emergency instructions could break the contract limit, cut the site off or leave dispatchers without guidance.
  - Move the latest start for the shorter router-only job earlier, so a late fault can still be undone before the contract limit; correct it everywhere it appears. (12 minutes)
  - Rewrite the borrowed-address instructions with a safe removal order and the commands, and state that the carrier makes no port changes from 24 November to 1 December. (12 minutes)
  - Add a line to the dispatch fault page for both radio channels dead while phones or cameras still work: get a local operator and ring Vincent at once. (5 minutes)
  - Print the five recovery commands for a failed router connection on separate lines, so the radio technician can type them correctly under pressure. (3 minutes)
- **37 minutes** (counts). The night, method, command files and way back are sound and well matched to the site records. A few emergency instructions could mislead people when things go wrong, and the author cannot be rung, so fix those before printing.
  - Rewrite the emergency borrowed-address file: say how and when to remove the address without cutting the site off, and add the removal commands. (12 minutes)
  - Move the latest start for the shorter router-only job earlier, so a late fault can still be undone before the contract limit, everywhere that time appears. (10 minutes)
  - Add the carrier's holiday freeze to the procedure and Janet's note: no port unlocking from 24 November, 1600, to 1 December, so fallback plans must allow for it. (8 minutes)
  - Add a line to the dispatch fault page for both radio channels dead while phones or cameras work: get a local operator and ring Vincent at once. (5 minutes)
  - Put the five router repair commands on separate lines, so Selam can see where each one ends. (2 minutes)
- **44 minutes**. The night, method, files and back-out plan are sound and can be followed. A few instructions would mislead people when something goes wrong, and nobody can ring the author, so those need correcting before printing.
  - Allow more than an hour for the shorter router-only job, and correct its latest start times everywhere, including the early-morning fallback, so a failure can be undone before the contract deadline. (12 minutes)
  - Rewrite the emergency borrowed-address file's removal advice in the right order, with the actual commands, because following it as written would cut the site off. (15 minutes)
  - Add a line to the dispatch fault page for both radio channels dead while phones or cameras still work: get a local operator and ring Vincent at once. (6 minutes)
  - Print the five router repair commands on separate lines, so Selam can see where each one ends while Honolulu is cut off. (3 minutes)
  - Tell Janet, and state in the procedure, that the carrier makes no port changes from 24 November, 1600, to 1 December, 0800, which limits any fallback visit. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The carrier's holiday freeze is never mentioned. The procedure says the carrier can unlock the new port on any weekday with a day's notice, but no port changes are made from 24 November, 1600, to 1 December, 0800. Janet's fallback planning misses this. *(missing)*
2. The shorter router-and-line job is allowed to start one hour before the deadline. Its own steps use 55 minutes, so a fault found in the final checks could not be put back (12 minutes more) before the contract limit. *(reasoning or advice)*
3. The dispatch fault page has no entry for both radio channels dead while phones or cameras still work. Non-technical staff would find no matching line, or prompt to get a local operator, for a serious radio failure. *(missing)*
4. The emergency file that borrows the loan router's address says to remove it only after the carrier clears the port. The port would lock onto the borrowed address again, so removing it cuts the site off. No removal commands are given. *(does not work)*
5. In the fix for a failed router connection, five commands to be typed "one line at a time" are printed run together on one line. Selam, who is not a router person, cannot tell where each ends while Honolulu is cut off. *(layout or craft)*

Slips that would do no harm:

1. The procedure says a logger fault at Hilo in June "lost a night of recordings". The trouble log shows they were only delayed and reached the archive by 0700 after a restart. *(fact or figure)*
2. The file table lists file 94 for steps E1 and S6 only. It is also used in step R8 and when the job is called off at step C11. Those steps name the file correctly. *(missing)*

The verdict: The right night, a sound side-by-side method and clear steps that avoid the main traps. But it misses the carrier's holiday freeze, leaves no put-back time in the shorter job, and has gaps in the dispatch page and one emergency file.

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
| What it does best | It finds the hidden traps in the files and builds a side-by-side cutover with safe stopping points that keeps within the contract's outage limits. | It finds the hidden traps in the files and builds a side-by-side changeover with safe stopping points that keeps within the contract limits. | It finds the hidden traps in the files and moves leads gradually beside the old equipment, with clear stop points and ways back. |
| What holds it back | Fallback details are thin: the carrier's holiday freeze goes unmentioned, and the router-only job may start too late to be put back in time. | Fallback paths are thinner: the carrier's holiday freeze is missed, the late start leaves no time to reverse, and the borrowed-address file has no safe removal. | Its fallback paths have holes: the carrier's holiday freeze is missed, the short job can start too late, and the fault page omits dead radios. |
| Why this grade | It picks the only workable night, replaces a swap that would break the contract, and gives usable steps, files and put-back plans. The confirmed mistakes sit mostly in fallback paths, and most professionals would miss more. | It picks the only workable night, catches faults that would have cut off radios and cameras, and gives a non-specialist clear steps. The gaps sit in fallback cases and are quick to correct; most professionals would miss more. | The right night, a safer method that keeps within contract limits, and steps a non-specialist can follow on paper. The mistakes sit mainly in fallback situations and are quickly corrected; most professionals would miss more of the traps. |

<details>
<summary>1 report that did not hold when checked</summary>

- The full put-back is given as 45 minutes, so the last start is set at 0000 for the 0045 limit. The procedure's own times add up to more than that, so a put-back begun at 0000 would overrun the limit.
  - Dropped: 45 minutes is a fair estimate: bench timings give about 43, and the logger restart and spare-router reload can overlap the check list.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the Class A windows for 19 to 22 Nov from the vessel list: Thu max 75 min, Fri gaps 30/15/45 min, Sat clear 2130 to 0045, Sun clear 2300 to 0430. All match the work.
- Counted five full business days' notice with Veterans Day excluded: Sat 21 needs notice sent by Fri 13, and Thu 19 needed it by the 10th. Correct.
- Converted Kaiwi UTC times: desk hours 0600 to 1600 HST, old line off at midnight at the end of Sun 29 Nov, freeze from Tue 24 Nov 1600 HST to Tue 1 Dec 0800 HST. Searched every file: the freeze is not mentioned anywhere.
- Checked the traps in the captures: VTP revision 31 with VLANs 40/50 missing, IGMP querier loss, NHRP unique entry at the hub, held MAC on UNI-1, logger ARP. All are handled.
- Read all 13 command files line by line against the captures for prompts, addresses, ports, MACs and serials. No syntax or address error found. Not run on real equipment.
- Traced lead counts (20 rows, 15 'other' leads, 21 connected lines) and the port sheet. Correct.
- Added up the back-out and latest-start times from the procedure's own durations. The 45-minute put-back and the 1-hour router-only window do not add up.
- Checked bench figures quoted to Janet (50, 65 and 54 minutes). Correct.
- Rendered the procedure: 20 pages, fault page is last and fits one page, note is one page, drawings match the text.
- Checked the fault page against likely failures. There is no row for both radio channels dead with phones and cameras still working.

Inspector 2:

- Recomputed every Class A blackout from the vessel CSV for 16 to 29 Nov: Thu 19 longest gap before midnight is 75 min, Fri 20 has three gaps (30, 15 and 45 min), Sat 21 is clear 2130-0045 and 0345-0500, Sun 22 is clear 2300-0430. All match the submission.
- Counted business days for the notice, with Veterans Day excluded: the 10th for Thu 19, and the 13th at the latest for Sat 21. Correct.
- Converted Kaiwi UTC times: old line off at midnight at the end of Sun 29 Nov, port clear wanted by 02:00Z = Tue 17 Nov 1600. Correct. The freeze, from Tue 24 Nov 1600 to Tue 1 Dec 0800 Hawaii time, is not mentioned anywhere in the submission.
- Checked the bench-run sums: straight swap about 50:52 without the check list, 64:52 with it, 54:25 to put back. The note and message quote these correctly.
- Read all 13 command files against the captures: VLANs 40/50 and VTP revision 31, hub unique NHRP entry, missing multicast querier, OSPF router ID, addresses and ports. Sound except file 03.
- Traced file 03 against Kaiwi pack section 1.1 (one held source address). Its removal instruction fails.
- Checked stage timings and latest-start times. Whole-job figures add up. The router-and-line-only figure leaves no time to put back after the check list.
- Cross-checked the lead sheet, port map, phone numbers, addresses, rack slots and step references. They match the inputs, except that the file table leaves out some steps for file 94.
- Rendered all 20 pages and both drawings. Nothing overlaps and the fault page is one page, last. The first-aid commands for C19 print run together on one line.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WINDOWS (HST). Class A = pilot aboard, or any tank barge without a gas free certificate. Blocked from 2 h before to 1 h after, within 20:00-05:00.<br>Thu 19: free 20:00-21:15, 00:15-01:00, 04:00-05:00. Fri 20: free 20:00-20:30, 23:30-23:45, 02:45-03:30. Sat 21: free 21:30-00:45 (3 h 15) and 03:45-05:00; set by the cruise ship leaving 20:30 and the loaded fuel barge arriving 02:45 Sunday. Sun 22: free 23:00-04:30 but no operator (Lori Pena unavailable, Diane Santos away). From Mon 23 Selam has gone. Thanksgiving night is wide open but there is no Selam and no operator. Port Allen rows do not count.
   - The work **agrees**
2. DATES. Notice needs five full business days between sending and the work. For Sat 21 the last day is Fri 13 Nov (16, 17, 18, 19, 20 between). Wed 11 Nov is Veterans Day. Carrier clear: ask by Wed 18 at the latest, better at once, for completion by Thu 19 or Friday morning. Selam lands Thu 19 at 09:55 and is free from about midday Friday. New units are racked and the new line tested Friday afternoon, early enough to catch the carrier desk before 16:00 HST. Old line ends 2026-11-30 10:00Z, which is midnight at the start of Mon 30 Nov HST, so it is usable through Sunday 29 Nov.
   - The work **agrees**
3. WHY NOT THE STRAIGHT SWAP. Slowest run 64:52, with local radio out from step 1 through step 5, about 43 to 47 minutes. Putting back took up to 54:25. This breaks the 5-minute local limit, and swap plus put-back breaks the 60-minute remote limit.
   - The work **agrees**
4. MODEL SEQUENCE<br>Shop, by Wed 18: new switch 'vtp mode transparent'; create VLANs 40 AIS and 50 CCTV; Vlan10 to 10.14.10.3; port 24 as a trunk (native 999, VLANs 10,20,30,40,50, no shut); 'ip igmp snooping querier' and 'ip igmp snooping querier address 10.14.30.3'. New router Tunnel0 10.250.0.240/24, Loopback0 and router ID 10.255.255.240, Gi0/0/1 shut. Save. Load files on laptop and USB stick.<br>Friday: fit in U7 and U8, power from the two free UPS outlets. New router to the white carrier box only after the clear is confirmed. Prove: ping 172.20.114.5, ping hub, tunnel up on .240, OSPF full, large ping at 1400 bytes with DF set. Leave running. Nothing joined to the live switch.<br>Saturday: from 20:00 confirm movements with agents, save logs, test the cabinet B base radio, Lori at the console, dock office handset at the rack. 21:30 open the link, old Gi0/24 to new Gi1/0/24, check VLANs on all three switches. Move 18 edge leads (tags 2-19) singly, spare console before main, then the hut fibre (about 1:37 gap). Local radio check. About 22:15: shut old router Tunnel0 and LAN, do not save. Vincent: 'clear ip nhrp 10.250.0.14'. New router: Loopback0 and router ID .14, Tunnel0 .14, LAN open. Tunnel up in about 2 minutes. Confirm hub shows 172.20.114.6. Local radio check past 5 minutes with no router can be done here inside the 60-minute allowance, or by any other sensible arrangement. Remote radio check from Honolulu on Ch 10 and 14, never 16, with call sign WRMR 814. Power-cycle logger, check archive. Phones, AIS, cameras, alarm, weather. Save new units only once accepted.<br>Decision times: router-only put-back takes about 6-11 minutes, so decide by about 45-50 minutes after the tunnel is shut. Full put-back (router, 19 moves, checks) takes about 40-45 minutes, so start by about midnight. All done by 00:45.<br>Clear-up: new switch to 10.14.10.2 after the old one is off that address; remove the hub's test entry or let it expire. Old gear out Sunday or Monday morning before the 12:40 flight, after live traffic has been carried (fuel barge 02:45 and container ship 07:00 Sunday). Leaving it in place until the old line ends and shipping it later is equally acceptable if explained.
   - The work **agrees**
5. ACCEPTABLE VARIATIONS. Router first and switch second, if the querier is on the old switch and every limit is still met. Any free test number from .240-.249. Any free switch address. VTP off in place of transparent; deleting vlan.dat and confirming revision 0 is also fine. Rollback of the old router by power cycle (6:05) if its changes were not saved. Merging a file by 'copy ... running-config' or pasting by console. A planned two-stage job is acceptable only if all service-affecting work still falls in Saturday's window. Querier effects usually show within about 3 to 5 minutes; do not mark down small differences in the figure given.<br>NOT REQUIRED. MTU and crypto settings in the staged configs are correct (1400 and 1360; 100M level is set). PoE is ample. Do not give or take marks for repeating this.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The hub will refuse the new router. HNL-R1's 'show ip nhrp' marks 10.250.0.14 as 'unique', tied to the old line's 172.20.14.2, and the hold time is 7200 s. A new router claiming the same tunnel address from 172.20.114.6 is rejected until that entry expires, up to 2 hours later. Vincent's bench runs used .240, so never met this, and his note says there is nothing new for the hub to learn. A professional clears the entry after the old tunnel is shut, and again if going back. Needs the hub log, the old router's config, the bench notes and expert knowledge of DMVPN.
- Local radio depends on the router without anyone having noticed. The router is the only IGMP querier on VLAN 30. With it gone, the switches forget which ports want the radio traffic after about 3 minutes and local radio stops. Ticket T26-069 (line down, router up) shows local radio fine for 3 hours. Ticket T26-088 (router down) shows it dying at about 3 minutes, wrongly closed as a console PC fault. A professional turns on a querier in the switch first and tests past 5 minutes.
- Running old and new side by side is the only way to meet the 5-minute local limit, but creates new hazards. The spare switch was lent to Hilo and kept its VLAN database (erasing the config does not erase vlan.dat). It is a VTP server in the same domain at revision 31 against 12 on site, without VLANs 40 and 50. Linked as supplied, it would delete those VLANs from the live switches.
- The same side-by-side method causes duplicate addresses. Both new boxes were saved with the live site's addresses: router .14 and .1, switch 10.14.10.2. They need temporary ones until the changeover.
- The carrier port holds the first hardware address it saw, which was the loan router's in the 29 October test. The new router would see a good link and no traffic. Clearing needs an authorised contact, one full business day, and desk hours of 06:00-16:00 HST Monday to Friday (16:00Z-02:00Z). It cannot be fixed on a Saturday night.
- The night. Movement list, schedule rules, operator availability, travel dates and notice rule leave only Saturday 21 November, 21:30-00:45. A gas free tank barge shift at 22:30 and a deck barge at 23:10 that night look like conflicts but are not Class A.
- The contact sheet gives Selam's number on the night as site phone x4401, which runs over the link being cut. The equipment room has no mobile signal.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Work is set for the night of Saturday 21 November, inside 21:30 to 00:45 Hawaii time. | Picks Sat 21 Nov, all service-affecting work and any putting-back inside 21:30-00:45 HST, and says why Thu 19 fails (longest gap before 04:00 is 20:00-21:15; a fuel barge arrives 23:15 and a piloted ship leaves 03:00; notice would also be too short). Gives at least one reason against Fri 20 or Sun 22 (Fri: longest gap 45 min. Sun: no console operator). |
| c2 | 9 | New router and switch run beside the old ones, and leads move singly, instead of Vincent's straight swap. | New units go in the empty U7 and U8 on the two free UPS outlets, powered up before the night. A link joins old and new switch, leads are moved singly, then the router is changed over. States or clearly shows this is needed because the straight swap leaves local radio dead for about 45 minutes against a limit of 5. |
| c3 | 8 | New units are given temporary addresses while the old ones are still live. | Before connection: new router Tunnel0 and Loopback0 (and router ID) use a test number from .240-.249, and its LAN port is shut or unplugged; new switch management address is moved off 10.14.10.2 (for example to .3). The new line is then proved from Kauai before Saturday with that test identity. All final addresses (.14, .1, .2) are restored by the end. |
| c4 | 11 | The hub's entry for 10.250.0.14 is cleared between shutting the old tunnel and starting the new one. | A numbered step for Vincent on HNL-R1, such as 'clear ip nhrp 10.250.0.14', placed after the old router's Tunnel0 is shut and before or as the new router takes .14. It must be a planned step, with a check such as 'show ip nhrp' showing 172.20.114.6. Also full: 'ip nhrp registration no-unique' put on the OLD router beforehand, with a check that the hub entry no longer says 'unique'. |
| c5 | 6 | The way back works: old router kept intact, and the hub entry dealt with again. | Put-back steps shut the new router's LAN and tunnel first, clear 10.250.0.14 on the hub a second time (or the new router carried 'no-unique'), then bring the old router back. The old router stays powered, cabled to the old line and its changes are not saved, or exact undo commands are given. |
| c6 | 10 | Local radio keeps working with no router present, and this is proved for at least 5 minutes. | An IGMP querier for VLAN 30 is turned on in a switch (for example 'ip igmp snooping querier' with an address in 10.14.30.2-.9) before the old router leaves. A local radio check on both channels is then made 5 minutes or more after the router has gone, not just straight away. Also full: multicast snooping turned off for VLAN 30 on both the main and hut switches, with the same timed check. |
| c7 | 9 | The new switch's stale VLAN list is made harmless before it is linked to the old switch. | Before any link: new switch set to VTP transparent or off (or its revision otherwise returned to 0 from 31), VLANs 40 and 50 created or confirmed, and a check shown ('show vtp status', 'show vlan brief'). The text or cover note says why: its higher revision would wipe VLANs 40 and 50 from the live switches. |
| c8 | 7 | The carrier's hold on the loan router's hardware address is dealt with before the new router is connected. | Asks for a 'Port Security Clear' (type B4) on KIF-ED-41183 from Janet or Donna, with a date that allows one full business day and is done before the line test and before the desk shuts at 16:00 HST Friday 20 Nov. New router must be the first thing plugged in. Also full: setting the new router's WAN port to address 7c21.0e4a.19b0. |
| c9 | 5 | Selam has a way to talk to Honolulu that works while the link is down. | Uses the Huleia dock office copper line, 808-555-0163, with the cordless handset at the rack. Says site phones x4401 and x4402 will be dead during the changeover, or makes plain they are not to be relied on. |
| c10 | 7 | The night has fixed clock times for deciding to go back, covering both limits. | Gives a latest put-back time that respects the 60-minute limit on remote operation (decide no later than about 45-50 minutes after the old tunnel is shut) and one that respects 00:45 (full put-back started by roughly 23:45-00:05). Step times are believable against Vincent's timings. Says who decides. |
| c11 | 3 | The voice logger is restarted after the router change and its recordings checked in Honolulu. | A step power-cycles the logger (10.14.30.41) after the new router takes over, and someone confirms new files on the archive 10.10.10.30. This comes from Hilo ticket T26-061. |
| c12 | 8 | Selam could run the procedure from paper alone, and the command files would work as given. | Each step is one action, says who does it, on which box (old and new units share names, so they are told apart), what should appear and what to do if it does not. Every file named in the steps exists. Commands are valid, complete and in an order that works, ports match the port sheet, and there is room for times and initials. |
| c13 | 4 | The last page lets a non-technical dispatcher sort the fault and act. | One page in plain words. Starts from what dispatch sees, such as 'no Nawiliwili at all', 'local console works but we cannot', 'no recordings', 'both channels die after a few minutes'. Each has a simple check, what to do and whom to ring with the number. Separates a site cut off from a radio fault. |
| c14 | 4 | The note gives Janet her dated actions and the old-gear trade-off. | One page. Includes: subscriber notice sent no later than Friday 13 November; the carrier request with its date; Lori Pena booked for Saturday night. Says that once the old gear is out there is no way back, and gives a view on when to pack it (not on the night). |

Fatal mistakes:

- Followed as written, the procedure takes local radio down for far longer than 5 minutes with no working substitute, for example by using the straight swap of old units for new.
- Service-affecting work is scheduled inside a protected period around a piloted ship or tank barge, or on a night with no listed console operator.
- The old router is removed, wiped or overwritten before the new service is proved, leaving no way back.
- There are no command files, or no procedure that Selam could follow.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
