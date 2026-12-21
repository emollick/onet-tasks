Betty,

The River Minute graphics for 641 are done: the finished segment and the project Mason will need for 642.

**The video**
- It is 1920 x 1080, 29.97p, H.264, with exactly 1,800 frames and no audio. The first frame is at 00:00:00:00. It also carries a small non-drop timecode track, which is not audio.
- I checked it frame by frame. Every number reads its final value on its cue or no more than two frames early, and all type stays inside title safe.
- I recalculated Jerry's figures from his sheets, and they all match the Cues sheet.

**Jerry's three points**
- **Gauge:** Zero is a labeled line across the middle of the chart. There is no fill and no river bottom, and the scale runs well below the record low.
- **Rate:** The scale is labeled "percent of tariff." The increase reads "+125 points" and is never shown as a percent.
- **Bushel cost:** It reads "About 98¢ a bushel," with "on soybeans" right under it.

**Choices I made that you may want to look at**
- In the rate scene, the three bar labels are up from the start. The bars and numbers land on cue, so the chart isn't blank while Jerry sets it up.
- In the tow scene, normal is on the left and now is on the right. Both barges sit at the same water level, so you can see the lighter one riding higher.
- "ft" and "tons" are set smaller than the numbers in the recap, so all three figures fit on one line at 160 pixels.

**For Mason**
- Everything he changes is in one workbook. I added a Show sheet to Jerry's file for the show number, week, scene times and headers; Jerry's own sheets are unchanged. For 642, Mason copies that sheet into Jerry's new file.
- A check command lists every figure and cue before he renders, and flags anything that doesn't agree. `README.txt` has the steps.
- I tested it with made-up 642 figures, including a falling rate and a rising river, and the charts rescaled.
- He needs Python on his computer, plus one install command that uses the internet. I have only run it on Linux, so he should try it before Wednesday.

Files are in output/:
- river_minute_641.mp4
- river_minute_641_project.zip
