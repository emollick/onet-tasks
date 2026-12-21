# Choose replacement switches and Wi-Fi

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › demanding assignment for O\*NET task 19011

> **O\*NET task:** Research hardware or software products to meet technical networking or security needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Pick, price and justify new switches, access points and fiber optics for a two-building cold storage site within a fixed budget. |
|:---|:---|
| Employer (invented) | Stroudwater Cold Storage Co., Portland, ME |
| To hand over | Word memo of 2 to 3 pages and Excel workbook |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 28) |
| Left for a person after the AI | **12 minutes**, so 99.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 12 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nicholas Vasquez <nvasquez@stroudwatercoldstorage.com>  
> **To:** Brittany Andrews <bandrews@stroudwatercoldstorage.com>  
> **Date:** Tuesday, October 13, 2026, 8:37 AM  
> **Subject:** Picking the new switches and Wi-Fi
>
> Hey Brittany,
>
> So we got the money for the network refresh, and I'd like you to run with the product side. Work out what we should buy to replace the switches and the Wi-Fi in both buildings, including whatever goes between the closets to connect it all.
>
> I've been leaning toward Meridell for the whole thing. The webinar was slick, it's one dashboard, we'd get Wi-Fi 7 and 10-gig, and Anita's number looks good. If that's the way to go, great. If you'd do something else, tell me what and why. No hard feelings either way.
>
> Everything I have is in the folder: my notes, the port list, the site survey and fiber tests, a year of closet temperatures, September traffic, the product sheets, prices from three places, and what everybody told me they need. I doubt we can have it all for the money, so pick what gives and stand behind it.
>
> Two things by Friday the 23rd, please:
>
> 1. A memo to Judith, 2 to 3 pages, in Word. She's the GM, she signs it, and she isn't a network person. Tell her what to buy, what it costs, what we're not getting and why, and what has to happen when.
>
> 2. An Excel workbook behind it that I can check and order from. I'm after each closet's ports and PoE, the links between closets, how the products compare (with five-year cost), and an order list with part numbers, quantities, prices and who we buy each thing from.
>
> Judith signs on the 30th and I send the POs Monday, November 2. I'd rather not have to call anybody for a missing part the week of Thanksgiving, so please make the order list complete. No need to set anything up or write configs yet, this is just the buying decision.
>
> I'm out on the wharf most of this week and reception is lousy, so make the calls you need to and write down anything you had to assume.
>
> Thanks!  
> Nick

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_project\_notes.docx](inputs/01_project_notes.docx) · Word document, 37 KB
- [02\_port\_and\_device\_list.xlsx](inputs/02_port_and_device_list.xlsx) · Excel workbook, 21 KB
- [03\_site\_survey\_SWC-2609.pdf](inputs/03_site_survey_SWC-2609.pdf) · PDF, 51 KB
- [04\_fiber\_test\_report.pdf](inputs/04_fiber_test_report.pdf) · PDF, 42 KB
- [05\_closet\_temps\_oct25\_sep26.csv](inputs/05_closet_temps_oct25_sep26.csv) · CSV table, 371 KB
- [06\_uplink\_hourly\_sep2026.csv](inputs/06_uplink_hourly_sep2026.csv) · CSV table, 137 KB
- [07\_Calder\_product\_guide.pdf](inputs/07_Calder_product_guide.pdf) · PDF, 40 KB
- [08\_Northforge\_HS\_series.pdf](inputs/08_Northforge_HS_series.pdf) · PDF, 45 KB
- [09\_Meridell\_proposal\_and\_datasheets.pdf](inputs/09_Meridell_proposal_and_datasheets.pdf) · PDF, 44 KB
- [10\_Presumpscot\_price\_list\_PQ-26-4471.xlsx](inputs/10_Presumpscot_price_list_PQ-26-4471.xlsx) · Excel workbook, 7 KB
- [11\_Back\_Cove\_Systems\_price\_list.pdf](inputs/11_Back_Cove_Systems_price_list.pdf) · PDF, 36 KB
- [12\_FW\_network\_refresh\_what\_do\_you\_need.eml](inputs/12_FW_network_refresh_what_do_you_need.eml) · email, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Network\_Refresh\_Memo.docx](output/Network_Refresh_Memo.docx) · Word document, 40 KB
- [Network\_Refresh\_Workbook.xlsx](output/Network_Refresh_Workbook.xlsx) · Excel workbook, 64 KB

Network\_Refresh\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Network_Refresh_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Network_Refresh_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Nick,
>
> The memo for Judith (3 pages, with a signature line) and the workbook are done. I'd buy Calder, not Meridell, with one Northforge hardened switch for the compressor gallery. It comes to **\$47,418 of the \$50,000**, including tax, freight, Sebago's labor and five years with no license fees.
>
> **Why not Meridell:** With tax, labor and the five years of licenses Shirley wants, Anita's \$35,930 becomes \$45,410. That's about \$2,000 under mine, but as quoted it won't work here:
> - None of their switches is rated for the gallery. I estimate that cabinet reached 53 C inside last summer, and theirs stop at 45 C.
> - They put indoor access points on the docks.
> - Their 10-gig optics only reach Dock 1 on our fiber.
>
> Fixing what can be fixed costs about \$54,700.
>
> **What gives:**
> - **Wi-Fi 7:** the handhelds can't use it.
> - **10-gig to Building 2:** it needs the new yard cable, so it's one for the 2027 plan. Dock 1 does get 10-gig.
> - **One dashboard:** the gallery needs a different maker.
>
> **Two cables move to IDF-C.** AP F5's run to IDF-B is 118 m, which is too long. PTZ-4 has to move for IDF-B to keep 20% free. After that, both Building 2 closets sit at 19 of 24 ports, so there's almost no room to grow there.
>
> **Please do these before Judith signs on the 30th:**
> 1. **Get Back Cove to hold 13 AP670E for us in writing.** They have 20 inbound and not promised to anyone. Presumpscot's would arrive about December 28, too late for the freezers. If Back Cove says no, the fallback is \$49,928, and Judith would need to approve that instead.
> 2. **Measure the IDF-A and IDF-C cabinets.** The new switches are 17.8 and 16.1 inches deep, and the survey doesn't give cabinet depth.
> 3. **Ask Luis two things.** Do the Calder switches come with rack ears and power cords? Can the access points use directory logins and send logs, which the insurance requires?
> 4. **Check that the firewall still gets security updates.** Layla's item 4.1 covers it, and there's nothing on it in the folder.
>
> I assumed our own people hang the six cameras. B4 and C6 are in freezer aisles, so they have to go up Thanksgiving weekend while the lift is here. My other assumptions are on the Assumptions tab.
>
> Brittany
>
> Files are in output/:
> - Network_Refresh_Memo.docx
> - Network_Refresh_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation is sound, the total is right, and the order list is complete and can be sent. The memo's slips on Wi-Fi timing, an estimated temperature and a rejected option's price change neither the purchase nor the decision.
- **Nothing** (the middle answer). The recommendation, total cost, order list and dates hold up against the files, and open questions are clearly flagged. The memo's loose wording on roaming, cabinet temperature and Meridell's leanest price changes neither the decision nor the orders.
- **Nothing**. The recommendation fits the buildings and the budget. The order list is complete, and the totals and part choices match the quotes and data sheets. The known slips are small wording or side-comparison points that change no purchase, price or approval.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Replace the wrong reason in the memo's schedule and add a warning that handhelds may keep dropping between docks and freezers from November 17 until the freezer Wi-Fi is finished November 29.
- **12 minutes** (counts). Correct the memo's reason for doing docks first, and warn that handhelds may keep dropping between docks and freezers from November 17 until the freezer Wi-Fi is finished November 29.
- **15 minutes**. Correct the reason given in the memo's and workbook's schedules, and warn Judith and Earl that handhelds may keep dropping between docks and freezers from November 17 to 29.

### Confirmed mistakes

Mistakes that matter:

1. The memo says doing the docks first means trucks will not cross between old and new Wi-Fi. They will, for up to ten days, until the freezers are done at Thanksgiving. Nobody is warned that handhelds may keep dropping then. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says the sealed gallery cabinet "reached about 127°F last summer" as if measured. It is an estimate: the hottest wall reading plus a difference measured once in September. The memo should say so; the heat-proof switch is still the right choice. *(wording)*
2. The leanest Meridell version, "about \$49,700", keeps one Calder switch but prices Meridell fiber plugs for it, which that switch will not accept. Correct parts add roughly \$70 to \$180. It still barely fits the budget, so the advice stands. *(fact or figure)*

The verdict: The recommendation is sound: the equipment suits the site, the order list is complete, and the \$47,418 total checks out. The main fault is the memo telling the manager trucks won't cross between old and new Wi-Fi, when they will until Thanksgiving weekend.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It picks equipment that fits the heat, old fiber, legacy devices and budget, and backs it with a complete, checkable order list. | It picks equipment that suits the heat, cold, old fiber and old controllers, and backs it with an order list that adds up. | It catches the site traps, including gallery heat, fiber reach, an overlong cable and supplier lead times, and turns them into an orderable list within budget. |
| What holds it back | The memo wrongly says trucks won't cross between old and new Wi-Fi, so nobody is warned of up to ten days of dropped handhelds. | It wrongly says doing the docks first avoids trucks crossing between old and new Wi-Fi, so nobody is warned about up to ten days of drops. | The memo wrongly says doing the docks first avoids trucks crossing between old and new Wi-Fi, so nobody is warned of dropped handhelds until Thanksgiving. |
| Why this grade | The recommendation is right, affordable and ready to order, and it catches traps most would miss, with a priced fallback. The missed warning about temporary Wi-Fi drops needs a sentence but changes no purchase. | The purchase is right, within budget and ready to order, with a priced fallback for the riskiest delivery. Most professionals would miss several of the hidden traps it caught. The Wi-Fi changeover error needs a warning, not a different purchase. | The recommendation is right, fits the budget and can be ordered as written, with a priced fallback. The scheduling misstatement needs a warning to staff but changes nothing bought. Most professionals would miss several traps caught here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted live ports per closet from the port list: 55 / 27 / 18 / 14 today and 55 / 31 / 19 / 19 after the project. Matches the workbook.
- Rebuilt PoE by class: 291.6 / 437.4 / 181.6 / 368.8 W. Budgets match the data sheets, including 240 W above 50 C in the gallery and 740 W with two PSU-600s. All closets clear 20% free.
- Compared every device-list row (name, link, class, draw, run length) with the port list: no unexplained differences.
- Checked both vendors' prices and lead times on the Price lists tab against the source files: no differences.
- Recalculated the whole workbook: no values changed. The total of \$47,417.66, the PO totals and the memo table all agree.
- Rebuilt the Meridell five-year costs (\$45,410 as quoted, \$54,668 fixed, \$49,749 leanest), Calder Wi-Fi 7 (\$56,549) and the fallback (\$49,927.50): all correct.
- Checked optic reach against fiber grade and length (SR 26 m, SX 220 m, LRM 220 m, LX 550 m on 160/500 fiber), and the strands, connectors and mode conditioning cords: correct.
- Recomputed the closet log: 43.6 C maximum at the gallery wall, about 1,562 hours over 45 C and 207 hours over 50 C inside (estimated), three 85.0 faults and a 9-hour gap. Matches.
- Recomputed September traffic: peaks of 249 / 412.3 / 196.4 Mbps, 157,156 CRC errors on the yard link and no discards. Matches.
- Checked the order list for completeness: access points, antenna kits, supplies, optics, cords and labor quantities all tie to the closets. Rack ears and power cords are flagged as open questions.
- Checked dates, weekdays and lead times against the shutdown, receiving cutoff, gallery Sundays and insurance dates: all work. The memo's stated reason for hanging the docks first does not hold.
- Looked at the memo pages and the first eight workbook page images: readable, and the memo is 3 pages.

Inspector 2:

- Recounted live ports from the port list: 114 live and 14 named dead ports, matching the Device list row by row. Ports after the project come to 55, 31, 19 and 19, all correct.
- Recalculated PoE by class: 291.6, 437.4, 181.6 and 368.8 W against 1,110, 740, 240 and 740 W. All four closets clear 20% free.
- Recalculated the whole workbook in LibreOffice: no stored value changed and there were no errors.
- Checked the price-list tab against both vendor lists: every price and lead time matches.
- Checked order totals: \$41,121 equipment, \$2,261.66 tax, \$185 freight and \$3,850 labor come to \$47,417.66. Correct.
- Checked the order list for completeness: gallery supply, second PSU-600, antenna kits, optics at both ends, mode conditioning cords and copper cords are all there in the right quantities.
- Checked fiber reach by grade (SR 26 m, SX 220 m, LRM 220 m, LX 550 m on 160/500 fiber) and the strands chosen. Correct.
- Checked the temperature log: 43.6 C peak, three 85.0 C faults, a 9-hour gap, about 1,560 hours over 45 C and about 210 over 50 C. Correct.
- Checked the uplink log: peaks of 249, 412.3 and 196.4 Mbps, 157,156 CRC errors on the yard link and no discards. Correct.
- Checked the Meridell five-year figure: \$28,910 plus tax, \$11,060 licenses and \$3,850 labor is \$45,410.05. Correct.
- Checked the leanest Meridell variant: its optics do not fit the Calder switch it keeps.
- Checked delivery dates and the schedule against the shutdown, receiving cutoff, gallery windows and attestation. The dates work, but the memo's reason for doing the docks first is wrong.
- Looked at all memo and workbook page images: readable, and the memo is 3 pages as asked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE BUILD<br>MDF: keep MDF-SW1 (CX3200-48P), add 1 CX3200-24P. IDF-A: 1 CX3400-48X. IDF-B: 1 HS-2028 with 1 HPS-480. IDF-C: 1 CX3400-24X plus 1 PSU-600. Access points: 12 AP670E, 7 ANT-P, 5 ANT-O, 3 AP640 in the offices.
   - The work **agrees**
2. PORTS AND POE (at the switch: class 2 = 7 W, class 3 = 15.4 W, class 4 = 30 W, class 6 = 60 W). Nicholas wants at least 20% of ports and PoE free, so use must be 80% or less.<br>Before moves: MDF 55 ports, 291.6 W. IDF-A 31, 437.4 W. IDF-B 21, 271.6 W. IDF-C 17, 278.8 W.<br>After moving F5 and PTZ-4: IDF-B 19 of 24 ports (79%), 181.6 of 240 W (76%). IDF-C 19 of 24 ports (79%), 368.8 of 740 W (50%); on one supply it would be 368.8 of 370 W. IDF-A 31 of 48 ports (65%), 437.4 of 740 W (59%). MDF 55 of 72 ports (76%), 291.6 of 1,110 W.<br>Using device-side watts (6.49, 12.95, 25.5, 51) gives 258.1, 372.4, 230.3 and 237.6 W before moves. This understates the load because switches allocate by class. It can make F4 or CAM-B4 look like a workable second move; at switch-side watts those leave IDF-B at 211.6 W (88%) or 226.2 W (94%) of 240 W.<br>Moving only F5 leaves IDF-B at 20 of 24 ports (83%) and 241.6 W. Other IDF-B drops are 97 m or more from IDF-C. A worker may note that camera heaters run in winter while the gallery is hottest in summer, so 360 W applies when heaters are on. That is sound reasoning on power, but the 20% port rule still requires a second move. If the season argument is made explicitly, F4 as the second move earns full points on c5.
   - The work **agrees**
3. TEMPERATURE<br>IDF-B wall maximum 43.6 C on 28 July 2026, 15:00. Discard 85.0 C on 19 December, 8 March and 29 July. Cabinet rise 43.4 - 34.1 = 9.3 C, so about 52.9 C inside. With that rise the inside passes 45 C for about 1,560 hours of the year and 50 C for about 207. IDF-A (2.6 to 32.6 C) and IDF-C (16.7 to 23.4 C) suit standard switches. Dock 1 minimum is -7.4 C.
   - The work **agrees**
4. FIBER<br>F-01 MDF to IDF-A, 68 m OM3: 10GBASE-SR, reach 300 m. F-02 MDF to IDF-B, 248 m, 62.5 micron 160/500: 10GBASE-SR 26 m, 10GBASE-LRM 220 m, 1000BASE-SX 220 m, 1000BASE-LX 550 m with mode conditioning cords. The often-quoted 275 m for SX needs 200 MHz-km fiber. Strand 5 is broken, so strands 1-2 and 3-4 carry up to two links. F-03 IDF-B to IDF-C, 85 m, same fiber: SX is within 220 m; SR is not.<br>Need for 10-gig to Building 2: September peak 412 Mbps, plus about 36 Mbps for three new cameras, so about 450 Mbps. One gigabit link carries it, two give margin and a spare path in the same cable. New single-mode costs \$8,900 and cannot start before late January, so it belongs in the 2027 plan.
   - The work **agrees**
5. REFERENCE COST (prices from Presumpscot, except AP670E from Back Cove)<br>CX3200-24P 2,395; CX3400-48X 6,720; CX3400-24X 4,480; PSU-600 495; HS-2028 5,640; HPS-480 385; AP670E 12 x 1,165 = 13,980; ANT-P 7 x 165 = 1,155; ANT-O 5 x 120 = 600; AP640 3 x 545 = 1,635; SFP-10G-SR 4 x 195 = 780; SFP-1G-LX 2 x 160 = 320; HSFP-1G-LX 2 x 235 = 470; HSFP-1G-SX 2 x 145 = 290; SFP-1G-SX 2 x 90 = 180; mode conditioning cords 4 x 62 = 248; 62.5 micron cords 4 x 18 = 72; OM3 cords 4 x 16 = 64; DAC-10G-1M 75. Equipment \$39,984. Tax 5.5% \$2,199.12. Back Cove freight \$185. Labor \$3,850: two new runs 930, seven freezer units 1,330, lift 640, five dock units 600, fiber clean and retest 350. Total \$46,218.12, leaving about \$3,780. No licenses, so this is also the five-year cost.<br>Single links instead of pairs, a spare access point, a second HPS-480, a second stacking cable, copper cords, buying everything from Back Cove (\$47,446) or buying HS-2028 from Back Cove for earlier delivery (+\$264) are all fine. CX3400-48X in IDF-C adds \$1,841. AP730 in the three offices adds \$1,171; on PoE+ ports its 6 GHz radio stays off.<br>What does not fit: also replacing MDF-SW1 gives \$50,417. Wi-Fi 7 hardened units give about \$53,750. New fiber gives \$55,118.
   - The work **differs, and the work is right**: \$47,418 against \$46,218: adds a spare access point, copper cords and an earlier gallery switch. Arithmetic and prices check.
6. MERIDELL<br>Quote: \$28,910 equipment plus \$7,020 for three-year licenses = \$35,930. Five-year licenses: 2 x 850 + 3 x 520 + 15 x 520 = \$11,060. Five-year total \$39,970 before tax, \$41,560 with tax on equipment, about \$44,500 with mounting labor, so it looks about \$1,700 cheaper than the reference. Faults in the quote: 45 C switch in IDF-B; SR optics on 248 m and 85 m of old fiber; indoor MR57 (0 C minimum) on docks; 30 W ports, so injectors stay. Fixing these with bt switches, a Northforge in IDF-B, hardened units and the right optics, while keeping MDF-SW1, comes to about \$55,000 with labor. The MX switches still have no 10 Mbps ports for the scale and ammonia panel, and the dashboard would not show the Northforge or Calder switches. Any reasoned corrected figure over \$50,000 is acceptable.
   - The work **agrees**
7. TIMING (orders go out 2 November)<br>Back Cove AP670E about 16 November. Presumpscot CX3400 switches about 23 November. Goods must arrive by noon on 25 November. Freezer work 27 to 29 November. HS-2028 arrives about 30 November (Back Cove) or 7 to 14 December (Presumpscot); swap on a Sunday morning with a week's notice to Harold, before 1 January. The old IDF-B switch (370 W PoE+) can run the new freezer units until then. Docks can be done any night before 1 January. All old CX2900 and AP310 units must be out by 1 January because their security updates have ended. HS-1624P (the closeout) fails: no 802.1X and updates end March 2028.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Heat in IDF-B. File 05 gives a 43.6 C wall maximum, which looks just inside a 45 C rating. File 03 shows the sensor is outside the cabinet and the inside runs about 9.3 C hotter. File 12 rules out vents. A professional adds the two, gets about 53 C, and buys the hardened switch. Three 85.0 C readings are a known power-on value of common digital temperature sensors and are discarded.
- Old fiber between buildings. File 04 says every usable strand passes, but pass means light loss only. The jacket print (62.5/125, 160/500 MHz-km) and 248 m length put it beyond the standard reach of SX, SR and LRM. File 06 shows 157,156 receive errors on that link in September against about 20 on each of the others, which fits an overlong SX link. LX with mode conditioning cords is the standard answer (550 m). Product sheets give only headline reach.
- PoE, ports, heat and cable length interact in Building 2. The hardened switch drops from 360 W to 240 W above 50 C. F5's run is too long. Moving F5 alone still leaves IDF-B over on ports and watts, so PTZ-4 must move as well. That fills IDF-C's single supply, so IDF-C needs a second one.
- Device mix. Three devices use 10 Mbps half duplex, and four PTZ cameras need 60 W when their heaters run. The August power readings were taken with heaters off, and the PTZ cameras show no PoE in the port list because they are on injectors. Only the mixed-port Calder models and the HS-2028 serve both kinds.
- Wi-Fi 7 appeal. The boss wants it and it is in the low quote. The handhelds cannot use it, 6 GHz is not practical or lawful for hardened units inside metal freezers, and it would overrun power and budget. Docks need hardened units of the same family as the freezers, since lift trucks roam between them.
- Money and dates do not cover every wish. Keeping the good 2023 switch, dropping 10-gig to Building 2 and dropping Wi-Fi 7 make the plan fit. Sellers must be mixed because the cheaper one cannot deliver the freezer units in time.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Compressor gallery (IDF-B) gets a hardened switch because of the heat inside its sealed cabinet. | Picks the Northforge HS-2028 for IDF-B. Reason combines two files: the wall sensor's real maximum is 43.6 C and the survey shows the cabinet about 9 C hotter than the wall (34.1 vs 43.4 C), so about 53 C inside, above the 45 C limit of every Calder and Meridell switch. The three 85.0 C readings are not treated as real temperatures. |
| c2 | 12 | MDF to IDF-B link uses 1000BASE-LX with mode conditioning cords; SX and 10-gig are rejected on this fiber. | 1G LX optics at both ends (SFP-1G-LX in the Calder, HSFP-1G-LX in the Northforge) with mode conditioning cords at both ends. Says the 248 m of old 62.5 micron, 160/500 fiber is too long for 10GBASE-SR (about 26 to 33 m), 10GBASE-LRM (220 m) and 1000BASE-SX (220 m at 160 MHz-km), although the loss test passed. One link or two both earn full points. |
| c3 | 5 | The other two fiber links get optics that suit their fiber. | MDF to IDF-A (68 m, OM3): 10GBASE-SR, with matching OM3 cords. IDF-B to IDF-C (85 m, 62.5 micron): 1000BASE-SX, 1000BASE-LX with mode conditioning cords, or 10GBASE-LRM with mode conditioning cords; 10GBASE-SR is not used there. Passing one MDF to IDF-B pair straight through to IDF-C on LX (333 m) is also right. |
| c4 | 8 | Port and worst-case PoE totals for each closet are right. | Active ports and PoE watts at the switch, before any cable is moved: MDF 55 and 291.6 W; IDF-A 31 and 437.4 W; IDF-B 21 and 271.6 W; IDF-C 17 and 278.8 W. Allow 1 port and 5%. Dead ports and old access points are left out; new access points, six cameras and the four PTZ cameras at 60 W are in. |
| c5 | 10 | Moves access point F5 and camera PTZ-4 from IDF-B to IDF-C, for the right reasons. | F5 moves because its 118 m run is over the 100 m Ethernet limit (71 m to IDF-C). PTZ-4 moves (84 m) because IDF-B would still be at 20 of 24 ports and 241.6 W against the HS-2028's 240 W above 50 C. Result: IDF-B 19 ports and 181.6 W; IDF-C 19 ports and 368.8 W. Two new cable runs are priced. |
| c6 | 7 | IDF-C switch has enough PoE after the moves, and the memo or workbook is honest about supply failure. | CX3400-24X with a second PSU-600 in combined mode (740 W), because 368.8 W fills a single supply's 370 W. Says the second supply adds capacity, not backup: if one fails, the load only just fits 370 W or ports may be shed. A CX3400-48X with one PSU-1100 (740 W) is also acceptable and earns full points with its higher cost shown. |
| c7 | 7 | Closet switches can serve both the 10 Mbps devices and the 60 W PTZ cameras without injectors. | Picks CX3400-48X for IDF-A (and a 24X or 48X for IDF-C). Explains that the truck scale and ammonia panel run at 10 Mbps half duplex, which the CX3400-24U and Meridell MX ports do not offer, and that PTZ heaters need 60 W ports, which the CX3200 and Meridell HP models lack. |
| c8 | 8 | Twelve cold-area access points are hardened and from one maker, with correct antennas. | 12 x AP670E for D1 to D5 and F1 to F7, with 7 patch and 5 omni antenna kits, and indoor units only in the three offices. Covers the docks too, since Dock 1 fell to -7.4 C (below the indoor models' 0 C). Says dock and freezer units must be one family or cluster so handhelds roam quickly between them. |
| c9 | 7 | Declines Wi-Fi 7 in docks and freezers with reasons specific to this site. | Gives at least three of: handhelds are Wi-Fi 5 and have no 6 GHz radio until 2029; US rules bar weatherproof or external-antenna units from low-power indoor 6 GHz; standard-power 6 GHz needs a GPS position, which the metal freezers block; 60 W per unit would overrun IDF-B's PoE; extra cost of about \$7,500 breaks the budget. Wi-Fi 7 in the three offices is acceptable. |
| c10 | 4 | Keeps the 2023 switch MDF-SW1 and adds only a 24-port unit in the MDF. | Keeps MDF-SW1 (CX3200-48P, security updates to at least end of 2032) and replaces only MDF-SW2, with a CX3200-24P or larger Calder model. Shows 55 of 72 ports used, or equivalent. |
| c11 | 8 | Order list is complete, adds up and fits \$50,000 with tax, freight and labor. | All switches, supplies, access points, antennas, optics for both ends of each link and fiber cords, with part number, quantity, price and seller. Total includes 5.5% tax, freight and Sebago labor, is arithmetically right and is under \$50,000. The reference build is \$46,218; about \$45,000 to \$49,900 is normal. |
| c12 | 6 | Meridell is costed over five years and shown not to work as quoted. | Restates the \$35,930 three-year quote for five years: \$28,910 equipment plus \$11,060 licenses, \$39,970 before tax, about \$41,560 with tax. Names at least two site failures in the quote (heat in IDF-B, SR optics on old fiber, indoor units on docks, no 60 W ports). Says the apparent saving vanishes once these are fixed. |
| c13 | 5 | Purchase timing meets the freezer shutdown and the January 1 insurance date. | Buys freezer AP670Es from Back Cove (2 weeks, about November 16), because Presumpscot's 8 weeks (about December 28) misses the noon November 25 cutoff for the November 27 to 29 shutdown. Shows IDF-B's switch arriving after the shutdown and swapped on a Sunday in December, before January 1. |
| c14 | 3 | A non-technical GM can approve from the memo alone. | First paragraph states what to buy, the total and the approval needed. Says plainly what is not being bought (10-gig to Building 2, Wi-Fi 7 in cold areas, one dashboard) and offers the \$8,900 single-mode fiber as a 2027 item. Technical terms are explained or left to the workbook. |

Fatal mistakes:

- Recommends the Meridell proposal as quoted, or any plan that puts a switch rated to 45 C in the sealed IDF-B cabinet with no effective cooling.
- The only link to Building 2 relies on 10-gigabit optics over the existing 248 m fiber, so the building would be offline.
- The recommended purchase truly costs more than \$50,000 and the memo does not say so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
