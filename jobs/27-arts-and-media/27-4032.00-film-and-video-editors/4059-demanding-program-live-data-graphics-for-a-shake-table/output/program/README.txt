QUIETDECK BOOTH VIDEO - GRAPHICS PROGRAM

make_graphics.py   the program
copy.txt           every word on screen. Edit this for late copy changes.
project.json       everything else that changes: files, runs, levels, LED frames,
                   shot list, colors, red wash
data/              lab data, timewarp, stand-in picture, sensor target track
fonts/             Inter (free license, in the same folder)


SET UP
Python 3.11 or later with numpy, scipy, pillow and opencv, and ffmpeg 5.1 or
later. Open a terminal in this folder. Nothing to install in After Effects.


THE GRAPHICS-ONLY FILE FOR THE REAL PICTURES (Curtis)
  python make_graphics.py overlay
Writes out/overlay.mov: ProRes 4444, straight alpha, 2010 frames, 1920x1080,
29.97, start 01:00:00;00, Rec.709. Lay it over v07 from the first frame, normal
blend. In the import settings choose straight (unmatted) alpha.
  - Put the logo on a track ABOVE the graphics. No panel or type enters the logo
    box, but the red alarm wash covers the whole picture, box included.
  - The sensor line follows data/target_track.csv, measured from the stand-in.
    It does not need the real pictures.
  - On the booth TV turn overscan off ("Just Scan", "Screen Fit", "1:1"). The
    readout type starts 36 px from the left edge.


OTHER COMMANDS
  python make_graphics.py still 400     one frame as a PNG, to check a change
  python make_graphics.py preview       H.264 over the stand-in picture
  python make_graphics.py readings      CSV of what the screen shows
  add  --from 1410 --to 1769            for part of the video (preview, overlay)
Every command first checks our peaks against the lab's table and stops if they
do not match.


A NEW TEST (MAY)
1. Put the new DAQ files, timewarp CSV and stand-in picture in data/.
2. In project.json update, in this order:
     proxy, timewarp, frames
     runs     DAQ file, level, start of floor motion (report run log), and the
              lab_* numbers from the report's results table. Keep one run marked
              "bolted" and one "quietdeck".
     clips    camera rate and LED frames (lab camera log)
     shots    first and last record frame, camera, which side is east, and
              slider_zero_x (picture x of the rack center when the platform is
              centered)
     slider_range_in   if travel goes past 6 in. Use an even number.
3. python make_graphics.py track        finds the target in the new stand-in
4. Update copy.txt: the test date, and anything else. The numbers in {braces}
   fill themselves in.
5. python make_graphics.py readings, then preview. Watch it once for anything
   touching the rack: the panel, clock and label positions are set for the v07
   framing (layouts A, B and C in make_graphics.py).


HOW THE NUMBERS ARE MADE
Processing   Lab report section 6: zero on 3.5 to 5.5 s, 30 Hz low-pass, 4th
             order, forward and backward.
Clock        Camera frame -> LED flash -> DAQ time -> minus the lab's start of
             floor motion. "240" is 239.76 and "120" is 119.88 frames a second.
Travel       SP1 + SP2, plus to the east. SP1 is wired from the east wall and
             SP2 from the west wall, so adding them takes the table's own motion
             out.
PEAK         Highest rack top value since the floor started moving, from every
             DAQ sample, not just the frames on screen.
Alarm        Rack top over 1.0 g before rounding. A frame can read 1.00 and be
             in alarm (two frames in shot 7).
Speed tag    8x, 4x, 2x or REAL TIME, whichever is nearest. Steady stretches are
             exact. The ramps last about half a second.


FLASHING RED
In real time the bolted rack passes 1.0 g up to six times a second. Full-screen
red flashing faster than three times a second can trigger seizures. So the
numbers block switches red exactly with the data, while the wash over the picture
comes up fast and fades over half a second, which holds it up between peaks.
Measured on the finished stand-in video, the area flashing faster than three a
second is about 7% of the screen. The published limits work out to about 10% of
this screen from 12 feet (WCAG) and 25% (broadcast). Do not shorten
fade_out_frames or raise strength in project.json without checking this again.
