**To:** Karen Hart
**Cc:** Patrick Welch
**Subject:** RE: FW: Institutional orders for the March 17 delivery run

Karen,

The March 17 run is ready to load. The folder `run_2026-03-17` holds the job file and 14 manifests, one for each order in the run. The job file has 208 files totaling 186.73 GB. I checked every row against the vault index, and every manifest against the job file, for names, sizes and MD5 values. I had no access to the vault or the loader, so neither the files themselves nor the load has been tested.

**Not in the run**
- **SO-26-0298 (Grays Harbor) and SO-26-0306 (Deschutes Rim):** held, as Kenneth asked.
- **SO-26-0303 (Blue Heron Hospice):** Released, but it has only streaming and DVD lines, so it gets no files and no manifest.
- **Streaming and DVD lines on 0288, 0296 and 0305:** left off those manifests for the same reason.

**Order-specific instructions applied**
- **SO-26-0299 (Olympic Crest):** the notice goes to ereserves@olympiccrest.edu.
- **SO-26-0297 (Willamette Crossing):** VTT captions on all three titles, per the order note.
- **SO-26-0307 (Bitterroot):** files go now; the term runs July 1, 2026 to June 30, 2029.

**Renewals**

| Order | Title | New term | Files |
|---|---|---|---|
| 0288 Tolmie | AQ-1019 | 3/28/2026 – 3/27/2029 | Full set, new v2 |
| 0288 Tolmie | AQ-1160 | 3/28/2026 – 3/27/2029 | None, already held |
| 0293 Port Gardner | AQ-1133 | 3/17/2026 – 3/16/2029 | None, already held |
| 0296 Harbor Point | AQ-1107 | 3/25/2026 – 3/24/2027 | None, already held |
| 0300 Palouse Ridge | AQ-1204 | 4/4/2026 – 4/3/2029 | Full set, new v2 |
| 0302 Kootenai Valley | AQ-1042 | 4/2/2026 – 4/1/2029 | None, already held |

**What customers may ask about**
- **SO-26-0304 (Columbia Gorge):** 54.10 GB, over the 25 GB link limit, so it goes as three packages (A, B and C).
- **SO-26-0291 (Skagit Flats):** AQ-1133 goes at 720p because the 1080p file exceeds their 4 GB limit.
- **SO-26-0300 (Palouse Ridge):** AQ-0512 has SRT captions only, although their profile asks for VTT. The manifest says so.

**One naming choice to confirm**
DD-04 does not say how to name an audio-described file when the feature goes at 2160p. On SO-26-0297 I used the file's actual resolution, for example `AQ-1341_1080p_AD.mp4`. If you prefer the feature's 2160p name, three job file rows and that manifest need to change before 7:00 AM.

Digital Fulfillment
