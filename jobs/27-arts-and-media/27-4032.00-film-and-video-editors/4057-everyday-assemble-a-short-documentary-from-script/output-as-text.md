# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CORNICE\_ASM\_v1\_260717.xml

[Open the file](output/CORNICE_ASM_v1_260717.xml) · XML, 455 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE xmeml>
<xmeml version="4">
  <sequence id="CORNICE_ASM_v1_260717">
    <name>CORNICE_ASM_v1_260717</name>
    <duration>14522</duration>
    <rate>
      <timebase>24</timebase>
      <ntsc>TRUE</ntsc>
    </rate>
    <in>-1</in>
    <out>-1</out>
    <timecode>
      <rate>
        <timebase>24</timebase>
        <ntsc>TRUE</ntsc>
      </rate>
      <string>00:59:50:00</string>
      <frame>86160</frame>
      <displayformat>NDF</displayformat>
    </timecode>
    <media>
      <video>
        <format>
          <samplecharacteristics>
            <rate>
              <timebase>24</timebase>
              <ntsc>TRUE</ntsc>
            </rate>
            <width>1920</width>
            <height>1080</height>
            <anamorphic>FALSE</anamorphic>
            <pixelaspectratio>square</pixelaspectratio>
            <fielddominance>none</fielddominance>
            <colordepth>24</colordepth>
          </samplecharacteristics>
        </format>
        <track>
          <generatoritem id="clipitem-001-V1">
            <name>CARD_00_SLATE</name>
            <duration>240</duration>
            <rate>
              <timebase>24</timebase>
              <ntsc>TRUE</ntsc>
            </rate>
            <in>0</in>
            <out>192</out>
            <start>0</start>
            <end>192</end>
            <enabled>TRUE</enabled>
            <anamorphic>FALSE</anamorphic>
            <alphatype>black</alphatype>
            <effect>
              <name>Text</name>
              <effectid>Text</effectid>
              <effectcategory>Text</effectcategory>
              <effecttype>generator</effecttype>
              <mediatype>video</mediatype>
              <parameter>
                <parameterid>str</parameterid>
                <name>Text</name>
                <value>THE CORNICE ON COLERICK STREET&#13;Assembly v1&#13;July 17, 2026&#13;Total running time 00:09:55:02</value>
              </parameter>
              <parameter>
                <parameterid>fontname</parameterid>
                <name>Font</name>
                <value>Arial</value>
              </parameter>
              <parameter>
                <parameterid>fontsize</parameterid>
                <name>Size</name>
                <valuemin>0</valuemin>
                <valuemax>1000</valuemax>
                <value>48</value>
              </parameter>
              <parameter>
                <parameterid>fontstyle</parameterid>
                <name>Style</name>
                <valuemin>1</valuemin>
                <valuemax>4</valuemax>
                <value>1</value>
              </parameter>
              <parameter>
                <parameterid>fontalign</parameterid>
                <name>Alignment</name>
                <valuemin>1</valuemin>
                <valuemax>3</valuemax>
                <value>2</value>
              </parameter>
              <parameter>
                <parameterid>fontcolor</parameterid>
                <name>Font Color</name>
                <value>
                  <alpha>255</alpha>
                  <red>255</red>
                  <green>255</green>
                  <blue>255</blue>
                </value>
              </parameter>
              <parameter>
                <parameterid>origin</parameterid>
                <name>Origin</name>
                <value>
                  <horiz>0</horiz>
                  <vert>0</vert>
                </value>
              </parameter>
              <parameter>
                <parameterid>leading</parameterid>
                <name>Leading</name>
                <valuemin>-100</valuemin>
                <valuemax>100</valuemax>
                <value>0</value>
              </parameter>
            </effect>
            <sourcetrack>
              <mediatype>video</mediatype>
            </sourcetrack>
          </generatoritem>
          <clipitem id="clipitem-004-V1">
            <masterclipid>masterclip-1</masterclipid>
            <name>A002C002_260624.MXF</name>
            <enabled>TRUE</enabled>
            <duration>4186</duration>
            <rate>
              <timebase>24</timebase>
              <ntsc>TRUE</ntsc>
            </rate>
            <start>336</start>
            <end>796</end>
            <in>921</in>
            <out>1381</out>
            <alphatype>none</alphatype>
            <pixelaspectratio>square</pixelaspectratio>
            <anamorphic>FALSE</anamorphic>
            <file id="file-1">
              <name>A002C002_260624.MXF</name>
              <pathurl>file://localhost/A_CAM/A002C002_260624.MXF</pathurl>
              <rate>
                <timebase>24</timebase>
                <ntsc>TRUE</ntsc>
              </rate>
              <duration>4186</duration>
              <timecode>
                <rate>
                  <timebase>24</timebase>
                  <ntsc>TRUE</ntsc>
                </rate>
                <string>09:41:18:03</string>
                <frame>837075</frame>
                <displayformat>NDF</displayformat>
              </timecode>
              <media>
                <video>
                  <duration>4186</duration>
                  <samplecharacteristics>
                    <rate>
                      <timebase>24</timebase>
                      <ntsc>TRUE</ntsc>
                    </rate>
                    <width>3840</width>
                    <height>2160</height>
                    <anamorphic>FALSE</anamorphic>
                    <pixelaspectratio>square</pixelaspectratio>
                    <fielddominance>none</fielddominance>
                  </samplecharacteristics>
                </video>
                <audio>
                  <samplecharacteristics>
                    <depth>16</depth>
                    <samplerate>48000</samplerate>
                  </samplecharacteristics>
                  <channelcount>1</channelcount>
                  <audiochannel>
                    <sourcechannel>1</sourcechannel>
                  </audiochannel>
                </audio>
                <audio>
                  <samplecharacteristics>
                    <depth>16</depth>
                    <samplerate>48000</samplerate>
                  </samplecharacteristics>
                  <channelcount>1</channelcount>
                  <audiochannel>
                    <sourcechannel>2</sourcechannel>
                  </audiochannel>
                </audio>
              </media>
            </file>
            <filter>
              <effect>
                <name>Basic Motion</name>
                <effectid>basic</effectid>
                <effectcategory>motion</effectcategory>
                <effecttype>motion</effecttype>
                <mediatype>video</mediatype>
                <parameter>
                  <parameterid>scale</parameterid>
                  <name>Scale</name>
                  <valuemin>0</valuemin>
                  <valuemax>1000</valuemax>
                  <value>50</value>
                </parameter>
                <parameter>
                  <parameterid>rotation</parameterid>
                  <name>Rotation</name>
                  <valuemin>-8640</valuemin>
                  <valuemax>8640</valuemax>
                  <value>0</value>
                </parameter>
                <parameter>
                  <parameterid>center</parameterid>
                  <name>Center</name>
                  <value>
                    <horiz>0</horiz>
                    <vert>0</vert>
                  </value>
                </parameter>
                <parameter>
                  <parameterid>centerOffset</parameterid>
                  <name>Anchor Point</name>
                  <value>
                    <horiz>0</horiz>
                    <vert>0</vert>
                  </value>
                </parameter>
              </effect>
            </filter>
            <sourcetrack>
              <mediatype>video</mediatype>
            </sourcetrack>
            <link>
              <linkclipref>clipitem-004-V1</linkclipref>
              <mediatype>video</mediatype>
              <trackindex>1</trackindex>
              <clipindex>2</clipindex>
            </link>
            <link>
              <linkclipref>clipitem-004-A1</linkclipref>
              <mediatype>audio</mediatype>
              <trackindex>1</trackindex>
              <clipindex>1</clipindex>
              <groupindex>1</groupindex>
            </link>
            <link>
              <linkclipref>clipitem-004-A2</linkclipref>
              <mediatype>audio</mediatype>
              <trackindex>2</trackindex>
              <clipindex>1</clipindex>
              <groupindex>1</groupindex>
            </link>
          </clipitem>
          <clipitem id="clipitem-005-V1">
            <masterclipid>masterclip-2</masterclipid>
            <name>A003C002_260625.MXF</name>
            <enabled>TRUE</enabled>
            <duration>3886</duration>
            <rate>
              <timebase>24</timebase>
              <ntsc>TRUE</ntsc>
            </rate>
            <start>796</start>
            <end>1134</end>
            <in>1079</in>
            <out>1417</out>
            <alphatype>none</alphatype>
            <pixelaspectratio>square</pixelaspectratio>
            <anamorphic>FALSE</anamorphic>
            <file id="file-2">
              <name>A003C002_260625.MXF</name>
              <pathurl>file://localhost/A_CAM/A003C002_260625.MXF</pathurl>
              <rate>
                <timebase>24</timebase>
                <ntsc>TRUE</ntsc>
              </rate>
              <duration>3886</duration>
              <timecode>
                <rate>
                  <timebase>24</timebase>
                  <ntsc>TRUE</ntsc>
                </rate>
                <string>10:08:52:07</string>
                <frame>876775</frame>
                <displayformat>NDF</displayformat>
              </timecode>
              <media>
                <video>
                  <duration>3886</duration>
                  <samplecharacteristics>
                    <rate>
                      <timebase>24</timebase>
                      <ntsc>TRUE</ntsc>
                    </rate>
                    <width>3840</width>
                    <height>2160</height>
                    <anamorphic>FALSE</anamorphic>
                    <pixelaspectratio>square</pixelaspectratio>
                    <fielddominance>none</fielddominance>
                  </samplecharacteristics>
                </video>
                <audio>
                  <samplecharacteristics>
                    <depth>16</depth>
                    <samplerate>48000</samplerate>
                  </samplecharacteristics>
                  <channelcount>1</channelcount>
                  <audiochannel>
                    <sourcechannel>1</sourcechannel>
                  </audiochannel>
                </audio>
                <audio>
                  <samplecharacteristics>
                    <depth>16</depth>
                    <samplerate>48000</samplerate>
                  </samplecharacteristics>
                  <channelcount>1</channelcount>
                  <audiochannel>
                    <sourcechannel>2</sourcechannel>
                  </audiochannel>
                </audio>
              </media>
            </file>
            <filter>
              <effect>
                <name>Basic Motion</name>
                <effectid>basic</effectid>
                <effectcategory>motion</effectcategory>
                <effecttype>motion</effecttype>
                <mediatype>video</mediatype>
                <parameter>
                  <parameterid>scale</parameterid>
                  <name>Scale</name>
                  <valuemin>0</valuemin>
                  <valuemax>1000</valuemax>
                  <value>50</value>
                </parameter>

… (the rest is in the original file)
```

## CORNICE\_ASM\_v1\_260717\_cutlist.xlsx

[Open the file](output/CORNICE_ASM_v1_260717_cutlist.xlsx) · Excel workbook, 15 KB

**Sheet: Cut list**

| Event | Script block | Track | Source file | Source in | Source out | Record in | Record out | Duration | Shot number or first words |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Slate | V1 | CARD\_00\_SLATE |   |   | 00:59:50:00 | 00:59:58:00 | 00:00:08:00 | Card: THE CORNICE ON COLERICK STREET / Assembly v1 / July 17, 2026 / Total running time 00:09:55:02 |
| 2 | 1 | V2 | B002C026\_260609.MXF | 11:17:35:02 | 11:17:39:02 | 01:00:00:00 | 01:00:04:00 | 00:00:04:00 | #31 Hammer closes the seam on the stake |
| 3 | 1 | A4 | B002C026\_260609.MXF | 11:17:35:02 | 11:17:39:02 | 01:00:00:00 | 01:00:04:00 | 00:00:04:00 | #31 camera sound, NAT FULL |
| 4 | 2 | V1, A1, A2 | A002C002\_260624.MXF | 09:41:56:12 | 09:42:15:16 | 01:00:04:00 | 01:00:23:04 | 00:00:19:04 | “Most people never look up. They see…” |
| 5 | 3 | V1, A1, A2 | A003C002\_260625.MXF | 10:09:37:06 | 10:09:51:08 | 01:00:23:04 | 01:00:37:06 | 00:00:14:02 | “I grew up six blocks from here…” |
| 6 | 3 | V2 | B001C012\_260602.MXF | 09:02:39:14 | 09:02:44:08 | 01:00:28:14 | 01:00:33:08 | 00:00:04:18 | #6 Run of cornices down the block, compressed |
| 7 | 4 | V1 | CARD\_01\_TITLE |   |   | 01:00:37:06 | 01:00:42:06 | 00:00:05:00 | Card: THE CORNICE ON COLERICK STREET |
| 8 | 5 | V1 | CARD\_02\_BLOCK |   |   | 01:00:42:06 | 01:00:45:06 | 00:00:03:00 | Card: THE BLOCK |
| 9 | 6 | V2 | NSPTW\_ARCH\_003.tif |   |   | 01:00:45:06 | 01:00:51:15 | 00:00:06:09 | ARCH\_003 Colerick St looking east, c. 1911, glass plate |
| 10 | 6 | A3 | VO\_JROBERTSON\_260707.WAV | 14:05:31:05 | 14:05:46:20 | 01:00:45:06 | 01:01:00:21 | 00:00:15:15 | N1 “In the eighteen nineties, builders put up…” |
| 11 | 6 | V2 | NSPTW\_ARCH\_011.tif |   |   | 01:00:51:15 | 01:00:55:07 | 00:00:03:16 | ARCH\_011 Cornice page from sheet metal catalogue, 1902 |
| 12 | 6 | V2 | B001C001\_260602.MXF | 08:06:41:04 | 08:06:46:18 | 01:00:55:07 | 01:01:00:21 | 00:00:05:14 | #1 Colerick St, whole block looking east, early light |
| 13 | 7 | V1, A1, A2 | A001C002\_260623.MXF | 14:12:29:22 | 14:12:46:09 | 01:01:00:21 | 01:01:17:08 | 00:00:16:11 | “I've been in this house since nineteen…” |
| 14 | 7 | V2 | JONES\_FAMILY\_022.tif |   |   | 01:01:04:22 | 01:01:12:23 | 00:00:08:01 | ARCH\_022 Nancy Jones and husband on the steps of 2218, 1978 |
| 15 | 7 | V2 | B001C017\_260602.MXF | 09:30:54:04 | 09:30:58:13 | 01:01:12:23 | 01:01:17:08 | 00:00:04:09 | #8 NJ sweeping the stoop |
| 16 | 8 | V2 | B001C014\_260602.MXF | 09:16:56:03 | 09:17:00:15 | 01:01:17:08 | 01:01:21:20 | 00:00:04:12 | #7 No. 2226, cornice gone, plywood patch |
| 17 | 8 | A3 | VO\_JROBERTSON\_260707.WAV | 14:06:41:11 | 14:06:48:22 | 01:01:17:08 | 01:01:24:19 | 00:00:07:11 | N2 “A hundred and thirty years later, a…” |
| 18 | 8 | V2 | B001C005\_260602.MXF | 08:20:49:21 | 08:20:52:20 | 01:01:21:20 | 01:01:24:19 | 00:00:02:23 | #2 Tilt up front of 2218, door to cornice |
| 19 | 9 | V1, A1, A2 | A002C002\_260624.MXF | 09:42:28:16 | 09:42:42:07 | 01:01:24:19 | 01:01:38:10 | 00:00:13:15 | “It's doing two jobs. It dresses up…” |
| 20 | 9 | V2 | B001C042\_260602.MXF | 11:07:38:13 | 11:07:49:12 | 01:01:27:11 | 01:01:38:10 | 00:00:10:23 | #18 Exposed joist ends and wet brick, pan L-R |
| 21 | 9 | V1, A1, A2 | A002C002\_260624.MXF | 09:42:50:22 | 09:43:03:19 | 01:01:38:10 | 01:01:51:07 | 00:00:12:21 | “Once a seam opens up, the water…” |
| 22 | 9 | V2 | B001C008\_260602.MXF | 08:35:42:00 | 08:35:50:20 | 01:01:38:10 | 01:01:47:06 | 00:00:08:20 | #3 Rust hole and open seam in old cornice |
| 23 | 9 | V2 | B001C011\_260602.MXF | 08:57:37:13 | 08:57:41:14 | 01:01:47:06 | 01:01:51:07 | 00:00:04:01 | #5 Pigeon goes in and out of gap behind cornice |
| 24 | 10 | V1, A1, A2 | A001C002\_260623.MXF | 14:13:14:05 | 14:13:25:03 | 01:01:51:07 | 01:02:02:05 | 00:00:10:22 | “It was a stain in the front…” |
| 25 | 10 | V2 | B001C009\_260602.MXF | 08:46:26:18 | 08:46:31:02 | 01:01:57:21 | 01:02:02:05 | 00:00:04:08 | #4 Paint peeling off bracket, water stain below |
| 26 | 10 | V1, A1, A2 | A001C002\_260623.MXF | 14:13:30:18 | 14:13:39:13 | 01:02:02:05 | 01:02:11:00 | 00:00:08:19 | “One fellow wanted to tear the whole…” |
| 27 | 11 | V1 | CARD\_03\_DOWN |   |   | 01:02:11:00 | 01:02:14:00 | 00:00:03:00 | Card: TAKING IT DOWN |
| 28 | 12 | V2 | B001C029\_260602.MXF | 10:15:06:23 | 10:15:09:23 | 01:02:14:00 | 01:02:17:00 | 00:00:03:00 | #12 Pry bar lifts old nail |
| 29 | 12 | A4 | B001C029\_260602.MXF | 10:15:06:23 | 10:15:09:23 | 01:02:14:00 | 01:02:17:00 | 00:00:03:00 | #12 camera sound, NAT FULL |
| 30 | 13 | V2 | B001C023\_260602.MXF | 09:46:35:03 | 09:46:42:11 | 01:02:17:00 | 01:02:24:08 | 00:00:07:08 | #10 Scaffold going up, crew passes planks |
| 31 | 13 | A3 | VO\_JROBERTSON\_260707.WAV | 14:07:29:23 | 14:07:40:16 | 01:02:17:00 | 01:02:27:17 | 00:00:10:17 | N3 “In June, a crew of instructors and…” |
| 32 | 13 | V2 | B001C025\_260602.MXF | 09:59:13:21 | 09:59:17:06 | 01:02:24:08 | 01:02:27:17 | 00:00:03:09 | #11 DS and TJ climb scaffold, from below |
| 33 | 14 | V1, A1, A2 | A002C005\_260624.MXF | 13:28:22:23 | 13:28:44:18 | 01:02:27:17 | 01:02:49:12 | 00:00:21:19 | “Before anybody picks up a pry bar…” |
| 34 | 14 | V2 | B001C031\_260602.MXF | 10:28:53:20 | 10:29:00:19 | 01:02:42:13 | 01:02:49:12 | 00:00:06:23 | #13 Plastic down, respirators on, HEPA vac running |
| 35 | 15 | V1, A1, A2 | A003C002\_260625.MXF | 10:09:58:16 | 10:10:13:23 | 01:02:49:12 | 01:03:04:19 | 00:00:15:07 | “The first time up there I was…” |
| 36 | 15 | V1, A1, A2 | A003C002\_260625.MXF | 10:10:20:00 | 10:10:29:06 | 01:03:04:19 | 01:03:14:01 | 00:00:09:06 | “When the first piece came loose in…” |
| 37 | 15 | V2 | B001C033\_260602.MXF | 10:35:20:17 | 10:35:29:23 | 01:03:04:19 | 01:03:14:01 | 00:00:09:06 | #14 First section comes loose, DS takes the weight |
| 38 | 16 | V1, A1, A2 | A002C002\_260624.MXF | 09:43:33:21 | 09:43:51:09 | 01:03:14:01 | 01:03:31:13 | 00:00:17:12 | “You don't rip it off. You find…” |
| 39 | 16 | V2 | B001C035\_260602.MXF | 10:41:03:07 | 10:41:15:14 | 01:03:14:01 | 01:03:26:08 | 00:00:12:07 | #15 Section lowered on rope, from sidewalk |
| 40 | 17 | V1, A1, A2 | A002C005\_260624.MXF | 13:29:03:14 | 13:29:19:08 | 01:03:31:13 | 01:03:47:07 | 00:00:15:18 | “Everything that comes off gets a number…” |
| 41 | 17 | V2 | B001C038\_260602.MXF | 10:47:22:08 | 10:47:30:16 | 01:03:31:13 | 01:03:39:21 | 00:00:08:08 | #16 Tape number goes on back of piece |
| 42 | 17 | V2 | B003C001\_260610.MXF | 07:48:40:19 | 07:48:48:05 | 01:03:39:21 | 01:03:47:07 | 00:00:07:10 | #33 Old brackets on sawhorses, chalk numbers, slide |
| 43 | 17 | V1, A1, A2 | A002C005\_260624.MXF | 13:29:28:08 | 13:29:35:10 | 01:03:47:07 | 01:03:54:09 | 00:00:07:02 | “If you mix them up on the…” |
| 44 | 17 | V2 | B001C039\_260602.MXF | 10:55:14:04 | 10:55:21:06 | 01:03:47:07 | 01:03:54:09 | 00:00:07:02 | #17 Sections loaded on truck, strapped |
| 45 | 18 | V1 | CARD\_04\_SHOP |   |   | 01:03:54:09 | 01:03:57:09 | 00:00:03:00 | Card: THE SHOP |
| 46 | 19 | V2 | B002C010\_260609.MXF | 10:15:23:20 | 10:15:27:20 | 01:03:57:09 | 01:04:01:09 | 00:00:04:00 | #25 Brake leaf comes up, bend forms |
| 47 | 19 | A4 | B002C010\_260609.MXF | 10:15:23:20 | 10:15:27:20 | 01:03:57:09 | 01:04:01:09 | 00:00:04:00 | #25 camera sound, NAT FULL |
| 48 | 20 | V2 | B002C001\_260609.MXF | 09:12:15:19 | 09:12:21:10 | 01:04:01:09 | 01:04:07:00 | 00:00:05:15 | #19 Shop exterior, roll-up door opens |
| 49 | 20 | A3 | VO\_JROBERTSON\_260707.WAV | 14:08:36:07 | 14:08:46:03 | 01:04:01:09 | 01:04:11:05 | 00:00:09:20 | N4 “Back at the shop, the old cornice…” |
| 50 | 20 | V2 | B002C004\_260609.MXF | 09:26:47:05 | 09:26:51:10 | 01:04:07:00 | 01:04:11:05 | 00:00:04:05 | #20 Flat galvanized sheet slides onto bench |
| 51 | 21 | V1, A1, A2 | A002C003\_260624.MXF | 09:46:01:12 | 09:46:19:19 | 01:04:11:05 | 01:04:29:12 | 00:00:18:07 | “Every one of these has its own…” |
| 52 | 21 | V2 | B002C005\_260609.MXF | 09:40:49:22 | 09:40:54:15 | 01:04:21:22 | 01:04:26:15 | 00:00:04:17 | #21 Contour gauge pressed on old molding |
| 53 | 21 | V2 | B002C006\_260609.MXF | 09:53:32:00 | 09:53:34:09 | 01:04:26:15 | 01:04:29:00 | 00:00:02:09 | #22 RB draws profile full size on board |
| 54 | 21 | V2 | B002C007\_260609.MXF | 10:06:11:22 | 10:06:13:23 | 01:04:29:00 | 01:04:31:01 | 00:00:02:01 | #23 Template scribed onto sheet |
| 55 | 21 | V1, A1, A2 | A002C003\_260624.MXF | 09:46:32:23 | 09:46:46:13 | 01:04:29:12 | 01:04:43:02 | 00:00:13:14 | “Then it's layout, it's snips, and it's…” |
| 56 | 21 | V2 | B002C009\_260609.MXF | 10:10:45:23 | 10:10:48:07 | 01:04:31:01 | 01:04:33:09 | 00:00:02:08 | #24 Snips along the scribe line |
| 57 | 22 | V1, A1, A2 | A003C002\_260625.MXF | 10:10:58:03 | 10:11:14:06 | 01:04:43:02 | 01:04:59:05 | 00:00:16:03 | “The brake looks easy when Roger does…” |
| 58 | 22 | V2 | B002C017\_260609.MXF | 10:42:05:16 | 10:42:11:08 | 01:04:47:20 | 01:04:53:12 | 00:00:05:16 | #27 DS on the brake, RB watching |
| 59 | 23 | V1, A1, A2 | A002C003\_260624.MXF | 09:47:10:08 | 09:47:28:08 | 01:04:59:05 | 01:05:17:05 | 00:00:18:00 | “With solder, you're not painting it on…” |

… (53 more rows in the original file)
