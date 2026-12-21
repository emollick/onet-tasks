# Design a camera filter wheel drive: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/17-engineering/17-2199.05-mechatronics-engineers/16481-everyday-design-a-camera-filter-wheel-drive/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/17-engineering/17-2199.05-mechatronics-engineers/16481-everyday-design-a-camera-filter-wheel-drive/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [VA-640\_filter\_wheel\_drive\_design.xlsx](output/VA-640_filter_wheel_drive_design.xlsx) · Excel workbook, 199 KB

## The covering note the AI wrote with it

I've built the filter wheel drive workbook. The chosen design meets all 13 requirements on paper, but three of the passes depend on your answers below. Space (R8) needs a large enough opening in the mount plate (question 1). Centering and repeatability (R5, R6) need a second stored homing number (question 2).

**Tunde's fixture: set the gear center distance to 50.05 mm ±0.03.**

| Item | Choice |
|---|---|
| Motor | H20-33-060, 0.60 A rms |
| Pinion | DS-050-20-A, 20-tooth acetal, 9:1 |
| Sensors and magnets | 2× HS-21U, 6× NM-3020-42 |
| Motion | 54,000 microsteps/s and 540,000 microsteps/s² |

**Judy, Carl**
- **Motor:** This is the only approved motor that fits the space, has the torque at speed and holds the wheel unpowered.
- **Tooth count:** 16, 20 and 24 teeth all meet the torque, hold and centering limits. I chose 20 because 16 can home to the wrong step even with the second number stored, and 24 leaves almost no reserve on hold and centering.
- **Tightest results:**

| Check | Result | Limit |
|---|---|---|
| Change time | 0.393 s | 0.40 s |
| Centering, if question 2 is a yes | 0.229 mm | 0.25 mm |
| Torque margin | 2.87 | at least 2.0 |
| Unpowered hold margin | 1.86 | at least 1.5 |

- **Centering:** With gear runout and cold shrinkage added, the sum is 0.248 mm, almost the whole 0.25. So the home offset must be set at the build by viewing all five pockets, not only POS 1.
- **Friction:** I left out run 46, which Jason's log marks void for frost.
- **Pinion wear:** The files have no wear data for dry acetal. The tooth load is light, but I'd run one spare drive as a life test.

**Tyler**
- **Direction:** Wire J7 straight through: black 1, green 2, red 3, blue 4. POS 1 to POS 2 is **minus** 5,760.
- **First-power test:** From POS 1, +5,760 must bring POS 5 to the axis.
- **Lost steps:** INDEX can't see a slip smaller than about 2 mm. The Firmware tab adds a scheduled re-home to catch one. I suggest once an hour.

**Donna**
- **Order:** For 27 drives, the three outside orders come to $1,081.61. With the in-house boards and shop screws the total is $1,209.05, or $44.78 per drive including the spare magnets. The parts actually used come to $44.47 per drive, against the $55 limit.
- **Magnets:** Order four packs, because three packs fall 12 short.
- **Timing:** Everything is in stock with a lead time of one week or less.

**Questions**
1. Judy, is the motor opening in plate 640-2203 larger than Ø16 mm? The motor has a Ø16 × 1.5 mm raised boss, but 640-2200 shows an undimensioned opening of only about 5 × 9 mm. If it's cut that way, the motor can't sit flush. All the approved 20 mm square motors have this boss, so Donna can still order.
2. Tyler and Judy, can firmware store a second homing number per camera, the rotor phase (0 to 3)? 640-2210 allows only one. Without it, some cameras could home one full step (0.098 mm) off. Centering would then be 0.326 mm and repeatability 0.178 mm, both over their limits.

The first tab also lists smaller build checks, such as motor screw length and lead routing.

Files are in output/:
- VA-640_filter_wheel_drive_design.xlsx
