# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## door1\_as\_built.pdf

[Open the file](inputs/door1_as_built.pdf) · PDF, 3 KB

```
DOOR 1  READER AS-BUILT
Sherman Creek Crate Rental, Ninth Ave at W 207th St, New York, NY    Drawn NJ 1/30/26    Rev B 2/26/26 (staging lane moved)    Not to scale
WAREHOUSE FLOOR
DOCK / STREET
Ant 1 (low)
Ant 2 (high)
Ant 3 (low)
Ant 4 (high)
BEAM 1 (gpi 1)
BEAM 2 (gpi 2)
10 in
dolly + nest
27 in long
STAGING LANE
(loads waiting to go)
7 ft
TRUCK AT DOCK PLATE
6 ft to tailgate
READER AND ANTENNAS
NOTES
Reader
4-port fixed UHF, US band 902-928 MHz
Transmit setting
31.0 dBm at the reader port, all 4 ports
Antennas
4 x circular panel, 9 dBic (6 dBi linear)
Cable
25 ft LMR-400 each, 1.0 dB loss with connectors
Antenna mounting
low 2 ft 6 in, high 5 ft 6 in to center
Beams
retroreflective, 14 in above floor, state 1 = blocked
Reader on
from first beam blocked until both clear for 10 s
Clock
UTC, set over network
Tags
one per crate, short side under the handle, encoded GRAI-96
1. One lane. One dolly through at a time.
2. Crates travel empty and nested, up to 10 on a dolly, one size per dolly.
3. Dollies are not tagged. Each order goes out and comes back with its
    empty dollies stacked as the last trip.
4. Person walking alone also breaks both beams.
5. Crate tag text is type-serial, e.g. 10-00417. 10 = standard, 20 = large.
6. Export button gives one file per week, rows in the order the reader
    sent them.
```

## door1\_events\_2026-W10.csv

[Open the file](inputs/door1_events_2026-W10.csv) · CSV table, 226 KB

| seq | reader\_time | event | antenna | epc | tid | peak\_rssi\_cdbm | gpi | gpi\_state |
|---|---|---|---|---|---|---|---|---|
| 418231 | 2026-03-02T11:02:03.000Z | gpi |   |   |   |   | 1 | 1 |
| 418232 | 2026-03-02T11:02:03.223Z | gpi |   |   |   |   | 2 | 1 |
| 418233 | 2026-03-02T11:02:03.322Z | gpi |   |   |   |   | 1 | 0 |
| 418234 | 2026-03-02T11:02:03.546Z | gpi |   |   |   |   | 2 | 0 |
| 418235 | 2026-03-02T11:15:35.000Z | gpi |   |   |   |   | 1 | 1 |
| 418236 | 2026-03-02T11:15:35.221Z | gpi |   |   |   |   | 2 | 1 |
| 418237 | 2026-03-02T11:15:35.442Z | gpi |   |   |   |   | 1 | 0 |
| 418238 | 2026-03-02T11:15:35.663Z | gpi |   |   |   |   | 2 | 0 |
| 418239 | 2026-03-02T11:30:11.000Z | gpi |   |   |   |   | 2 | 1 |
| 418240 | 2026-03-02T11:30:11.175Z | gpi |   |   |   |   | 1 | 1 |
| 418241 | 2026-03-02T11:30:11.471Z | gpi |   |   |   |   | 2 | 0 |
| 418242 | 2026-03-02T11:30:11.647Z | gpi |   |   |   |   | 1 | 0 |
| 418243 | 2026-03-02T11:50:32.000Z | gpi |   |   |   |   | 2 | 1 |
| 418244 | 2026-03-02T11:50:32.167Z | gpi |   |   |   |   | 1 | 1 |
| 418245 | 2026-03-02T11:50:32.491Z | gpi |   |   |   |   | 2 | 0 |
| 418246 | 2026-03-02T11:50:32.659Z | gpi |   |   |   |   | 1 | 0 |
| 418247 | 2026-03-02T12:22:19.615Z | gpi |   |   |   |   | 1 | 1 |
| 418248 | 2026-03-02T12:22:19.714Z | tag | 4 | 33083342AAF10280000004BE | E28011912000005A1C08E510 | -5257 |   |   |
| 418249 | 2026-03-02T12:22:19.919Z | tag | 4 | 33083342AAF102800000005C | E28011912000005A1C00CB09 | -5353 |   |   |
| 418250 | 2026-03-02T12:22:19.940Z | tag | 2 | 33083342AAF10280000001C1 | E28011912000005A1C035734 | -5364 |   |   |
| 418251 | 2026-03-02T12:22:19.958Z | gpi |   |   |   |   | 2 | 1 |
| 418252 | 2026-03-02T12:22:20.112Z | tag | 1 | 33083342AAF1028000000210 | E28011912000005A1C03DA00 | -5419 |   |   |
| 418253 | 2026-03-02T12:22:20.142Z | tag | 2 | 33083342AAF102800000007C | E28011912000005A1C010382 | -5234 |   |   |
| 418254 | 2026-03-02T12:22:20.221Z | tag | 3 | 33083342AAF10280000001C1 | E28011912000005A1C035734 | -4406 |   |   |
| 418255 | 2026-03-02T12:22:20.353Z | tag | 2 | 33083342AAF1028000000230 | E28011912000005A1C040C7E | -4931 |   |   |
| 418256 | 2026-03-02T12:22:20.372Z | tag | 1 | 33083342AAF10280000001AC | E28011912000005A1C033320 | -5252 |   |   |
| 418257 | 2026-03-02T12:22:20.577Z | tag | 1 | 33083342AAF10280000001C5 | E28011912000005A1C035C50 | -5102 |   |   |
| 418258 | 2026-03-02T12:22:20.601Z | tag | 2 | 33083342AAF10280000003DA | E28011912000005A1C0712B7 | -4719 |   |   |
| 418259 | 2026-03-02T12:22:21.331Z | gpi |   |   |   |   | 1 | 0 |
| 418260 | 2026-03-02T12:22:21.674Z | gpi |   |   |   |   | 2 | 0 |
| 418261 | 2026-03-02T12:22:33.584Z | gpi |   |   |   |   | 2 | 1 |
| 418262 | 2026-03-02T12:22:33.817Z | gpi |   |   |   |   | 1 | 1 |
| 418263 | 2026-03-02T12:22:33.965Z | gpi |   |   |   |   | 2 | 0 |
| 418264 | 2026-03-02T12:22:34.198Z | gpi |   |   |   |   | 1 | 0 |
| 418265 | 2026-03-02T12:22:50.742Z | gpi |   |   |   |   | 1 | 1 |
| 418266 | 2026-03-02T12:22:50.846Z | tag | 1 | 33083342AAF10280000001F9 | E28011912000005A1C03B69A | -4805 |   |   |
| 418267 | 2026-03-02T12:22:51.034Z | tag | 1 | 33083342AAF10280000002DD | E28011912000005A1C055175 | -5216 |   |   |
| 418268 | 2026-03-02T12:22:51.068Z | tag | 1 | 33083342AAF10280000000F0 | E28011912000005A1C01CF41 | -5793 |   |   |
| 418269 | 2026-03-02T12:22:51.079Z | gpi |   |   |   |   | 2 | 1 |
| 418270 | 2026-03-02T12:22:51.260Z | tag | 1 | 33083342AAF10280000003BD | E28011912000005A1C06E2FA | -5260 |   |   |
| 418271 | 2026-03-02T12:22:51.400Z | tag | 2 | 33083342AAF102800000030A | E28011912000005A1C059E96 | -6025 |   |   |
| 418272 | 2026-03-02T12:22:51.413Z | tag | 3 | 33083342AAF1028000000102 | E28011912000005A1C01ECA8 | -5965 |   |   |
| 418273 | 2026-03-02T12:22:51.461Z | tag | 1 | 33083342AAF10280000002B0 | E28011912000005A1C04F721 | -5350 |   |   |
| 418274 | 2026-03-02T12:22:51.554Z | tag | 3 | 33083342AAF10280000001FF | E28011912000005A1C03C255 | -5541 |   |   |
| 418275 | 2026-03-02T12:22:51.559Z | tag | 2 | 33083342AAF10280000000F0 |   | -5742 |   |   |
| 418276 | 2026-03-02T12:22:51.699Z | tag | 1 | 33083342AAF102800000033C | E28011912000005A1C05F337 | -5389 |   |   |
| 418277 | 2026-03-02T12:22:51.773Z | gpi |   |   |   |   | 1 | 0 |
| 418278 | 2026-03-02T12:22:51.791Z | gpi |   |   |   |   | 1 | 1 |
| 418279 | 2026-03-02T12:22:52.091Z | tag | 2 | 33083342AAF10280000003F1 | E28011912000005A1C073908 | -4981 |   |   |
| 418280 | 2026-03-02T12:22:52.302Z | tag | 4 | 33083342AAF10280000004BE | E28011912000005A1C08E510 | -7099 |   |   |
| 418281 | 2026-03-02T12:22:52.790Z | gpi |   |   |   |   | 1 | 0 |
| 418282 | 2026-03-02T12:22:53.128Z | gpi |   |   |   |   | 2 | 0 |
| 418283 | 2026-03-02T12:22:53.318Z | tag | 1 | 33083342AAF10280000003D1 | E28011912000005A1C0706B1 | -7426 |   |   |
| 418284 | 2026-03-02T12:22:56.073Z | tag | 2 | 33083342AAF10280000000FA |   | -7001 |   |   |
| 418285 | 2026-03-02T12:22:58.570Z | tag | 2 | 33083342AAF102800000006A | E28011912000005A1C00E212 | -7074 |   |   |
| 418286 | 2026-03-02T12:23:00.661Z | tag | 2 | 33083342AAF10280000000BA | E28011912000005A1C017238 | -7213 |   |   |
| 418287 | 2026-03-02T12:23:07.987Z | gpi |   |   |   |   | 2 | 1 |
| 418288 | 2026-03-02T12:23:08.163Z | gpi |   |   |   |   | 1 | 1 |
| 418289 | 2026-03-02T12:23:08.451Z | gpi |   |   |   |   | 2 | 0 |

… (3,147 more rows in the original file)

## door1\_events\_2026-W11.csv

[Open the file](inputs/door1_events_2026-W11.csv) · CSV table, 253 KB

| seq | reader\_time | event | antenna | epc | tid | peak\_rssi\_cdbm | gpi | gpi\_state |
|---|---|---|---|---|---|---|---|---|
| 421437 | 2026-03-09T10:58:05.000Z | gpi |   |   |   |   | 2 | 1 |
| 421438 | 2026-03-09T10:58:05.186Z | gpi |   |   |   |   | 1 | 1 |
| 421439 | 2026-03-09T10:58:05.482Z | gpi |   |   |   |   | 2 | 0 |
| 421440 | 2026-03-09T10:58:05.668Z | gpi |   |   |   |   | 1 | 0 |
| 421441 | 2026-03-09T11:26:47.968Z | gpi |   |   |   |   | 1 | 1 |
| 421442 | 2026-03-09T11:26:48.043Z | tag | 2 | 33083342AAF1028000000121 |   | -4962 |   |   |
| 421443 | 2026-03-09T11:26:48.335Z | tag | 2 | 33083342AAF10280000002EB | E28011912000005A1C056666 | -4569 |   |   |
| 421444 | 2026-03-09T11:26:48.361Z | gpi |   |   |   |   | 2 | 1 |
| 421445 | 2026-03-09T11:26:48.644Z | tag | 1 | 33083342AAF102800000048E | E28011912000005A1C088358 | -4954 |   |   |
| 421446 | 2026-03-09T11:26:48.700Z | tag | 2 | 33083342AAF10280000001CA | E28011912000005A1C03662B | -7018 |   |   |
| 421447 | 2026-03-09T11:26:48.757Z | tag | 1 | 33083342AAF1028000000018 | E28011912000005A1C004C37 | -4898 |   |   |
| 421448 | 2026-03-09T11:26:49.045Z | tag | 2 | 33083342AAF10280000000A1 | E28011912000005A1C01474C | -5377 |   |   |
| 421449 | 2026-03-09T11:26:49.071Z | tag | 4 | 33083342AAF10280000000F1 | E28011912000005A1C01D011 | -5603 |   |   |
| 421450 | 2026-03-09T11:26:49.074Z | tag | 4 | 33083342AAF1028000000108 | E28011912000005A1C01F638 | -5369 |   |   |
| 421451 | 2026-03-09T11:26:49.100Z | tag | 1 | 33083342AAF102800000025A | E28011912000005A1C0462A7 | -5386 |   |   |
| 421452 | 2026-03-09T11:26:49.282Z | tag | 1 | 33083342AAF10280000003ED | E28011912000005A1C0731C8 | -5490 |   |   |
| 421453 | 2026-03-09T11:26:49.344Z | tag | 2 | 33083342AAF102800000023C | E28011912000005A1C0424E6 | -5237 |   |   |
| 421454 | 2026-03-09T11:26:49.401Z | tag | 4 | 33083342AAF10280000000A1 | E28011912000005A1C01474C | -5101 |   |   |
| 421455 | 2026-03-09T11:26:50.194Z | gpi |   |   |   |   | 1 | 0 |
| 421456 | 2026-03-09T11:26:50.588Z | gpi |   |   |   |   | 2 | 0 |
| 421457 | 2026-03-09T11:26:52.382Z | tag | 1 | 33083342AAF10280000001FC | E28011912000005A1C03BD12 | -6933 |   |   |
| 421458 | 2026-03-09T11:26:53.308Z | tag | 2 | 33083342AAF10280000001E2 | E28011912000005A1C039288 | -6954 |   |   |
| 421459 | 2026-03-09T11:26:55.538Z | tag | 1 | 33083342AAF1028000000035 | E28011912000005A1C008038 | -7017 |   |   |
| 421460 | 2026-03-09T11:27:04.989Z | gpi |   |   |   |   | 2 | 1 |
| 421461 | 2026-03-09T11:27:05.146Z | gpi |   |   |   |   | 1 | 1 |
| 421462 | 2026-03-09T11:27:05.319Z | gpi |   |   |   |   | 2 | 0 |
| 421463 | 2026-03-09T11:27:05.476Z | gpi |   |   |   |   | 1 | 0 |
| 421464 | 2026-03-09T11:27:10.735Z | tag | 2 | 33083342AAF10280000000CB | E28011912000005A1C019110 | -6875 |   |   |
| 421465 | 2026-03-09T11:27:13.026Z | tag | 2 | 33083342AAF102800000029E | E28011912000005A1C04D9BD | -6869 |   |   |
| 421466 | 2026-03-09T11:27:14.996Z | tag | 1 | 33083342AAF10280000004AE | E28011912000005A1C08CC31 | -7204 |   |   |
| 421467 | 2026-03-09T11:27:25.153Z | gpi |   |   |   |   | 1 | 1 |
| 421468 | 2026-03-09T11:27:25.305Z | tag | 2 | 33083342AAF102800000024E | E28011912000005A1C044354 | -4866 |   |   |
| 421469 | 2026-03-09T11:27:25.427Z | tag | 1 | 33083342AAF10280000004AE | E28011912000005A1C08CC31 | -5470 |   |   |
| 421470 | 2026-03-09T11:27:25.546Z | tag | 2 | 33083342AAF1028000000198 | E28011912000005A1C030BC5 | -5470 |   |   |
| 421471 | 2026-03-09T11:27:25.550Z | gpi |   |   |   |   | 2 | 1 |
| 421472 | 2026-03-09T11:27:25.578Z | tag | 1 | 33083342AAF102800000042E | E28011912000005A1C07B66A | -5168 |   |   |
| 421473 | 2026-03-09T11:27:25.617Z | tag | 1 | 33083342AAF102800000022E | E28011912000005A1C040B50 | -4737 |   |   |
| 421474 | 2026-03-09T11:27:25.648Z | tag | 4 | 33083342AAF1028000000146 | E28011912000005A1C026C99 | -4865 |   |   |
| 421475 | 2026-03-09T11:27:25.675Z | tag | 3 | 33083342AAF102800000024E |   | -5441 |   |   |
| 421476 | 2026-03-09T11:27:25.846Z | tag | 2 | 33083342AAF10280000004AE | E28011912000005A1C08CC31 | -5508 |   |   |
| 421477 | 2026-03-09T11:27:26.008Z | tag | 4 | 33083342AAF1028000000146 | E28011912000005A1C026C99 | -5556 |   |   |
| 421478 | 2026-03-09T11:27:26.011Z | tag | 1 | 33083342AAF10280000001CA | E28011912000005A1C03662B | -4988 |   |   |
| 421479 | 2026-03-09T11:27:26.018Z | tag | 2 | 33083342AAF102800000022E | E28011912000005A1C040B50 | -5410 |   |   |
| 421480 | 2026-03-09T11:27:26.104Z | tag | 1 | 33083342AAF102800000044C | E28011912000005A1C07F269 | -5167 |   |   |
| 421481 | 2026-03-09T11:27:26.180Z | tag | 1 | 33083342AAF1028000000146 | E28011912000005A1C026C99 | -5604 |   |   |
| 421482 | 2026-03-09T11:27:26.214Z | tag | 1 | 33083342AAF10280000004AE | E28011912000005A1C08CC31 | -5157 |   |   |
| 421483 | 2026-03-09T11:27:26.282Z | tag | 2 | 33083342AAF1028000000057 | E28011912000005A1C00C0F9 | -5113 |   |   |
| 421484 | 2026-03-09T11:27:26.296Z | tag | 4 | 33083342AAF1028000000457 | E28011912000005A1C081E2D | -5778 |   |   |
| 421485 | 2026-03-09T11:27:26.509Z | tag | 4 | 33083342AAF10280000001CA | E28011912000005A1C03662B | -4865 |   |   |
| 421486 | 2026-03-09T11:27:26.895Z | gpi |   |   |   |   | 1 | 0 |
| 421487 | 2026-03-09T11:27:27.293Z | gpi |   |   |   |   | 2 | 0 |
| 421488 | 2026-03-09T11:27:35.995Z | tag | 2 | 33083342AAF1028000000392 | E28011912000005A1C06939B | -7249 |   |   |
| 421489 | 2026-03-09T11:27:41.358Z | gpi |   |   |   |   | 2 | 1 |
| 421490 | 2026-03-09T11:27:41.505Z | gpi |   |   |   |   | 1 | 1 |
| 421491 | 2026-03-09T11:27:41.720Z | gpi |   |   |   |   | 2 | 0 |
| 421492 | 2026-03-09T11:27:41.867Z | gpi |   |   |   |   | 1 | 0 |
| 421493 | 2026-03-09T11:28:06.954Z | gpi |   |   |   |   | 1 | 1 |
| 421494 | 2026-03-09T11:28:07.211Z | tag | 1 | 33083342AAF102800000044A | E28011912000005A1C07EDFD | -5513 |   |   |
| 421495 | 2026-03-09T11:28:07.212Z | gpi |   |   |   |   | 2 | 1 |

… (3,632 more rows in the original file)

## door1\_events\_2026-W12.csv

[Open the file](inputs/door1_events_2026-W12.csv) · CSV table, 207 KB

| seq | reader\_time | event | antenna | epc | tid | peak\_rssi\_cdbm | gpi | gpi\_state |
|---|---|---|---|---|---|---|---|---|
| 1272 | 2026-03-16T10:31:42.000Z | gpi |   |   |   |   | 2 | 1 |
| 1273 | 2026-03-16T10:31:42.184Z | gpi |   |   |   |   | 1 | 1 |
| 1274 | 2026-03-16T10:31:42.441Z | gpi |   |   |   |   | 2 | 0 |
| 1275 | 2026-03-16T10:31:42.625Z | gpi |   |   |   |   | 1 | 0 |
| 1276 | 2026-03-16T10:47:24.000Z | gpi |   |   |   |   | 2 | 1 |
| 1277 | 2026-03-16T10:47:24.229Z | gpi |   |   |   |   | 1 | 1 |
| 1278 | 2026-03-16T10:47:24.302Z | gpi |   |   |   |   | 2 | 0 |
| 1279 | 2026-03-16T10:47:24.532Z | gpi |   |   |   |   | 1 | 0 |
| 1280 | 2026-03-16T11:26:56.781Z | gpi |   |   |   |   | 1 | 1 |
| 1281 | 2026-03-16T11:26:56.965Z | tag | 1 | 33083342AAF10280000003D3 |   | -5843 |   |   |
| 1282 | 2026-03-16T11:26:57.041Z | tag | 2 | 33083342AAF1028000000036 | E28011912000005A1C00817A | -5401 |   |   |
| 1283 | 2026-03-16T11:26:57.092Z | gpi |   |   |   |   | 2 | 1 |
| 1284 | 2026-03-16T11:26:57.197Z | tag | 1 | 33083342AAF1028000000415 | E28011912000005A1C077EE1 | -5133 |   |   |
| 1285 | 2026-03-16T11:26:57.271Z | tag | 3 | 33083342AAF10280000001C6 | E28011912000005A1C035C88 | -5037 |   |   |
| 1286 | 2026-03-16T11:26:57.400Z | tag | 2 | 33083342AAF10280000001FF | E28011912000005A1C03C255 | -5416 |   |   |
| 1287 | 2026-03-16T11:26:57.504Z | tag | 2 | 33083342AAF1028000000457 | E28011912000005A1C081E2D | -5348 |   |   |
| 1288 | 2026-03-16T11:26:57.642Z | tag | 1 | 33083342AAF102800000004B | E28011912000005A1C00A91C | -5793 |   |   |
| 1289 | 2026-03-16T11:26:57.808Z | tag | 3 | 33083342AAF1028000000033 | E28011912000005A1C007E3B | -5229 |   |   |
| 1290 | 2026-03-16T11:26:57.905Z | tag | 1 | 33083342AAF102800000045E |   | -5028 |   |   |
| 1291 | 2026-03-16T11:26:57.973Z | tag | 1 | 33083342AAF1028000000095 | E28011912000005A1C01336A | -4903 |   |   |
| 1292 | 2026-03-16T11:26:59.027Z | gpi |   |   |   |   | 1 | 0 |
| 1293 | 2026-03-16T11:26:59.338Z | gpi |   |   |   |   | 2 | 0 |
| 1294 | 2026-03-16T11:27:00.728Z | tag | 1 | 33083342AAF10280000002A5 | E28011912000005A1C04E7E1 | -7038 |   |   |
| 1295 | 2026-03-16T11:27:08.081Z | tag | 2 | 33083342AAF1028000000293 | E28011912000005A1C04C89B | -7191 |   |   |
| 1296 | 2026-03-16T11:27:09.973Z | gpi |   |   |   |   | 2 | 1 |
| 1297 | 2026-03-16T11:27:10.144Z | gpi |   |   |   |   | 1 | 1 |
| 1298 | 2026-03-16T11:27:10.397Z | gpi |   |   |   |   | 2 | 0 |
| 1299 | 2026-03-16T11:27:10.568Z | gpi |   |   |   |   | 1 | 0 |
| 1300 | 2026-03-16T11:27:11.352Z | tag | 1 | 33083342AAF10280000002CC | E28011912000005A1C052D03 | -7230 |   |   |
| 1301 | 2026-03-16T11:27:33.882Z | gpi |   |   |   |   | 1 | 1 |
| 1302 | 2026-03-16T11:27:33.941Z | tag | 2 | 33083342AAF1028000000282 | E28011912000005A1C04AB86 | -5563 |   |   |
| 1303 | 2026-03-16T11:27:34.053Z | tag | 2 | 33083342AAF10280000002A5 | E28011912000005A1C04E7E1 | -4954 |   |   |
| 1304 | 2026-03-16T11:27:34.088Z | tag | 3 | 33083342AAF1028000000388 | E28011912000005A1C067CD0 | -6672 |   |   |
| 1305 | 2026-03-16T11:27:34.209Z | gpi |   |   |   |   | 2 | 1 |
| 1306 | 2026-03-16T11:27:34.333Z | tag | 1 | 33083342AAF1028000000317 |   | -5286 |   |   |
| 1307 | 2026-03-16T11:27:34.406Z | tag | 1 | 33083342AAF10280000000F0 | E28011912000005A1C01CF41 | -5450 |   |   |
| 1308 | 2026-03-16T11:27:34.521Z | tag | 3 | 33083342AAF1028000000317 | E28011912000005A1C05B815 | -4863 |   |   |
| 1309 | 2026-03-16T11:27:34.655Z | tag | 3 | 33083342AAF1028000000370 | E28011912000005A1C0651FC | -4969 |   |   |
| 1310 | 2026-03-16T11:27:34.710Z | tag | 4 | 33083342AAF10280000000F0 | E28011912000005A1C01CF41 | -4681 |   |   |
| 1311 | 2026-03-16T11:27:35.195Z | tag | 2 | 33083342AAF10280000000F0 | E28011912000005A1C01CF41 | -5232 |   |   |
| 1312 | 2026-03-16T11:27:35.404Z | tag | 1 | 33083342AAF10280000003C2 |   | -4382 |   |   |
| 1313 | 2026-03-16T11:27:35.452Z | tag | 2 | 33083342AAF10280000000AF | E28011912000005A1C01619A | -5466 |   |   |
| 1314 | 2026-03-16T11:27:35.565Z | tag | 1 | 33083342AAF102800000004F | E28011912000005A1C00B2C2 | -5539 |   |   |
| 1315 | 2026-03-16T11:27:35.606Z | tag | 2 | 33083342AAF10280000001CD | E28011912000005A1C036A13 | -4528 |   |   |
| 1316 | 2026-03-16T11:27:35.892Z | tag | 3 | 33083342AAF10280000000AF | E28011912000005A1C01619A | -4636 |   |   |
| 1317 | 2026-03-16T11:27:36.365Z | gpi |   |   |   |   | 1 | 0 |
| 1318 | 2026-03-16T11:27:36.692Z | gpi |   |   |   |   | 2 | 0 |
| 1319 | 2026-03-16T11:27:38.690Z | tag | 1 | 33083342AAF10280000003A9 |   | -6685 |   |   |
| 1320 | 2026-03-16T11:27:40.620Z | tag | 2 | 33083342AAF10280000000E8 | E28011912000005A1C01C3FC | -6940 |   |   |
| 1321 | 2026-03-16T11:27:45.625Z | tag | 2 | 33083342AAF102800000017E | E28011912000005A1C02D770 | -7283 |   |   |
| 1322 | 2026-03-16T11:27:49.904Z | gpi |   |   |   |   | 2 | 1 |
| 1323 | 2026-03-16T11:27:50.114Z | gpi |   |   |   |   | 1 | 1 |
| 1324 | 2026-03-16T11:27:50.218Z | gpi |   |   |   |   | 2 | 0 |
| 1325 | 2026-03-16T11:27:50.428Z | gpi |   |   |   |   | 1 | 0 |
| 1326 | 2026-03-16T11:27:52.449Z | tag | 1 | 33083342AAF102800000032C | E28011912000005A1C05D435 | -6787 |   |   |
| 1327 | 2026-03-16T11:28:04.610Z | gpi |   |   |   |   | 1 | 1 |
| 1328 | 2026-03-16T11:28:04.910Z | gpi |   |   |   |   | 2 | 1 |
| 1329 | 2026-03-16T11:28:04.922Z | tag | 1 | 33083342AAF102800000022C | E28011912000005A1C0406FF | -5240 |   |   |
| 1330 | 2026-03-16T11:28:05.016Z | tag | 1 | 33083342AAF10280000003B8 | E28011912000005A1C06D845 | -5705 |   |   |

… (3,025 more rows in the original file)

## door1\_profile.json

[Open the file](inputs/door1_profile.json) · JSON data, 2 KB

```
{
  "name": "door1",
  "reader": {
    "hostname": "door1",
    "ports": 4,
    "region": "FCC Part 15.247",
    "firmware": "8.2.1"
  },
  "eventConfig": {
    "common": {
      "hostname": "disabled"
    },
    "tagInventory": {
      "epcHex": "enabled",
      "tidHex": "enabled",
      "antennaPort": "enabled",
      "peakRssiCdbm": "enabled",
      "tagReporting": {
        "reportingIntervalSeconds": 0
      }
    },
    "gpi": {
      "reportTransitions": [
        1,
        2
      ],
      "debounceMs": 0
    }
  },
  "startTriggers": [
    {
      "gpiTransitionEvent": {
        "gpi": 1,
        "transition": "low-to-high"
      }
    },
    {
      "gpiTransitionEvent": {
        "gpi": 2,
        "transition": "low-to-high"
      }
    }
  ],
  "stopTriggers": [
    {
      "gpiIdle": {
        "gpis": [
          1,
          2
        ],
        "state": "low",
        "durationMs": 10000
      }
    }
  ],
  "antennaConfigs": [
    {
      "antennaPort": 1,
      "antennaName": "inside-low",
      "transmitPowerCdbm": 3100,
      "rfMode": 4,
      "inventorySession": 2,
      "inventorySearchMode": "single-target",
      "estimatedTagPopulation": 32,
      "fastId": "enabled",
      "receiveSensitivityDbm": -80
    },
    {
      "antennaPort": 2,
      "antennaName": "inside-high",
      "transmitPowerCdbm": 3100,
      "rfMode": 4,
      "inventorySession": 2,
      "inventorySearchMode": "single-target",
      "estimatedTagPopulation": 32,
      "fastId": "enabled",
      "receiveSensitivityDbm": -80
    },
    {
      "antennaPort": 3,
      "antennaName": "dock-low",
      "transmitPowerCdbm": 3100,
      "rfMode": 4,
      "inventorySession": 2,
      "inventorySearchMode": "single-target",
      "estimatedTagPopulation": 32,
      "fastId": "enabled",
      "receiveSensitivityDbm": -80
    },
    {
      "antennaPort": 4,
      "antennaName": "dock-high",
      "transmitPowerCdbm": 3100,
      "rfMode": 4,
      "inventorySession": 2,
      "inventorySearchMode": "single-target",
      "estimatedTagPopulation": 32,
      "fastId": "enabled",
      "receiveSensitivityDbm": -80
    }
  ]
}
```

## door1\_syslog.txt

[Open the file](inputs/door1_syslog.txt) · text, 10 KB

```
2026-03-02T05:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-02T10:00:11Z door1 ntpd[402]: 0.us.pool.ntp.org reachable, offset -0.0017 s
2026-03-02T10:30:02Z door1 rfd[611]: temp 38C, 4 of 4 antennas connected, vswr ok
2026-03-02T10:31:40Z door1 rfd[611]: profile 'door1' loaded (session=2 search=single-target tx=3100 start=gpi stop=idle 10000ms)
2026-03-02T13:17:01Z door1 clocksave: wrote 1 entry
2026-03-02T14:17:01Z door1 clocksave: wrote 1 entry
2026-03-02T15:17:01Z door1 clocksave: wrote 1 entry
2026-03-02T16:17:01Z door1 clocksave: wrote 1 entry
2026-03-02T20:17:01Z door1 clocksave: wrote 1 entry
2026-03-02T21:17:01Z door1 clocksave: wrote 1 entry
2026-03-02T23:17:01Z door1 clocksave: wrote 1 entry
2026-03-03T05:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-03T10:00:11Z door1 ntpd[402]: 0.us.pool.ntp.org reachable, offset +0.0046 s
2026-03-03T10:30:02Z door1 rfd[611]: temp 37C, 4 of 4 antennas connected, vswr ok
2026-03-03T13:17:01Z door1 clocksave: wrote 1 entry
2026-03-03T20:17:01Z door1 clocksave: wrote 1 entry
2026-03-03T21:17:01Z door1 clocksave: wrote 1 entry
2026-03-03T22:17:01Z door1 clocksave: wrote 1 entry
2026-03-03T23:17:01Z door1 clocksave: wrote 1 entry
2026-03-04T05:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-04T10:00:11Z door1 ntpd[402]: 0.us.pool.ntp.org reachable, offset -0.0015 s
2026-03-04T10:30:02Z door1 rfd[611]: temp 32C, 4 of 4 antennas connected, vswr ok
2026-03-04T12:17:01Z door1 clocksave: wrote 1 entry
2026-03-04T14:17:01Z door1 clocksave: wrote 1 entry
2026-03-04T15:17:01Z door1 clocksave: wrote 1 entry
2026-03-04T16:17:01Z door1 clocksave: wrote 1 entry
2026-03-04T17:17:01Z door1 clocksave: wrote 1 entry
2026-03-04T20:17:01Z door1 clocksave: wrote 1 entry
2026-03-04T22:17:01Z door1 clocksave: wrote 1 entry
2026-03-05T05:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-05T10:00:11Z door1 ntpd[402]: 0.us.pool.ntp.org reachable, offset -0.0013 s
2026-03-05T10:30:02Z door1 rfd[611]: temp 35C, 4 of 4 antennas connected, vswr ok
2026-03-05T11:17:01Z door1 clocksave: wrote 1 entry
2026-03-05T17:17:01Z door1 clocksave: wrote 1 entry
2026-03-05T18:17:01Z door1 clocksave: wrote 1 entry
2026-03-05T22:17:01Z door1 clocksave: wrote 1 entry
2026-03-05T23:17:01Z door1 clocksave: wrote 1 entry
2026-03-06T00:17:01Z door1 clocksave: wrote 1 entry
2026-03-06T05:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-06T10:00:11Z door1 ntpd[402]: 0.us.pool.ntp.org reachable, offset -0.0008 s
2026-03-06T10:30:02Z door1 rfd[611]: temp 31C, 4 of 4 antennas connected, vswr ok
2026-03-06T14:17:01Z door1 clocksave: wrote 1 entry
2026-03-06T19:17:01Z door1 clocksave: wrote 1 entry
2026-03-06T20:17:01Z door1 clocksave: wrote 1 entry
2026-03-06T21:17:01Z door1 clocksave: wrote 1 entry
2026-03-06T23:17:01Z door1 clocksave: wrote 1 entry
2026-03-07T05:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-07T10:00:11Z door1 ntpd[402]: 0.us.pool.ntp.org reachable, offset +0.0061 s
2026-03-07T10:30:02Z door1 rfd[611]: temp 32C, 4 of 4 antennas connected, vswr ok
2026-03-07T11:17:01Z door1 clocksave: wrote 1 entry
2026-03-07T14:17:01Z door1 clocksave: wrote 1 entry
2026-03-07T17:17:01Z door1 clocksave: wrote 1 entry
2026-03-07T20:34:53Z door1 httpd: 192.168.40.22 GET /export/events 200
2026-03-07T22:17:01Z door1 clocksave: wrote 1 entry
2026-03-07T23:17:01Z door1 clocksave: wrote 1 entry
2026-03-08T00:17:01Z door1 clocksave: wrote 1 entry
2026-03-09T04:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-09T09:00:11Z door1 ntpd[402]: 0.us.pool.ntp.org reachable, offset +0.0028 s
2026-03-09T09:30:02Z door1 rfd[611]: temp 37C, 4 of 4 antennas connected, vswr ok
2026-03-09T10:17:01Z door1 clocksave: wrote 1 entry
2026-03-09T11:17:01Z door1 clocksave: wrote 1 entry
2026-03-09T16:17:01Z door1 clocksave: wrote 1 entry
2026-03-09T21:17:01Z door1 clocksave: wrote 1 entry
2026-03-10T04:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-10T09:00:11Z door1 ntpd[402]: 0.us.pool.ntp.org reachable, offset -0.0045 s
2026-03-10T09:30:02Z door1 rfd[611]: temp 38C, 4 of 4 antennas connected, vswr ok
2026-03-10T15:17:01Z door1 clocksave: wrote 1 entry
2026-03-10T17:50:39Z door1 httpd: 192.168.40.22 GET /export/events 200
2026-03-10T21:17:01Z door1 clocksave: wrote 1 entry
2026-03-11T04:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-11T09:00:11Z door1 ntpd[402]: 0.us.pool.ntp.org reachable, offset +0.0079 s
2026-03-11T09:30:02Z door1 rfd[611]: temp 38C, 4 of 4 antennas connected, vswr ok
2026-03-11T17:17:01Z door1 clocksave: wrote 1 entry
2026-03-11T19:17:01Z door1 clocksave: wrote 1 entry
2026-03-11T20:17:01Z door1 clocksave: wrote 1 entry
2026-03-11T23:17:01Z door1 clocksave: wrote 1 entry
2026-03-12T04:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-12T09:00:11Z door1 ntpd[402]: 0.us.pool.ntp.org reachable, offset +0.0058 s
2026-03-12T09:30:02Z door1 rfd[611]: temp 36C, 4 of 4 antennas connected, vswr ok
2026-03-12T13:17:01Z door1 clocksave: wrote 1 entry
2026-03-12T14:17:01Z door1 clocksave: wrote 1 entry
2026-03-12T18:17:01Z door1 clocksave: wrote 1 entry
2026-03-12T18:17:01Z door1 kernel: boot, reason=power-on, no battery clock, time set from clocksave
2026-03-12T18:17:10Z door1 ntpd[398]: started, no servers reachable
2026-03-12T18:17:18Z door1 rfd[602]: 4 of 4 antennas connected, vswr ok
2026-03-12T18:17:19Z door1 rfd[602]: profile 'door1' loaded (session=2 search=single-target tx=3100 start=gpi stop=idle 10000ms)
2026-03-12T18:17:21Z door1 rfd[602]: event stream open, seq reset to 0
2026-03-12T18:27:12Z door1 netd: eth0 link down
2026-03-12T18:28:43Z door1 netd: eth0 link up
2026-03-12T18:40:21Z door1 ntpd[398]: no servers reachable
2026-03-12T19:01:19Z door1 ntpd[398]: 1.us.pool.ntp.org reachable, time stepped +1927.636 s
2026-03-12T19:33:27Z door1 ntpd[398]: synchronised, stratum 3
2026-03-12T21:17:01Z door1 clocksave: wrote 1 entry
2026-03-13T04:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-13T09:00:11Z door1 ntpd[398]: 0.us.pool.ntp.org reachable, offset +0.0054 s
2026-03-13T09:30:02Z door1 rfd[602]: temp 33C, 4 of 4 antennas connected, vswr ok
2026-03-13T10:17:01Z door1 clocksave: wrote 1 entry
2026-03-13T13:17:01Z door1 clocksave: wrote 1 entry
2026-03-13T14:17:01Z door1 clocksave: wrote 1 entry
2026-03-13T22:17:01Z door1 clocksave: wrote 1 entry
2026-03-14T04:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-14T09:00:11Z door1 ntpd[398]: 0.us.pool.ntp.org reachable, offset +0.0048 s
2026-03-14T09:30:02Z door1 rfd[602]: temp 33C, 4 of 4 antennas connected, vswr ok
2026-03-14T14:17:01Z door1 clocksave: wrote 1 entry
2026-03-14T16:17:01Z door1 clocksave: wrote 1 entry
2026-03-14T18:17:01Z door1 clocksave: wrote 1 entry
2026-03-14T20:17:01Z door1 clocksave: wrote 1 entry
2026-03-14T22:17:01Z door1 clocksave: wrote 1 entry
2026-03-14T22:21:54Z door1 httpd: 192.168.40.22 GET /export/events 200
2026-03-16T04:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-16T09:00:11Z door1 ntpd[398]: 0.us.pool.ntp.org reachable, offset +0.0017 s
2026-03-16T09:30:02Z door1 rfd[602]: temp 35C, 4 of 4 antennas connected, vswr ok
2026-03-16T12:17:01Z door1 clocksave: wrote 1 entry
2026-03-16T16:17:01Z door1 clocksave: wrote 1 entry
2026-03-16T17:17:01Z door1 clocksave: wrote 1 entry
2026-03-16T18:17:01Z door1 clocksave: wrote 1 entry
2026-03-16T19:17:01Z door1 clocksave: wrote 1 entry
2026-03-16T19:29:34Z door1 httpd: 192.168.40.22 GET /export/events 200
2026-03-16T20:17:01Z door1 clocksave: wrote 1 entry
2026-03-17T04:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-17T09:00:11Z door1 ntpd[398]: 0.us.pool.ntp.org reachable, offset +0.0078 s
2026-03-17T09:30:02Z door1 rfd[602]: temp 31C, 4 of 4 antennas connected, vswr ok
2026-03-17T14:17:01Z door1 clocksave: wrote 1 entry
2026-03-17T15:17:01Z door1 clocksave: wrote 1 entry
2026-03-17T17:17:01Z door1 clocksave: wrote 1 entry
2026-03-17T19:17:01Z door1 clocksave: wrote 1 entry
2026-03-17T20:17:01Z door1 clocksave: wrote 1 entry
2026-03-17T23:17:01Z door1 clocksave: wrote 1 entry
2026-03-18T04:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-18T09:00:11Z door1 ntpd[398]: 0.us.pool.ntp.org reachable, offset -0.0036 s
2026-03-18T09:30:02Z door1 rfd[602]: temp 38C, 4 of 4 antennas connected, vswr ok
2026-03-18T10:17:01Z door1 clocksave: wrote 1 entry
2026-03-18T11:17:01Z door1 clocksave: wrote 1 entry
2026-03-18T12:17:01Z door1 clocksave: wrote 1 entry
2026-03-18T14:17:01Z door1 clocksave: wrote 1 entry
2026-03-18T15:17:01Z door1 clocksave: wrote 1 entry
2026-03-18T16:17:01Z door1 clocksave: wrote 1 entry
2026-03-18T18:17:01Z door1 clocksave: wrote 1 entry
2026-03-18T22:17:01Z door1 clocksave: wrote 1 entry
2026-03-19T04:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-19T09:00:11Z door1 ntpd[398]: 0.us.pool.ntp.org reachable, offset -0.0076 s
2026-03-19T09:30:02Z door1 rfd[602]: temp 32C, 4 of 4 antennas connected, vswr ok
2026-03-19T13:17:01Z door1 clocksave: wrote 1 entry
2026-03-19T14:17:01Z door1 clocksave: wrote 1 entry
2026-03-19T20:17:01Z door1 clocksave: wrote 1 entry
2026-03-19T22:17:01Z door1 clocksave: wrote 1 entry
2026-03-20T04:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-20T09:00:11Z door1 ntpd[398]: 0.us.pool.ntp.org reachable, offset -0.0051 s
2026-03-20T09:30:02Z door1 rfd[602]: temp 36C, 4 of 4 antennas connected, vswr ok
2026-03-20T12:17:01Z door1 clocksave: wrote 1 entry
2026-03-20T16:17:01Z door1 clocksave: wrote 1 entry
2026-03-20T18:17:01Z door1 clocksave: wrote 1 entry
2026-03-20T19:17:01Z door1 clocksave: wrote 1 entry
2026-03-20T20:17:01Z door1 clocksave: wrote 1 entry
2026-03-20T22:17:01Z door1 clocksave: wrote 1 entry
2026-03-20T23:17:01Z door1 clocksave: wrote 1 entry
2026-03-21T04:00:04Z door1 logrotate: rotated /var/log/messages
2026-03-21T09:00:11Z door1 ntpd[398]: 0.us.pool.ntp.org reachable, offset +0.0027 s
2026-03-21T09:30:02Z door1 rfd[602]: temp 31C, 4 of 4 antennas connected, vswr ok
2026-03-21T12:17:01Z door1 clocksave: wrote 1 entry
2026-03-21T16:17:01Z door1 clocksave: wrote 1 entry
2026-03-21T18:17:01Z door1 clocksave: wrote 1 entry
2026-03-21T20:17:01Z door1 clocksave: wrote 1 entry
2026-03-21T22:17:01Z door1 clocksave: wrote 1 entry
2026-03-21T23:17:01Z door1 clocksave: wrote 1 entry
```

## door\_log.py

[Open the file](inputs/door_log.py) · Python code, 2 KB

```
#!/usr/bin/env python3
"""
door_log.py - Sherman Creek dock door, crate in/out log
usage: python door_log.py door1_events_2026-W10.csv [more weeks...] > door_log.csv

NJ 1/29   first version
NJ 2/12   only write a crate again if 5 min have gone by (was filling up the log)
NJ 2/26   read orders off the door tablet
"""
import csv, sys
from datetime import datetime, timedelta

INSIDE, DOCK = ("1", "2"), ("3", "4")
TYPES = {"33083342AAF102": "10", "33083342AAF105": "20"}      # std, large
UTC_OFFSET = timedelta(hours=-5)
GAP = timedelta(minutes=5)


def crate_label(epc):
    t = TYPES.get(epc[:14])
    return None if t is None else "%s-%05d" % (t, int(epc[-6:], 16))


def load_tablet(path="door_tablet.csv"):
    rows = []
    for r in csv.DictReader(open(path)):
        if r["action"] != "DONE":
            rows.append((datetime.strptime(r["time"], "%m/%d/%y %I:%M:%S %p"), r["order"]))
    return rows


def order_at(tablet, t):
    cur = ""
    for when, order in tablet:
        if when <= t:
            cur = order
    return cur


def main(paths):
    tablet = load_tablet()
    seen = {}                        # label -> [first antenna, last antenna, first time, last time]
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["time_local", "crate", "direction", "order"])

    def flush(label):
        first, last, t0, t1 = seen.pop(label)
        # inside then dock = going out. anything else call it in
        d = "OUT" if first in INSIDE and last in DOCK else "IN"
        out.writerow([t0.strftime("%Y-%m-%d %H:%M:%S"), label, d, order_at(tablet, t0)])

    for p in paths:
        for r in csv.DictReader(open(p)):
            if r["event"] != "tag":
                continue
            label = crate_label(r["epc"])
            if label is None:
                continue
            t = datetime.strptime(r["reader_time"], "%Y-%m-%dT%H:%M:%S.%fZ") + UTC_OFFSET
            if label in seen and t - seen[label][3] > GAP:
                flush(label)
            if label in seen:
                seen[label][1], seen[label][3] = r["antenna"], t
            else:
                seen[label] = [r["antenna"], r["antenna"], t, t]
    for label in list(seen):
        flush(label)


if __name__ == "__main__":
    main(sys.argv[1:])
```

## door\_tablet.csv

[Open the file](inputs/door_tablet.csv) · CSV table, 7 KB

| time | who | action | order | truck | note |
|---|---|---|---|---|---|
| 03/02/26 07:21:15 AM | BP | LOAD | SC-4405 | T1 |   |
| 03/02/26 07:24:41 AM | BP | DONE | SC-4405 | T1 |   |
| 03/02/26 07:29:09 AM | BP | LOAD | SC-4408 | T1 |   |
| 03/02/26 07:32:56 AM | BP | DONE | SC-4408 | T1 |   |
| 03/02/26 07:38:59 AM | BP | LOAD | SC-4406 | T2 |   |
| 03/02/26 07:45:26 AM | BP | DONE | SC-4406 | T2 |   |
| 03/02/26 07:52:00 AM | BP | LOAD | SC-4409 | T2 |   |
| 03/02/26 07:56:42 AM | BP | DONE | SC-4409 | T2 |   |
| 03/03/26 07:23:59 AM | BP | LOAD | SC-4410 | T1 |   |
| 03/03/26 07:28:22 AM | BP | DONE | SC-4410 | T1 |   |
| 03/03/26 07:34:30 AM | BP | LOAD | SC-4412 | T1 |   |
| 03/03/26 07:39:06 AM | BP | DONE | SC-4412 | T1 |   |
| 03/03/26 07:44:29 AM | BP | LOAD | SC-4411 | T2 |   |
| 03/03/26 07:51:09 AM | BP | DONE | SC-4411 | T2 |   |
| 03/03/26 02:11:14 PM | KK | UNLOAD | SC-4402 | T2 |   |
| 03/03/26 02:16:04 PM | BP | DONE | SC-4402 | T2 |   |
| 03/04/26 07:23:30 AM | BP | LOAD | SC-4413 | T1 |   |
| 03/04/26 07:29:35 AM | BP | DONE | SC-4413 | T1 |   |
| 03/04/26 07:35:18 AM | BP | LOAD | SC-4414 | T2 |   |
| 03/04/26 07:39:57 AM | BP | DONE | SC-4414 | T2 |   |
| 03/04/26 07:42:26 AM | BP | LOAD | SC-4415 | T2 |   |
| 03/04/26 07:47:14 AM | BP | DONE | SC-4415 | T2 |   |
| 03/04/26 07:52:56 AM | BP | LOAD | SC-4416 | T2 |   |
| 03/04/26 07:57:18 AM | BP | DONE | SC-4416 | T2 |   |
| 03/05/26 07:19:33 AM | BP | LOAD | SC-4418 | T1 |   |
| 03/05/26 07:24:46 AM | BP | DONE | SC-4418 | T1 |   |
| 03/05/26 07:27:40 AM | BP | LOAD | SC-4420 | T1 |   |
| 03/05/26 07:32:29 AM | BP | DONE | SC-4420 | T1 |   |
| 03/05/26 07:36:08 AM | BP | LOAD | SC-4417 | T2 |   |
| 03/05/26 07:43:37 AM | BP | DONE | SC-4417 | T2 |   |
| 03/05/26 07:49:55 AM | BP | LOAD | SC-4419 | T2 |   |
| 03/05/26 07:54:44 AM | BP | DONE | SC-4419 | T2 |   |
| 03/05/26 11:02:45 AM | KK | UNLOAD | SC-4405 | T1 |   |
| 03/05/26 11:06:30 AM | BP | DONE | SC-4405 | T1 |   |
| 03/05/26 02:16:56 PM | BP | UNLOAD | SC-4403 | T1 |   |
| 03/05/26 02:22:50 PM | BP | DONE | SC-4403 | T1 |   |
| 03/06/26 07:26:32 AM | BP | LOAD | SC-4421 | T1 |   |
| 03/06/26 07:31:19 AM | BP | DONE | SC-4421 | T1 |   |
| 03/06/26 07:37:32 AM | BP | LOAD | SC-4424 | T1 |   |
| 03/06/26 07:43:12 AM | BP | DONE | SC-4424 | T1 |   |
| 03/06/26 07:45:31 AM | BP | LOAD | SC-4422 | T2 |   |
| 03/06/26 07:50:11 AM | BP | DONE | SC-4422 | T2 |   |
| 03/06/26 07:54:30 AM | BP | LOAD | SC-4423 | T2 |   |
| 03/06/26 07:59:36 AM | BP | DONE | SC-4423 | T2 |   |
| 03/06/26 02:10:58 PM | BP | UNLOAD | SC-4404 | T2 |   |
| 03/07/26 07:26:35 AM | BP | LOAD | SC-4425 | T1 |   |
| 03/07/26 07:31:24 AM | BP | DONE | SC-4425 | T1 |   |
| 03/07/26 07:36:38 AM | BP | LOAD | SC-4426 | T1 |   |
| 03/07/26 07:42:32 AM | BP | DONE | SC-4426 | T1 |   |
| 03/07/26 07:46:36 AM | BP | LOAD | SC-4427 | T1 |   |
| 03/07/26 07:51:12 AM | BP | DONE | SC-4427 | T1 |   |
| 03/09/26 07:25:47 AM | BP | LOAD | SC-4429 | T1 |   |
| 03/09/26 07:31:25 AM | BP | DONE | SC-4429 | T1 |   |
| 03/09/26 07:36:39 AM | BP | LOAD | SC-4430 | T2 |   |
| 03/09/26 07:41:31 AM | BP | DONE | SC-4430 | T2 |   |
| 03/09/26 07:45:43 AM | BP | LOAD | SC-4431 | T2 |   |
| 03/09/26 02:16:35 PM | BP | UNLOAD | SC-4408 | T1 |   |
| 03/09/26 02:21:59 PM | BP | DONE | SC-4408 | T1 |   |
| 03/09/26 02:38:19 PM | BP | UNLOAD | SC-4406 | T2 |   |

… (100 more rows in the original file)

## floor\_sweep\_2026-03-01.csv

[Open the file](inputs/floor_sweep_2026-03-01.csv) · CSV table, 107 KB

| first\_seen | epc | tid | reads | best\_rssi\_dbm |
|---|---|---|---|---|
| 2026-03-01 11:06:02 | 33083342AAF1028000000423 | E28011912000005A1C079F85 | 45 | -48 |
| 2026-03-01 11:06:04 | 33083342AAF102800000002E | E28011912000005A1C0078AE | 20 | -65 |
| 2026-03-01 11:06:04 | 33083342AAF102800000001A | E28011912000005A1C005164 | 29 | -39 |
| 2026-03-01 11:06:07 | 33083342AAF102800000041E | E28011912000005A1C0792A1 | 61 | -49 |
| 2026-03-01 11:06:08 | 33083342AAF10280000002D8 | E28011912000005A1C054685 | 32 | -56 |
| 2026-03-01 11:06:08 | 33083342AAF1028000000267 | E28011912000005A1C0478B2 | 24 | -51 |
| 2026-03-01 11:06:09 | 33083342AAF10280000000C9 | E28011912000005A1C018C05 | 32 | -55 |
| 2026-03-01 11:06:12 | 33083342AAF1028000000064 | E28011912000005A1C00D90A | 45 | -46 |
| 2026-03-01 11:06:16 | 33083342AAF105000000009C | E28011912000005A1C0A3198 | 53 | -39 |
| 2026-03-01 11:06:16 | 33083342AAF1028000000330 | E28011912000005A1C05D9F1 | 19 | -50 |
| 2026-03-01 11:06:18 | 33083342AAF102800000031A | E28011912000005A1C05BC25 | 20 | -52 |
| 2026-03-01 11:06:22 | 33083342AAF1028000000410 | E28011912000005A1C0771FB | 52 | -45 |
| 2026-03-01 11:06:24 | 33083342AAF102800000025B | E28011912000005A1C0463D9 | 9 | -56 |
| 2026-03-01 11:06:25 | 33083342AAF10280000002A6 | E28011912000005A1C04E826 | 60 | -62 |
| 2026-03-01 11:06:27 | 33083342AAF10280000004A3 | E28011912000005A1C08B41B | 8 | -52 |
| 2026-03-01 11:06:28 | 33083342AAF1028000000095 | E28011912000005A1C01336A | 33 | -43 |
| 2026-03-01 11:06:29 | 33083342AAF10500000000C2 | E28011912000005A1C0A7EE7 | 54 | -39 |
| 2026-03-01 11:06:30 | 33083342AAF1028000000386 | E28011912000005A1C0679BD | 35 | -52 |
| 2026-03-01 11:06:30 | 33083342AAF1028000000018 | E28011912000005A1C004C37 | 14 | -51 |
| 2026-03-01 11:06:32 | 33083342AAF10280000001EE | E28011912000005A1C03A6FF | 21 | -50 |
| 2026-03-01 11:06:34 | 33083342AAF102800000045D | E28011912000005A1C082AF0 | 46 | -38 |
| 2026-03-01 11:06:36 | 33083342AAF1028000000452 | E28011912000005A1C0814D9 | 14 | -47 |
| 2026-03-01 11:06:38 | 33083342AAF1028000000427 | E28011912000005A1C07A737 | 45 | -43 |
| 2026-03-01 11:06:38 | 33083342AAF1028000000022 | E28011912000005A1C0063F5 | 42 | -49 |
| 2026-03-01 11:06:41 | 33083342AAF1050000000093 | E28011912000005A1C0A1EE2 | 18 | -51 |
| 2026-03-01 11:06:43 | 33083342AAF10280000002C1 | E28011912000005A1C0513F5 | 49 | -39 |
| 2026-03-01 11:06:44 | 33083342AAF1028000000072 | E28011912000005A1C00F037 | 12 | -38 |
| 2026-03-01 11:06:45 | 33083342AAF102800000010F | E28011912000005A1C020921 | 28 | -43 |
| 2026-03-01 11:06:49 | 33083342AAF10280000002F6 | E28011912000005A1C0576B3 | 50 | -49 |
| 2026-03-01 11:06:49 | 33083342AAF1028000000341 | E28011912000005A1C05FB2E | 18 | -55 |
| 2026-03-01 11:06:50 | 33083342AAF1028000000040 | E28011912000005A1C0091F2 | 20 | -38 |
| 2026-03-01 11:06:51 | 33083342AAF102800000049D | E28011912000005A1C08A6CB | 34 | -45 |
| 2026-03-01 11:06:54 | 33083342AAF10280000000F0 | E28011912000005A1C01CF41 | 49 | -56 |
| 2026-03-01 11:06:54 | 33083342AAF10280000003D9 | E28011912000005A1C07110C | 42 | -43 |
| 2026-03-01 11:06:55 | 33083342AAF102800000033F | E28011912000005A1C05F903 | 19 | -61 |
| 2026-03-01 11:06:56 | 33083342AAF1028000000432 | E28011912000005A1C07BD56 | 3 | -54 |
| 2026-03-01 11:06:58 | 33083342AAF10280000000C3 | E28011912000005A1C018577 | 50 | -45 |
| 2026-03-01 11:06:59 | 33083342AAF1028000000205 | E28011912000005A1C03CAD9 | 15 | -51 |
| 2026-03-01 11:07:00 | 33083342AAF10280000001A0 | E28011912000005A1C031A7E | 5 | -51 |
| 2026-03-01 11:07:00 | 33083342AAF10280000000D5 | E28011912000005A1C01A281 | 46 | -61 |
| 2026-03-01 11:07:01 | 33083342AAF10280000002E2 | E28011912000005A1C055795 | 24 | -57 |
| 2026-03-01 11:07:02 | 33083342AAF1050000000048 | E28011912000005A1C099AED | 49 | -57 |
| 2026-03-01 11:07:06 | 33083342AAF102800000028F | E28011912000005A1C04C0A1 | 5 | -46 |
| 2026-03-01 11:07:09 | 33083342AAF10280000000BB | E28011912000005A1C0174DA | 49 | -63 |
| 2026-03-01 11:07:10 | 33083342AAF1028000000121 | E28011912000005A1C022AD3 | 58 | -66 |
| 2026-03-01 11:07:11 | 33083342AAF1028000000156 | E28011912000005A1C02929C | 19 | -56 |
| 2026-03-01 11:07:12 | 33083342AAF102800000017F | E28011912000005A1C02D96D | 42 | -39 |
| 2026-03-01 11:07:13 | 33083342AAF1028000000489 | E28011912000005A1C087A2C | 13 | -48 |
| 2026-03-01 11:07:13 | 33083342AAF10280000000D4 | E28011912000005A1C01A0BE | 23 | -56 |
| 2026-03-01 11:07:15 | 33083342AAF10280000003E0 | E28011912000005A1C071CA5 | 19 | -45 |
| 2026-03-01 11:07:16 | 33083342AAF1028000000360 | E28011912000005A1C06335E | 8 | -42 |
| 2026-03-01 11:07:16 | 33083342AAF102800000037C | E28011912000005A1C06601D | 28 | -39 |
| 2026-03-01 11:07:17 | 33083342AAF102800000043E | E28011912000005A1C07D47B | 32 | -45 |
| 2026-03-01 11:07:18 | 33083342AAF105000000006D | E28011912000005A1C09DA81 | 12 | -48 |
| 2026-03-01 11:07:19 | 33083342AAF10280000001C9 | E28011912000005A1C036507 | 24 | -43 |
| 2026-03-01 11:07:22 | 33083342AAF10280000000A3 | E28011912000005A1C014A0E | 15 | -44 |
| 2026-03-01 11:07:26 | 33083342AAF1028000000309 | E28011912000005A1C059D65 | 31 | -54 |
| 2026-03-01 11:07:29 | 33083342AAF1028000000227 | E28011912000005A1C03FB45 | 40 | -49 |
| 2026-03-01 11:07:31 | 33083342AAF10280000003F8 | E28011912000005A1C074609 | 38 | -49 |

… (1,345 more rows in the original file)

## orders\_march.xlsx

[Open the file](inputs/orders_march.xlsx) · Excel workbook, 10 KB

**Sheet: March orders**

| Order | Customer | Address | Type | Deliver | Pickup | Std | Large | Total | Truck | Driver | Loaded (count) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SC-4402 | Residential | 40 Park Terrace W #5D | Res | 2026-02-24 | 2026-03-03 | 40 | 0 | 40 | T2 | S. Castro | 40 | Feb delivery, before the door was on. |
| SC-4403 | Residential | 655 W 190th St #3A | Res | 2026-02-25 | 2026-03-05 | 24 | 6 | 30 | T1 | T. Willis | 30 | Feb delivery, before the door was on. |
| SC-4404 | Isham Street Press | 210 Isham St, 2nd fl | Office | 2026-02-26 | 2026-03-06 | 30 | 0 | 30 | T2 | S. Castro | 30 | Feb delivery, before the door was on. |
| SC-4405 | Residential | 117 Seaman Ave #4F | Res | 2026-03-02 | 2026-03-05 | 30 | 0 | 30 | T1 | T. Willis | 30 | 3-day rental |
| SC-4406 | Marble Hill Physical Therapy | 5193 Broadway | Office | 2026-03-02 | 2026-03-09 | 60 | 0 | 60 | T2 | S. Castro | 60 |   |
| SC-4408 | Residential | 64 Thayer St #2F | Res | 2026-03-02 | 2026-03-09 | 24 | 0 | 24 | T1 | T. Willis | 24 |   |
| SC-4409 | Residential | 133 Pinehurst Ave #5C | Res | 2026-03-02 | 2026-03-10 | 36 | 0 | 36 | T2 | S. Castro | 36 |   |
| SC-4410 | Residential | 2 Sickles St #6B | Res | 2026-03-03 | 2026-03-10 | 40 | 0 | 40 | T1 | T. Willis | 40 |   |
| SC-4411 | Dyckman Family Dental | 166 Dyckman St | Office | 2026-03-03 | 2026-03-12 | 80 | 0 | 80 | T2 | S. Castro | 80 |   |
| SC-4412 | Residential | 17 Ellwood St #4B | Res | 2026-03-03 | 2026-03-11 | 24 | 6 | 30 | T1 | T. Willis | 30 |   |
| SC-4413 | Hudson Heights Title Agency | 815 W 181st St, ste 4 | Office | 2026-03-04 | 2026-03-11 | 40 | 20 | 60 | T1 | T. Willis | 60 |   |
| SC-4414 | Residential | 70 Haven Ave #2C | Res | 2026-03-04 | 2026-03-13 | 40 | 0 | 40 | T2 | S. Castro | 40 |   |
| SC-4415 | Residential | 395 Fort Washington Ave #31 | Res | 2026-03-04 | 2026-03-10 | 40 | 0 | 40 | T2 | S. Castro | 40 |   |
| SC-4416 | Residential | 100 Overlook Terr #66 | Res | 2026-03-04 | 2026-03-11 | 40 | 0 | 40 | T2 | S. Castro | 40 |   |
| SC-4417 | Residential | 395 Fort Washington Ave #47 | Res | 2026-03-05 | 2026-03-10 | 40 | 0 | 40 | T2 | S. Castro | 40 |   |
| SC-4418 | Bennett Ave Montessori | 54 Bennett Ave | Office | 2026-03-05 | 2026-03-11 | 30 | 20 | 50 | T1 | T. Willis | 50 | PM delivery, rides with the Seaman Ave pickup |
| SC-4419 | Residential | 1825 Riverside Dr #3K | Res | 2026-03-05 | 2026-03-10 | 30 | 0 | 30 | T2 | S. Castro | 30 |   |
| SC-4420 | Residential | 11 Cooper St #5H | Res | 2026-03-05 | 2026-03-12 | 40 | 0 | 40 | T1 | T. Willis | 40 | ext. to 3/27 per phone 3/11, BH |
| SC-4421 | Residential | 860 W 181st St #52 | Res | 2026-03-06 | 2026-03-13 | 50 | 0 | 50 | T1 | T. Willis | 50 |   |
| SC-4422 | Residential | 4761 Broadway #1L | Res | 2026-03-06 | 2026-03-13 | 30 | 0 | 30 | T2 | S. Castro | 30 |   |
| SC-4423 | Residential | 31 Nagle Ave #4A | Res | 2026-03-06 | 2026-03-12 | 40 | 0 | 40 | T2 | S. Castro | 40 |   |
| SC-4424 | Residential | 350 Cabrini Blvd #8E | Res | 2026-03-06 | 2026-03-16 | 40 | 0 | 40 | T1 | T. Willis | 40 |   |
| SC-4425 | Residential | 25 Indian Rd #2A | Res | 2026-03-07 | 2026-03-14 | 36 | 0 | 36 | T1 | T. Willis | 36 |   |
| SC-4426 | Cole &amp; Arden CPAs | 4915 Broadway, 3rd fl | Office | 2026-03-07 | 2026-03-16 | 40 | 20 | 60 | T1 | T. Willis | 60 |   |
| SC-4427 | Residential | 600 W 218th St #1R | Res | 2026-03-07 | 2026-03-12 | 30 | 0 | 30 | T1 | T. Willis | 30 |   |
| SC-4429 | Residential | 583 W 215th St #3D | Res | 2026-03-09 | 2026-03-14 | 30 | 0 | 30 | T1 | T. Willis | 30 |   |
| SC-4430 | Residential | 45 Fairview Ave #11J | Res | 2026-03-09 | 2026-03-16 | 40 | 0 | 40 | T2 | S. Castro | 40 |   |
| SC-4431 | Residential | 91 Payson Ave #3B | Res | 2026-03-09 | 2026-03-17 | 40 | 0 | 40 | T2 | S. Castro | 40 |   |
| SC-4432 | Inwood Tenant Legal Clinic | 5030 Broadway, ste 620 | Office | 2026-03-10 | 2026-03-18 | 40 | 10 | 50 | T2 | S. Castro | 50 |   |
| SC-4433 | Fort Tryon Pediatrics | 1 Bogardus Pl | Office | 2026-03-10 | 2026-03-17 | 70 | 20 | 90 | T2 | S. Castro | 90 |   |
| SC-4434 | Residential | 12 Arden St #5A | Res | 2026-03-11 | 2026-03-18 | 14 | 10 | 24 | T2 | S. Castro | 24 |   |
| SC-4435 | Residential | 720 Fort Washington Ave #6N | Res | 2026-03-11 | 2026-03-17 | 40 | 0 | 40 | T2 | S. Castro | 40 |   |
| SC-4436 | Residential | 255 Cabrini Blvd #7G | Res | 2026-03-12 | 2026-03-19 | 40 | 0 | 40 | T2 | S. Castro | 40 | PM load |
| SC-4437 | Residential | 260 Audubon Ave #14C | Res | 2026-03-12 | 2026-03-19 | 14 | 10 | 24 | T1 | T. Willis | 24 |   |
| SC-4438 | Uptown Reel Post | 3960 Broadway, 4th fl | Office | 2026-03-12 | 2026-03-20 | 50 | 10 | 60 | T2 | S. Castro | 60 |   |
| SC-4439 | Residential | 1 Hillside Ave #3G | Res | 2026-03-13 | 2026-03-19 | 30 | 10 | 40 | T2 | S. Castro | 40 |   |
| SC-4440 | Residential | 9 Post Ave #2D | Res | 2026-03-13 | 2026-03-20 | 30 | 0 | 30 | T1 | T. Willis | 30 |   |
| SC-4441 | Residential | 140 Vermilyea Ave #4C | Res | 2026-03-14 | 2026-03-20 | 14 | 10 | 24 | T2 | S. Castro | 24 |   |
| SC-4442 | Residential | 680 W 204th St #5E | Res | 2026-03-14 | 2026-03-21 | 24 | 0 | 24 | T2 | S. Castro | 24 |   |
| SC-4444 | Harlem River Insurance Brokers | 431 W 207th St | Office | 2026-03-16 | 2026-03-20 | 60 | 10 | 70 | T1 | T. Willis | 70 |   |
| SC-4445 | Residential | 65 Cooper St #6A | Res | 2026-03-16 | 2026-03-21 | 26 | 10 | 36 | T1 | T. Willis | 36 |   |
| SC-4446 | Residential | 240 Nagle Ave #8L | Res | 2026-03-16 | 2026-03-24 | 24 | 6 | 30 | T2 | S. Castro | 30 |   |
| SC-4447 | Residential | 87 Hamilton Pl #3 | Res | 2026-03-17 | 2026-03-25 | 40 | 0 | 40 | T1 | T. Willis | 40 |   |
| SC-4448 | Residential | 527 W 143rd St #42 | Res | 2026-03-18 | 2026-03-24 | 26 | 10 | 36 | T2 | S. Castro | 36 |   |
| SC-4450 | Sugar Hill Music School | 880 St Nicholas Ave | Office | 2026-03-18 | 2026-03-26 | 40 | 20 | 60 | T2 | S. Castro | 60 |   |
| SC-4451 | Residential | 30 Sherman Ave #5F | Res | 2026-03-19 | 2026-03-26 | 40 | 0 | 40 | T1 | T. Willis | 40 |   |
| SC-4453 | Residential | 77 Park Terrace E #D41 | Res | 2026-03-20 | 2026-03-27 | 40 | 0 | 40 | T1 | T. Willis | 40 |   |
| SC-4454 | Residential | 215 Audubon Ave #20 | Res | 2026-03-21 | 2026-03-28 | 30 | 0 | 30 | T2 | S. Castro | 30 |   |

**Sheet: Rates &amp; terms**

| Rates from 1/1/26 |   |   |
|---|---|---|
|   | Standard 10- | Large 20- |
| Week rental, each | 3.25 | 4.75 |
| Extra day, each | 0.5 | 0.75 |
| Replacement, each | 34 | 46 |
| Terms on the back of the order (the parts Betty uses) |   |   |
| 4. Pickup. The pickup date is the date on the order. If the customer extends, the new date takes its place. |   |   |
| 5. Crates not returned. A crate that has not come back more than 7 days after the pickup date is charged at the replacement rate. |   |   |
| 6. Each replacement charge is listed by crate number on the invoice. |   |   |
| 7. Crates that come back within 60 days of being charged are credited in full. |   |   |
| 8. Crates may be returned on any of our trucks or dropped at the Ninth Ave dock. |   |   |

## pickup\_slips\_march.pdf

[Open the file](inputs/pickup_slips_march.pdf) · PDF, 19 KB

```
--- page 1 of 10 ---
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2207
ORDER
SC-4402
DATE
3/3/26
TIME
12:24 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 40 Park Terrace W #5D
CRATES ON ORDER
40
CRATES PICKED UP (driver count)
40
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2208
ORDER
SC-4405
DATE
3/5/26
TIME
10:20 am
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Residential, 117 Seaman Ave #4F
CRATES ON ORDER
30
CRATES PICKED UP (driver count)
30
NOTES
dropped at shop before Bennett Ave run
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2209
ORDER
SC-4403
DATE
3/5/26
TIME
12:43 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Residential, 655 W 190th St #3A
CRATES ON ORDER
30
CRATES PICKED UP (driver count)
30
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2210
ORDER
SC-4404
DATE
3/6/26
TIME
12:18 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Isham Street Press, 210 Isham St, 2nd fl
CRATES ON ORDER
30
CRATES PICKED UP (driver count)
30
NOTES

--- page 2 of 10 ---
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2211
ORDER
SC-4408
DATE
3/9/26
TIME
1:21 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Residential, 64 Thayer St #2F
CRATES ON ORDER
24
CRATES PICKED UP (driver count)
24
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2212
ORDER
SC-4406
DATE
3/9/26
TIME
1:53 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Marble Hill Physical Therapy, 5193 Broadway
CRATES ON ORDER
60
CRATES PICKED UP (driver count)
60
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2213
ORDER
SC-4415
DATE
3/10/26
TIME
1:33 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 395 Fort Washington Ave #31
CRATES ON ORDER
40
CRATES PICKED UP (driver count)
37
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2214
ORDER
SC-4417
DATE
3/10/26
TIME
1:37 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 395 Fort Washington Ave #47
CRATES ON ORDER
40
CRATES PICKED UP (driver count)
43
NOTES
#31 and #47 same freight elevator, stacks got mixed up

--- page 3 of 10 ---
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2215
ORDER
SC-4409
DATE
3/10/26
TIME
1:37 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 133 Pinehurst Ave #5C
CRATES ON ORDER
36
CRATES PICKED UP (driver count)
36
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2216
ORDER
SC-4410
DATE
3/10/26
TIME
2:37 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Residential, 2 Sickles St #6B
CRATES ON ORDER
40
CRATES PICKED UP (driver count)
35
NOTES
cust says rest are with her movers
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2217
ORDER
SC-4419
DATE
3/10/26
TIME
2:42 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 1825 Riverside Dr #3K
CRATES ON ORDER
30
CRATES PICKED UP (driver count)
26
NOTES
4 still with super in bsmt, he will bring by
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2218
ORDER
SC-4413
DATE
3/11/26
TIME
12:42 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Hudson Heights Title Agency, 815 W 181st St, ste 4
CRATES ON ORDER
60
CRATES PICKED UP (driver count)
58
NOTES

--- page 4 of 10 ---
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2219
ORDER
SC-4418
DATE
3/11/26
TIME
12:55 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Bennett Ave Montessori, 54 Bennett Ave
CRATES ON ORDER
50
CRATES PICKED UP (driver count)
48
NOTES
2 short. director says check the annex, nobody there
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2220
ORDER
SC-4412
DATE
3/11/26
TIME
1:08 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Residential, 17 Ellwood St #4B
CRATES ON ORDER
30
CRATES PICKED UP (driver count)
30
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2221
ORDER
SC-4416
DATE
3/11/26
TIME
1:27 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 100 Overlook Terr #66
CRATES ON ORDER
40
CRATES PICKED UP (driver count)
--
NOTES
bldg closing freight, wrapped and loaded, did not count
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2222
ORDER
SC-4411
DATE
3/12/26
TIME
12:25 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Dyckman Family Dental, 166 Dyckman St
CRATES ON ORDER
80
CRATES PICKED UP (driver count)
80
NOTES

--- page 5 of 10 ---
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2223
ORDER
SC-4427
DATE
3/12/26
TIME
1:44 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Residential, 600 W 218th St #1R
CRATES ON ORDER
30
CRATES PICKED UP (driver count)
30
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2224
ORDER
SC-4423
DATE
3/12/26
TIME
3:09 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 31 Nagle Ave #4A
CRATES ON ORDER
40
CRATES PICKED UP (driver count)
39
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2225
ORDER
SC-4421
DATE
3/13/26
TIME
12:52 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Residential, 860 W 181st St #52
CRATES ON ORDER
50
CRATES PICKED UP (driver count)
48
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2226
ORDER
SC-4414
DATE
3/13/26
TIME
1:12 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 70 Haven Ave #2C
CRATES ON ORDER
40
CRATES PICKED UP (driver count)
39
NOTES
1 short, cust looked

--- page 6 of 10 ---
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2227
ORDER
SC-4422
DATE
3/13/26
TIME
1:55 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 4761 Broadway #1L
CRATES ON ORDER
30
CRATES PICKED UP (driver count)
28
NOTES
28, counted twice
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2228
ORDER
SC-4429
DATE
3/14/26
TIME
12:51 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Residential, 583 W 215th St #3D
CRATES ON ORDER
30
CRATES PICKED UP (driver count)
30
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2229
ORDER
SC-4425
DATE
3/14/26
TIME
1:10 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Residential, 25 Indian Rd #2A
CRATES ON ORDER
36
CRATES PICKED UP (driver count)
36
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2230
ORDER
SC-4424
DATE
3/16/26
TIME
1:31 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Residential, 350 Cabrini Blvd #8E
CRATES ON ORDER
40
CRATES PICKED UP (driver count)
40
NOTES

--- page 7 of 10 ---
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2231
ORDER
SC-4426
DATE
3/16/26
TIME
1:34 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Cole & Arden CPAs, 4915 Broadway, 3rd fl
CRATES ON ORDER
60
CRATES PICKED UP (driver count)
60
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2232
ORDER
SC-4430
DATE
3/16/26
TIME
1:43 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 45 Fairview Ave #11J
CRATES ON ORDER
40
CRATES PICKED UP (driver count)
40
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2233
ORDER
SC-4431
DATE
3/17/26
TIME
12:28 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 91 Payson Ave #3B
CRATES ON ORDER
40
CRATES PICKED UP (driver count)
40
NOTES
2 blue ones in the stack are not ours (Mudge Bins), not in my count
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2234
ORDER
SC-4435
DATE
3/17/26
TIME
12:56 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 720 Fort Washington Ave #6N
CRATES ON ORDER
40
CRATES PICKED UP (driver count)
40
NOTES

--- page 8 of 10 ---
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2235
ORDER
SC-4433
DATE
3/17/26
TIME
1:32 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Fort Tryon Pediatrics, 1 Bogardus Pl
CRATES ON ORDER
90
CRATES PICKED UP (driver count)
90
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2236
ORDER
SC-4432
DATE
3/18/26
TIME
1:27 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Inwood Tenant Legal Clinic, 5030 Broadway, ste 620
CRATES ON ORDER
50
CRATES PICKED UP (driver count)
48
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2237
ORDER
SC-4434
DATE
3/18/26
TIME
1:33 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 12 Arden St #5A
CRATES ON ORDER
24
CRATES PICKED UP (driver count)
24
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2238
ORDER
SC-4436
DATE
3/19/26
TIME
1:00 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 255 Cabrini Blvd #7G
CRATES ON ORDER
40
CRATES PICKED UP (driver count)
40
NOTES

--- page 9 of 10 ---
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2239
ORDER
SC-4439
DATE
3/19/26
TIME
1:14 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 1 Hillside Ave #3G
CRATES ON ORDER
40
CRATES PICKED UP (driver count)
40
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2240
ORDER
SC-4437
DATE
3/19/26
TIME
1:29 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Residential, 260 Audubon Ave #14C
CRATES ON ORDER
24
CRATES PICKED UP (driver count)
24
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2241
ORDER
SC-4440
DATE
3/20/26
TIME
12:45 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Residential, 9 Post Ave #2D
CRATES ON ORDER
30
CRATES PICKED UP (driver count)
30
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2242
ORDER
SC-4438
DATE
3/20/26
TIME
1:03 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Uptown Reel Post, 3960 Broadway, 4th fl
CRATES ON ORDER
60
CRATES PICKED UP (driver count)
60
NOTES

--- page 10 of 10 ---
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2243
ORDER
SC-4444
DATE
3/20/26
TIME
1:50 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Harlem River Insurance Brokers, 431 W 207th St
CRATES ON ORDER
70
CRATES PICKED UP (driver count)
70
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2244
ORDER
SC-4441
DATE
3/20/26
TIME
2:18 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 140 Vermilyea Ave #4C
CRATES ON ORDER
24
CRATES PICKED UP (driver count)
24
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2245
ORDER
SC-4445
DATE
3/21/26
TIME
12:27 pm
TRUCK / DRIVER
T1  T. Willis
CUSTOMER / ADDRESS
Residential, 65 Cooper St #6A
CRATES ON ORDER
36
CRATES PICKED UP (driver count)
36
NOTES
SHERMAN CREEK CRATE RENTAL
PICKUP SLIP  No. 2246
ORDER
SC-4442
DATE
3/21/26
TIME
12:52 pm
TRUCK / DRIVER
T2  S. Castro
CUSTOMER / ADDRESS
Residential, 680 W 204th St #5E
CRATES ON ORDER
24
CRATES PICKED UP (driver count)
24
NOTES
```

## tag\_print\_log.csv

[Open the file](inputs/tag_print_log.csv) · CSV table, 148 KB

| printed\_at | job | asset\_type | serial | label\_text | epc\_written | tid | verify | operator |
|---|---|---|---|---|---|---|---|---|
| 01/14/2026 09:12:10 | TJ-01 | 10 | 1 | 10-00001 | 33083342AAF1028000000001 | E28011912000005A1C002501 | OK | BP |
| 01/14/2026 09:12:17 | TJ-01 | 10 | 2 | 10-00002 | 33083342AAF1028000000002 | E28011912000005A1C002639 | OK | BP |
| 01/14/2026 09:12:24 | TJ-01 | 10 | 3 | 10-00003 | 33083342AAF1028000000003 | E28011912000005A1C002763 | OK | BP |
| 01/14/2026 09:12:35 | TJ-01 | 10 | 4 | 10-00004 | 33083342AAF1028000000004 | E28011912000005A1C00294F | OK | BP |
| 01/14/2026 09:12:42 | TJ-01 | 10 | 5 | 10-00005 | 33083342AAF1028000000005 | E28011912000005A1C002BBB | OK | BP |
| 01/14/2026 09:12:51 | TJ-01 | 10 | 6 | 10-00006 | 33083342AAF1028000000006 | E28011912000005A1C002BC9 | OK | BP |
| 01/14/2026 09:13:01 | TJ-01 | 10 | 7 | 10-00007 | 33083342AAF1028000000007 | E28011912000005A1C002D57 | OK | BP |
| 01/14/2026 09:13:10 | TJ-01 | 10 | 8 | 10-00008 | 33083342AAF1028000000008 | E28011912000005A1C003083 | OK | BP |
| 01/14/2026 09:13:17 | TJ-01 | 10 | 9 | 10-00009 | 33083342AAF1028000000009 | E28011912000005A1C0032ED | OK | BP |
| 01/14/2026 09:13:24 | TJ-01 | 10 | 10 | 10-00010 | 33083342AAF102800000000A | E28011912000005A1C0035AA | OK | BP |
| 01/14/2026 09:13:31 | TJ-01 | 10 | 11 | 10-00011 | 33083342AAF102800000000B | E28011912000005A1C0038A2 | OK | BP |
| 01/14/2026 09:13:41 | TJ-01 | 10 | 12 | 10-00012 | 33083342AAF102800000000C | E28011912000005A1C003BD1 | OK | BP |
| 01/14/2026 09:13:52 | TJ-01 | 10 | 13 | 10-00013 | 33083342AAF102800000000D | E28011912000005A1C003E9A | OK | BP |
| 01/14/2026 09:14:01 | TJ-01 | 10 | 14 | 10-00014 | 33083342AAF102800000000E | E28011912000005A1C003F17 | OK | BP |
| 01/14/2026 09:14:12 | TJ-01 | 10 | 15 | 10-00015 | 33083342AAF102800000000F | E28011912000005A1C0040BD | OK | BP |
| 01/14/2026 09:14:20 | TJ-01 | 10 | 16 | 10-00016 | 33083342AAF1028000000010 | E28011912000005A1C0041DF | OK | BP |
| 01/14/2026 09:14:31 | TJ-01 | 10 | 17 | 10-00017 | 33083342AAF1028000000011 | E28011912000005A1C00429F | OK | BP |
| 01/14/2026 09:14:40 | TJ-01 | 10 | 18 | 10-00018 | 33083342AAF1028000000012 | E28011912000005A1C004352 | OK | BP |
| 01/14/2026 09:14:49 | TJ-01 | 10 | 19 | 10-00019 | 33083342AAF1028000000013 | E28011912000005A1C0044C1 | OK | BP |
| 01/14/2026 09:14:58 | TJ-01 | 10 | 20 | 10-00020 | 33083342AAF1028000000014 | E28011912000005A1C004526 | OK | BP |
| 01/14/2026 09:15:06 | TJ-01 | 10 | 21 | 10-00021 | 33083342AAF1028000000015 | E28011912000005A1C004611 | OK | BP |
| 01/14/2026 09:15:15 | TJ-01 | 10 | 22 | 10-00022 | 33083342AAF1028000000016 | E28011912000005A1C0048D1 | OK | BP |
| 01/14/2026 09:15:24 | TJ-01 | 10 | 23 | 10-00023 | 33083342AAF1028000000017 | E28011912000005A1C004966 | OK | BP |
| 01/14/2026 09:15:30 | TJ-01 | 10 | 24 | 10-00024 | 33083342AAF1028000000018 | E28011912000005A1C004C37 | OK | BP |
| 01/14/2026 09:15:40 | TJ-01 | 10 | 25 | 10-00025 | 33083342AAF1028000000019 | E28011912000005A1C004EF2 | OK | BP |
| 01/14/2026 09:15:47 | TJ-01 | 10 | 26 | 10-00026 | 33083342AAF102800000001A | E28011912000005A1C005164 | OK | BP |
| 01/14/2026 09:15:53 | TJ-01 | 10 | 27 | 10-00027 | 33083342AAF102800000001B | E28011912000005A1C005231 | OK | BP |
| 01/14/2026 09:16:02 | TJ-01 | 10 | 28 | 10-00028 | 33083342AAF102800000001C | E28011912000005A1C005372 | OK | BP |
| 01/14/2026 09:16:08 | TJ-01 | 10 | 29 | 10-00029 | 33083342AAF102800000001D | E28011912000005A1C00561A | OK | BP |
| 01/14/2026 09:16:17 | TJ-01 | 10 | 30 | 10-00030 | 33083342AAF102800000001E | E28011912000005A1C00589D | OK | BP |
| 01/14/2026 09:16:25 | TJ-01 | 10 | 31 | 10-00031 | 33083342AAF102800000001F | E28011912000005A1C005BA3 | OK | BP |
| 01/14/2026 09:16:32 | TJ-01 | 10 | 32 | 10-00032 | 33083342AAF1028000000020 | E28011912000005A1C005D44 | OK | BP |
| 01/14/2026 09:16:39 | TJ-01 | 10 | 33 | 10-00033 | 33083342AAF1028000000021 | E28011912000005A1C0060AF | OK | BP |
| 01/14/2026 09:16:50 | TJ-01 | 10 | 34 | 10-00034 | 33083342AAF1028000000022 | E28011912000005A1C0063F5 | OK | BP |
| 01/14/2026 09:16:59 | TJ-01 | 10 | 35 | 10-00035 | 33083342AAF1028000000023 | E28011912000005A1C006430 | OK | BP |
| 01/14/2026 09:17:08 | TJ-01 | 10 | 36 | 10-00036 | 33083342AAF1028000000024 | E28011912000005A1C0064D2 | OK | BP |
| 01/14/2026 09:17:16 | TJ-01 | 10 | 37 | 10-00037 | 33083342AAF1028000000025 | E28011912000005A1C006774 | OK | BP |
| 01/14/2026 09:17:23 | TJ-01 | 10 | 38 | 10-00038 | 33083342AAF1028000000026 | E28011912000005A1C0067EE | OK | BP |
| 01/14/2026 09:17:31 | TJ-01 | 10 | 39 | 10-00039 | 33083342AAF1028000000027 | E28011912000005A1C006A21 | OK | BP |
| 01/14/2026 09:17:40 | TJ-01 | 10 | 40 | 10-00040 | 33083342AAF1028000000028 | E28011912000005A1C006C30 | OK | BP |
| 01/14/2026 09:17:48 | TJ-01 | 10 | 41 | 10-00041 | 33083342AAF1028000000029 | E28011912000005A1C006E7B | OK | BP |
| 01/14/2026 09:17:55 | TJ-01 | 10 | 42 | 10-00042 | 33083342AAF102800000002A | E28011912000005A1C006F66 | OK | BP |
| 01/14/2026 09:18:03 | TJ-01 | 10 | 43 | 10-00043 | 33083342AAF102800000002B | E28011912000005A1C007194 | OK | BP |
| 01/14/2026 09:18:10 | TJ-01 | 10 | 44 | 10-00044 | 33083342AAF102800000002C | E28011912000005A1C007255 | OK | BP |
| 01/14/2026 09:18:20 | TJ-01 | 10 | 45 | 10-00045 | 33083342AAF102800000002D | E28011912000005A1C0075C1 | OK | BP |
| 01/14/2026 09:18:30 | TJ-01 | 10 | 46 | 10-00046 | 33083342AAF102800000002E | E28011912000005A1C0078AE | OK | BP |
| 01/14/2026 09:18:37 | TJ-01 | 10 | 47 | 10-00047 | 33083342AAF102800000002F | E28011912000005A1C007ACD | OK | BP |
| 01/14/2026 09:18:48 | TJ-01 | 10 | 48 | 10-00048 | 33083342AAF1028000000030 | E28011912000005A1C007D3A | OK | BP |
| 01/14/2026 09:18:54 | TJ-01 | 10 | 49 | 10-00049 | 33083342AAF1028000000031 | E28011912000005A1C007D42 | OK | BP |
| 01/14/2026 09:19:03 | TJ-01 | 10 | 50 | 10-00050 | 33083342AAF1028000000032 | E28011912000005A1C007D63 | OK | BP |
| 01/14/2026 09:19:11 | TJ-01 | 10 | 51 | 10-00051 | 33083342AAF1028000000033 | E28011912000005A1C007E3B | OK | BP |
| 01/14/2026 09:19:20 | TJ-01 | 10 | 52 | 10-00052 | 33083342AAF1028000000034 | E28011912000005A1C007F54 | OK | BP |
| 01/14/2026 09:19:30 | TJ-01 | 10 | 53 | 10-00053 | 33083342AAF1028000000035 | E28011912000005A1C008038 | OK | BP |
| 01/14/2026 09:19:39 | TJ-01 | 10 | 54 | 10-00054 | 33083342AAF1028000000036 | E28011912000005A1C00817A | OK | BP |
| 01/14/2026 09:19:48 | TJ-01 | 10 | 55 | 10-00055 | 33083342AAF1028000000037 | E28011912000005A1C008221 | OK | BP |
| 01/14/2026 09:19:57 | TJ-01 | 10 | 56 | 10-00056 | 33083342AAF1028000000038 | E28011912000005A1C008472 | OK | BP |
| 01/14/2026 09:20:08 | TJ-01 | 10 | 57 | 10-00057 | 33083342AAF1028000000039 | E28011912000005A1C008753 | OK | BP |
| 01/14/2026 09:20:14 | TJ-01 | 10 | 58 | 10-00058 | 33083342AAF102800000003A | E28011912000005A1C008771 | OK | BP |
| 01/14/2026 09:20:23 | TJ-01 | 10 | 59 | 10-00059 | 33083342AAF102800000003B | E28011912000005A1C008A84 | OK | BP |

… (1,473 more rows in the original file)
