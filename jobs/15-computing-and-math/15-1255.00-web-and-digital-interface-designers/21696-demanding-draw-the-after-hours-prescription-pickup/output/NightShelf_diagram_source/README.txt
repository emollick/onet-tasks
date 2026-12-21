NightShelf sequence diagrams: editable source

sheets/         One text file for each sheet, in PlantUML syntax (the same kind
                of file as nightshelf_happy_path_v0.4.puml). Edit these.
sheets/style.iuml
                The version line and the waits most likely to change
                (S-19 times, payment wait, latch wait). Change them here once.
draw_sheets.py  Draws the sheets: python3 draw_sheets.py
                It writes the PDF and the svg folder, and prints a warning if a
                sheet no longer fits on 11 x 17. Needs Python 3 and reportlab.
svg/            The same sheets as drawings. Open in Inkscape or Illustrator for
                a one-off change. They are overwritten when the script runs.

The issued PDF was made by draw_sheets.py, not by PlantUML. The files are written
to open in PlantUML too, but this has not been tried, and the layout will differ.
Tables and screen sketches sit outside the @startuml blocks. PlantUML skips them.

In the files:
  "K -> P : text"        is a message; K, P, C and so on are named at the top
  <back:#FFDF94>90 s</back>  is a highlighted wait
  **S-07**               is a screen number; <b>S-16*</b> is one that must change
  ' sheet-layout: 1.2 a | 1 b c   sets the columns, their widths and what is in them
  ' lanes: 1 1.2 1       sets the gaps between the participants
