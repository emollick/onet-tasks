# Source of the interaction diagrams, application C-0412

| Folder or file | What it is |
|---|---|
| `sheets/*.txt` | One plain-text file per sheet. This is the source: edit these. |
| `sheets/set.txt` | Applicant, application number, date, and the order of the sheets. |
| `render.py` | Draws the sheets. |
| `svg/*.svg` | Each sheet as drawn, for anyone who prefers to edit in Inkscape, Illustrator or Visio. |
| `fonts/` | Roboto Condensed (Apache License 2.0). |

## To redraw the set

    pip install reportlab
    python3 render.py                    # the whole set, one folder up, and svg/
    python3 render.py draft.pdf D-P1     # one sheet, to draft.pdf

For each sheet the program prints the smallest lettering used and the space left.
"OVER" means that the text no longer fits and has to be shortened.

## A sheet file

The head gives title block, summary and lifelines, from left to right:

    life: ID | name | second line | proc, db, ext or person | relative spacing

`--- body` is the drawing, from top to bottom:

| Line | Draws |
|---|---|
| `EX -> GW: text` | waiting call |
| `EX ->> GW: text` | message sent without waiting |
| `GW --> EX: text` | reply |
| `->x`, `->>x`, `-->x` | the same, lost |
| `alt: guard`, `else: guard`, `end` | combined fragment; also `opt`, `loop`, `par` with `and` |
| `ref: A..B \| text` | reference to another sheet |
| `timer: name \| ID \| label`, then `stop: name` or `stop: name \| runs out` | time limit |
| `commit: ID \| text` | the PERMANENT mark |
| `state: ID \| text`, `note: ID \| text`, `note: A..B \| text` | state, note |
| `down: ID`, `up: ID` | process stops, starts |

Options go at the end of a line in `[[ ]]`, separated by semicolons: `t=` time at the left,
`cr=CR-2,CR-4` rule marks, `id=` a name, `w=` width of the text, `side=l` or `r`, `gap=` spacing.

Messages are numbered by the program. `#name` in any text becomes the number of the message
with that `id`; `#D-P1.name` refers to a message on another sheet.

`--- side` is the right-hand panel and `--- foot` the table of outcomes. G and S sheets use `--- page`.
