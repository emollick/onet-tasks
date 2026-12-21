# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## N-400-PI-01\_PID\_RevA.dxf

[Open the file](output/N-400-PI-01_PID_RevA.dxf) · CAD drawing (DXF), 113 KB

```
Drawing with 461 objects on the layers 0, Defpoints, PROCESS_MAIN, PROCESS_MINOR, EQUIPMENT, TEXT, NOZZLE, BORDER, INSTRUMENT, SIGNAL, INTERLOCK, NEW_VALVE, NEW_TEXT, TABLE
Text in the drawing:
FOWL RIVER SURFACTANTS, LLC   MOBILE, AL
N-400 CONTINUOUS NEUTRALIZER
PIPING AND INSTRUMENT DIAGRAM, LAS-40 CONVERSION
DWG N-400-PI-01   REV A   04/17/2026   SCALE NONE   FOR APPROVAL
BASE: N-400-PF-01 REV B, 03/31/2026, IB.   AFE 26-014
T-401
SULFONIC ACID
9,000 GAL
COIL 95 F
P-401
GEAR, 10 GPM
AC-4011  1-1/2 IN  316L
PSV-401  SET 100 PSIG
50% CAUSTIC RING MAIN, FROM P-402
CA-4021  1/2 IN
T-408
WATER BREAK
TANK
P-408
WATER BOOSTER
WA-4031  1 IN
J-1
M-404
HIGH SHEAR MIXER
AN-1
AN-2
S-3
S-4
S-5
E-405
COOLER
TEMPERED WATER SKID, 115 F
HV-412 CIP BYPASS, NC
AN-3
S-6
S-7
V-406
DEAERATION
60 GAL
AN-4
S-8
S-9
S-10
J-2
PCV-407  BACK PRESSURE, 40 PSIG
PR-4071  2 IN
T-410
LAS-40 PRODUCT
6,000 GAL
P-403
LOBE, 180 GPM
S-1
S-2
LOOP 4 IN SCH 10S 316L. LENGTHS IN LINE LIST.
DRAWN ________   CHECKED ________   APPROVED ________
C
FT
401
CM-25, 1 IN
FIC
401
SC
401
VFD
FS
LT
401
9
S
XV-401  FC
ZSO/C
401
10
FS
ACID FLOW
C
FT
402
CM-15, 1/2 IN
1
FCV-402
Cv 0.63  FC
FFIC
402
FS
HEAT TRACE, 85 F, HEADER TAP TO J-1,
WITH FT-402 AND FCV-402
M
FT
403
MAG, 3/4 IN
2
FCV-403
Cv 1.6  FC
FFIC
403
FS
AE/AT
404A
AE/AT
404B
AY
404
HS
404A/B
RETRACTABLE
AT LINE
PRESSURE
3
4
AIC
404
SP 9.0
RATIO TRIM  +/-4%
TE/TT
404
7
PT
404
8
JT
404
6
HS
401
10
LOCAL
STOP
JT
403
5
XA
405
LT
410
9
SP-404 SAMPLE
FEED STOP: TRIPS
NO.
CONDITION
SET
DELAY
1
CAUSTIC RATIO LOW (MAIN)
BELOW 90%, FT BAD
5 s
2
WATER RATIO LOW
BELOW 90%, FT BAD
15 s
3
pH LOW-LOW, A OR B
7.0 INLINE
10 s
4
pH HIGH-HIGH
10.0 INLINE
3 min
5
P-403 LOST
POWER LOW OR RUN OFF
3 s
6
M-404 LOST
POWER LOW OR RUN OFF
3 s
7
TEMPERATURE HIGH-HIGH
140 F
60 s
8
PRESSURE HIGH-HIGH
55 PSIG
5 s
9
T-410 HIGH, T-401 LOW
95%, 5%
10 s
10
VFD, XV-401, HS-401
FAULT OR PRESSED
0 s
FEED STOP (FS): ACTION
DEVICE
STATE
P-401 VFD
STOP, AT ONCE
XV-401
CLOSE, AT ONCE
FCV-402, 403
CLOSE, 3 s LATER
P-403, M-404, E-405
KEEP RUNNING (SEE NOTE 4)
UA-401
HORN AT TRUCK RACK
OPERATING POINTS

DAY
NIGHT
PRODUCT, LB/H
6,000
2,400
ACID, LB/H
2,327
931
50% CAUSTIC, LB/H
615
246
WATER, LB/H
3,058
1,223
LEGEND
XX
000
FIELD INSTRUMENT, NEW
XX
000
FUNCTION IN PLC-4, ON HMI
XX
000
EXISTING INSTRUMENT
ELECTRICAL SIGNAL
1
INTERLOCK, NUMBER AS IN TRIP TABLE
FS
ACTS ON FEED STOP
FC = FAILS CLOSED.   C = CORIOLIS.   M = MAGNETIC.
BLUE = NEW WORK.   BLACK = EXISTING.
NOTES
1. AN-1 TO AN-4 ARE TWIN 2 IN TRI-CLAMP PORTS WITH 3/8 IN THERMOWELL AND 1-1/2 IN PRESSURE PORTS BESIDE THEM. AN-1 AND AN-3 TRI-CLAMP PORTS STAY CAPPED.
2. FT-401 GOES AFTER THE PSV-401 TEE, SO ACID RETURNED BY A WEEPING RELIEF IS NOT COUNTED AS FEED. MOUNT XV-401 WITHIN 5 FT OF THE QUILL.
3. pH IS INLINE, NEAT PASTE AT 125 F. 9.0 INLINE = 8.5 QC pH. AY-404 PASSES ELECTRODE A OR B TO AIC-404.
4. ON TRIP 5, M-404 ALSO STOPS AFTER 60 s. P-403 AND M-404 RUN CONTACTS ARE ALREADY IN PLC-4. JT-403 AND JT-404 LOW LIMITS ARE SET ON SITE.
5. HS-401 IS WIRED IN SERIES WITH THE P-401 RUN AND XV-401 OUTPUTS.   6. EXISTING CHECK VALVES ON CA-4021 AND WA-4031 AT J-1 STAY.   7. SETTINGS AND I/O: SEE WORKBOOK.
```

## N-400-PI-01\_PID\_RevA.pdf

[Open the file](output/N-400-PI-01_PID_RevA.pdf) · PDF, 469 KB

1 drawn or scanned page (469 KB).

## N-400\_Control\_Design\_Report.docx

[Open the file](output/N-400_Control_Design_Report.docx) · Word document, 285 KB

To: Donna Shaw, VP Operations. Also for: Igor Bradley and the PLC-4 programmer. Date: April 17, 2026.

#### Recommendation

**Approve the order in section 7: \$52,131.50 with freight, against \$56,000 in AFE 26-014. That leaves \$3,868.50.** The last item arrives June 5, one week before your June 12 date, if Jennifer orders on April 24.

- **Three flow meters set the recipe.** Acid sets the rate; caustic and water follow it by weight. Days, nights and the 15-minute ramp between them need nobody to adjust anything.

- **Two pH electrodes just after the mixer make the fine correction.** One controls while the other is cleaned, without shutting down. The aim is QC pH 8.5, the middle of the 8.0 to 9.0 band that suits both Magnolia and Delta.

- **If caustic stops, acid stops within about 10 seconds, by itself.** In the pilot a lost caustic feed gelled the loop in under seven minutes. Your night operator can be twenty minutes away, so the trip cannot wait for him.

##### What we are giving up

- **No on-line active analyzer.** Steven asked for one. The infrared unit costs just under \$60,000 with freight, more than the whole AFE, and would arrive September 25. Reading active from density does not work on this paste. We calculate active from the three meters instead, good to about 0.25 wt%, and Regina’s titration confirms it.

- **No running below about 2,200 lb/h.** That is the slowest the acid pump turns. Nights at 2,400 sit just above it.

- **A trip stops production until someone walks over and restarts.** We have nowhere to send off-spec paste, so the feeds stop and nothing more goes to T-410.

- **One electrode cleaning a day,** about half an hour on day shift.

- **PLC-4 is full.** The order uses the last slot and leaves one spare analog input and one output. The next project on that panel needs a new chassis.

##### What I need from you

- **Your signature Friday.** The acid meter takes six weeks. An order placed after May 1 misses June 12.

- **Two order notes for Jennifer:** item 12 with the 0.63 trim and item 14 with the 1.6 trim, and items 12, 14 and 16 all to fail closed.

- **One hold before first acid.** Igor must prove that the new motor power meter sees a disconnected P-403. If it cannot, a shaft speed switch is needed. It is not on this quote and would come out of the money left.

Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 1. Where this differs from Paul’s December concept

Paul wrote his concept before the pilot. His ratio idea stays: acid leads, caustic and water follow, pH trims. At quote prices his list comes to \$32,144 with freight. Most of the added cost is three places where the cheaper item would not do the job: the acid meter, the caustic meter and the pH assemblies.

| **December**                                    | **This design**                                 | **Why**                                                                                                                                               |
|-------------------------------------------------|-------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Orifice on acid                                 | 1 in Coriolis (CM-25)                           | The acid is too thick. Its Reynolds number is about 10; the orifice needs 10,000.                                                                     |
| V-port valve on P-401 discharge                 | Speed control with the VFD in stores            | P-401 is a gear pump. Throttling it does not cut flow, it lifts PSV-401. The VFD costs nothing.                                                       |
| Magmeter on caustic                             | 1/2 in Coriolis (CM-15)                         | The pH band is only ±0.2% of caustic wide. The magmeter is good to ±0.5%. Water keeps the magmeter.                                                   |
| Caustic valve trim 0.40, plus a fine trim valve | Trim 0.63, no second valve                      | Paul’s 0.27 leaves out viscosity. The real need is 0.40 when K-2 charges, so a 0.40 trim would be wide open. The loop volume smooths the valve steps. |
| One fixed pH electrode at AN-4                  | Two retractable at AN-2                         | AN-4 is about 50 s from the mixer and past the cold wall that coats electrodes. A fixed one means draining the loop.                                  |
| pH set at 8.5                                   | 9.0 inline                                      | The electrode in neat paste reads about 0.5 higher than QC. Set at 8.5, product would sit at QC 8.0, right on Delta’s low limit.                      |
| Trim ±10%                                       | ±4%                                             | Covers the worst acid and caustic lots on record (about 3.5%), while limiting what a bad electrode can do.                                            |
| Pilot tuning: 1.0%, 4.0 min                     | New settings for each rate                      | 1% of the pilot pump was over 2% of its caustic. On a ±10% trim it is 0.2%, about 11 times weaker.                                                    |
| Low pH is the main trip                         | Low caustic flow is the main trip, pH is backup | Flow sees the loss in about 6 s. A trip at AN-4 would take nearly a minute and leave the loop about six times shorter of caustic.                     |
| Trip at 150 F                                   | Trip at 140 F                                   | Color climbs about 10 Klett an hour above 140 F.                                                                                                      |
| 8-input PLC card                                | 4-in, 2-out card                                | We need 9 inputs and 3 outputs. The 8-input card leaves us one output short.                                                                          |

##### For Steven

He can tell Delta this: “Active is set by weight, from three flow meters on every pound we make, and checked by two-phase titration, the same method your specification names.” In the pilot, active figured from the weights matched titration within 0.3 on nine composites. The infrared unit is itself calibrated to that titration, with a stated error of 0.4. Density moves only 0.001 g/mL across the whole specification range, while entrained air alone shifts it by up to 0.02.

#### 2. What we measure and where

Tags match drawing N-400-PI-01. Ranges, locations and fitting notes are on the Instruments sheet of the workbook.

| **Measurement**      | **Where**                      | **Device**             | **What it is for**                                                          |
|----------------------|--------------------------------|------------------------|-----------------------------------------------------------------------------|
| FT-401 acid          | AC-4011, after the PSV-401 tee | Coriolis, 1 in         | Leads the recipe. After the tee, so a weeping relief is not counted as feed |
| FT-402 caustic       | CA-4021, inside the heat trace | Coriolis, 1/2 in       | Ratio control and the main trip                                             |
| FT-403 water         | WA-4031                        | Magmeter, 3/4 in       | Ratio control and active strength                                           |
| AT-404A, B pH        | AN-2, both ports               | Retractable electrodes | Trim and backup trip                                                        |
| TT-404 temperature   | AN-2                           | RTD                    | Hottest paste in the loop                                                   |
| PT-404 pressure      | AN-1                           | Flush diaphragm        | Nearest port to the injection points                                        |
| JT-403, JT-404 power | P-403 and M-404 starters       | Power transducers      | Shows a sheared coupling, which the run contact missed in August            |

**Why AN-2.** Straight after the mixer the paste still has streaks of acid; the pilot needed about 4 seconds for them to blend out. AN-1 is 0.7 s from the mixer, AN-2 is 6.9 s. AN-3 and AN-4 are past the cooler, where a cold wall put a skin on the pilot electrode.

**Why 1 in for acid and 1/2 in for caustic.** At 76 F, the coldest Igor logged, a 1/2 in acid meter would drop about 140 psi. With the 1 in meter P-401 runs at about 81 psig, below the 92 psig where PSV-401 weeps. On caustic, a 1/4 in meter would leave only 5.5 psi for the valve while K-2 charges. The 1/2 in leaves 13 psi and is in stock.

#### 3. How each loop works

**Rate, FIC-401.** The operator picks Day or Night. The PLC ramps the product target at 240 lb/h per minute, works out the acid flow, and sets P-401 speed: about 27 Hz by day and 11 Hz at night. Speed is held between 10 and 30 Hz. The top limit keeps discharge pressure under the relief.

**Caustic, FFIC-402.** Caustic set point = measured acid flow × ratio × (1 + trim). The ratio comes from the acid number and caustic strength on the HMI:

ratio = (acid number ÷ 56.1) × 0.040 ÷ (wt% NaOH ÷ 100) = 0.2641 lb per lb acid for lot L-2601

FCV-402 sits at about 53% open by day, 63% when K-2 pulls the header to 66 psig, and 21% at night. The flow loop is what rides out the K-2 dip. Left alone, that dip would cut caustic by more than 10%. The drop from the header needs the heat trace: this caustic starts forming solids around 60 F.

**Water, FFIC-403.** Same method, ratio 1.3143, worked out from the acid active so that product lands at 40.0%. It has no trim.

**pH, AIC-404.** Reads whichever electrode is selected and moves the caustic ratio by up to ±4%. It never moves the valve directly. Regina’s acid number on each new lot goes on the HMI before the pH has to find it. The workbook has a blend calculator for a part-full T-401.

(picture)

*Figure 1. A: lab titrations of three acid lots, with the caustic error each meter type could give before pH correction. B: the pilot bump test against a model built only from hold-up, flow and lab data. The same model gives the N-400 tuning.*

##### pH set point: 9.0 inline gives QC 8.5

The pilot electrode read 0.35 high until it was re-standardized on February 16. Only the 25 sample pairs after that date are used. They show inline reading 0.48 above QC, which puts QC 8.5 at 8.98 inline. The earlier pairs agree once the buffer error is taken out. Confirm with ten pairs from N-400 in the first week and shift the set point if needed. Samples come from a new valve at AN-4.

#### 4. Loop settings to enter

| **Loop**         | **Set point**      | **Gain, day** | **Gain, night** | **Reset**  | **Units and limits**                                                 |
|------------------|--------------------|---------------|-----------------|------------|----------------------------------------------------------------------|
| FIC-401 acid     | 2,327 / 931 lb/h   | 0.30          | 0.30            | 2.5 s      | % speed per % flow. 0–3,000 lb/h; 10–30 Hz                           |
| FFIC-402 caustic | 615 / 246 lb/h     | 0.40          | 0.40            | 2.5 s      | % valve per % flow. 0–800 lb/h                                       |
| FFIC-403 water   | 3,058 / 1,223 lb/h | 0.40          | 0.40            | 2.5 s      | % valve per % flow. 0–4,000 lb/h                                     |
| **AIC-404 pH**   | **9.0 inline**     | **1.50**      | **3.75**        | **10 min** | **% ratio per pH unit. Trim ±4%. In percent of span: 1.88 and 4.69** |

All are PI with no derivative, and all are reverse acting. For AIC-404 the PLC works the gain out as it runs: **gain = 1.5 × 6,000 ÷ product rate**, with the rate held between 2,200 and 6,600. Night needs more gain because the same loop then takes 38 minutes to turn over instead of 15. The reset stays the same.

**Trim holds still** when acid is below 800 lb/h, during a feed stop, when the electrodes differ by more than 0.6 for 2 minutes, or when the one in control is being cleaned and the other is not healthy. Switching electrodes is bumpless.

(picture)

*Figure 2. Simulated response with valve steps and electrode lag. A: the worst acid lot on record arrives all at once and nobody enters its acid number. By day pH dips about 0.6 for about 20 minutes. The dashed line reads “1.0% output” as 1% of a ±10% trim. B: the daily rate change stays within about 0.1 pH.*

#### 5. When things go wrong

There is one trip action, so there is one sequence to program and test. **Feed stop:** P-401 stops and XV-401 closes together; the caustic and water valves close 3 seconds later; recirculation, mixer and cooler keep running. Product stops because nothing is pushing it out. It stays stopped until the operator resets it. Both control valves and XV-401 fail closed on loss of air or power.

| **Trip** | **Condition (feed stop)**                                                                 | **Delay** | **Why**                                            |
|----------|-------------------------------------------------------------------------------------------|-----------|----------------------------------------------------|
| **I-1**  | **Caustic below 90% of what the acid flow needs, or a bad meter signal. Main protection** | **5 s**   | **Acid paste gels the loop**                       |
| I-2      | Water below 90% of ratio, or bad signal                                                   | 15 s      | Paste passes 43% active in 2.3 min by day          |
| I-3      | Either pH electrode in service below 7.0 inline                                           | 10 s      | Backup if the caustic meter is wrong               |
| I-4      | pH above 10.0 inline                                                                      | 3 min     | Keeps high-pH paste out of T-410                   |
| I-5      | P-403 run contact off or power low                                                        | 3 s       | Undiluted reaction. M-404 also stops after 60 s    |
| I-6      | M-404 run contact off or power low                                                        | 3 s       | Unmixed acid                                       |
| I-7      | Loop above 140 F                                                                          | 60 s      | Color                                              |
| I-8      | Loop above 55 psig                                                                        | 5 s       | Plugged outlet. Caustic header cannot push past it |
| I-9      | T-410 above 95% or T-401 below 5%                                                         | 10 s      | Overfill; dry pump                                 |
| I-10     | VFD fault, XV-401 not open in 5 s, or the local stop                                      | 0 s       | Loss of control of the acid                        |

**What the trip choice buys, caustic lost at day rate:**

| **Trip**               | **Acts at** | **Acid fed with no caustic** | **Loop short of caustic by** |
|------------------------|-------------|------------------------------|------------------------------|
| **Caustic flow (I-1)** | **6 s**     | **6 lb**                     | **1%**                       |
| pH at AN-2 (I-3)       | 27 s        | 19 lb                        | 3%                           |
| pH at AN-4, December   | about 56 s  | 38 lb                        | 6%                           |
| Pilot, by hand         | 400 s       |                              | 48%, gelled                  |

Even the fast trip leaves the loop on the acid side, because the window is so narrow. It takes about 1.5 lb of caustic to bring back.

##### If something fails

| **Failure**                       | **What happens**                                                                                                                              | **What the operator does**                                                                  |
|-----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| One electrode coats or breaks     | Alarm at 0.3 difference. If it is the one in control, trim freezes at 0.6 and the ratio carries on. A reading below 7.0 stops the feeds (I-3) | Switch to the other electrode, clean or replace the bad one                                 |
| Both electrodes doubtful          | Ratio control holds the recipe with trim frozen. I-3 still trips on either one                                                                | Bench-check a sample every 30 min, or stop feeds                                            |
| Any flow meter loses signal       | Feed stop (I-1, I-2)                                                                                                                          | Fix it. There is no safe way to run without one                                             |
| Caustic header lost or line plugs | Feed stop in about 6 s                                                                                                                        | Restore the header, then restart steps below                                                |
| Plant air or power lost           | All three valves close, P-401 stops                                                                                                           | Restart steps. On long outages, drain or flush the loop before it sets                      |
| Cooler skid faults                | Alarm only. The loop warms slowly, 53 min to 140 F at night on our estimate                                                                   | Check the skid. I-7 stops the feeds if it gets there                                        |
| P-403 stops                       | Feed stop in 3 s. Paste sits still                                                                                                            | Get it moving before it cools. Otherwise flush with hot dilute caustic, as the pilot had to |

##### Alarms

Feed stops and “acid still flowing after a stop” sound a horn at the truck rack. The rest wait for the operator. Full list in the workbook.

- **pH 8.6 or 9.4 for 5 min** (QC about 8.1 and 8.9, inside both customers). Check the acid number entry, then swap electrodes.

- **Electrodes differ by 0.3 for 10 min.** Clean the older one. The PLC cannot see the transmitter’s own diagnostics, so this comparison is the only electrode check it has.

- **Trim beyond ±2.5%.** An acid number or caustic strength entry is probably wrong.

- **Caustic 3% off set point for 30 s.** Check the header and heat trace before I-1 acts.

- **Temperature 135 F or 115 F; cooler skid fault; loop pressure 50 or 30 psig; P-403 power above 8.5 hp.**

- **Acid flow low for the pump speed.** Cold acid, or PSV-401 weeping.

##### Start and restart

1.  Clear the cause, reset, and confirm P-403 and M-404 are running on contact and power, with the loop at 115 to 135 F.

2.  If the loop is below pH 8.0 inline, keep acid locked out and run caustic by hand at about 60 lb/h until it holds between 8.5 and 9.5. After an I-1 trip that is under two minutes of flow.

3.  Press Start. Caustic and water open to night-rate flows. Once both have proved flow for 2 s, XV-401 opens and P-401 starts at 10 Hz. I-1 and I-2 arm when acid passes 200 lb/h.

4.  Hold the night rate until pH stays within 0.2 for 10 minutes, then release the ramp.

##### Electrode cleaning

Clean each electrode every 48 hours, A and B on alternate days, on day shift. Turn its switch to CLEAN, withdraw it, warm water, then 5% citric acid for 15 minutes, then a two-point check in **fresh, in-date buffers**. After 48 hours in paste the lab saw 0.05 pH of drift and a 46 s response; by 120 hours it was 0.24 and 110 s.

#### 6. I/O on PLC-4

| **Type**   | **Existing spare points**                                                            | **New card, slot 9**    | **Left** |
|------------|--------------------------------------------------------------------------------------|-------------------------|----------|
| Analog in  | FT-401, FT-402, FT-403, AT-404A, TT-404, PT-404                                      | AT-404B, JT-403, JT-404 | 1        |
| Analog out | SC-401, FCV-402                                                                      | FCV-403                 | 1        |
| Digital in | XV-401 open, XV-401 closed, VFD running, VFD fault, XA-405, HS-404A, HS-404B, HS-401 |                         | 1        |
| Relay out  | XV-401 solenoid, P-401 run, horn                                                     |                         | 2        |

The two electrodes are on different cards, so one card failure cannot take out both. All signals are plain 4–20 mA. HS-401, the local stop, is wired in series with the P-401 run and XV-401 outputs, so it works even if the PLC does not.

#### 7. What we are buying

| **Item** | **Use**                          | **Qty** | **Each, \$** | **Total, \$** | **Lead** | **Arrives** |
|----------|----------------------------------|---------|--------------|---------------|----------|-------------|
| 2        | FT-402 caustic meter, CM-15      | 1       | 7,980        | 7,980         | stock    | \-          |
| 3        | FT-401 acid meter, CM-25         | 1       | 9,640        | 9,640         | 6 wk     | Jun 5       |
| 5        | FT-403 water meter, 3/4 in       | 1       | 2,180        | 2,180         | stock    | \-          |
| 7        | AE/AT-404A, B retractable pH     | 2       | 5,870        | 11,740        | 4 wk     | May 22      |
| 9        | Spare electrodes                 | 2       | 485          | 970           | stock    | \-          |
| 12       | FCV-402, trim 0.63, fail closed  | 1       | 4,260        | 4,260         | 5 wk     | May 29      |
| 14       | FCV-403, trim 1.6, fail closed   | 1       | 3,450        | 3,450         | 5 wk     | May 29      |
| 16       | XV-401 acid shutoff, fail closed | 1       | 3,240        | 3,240         | 3 wk     | May 15      |
| 18       | PT-404 pressure                  | 1       | 1,690        | 1,690         | 3 wk     | May 15      |
| 19       | TT-404 temperature               | 1       | 690          | 690           | stock    | \-          |
| 20       | JT-403, JT-404 motor power       | 2       | 860          | 1,720         | 2 wk     | May 8       |
| 21       | Heat trace, CA-4021              | 1       | 1,150        | 1,150         | 2 wk     | May 8       |
| 24       | PLC card, 4 AI / 2 AO            | 1       | 2,150        | 2,150         | 2 wk     | May 8       |
|          | Goods                            |         |              | 50,860.00     |          |             |
|          | Freight, 2.5%                    |         |              | 1,271.50      |          |             |
|          | **Order total**                  |         |              | **52,131.50** |          |             |
|          | Left in AFE 26-014               |         |              | 3,868.50      |          |             |

The 3 hp VFD, hand switches, horn and sample valve come from stores; wire and fittings from the installation bucket. Reasons for each item left off are on the Purchase sheet. I suggest holding the balance for a speed switch or start-up surprises. The quote charges 25% on returns.

#### 8. Checks before and during start-up

- **Before ordering:** Gulf Crescent confirms the CM-25 pressure drop at 1,430 cP and the fail-closed action on items 14 and 16.

- **Before first acid, coupling test:** read JT-403 with the P-403 coupling apart, then running on paste. Set I-5 halfway between. Expected pumping load is under 1 hp on a 10 hp motor, so the gap may be small. Under 0.5 hp, fit a speed switch on the spare input. Do the same for M-404.

- **Before first acid, loop rating:** Igor confirms the loop piping and equipment are good for at least 60 psig. No rating is in the folder.

- **On water:** tune the three flow loops. Zero the Coriolis meters full and still, at operating temperature. Test every trip, including pulling each meter’s signal wire.

- **On paste, each rate:** with AIC-404 in manual, raise the ratio 0.3% and wait two turnovers. Expect about 1 pH. Scale the gain by expected over actual.

- **First week:** ten pairs of inline and QC pH. Regina also runs viscosity at 75 F before the first Delta truck: their limit is 1,500 cP and all our paste data are at 125 F. One chloride check, too, since receiving QC does not report it.

#### 9. Main assumptions

The full list of 15 is in the workbook, with who closes each.

- N-400 inline pH reads as far above QC as the pilot did.

- Injection pressure never exceeds 45 psig, as the equipment list says.

- K-2 pulls the header down over about 10 seconds. By day that gives a pH bump of up to about 0.5 for a few minutes.

- Acid stays above 70 F at P-401, the coldest point in the lab viscosity data. Discharge would then be about 88 psig, close to the weep point. Colder than that, run the night rate.

- QC keeps pulling T-410 every four hours.

## N-400\_Engineering\_Workbook.xlsx

[Open the file](output/N-400_Engineering_Workbook.xlsx) · Excel workbook, 324 KB

**Sheet: Read\_Me**

| N-400 LAS-40 neutralizer: engineering workbook |   |
|---|---|
| Supports the design report and P&amp;ID N-400-PI-01. AFE 26-014. For approval April 17, 2026. |   |
| Sheet | What is on it |
| Basis | Rates, ratios, flows, pump speed, acid blend calculator, raw material range |
| Loop | Hold-up, residence time, nozzle choice |
| pH | Caustic window, loop gain, inline against QC pH, set point |
| Meters | Acid, caustic and water meters, acid line pressure, orifice check |
| Valves | FCV-402 and FCV-403 sizing, trim valve question |
| Tuning | Starting tuning for both rates, and why the pilot numbers do not carry over |
| pH\_Response | Live two-hour response at both rates |
| Pilot\_Check | Model against the PP2-06 bump tests |
| Upsets | Trip timing |
| Active | Active from flow, density and NIR |
| Instruments | Instrument list |
| Loop\_Settings | What to enter in PLC-4 |
| Alarms\_Trips | Alarm and trip table |
| IO | Point assignments |
| Purchase | Order list, freight, AFE, dates |
| Assumptions | What was assumed and who closes it |
| Headline | Value (live) |
| Order total, USD | 52131.5 |
| Left in AFE 26-014, USD | 3868.5 |
| Days to spare on the last delivery | 7 |
| Inline pH set point | 9 |
| QC pH it gives | 8.5189 |
| Caustic half window, % | 0.1958 |
| Residence day / night, min | 15.1 / 37.7 |
| P-401 discharge, 76 F acid, psig | 80.6343 |
| FCV-402 travel day / K-2 charging / night, % | 53 / 63 / 21 |
| Colors: blue on cream = input or data copied from the folder. Green = result carried forward. No macros, no links to other files. |   |
| pH\_Response is a simplified mixed-loop model. A finer plug-flow model with valve steps and noise was run outside this file and gave the same picture. |   |

**Sheet: Basis**

| Design basis and material balance |   |   |   |   |
|---|---|---|---|---|
| Blue on cream = input. Black = formula. Change an input and every sheet follows. |   |   |   |   |
| Input | Unit | Day | Night | Source |
| Product rate, LAS-40 | lb/h | 6000 | 2400 | D. Shaw memo 04/13/2026 |
| Acid number of acid in T-401 | mg KOH/g | 185.2 | 185.2 | Lot L-2601. Operator enters the tested T-401 value (blend calculator below) |
| Acid active | wt% | 96.5 | 96.5 | Lot L-2601, Acid\_Lots |
| Caustic strength | wt% NaOH | 50 | 50 | Receiving QC range 49.2 to 50.6 |
| Target active in product | wt% | 40 | 40 | Centre of Magnolia 39.0-41.0, inside Delta 39.0-42.0 |
| MW NaLAS / MW acid | - | 1.0688 | 1.0688 | 342 per customer specs; 320 fits the PR-26-03 balance |
| Acid density | lb/gal | 8.7622 | 8.7622 | SG 1.05 at 80 F, Acid\_Viscosity |
| Caustic density | lb/gal | 12.7011 | 12.7011 | 1.522 g/mL at 80 F, Caustic\_Props |
| Water density | lb/gal | 8.33 | 8.33 | Near 75 F |
| Product density in loop | lb/gal | 8.6 | 8.6 | At 125 F, PR-26-03 section 3 |
| Ratios the PLC calculates |   |   |   |   |
| Caustic ratio, lb 50% caustic per lb acid | lb/lb | 0.2641 | 0.2641 | Acid number / 56.1 = meq/g. To QC pH 8.5. This is FFIC-402 ratio before pH trim |
| Acid per lb product | lb/lb | 0.3878 | 0.3878 | Sets FIC-401 from the product rate the operator picks |
| Water ratio, lb water per lb acid | lb/lb | 1.3143 | 1.3143 | Remainder. FFIC-403 ratio |
| Stream flows |   |   |   |   |
| Acid | lb/h | 2327.06 | 930.824 | PR-26-03: 38.78 lb per 100 lb |
| 50% caustic | lb/h | 614.576 | 245.831 | PR-26-03: 10.24 lb per 100 lb |
| Process water | lb/h | 3058.36 | 1223.35 | PR-26-03: 50.98 lb per 100 lb |
| Acid | gpm | 4.4263 | 1.7705 |   |
| 50% caustic | gpm | 0.8065 | 0.3226 |   |
| Process water | gpm | 6.1192 | 2.4477 |   |
| Product displaced to T-410 | gpm | 11.6279 | 4.6512 |   |
| Check: caustic per 100 lb product against the pilot 10.24 | lb | 0.0029 | 0.0029 | Should be near zero |
| Acid pump P-401 on the stores VFD |   |   |   |   |
| Pump displacement | gpm/Hz | 0.162 | 0.162 | Equipment list, at 900 cP |
| Speed needed | Hz | 27.3228 | 10.9291 | Minimum 10 Hz with the gearmotor. Both rates fit |
| Speed clamps in the PLC, low / high | Hz | 10 | 30 | Low = gearmotor limit. High keeps P-401 discharge below the PSV-401 weep point (see Meters) |
| Product rate at the clamps, low / high | lb/h | 2195.96 | 6587.89 | N-400 cannot be run continuously below the low figure |
| T-401 blend calculator (use before every acid unload) |   |   |   |   |
|   | Unit | Heel in T-401 | New lot | Note |
| Quantity | gal | 3000 | 4500 | Example figures. Heel from LT-401, new lot from the bill of lading |
| Acid number | mg KOH/g | 185.2 | 188.1 | Example: L-2601 heel, L-2612 in. Heel = last entered value; new lot from R. Tesfaye before unloading |
| Enter this acid number on the HMI | mg KOH/g | 186.94 |   | Enter it once the unload is finished. The pH trim covers the change while the tank mixes |
| How far the raw materials move |   |   |   |   |
| Receiving QC, Oct 2025 to Mar 2026 | Unit | Low | High | Note |
| Acid number | mg KOH/g | 182.1 | 188.1 | 16 lots, L-2588 to L-2616 |
| Caustic demand against the basis | % | -1.6739 | 1.5659 |   |
| Caustic strength | wt% | 49.2 | 50.6 | 9 loads |
| Caustic demand against the basis | % | -1.1858 | 1.626 | High strength needs less |
| Both together, plus 0.35% for meters | % | -3.2096 | 3.5419 | This sizes the pH trim authority: set at +/-4% |

**Sheet: Loop**

| Loop hold-up, residence time and where each nozzle sits |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From the as-built takeoff (I. Bradley 03/30/2026). Bypass S-12 is drained and product line S-11 is outside the loop, so neither counts. |   |   |   |   |   |   |   |
| Pipe ID, 4 in sch 10S | 4.26 | in |   |   |   |   |   |
| Hold-up per foot | 0.7404 | gal/ft |   |   |   |   |   |
| Recirculation, P-403 | 180 | gpm |   |   |   |   |   |
| Velocity | 4.0518 | ft/s |   |   |   |   |   |
| Item | From / to | Length, ft | Body, gal | Hold-up, gal | Seconds in item | Seconds after M-404 | Note |
| S-1 | P-403 to J-1 | 9 |   | 6.6638 | 2.2213 |   |   |
| S-2 | J-1 to M-404 | 4 |   | 2.9617 | 0.9872 |   |   |
| M-404 | Mixer body |   | 2.5 | 2.5 | 0.8333 |   |   |
| S-3 | M-404 to AN-1 | 3 |   | 2.2213 | 0.7404 | 0.7404 | End of S-3 = AN-1 |
| S-4 | AN-1 to AN-2 | 25 |   | 18.5105 | 6.1702 | 6.9106 | End of S-4 = AN-2 |
| S-5 | AN-2 to E-405 | 8 |   | 5.9233 | 1.9744 | 8.885 |   |
| E-405 | Cooler tubes |   | 38 | 38 | 12.6667 | 21.5517 |   |
| S-6 | E-405 to AN-3 | 6 |   | 4.4425 | 1.4808 | 23.0325 | End of S-6 = AN-3 |
| S-7 | AN-3 to V-406 | 12 |   | 8.885 | 2.9617 | 25.9942 |   |
| V-406 | Deaeration pot, full |   | 60 | 60 | 20 | 45.9942 |   |
| S-8 | V-406 to AN-4 | 18 |   | 13.3275 | 4.4425 | 50.4367 | End of S-8 = AN-4 |
| S-9 | AN-4 to J-2 | 4 |   | 2.9617 | 0.9872 | 51.4239 |   |
| S-10 | J-2 to P-403 | 8 |   | 5.9233 | 1.9744 | 53.3984 |   |
| P-403 | Pump body |   | 3 | 3 | 1 | 54.3984 |   |
| Total in circulation |   | 97 | 103.5 | 175.321 | 58.4402 |   | F24 = one trip round the loop, s |
| Quantity | Unit | Day | Night | Note |   |   |   |
| Residence time, hold-up / product flow | min | 15.0776 | 37.6939 | Time constant of the pH |   |   |   |
| Recirculation to product ratio | - | 15.48 | 38.7 | PR-26-03 says about 15:1 by day |   |   |   |
| Acid held in the loop | lb | 584.774 | 584.774 |   |   |   |   |
| Nozzle | Verdict | s after M-404 | s after J-1 | Pilot pH scatter |   |   | Why |
| AN-1 | No | 0.7404 | 2.561 | 0.8 s: 0.92 |   |   | Streaks of unreacted acid. Reading means nothing |
| AN-2 | USE | 6.9106 | 8.7311 | 4.2 s: 0.06, 9.0 s: 0.05 |   |   | Mixed, still warm (before the cooler), shortest delay |
| AN-3 | No | 23.0325 | 24.8531 | 9 s: 0.05 |   |   | Just past the cooler. Cold wall skins the electrode (PR-26-03 section 5) |
| AN-4 | No | 50.4367 | 52.2573 | 9 s: 0.05 |   |   | Past the cooler and V-406. Delay is too long for a trip |
| Pilot scatter table read at time after the mixer outlet. At AN-2 the paste is past the 4.2 s point where scatter settles. |   |   |   |   |   |   |   |

**Sheet: pH**

| pH window, loop gain and inline set point |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Titration data from FR-118. Excess = caustic added against the amount that gives QC pH 8.5. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot L-2601 |   |   | Lot L-2607 |   |   | Lot L-2612 |   |   |   |   |   |   |   |
| mL 1.000 N | QC pH | Excess, % | mL 1.000 N | QC pH | Excess, % | mL 1.000 N | QC pH | Excess, % | 1. Caustic window, % of caustic | L-2601 | L-2607 | L-2612 |   |
| 0 | 0.9 | -100 | 0 | 0.9 | -100 | 0 | 0.89 | -100 | 4.5 | -0.5675 | -0.5503 | -0.6165 |   |
| 20 | 0.96 | -84.3945 | 20 | 0.97 | -84.1941 | 20 | 0.96 | -84.6264 | 7 | -0.4135 | -0.3858 | -0.4585 |   |
| 40 | 1.08 | -68.789 | 40 | 1.06 | -68.3882 | 40 | 1.06 | -69.2528 | 7.5 | -0.3442 | -0.3215 | -0.3841 |   |
| 60 | 1.16 | -53.1835 | 60 | 1.18 | -52.5823 | 60 | 1.17 | -53.8792 | 8 | -0.2107 | -0.1936 | -0.2365 |   |
| 80 | 1.33 | -37.578 | 80 | 1.33 | -36.7764 | 80 | 1.32 | -38.5056 | 8.5 | 0 | 0 | -0 |   |
| 100 | 1.56 | -21.9725 | 100 | 1.58 | -20.9705 | 100 | 1.53 | -23.132 | 9 | 0.181 | 0.177 | 0.2137 |   |
| 120 | 2.12 | -6.367 | 120 | 2.22 | -5.1646 | 120 | 2.02 | -7.7584 | 9.5 | 0.3077 | 0.2936 | 0.3492 |   |
| 122.15 | 2.26 | -4.6895 | 120.53 | 2.27 | -4.7457 | 124.1 | 2.3 | -4.6068 | 10 | 0.4217 | 0.4054 | 0.4696 |   |
| 124.16 | 2.48 | -3.1211 | 122.54 | 2.46 | -3.1572 | 126.1 | 2.49 | -3.0694 | Both-customer window 8.0 to 9.0, half width, % | 0.1958 | 0.1853 | 0.2251 |   |
| 125.16 | 2.64 | -2.3408 | 123.54 | 2.62 | -2.3669 | 127.09 | 2.64 | -2.3084 | Gain, pH per % caustic, QC 8.0 to 9.0 | 2.553 | 2.6983 | 2.2211 |   |
| 126.15 | 2.86 | -1.5684 | 124.53 | 2.87 | -1.5845 | 128.1 | 2.92 | -1.532 | Gain, pH per % caustic, QC 9.0 to 9.5 (steepest above) | 3.9464 | 4.2892 | 3.6896 |   |
| 126.66 | 3.1 | -1.1704 | 125.03 | 3.07 | -1.1894 | 128.6 | 3.13 | -1.1477 | Gain, pH per % caustic, QC 4.5 to 7.0 (cliff below) | 16.238 | 15.1918 | 15.8287 |   |
| 126.95 | 3.29 | -0.9441 | 125.34 | 3.26 | -0.9444 | 128.89 | 3.35 | -0.9248 |   |   |   |   |   |
| 127.03 | 3.34 | -0.8817 | 125.41 | 3.31 | -0.8891 | 128.98 | 3.45 | -0.8556 | 2. What a caustic error does, starting at QC 8.5 | QC pH low | QC pH high |   |   |
| 127.11 | 3.45 | -0.8193 | 125.49 | 3.39 | -0.8259 | 129.05 | 3.56 | -0.8018 | 0.1 | 8.2744 | 8.7563 |   |   |
| 127.19 | 3.55 | -0.7569 | 125.57 | 3.51 | -0.7626 | 129.14 | 3.76 | -0.7326 | 0.25 | 7.8988 | 9.237 |   |   |
| 127.28 | 3.73 | -0.6866 | 125.65 | 3.61 | -0.6994 | 129.21 | 3.95 | -0.6788 | 0.27 | 7.8248 | 9.3281 |   |   |
| 127.35 | 3.94 | -0.632 | 125.73 | 3.78 | -0.6362 | 129.29 | 4.48 | -0.6173 | 0.5 | 6.0297 | 10.238 |   |   |
| 127.43 | 4.45 | -0.5696 | 125.81 | 4.08 | -0.573 | 129.37 | 5.96 | -0.5558 | 1 | 3.2431 | 10.8741 |   |   |
| 127.51 | 5.94 | -0.5072 | 125.9 | 5.4 | -0.5018 | 129.45 | 6.7 | -0.4943 | Before the pH trim acts. The window is so narrow that flow ratio alone cannot hold it, and pH trim alone cannot follow a rate change. N-400 needs both. |   |   |   |   |
| 127.59 | 6.72 | -0.4448 | 125.98 | 6.44 | -0.4386 | 129.54 | 7.28 | -0.4251 |   |   |   |   |   |
| 127.67 | 7.28 | -0.3823 | 126.06 | 7.11 | -0.3754 | 129.62 | 7.61 | -0.3636 |   |   |   |   |   |
| 127.75 | 7.64 | -0.3199 | 126.13 | 7.51 | -0.3201 | 129.69 | 7.79 | -0.3098 | 3. Inline reading against QC pH | Value |   |   |   |
| 127.84 | 7.9 | -0.2497 | 126.21 | 7.8 | -0.2568 | 129.78 | 7.99 | -0.2407 | Offset, pairs before Feb 16 (electrode out of standard) | 0.8482 |   |   |   |
| 127.92 | 8.06 | -0.1873 | 126.29 | 8 | -0.1936 | 129.85 | 8.12 | -0.1868 | Same, corrected with the Feb 16 buffer check | 0.4923 |   |   |   |
| 127.99 | 8.2 | -0.1326 | 126.37 | 8.18 | -0.1304 | 129.93 | 8.24 | -0.1254 | Offset, pairs after Feb 16 (used) | 0.4828 |   |   |   |
| 128.08 | 8.36 | -0.0624 | 126.46 | 8.35 | -0.0593 | 130.01 | 8.38 | -0.0639 | Slope, inline per QC pH, after Feb 16 | 0.9312 |   |   |   |
| 128.15 | 8.48 | -0.0078 | 126.54 | 8.51 | 0.004 | 130.1 | 8.51 | 0.0053 | Intercept | 1.0676 |   |   |   |
| 128.23 | 8.64 | 0.0546 | 126.62 | 8.67 | 0.0672 | 130.18 | 8.64 | 0.0668 | Inline reading that gives QC 8.5 | 8.9824 |   |   |   |
| 128.32 | 8.82 | 0.1248 | 126.7 | 8.84 | 0.1304 | 130.25 | 8.76 | 0.1206 | Inline set point AIC-404 (rounded) | 9 |   |   |   |
| 128.4 | 9.02 | 0.1873 | 126.77 | 9.03 | 0.1857 | 130.34 | 8.93 | 0.1898 | QC pH expected at that set point | 8.5189 |   |   |   |
| 128.47 | 9.2 | 0.2419 | 126.86 | 9.32 | 0.2568 | 130.42 | 9.11 | 0.2513 | Inline at QC 8.0 (Delta low limit) | 8.5168 |   |   |   |
| 128.56 | 9.52 | 0.3121 | 126.94 | 9.63 | 0.3201 | 130.5 | 9.34 | 0.3128 | Inline at QC 9.0 (Magnolia high limit) | 9.448 |   |   |   |
| 128.64 | 9.81 | 0.3745 | 127.02 | 9.93 | 0.3833 | 130.58 | 9.61 | 0.3743 | QC pH if AIC-404 were set at 8.5 inline (December concept) | 7.9819 |   |   |   |
| 128.71 | 10.03 | 0.4292 | 127.1 | 10.13 | 0.4465 | 130.65 | 9.85 | 0.4281 | Using all pairs uncorrected would give a set point of | 9.0944 |   |   |   |
| 128.79 | 10.22 | 0.4916 | 127.17 | 10.29 | 0.5018 | 130.74 | 10.1 | 0.4973 |   |   |   |   |   |
| 128.88 | 10.37 | 0.5618 | 127.26 | 10.41 | 0.573 | 130.82 | 10.25 | 0.5588 |   |   |   |   |   |
| 128.96 | 10.49 | 0.6242 | 127.33 | 10.52 | 0.6283 | 130.9 | 10.4 | 0.6203 |   |   |   |   |   |
| 129.04 | 10.58 | 0.6866 | 127.42 | 10.61 | 0.6994 | 130.97 | 10.48 | 0.6741 | Pulled | Inline AI-108 | QC pH | Offset | Inline corrected |
| 129.12 | 10.65 | 0.7491 | 127.49 | 10.67 | 0.7547 | 131.06 | 10.6 | 0.7433 | 2026-02-10 10:30 | 8.9 | 8.01 | 0.89 | 8.5449 |
| 129.45 | 10.88 | 1.0066 | 127.83 | 10.91 | 1.0234 | 131.4 | 10.83 | 1.0046 | 2026-02-10 11:10 | 8.9 | 8.02 | 0.88 | 8.5449 |
| 130.16 | 11.17 | 1.5605 | 128.54 | 11.17 | 1.5845 | 132.09 | 11.14 | 1.535 | 2026-02-10 11:50 | 8.87 | 7.98 | 0.89 | 8.515 |
| 131.15 | 11.4 | 2.333 | 129.54 | 11.4 | 2.3748 | 133.1 | 11.38 | 2.3114 | 2026-02-10 12:30 | 8.89 | 8.03 | 0.86 | 8.5349 |
|   |   |   |   |   |   |   |   |   | 2026-02-11 10:00 | 9.4 | 8.61 | 0.79 | 9.0432 |
| 128.16 | mL at 8.5 |   | 126.535 | mL at 8.5 |   | 130.093 | mL at 8.5 |   | 2026-02-11 10:40 | 9.38 | 8.53 | 0.85 | 9.0233 |
|   |   |   |   |   |   |   |   |   | 2026-02-11 11:20 | 9.4 | 8.56 | 0.84 | 9.0432 |
|   |   |   |   |   |   |   |   |   | 2026-02-11 12:00 | 9.42 | 8.55 | 0.87 | 9.0631 |
|   |   |   |   |   |   |   |   |   | 2026-02-12 10:15 | 9.08 | 8.31 | 0.77 | 8.7243 |
|   |   |   |   |   |   |   |   |   | 2026-02-12 10:55 | 9.08 | 8.19 | 0.89 | 8.7243 |
|   |   |   |   |   |   |   |   |   | 2026-02-12 11:35 | 9.11 | 8.31 | 0.8 | 8.7542 |
|   |   |   |   |   |   |   |   |   | 2026-02-17 09:50 | 9.01 | 8.55 | 0.46 | 9.01 |
|   |   |   |   |   |   |   |   |   | 2026-02-17 10:30 | 9.04 | 8.58 | 0.46 | 9.04 |
|   |   |   |   |   |   |   |   |   | 2026-02-17 11:10 | 8.98 | 8.52 | 0.46 | 8.98 |
|   |   |   |   |   |   |   |   |   | 2026-02-17 11:50 | 9.03 | 8.51 | 0.52 | 9.03 |
|   |   |   |   |   |   |   |   |   | 2026-02-18 10:20 | 8.6 | 8.11 | 0.49 | 8.6 |
|   |   |   |   |   |   |   |   |   | 2026-02-18 11:00 | 8.61 | 8.05 | 0.56 | 8.61 |

… (19 more rows in the original file)

**Sheet: Meters**

| Flow meter sizing and acid line pressure |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Quote Q26-1187 tables 1 and 2. Acid is checked at the coldest logged 76 F, caustic at 80 F header temperature. |   |   |   |   |   |   |
| Acid viscosity data (lot L-2601) |   |   |   |   |   |   |
| Temperature, F |   | Viscosity, cP | ln(cP) |   |   |   |
| 70 |   | 1780 | 7.4844 |   |   |   |
| 75 |   | 1480 | 7.2998 |   |   |   |
| 80 |   | 1240 | 7.1229 |   |   |   |
| 85 |   | 1040 | 6.947 |   |   |   |
| 90 |   | 880 | 6.7799 |   |   |   |
| 95 |   | 745 | 6.6134 |   |   |   |
| 100 |   | 640 | 6.4615 |   |   |   |
| 110 |   | 470 | 6.1527 |   |   |   |
| 120 |   | 350 | 5.8579 |   |   |   |
| Acid meter FT-401 and line AC-4011 |   |   |   |   |   |   |
| Case | Unit | Day, 76 F | Day, 93 F | Night, 76 F | Clamp 30 Hz, 76 F | Note |
| Acid temperature at P-401 | F | 76 | 93 | 76 | 76 | Winter log, I. Bradley: 76 coldest, 93 best |
| Acid flow | lb/h | 2327.06 | 2327.06 | 930.824 | 2555.07 |   |
| Viscosity | cP | 1428.54 | 796.318 | 1428.54 | 1428.54 | Log interpolation of the lab table |
| Pipe ID, 1-1/2 in sch 40 | in | 1.61 | 1.61 | 1.61 | 1.61 |   |
| Velocity | ft/s | 0.6967 | 0.6967 | 0.2787 | 0.765 |   |
| Reynolds number in a 1 in orifice (1.049 in) | - | 9.808 | 17.5949 | 3.9232 | 10.769 | Item 6 needs 10,000. The orifice in the December concept cannot work on this acid |
| Line loss, 75 ft, laminar | psi | 19.2366 | 10.7231 | 7.6947 | 21.1215 | dP/100 ft = 0.0668 x cP x ft/s / in^2 |
| Quill loss | psi | 5 | 5 | 0.8 | 6.0278 | 5 psi at full rate, Feed\_Lines |
| Injection pressure, maximum | psig | 45 | 45 | 45 | 45 | PCV-407 remark |
| CM-15 (1/2 in) loss | psi | 142.47 | 79.4178 | 56.9882 | 156.43 | Table 2 is laminar at this viscosity: psi goes with cP x lb/h / SG |
| CM-25 (1 in) loss | psi | 11.3976 | 6.3534 | 4.5591 | 12.5144 |   |
| P-401 discharge with CM-15 | psig | 211.707 | 140.141 | 110.483 | 228.579 | Lifts PSV-401 (100 psig) even on warm acid |
| P-401 discharge with CM-25 | psig | 80.6343 | 67.0766 | 58.0537 | 84.6637 | Must stay below 90. PSV-401 weeps from about 92 |
| CM-25 error | % of rate | 0.1031 | 0.1031 | 0.2578 | 0.1 | Zero stability 2.40 lb/h |
| Discharge at 70 F acid, day rate, CM-25 | psig | 88.171 |   |   |   | Coldest point in the lab data. Still under the weep point |
| Caustic meter FT-402, line CA-4021 |   |   |   |   |   |   |
| Case | Unit | Day | Night |   |   | Note |
| Caustic flow | lb/h | 614.576 | 245.831 |   |   |   |
| Caustic viscosity at 80 F | cP | 52 | 52 |   |   | Caustic\_Props. 74 cP at 70 F, solids below about 60 F |
| CM-08 (1/4 in) loss | psi | 8.6089 | 3.4436 |   |   | Table 2, laminar, corrected to SG 1.522 |
| CM-15 (1/2 in) loss | psi | 0.9449 | 0.378 |   |   |   |
| CM-08 error | % of rate | 0.1 | 0.1 |   |   |   |
| CM-15 error | % of rate | 0.1 | 0.2441 |   |   | Steady part of this is removed by the pH trim |
| Magmeter (item 4) error | % of rate | 0.5 | 0.5 |   |   | About 2.5 times the both-customer half window (pH sheet). Also reads volume, so strength changes count nearly double |
| Choice: CM-15. CM-08 is more accurate at night but takes most of the pressure left when K-2 charges (see Valves). CM-15 is in stock. |   |   |   |   |   |   |
| Water meter FT-403, line WA-4031 |   |   |   |   |   |   |
| Case | Unit | Day | Night |   |   | Note |
| Water flow | gpm | 6.1192 | 2.4477 |   |   |   |
| Velocity in 3/4 in magmeter | ft/s | 4.4384 | 1.7754 |   |   | Good for a magmeter at both rates |
| Error, item 5 | % of rate | 0.5 | 0.5 |   |   | Worth only 0.1 wt% active (see Active) |

**Sheet: Valves**

| Control valve sizing |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| IEC 60534-2-1 liquid sizing with the low-Reynolds correction. Item 12 trims: FL 0.90, Fd 0.09. |   |   |   |   |   |   |   |
| FCV-402, 50% caustic, item 12 (1/2 in globe) |   |   |   |   |   |   |   |
| Case | Unit | Day, K-2 charging | Day, worst demand | Day, normal | Night, normal | Night, highest dP | Note |
| Header pressure | psig | 66 | 66 | 72 | 72 | 72 | 72 normal, 66 while K-2 charges (I. Bradley) |
| Pressure at J-1 | psig | 45 | 45 | 45 | 45 | 40 | 45 max, 40 least |
| Caustic flow | lb/h | 614.576 | 659.723 | 614.576 | 245.831 | 245.831 | Worst demand = strongest acid, weakest caustic, trim at +4% |
| Caustic flow | gpm | 0.8065 | 0.8657 | 0.8065 | 0.3226 | 0.3226 |   |
| Line loss, 30 ft of 1/2 in sch 80, laminar | psi | 3.8581 | 4.1415 | 3.8581 | 1.5432 | 1.5432 |   |
| Meter loss, CM-15 | psi | 0.9449 | 1.0143 | 0.9449 | 0.378 | 0.378 |   |
| Quill and check valve | psi | 3 | 3.457 | 3 | 0.48 | 0.48 | 3 psi at full rate |
| Left for the valve | psi | 13.197 | 12.3872 | 19.197 | 24.5988 | 29.5988 |   |
| Cv with no viscosity correction | - | 0.2739 | 0.3035 | 0.2271 | 0.0802 | 0.0731 | 0.27 by day: this is the number in the December concept |
| Cv, pass 1 with viscosity factor FR | - | 0.4023 | 0.4416 | 0.3352 | 0.1358 | 0.1242 | Repeated until it settles |
| Cv, pass 2 with viscosity factor FR | - | 0.3981 | 0.4372 | 0.3318 | 0.1331 | 0.1218 |   |
| Cv, pass 3 with viscosity factor FR | - | 0.3982 | 0.4374 | 0.3318 | 0.1332 | 0.1219 |   |
| Cv, pass 4 with viscosity factor FR | - | 0.3982 | 0.4373 | 0.3318 | 0.1332 | 0.1219 |   |
| Cv, pass 5 with viscosity factor FR | - | 0.3982 | 0.4373 | 0.3318 | 0.1332 | 0.1219 |   |
| Cv required | - | 0.3982 | 0.4373 | 0.3318 | 0.1332 | 0.1219 | 50% caustic is thick enough to cost about a third of the valve capacity |
| Viscosity factor FR | - | 0.6877 | 0.6938 | 0.6843 | 0.6024 | 0.6003 |   |
| Travel, 0.40 trim (December concept) | % | 99.5553 | 109.337 | 82.9604 | 33.2985 | 30.4648 | At or past full open when K-2 charges: pH would be lost every couple of hours |
| Travel, 0.63 trim (SELECTED) | % | 63.2097 | 69.4204 | 52.6733 | 21.1419 | 19.3427 | Linear trim, 50:1 |
| Travel, 1.0 trim | % | 39.8221 | 43.7348 | 33.1842 | 13.3194 | 12.1859 | Works, but coarser at night |
| One positioner step (0.25% travel) as flow | % of flow | 0.3955 | 0.3601 | 0.4746 | 1.1825 | 1.2925 | Flow loop steps between two positions; the loop volume averages it, see below |
| With CM-08 instead: left for the valve | psi | 5.533 | 4.1602 | 11.533 | 21.5332 | 26.5332 | Quarter-inch meter starves the valve |
| With CM-08: Cv required, FR as above | - | 0.615 | 0.7547 | 0.4281 | 0.1424 | 0.1287 |   |
| Why no micro-flow trim valve (item 13, \$3,980) |   |   |   |   |   |   |   |
| Period of the step-to-step hunting, assumed long | s | 60 | 60 | 60 | 60 | 60 | Dynamic model showed under 60 s |
| Ripple left in the loop, +/- % caustic | % | 0.0033 | 0.003 | 0.0039 | 0.0039 | 0.0043 | Half a step for a quarter period, spread over the hold-up |
| Ripple as pH | +/- pH | 0.0129 | 0.0118 | 0.0155 | 0.0155 | 0.0169 | Below what an electrode can see. A second valve would also need a fourth analog output |
| FCV-403, process water, item 14 (3/4 in globe) |   |   |   |   |   |   |   |
| Case | Unit | Day | Night |   |   |   | Note |
| Supply from P-408 | psig | 85 | 85 |   |   |   |   |
| Pressure at J-1 | psig | 45 | 45 |   |   |   |   |
| Water flow | gpm | 6.1192 | 2.4477 |   |   |   |   |
| Line loss, 55 ft of 1 in sch 40 | psi | 0.6531 | 0.1045 |   |   |   | Darcy, f = 0.03 |
| Check valve | psi | 1 | 0.16 |   |   |   |   |
| Left for the valve | psi | 38.3469 | 39.7355 |   |   |   |   |
| Cv required | - | 0.9882 | 0.3883 |   |   |   |   |
| Travel, 1.6 trim (SELECTED), taken as linear | % | 61.7601 | 24.2685 |   |   |   | 1.0 trim would be full open by day; 2.5 would sit low at night. Confirm trim characteristic with Gulf Crescent |
| Both valves fail closed on loss of air or signal. Loss of caustic then trips the acid (I-1); a caustic valve that failed open would push header caustic into T-410 unattended. |   |   |   |   |   |   |   |

**Sheet: Tuning**

| Starting tuning for both rates |   |   |   |   |
|---|---|---|---|---|
| PI only, no derivative. Lambda method. pH loop acts on the caustic ratio, so its gain is in % ratio trim per pH. |   |   |   |   |
| AIC-404, pH trim of the caustic ratio |   |   |   |   |
| Quantity | Unit | Day | Night | Note |
| Process gain used | inline pH / % caustic | 3.9939 | 3.9939 | Steepest slope between QC 9.0 and 9.5 across the three lots, times inline slope |
| Loop time constant | min | 15.0776 | 37.6939 | Residence time, Loop sheet |
| Delay: J-1 to AN-2 | s | 8.7311 | 8.7311 | Loop sheet |
| Delay: electrode after 48 h in paste | s | 19.9739 | 19.9739 | T90 46 s, Electrode\_Response |
| Delay: caustic flow loop and scan | s | 6 | 6 | Allowance |
| Total effective delay | min | 0.5784 | 0.5784 |   |
| Closed-loop time wanted (lambda) | min | 2 | 2 | About 3.5 times the delay. Leaves room for the cliff below QC 7.5 |
| Gain, calculated | % ratio / pH | 1.4641 | 3.6603 | tau / (K x (lambda + delay)) |
| Reset, calculated | min/repeat | 10.3137 | 10.3137 | 4 x (lambda + delay) |
| Gain, START HERE | % ratio / pH | 1.5 | 3.75 | PLC schedules it: gain = 1.5 x 6,000 / product rate, rate held between 2,200 and 6,600 |
| Reset, START HERE | min/repeat | 10 | 10 | Same at both rates |
| Gain in PLC percent units | % out / % span | 1.875 | 4.6875 | Output 0-100% = trim -4% to +4%. Input 4-20 mA = pH 2 to 12 |
| Margin check on the cliff: gain x slope x delay / time constant | - (limit 1.57) | 0.8701 | 0.8701 | Average slope QC 4.5 to 7. At the single steepest step it reaches about 1.3, so the loop recovers instead of cycling |
| Why the pilot numbers do not carry over (1.0% per pH, 4.0 min) |   |   |   |   |
| Pilot: 1.0% of SC-102 speed | lb/h caustic | 0.2 |   | 0 to 100% = 0 to 20.0 lb/h |
| Pilot caustic flow at 90 lb/h | lb/h | 9.22 |   | Historian PP2-04 |
| Pilot gain in common units | % caustic / pH | 2.1692 |   | One percent of pilot pump speed was over 2% of the caustic |
| Same "1.0%" on a +/-10% trim (December concept) | % caustic / pH | 0.2 |   | One percent of a 20% wide output |
| Times weaker than the pilot actually ran | - | 10.846 |   |   |
| Pilot delay in sample tubing | s | 54.0432 |   | 9 ft of 0.18 in bore at 50 mL/min. N-400 has no slipstream |
| Pilot residence time at 90 lb/h | min | 10.32 |   | N-400 is 15 and 38 min |
| Flow loops |   |   |   |   |
| Quantity | Unit | Day | Night | Note |
| FIC-401 acid: process gain | %PV / %out | 1.7034 | 1.7034 | PV span 0-3,000 lb/h, output 0-100% = 0-60 Hz |
| FFIC-402 caustic: local valve gain | %PV / %out | 1.1382 | 1.373 | PV span 0-800 lb/h. Allows for pressure moving from the valve to the line |
| FFIC-403 water: local valve gain | %PV / %out | 1.238 | 1.2602 | PV span 0-4,000 lb/h |
| Lag and delay, all three | s | 2 | 1 | C = lag, D = delay. Meter damping 1 s or less, PID scan 0.25 s |
| Closed-loop time wanted | s | 3 | 3 |   |
| FIC-401 gain, calculated | % out / % PV | 0.2935 | 0.2935 | Reset = the lag, 2 s |
| FFIC-402 gain, calculated | % out / % PV | 0.4393 | 0.3642 | Reset = the lag, 2 s |
| FFIC-403 gain, calculated | % out / % PV | 0.4039 | 0.3968 | Reset = the lag, 2 s |
| FIC-401 START: gain / reset | %/% ; s | 0.3 | 2.5 | Same at both rates. C = gain, D = reset in s |
| FFIC-402 START: gain / reset | %/% ; s | 0.4 | 2.5 | Same at both rates |
| FFIC-403 START: gain / reset | %/% ; s | 0.4 | 2.5 | Same at both rates |
| Rate ramp on product set point | lb/h per min | 240 |   | 15 min from night to day or back |
| Check on site: flow loops first on water, then one +0.3% ratio bump in manual at each rate. Expect about 1 pH in two residence times. Scale the AIC-404 gain by expected/actual. |   |   |   |   |

**Sheet: pH\_Response**

| Live check of the pH loop: untested acid lot hits the loop in one step |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mixed-loop model, 10 s steps, 2 hours. Change the cream cells to try other tuning or upsets. Chart is to the right. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Upset, % more caustic needed |   | 1.57 | Day |   |   |   | Night | 1.57 |   |   |   |   |   |
| Gain, % ratio per pH |   | 1.5 |   |   |   |   |   | 3.75 |   |   |   |   |   |
| Reset, min |   | 10 |   |   |   |   |   | 10 |   |   |   |   |   |
| Residence, min |   | 15.0776 |   |   |   |   |   | 37.6939 |   |   |   |   |   |
| Electrode lag, s |   | 19.9739 |   |   |   |   |   | 19.9739 |   |   |   |   |   |
| Trim limit, % |   | 4 |   |   |   |   |   | 4 |   |   |   |   |   |
| Lowest inline |   | 8.3709 |   |   |   |   |   | 8.7342 |   |   |   |   |   |
| Min outside 8.8-9.2 |   | 20 |   |   |   |   |   | 9.8333 |   |   |   |   |   |
| Minute | Loop excess, % | True inline | Delayed | Reading | Integral, % | Trim, % | Minute | Loop excess, % | True inline | Delayed | Reading | Integral, % | Trim, % |
| 0 | 0.0074 | 9 | 9 | 9 | 0 | 0 | 0 | 0.0074 | 9 | 9 | 9 | 0 | 0 |
| 0.1667 | -0.0096 | 8.9601 | 9 | 9 | 0 | 0 | 0.1667 | 0.0006 | 8.9837 | 9 | 9 | 0 | 0 |
| 0.3333 | -0.0264 | 8.9257 | 8.9601 | 8.9843 | 0.0004 | 0.024 | 0.3333 | -0.0062 | 8.9675 | 8.9837 | 8.9936 | 0.0004 | 0.0244 |
| 0.5 | -0.0428 | 8.8922 | 8.9257 | 8.9612 | 0.0014 | 0.0596 | 0.5 | -0.0129 | 8.9534 | 8.9675 | 8.9833 | 0.0014 | 0.064 |
| 0.6667 | -0.0586 | 8.8599 | 8.8922 | 8.934 | 0.003 | 0.102 | 0.6667 | -0.0193 | 8.9402 | 8.9534 | 8.9715 | 0.0032 | 0.11 |
| 0.8333 | -0.0737 | 8.828 | 8.8599 | 8.9048 | 0.0054 | 0.1482 | 0.8333 | -0.0256 | 8.9274 | 8.9402 | 8.9592 | 0.0058 | 0.1589 |
| 1 | -0.0882 | 8.7972 | 8.828 | 8.8746 | 0.0085 | 0.1967 | 1 | -0.0315 | 8.9152 | 8.9274 | 8.9467 | 0.0091 | 0.2091 |
| 1.1667 | -0.1021 | 8.7679 | 8.7972 | 8.8441 | 0.0124 | 0.2463 | 1.1667 | -0.0373 | 8.9034 | 8.9152 | 8.9343 | 0.0132 | 0.2597 |
| 1.3333 | -0.1152 | 8.7401 | 8.7679 | 8.8141 | 0.0171 | 0.2959 | 1.3333 | -0.0428 | 8.8922 | 8.9034 | 8.9221 | 0.0181 | 0.3101 |
| 1.5 | -0.1276 | 8.7137 | 8.7401 | 8.785 | 0.0224 | 0.345 | 1.5 | -0.048 | 8.8815 | 8.8922 | 8.9103 | 0.0237 | 0.3599 |
| 1.6667 | -0.1394 | 8.6869 | 8.7137 | 8.7569 | 0.0285 | 0.3932 | 1.6667 | -0.053 | 8.8712 | 8.8815 | 8.899 | 0.03 | 0.4089 |
| 1.8333 | -0.1505 | 8.6604 | 8.6869 | 8.7293 | 0.0353 | 0.4413 | 1.8333 | -0.0578 | 8.8614 | 8.8712 | 8.888 | 0.037 | 0.4569 |
| 2 | -0.161 | 8.6354 | 8.6604 | 8.7022 | 0.0427 | 0.4895 | 2 | -0.0624 | 8.8521 | 8.8614 | 8.8776 | 0.0447 | 0.5038 |
| 2.1667 | -0.1709 | 8.6119 | 8.6354 | 8.6759 | 0.0508 | 0.5371 | 2.1667 | -0.0667 | 8.843 | 8.8521 | 8.8675 | 0.0529 | 0.5496 |
| 2.3333 | -0.1801 | 8.5898 | 8.6119 | 8.6506 | 0.0596 | 0.5836 | 2.3333 | -0.0708 | 8.8343 | 8.843 | 8.8579 | 0.0618 | 0.5948 |
| 2.5 | -0.1887 | 8.5693 | 8.5898 | 8.6267 | 0.0689 | 0.6289 | 2.5 | -0.0747 | 8.826 | 8.8343 | 8.8486 | 0.0713 | 0.6392 |
| 2.6667 | -0.1967 | 8.5501 | 8.5693 | 8.6041 | 0.0788 | 0.6727 | 2.6667 | -0.0784 | 8.8182 | 8.826 | 8.8397 | 0.0813 | 0.6825 |
| 2.8333 | -0.2042 | 8.5323 | 8.5501 | 8.5828 | 0.0892 | 0.715 | 2.8333 | -0.0818 | 8.8108 | 8.8182 | 8.8312 | 0.0918 | 0.7248 |
| 3 | -0.2111 | 8.5157 | 8.5323 | 8.5629 | 0.1002 | 0.7558 | 3 | -0.0851 | 8.8039 | 8.8108 | 8.8232 | 0.1029 | 0.766 |
| 3.1667 | -0.2175 | 8.5004 | 8.5157 | 8.5443 | 0.1116 | 0.795 | 3.1667 | -0.0882 | 8.7973 | 8.8039 | 8.8156 | 0.1144 | 0.8061 |
| 3.3333 | -0.2234 | 8.4863 | 8.5004 | 8.527 | 0.1234 | 0.8328 | 3.3333 | -0.0911 | 8.7912 | 8.7973 | 8.8084 | 0.1264 | 0.845 |
| 3.5 | -0.2289 | 8.4733 | 8.4863 | 8.511 | 0.1356 | 0.8691 | 3.5 | -0.0938 | 8.7854 | 8.7912 | 8.8016 | 0.1388 | 0.8828 |
| 3.6667 | -0.2339 | 8.4614 | 8.4733 | 8.4962 | 0.1482 | 0.9039 | 3.6667 | -0.0964 | 8.78 | 8.7854 | 8.7952 | 0.1516 | 0.9195 |
| 3.8333 | -0.2384 | 8.4505 | 8.4614 | 8.4825 | 0.1611 | 0.9374 | 3.8333 | -0.0987 | 8.775 | 8.78 | 8.7892 | 0.1648 | 0.9552 |
| 4 | -0.2426 | 8.4406 | 8.4505 | 8.4699 | 0.1744 | 0.9695 | 4 | -0.1009 | 8.7703 | 8.775 | 8.7836 | 0.1783 | 0.9897 |
| 4.1667 | -0.2463 | 8.4317 | 8.4406 | 8.4584 | 0.1879 | 1.0004 | 4.1667 | -0.103 | 8.766 | 8.7703 | 8.7784 | 0.1921 | 1.0232 |
| 4.3333 | -0.2497 | 8.4236 | 8.4317 | 8.4479 | 0.2017 | 1.0299 | 4.3333 | -0.1049 | 8.762 | 8.766 | 8.7735 | 0.2063 | 1.0557 |
| 4.5 | -0.2527 | 8.4132 | 8.4236 | 8.4383 | 0.2158 | 1.0583 | 4.5 | -0.1066 | 8.7583 | 8.762 | 8.769 | 0.2207 | 1.0871 |
| 4.6667 | -0.2554 | 8.404 | 8.4132 | 8.4284 | 0.2301 | 1.0874 | 4.6667 | -0.1082 | 8.7549 | 8.7583 | 8.7648 | 0.2354 | 1.1176 |
| 4.8333 | -0.2577 | 8.3959 | 8.404 | 8.4188 | 0.2446 | 1.1164 | 4.8333 | -0.1097 | 8.7518 | 8.7549 | 8.7609 | 0.2504 | 1.1471 |
| 5 | -0.2597 | 8.389 | 8.3959 | 8.4098 | 0.2594 | 1.1447 | 5 | -0.111 | 8.749 | 8.7518 | 8.7573 | 0.2656 | 1.1757 |
| 5.1667 | -0.2614 | 8.3833 | 8.389 | 8.4016 | 0.2743 | 1.1719 | 5.1667 | -0.1122 | 8.7465 | 8.749 | 8.754 | 0.2809 | 1.2033 |
| 5.3333 | -0.2628 | 8.3786 | 8.3833 | 8.3944 | 0.2895 | 1.1979 | 5.3333 | -0.1132 | 8.7442 | 8.7465 | 8.7511 | 0.2965 | 1.23 |
| 5.5 | -0.2638 | 8.375 | 8.3786 | 8.3882 | 0.3047 | 1.2225 | 5.5 | -0.1142 | 8.7422 | 8.7442 | 8.7484 | 0.3122 | 1.2558 |
| 5.6667 | -0.2646 | 8.3723 | 8.375 | 8.383 | 0.3202 | 1.2457 | 5.6667 | -0.115 | 8.7405 | 8.7422 | 8.7459 | 0.3281 | 1.2808 |
| 5.8333 | -0.2651 | 8.3705 | 8.3723 | 8.3787 | 0.3357 | 1.2676 | 5.8333 | -0.1157 | 8.7389 | 8.7405 | 8.7438 | 0.3441 | 1.3049 |
| 6 | -0.2654 | 8.3695 | 8.3705 | 8.3755 | 0.3513 | 1.2881 | 6 | -0.1163 | 8.7376 | 8.7389 | 8.7419 | 0.3602 | 1.3282 |
| 6.1667 | -0.2655 | 8.3693 | 8.3695 | 8.3731 | 0.367 | 1.3073 | 6.1667 | -0.1168 | 8.7366 | 8.7376 | 8.7402 | 0.3765 | 1.3507 |
| 6.3333 | -0.2653 | 8.3699 | 8.3693 | 8.3716 | 0.3827 | 1.3253 | 6.3333 | -0.1172 | 8.7357 | 8.7366 | 8.7388 | 0.3928 | 1.3724 |
| 6.5 | -0.265 | 8.371 | 8.3699 | 8.3709 | 0.3984 | 1.342 | 6.5 | -0.1176 | 8.7351 | 8.7357 | 8.7376 | 0.4092 | 1.3933 |
| 6.6667 | -0.2644 | 8.3729 | 8.371 | 8.371 | 0.4142 | 1.3577 | 6.6667 | -0.1178 | 8.7346 | 8.7351 | 8.7366 | 0.4257 | 1.4135 |
| 6.8333 | -0.2637 | 8.3752 | 8.3729 | 8.3717 | 0.4299 | 1.3723 | 6.8333 | -0.1179 | 8.7343 | 8.7346 | 8.7358 | 0.4422 | 1.4329 |
| 7 | -0.2629 | 8.3781 | 8.3752 | 8.3731 | 0.4455 | 1.3859 | 7 | -0.1179 | 8.7342 | 8.7343 | 8.7352 | 0.4587 | 1.4516 |
| 7.1667 | -0.2619 | 8.3815 | 8.3781 | 8.3751 | 0.4612 | 1.3985 | 7.1667 | -0.1179 | 8.7343 | 8.7342 | 8.7348 | 0.4753 | 1.4697 |
| 7.3333 | -0.2608 | 8.3853 | 8.3815 | 8.3776 | 0.4767 | 1.4103 | 7.3333 | -0.1178 | 8.7346 | 8.7343 | 8.7346 | 0.4919 | 1.487 |
| 7.5 | -0.2596 | 8.3895 | 8.3853 | 8.3806 | 0.4922 | 1.4212 | 7.5 | -0.1176 | 8.735 | 8.7346 | 8.7346 | 0.5085 | 1.5037 |
| 7.6667 | -0.2583 | 8.3941 | 8.3895 | 8.3841 | 0.5076 | 1.4314 | 7.6667 | -0.1173 | 8.7355 | 8.735 | 8.7348 | 0.5251 | 1.5197 |
| 7.8333 | -0.2569 | 8.399 | 8.3941 | 8.388 | 0.5229 | 1.4408 | 7.8333 | -0.117 | 8.7362 | 8.7355 | 8.7351 | 0.5416 | 1.5352 |
| 8 | -0.2554 | 8.4041 | 8.399 | 8.3923 | 0.5381 | 1.4496 | 8 | -0.1166 | 8.7371 | 8.7362 | 8.7355 | 0.5581 | 1.5499 |

… (672 more rows in the original file)

(1 chart on this sheet)

**Sheet: Pilot\_Check**

| Does the model match the pilot? PP2-06 bump tests |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One-minute averages of the historian. Model uses only hold-up, flow, the sample delay and the lab titration curve. No constant was adjusted to match. |   |   |   |   |   |   |
| Residence, min |   | 10.32 |   |   |   |   |
| Delay used, min |   | 1 |   |   |   |   |
| Base speed, % |   | 46.1 |   |   |   |   |
| RMS miss, pH |   | 0.0473 |   |   |   |   |
| Base excess, % |   | 0.0138 |   |   |   |   |
| Acid drum change in PP2-07: caustic per lb acid went from 0.26447 to 0.26825, so the untested drum had acid number about |   |   |   |   |   | 187.847 |
| Minute | SC-102, % | AI-108 measured | Model excess, % | Model, true | Model, delayed |   |
| 0 | 46.1 | 8.983 | 0.0138 | 9.0152 | 9.0152 |   |
| 1 | 46.1 | 8.987 | 0.0138 | 9.0152 | 9.0152 |   |
| 2 | 46.1 | 8.99 | 0.0138 | 9.0152 | 9.0152 |   |
| 3 | 46.1 | 8.995 | 0.0138 | 9.0152 | 9.0152 |   |
| 4 | 46.1 | 9.002 | 0.0138 | 9.0152 | 9.0152 |   |
| 5 | 46.1 | 9.015 | 0.0138 | 9.0152 | 9.0152 |   |
| 6 | 46.1 | 9.003 | 0.0138 | 9.0152 | 9.0152 |   |
| 7 | 46.1 | 9.008 | 0.0138 | 9.0152 | 9.0152 |   |
| 8 | 46.1 | 9.017 | 0.0138 | 9.0152 | 9.0152 |   |
| 9 | 46.1 | 9.013 | 0.0138 | 9.0152 | 9.0152 |   |
| 10 | 46.1 | 9.007 | 0.0138 | 9.0152 | 9.0152 |   |
| 11 | 46.1 | 9.017 | 0.0138 | 9.0152 | 9.0152 |   |
| 12 | 46.1 | 9.015 | 0.0138 | 9.0152 | 9.0152 |   |
| 13 | 46.1 | 9.018 | 0.0138 | 9.0152 | 9.0152 |   |
| 14 | 46.1 | 9.023 | 0.0138 | 9.0152 | 9.0152 |   |
| 15 | 46.1 | 9.027 | 0.0138 | 9.0152 | 9.0152 |   |
| 16 | 46.1 | 9.023 | 0.0138 | 9.0152 | 9.0152 |   |
| 17 | 46.1 | 9.027 | 0.0138 | 9.0152 | 9.0152 |   |
| 18 | 46.1 | 9.027 | 0.0138 | 9.0152 | 9.0152 |   |
| 19 | 46.1 | 9.023 | 0.0138 | 9.0152 | 9.0152 |   |
| 20 | 46.1 | 9.03 | 0.0138 | 9.0152 | 9.0152 |   |
| 21 | 46.1 | 9.03 | 0.0138 | 9.0152 | 9.0152 |   |
| 22 | 46.1 | 9.025 | 0.0138 | 9.0152 | 9.0152 |   |
| 23 | 46.1 | 9.023 | 0.0138 | 9.0152 | 9.0152 |   |
| 24 | 46.1 | 9.023 | 0.0138 | 9.0152 | 9.0152 |   |
| 25 | 46.1 | 9.018 | 0.0138 | 9.0152 | 9.0152 |   |
| 26 | 46.1 | 9.032 | 0.0138 | 9.0152 | 9.0152 |   |
| 27 | 46.1 | 9.01 | 0.0138 | 9.0152 | 9.0152 |   |
| 28 | 46.1 | 9.02 | 0.0138 | 9.0152 | 9.0152 |   |
| 29 | 46.1 | 9.025 | 0.0138 | 9.0152 | 9.0152 |   |
| 30 | 46.1 | 9.023 | 0.0138 | 9.0152 | 9.0152 |   |
| 31 | 46.1 | 9.015 | 0.0138 | 9.0152 | 9.0152 |   |
| 32 | 46.1 | 9.023 | 0.0138 | 9.0152 | 9.0152 |   |
| 33 | 46.1 | 9.02 | 0.0138 | 9.0152 | 9.0152 |   |
| 34 | 46.1 | 9.007 | 0.0138 | 9.0152 | 9.0152 |   |
| 35 | 46.1 | 9.018 | 0.0138 | 9.0152 | 9.0152 |   |
| 36 | 46.1 | 9.008 | 0.0138 | 9.0152 | 9.0152 |   |
| 37 | 46.1 | 9.018 | 0.0138 | 9.0152 | 9.0152 |   |
| 38 | 46.1 | 9.007 | 0.0138 | 9.0152 | 9.0152 |   |
| 39 | 46.1 | 9.012 | 0.0138 | 9.0152 | 9.0152 |   |
| 40 | 46.1 | 9.022 | 0.0138 | 9.0152 | 9.0152 |   |
| 41 | 46.1 | 9.012 | 0.0138 | 9.0152 | 9.0152 |   |
| 42 | 46.1 | 9.008 | 0.0138 | 9.0152 | 9.0152 |   |
| 43 | 46.1 | 9.025 | 0.0138 | 9.0152 | 9.0152 |   |
| 44 | 46.1 | 9.015 | 0.0138 | 9.0152 | 9.0152 |   |
| 45 | 46.1 | 9.012 | 0.0138 | 9.0152 | 9.0152 |   |
| 46 | 46.1 | 9.012 | 0.0138 | 9.0152 | 9.0152 |   |
| 47 | 46.1 | 9.018 | 0.0138 | 9.0152 | 9.0152 |   |
| 48 | 46.1 | 9.013 | 0.0138 | 9.0152 | 9.0152 |   |
| 49 | 46.1 | 9.018 | 0.0138 | 9.0152 | 9.0152 |   |
| 50 | 46.1 | 9.02 | 0.0138 | 9.0152 | 9.0152 |   |

… (261 more rows in the original file)

(1 chart on this sheet)

**Sheet: Upsets**

| How fast things go wrong, and which trip gets there first |   |   |   |   |
|---|---|---|---|---|
| The operator is up to 20 minutes away. Anything that beats 20 minutes has to trip by itself. |   |   |   |   |
| Caustic lost completely, acid still running |   |   |   |   |
| Quantity | Unit | Day | Night | Note |
| Paste leaving the mixer on first pass, caustic short by | % | 6.068 | 2.5189 | Fresh acid blended into the recirculation |
| True inline pH of that paste | pH | 3.0649 | 3.4918 | Pilot: AI-108 fell from 9.0 to below 6 within 10 s of first moving |
| I-1 flow ratio trip: time to act | s | 6 | 6 | 1 s meter damping + 5 s confirm |
| I-3 pH trip at AN-2, below 7.0 for 10 s: time to act | s | 26.9393 | 27.7421 | Travel + electrode lag at 48 h + confirm |
| December concept: pH at AN-4, below 6.0 for 10 s | s | 55.5638 | 57.0696 | V-406 taken as mixed, so its response starts at once |
| Acid fed without caustic, flow ratio trip | lb | 5.8177 | 2.3271 | 3 s allowed for P-401 to stop and XV-401 to close |
| Acid fed without caustic, AN-2 pH trip | lb | 19.3529 | 7.9488 | 3 s allowed for P-401 to stop and XV-401 to close |
| Acid fed without caustic, AN-4 pH trip | lb | 37.856 | 15.5317 | 3 s allowed for P-401 to stop and XV-401 to close |
| Whole loop short of caustic after flow ratio trip | % | 0.9949 | 0.3979 |   |
| Whole loop short of caustic after AN-2 pH trip | % | 3.3095 | 1.3593 |   |
| Whole loop short of caustic after AN-4 pH trip | % | 6.4736 | 2.656 |   |
| 50% caustic needed to bring the loop back (flow trip) | lb | 1.5364 | 0.6146 | Added at low flow with the loop turning, before acid is allowed again |
| Pilot PP2-08, for scale: short of caustic when the acid was shut, 6 min 40 s | % | 47.5859 |   | Gelled against the cooler tubes |
| Time for N-400 to get that far with no trip | min | 9.74 | 24.3501 | By day, sooner than the operator can walk back |
| Water lost, acid and caustic still running |   |   |   |   |
| Active in the remaining feed | wt% | 81.5872 | 81.5872 |   |
| Residence time on the remaining feed | min | 30.7534 | 76.8836 |   |
| Time to 43% active, where the paste thickens fast | min | 2.3026 | 5.7564 | So a low water ratio trips too (I-2) |
| Cooling lost |   |   |   |   |
| Heat of neutralization and caustic dilution, assumed | Btu/lb product | 44 | 44 | ASSUMPTION: about 80 kJ per mole NaOH, textbook range. No plant measurement in the folder |
| Temperature the loop drifts to with no cooling | F | 137.004 | 144.864 | Feeds at 80 F, 60% of mixer and pump motor power as heat, cp 0.85 |
| Time from 125 F to the 140 F trip | min | not reached | 53.0373 | Slow. A skid fault alarms, and only high temperature trips |
| Recirculation or mixer lost |   |   |   |   |
| P-403 stops turning: feed is no longer diluted | ratio lost | 15.48 | 38.7 | Neat acid and caustic meet with nothing to carry the heat. Trip in 3 s on motor power (I-5) |
| P-403 expected hydraulic load | hp | 0.7351 | 0.7351 | About 7 psi round the loop at 450 cP. Add drive losses |
| P-403 low-power trip, placeholder | hp | 1 | 1 | MUST be reset on site: halfway between coupling-off power and normal power. If the gap is under 0.5 hp, add a shaft speed switch on the spare DI |

**Sheet: Active**

| Active matter from the three flow meters, and why no analyzer |   |   |   |   |
|---|---|---|---|---|
| This is the answer for Delta: active is set by weight and confirmed by the titration both customers already specify. |   |   |   |   |
| Quantity | Unit | Day | Night | Note |
| Acid meter error | % of rate | 0.1031 | 0.2578 | CM-25 |
| Caustic meter error | % of rate | 0.1 | 0.2441 | CM-15 |
| Water meter error | % of rate | 0.5 | 0.5 | Magmeter, volume to weight at 8.33 lb/gal |
| Acid assay error | % of value | 0.5 | 0.5 | ASSUMPTION: about 0.5 wt% on the acid active result |
| Active error from meters only | wt% | 0.1051 | 0.1203 |   |
| Active error with acid assay | wt% | 0.2259 | 0.2334 | Limits are +/-1.0. Pilot: within 0.3 on nine composites |
| Active from Coriolis density (Silvia Robertson / Steven Flores) |   |   |   |   |
| Density change, 39% to 41% active | g/mL | 0.001 |   | Paste\_Rheology |
| Meter density accuracy | g/mL | 0.0005 |   | Table 1 |
| Density shift from entrained air after the mixer | g/mL | 0.02 |   | Paste\_Rheology note |
| Air error expressed as active | wt% | 40 |   | Air would swamp the reading completely |
| Near-infrared analyzer, item 10 |   |   |   |   |
| Price with freight | USD | 59962.5 |   | More than the whole AFE |
| Arrives | date | 2026-09-25 |   | Needed June 12 |
| Its stated error | wt% | 0.4 |   | No better than the meters already give |
| Raw material limits also checked: sulfate up to 1.66% H2SO4 in acid gives product |   | 0.9329 | limit 1.5 |   |
| Free oil up to 1.9% in acid gives product |   | 0.7369 | limit 1.5 |   |

**Sheet: Instruments**

| Instrument list |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| New items carry the quote line. Existing items are re-used as they stand. |   |   |   |   |   |   |   |
| Tag | Service | Location | Device | Range / signal | Quote item | Signal to PLC-4 | Notes for buying and fitting |
| FT-401 | Acid mass flow | AC-4011, downstream of the PSV-401 tee | Coriolis CM-25, 1 in, 316L | 0-3,000 lb/h, 4-20 mA | 3 | AI | Flow up. After the relief tee so a weeping relief is not counted as feed. Zero at line temperature |
| SC-401 | P-401 speed | Panel | 3 hp VFD from stores (K-1 job) | 4-20 mA = 0-60 Hz | stores | AO, DO, 2 DI | Replaces the across-the-line starter. Set to stop on loss of reference |
| XV-401 | Acid shutoff | AC-4011, within 5 ft of the M-404 quill | On/off ball, 1-1/2 in, spring return | Fail closed, limit switches | 16 | DO, 2 DI | Second way to stop acid, separate from the VFD. Also holds paste out of the acid line |
| FT-402 | Caustic mass flow | CA-4021, near the header tap | Coriolis CM-15, 1/2 in, 316L | 0-800 lb/h, 4-20 mA | 2 | AI | Inside the heat trace. Second output (density) left unwired; watch strength on the display |
| FCV-402 | Caustic flow | CA-4021, downstream of FT-402, near J-1 | Globe, 1/2 in, linear trim Cv 0.63 | 4-20 mA, fail CLOSED | 12 | AO | Write trim 0.63 and air-fail-close on the order |
| FT-403 | Water flow | WA-4031, downstream of P-408 | Magmeter, 3/4 in, 316L electrodes | 0-4,000 lb/h, 4-20 mA | 5 | AI | Scaled to weight at 8.33 lb/gal |
| FCV-403 | Water flow | WA-4031, downstream of FT-403, near J-1 | Globe, 3/4 in, trim Cv 1.6 | 4-20 mA, fail CLOSED | 14 | AO | Write trim 1.6 and fail-close on the order |
| AE/AT-404A | Loop pH | AN-2, port 1 | Retractable, 2 in tri-clamp | 4-20 mA = pH 2-12 | 7 | AI | Comes out at line pressure. 90 psig electrode limit, loop runs at 40-45 |
| AE/AT-404B | Loop pH | AN-2, port 2 | Retractable, 2 in tri-clamp | 4-20 mA = pH 2-12 | 7 | AI | Same as A. Either can control |
| HS-404A, B | Electrode out for cleaning | At AN-2 | Two-position switch, one per electrode | Contact | stores | 2 DI | Second pole to the transmitter hold input |
| TE/TT-404 | Loop temperature | AN-2 thermowell port | RTD with transmitter, 3/8 in | 50-200 F, 4-20 mA | 19 | AI | Hottest paste in the loop, ahead of the cooler |
| PT-404 | Loop pressure | AN-1, 1-1/2 in port | Flush sanitary diaphragm | 0-100 psig, 4-20 mA | 18 | AI | Nearest port to the injection points |
| JT-403 | P-403 motor power | Motor starter | Power transducer | 0-15 hp, 4-20 mA | 20 | AI | Sees a sheared coupling, which the run contact did not in August |
| JT-404 | M-404 motor power | Motor starter | Power transducer | 0-15 hp, 4-20 mA | 20 | AI | Same weakness, same fix |
| Heat trace | CA-4021 | Header tap to J-1, 30 ft, with FT-402 and FCV-402 | Trace and jacket kit, thermostat | Set 85 F | 21 | none | The old drop froze two mornings last January |
| HS-401 | Local feed stop | At M-404 | Pushbutton, maintained | Contact | stores | DI | Wired in series with the VFD run and XV-401 outputs, so it works without the PLC |
| UA-401 | Horn and beacon | Truck rack | Horn/beacon | 24 VDC | stores | DO | No trip depends on it |
| XA-405 | Cooler skid fault | E-405 skid | Existing contact, not wired today | Contact | existing | DI | Wire it |
| P-403, M-404 run | Run contacts | MCC | Existing | Contact | existing | in PLC | Kept as a second check |
| LT-401, LT-410 | Tank levels | T-401, T-410 | Existing | 4-20 mA | existing | in PLC | Used in I-8 and I-9 |
| PSV-401 | P-401 relief | P-401 discharge | Existing, 100 psig | - | existing | none | Not changed |
| PCV-407 | Loop back pressure | PR-4071 | Existing, 40 psig | - | existing | none | Not changed |

… (5 more sheets in the original file: Loop\_Settings, Alarms\_Trips, IO, Purchase, Assumptions)
