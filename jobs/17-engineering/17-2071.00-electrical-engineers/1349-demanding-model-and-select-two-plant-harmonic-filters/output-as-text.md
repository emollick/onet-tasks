# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Harlem\_Bend\_filter\_report.pdf

[Open the file](output/Harlem_Bend_filter_report.pdf) · PDF, 356 KB

```
--- page 1 of 6 ---
Harlem Bend harmonic filters, issue 1, 16 October 2026
Page 1
Harmonic filters for bus A and bus B
Study and release for Harlem Bend Strip & Tube LLC. Pruett-Lathrop Electric Apparatus Co., Application Engineering. Issue 1, 16 October 2026.
Build two identical filters, one on each bus: five PL-796-300 capacitor units per phase behind one set of FR-544
reactors. On last year's loads they cut the power factor adjustment on the utility bill from $475,000 to about
$26,000. They hold distortion at the drives inside the drive builder's limits and let both mills run at full load while
T2 is out. They do not reach 0.95 in the heaviest months, and your existing capacitor units cannot be used.
What was asked for
Answer
What it costs
0.95 power factor at the 69 kV
meter, every month
Not in full. 0.95 or better in six months of last year. 0.949 in
May, 0.942 in February with T2 out, and 0.917 to 0.924 from
June to September.
About $26,000 a year. No filter we can
build from stock reaches 0.95 every
month within its ratings.
Distortion at the drives inside
the limits
Yes, with both filters in. Total distortion is 6.3 % at worst
and 7.2 % with T2 out. The limit is 8 %.
Thin margin with T2 out: the 11th
harmonic reaches 3.44 % against 3.5 %.
Bus voltage can also pass the builder's
105 % at times (section 4).
Nothing the utility can act on
Yes. IEEE 519 is met, and so is the 1,500 kvar export limit.
Each filter must open when its mill
stops.
The same filter on both buses
Yes. One set of spares covers both.
Nothing.
Re-use the existing capacitor
units
No. In a filter they would see 111 % of rated voltage and
128 % of rated peak. The limits are 110 % and 120 %.
New units in place of your 12. The stock
list has no prices, so we cannot put a
figure on it here.
Both mills at full load while T2
is out
Yes, with both filters in (section 1.3).
If one filter trips, both mills drop to
65 % drive load until it is back.
Order
Part number
Per filter
Two filters
Spares
Total
Free in
stock
Capacitor unit, 300 kvar, 7.96 kV
PL-796-300
15 (5 per phase)
30
3
33
72
Reactor, 5.44 mH, set of three
FR-544
1 set
2 sets
1 set
3 sets
4 sets
Open-rack frame with neutral relay 59N
F6
1
2
0
2
3
Power factor adjustment, October 2025 to September 2026. February is shown with T2 out.
Needed now: release the order, because the stock list shows these parts as free, not as reserved; and wire a mill-stopped
contact to trip 52-CA and 52-CB during the shutdown. Until the filters are in, expect the adjustment to go on at around
$50,000 to $60,000 in a heavy month.

--- page 2 of 6 ---
Harlem Bend harmonic filters, issue 1, 16 October 2026
Page 2
1  Release: settings and operating limits
Each filter is single-tuned in ungrounded wye, tuned to order 4.54 (272 Hz) and rated 3.87 Mvar at 12.47 kV. It goes on the
bank A pad with 52-CA and on the prepared bank B pad with 52-CB. The sixth unit position in each phase stays empty.
1.1  Settings and works conditions
Item
Setting or limit
Why
59N neutral voltage
Trip at 270 V primary, 2 s
One unit out gives 402 V or more. Capacitor tolerance alone gives
131 V at most. With one unit out the 5th harmonic current rises to
102 A, or 158 A with T2 out, so the filter must trip and not only
alarm.
5th harmonic current,
each phase
Alarm at 85 A, trip at 90 A, 10-minute
average
FR-544 limit is 90 A. This needs a relay or meter on the filter
feeder that reads the 5th. It is not part of frame F6.
Total current
Pickup 250 A rms, time delayed
Highest duty is 216 A. FR-544 limit is 260 A. Short-circuit settings
belong with your relay coordination.
Bus voltage
Alarm at 13.09 kV, 10-minute average
105 % of 12.47 kV: the top of the drive builder's range and our
duty basis. See section 4.
Leading kvar, each main
Open that bus's filter at 700 kvar
leading, 10 s
Back-up to the mill-stopped trip. Two buses at 700 kvar stay under
1,500 kvar.
Re-closing
Not within 5 minutes of opening
The units need that time to discharge.
Matching, at our works
Measured C x L of the two filters within
3 % of each other
Cuts the highest 5th current with T2 out from 89 A to 79 A. We
pick the units to suit; it costs nothing.
1.2  Running rules
1. Close a filter only when its main reads at least 4,000 kvar lagging with that filter open. That is about 45 % drive load.
2. Open a filter when its mill stops. With both mills down and both filters left in, the plant would send about 8,500 kvar to
the utility and bus voltage would reach 107 %.
3. End the rule that holds Mill 1 at 60 %. It belonged to bank A.
4. If a filter is lost in the normal arrangement, hold that mill's drives to 35 %. The other mill is not affected. At full load that
bus would be over the drive builder's limits, as it is today, and if filter A is the one left it would run 2 % over its 5th
harmonic limit.
5. Do not close a filter with a fuse blown or a unit missing. Notify System Dispatch before each filter is first energized.
1.3  T2 outage, three weeks from February 8
1. Make the transfer with both mills down and both filters open. Tie closed, everything on T1.
2. Start Mill 1 and close filter A at 4,000 kvar on 52-1A. Start Mill 2 and close filter B when 52-1A again reads 4,000 kvar.
Keep both mills at or below 65 % drive load until both filters are in.
3. Run both filters for as long as both mills run. Full load is then allowed. Keep the normal motor load on; below about 85 %
of it the 11th passes 3.5 %.
4. If one mill stops, open one filter. If one filter trips, bring both mills to 65 % drive load within 10 minutes. With no filter,
stop the drives: the 5th would reach 11 % and voltage could fall below 95 %.
5. T1 carries about 18 MVA, above its 15 MVA self-cooled rating, so its first stage of fans must be working. Bus A main carries
about 820 A of 1,200 A.
The same rules hold if T1 is out and T2 carries the plant (case T4).

--- page 3 of 6 ---
Harlem Bend harmonic filters, issue 1, 16 October 2026
Page 3
2  The model
The model is a positive-sequence nodal network built to our practice AE-07, issue 5. It has the utility, both transformers, the
running motors, the drives as current sources and the utility's ambient distortion. We took two inputs from your recorders
instead of from tables.
Strength of the 69 kV system. The utility letter gives 1,240 MVA for rating switchgear and 410 MVA as the minimum, but no
normal level. Closing bank A on September 13 rang the system at 370.4 Hz. With the bank at its tested 3.0 % above
nameplate, and T1 and the running motors taken out, that gives 527 MVA. Every filter case was run at 410, 527 and
1,240 MVA.
Figure 1. Bank A current after closing, September 13, 06:12 (phases B and C combined, so ground current is excluded).
Drive harmonics. We used only the hours with bank A out, because the bank multiplies the 5th and 7th. About a tenth of the
drives' harmonic current flows into the motors and never reaches the recorder, so we added it back. The 5th is 21.8 % of drive
current for Mill 1 and 21.2 % for Mill 2. The drive manual's typical figure is 17.5 %. Together the mills inject 155 A of 5th at full
load, the same as the highest 10-minute value recorded.
Check. At 527 MVA the model gives 10.5 % of 7th on bus A with bank A in and Mill 1 at 60 %. The recorder's highest was
10.9 %. The same case gives 7.3 % at 410 MVA and 38 % at 1,240 MVA, so the 527 MVA figure is well supported.
Why bank A keeps blowing fuses. Bank A and the system resonate between the 5th and 7th. With Mill 1 at 60 %, its units
carried 126 % of rated current on average and 139 % at most, and peak voltage reached 126 %. The limits are 135 % and
120 %. Replacing fuses will not cure that. Leave it tagged out.
Figure 2. Impedance seen by the drives. A peak on a harmonic order multiplies that harmonic. Right: filters with more kvar move the T2-out peak
onto the 3rd.

--- page 4 of 6 ---
Harlem Bend harmonic filters, issue 1, 16 October 2026
Page 4
3  Distortion at the drives
Both mills are at full load. Each figure is the highest over the three fault levels, both buses and every combination of capacitor
(0 to +5 %) and reactor (±3 %) tolerance in the two filters. Mill 1, Mill 2 and the utility's own distortion are added by size, as if
they always line up.
% of 12.47 kV
3
5
7
11
13
17
19
23
25
Total
No filters (B1)
0.48
8.78
4.88
5.41
4.42
3.54
2.88
2.32
1.97
13.42
Filters, normal (N1 to N4)
1.11
2.42
2.40
3.10
2.59
2.11
1.73
1.41
1.20
6.33
Filters, T2 out (T1 to T3)
2.44
2.36
2.53
3.44
2.89
2.40
1.95
1.58
1.34
7.21
Filters, T1 out (T4)
2.36
2.36
2.53
3.42
2.87
2.39
1.95
1.57
1.33
7.16
Drive builder limit
3.5
3.5
3.5
3.5
3.5
3.5
3.5
3.5
3.5
8.0
Figure 3. Highest voltage distortion by harmonic order.
Adding by size overstates some orders. Your recorders show the 5th, 7th, 17th and 19th of the two mills working against each
other, because Mill 1's rectifier transformers are delta-delta and Mill 2's are delta-wye. That is why the recorders show at
most 9.4 % total on bus A today when the table shows 13.4 %. No phase angles were recorded, so we do not rely on it. The
11th and 13th do add in full, and there the margin is as thin as the table says.
Expect the bus A recorder to read about 5.4 % total distortion at full load in the normal arrangement (case E1), and about
5.0 % with T2 out (E2). If it reads above the table, stop and call us.
4  At the utility's meter
Harmonic current. IEEE Std 519-2022 at the 69 kV delivery point. Maximum demand load current is 136 A with the filters in
service, so Isc/IL is 25 at 410 MVA and 32 at 527 MVA.
% of demand current
3
5
7
11
13
17
19
23
25
TDD
Normal, 410 MVA (N1)
1.22
4.77
3.41
3.03
2.16
1.39
1.01
0.67
0.52
7.31
Normal, 527 MVA (N2)
1.11
5.19
3.63
3.21
2.28
1.47
1.07
0.71
0.55
7.81
Normal, 814 MVA (N4)
1.00
5.83
3.95
3.46
2.45
1.58
1.15
0.76
0.59
8.56
T2 out, 527 MVA (T2)
2.01
3.59
2.73
2.49
1.78
1.15
0.84
0.56
0.43
6.02
Limit, Isc/IL 20 to 50
7.0
7.0
7.0
3.5
3.5
2.5
2.5
1.0
1.0
8.0
Normal, 1,240 MVA (N3)
0.94
6.32
4.19
3.63
2.58
1.66
1.20
0.80
0.62
9.13
Limit, Isc/IL 50 to 100
10.0
10.0
10.0
4.5
4.5
4.0
4.0
1.5
1.5
12.0
These are full-load peaks with both mills added by size. The standard tests the weekly 95th percentile, which your recorders
put at 93 % of the peak. The tightest point is just under 815 MVA, where the limit steps from 8 to 12 %: TDD is 8.6 % at the
peak and 7.9 % on the weekly basis. With the mills' 5th and 7th opposing, as recorded, it is 4.6 %.

--- page 5 of 6 ---
Harlem Bend harmonic filters, issue 1, 16 October 2026
Page 5
Harmonic voltage at 69 kV, with the utility's own distortion included, is 3.5 % total and 1.8 % for any one order. The limits are
5 % and 3 %. Without filters the same sum gives 6.8 % and 4.7 %.
Kvar export. Mill 1 down with filter A left in would export about 1,540 kvar, over the 1,500 kvar limit. Both mills down with
both filters in would export 8,530 kvar. With the rules in section 1.2 the plant stays lagging at all times in the two recorded
weeks.
Delivery voltage. The filters take about 8 Mvar of lagging load off the 69 kV line, and its voltage will rise. With the source as it
was in the two recorded weeks, we expect 71.9 to 73.3 kV at the meter, against the utility's normal range of 71.2 to 72.5 kV.
Inside that range the 12.47 kV buses stay at or below 104.6 %. If the voltage behaves as it did in September, the buses pass
the drive builder's 105 % for 7 to 9 % of running time and reach 105.8 %. We ask WMT&L to hold its range. Leave the
transformer taps on nominal. One step up would cure it from your side but would cost about $16,000 a year in power factor
and take 2.5 % off the voltage while T2 is out.
5  Filter component duty
The 12.47 kV bus is at 105 % and tolerances are at their worst. Every item is inside its limit.
Per phase
Normal (N1)
T2 out (T1)
T2 out, matched (T5)
Limit
Reactor, 60 Hz current, A
198
198
198
240
Reactor, 5th harmonic current, A
79.6
89.0
79.3
90
Reactor, other orders, A rms
28
36
36
80
Reactor, total current, A rms
213
216
214
260
Capacitor, rms voltage, % of rating
100.5 %
100.6 %
100.6 %
110 %
Capacitor, peak voltage
112.5 %
115.3 %
114.1 %
120 %
Capacitor, rms current
113.1 %
114.5 %
113.7 %
135 %
Capacitor, kvar
108.3 %
108.8 %
108.7 %
135 %
The tight item is the 5th harmonic current with T2 out. The filter tuned nearer to the 5th takes more than its share.
Unmatched, it goes over 90 A if the utility's ambient is 1.5 times the letter (93 A), and just touches it if both mills' highest
recorded values coincide (90.0 A). Matched within 3 %, those become 83 A and 80 A. That is why matching is a release
condition.
The capacitors run at about 100 % of rated voltage with the bus at 105 %. The 110, 120 and 135 % limits are the IEEE Std 18
overload limits.
6  Why this build and not another
We ran every capacitor and reactor pair in stock, one to six units per phase, in both arrangements (workbook sheet 7). One
build passes both. The nearest others, all with FR-544:
Units per phase
Mvar
each
T2 out: top
order, %
T2 out:
5th, A
Lowest
PF
PF cost a
year
Result
5 x PL-796-300 (release)
3.87
3.44 (11th)
89
0.917
$24,700
Passes everything
6 x PL-796-300
4.69
6.27 (3rd)
72
0.952
$0
Fails: 3rd; reactor 60 Hz limit, 0.3 % over
5 x PL-832-400
4.78
6.06 (3rd)
71
0.956
$0
Fails: 3rd; reactor 60 Hz limit, 2 % over
6 x PL-954-400
4.34
6.16 (3rd)
77
0.938
$6,900
Passes normal. Fails on the 3rd, T2 out
4 x PL-796-400
4.14
4.39 (3rd)
81
0.929
$13,700
Passes normal. Fails on the 3rd, T2 out
4 x PL-832-400
3.77
3.43 (11th)
93
0.912
$29,700
Passes normal. Fails on 5th current, T2 out
4 x PL-720-300 (yours)
3.78
3.43 (11th)
93
0.912
$29,700
Fails: capacitor voltage; 5th current, T2 out
Lowest PF and yearly cost here are for the normal arrangement all year, with both filters in. The limits are 3.5 % for any order and 90 A for the 5th.

--- page 6 of 6 ---
Harlem Bend harmonic filters, issue 1, 16 October 2026
Page 6
The real choice was power factor against the T2 outage. Reaching 0.95 in every month takes 4.62 Mvar on each bus. With
that much on one transformer, the filters and the system resonate on the 3rd harmonic. The largest build that passes in
normal running is six PL-954-400 per phase. It would save about $18,000 a year more. But with T2 out only one filter could
run, and both mills would be held to 72 % drive load for three weeks, and again in any later transformer outage. If that lost
output is worth more than about $850 a day over the three weeks, the release is the better buy in the first year, and it keeps
full load available if a transformer ever fails.
A capacitor or reactor outside the stock list takes 22 or 26 weeks, so it cannot make this shutdown. It could recover $26,000 a
year at most.
7  Power factor and the bill
For each month we took the metered peak interval, removed bank A where it was in service, added both filters at nameplate
kvar (the bottom of the capacitor tolerance), and ran the load flow at the scheduled 72.0 kV. The adjustment formula
reproduces all 12 of your bills to the cent.
Oct
Nov
Dec
Jan
Feb*
Mar
Apr
May
Jun
Jul
Aug
Sep
As billed
0.750
0.859
0.867
0.753
0.754
0.854
0.852
0.749
0.724
0.817
0.719
0.728
With filters
0.954
0.959
0.967
0.962
0.942
0.954
0.951
0.949
0.923
0.918
0.917
0.924
Adjustment, $
0
0
0
0
1,506
0
0
194
5,541
6,707
6,883
5,402
* T2 out, tie closed. Total with filters $26,233. At 71.2 kV delivery it is about $32,000 and at 72.5 kV about $23,000.
8  Assumptions and open points
1. WMT&L, Mr. Munoz: please confirm that the delivery voltage will be held at or below 72.5 kV with about 8 Mvar less
lagging load, that the Isc/IL rows in section 4 are the ones you will use, and whether any line outage is planned from
February 8 to 28. The study covers your 410 MVA minimum.
2. The load is the LS-12 coincident maximum, 16,160 kW. The study does not cover new drives or a higher load.
3. Even harmonics were not recorded and were not studied. The two filters and the system resonate near order 3.5 to 3.7 in
normal running and 3.2 to 3.4 with T2 out. Please add the 2nd and 4th to the recorder channels when the filters go in.
4. The 5th harmonic protection, the mill-stopped trip and the overcurrent settings need your relay engineer. The 59N setting
assumes your feeder relays clear a ground fault in less than 2 seconds.
5. The fuse link for PL-796-300 is not on the stock list. We will confirm it with the order. Do not re-use the 65K links from
bank A.
6. We have not planned the installation work itself. The frame fits both pads, and all parts are listed for December shipment.
7. After energizing, record both mains and both filter feeders for two full-load weeks in January, before the T2 outage, and
send us the files. We will check them against section 3 and confirm or change the February rules.
Prepared by
Checked by
Calculations: harlem_bend_model.py (Python and NumPy). Inputs, cases, results by order and a trace of each number:
Harlem_Bend_filter_study_cases.xlsx. Letters and numbers such as T1 in brackets after "case" are case numbers in that workbook.
```

## Harlem\_Bend\_filter\_study\_cases.xlsx

[Open the file](output/Harlem_Bend_filter_study_cases.xlsx) · Excel workbook, 196 KB

**Sheet: Read me**

| Harlem Bend harmonic filters: case workbook |   |
|---|---|
| Goes with | Report "Harmonic filters for bus A and bus B", issue 1, 16 October 2026, and the model file harlem\_bend\_model.py |
| Result | One build from stock passes in both the normal arrangement and with T1 or T2 out: 5 x PL-796-300 per phase + FR-544 on frame F6, one on each bus. |
| Where values come from | Sheets 3 to 8 hold values written by the model. Sheet 9 (billing) and sheet 10 (hand check) are live formulas on the inputs in this workbook, so you can test the model against them. |
| Yellow cells | Inputs. To change a case, edit the INPUTS block in the model and run it again. Changing a yellow cell here moves only the live formulas in sheets 2, 9 and 10. |
| Sheets | 1 Inputs \| 2 Source and spectrum \| 3 Cases \| 4 By order \| 5 Filter duty \| 6 Utility point \| 7 Stock screen \| 8 Kvar and unit loss \| 9 Billing \| 10 Hand check \| 11 Trace |
| Case numbers | B = no filters. N = normal arrangement. T = one transformer out, tie closed. P = part of the plant down. F = filter lost. S = sensitivity. V, E = checks with the measured phase opposition. A = other builds. |
| Adding sources | Unless a case says "opposing", mill 1, mill 2 and the utility ambient are added by magnitude (AE-07 section 2). This reads higher than the recorders do. See the check in sheet 2. |
| "Worst" values | Each result is the highest over the fault levels listed for the case and over the 16 tolerance pairs of the two filters. The highest values of two columns can come from different pairs. |
| Percent volts | Percent of 12.47 kV (or 69 kV) nominal, which is also the drive builder's basis. |
| Software | Python 3.9 or later and NumPy. Issued run: Python 3.13.18, NumPy 2.5.3. Both are free. |

**Sheet: 1 Inputs**

| Model inputs |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are the values the model uses. Each has its source. |   |   |   |   |   |   |   |   |   |   |
| Network | Value | Unit | Source |   |   |   |   |   |   |   |
| Nominal bus voltage | 12.47 | kV | One-line E-101 rev 7 |   |   |   |   |   |   |   |
| Nominal delivery voltage | 69 | kV | One-line E-101 rev 7 |   |   |   |   |   |   |   |
| Fault level, minimum | 410 | MVA | Utility letter TP-26-0931, table 1 |   |   |   |   |   |   |   |
| Fault level, as found 13 Sep 2026 | 527 | MVA | Identified from 52-CA closing capture, sheet 2 |   |   |   |   |   |   |   |
| Fault level, equipment duty | 1240 | MVA | Utility letter TP-26-0931, table 1. Used as the upper end only |   |   |   |   |   |   |   |
| Utility X/R | 10 |   | Utility letter TP-26-0931 |   |   |   |   |   |   |   |
| T1 impedance | 8.04 | % on 15 MVA | One-line E-101 rev 7 |   |   |   |   |   |   |   |
| T2 impedance | 7.91 | % on 15 MVA | One-line E-101 rev 7 |   |   |   |   |   |   |   |
| Transformer base | 15 | MVA | One-line, self-cooled rating (AE-07 section 1) |   |   |   |   |   |   |   |
| Transformer X/R | 20 |   | AE-07 section 1 |   |   |   |   |   |   |   |
| Motor reactance | 0.17 | pu on kVA | AE-07 section 1 |   |   |   |   |   |   |   |
| Motor X/R at 60 Hz | 8 |   | AE-07 section 1 |   |   |   |   |   |   |   |
| Motors on bus A, running | 2600 | kVA | LS-12 rev D |   |   |   |   |   |   |   |
| Motors on bus B, running | 3400 | kVA | LS-12 rev D |   |   |   |   |   |   |   |
| Drives on bus A, coincident | 8286 | kVA | LS-12 rev D |   |   |   |   |   |   |   |
| Drives on bus B, coincident | 7273 | kVA | LS-12 rev D |   |   |   |   |   |   |   |
| Bus A load | 8036 | kW | LS-12, equal to recorder 24 Sep 14:30 |   |   |   |   |   |   |   |
| Bus A load | 7244 | kvar | Recorder 52-1A, 24 Sep 14:30 |   |   |   |   |   |   |   |
| Bus B load | 8124 | kW | LS-12, equal to recorder 24 Sep 14:30 |   |   |   |   |   |   |   |
| Bus B load | 6820 | kvar | Recorder 52-2B, 24 Sep 14:30 |   |   |   |   |   |   |   |
| Delivery voltage for billing cases | 72 | kV | Utility letter, scheduled. Range 71.2 to 72.5 kV |   |   |   |   |   |   |   |
| Capacitor unit voltage, PL-796-300 | 7.96 | kV | Stock list SL-26-10 |   |   |   |   |   |   |   |
| Capacitor unit rating, PL-796-300 | 300 | kvar | Stock list SL-26-10 |   |   |   |   |   |   |   |
| Units per phase | 5 |   | Release |   |   |   |   |   |   |   |
| Reactor FR-544 | 5.44 | mH | Stock list SL-26-10 |   |   |   |   |   |   |   |
| Reactor X/R, 60 to 1,500 Hz | 45 |   | Stock list SL-26-10 |   |   |   |   |   |   |   |
| FR-544 60 Hz limit | 240 | A | Stock list SL-26-10 |   |   |   |   |   |   |   |
| FR-544 5th harmonic limit | 90 | A | Stock list SL-26-10 |   |   |   |   |   |   |   |
| FR-544 total rms limit | 260 | A | Stock list SL-26-10 |   |   |   |   |   |   |   |
| Demand charge | 11.85 | \$/kW | Schedule LPS-69, 5.1 |   |   |   |   |   |   |   |
| Power factor threshold | 0.95 |   | Schedule LPS-69, 5.2 |   |   |   |   |   |   |   |
| Bank A as tested, effective at 12.47 kV | 3709 | kvar | EM-CAP-A: 3,600 kvar, +3.03 % as bridge-tested |   |   |   |   |   |   |   |
| Harmonic order | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 25 |   |
| Mill 1 drives, % of drive fundamental | 0.64 | 21.78 | 8.69 | 6.68 | 4.65 | 2.92 | 2.13 | 1.42 | 1.11 | Measured, bank A out (sheet 2) |
| Mill 2 drives, % of drive fundamental | 0.67 | 21.24 | 8.45 | 6.44 | 4.49 | 2.86 | 2.04 | 1.33 | 1.02 | Measured, bank A out (sheet 2) |
| Utility ambient, % of 69 kV | 0.4 | 1.3 | 0.7 | 0.3 | 0.2 | 0.05 | 0.05 | 0.05 | 0.05 | Letter table 3; 17th and above taken at 0.05 |
| Drive builder typical, % (comparison only) | 0 | 17.5 | 11 | 4.5 | 2.9 | 1.5 | 1 | 0.9 | 0.8 | IM-7714 app. B, 3rd not given |
| Mill 1 drives, A at 12.47 kV | 2.4553 | 83.5556 | 33.3379 | 25.6268 | 17.839 | 11.2021 | 8.1714 | 5.4476 | 4.2583 | Percent x drive kVA / (1.732 x 12.47) |
| Mill 2 drives, A at 12.47 kV | 2.2561 | 71.5222 | 28.454 | 21.6856 | 15.1193 | 9.6306 | 6.8694 | 4.4786 | 3.4347 | Percent x drive kVA / (1.732 x 12.47) |
| Limits applied | Value |   | Source |   |   |   |   |   |   |   |
| Any single order at the drives | 3.5 % |   | Drive builder IM-7714, section 3 |   |   |   |   |   |   |   |
| THD at the drives | 8 % |   | Drive builder IM-7714 |   |   |   |   |   |   |   |
| Bus voltage at the drives | 95 to 105 % |   | Drive builder IM-7714 |   |   |   |   |   |   |   |
| Capacitor: rms V / peak V / rms A / kvar | 110 / 120 / 135 / 135 % |   | IEEE Std 18 overload limits, % of unit rating |   |   |   |   |   |   |   |
| Reactor | three limits at once |   | Stock list SL-26-10, note A14; other orders up to 80 A rms |   |   |   |   |   |   |   |
| Delivery point voltage: single order / THD | 3.0 / 5.0 % |   | IEEE Std 519-2022, 1 kV to 69 kV |   |   |   |   |   |   |   |
| Kvar delivered to the utility | 1,500 max |   | Schedule LPS-69, 5.3 |   |   |   |   |   |   |   |

**Sheet: 2 Source and spectrum**

| How the source strength and the drive spectrum were found |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The utility gives a duty maximum and a minimum, not the normal level. The 13 September closing of bank A gives the level on that day. The drive spectrum comes from the recorders with bank A out; the bank multiplies the 5th and 7th, so those hours are not used. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Source strength from the closing capture | Value | Unit | How |   |   |   |   |   |   |   |   |   |
| Ring frequency after 52-CA closes | 370.38 | Hz | Damped-sine fit to the alpha-beta bank current, 3 to 160 ms, 60 Hz and harmonics removed |   |   |   |   |   |   |   |   |   |
| Decay rate | 32.1 | 1/s | Same fit. AE-07 resistances give 55 /s, so the real system damps resonance less than the model |   |   |   |   |   |   |   |   |   |
| Bank A capacitance per phase | 63.2629 | uF | 12 x 300 kvar, 7.2 kV, +3.03 % average from the 12 Sep bridge test |   |   |   |   |   |   |   |   |   |
| Reactance seen by the bank at 60 Hz | 1.1001 | ohm | Xc / (f / 60)^2 |   |   |   |   |   |   |   |   |   |
| Bus A motors at 06:10, 500 kVA | 52.8703 | ohm | Recorder 52-1A: about 430 kW, 257 kvar |   |   |   |   |   |   |   |   |   |
| Source side of bus A | 1.1235 | ohm | Motors removed |   |   |   |   |   |   |   |   |   |
| Less T1 | 0.2911 | ohm |   |   |   |   |   |   |   |   |   |   |
| Less T2 branch (T2 + 790 kVA of motors) in parallel | 0.2936 | ohm | Leaves the utility reactance |   |   |   |   |   |   |   |   |   |
| Fault level at 69 kV | 527.082 | MVA | Model uses 527 |   |   |   |   |   |   |   |   |   |
| B. Drive spectrum, % of drive fundamental | h3 | h5 | h7 | h11 | h13 | h17 | h19 | h23 | h25 |   |   |   |
| Mill 1, mean of the top tenth of load | 0.6411 | 21.7841 | 8.6858 | 6.6767 | 4.6479 | 2.9235 | 2.1252 | 1.4164 | 1.1098 |   |   |   |
| Mill 2, mean of the top tenth of load | 0.669 | 21.2367 | 8.454 | 6.4368 | 4.494 | 2.8604 | 2.0394 | 1.3308 | 1.0225 |   |   |   |
| Drive builder typical (not used) | 0 | 17.5 | 11 | 4.5 | 2.9 | 1.5 | 1 | 0.9 | 0.8 |   |   |   |
| Both mills, A at LS-12 load, as used | 4.7114 | 155.078 | 61.7918 | 47.3124 | 32.9584 | 20.8327 | 15.0408 | 9.9262 | 7.693 |   |   |   |
| Both mills, A, highest 10-min sum recorded | 5.2 | 155.003 | 61.7308 | 47.2378 | 32.9527 | 20.6927 | 14.9761 | 9.8978 | 7.7388 |   |   |   |
| 895 ten-minute intervals: both mills above 4 MW, 52-CA open, tie open. Injection = main current + V/Zm for the running motors, because about a tenth of the drive current goes into the motors and never reaches the main. At the 3rd the ambient opposes the plant, so main current alone is used. No … |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Model against the recorders, % volts | MVA |   | h3 | h5 | h7 | h11 | h13 | h17 | h19 | h23 | h25 | THD |
| Mills full, bank A out, bus A |   | recorder | 0.41 | 5.67 | 3.71 | 4.63 | 3.98 | 2.64 | 2.1 | 2.07 | 1.72 | 9.39 |
|   | 410 | model | 0.48 | 5.8669 | 3.2569 | 5.4149 | 4.4156 | 2.206 | 1.8184 | 2.3227 | 1.9732 | 10.5612 |
|   | 527 | model | 0.4734 | 5.8262 | 3.2333 | 4.971 | 4.0495 | 2.1804 | 1.7952 | 2.1268 | 1.8083 | 10.0748 |
|   | 1240 | model | 0.4595 | 5.7399 | 3.1834 | 4.0308 | 3.2742 | 2.1263 | 1.746 | 1.7121 | 1.4591 | 9.1044 |
| Mills full, bank A out, bus B |   | recorder | 0.4 | 5.52 | 2.69 | 4.13 | 3.5 | 2.24 | 1.71 | 1.77 | 1.48 | 8.08 |
|   | 410 | model | 0.4624 | 4.5002 | 2.4834 | 4.8055 | 3.9183 | 1.6061 | 1.2749 | 2.0225 | 1.7011 | 8.7332 |
|   | 527 | model | 0.456 | 4.5757 | 2.5258 | 4.371 | 3.56 | 1.6325 | 1.299 | 1.8308 | 1.5397 | 8.3294 |
|   | 1240 | model | 0.4424 | 4.7357 | 2.6154 | 3.4508 | 2.8011 | 1.6884 | 1.35 | 1.4249 | 1.198 | 7.5734 |
| Bank A in, mill 1 drives at 60 %, bus A |   | recorder | 0.45 | 8.81 | 10.89 | 1.62 | 0.82 | 0.25 | 0.16 | 0.11 | 0.08 | 12.99 |
|   | 410 | model | 0.566 | 9.2889 | 7.3235 | 1.7913 | 0.9173 | 0.1686 | 0.1092 | 0.1263 | 0.0897 | 12.0147 |
|   | 527 | model | 0.5512 | 8.6922 | 10.4755 | 1.7796 | 0.8996 | 0.1877 | 0.1208 | 0.1219 | 0.0866 | 13.771 |
|   | 1240 | model | 0.5215 | 7.7301 | 38.3217 | 1.7453 | 0.8504 | 0.239 | 0.1519 | 0.11 | 0.0783 | 39.1465 |
| These rows use the 5th, 7th, 17th and 19th of the two mills in opposition (D-d0 against D-yn11 transformers), which is what both recorders show. For the bank-in 7th, recorded at 10.9 %, 527 MVA gives 10.5 %; 410 MVA gives 7.3 % and 1,240 MVA gives 38 %. |   |   |   |   |   |   |   |   |   |   |   |   |
| D. Bank A loading while mill 1 ran at 60 %, recorder 52-1A | Mean | Highest | IEEE 18 limit |   |   |   |   |   |   |   |   |   |
| Unit rms current, % of rated | 125.877 | 139.011 | 135 |   |   |   |   |   |   |   |   |   |
| Unit peak voltage, % of rated | 119.931 | 125.631 | 120 |   |   |   |   |   |   |   |   |   |

**Sheet: 3 Cases**

| Cases and worst results |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pass means every limit in sheet 1 is met: single order 3.5 %, THD 8 %, the three reactor limits, and the IEEE 18 capacitor limits. F and some S cases are meant to find the edge. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Description | Arrange-ment | Source MVA | Build per phase | Highest single order, % | Which order | THD at drives, % | THD at 69 kV, % | Reactor 60 Hz, A | Reactor 5th, A | Reactor total rms, A | Capacitor rms V, % of rating | Result |
| B1 | Today without bank A: normal, no filters, both mills full | Normal | 410 / 527 / 1240 | none | 8.7778 | 5 | 13.4157 | 6.7796 |   |   |   |   | FAIL |
| B2 | T2 out, tie closed, no filters, both mills full | T2 out | 410 / 527 / 1240 | none | 11.2556 | 5 | 17.4065 | 6.3716 |   |   |   |   | FAIL |
| N1 | Normal, both filters, both mills full, 410 MVA | Normal | 410 | 5 x 796-300 + FR-544 | 3.1033 | 11 | 6.3313 | 3.4731 | 198.323 | 79.5526 | 213.222 | 100.503 | pass |
| N2 | Normal, both filters, both mills full, 527 MVA | Normal | 527 | 5 x 796-300 + FR-544 | 2.961 | 11 | 6.0621 | 3.0889 | 198.323 | 79.0478 | 212.843 | 100.493 | pass |
| N3 | Normal, both filters, both mills full, 1240 MVA | Normal | 1240 | 5 x 796-300 + FR-544 | 2.6175 | 11 | 5.4369 | 2.2255 | 198.323 | 77.6763 | 211.943 | 100.473 | pass |
| T1 | T2 out, tie closed, both filters, both mills full, 410 MVA | T2 out | 410 | 5 x 796-300 + FR-544 | 3.4362 | 11 | 7.2074 | 3.0906 | 198.323 | 88.9671 | 215.786 | 100.563 | pass |
| T2 | T2 out, tie closed, both filters, both mills full, 527 MVA | T2 out | 527 | 5 x 796-300 + FR-544 | 3.3502 | 11 | 6.9252 | 2.7394 | 198.323 | 88.7075 | 215.269 | 100.532 | pass |
| T3 | T2 out, tie closed, both filters, both mills full, 1240 MVA | T2 out | 1240 | 5 x 796-300 + FR-544 | 3.151 | 11 | 6.4362 | 2.0442 | 198.323 | 88.0682 | 214.468 | 100.496 | pass |
| N4 | Normal, both filters, both mills full, 814 MVA (just under Isc/IL = 50, the tightest point for IEEE 519) | Normal | 814 | 5 x 796-300 + FR-544 | 2.7606 | 11 | 5.6944 | 2.5723 | 198.323 | 78.2762 | 212.319 | 100.481 | pass |
| T4 | T1 out, tie closed, both filters, both mills full | T1 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.4229 | 11 | 7.1584 | 3.0961 | 198.323 | 88.9275 | 215.693 | 100.557 | pass |
| P1 | Normal, mill 2 down and filter B open, mill 1 full | Normal | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 2.7957 | 11 | 5.758 | 2.6666 | 198.323 | 77.2826 | 212.205 | 100.484 | pass |
| P2 | Normal, mill 1 down and filter A open, mill 2 full | Normal | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 2.3329 | 11 | 4.8516 | 2.4258 | 198.323 | 67.4301 | 208.758 | 100.423 | pass |
| P3 | T2 out, mill 2 down, filter A only, mill 1 full | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 2.7471 | 11 | 5.664 | 2.66 | 198.323 | 76.8826 | 211.993 | 100.479 | pass |
| P4 | T2 out, mill 2 down, both filters still in, mill 1 full | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.4633 | 3 | 5.264 | 2.473 | 198.323 | 52.7881 | 205.935 | 100.493 | pass |
| F1 | Normal, filter B lost, both mills full | Normal | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 6.268 | 5 | 10.1309 | 4.7267 | 198.323 | 92.1505 | 217.991 | 100.585 | FAIL |
| F2 | Normal, filter A lost, both mills full | Normal | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 7.2688 | 5 | 11.7206 | 4.9382 | 198.323 | 85.5055 | 215.172 | 100.533 | FAIL |
| F5 | Normal, filter B lost, mill 2 drives cut to 35 % | Normal | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.1228 | 5 | 6.1393 | 3.3369 | 198.323 | 82.2189 | 214.014 | 100.514 | pass |
| F6 | Normal, filter A lost, mill 1 drives cut to 35 % | Normal | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.4448 | 5 | 5.505 | 3.2627 | 198.323 | 73.5446 | 210.768 | 100.457 | pass |
| F3 | T2 out, one filter lost, both mills full | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 4.6318 | 11 | 9.462 | 3.7972 | 198.323 | 129.427 | 235.397 | 100.898 | FAIL |
| F4 | T2 out, one filter lost, both mills' drives cut to 65 % | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.0644 | 11 | 6.3137 | 2.8541 | 198.323 | 88.2325 | 216.032 | 100.545 | pass |
| P5 | T2 out, both mills down, both filters wrongly left in | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 4.8127 | 3 | 4.8262 | 2.0013 | 198.323 | 10.1247 | 204.389 | 100.573 | FAIL |
| T5 | T2 out, both filters, C x L matched within 3 % (release condition) | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.4362 | 11 | 7.2074 | 3.0906 | 198.323 | 79.3307 | 214.346 | 100.563 | pass |
| S1 | T2 out, both filters: utility ambient 1.5 x letter | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.4931 | 11 | 7.6233 | 3.6915 | 198.323 | 92.9983 | 218.018 | 100.648 | FAIL |
| S1M | T2 out, both filters: utility ambient 1.5 x letter, filters matched within 3 % | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.4931 | 11 | 7.6233 | 3.6915 | 198.323 | 83.2223 | 216.406 | 100.648 | pass |
| S2 | T2 out, both filters: highest single 10-min value of each mill stacked | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.469 | 11 | 7.3215 | 3.1254 | 198.323 | 90.0377 | 216.299 | 100.578 | FAIL |
| S2M | T2 out, both filters: highest single 10-min value of each mill stacked, filters matched within 3 % | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.469 | 11 | 7.3215 | 3.1254 | 198.323 | 80.2853 | 214.82 | 100.578 | pass |
| S3 | T2 out, both filters: only 90 % of the motors running | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.4724 | 11 | 7.3652 | 3.1364 | 198.323 | 89.2863 | 216.169 | 100.585 | pass |
| S4 | T2 out, both filters: only 80 % of the motors running | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.5094 | 11 | 7.5563 | 3.1912 | 198.323 | 89.6078 | 216.635 | 100.616 | FAIL |
| S5 | T2 out, both filters: 5th, 7th, 17th, 19th of the two mills opposing (not relied on) | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.4362 | 11 | 5.5443 | 2.3788 | 198.323 | 15.9205 | 200.792 | 100.328 | pass |
| S6 | T2 out, both filters: drive builder's typical spectrum (not used) | T2 out | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.1854 | 7 | 5.4826 | 2.6375 | 198.323 | 73.8307 | 210.791 | 100.443 | pass |
| S7 | Normal, both filters: highest single 10-min value of each mill stacked | Normal | 410 / 527 / 1240 | 5 x 796-300 + FR-544 | 3.1333 | 11 | 6.408 | 3.5062 | 198.323 | 80.6474 | 213.642 | 100.512 | pass |
| V1 | Check on recorder: no filters, 527 MVA, 5/7/17/19 opposing | Normal | 527 | none | 5.8262 | 5 | 10.0748 | 3.4075 |   |   |   |   | FAIL |
| E1 | Expected reading, normal: mid-tolerance, 527 MVA, 5/7/17/19 opposing | Normal | 527 | 5 x 796-300 + FR-544 | 2.9131 | 11 | 5.3805 | 2.2212 | 193.042 | 65.2988 | 205.084 | 100.191 | pass |
| E2 | Expected reading, T2 out: mid-tolerance, 527 MVA, 5/7/17/19 opposing | T2 out | 527 | 5 x 796-300 + FR-544 | 3.2831 | 11 | 5.0447 | 2.0646 | 193.042 | 11.6874 | 194.689 | 99.9901 | pass |
| A1N | Alternative PL-796-300 x 6 + FR-544: normal | Normal | 410 / 527 / 1240 | 6 x 796-300 + FR-544 | 3.226 | 5 | 7.1678 | 3.9017 | 240.655 | 67.2221 | 252.211 | 101.638 | FAIL |
| A1T | Alternative PL-796-300 x 6 + FR-544: T2 out, both filters | T2 out | 410 / 527 / 1240 | 6 x 796-300 + FR-544 | 6.2662 | 3 | 9.2175 | 3.563 | 240.655 | 72.0278 | 262.653 | 102.162 | FAIL |
| A2N | Alternative PL-832-400 x 5 + FR-544: normal | Normal | 410 / 527 / 1240 | 5 x 832-400 + FR-544 | 3.2845 | 5 | 7.3894 | 4.0007 | 245.036 | 66.3659 | 257.769 | 97.4096 | FAIL |
| A2T | Alternative PL-832-400 x 5 + FR-544: T2 out, both filters | T2 out | 410 / 527 / 1240 | 5 x 832-400 + FR-544 | 6.0648 | 3 | 9.125 | 3.4547 | 245.036 | 71.0352 | 267.105 | 97.8761 | FAIL |
| A3N | Alternative PL-954-400 x 6 + FR-544: normal | Normal | 410 / 527 / 1240 | 6 x 954-400 + FR-544 | 3.1283 | 11 | 6.6987 | 3.6735 | 222.317 | 71.4873 | 233.773 | 84.3451 | pass |
| A3T | Alternative PL-954-400 x 6 + FR-544: T2 out, both filters | T2 out | 410 / 527 / 1240 | 6 x 954-400 + FR-544 | 6.1584 | 3 | 9.3727 | 3.6151 | 222.317 | 77.2394 | 245.172 | 84.8755 | FAIL |
| A4N | Alternative PL-796-400 x 4 + FR-544: normal | Normal | 410 / 527 / 1240 | 4 x 796-400 + FR-544 | 3.1186 | 11 | 6.5387 | 3.5885 | 212.329 | 74.4128 | 224.933 | 100.833 | pass |
| A4T | Alternative PL-796-400 x 4 + FR-544: T2 out, both filters | T2 out | 410 / 527 / 1240 | 4 x 796-400 + FR-544 | 4.3904 | 3 | 8.2248 | 3.3899 | 212.329 | 81.144 | 229.547 | 101.118 | FAIL |
| A5N | Alternative PL-832-400 x 4 + FR-544: normal | Normal | 410 / 527 / 1240 | 4 x 832-400 + FR-544 | 3.0973 | 11 | 6.2574 | 3.4306 | 193.381 | 81.7499 | 209.311 | 96.0496 | pass |
| A5T | Alternative PL-832-400 x 4 + FR-544: T2 out, both filters | T2 out | 410 / 527 / 1240 | 4 x 832-400 + FR-544 | 3.4282 | 11 | 7.0379 | 3.0293 | 193.381 | 92.8363 | 211.855 | 96.0818 | FAIL |
| A6N | Alternative PL-720-300 x 4 + FR-544: normal | Normal | 410 / 527 / 1240 | 4 x 720-300 + FR-544 | 3.0977 | 11 | 6.262 | 3.4332 | 193.683 | 81.6087 | 209.546 | 110.998 | FAIL |
| A6T | Alternative PL-720-300 x 4 + FR-544: T2 out, both filters | T2 out | 410 / 527 / 1240 | 4 x 720-300 + FR-544 | 3.4287 | 11 | 7.0471 | 3.0328 | 193.683 | 92.5756 | 212.085 | 111.037 | FAIL |
| A3F | Alternative PL-954-400 x 6 + FR-544: T2 out, one filter, both mills full | T2 out | 410 / 527 / 1240 | 6 x 954-400 + FR-544 | 4.6622 | 11 | 9.8683 | 3.9571 | 222.317 | 113.766 | 249.631 | 84.5342 | FAIL |
| A3L | Alternative PL-954-400 x 6 + FR-544: T2 out, one filter, drives cut to 72 % | T2 out | 410 / 527 / 1240 | 6 x 954-400 + FR-544 | 3.4672 | 5 | 7.2541 | 3.1677 | 222.317 | 84.7984 | 237.58 | 84.373 | pass |

**Sheet: 4 By order**

| Results by harmonic order |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worst value at each order for the sources and tolerances of the case. Filter currents are per phase. "Plant current at 69 kV" leaves out the current the utility ambient drives into the filters; the next line includes it. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Description | Quantity | h3 | h5 | h7 | h11 | h13 | h17 | h19 | h23 | h25 | rss |
| B1 | Today without bank A: normal, no filters, both mills full | Bus A voltage, % | 0.48 | 8.7778 | 4.8775 | 5.4149 | 4.4156 | 3.5373 | 2.8797 | 2.3227 | 1.9732 | 13.4157 |
| B1 | Today without bank A: normal, no filters, both mills full | Bus B voltage, % | 0.4624 | 7.9008 | 4.3822 | 4.8055 | 3.9183 | 3.1546 | 2.5373 | 2.0225 | 1.7011 | 11.9858 |
| B1 | Today without bank A: normal, no filters, both mills full | 69 kV voltage, % | 0.434 | 4.6596 | 2.5753 | 2.5952 | 2.0928 | 1.6226 | 1.3184 | 1.0626 | 0.9026 | 6.7796 |
| B1 | Today without bank A: normal, no filters, both mills full | Plant current at 69 kV, A | 0.7595 | 25.0062 | 9.9636 | 7.629 | 5.3144 | 3.3589 | 2.4253 | 1.6008 | 1.2408 | 28.8595 |
| B1 | Today without bank A: normal, no filters, both mills full | Same with ambient, A | 1.1092 | 25.6886 | 10.2262 | 7.7006 | 5.3548 | 3.3666 | 2.4322 | 1.6065 | 1.246 |   |
| B2 | T2 out, tie closed, no filters, both mills full | Bus A voltage, % | 0.5006 | 11.2556 | 6.258 | 7.103 | 5.8106 | 4.7122 | 3.8098 | 3.0514 | 2.5767 | 17.4065 |
| B2 | T2 out, tie closed, no filters, both mills full | Bus B voltage, % | 0.5006 | 11.2556 | 6.258 | 7.103 | 5.8106 | 4.7122 | 3.8098 | 3.0514 | 2.5767 | 17.4065 |
| B2 | T2 out, tie closed, no filters, both mills full | 69 kV voltage, % | 0.4314 | 4.405 | 2.4331 | 2.421 | 1.9492 | 1.5034 | 1.2221 | 0.9857 | 0.8377 | 6.3716 |
| B2 | T2 out, tie closed, no filters, both mills full | Plant current at 69 kV, A | 0.6997 | 23.0256 | 9.174 | 7.0239 | 4.8929 | 3.0927 | 2.2329 | 1.4736 | 1.1421 | 26.5732 |
| B2 | T2 out, tie closed, no filters, both mills full | Same with ambient, A | 1.0224 | 23.6555 | 9.4164 | 7.09 | 4.9302 | 3.0998 | 2.2392 | 1.4788 | 1.1469 |   |
| N1 | Normal, both filters, both mills full, 410 MVA | Bus A voltage, % | 1.1122 | 2.4185 | 2.4036 | 3.1033 | 2.5862 | 2.1146 | 1.7331 | 1.4092 | 1.2009 | 6.3313 |
| N1 | Normal, both filters, both mills full, 410 MVA | Bus B voltage, % | 1.0588 | 2.1414 | 2.1367 | 2.7228 | 2.2697 | 1.868 | 1.5088 | 1.2095 | 1.0184 | 5.577 |
| N1 | Normal, both filters, both mills full, 410 MVA | 69 kV voltage, % | 0.7265 | 1.7673 | 1.4492 | 1.5467 | 1.2629 | 0.9762 | 0.7995 | 0.6507 | 0.5555 | 3.4731 |
| N1 | Normal, both filters, both mills full, 410 MVA | Filter A current, A | 11.3193 | 79.5526 | 20.5841 | 12.0022 | 8.0101 | 4.7419 | 3.426 | 2.2587 | 1.7602 |   |
| N1 | Normal, both filters, both mills full, 410 MVA | Filter B current, A | 10.7756 | 70.7308 | 18.323 | 10.5385 | 7.0348 | 4.1914 | 2.9844 | 1.9398 | 1.4936 |   |
| N1 | Normal, both filters, both mills full, 410 MVA | Plant current at 69 kV, A | 1.6649 | 6.5033 | 4.6478 | 4.1374 | 2.946 | 1.9018 | 1.3809 | 0.9178 | 0.713 | 9.9669 |
| N1 | Normal, both filters, both mills full, 410 MVA | Same with ambient, A | 3.7789 | 9.788 | 5.6083 | 4.3691 | 3.074 | 1.9258 | 1.4022 | 0.9353 | 0.729 |   |
| N2 | Normal, both filters, both mills full, 527 MVA | Bus A voltage, % | 0.9816 | 2.3923 | 2.3296 | 2.961 | 2.4623 | 2.0045 | 1.6435 | 1.3368 | 1.1399 | 6.0621 |
| N2 | Normal, both filters, both mills full, 527 MVA | Bus B voltage, % | 0.9332 | 2.1152 | 2.0632 | 2.5819 | 2.1471 | 1.759 | 1.4202 | 1.138 | 0.9581 | 5.3106 |
| N2 | Normal, both filters, both mills full, 527 MVA | 69 kV voltage, % | 0.6311 | 1.6958 | 1.3213 | 1.3261 | 1.0738 | 0.8105 | 0.6652 | 0.5429 | 0.4647 | 3.0889 |
| N2 | Normal, both filters, both mills full, 527 MVA | Filter A current, A | 9.9899 | 79.0478 | 19.9829 | 11.4629 | 7.633 | 4.4985 | 3.2514 | 2.1444 | 1.672 |   |
| N2 | Normal, both filters, both mills full, 527 MVA | Filter B current, A | 9.4971 | 70.1834 | 17.7217 | 10.0028 | 6.6605 | 3.95 | 2.8112 | 1.8265 | 1.4061 |   |
| N2 | Normal, both filters, both mills full, 527 MVA | Plant current at 69 kV, A | 1.5134 | 7.0798 | 4.9544 | 4.3769 | 3.1128 | 2.0071 | 1.4569 | 0.9679 | 0.7518 | 10.6518 |
| N2 | Normal, both filters, both mills full, 527 MVA | Same with ambient, A | 3.4349 | 10.6556 | 5.9784 | 4.622 | 3.248 | 2.0324 | 1.4794 | 0.9864 | 0.7687 |   |
| N3 | Normal, both filters, both mills full, 1240 MVA | Bus A voltage, % | 0.7788 | 2.3224 | 2.1462 | 2.6175 | 2.1645 | 1.7408 | 1.4292 | 1.1642 | 0.9944 | 5.4369 |
| N3 | Normal, both filters, both mills full, 1240 MVA | Bus B voltage, % | 0.7382 | 2.0452 | 1.8812 | 2.2419 | 1.8525 | 1.4982 | 1.2083 | 0.9673 | 0.8142 | 4.6933 |
| N3 | Normal, both filters, both mills full, 1240 MVA | 69 kV voltage, % | 0.483 | 1.5048 | 1.0045 | 0.7937 | 0.6192 | 0.4138 | 0.3441 | 0.2854 | 0.248 | 2.2255 |
| N3 | Normal, both filters, both mills full, 1240 MVA | Filter A current, A | 7.9265 | 77.6763 | 18.4852 | 10.1572 | 6.7242 | 3.9142 | 2.8327 | 1.8708 | 1.4611 |   |
| N3 | Normal, both filters, both mills full, 1240 MVA | Filter B current, A | 7.5126 | 68.6962 | 16.2235 | 8.7057 | 5.7585 | 3.3706 | 2.3961 | 1.5551 | 1.197 |   |
| N3 | Normal, both filters, both mills full, 1240 MVA | Plant current at 69 kV, A | 1.2778 | 8.6192 | 5.7141 | 4.955 | 3.5137 | 2.2592 | 1.6387 | 1.0876 | 0.8445 | 12.4563 |
| N3 | Normal, both filters, both mills full, 1240 MVA | Same with ambient, A | 2.9003 | 12.9725 | 6.8951 | 5.2324 | 3.6664 | 2.2877 | 1.664 | 1.1084 | 0.8635 |   |
| T1 | T2 out, tie closed, both filters, both mills full, 410 MVA | Bus A voltage, % | 2.4368 | 2.3644 | 2.5329 | 3.4362 | 2.886 | 2.401 | 1.9546 | 1.5789 | 1.3369 | 7.2074 |
| T1 | T2 out, tie closed, both filters, both mills full, 410 MVA | Bus B voltage, % | 2.4368 | 2.3644 | 2.5329 | 3.4362 | 2.886 | 2.401 | 1.9546 | 1.5789 | 1.3369 | 7.2074 |
| T1 | T2 out, tie closed, both filters, both mills full, 410 MVA | 69 kV voltage, % | 1.0268 | 1.6319 | 1.2716 | 1.2778 | 1.0374 | 0.7829 | 0.6437 | 0.5266 | 0.4512 | 3.0906 |
| T1 | T2 out, tie closed, both filters, both mills full, 410 MVA | Filter A current, A | 24.7999 | 88.9671 | 22.1346 | 13.4121 | 9.0103 | 5.4216 | 3.8896 | 2.5468 | 1.9718 |   |
| T1 | T2 out, tie closed, both filters, both mills full, 410 MVA | Filter B current, A | 24.7999 | 88.9671 | 22.1346 | 13.4121 | 9.0103 | 5.4216 | 3.8896 | 2.5468 | 1.9718 |   |
| T1 | T2 out, tie closed, both filters, both mills full, 410 MVA | Plant current at 69 kV, A | 3.2529 | 4.6194 | 3.5462 | 3.2452 | 2.321 | 1.505 | 1.094 | 0.7282 | 0.5659 | 8.0452 |
| T1 | T2 out, tie closed, both filters, both mills full, 410 MVA | Same with ambient, A | 7.3826 | 6.9523 | 4.2794 | 3.427 | 2.4219 | 1.524 | 1.1109 | 0.742 | 0.5787 |   |
| T2 | T2 out, tie closed, both filters, both mills full, 527 MVA | Bus A voltage, % | 2.0029 | 2.3515 | 2.4906 | 3.3502 | 2.8104 | 2.3332 | 1.8993 | 1.5341 | 1.2991 | 6.9252 |
| T2 | T2 out, tie closed, both filters, both mills full, 527 MVA | Bus B voltage, % | 2.0029 | 2.3515 | 2.4906 | 3.3502 | 2.8104 | 2.3332 | 1.8993 | 1.5341 | 1.2991 | 6.9252 |
| T2 | T2 out, tie closed, both filters, both mills full, 527 MVA | 69 kV voltage, % | 0.8132 | 1.5741 | 1.1667 | 1.0949 | 0.8802 | 0.6449 | 0.5319 | 0.4367 | 0.3755 | 2.7394 |
| T2 | T2 out, tie closed, both filters, both mills full, 527 MVA | Filter A current, A | 20.3838 | 88.7075 | 21.7859 | 13.0839 | 8.779 | 5.271 | 3.7813 | 2.4757 | 1.9169 |   |
| T2 | T2 out, tie closed, both filters, both mills full, 527 MVA | Filter B current, A | 20.3838 | 88.7075 | 21.7859 | 13.0839 | 8.779 | 5.271 | 3.7813 | 2.4757 | 1.9169 |   |
| T2 | T2 out, tie closed, both filters, both mills full, 527 MVA | Plant current at 69 kV, A | 2.7446 | 4.9029 | 3.7221 | 3.3908 | 2.4233 | 1.5702 | 1.1412 | 0.7594 | 0.5901 | 8.2151 |
| T2 | T2 out, tie closed, both filters, both mills full, 527 MVA | Same with ambient, A | 6.2289 | 7.3791 | 4.4916 | 3.5808 | 2.5287 | 1.59 | 1.1588 | 0.7739 | 0.6034 |   |
| T3 | T2 out, tie closed, both filters, both mills full, 1240 MVA | Bus A voltage, % | 1.4319 | 2.3201 | 2.3913 | 3.151 | 2.6359 | 2.177 | 1.7719 | 1.4311 | 1.2123 | 6.4362 |
| T3 | T2 out, tie closed, both filters, both mills full, 1240 MVA | Bus B voltage, % | 1.4319 | 2.3201 | 2.3913 | 3.151 | 2.6359 | 2.177 | 1.7719 | 1.4311 | 1.2123 | 6.4362 |
| T3 | T2 out, tie closed, both filters, both mills full, 1240 MVA | 69 kV voltage, % | 0.5334 | 1.4329 | 0.9204 | 0.6714 | 0.5173 | 0.327 | 0.2743 | 0.2299 | 0.2014 | 2.0442 |
| T3 | T2 out, tie closed, both filters, both mills full, 1240 MVA | Filter A current, A | 14.5724 | 88.0682 | 20.964 | 12.3228 | 8.2439 | 4.9236 | 3.5317 | 2.312 | 1.7906 |   |
| T3 | T2 out, tie closed, both filters, both mills full, 1240 MVA | Filter B current, A | 14.5724 | 88.0682 | 20.964 | 12.3228 | 8.2439 | 4.9236 | 3.5317 | 2.312 | 1.7906 |   |
| T3 | T2 out, tie closed, both filters, both mills full, 1240 MVA | Plant current at 69 kV, A | 2.0728 | 5.5949 | 4.1353 | 3.7279 | 2.6597 | 1.7205 | 1.2499 | 0.8312 | 0.6458 | 8.9051 |
| T3 | T2 out, tie closed, both filters, both mills full, 1240 MVA | Same with ambient, A | 4.7043 | 8.4206 | 4.9902 | 3.9367 | 2.7753 | 1.7422 | 1.2692 | 0.847 | 0.6604 |   |
| N4 | Normal, both filters, both mills full, 814 MVA (just under Isc/IL = 50, the tightest point for IEEE 519) | Bus A voltage, % | 0.8494 | 2.3527 | 2.2234 | 2.7606 | 2.2884 | 1.8503 | 1.5182 | 1.2358 | 1.0547 | 5.6944 |
| N4 | Normal, both filters, both mills full, 814 MVA (just under Isc/IL = 50, the tightest point for IEEE 519) | Bus B voltage, % | 0.806 | 2.0756 | 1.9579 | 2.3835 | 1.975 | 1.6065 | 1.2962 | 1.0381 | 0.8739 | 4.9473 |
| N4 | Normal, both filters, both mills full, 814 MVA (just under Isc/IL = 50, the tightest point for IEEE 519) | 69 kV voltage, % | 0.5345 | 1.5878 | 1.1379 | 1.0155 | 0.8083 | 0.5785 | 0.4773 | 0.3922 | 0.3378 | 2.5723 |
| N4 | Normal, both filters, both mills full, 814 MVA (just under Isc/IL = 50, the tightest point for IEEE 519) | Filter A current, A | 8.6445 | 78.2762 | 19.1175 | 10.7019 | 7.1026 | 4.1571 | 3.0067 | 1.9844 | 1.5487 |   |
| N4 | Normal, both filters, both mills full, 814 MVA (just under Isc/IL = 50, the tightest point for IEEE 519) | Filter B current, A | 8.2032 | 69.3468 | 16.8559 | 9.2468 | 6.1341 | 3.6115 | 2.5686 | 1.6678 | 1.2838 |   |

… (262 more rows in the original file)

**Sheet: 5 Filter duty**

| Filter component duty |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12.47 kV bus at 105 % at 60 Hz, harmonics from the case, worst tolerance (AE-07 section 3). Percent columns are percent of the limit for the reactor and percent of the unit rating for the capacitors. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Description | 60 Hz, A | 5th, A | Other orders, A rms | Total rms, A | 60 Hz, % of limit | 5th, % of limit | Total, % of limit | Cap rms V, % (110) | Cap peak V, % (120) | Cap rms A, % (135) | Cap kvar, % (135) | Highest 5th found at |
| N1 | Normal, both filters, both mills full, 410 MVA | 198.323 | 79.5526 | 27.6087 | 213.222 | 82.6347 | 88.3917 | 82.0083 | 100.503 | 112.469 | 113.15 | 108.339 | min, A C+0% L-3%, B C+5% L+3% |
| N2 | Normal, both filters, both mills full, 527 MVA | 198.323 | 79.0478 | 26.3316 | 212.843 | 82.6347 | 87.8308 | 81.8625 | 100.493 | 112.148 | 112.948 | 108.246 | measured, A C+0% L-3%, B C+5% L+3% |
| N3 | Normal, both filters, both mills full, 1240 MVA | 198.323 | 77.6763 | 23.6718 | 211.943 | 82.6347 | 86.307 | 81.5164 | 100.473 | 111.484 | 112.471 | 108.039 | duty, A C+0% L-3%, B C+5% L+3% |
| T1 | T2 out, tie closed, both filters, both mills full, 410 MVA | 198.323 | 88.9671 | 36.1021 | 215.786 | 82.6347 | 98.8523 | 82.9947 | 100.563 | 115.273 | 114.51 | 108.82 | min, A C+0% L-3%, B C+5% L+3% |
| T2 | T2 out, tie closed, both filters, both mills full, 527 MVA | 198.323 | 88.7075 | 32.8017 | 215.269 | 82.6347 | 98.5639 | 82.7959 | 100.532 | 114.732 | 114.236 | 108.658 | measured, A C+0% L-3%, B C+5% L+3% |
| T3 | T2 out, tie closed, both filters, both mills full, 1240 MVA | 198.323 | 88.0682 | 29.2356 | 214.468 | 82.6347 | 97.8535 | 82.4877 | 100.496 | 113.874 | 113.811 | 108.435 | duty, A C+0% L-3%, B C+5% L+3% |
| N4 | Normal, both filters, both mills full, 814 MVA (just under Isc/IL = 50, the tightest point for IEEE 519) | 198.323 | 78.2762 | 24.7273 | 212.319 | 82.6347 | 86.9736 | 81.6611 | 100.481 | 111.748 | 112.671 | 108.124 | 814.0, A C+0% L-3%, B C+5% L+3% |
| T4 | T1 out, tie closed, both filters, both mills full | 198.323 | 88.9275 | 35.4893 | 215.693 | 82.6347 | 98.8084 | 82.9589 | 100.557 | 115.179 | 114.461 | 108.79 | min, A C+0% L-3%, B C+5% L+3% |
| P1 | Normal, mill 2 down and filter B open, mill 1 full | 198.323 | 77.2826 | 24.8413 | 212.205 | 82.6347 | 85.8695 | 81.6173 | 100.484 | 111.638 | 112.61 | 108.151 | min, A C+0% L-3% |
| P2 | Normal, mill 1 down and filter A open, mill 2 full | 198.323 | 67.4301 | 21.3057 | 208.758 | 82.6347 | 74.9223 | 80.2917 | 100.423 | 110.114 | 110.781 | 107.501 | min, B C+0% L-3% |
| P3 | T2 out, mill 2 down, filter A only, mill 1 full | 198.323 | 76.8826 | 24.4105 | 211.993 | 82.6347 | 85.4252 | 81.5357 | 100.479 | 111.508 | 112.498 | 108.102 | min, A C+0% L-3% |
| P4 | T2 out, mill 2 down, both filters still in, mill 1 full | 198.323 | 52.7881 | 38.5378 | 205.935 | 82.6347 | 58.6534 | 79.2057 | 100.493 | 111.808 | 109.283 | 107.529 | duty, A C+0% L-3%, B C+5% L+3% |
| F1 | Normal, filter B lost, both mills full | 198.323 | 92.1505 | 29.4446 | 217.991 | 82.6347 | 102.389 | 83.8427 | 100.585 | 113.764 | 115.68 | 109.245 | min, A C+0% L-3% |
| F2 | Normal, filter A lost, both mills full | 198.323 | 85.5055 | 26.847 | 215.172 | 82.6347 | 95.0062 | 82.7584 | 100.533 | 112.702 | 114.184 | 108.693 | min, B C+0% L-3% |
| F5 | Normal, filter B lost, mill 2 drives cut to 35 % | 198.323 | 82.2189 | 26.2935 | 214.014 | 82.6347 | 91.3543 | 82.3132 | 100.514 | 112.318 | 113.57 | 108.487 | min, A C+0% L-3% |
| F6 | Normal, filter A lost, mill 1 drives cut to 35 % | 198.323 | 73.5446 | 23.0976 | 210.768 | 82.6347 | 81.7162 | 81.0648 | 100.457 | 110.97 | 111.848 | 107.868 | min, B C+0% L-3% |
| F3 | T2 out, one filter lost, both mills full | 198.323 | 129.427 | 39.5721 | 235.397 | 82.6347 | 143.807 | 90.5372 | 100.898 | 118.808 | 124.917 | 113.274 | min, A C+0% L-3% |
| F4 | T2 out, one filter lost, both mills' drives cut to 65 % | 198.323 | 88.2325 | 26.8979 | 216.032 | 82.6347 | 98.0362 | 83.0892 | 100.545 | 112.897 | 114.641 | 108.822 | min, A C+0% L-3% |
| P5 | T2 out, both mills down, both filters wrongly left in | 198.323 | 10.1247 | 49.0192 | 204.389 | 82.6347 | 11.2497 | 78.6114 | 100.573 | 109.295 | 108.463 | 107.655 | duty, A C+5% L+3%, B C+0% L-3% |
| T5 | T2 out, both filters, C x L matched within 3 % (release condition) | 198.323 | 79.3307 | 36.1021 | 214.346 | 82.6347 | 88.1452 | 82.4409 | 100.563 | 114.106 | 113.746 | 108.692 | min, A C+0% L-3%, B C+0% L+0% |
| S1 | T2 out, both filters: utility ambient 1.5 x letter | 198.323 | 92.9983 | 42.353 | 218.018 | 82.6347 | 103.332 | 83.8529 | 100.648 | 116.763 | 115.695 | 109.452 | min, A C+0% L-3%, B C+5% L+3% |
| S1M | T2 out, both filters: utility ambient 1.5 x letter, filters matched within 3 % | 198.323 | 83.2223 | 42.353 | 216.406 | 82.6347 | 92.4692 | 83.2332 | 100.648 | 115.743 | 114.84 | 109.329 | duty, A C+0% L-3%, B C+0% L+0% |
| S2 | T2 out, both filters: highest single 10-min value of each mill stacked | 198.323 | 90.0377 | 37.2598 | 216.299 | 82.6347 | 100.042 | 83.192 | 100.578 | 115.591 | 114.783 | 108.954 | min, A C+0% L-3%, B C+5% L+3% |
| S2M | T2 out, both filters: highest single 10-min value of each mill stacked, filters matched within 3 % | 198.323 | 80.2853 | 37.2598 | 214.82 | 82.6347 | 89.2059 | 82.6232 | 100.578 | 114.439 | 113.998 | 108.82 | min, A C+0% L-3%, B C+0% L+0% |
| S3 | T2 out, both filters: only 90 % of the motors running | 198.323 | 89.2863 | 38.2199 | 216.169 | 82.6347 | 99.207 | 83.1421 | 100.585 | 115.615 | 114.714 | 108.942 | min, A C+0% L-3%, B C+5% L+3% |
| S4 | T2 out, both filters: only 80 % of the motors running | 198.323 | 89.6078 | 40.9011 | 216.635 | 82.6347 | 99.5642 | 83.3213 | 100.616 | 116.012 | 114.961 | 109.095 | min, A C+5% L+3%, B C+0% L-3% |
| S5 | T2 out, both filters: 5th, 7th, 17th, 19th of the two mills opposing (not relied on) | 198.323 | 15.9205 | 29.4513 | 200.792 | 82.6347 | 17.6894 | 77.2277 | 100.328 | 106.766 | 106.554 | 106.16 | duty, A C+0% L-3%, B C+5% L+3% |
| S6 | T2 out, both filters: drive builder's typical spectrum (not used) | 198.323 | 73.8307 | 32.5255 | 210.791 | 82.6347 | 82.0341 | 81.0734 | 100.443 | 112.449 | 111.86 | 107.654 | min, A C+0% L-3%, B C+5% L+3% |
| S7 | Normal, both filters: highest single 10-min value of each mill stacked | 198.323 | 80.6474 | 28.0326 | 213.642 | 82.6347 | 89.6083 | 82.1699 | 100.512 | 112.676 | 113.373 | 108.423 | min, A C+0% L-3%, B C+5% L+3% |
| E1 | Expected reading, normal: mid-tolerance, 527 MVA, 5/7/17/19 opposing | 193.042 | 65.2988 | 23.0222 | 205.084 | 80.4344 | 72.5542 | 78.8784 | 100.191 | 110.446 | 108.831 | 104.939 | measured, A C+2% L+0%, B C+2% L+0% |
| E2 | Expected reading, T2 out: mid-tolerance, 527 MVA, 5/7/17/19 opposing | 193.042 | 11.6874 | 22.4012 | 194.689 | 80.4344 | 12.986 | 74.8804 | 99.9901 | 105.183 | 103.315 | 102.748 | measured, A C+2% L+0%, B C+2% L+0% |
| A1N | Alternative PL-796-300 x 6 + FR-544: normal | 240.655 | 67.2221 | 45.6348 | 252.211 | 100.273 | 74.6912 | 97.0043 | 101.638 | 113.931 | 111.533 | 110.283 | min, A C+0% L-3%, B C+5% L+3% |
| A1T | Alternative PL-796-300 x 6 + FR-544: T2 out, both filters | 240.655 | 72.0278 | 88.2876 | 262.653 | 100.273 | 80.0309 | 101.02 | 102.162 | 120.612 | 116.151 | 113.594 | min, A C+0% L-3%, B C+5% L+3% |
| A2N | Alternative PL-832-400 x 5 + FR-544: normal | 245.036 | 66.3659 | 53.5297 | 257.769 | 102.098 | 73.7399 | 99.1421 | 97.4096 | 110.045 | 107.232 | 101.505 | min, A C+0% L-3%, B C+5% L+3% |
| A2T | Alternative PL-832-400 x 5 + FR-544: T2 out, both filters | 245.036 | 71.0352 | 90.9607 | 267.105 | 102.098 | 78.928 | 102.733 | 97.8761 | 115.229 | 111.116 | 104.301 | min, A C+0% L-3%, B C+5% L+3% |
| A3N | Alternative PL-954-400 x 6 + FR-544: normal | 222.317 | 71.4873 | 31.2842 | 233.773 | 92.6322 | 79.4304 | 89.9129 | 84.3451 | 93.349 | 92.9249 | 75.8865 | min, A C+0% L-3%, B C+5% L+3% |
| A3T | Alternative PL-954-400 x 6 + FR-544: T2 out, both filters | 222.317 | 77.2394 | 81.8987 | 245.172 | 92.6322 | 85.8216 | 94.2968 | 84.8755 | 100.744 | 97.4557 | 78.721 | min, A C+0% L-3%, B C+5% L+3% |
| A4N | Alternative PL-796-400 x 4 + FR-544: normal | 212.329 | 74.4128 | 28.7384 | 224.933 | 88.4706 | 82.6808 | 86.5128 | 100.833 | 111.887 | 111.904 | 108.634 | min, A C+0% L-3%, B C+5% L+3% |
| A4T | Alternative PL-796-400 x 4 + FR-544: T2 out, both filters | 212.329 | 81.144 | 56.9391 | 229.547 | 88.4706 | 90.16 | 88.2872 | 101.118 | 117.251 | 114.2 | 110.447 | min, A C+0% L-3%, B C+5% L+3% |
| A5N | Alternative PL-832-400 x 4 + FR-544: normal | 193.381 | 81.7499 | 27.4235 | 209.311 | 80.5753 | 90.8332 | 80.5042 | 96.0496 | 107.908 | 108.842 | 99.1315 | min, A C+0% L-3%, B C+5% L+3% |
| A5T | Alternative PL-832-400 x 4 + FR-544: T2 out, both filters | 193.381 | 92.8363 | 33.4128 | 211.855 | 80.5753 | 103.151 | 81.4826 | 96.0818 | 110.519 | 110.165 | 99.6242 | min, A C+0% L-3%, B C+5% L+3% |
| A6N | Alternative PL-720-300 x 4 + FR-544: normal | 193.683 | 81.6087 | 27.4325 | 209.546 | 80.7012 | 90.6763 | 80.5946 | 110.998 | 124.67 | 125.728 | 132.373 | min, A C+0% L-3%, B C+5% L+3% |
| A6T | Alternative PL-720-300 x 4 + FR-544: T2 out, both filters | 193.683 | 92.5756 | 33.5065 | 212.085 | 80.7012 | 102.862 | 81.5711 | 111.037 | 127.688 | 127.251 | 133.024 | min, A C+0% L-3%, B C+5% L+3% |
| A3F | Alternative PL-954-400 x 6 + FR-544: T2 out, one filter, both mills full | 222.317 | 113.766 | 38.992 | 249.631 | 92.6322 | 126.407 | 96.0119 | 84.5342 | 96.9769 | 99.2283 | 77.6934 | min, A C+0% L-3% |
| A3L | Alternative PL-954-400 x 6 + FR-544: T2 out, one filter, drives cut to 72 % | 222.317 | 84.7984 | 29.3279 | 237.58 | 92.6322 | 94.2204 | 91.3768 | 84.373 | 93.7383 | 94.4379 | 76.2368 | min, A C+0% L-3% |

**Sheet: 6 Utility point**

| IEEE Std 519-2022 check at the 69 kV delivery point |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IL is the mean of the 12 monthly maximum-demand currents with the filters in service. Currents are the plant's own, both mills added by magnitude, worst tolerance. The limit row follows Isc/IL at each fault level. |   |   |   |   |   |   |   |   |   |   |   |   |
| Maximum demand load current IL, A at 69 kV | 136.404 |   |   |   |   |   |   |   |   |   |   |   |
| N1: Normal, both mills full, 410 MVA | Isc/IL | h3 | h5 | h7 | h11 | h13 | h17 | h19 | h23 | h25 | TDD / THD | Result |
| Current, % of IL | 25.1505 | 1.2206 | 4.7677 | 3.4073 | 3.0332 | 2.1597 | 1.3943 | 1.0124 | 0.6729 | 0.5227 | 7.3069 |   |
| Current limit, % |   | 7 | 7 | 7 | 3.5 | 3.5 | 2.5 | 2.5 | 1 | 1 | 8 | pass |
| Voltage at 69 kV, % (ambient included) |   | 0.7265 | 1.7673 | 1.4492 | 1.5467 | 1.2629 | 0.9762 | 0.7995 | 0.6507 | 0.5555 | 3.4731 |   |
| Voltage limit, % |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 5 | pass |
| N2: Normal, both mills full, 527 MVA | Isc/IL | h3 | h5 | h7 | h11 | h13 | h17 | h19 | h23 | h25 | TDD / THD | Result |
| Current, % of IL | 32.3276 | 1.1095 | 5.1903 | 3.6322 | 3.2088 | 2.282 | 1.4715 | 1.0681 | 0.7096 | 0.5512 | 7.809 |   |
| Current limit, % |   | 7 | 7 | 7 | 3.5 | 3.5 | 2.5 | 2.5 | 1 | 1 | 8 | pass |
| Voltage at 69 kV, % (ambient included) |   | 0.6311 | 1.6958 | 1.3213 | 1.3261 | 1.0738 | 0.8105 | 0.6652 | 0.5429 | 0.4647 | 3.0889 |   |
| Voltage limit, % |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 5 | pass |
| N4: Normal, both mills full, 814 MVA | Isc/IL | h3 | h5 | h7 | h11 | h13 | h17 | h19 | h23 | h25 | TDD / THD | Result |
| Current, % of IL | 49.933 | 0.9969 | 5.8287 | 3.9546 | 3.456 | 2.4537 | 1.5795 | 1.146 | 0.761 | 0.591 | 8.5619 |   |
| Current limit, % |   | 7 | 7 | 7 | 3.5 | 3.5 | 2.5 | 2.5 | 1 | 1 | 8 | over on peak, see below |
| Voltage at 69 kV, % (ambient included) |   | 0.5345 | 1.5878 | 1.1379 | 1.0155 | 0.8083 | 0.5785 | 0.4773 | 0.3922 | 0.3378 | 2.5723 |   |
| Voltage limit, % |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 5 | pass |
| N3: Normal, both mills full, 1240 MVA | Isc/IL | h3 | h5 | h7 | h11 | h13 | h17 | h19 | h23 | h25 | TDD / THD | Result |
| Current, % of IL | 76.0649 | 0.9368 | 6.3189 | 4.1891 | 3.6326 | 2.576 | 1.6563 | 1.2013 | 0.7974 | 0.6191 | 9.1319 |   |
| Current limit, % |   | 10 | 10 | 10 | 4.5 | 4.5 | 4 | 4 | 1.5 | 1.5 | 12 | pass |
| Voltage at 69 kV, % (ambient included) |   | 0.483 | 1.5048 | 1.0045 | 0.7937 | 0.6192 | 0.4138 | 0.3441 | 0.2854 | 0.248 | 2.2255 |   |
| Voltage limit, % |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 5 | pass |
| T1: T2 out, both mills full, 410 MVA | Isc/IL | h3 | h5 | h7 | h11 | h13 | h17 | h19 | h23 | h25 | TDD / THD | Result |
| Current, % of IL | 25.1505 | 2.3848 | 3.3865 | 2.5998 | 2.3791 | 1.7015 | 1.1033 | 0.802 | 0.5338 | 0.4149 | 5.8981 |   |
| Current limit, % |   | 7 | 7 | 7 | 3.5 | 3.5 | 2.5 | 2.5 | 1 | 1 | 8 | pass |
| Voltage at 69 kV, % (ambient included) |   | 1.0268 | 1.6319 | 1.2716 | 1.2778 | 1.0374 | 0.7829 | 0.6437 | 0.5266 | 0.4512 | 3.0906 |   |
| Voltage limit, % |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 5 | pass |
| T2: T2 out, both mills full, 527 MVA | Isc/IL | h3 | h5 | h7 | h11 | h13 | h17 | h19 | h23 | h25 | TDD / THD | Result |
| Current, % of IL | 32.3276 | 2.0121 | 3.5944 | 2.7287 | 2.4858 | 1.7766 | 1.1512 | 0.8366 | 0.5567 | 0.4326 | 6.0226 |   |
| Current limit, % |   | 7 | 7 | 7 | 3.5 | 3.5 | 2.5 | 2.5 | 1 | 1 | 8 | pass |
| Voltage at 69 kV, % (ambient included) |   | 0.8132 | 1.5741 | 1.1667 | 1.0949 | 0.8802 | 0.6449 | 0.5319 | 0.4367 | 0.3755 | 2.7394 |   |
| Voltage limit, % |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 5 | pass |
| T3: T2 out, both mills full, 1240 MVA | Isc/IL | h3 | h5 | h7 | h11 | h13 | h17 | h19 | h23 | h25 | TDD / THD | Result |
| Current, % of IL | 76.0649 | 1.5196 | 4.1017 | 3.0316 | 2.733 | 1.9499 | 1.2613 | 0.9163 | 0.6094 | 0.4735 | 6.5285 |   |
| Current limit, % |   | 10 | 10 | 10 | 4.5 | 4.5 | 4 | 4 | 1.5 | 1.5 | 12 | pass |
| Voltage at 69 kV, % (ambient included) |   | 0.5334 | 1.4329 | 0.9204 | 0.6714 | 0.5173 | 0.327 | 0.2743 | 0.2299 | 0.2014 | 2.0442 |   |
| Voltage limit, % |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 5 | pass |
| For comparison, B1 (no filters): voltage, % |   | 0.434 | 4.6596 | 2.5753 | 2.5952 | 2.0928 | 1.6226 | 1.3184 | 1.0626 | 0.9026 | 6.7796 |   |
| Weekly 95th percentile basis at 814 MVA |   | Value |   |   |   |   |   |   |   |   |   |   |
| 5th harmonic, both mills, 95th percentile of running intervals / value used |   | 0.9265 |   |   |   |   |   |   |   |   |   |   |
| TDD at 814 MVA on that basis, % (limit 8) |   | 7.9326 |   |   |   |   |   |   |   |   |   |   |
| IEEE 519 tests the weekly 95th percentile of 10-min values. The rows above use the full-load peak, which is stricter. With the two mills opposing at the 5th and 7th, as the recorders show, TDD at 814 MVA is 4.6 %. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 7 Stock screen**

| Every capacitor and reactor pair in stock, 1 to 6 units per phase |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All builds in stock list SL-26-10 tuned above the 2nd order, largest first. Both arrangements use both filters, both mills full, 410 / 527 / 1,240 MVA and the 16 tolerance pairs. Sort or filter on the last columns. Red marks a limit exceeded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Capacitor | Units per phase | Reactor | Tuned order | Mvar at 12.47 kV | Two in stock | Normal: highest order % | Normal: THD % | Normal: 60 Hz % limit | Normal: 5th % limit | Normal: rms % limit | Normal: cap rms % | Normal: cap peak % | T2 out: highest order % | T2 out: THD % | T2 out: 60 Hz % limit |
| PL-796-400 | 6 | FR-660 | 3.2574 | 6.5029 | yes | 4.7337 | 8.0079 | 139.491 | 67.7011 | 132.691 | 105.792 | 111.475 | 5.0704 | 8.9033 | 139.491 |
| PL-796-400 | 6 | FR-544 | 3.5879 | 6.3861 | yes | 4.7302 | 7.5589 | 136.763 | 62.6796 | 132.447 | 103.968 | 120.766 | 4.1441 | 7.807 | 136.763 |
| PL-796-400 | 6 | FR-455 | 3.9232 | 6.2993 | yes | 5.7427 | 8.2827 | 124.376 | 88.1197 | 129.351 | 102.771 | 120.498 | 3.2211 | 6.7848 | 124.376 |
| PL-796-400 | 6 | FR-415 | 4.1079 | 6.2611 | yes | 6.2207 | 8.3653 | 114.73 | 95.505 | 120.869 | 102.367 | 120.044 | 3.4648 | 6.4378 | 114.73 |
| PL-796-400 | 6 | FR-380 | 4.2929 | 6.228 | yes | 6.2763 | 8.2718 | 103.032 | 103.084 | 108.564 | 101.705 | 119.132 | 6.189 | 7.9423 | 103.032 |
| PL-796-400 | 6 | FR-345 | 4.5054 | 6.1952 | yes | 4.5841 | 6.7423 | 102.444 | 112.002 | 105.168 | 100.751 | 115.022 | 6.5958 | 8.111 | 102.444 |
| PL-720-300 | 6 | FR-660 | 3.4022 | 5.9099 | yes | 4.6018 | 7.9183 | 126.672 | 70.2683 | 121.197 | 115.922 | 129.619 | 4.9025 | 8.7856 | 126.672 |
| PL-832-400 | 6 | FR-660 | 3.4047 | 5.9003 | yes | 4.5993 | 7.9168 | 126.466 | 70.3158 | 121.092 | 100.306 | 112.26 | 4.8995 | 8.7835 | 126.466 |
| PL-720-300 | 6 | FR-544 | 3.7474 | 5.8133 | yes | 5.2166 | 8.2555 | 124.418 | 65.5443 | 127.049 | 115.029 | 135.643 | 3.9214 | 7.6694 | 124.418 |
| PL-832-400 | 6 | FR-544 | 3.7502 | 5.804 | yes | 5.2471 | 8.2729 | 124.219 | 65.5977 | 126.715 | 99.5179 | 117.28 | 3.9173 | 7.6671 | 124.219 |
| PL-720-300 | 6 | FR-455 | 4.0976 | 5.7413 | yes | 6.0109 | 8.5785 | 113.301 | 92.9084 | 119.424 | 113.234 | 133.253 | 5.7801 | 8.1395 | 113.301 |
| PL-832-400 | 6 | FR-455 | 4.1006 | 5.7323 | yes | 5.9999 | 8.584 | 113.122 | 92.9985 | 119.245 | 97.9777 | 115.315 | 5.856 | 8.1913 | 113.122 |
| PL-720-300 | 6 | FR-415 | 4.2905 | 5.7095 | yes | 4.7775 | 7.426 | 104.575 | 101.182 | 107.698 | 112.135 | 129.025 | 6.2685 | 8.3619 | 104.575 |
| PL-832-400 | 6 | FR-415 | 4.2937 | 5.7006 | yes | 4.697 | 7.3721 | 104.411 | 101.29 | 107.415 | 97.0172 | 111.499 | 6.2324 | 8.3475 | 104.411 |
| PL-720-300 | 6 | FR-380 | 4.4837 | 5.682 | yes | 2.995 | 6.0356 | 93.9605 | 109.766 | 95.4216 | 111.266 | 124.648 | 6.7608 | 8.4221 | 93.9605 |
| PL-832-400 | 6 | FR-380 | 4.487 | 5.6731 | yes | 2.9559 | 6.0136 | 93.8136 | 109.893 | 95.2577 | 96.2764 | 107.803 | 6.7441 | 8.4069 | 93.8136 |
| PL-720-300 | 6 | FR-345 | 4.7057 | 5.6547 | yes | 2.4722 | 5.2388 | 93.471 | 121.888 | 95.0678 | 110.632 | 122.762 | 6.9622 | 8.4393 | 93.471 |
| PL-832-400 | 6 | FR-345 | 4.7092 | 5.6459 | yes | 2.4718 | 5.2283 | 93.3257 | 122.087 | 94.9363 | 95.7314 | 106.213 | 6.9753 | 8.4486 | 93.3257 |
| PL-796-400 | 5 | FR-660 | 3.5683 | 5.3267 | yes | 4.7289 | 7.9716 | 114.085 | 73.6251 | 118.326 | 104.568 | 123.242 | 4.6887 | 8.6433 | 114.085 |
| PL-796-400 | 5 | FR-544 | 3.9304 | 5.2481 | yes | 5.7735 | 8.938 | 112.253 | 69.3597 | 114.532 | 103.18 | 122.226 | 5.4032 | 8.4519 | 112.253 |
| PL-796-400 | 5 | FR-455 | 4.2976 | 5.1893 | yes | 2.8902 | 6.6053 | 102.358 | 99.4218 | 103.332 | 101.157 | 113.417 | 6.4148 | 8.7557 | 102.358 |
| PL-796-400 | 5 | FR-415 | 4.5 | 5.1633 | yes | 2.7446 | 5.8452 | 94.5296 | 109.004 | 95.7556 | 100.55 | 111.539 | 6.7366 | 8.7745 | 94.5296 |
| PL-796-400 | 5 | FR-380 | 4.7026 | 5.1408 | yes | 2.6026 | 5.3015 | 84.9772 | 120.522 | 86.9823 | 100.077 | 111.043 | 6.8157 | 8.5544 | 84.9772 |
| PL-796-400 | 5 | FR-345 | 4.9354 | 5.1185 | yes | 2.4446 | 4.8014 | 84.5766 | 136.945 | 87.5944 | 99.6316 | 111.187 | 5.639 | 7.4342 | 84.5766 |
| PL-720-300 | 5 | FR-660 | 3.7269 | 4.8485 | yes | 5.2099 | 9.1715 | 103.778 | 77.3235 | 108.527 | 115.158 | 136.635 | 4.4601 | 8.5092 | 103.778 |
| PL-832-400 | 5 | FR-660 | 3.7297 | 4.8408 | yes | 5.2301 | 9.181 | 103.611 | 77.3927 | 108.487 | 99.6591 | 118.345 | 4.4559 | 8.5071 | 103.611 |
| PL-720-300 | 5 | FR-544 | 4.1051 | 4.7833 | yes | 3.2895 | 7.4134 | 102.26 | 73.6585 | 99.3475 | 112.582 | 127.291 | 6.0393 | 9.1108 | 102.26 |
| PL-832-400 | 5 | FR-544 | 4.1081 | 4.7758 | yes | 3.2845 | 7.3894 | 102.098 | 73.7399 | 99.1421 | 97.4096 | 110.045 | 6.0648 | 9.125 | 102.098 |
| PL-796-300 | 6 | FR-660 | 3.7613 | 4.7535 | yes | 5.2161 | 9.0366 | 101.732 | 78.1989 | 106.118 | 103.956 | 123.221 | 4.564 | 8.6481 | 101.732 |
| PL-720-300 | 5 | FR-455 | 4.4886 | 4.7344 | yes | 2.87 | 5.9877 | 93.3466 | 106.957 | 94.7519 | 111.193 | 123.147 | 6.4361 | 8.923 | 93.3466 |
| PL-832-400 | 5 | FR-455 | 4.492 | 4.7271 | yes | 2.8696 | 5.9815 | 93.2007 | 107.102 | 94.6264 | 96.2173 | 106.573 | 6.4633 | 8.9402 | 93.2007 |
| PL-720-300 | 5 | FR-415 | 4.7 | 4.7128 | yes | 2.7219 | 5.4592 | 86.2489 | 119.174 | 88.6495 | 110.667 | 123.245 | 4.9842 | 7.5269 | 86.2489 |
| PL-832-400 | 5 | FR-415 | 4.7035 | 4.7055 | yes | 2.7215 | 5.4542 | 86.1147 | 119.402 | 88.5399 | 95.7627 | 106.666 | 4.904 | 7.4715 | 86.1147 |
| PL-720-300 | 5 | FR-380 | 4.9117 | 4.694 | yes | 2.5774 | 5.0073 | 77.5654 | 135.216 | 81.0567 | 110.228 | 123.612 | 3.4564 | 6.2152 | 77.5654 |
| PL-796-300 | 6 | FR-544 | 4.143 | 4.6908 | yes | 3.226 | 7.1678 | 100.273 | 74.6912 | 97.0043 | 101.638 | 113.931 | 6.2662 | 9.2175 | 100.273 |
| PL-832-400 | 5 | FR-380 | 4.9153 | 4.6868 | yes | 2.577 | 5.0033 | 77.4453 | 135.511 | 80.9703 | 95.3842 | 106.991 | 3.4125 | 6.1886 | 77.4453 |
| PL-720-300 | 5 | FR-345 | 5.1548 | 4.6754 | yes | 2.4166 | 4.5994 | 77.2316 | 157.59 | 82.5715 | 109.842 | 124.408 | 2.6312 | 5.4056 | 77.2316 |
| PL-832-400 | 5 | FR-345 | 5.1586 | 4.6682 | yes | 2.4161 | 4.5971 | 77.1125 | 158.058 | 82.5047 | 95.0519 | 107.703 | 2.6069 | 5.3925 | 77.1125 |
| PL-796-300 | 6 | FR-455 | 4.5301 | 4.6438 | yes | 2.8654 | 5.9135 | 91.5525 | 108.8 | 93.2223 | 100.478 | 111.454 | 6.1855 | 8.7129 | 91.5525 |
| PL-796-300 | 6 | FR-415 | 4.7434 | 4.623 | yes | 2.7168 | 5.3986 | 84.5993 | 122.091 | 87.3139 | 100.019 | 111.648 | 4.0944 | 6.9363 | 84.5993 |
| PL-796-300 | 6 | FR-380 | 4.957 | 4.6049 | yes | 2.5718 | 4.9591 | 76.0882 | 138.999 | 80.013 | 99.6373 | 112.07 | 2.9796 | 5.9341 | 76.0882 |
| PL-796-300 | 6 | FR-345 | 5.2024 | 4.587 | yes | 2.4102 | 4.5737 | 75.7669 | 163.656 | 81.7874 | 99.313 | 113.097 | 2.5482 | 5.2639 | 75.7669 |
| PL-954-400 | 6 | FR-660 | 3.904 | 4.3885 | yes | 4.1181 | 8.5653 | 93.8758 | 82.1526 | 94.8369 | 85.8189 | 99.3847 | 5.7732 | 9.5581 | 93.8758 |
| PL-954-400 | 6 | FR-544 | 4.3001 | 4.335 | yes | 3.1283 | 6.6987 | 92.6322 | 79.4304 | 89.9129 | 84.3451 | 93.349 | 6.1584 | 9.3727 | 92.6322 |
| PL-832-300 | 6 | FR-660 | 3.9314 | 4.3232 | yes | 3.971 | 8.2448 | 92.4705 | 82.9793 | 92.3138 | 98.1422 | 112.207 | 5.6334 | 9.592 | 92.4705 |
| PL-954-400 | 6 | FR-455 | 4.7019 | 4.2949 | yes | 2.8459 | 5.6615 | 84.6464 | 117.972 | 87.6151 | 83.5422 | 93.5277 | 3.0969 | 6.6597 | 84.6464 |
| PL-954-400 | 6 | FR-415 | 4.9233 | 4.2771 | yes | 2.695 | 5.186 | 78.2464 | 136.279 | 82.6455 | 83.21 | 94.0187 | 2.9033 | 5.9061 | 78.2464 |
| PL-832-300 | 6 | FR-544 | 4.3303 | 4.2713 | yes | 3.1252 | 6.6435 | 91.2637 | 80.4374 | 88.7779 | 96.6314 | 106.932 | 5.9296 | 9.197 | 91.2637 |
| PL-954-400 | 6 | FR-380 | 5.145 | 4.2616 | yes | 2.5475 | 4.8079 | 70.3969 | 159.029 | 76.6019 | 82.9649 | 94.8973 | 2.7177 | 5.3827 | 70.3969 |
| PL-954-400 | 6 | FR-345 | 5.3997 | 4.2462 | yes | 2.6182 | 4.8915 | 70.1218 | 195.748 | 79.8502 | 82.8133 | 96.9346 | 2.5151 | 4.9854 | 70.1218 |
| PL-832-300 | 6 | FR-455 | 4.735 | 4.2323 | yes | 2.8421 | 5.6189 | 83.4082 | 120.35 | 86.6626 | 95.7356 | 107.416 | 3.0919 | 6.5003 | 83.4082 |
| PL-832-300 | 6 | FR-415 | 4.9579 | 4.215 | yes | 2.6906 | 5.1513 | 77.1069 | 139.477 | 81.9178 | 95.3693 | 108.052 | 2.8977 | 5.8171 | 77.1069 |
| PL-832-300 | 6 | FR-380 | 5.1812 | 4.2 | yes | 2.5427 | 4.7891 | 69.3757 | 164.155 | 76.1657 | 95.106 | 109.307 | 2.7117 | 5.3294 | 69.3757 |
| PL-796-400 | 4 | FR-660 | 3.9895 | 4.1899 | yes | 3.8834 | 7.8396 | 89.6042 | 84.8044 | 88.4255 | 102.19 | 114.746 | 5.8502 | 9.8178 | 89.6042 |
| PL-832-300 | 6 | FR-345 | 5.4377 | 4.1851 | yes | 2.9496 | 5.04 | 69.1085 | 203.632 | 80.1004 | 95.0192 | 111.883 | 2.5085 | 4.9686 | 69.1085 |
| PL-796-400 | 4 | FR-544 | 4.3943 | 4.1412 | yes | 3.1186 | 6.5387 | 88.4706 | 82.6808 | 86.5128 | 100.833 | 111.887 | 4.3904 | 8.2248 | 88.4706 |
| PL-796-400 | 4 | FR-455 | 4.8049 | 4.1045 | yes | 2.8337 | 5.5333 | 80.88 | 125.772 | 84.7788 | 99.9485 | 112.716 | 3.0812 | 6.2609 | 80.88 |

… (411 more rows and more columns in the original file)

**Sheet: 8 Kvar and unit loss**

| Leading kvar, bus voltage and loss of a capacitor unit |   |   |   |   |   |
|---|---|---|---|---|---|
| Kvar cases: 72.5 kV delivery voltage, filters at the top of tolerance (+5 % C, +3 % L). Plus is lagging. The schedule allows 1,500 kvar leading. |   |   |   |   |   |
| State | Meter kvar | Bus A, % V | Bus B, % V | 1,500 kvar rule |   |
| Both mills full, both filters in | 6057.91 | 103.286 | 103.543 | ok |   |
| Mill 1 down, filter A left in, mill 2 full | -1537.07 | 107.271 | 103.543 | BREACH |   |
| Mill 2 down, filter B left in, mill 1 full | -937.482 | 103.286 | 107.159 | ok |   |
| Both mills down, both filters left in | -8532.46 | 107.271 | 107.159 | BREACH |   |
| Both mills down, both filters open | 672.403 | 104.925 | 104.853 | ok |   |
| T2 out, both mills full, both filters in | 7222.18 | 101.303 | 101.303 | ok |   |
| T2 out, one mill down, both filters left in | -1676.4 | 105.8 | 105.8 | BREACH |   |
| Units out in one phase of filter A | Arrangement | Neutral V, min | Neutral V, max | 5th in worst phase, A | Remaining units, 60 Hz V, % of rating |
| 0 | Normal | 0 | 0 | 78.2144 | 100.232 |
| 0 | T2 out | 0 | 0 | 79.3307 | 100.232 |
| 1 | Normal | 562.68 | 565.414 | 101.469 | 106.548 |
| 1 | T2 out | 562.68 | 565.414 | 158.276 | 106.548 |
| 2 | Normal | 1202.2 | 1206.88 | 212.982 | 113.713 |
| 2 | T2 out | 1202.2 | 1206.88 | 539.433 | 113.713 |
| Highest neutral voltage from tolerance alone, V | 130.676 |   |   |   |   |
| Lowest neutral voltage with one unit out, V | 402.132 |   |   |   |   |
| 59N setting, V primary (between the two) | 270 |   |   |   |   |
| Two recorded weeks with the filters put on (bank A out, tie open, filter in above 4,000 kvar) | Value | Unit |   |   |   |
| Open-circuit 69 kV voltage implied by the recorders, mean | 73.2665 | kV |   |   |   |
| Bus A above 105 % (13.09 kV) with its filter in, share of intervals | 7.2961 | % |   |   |   |
| Bus B above 105 % with its filter in, share of intervals | 9.1006 | % |   |   |   |
| Highest bus voltage with a filter in | 105.822 | % of 12.47 |   |   |   |
| Delivery voltage with both filters in, lowest | 71.9417 | kV |   |   |   |
| Delivery voltage with both filters in, highest | 73.299 | kV |   |   |   |
| Share of intervals above 72.5 kV delivery | 59.9315 | % |   |   |   |
| Highest bus voltage while delivery is at or below 72.5 kV | 104.589 | % of 12.47 |   |   |   |
| Least lagging kvar at the meter | 1207.87 | kvar |   |   |   |

**Sheet: 9 Billing**

| Power factor adjustment, 12 months, as billed and with the filters |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As billed: live check of schedule 5.2 on the billing history. With filters: the same loads, bank A removed, filters at nominal (the least they can be), 72.0 kV delivery. kW and kvar with filters come from the model load flow; power factor and dollars are live. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Metered kW | Metered kvar | PF | PF adjustment, formula \$ | PF adjustment, billed \$ | Bank A in? | kW with filters | kvar with filters | PF with filters | PF adjustment with filters \$ | Saving \$ | Bus A, % V | Bus B, % V |
| 2025-10 | 15144 | 13344 | 0.75 | 47855 | 47855 | no | 15125 | 4751 | 0.954 | 0 | 47855 | 102.904 | 103.127 |
| 2025-11 | 14832 | 8832 | 0.859 | 18619.4 | 18619.4 | yes | 14823 | 4355 | 0.959 | 0 | 18619.4 | 103.01 | 103.225 |
| 2025-12 | 14232 | 8196 | 0.867 | 16145.2 | 16145.2 | yes | 14224 | 3719 | 0.967 | 0 | 16145.2 | 103.18 | 103.383 |
| 2026-01 | 14544 | 12708 | 0.753 | 45089.3 | 45089.3 | no | 14526 | 4116 | 0.962 | 0 | 45089.3 | 103.074 | 103.285 |
| 2026-02 | 14952 | 13008 | 0.754 | 46057.7 | 46057.7 | no | 14966 | 5315 | 0.942 | 1506.13 | 44551.6 | 101.518 | 101.518 |
| 2026-03 | 15240 | 9288 | 0.854 | 20301 | 20301 | yes | 15231 | 4811 | 0.954 | 0 | 20301 | 102.888 | 103.112 |
| 2026-04 | 15396 | 9468 | 0.852 | 20985.2 | 20985.2 | yes | 15386 | 4991 | 0.951 | 0 | 20985.2 | 102.84 | 103.067 |
| 2026-05 | 15552 | 13752 | 0.749 | 49456 | 49456 | no | 15532 | 5159 | 0.949 | 193.945 | 49262 | 102.795 | 103.026 |
| 2026-06 | 16008 | 15240 | 0.724 | 59214.1 | 59214.1 | no | 15985 | 6645 | 0.923 | 5541.06 | 53673.1 | 102.4 | 102.661 |
| 2026-07 | 16248 | 11472 | 0.817 | 31343.5 | 31343.5 | yes | 16236 | 6993 | 0.918 | 6706.64 | 24636.9 | 102.306 | 102.575 |
| 2026-08 | 16164 | 15636 | 0.719 | 61539 | 61539 | no | 16140 | 7040 | 0.917 | 6882.82 | 54656.2 | 102.294 | 102.564 |
| 2026-09 | 16224 | 15276 | 0.728 | 58627 | 58627 | no | 16201 | 6681 | 0.924 | 5402.09 | 53224.9 | 102.39 | 102.651 |
| 12 months |   |   |   | 475232 | 475232 |   |   |   | 0.917 | 26232.7 | 449000 |   |   |
| February is run with T2 out and the tie closed. Column J in the total row is the lowest month. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Other sizes | Mvar each |   | Lowest PF |   | \$ per year |   |   |   |   |   |   |   |   |
| Release | 3.8691 |   | 0.917 |   | 26232.9 |   |   |   |   |   |   |   |   |
| Needed for 0.95 every month | 4.62 |   | 0.95 |   | 0 |   |   |   |   |   |   |   |   |
| Release at 71.2 kV | 3.8691 |   | 0.912 |   | 32211.8 |   |   |   |   |   |   |   |   |
| Release at 72.5 kV | 3.8691 |   | 0.919 |   | 23119.8 |   |   |   |   |   |   |   |   |
| Release with both NLTCs one step up (+2.5 %) | 3.8691 |   | 0.906 |   | 42244.9 |   |   |   |   |   |   |   |   |
| Other builds, normal all year | Mvar each |   | Lowest PF |   | \$ per year |   |   |   |   |   |   |   |   |
| 796-300 x 5 | 3.8691 |   | 0.917 |   | 24726.7 |   |   |   |   |   |   |   |   |
| 796-300 x 6 | 4.6908 |   | 0.952 |   | 0 |   |   |   |   |   |   |   |   |
| 832-400 x 5 | 4.7758 |   | 0.956 |   | 0 |   |   |   |   |   |   |   |   |
| 954-400 x 6 | 4.335 |   | 0.938 |   | 6919.74 |   |   |   |   |   |   |   |   |
| 796-400 x 4 | 4.1412 |   | 0.929 |   | 13745.9 |   |   |   |   |   |   |   |   |
| 832-400 x 4 | 3.7731 |   | 0.912 |   | 29749.3 |   |   |   |   |   |   |   |   |
| 720-300 x 4 | 3.779 |   | 0.912 |   | 29749.3 |   |   |   |   |   |   |   |   |

**Sheet: 10 Hand check**

| Live check of the release and of the governing case |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every number below is a formula on sheet 1. Part C solves case T1 (T2 out, tie closed, both filters, both mills full, 410 MVA) at the tolerance pair that gives the highest 5th harmonic current, and compares it with the model. |   |   |   |   |   |   |   |   |   |   |
| A. Release filter at nominal values | Value | Unit |   |   |   |   |   |   |   |   |
| Capacitive reactance per phase | 42.2411 | ohm |   |   |   |   |   |   |   |   |
| Reactor reactance | 2.0508 | ohm |   |   |   |   |   |   |   |   |
| Tuned order | 4.5384 |   |   |   |   |   |   |   |   |   |
| Output at 12.47 kV | 3.8691 | Mvar |   |   |   |   |   |   |   |   |
| Highest 60 Hz current: 105 % volts, C +5 %, L +3 % | 198.323 | A |   |   |   |   |   |   |   |   |
| as % of FR-544 60 Hz limit | 82.6347 | % |   |   |   |   |   |   |   |   |
| Capacitor 60 Hz voltage at 105 % volts, as % of 7.96 kV, same corner | 100.232 | % |   |   |   |   |   |   |   |   |
| B. Tolerance corner used in part C | C | L |   |   |   |   |   |   |   |   |
| Filter A | 0 | -0.03 |   |   |   |   |   |   |   |   |
| Filter B | 0.05 | 0.03 |   |   |   |   |   |   |   |   |
| C. Case T1 by order | h3 | h5 | h7 | h11 | h13 | h17 | h19 | h23 | h25 | rss |
| Order | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 25 |   |
| Utility + T1, R ohm | 0.1902 | 0.2925 | 0.3912 | 0.583 | 0.6772 | 0.8632 | 0.9553 | 1.1383 | 1.2293 |   |
| Utility + T1, X ohm | 3.6295 | 6.0492 | 8.4688 | 13.3082 | 15.7278 | 20.5672 | 22.9868 | 27.8262 | 30.2458 |   |
| All motors, R ohm | 0.9539 | 1.2315 | 1.4571 | 1.8266 | 1.9857 | 2.2707 | 2.4006 | 2.6412 | 2.7537 |   |
| All motors, X ohm | 13.2176 | 22.0293 | 30.841 | 48.4644 | 57.2762 | 74.8996 | 83.7113 | 101.335 | 110.147 |   |
| Filter A, R ohm | 0.1326 | 0.221 | 0.3094 | 0.4863 | 0.5747 | 0.7515 | 0.8399 | 1.0168 | 1.1052 |   |
| Filter A, X ohm | -8.1124 | 1.4983 | 7.8907 | 18.0423 | 22.6117 | 31.3334 | 35.5736 | 43.9175 | 48.043 |   |
| Filter B, R ohm | 0.1408 | 0.2347 | 0.3286 | 0.5164 | 0.6102 | 0.798 | 0.8919 | 1.0796 | 1.1735 |   |
| Filter B, X ohm | -7.0728 | 2.5159 | 9.0394 | 19.5787 | 24.3661 | 33.5436 | 38.0174 | 46.8351 | 51.1997 |   |
| Bus conductance, S | 0.0247 | 0.1436 | 0.0159 | 0.0069 | 0.0055 | 0.0039 | 0.0034 | 0.0027 | 0.0025 |   |
| Bus susceptance, S | -0.0855 | -1.2574 | -0.3872 | -0.202 | -0.1661 | -0.1236 | -0.1097 | -0.0898 | -0.0824 |   |
| Volts from both mills | 52.9656 | 122.533 | 159.452 | 234.051 | 198.3 | 168.511 | 136.981 | 110.439 | 93.3127 |   |
| Volts from utility ambient | 89.0777 | 12.2109 | 15.3397 | 8.021 | 5.5033 | 1.4145 | 1.425 | 1.4381 | 1.4424 |   |
| Bus voltage, % of 12.47 kV | 1.9729 | 1.8716 | 2.4278 | 3.3623 | 2.8308 | 2.3602 | 1.9224 | 1.554 | 1.3161 | 6.7839 |
| Filter A current, A | 17.507 | 88.9671 | 22.1346 | 13.4121 | 9.0103 | 5.4216 | 3.8896 | 2.5468 | 1.9718 |   |
| Filter B current, A | 20.0791 | 53.3261 | 19.3238 | 12.3598 | 8.3616 | 5.0644 | 3.6396 | 2.3881 | 1.8502 |   |
| Model: bus voltage, % | 1.9729 | 1.8716 | 2.4278 | 3.3623 | 2.8308 | 2.3602 | 1.9224 | 1.554 | 1.3161 | 6.7839 |
| Model: filter A current, A | 17.507 | 88.9671 | 22.1346 | 13.4121 | 9.0103 | 5.4216 | 3.8896 | 2.5468 | 1.9718 |   |
| Largest difference, hand check against model | 0 |   |   |   |   |   |   |   |   |   |
| 5th in filter A as % of the 90 A limit | 98.8523 |   |   |   |   |   |   |   |   |   |
| Motors are lumped because the tie makes one bus. Voltages at each order here are for one tolerance pair; sheet 4 gives the highest over all pairs, so some orders there read slightly higher. |   |   |   |   |   |   |   |   |   |   |

**Sheet: 11 Trace**

| Where each reported number comes from |   |   |   |
|---|---|---|---|
| Report section, number, and the sheet and case behind it. |   |   |   |
| Report section | Number | Sheet / case | Inputs behind it |
| Page 1 | PF adjustment billed \$475,232; with filters \$26,233 | 9 Billing, total row | Billing history, LPS-69, SL-26-10 |
| Page 1, section 5 | Lowest power factor 0.917 (August) | 9 Billing, column J | Billing history |
| Page 1, section 3 | Highest THD at the drives 6.3 % normal, 7.2 % with T2 out | 3 Cases, N1 and T1 | Recorders, LS-12, letter |
| Section 1 | 59N 270 V; 5th alarm 85 A, trip 90 A | 8 Kvar and unit loss; 5 Filter duty | SL-26-10 |
| Section 1 | Close at 4,000 kvar; open at mill stop | 8 Kvar and unit loss | LPS-69 5.3, LS-12 idle loads |
| Section 1 | 65 % drive load with one filter lost, T2 out | 3 Cases, F3 and F4 | LS-12 |
| Section 2 | 527 MVA | 2 Source and spectrum, part A | DFR-2 capture, EM-CAP-A |
| Section 2 | 5th 21.8 % and 21.2 % of drive fundamental | 2 Source and spectrum, part B | Recorder files 04 and 05 |
| Section 2 | Bank A unit current 126 % mean, 139 % highest; peak volts 126 % | 2 Source and spectrum, part D | Recorder file 04 |
| Section 3 | Expected readings 5.4 % and 5.0 % | 3 Cases, E1 and E2 | Recorders |
| Section 3 | Voltage at the drives by order | 4 By order, N1 and T1, bus A | as above |
| Section 4 | IEEE 519 table | 6 Utility point | Letter, sheet 9 for IL |
| Section 4 | Leading kvar, all states | 8 Kvar and unit loss | LPS-69, LS-12 |
| Section 4 | Delivery 71.9 to 73.3 kV; bus above 105 % for 7 to 9 % of running time | 8 Kvar and unit loss, two-week table | Recorders 04 and 05, 527 MVA |
| Section 4 | Tap change costs about \$16,000 a year | 9 Billing, other sizes | Billing history |
| Section 5 | Component duty table | 5 Filter duty, N1, T1 | SL-26-10, AE-07 section 3 |
| Section 5 | One-unit-out currents 102 A and 158 A | 8 Kvar and unit loss | SL-26-10 |
| Section 5 | Ambient and stacked-peak sensitivity, matched filters | 3 Cases, S1, S1M, S2, S2M, T5 | Letter, recorders |
| Section 6 | Other builds | 3 Cases, A1 to A6; 7 Stock screen | SL-26-10 |
| Section 6 | 72 % drive load with 6 x PL-954-400; 4.62 Mvar for 0.95 | 3 Cases, A3L; 9 Billing | SL-26-10, billing history |
| Section 6 | Existing units 111 / 128 / 133 % | 5 Filter duty, A6N and A6T | EM-CAP-A, SL-26-10 |

## harlem\_bend\_model.py

[Open the file](output/harlem_bend_model.py) · Python code, 33 KB

```
#!/usr/bin/env python3
"""
HARLEM BEND STRIP & TUBE - 69/12.47 kV HARMONIC AND FILTER MODEL

Software : Python 3.9 or later with NumPy 1.22 or later (both free). Nothing else is needed.
           Issued results were made with Python 3.13 and NumPy 2.x.
Run      : python harlem_bend_model.py                     all cases, results to ./model_results/*.csv
           python harlem_bend_model.py --data <folder>     also re-derives the source strength and the
                                                           drive spectrum from the raw recorder files
Change   : edit the INPUTS block only. Every input carries its source document.

Method (AE-07 issue 5): balanced positive-sequence nodal model, one solution per harmonic order.
  Utility R ~ sqrt(h), X ~ h.  Transformers R and X ~ h.  Running motors X = 0.17 pu, R ~ sqrt(h).
  Drives are current sources.  Utility ambient is a voltage source behind the utility impedance.
  The three sources (mill 1, mill 2, ambient) are solved one at a time and their MAGNITUDES are added.
  Each filter takes its own corner of the stock-list tolerance: C 0/+5 %, L +/-3 % (16 pairs per case).
  Component duty is taken with the 12.47 kV bus at 105 % at 60 Hz.
"""
import argparse, csv, itertools, os, sys
import numpy as np

# ===================================================================== INPUTS
F0 = 60.0
KV, KV69 = 12.47, 69.0
ORDERS = [3, 5, 7, 11, 13, 17, 19, 23, 25]

# Utility letter TP-26-0931 (410 minimum, 1240 equipment duty); 527 is identified from the 13 Sep
# fault-recorder capture (see identify_source)
FAULT_MVA = {"min": 410.0, "measured": 527.0, "duty": 1240.0}
UTIL_XR = 10.0
AMBIENT = {3: 0.4, 5: 1.3, 7: 0.7, 11: 0.3, 13: 0.2, 17: 0.05, 19: 0.05, 23: 0.05, 25: 0.05}  # % of 69 kV
POD_KV = (71.2, 72.0, 72.5)      # delivery voltage: low, scheduled, high

# One-line E-101 rev 7
T_MVA, T_Z, T_XR = 15.0, {"T1": 8.04, "T2": 7.91}, 20.0      # X/R from AE-07

# Load schedule LS-12 rev D, coincident maximum:  kW, kvar, drive kVA, motor kVA
LOAD = {"A": dict(P=8036., Q=7244., drive_kVA=8286., motor_kVA=2600., motor_kW=2236., motor_idle=520.),
        "B": dict(P=8124., Q=6820., drive_kVA=7273., motor_kVA=3400., motor_kW=2924., motor_idle=790.)}
# kvar is the recorder value at 24 Sep 14:30, when both mains read exactly the LS-12 kW.

# Drive spectrum, % of drive fundamental: site measurement, capacitor bank OUT (see derive_spectrum)
SPECTRUM = {"A": {3: 0.64, 5: 21.78, 7: 8.69, 11: 6.68, 13: 4.65, 17: 2.92, 19: 2.13, 23: 1.42, 25: 1.11},
            "B": {3: 0.67, 5: 21.24, 7: 8.45, 11: 6.44, 13: 4.49, 17: 2.86, 19: 2.04, 23: 1.33, 25: 1.02}}
TYPICAL = {3: 0, 5: 17.5, 7: 11., 11: 4.5, 13: 2.9, 17: 1.5, 19: 1.0, 23: 0.9, 25: 0.8}   # IM-7714 app. B, comparison only
# Highest single 10-min value of each order, the two mills NOT at the same time (sensitivity only), A
PEAK10 = {"A": {3: 2.7, 5: 84.91, 7: 33.87, 11: 25.89, 13: 17.87, 17: 11.46, 19: 8.21, 23: 5.52, 25: 4.37},
          "B": {3: 2.7, 5: 72.22, 7: 28.85, 11: 21.89, 13: 15.15, 17: 9.78, 19: 6.92, 23: 4.52, 25: 3.53}}

BANK_A_UF = 1.0303 * 4 * 300e3 / 7200.0**2 / (2 * np.pi * F0) * 1e6    # EM-CAP-A: 4 x 300 kvar/ph, +3.03 % as tested

# Stock list SL-26-10: kV, kvar, free units
CAPS = {"PL-720-200": (7.20, 200, 64), "PL-720-300": (7.20, 300, 90), "PL-762-200": (7.62, 200, 12),
        "PL-796-200": (7.96, 200, 48), "PL-796-300": (7.96, 300, 72), "PL-796-400": (7.96, 400, 60),
        "PL-832-200": (8.32, 200, 30), "PL-832-300": (8.32, 300, 84), "PL-832-400": (8.32, 400, 78),
        "PL-954-200": (9.54, 200, 24), "PL-954-300": (9.54, 300, 66), "PL-954-400": (9.54, 400, 72),
        "PL-996-200": (9.96, 200, 8)}
# mH, 60 Hz A, 5th A, total rms A, free three-phase sets
REACTORS = {"FR-345": (3.45, 310, 75, 320, 4), "FR-380": (3.80, 310, 75, 320, 3), "FR-415": (4.15, 280, 75, 290, 4),
            "FR-455": (4.55, 260, 75, 270, 6), "FR-544": (5.44, 240, 90, 260, 4), "FR-660": (6.60, 240, 70, 255, 3)}
REACTOR_XR, OTHER_ORDER_A = 45.0, 80.0
TOLERANCE = list(itertools.product((0.0, 0.05), (-0.03, 0.03)))          # (dC, dL)

RELEASE = ("PL-796-300", 5, "FR-544")

# Limits. Drive builder IM-7714; IEEE 18 overload limits; IEEE 519-2022 at 69 kV
V_IND, V_THD = 3.5, 8.0
CAP_LIM = dict(rms=1.10, peak=1.20, amps=1.35, kvar=1.35)
PCC_V_IND, PCC_V_THD = 3.0, 5.0
TDD_ROWS = [(20, (4, 2, 1.5, 0.6), 5), (50, (7, 3.5, 2.5, 1.0), 8), (100, (10, 4.5, 4, 1.5), 12),
            (1000, (12, 5.5, 5, 2), 15), (1e9, (15, 7, 6, 2.5), 20)]

# Schedule LPS-69
RATE, PF_MIN, MAX_LEAD = 11.85, 0.95, 1500.0
# Billing history: month, kW, kvar, bank A in service at that interval (EM-CAP-A), PF adjustment billed $
BILLING = [("2025-10", 15144, 13344, 0, 47855.04), ("2025-11", 14832, 8832, 1, 18619.43), ("2025-12", 14232, 8196, 1, 16145.19),
           ("2026-01", 14544, 12708, 0, 45089.30), ("2026-02", 14952, 13008, 0, 46057.71), ("2026-03", 15240, 9288, 1, 20300.96),
           ("2026-04", 15396, 9468, 1, 20985.18), ("2026-05", 15552, 13752, 0, 49455.98), ("2026-06", 16008, 15240, 0, 59214.12),
           ("2026-07", 16248, 11472, 1, 31343.53), ("2026-08", 16164, 15636, 0, 61538.98), ("2026-09", 16224, 15276, 0, 58627.03)]
# ============================================================================

W0 = 2 * np.pi * F0
ZB = KV**2                       # ohm at 1 MVA
VLN = KV * 1000 / np.sqrt(3)


def z_util(mva, h):
    x = ZB / mva / np.sqrt(1 + 1 / UTIL_XR**2)
    return x / UTIL_XR * np.sqrt(h) + 1j * x * h


def z_xfmr(t, h):
    x = T_Z[t] / 100 * ZB / T_MVA / np.sqrt(1 + 1 / T_XR**2)
    return (x / T_XR + 1j * x) * h


def z_motor(kva, h):
    x = 0.17 * ZB / (kva / 1000)
    return x / 8 * np.sqrt(h) + 1j * x * h


class Filter:
    """Single-tuned, ungrounded wye, n units per phase."""
    def __init__(self, cap, n, reactor, dC=0.0, dL=0.0):
        self.kv, self.kvar, _ = CAPS[cap]
        self.n = n
        self.L, self.i60, self.i5, self.irms, _ = REACTORS[reactor]
        self.xc = 1000 * self.kv**2 / self.kvar / n / (1 + dC)
        self.xl = W0 * self.L / 1000 * (1 + dL)
        self.h0 = np.sqrt(self.xc / self.xl)
        self.mvar = ZB / (self.xc - self.xl)          # at 12.47 kV

    def z(self, h):
        return self.xl * h / REACTOR_XR + 1j * (self.xl * h - self.xc / h)


class Bank:
    """Existing bank A, plain capacitor."""
    def __init__(self, uF):
        self.xc = 1e6 / (W0 * uF)

    def z(self, h):
        return -1j * self.xc / h


def injections(basis="measured"):
    if basis == "peak10":
        return PEAK10
    sp = SPECTRUM if basis == "measured" else {"A": TYPICAL, "B": TYPICAL}
    return {b: {h: sp[b][h] / 100 * LOAD[b]["drive_kVA"] / np.sqrt(3) / KV for h in ORDERS} for b in "AB"}


def solve(mva, topo, fa, fb, ja=1.0, jb=1.0, ka=None, kb=None, amb=1.0, basis="measured", cancel=False):
    """topo: 'N' normal, 'T2out' / 'T1out' tie closed on the other transformer.
    Returns percent volts and amps by order. 'IPc' is the plant's own current at 69 kV, 'IP' includes the
    current the utility ambient drives."""
    ka = LOAD["A"]["motor_kVA"] if ka is None else ka
    kb = LOAD["B"]["motor_kVA"] if kb is None else kb
    J = injections(basis)
    r = {k: {} for k in ("VA", "VB", "VP", "IFA", "IFB", "IPc", "IP")}
    for h in ORDERS:
        ys = 1 / z_util(mva, h)
        ya = 1 / z_motor(ka, h) + (1 / fa.z(h) if fa else 0)
        yb = 1 / z_motor(kb, h) + (1 / fb.z(h) if fb else 0)
        E = amb * AMBIENT[h] / 100 * VLN
        JA, JB = ja * J["A"][h], jb * J["B"][h]
        if topo == "N":
            y1, y2 = 1 / z_xfmr("T1", h), 1 / z_xfmr("T2", h)
            Y = np.array([[ys + y1 + y2, -y1, -y2], [-y1, y1 + ya, 0], [-y2, 0, y2 + yb]])
            src, ib = [[0, JA, 0], [0, 0, JB], [E * ys, 0, 0]], 2
        else:
            yt = 1 / z_xfmr("T1" if topo == "T2out" else "T2", h)
            Y = np.array([[ys + yt, -yt], [-yt, yt + ya + yb]])
            src, ib = [[0, JA], [0, JB], [E * ys, 0]], 1
        if cancel and h in (5, 7, 17, 19):            # D-d0 against D-yn11: these orders oppose
            src = [list(np.array(src[0]) - np.array(src[1])), [0] * len(src[0]), src[2]]
        V = [np.linalg.solve(Y, np.array(s, complex)) for s in src]
        tot = lambda k: sum(abs(v[k]) for v in V)
        r["VP"][h], r["VA"][h], r["VB"][h] = (tot(k) / VLN * 100 for k in (0, 1, ib))
        r["IFA"][h] = tot(1) / abs(fa.z(h)) if fa else 0.0
        r["IFB"][h] = tot(ib) / abs(fb.z(h)) if fb else 0.0
        own = abs(V[0][0] * ys) + abs(V[1][0] * ys)
        r["IPc"][h] = own * KV / KV69
        r["IP"][h] = (own + abs((V[2][0] - E) * ys)) * KV / KV69
    return r


rss = lambda d: float(np.sqrt(sum(v * v for v in d.values())))


def duty(f, I, vbus=1.05):
    i1 = vbus * VLN / (f.xc - f.xl)
    total = float(np.hypot(i1, rss(I)))
    vh = {h: I[h] * f.xc / h for h in ORDERS}
    v1 = i1 * f.xc
    kv = 1000 * f.kv
    return dict(i60=i1, i5=I[5], iother=float(np.sqrt(sum(I[h]**2 for h in ORDERS if h != 5))), irms=total,
                u_i60=i1 / f.i60, u_i5=I[5] / f.i5, u_irms=total / f.irms,
                c_rms=float(np.hypot(v1, rss(vh))) / kv, c_peak=(v1 + sum(vh.values())) / kv,
                c_amps=total / (f.n * f.kvar / f.kv), c_kvar=(v1 * i1 + sum(vh[h] * I[h] for h in ORDERS)) / 1000 / f.n / f.kvar)


def case(build, topo, sources=("min", "measured", "duty"), fa=True, fb=True, tol=None, vbus=1.05, **kw):
    """Worst value of each result over the sources and tolerance pairs."""
    w = {k: {h: 0.0 for h in ORDERS} for k in ("VA", "VB", "VP", "IFA", "IFB", "IPc", "IP")}
    s = {}
    tol = tol or [(a, b) for a in (TOLERANCE if fa else [None]) for b in (TOLERANCE if fb else [None])]
    for src in sources:
        mva = FAULT_MVA[src] if isinstance(src, str) else src
        for ta, tb in tol:
            A = Filter(*build, *ta) if fa and build else None
            B = Filter(*build, *tb) if fb and build else None
            r = solve(mva, topo, A, B, **kw)
            for k in w:
                for h in ORDERS:
                    w[k][h] = max(w[k][h], r[k][h])
            one = dict(thdA=rss(r["VA"]), thdB=rss(r["VB"]), thdP=rss(r["VP"]), tddA=rss(r["IPc"]))
            for f, key in ((A, "IFA"), (B, "IFB")):
                if f:
                    for k, v in duty(f, r[key], vbus).items():
                        one[k] = max(one.get(k, 0), v)
            for k, v in one.items():
                if v > s.get(k, 0):
                    s[k] = v
                    if k == "i5":
                        s["i5_at"] = f"{src}, A C{ta[0]*100:+.0f}% L{ta[1]*100:+.0f}%" if ta else src
                        s["i5_at"] += f", B C{tb[0]*100:+.0f}% L{tb[1]*100:+.0f}%" if tb else ""
    s["vmax"] = max(max(w["VA"].values()), max(w["VB"].values()))
    s["vmax_order"] = max(ORDERS, key=lambda h: max(w["VA"][h], w["VB"][h]))
    s["thd"] = max(s["thdA"], s["thdB"])
    return w, s


def passes(s, caps=True):
    ok = s["vmax"] <= V_IND and s["thd"] <= V_THD
    if "u_i5" in s:
        ok = ok and max(s["u_i60"], s["u_i5"], s["u_irms"], s["iother"] / OTHER_ORDER_A) <= 1
        if caps:
            ok = ok and s["c_rms"] <= CAP_LIM["rms"] and s["c_peak"] <= CAP_LIM["peak"] and s["c_amps"] <= CAP_LIM["amps"] and s["c_kvar"] <= CAP_LIM["kvar"]
    return ok


def matched_pairs(tol=0.03):
    """Tolerance pairs whose as-built C x L products are within tol of each other."""
    g = [(c, l) for c in np.linspace(0, .05, 6) for l in np.linspace(-.03, .03, 7)]
    k = lambda t: (1 + t[0]) * (1 + t[1])
    return [(a, b) for a in g for b in g if abs(k(a) / k(b) - 1) <= tol + 1e-9]


# ------------------------------------------------------------------ 60 Hz load flow and billing
def loadflow(PA, QA, PB, QB, vpod, qa=0.0, qb=0.0, topo="N", mva=None, tap=1.0):
    """MW, Mvar at 12.47 kV. qa, qb = filter Mvar at 12.47 kV. vpod in kV (behind mva if mva given).
    tap = NLTC position, 1.025 is one step up. Returns V bus A, V bus B (pu), P, Q at the meter, V at the meter (kV)."""
    e = vpod / KV69 + 0j
    z = {t: complex(z_xfmr(t, 1)) / ZB for t in T_Z}
    zs = complex(z_util(mva, 1)) / ZB if mva else 0
    vs, a, b = e, e / tap, e / tap
    for _ in range(100):
        ia = np.conj((PA + 1j * (QA - qa * abs(a)**2)) / a)
        ib = np.conj((PB + 1j * (QB - qb * abs(b)**2)) / b)
        vs = e - (ia + ib) / tap * zs
        if topo == "N":
            a, b = vs / tap - ia * z["T1"], vs / tap - ib * z["T2"]
        else:
            a = b = vs / tap - (ia + ib) * z["T1" if topo == "T2out" else "T2"]
    S = vs * np.conj((ia + ib) / tap)
    return abs(a), abs(b), S.real, S.imag, abs(vs) * KV69


def monthly_loads():
    """Take the transformers and bank A back out of each metered interval."""
    out = []
    fp = LOAD["A"]["P"] / (LOAD["A"]["P"] + LOAD["B"]["P"])
    fq = LOAD["A"]["Q"] / (LOAD["A"]["Q"] + LOAD["B"]["Q"])
    qbank = 3 * (VLN**2 * W0 * BANK_A_UF * 1e-6) / 1e6
    for m, p, q, bank, pen in BILLING:
        x, y = p / 1000, q / 1000
        for _ in range(60):
            _, _, P, Q, _ = loadflow(x * fp, y * fq, x * (1 - fp), y * (1 - fq), POD_KV[1], qa=bank * qbank)
            x, y = x + p / 1000 - P, y + q / 1000 - Q
        out.append((m, x * fp, y * fq, x * (1 - fp), y * (1 - fq)))
    return out


def bill(P_MW, Q_Mvar):
    pf = round(P_MW / np.hypot(P_MW, Q_Mvar), 3)
    return pf, max(0.0, PF_MIN / pf - 1) * RATE * P_MW * 1000


def year(mvar, feb_T2out=True, vpod=POD_KV[1], tap=1.0):
    rows = []
    for m, PA, QA, PB, QB in monthly_loads():
        topo = "T2out" if feb_T2out and m.endswith("-02") else "N"
        a, b, P, Q, _ = loadflow(PA, QA, PB, QB, vpod, mvar, mvar, topo, tap=tap)
        pf, pen = bill(P, Q)
        rows.append((m, P, Q, pf, pen, a, b))
    return rows


# ------------------------------------------------------------------ one unit out (unbalanced)
def unit_out(build, mva, topo, dC=0.0, dL=0.0, lost=1, vbus=1.0, dC_phase=(0, 0, 0)):
    """Filter A with `lost` units out of phase A. Returns neutral volts at 60 Hz, worst phase amps at the 5th,
    worst remaining-unit 60 Hz voltage (pu of unit rating)."""
    f = Filter(*build, dC, dL)
    xc = [f.xc / (1 + d) for d in dC_phase]
    xc[0] *= f.n / (f.n - lost)
    a = np.exp(-2j * np.pi / 3)
    def star(h, E, zth):
        ph = [E, E * a, E * a * a] if h != 5 else [E, E / a, E / a / a]
        z = [zth + f.xl * h / REACTOR_XR + 1j * (f.xl * h - x / h) for x in xc]
        vn = sum(e / q for e, q in zip(ph, z)) / sum(1 / q for q in z)
        return vn, [(e - vn) / q for e, q in zip(ph, z)]
    vn1, i1 = star(1, vbus * VLN, 0)
    # 5th: Thevenin at the bus without filter A, sources added by magnitude
    other = Filter(*build)
    v_open = solve(mva, topo, None, other)["VA"][5] / 100 * VLN
    zt, zu = z_xfmr("T1", 5), z_util(mva, 5)
    ma, mb = z_motor(LOAD["A"]["motor_kVA"], 5), z_motor(LOAD["B"]["motor_kVA"], 5)
    if topo == "N":
        zup = zt + 1 / (1 / zu + 1 / (z_xfmr("T2", 5) + 1 / (1 / mb + 1 / other.z(5))))
        zth = 1 / (1 / zup + 1 / ma)
    else:
        zth = 1 / (1 / (zt + zu) + 1 / ma + 1 / mb + 1 / other.z(5))
    _, i5 = star(5, v_open, zth)
    return abs(vn1), max(abs(x) for x in i5), max(abs(i) * x for i, x in zip(i1, xc)) / (1000 * f.kv)


def scan(mva, topo, A, B, hs):
    """Driving-point impedance at bus A, ohm."""
    z = []
    for h in hs:
        ya = 1 / z_motor(LOAD["A"]["motor_kVA"], h) + (1 / A.z(h) if A else 0)
        yb = 1 / z_motor(LOAD["B"]["motor_kVA"], h) + (1 / B.z(h) if B else 0)
        if topo == "N":
            zo = 1 / (1 / z_util(mva, h) + 1 / (z_xfmr("T2", h) + 1 / yb))
            z.append(abs(1 / (ya + 1 / (z_xfmr("T1", h) + zo))))
        else:
            z.append(abs(1 / (ya + yb + 1 / (z_xfmr("T1", h) + z_util(mva, h)))))
    return np.array(z)


# ------------------------------------------------------------------ derivations from the raw files
def ring_frequency(mva, motor_a=500.0, motor_b=790.0, uF=BANK_A_UF):
    """Undamped natural frequency, Hz, of bank A against the system. Motors as running at 06:10 on 13 Sep."""
    x = lambda z: z.imag
    up = x(z_xfmr("T1", 1)) + 1 / (1 / x(z_util(mva, 1)) + 1 / (x(z_xfmr("T2", 1)) + x(z_motor(motor_b, 1))))
    xt = 1 / (1 / up + 1 / x(z_motor(motor_a, 1)))
    return F0 * np.sqrt(1e6 / (W0 * uF) / xt)


def identify_source(f_ring, sigma=0.0, **kw):
    fn = np.hypot(f_ring, sigma / 2 / np.pi)
    lo, hi = 200.0, 3000.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ring_frequency(mid, **kw) < fn else (lo, mid)
    return mid


def fit_ring(path):
    """Damped-sine fit to the positive-sequence (alpha, beta) bank current, 3 to 160 ms after trigger."""
    d = np.genfromtxt(path, delimiter=",", comments="#", skip_header=6)
    t, i = d[:, 0] / 1000, d[:, 4:7]
    y = np.c_[(2 * i[:, 0] - i[:, 1] - i[:, 2]) / 3, (i[:, 1] - i[:, 2]) / np.sqrt(3)]
    m = (t > 0.003) & (t < 0.160)
    t, y = t[m] - 0.003, y[m]
    base = np.array([g(h * W0 * t) for h in (1, 3, 5, 7, 11, 13) for g in (np.cos, np.sin)]).T
    def cost(f, s):
        A = np.c_[np.exp(-s * t) * np.cos(2 * np.pi * f * t), np.exp(-s * t) * np.sin(2 * np.pi * f * t), base]
        c = np.linalg.lstsq(A, y, rcond=None)[0]
        return ((A @ c - y)**2).sum()
    f, s, df, ds = 370.0, 40.0, 16.0, 16.0
    while df > 1e-3:
        best = min((cost(f + a * df, max(1, s + b * ds)), f + a * df, max(1, s + b * ds)) for a in (-1, 0, 1) for b in (-1, 0, 1))
        if best[1] == f and best[2] == s:
            df, ds = df / 2, ds / 2
        f, s = best[1], best[2]
    return f, s


def read_recorder(p):
    with open(p) as fh:
        rows = list(csv.DictReader(fh))
    t = [r["interval_start_CDT"] for r in rows]
    return t, {k: np.array([float(r[k]) if r[k] else np.nan for r in rows]) for k in rows[0] if k != "interval_start_CDT"}


def bank_out(t):
    return np.array([("2026-09-15 14:30" <= x < "2026-09-18 09:30") or ("2026-09-22 03:20" <= x < "2026-09-26 05:50") for x in t])


def replay(file_a, file_b, close_at=4.0, tap=1.0):
    """Put the filters on the recorded loads (bank A out, tie open) behind the voltage the recorders imply.
    A filter is in whenever its bus draws more than close_at Mvar."""
    ta, A = read_recorder(file_a); _, B = read_recorder(file_b)
    z = {t: complex(z_xfmr(t, 1)) / ZB for t in T_Z}
    sa, sb = (A["P_kW"] + 1j * A["Q_kvar"]) / 1000, (B["P_kW"] + 1j * B["Q_kvar"]) / 1000
    v = A["V_LL_kV"] / KV
    va = v + np.conj(sa / v) * z["T1"]                                   # 69 kV bus, pu
    s = va * np.conj(np.conj(sa / v) + np.conj(sb / (B["V_LL_kV"] / KV)))
    e = abs(abs(va) + np.conj(s / abs(va)) * complex(z_util(FAULT_MVA["measured"], 1)) / ZB) * KV69
    m = bank_out(ta)
    q = Filter(*RELEASE).mvar
    fa, fb = sa.imag > close_at, sb.imag > close_at
    a, b, P, Q, pod = loadflow(sa.real[m], sa.imag[m], sb.real[m], sb.imag[m], e[m], q * fa[m], q * fb[m], mva=FAULT_MVA["measured"], tap=tap)
    both = fa[m] & fb[m]
    inr = both & (pod <= POD_KV[2])
    return dict(e_mean=e.mean(), over_A=float((a[fa[m]] > 1.05).mean()), over_B=float((b[fb[m]] > 1.05).mean()), vmax=float(max(a[fa[m]].max(), b[fb[m]].max())),
                pod_min=float(pod[both].min()), pod_max=float(pod[both].max()), pod_over=float((pod[both] > POD_KV[2]).mean()), q_min=float(Q.min()),
                vmax_in_range=float(max(a[inr].max(), b[inr].max())))


def bank_a_stress(file_a):
    """Bank A loading while mill 1 ran at 60 %: rms current, peak and rms volts as multiples of rating."""
    t, A = read_recorder(file_a)
    m = np.array([("2026-09-13 06:12" <= x < "2026-09-15 14:20") or ("2026-09-18 09:40" <= x < "2026-09-22 03:10") for x in t]) & (A["P_kW"] > 4000)
    xc = Bank(BANK_A_UF).xc
    v1 = A["V_LL_kV"][m] * 1000 / np.sqrt(3)
    vh = {h: A[f"V{h}_pct"][m] / 100 * VLN for h in ORDERS}
    i = np.sqrt((v1 / xc)**2 + sum((vh[h] * h / xc)**2 for h in ORDERS))
    pk = v1 + sum(vh.values())
    return dict(amps_mean=float(i.mean()) / (1200 / 7.2), amps_max=float(i.max()) / (1200 / 7.2), peak_mean=float(pk.mean()) / 7200, peak_max=float(pk.max()) / 7200)


def derive_spectrum(file_a, file_b):
    """Both mills running, bank A out, tie open. Injection = main current + motor-branch current (V/Zm).
    Mean ratio to drive fundamental over the top tenth of load. 3rd order: main current only, because the
    ambient 3rd opposes the plant's own."""
    ta, A = read_recorder(file_a); _, B = read_recorder(file_b)
    out = bank_out(ta)
    run = out & (A["P_kW"] > 4000) & (B["P_kW"] > 4000)
    res, inj = {}, {}
    for b, D in (("A", A), ("B", B)):
        L = LOAD[b]
        i1 = np.hypot(D["P_kW"] - L["motor_kW"], D["Q_kvar"] - L["motor_kVA"] * np.sqrt(1 - 0.86**2)) / np.sqrt(3) / D["V_LL_kV"]
        hi = run & (D["P_kW"] >= np.quantile(D["P_kW"][run], 0.9))
        res[b] = {}
        for h in ORDERS:
            j = D[f"I{h}_A"] + (0 if h == 3 else D[f"V{h}_pct"] / 100 * VLN / abs(z_motor(L["motor_kVA"], h)))
            res[b][h] = float(np.mean(j[hi] / i1[hi]) * 100)
            inj[b, h] = j
    coincident = {h: float(np.max((inj["A", h] + inj["B", h])[run])) for h in ORDERS}
    return res, coincident, int(run.sum())


# ------------------------------------------------------------------ case list
def one_filter_limit(build, topo="T2out"):
    """Highest equal drive load on both mills (motors at full) with one filter in service."""
    lo, hi = 0.0, 1.0
    for _ in range(30):
        mid = (lo + hi) / 2
        _, s = case(build, topo, fb=False, ja=mid, jb=mid)
        lo, hi = (mid, hi) if passes(s) else (lo, mid)
    return lo


def case_list():
    ia, ib = LOAD["A"]["motor_idle"], LOAD["B"]["motor_idle"]
    R = RELEASE
    x = np.floor(one_filter_limit(R) * 20) / 20
    c = []
    add = lambda i, d, b, t, **k: c.append((i, d, b, t, k))
    add("B1", "Today without bank A: normal, no filters, both mills full", None, "N", fa=False, fb=False)
    add("B2", "T2 out, tie closed, no filters, both mills full", None, "T2out", fa=False, fb=False)
    for n, t in (("N", "N"), ("T", "T2out")):
        d = {"N": "Normal, both filters, both mills full", "T": "T2 out, tie closed, both filters, both mills full"}[n]
        for j, s in enumerate(("min", "measured", "duty"), 1):
            add(f"{n}{j}", f"{d}, {FAULT_MVA[s]:.0f} MVA", R, t, sources=(s,))
    add("N4", "Normal, both filters, both mills full, 814 MVA (just under Isc/IL = 50, the tightest point for IEEE 519)", R, "N", sources=(814.0,))
    add("T4", "T1 out, tie closed, both filters, both mills full", R, "T1out")
    add("P1", "Normal, mill 2 down and filter B open, mill 1 full", R, "N", fb=False, jb=0.0, kb=ib)
    add("P2", "Normal, mill 1 down and filter A open, mill 2 full", R, "N", fa=False, ja=0.0, ka=ia)
    add("P3", "T2 out, mill 2 down, filter A only, mill 1 full", R, "T2out", fb=False, jb=0.0, kb=ib)
    add("P4", "T2 out, mill 2 down, both filters still in, mill 1 full", R, "T2out", jb=0.0, kb=ib)
    add("F1", "Normal, filter B lost, both mills full", R, "N", fb=False)
    add("F2", "Normal, filter A lost, both mills full", R, "N", fa=False)
    add("F5", "Normal, filter B lost, mill 2 drives cut to 35 %", R, "N", fb=False, jb=0.35)
    add("F6", "Normal, filter A lost, mill 1 drives cut to 35 %", R, "N", fa=False, ja=0.35)
    add("F3", "T2 out, one filter lost, both mills full", R, "T2out", fb=False)
    add("F4", f"T2 out, one filter lost, both mills' drives cut to {x*100:.0f} %", R, "T2out", fb=False, ja=x, jb=x)
    M = matched_pairs()
    peak = "highest single 10-min value of each mill stacked"
    add("P5", "T2 out, both mills down, both filters wrongly left in", R, "T2out", ja=0.0, jb=0.0, ka=ia, kb=ib)
    add("T5", "T2 out, both filters, C x L matched within 3 % (release condition)", R, "T2out", tol=M)
    add("S1", "T2 out, both filters: utility ambient 1.5 x letter", R, "T2out", amb=1.5)
    add("S1M", "  same, filters matched within 3 %", R, "T2out", amb=1.5, tol=M)
    add("S2", f"T2 out, both filters: {peak}", R, "T2out", basis="peak10")
    add("S2M", "  same, filters matched within 3 %", R, "T2out", basis="peak10", tol=M)
    add("S3", "T2 out, both filters: only 90 % of the motors running", R, "T2out", ka=2340., kb=3060.)
    add("S4", "T2 out, both filters: only 80 % of the motors running", R, "T2out", ka=2080., kb=2720.)
    add("S5", "T2 out, both filters: 5th, 7th, 17th, 19th of the two mills opposing (not relied on)", R, "T2out", cancel=True)
    add("S6", "T2 out, both filters: drive builder's typical spectrum (not used)", R, "T2out", basis="typical")
    add("S7", f"Normal, both filters: {peak}", R, "N", basis="peak10")
    nom = [((0.025, 0.0), (0.025, 0.0))]
    ex = dict(sources=("measured",), cancel=True)
    add("V1", "Check on recorder: no filters, 527 MVA, 5/7/17/19 opposing", None, "N", fa=False, fb=False, **ex)
    add("E1", "Expected reading, normal: mid-tolerance, 527 MVA, 5/7/17/19 opposing", R, "N", tol=nom, **ex)
    add("E2", "Expected reading, T2 out: mid-tolerance, 527 MVA, 5/7/17/19 opposing", R, "T2out", tol=nom, **ex)
    alts = [("PL-796-300", 6, "FR-544"), ("PL-832-400", 5, "FR-544"), ("PL-954-400", 6, "FR-544"),
            ("PL-796-400", 4, "FR-544"), ("PL-832-400", 4, "FR-544"), ("PL-720-300", 4, "FR-544")]
    for k, b in enumerate(alts, 1):
        add(f"A{k}N", f"Alternative {b[0]} x {b[1]} + {b[2]}: normal", b, "N")
        add(f"A{k}T", f"Alternative {b[0]} x {b[1]} + {b[2]}: T2 out, both filters", b, "T2out")
    add("A3F", "Alternative PL-954-400 x 6 + FR-544: T2 out, one filter, both mills full", alts[2], "T2out", fb=False)
    y = np.floor(one_filter_limit(alts[2]) * 100) / 100
    add("A3L", f"Alternative PL-954-400 x 6 + FR-544: T2 out, one filter, drives cut to {y*100:.0f} %", alts[2], "T2out", fb=False, ja=y, jb=y)
    return c


def screen():
    rows = []
    for cap, n, rx in itertools.product(CAPS, range(1, 7), REACTORS):
        f = Filter(cap, n, rx)
        if f.xc <= f.xl * 4:                    # tuned below the 2nd: not a filter
            continue
        _, N = case((cap, n, rx), "N"); _, T = case((cap, n, rx), "T2out")
        stock = CAPS[cap][2] >= 6 * n and REACTORS[rx][4] >= 2
        rows.append((cap, n, rx, f.h0, f.mvar, stock, N, T, passes(N), passes(T)))
    return sorted(rows, key=lambda r: -r[4])


def tdd_row(mva, IL):
    ratio = mva * 1000 / np.sqrt(3) / KV69 / IL
    for top, lim, tdd in TDD_ROWS:
        if ratio < top:
            return ratio, {h: lim[0] if h < 11 else lim[1] if h < 17 else lim[2] if h < 23 else lim[3] for h in ORDERS}, tdd


# recorder maxima, 13-26 Sep: (a) mills full, bank A out; (b) bank A in, mill 1 held at 60 %
RECORDED = {"full": {"A": {3: .41, 5: 5.67, 7: 3.71, 11: 4.63, 13: 3.98, 17: 2.64, 19: 2.10, 23: 2.07, 25: 1.72, "thd": 9.39},
                     "B": {3: .40, 5: 5.52, 7: 2.69, 11: 4.13, 13: 3.50, 17: 2.24, 19: 1.71, 23: 1.77, 25: 1.48, "thd": 8.08}},
            "bankA": {"A": {3: .45, 5: 8.81, 7: 10.89, 11: 1.62, 13: .82, 17: .25, 19: .16, 23: .11, 25: .08, "thd": 12.99}}}


def validation():
    """Model with 5/7/17/19 of the two mills opposing (as the recorders show) against the recorder maxima."""
    out = []
    for mva in FAULT_MVA.values():
        r = solve(mva, "N", None, None, cancel=True)
        for b in "AB":
            out.append((f"Mills full, bank A out, bus {b}", mva, {**r["V" + b], "thd": rss(r["V" + b])}, RECORDED["full"][b]))
        r = solve(mva, "N", Bank(BANK_A_UF), None, ja=0.6, cancel=True)
        out.append(("Bank A in, mill 1 drives at 60 %, bus A", mva, {**r["VA"], "thd": rss(r["VA"])}, RECORDED["bankA"]["A"]))
    return out


def kvar_cases():
    """Meter kvar and bus volts at 72.5 kV delivery, filters at the top of tolerance."""
    q = Filter(*RELEASE, 0.05, 0.03).mvar
    load = lambda b, on: (LOAD[b]["P"] / 1000, LOAD[b]["Q"] / 1000) if on else (LOAD[b]["motor_idle"] * .86 / 1000, LOAD[b]["motor_idle"] * .51 / 1000)
    out = []
    for d, a, b, fa, fb, t in (("Both mills full, both filters in", 1, 1, 1, 1, "N"), ("Mill 1 down, filter A left in, mill 2 full", 0, 1, 1, 1, "N"),
                               ("Mill 2 down, filter B left in, mill 1 full", 1, 0, 1, 1, "N"), ("Both mills down, both filters left in", 0, 0, 1, 1, "N"),
                               ("Both mills down, both filters open", 0, 0, 0, 0, "N"), ("T2 out, both mills full, both filters in", 1, 1, 1, 1, "T2out"),
                               ("T2 out, one mill down, both filters left in", 0, 1, 1, 1, "T2out")):
        r = loadflow(*load("A", a), *load("B", b), POD_KV[2], fa * q, fb * q, t)
        out.append((d, r[3] * 1000, r[0], r[1]))
    return out


def unit_cases():
    out = []
    for lost in (0, 1, 2):
        for topo in ("N", "T2out"):
            v, i, c = zip(*(unit_out(RELEASE, s, topo, *t, lost, 1.05) for s in FAULT_MVA.values() for t in TOLERANCE))
            out.append((lost, topo, min(v), max(v), max(i), max(c)))
    hi = max(unit_out(RELEASE, 410, "N", 0, l, 0, 1.05, p)[0] for l in (-.03, .03) for p in ((.05, 0, 0), (.05, .05, 0)))
    lo = min(unit_out(RELEASE, 410, "N", 0, l, 1, .95, (.05, 0, 0))[0] for l in (-.03, .03))
    return out, hi, lo


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", help="folder holding the raw recorder CSV files 04, 05 and 06")
    ap.add_argument("--out", default="model_results")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    print("Python", sys.version.split()[0], " NumPy", np.__version__)
    if a.data:
        p = lambda s: os.path.join(a.data, next(f for f in sorted(os.listdir(a.data)) if f.startswith(s)))
        f, s = fit_ring(p("06"))
        print(f"Ring {f:.2f} Hz, decay {s:.1f} /s -> source {identify_source(f, s):.0f} MVA (model uses {FAULT_MVA['measured']:.0f})")
        sp, co, n = derive_spectrum(p("04"), p("05"))
        J = injections()
        print(f"Spectrum from {n} intervals, % of drive fundamental; amps used; highest coincident 10-min sum, A")
        for h in ORDERS:
            print(f"  h{h:<3d} A {sp['A'][h]:6.2f} (used {SPECTRUM['A'][h]:5.2f})  B {sp['B'][h]:6.2f} (used {SPECTRUM['B'][h]:5.2f})"
                  f"   A+B used {J['A'][h] + J['B'][h]:6.1f}   recorded {co[h]:6.1f}")
        rp = replay(p("04"), p("05"))
        print("Two-week replay with filters:", {k: round(v, 4) for k, v in rp.items()})
        print("Bank A loading, multiples of rating:", {k: round(v, 3) for k, v in bank_a_stress(p("04")).items()})
    f = Filter(*RELEASE)
    print(f"\nRelease {RELEASE}: {f.mvar:.2f} Mvar at 12.47 kV, tuned to order {f.h0:.2f}\n")
    cols = ["vmax", "vmax_order", "thd", "thdP", "i60", "i5", "irms", "iother", "c_rms", "c_peak", "c_amps", "c_kvar"]
    with open(os.path.join(a.out, "cases.csv"), "w", newline="") as fc, open(os.path.join(a.out, "by_order.csv"), "w", newline="") as fo:
        wc, wo = csv.writer(fc), csv.writer(fo)
        wc.writerow(["case", "description"] + cols + ["pass"])
        wo.writerow(["case", "quantity"] + [f"h{h}" for h in ORDERS])
        print(f"{'case':5s}{'V max %':>9s}{'order':>6s}{'THD %':>7s}{'I5 A':>7s}{'cap rms':>8s}  result  description")
        for cid, d, b, t, k in case_list():
            w, s = case(b, t, **k)
            ok = "pass" if passes(s) else "FAIL"
            wc.writerow([cid, d] + [s.get(c, "") if isinstance(s.get(c, ""), (str, int)) else round(s[c], 4) for c in cols] + [ok])
            for q in w:
                wo.writerow([cid, q] + [round(w[q][h], 3) for h in ORDERS])
            print(f"{cid:5s}{s['vmax']:9.2f}{s['vmax_order']:6d}{s['thd']:7.2f}{s.get('i5', 0):7.1f}{s.get('c_rms', 0):8.3f}  {ok}    {d}")
    rows = screen()
    with open(os.path.join(a.out, "screen.csv"), "w", newline="") as fs:
        w = csv.writer(fs)
        w.writerow("cap,n,reactor,order,Mvar,in_stock,N_vmax,N_thd,N_i60,N_i5,N_irms,N_cap_rms,N_cap_peak,T_vmax,T_thd,T_i60,T_i5,T_irms,T_cap_rms,T_cap_peak,N_pass,T_pass".split(","))
        for c, n, rx, h0, q, st, N, T, pn, pt in rows:
            w.writerow([c, n, rx, round(h0, 3), round(q, 3), st] + [round(S[k], 4) for S in (N, T) for k in ("vmax", "thd", "u_i60", "u_i5", "u_irms", "c_rms", "c_peak")] + [pn, pt])
    print("\nStock builds that pass in both the normal and the T2-out arrangement, largest first:")
    for r in [r for r in rows if r[5] and r[8] and r[9]][:5]:
        print(f"  {r[0]} x {r[1]} per phase + {r[2]}: {r[4]:.2f} Mvar, order {r[3]:.2f}")
    with open(os.path.join(a.out, "validation.csv"), "w", newline="") as fv:
        w = csv.writer(fv); w.writerow(["state", "source MVA", "row"] + [f"h{h}" for h in ORDERS] + ["THD"])
        for d, mva, mod, rec in validation():
            for n, x in (("model %", mod), ("recorder max %", rec)):
                w.writerow([d, mva, n] + [round(float(x[h]), 2) for h in ORDERS + ["thd"]])
    with open(os.path.join(a.out, "kvar_and_unit_loss.csv"), "w", newline="") as fk:
        w = csv.writer(fk); w.writerow(["state", "kvar at 69 kV meter (+ lagging)", "V bus A pu", "V bus B pu"])
        w.writerows([d, round(q), round(x, 3), round(y, 3)] for d, q, x, y in kvar_cases())
        u, hi, lo = unit_cases()
        w.writerow(["units lost in one phase", "topology", "neutral V min", "neutral V max", "5th A worst phase", "remaining units 60 Hz V, pu of rating"])
        w.writerows([n, t, round(a_), round(b_), round(c_, 1), round(d_, 3)] for n, t, a_, b_, c_, d_ in u)
        w.writerow(["highest neutral V from tolerance alone", round(hi), "lowest neutral V with one unit out", round(lo)])
    with open(os.path.join(a.out, "billing.csv"), "w", newline="") as fb:
        w = csv.writer(fb); w.writerow(["month", "kW", "kvar", "PF", "PF adjustment $", "V bus A pu", "V bus B pu"])
        y = year(f.mvar)
        for r in y:
            w.writerow([r[0], round(r[1] * 1000), round(r[2] * 1000), r[3], round(r[4], 2), round(r[5], 4), round(r[6], 4)])
    print(f"\nPF adjustment: billed {sum(b[4] for b in BILLING):,.0f} $/yr; with filters {sum(r[4] for r in y):,.0f} $/yr; lowest PF {min(r[3] for r in y):.3f}")


if __name__ == "__main__":
    main()
```
