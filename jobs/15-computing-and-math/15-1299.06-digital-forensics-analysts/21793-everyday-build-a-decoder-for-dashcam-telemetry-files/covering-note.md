Ama,

The decoder, the format sheet and both truck clips are done. Road-run GPS matches the player's export on all 180 rows, within the player's rounding. The bench positions read 1 g on the right axis and sign. I ran it on Python 3.11 under Linux, not on the bench PC, so run it there once before relying on it.

**Crash clip (20260917_064731_F)**

The clip did not close normally. Everything outside these two stretches passed its checksum:

| Where | Length | What's missing |
|---|---|---|
| Offset 15864 | 581 bytes | 80 accelerometer samples (42.000 to 43.580 s) and one GPS row |
| Offset 55314 to end of file | 46 bytes | Everything after 146.980 s; a full clip runs 180 s |

The first stretch is exactly the size of those missing records, so there is no room in it for a lost event. The impact event is at 128.460 s, well clear of both. The clip before the crash is complete.

**For Sharon, before she starts**
- **Forward axis at its limit:** X sits at −4 g, the sensor's limit on the HIGH setting, for five samples from 128.480 to 128.560 s. Those rows have `clipped` = 1, and the true values could be larger.
- **Event value:** the impact event's 3775 is thousandths of a g at the sample that set off the trigger. It is not the peak.
- **GPS timing:** on the road run, GPS speed trails the accelerometer by about 0.2 s. That is an estimate from one run, and the decoder does not correct it.
- **Bias:** the bench bias figures in the format sheet are for Carol's camera. The truck camera's bias has not been measured.

**For the next two cameras**
- **Firmware:** I have only seen 2.14. The tool decodes other versions but flags them in the log, so check that output before using it.
- **Destroyed header:** the G-sensor range is lost with it, so the tool leaves acceleration out. I added one option for that case, `--range 4` or `--range 8`, set from the camera's menu.
- **Unidentified record:** the camera writes one 8-byte record a minute that I could not identify. Those are in the unknown files, untouched.

I named the events `save_button`, `impact` and `power_loss`, since the tool sheet doesn't set names. Check that Sharon's workbook accepts them. "Prepared by" and the date on the format sheet are blank for you to fill in.

Files are in output/:
- fx20_decode.py
- FX20_format_sheet.docx
- 26-118_decoded/ (six files per clip)
