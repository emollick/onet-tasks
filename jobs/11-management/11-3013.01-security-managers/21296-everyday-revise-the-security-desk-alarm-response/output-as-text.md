# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Console\_Load\_SEC-014\_Rev5.xlsx

[Open the file](output/Console_Load_SEC-014_Rev5.xlsx) · Excel workbook, 19 KB

**Sheet: FIELD\_GUIDE**

| Sheet | Field | Format and limit | Required | Use |
|---|---|---|---|---|
| POINTS | POINT\_ID | As in the point export | Yes | One row for each active point, including the East Addition. Leave disabled points out. |
| POINTS | POINT\_DESC | Text, 40 | Yes | As in the point export. Used as a check on the ID. |
| POINTS | PRIORITY | 1, 2, 3 or 4 | Yes | Sets screen order, color and tone. |
| POINTS | HELD\_SEC | Whole number, 5 to 180 | Door held points only | Blank for every other type. |
| POINTS | RESP\_CODE | Text, 6, capitals | Yes | Your own code for the response, matching the procedure. Points with the same response share a code. |
| POINTS | INSTR\_TEXT | Text, 240 including spaces | Yes | What the operator reads on the alarm screen. Longer text is cut off at 240. No line breaks. |
| POINTS | CALL\_LIST | CL01 to CL20 | Yes | Must exist on CALL\_LISTS. The list opens beside the instruction text. |
| CALL\_LISTS | CALL\_LIST | CL01 to CL20 | Yes | Repeat the code on each row of the list. |
| CALL\_LISTS | SEQ | 1 to 8 | Yes | Calling order. |
| CALL\_LISTS | CONTACT | Text, 40 | Yes | Role or name, as the operator should see it. |
| CALL\_LISTS | PHONE | Text, 20 | Yes | 911, an extension, or ten digits with hyphens. |
| CALL\_LISTS | WAIT\_MIN | Whole number, 0 to 30 | Yes | Minutes before the console prompts for the next contact. 0 prompts for the next call at once. |
| CLOSE\_CODES | CODE | Text, 4, capitals | Yes | 12 codes at most. The load replaces the present set (CLR, FAL, VAL, TST, OTH). |
| CLOSE\_CODES | MEANING | Text, 60 | Yes |   |
| CLOSE\_CODES | COMMENT\_REQ | Y or N | Yes | Y: the alarm cannot be closed until the operator types a comment. |

**Sheet: POINTS**

| POINT\_ID | POINT\_DESC | PRIORITY | HELD\_SEC | RESP\_CODE | INSTR\_TEXT | CALL\_LIST |
|---|---|---|---|---|---|---|
| D01-FO | Main lobby entrance forced | 2 |   | FORCED | Check CAM-01, live and playback. Known person seen and door shut: no officer, close USER. Person not known or damage: CALL 911. Cause not seen: Post 2 there within 5 min. Building closed: Post 2 looks from outside first. (6.11) | CL11 |
| D01-HO | Main lobby entrance held open | 3 | 30 | HELD | Check CAM-01. Traffic passing and door shuts: close PASS. Open 3 min after alarm: send Post 3 or Post 2, there within 10 min. Will not shut: Facilities, officer stays. Building closed: send Post 2 at once. (6.14) | CL17 |
| D02-FO | Employee entrance west forced | 2 |   | FORCED | Check CAM-02, live and playback. Known person seen and door shut: no officer, close USER. Person not known or damage: CALL 911. Cause not seen: Post 2 there within 5 min. Building closed: Post 2 looks from outside first. (6.11) | CL11 |
| D02-HO | Employee entrance west held open | 3 | 60 | HELD | Check CAM-02. Traffic passing and door shuts: close PASS. Still open: call shift manager; open 3 min after alarm: send Post 2, there within 10 min. Will not shut: Facilities, officer stays. No manager on duty: send Post 2 at once. (6.14) | CL13 |
| D03-FO | Office to warehouse forced | 2 |   | FORCED | Check CAM-05, live and playback. Known person seen and door shut: no officer, close USER. Person not known or damage: CALL 911. Cause not seen: Post 2 there within 5 min. Building closed: Post 2 looks from outside first. (6.11) | CL11 |
| D03-HO | Office to warehouse held open | 3 | 30 | HELD | Check CAM-05. Traffic passing and door shuts: close PASS. Open 3 min after alarm: send Post 3 or Post 2, there within 10 min. Will not shut: Facilities, officer stays. Building closed: send Post 2 at once. (6.14) | CL17 |
| D04-FO | Receiving personnel door forced | 2 |   | FORCED | Check CAM-07, live and playback. Known person seen and door shut: no officer, close USER. Person not known or damage: CALL 911. Cause not seen: Post 2 there within 5 min. Building closed: Post 2 looks from outside first. (6.11) | CL11 |
| D04-HO | Receiving personnel door held open | 3 | 80 | HELD | Check CAM-07. Traffic passing and door shuts: close PASS. Still open: call shift manager; open 3 min after alarm: send Post 2, there within 10 min. Will not shut: Facilities, officer stays. No manager on duty: send Post 2 at once. (6.14) | CL13 |
| D05-FO | Shipping personnel door forced | 2 |   | FRCD05 | Weak exit sensor, WO-26-2291. Check CAM-10 EVERY time, live and playback. Staff seen leaving and door shut: close EQUP. Person not known or damage: CALL 911. Cause not seen: Post 2 within 5 min, from outside if closed. (6.11) | CL11 |
| D05-HO | Shipping personnel door held open | 3 | 30 | HELD | Check CAM-10. Traffic passing and door shuts: close PASS. Still open: call shift manager; open 3 min after alarm: send Post 2, there within 10 min. Will not shut: Facilities, officer stays. No manager on duty: send Post 2 at once. (6.14) | CL13 |
| D06-FO | Break patio door forced | 2 |   | FORCED | Check CAM-12, live and playback. Known person seen and door shut: no officer, close USER. Person not known or damage: CALL 911. Cause not seen: Post 2 there within 5 min. Building closed: Post 2 looks from outside first. (6.11) | CL11 |
| D06-HO | Break patio door held open | 3 | 30 | PATIO | Check CAM-12. Call shift manager at once (Sat: Saturday lead). Not shut 5 min after alarm: send Post 2 to take out the prop and shut it. Still act if it shuts by itself: close PROP, say who was told. No manager: Post 2 at once. (6.15) | CL13 |
| D07-FO | CII vault day gate forced | 1 |   | VLTFRC | VAULT CLOSED: CALL 911 NOW. STAFFED (M-F 0630-2230, Sat 0730-1230): call custodian ext. 330, check CAM-21. Not immediate and satisfactory: CALL 911. Good answer: Post 2 looks at gate, stays out. Compliance within 15 min. Save video. (6.6) | CL06 |
| D07-HO | CII vault day gate held open | 2 | 20 | VLTHLD | Call vault custodian ext. 330 at once; check CAM-21. No answer in 2 min: send Post 2. VAULT CLOSED: Post 2 at once; gate open or person seen: CALL 911. Post 2 does not go in. Close only when gate is shut and you know why it was open. (6.8) | CL09 |
| D08-FO | CIII-V cage gate forced | 1 |   | VLTFRC | CAGE CLOSED: CALL 911 NOW. STAFFED (M-F 0630-2230, Sat 0730-1230): call cage lead ext. 331, check CAM-23. Not immediate and satisfactory: CALL 911. Good answer: Post 2 looks at gate, stays out. Compliance within 15 min. Save video. (6.6) | CL07 |
| D08-HO | CIII-V cage gate held open | 2 | 20 | VLTHLD | Call cage lead ext. 331 at once; check CAM-23. No answer in 2 min: send Post 2. CAGE CLOSED: Post 2 at once; gate open or person seen: CALL 911. Post 2 does not go in. Close only when gate is shut and you know why it was open. (6.8) | CL10 |
| D09-FO | Returns and quarantine forced | 2 |   | FORCED | Check CAM-14, live and playback. Known person seen and door shut: no officer, close USER. Person not known or damage: CALL 911. Cause not seen: Post 2 there within 5 min. Building closed: Post 2 looks from outside first. (6.11) | CL11 |
| D09-HO | Returns and quarantine held open | 3 | 30 | HELD | Check CAM-14. Traffic passing and door shuts: close PASS. Still open: call shift manager; open 3 min after alarm: send Post 2, there within 10 min. Will not shut: Facilities, officer stays. No manager on duty: send Post 2 at once. (6.14) | CL13 |
| D10-FO | IT server room forced | 2 |   | FORCED | Check CAM-06, live and playback. Known person seen and door shut: no officer, close USER. Person not known or damage: CALL 911. Cause not seen: Post 2 there within 5 min. Building closed: Post 2 looks from outside first. Tell IT. (6.11) | CL20 |
| D10-HO | IT server room held open | 3 | 30 | HELD | Check CAM-06. Still open: call IT and ask who is working there. Open 3 min after alarm and no answer: send Post 3 or Post 2, there within 10 min. Person not known: CALL 911. Building closed: send Post 2 at once. (6.14) | CL20 |
| D11-FO | Security desk room forced | 2 |   | FRCDSK | YOUR ROOM. Check CAM-03. Person not known: CALL 911, stay behind a shut door or get out. Known person: ask why. Cause not seen: Post 2 looks from a distance within 5 min before anyone opens the door. (6.11) | CL11 |
| D11-HO | Security desk room held open | 3 | 30 | HELD | Your own door. Check CAM-03, then shut it. Do not leave the desk unstaffed. Will not shut: Post 2 there within 10 min; call Facilities. Person not known at the door: CALL 911. (6.14) | CL17 |
| D12-HO | Cold Room 1 door held open | 3 | 60 | COLDDR | Check CAM-16. Shuts: close PASS. Open: call shift manager. Open 3 min after alarm, or no manager: Post 2 looks for anyone inside, then shuts it. Open 9 min after alarm: treat as temperature alarm 6.17. (6.16) | CL14 |
| D13-HO | Cold Room 2 door held open | 3 | 60 | COLDDR | Check CAM-17. Shuts: close PASS. Open: call shift manager. Open 3 min after alarm, or no manager: Post 2 looks for anyone inside, then shuts it. Open 9 min after alarm: treat as temperature alarm 6.17. (6.16) | CL14 |
| D14-EX | North stair exit opened | 2 |   | EXITOP | No camera. Post 2 goes every time, within 5 min: who used it, is it shut and latched? Person not known or damage: CALL 911. Building closed: look from outside first; exit open or forced: CALL 911, do not go in. (6.12) | CL11 |
| D15-EX | South exit opened | 2 |   | EXITOP | Check CAM-13. Post 2 goes every time, within 5 min: who used it, is it shut and latched? Person not known or damage: CALL 911. Building closed: look from outside first; exit open or forced: CALL 911, do not go in. (6.12) | CL11 |
| D16-EX | Mechanical room exit opened | 2 |   | EXITOP | No camera. Post 2 goes every time, within 5 min: who used it, is it shut and latched? Person not known or damage: CALL 911. Building closed: look from outside first; exit open or forced: CALL 911, do not go in. (6.12) | CL11 |
| OH1-4 | Receiving overhead doors 1-4 | 2 |   | OVHEAD | Check CAM-08. Person not known or damage: CALL 911; Post 2 keeps out. Known staff, late truck: Post 2 checks badges, stays until door is shut. Nothing seen: Post 2 within 5 min, looks from outside first. (6.13) | CL11 |
| OH5-8 | Shipping overhead doors 5-8 | 2 |   | OVHEAD | Check CAM-11. Person not known or damage: CALL 911; Post 2 keeps out. Known staff, late truck: Post 2 checks badges, stays until door is shut. Nothing seen: Post 2 within 5 min, looks from outside first. (6.13) | CL11 |
| GT1-FO | Truck gate forced | 2 |   | FORCED | Check CAM-30, live and playback. Person not known or break-in: CALL 911. All other causes: Post 3 or Post 2 to the gate within 5 min and stays until it is shut. Gate damaged: Facilities on-call. (6.11) | CL11 |
| GT1-HO | Truck gate held open | 3 | 120 | HELD | Check CAM-30. Trucks passing and gate shuts: close PASS. Open 3 min after alarm: send Post 3 or Post 2, there within 10 min. Will not shut: Facilities, officer stays. Building closed: send Post 2 at once. (6.14) | CL13 |
| V01 | CII vault door contact | 1 |   | VLTCLS | CALL 911 NOW. Do not wait for camera or officer; check CAM-21 while calling. Post 2 to truck gate to meet police, not to the vault. Compliance duty phone within 15 min. No staff go in until access-list person is here. Save video. (6.5) | CL02 |
| V02 | CII vault motion | 1 |   | VLTCLS | CALL 911 NOW. Do not wait for camera or officer; check CAM-22 while calling. Post 2 to truck gate to meet police, not to the vault. Compliance duty phone within 15 min. No staff go in until access-list person is here. Save video. (6.5) | CL02 |
| V03 | CII vault vibration sensor | 1 |   | VLTCLS | CALL 911 NOW. Do not wait for camera or officer; check CAM-21 while calling. Post 2 to truck gate to meet police, not to the vault. Compliance duty phone within 15 min. No staff go in until access-list person is here. Save video. (6.5) | CL02 |
| V04 | CII vault alarm line loss | 1 |   | VLTLIN | Treat as break-in. Check CAM-21; Post 2 to vault door now. Anything wrong, or not seen shut and undamaged within 5 min: CALL 911. Post 2 stays until line is back, does not go in. Facilities now, Compliance within 15 min. Save video. (6.7) | CL08 |
| C01 | CIII-V cage motion | 1 |   | VLTCLS | CALL 911 NOW. Do not wait for camera or officer; check CAM-24 while calling. Post 2 to truck gate to meet police, not to the cage. Compliance duty phone within 15 min. No staff go in until access-list person is here. Save video. (6.5) | CL02 |
| C02 | CIII-V cage alarm line loss | 1 |   | VLTLIN | Treat as break-in. Check CAM-23; Post 2 to cage gate now. Anything wrong, or not seen shut and undamaged within 5 min: CALL 911. Post 2 stays until line is back, does not go in. Facilities now, Compliance within 15 min. Save video. (6.7) | CL08 |
| M01 | Warehouse north motion | 2 |   | INTRUD | Check CAM-18. Person not known, damage or second alarm nearby: CALL 911; Post 2 keeps out, meets police at truck gate. Nothing seen: Post 2 looks from outside the area first, goes in only if no sign of entry, backs out at any sign. (6.9) | CL11 |
| M02 | Warehouse south motion | 2 |   | INTRUD | Check CAM-19. Person not known, damage or second alarm nearby: CALL 911; Post 2 keeps out, meets police at truck gate. Nothing seen: Post 2 looks from outside the area first, goes in only if no sign of entry, backs out at any sign. (6.9) | CL11 |
| M03 | Office motion | 2 |   | OFFMOT | Check CAM-04. Cleaning crew seen, M-F 1830-2030: call crew lead to confirm; no answer in 2 min: send Post 2. Person not known or damage: CALL 911. No one seen: send Post 2, looks from outside the area first. (6.10) | CL12 |
| M04 | Dock motion | 2 |   | INTRUD | Check CAM-09. Person not known, damage or second alarm nearby: CALL 911; Post 2 keeps out, meets police at truck gate. Nothing seen: Post 2 looks from outside the area first, goes in only if no sign of entry, backs out at any sign. (6.9) | CL11 |
| G01 | Lobby glass break | 2 |   | INTRUD | Check CAM-01. Person not known, damage or second alarm nearby: CALL 911; Post 2 keeps out, meets police at truck gate. Nothing seen: Post 2 looks from outside the area first, goes in only if no sign of entry, backs out at any sign. (6.9) | CL11 |
| G02 | Office south glass break | 2 |   | INTRUD | No camera. Post 2 looks at the south office windows from OUTSIDE, within 5 min. Broken glass, person not known or second alarm nearby: CALL 911; Post 2 keeps out, meets police at truck gate. Glass whole: then check inside. (6.9) | CL11 |
| DU1 | Reception duress button | 1 |   | DURESS | CALL 911 NOW: duress alarm, reception, main lobby. Send NO ONE there; do not phone or radio the room. Watch CAM-01. Post 2 to truck gate to lead police in; no details on radio. If told it was an accident, police still check. (6.1) | CL01 |
| DU2 | Human Resources duress button | 1 |   | DURESS | CALL 911 NOW: duress alarm, Human Resources. Send NO ONE there; do not phone or radio the room. No camera. Post 2 to truck gate to lead police in; no details on radio. If told it was an accident, police still check. (6.1) | CL01 |
| DU3 | CII vault duress button | 1 |   | DURCS | CALL 911 NOW: duress, CII vault. Send NO ONE; do not phone or radio it. Watch CAM-22. Post 2 to truck gate; no details on radio. Police check even if told accident. Compliance within 15 min. Save video. (6.1) | CL02 |
| DU4 | CIII-V cage duress button | 1 |   | DURCS | CALL 911 NOW: duress, CIII-V cage. Send NO ONE; do not phone or radio it. Watch CAM-24. Post 2 to truck gate; no details on radio. Police check even if told accident. Compliance within 15 min. Save video. (6.1) | CL02 |
| DU5 | Security desk duress button | 1 |   | DURDSK | THREAT AT THIS DESK. Do as you are told. Call 911 as soon as it is safe and leave the line open; get out if you can. Post 2 stays away from the desk and calls 911 from another phone. CAM-03 shows the desk. (6.1) | CL01 |
| T01 | Cold Room 1 temperature 2-8 C | 2 |   | TEMP | REAL: range 2 to 8 C. Call Facilities AND Quality; reach both within 10 min, any hour. Post 2 reads display outside now and every 10 min; log each. Door stays shut. No Facilities by 15 min: Tri-Valley. (6.17) | CL15 |
| T02 | Cold Room 2 temperature 2-8 C | 2 |   | TEMP | REAL: range 2 to 8 C. Call Facilities AND Quality; reach both within 10 min, any hour. Post 2 reads display outside now and every 10 min; log each. Door stays shut. No Facilities by 15 min: Tri-Valley. (6.17) | CL15 |
| T03 | Warehouse room temperature | 3 |   | WHTEMP | Alarms above 25 C or below 20 C. Call Facilities within 30 min. Note the reading now and every 30 min. At 30 C or above, or 15 C or below: call Quality AT ONCE. Email Quality Manager by next working morning. (6.18) | CL16 |
| F01 | Fire alarm, main building | 1 |   | FIRE | Announce evacuation, whole building. Confirm with central station that Utica Fire is sent; not confirmed in 1 min: CALL 911. Post 3 or Post 2 to truck gate to meet them. Do not silence or reset panel until fire officer agrees. (6.2) | CL03 |
| F02 | Sprinkler flow, main building | 1 |   | FIRE | Announce evacuation, whole building. Confirm with central station that Utica Fire is sent; not confirmed in 1 min: CALL 911. Post 3 or Post 2 to truck gate to meet them. Do not silence or reset panel until fire officer agrees. (6.2) | CL03 |
| F03 | Sprinkler valve, main riser | 3 |   | VALVE | Call Facilities on-call at once, any hour. Post 2 to main riser, there within 10 min: is valve open or shut, is anyone working on it? Look only, do NOT turn it. Report of fire or smoke: CALL 911. (6.19) | CL17 |
| F04 | Fire panel trouble, main building | 4 |   | FIRTRB | Call Facilities on-call at once, any hour. Post 2 reads the panel message, within 30 min. Do not reset. Central station may not get a fire signal: fire or smoke reported, CALL 911. Out over 4 h: Facilities asks for fire watch. (6.20) | CL17 |
| P01 | Access panel 1 power loss | 4 |   | PNLPWR | Office doors stay locked and take badges, but NO DOOR ALARMS reach the desk. Vault and cage not affected. Call Facilities at once. Battery about 4 h. Post 2 checks these doors within 30 min, then hourly until back. Watch cameras. (6.21) | CL17 |
| P02 | Access panel 1 offline | 4 |   | PNLOFF | Office doors stay locked and take badges, but NO DOOR ALARMS reach the desk. Vault and cage not affected. Call IT at once. Post 2 checks these doors within 30 min, then hourly until back. Watch cameras. (6.21) | CL19 |
| P03 | Access panel 2 offline | 4 |   | PNLOFF | Warehouse doors stay locked and take badges, but NO DOOR ALARMS reach the desk. Vault and cage not affected. Call IT at once. Post 2 checks these doors within 30 min, then hourly until back. Watch cameras. (6.21) | CL19 |
| P04 | Generator running | 3 |   | GENRUN | Mains power may be out. Call Facilities on-call at once. Post 2 reports within 10 min which areas have no power. Expect panel and temperature alarms; answer each one. Test told to desk beforehand: close TEST. (6.22) | CL18 |

… (27 more rows in the original file)

**Sheet: CALL\_LISTS**

| CALL\_LIST | SEQ | CONTACT | PHONE | WAIT\_MIN |
|---|---|---|---|---|
| CL01 | 1 | 911 | 911 | 0 |
| CL01 | 2 | Security Manager J. Jordan | 315-555-0110 | 1 |
| CL01 | 3 | Security Supv W. Day (if no answer) | 315-555-0111 | 0 |
| CL01 | 4 | VP Operations T. Alvarado | 315-555-0101 | 1 |
| CL02 | 1 | 911 | 911 | 0 |
| CL02 | 2 | Compliance duty phone (within 15 min) | 315-555-0120 | 1 |
| CL02 | 3 | Dir. Compliance M. Banks (if no answer) | 315-555-0121 | 0 |
| CL02 | 4 | Security Manager J. Jordan | 315-555-0110 | 1 |
| CL02 | 5 | Security Supv W. Day (if no answer) | 315-555-0111 | 0 |
| CL02 | 6 | VP Operations T. Alvarado | 315-555-0101 | 1 |
| CL03 | 1 | Central station, account NC-4471 | 315-555-0180 | 1 |
| CL03 | 2 | 911 (if not confirmed in 1 min) | 911 | 0 |
| CL03 | 3 | Facilities on-call technician | 315-555-0140 | 0 |
| CL03 | 4 | Security Manager J. Jordan | 315-555-0110 | 1 |
| CL03 | 5 | Facilities Mgr K. Wong (if no answer) | 315-555-0141 | 0 |
| CL03 | 6 | Security Supv W. Day (if no answer) | 315-555-0111 | 0 |
| CL03 | 7 | VP Operations T. Alvarado | 315-555-0101 | 1 |
| CL04 | 1 | 911 | 911 | 0 |
| CL04 | 2 | Facilities on-call technician | 315-555-0140 | 0 |
| CL04 | 3 | Security Manager J. Jordan | 315-555-0110 | 1 |
| CL04 | 4 | Facilities Mgr K. Wong (if no answer) | 315-555-0141 | 0 |
| CL04 | 5 | Security Supv W. Day (if no answer) | 315-555-0111 | 0 |
| CL04 | 6 | VP Operations T. Alvarado | 315-555-0101 | 14 |
| CL04 | 7 | Tri-Valley (no Facilities by 15 min) | 315-555-0190 | 1 |
| CL05 | 1 | 911 | 911 | 0 |
| CL05 | 2 | 1st shift Mgr L. Fowler (M-F 0600-1430) | 315-555-0160 | 0 |
| CL05 | 3 | 2nd shift R. Contreras (M-F 1430-2300) | 315-555-0161 | 0 |
| CL05 | 4 | Saturday lead (Sat 0700-1300) | 315-555-0162 | 0 |
| CL05 | 5 | Facilities on-call technician | 315-555-0140 | 0 |
| CL05 | 6 | Security Manager J. Jordan | 315-555-0110 | 1 |
| CL05 | 7 | Security Supv W. Day (if no answer) | 315-555-0111 | 0 |
| CL05 | 8 | VP Operations T. Alvarado | 315-555-0101 | 1 |
| CL06 | 1 | 911 NOW (if vault is closed) | 911 | 0 |
| CL06 | 2 | Vault custodian (if vault is staffed) | ext. 330 | 0 |
| CL06 | 3 | 911 (if answer is not satisfactory) | 911 | 0 |
| CL06 | 4 | Compliance duty phone (within 15 min) | 315-555-0120 | 1 |
| CL06 | 5 | Dir. Compliance M. Banks (if no answer) | 315-555-0121 | 0 |
| CL06 | 6 | Security Manager J. Jordan | 315-555-0110 | 1 |
| CL06 | 7 | Security Supv W. Day (if no answer) | 315-555-0111 | 0 |
| CL06 | 8 | VP Ops T. Alvarado (if police come) | 315-555-0101 | 1 |
| CL07 | 1 | 911 NOW (if cage is closed) | 911 | 0 |
| CL07 | 2 | Cage lead (if cage is staffed) | ext. 331 | 0 |
| CL07 | 3 | 911 (if answer is not satisfactory) | 911 | 0 |
| CL07 | 4 | Compliance duty phone (within 15 min) | 315-555-0120 | 1 |
| CL07 | 5 | Dir. Compliance M. Banks (if no answer) | 315-555-0121 | 0 |
| CL07 | 6 | Security Manager J. Jordan | 315-555-0110 | 1 |
| CL07 | 7 | Security Supv W. Day (if no answer) | 315-555-0111 | 0 |
| CL07 | 8 | VP Ops T. Alvarado (if police come) | 315-555-0101 | 1 |
| CL08 | 1 | Facilities on-call technician | 315-555-0140 | 0 |
| CL08 | 2 | Compliance duty phone (within 15 min) | 315-555-0120 | 1 |
| CL08 | 3 | Facilities Mgr K. Wong (if no answer) | 315-555-0141 | 0 |
| CL08 | 4 | Dir. Compliance M. Banks (if no answer) | 315-555-0121 | 0 |
| CL08 | 5 | Security Manager J. Jordan | 315-555-0110 | 1 |
| CL08 | 6 | Security Supv W. Day (if no answer) | 315-555-0111 | 3 |
| CL08 | 7 | 911 (anything wrong, or 5 min passed) | 911 | 0 |
| CL08 | 8 | VP Ops T. Alvarado (if police come) | 315-555-0101 | 1 |
| CL09 | 1 | Vault custodian | ext. 330 | 2 |
| CL09 | 2 | 911 (intruder, or gate open when closed) | 911 | 0 |
| CL09 | 3 | Compliance duty phone (gate unattended) | 315-555-0120 | 3 |

… (60 more rows in the original file)

**Sheet: CLOSE\_CODES**

| CODE | MEANING | COMMENT\_REQ |
|---|---|---|
| INTR | Intrusion, threat, theft or forced entry confirmed | Y |
| EMER | Fire, gas leak, injury or trapped person confirmed | Y |
| TEMP | Temperature out of range; readings in the comment | Y |
| PROP | Door, gate or exit propped or left open; now shut | Y |
| PASS | Ordinary traffic, seen on camera, door shut again | N |
| USER | Known person, wrong use: badge, exit, late, no call-in | Y |
| ACCD | Set off by accident; checked in person | Y |
| EQUP | Equipment, sensor or power fault; work order no. or call | Y |
| NOTF | Officer went and looked; nothing found | Y |
| CAMC | Door shut again before check; camera clear, no one sent | Y |
| TEST | Test or work announced to the desk beforehand | Y |

## SEC-014\_Rev5\_Alarm\_Response.docx

[Open the file](output/SEC-014_Rev5_Alarm_Response.docx) · Word document, 64 KB

Standard Operating Procedure

**Security Desk Alarm Response**

| Document no. | SEC-014                    | Revision     | 5                                                 |
|--------------|----------------------------|--------------|---------------------------------------------------|
| Effective    | September 8, 2026          | Next review  | September 2028                                    |
| Owner        | Security Manager           | Site         | 140 Canal Terminal Road, Utica, NY 13502          |
| Replaces     | Revision 4, March 11, 2024 | Console load | Brandon Jones, IT: Console_Load_SEC-014_Rev5.xlsx |

| **Role**                             | **Name**         | **Signature** | **Date** |
|--------------------------------------|------------------|---------------|----------|
| Prepared: Security Manager           | Jennifer Jordan  |               |          |
| Reviewed: Director of Compliance     | Maxine Banks     |               |          |
| Approved: Vice President, Operations | Theresa Alvarado |               |          |

#### 1. Purpose

To set out how the Security Desk receives, assesses, acts on and records alarms from the access control, intrusion, duress, fire, refrigeration and environmental systems.

#### 2. Scope

All active alarm points reported to the security console at the Utica distribution center, including the East Addition. The procedure applies to contract and company security officers and to the managers they call. The instruction on the alarm screen is the short form of Section 6. The number in brackets at its end is the section to read here. Appendix A lists every point. Appendix B gives the call lists for use if the console is down.

#### 3. Responsibilities

- **Post 1, Security Desk operator (24 hours):** acknowledges each alarm, starts the response, makes the calls and completes the record. Post 1 is never left without relief.

- **Post 2, Patrol officer (24 hours):** goes where the operator sends, reports by radio, and relieves Post 1.

- **Post 3, Gate and Lobby officer (Mon-Fri 05:30-18:00):** meets police and fire crews at the truck gate and may take any task given to Post 2 when the desk asks. Outside these hours there are two officers on site, and the procedure is written for two.

- **Warehouse managers and Saturday lead:** shut held doors and deal with staff who prop them, when the desk calls.

- **Vault custodian and cage lead:** answer the desk at once about the vault and cage gates.

- **Compliance duty phone:** takes every Priority 1 alarm in the vault or cage and makes all reports to the DEA and the State. The desk makes none.

- **Facilities, Quality and IT:** answer their calls at any hour. Only Quality decides about product.

- **Security Supervisor:** checks the alarm log each working day for missed time limits, close codes and comments.

- **Security Manager:** owns this procedure, sets priorities and held-open times, approves changes, and is called for every Priority 1 alarm and any question of judgment.

#### 4. Priority levels and time limits

Every alarm point carries one of four priorities. Where several alarms are waiting, take the lowest number first. All times run from the moment the alarm comes in.

| **Priority** | **Meaning**                                                                   | **Acknowledge within** | **Officer there within**        | **No answer: call next after** |
|--------------|-------------------------------------------------------------------------------|------------------------|---------------------------------|--------------------------------|
| **1**        | Danger to life, hold-up, fire, or intrusion into controlled-substance storage | 15 seconds             | 3 minutes; truck gate 5 minutes | 1 minute                       |
| **2**        | Suspected intrusion elsewhere, or product at risk                             | 30 seconds             | 5 minutes                       | 3 minutes                      |
| **3**        | A door, gate or device that needs to be checked                               | 60 seconds             | 10 minutes                      | 3 minutes                      |
| **4**        | Equipment fault with no immediate risk                                        | 5 minutes              | 30 minutes                      | 3 minutes                      |

- "Officer there" means at the place the response names. In a duress alarm or a break-in that is the truck gate or a safe place outside, not the alarm itself.

- Where a response or call list in this procedure gives a different time, use that time. The vault and cage gates held open (6.8) and office motion (6.10) use 2 minutes.

- If a limit cannot be met, write the reason in the comment.

#### 5. Rules for every alarm

##### 5.1 Steps

1.  **Acknowledge** within the time limit. This only stops the tone.

2.  **Read the screen instruction** and do the first action. Where it says CALL 911 NOW, call before anything else.

3.  **Look at the camera**, live and playback, if the point has one.

4.  **Send the officer and make the calls** as the response says.

5.  **Enter the time** the officer arrived and the time each person was reached.

6.  **Keep the alarm open** until the point is back to normal and you know what caused it. An alarm that restores by itself is still checked.

7.  **Close** with the code that says what was found (Section 8), and a comment.

##### 5.2 Making calls

- Let the phone ring for 30 seconds. If there is no answer, leave a message: point, place, time, and "call the Security Desk". Go to the next person when the time in Section 4 or on the call list has passed. **A message is not an answer.** A person is reached only when you have spoken to them.

- Skip a name marked "if no answer" when the person before has answered. Skip a name whose hours do not match.

- A wait of 0 on the call list means call the next one straight away. A longer wait is there where the next call starts at a set time.

- At the end of the list with no one reached, start again from the top and call the Security Manager.

- **On any 911 call** give: Nail Creek Drug Company, 140 Canal Terminal Road, Utica; what has happened; where in the building; who is inside; that an officer will be at the truck gate. Stay on the line until told to hang up.

- Call the Vice President, Operations for any fire, injury, police on site or site closure.

##### 5.3 Officer safety

- Officers are unarmed. No officer goes to a duress alarm, searches for an intruder, blocks a way out or chases anyone.

- **Going alone to a possible break-in:** first look from outside the area. If there is broken glass, a forced or open door, a sound, a light or a person, or if a second alarm nearby comes in, do not go in. Move to a safe place, tell the desk, and the operator calls 911. Go in alone only when the camera and the outside check show nothing wrong.

- On every call Post 2 tells the desk when arriving, every 5 minutes while there, and when leaving. If Post 2 does not answer two radio calls 1 minute apart, the operator calls 911 and then the Security Manager.

- When the building is closed, the desk and Post 2 make a radio check every 30 minutes. If the **desk** does not answer two calls 1 minute apart, or sounds wrong, Post 2 stays away from the desk and calls 911 from another phone.

- Radio channel 2 is also heard by the warehouse managers and Facilities. For a duress, vault or cage alarm say only "Post 2, call the desk" and give the details by phone.

##### 5.4 Working with two officers

Post 1 stays at the desk. If Post 2 is relieving Post 1 when a Priority 1 or 2 alarm comes in, Post 1 returns at once. When Post 2 is needed in two places, use this order:

1.  Person trapped (6.4).

2.  Truck gate, to lead in police, fire or ambulance.

3.  Vault or cage: line loss (6.7), where Post 2 stays, or a forced gate (6.6).

4.  Other Priority 2 alarms: break-in checks, forced doors, exits, vault and cage gates.

5.  Temperature readings (6.17).

6.  Priority 3, then Priority 4, then fire watch and rounds.

| **Post 2 is**                                | **New alarm**              | **What to do**                                                                                                                                                                                                                                 |
|----------------------------------------------|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| At the vault door or cage gate for line loss | Any other Priority 1 alarm | Post 2 goes where that response says and returns as soon as that task is done. The operator keeps CAM-21 or CAM-23 on the screen without a break, and calls 911 if anything changes or the picture is lost. Tell the Security Manager at once. |
| At the vault door or cage gate for line loss | Any other Priority 2 alarm | Post 2 stays. Check by camera. If the camera does not explain it, call 911: two alarms together are treated as a break-in.                                                                                                                     |
| At the vault door or cage gate for line loss | Temperature                | Post 2 stays. Make the calls in 6.17 and tell Facilities and Quality that no readings are being taken. Facilities reads the display on arrival.                                                                                                |
| Taking temperature readings                  | Priority 1 or 2            | Post 2 goes. Enter the gap in the comment and start the readings again after.                                                                                                                                                                  |
| At the truck gate                            | Any except person trapped  | Post 2 stays until the crew is in. Check by camera. If it may be a break-in, tell the 911 operator.                                                                                                                                            |
| Held in one place for more than 1 hour       | \-                         | Call the Security Manager, who arranges cover. Post 1 cannot be relieved until then.                                                                                                                                                           |

##### 5.5 When the building and the vault are closed

|                        | **Monday to Friday**                            | **Saturday**              | **Sunday, holidays** |
|------------------------|-------------------------------------------------|---------------------------|----------------------|
| Building open to staff | 05:30-23:30                                     | 06:30-13:30               | Closed               |
| Shift manager on duty  | 06:00-14:30 L. Fowler; 14:30-23:00 R. Contreras | 07:00-13:00 Saturday lead | None                 |
| Vault and cage staffed | 06:30-22:30                                     | 07:30-12:30               | Closed               |
| Post 3                 | 05:30-18:00                                     | None                      | None                 |

From 23:30 to 05:30 nobody is in the building except the two officers. Anyone else seen then is a person not known until checked.

#### 6. Response by type

| **Sec.** | **Alarm**                                | **Pri.** | **Sec.** | **Alarm**                             | **Pri.** |
|----------|------------------------------------------|----------|----------|---------------------------------------|----------|
| 6.1      | Duress                                   | 1        | 6.13     | Overhead door                         | 2        |
| 6.2      | Fire alarm and sprinkler flow            | 1        | 6.14     | Door or gate held open                | 3        |
| 6.3      | Gas leak, East refrigeration room        | 1        | 6.15     | Break patio door held open            | 3        |
| 6.4      | Person trapped, Cold Room 3 or Freezer 1 | 1        | 6.16     | Cold room or freezer door held open   | 3        |
| 6.5      | Vault and cage intrusion when closed     | 1        | 6.17     | Cold room or freezer temperature      | 2        |
| 6.6      | Vault day gate or cage gate forced       | 1        | 6.18     | Warehouse room temperature            | 3        |
| 6.7      | Vault or cage alarm line loss            | 1        | 6.19     | Sprinkler valve                       | 3        |
| 6.8      | Vault day gate or cage gate held open    | 2        | 6.20     | Fire panel trouble and fire watch     | 4        |
| 6.9      | Intrusion, other areas                   | 2        | 6.21     | Access panel offline or without power | 4        |
| 6.10     | Office motion                            | 2        | 6.22     | Generator                             | 3        |
| 6.11     | Door or gate forced                      | 2        | 6.23     | Panel cabinet tamper                  | 3        |
| 6.12     | Exit opened                              | 2        |          |                                       |          |

##### 6.1 Duress

| **Points**  | DU1, DU2, E‑DU1                              | **Priority**    | 1: acknowledge in 15 seconds |
|-------------|----------------------------------------------|-----------------|------------------------------|
| **Officer** | Truck gate, 5 min. Nobody goes to the alarm. | **Calls, code** | CL01; DURESS                 |

| **Points**  | DU3, DU4                                     | **Priority**    | 1: acknowledge in 15 seconds |
|-------------|----------------------------------------------|-----------------|------------------------------|
| **Officer** | Truck gate, 5 min. Nobody goes to the alarm. | **Calls, code** | CL02; DURCS                  |

| **Points**  | DU5                       | **Priority**    | 1: acknowledge in 15 seconds |
|-------------|---------------------------|-----------------|------------------------------|
| **Officer** | Stays away from the desk. | **Calls, code** | CL01; DURDSK                 |

1.  **Call 911 at once.** Say "duress alarm" and give the room. Do not wait for the camera.

2.  **Send nobody to the room.** No officer, no manager. Do not phone or radio the room. The button makes no sound there, and a call can put the person in danger.

3.  Watch the camera (DU1 CAM-01, DU3 CAM-22, DU4 CAM-24) and tell 911 what you see. DU2 and E-DU1 have no camera.

4.  Say "Post 2, call the desk". Post 2 goes to the truck gate, keeps out of sight of the room and leads the police in. Keep other people away if this can be done without going near.

5.  Call the Security Manager, then the Vice President.

6.  **If someone says it was an accident,** tell 911 and let the police check. The word of a person in the room, by phone or in person, does not cancel the response.

7.  **DU3 and DU4:** also follow the vault and cage rules in 6.5, steps 4 to 7. Call the Compliance duty phone within 15 minutes.

8.  **DU5, this desk:** do as you are told. Call 911 as soon as it is safe, leave the line open and get out if you can. The alarm shows only at the desk, so Post 2 acts on the radio check in 5.3.

9.  Close when the police or the Security Manager say the place is safe. A button test is a test only if the Security Manager or Security Supervisor told the desk beforehand.

##### 6.2 Fire alarm and sprinkler flow

| **Points**  | F01, F02, E‑F01, E‑F02 | **Priority**    | 1: acknowledge in 15 seconds |
|-------------|------------------------|-----------------|------------------------------|
| **Officer** | Truck gate, 5 min      | **Calls, code** | CL03; FIRE                   |

1.  **Announce evacuation** of the whole building (SAF-002).

2.  **Call the central station,** 315‑555‑0180, account NC-4471. Confirm that it has the signal and has sent the Utica Fire Department. If this is not confirmed within 1 minute, **call 911**. If anyone reports fire or smoke, call 911 as well.

3.  Send Post 3, or Post 2 when Post 3 is off duty, to the truck gate to meet the fire department. No officer goes to look for the fire.

4.  Post 1 stays at the desk while it is safe. If it is not, leave with a radio and tell 911.

5.  Call Facilities, the Security Manager and the Vice President.

6.  Do not silence or reset the panel, and let nobody back in, until the fire officer in charge agrees.

##### 6.3 Gas leak, East refrigeration room

| **Points**  | E‑RL1                             | **Priority**    | 1: acknowledge in 15 seconds |
|-------------|-----------------------------------|-----------------|------------------------------|
| **Officer** | Truck gate, 5 min. Nobody enters. | **Calls, code** | CL04; GASLK                  |

1.  **Call 911 at once.** Report a refrigerant leak (R-448A) in the East refrigeration room. The gas displaces air, and a person can collapse without warning.

2.  **Clear the refrigeration room and the East staging floor.** Announce it on channel 2 and tell the shift manager.

3.  **Nobody goes back in.** This includes officers, also to look for a missing person, read a display, or answer another alarm there. Tell 911 about anyone missing.

4.  Send Post 3, or Post 2 when Post 3 is off duty, to the truck gate. If a second officer is free, that officer stands on the main building side of the corridor door E-D02 and stops people going in. If not, the shift manager does this.

5.  Call Facilities and the Security Manager. If neither Facilities contact has answered 15 minutes after the alarm, call Tri-Valley.

6.  Expect temperature alarms from Cold Room 3 and Freezer 1. Make the calls in 6.17 but take no readings. If a person-trapped button is pressed, tell 911 at once and do not send an officer.

7.  **The area is safe only when the fire department or Tri-Valley has tested the air and said so.** The fan stopping or the horn going quiet does not mean it is clear.

##### 6.4 Person trapped, Cold Room 3 or Freezer 1

| **Points**  | E‑PT1, E‑PT2       | **Priority**    | 1: acknowledge in 15 seconds |
|-------------|--------------------|-----------------|------------------------------|
| **Officer** | At the door, 3 min | **Calls, code** | CL05; TRAPPD                 |

1.  **Send Post 2 at once** (about 2 minutes from the desk), and ask on channel 2 for anyone near to open the door. Exception: if a gas leak is open, follow 6.3.

2.  **Call 911 at once.** Do not wait to hear from Post 2. A person in working clothes is at risk within minutes in Freezer 1. If the person gets out, tell 911.

3.  Open the door with the outside handle. If it is iced up, use the pry bar that hangs beside the door. Keep the door open and do not let it shut behind you.

4.  **Look inside the whole room** every time. The camera shows only the outside of the door, and the person may be down.

5.  Bring the person out and into the warm. Do not leave them alone. Let the ambulance crew check them.

6.  If the door is not open 3 minutes after the alarm, tell 911. Keep trying.

7.  Call Facilities, the Security Manager and the Vice President. Shut the door when the room is empty. If it was open for 10 minutes, follow 6.17.

##### 6.5 Vault and cage intrusion when closed

| **Points**  | V01, V02, V03, C01                           | **Priority**    | 1: acknowledge in 15 seconds |
|-------------|----------------------------------------------|-----------------|------------------------------|
| **Officer** | Truck gate, 5 min. Not to the vault or cage. | **Calls, code** | CL02; VLTCLS                 |

1.  **Call 911 at once.** Do not wait for the camera or for an officer.

2.  While you are calling, look at the camera (V01 and V03 CAM-21, V02 CAM-22, C01 CAM-24) and tell 911 what you see.

3.  Send Post 2 to the truck gate to meet the police. Post 2 does not go to the vault or cage.

4.  **Call the Compliance duty phone within 15 minutes,** at any hour, whatever the cause. If there is no answer after 1 minute, call the Director of Compliance.

5.  **No employee or officer goes into the vault or cage** until a person on the controlled-substance access list has arrived. That person goes in with an officer, never alone. The police may enter whenever they think it necessary.

6.  Make no report to the DEA or the State. Compliance does this.

7.  **Save the video before the end of the shift** and write the clip reference in the comment. The recorder overwrites after 30 days.

##### 6.6 Vault day gate or cage gate forced

| **Points**  | D07‑FO, D08‑FO                                                                              | **Priority**    | 1: acknowledge in 15 seconds |
|-------------|---------------------------------------------------------------------------------------------|-----------------|------------------------------|
| **Officer** | At the gate, 3 min, if staffed and the answer is good. If 911 is called: truck gate, 5 min. | **Calls, code** | CL06, CL07; VLTFRC           |

1.  **Vault or cage closed: call 911 at once** and follow 6.5.

2.  **Vault or cage staffed** (Mon-Fri 06:30-22:30, Sat 07:30-12:30): you may first call the custodian (D07, ext. 330) or cage lead (D08, ext. 331). Look at CAM-21 or CAM-23 while you call.

3.  The answer is satisfactory only if the person answers at once, gives a name and a cause, and the camera agrees. **If not, call 911** and follow 6.5.

4.  If the answer is satisfactory, Post 2 goes to the gate and sees that it is shut and undamaged. Post 2 does not go in.

5.  In every case follow 6.5, steps 4 to 7: Compliance duty phone within 15 minutes, no entry, no outside reports, video saved. Call the Security Manager.

##### 6.7 Vault or cage alarm line loss

| **Points**  | V04, C02                                         | **Priority**    | 1: acknowledge in 15 seconds |
|-------------|--------------------------------------------------|-----------------|------------------------------|
| **Officer** | At the vault door or cage gate, 3 min, and stays | **Calls, code** | CL08; VLTLIN                 |

1.  **Treat it as an intrusion,** day or night, even if the line comes back by itself.

2.  Look at CAM-21 (vault) or CAM-23 (cage). If anything is wrong, **call 911**. Post 2 then goes to the truck gate, not to the door.

3.  If the camera shows nothing wrong, Post 2 goes to the vault door or cage gate and looks from outside: is it shut and undamaged?

4.  **If anything is wrong, or if the door and the camera have not both been seen to be right within 5 minutes of the alarm, call 911.**

5.  Call Facilities for the repair at once. Follow 6.5, steps 4 to 7, and call the Security Manager.

6.  **Post 2 stays at the door until the line is restored.** Post 2 leaves only for another Priority 1 alarm (see 5.4).

##### 6.8 Vault day gate or cage gate held open

| **Points**  | D07‑HO, D08‑HO                                         | **Priority**    | 2: acknowledge in 30 seconds |
|-------------|--------------------------------------------------------|-----------------|------------------------------|
| **Officer** | At the gate, 5 min, if no answer in 2 min or if closed | **Calls, code** | CL09, CL10; VLTHLD           |

1.  **Call the custodian (D07, ext. 330) or cage lead (D08, ext. 331) at once.** Look at CAM-21 or CAM-23.

2.  No answer in 2 minutes: send Post 2.

3.  **Vault or cage closed:** send Post 2 at once. If the gate is open or a person is seen, **call 911** and follow 6.5.

4.  Post 2 does not go in. If nobody is at the gate, Post 2 stands there and the operator calls the Compliance duty phone.

5.  Close when the gate is shut. Write in the comment who had it open and why.

##### 6.9 Intrusion, other areas

| **Points**  | M01, M02, M04, G01, G02, E‑M01, E‑M02 | **Priority**    | 2: acknowledge in 30 seconds |
|-------------|---------------------------------------|-----------------|------------------------------|
| **Officer** | Outside the area, 5 min               | **Calls, code** | CL11; INTRUD                 |

1.  Look at the camera, live and playback. Ask Post 2 for his or her position, in case Post 2 set it off.

2.  **Call 911 at once** if you see a person not known or damage, or if a second alarm nearby comes in and you cannot explain it. Post 2 keeps out and meets the police at the truck gate.

3.  Nothing seen: Post 2 goes to the area and follows the officer safety rule in 5.3: look from outside first, go in only if there is no sign of entry, back out at any sign.

4.  **G02 has no camera.** Post 2 looks at the south office windows from outside the building before anyone goes into the office.

5.  Known staff or a driver who is late out: Post 2 checks the badge and sees them out. Close USER with the name.

##### 6.10 Office motion

| **Points**  | M03                       | **Priority**    | 2: acknowledge in 30 seconds |
|-------------|---------------------------|-----------------|------------------------------|
| **Officer** | Outside the office, 5 min | **Calls, code** | CL12; OFFMOT                 |

1.  Look at CAM-04.

2.  **Mon-Fri 18:30-20:30 and the cleaning crew is seen:** call the crew lead, 315‑555‑0171, to confirm. No answer in 2 minutes: send Post 2. Ask the crew to call the desk before they come in. Close USER, and write "did not call" so the Supervisor can follow it up.

3.  **Any person not known, or damage: call 911.** Follow 6.9.

4.  Nobody seen, or any other time: send Post 2 and follow 6.9.

##### 6.11 Door or gate forced

| **Points**  | D01‑FO, D02‑FO, D03‑FO, D04‑FO, D05‑FO, D06‑FO, D09‑FO, D10‑FO, D11‑FO, GT1‑FO, E‑D01‑FO, E‑D02‑FO | **Priority**    | 2: acknowledge in 30 seconds       |
|-------------|----------------------------------------------------------------------------------------------------|-----------------|------------------------------------|
| **Officer** | At the door, 5 min, if the cause is not seen. GT1: always.                                         | **Calls, code** | CL11, CL20; FORCED, FRCD05, FRCDSK |

1.  Look at the camera, live and playback from before the alarm.

2.  A known person is seen using the door and the door is shut: no officer is needed. Close USER with the name or a description. This does not apply at the truck gate (step 7).

3.  **Person not known, a stranger who followed staff in, or damage: call 911.**

4.  **Cause not seen:** send Post 2. When the building is closed, Post 2 looks from outside first (5.3).

5.  **D05:** the exit sensor is weak (work order WO-26-2291). Check CAM-10 **every time**. Only if staff are seen leaving and the door is shut, close EQUP with the work order number. If not, respond as for any other door.

6.  **D10 (server room):** also tell IT. **E-D02:** this alarm is on only in closed hours, when nobody should be there. Look from the main building side. **D11 (your room):** if the person is not known, call 911 and stay behind a shut door or get out. If the cause is not seen, Post 2 looks from a distance before anyone opens the door.

7.  **GT1 (truck gate):** Post 3 or Post 2 goes every time and stays until the gate is shut. If it is damaged, call Facilities.

##### 6.12 Exit opened

| **Points**  | D14‑EX, D15‑EX, D16‑EX, E‑D05‑EX, E‑D06‑EX | **Priority**    | 2: acknowledge in 30 seconds |
|-------------|--------------------------------------------|-----------------|------------------------------|
| **Officer** | At the exit, 5 min, every time             | **Calls, code** | CL11; EXITOP                 |

1.  Look at the camera (D15 CAM-13, E-D05 CAM-44). D14, D16 and E-D06 have no camera.

2.  **Send Post 2 every time.** Post 2 sees who used the exit and that it is shut and latched.

3.  **Person not known or damage: call 911.**

4.  **Building closed:** look from outside first. If the exit is open or forced, call 911 and do not go in.

5.  Staff who used the exit: speak to them, take the name, close USER. East exits with a gas leak open: follow 6.3.

##### 6.13 Overhead door

| **Points**  | OH1‑4, OH5‑8, E‑OH9‑12              | **Priority**    | 2: acknowledge in 30 seconds |
|-------------|-------------------------------------|-----------------|------------------------------|
| **Officer** | Outside the door, 5 min, every time | **Calls, code** | CL11; OVHEAD                 |

1.  These alarms are on only in closed hours. Look at the camera. **E-OH9-12 is one signal for four doors:** look at all four on CAM-45. While one is open, the desk gets no alarm from the others.

2.  **Person not known or damage: call 911.** Post 2 keeps out.

3.  Late truck with known staff: Post 2 checks badges and stays until the door is shut. Close USER with the names.

4.  Nobody seen: Post 2 looks from outside first. A door open with nobody there is treated as a break-in: call 911.

##### 6.14 Door or gate held open

| **Points**  | D01‑HO, D02‑HO, D03‑HO, D04‑HO, D05‑HO, D09‑HO, D10‑HO, D11‑HO, GT1‑HO, E‑D01‑HO, E‑D02‑HO | **Priority**    | 3: acknowledge in 60 seconds |
|-------------|--------------------------------------------------------------------------------------------|-----------------|------------------------------|
| **Officer** | At the door, 10 min, if still open 3 min after the alarm                                   | **Calls, code** | CL13, CL17, CL20; HELD       |

1.  Look at the camera. Traffic is passing and the door shuts: close PASS. No comment is needed. The door is already shut and the camera shows nothing: close CAMC.

2.  Still open: ask the shift manager to shut it (warehouse and East doors).

3.  **Still open 3 minutes after the alarm:** send Post 2, or Post 3. If no shift manager is on duty or the building is closed, send Post 2 at once.

4.  The officer takes out any prop, shuts the door and sees that it latches. Close PROP, and say who had it open.

5.  If the door or gate will not shut, call Facilities. The officer stays until it is secure.

6.  **D10 (server room):** call IT and ask who is working there. **D11 (your room):** shut it yourself. **Person not known at D10 or D11: call 911.**

##### 6.15 Break patio door held open

| **Points**  | D06‑HO                                                 | **Priority**    | 3: acknowledge in 60 seconds |
|-------------|--------------------------------------------------------|-----------------|------------------------------|
| **Officer** | At the door, 10 min, if not shut 5 min after the alarm | **Calls, code** | CL13; PATIO                  |

1.  This door is propped at breaks. Look at CAM-12.

2.  **Call the shift manager at once:** Larry Fowler on first shift, Robert Contreras on second shift, the Saturday lead on Saturday. They deal with the people.

3.  **Not shut 5 minutes after the alarm:** send Post 2 to take out the prop, shut the door and see that nobody came in. If no manager is on duty, send Post 2 at once.

4.  **Make the call even if the door shuts by itself.** Close PROP and write who was told.

##### 6.16 Cold room or freezer door held open

| **Points**  | D12‑HO, D13‑HO, E‑D03‑HO, E‑D04‑HO                       | **Priority**    | 3: acknowledge in 60 seconds |
|-------------|----------------------------------------------------------|-----------------|------------------------------|
| **Officer** | At the door, 10 min, if still open 3 min after the alarm | **Calls, code** | CL14; COLDDR                 |

1.  Look at the camera. Staff are picking and the door shuts: close PASS. The door is already shut and the camera shows nothing: close CAMC. If it stays open, ask the shift manager to shut it.

2.  **Still open 3 minutes after the alarm, or no manager on duty:** send Post 2. Post 2 looks from the doorway for anyone inside, then shuts the door. Post 2 does not move product.

3.  **Door open for 10 minutes** (count 9 minutes after the alarm): treat it as a temperature alarm. Call Facilities and Quality and follow 6.17, with its times counted from then.

4.  Cold Room 3 and Freezer 1 with a gas leak open: nobody goes. Follow 6.3.

##### 6.17 Cold room or freezer temperature

| **Points**  | T01, T02, E‑T01, E‑T02                 | **Priority**    | 2: acknowledge in 30 seconds |
|-------------|----------------------------------------|-----------------|------------------------------|
| **Officer** | At the display outside the room, 5 min | **Calls, code** | CL15; TEMP                   |

1.  **Treat it as real.** The probes have already waited 10 minutes. Cold Rooms 1 to 3 hold 2 to 8 C. Freezer 1 holds ‑25 to ‑15 C.

2.  **Call Facilities and Quality, one straight after the other, at any hour. Both must be reached within 10 minutes of the alarm.** No answer: leave a message and call the next person after 3 minutes. Facilities: on-call phone, then Kyle Wong. Quality: on-call phone, then Soo-ah Thomas. If either has still not been reached, call the Security Manager and keep trying.

3.  Tell them the room, the time of the alarm, the reading, and whether the door is shut. Quality needs to decide about the product within 60 minutes of the alarm.

4.  **Post 2 reads the display outside the room** on arrival and every 10 minutes until it is back in range. Enter each time and reading in the comment.

5.  **Do not open the door to look, and do not move product.** If the door is standing open, look for anyone inside and shut it.

6.  **No answer from either Facilities contact 15 minutes after the alarm:** call Tri-Valley Refrigeration, 315‑555‑0190, standing order PO 60418.

7.  Gas leak open: make the calls, take no readings at Cold Room 3 or Freezer 1 (6.3).

8.  Close TEMP when the reading is back in range and Quality has been told.

##### 6.18 Warehouse room temperature

| **Points**  | T03                             | **Priority**    | 3: acknowledge in 60 seconds |
|-------------|---------------------------------|-----------------|------------------------------|
| **Officer** | Not sent unless Facilities asks | **Calls, code** | CL16; WHTEMP                 |

1.  The alarm comes above 25 C or below 20 C. Enter the reading now and every 30 minutes.

2.  **Call Facilities within 30 minutes** of the alarm.

3.  **If the reading reaches 30 C or falls to 15 C, call Quality at once,** at any hour.

4.  Email the Quality Manager by the next working morning with the start, the end and the highest or lowest reading. Close TEMP.

##### 6.19 Sprinkler valve

| **Points**  | F03, E‑F03           | **Priority**    | 3: acknowledge in 60 seconds |
|-------------|----------------------|-----------------|------------------------------|
| **Officer** | At the valve, 10 min | **Calls, code** | CL17; VALVE                  |

1.  Call the Facilities on-call technician at once, at any hour.

2.  Post 2 looks at the valve: F03 at the main riser, E-F03 in the East riser closet, north wall. Report whether it is open or shut and whether anyone is working on it. **Post 2 does not turn it.**

3.  If the valve is shut, the sprinklers may be off. Tell Facilities. If fire or smoke is reported, call 911.

4.  E-F03 with a gas leak open: nobody goes. The closet is next to the refrigeration room.

##### 6.20 Fire panel trouble and fire watch

| **Points**  | F04, E‑F04           | **Priority**    | 4: acknowledge in 5 minutes |
|-------------|----------------------|-----------------|-----------------------------|
| **Officer** | At the panel, 30 min | **Calls, code** | CL17; FIRTRB                |

1.  **Call the Facilities on-call technician at once, at any hour.**

2.  Post 2 reads the message on the fire panel and reports it. Do not reset the panel.

3.  While the trouble is open, the central station may not get a fire signal. If fire or smoke is reported, call 911 and announce evacuation.

4.  **Out for more than 4 hours:** Facilities tells the fire department and the insurer, and asks Security for a fire watch until the system is back.

5.  **Fire watch:** Post 2 walks the area on the route and at the interval Facilities gives, with a radio, and enters every round in the comment. Post 2 still answers Priority 1 and 2 alarms. Enter any missed round and tell Facilities. Call the Security Manager when a watch starts.

##### 6.21 Access panel offline or without power

| **Points**  | P01, P02, P03, E‑P01, E‑P02           | **Priority**    | 4: acknowledge in 5 minutes |
|-------------|---------------------------------------|-----------------|-----------------------------|
| **Officer** | At the doors, 30 min, then every hour | **Calls, code** | CL17, CL19; PNLOFF, PNLPWR  |

1.  **What it means:** the doors stay locked and still take badges, but **the desk gets no door alarms from them**. Vault and cage alarms do not run through these panels.

2.  Panel offline: call IT at once, at any hour, then Facilities. Panel power loss: call Facilities at once. The batteries last about 4 hours.

3.  Post 2 walks the doors on the panel within 30 minutes, then every hour until it is back, and once more after it is back. Watch the cameras between rounds.

| **Panel**        | **Points**   | **Doors to walk**                                                                |
|------------------|--------------|----------------------------------------------------------------------------------|
| 1, office        | P01, P02     | D01, D03, D10, D11                                                               |
| 2, warehouse     | P03          | D02, D04, D05, D06, D09, D12, D13, D14, D15, D16, overhead doors 1-8, truck gate |
| 3, East Addition | E-P01, E-P02 | E-D01 to E-D06, overhead doors 9-12. Not if a gas leak is open.                  |

##### 6.22 Generator

| **Points**  | P04                     | **Priority**    | 3: acknowledge in 60 seconds |
|-------------|-------------------------|-----------------|------------------------------|
| **Officer** | Report on power, 10 min | **Calls, code** | CL18; GENRUN                 |

| **Points**  | P05                                 | **Priority**    | 4: acknowledge in 5 minutes |
|-------------|-------------------------------------|-----------------|-----------------------------|
| **Officer** | At the mechanical room door, 30 min | **Calls, code** | CL18; GENFLT                |

1.  **Call the Facilities on-call technician at once, at any hour.**

2.  **P04, generator running:** mains power may be out. Post 2 reports which areas have no power. Expect panel and temperature alarms, and answer each one.

3.  **P05, generator fault:** Post 2 looks from the door of the mechanical room. If the power is out or P04 is open, the cold rooms and freezer may lose cooling. Call the Quality on-call phone as well.

4.  Close TEST only if Facilities told the desk about the test beforehand. Otherwise close EQUP.

##### 6.23 Panel cabinet tamper

| **Points**  | TA1, TA2, E‑TA1        | **Priority**    | 3: acknowledge in 60 seconds |
|-------------|------------------------|-----------------|------------------------------|
| **Officer** | At the cabinet, 10 min | **Calls, code** | CL20; TAMPER                 |

1.  Send Post 2 to the cabinet: TA1 panel 1 office, TA2 panel 2 warehouse (CAM-19), E-TA1 panel 3 East electrical closet.

2.  Call IT and ask whether anyone is meant to be working in it.

3.  **Person not known, or cabinet forced: call 911.**

4.  The officer stays until the cabinet is shut. Close TEST if the work was announced beforehand, USER if it was not.

#### 7. Held-open times


… (the rest is in the original file)
