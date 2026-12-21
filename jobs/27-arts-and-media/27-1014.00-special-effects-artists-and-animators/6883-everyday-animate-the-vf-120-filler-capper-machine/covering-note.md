Lorraine,

The VF-120 loop, the data sheet still and the working files are ready.

- **Loop:** 24 seconds, four cycles at half speed, 1920 x 1080 at 30 fps, no sound, 5 MB. Every station works in every cycle, with one approved callout per cycle. The last frame runs straight into the first.
- **Still:** taken at 220 degrees and rendered fresh at 3840 x 2160. Both nozzles are filling and the chuck is turning.
- **Working files:** start with `README.txt`.

The motion is calculated directly from Hassan's chart (Rev D) and the front elevation (Rev C). I measured the carriers, nozzles, cap head, chuck and liquid levels in the finished video, and they follow the chart. The chart, elevation and bottle drawing agree with each other.

**Choices I made that you may notice**
- **Beam and conveyor bed:** both are cropped to thin strips. I also cut the beam off just past the S6 chuck, so the callouts sit on clear background. On the real machine it continues over S7.
- **Caps:** they have 12 grooves instead of 60. At 60, the turning cap would flicker on video and could seem to spin backward.
- **Chuck grip pads:** I drew these bolder than on the elevation, so the clockwise turn is easy to see.
- **Still framing:** the machine is centered in the still. In the loop it sits left of center to leave room for the callouts.
- **Type:** it is set in Liberation Sans, the Arial-metric substitute the style guide allows.

**For Tuan**
- The project is a set of Python scripts, not an After Effects file. He swaps in the 240 mL drawing and timing chart, edits one settings file and re-renders. A built-in check flags mismatches between them.
- I tried this with a made-up larger bottle. It rendered, and the check caught the mismatched numbers.
- If he prefers to animate by hand, the ZIP also has a layered SVG and a table of every part's position at every frame.
- The 240 mL version will need newly approved callout text, because the current wording quotes 120 mL figures.

Before June 10, please have Hassan watch the loop once beside the running machine. I could only check it against his chart.

Files are in output/:
- VF120_cycle_1080p30_v01.mp4
- VF120_cycle_still_v01.png
- VF120_cycle_working_v01.zip
