Dwight,

The form and the lookup file are done, and all three of last spring's reports come out matching the paper. I couldn't open the form in Survey123 Connect here, so it still needs a tablet test before Arjun publishes. I ran the form's rules in a script instead, on the three reports plus 12,000 made-up inspections checked against George's guide.

| Report | Overall | Priority | Next due |
|---|---|---|---|
| SHM-031.18 (5/14/25) | 3 | P3 | 11/10/2025 |
| FSH-112.07 (4/22/25) | 4 | P3 | 6/21/2025 |
| ASH-068.42 (5/6/25) | 2 | P1 | 6/5/2025 |

The first one also comes out at 11.5% deflection, same as the paper. Every field, length and code matches Arjun's schema.

**Arjun's tablet test on Wednesday**
1. Put `culverts.csv` in the media folder.
2. Pick a culvert and check that the info fills in and the pin lands on it.
3. Change the type and check that the barrel questions change with it.
4. Run ASH-068.42 through to the dispatcher screen and send it with photos, then delete the test record.

**Background map:** The culvert list and the pin don't need a signal. The map behind the pin does, unless Arjun loads an offline map on the tablets. Without one, north of Masardis the guys would be dragging a pin on a blank screen.

**What I decided**
- The list has the 420 active culverts; the 19 retired ones are out. I added the culvert number to each line, because the side-by-side pipes have the same milepost, size and stream.
- The last rating and date show for looking only, along with year built and the inventory remarks. Ten culverts have no earlier rating, and the form says so.
- If someone changes the type or rise, a note shows what the inventory had. If they then switch to a different culvert, they should check the type, rise and pin again, because their changes may stay put.
- Every defect needs a photo, per George's guide. "Other" also needs a note.
- The only rating the form stops is a barrel rated higher than the deflection table allows.

**Adding a culvert later:** It goes in two places, the `choices` tab of the form and `culverts.csv`. Then Arjun republishes. Last ratings are as of the February 9 export and won't update until that file is refreshed.

Files are in output/:
- CulvertInspection.xlsx
- culverts.csv

Bridges can wait until this one's on the tablets.

Crystal
