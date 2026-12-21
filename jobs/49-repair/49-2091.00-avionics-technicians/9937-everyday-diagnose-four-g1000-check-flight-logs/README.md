# Diagnose four G1000 check flight logs

[All jobs](../../../README.md) › [Repair](../../README.md) › [Avionics Technicians](../README.md) › everyday assignment for O\*NET task 9937

> **O\*NET task:** Interpret flight test data to diagnose malfunctions and systemic performance problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze check flight data from four training airplanes with wrong wind readings, find each one's fault, and say which other aircraft in the fleet are at risk. |
|:---|:---|
| Employer (invented) | Biscayne Aeronautical College, Fleet Maintenance, Miami, FL |
| To hand over | Flight data evaluation report (Word or PDF) and Excel workbook of leg-by-leg results |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **19 minutes**, so 97.7% of a person's time is saved (three judges: 18 minutes, 19 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order 26-11873**  
> **Biscayne Aeronautical College, Fleet Maintenance (TMB)**  
> **Opened:** Fri 11/13/2026, 2:40 PM  
> **Requested by:** Silvia Willis, Maintenance Control (swillis@biscayneaero.edu)  
> **Assigned to:** Avionics Shop  
> **Aircraft:** N417BX, N423BX, N438BX, N441BX  
> **Needed by:** Mon 11/16, 10:00 AM
>
> **Subject: Check flight data evaluation, the four "wind arrow" airplanes**
>
> Hi! So Andre finally got all four flown, two on Tuesday and two yesterday (thank you, weather). All four came in with some version of "the wind arrow is wrong" since they got the LED wingtip lights. A couple of them have other gripes too, see his cards. Nobody has been able to duplicate any of it on the ramp.
>
> Could you work up the data and do the AV-SP-27 evaluation for them? One evaluation covering all four is fine, Word or PDF, plus the Excel workbook with the leg-by-leg numbers.
>
> It goes to Mei Owens for her Monday fleet meeting. She has to decide what happens with the other airplanes that already have the kit and are out flying students, so please be clear about which tails, if any, we need to worry about. Kyle Ray will write the work cards from it, so he needs to know what to check first on each airplane.
>
> Attached:
> - G1000 logs, one per airplane. Miguel trimmed them down to the test card part so they would attach, so no taxi or climb in there.
> - Andre's check flight cards (one PDF, four pages)
> - AV-SP-27, so you don't have to dig for it
> - The LED kit status sheet. EO revisions and the write-ups since the kit are on the other tabs.
>
> All four are parked until we hear from you. Oh, and N412 goes into its 100 hour next week, if that helps with anything.
>
> Thanks so much!  
> Silvia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AV-SP-27\_Check\_Flight\_Data\_Evaluation.pdf](inputs/AV-SP-27_Check_Flight_Data_Evaluation.pdf) · PDF, 4 KB
- [Check\_Flight\_Cards\_Nov10-12.pdf](inputs/Check_Flight_Cards_Nov10-12.pdf) · PDF, 12 KB
- [EO\_26-041\_Fleet\_Status\_2026-11-13.xlsx](inputs/EO_26-041_Fleet_Status_2026-11-13.xlsx) · Excel workbook, 10 KB
- [log\_261110\_N417BX.csv](inputs/log_261110_N417BX.csv) · CSV table, 614 KB
- [log\_261110\_N423BX.csv](inputs/log_261110_N423BX.csv) · CSV table, 615 KB
- [log\_261112\_N438BX.csv](inputs/log_261112_N438BX.csv) · CSV table, 611 KB
- [log\_261112\_N441BX.csv](inputs/log_261112_N441BX.csv) · CSV table, 617 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WO\_26-11873\_AV-SP-27\_Evaluation.docx](output/WO_26-11873_AV-SP-27_Evaluation.docx) · Word document, 553 KB
- [WO\_26-11873\_Leg\_Data.xlsx](output/WO_26-11873_Leg_Data.xlsx) · Excel workbook, 199 KB

WO\_26-11873\_AV-SP-27\_Evaluation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WO_26-11873_AV-SP-27_Evaluation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WO_26-11873_AV-SP-27_Evaluation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Silvia,
>
> The AV-SP-27 evaluation (Word, 8 pages) and the leg-by-leg workbook are ready. Page 1 is written for Mei. Each airplane has its own section with the steps in order for Kyle.
>
> **The four airplanes don't all have the same problem:**
>
> | Tail | What the data shows | Check first |
> |---|---|---|
> | N417 | Heading is off about 10° going east and west, only with the nav and strobe lights on. The likely cause is the EO Rev A light wire running past the magnetometer (GMU 44). | Heading on the ramp facing east, lights off then on |
> | N423 | Same lights fault, about 6°. Separately, the autopilot swings about ±25 ft in ALT, and this started after the 10/21 pitch servo exchange. | Same ramp check, plus pitch servo bridle cable |
> | N438 | Airspeed reads about 8 kt low and heading is good. A pitot leak is likely where the line was unclamped for the kit. | Pitot tube opening, then a pitot leak check |
> | N441 | Heading is off up to 7° north and south, lights on or off. The magnetometer bay was reopened and closed with shop-stock screws after the mag cal. | Those screws, before any new mag cal |
>
> **Other airplanes to worry about:** N402, N405, N409, N412, N414 and N419 are flying with the same Rev A wiring. N409, N414 and N419 already have write-ups that fit. N431 and N435 have Rev B wiring and can keep flying. The airplanes without the kit aren't affected.
>
> **Mei needs to decide three things Monday:**
> 1. **Restrict those six now?** I recommend no night, no IFR and no tip lights on until each passes the short ramp check in section 2. Flying day VFR with the strobes off is her call under the anti-collision light rule.
> 2. **Rework all eight Rev A airplanes to Rev B?** I recommend yes. The EO currently says no rework is needed.
> 3. **Add three checks to the EO before N416 and N436 get their kits?** They are listed on page 1.
>
> N412's 100 hour does help, because the Rev B rework can be done then. Its ramp check shouldn't wait for that, though.
>
> **Before you send it on:**
> - The causes come from flight data and records; nobody has opened an airplane to confirm them yet.
> - Try the ramp check on N417 and N423 first. If their headings don't move, it can't be used to clear the others.
> - I didn't have the maintenance manual, so Planning will need to match the procedure names to its titles.
> - "Prepared by" and the date are blank for you to fill in.
>
> All four stay parked until they are fixed and re-flown. The evaluation doesn't release them.
>
> Files are in output/:
> - WO_26-11873_AV-SP-27_Evaluation.docx
> - WO_26-11873_Leg_Data.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 19 minutes | 1 | 1 |
| Without it | 24 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The fault findings, numbers and list of suspect airplanes are sound. But the pages the director and card writer will act on misstate who may approve strobes-off flying, omit two follow-up checks, and give one wrong first step.
  - Correct the note saying the maintenance director can approve flying six suspect airplanes with strobes off; the rules cited don't give her that, so restate the restriction or ground them. (12 minutes)
  - Add the possible airspeed-line leak check and suspect-screw check for N431 and N435 to the summary and fleet table, which now just say keep flying. (6 minutes)
  - Change N441's 'check first' entry to match the detailed steps: record heading with screws in, then out, and only then test them with a magnet at the bench. (3 minutes)
- **24 minutes** (counts). The fault findings are sound and backed by the flight data. But the pages used for Monday's decisions and the work cards misstate who can approve strobes-off flying, omit two airplanes' follow-up checks, and contradict N441's detailed steps.
  - Correct the note saying the maintenance director may approve flying the six suspect airplanes with strobes off; the cited rules do not give her that authority. (12 minutes)
  - Add the possible airspeed-line leak check and cover-screw check for N431 and N435 to the fleet table and summary, where the director will look. (8 minutes)
  - Change N441's first check in the summary to match the detailed steps: compare heading with screws in and out, then test screws away from the sensor. (4 minutes)
- **27 minutes**. The measurements, causes and list of suspect airplanes are sound. But the pages the director and card writer will act on misstate a flight rule, omit checks on two flying airplanes, and contradict one repair step.
  - Correct the note saying the maintenance director can approve flying the six suspect airplanes with strobes off; the cited rules don't give her that, so recommend holding them or restate properly. (15 minutes)
  - Add the airspeed-line and cover-screw follow-ups for N431 and N435 to the fleet table and summary, which now clear them with only a lights check. (8 minutes)
  - Change N441's "check first" entry in the summary to match the detailed steps: record heading with screws in, then out, and use the magnet only at the bench. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. It tells the maintenance director she can approve flying the six suspect airplanes with strobes off under 14 CFR 91.209(b) and 91.213. The first leaves that choice to the pilot in command, for safety; the second covers broken equipment. Neither gives her that authority. *(fact or figure)*
2. The summary and fleet table clear N431 and N435 to keep flying with only a lights check. Later sections say both may need an airspeed-line leak check and a check for suspect screws. Those follow-ups belong in the table the director will use. *(missing)*
3. For N441, the summary says to check the cover screws with a magnet first. The detailed steps say to record the heading with screws in, then out, and only then test them at the bench, away from the heading sensor. The summary should match. *(reasoning or advice)*

Slips that would do no harm:

1. It cites N417's lights-off Test 3 as proof that the heading recovers. That test was flown only facing north, where the error is near zero even with lights on. The east and west legs are the real proof, and the conclusion still holds. *(reasoning or advice)*

The verdict: The measurements and diagnoses are right for all four airplanes, and it correctly names the six others at risk. Before Monday, fix the wrong legal basis for flying with strobes off, and the summary tables, which omit or misorder some checks.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It correctly separates four different faults from the flight data and names the six flying airplanes that share the bad wiring. | It correctly separates the different faults from flight data and names the six other airplanes with the same suspect wiring, each with an action. | It correctly separates four look-alike complaints into distinct faults and names the six flying airplanes with the same suspect wiring, with sound numbers behind it. |
| What holds it back | The fleet table clears N431 and N435 without the pitot and screw follow-ups, and the strobes-off advice misstates who has the authority. | The fleet table clears N431 and N435 with only a lights check, leaving possible pitot leak and screw checks buried in later sections. | It misstates who may approve flying with strobes off, and leaves N431 and N435 follow-up checks out of the fleet table. |
| Why this grade | The diagnosis is right on all four airplanes, the numbers are traceable, and the director gets a clear tail-by-tail list. The legal wording and scattered follow-ups need a quick fix, but most shops would deliver less. | The diagnoses, limits table, plots and live-formula workbook are sound, and the director gets a clear tail-by-tail answer. The misread strobe rule and scattered follow-ups need correcting, but the main recommendations are safe and usable. | The diagnoses, figures and list of at-risk airplanes are right, and the repair steps are usable in order. The legal slip and scattered follow-ups need a quick correction, but most professionals would deliver a less complete evaluation. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The measurements, causes and repair steps are sound and clearly set out. But it tells the director she may fly six student airplanes with required safety lights off, which the rules don't allow, and that is Monday's main decision.
  - Remove the claim that the maintenance director may send the six suspect airplanes out with strobes off; say hold them until checked, on page 1, in section 2 and in the message. (15 minutes)
  - Change N441's first check on page 1 to match section 7: compare headings with cover screws in and out, then test the screws with a magnet at the bench only. (3 minutes)
- **19 minutes** (counts). The fault findings, numbers and repair steps are sound and fit the records. But the main fleet decision rests on a misread federal rule and could send student airplanes out without required lights, so it needs correcting first.
  - Change the advice on the six suspect airplanes to hold them until each passes the ramp check, removing the claim that the maintenance director may approve flying with strobes off. (15 minutes)
  - Correct N441's first check on page 1 to match section 7: compare headings with cover screws in and out, then test the screws with a magnet at the bench. (4 minutes)
- **25 minutes**. The fault findings, affected airplanes and repair steps are sound and well supported. But the main decision for Monday rests on a misread flight rule, and one page 1 instruction could disturb a sensitive heading sensor.
  - Correct the advice that the maintenance director may send the six suspect airplanes out by day with strobes off; say hold them until each passes the ramp check. (20 minutes)
  - Change N441's first check on page 1 to match section 7: compare heading with cover screws in and out, then test the screws with a magnet away from the sensor. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. It says flying the six suspect airplanes by day with strobes off is the maintenance director's call under two federal rules. Neither gives her that power: only the pilot may switch them off, for safety in the conditions. The airplanes should be held until checked. *(reasoning or advice)*

Slips that would do no harm:

1. For N441, the page 1 table says to check the cover screws first "with a magnet", without warning to keep it away from the heading sensor. Section 7 correctly starts with heading readings, screws in and out, and tests the screws at the bench. *(wording)*

The verdict: The evaluation correctly finds the separate faults on all four airplanes, names the six others at risk and gives sound repair steps. Its one serious error is telling the maintenance director she may approve day flights with the strobes off.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Correctly separates five faults across four airplanes from the flight data, and names the six other airplanes at risk with a check for each. | It correctly separates four different faults across the four airplanes, backs each with worked data, and names the six exposed airplanes by tail number. | It correctly separates four different faults from the flight data and names the six other airplanes at risk, with ordered checks for each. |
| What holds it back | It wrongly tells the maintenance director she may approve day flights with strobes off, when the six suspect airplanes should be held until checked. | It wrongly tells the maintenance director she may approve day flying with strobes off, when those six airplanes should be held until checked. | It wrongly tells the maintenance director she may approve day flights with strobes off, when the six suspect airplanes should be held until checked. |
| Why this grade | The diagnosis, fleet list and ordered repair steps are right and easy to use, beyond what most technicians would hand in. The strobe-light rule is misread, but the report flags the issue and offers grounding as the alternative. | The diagnosis, fleet list and ordered checks are right and more thorough than most shops produce. The strobe-light advice is a real regulatory error, but it is flagged as a decision, with holding the airplanes as the alternative. | The diagnosis, numbers, fleet list and work steps are sound and more thorough than most shops produce. The strobes-off advice misreads the rules, but it is flagged as a question, and holding the airplanes is offered. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 36 legs from the four logs (last 60 s before the card End time, circular averages, my own GPS box fit). Every heading error, OFF to ON change, TAS error and altitude figure in section 3 matches.
- Checked the workbook sheets, formulas and cached values (Results, Legs, Box, Fleet, Window data). They agree with my numbers and with the document.
- Checked N423 pitch behaviour in the log. The 32 s period, about 2.2 deg lag, long flat pitch at the start of the log and drop of about 40 ft are all confirmed. The other three airplanes stay within 0.22 deg of command.
- Checked bus voltage in Test 2. It drops 0.1 V on N417 and N423, and on the other two in the leg averages, as claimed.
- Checked the physics: 1.8 A at 3 to 5 in gives about 6 to 10 deg, an 8 kt loss is about 15% of pitot pressure, and a static fault of that size would put the altimeters about 80 ft out. All hold.
- Checked EO revision, batch, base, dates and write-ups for all 24 tails against the status sheet. All correct: 8 Rev A, 4 Rev B, 12 without the kit.
- Looked at all eight document pages and the five plots. They are legible and match the text.
- Checked the AV-SP-27 section 5 contents. All required items are present for each aircraft.
- Checked the 14 CFR 91.209(b) and 91.213 citation against the rule. It is misapplied.

Inspector 2:

- Recomputed all 36 legs from the four raw logs (last 60 s before card End, vector averages, least-squares GPS box): every heading error, OFF-to-ON change, TAS error and altitude departure in the report matches
- Checked the Results, Legs and Box sheets: formulas trace correctly, there are no error cells, and the values match my recalculation
- Checked card times, standby compass and airspeed entries, lights-on periods (bus voltage drop) and A/P on/off times against the cards and logs: all agree
- Checked the N423 pitch fault: 32 s period, about 2.2 deg lag behind command, flat pitch at the start of the log then a drop of about 44 ft, and steady when hand flown: all confirmed
- Checked the fleet lists against the status sheet: 8 Rev A, 4 Rev B and 12 without the kit, plus batches, mag cal dates and write-ups: all correct
- Checked the physics: wire field at 3 to 5 in gives about 6 to 10 deg, 15% pitot pressure loss, about 80 ft equivalent static error, and the error patterns by heading: all sound
- Looked at report pages 1 to 8 and workbook pages 1 and 2: plots are readable and match the text
- Checked the regulatory statement on strobes off against 14 CFR 91.209(b), 91.213 and 91.205(b)(11): wrong
- Compared the page 1 'Check first' entries with the ordered steps in sections 4 to 7: N441 does not match

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. N417BX fails heading with lights ON only. Errors N/E/S/W (logged HDG minus GPS-derived, last 60 s of each leg): OFF about -0.1/-0.6/+0.1/+1.1 deg; ON about -0.2/-10.3/-0.1/+9.8 deg. The E and W legs change by about 9 to 10 deg (limit 2.5). Cause: magnetic field from LED light current in the LH wing disturbing the GMU 44. TAS error (-0.5, +0.1 kt) and altitude hold pass. Tolerance about +/-0.7 deg.
   - The work **agrees**
2. N423BX has the same lights-ON heading fault: OFF about -0.7/+0.4/+1.1/-0.6 deg, ON about -1.7/-6.4/+1.5/+6.1 deg, same sign pattern as N417BX. TAS passes (+0.4, +1.1 kt).
   - The work **agrees**
3. N423BX has a separate second fault, altitude hold hunting: about +/-25 ft (limit 20) with a period of about 32 s in both tests, so not light-related. Pitch sits still near 1 or 3.2 deg while PitchC ramps about 2 deg away, then jumps; lag about 7 s. It stops when hand flown. This points to stiction or slack in the pitch servo, clutch/mount, bridle cable or elevator cables; the pitch servo was exchanged 10/21. AHRS/air data and the command are not the source.
   - The work **agrees**
4. N438BX heading passes on all legs (worst about 1.3 deg), lights have no effect. TAS reads about 8 to 9 kt low (log 102.9 kt, GPS box about 111 to 112 kt; limit 3.0). Standby airspeed agrees at 97 kt, so the fault is in the shared pitot plumbing or probe, not the GDC 74A. AltMSL minus AltB is about 100 ft, in line with the other three (about 103 to 110 ft), so static is good; a static error big enough would show about 75 ft or more. Check the pitot probe (tip repainted 11/06) and leak test the LH wing pitot line moved for Rev B.
   - The work **agrees**
5. N441BX fails heading with lights OFF and ON alike: OFF about -5.9/+1.8/+6.8/-3.0 deg, ON about -7.2/+1.5/+7.0/-2.1 deg; N and S legs exceed 4.0 and no leg changes by more than about 1.3 deg. This is a permanent magnetic disturbance or invalid calibration at the GMU 44. Mag cal was 11/05, then the bay was reopened 11/06 and closed 11/09 with stock screws. Check for ferrous screws or debris, then repeat the magnetometer calibration. Not the lights fault.
   - The work **agrees**
6. Systemic finding: both lights-ON failures are EO 26-041 Rev A (single feed past the GMU 44 bracket, ground at tip rib); both Rev B aircraft (twisted pair, root ground) show no lights effect. Other Rev A aircraft still flying and exposed: N402BX, N405BX, N409BX, N412BX, N414BX, N419BX (six). Write-ups on N409, N414 and N419 (night or evening) support it.
   - The work **agrees**
7. Fleet action: GMU 44 magnetometer interference test with lights cycled on the six Rev A aircraft, rework Rev A to Rev B wiring, reverse the 'no rework of Rev A required' line, and add the interference test to the EO, which now only calls for calibration with lights off. Rev B aircraft N431BX and N435BX have no evidence of the fault but have not been flight checked.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [9937-everyday](../../../../grader-tests/9937-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
