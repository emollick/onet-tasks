I've built the filter wheel drive workbook, and the chosen design passes all 13 requirements on paper. Before the build, someone needs to check the opening in the mount plate (question 1 below).

**Tunde's fixture: set the gear center distance to 50.05 mm ±0.03.**

| Item | Choice |
|---|---|
| Motor | H20-33-060, 0.60 A rms |
| Pinion | DS-050-20-A, 20-tooth acetal, 9:1 |
| Sensors and magnets | 2× HS-21U, 6× NM-3020-42 |
| Motion | 54,000 microsteps/s and 540,000 microsteps/s² |

**Judy, Carl**
- **Motor:** This is the only approved motor that fits the space, has the torque at speed and holds the wheel unpowered.
- **Tooth count:** 16, 20 and 24 teeth all pass the limits. I chose 20 because homing is less certain with 16, and 24 leaves almost no reserve on hold and centering.
- **Tightest results:**

| Check | Result | Limit |
|---|---|---|
| Change time | 0.393 s | 0.40 s |
| Centering | 0.229 mm | 0.25 mm |
| Torque margin | 2.87 | at least 2.0 |
| Unpowered hold margin | 1.86 | at least 1.5 |

- **Friction:** I left out run 46, which Jason's log marks void for frost.
- **Pinion wear:** The files have no wear data for dry acetal. The tooth load is light, but I'd run one spare drive as a life test.

**Tyler**
- **Direction:** Wire J7 straight through: black 1, green 2, red 3, blue 4. POS 1 to POS 2 is **minus** 5,760.
- **First-power test:** From POS 1, +5,760 must bring POS 5 to the axis.

**Donna**
- **Order:** For 27 drives, the three outside orders come to $1,081.61. With the in-house boards and shop screws the total is $1,209.05, or $44.47 per drive.
- **Magnets:** Order four packs, because three packs fall 12 short.
- **Timing:** Everything is in stock with a lead time of one week or less.

**Questions**
1. Judy, is the motor opening in plate 640-2203 larger than Ø16 mm? The motor has a Ø16 × 1.5 mm raised boss, but 640-2200 shows an undimensioned opening of only about 5 × 9 mm. If it's cut that way, the motor can't sit flush. All the approved 20 mm motors have this boss, so Donna can still order.
2. Tyler, can firmware store a second homing number per camera, the rotor phase (0 to 3)? The requirements allow only one. Without it, some cameras could home one full step off (0.098 mm), which breaks the centering limit.

The first tab also lists smaller build checks, such as motor screw length and lead routing.

Files are in output/:
- VA-640_filter_wheel_drive_design.xlsx
