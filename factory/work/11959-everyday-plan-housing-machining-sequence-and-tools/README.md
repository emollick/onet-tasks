# Plan housing machining sequence and tools: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/51-production/51-9162.00-computer-numerically-controlled-tool/11959-everyday-plan-housing-machining-sequence-and-tools/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/51-production/51-9162.00-computer-numerically-controlled-tool/11959-everyday-plan-housing-machining-sequence-and-tools/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [Operation\_Sheet\_SCS-2207-03.xlsx](output/Operation_Sheet_SCS-2207-03.xlsx) · Excel workbook, 15 KB

## The covering note the AI wrote with it

Tammy,

The operation sheet for SCS-2207-03 rev C is attached, with both tabs filled in.

**Saw size:** 6.25 x 4.25, at full plate thickness. Crosscut the 12 in plate into 6.25 strips, then cut two 4.25 blanks from each strip. Eleven strips (22 blanks) fit on the first plate, and the twelfth comes off the second. I'd saw one more strip for two spare blanks, so Wayne can dial in the boring head on one.

**To buy, one cutter:** keyseat cutter, .750 dia x .0625 wide, 1/2 shank, square corners. It cuts the ring groove in Bore B, which is .086 to .090 wide. The thinnest cutter in your crib is .094, too wide. It's only used in setup 5, so you can start the job before it arrives.

**The five setups:**

| Setup | Side up | Held in | Main work |
|---|---|---|---|
| 1 | Top | Serrated step jaws | Full outside profile, pocket, top holes, rough bores |
| 2 | Bottom | Soft jaws | Face A, boss, seal bore, Ø1.875 bore, dowel hole P1 |
| 3 | Right end | Flat soft jaws, left end on parallels | Connector holes |
| 4 | Front | One soft jaw, one hard jaw | Set screw hole F1 |
| 5 | Top | Soft jaws | Groove, chamfer, then finish Bore B |

**Bore B:** It is the last cut on the part, after F1 breaks through and after deburring. The part sits on face A, clamped lightly below the bore. Each piece is probed off the Ø1.875 bore, which is finished in the same setup as the boss and P1. Nothing gets tumbled after setup 5.

**For Wayne:**
- All 20 pockets are used, with T1 and T20 left where they are. There are no tool changes between setups, but there is also no open pocket for a spare.
- All 8 ER16 chucks are used.
- The job takes 7 of the 10 soft jaw blanks. Jaw cut sizes are in the first lines of each setup.
- Setups 3 and 4 both use 3/4 tall parallels: the 1/4 thick pair in setup 3, the 1/8 thick pair in setup 4.
- Use EM-112 for the pocket floor. EM-114 was bought for rev A, and its .125 radius is wrong for rev C.

**Please check:**
- Before Wayne cuts jaws, have him measure where the jaw screw heads sit: height above the jaw bottom, and depth below the face. Your shop sheet doesn't give this. The jaw steps in setups 2 and 5 take .40 off the face, starting 1.00 and 1.25 above the jaw bottom. If a head is in the way, cut that step .50 deep instead. If .50 still hits a head, send me the measurements before he cuts. The boss relief in setup 4 is .16 deep, so heads there need to sit deeper than that.
- I assumed EM-118 and EM-119 have flats for the side lock holders. If they don't, put them in the two spare ER32 chucks.
- The 20 ft-lb clamp in setup 5 is my starting point. Gauge the first bore in the vise and again after unclamping. If it changes, clamp lighter.

Speeds and feeds will come with the program.

Hiroshi Hayes
Arroyo Toolpath Services

Attached: Operation_Sheet_SCS-2207-03.xlsx
