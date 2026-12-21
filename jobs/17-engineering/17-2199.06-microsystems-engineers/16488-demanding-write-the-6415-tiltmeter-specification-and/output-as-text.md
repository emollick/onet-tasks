# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MAN-6415\_Rev\_A.docx

[Open the file](output/MAN-6415_Rev_A.docx) · Word document, 956 KB

**Fish River Instruments, Inc.**

Model 6415 Biaxial MEMS Tiltmeter

Performance specification, installation and operating instructions

**MAN-6415 Rev A** April 2026

This is the first issue. It replaces preliminary data sheet 6415 P3, dated 22 January 2026. Do not use figures from P3.

(picture: Model 6415 tiltmeter seen from above, with A+ pointing away from the cable glands and B+ at 90 degrees counter-clockwise)

**Contents**

[1 Performance specification 2](#performance-specification)

[2 The instrument 4](#the-instrument)

[3 Plan the site 5](#plan-the-site)

[4 Give each unit its address 7](#give-each-unit-its-address)

[5 Mount the unit 8](#mount-the-unit)

[6 Wire the unit 9](#wire-the-unit)

[7 Check it and take the zero 10](#check-it-and-take-the-zero)

[8 Read the registers 10](#read-the-registers)

[9 Power and battery life 13](#power-and-battery-life)

[10 Temperature and alarms 14](#temperature-and-alarms)

[11 From degrees to millimeters 15](#from-degrees-to-millimeters)

[12 Check a unit in service 16](#check-a-unit-in-service)

[13 If something is wrong 17](#if-something-is-wrong)

[14 Installation record 18](#installation-record)

[15 Warranty and contact 18](#warranty-and-contact)

#### 1 Performance specification

[TABLE]

Table 1. Performance specification, Model 6415

##### 1.1 How to read Table 1

**Limit** is a promise. “Max” and “min” hold for every unit we ship, under the conditions on the same line. We replace units that do not meet them. “Fixed” is how every unit is built. **Typical** is what an ordinary unit from current production does. It carries no promise. “None given” means we make no promise on that line. A dash means the column does not apply.

All angles are in decimal degrees. For comparison, 1° is 17.45 mm/m, so 0.010° is 0.175 mm/m. “A” and “B” are the two axes marked on the lid. Noise, start-up and drift figures were measured on the A axis. Use them for B as our best estimate.

Copy Table 1 whole, with its conditions. A number without its conditions will mislead the next reader.

##### 1.2 Change of zero with temperature

Figure 1 shows how the zero of an ordinary unit moves when the structure does not. The correction inside the unit is set at −20, +20 and +50 °C, so the line passes close to zero there. Your test certificate lists readings at those three temperatures. Expect more between them, and much more below −20 °C.

(picture: Graph of zero change against air temperature from minus 40 to plus 70 degrees C for a typical A and B axis, with the limits from Table 1)

Figure 1. Change of zero with temperature

**If your clause says 0.010°.** Many owners ask that the zero stay within 0.010° of its value at +20 °C. The 6415 meets that from −20 to +50 °C. **It does not meet it from −30 °C.** From −30 to +50 °C the limit is 0.020°. If the clause runs to −30 °C, settle it with the owner before you submit. Section 10 shows how to take most of the change out in the logger. A corrected reading is typical performance, not a promise.

##### 1.3 Noise, averaging and drift

The unit sends the mean of the last few seconds. You set how many (register AVGWIN, section 8). Figure 2 shows what averaging buys. Past about 60 s it buys nothing, because slow wander takes over from random noise.

(picture: Graph of noise against averaging window from 1 to 600 seconds. Noise falls from 0.0004 degrees at 1 second to about 0.0001 degrees at 60 seconds and then stops improving)

Figure 2. Noise against averaging window

The zero also drifts with age, fastest when new. Units at steady temperature moved about 0.004° in their first five weeks and were still moving, some up and some down. We have no one-year figure for this product yet and give none. Plan to check the zero (section 12), and take a fresh site zero after the first five weeks.

#### 2 The instrument

##### 2.1 Six things to know before you start

1.  **Every unit arrives at address 1.** Give each its own address before you join them on one line (section 4).

2.  **The voltage that counts is at the last unit.** It must be 9 V or more. Long lines on a 12 V battery often fail this (section 3.4).

3.  **One second of power is not enough.** The unit answers in 0.8 s but takes 10 minutes to settle. For switched power, use 30 s and read at 30 s every time (section 9).

4.  **Level the base within 0.5°,** even though you will zero it afterwards (section 5.2).

5.  **The low word comes first** in every 32-bit value (section 8.2).

6.  **Cold moves the zero.** Choose alarm levels with section 10 in hand.

**Replacing a Model 6410?** The 32-bit word order is the same. The switching time is not. A program that powers the sensors for 2 s must be changed.

##### 2.2 What it measures

The 6415 measures the angle between each axis and horizontal. A reading is positive when the + end of that axis is above level (Figure 3). A+ points away from the cable glands. B+ is 90° counter-clockwise from A+, seen from above (Figure 4). Each axis is worked out by itself. They are not roll and pitch. An axis also picks up a small share of the tilt on the other one (“cross-axis” in Table 1). A fixed lean gives a fixed shift, which the site zero removes.

(picture: Three side views: level reads zero, plus end up reads positive, plus end down reads negative)

Figure 3. Sign of the reading, A axis shown. The B axis works the same way

##### 2.3 Size and mounting holes

Figure 4 gives what you need to drill a plate. The case stands on pads at the three holes.

(picture: Plan and side view of the 6415 with dimensions: case 150 by 80 by 55, holes 138 apart along the A axis and 60 apart at the gland end)

Figure 4. Dimensions in millimeters, ±0.5. Case 150 × 80 × 55 mm \[5.91 × 3.15 × 2.17 in.\]

#### 3 Plan the site

##### 3.1 Where to put it

- Fix it to the structure itself, not to facing, a handrail or loose concrete.

- Keep it out of direct sun if you can, or shade it. Sun on one side heats the case and the wall unevenly.

- Point one axis, or its opposite, in the direction you expect movement. Write down which way + points.

- Leave about 100 mm \[4 in.\] clear at the gland end for the cable to bend.

- Rain and short flooding to 1 m for 30 minutes are within the IP67 rating. Permanent submersion is not.

##### 3.2 What to bring

Table 2 lists what you need on site. Sizes in brackets are for buying and drilling.

| **For**                    | **Bring**                                                                                                                |
|----------------------------|--------------------------------------------------------------------------------------------------------------------------|
| Mounting on a flat surface | Three M5 or No. 10 stainless screws a unit, long enough for the 6 mm base. 3 N·m \[27 lbf·in\] driver                    |
| Mounting on a wall         | Bracket 6415-BRK (ordered separately). Two M10 \[3/8 in.\] anchors a bracket, 100 mm \[3.94 in.\] apart. Stainless shims |
| Cable                      | Cable 02-422, two twisted pairs, 22 AWG, shielded, 6.4 mm diameter. The M16 glands take 5 to 9 mm \[0.20 to 0.35 in.\]   |
| Last unit on the line      | Blanking plug 02-431 (supplied) for the unused gland                                                                     |
| Line ends                  | One 120 Ω resistor for the logger end, if the logger has no terminator of its own                                        |
| Supply                     | Relay, fuse and, for a long line, a 12 to 24 V DC converter (section 3.4)                                                |
| Checks                     | Voltmeter, laptop with an RS-485 adapter and a Modbus program, feeler gauge 0.50 mm \[0.020 in.\], small level           |

Table 2. Tools and materials

##### 3.3 The line

Run one line from the logger to the first unit, on to the second, and so to the last (Figure 5). No branches and no star. Put a 120 Ω terminator at each end of the line and nowhere else: at the logger, and at the last unit by writing 1 to its TERM register.

(picture: Wiring diagram: battery, fuse, relay and optional 12 to 24 volt converter in the logger box feed a line of units; 120 ohm terminators at the logger and the last unit; shield grounded at the logger only; each case grounded at its stud)

Figure 5. Wiring of a complete line

##### 3.4 Will the last unit get 9 V?

Every unit draws its current through the cable, so the voltage falls along the line. Below 9.0 V the readings shift. Below about 7.6 V the unit resets. Work out the **load length** of the line:

load length = N × L + S × N × (N − 1) ÷ 2

N is the number of units, L the distance from logger to first unit in meters, and S the spacing between units in meters. On cable 02-422 the supply must satisfy Table 3. The table uses 22 mA a unit and 0.11 Ω for each meter of cable (both wires), and keeps 0.5 V in hand.

| **Supply at the logger**            | **Load length, at most** | **Units at 15 m spacing, first unit at 20 / 50 / 120 m** |
|-------------------------------------|--------------------------|----------------------------------------------------------|
| 12 V battery, logger cut-off 11.3 V | 740                      | 9 / 7 / 4                                                |
| 24 V from a converter               | 5,700                    | 26 / 24 / 21                                             |

Table 3. Longest load length on cable 02-422

**Example.** Twelve units, 120 m to the first, then 15 m steps. Load length is 12 × 120 + 15 × 12 × 11 ÷ 2 = 2,430. The line loses 5.9 V. At a battery voltage of 11.3 V the last unit gets 5.4 V, so it resets. Even at 12.0 V it fails. On a 24 V converter the last unit gets about 17.6 V, which is sound.

For any other case: volts lost = load length × 0.00242.

##### 3.5 If 12 V is not enough

| ***NOTICE*** | Never exceed 28 V at any unit. A nominal 24 V lead-acid battery on charge can go above 28 V. Use a regulated converter, not a 24 V battery on a charger. |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|

Table 4. False movement from leaving the base out of level

- **Best: a 12 to 24 V DC converter in the logger box, after the relay.** The cable stays the same. Pick one rated for at least 1.5 times the total current at 24 V. With it after the relay, it draws nothing between readings.

- **Or a heavier supply pair.** In the example, 16 AWG would leave 9.8 V at the last unit. Each gland takes one cable, so you need a junction box at every unit.

#### 4 Give each unit its address

All units are shipped at address 1. If you join two before changing that, they answer together and neither can be read. Do this on the bench, where it takes a few minutes a unit.

| ***NOTICE*** | Connect one unit at a time for this job. Do not write an address to Modbus address 0 (broadcast). Every unit on the line would take the same address. |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|

Table 5. Terminals and cable colors

1.  List the serial numbers and give each an address from 2 to 247. Leave address 1 free, so a new unit can be added later without a clash.

2.  Connect one unit only: 12 V to terminals 1 (+V) and 2 (0 V), data to 3 (D+) and 4 (D−).

3.  Set the program to address 1, 19200 baud, 8 data bits, even parity, 1 stop bit.

4.  Read input registers 0006 and 0007. They hold the digits after the dash in the serial number. Check them against the lid label.

5.  Write the new address to holding register 0000. The unit replies from address 1, then changes.

6.  Read the unit at its new address to prove it took.

7.  For the last unit on the line, also write 1 to holding register 0004 (TERM).

8.  Mark the address on the case. Enter it in the installation record (Table 17).

Settings are kept when the power goes off.

#### 5 Mount the unit

| **WARNING** | Falls and flying concrete can kill or blind. Use fall protection, eye protection and dust control when you drill anchors at height. Keep people out from below. |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|

Table 6. Input registers, function 04

| ***NOTICE*** | Do not drop the unit. A fall of 1 m can move the zero by 0.01°. If it has been dropped, check the zero (section 12) before you use it. |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------|

Table 7. Worked examples

##### 5.1 On a flat, level surface

1.  Clean the surface. The base stands on three pads, one at each hole. Nothing else should touch.

2.  Set the unit down, lid up, with + pointing the way you planned.

3.  Check it is level within 0.5° on both axes. Shim under the pads if not.

4.  Fit three M5 or No. 10 stainless screws. Tighten each in turn to 3 N·m \[27 lbf·in\].

##### 5.2 On a wall, upright or battered

A bracket bolted flat to a battered wall leans with it. At a 1:12 batter that is 4.8° (Figure 6). You can zero out the 4.8°, but you cannot zero out what temperature does to it. The scale of the unit changes slightly with temperature (“change of span” in Table 1), and the error grows with the lean. Table 4 gives the amounts.

(picture: Left: bracket bolted flat to a battered wall so the base leans by 4.8 degrees. Right: wedge or jacking screws bring the base level)

Figure 6. Bracket on a battered wall. Bracket and angle shown in principle, not to scale

| **Lean** | **At −30 °C, typical** | **At +50 °C, typical** | **At worst (limit)** |
|----------|------------------------|------------------------|----------------------|
| 0.5°     | 0.0007°                | 0.0004°                | 0.0013°              |
| 1°       | 0.0015°                | 0.0008°                | 0.0025°              |
| 2°       | 0.003°                 | 0.0015°                | 0.005°               |
| 4.8°     | 0.007°                 | 0.004°                 | 0.012°               |

Table 8. STATUS bits

This comes on top of the change of zero. At 4.8° of lean it takes most of a 0.010° alarm. A lean also uses up range. A few minutes a unit on the jacking screws removes it:

1.  Fix bracket 6415-BRK with two M10 \[3/8 in.\] anchors, 100 mm \[3.94 in.\] apart. Follow the anchor maker’s instructions.

2.  The slots and jacking screws give ±5° on both axes. A 1:12 batter uses nearly all of it. If the batter is steeper than about 1:14 (4°), start with a stainless wedge or shims behind the bracket.

3.  Screw the unit to the bracket, 3 N·m \[27 lbf·in\].

4.  Power the unit, with a test lead if it is not wired yet (section 6), and read both axes live with AVGWIN at 1 or 2 s. Turn the jacking screws until both read within ±0.5°. The unit is its own level for this.

5.  Lock the screws and read again. Set AVGWIN back to 10.

#### 6 Wire the unit

| **WARNING** | A lead-acid battery can drive hundreds of amps through a dropped tool or a bare wire and cause burns or fire. Fit the fuse at the battery. Disconnect the battery before you wire. |
|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

Table 9. Holding registers

1.  Switch the supply off. Undo the four lid screws. They stay in the lid.

2.  Pass the cable from the logger through the gland marked IN. Pass the cable to the next unit through OUT.

3.  Connect both cables as in Figure 7 and Table 5. The IN and OUT rows are joined on the board.

4.  Join the shield drain wire at terminal 5 of every unit. Ground it at the logger end only. Terminal 5 is not joined to the case.

5.  Connect the M4 stud beside the A+ hole to the structure’s ground or a ground rod, with a short, heavy wire.

6.  On the last unit, fit blanking plug 02-431 in the OUT gland.

7.  Tighten the glands to 2.5 N·m \[22 lbf·in\]. Leave a drip loop in each cable.

8.  Wipe the gasket clean. Fit the lid and tighten its four screws to 1.5 N·m \[13 lbf·in\]. The IP67 rating depends on this.

(picture: Two rows of five terminals, IN and OUT, joined on the board: 1 plus V red, 2 zero V black, 3 D plus white, 4 D minus green, 5 shield bare)

Figure 7. Terminals inside the lid

| **Terminal** | **Signal**                       | **Cable 02-422** |
|--------------|----------------------------------|------------------|
| 1            | +V, 9 to 28 V DC at the terminal | Red              |
| 2            | 0 V                              | Black            |
| 3            | D+                               | White            |
| 4            | D−                               | Green            |
| 5            | SHLD, not joined to the case     | Bare drain       |

Table 10. Example messages

Some loggers mark the data terminals A and B, and makers do not agree which is which. If nothing answers, swap D+ and D− at the logger. Swapping does no harm. Where lightning is common, fit a surge protector for data and supply in the logger box. The warranty does not cover lightning.

#### 7 Check it and take the zero

##### 7.1 Checks with all units on

1.  Switch the supply on. Wait 30 s. Read every unit: input registers 0000 to 0009.

2.  **Serial number.** It must match the address in your record.

3.  **VIN.** Read it at the last unit with every unit on. It must be 9.5 V (9500) or more. If the battery is not at its lowest now, take off the difference: at 12.6 V today and a cut-off of 11.3 V, allow 1.3 V less on a 12 V line.

4.  **STATUS.** It must be 0 once the averaging window is full. If it shows LOWV, switch the supply off and on and read it again.

5.  **TEMP.** It should be near air temperature, 1 °C or so above after the first hours.

6.  **Sign.** On a screwed-down unit, lean gently on the structure or bracket and see the number move the right way. For a full check, loosen the screws and slide a 0.50 mm \[0.020 in.\] feeler gauge under the pad at the A+ hole. A should rise by about 0.21°. Take it out and tighten the screws.

##### 7.2 Take the site zero

Keep the zero in the logger. Leave registers ZERO_A and ZERO_B at 0, so the raw reading is always there if someone questions the record.

1.  Run the system as it will run for good: same supply, same on-time, same averaging window. The zero must be taken the same way as every later reading.

2.  Let it run at least a day. Two or three days that include cold nights and warm afternoons are better.

3.  Pick a reading from a calm, dry hour. Record A, B **and TEMP**. Without TEMP you cannot correct later readings.

4.  Take a fresh zero after about five weeks. New units drift most in that time.

If the structure could move during those first weeks, do not reset blindly. Note both zeros and carry the difference in the record.

#### 8 Read the registers

##### 8.1 Port and input registers

Modbus RTU on RS-485, half duplex. As shipped: address 1, 19200 baud, 8 data bits, even parity, 1 stop bit. The reply starts 4 to 12 ms after the request ends. Read inputs with function 04. One request for ten registers from 0000 brings everything in Table 6.

| **Address (hex)** | **Logger number** | **Name** | **Type** | **Meaning**                                |
|-------------------|-------------------|----------|----------|--------------------------------------------|
| 0000, 0001        | 30001, 30002      | TILT_A   | int32    | 1 count = 0.00001°                         |
| 0002, 0003        | 30003, 30004      | TILT_B   | int32    | 1 count = 0.00001°                         |
| 0004              | 30005             | TEMP     | int16    | 1 count = 0.01 °C, inside the case         |
| 0005              | 30006             | STATUS   | bits     | See Table 8                                |
| 0006, 0007        | 30007, 30008      | SERIAL   | uint32   | Digits after the dash. 6415-0250 reads 250 |
| 0008              | 30009             | FWVER    | uint16   | Firmware. 210 is 2.10                      |
| 0009              | 30010             | VIN      | uint16   | Millivolts at the terminals of this unit   |

Table 11. Amp-hours used in 14 days, twelve units plus a 5 mA logger

The first column is the address sent on the wire, which starts at 0. Many loggers count from 1 and put a 3 in front (second column). If TEMP looks absurd and VIN is off by one register, your logger is counting the other way.

##### 8.2 Put the two words together: low word first

In every 32-bit value the **low word is at the lower address**. Logger menus call this “word swapped”, “low word first” or “CDAB”. Inside each word the bytes are in the usual Modbus order. If your logger has no such setting, read two 16-bit words and join them as below. Table 7 gives two cases to test your program with:

> LOW = register 0000
>
> HIGH = register 0001
>
> if HIGH \> 32767 then HIGH = HIGH - 65536
>
> TILT_A = (HIGH \* 65536 + LOW) \* 0.00001

| **0000** | **0001** | **Joined** | **Counts** | **Angle** | **If joined the wrong way round** |
|----------|----------|------------|------------|-----------|-----------------------------------|
| E240     | 0001     | 0001E240   | 123456     | +1.23456° | −4991.22175°                      |
| E2F4     | FFFF     | FFFFE2F4   | −7436      | −0.07436° | −4872.60161°                      |

Table 12. False change on a wall that has not moved, first five weeks

An angle of thousands of degrees means the words are the wrong way round. The instrument is fine.

##### 8.3 STATUS: use a reading only when it is 0

Each bit in Table 8 is a separate warning. The values add if more than one is set.

| **Bit** | **Value** | **Name** | **Meaning**                                                                                      | **What to do**                                                            |
|---------|-----------|----------|--------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| 0       | 1         | WINDOW   | Averaging window not full yet. The reading is the mean of what has come in so far                | Wait. Clears by itself                                                    |
| 1       | 2         | RANGE    | An axis is beyond 15.5°                                                                          | Level the unit. Reading is not valid                                      |
| 2       | 4         | LOWV     | Supply was under 9.0 V at some time since power on                                               | Reject the reading. Fix the supply (section 3.4). Clears at next power on |
| 3       | 8         | FAULT    | Sensor failed its self-check. Both tilt values hold 80000000 hex, which decodes to −21474.83648° | Switch off and on. If it stays, return the unit                           |

Table 13. Alarm levels to start from

##### 8.4 Settings: holding registers

| ***NOTICE*** | Write only to the registers in Table 9. All others are reserved, and writing to them can spoil the calibration. |
|--------------|-----------------------------------------------------------------------------------------------------------------|

Table 14. Movement at the top, mm, for a change in reading

Read with function 03. Write one register with 06, or several with 16. Use 16 for ZERO_A and ZERO_B so both words change together. Settings survive power off.

[TABLE]

Table 15. What to do with the result

A write to address 0 (broadcast) is obeyed by every unit and gets no reply. It is handy for AVGWIN. Never use it for ADDR, TERM or a zero.

##### 8.5 Messages to test against

Hex, with the CRC at the end. In Table 10, “\>” is the logger and “\<” is the unit.

[TABLE]

Table 16. Faults and cures

Error replies: 01 function not known, 02 address not known, 03 value not allowed. A message with a bad CRC gets no reply at all.

#### 9 Power and battery life

##### 9.1 Warm-up

The unit answers 0.8 s after power arrives, but the reading starts low and climbs for about ten minutes as the sensor warms (Figure 8).

(picture: Graph of reading error against time since power on at minus 20, plus 20 and plus 50 degrees C. At 30 seconds the reading is 0.004 to 0.007 degrees low; it is within 0.001 degrees at 10 minutes)

Figure 8. Reading after switch-on, typical unit, A axis

There are two good ways to run it:

- **Power always on.** Best readings. Set AVGWIN to 60. Use it where there is mains power or a large battery.

- **Switched, read at exactly 30 s.** The reading is about 0.005° low, but it is low by the same amount each time, within ±0.0005°. The zero is low too, so the offset cancels. With temperature it moves by about 0.003° between −20 and +50 °C. We have not measured it below −20 °C.

Two seconds is too short. The reading is then still climbing, the 10 s averaging window is not full, and STATUS shows WINDOW.

##### 9.2 Program for switched power

1.  Switch the relay on. Start a timer.

2.  Wait 30.0 s. Keep AVGWIN at 10, so the window is full.

3.  Read all units one after another, registers 0000 to 0009. Twelve units take under a second.

4.  Reject any unit whose STATUS is not 0.

5.  Switch the relay off.

Never mix readings taken at different on-times, or switched readings with always-on readings. If you change the timing, take a new zero.

##### 9.3 Size the battery

| ***NOTICE*** | A flat lead-acid battery freezes and splits. Set the logger to cut off before the battery is flat, and keep the cut-off in your voltage sum. |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------------|

Table 17. Installation record

Amp-hours for the sensors = units × 0.022 A × total hours on. With a 12 to 24 V converter, multiply by 2.5 (85 % efficient, battery at 11.3 V). Then add the logger. Count on no more than half the rated capacity of a lead-acid battery in deep cold, unless the battery maker gives a figure for your temperature and cut-off voltage.

**Example.** Twelve units, logger drawing 5 mA, 14 days without sun in January, one 12 V, 12 Ah battery. Plan on 6 Ah. The line is the one in section 3.4, so it needs the converter. Table 11 compares ways to run it.

| **Way of running**       | **12 V direct (short line)** | **With 24 V converter** | **12 Ah battery in the cold?**      |
|--------------------------|------------------------------|-------------------------|-------------------------------------|
| 30 s every hour          | 2.4                          | 3.5                     | **Yes, both**                       |
| 15 min, four times a day | 5.4                          | 10.9                    | Only direct, with little in hand    |
| 15 min every hour        | 23.9                         | 57                      | No                                  |
| Always on                | 90                           | 223                     | No. Direct needs about 180 Ah rated |

So for that site: switch the line on for 30 s each hour, through the converter, and read at 30 s.

#### 10 Temperature and alarms

| **WARNING** | People can be killed if a structure fails without warning. Do not use this instrument as the only means of protecting people from a failing structure. An engineer must choose the alarm levels and what happens when one trips. |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### 10.1 What the instrument can carry

Table 12 adds up what a unit can show when the wall has not moved at all. It compares two readings at any two temperatures in the range, because a zero is seldom taken at +20 °C. Switched power and a base within 0.5° of level are assumed.

[TABLE]

\* The first two lines are from the limits in Table 1. The other three have no limit and are typical. Drift after the first five weeks is not included. Real walls also move with temperature every day and every season. That is true movement, and it comes on top.

**Amber at 0.010° and red at 0.020°, all year round, on raw readings?** No. In a cold spell an ordinary unit passes 0.010° with no movement, and can pass 0.020°. Use Table 13.

| **Alarm on**                                          | **Amber** | **Red** | **Top of a 3 m panel** |
|-------------------------------------------------------|-----------|---------|------------------------|
| Raw change from zero, all seasons to −30 °C           | 0.040°    | 0.060°  | 2.1 mm and 3.1 mm      |
| Change corrected for temperature in the logger (10.2) | 0.020°    | 0.040°  | 1.0 mm and 2.1 mm      |
| Change since the same hour yesterday (10.3)           | 0.010°    | 0.020°  | 0.5 mm and 1.0 mm      |

These are starting points from typical performance, not limits we promise. Watch the first winter and adjust.

##### 10.2 Take the temperature out in the logger

Ordinary units follow Figure 1 closely enough to correct for it. T is the TEMP register in °C (inside the case), and the result is in degrees:

> C = (T + 19) \* (T - 21) \* (T - 51) \* 0.0000001
>
> CA = +2.9 \* C
>
> CB = -2.5 \* C
>
> change A = (A now - CA now) - (A zero - CA zero)
>
> change B = (B now - CB now) - (B zero - CB zero)

**Example.** At the zero, A was 0.1200° with TEMP 5.0 °C, so CA is +0.0051°. Tonight A is 0.1085° with TEMP −25.0 °C, so CA is −0.0061°. The raw change is −0.0115°. The corrected change is (0.1085 + 0.0061) − (0.1200 − 0.0051) = −0.0003°. The wall has not moved.

On the units we measured, steadily powered and near level, this left no more than 0.0024° of zero change from −30 to +50 °C. That is typical, not promised. Store the raw readings as well as the corrected ones. Do not use the formula outside −30 to +50 °C.

##### 10.3 Make alarms that people will believe

- **Add a day-on-day check.** Compare each reading with the same hour yesterday, only if TEMP is within 5 °C and above −20 °C. An ordinary unit then shows less than 0.004° of false change. This is where 0.010° does work.

- **Ask for three in a row.** Let an alarm trip only after three readings above the level, or read again at once and confirm.

- **Ignore bad data.** Never alarm on a reading whose STATUS is not 0. Send a separate fault message.

- **Look at the neighbors.** If every unit on the line moves together on a cold night, suspect temperature or supply first.

#### 11 From degrees to millimeters

If the panel is stiff and turns about its base, the top moves by the height times the sine of the change in reading (Figure 9). Table 14 has the common cases worked out.

(picture: A panel of height H leaning about its base. Movement at the top d equals H times the sine of the change in reading)

Figure 9. Movement at the top of a panel

| **Height H** | **0.005°** | **0.01°** | **0.02°** | **0.04°** | **0.06°** | **0.1°** | **0.5°** | **1°** |
|--------------|------------|-----------|-----------|-----------|-----------|----------|----------|--------|
| 1 m          | 0.09       | 0.17      | 0.35      | 0.70      | 1.05      | 1.75     | 8.73     | 17.5   |
| 2 m          | 0.17       | 0.35      | 0.70      | 1.40      | 2.09      | 3.49     | 17.5     | 34.9   |
| 3 m          | 0.26       | 0.52      | 1.05      | 2.09      | 3.14      | 5.24     | 26.2     | 52.4   |
| 5 m          | 0.44       | 0.87      | 1.75      | 3.49      | 5.24      | 8.73     | 43.6     | 87.3   |

- For a 3 m panel, 0.010° is 0.52 mm and 1 mm is 0.019°.

- It does not matter how high on the panel the unit sits. H is the height of the point you care about.

- Sign: if + points away from the wall face, an outward lean lowers that end and the reading goes **down**. If + points into the wall, it goes up.

- The sum is wrong if the panel bends, or slides without tilting. The tiltmeter cannot see sliding. Use survey points for that.

- An error in the zero is also an error in mm. At 3 m, the 0.020° limit in Table 1 is 1.0 mm.

#### 12 Check a unit in service

A change in the reading can be the wall or the instrument. Turning the unit end for end tells you which. The true tilt changes sign and the zero does not. You need no laboratory, only a flat check plate.

##### 12.1 The check plate

Use a stiff, flat metal plate, about 200 × 120 × 12 mm \[8 × 5 × 1/2 in.\], roughly level and firmly supported. Drill six M5 holes in two rows 138 mm apart, each row at 30 mm pitch, so the unit can be bolted down both ways round (Figure 10). Mark the plate so it is always used the same way.

(picture: Two views of the unit on a plate with six holes: first with A plus to the right, then turned by 180 degrees with the plate not moved)

Figure 10. Turning the unit end for end on the check plate

##### 12.2 The check

Do it once at installation, before the unit goes up, and write the result in the record. Repeat it each year, after a knock, or when you doubt a reading.

1.  If the unit is on the structure, first record A, B and TEMP in place.

2.  Bolt it to the plate. Leave it powered for at least 15 minutes, out of sun and wind, with AVGWIN at 60.

3.  Read A, B and TEMP. This is reading 1.

4.  Turn the unit 180°. Do not move the plate. Bolt it down, wait 5 minutes with the power still on, and read again. This is reading 2.

5.  Zero of A = (A1 + A2) ÷ 2. Do the same for B.

6.  Do steps 3 to 5 a second time. The difference between the two results is how well you can do the check that day.

7.  Take the correction for TEMP (section 10.2) off both this zero and the one in the record. Compare them.

8.  Put the unit back, level it, and record A, B and TEMP in place again. Start a new site zero that carries on from the old one.

**Example.** A1 = +0.2130°, A2 = −0.1890°. The zero is +0.0120° and the plate tilts 0.2010°. Compare the zero with the one in the record and use Table 15.

| **Zero has moved by** | **Meaning**       | **Do this**                                                                 |
|-----------------------|-------------------|-----------------------------------------------------------------------------|
| Up to 0.010°          | Ordinary aging    | Take the amount off the movement you had recorded. Carry on                 |
| 0.010° to 0.020°      | More than usual   | Repeat the check. If it stands, take it off and check again in three months |
| Over 0.020°           | Damage or a fault | Call us. Do not rely on the unit                                            |

These action levels are advice, not limits. If you cannot take the unit down, compare it with a survey or a plumb line over the same period. In place, the unit cannot tell its own drift from movement of the wall. You can still do the checks in section 7.1 there.

##### 12.3 On every visit

- Read VIN at the last unit, TEMP and STATUS for all.

- Look for loose anchors and screws, damaged cable and slack glands.

- If you open a lid, do it dry, wipe the gasket, and tighten to 1.5 N·m \[13 lbf·in\].

- Do not open the sensor module inside. That ends the warranty and the calibration.

#### 13 If something is wrong

Start with VIN and STATUS, then look for what you see in Table 16.

| **What you see**                             | **Likely cause**                                       | **Cure**                                                                                          |
|----------------------------------------------|--------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| No unit answers                              | D+ and D− swapped; wrong baud or parity; no supply     | Swap at the logger. Check 19200, 8, even, 1. Measure volts at terminals 1 and 2 of the first unit |
| Garbled replies with several units on        | Two units at one address, often address 1              | Connect them one at a time and set addresses (section 4)                                          |
| Near units answer, far ones do not           | Supply too low down the line                           | Read VIN along the line. Section 3.4                                                              |
| Random errors on a long line                 | Terminators missing, or more than two; star wiring     | One at each end only. TERM = 1 on the last unit alone                                             |
| Thousands of degrees                         | Words joined the wrong way round                       | Section 8.2                                                                                       |
| −21474.83648° on both axes                   | FAULT                                                  | Switch off and on. If it stays, return the unit                                                   |
| STATUS 4, readings shift                     | Supply fell below 9.0 V                                | Section 3.4                                                                                       |
| STATUS 1 every time                          | On-time shorter than AVGWIN                            | On for 30 s, AVGWIN 10                                                                            |
| Reading climbs about 0.005° over ten minutes | Warm-up                                                | Normal. Section 9                                                                                 |
| Slow swing with the weather, all units alike | Change of zero with temperature; true thermal movement | Section 10.2                                                                                      |
| Seasonal swing on one axis only              | That axis is out of level                              | Level it. Section 5.2                                                                             |
| Sudden step after a knock                    | Mount slipped, or the zero moved                       | Check the screws. Then section 12                                                                 |

#### 14 Installation record

Copy Table 17 for each line of units. Keep one copy in the logger box.

| **Site and line:** | **Date:** | **By:** |
|--------------------|-----------|---------|

| **Address** | **Serial** | **Location, and where + points** | **A zero °** | **B zero °** | **TEMP °C** | **VIN, all on V** | **Plate zero A / B °** |
|-------------|------------|----------------------------------|--------------|--------------|-------------|-------------------|------------------------|
|             |            |                                  |              |              |             |                   |                        |
|             |            |                                  |              |              |             |                   |                        |
|             |            |                                  |              |              |             |                   |                        |
|             |            |                                  |              |              |             |                   |                        |
|             |            |                                  |              |              |             |                   |                        |
|             |            |                                  |              |              |             |                   |                        |

… (the rest is in the original file)

## MAN-6415\_Rev\_A.pdf

[Open the file](output/MAN-6415_Rev_A.pdf) · PDF, 1.3 MB

```
--- page 1 of 18 ---
Fish River Instruments, Inc.
Model 6415 Biaxial MEMS Tiltmeter
Performance specification, installation and operating instructions
MAN-6415 Rev A April 2026
This is the first issue. It replaces preliminary data sheet 6415 P3, dated 22 January 2026. Do not use figures 
from P3.
Contents
1  Performance specification.............................................................................................................................2
2  The instrument.............................................................................................................................................. 4
3  Plan the site.................................................................................................................................................. 5
4  Give each unit its address.............................................................................................................................7
5  Mount the unit............................................................................................................................................... 8
6  Wire the unit..................................................................................................................................................9
7  Check it and take the zero..........................................................................................................................10
8  Read the registers....................................................................................................................................... 10
9  Power and battery life.................................................................................................................................13
10  Temperature and alarms...........................................................................................................................14
11  From degrees to millimeters...................................................................................................................... 15
12  Check a unit in service..............................................................................................................................16
13  If something is wrong................................................................................................................................ 17
14  Installation record...................................................................................................................................... 18
15  Warranty and contact................................................................................................................................18
MAN-6415 Rev A   April 2026
1 of 18

--- page 2 of 18 ---
1  Performance specification
Table 1. Performance specification, Model 6415
Specification
Typical
Limit
Conditions
Measurement, each axis
Range
—
±15° min
From horizontal
Register step
—
0.00001° fixed
One count. Noise sets what you can see
Noise (1 s.d.)
0.0004°
0.00015°
0.0001°
0.0008° max
none given
none given
1 s window, +20 °C
10 s window, +20 °C
60 to 300 s window, +20 °C
Wander over 8 h (1 s.d.)
0.0005°
none given
60 s window, steady +20 °C
Nonlinearity
±0.003°
±0.010° max
+20 °C, full range, zero removed
Cross-axis
±0.3 %
±0.55 % max
+20 °C. Share of sine of other axis’ tilt
Zero as shipped
—
±0.15° max
+20 °C, on a level surface
Drift of zero
0.004°
none given
First 5 weeks, power on, steady +20 °C
Temperature (of the air, with power on for 2 h or more)
Change of zero from +20 °C
(base within 0.5° of level)
±0.006°
±0.012°
±0.03°
±0.010° max
±0.020° max
none given
−20 to +50 °C
−30 to +50 °C
−40 to +70 °C
Slope of zero, steepest
0.0005 °/°C
0.0012 °/°C
none given
none given
−20 to +50 °C
−30 to −20 °C
Change of span from +20 °C
−0.15 %
+0.08 %
±0.25 % max
±0.25 % max
Down to −30 °C, share of reading
Up to +50 °C, share of reading
Compensated range
—
−20 to +50 °C fixed
Zero is corrected over this range
Operating range
—
−40 min, +70 °C max
Unit works. See limits of zero above
Storage range
—
−40 min, +85 °C max
Power off
Time after power on
First reply
0.8 s
none given
Unit answers. Reading not yet settled
Settled within 0.001°
10 min
none given
−20 to +50 °C
Reading at 30 s, low by
0.005°
none given
+20 °C, against the settled reading
Repeatability at 30 s
±0.0005°
none given
+20 °C, read at exactly 30 s each time
Electrical
Supply voltage
—
9 V min, 28 V max
DC, at the terminals of the unit
Supply current
18 mA
22 mA max
Any supply voltage. Typical is at +20 °C
Output
—
RS-485 Modbus fixed
RTU, half duplex, 9600 to 38400 baud
Units on one line
—
32 max
Supply often allows fewer. See 3.4
Length of data line
1,200 m
none given
RS-485 guide. Supply often allows less
Mechanical
Enclosure
—
IP67 fixed
Cast aluminum. Lid, glands, plug tight
Size
—
±0.5 mm max
150 × 80 × 55 mm. Inches in Figure 4
Mass
0.68 kg
none given
With both glands
Reversed supply
no damage
none given
28 V for 5 min, in test
Surge
no damage
none given
1 kV line to ground, 1.2/50 µs, in test
Approvals
—
none claimed
No CE or FCC approval claimed
1.1  How to read Table 1
Limit is a promise. “Max” and “min” hold for every unit we ship, under the conditions on the same line. We 
replace units that do not meet them. “Fixed” is how every unit is built. Typical is what an ordinary unit from 
current production does. It carries no promise. “None given” means we make no promise on that line. A dash 
means the column does not apply.
MAN-6415 Rev A   April 2026
2 of 18

--- page 3 of 18 ---
All angles are in decimal degrees. For comparison, 1° is 17.45 mm/m, so 0.010° is 0.175 mm/m. “A” and “B” 
are the two axes marked on the lid. Noise, start-up and drift figures were measured on the A axis. Use them 
for B as our best estimate.
Copy Table 1 whole, with its conditions. A number without its conditions will mislead the next reader.
1.2  Change of zero with temperature
Figure 1 shows how the zero of an ordinary unit moves when the structure does not. The correction inside 
the unit is set at −20, +20 and +50 °C, so the line passes close to zero there. Your test certificate lists 
readings at those three temperatures. Expect more between them, and much more below −20 °C.
Figure 1. Change of zero with temperature
If your clause says 0.010°. Many owners ask that the zero stay within 0.010° of its value at +20 °C. The 
6415 meets that from −20 to +50 °C. It does not meet it from −30 °C. From −30 to +50 °C the limit is 
0.020°. If the clause runs to −30 °C, settle it with the owner before you submit. Section 10 shows how to take 
most of the change out in the logger. A corrected reading is typical performance, not a promise.
MAN-6415 Rev A   April 2026
3 of 18

--- page 4 of 18 ---
1.3  Noise, averaging and drift
The unit sends the mean of the last few seconds. You set how many (register AVGWIN, section 8). Figure 2 
shows what averaging buys. Past about 60 s it buys nothing, because slow wander takes over from random 
noise.
Figure 2. Noise against averaging window
The zero also drifts with age, fastest when new. Units at steady temperature moved about 0.004° in their first 
five weeks and were still moving, some up and some down. We have no one-year figure for this product yet 
and give none. Plan to check the zero (section 12), and take a fresh site zero after the first five weeks.
2  The instrument
2.1  Six things to know before you start
1.
Every unit arrives at address 1. Give each its own address before you join them on one line (section 
4).
2.
The voltage that counts is at the last unit. It must be 9 V or more. Long lines on a 12 V battery often 
fail this (section 3.4).
3.
One second of power is not enough. The unit answers in 0.8 s but takes 10 minutes to settle. For 
switched power, use 30 s and read at 30 s every time (section 9).
4.
Level the base within 0.5°, even though you will zero it afterwards (section 5.2).
5.
The low word comes first in every 32-bit value (section 8.2).
6.
Cold moves the zero. Choose alarm levels with section 10 in hand.
Replacing a Model 6410? The 32-bit word order is the same. The switching time is not. A program that 
powers the sensors for 2 s must be changed.
MAN-6415 Rev A   April 2026
4 of 18

--- page 5 of 18 ---
2.2  What it measures
The 6415 measures the angle between each axis and horizontal. A reading is positive when the + end of that 
axis is above level (Figure 3). A+ points away from the cable glands. B+ is 90° counter-clockwise from A+, 
seen from above (Figure 4). Each axis is worked out by itself. They are not roll and pitch. An axis also picks 
up a small share of the tilt on the other one (“cross-axis” in Table 1). A fixed lean gives a fixed shift, which 
the site zero removes.
Figure 3. Sign of the reading, A axis shown. The B axis works the same way
2.3  Size and mounting holes
Figure 4 gives what you need to drill a plate. The case stands on pads at the three holes.
Figure 4. Dimensions in millimeters, ±0.5. Case 150 × 80 × 55 mm [5.91 × 3.15 × 2.17 in.]
3  Plan the site
3.1  Where to put it
•
Fix it to the structure itself, not to facing, a handrail or loose concrete.
•
Keep it out of direct sun if you can, or shade it. Sun on one side heats the case and the wall unevenly.
•
Point one axis, or its opposite, in the direction you expect movement. Write down which way + points.
•
Leave about 100 mm [4 in.] clear at the gland end for the cable to bend.
•
Rain and short flooding to 1 m for 30 minutes are within the IP67 rating. Permanent submersion is not.
MAN-6415 Rev A   April 2026
5 of 18

--- page 6 of 18 ---
3.2  What to bring
Table 2 lists what you need on site. Sizes in brackets are for buying and drilling.
Table 2. Tools and materials
For
Bring
Mounting on a flat surface
Three M5 or No. 10 stainless screws a unit, long enough for the 6 mm base. 3 
N·m [27 lbf·in] driver
Mounting on a wall
Bracket 6415-BRK (ordered separately). Two M10 [3/8 in.] anchors a bracket, 
100 mm [3.94 in.] apart. Stainless shims
Cable
Cable 02-422, two twisted pairs, 22 AWG, shielded, 6.4 mm diameter. The 
M16 glands take 5 to 9 mm [0.20 to 0.35 in.]
Last unit on the line
Blanking plug 02-431 (supplied) for the unused gland
Line ends
One 120 Ω resistor for the logger end, if the logger has no terminator of its 
own
Supply
Relay, fuse and, for a long line, a 12 to 24 V DC converter (section 3.4)
Checks
Voltmeter, laptop with an RS-485 adapter and a Modbus program, feeler 
gauge 0.50 mm [0.020 in.], small level
3.3  The line
Run one line from the logger to the first unit, on to the second, and so to the last (Figure 5). No branches and 
no star. Put a 120 Ω terminator at each end of the line and nowhere else: at the logger, and at the last unit by 
writing 1 to its TERM register.
Figure 5. Wiring of a complete line
3.4  Will the last unit get 9 V?
Every unit draws its current through the cable, so the voltage falls along the line. Below 9.0 V the readings 
shift. Below about 7.6 V the unit resets. Work out the load length of the line:
load length = N × L + S × N × (N − 1) ÷ 2
MAN-6415 Rev A   April 2026
6 of 18

--- page 7 of 18 ---
N is the number of units, L the distance from logger to first unit in meters, and S the spacing between units in 
meters. On cable 02-422 the supply must satisfy Table 3. The table uses 22 mA a unit and 0.11 Ω for each 
meter of cable (both wires), and keeps 0.5 V in hand.
Table 3. Longest load length on cable 02-422
Supply at the logger
Load length, at most
Units at 15 m spacing, first unit at 20 / 
50 / 120 m
12 V battery, logger cut-off 11.3 V
740
9 / 7 / 4
24 V from a converter
5,700
26 / 24 / 21
Example. Twelve units, 120 m to the first, then 15 m steps. Load length is 12 × 120 + 15 × 12 × 11 ÷ 2 = 
2,430. The line loses 5.9 V. At a battery voltage of 11.3 V the last unit gets 5.4 V, so it resets. Even at 12.0 V 
it fails. On a 24 V converter the last unit gets about 17.6 V, which is sound.
For any other case: volts lost = load length × 0.00242.
3.5  If 12 V is not enough
NOTICE
Never exceed 28 V at any unit. A nominal 24 V lead-acid battery on charge can go above 
28 V. Use a regulated converter, not a 24 V battery on a charger.
•
Best: a 12 to 24 V DC converter in the logger box, after the relay. The cable stays the same. Pick 
one rated for at least 1.5 times the total current at 24 V. With it after the relay, it draws nothing between 
readings.
•
Or a heavier supply pair. In the example, 16 AWG would leave 9.8 V at the last unit. Each gland takes 
one cable, so you need a junction box at every unit.
4  Give each unit its address
All units are shipped at address 1. If you join two before changing that, they answer together and neither can 
be read. Do this on the bench, where it takes a few minutes a unit.
NOTICE
Connect one unit at a time for this job. Do not write an address to Modbus address 0 
(broadcast). Every unit on the line would take the same address.
1.
List the serial numbers and give each an address from 2 to 247. Leave address 1 free, so a new unit can 
be added later without a clash.
2.
Connect one unit only: 12 V to terminals 1 (+V) and 2 (0 V), data to 3 (D+) and 4 (D−).
3.
Set the program to address 1, 19200 baud, 8 data bits, even parity, 1 stop bit.
4.
Read input registers 0006 and 0007. They hold the digits after the dash in the serial number. Check 
them against the lid label.
5.
Write the new address to holding register 0000. The unit replies from address 1, then changes.
6.
Read the unit at its new address to prove it took.
7.
For the last unit on the line, also write 1 to holding register 0004 (TERM).
8.
Mark the address on the case. Enter it in the installation record (Table 17).
Settings are kept when the power goes off.
MAN-6415 Rev A   April 2026
7 of 18

--- page 8 of 18 ---
5  Mount the unit
WARNING
Falls and flying concrete can kill or blind. Use fall protection, eye protection and dust 
control when you drill anchors at height. Keep people out from below.
NOTICE
Do not drop the unit. A fall of 1 m can move the zero by 0.01°. If it has been dropped, 
check the zero (section 12) before you use it.
5.1  On a flat, level surface
1.
Clean the surface. The base stands on three pads, one at each hole. Nothing else should touch.
2.
Set the unit down, lid up, with + pointing the way you planned.
3.
Check it is level within 0.5° on both axes. Shim under the pads if not.
4.
Fit three M5 or No. 10 stainless screws. Tighten each in turn to 3 N·m [27 lbf·in].
5.2  On a wall, upright or battered
A bracket bolted flat to a battered wall leans with it. At a 1:12 batter that is 4.8° (Figure 6). You can zero out 
the 4.8°, but you cannot zero out what temperature does to it. The scale of the unit changes slightly with 
temperature (“change of span” in Table 1), and the error grows with the lean. Table 4 gives the amounts.
Figure 6. Bracket on a battered wall. Bracket and angle shown in principle, not to scale
Table 4. False movement from leaving the base out of level
Lean
At −30 °C, typical
At +50 °C, typical
At worst (limit)
0.5°
0.0007°
0.0004°
0.0013°
1°
0.0015°
0.0008°
0.0025°
2°
0.003°
0.0015°
0.005°
4.8°
0.007°
0.004°
0.012°
This comes on top of the change of zero. At 4.8° of lean it takes most of a 0.010° alarm. A lean also uses up 
range. A few minutes a unit on the jacking screws removes it:
1.
Fix bracket 6415-BRK with two M10 [3/8 in.] anchors, 100 mm [3.94 in.] apart. Follow the anchor maker’s 
instructions.
2.
The slots and jacking screws give ±5° on both axes. A 1:12 batter uses nearly all of it. If the batter is 
steeper than about 1:14 (4°), start with a stainless wedge or shims behind the bracket.
3.
Screw the unit to the bracket, 3 N·m [27 lbf·in].
MAN-6415 Rev A   April 2026
8 of 18

--- page 9 of 18 ---
4.
Power the unit, with a test lead if it is not wired yet (section 6), and read both axes live with AVGWIN at 1 
or 2 s. Turn the jacking screws until both read within ±0.5°. The unit is its own level for this.
5.
Lock the screws and read again. Set AVGWIN back to 10.
6  Wire the unit
WARNING
A lead-acid battery can drive hundreds of amps through a dropped tool or a bare wire and 
cause burns or fire. Fit the fuse at the battery. Disconnect the battery before you wire.
1.
Switch the supply off. Undo the four lid screws. They stay in the lid.
2.
Pass the cable from the logger through the gland marked IN. Pass the cable to the next unit through 
OUT.
3.
Connect both cables as in Figure 7 and Table 5. The IN and OUT rows are joined on the board.
4.
Join the shield drain wire at terminal 5 of every unit. Ground it at the logger end only. Terminal 5 is not 
joined to the case.
5.
Connect the M4 stud beside the A+ hole to the structure’s ground or a ground rod, with a short, heavy 
wire.
6.
On the last unit, fit blanking plug 02-431 in the OUT gland.
7.
Tighten the glands to 2.5 N·m [22 lbf·in]. Leave a drip loop in each cable.
8.
Wipe the gasket clean. Fit the lid and tighten its four screws to 1.5 N·m [13 lbf·in]. The IP67 rating 
depends on this.
Figure 7. Terminals inside the lid
Table 5. Terminals and cable colors
Terminal
Signal
Cable 02-422
1
+V, 9 to 28 V DC at the terminal
Red
2
0 V
Black
3
D+
White
4
D−
Green
5
SHLD, not joined to the case
Bare drain
Some loggers mark the data terminals A and B, and makers do not agree which is which. If nothing answers, 
swap D+ and D− at the logger. Swapping does no harm. Where lightning is common, fit a surge protector for 
data and supply in the logger box. The warranty does not cover lightning.
MAN-6415 Rev A   April 2026
9 of 18

--- page 10 of 18 ---
7  Check it and take the zero
7.1  Checks with all units on
1.
Switch the supply on. Wait 30 s. Read every unit: input registers 0000 to 0009.
2.
Serial number. It must match the address in your record.
3.
VIN. Read it at the last unit with every unit on. It must be 9.5 V (9500) or more. If the battery is not at its 
lowest now, take off the difference: at 12.6 V today and a cut-off of 11.3 V, allow 1.3 V less on a 12 V 
line.
4.
STATUS. It must be 0 once the averaging window is full. If it shows LOWV, switch the supply off and on 
and read it again.
5.
TEMP. It should be near air temperature, 1 °C or so above after the first hours.
6.
Sign. On a screwed-down unit, lean gently on the structure or bracket and see the number move the 
right way. For a full check, loosen the screws and slide a 0.50 mm [0.020 in.] feeler gauge under the pad 
at the A+ hole. A should rise by about 0.21°. Take it out and tighten the screws.
7.2  Take the site zero
Keep the zero in the logger. Leave registers ZERO_A and ZERO_B at 0, so the raw reading is always there 
if someone questions the record.
1.
Run the system as it will run for good: same supply, same on-time, same averaging window. The zero 
must be taken the same way as every later reading.
2.
Let it run at least a day. Two or three days that include cold nights and warm afternoons are better.
3.
Pick a reading from a calm, dry hour. Record A, B and TEMP. Without TEMP you cannot correct later 
readings.
4.
Take a fresh zero after about five weeks. New units drift most in that time.
If the structure could move during those first weeks, do not reset blindly. Note both zeros and carry the 
difference in the record.
8  Read the registers
8.1  Port and input registers
Modbus RTU on RS-485, half duplex. As shipped: address 1, 19200 baud, 8 data bits, even parity, 1 stop bit. 
The reply starts 4 to 12 ms after the request ends. Read inputs with function 04. One request for ten 
registers from 0000 brings everything in Table 6.
Table 6. Input registers, function 04
Address 
(hex)
Logger number
Name
Type
Meaning
0000, 0001
30001, 30002
TILT_A
int32
1 count = 0.00001°
0002, 0003
30003, 30004
TILT_B
int32
1 count = 0.00001°
0004
30005
TEMP
int16
1 count = 0.01 °C, inside the case
0005
30006
STATUS
bits
See Table 8
0006, 0007
30007, 30008
SERIAL
uint32
Digits after the dash. 6415-0250 reads 250
0008
30009
FWVER
uint16
Firmware. 210 is 2.10
0009
30010
VIN
uint16
Millivolts at the terminals of this unit
The first column is the address sent on the wire, which starts at 0. Many loggers count from 1 and put a 3 in 
front (second column). If TEMP looks absurd and VIN is off by one register, your logger is counting the other 
way.
MAN-6415 Rev A   April 2026
10 of 18

--- page 11 of 18 ---
8.2  Put the two words together: low word first
In every 32-bit value the low word is at the lower address. Logger menus call this “word swapped”, “low 
word first” or “CDAB”. Inside each word the bytes are in the usual Modbus order. If your logger has no such 
setting, read two 16-bit words and join them as below. Table 7 gives two cases to test your program with:
LOW  = register 0000
HIGH = register 0001
if HIGH > 32767 then HIGH = HIGH - 65536
TILT_A = (HIGH * 65536 + LOW) * 0.00001
Table 7. Worked examples
0000
0001
Joined
Counts
Angle
If joined the wrong way round
E240
0001
0001E240
123456
+1.23456°
−4991.22175°
E2F4
FFFF
FFFFE2F4
−7436
−0.07436°
−4872.60161°
An angle of thousands of degrees means the words are the wrong way round. The instrument is fine.
8.3  STATUS: use a reading only when it is 0
Each bit in Table 8 is a separate warning. The values add if more than one is set.
Table 8. STATUS bits
Bit
Value
Name
Meaning
What to do
0
1
WINDOW
Averaging window not full yet. The reading 
is the mean of what has come in so far
Wait. Clears by itself
1
2
RANGE
An axis is beyond 15.5°
Level the unit. Reading is not 
valid
2
4
LOWV
Supply was under 9.0 V at some time 
since power on
Reject the reading. Fix the supply 
(section 3.4). Clears at next 
power on
3
8
FAULT
Sensor failed its self-check. Both tilt values 
hold 80000000 hex, which decodes to 
−21474.83648°
Switch off and on. If it stays, 
return the unit
8.4  Settings: holding registers
NOTICE
Write only to the registers in Table 9. All others are reserved, and writing to them can 
spoil the calibration.
MAN-6415 Rev A   April 2026
11 of 18

--- page 12 of 18 ---
Read with function 03. Write one register with 06, or several with 16. Use 16 for ZERO_A and ZERO_B so 
both words change together. Settings survive power off.
Table 9. Holding registers
Address 
(hex)
Logger 
number
Name
Values
As 
shipped
Takes effect
0000
40001
ADDR
1 to 247
1
At once, after 
the reply
0001
40002
BAUD
0 = 9600, 1 = 19200, 2 = 
38400
1
Next power on
0002
40003
AVGWIN
1 to 600 s
10
At once. 
Empties the 
window
0003
40004
PARITY
0 = none, 2 stop bits
1 = even, 1 stop bit
1
Next power on
0004
40005
TERM
1 = internal 120 Ω on
0
At once
0005, 0006
40006, 40007
ZERO_A
int32, 0.00001°, low word first. 
Subtracted from TILT_A
0
At once
0007, 0008
40008, 40009
ZERO_B
Same for B
0
At once
A write to address 0 (broadcast) is obeyed by every unit and gets no reply. It is handy for AVGWIN. Never 
use it for ADDR, TERM or a zero.
8.5  Messages to test against
Hex, with the CRC at the end. In Table 10, “>” is the logger and “<” is the unit.
Table 10. Example messages
What
Message
Read six registers at 
address 1
> 01 04 00 00 00 06 70 08
< 01 04 0C E2 40 00 01 AB 56 FF FE 08 59 00 00 24 B9
What it says
A +1.23456°, B −0.87210°, TEMP 21.37 °C, STATUS 0
Set averaging to 30 s
> 01 06 00 02 00 1E A8 02
< 01 06 00 02 00 1E A8 02
Change address 1 to 7
> 01 06 00 00 00 07 C8 08
< 01 06 00 00 00 07 C8 08
Read VIN at address 7
> 07 04 00 09 00 01 E1 AE
< 07 04 02 2E 40 2D 60 (11840 mV = 11.84 V)
Error replies: 01 function not known, 02 address not known, 03 value not allowed. A message with a bad 
CRC gets no reply at all.
MAN-6415 Rev A   April 2026
12 of 18

--- page 13 of 18 ---
9  Power and battery life
9.1  Warm-up
The unit answers 0.8 s after power arrives, but the reading starts low and climbs for about ten minutes as the 
sensor warms (Figure 8).
Figure 8. Reading after switch-on, typical unit, A axis
There are two good ways to run it:
•
Power always on. Best readings. Set AVGWIN to 60. Use it where there is mains power or a large 
battery.
•
Switched, read at exactly 30 s. The reading is about 0.005° low, but it is low by the same amount each 
time, within ±0.0005°. The zero is low too, so the offset cancels. With temperature it moves by about 
0.003° between −20 and +50 °C. We have not measured it below −20 °C.
Two seconds is too short. The reading is then still climbing, the 10 s averaging window is not full, and 
STATUS shows WINDOW.
9.2  Program for switched power
1.
Switch the relay on. Start a timer.
2.
Wait 30.0 s. Keep AVGWIN at 10, so the window is full.
3.
Read all units one after another, registers 0000 to 0009. Twelve units take under a second.
4.
Reject any unit whose STATUS is not 0.
5.
Switch the relay off.
Never mix readings taken at different on-times, or switched readings with always-on readings. If you change 
the timing, take a new zero.
9.3  Size the battery
NOTICE
A flat lead-acid battery freezes and splits. Set the logger to cut off before the battery is 
flat, and keep the cut-off in your voltage sum.
Amp-hours for the sensors = units × 0.022 A × total hours on. With a 12 to 24 V converter, multiply by 2.5 (85 
% efficient, battery at 11.3 V). Then add the logger. Count on no more than half the rated capacity of a lead-
acid battery in deep cold, unless the battery maker gives a figure for your temperature and cut-off voltage.
MAN-6415 Rev A   April 2026
13 of 18

--- page 14 of 18 ---
Example. Twelve units, logger drawing 5 mA, 14 days without sun in January, one 12 V, 12 Ah battery. Plan 
on 6 Ah. The line is the one in section 3.4, so it needs the converter. Table 11 compares ways to run it.
Table 11. Amp-hours used in 14 days, twelve units plus a 5 mA logger
Way of running
12 V direct (short line)
With 24 V converter
12 Ah battery in the 
cold?
30 s every hour
2.4
3.5
Yes, both
15 min, four times a day
5.4
10.9
Only direct, with little in 
hand
15 min every hour
23.9
57
No
Always on
90
223
No. Direct needs about 
180 Ah rated
So for that site: switch the line on for 30 s each hour, through the converter, and read at 30 s.
10  Temperature and alarms
WARNING
People can be killed if a structure fails without warning. Do not use this instrument as the 
only means of protecting people from a failing structure. An engineer must choose the 
alarm levels and what happens when one trips.
10.1  What the instrument can carry
Table 12 adds up what a unit can show when the wall has not moved at all. It compares two readings at any 
two temperatures in the range, because a zero is seldom taken at +20 °C. Switched power and a base within 
0.5° of level are assumed.
Table 12. False change on a wall that has not moved, first five weeks
Cause
−20 to +50 °C
typical
−30 to +50 °C
typical
−30 to +50 °C
from limits*
−30 to +50 °C
corrected, 
typical
Zero change with temperature
0.010°
0.017°
0.030°
0.002°
Span change on the lean
0.001°
0.001°
0.003°
0.001°
Switched power at 30 s
0.003°
0.003°
0.003°
0.003°
Noise and repeatability
0.001°
0.001°
0.001°
0.001°
Drift, first five weeks
0.004°
0.004°
0.004°
0.004°
Total, rounded
0.018°
0.026°
0.041°
0.011°
* The first two lines are from the limits in Table 1. The other three have no limit and are typical. Drift after the 
first five weeks is not included. Real walls also move with temperature every day and every season. That is 
true movement, and it comes on top.
Amber at 0.010° and red at 0.020°, all year round, on raw readings? No. In a cold spell an ordinary unit 
passes 0.010° with no movement, and can pass 0.020°. Use Table 13.
Table 13. Alarm levels to start from
Alarm on
Amber
Red
Top of a 3 m panel
Raw change from zero, all seasons to −30 °C
0.040°
0.060°
2.1 mm and 3.1 mm
Change corrected for temperature in the logger 
(10.2)
0.020°
0.040°
1.0 mm and 2.1 mm
Change since the same hour yesterday (10.3)
0.010°
0.020°
0.5 mm and 1.0 mm
These are starting points from typical performance, not limits we promise. Watch the first winter and adjust.
MAN-6415 Rev A   April 2026
14 of 18

--- page 15 of 18 ---
10.2  Take the temperature out in the logger
Ordinary units follow Figure 1 closely enough to correct for it. T is the TEMP register in °C (inside the case), 
and the result is in degrees:
C  = (T + 19) * (T - 21) * (T - 51) * 0.0000001
CA = +2.9 * C
CB = -2.5 * C
change A = (A now - CA now) - (A zero - CA zero)
change B = (B now - CB now) - (B zero - CB zero)
Example. At the zero, A was 0.1200° with TEMP 5.0 °C, so CA is +0.0051°. Tonight A is 0.1085° with TEMP 
−25.0 °C, so CA is −0.0061°. The raw change is −0.0115°. The corrected change is (0.1085 + 0.0061) − 
(0.1200 − 0.0051) = −0.0003°. The wall has not moved.
On the units we measured, steadily powered and near level, this left no more than 0.0024° of zero change 
from −30 to +50 °C. That is typical, not promised. Store the raw readings as well as the corrected ones. Do 
not use the formula outside −30 to +50 °C.
10.3  Make alarms that people will believe
•
Add a day-on-day check. Compare each reading with the same hour yesterday, only if TEMP is within 
5 °C and above −20 °C. An ordinary unit then shows less than 0.004° of false change. This is where 
0.010° does work.
•
Ask for three in a row. Let an alarm trip only after three readings above the level, or read again at once 
and confirm.
•
Ignore bad data. Never alarm on a reading whose STATUS is not 0. Send a separate fault message.
•
Look at the neighbors. If every unit on the line moves together on a cold night, suspect temperature or 
supply first.
11  From degrees to millimeters
If the panel is stiff and turns about its base, the top moves by the height times the sine of the change in 
reading (Figure 9). Table 14 has the common cases worked out.
Figure 9. Movement at the top of a panel
Table 14. Movement at the top, mm, for a change in reading
Height H
0.005°
0.01°
0.02°
0.04°
0.06°
0.1°
0.5°
1°
1 m
0.09
0.17
0.35
0.70
1.05
1.75
8.73
17.5
2 m
0.17
0.35
0.70
1.40
2.09
3.49
17.5
34.9
3 m
0.26
0.52
1.05
2.09
3.14
5.24
26.2
52.4
5 m
0.44
0.87
1.75
3.49
5.24
8.73
43.6
87.3
MAN-6415 Rev A   April 2026
15 of 18

--- page 16 of 18 ---
•
For a 3 m panel, 0.010° is 0.52 mm and 1 mm is 0.019°.
•
It does not matter how high on the panel the unit sits. H is the height of the point you care about.
•
Sign: if + points away from the wall face, an outward lean lowers that end and the reading goes down. If 
+ points into the wall, it goes up.
•
The sum is wrong if the panel bends, or slides without tilting. The tiltmeter cannot see sliding. Use survey 
points for that.
•
An error in the zero is also an error in mm. At 3 m, the 0.020° limit in Table 1 is 1.0 mm.
12  Check a unit in service
A change in the reading can be the wall or the instrument. Turning the unit end for end tells you which. The 
true tilt changes sign and the zero does not. You need no laboratory, only a flat check plate.
12.1  The check plate
Use a stiff, flat metal plate, about 200 × 120 × 12 mm [8 × 5 × 1/2 in.], roughly level and firmly supported. 
Drill six M5 holes in two rows 138 mm apart, each row at 30 mm pitch, so the unit can be bolted down both 
ways round (Figure 10). Mark the plate so it is always used the same way.
Figure 10. Turning the unit end for end on the check plate
12.2  The check
Do it once at installation, before the unit goes up, and write the result in the record. Repeat it each year, after 
a knock, or when you doubt a reading.
1.
If the unit is on the structure, first record A, B and TEMP in place.
2.
Bolt it to the plate. Leave it powered for at least 15 minutes, out of sun and wind, with AVGWIN at 60.
3.
Read A, B and TEMP. This is reading 1.
4.
Turn the unit 180°. Do not move the plate. Bolt it down, wait 5 minutes with the power still on, and read 
again. This is reading 2.
5.
Zero of A = (A1 + A2) ÷ 2. Do the same for B.
6.
Do steps 3 to 5 a second time. The difference between the two results is how well you can do the check 
that day.
7.
Take the correction for TEMP (section 10.2) off both this zero and the one in the record. Compare them.
8.
Put the unit back, level it, and record A, B and TEMP in place again. Start a new site zero that carries on 
from the old one.
Example. A1 = +0.2130°, A2 = −0.1890°. The zero is +0.0120° and the plate tilts 0.2010°. Compare the zero 
with the one in the record and use Table 15.
MAN-6415 Rev A   April 2026
16 of 18

--- page 17 of 18 ---
Table 15. What to do with the result
Zero has moved by
Meaning
Do this
Up to 0.010°
Ordinary aging
Take the amount off the movement you had recorded. 
Carry on
0.010° to 0.020°
More than usual
Repeat the check. If it stands, take it off and check 
again in three months
Over 0.020°
Damage or a fault
Call us. Do not rely on the unit
These action levels are advice, not limits. If you cannot take the unit down, compare it with a survey or a 
plumb line over the same period. In place, the unit cannot tell its own drift from movement of the wall. You 
can still do the checks in section 7.1 there.
12.3  On every visit
•
Read VIN at the last unit, TEMP and STATUS for all.
•
Look for loose anchors and screws, damaged cable and slack glands.
•
If you open a lid, do it dry, wipe the gasket, and tighten to 1.5 N·m [13 lbf·in].
•
Do not open the sensor module inside. That ends the warranty and the calibration.
13  If something is wrong
Start with VIN and STATUS, then look for what you see in Table 16.
Table 16. Faults and cures
What you see
Likely cause
Cure
No unit answers
D+ and D− swapped; wrong 
baud or parity; no supply
Swap at the logger. Check 19200, 8, 
even, 1. Measure volts at terminals 1 and 
2 of the first unit
Garbled replies with several 
units on
Two units at one address, often 
address 1
Connect them one at a time and set 
addresses (section 4)
Near units answer, far ones 
do not
Supply too low down the line
Read VIN along the line. Section 3.4
Random errors on a long line
Terminators missing, or more 
than two; star wiring
One at each end only. TERM = 1 on the 
last unit alone
Thousands of degrees
Words joined the wrong way 
round
Section 8.2
−21474.83648° on both axes
FAULT
Switch off and on. If it stays, return the 
unit
STATUS 4, readings shift
Supply fell below 9.0 V
Section 3.4
STATUS 1 every time
On-time shorter than AVGWIN
On for 30 s, AVGWIN 10
Reading climbs about 0.005° 
over ten minutes
Warm-up
Normal. Section 9
Slow swing with the weather, 
all units alike
Change of zero with 
temperature; true thermal 
movement
Section 10.2
Seasonal swing on one axis 
only
That axis is out of level
Level it. Section 5.2
Sudden step after a knock
Mount slipped, or the zero 
moved
Check the screws. Then section 12
MAN-6415 Rev A   April 2026
17 of 18

--- page 18 of 18 ---
14  Installation record
Copy Table 17 for each line of units. Keep one copy in the logger box.
Table 17. Installation record
Site and line:
Date:
By:
Address
Serial
Location, and 
where + points
A zero °
B zero °
TEMP 
°C
VIN, all 
on V
Plate zero A / 
B °
Supply at logger: _____ V    On-time: _____ s    AVGWIN: _____ s    Address of last unit (TERM = 1): _____
15  Warranty and contact
Fish River Instruments warrants this product against defects in material and workmanship for 13 months 
from the date of shipment. Units returned within that period and found defective will be repaired or replaced 
at our option. The warranty does not cover damage from misuse, lightning, incorrect wiring or opening of the 
sensor module. The user is responsible for judging whether the product suits the application and for 
interpreting the readings.
If you need help, have the serial number, firmware version, STATUS, VIN and TEMP to hand.
Fish River Instruments, Inc.
41 Market Street, Fort Kent, Maine 04743
207-555-0140
support@fishriverinstruments.com
MAN-6415 Rev A   April 2026
18 of 18
```

## MAN-6415\_Rev\_A\_spec\_sources.xlsx

[Open the file](output/MAN-6415_Rev_A_spec_sources.xlsx) · Excel workbook, 1.3 MB

**Sheet: Read me**

| MAN-6415 Rev A: source of every number in the specification table |   |
|---|---|
| Internal | Holds lot numbers, test limits and customer questions. Do not send outside the company. |
| Start here | "Spec trace" has one row for each line of Table 1. Pick a row, read the result in column F, then open the sheet named in column J. |
| Follow a number | Every result is a formula. Raw data from TR-0417 is pasted in unchanged, so a number can be followed from Table 1 to the reading. Blue = typed input or raw data. Black = formula. Yellow = a result used elsewhere. |
| Kinds | Max, Min = promise on every unit. Typ = an ordinary unit of current production, no promise. Fixed = how it is built. |
| k = 3.981, 4.354 | One-sided factors that cover 99 % of units with 95 % confidence from samples of 10 and 8 (normal distribution). |
| Spec trace | Table 1, line by line |
| P3 to Rev A | What moved, which way, why |
| Questions answered | The seven customer questions and where the manual covers them |
| Zero summary | Temperature limits, the comparison with the old build, the typical curve |
| Zero by soak, Chamber raw, Plate raw | From the log to the change at each soak |
| Linearity, Cross-axis, Span | Bench tests |
| Noise, Noise blocks, Noise raw | Eight-hour pier log |
| Warm-up, Switched, Drift | Behavior with time |
| Power and cable | Voltage drop and battery life; change the blue cells for another site |
| Correction | Typical temperature curve and how well it works |
| Alarm budget | Behind the alarm advice |
| Recalibration | A possible way to meet 0.010° from −30 °C |
| Assumptions | Every judgment call |

**Sheet: Spec trace**

| MAN-6415 Rev A, Table 1: where every number came from |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Column F is live: it follows back through the working sheet to the raw data. Column G tests it against the printed figure. Max and Min are promises under DCS-07; Typ is not. |   |   |   |   |   |   |   |   |   |
| Table 1 line | Printed value | Printed number | Kind | What column F is | Result from data | Covered? | How the printed number was set | Source | Working sheet |
| Range | ±15° | 15 | Min | Linearity run to ±15°; RANGE flag at 15.5° | 15 | OK, same | Design range, proved on ten units | TR-0417 §2, Linearity 20C; ATP step 50 | Linearity |
| Register step | 0.00001° | 0 | Fixed | One count in TILT\_A, TILT\_B | 0 | OK, same | Register scaling. No longer called resolution | Interface notes, input registers | — |
| Noise, 1 s window | 0.0004° typical | 0.0004 | Typ | Mean of three units | 0.0004 | OK, typical | Rounded | TR-0417\_noise\_log.csv | Noise |
| Noise, 1 s window, limit | 0.0008° max | 0.0008 | Max | ATP limit | 0.0007 | OK, inside limit | ATP limit 0.0007° on every unit, plus 0.0001° | ATP step 80 | Noise |
| Noise, 10 s window | 0.00015° typical | 0.0001 | Typ | Mean of three units | 0.0001 | OK, typical | Rounded up | TR-0417\_noise\_log.csv | Noise |
| Noise, 60 to 300 s window | 0.0001° typical | 0.0001 | Typ | Mean of three units at 300 s | 0.0001 | OK, typical | Rounded. Longer windows do not help | TR-0417\_noise\_log.csv | Noise |
| Wander over 8 h | 0.0005° typical | 0.0005 | Typ | s.d. of 60 s means over the night, mean of three | 0.0004 | OK, typical | Rounded up | TR-0417\_noise\_log.csv | Noise |
| Nonlinearity | ±0.003° typical | 0.003 | Typ | Mean of each unit's largest deviation | 0.0031 | OK, typical | Rounded | Linearity 20C | Linearity |
| Nonlinearity, limit | ±0.010° max | 0.01 | Max | ATP limit plus station uncertainty (worst of ten units measured 0.0067°) | 0.009 | OK, inside limit | 0.009° plus 0.001° for angles ATP does not read | Linearity 20C; ATP step 50 and uncertainty note | Linearity |
| Zero change, −20 to +50 °C | ±0.006° typical | 0.006 | Typ | Mean of each unit's largest change, worse axis | 0.0061 | OK, typical | Rounded | Chamber log + autocollimator | Zero summary |
| Zero change, −20 to +50 °C, limit | ±0.010° max | 0.01 | Max | Statistical limit, worse axis | 0.0075 | OK, inside limit | 0.0075° plus room for a unit near the ATP step 60 limit | Chamber log + autocollimator; ATP step 60 | Zero summary |
| Zero change, −30 to +50 °C | ±0.012° typical | 0.012 | Typ | Mean of each unit's largest change, worse axis | 0.0115 | OK, typical | Rounded up | Chamber log + autocollimator | Zero summary |
| Zero change, −30 to +50 °C, limit | ±0.020° max | 0.02 | Max | Statistical limit, worse axis (largest measured 0.0134°) | 0.0159 | OK, inside limit | 0.016° plus room for a unit near the ATP step 60 limit (root-sum-square 0.020°) | Chamber log + autocollimator; ATP step 60 | Zero summary |
| Zero change, −40 to +70 °C | ±0.03° typical | 0.03 | Typ | Mean of each unit's largest change, worse axis | 0.0311 | OK, typical | Rounded to two figures. Outside the compensated range; no promise | Chamber log + autocollimator | Zero summary |
| Slope of zero, −20 to +50 °C | 0.0005 °/°C typical | 0.0005 | Typ | Steepest 10 °C step of the mean curve | 0.0005 | OK, typical | Rounded | Chamber log + autocollimator | Zero summary |
| Slope of zero, −30 to −20 °C | 0.0012 °/°C typical | 0.0012 | Typ | Slope of the mean curve | 0.0012 | OK, typical | Rounded up | Chamber log + autocollimator | Zero summary |
| Span change with temperature | −0.15 % at −30, +0.08 % at +50 typical | 0.15 | Typ | Mean of eight axes at −30 °C, % | 0.147 | OK, typical | Rounded | Span vs temp | Span |
| Span change with temperature, limit | ±0.25 % max | 0.25 | Max | Statistical limit at −30 °C, % | 0.2068 | OK, inside limit | Rounded up; not checked unit by unit | Span vs temp | Span |
| Cross-axis | ±0.3 % typical | 0.3 | Typ | Mean of twelve axes, % | 0.3008 | OK, typical | Rounded | Two-axis | Cross-axis |
| Cross-axis, limit | ±0.55 % max | 0.55 | Max | ATP limit plus station uncertainty, % (largest measured 0.44 %) | 0.52 | OK, inside limit | 0.52 % rounded up | Two-axis; ATP step 55 and uncertainty note | Cross-axis |
| Zero as shipped | ±0.15° max | 0.15 | Max | ATP limit + uncertainty + largest drop shift | 0.112 | OK, inside limit | 0.112° rounded up | ATP step 70; TR-0417 §7 drop test, §8 | — |
| Drift of zero, first 5 weeks | 0.004° typical | 0.004 | Typ | Mean of four units | 0.0039 | OK, typical | Rounded. No one-year figure: the rev D data are five weeks old | Long-term, columns 0171 to 0178 | Drift |
| Time to first reply | 0.8 s typical | 0.8 | Typ | As noted | 0.8 | OK, typical | As noted | Interface notes | — |
| Time to settle within 0.001° | 10 min typical | 0.001 | Typ | Largest error left at 600 s, any unit, any temperature | 0.0008 | OK, inside | First test time at which all four units are inside | Power-up | Warm-up |
| Reading 30 s after power on | 0.005° below settled typical | 0.005 | Typ | Mean offset at 30 s, +20 °C (sign dropped) | 0.0053 | OK, typical | Rounded | Power-cycle repeat; Power-up | Switched |
| Repeatability of switched readings | ±0.0005° typical | 0.0005 | Typ | Largest half range of twelve cycles | 0.0005 | OK, typical | Rounded | Power-cycle repeat | Switched |
| Operating temperature | −40 to +70 °C | 70 | Max | Hottest soak, 30 units | 70 | OK, same | Range every unit was run at | Chamber log | Chamber raw |
| Compensated temperature | −20 to +50 °C | 50 | Fixed | Hottest compensation point | 50 | OK, same | The three temperatures where the correction is set | ATP step 30 | Assumptions 4 |
| Storage temperature | −40 to +85 °C | 85 | Max | Storage test, four units | 85 | OK, same | As tested, 72 h each | TR-0417 §7 | — |
| Supply voltage | 9 to 28 V at the terminals | 9 | Min | Lowest voltage with readings unaffected | 9 | OK, same | As tested; every unit replies at 9.0 and 28.0 V | TR-0417 §6; ATP step 85 | — |
| Supply current | 18 mA typical | 18 | Typ | Mean current at +20 °C | 18 | OK, typical | As reported | TR-0417 §6 | — |
| Supply current, limit | 22 mA max | 22 | Max | Highest seen, −40 °C, transmitting | 21.4 | OK, inside limit | Sven's sizing figure and ATP limit | TR-0417 §6; ATP step 85 | — |
| Output | RS-485, Modbus RTU, 9600 / 19200 / 38400 |   | Fixed | — |   | — | Register BAUD | Interface notes | — |
| Units on one line | 32 max | 32 | Max | ⅛ unit load: electrical count available | 256 | OK, inside limit | Kept from P3. Well inside the transceiver | Interface notes; P3 | Assumptions 9 |
| Data line length | 1,200 m typical | 1200 | Typ | — |   | — | Usual RS-485 guide. Not measured. Supply drop decides first | P3; general practice | Power and cable |
| Enclosure | IP67 |   | Max | — |   | — | 1 m of water 30 min; dust under vacuum 8 h. P3's IP68 has no test behind it | TR-0417 §7 | Assumptions 6 |
| Size | 150 × 80 × 55 mm | 150 | Max | As drawn | 150 | OK, same | Drawing, ±0.5 mm | 6415-OD rev B | — |
| Mass | 0.68 kg typical | 0.68 | Typ | As drawn and weighed | 0.68 | OK, typical | As reported | 6415-OD note 8; TR-0417 §8 | — |
| Withstood in test | 28 V reversed 5 min; 1 kV surge |   | Typ | — |   | — | Two units each, no damage. Not a rating, so typical | TR-0417 §7 | — |
| Approvals | None claimed |   | Fixed | — |   | — | EMC test not yet run | TR-0417 §7 | Assumptions 7 |

**Sheet: P3 to Rev A**

| Every line of preliminary data sheet P3 (22 January 2026) and what happened to it |   |   |   |   |   |
|---|---|---|---|---|---|
| P3 line | P3 value | MAN-6415 Rev A | Direction | Why | Evidence |
| Range | ±15°, both axes | ±15° min | Same | Holds | Linearity |
| Resolution | 0.00001° | Register step 0.00001° | Renamed | It is the size of one count. The smallest change you can see is set by noise, ten times larger at best | Noise |
| Noise | 0.00002° with 300 s averaging | 0.0001° typical, 60 to 300 s; 0.0008° max at 1 s | Worse, ×5 | P3 scaled the 1 s figure by √300. The measured noise flattens near 60 s | Noise |
| Nonlinearity | ±0.008° max | ±0.010° max, ±0.003° typical | Wider | 0.008° is our own test limit. The promise must sit outside it by the test uncertainty | Linearity |
| Zero change with temperature | ±0.008° max, −30 to +50 °C | ±0.010° max −20 to +50 °C; ±0.020° max −30 to +50 °C | Worse | P3 used the first two lots, which have the old die attach and may not be sold. The units we ship move about twice as far, and furthest below −20 °C | Zero summary |
| Temperature coefficient of zero | 0.00005 °/°C typical | 0.0005 °/°C typical, 0.0012 below −20 °C | Worse, ×10 | The zero follows a curve, so one end-to-end figure hides the slope a site sees | Zero summary |
| Cross-axis | Axes fully independent | ±0.55 % max, ±0.3 % typical | New limit | Each axis picks up part of the other. Not corrected in firmware | Cross-axis |
| Long-term stability | Better than ±0.005° a year, guaranteed | 0.004° typical in the first 5 weeks. No annual figure | Withdrawn | Even the old build reached 0.004° in 25 weeks. The present build did it in five and is still moving | Drift |
| Warm-up | 1 s | First reply 0.8 s; settled within 0.001° after 10 min | Worse | 1 s is when it answers. It is then about 0.007° low at +20 °C | Warm-up |
| Operating temperature | −40 to +70 °C, fully compensated | Operates −40 to +70 °C; compensated −20 to +50 °C | Narrower claim | The correction is set at −20, +20 and +50 °C | Zero summary |
| Supply | 9 to 28 V DC, 18 mA | 9 to 28 V at the terminals; 18 mA typical, 22 mA max | Clearer | 18 mA is the room-temperature typical. Voltage must be counted at the unit | Power and cable |
| Output | RS-485, Modbus RTU, up to 32 units | Same | Same | Holds. Voltage drop usually stops you first | Power and cable |
| Cable | Up to 1200 m | 1,200 m typical for data; supply drop set out in a table | Qualified | With twelve units on 12 V, 285 m of our own cable already fails | Power and cable |
| Enclosure | Die-cast aluminum, IP68 | Die-cast aluminum, IP67 | Lower | Tested 30 min at 1 m. No deeper or longer test exists | TR-0417 §7 |
| Approvals | CE, FCC Part 15 Class B | None claimed | Withdrawn | No formal test yet. Booked for the week of 18 May 2026 | TR-0417 §7 |
| (not on P3) | — | Span change with temperature ±0.25 % max | New | Why a leaning mount reads wrong in winter | Span |

**Sheet: Questions answered**

| The seven questions of 8 April 2026, short answer, and where the manual answers them |   |   |   |   |
|---|---|---|---|---|
| # | Question | Short answer | In the manual | Working sheet |
| 1 | Zero within 0.010° of its +20 °C value, −30 to +50 °C? | No. It holds 0.010° from −20 to +50 °C. From −30 °C the limit is 0.020°. All ten units of the present build went past 0.010° at −30 °C (0.0101 to 0.0134°). | Section 1.2 | Zero summary |
| 2 | 2 s on each hour, 12 V 12 Ah battery, 14 days? | 2 s is too short. 30 s each hour, read at 30 s every time, uses 3.5 Ah with a 24 V converter (logger included) against about 6 Ah usable in the cold. Leaving twelve units on would need about 90 Ah. | Sections 9.1 to 9.3 | Warm-up, Switched, Power and cable |
| 3 | Twelve on one 22 AWG line, 120 m plus 15 m steps, battery through a relay? | Not on 12 V. The line loses 5.9 V, so the last unit would see 5.4 V at logger cut-off. It needs 9. Put a 12 to 24 V converter after the relay (last unit 17.6 V). Give each unit its own address first: all ship at address 1. | Sections 3.4, 3.5, 4 | Power and cable |
| 4 | Amber 0.010°, red 0.020°, hourly, any season? | Not on raw readings: weather alone moves an unmoving unit about 0.026°. Raw: 0.040 and 0.060°. With the temperature correction in the logger: 0.020 and 0.040°. 0.010° works only day on day at like temperature. | Sections 10.1 to 10.3 | Alarm budget, Correction |
| 5 | E2F4 and FFFF read as −4872.60161°? | Word order. The low word comes first. FFFF E2F4 is −7436 counts, or −0.07436°. | Section 8.2 | — |
| 6 | Any reason to level on a 1:12 batter? | Yes. Zeroing removes the 4.8° but not its growth with temperature: about 0.007° false movement at −30 °C on B, up to 0.012°. Bracket 6415-BRK reaches ±5°. Level within 0.5°. | Section 5.2 | Span |
| 7 | Check in two years? Degrees to mm? | Turn the unit 180° on a check plate; half the sum of the two readings is its zero. d = H × sin Δ: 0.010° is 0.52 mm at the top of 3 m. | Sections 11 and 12 | Alarm budget |

**Sheet: Zero summary**

| Zero change with temperature: from Sven's raw log to the published limits |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Only lot 2606 (sensor rev D) feeds the spec. Lots 2537 and 2544 (rev C) may not be sold under ECN-2291; they are shown to explain P3. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each value is the change from the first +20 °C soak after the tilt of the chamber plate has been taken out. Degrees. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Largest change of each unit inside each temperature range |   |   |   |   |   |   |   |   |   |   |   |   |   |
| serial | lot | A  −20/+50 | B  −20/+50 | A  −30/+50 | B  −30/+50 | A  −40/+70 | B  −40/+70 | A at −30 | B at −30 | A cubic part at −30 | B cubic part at −30 | A worst of −20/+50 residual | B worst of −20/+50 residual |
| 6415-0101 | 2537 | 0.0035 | 0.0024 | 0.0054 | 0.0059 | 0.0148 | 0.0134 | -0.0054 | 0.0056 | -0.0055 | 0.0043 | 0.0007 | 0.0008 |
| 6415-0102 | 2537 | 0.0036 | 0.0026 | 0.0056 | 0.0041 | 0.0157 | 0.011 | -0.0055 | 0.0039 | -0.0062 | 0.0043 | 0.0007 | 0.0003 |
| 6415-0103 | 2537 | 0.0031 | 0.0023 | 0.0055 | 0.0037 | 0.0148 | 0.0103 | -0.0054 | 0.0035 | -0.0057 | 0.004 | 0.0002 | 0.0005 |
| 6415-0104 | 2537 | 0.0034 | 0.0032 | 0.0043 | 0.005 | 0.0136 | 0.0134 | -0.0043 | 0.0047 | -0.0054 | 0.0052 | 0.0008 | 0.0005 |
| 6415-0105 | 2537 | 0.0034 | 0.0027 | 0.0061 | 0.0061 | 0.0163 | 0.0151 | -0.006 | 0.0059 | -0.0061 | 0.0052 | 0.0002 | 0.0006 |
| 6415-0106 | 2537 | 0.0032 | 0.003 | 0.0045 | 0.0047 | 0.0129 | 0.0127 | -0.0044 | 0.0044 | -0.0052 | 0.0048 | 0.0006 | 0.0011 |
| 6415-0107 | 2537 | 0.0032 | 0.0031 | 0.0044 | 0.0049 | 0.0141 | 0.0133 | -0.0044 | 0.0046 | -0.0055 | 0.0052 | 0.0007 | 0.0006 |
| 6415-0108 | 2537 | 0.0031 | 0.0028 | 0.0049 | 0.0049 | 0.0136 | 0.0134 | -0.0048 | 0.0047 | -0.0053 | 0.0052 | 0.0004 | 0.0004 |
| 6415-0109 | 2537 | 0.0033 | 0.0023 | 0.0051 | 0.0041 | 0.0144 | 0.0106 | -0.0051 | 0.0038 | -0.0054 | 0.0041 | 0.0009 | 0.0001 |
| 6415-0110 | 2537 | 0.0023 | 0.0024 | 0.0045 | 0.0052 | 0.0149 | 0.013 | -0.0045 | 0.005 | -0.0049 | 0.0044 | 0.0017 | 0.0004 |
| 6415-0131 | 2544 | 0.0033 | 0.0031 | 0.0064 | 0.0054 | 0.0171 | 0.0145 | -0.0064 | 0.0052 | -0.0062 | 0.0055 | 0.0005 | 0.0005 |
| 6415-0132 | 2544 | 0.003 | 0.0034 | 0.0054 | 0.0067 | 0.0148 | 0.017 | -0.0054 | 0.0065 | -0.0055 | 0.0061 | 0.0006 | 0.0007 |
| 6415-0133 | 2544 | 0.0028 | 0.0031 | 0.0059 | 0.0045 | 0.0153 | 0.0126 | -0.0058 | 0.0043 | -0.0056 | 0.0052 | 0.0007 | 0.0006 |
| 6415-0134 | 2544 | 0.0031 | 0.0025 | 0.004 | 0.0061 | 0.0121 | 0.0153 | -0.004 | 0.006 | -0.005 | 0.0052 | 0.0007 | 0.0006 |
| 6415-0135 | 2544 | 0.0027 | 0.0033 | 0.0046 | 0.0059 | 0.0128 | 0.0153 | -0.0046 | 0.0057 | -0.0051 | 0.0058 | 0.0003 | 0.0004 |
| 6415-0136 | 2544 | 0.0029 | 0.0031 | 0.0063 | 0.0055 | 0.0159 | 0.0142 | -0.0063 | 0.0053 | -0.0056 | 0.0051 | 0.0005 | 0.0007 |
| 6415-0137 | 2544 | 0.0036 | 0.0031 | 0.0063 | 0.005 | 0.0173 | 0.0134 | -0.0063 | 0.0048 | -0.0064 | 0.0053 | 0.0006 | 0.0005 |
| 6415-0138 | 2544 | 0.0031 | 0.0034 | 0.0072 | 0.0062 | 0.0177 | 0.0161 | -0.0071 | 0.006 | -0.0063 | 0.006 | 0.0006 | 0.0003 |
| 6415-0139 | 2544 | 0.0033 | 0.0031 | 0.0068 | 0.0055 | 0.017 | 0.015 | -0.0067 | 0.0053 | -0.0059 | 0.0058 | 0.0005 | 0.001 |
| 6415-0140 | 2544 | 0.0027 | 0.0035 | 0.006 | 0.0061 | 0.0147 | 0.0167 | -0.0058 | 0.006 | -0.0051 | 0.0063 | 0.0006 | 0.0003 |
| 6415-0171 | 2606 | 0.0061 | 0.0048 | 0.0101 | 0.0101 | 0.029 | 0.0255 | -0.0101 | 0.0099 | -0.0114 | 0.0092 | 0.0008 | 0.0005 |
| 6415-0172 | 2606 | 0.0063 | 0.0048 | 0.0127 | 0.0096 | 0.0338 | 0.0254 | -0.0126 | 0.0095 | -0.0123 | 0.009 | 0.0002 | 0.0003 |
| 6415-0173 | 2606 | 0.0065 | 0.0043 | 0.0108 | 0.0086 | 0.0303 | 0.0221 | -0.0107 | 0.0084 | -0.0116 | 0.0081 | 0.001 | 0.0004 |
| 6415-0174 | 2606 | 0.0063 | 0.0057 | 0.0107 | 0.0122 | 0.0298 | 0.0316 | -0.0106 | 0.012 | -0.0119 | 0.0109 | 0.001 | 0.0014 |
| 6415-0175 | 2606 | 0.0057 | 0.0056 | 0.0122 | 0.0099 | 0.0317 | 0.0272 | -0.0121 | 0.0096 | -0.0111 | 0.0106 | 0.0006 | 0.0007 |
| 6415-0176 | 2606 | 0.0063 | 0.005 | 0.0122 | 0.0098 | 0.0325 | 0.0254 | -0.0121 | 0.0094 | -0.0116 | 0.009 | 0.0003 | 0.0002 |
| 6415-0177 | 2606 | 0.0057 | 0.0052 | 0.0113 | 0.0101 | 0.0301 | 0.0269 | -0.0113 | 0.0099 | -0.0112 | 0.0098 | 0.0001 | 0.0006 |
| 6415-0178 | 2606 | 0.0054 | 0.006 | 0.0115 | 0.012 | 0.0299 | 0.0316 | -0.0115 | 0.0118 | -0.0106 | 0.0114 | 0.0007 | 0.0002 |
| 6415-0179 | 2606 | 0.0061 | 0.0042 | 0.0134 | 0.01 | 0.0349 | 0.0247 | -0.0132 | 0.0098 | -0.0123 | 0.0089 | 0.0007 | 0.0012 |
| 6415-0180 | 2606 | 0.0062 | 0.0053 | 0.0102 | 0.01 | 0.029 | 0.0272 | -0.01 | 0.0099 | -0.0114 | 0.0105 | 0.0009 | 0.0012 |
| Lot 2606 only |   |   |   |   |   |   |   |   |   |   |   |   |   |
| mean of ten |   | 0.0061 | 0.0051 | 0.0115 | 0.0102 | 0.0311 | 0.0267 | -0.0114 | 0.01 | -0.0115 | 0.0098 | 0.0006 | 0.0007 |
| standard deviation |   | 0.0004 | 0.0006 | 0.0011 | 0.0011 | 0.002 | 0.003 | 0.0011 | 0.0011 | 0.0005 | 0.0011 | 0.0003 | 0.0004 |
| largest of ten |   | 0.0065 | 0.006 | 0.0134 | 0.0122 | 0.0349 | 0.0316 | 0.0132 | 0.012 | 0.0123 | 0.0114 | 0.001 | 0.0014 |
| k, 99 % of units at 95 % confidence, n = 10 |   | 3.981 | 3.981 | 3.981 | 3.981 | 3.981 | 3.981 | 3.981 | 3.981 | 3.981 | 3.981 |   |   |
| statistical limit, mean + k × s.d. |   | 0.0075 | 0.0074 | 0.0159 | 0.0145 | 0.0391 | 0.0385 | 0.0157 | 0.0144 | 0.0137 | 0.0141 |   |   |
| Adding room for a unit that only just passes ATP step 60 (±0.004° at −20 and +50 °C, plus 0.001° station uncertainty) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| item |   | A | B |   |   |   |   |   |   |   |   |   |   |
| ATP limit plus station uncertainty, deg |   | 0.005 | 0.005 |   |   |   |   |   |   |   |   |   |   |
| How far that reaches at −30 °C (× 1.429 + 0.238) |   | 0.0083 | 0.0083 |   |   |   |   |   |   |   |   |   |   |
| Cubic part at −30 °C, mean |   | 0.0115 | 0.0098 |   |   |   |   |   |   |   |   |   |   |
| Cubic part at −30 °C, k × s.d. |   | 0.0022 | 0.0043 |   |   |   |   |   |   |   |   |   |   |
| −30 °C: mean + root-sum-square of the two margins |   | 0.0202 | 0.0191 |   |   |   |   |   |   |   |   |   |   |
| −30 °C: mean + both margins added straight (extreme corner) |   | 0.022 | 0.0224 |   |   |   |   |   |   |   |   |   |   |
| Published: ±0.010° from −20 to +50 °C and ±0.020° from −30 to +50 °C. The ±0.020° covers the statistical limit (0.016°) and the root-sum-square case (0.020°). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| It would not cover the extreme corner (0.022°). Until a −30 °C soak is in ATP-6415, the −30 °C limit rests on ten units and statistics, not on a check of each unit. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| −20 to +50 °C: the peak near 0 °C has the same sort of margin. Statistical limit 0.0075°; gate slack adds at most 0.004° near −10 °C; ±0.010° holds by root-sum-square (0.009°). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Why P3 said 0.008° |   |   |   |   |   |   |   |   |   |   |   |   |   |
| lot, −30 to +50 °C | sensor | A worst | B worst |   |   |   |   |   |   |   |   |   |   |
| 2537 | rev C | 0.0061 | 0.0061 |   |   |   |   |   |   |   |   |   |   |
| 2544 | rev C | 0.0072 | 0.0067 |   |   |   |   |   |   |   |   |   |   |
| 2606 | rev D | 0.0134 | 0.0122 |   |   |   |   |   |   |   |   |   |   |
| Lot 2606 units that pass 0.010° on both axes, −30 to +50 °C |   |   |   |   |   |   |   | 0 |   |   |   |   |   |
| Typical curve, lot 2606 mean, both legs |   |   |   |   |   |   |   |   |   |   |   |   |   |
| set °C |   | A | B | slope A /°C | slope B /°C |   |   |   |   |   |   |   |   |

… (14 more rows in the original file)

**Sheet: Zero by soak**

| Mean of the three readings at each soak, plate tilt removed, and change from the first +20 °C soak |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Feeds Zero summary, Correction and Recalibration. |   |   |   |   |   |   |   |   |   |   |   |
| lot | soak | set °C | leg | serial | A mean | B mean | internal °C | A change | B change | \|A\| | \|B\| |
| 2537 | 1 | 20 | down | 6415-0101 | -0.0031 | 0.0627 | 21.1567 | 0 | 0 | 0 | 0 |
| 2537 | 2 | 10 | down | 6415-0101 | -0.0017 | 0.0609 | 11.0433 | 0.0014 | -0.0018 | 0.0014 | 0.0018 |
| 2537 | 3 | 0 | down | 6415-0101 | -0.0003 | 0.0604 | 0.9867 | 0.0028 | -0.0024 | 0.0028 | 0.0024 |
| 2537 | 4 | -10 | down | 6415-0101 | -0.0007 | 0.0609 | -8.9767 | 0.0024 | -0.0018 | 0.0024 | 0.0018 |
| 2537 | 5 | -20 | down | 6415-0101 | -0.0032 | 0.0633 | -19.0233 | -0.0001 | 0.0006 | 0.0001 | 0.0006 |
| 2537 | 6 | -30 | down | 6415-0101 | -0.0086 | 0.068 | -28.61 | -0.0054 | 0.0052 | 0.0054 | 0.0052 |
| 2537 | 7 | -40 | down | 6415-0101 | -0.018 | 0.0761 | -38.7833 | -0.0148 | 0.0134 | 0.0148 | 0.0134 |
| 2537 | 8 | -30 | up | 6415-0101 | -0.0085 | 0.0686 | -29.06 | -0.0053 | 0.0059 | 0.0053 | 0.0059 |
| 2537 | 9 | -20 | up | 6415-0101 | -0.0026 | 0.0637 | -18.9767 | 0.0005 | 0.001 | 0.0005 | 0.001 |
| 2537 | 10 | -10 | up | 6415-0101 | -0.0001 | 0.0614 | -9.11 | 0.003 | -0.0013 | 0.003 | 0.0013 |
| 2537 | 11 | 0 | up | 6415-0101 | 0.0004 | 0.061 | 1.0533 | 0.0035 | -0.0017 | 0.0035 | 0.0017 |
| 2537 | 12 | 10 | up | 6415-0101 | -0.0007 | 0.0618 | 10.9567 | 0.0024 | -0.001 | 0.0024 | 0.001 |
| 2537 | 13 | 20 | up | 6415-0101 | -0.0027 | 0.0631 | 21.2567 | 0.0005 | 0.0003 | 0.0005 | 0.0003 |
| 2537 | 14 | 30 | up | 6415-0101 | -0.0042 | 0.0642 | 31.01 | -0.0011 | 0.0014 | 0.0011 | 0.0014 |
| 2537 | 15 | 40 | up | 6415-0101 | -0.005 | 0.0647 | 40.88 | -0.0018 | 0.0019 | 0.0018 | 0.0019 |
| 2537 | 16 | 50 | up | 6415-0101 | -0.0037 | 0.0634 | 51.19 | -0.0005 | 0.0007 | 0.0005 | 0.0007 |
| 2537 | 17 | 60 | up | 6415-0101 | 0.0002 | 0.0604 | 61.06 | 0.0033 | -0.0024 | 0.0033 | 0.0024 |
| 2537 | 18 | 70 | up | 6415-0101 | 0.0075 | 0.0543 | 71.1033 | 0.0106 | -0.0084 | 0.0106 | 0.0084 |
| 2537 | 19 | 60 | down | 6415-0101 | -0 | 0.06 | 61.1333 | 0.0031 | -0.0027 | 0.0031 | 0.0027 |
| 2537 | 20 | 50 | down | 6415-0101 | -0.0041 | 0.063 | 51.31 | -0.001 | 0.0002 | 0.001 | 0.0002 |
| 2537 | 21 | 40 | down | 6415-0101 | -0.0055 | 0.0641 | 40.9567 | -0.0024 | 0.0014 | 0.0024 | 0.0014 |
| 2537 | 22 | 30 | down | 6415-0101 | -0.0051 | 0.0635 | 31.0967 | -0.002 | 0.0008 | 0.002 | 0.0008 |
| 2537 | 23 | 20 | down | 6415-0101 | -0.0034 | 0.0623 | 20.9967 | -0.0003 | -0.0004 | 0.0003 | 0.0004 |
| 2537 | 1 | 20 | down | 6415-0102 | -0.1225 | -0.0378 | 21.1567 | 0 | 0 | 0 | 0 |
| 2537 | 2 | 10 | down | 6415-0102 | -0.121 | -0.0393 | 11.0233 | 0.0016 | -0.0015 | 0.0016 | 0.0015 |
| 2537 | 3 | 0 | down | 6415-0102 | -0.1196 | -0.0404 | 1.0567 | 0.003 | -0.0026 | 0.003 | 0.0026 |
| 2537 | 4 | -10 | down | 6415-0102 | -0.1198 | -0.0401 | -8.9 | 0.0027 | -0.0024 | 0.0027 | 0.0024 |
| 2537 | 5 | -20 | down | 6415-0102 | -0.1224 | -0.0382 | -18.9433 | 0.0001 | -0.0004 | 0.0001 | 0.0004 |
| 2537 | 6 | -30 | down | 6415-0102 | -0.128 | -0.0341 | -28.5767 | -0.0054 | 0.0037 | 0.0054 | 0.0037 |
| 2537 | 7 | -40 | down | 6415-0102 | -0.1382 | -0.0267 | -38.7367 | -0.0157 | 0.011 | 0.0157 | 0.011 |
| 2537 | 8 | -30 | up | 6415-0102 | -0.1282 | -0.0337 | -28.94 | -0.0056 | 0.0041 | 0.0056 | 0.0041 |
| 2537 | 9 | -20 | up | 6415-0102 | -0.1219 | -0.0379 | -18.9333 | 0.0006 | -0.0002 | 0.0006 | 0.0002 |
| 2537 | 10 | -10 | up | 6415-0102 | -0.1194 | -0.0396 | -9.0567 | 0.0032 | -0.0019 | 0.0032 | 0.0019 |
| 2537 | 11 | 0 | up | 6415-0102 | -0.1189 | -0.0398 | 1.02 | 0.0036 | -0.002 | 0.0036 | 0.002 |
| 2537 | 12 | 10 | up | 6415-0102 | -0.1203 | -0.0387 | 10.97 | 0.0023 | -0.0009 | 0.0023 | 0.0009 |
| 2537 | 13 | 20 | up | 6415-0102 | -0.1221 | -0.0375 | 21.26 | 0.0005 | 0.0003 | 0.0005 | 0.0003 |
| 2537 | 14 | 30 | up | 6415-0102 | -0.1235 | -0.0363 | 30.9933 | -0.001 | 0.0015 | 0.001 | 0.0015 |
| 2537 | 15 | 40 | up | 6415-0102 | -0.1239 | -0.036 | 41.0033 | -0.0013 | 0.0017 | 0.0013 | 0.0017 |
| 2537 | 16 | 50 | up | 6415-0102 | -0.1216 | -0.0374 | 51.2467 | 0.0009 | 0.0004 | 0.0009 | 0.0004 |
| 2537 | 17 | 60 | up | 6415-0102 | -0.1166 | -0.0407 | 61.11 | 0.0059 | -0.003 | 0.0059 | 0.003 |
| 2537 | 18 | 70 | up | 6415-0102 | -0.1073 | -0.0469 | 71.06 | 0.0153 | -0.0092 | 0.0153 | 0.0092 |
| 2537 | 19 | 60 | down | 6415-0102 | -0.1168 | -0.041 | 61.2167 | 0.0058 | -0.0033 | 0.0058 | 0.0033 |
| 2537 | 20 | 50 | down | 6415-0102 | -0.1221 | -0.0377 | 51.2867 | 0.0005 | 0.0001 | 0.0005 | 0.0001 |
| 2537 | 21 | 40 | down | 6415-0102 | -0.1243 | -0.0365 | 40.9833 | -0.0018 | 0.0012 | 0.0018 | 0.0012 |
| 2537 | 22 | 30 | down | 6415-0102 | -0.1244 | -0.037 | 31.08 | -0.0019 | 0.0008 | 0.0019 | 0.0008 |
| 2537 | 23 | 20 | down | 6415-0102 | -0.1228 | -0.038 | 21.0433 | -0.0003 | -0.0002 | 0.0003 | 0.0002 |
| 2537 | 1 | 20 | down | 6415-0103 | -0.1026 | 0.1036 | 21.2267 | 0 | 0 | 0 | 0 |
| 2537 | 2 | 10 | down | 6415-0103 | -0.1009 | 0.102 | 11 | 0.0017 | -0.0016 | 0.0017 | 0.0016 |
| 2537 | 3 | 0 | down | 6415-0103 | -0.0999 | 0.1014 | 1.1267 | 0.0027 | -0.0022 | 0.0027 | 0.0022 |
| 2537 | 4 | -10 | down | 6415-0103 | -0.1001 | 0.1013 | -8.94 | 0.0025 | -0.0023 | 0.0025 | 0.0023 |
| 2537 | 5 | -20 | down | 6415-0103 | -0.1026 | 0.1033 | -19.0133 | 0 | -0.0003 | 0 | 0.0003 |
| 2537 | 6 | -30 | down | 6415-0103 | -0.1079 | 0.1069 | -28.6467 | -0.0053 | 0.0033 | 0.0053 | 0.0033 |
| 2537 | 7 | -40 | down | 6415-0103 | -0.1174 | 0.1138 | -38.7067 | -0.0148 | 0.0102 | 0.0148 | 0.0102 |
| 2537 | 8 | -30 | up | 6415-0103 | -0.1081 | 0.1074 | -29.0133 | -0.0055 | 0.0037 | 0.0055 | 0.0037 |
| 2537 | 9 | -20 | up | 6415-0103 | -0.1021 | 0.1034 | -19.0567 | 0.0005 | -0.0002 | 0.0005 | 0.0002 |
| 2537 | 10 | -10 | up | 6415-0103 | -0.0998 | 0.1019 | -8.9833 | 0.0028 | -0.0017 | 0.0028 | 0.0017 |
| 2537 | 11 | 0 | up | 6415-0103 | -0.0995 | 0.1018 | 1.0733 | 0.0031 | -0.0019 | 0.0031 | 0.0019 |

… (633 more rows in the original file)

**Sheet: Linearity**

| Linearity at +20 °C, ten rev D units, 13 angles |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Deviation = reading − dividing-head angle − reading at 0°. Dividing head uncertainty 0.0008°. |   |   |   |   |   |   |   |   |
| serial | head ° | A reading | B reading | A deviation | B deviation | serial | A largest | B largest |
| 6415-0171 | -15 | -15.0005 | -14.9985 | -0.0013 | 0.0021 | 6415-0171 | 0.0026 | 0.0021 |
| 6415-0171 | -12.5 | -12.4998 | -12.5003 | -0.0006 | 0.0003 | 6415-0172 | 0.0025 | 0.002 |
| 6415-0171 | -10 | -10.0016 | -10.0014 | -0.0024 | -0.0008 | 6415-0173 | 0.0041 | 0.0019 |
| 6415-0171 | -7.5 | -7.5004 | -7.5013 | -0.0012 | -0.0007 | 6415-0174 | 0.0022 | 0.0029 |
| 6415-0171 | -5 | -5.0011 | -5.0009 | -0.0019 | -0.0003 | 6415-0175 | 0.0021 | 0.0018 |
| 6415-0171 | -2.5 | -2.4998 | -2.5019 | -0.0006 | -0.0013 | 6415-0176 | 0.0043 | 0.0025 |
| 6415-0171 | 0 | 0.0008 | -0.0006 | 0 | 0 | 6415-0177 | 0.0049 | 0.002 |
| 6415-0171 | 2.5 | 2.5001 | 2.5002 | -0.0007 | 0.0008 | 6415-0178 | 0.0024 | 0.0021 |
| 6415-0171 | 5 | 4.9982 | 4.9993 | -0.0026 | -0.0001 | 6415-0179 | 0.0043 | 0.0067 |
| 6415-0171 | 7.5 | 7.4997 | 7.4997 | -0.0011 | 0.0003 | 6415-0180 | 0.0055 | 0.0022 |
| 6415-0171 | 10 | 9.999 | 10.0008 | -0.0018 | 0.0014 |   |   |   |
| 6415-0171 | 12.5 | 12.4997 | 12.4994 | -0.0011 | -0 | mean | 0.0035 | 0.0026 |
| 6415-0171 | 15 | 15.0017 | 14.9979 | 0.0009 | -0.0015 | s.d. | 0.0013 | 0.0015 |
| 6415-0172 | -15 | -15.0015 | -14.9984 | -0.0015 | 0.0013 | largest | 0.0055 | 0.0067 |
| 6415-0172 | -12.5 | -12.4983 | -12.4995 | 0.0017 | 0.0002 | mean + 3.981 s.d. | 0.0085 | 0.0085 |
| 6415-0172 | -10 | -9.9983 | -10.0007 | 0.0017 | -0.001 |   |   |   |
| 6415-0172 | -7.5 | -7.4975 | -7.5001 | 0.0025 | -0.0004 | ATP limit + uncertainty | 0.009 |   |
| 6415-0172 | -5 | -4.9981 | -5.0003 | 0.0019 | -0.0006 | ATP step 50 reads five angles only. 0.010° leaves 0.001° for the angles between. |   |   |
| 6415-0172 | -2.5 | -2.499 | -2.5006 | 0.001 | -0.0009 |   |   |   |
| 6415-0172 | 0 | 0 | 0.0003 | 0 | 0 |   |   |   |
| 6415-0172 | 2.5 | 2.5011 | 2.5011 | 0.0011 | 0.0008 |   |   |   |
| 6415-0172 | 5 | 5.0016 | 5.0002 | 0.0016 | -0.0001 |   |   |   |
| 6415-0172 | 7.5 | 7.5008 | 7.5006 | 0.0008 | 0.0003 |   |   |   |
| 6415-0172 | 10 | 10.0013 | 10.0016 | 0.0013 | 0.0013 |   |   |   |
| 6415-0172 | 12.5 | 12.5015 | 12.501 | 0.0015 | 0.0007 |   |   |   |
| 6415-0172 | 15 | 15.0013 | 14.9983 | 0.0013 | -0.002 |   |   |   |
| 6415-0173 | -15 | -15.0013 | -15.002 | -0.0013 | -0.0019 |   |   |   |
| 6415-0173 | -12.5 | -12.5014 | -12.5002 | -0.0014 | -0.0001 |   |   |   |
| 6415-0173 | -10 | -10.0014 | -10.0004 | -0.0014 | -0.0003 |   |   |   |
| 6415-0173 | -7.5 | -7.5017 | -7.5001 | -0.0017 | 0 |   |   |   |
| 6415-0173 | -5 | -5.002 | -5.0007 | -0.002 | -0.0006 |   |   |   |
| 6415-0173 | -2.5 | -2.5016 | -2.5003 | -0.0016 | -0.0002 |   |   |   |
| 6415-0173 | 0 | 0 | -0.0001 | 0 | 0 |   |   |   |
| 6415-0173 | 2.5 | 2.4972 | 2.5007 | -0.0028 | 0.0008 |   |   |   |
| 6415-0173 | 5 | 4.9963 | 4.9986 | -0.0037 | -0.0013 |   |   |   |
| 6415-0173 | 7.5 | 7.4959 | 7.4994 | -0.0041 | -0.0005 |   |   |   |
| 6415-0173 | 10 | 9.9969 | 9.9989 | -0.0031 | -0.001 |   |   |   |
| 6415-0173 | 12.5 | 12.4974 | 12.4997 | -0.0026 | -0.0002 |   |   |   |
| 6415-0173 | 15 | 15.002 | 15.0015 | 0.002 | 0.0016 |   |   |   |
| 6415-0174 | -15 | -15.0017 | -14.9988 | -0.0018 | 0.0018 |   |   |   |
| 6415-0174 | -12.5 | -12.5001 | -12.502 | -0.0002 | -0.0014 |   |   |   |
| 6415-0174 | -10 | -10.0004 | -10.0023 | -0.0005 | -0.0017 |   |   |   |
| 6415-0174 | -7.5 | -7.5001 | -7.503 | -0.0002 | -0.0024 |   |   |   |
| 6415-0174 | -5 | -5.0009 | -5.0017 | -0.001 | -0.0011 |   |   |   |
| 6415-0174 | -2.5 | -2.501 | -2.5003 | -0.0011 | 0.0003 |   |   |   |
| 6415-0174 | 0 | 0.0001 | -0.0006 | 0 | 0 |   |   |   |
| 6415-0174 | 2.5 | 2.4994 | 2.5008 | -0.0007 | 0.0014 |   |   |   |
| 6415-0174 | 5 | 4.9991 | 5.0017 | -0.001 | 0.0023 |   |   |   |
| 6415-0174 | 7.5 | 7.4991 | 7.5023 | -0.001 | 0.0029 |   |   |   |
| 6415-0174 | 10 | 9.9992 | 10.0023 | -0.0009 | 0.0029 |   |   |   |
| 6415-0174 | 12.5 | 12.4991 | 12.5016 | -0.001 | 0.0022 |   |   |   |
| 6415-0174 | 15 | 15.0023 | 14.9986 | 0.0022 | -0.0008 |   |   |   |
| 6415-0175 | -15 | -14.9993 | -14.9991 | 0 | 0.0008 |   |   |   |
| 6415-0175 | -12.5 | -12.4997 | -12.4997 | -0.0004 | 0.0002 |   |   |   |
| 6415-0175 | -10 | -10.0005 | -9.9988 | -0.0012 | 0.0011 |   |   |   |
| 6415-0175 | -7.5 | -7.4999 | -7.4997 | -0.0006 | 0.0002 |   |   |   |
| 6415-0175 | -5 | -5.0014 | -4.9989 | -0.0021 | 0.001 |   |   |   |

… (73 more rows in the original file)

**Sheet: Cross-axis**

| Reading on the level axis while the other axis is tilted, +20 °C, six rev D units |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Share = sin(change on level axis) / sin(tilt of other axis), at ±15°. |   |   |   |   |   |   |
| serial | other axis ° | A (B tilted) | B (A tilted) | serial | A share % | B share % |
| 6415-0171 | -15 | -0.046 | 0.0373 | 6415-0171 | 0.3136 | 0.2515 |
| 6415-0171 | -10 | -0.0305 | 0.0255 | 6415-0172 | 0.2239 | 0.377 |
| 6415-0171 | -5 | -0.0157 | 0.0136 | 6415-0174 | 0.4228 | 0.1281 |
| 6415-0171 | 0 | 0.0005 | 0.0006 | 6415-0175 | 0.1834 | 0.4383 |
| 6415-0171 | 5 | 0.0155 | -0.0128 | 6415-0178 | 0.3641 | 0.2933 |
| 6415-0171 | 10 | 0.0306 | -0.0254 | 6415-0180 | 0.2745 | 0.3385 |
| 6415-0171 | 15 | 0.0455 | -0.0367 |   |   |   |
| 6415-0172 | -15 | 0.0329 | -0.0557 | mean | 0.3008 |   |
| 6415-0172 | -10 | 0.0219 | -0.0376 | largest | 0.4383 |   |
| 6415-0172 | -5 | 0.0107 | -0.0187 | ATP limit + uncert. | 0.52 |   |
| 6415-0172 | 0 | -0.0003 | 0.0002 | Every unit is checked (step 55), so the limit plus uncertainty governs: 0.52 %, published as 0.55 %. |   |   |
| 6415-0172 | 5 | -0.0116 | 0.0189 | 0.55 % at 15° of tilt, deg |   | 0.0816 |
| 6415-0172 | 10 | -0.0217 | 0.0373 |   |   |   |
| 6415-0172 | 15 | -0.0327 | 0.056 |   |   |   |
| 6415-0174 | -15 | -0.0626 | -0.0171 |   |   |   |
| 6415-0174 | -10 | -0.042 | -0.012 |   |   |   |
| 6415-0174 | -5 | -0.0211 | -0.0059 |   |   |   |
| 6415-0174 | 0 | 0.0001 | -0.0006 |   |   |   |
| 6415-0174 | 5 | 0.0211 | 0.0058 |   |   |   |
| 6415-0174 | 10 | 0.0417 | 0.0121 |   |   |   |
| 6415-0174 | 15 | 0.0628 | 0.0184 |   |   |   |
| 6415-0175 | -15 | -0.026 | 0.0644 |   |   |   |
| 6415-0175 | -10 | -0.0182 | 0.0442 |   |   |   |
| 6415-0175 | -5 | -0.0089 | 0.0221 |   |   |   |
| 6415-0175 | 0 | -0.0005 | -0.0002 |   |   |   |
| 6415-0175 | 5 | 0.0088 | -0.022 |   |   |   |
| 6415-0175 | 10 | 0.0184 | -0.044 |   |   |   |
| 6415-0175 | 15 | 0.0267 | -0.0652 |   |   |   |
| 6415-0178 | -15 | 0.0537 | -0.0434 |   |   |   |
| 6415-0178 | -10 | 0.0359 | -0.0284 |   |   |   |
| 6415-0178 | -5 | 0.0178 | -0.014 |   |   |   |
| 6415-0178 | 0 | -0.0003 | -0.0001 |   |   |   |
| 6415-0178 | 5 | -0.0179 | 0.015 |   |   |   |
| 6415-0178 | 10 | -0.0348 | 0.029 |   |   |   |
| 6415-0178 | 15 | -0.0533 | 0.0434 |   |   |   |
| 6415-0180 | -15 | -0.0399 | 0.0488 |   |   |   |
| 6415-0180 | -10 | -0.0266 | 0.034 |   |   |   |
| 6415-0180 | -5 | -0.0135 | 0.016 |   |   |   |
| 6415-0180 | 0 | 0.0008 | 0.0007 |   |   |   |
| 6415-0180 | 5 | 0.0137 | -0.0169 |   |   |   |
| 6415-0180 | 10 | 0.0258 | -0.0324 |   |   |   |
| 6415-0180 | 15 | 0.0403 | -0.0495 |   |   |   |

**Sheet: Span**

| Span against temperature at ±10°, four rev D units, both axes |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Span change % = sin(half the difference of the two readings) / sin 10° − 1. |   |   |   |   |   |   |   |   |   |   |
| serial | axis | set °C | at +10° | at −10° | span change % | set °C | −30 | −20 | 0 | +50 |
| 6415-0173 | A | -30 | 9.9852 | -9.9852 | -0.1465 | mean % | -0.147 | -0.1012 | -0.0495 | 0.0765 |
| 6415-0173 | B | -30 | 9.9854 | -9.9854 | -0.1445 | largest size % | 0.1653 | 0.1168 | 0.0614 | 0.0891 |
| 6415-0173 | A | -20 | 9.9888 | -9.9888 | -0.1109 | s.d. at −30 °C % | 0.0137 |   |   |   |
| 6415-0173 | B | -20 | 9.9903 | -9.9903 | -0.096 | mean + 4.354 s.d. (n = 8) % | 0.2068 |   |   |   |
| 6415-0173 | A | 0 | 9.9953 | -9.9953 | -0.0465 | Published ±0.25 %. The factory does not check span over temperature on each unit (step 40 uses one constant per lot), so the margin is wide on purpose. |   |   |   |   |
| 6415-0173 | B | 0 | 9.9949 | -9.9949 | -0.0505 |   |   |   |   |   |
| 6415-0173 | A | 20 | 10 | -10 | 0 | What it does to a base that leans |   |   |   |   |
| 6415-0173 | B | 20 | 10 | -10 | 0 | lean ° | typical at −30 °C | typical at +50 °C | limit 0.25 % |   |
| 6415-0173 | A | 50 | 10.0083 | -10.0083 | 0.0822 | 0.5 | -0.0007 | 0.0004 | 0.0013 |   |
| 6415-0173 | B | 50 | 10.0077 | -10.0077 | 0.0762 | 1 | -0.0015 | 0.0008 | 0.0025 |   |
| 6415-0176 | A | -30 | 9.9833 | -9.9833 | -0.1653 | 2 | -0.0029 | 0.0015 | 0.005 |   |
| 6415-0176 | B | -30 | 9.9847 | -9.9847 | -0.1514 | 4.8 | -0.0071 | 0.0037 | 0.012 |   |
| 6415-0176 | A | -20 | 9.9882 | -9.9882 | -0.1168 |   |   |   |   |   |
| 6415-0176 | B | -20 | 9.9895 | -9.9895 | -0.1039 |   |   |   |   |   |
| 6415-0176 | A | 0 | 9.9938 | -9.9938 | -0.0614 |   |   |   |   |   |
| 6415-0176 | B | 0 | 9.9948 | -9.9948 | -0.0515 |   |   |   |   |   |
| 6415-0176 | A | 20 | 10 | -10 | 0 |   |   |   |   |   |
| 6415-0176 | B | 20 | 10 | -10 | 0 |   |   |   |   |   |
| 6415-0176 | A | 50 | 10.009 | -10.009 | 0.0891 |   |   |   |   |   |
| 6415-0176 | B | 50 | 10.0081 | -10.0081 | 0.0802 |   |   |   |   |   |
| 6415-0177 | A | -30 | 9.9863 | -9.9863 | -0.1356 |   |   |   |   |   |
| 6415-0177 | B | -30 | 9.9877 | -9.9877 | -0.1218 |   |   |   |   |   |
| 6415-0177 | A | -20 | 9.9909 | -9.9909 | -0.0901 |   |   |   |   |   |
| 6415-0177 | B | -20 | 9.9914 | -9.9914 | -0.0851 |   |   |   |   |   |
| 6415-0177 | A | 0 | 9.9952 | -9.9952 | -0.0475 |   |   |   |   |   |
| 6415-0177 | B | 0 | 9.996 | -9.996 | -0.0396 |   |   |   |   |   |
| 6415-0177 | A | 20 | 10 | -10 | 0 |   |   |   |   |   |
| 6415-0177 | B | 20 | 10 | -10 | 0 |   |   |   |   |   |
| 6415-0177 | A | 50 | 10.0069 | -10.0069 | 0.0683 |   |   |   |   |   |
| 6415-0177 | B | 50 | 10.0064 | -10.0064 | 0.0633 |   |   |   |   |   |
| 6415-0179 | A | -30 | 9.9838 | -9.9838 | -0.1604 |   |   |   |   |   |
| 6415-0179 | B | -30 | 9.9848 | -9.9848 | -0.1505 |   |   |   |   |   |
| 6415-0179 | A | -20 | 9.9891 | -9.9891 | -0.1079 |   |   |   |   |   |
| 6415-0179 | B | -20 | 9.99 | -9.99 | -0.099 |   |   |   |   |   |
| 6415-0179 | A | 0 | 9.9948 | -9.9948 | -0.0515 |   |   |   |   |   |
| 6415-0179 | B | 0 | 9.9952 | -9.9952 | -0.0475 |   |   |   |   |   |
| 6415-0179 | A | 20 | 10 | -10 | 0 |   |   |   |   |   |
| 6415-0179 | B | 20 | 10 | -10 | 0 |   |   |   |   |   |
| 6415-0179 | A | 50 | 10.0082 | -10.0082 | 0.0812 |   |   |   |   |   |
| 6415-0179 | B | 50 | 10.0072 | -10.0072 | 0.0713 |   |   |   |   |   |

**Sheet: Noise**

| Noise against averaging window, three rev D units, A axis, eight hours on the pier |   |   |   |   |   |
|---|---|---|---|---|---|
| Noise = standard deviation between neighboring windows ÷ √2 (Allan deviation), so slow wander over the night does not inflate it. Wander is listed on its own. |   |   |   |   |   |
| window, s | 0172 | 0175 | 0179 | mean | random-only law |
| 1 | 0.0004 | 0.0004 | 0.0004 | 0.0004 | 0.0004 |
| 10 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 |
| 60 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 |
| 300 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0 |
| 600 | 0.0001 | 0.0001 | 0.0002 | 0.0001 | 0 |
| Wander: s.d. of 60 s means over 8 h | 0.0004 | 0.0004 | 0.0006 | 0.0004 |   |
| P3 said 0.00002° with 300 s averaging. That is the random-only law (last column): 0.0004 ÷ √300. The data stop improving near 60 s and sit at 0.0001° at 300 s. |   |   |   |   |   |
| ATP step 80 rejects a unit above 0.0007° (s.d. of 60 readings, 1 s window). Published limit 0.0008° adds 0.0001° for repeatability of that check (my allowance; Jean's procedure gives no uncertainty for station 6). |   |   |   |   |   |

**Sheet: Warm-up**

| Reading after switch-on minus settled reading, A axis, four rev D units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each entry is the mean of 10 switch-ons. Test covered −20, +20 and +50 °C only, A axis only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| seconds | 0172 -20 | 0174 -20 | 0176 -20 | 0180 -20 | 0172 +20 | 0174 +20 | 0176 +20 | 0180 +20 | 0172 +50 | 0174 +50 | 0176 +50 | 0180 +50 | mean −20 | mean +20 | mean +50 |
| 1 | -0.0086 | -0.008 | -0.0096 | -0.009 | -0.0068 | -0.0066 | -0.0078 | -0.0072 | -0.0056 | -0.0053 | -0.0062 | -0.0058 | -0.0088 | -0.0071 | -0.0057 |
| 2 | -0.0082 | -0.0075 | -0.009 | -0.0084 | -0.0063 | -0.0062 | -0.0073 | -0.0066 | -0.0049 | -0.0049 | -0.0057 | -0.0053 | -0.0083 | -0.0066 | -0.0052 |
| 5 | -0.0074 | -0.007 | -0.0087 | -0.0078 | -0.0059 | -0.0055 | -0.0066 | -0.006 | -0.0046 | -0.0043 | -0.0052 | -0.0046 | -0.0077 | -0.006 | -0.0047 |
| 10 | -0.0072 | -0.0071 | -0.0083 | -0.0075 | -0.0056 | -0.0054 | -0.0064 | -0.0059 | -0.0042 | -0.004 | -0.0051 | -0.0044 | -0.0075 | -0.0058 | -0.0044 |
| 20 | -0.007 | -0.0066 | -0.008 | -0.0072 | -0.0053 | -0.005 | -0.0061 | -0.0055 | -0.004 | -0.0039 | -0.0048 | -0.0043 | -0.0072 | -0.0055 | -0.0043 |
| 30 | -0.0067 | -0.0062 | -0.0076 | -0.007 | -0.0052 | -0.0049 | -0.006 | -0.0052 | -0.0039 | -0.0037 | -0.0046 | -0.0041 | -0.0069 | -0.0053 | -0.0041 |
| 60 | -0.0059 | -0.0056 | -0.0069 | -0.0064 | -0.0046 | -0.0042 | -0.0053 | -0.0049 | -0.0033 | -0.0033 | -0.004 | -0.0037 | -0.0062 | -0.0048 | -0.0036 |
| 120 | -0.0046 | -0.0043 | -0.0054 | -0.0048 | -0.0035 | -0.0032 | -0.004 | -0.0037 | -0.0026 | -0.0025 | -0.0031 | -0.0029 | -0.0048 | -0.0036 | -0.0028 |
| 180 | -0.0035 | -0.0035 | -0.0042 | -0.0038 | -0.0028 | -0.0026 | -0.0033 | -0.003 | -0.0021 | -0.0019 | -0.0025 | -0.0023 | -0.0037 | -0.0029 | -0.0022 |
| 300 | -0.0022 | -0.0019 | -0.0024 | -0.0022 | -0.0018 | -0.0017 | -0.0021 | -0.0019 | -0.0013 | -0.0013 | -0.0014 | -0.0013 | -0.0022 | -0.0019 | -0.0013 |
| 450 | -0.0013 | -0.0011 | -0.0013 | -0.0011 | -0.0009 | -0.0009 | -0.0009 | -0.0008 | -0.0007 | -0.0006 | -0.0008 | -0.0009 | -0.0012 | -0.0009 | -0.0008 |
| 600 | -0.0006 | -0.0004 | -0.0008 | -0.0007 | -0.0004 | -0.0004 | -0.0005 | -0.0006 | -0.0003 | -0.0003 | -0.0004 | -0.0005 | -0.0007 | -0.0005 | -0.0004 |
| 900 | -0.0002 | -0.0003 | -0.0001 | -0.0002 | 0.0001 | -0.0001 | -0.0002 | -0.0003 | -0.0001 | -0.0002 | -0.0002 | -0.0002 | -0.0002 | -0.0001 | -0.0002 |
| 1200 | -0.0001 | -0.0001 | 0 | 0 | -0.0001 | 0.0001 | -0.0001 | -0 | -0.0001 | 0.0001 | -0.0001 | 0 | -0 | -0 | -0 |
| 1800 | -0 | 0.0001 | 0.0001 | 0.0001 | -0.0001 | -0.0001 | 0 | 0.0002 | -0 | 0 | -0.0002 | -0 | 0.0001 | 0 | -0 |
| 2700 | 0.0002 | 0.0001 | -0 | -0.0001 | -0.0001 | -0.0001 | 0 | -0.0002 | 0 | 0 | 0 | 0.0001 | 0 | -0.0001 | 0 |
| 3600 | 0.0002 | 0.0001 | 0 | 0.0001 | -0.0002 | 0.0001 | -0 | 0 | 0.0001 | -0 | -0 | -0 | 0.0001 | -0 | -0 |
| First moment every unit is within 0.001° at every temperature: 600 s (450 s still shows 0.0013°). Within 0.0005°: 900 s. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P3 gave 1 s. That is the time to the first reply (0.8 s), not the time to a settled reading. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shift of the 30 s offset |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| −20 minus +20 | -0.0016 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| +50 minus +20 | 0.0012 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| full swing | 0.0028 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Switched**

| Power on 30 s each hour, read at 30 s, window 10 s, +20 °C, A axis |   |   |   |   |   |
|---|---|---|---|---|---|
| cycle | 6415-0172 | 6415-0174 | 6415-0176 | 6415-0180 |   |
| 1 | -0.0049 | -0.0049 | -0.006 | -0.0052 |   |
| 2 | -0.005 | -0.0047 | -0.0061 | -0.0056 |   |
| 3 | -0.0054 | -0.0053 | -0.006 | -0.0054 |   |
| 4 | -0.0048 | -0.0048 | -0.0059 | -0.0055 |   |
| 5 | -0.0055 | -0.0044 | -0.0061 | -0.0055 |   |
| 6 | -0.0051 | -0.0046 | -0.006 | -0.005 |   |
| 7 | -0.0052 | -0.0047 | -0.0062 | -0.0056 |   |
| 8 | -0.0047 | -0.0044 | -0.006 | -0.0052 |   |
| 9 | -0.0046 | -0.0048 | -0.0057 | -0.0053 |   |
| 10 | -0.0053 | -0.0049 | -0.0062 | -0.0055 |   |
| 11 | -0.0051 | -0.0049 | -0.0057 | -0.0049 |   |
| 12 | -0.0056 | -0.0045 | -0.0058 | -0.0055 |   |
| mean | -0.0051 | -0.0047 | -0.006 | -0.0053 | -0.0053 |
| s.d. | 0.0003 | 0.0003 | 0.0002 | 0.0002 |   |
| half range | 0.0005 | 0.0005 | 0.0003 | 0.0003 | 0.0005 |
| The offset is large but steady. A site that always reads at the same instant, and takes its zero the same way, loses only the half range, about ±0.0005°. |   |   |   |   |   |

… (10 more sheets in the original file: Drift, Power and cable, Correction, Alarm budget, Recalibration, Assumptions, Chamber raw, Plate raw, Noise blocks, Noise raw)

## Note\_to\_Carolyn\_MAN-6415.docx

[Open the file](output/Note_to_Carolyn_MAN-6415.docx) · Word document, 39 KB

**MAN-6415 Rev A: what moved from P3, and what needs you before the 24th**

To: Carolyn Yazzie  April 20, 2026  Internal. Do not forward to Logan.

**The manual is ready to print, but the 6415 we ship does not meet Logan’s clause 2.3.B, and we claim approvals we do not hold.** Please call Logan before he builds his package around P3.

##### Before this goes to Logan

1.  **His clause: 0.010° from −30 to +50 °C. We miss it at −30 °C.** All ten units of the present build went past it (0.0101 to 0.0134°). I can promise 0.010° from −20 °C and 0.020° from −30 °C. My advice: tell him now, and have him ask the owner to accept that, plus the logger correction in section 10.2. It left 0.0024° or less on those ten units, as typical performance. A better route for later: re-fit the factory correction with a −30 °C soak. On Sven’s data that gives 0.007° at worst. It is only arithmetic until Jean tries it, so do not offer it yet.

2.  **CE and FCC.** P3 claims both. The EMC test is booked for the week of May 18, after the first shipments. I print no approval. Lauren should pull P3 today and tell everyone who has it. You need to decide, with the test lab or counsel, whether the twelve can ship first.

3.  **Our own test cannot see item 1.** ATP step 60 checks zero only at −20, +20 and +50 °C, where the correction is exact by design. Ask Jean to add −30 and 0 °C soaks, at least for Logan’s twelve. Until then the 0.020° promise rests on ten units from one lot, and a unit at the very edge of step 60 could reach 0.022°.

4.  **ECN-2291 should be reopened.** It was closed as “no change expected”. The new die attach doubled the temperature movement and made early drift about 2.6 times faster.

5.  **Logan’s demo unit, 0104, is the old build.** It will look about twice as steady in the cold as what he receives. Tell him, and swap it.

##### What changed from P3

[TABLE]

Range, supply voltage, output and 32 units a line stand. The 1,200 m cable figure stays only as a guide for data. Span change with temperature (±0.25 % max) is new.

##### What I decided, and why

- **Only lot 2606 feeds the spec,** because it is the only build we may sell. I took the tilt of the chamber plate out of every reading first. Sven’s Table 2 does not.

- **Limits** cover 99 % of units at 95 % confidence, or the test limit plus its uncertainty where every unit is tested. They are wider than the worst unit seen, on purpose.

- **Other answers Logan will not like:** 2 s on-time is too short (use 30 s). Twelve units on one 12 V line fail: the last gets 5.4 V and needs 9 (add a 24 V converter). Amber 0.010° and red 0.020° will false-alarm in winter. The brackets do need leveling.

- **Assumed, please have checked:** cable 02-422 at 0.055 Ω a meter for each wire, half the battery capacity in deep cold, a converter at 85 %. Warm-up, switching and drift were tested on A only. Logan’s lean is on B, so B should be run.
