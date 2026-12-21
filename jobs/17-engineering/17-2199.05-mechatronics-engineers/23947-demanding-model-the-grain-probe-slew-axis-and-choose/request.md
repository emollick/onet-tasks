**From:** Mary Andrews, Engineering Manager
**To:** Alan Pruitt
**Date:** Monday, May 18, 2026, 7:12 AM
**Subject:** EP-40 slew axis: model and recommendation, Wednesday noon

Alan,

The EP-40 slew concepts go to design review Thursday. I will not sit through another argument about boom sway settled by whoever talks loudest. I want a model of the slew axis that we can run, that stands up against what Ngozi measured on the mule in April, and that shows what each concept will do on the production machine.

Everything we have is in the inputs folder. Hand over three things:

1. **The model.** Python, using only numpy, scipy, matplotlib and openpyxl, because that is what is on the Cell 2 PC. One command regenerates every number and plot you quote. Parameters go in one file, not buried in the code. Liam will run it after you, and he should be able to change a mass or a motion setting without calling you.

2. **A results workbook (.xlsx).** Model against all four test runs. First slew mode against extension, for each boom and drive. Then pattern P7 move by move for the four concepts exactly as written in Liam's sheet, checked against PS-118 section 4, and the same table for whatever you recommend.

3. **A memo (PDF), three pages at most including plots,** to me, copy Earl Weaver. Tell me which concepts meet PS-118 and why the others do not. Then give me one recommendation I can freeze: gearbox, boom and motion settings, with the actual numbers Liam will type into the drive. State what you assumed and what you left out, and how far off the model can be before your recommendation changes.

Joyce has a gearbox order waiting on this. She needs a yes or a no in the first paragraph.

The extension axis is frozen, and so is the hole order. Do not bring me an answer that needs either one changed. Where the model and the tests disagree, I want to see by how much. Work in kg, mm, N·m and seconds.

On my desk by noon Wednesday.

Mary
