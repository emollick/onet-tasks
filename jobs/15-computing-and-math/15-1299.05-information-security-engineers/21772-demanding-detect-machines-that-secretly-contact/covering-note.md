Kelly,

beaconwatch.zip is ready. The detection tool works, and what it found means you should open an incident today rather than wait for the insurer's call on the 24th.

The replay raised seven alerts in fourteen mornings, never more than three in one morning. All seven were active in the last logs that show each machine, March 13 for the Finance laptop and March 15 for the rest.

| Machine | What it looks like |
|---|---|
| DUT-LBL-01, the carton label server, and DUT-PKG-04, a packaging PC | Intruder. The same program appears to be on both. |
| LT-FIN-0412, Aisha Park's laptop | Intruder, with 13 uploads so far |
| PW-OFC-01, the purser's PC on Point Wilson | Intruder, passing data through name lookups |
| SEA-BADGE-01, the HQ door server | Probably an intruder. Albert Spencer can rule out the door supplier. |
| KOD-QA-02, a Kodiak lab PC | Someone else's ScreenConnect remote-control link. I can't tell whose. |
| DUT-REF-02, the compressor room PC | Probably the Telegram alarm job whose approval ended February 28 |

The label server, packaging PC and compressor PC are in the plant where you and Angela are now. I have blocked nothing and touched no machine. The note says what I'd isolate first, and asks Ruth to leave these tickets alone until you say who is handling them.

- **24-hour requirement:** the tool doesn't meet it. Of the four alerts that began during the replay, only the Finance laptop was caught within a day. Sensors send their logs once a day, and Point Wilson held its uploads for five days.
- **Before it goes live:** set the two folder paths in `settings.json`, which are placeholders. Then run the tests on the collector, because I had no Python 3.10 here and tested on 3.11 to 3.13.
- **Noise:** expect more alerts live than in the replay, because I set the thresholds and exceptions knowing this fortnight's traffic.

Questions for you:
1. Are Dropbox on LT-MKT-0391, Slack on LT-ENG-0430 and Spotify on LT-SAL-0416 allowed? Nobody has approved them. I held them back on my own judgement; otherwise there would have been ten alerts.
2. Will you have Pedro make the allowlist changes in the note? The firewall uses the same file, so those lines exempt this traffic there too. I haven't edited it.

Everything is in `output/beaconwatch.zip`: the note (`beacon_detection_note.docx`), the three CSV files, and the tool with its README.
