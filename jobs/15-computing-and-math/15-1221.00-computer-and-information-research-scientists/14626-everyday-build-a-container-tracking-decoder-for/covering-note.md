Bonnie,

The decoder, the July 8 visit log and the write-up are done. The decoder clears the bar, and the write-up tells Alan to change the dashboard.

**The 12 runs**

| | Bar | Decoder | Current rule |
|---|---|---|---|
| Windows in the right zone | at least 90% | 97.8% | 81.6% |
| Worst out-of-cooler error | within 3 min | 0.63 min | 13.08 min |
| Zone changes (true count 108) | none set | 108 | 406 |

The fit uses only the survey and site config. I scored the decoder on the runs once and changed no decoding setting afterwards.

**July 8:** four of the 17 containers went over their limit. The current rule would have flagged 12: these four plus eight false alarms.

| ULD | Minutes out | Limit |
|---|---|---|
| RAP10215K7 (the re-tagged one) | 96.00 | 60 |
| RKN10427K7 | 94.50 | 60 |
| RKN10328K7 | 142.75 | 120 |
| RAP10290K7 | 111.00 | 90 |

None of the 17 results is close: every container is at least 13 minutes from its limit. Nobody rode along that night, so I checked the log against the manifest. All 34 arrivals and departures are on the side of the building the manifest lists.

**Before you forward it**
- **Live screen:** this is an overnight batch, so it doesn't fix the live screen. Until a live version exists, nobody should read a container's clock from that screen.
- **Gateway restarts:** Hector's team must give the program each night's restarts. I blanked the cooler gateway in the runs as a test. Undeclared, two runs missed the clock by 4.7 and 8.4 minutes; declared, all 12 passed. The program warns when a gateway looks off, but don't rely on that alone.
- **Easier test conditions:** the runs were short, in daytime, with no missing rows. I'd expect results a little below 97.8% in regular use. Single aisle visits are the least reliable part of the log.
- **Memo header:** it is dated July 15 and shows Keoni as the sender. Change either if that's wrong.

Files are in output/:
- b4_tag_decoder.py
- visit_log_2026-07-08.csv
- B4_decoder_writeup.docx
