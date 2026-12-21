# Write four new volume equation sections

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Mathematicians](../README.md) › everyday assignment for O\*NET task 7373

> **O\*NET task:** Address the relationships of quantities, magnitudes, and forms through the use of numbers and symbols.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Derive and write up level-to-volume formulas, rates, inverses and check tables for four new tank shapes, matching an existing engineering manual. |
|:---|:---|
| Employer (invented) | Coonewah Level & Gauge Co., Tupelo, MS |
| To hand over | PDF with four new manual sections (S-05 to S-08) |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#volume-manual** · Tuesday, March 10, 2026
>
> **Maria Warren** 9:12 AM  
> Morning Olga! Hope the pollen hasn't got you yet. The four new tank shapes are finally ready for you 🎉 Could you write up sections S-05 through S-08 for the Volume Equations Manual? Same layout and conventions as the Rev 6 sections, the whole works: volume, rate, inverse, derivation, special cases, check values.
>
> **Maria Warren** 9:14 AM  
> Oh, and files. Rev 6, Betty's shape sheets, and her check models workbook (dimensions on the first tab, levels and inverse volumes on the other two). Her figures are in there as PNGs too, so please just use those, no need to redraw.
>
> **Betty Green** 9:21 AM  
> Amy checked the sheets Friday. S-08 is the weird one, the probe leans with the tank. Two check models on that one, since people really do set them that steep 😬
>
> **Pedro Chapman** 9:30 AM  
> Hi Olga, I'll be coding straight from your pages, so please spell out which formula applies when. Most tanks in the field are set to 0.00 tilt, so S-08 can't fall over there. I'll run your check tables as the acceptance test.
>
> **Maria Warren** 9:33 AM  
> What he said. One PDF with just the four new sections is perfect. Nancy is doing the cover, contents and revision table for Rev 7 and will bind yours in behind S-04.
>
> **Maria Warren** 9:34 AM  
> Friday would be wonderful. Pedro's code freeze is the 18th. Also there's leftover king cake in the break room, do not ask me how old it is

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Check\_Models\_S-05\_to\_S-08.xlsx](inputs/Check_Models_S-05_to_S-08.xlsx) · Excel workbook, 8 KB
- [ENG-MAN-014\_Volume\_Equations\_Manual\_Rev6.pdf](inputs/ENG-MAN-014_Volume_Equations_Manual_Rev6.pdf) · PDF, 480 KB
- [Shape\_Sheets\_SS-05\_to\_SS-08.pdf](inputs/Shape_Sheets_SS-05_to_SS-08.pdf) · PDF, 276 KB
- [fig\_S-05.png](inputs/fig_S-05.png) · picture, 32 KB
- [fig\_S-06.png](inputs/fig_S-06.png) · picture, 46 KB
- [fig\_S-07.png](inputs/fig_S-07.png) · picture, 61 KB
- [fig\_S-08.png](inputs/fig_S-08.png) · picture, 78 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ENG-MAN-014\_Rev7\_Sections\_S-05\_to\_S-08.pdf](output/ENG-MAN-014_Rev7_Sections_S-05_to_S-08.pdf) · PDF, 1.0 MB

ENG-MAN-014\_Rev7\_Sections\_S-05\_to\_S-08.pdf (the first 4 of 12 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="ENG-MAN-014_Rev7_Sections_S-05_to_S-08.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ENG-MAN-014_Rev7_Sections_S-05_to_S-08.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="ENG-MAN-014_Rev7_Sections_S-05_to_S-08.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="ENG-MAN-014_Rev7_Sections_S-05_to_S-08.pdf, page 4" width="300"></a>

Covering note. The graders had it too.

> Maria, sections S-05 through S-08 are ready as one 12-page PDF, in the Rev 6 layout with Betty's figures. I checked every table value against a separate numerical integration of the tank geometry, and they all agree.
>
> **Pedro**
> - **Zero tilt in S-08:** the tilted formulas divide by tan θ, so they fail at 0.00°. Test the setting first. Below 0.025° use (08.1) for volume, (08.8) for rate, and the S-02 inverse. At 0.05° and above use the tilted formulas.
> - **Extra test to run:** Betty's two S-08 models are both tilted, so the check tables never touch the zero-tilt branch. Her tank has the same shell as the S-02 check model. Set it to 0.00° and it must reproduce the S-02 table.
> - **Three cases in S-08:** (08.4) gives each case with its level range. (08.6) and (08.10) are one-line versions using min and max, if you would rather not branch.
> - **S-08 inverse:** check the stated volume against V(0) and V(D) before calling the root finder. Outside that range there is no root to find.
> - **S-07:** the outlet offsets e_x and e_y don't affect the volume. Don't use the usual frustum formula here; it is wrong unless the outlet and bin have the same proportions.
>
> **Betty**
> - **S-08 end readings:** the tilted tank doesn't read zero at the bottom or full at the top, as your note 5 says. At 4.00° your model shows 1.0 gal with the probe at 0, and 1,953.1 gal of 2,005.4 with the probe at D. The section says so.
>
> **Nancy**
> - **Page numbers:** I put "Rev 7" in the header and numbered the pages from 13, to follow S-04. If the front matter grows, they will need to shift.
>
> | Section | Starts on page | Product |
> |---|---|---|
> | S-05 | 13 | Liquid |
> | S-06 | 15 | Liquid |
> | S-07 | 17 | Dry product |
> | S-08 | 20 | Liquid |
>
> The PDF is `output/ENG-MAN-014_Rev7_Sections_S-05_to_S-08.pdf`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All four sections follow the manual's layout. I recomputed the check tables and they match. The formulas say clearly which applies when, including zero tilt, so the programmer can code and test straight from these pages.
- **Nothing** (counts). I recalculated every check table and inverse figure, and all match. The formulas, the rules for which one applies, the zero-tilt case and the layout follow the existing manual, so it can be bound in and coded from.
- **Nothing**. All four sections follow the manual's layout and rules. I recalculated every check value independently and all matched. The tilted tank, including zero tilt, is spelled out clearly enough to program from directly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The four new manual sections are correct and ready to code from: every check value recomputes, the tilted tank is handled safely at zero tilt, and each formula states when it applies. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | The tilted-tank section covers every fill case, zero tilt and the end values, with clear rules a programmer can code directly. | The tilted-tank section gives correct formulas for every case, a safe zero-tilt rule, and a single min/max form the programmer can code directly. | The tilted tank section covers every fill case, zero tilt and unreachable volumes, with rules a programmer can code directly. |
| What holds it back | The tilted-tank section is dense, and its zero-tilt test points back to the S-02 values instead of printing its own table. | The tilted-tank section is dense, and its derivation and second check table run across page breaks, so it takes careful reading. | S-08 is dense, giving both three-line and one-line formulas plus long convergence arguments that the programmer must read through. |
| Why this grade | I recomputed every check value independently and all matched. The pages follow the old manual's layout and numbering, and say exactly which formula applies when, including the zero-tilt case that could crash the controller. | I recomputed the check tables and they matched. The pages follow the old manual closely, say which formula applies when, and handle the zero-tilt and end-of-range traps that many professionals would partly miss. | I recomputed all the check tables and inverse checks and they agree. The pages match the existing manual's layout, and the difficult tilted tank is handled safely at zero tilt and at both ends, where many professionals would slip. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recomputed every check table and inverse value and all matched. The formulas cover every allowed setting, including zero tilt, say clearly which applies when, and follow the existing manual's layout. It can be bound in and coded from.
- **Nothing** (counts). All four sections follow the existing manual's layout and rules. I recalculated every check table and inverse figure independently and all matched. The zero-tilt case and the choice of formula are spelled out clearly for the programmer.
- **Nothing**. All four sections follow the existing manual's layout, every check figure matched my independent recalculation, and the awkward zero-tilt and end-of-range cases are spelled out clearly enough to program from directly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All four tank sections are correct and can be coded from directly: the formulas, level ranges and every check value hold up when recomputed. The zero-tilt case is handled clearly, the layout follows the existing manual, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | The tilted-tank section handles zero tilt, all three fill cases and the end readings correctly, with explicit rules a programmer can code from directly. | The tilted-tank section gives every case with its level range, a safe zero-tilt rule and a root-finding method the programmer can code directly. | The tilted-tank section gives exact formulas for every case, a clear zero-tilt test, and a safe inverse the programmer can code directly. |
| What holds it back | The tilted-tank section is dense, and its printed check tables do not include a zero-tilt row, only a pointer to S-02. | The zero-tilt acceptance test only points back to the S-02 table, and a few paragraphs break awkwardly across pages. | The zero-tilt check is only a pointer back to S-02, and some sections split awkwardly across pages. |
| Why this grade | Every table value matched my independent recalculation. The pages follow the old manual's layout, state which formula applies when, and prevent the zero-tilt failure the programmer feared. Most professionals would slip somewhere on the tilted tank. | The check values I recomputed for three of the four shapes matched. The pages follow the existing manual's layout closely, and the likely traps, such as zero tilt and impossible volumes, are handled clearly for the programmer. | Every check value I recomputed independently matched. All four sections follow the manual's rules, and the hard tilted tank is handled fully, including the zero-tilt failure and out-of-range volumes that many professionals would partly miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 29 rows of V and V' in the five check tables by my own numerical integration from the workbook dimensions and levels: every value agrees at the printed rounding.
- Solved all five inverse checks independently (32.040, 36.177, 39.315, 20.284, 22.328 in): all agree.
- Coded the S-08 formulas (08.1)-(08.11) and ran 3,000 random admissible tanks, including g=0, g=L, h=0 and h=D. They match integration to about 1e-11 of full volume, and (08.4) equals (08.6).
- Ran the S-08 Newton inverse from h0 on the same 3,000 tanks with volumes close to V(0) and V(D): it never left the bracket and always converged.
- Checked the S-08 statements by hand: interval order (Lt &lt; 0.70D), end values (08.7), the cos(theta) relation to surface area, half-full level h0, symmetry, zero-tilt limit and changeover levels 3.142/63.372 and 8.391/62.322 in. All correct.
- Worked through the S-05, S-06 and S-07 derivations, special cases, uniqueness arguments and Newton starts, including the frustum warning and the w=W and b=B cases: all correct.
- Compared parameter ranges, notes, models and levels with shape sheets SS-05 to SS-08 and the workbook: all carried over correctly.
- Compared with the Rev 6 conventions (A.1-A.10): seven headings in order, equation numbering, units, rounding, controller functions, 0/0 handling and brackets are all followed.
- Viewed all 12 pages: Betty's figures are used, the equations are legible, nothing overlaps or is cut off, and pages run 13-24.
- Checked the message: page table, 1.0 / 1,953.1 / 2,005.4 gal figures, zero-tilt advice and S-02 cross-check are all true of the PDF.

Inspector 2:

- Computed all four shapes independently before opening the work, using numerical integration of the section areas: every V, V' and inverse check in the S-05, S-06, S-07 and S-08 (Models A and B) tables matches to the printed rounding.
- Compared dimensions, levels and inverse volumes with the check models workbook (all three tabs): all rows are present and correct, with the units and decimals A.9 requires.
- Compared the parameter ranges and notes with shape sheets SS-05 to SS-08: all carried over correctly.
- Coded (08.3) to (08.7) and (08.10) and ran 20,000 random admissible tanks, including g = 0, g = L and levels at the case boundaries. A 3,000-tank subset agrees with direct integration to within 0.0001 gal, and the end values (08.7) are right.
- Compared the three-line (08.4) with the one-line (08.6): they agree. The only failures were 40 rounding-level domain errors in (08.4) out of 20,000 tanks, in a test that deliberately places levels on the case boundaries. I do not count this as a mistake, and (08.6) avoids it.
- Ran plain Newton from the stated start (08.11) on the same 20,000 tanks: it always stayed inside [0, D] and took about 12 iterations at most.
- Set the S-08 models to zero tilt with (08.1) and (08.8): they reproduce the S-02 check table, as claimed.
- Checked the case limits 3.142, 63.372, 8.391 and 62.322 in and V\_full = 2,005.4 gal: correct. The bound Lt &lt; 0.70D is also correct.
- Worked through the derivations line by line, including (06.4), (06.5), (07.6), (07.7) and (08.14), the cos θ statement for the rate, the symmetry statements and the uniqueness arguments: all hold.
- Checked the special cases (a = b, c = 0, c = R, 2:1 heads, w = W, b = B, and the frustum warning): correct.
- Viewed all 12 page images: Betty's figures are used, the seven headings are in the A.8 order, equations are numbered by section, pages run 13 to 24, and nothing is clipped or overlapping.
- Checked the message: its page table, the 1.0 and 1,953.1 gal end readings, and its zero-tilt and inverse advice all match the PDF and my own results.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. S-05: V = L(a/b)Seg(h;b) with Seg from (02.1); V' = 2L(a/b)sqrt(2bh-h^2); full volume pi\*a\*b\*L. Inverse via phi - sin(phi) = 2V/(abL) on [0, 2pi], h = b(1-cos(phi/2)). a=b reduces to S-02. Check CM-05: h=3: 36.7 gal, 18.11 gal/in; h=12: 275.7 gal, 32.39 gal/in; h=24: 705.0 gal, 37.40 gal/in; h=36: 1134.4 gal, 32.39 gal/in; h=45: 1373.4 gal, 18.11 gal/in. Inverse: V=1000 gives h=32.040 in
   - The work **agrees**
2. S-06: V = L Seg(h;R) + pi\*c\*h^2(3R-h)/(3R) (both heads together are an ellipsoid, a sphere scaled by c/R); V' = 2L sqrt(2Rh-h^2) + pi(c/R)h(2R-h); full = pi R^2 L + (4/3)pi R^2 c. No short closed inverse: V strictly increasing, one root in [0,D], start h=R, V'=0 at both ends. c=0 reduces to S-02; c=R gives hemispherical heads. Check CM-06: h=4: 40.2 gal, 15.06 gal/in; h=11.5: 191.6 gal, 24.08 gal/in; h=23: 501.2 gal, 28.29 gal/in; h=36: 846.0 gal, 22.82 gal/in; h=42: 962.3 gal, 15.06 gal/in. Inverse: V=850 gives h=36.177 in
   - The work **agrees**
3. S-07: for h&lt;=H1, V = wb h + [w(B-b)+b(W-w)]h^2/(2H1) + (W-w)(B-b)h^3/(3H1^2); above, V = (H1/6)(2WB+2wb+Wb+wB) + WB(h-H1). V' = product of the two linearly growing sides, then WB. Offsets ex, ey do not enter V or V' because section areas do not depend on them. Inverse: linear above the hopper; in the hopper a cubic with one root in [0,H1] because V'>=wb>0 (quadratic or linear when w=W or b=B). Check CM-07 (hopper holds 80.00 ft3, full 416.00 ft3): h=6: 1.58 ft3, 0.372 ft3/in; h=24: 17.00 ft3, 1.458 ft3/in; h=48: 80.00 ft3, 4.000 ft3/in; h=90: 248.00 ft3, 4.000 ft3/in; h=132: 416.00 ft3, 4.000 ft3/in. Inverse: V=50 gives h=39.315 in
   - The work **agrees**
4. S-08: with t=tan(theta), depth at distance x from the low end is h+(g-x)t, so y0=h+gt at the low end and y1=h-(L-g)t at the high end. V = [G(y0)-G(y1)]/t, where G is the integral of Seg: G(y)=R^2 s - R^2(R-y)arccos((R-y)/R) - s^3/3, s=sqrt(2Ry-y^2) for 0&lt;=y&lt;=2R; G=0 below 0 and pi R^2(y-R) above 2R. V' = [Seg(y0)-Seg(y1)]/t with Seg extended as 0 and pi R^2. An equivalent set of cases is fine.
   - The work **agrees**
5. S-08 at theta=0 is 0/0: the limit is V = L Seg(h;R), V' = 2L sqrt(2Rh-h^2) (S-02). Since tilt moves in 0.05 degree steps, branching on theta=0 is enough in double precision. The small-tilt form L Seg(h+(g-L/2)t;R) with error of order t^2 is also acceptable.
   - The work **agrees**
6. S-08 end values and inverse: V(0)=G(gt)/t is positive when g>0 and V(D)&lt;pi R^2 L when g&lt;L, so the inverse exists only for V(0)&lt;=V&lt;=V(D) and has one root in [0,D], V being strictly increasing. Because the probe is square to the shell, V' is the true free surface area times cos(theta), not the area itself.
   - The work **agrees**
7. Check CM-08A (1.5 deg; total vessel volume 2005.4 gal): h=0: 0.2 gal, 0.88 gal/in; h=2: 7.8 gal, 7.42 gal/in; h=16: 349.7 gal, 33.56 gal/in; h=32: 952.6 gal, 39.84 gal/in; h=48: 1569.0 gal, 35.38 gal/in; h=63.5: 1987.8 gal, 12.05 gal/in; h=64: 1993.2 gal, 9.68 gal/in. Inverse: V=500 gives h=20.284 in
   - The work **agrees**
8. Check CM-08B (4 deg; total vessel volume 2005.4 gal): h=0: 1.0 gal, 1.42 gal/in; h=4: 19.9 gal, 8.69 gal/in; h=16: 284.6 gal, 31.44 gal/in; h=32: 869.6 gal, 39.51 gal/in; h=48: 1491.4 gal, 36.44 gal/in; h=63: 1936.3 gal, 18.14 gal/in; h=64: 1953.1 gal, 15.40 gal/in. Inverse: V=500 gives h=22.328 in
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
