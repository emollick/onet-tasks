# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ES4\_build\_spec.pdf

[Open the file](output/ES4_build_spec.pdf) · PDF, 1.2 MB

```
--- page 1 of 26 ---
ES-4 touchscreen build spec   23 October 2026
1
ES-4 touchscreen: build spec
For the SP-500 and SP-700, firmware 0.8 onward. Works with ES4-DIS-003 Rev C. 23 October 2026. The 27 PNGs in
screens/ are the reference art; the 26 in spec_extra_screens/ are the other states you need. All are RGB565 colors, 800 x
480, one drawn pixel per panel pixel. Positions in this document were written out by the program that drew the art, so the
two agree.
All is well. Pit on the left, four meats on the right, orange name bar. 8:31
AM, October 10.
Something needs you. The parts that need you go dark, the orange goes,
and the bar says what to do.
The idea: read it from the block
Madison counted 96 trips to the controller. 77 were to read something and 71 ended with nobody touching it. So Home is
a sign first and a control panel second. Six rules decide everything else:
• The pit temperature is the biggest thing on Home and it never moves.
• The part that needs you goes dark. Pit panel, meat tile, or both. If nothing is dark, stay at the block. This works by
shape, not color, at 16 ft and with the sun on the glass.
• The buzzer sounds only when a person has to do something. The six ES-3s sounded 2,720 alarms in eight weeks. Under
these rules 14 of those would have, plus the hold-low warning the ES-3 only wrote to its log (37 times).
• The lower right button on the pit panel is the next thing to do: Light, Start, Silence or Reset. Silence and Stop are never
on the same screen.
• Color never carries a message alone. The night cook at S4 cannot tell green from orange.
• No number goes up that a crew could be burned by. That covers ready times, "Done" and a probe hanging in the air.
Requirements check
No.
Where it is met
R1
Home, always. Setting and targets included.
R2
Met in part, on purpose. Every probe in use has a ready line. It shows a time only when the time holds up (section 5). Otherwise it says
"No time yet" or "Stall, normal".
R3
Dark parts plus a 28.6 mm pit number: 20 minutes of arc at S4's 16 ft, 36 at S3's 9 ft.
R4
Smallest control anywhere is 164 x 124 px (31.6 x 22.2 mm). Widest glove fingertip is 22 mm.
R5
Settings, each language in its own name. No mixed screens. New Spanish needs Joan (section 12).
R6
Day look is dark type on white. Night look is light type on dark at 10% backlight, by clock.
R7
One layout. Nothing depends on pit model.
R8
Code at the left end of the bar on every alarm. E10 shows on its own tile.
R9
Name bar on Home, full logo at start-up, Montserrat and Lato throughout, Char and Ember.

--- page 2 of 26 ---
ES-4 touchscreen build spec   23 October 2026
2
2. The panel, and what it forces
Pixels are not square
The datasheet gives 0.0642 mm as the horizontal dot pitch. That is one color stripe. A pixel is three stripes: 0.1926 mm
wide, 0.1790 mm high, 7.6% wider than tall. Circles drawn round come out as ovals. The logo and wordmark are already
squeezed to 92.9% of their width, so they look narrow on a desktop monitor and correct on the panel. Do not correct
them. Type is left as it comes; the extra width helps at distance.
Millimeters
Across
Down
22 mm (welding glove)
114 px
123 px
19 mm (neoprene)
99 px
106 px
13 mm (nitrile over cotton)
67 px
73 px
Reading distance
Type
Cap height
At 9 ft (S3)
At 12 ft (S6)
At 16 ft (S4)
Pit temperature, F1
28.6 mm
36 min of arc
27
20
High limit instruction, F6
16.6 mm
21
16
12
Meat temperature, F2
12.5 mm
16
12
9
State word, F3
5.5 mm
7
5
4 (read at the pit)
Normal sight resolves a letter at 5 minutes of arc; 16 to 20 is comfortable. The state word is not meant to carry 16 ft. The
dark panel is.
Light
Contrast with 11,000 lux on the glass (S3), from the datasheet: 380 cd/m² and 5% reflectance typical, 310 and 6% worst.
Pair
Typical
Worst
Char on white (day look)
3.0 : 1
2.4 : 1
Char on Butcher Paper
2.6
2.1
White on Pepper (alarm)
2.6
2.2
Light orange on dark gray, as both competitors do
1.9
1.6
Ember on Char
1.4
1.3
That is why the day background is white and not Butcher Paper, and why the screen is not charcoal and orange. Nothing
that matters is set in Ember.
Backlight
When
Look
Backlight
6:00 AM to 10:00 PM
Day
100%
10:00 PM to 6:00 AM
Night
10%. Settings allow 5 to 30%.
Anything dark except a Done tile, any hour
Day
100% until it clears
IDLE, pit under 100°F, no touch for 30 min
Whichever applies
5%. First touch only wakes it.
Hours and 10% are my starting numbers; there is no light sensor. Check them at S2, S4 and S6 in the dark. At night, an
alarm is a room-lighting jump from 10% dark to 100% white. That is intended.

--- page 3 of 26 ---
ES-4 touchscreen build spec   23 October 2026
3
3. Color and type
Name
Brand hex
RGB565
Used for
White
#FFFFFF
0xFFFF
Day background; type on Char and Pepper
Char
#2A2320
0x2924
Day type and lines; dark parts; night background
Butcher Paper
#F2E6D0
0xEF39
Night type and lines; the name on Ember
Ember
#D9541E
0xD2A4
Name bar by day, start-up. Never a status, never type.
Pepper
#A3261B
0xA123
Pit panel and bar for E02, E07, E08; full screen for E04. Nothing else.
Token
Day
Night
bg
White
Char
ink (type, lines, outlines, bar fill)
Char
Butcher Paper
dark tile: fill / type
Char / White
Butcher Paper / Char (a Done tile is the only one
that stays in night look)
dark pit panel: fill / type
Char or Pepper / White
same; screen goes to day look
name bar
Ember, name in Butcher Paper
Char, name in Butcher Paper, 4 px ink rule at y 44
Departures from the 2024 brand standards (which cover print, trade show, vehicles and web): white background by day;
Ember well under a quarter of the surface; Pepper over 10% during an alarm. Each is for legibility or safety. Char stays;
there is no pure black.
Six font slots, all used
Slot
Face
px
Characters
Flash
F1
Lato Black
220
0123456789
91 KB
F2
Lato Black
96
%+0123456789:?AMP−
31 KB
F3
Montserrat ExtraBold
44
.0123456789?ABCDEFGHLMOPRSTabcdefghijklmnopqrstuvwy°¿
21 KB
F4
Lato Black
36
!%+,-.0123456789:?ABCDEFGHIKLMNOPQRSTUVWYabcdefghijklmnop
qrstuvwxyz¡°¿áéíñú–−
17 KB
F5
Lato Bold
28
!%+,-.0123456789:?ABCDEFGHIKLMNOPQRSTUVWYabcdefghijklmnop
qrstuvwxyz¡°¿áéíñú–−
10 KB
F6
Lato Black
128
KNabdehloprstu
35 KB
ENSLEY name, two trend arrows
4-bit icons, 145 x 28 and 28 x 26
2 KB
Full logo, start-up only
bitmap 420 x 130
107 KB
Total of 1,024 KB
315 KB
• "px" is the em size you give the converter. y positions are baselines.
• Advance each character by its own width rounded to a whole pixel. No kerning. F1 uses a fixed 128 px advance.
• State words are F3. If one is wider than 384 px (less the timer, if there is one), use F4: "Manteniendo caliente", "Temp.
baja al mantener", "Rotisserie stopped".
• Buttons are F4. A label wider than the button less 12 px breaks at the first space onto two lines, 42 px apart.

--- page 4 of 26 ---
ES-4 touchscreen build spec   23 October 2026
4
4. Home
Loading. Door time counts up. Probe 4 is free and offers Load.
Probe 3 is out of the meat. Controller says DONE; the display does not.
Blocks
Block
x, y, w, h
Contents
Bar
0, 0, 800, 48
By day: Ember 0 to 603 with the name, clock in ink on white at the right.
With a message: no Ember, see section 6.
Pit panel
0, 48, 404, 432
State word, timer, pit temperature, setting, trend arrow, two buttons
Divider
402, 48, 4, 432
Ink. Covered when the panel is dark.
Tile 1
406, 48, 194, 213
Probe 1. Positions match how crews number them now.
Tile 2
604, 48, 194, 213
Probe 2
Tile 3
406, 265, 194, 213
Probe 3
Tile 4
604, 265, 194, 213
Probe 4
Tile dividers
600, 48, 2, 432 and 406, 262, 394, 2
Ink
Pit panel (screen coordinates)
Item
Slot, align
x, baseline
Notes
State word
F3 left
12, 96
Table below
Timer
F4 right
392, 95
Door time up, or purge time down, m:ss
Pit temperature
F1 center
202, 281
pit_f, whole degrees
Setting
F4 left
12, 333
"Set to 250°F"
Trend arrow
icon 28 x 26
360, 306 (top left)
Up or down when pit_f has moved 5°F or more in the
last 10 min. Otherwise nothing.
Menu button
188 x 124, r 12, 4 px line
8, 348 (top left)

… (the rest is in the original file)
```

## ES4\_memo.docx

[Open the file](output/ES4_memo.docx) · Word document, 147 KB

**To:** Bonnie Peterson, Ron Diaz **From:** Ngozi Vasquez **Cc:** Ravi Jimenez, Madison Reynolds

**Date:** October 23, 2026 **Subject:** The ES-4 screen

**You read it from the cutting table.** The pit temperature is over an inch tall, big enough for 16 feet. The part that needs you goes dark. If nothing is dark, keep cutting. Madison counted 96 walks to the controller; on 71, they looked and walked back.

[TABLE]

#### What I decided

- **The high limit says “Keep the door shut.”** The ES-3 says “check pit.” Four of five crews opened the door, and the pit jumped to about 450°F or more.

- **The buzzer is for when somebody has to act.** Six pits sounded 2,720 alarms in eight weeks, nearly all for an opened door. The new rules cut that to 14.

- **Stop takes a two-second hold and is never near Silence.** In those eight weeks, crews hit Stop within three seconds of Silence 31 times.

- **White by day, dark at night.** White is what reads in the sun. Night dims to 10% until something is wrong.

- **Ron’s layout stays:** pit on the left, four probes on the right in the same order, orange bar on top.

#### What people asked for and are not getting

| **A ready time on every probe, all the time (Ron, Otis, 10 of 12 dealers)** | It shows for about the last 30 to 90 minutes, as a half-hour window. At 8 PM on October 9 the forecast said a brisket would be ready at midnight. It was ready at 9:25 AM. Crews will repeat that number to customers. |
|-----------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Round gauge; green, yellow, red (Ron)**                                   | A needle does not read at 16 feet. The night cook at Pratt Highway cannot tell green from orange.                                                                                                                      |
| **Buttons in ES-3 order (Ron)**                                             | That puts Stop beside Silence again.                                                                                                                                                                                   |
| **Dark screen, orange numbers (dealers)**                                   | It washes out in the sun. Jasper sent a photo of one.                                                                                                                                                                  |
| **Graph, Wi-Fi symbol, customer logo, louder buzzer (dealers)**             | A graph does not read from the table. Wi-Fi has no software yet. Our name goes first. The buzzer has one volume.                                                                                                       |
| **Ember on a quarter of the surface (our brand standards)**                 | Orange is the bar and the start-up screen only. It is too weak in sun to carry information.                                                                                                                            |

#### What I need from you

1.  **Call the dealers.** Otis told Debra Stone and three others that ready times are in. They are, but only near the end. They should hear it from us before January.

2.  **Get the high limit wording approved** by whoever answers for the burner certification.

3.  **Say yes to a warning when held meat drops under 135°F,** the FDA figure. The ES-3 only logs it, at 130.

4.  **Give Joan two days** with the new Spanish. It is my draft until she passes it.

## screens/01\_home\_A\_EN.png

[Open the file](output/screens/01_home_A_EN.png) · picture, 26 KB

Picture, 800 x 480 pixels (26 KB).

## screens/02\_home\_B\_EN.png

[Open the file](output/screens/02_home_B_EN.png) · picture, 36 KB

Picture, 800 x 480 pixels (36 KB).

## screens/03\_home\_C\_EN.png

[Open the file](output/screens/03_home_C_EN.png) · picture, 39 KB

Picture, 800 x 480 pixels (39 KB).

## screens/04\_home\_D\_EN.png

[Open the file](output/screens/04_home_D_EN.png) · picture, 34 KB

Picture, 800 x 480 pixels (34 KB).

## screens/05\_home\_E\_EN.png

[Open the file](output/screens/05_home_E_EN.png) · picture, 38 KB

Picture, 800 x 480 pixels (38 KB).

## screens/06\_home\_F\_EN.png

[Open the file](output/screens/06_home_F_EN.png) · picture, 42 KB

Picture, 800 x 480 pixels (42 KB).

## screens/07\_high\_limit\_1\_sounding\_EN.png

[Open the file](output/screens/07_high_limit_1_sounding_EN.png) · picture, 29 KB

Picture, 800 x 480 pixels (29 KB).

## screens/08\_high\_limit\_2\_silenced\_EN.png

[Open the file](output/screens/08_high_limit_2_silenced_EN.png) · picture, 29 KB

Picture, 800 x 480 pixels (29 KB).

## screens/09\_high\_limit\_3\_cooled\_EN.png

[Open the file](output/screens/09_high_limit_3_cooled_EN.png) · picture, 26 KB

Picture, 800 x 480 pixels (26 KB).

## screens/10\_load\_1\_home\_EN.png

[Open the file](output/screens/10_load_1_home_EN.png) · picture, 27 KB

Picture, 800 x 480 pixels (27 KB).

## screens/11\_load\_2\_choose\_EN.png

[Open the file](output/screens/11_load_2_choose_EN.png) · picture, 20 KB

Picture, 800 x 480 pixels (20 KB).

## screens/12\_load\_3\_check\_EN.png

[Open the file](output/screens/12_load_3_check_EN.png) · picture, 22 KB

Picture, 800 x 480 pixels (22 KB).

## screens/13\_load\_4\_loaded\_EN.png

[Open the file](output/screens/13_load_4_loaded_EN.png) · picture, 31 KB

Picture, 800 x 480 pixels (31 KB).

## screens/14\_set\_pit\_1\_home\_EN.png

[Open the file](output/screens/14_set_pit_1_home_EN.png) · picture, 42 KB

Picture, 800 x 480 pixels (42 KB).

## screens/15\_set\_pit\_2\_menu\_EN.png

[Open the file](output/screens/15_set_pit_2_menu_EN.png) · picture, 12 KB

Picture, 800 x 480 pixels (12 KB).

## screens/16\_set\_pit\_3\_before\_EN.png

[Open the file](output/screens/16_set_pit_3_before_EN.png) · picture, 20 KB

Picture, 800 x 480 pixels (20 KB).

## screens/17\_set\_pit\_4\_after\_EN.png

[Open the file](output/screens/17_set_pit_4_after_EN.png) · picture, 25 KB

Picture, 800 x 480 pixels (25 KB).

## screens/18\_set\_pit\_5\_saved\_EN.png

[Open the file](output/screens/18_set_pit_5_saved_EN.png) · picture, 38 KB

Picture, 800 x 480 pixels (38 KB).

## screens/19\_stop\_1\_home\_EN.png

[Open the file](output/screens/19_stop_1_home_EN.png) · picture, 36 KB

Picture, 800 x 480 pixels (36 KB).

## screens/20\_stop\_2\_menu\_EN.png

[Open the file](output/screens/20_stop_2_menu_EN.png) · picture, 12 KB

Picture, 800 x 480 pixels (12 KB).

## screens/21\_stop\_3\_confirm\_EN.png

[Open the file](output/screens/21_stop_3_confirm_EN.png) · picture, 20 KB

Picture, 800 x 480 pixels (20 KB).

## screens/22\_stop\_4\_holding\_EN.png

[Open the file](output/screens/22_stop_4_holding_EN.png) · picture, 20 KB

Picture, 800 x 480 pixels (20 KB).

## screens/23\_stop\_5\_off\_EN.png

[Open the file](output/screens/23_stop_5_off_EN.png) · picture, 35 KB

Picture, 800 x 480 pixels (35 KB).

## screens/24\_home\_D\_ES.png

[Open the file](output/screens/24_home_D_ES.png) · picture, 36 KB

Picture, 800 x 480 pixels (36 KB).

## screens/25\_high\_limit\_1\_sounding\_ES.png

[Open the file](output/screens/25_high_limit_1_sounding_ES.png) · picture, 32 KB

Picture, 800 x 480 pixels (32 KB).

## screens/26\_high\_limit\_2\_silenced\_ES.png

[Open the file](output/screens/26_high_limit_2_silenced_ES.png) · picture, 32 KB

Picture, 800 x 480 pixels (32 KB).

## screens/27\_high\_limit\_3\_cooled\_ES.png

[Open the file](output/screens/27_high_limit_3_cooled_ES.png) · picture, 28 KB

Picture, 800 x 480 pixels (28 KB).

## spec\_extra\_screens/A\_E01.png

[Open the file](output/spec_extra_screens/A_E01.png) · picture, 32 KB

Picture, 800 x 480 pixels (32 KB).

## spec\_extra\_screens/A\_E02.png

[Open the file](output/spec_extra_screens/A_E02.png) · picture, 36 KB

Picture, 800 x 480 pixels (36 KB).

## spec\_extra\_screens/A\_E03.png

[Open the file](output/spec_extra_screens/A_E03.png) · picture, 40 KB

Picture, 800 x 480 pixels (40 KB).

## spec\_extra\_screens/A\_E05.png

[Open the file](output/spec_extra_screens/A_E05.png) · picture, 39 KB

Picture, 800 x 480 pixels (39 KB).

## spec\_extra\_screens/A\_E06.png

[Open the file](output/spec_extra_screens/A_E06.png) · picture, 45 KB

Picture, 800 x 480 pixels (45 KB).

## spec\_extra\_screens/A\_E07.png

[Open the file](output/spec_extra_screens/A_E07.png) · picture, 46 KB

Picture, 800 x 480 pixels (46 KB).

## spec\_extra\_screens/A\_E08.png

[Open the file](output/spec_extra_screens/A_E08.png) · picture, 39 KB

Picture, 800 x 480 pixels (39 KB).

## spec\_extra\_screens/A\_E09.png

[Open the file](output/spec_extra_screens/A_E09.png) · picture, 42 KB

Picture, 800 x 480 pixels (42 KB).

## spec\_extra\_screens/A\_E10.png

[Open the file](output/spec_extra_screens/A_E10.png) · picture, 46 KB

Picture, 800 x 480 pixels (46 KB).

## spec\_extra\_screens/A\_E12.png

[Open the file](output/spec_extra_screens/A_E12.png) · picture, 43 KB

Picture, 800 x 480 pixels (43 KB).

## spec\_extra\_screens/A\_E13.png

[Open the file](output/spec_extra_screens/A_E13.png) · picture, 44 KB

Picture, 800 x 480 pixels (44 KB).

## spec\_extra\_screens/X01\_start\_up.png

[Open the file](output/spec_extra_screens/X01_start_up.png) · picture, 23 KB

Picture, 800 x 480 pixels (23 KB).

## spec\_extra\_screens/X02\_off.png

[Open the file](output/spec_extra_screens/X02_off.png) · picture, 21 KB

Picture, 800 x 480 pixels (21 KB).

## spec\_extra\_screens/X03\_clearing\_gas.png

[Open the file](output/spec_extra_screens/X03_clearing_gas.png) · picture, 24 KB

Picture, 800 x 480 pixels (24 KB).

## spec\_extra\_screens/X04\_hold\_confirm.png

[Open the file](output/spec_extra_screens/X04_hold_confirm.png) · picture, 17 KB

Picture, 800 x 480 pixels (17 KB).

## spec\_extra\_screens/X05\_settings.png

[Open the file](output/spec_extra_screens/X05_settings.png) · picture, 18 KB

Picture, 800 x 480 pixels (18 KB).

## spec\_extra\_screens/X06\_settings\_ES.png

[Open the file](output/spec_extra_screens/X06_settings_ES.png) · picture, 18 KB

Picture, 800 x 480 pixels (18 KB).

## spec\_extra\_screens/X07\_probe\_check.png

[Open the file](output/spec_extra_screens/X07_probe_check.png) · picture, 24 KB

Picture, 800 x 480 pixels (24 KB).

## spec\_extra\_screens/X08\_load\_hot\_probe.png

[Open the file](output/spec_extra_screens/X08_load_hot_probe.png) · picture, 25 KB

Picture, 800 x 480 pixels (25 KB).

## spec\_extra\_screens/X09\_menu\_ES.png

[Open the file](output/spec_extra_screens/X09_menu_ES.png) · picture, 14 KB

Picture, 800 x 480 pixels (14 KB).

## spec\_extra\_screens/X10\_lockout\_reset\_ready.png

[Open the file](output/spec_extra_screens/X10_lockout_reset_ready.png) · picture, 35 KB

Picture, 800 x 480 pixels (35 KB).

## spec\_extra\_screens/X11\_custom.png

[Open the file](output/spec_extra_screens/X11_custom.png) · picture, 19 KB

Picture, 800 x 480 pixels (19 KB).

## spec\_extra\_screens/X12\_night\_look.png

[Open the file](output/spec_extra_screens/X12_night_look.png) · picture, 14 KB

Picture, 800 x 480 pixels (14 KB).

## spec\_extra\_screens/X13\_load\_ribs\_by\_time.png

[Open the file](output/spec_extra_screens/X13_load_ribs_by_time.png) · picture, 17 KB

Picture, 800 x 480 pixels (17 KB).

## spec\_extra\_screens/X14\_alarm\_list.png

[Open the file](output/spec_extra_screens/X14_alarm_list.png) · picture, 26 KB

Picture, 800 x 480 pixels (26 KB).

## spec\_extra\_screens/X15\_gas\_off\_home.png

[Open the file](output/spec_extra_screens/X15_gas_off_home.png) · picture, 31 KB

Picture, 800 x 480 pixels (31 KB).
