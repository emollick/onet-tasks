# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-041\_Letter\_to\_Laura\_Simpson.docx

[Open the file](output/26-041_Letter_to_Laura_Simpson.docx) · Word document, 38 KB

**Dequindre Exhibit Works LLC**

Detroit, Michigan

October 16, 2026

Laura Simpson, Director of Exhibitions  
Caniff Street Museum of Work and Migration  
Hamtramck, Michigan

**Second Shift: request to deliver Leave Your Story after opening, and what we need from you**

Dear Laura,

Five of the six stations will be ready for your testing on February 1 and open on March 20, Set the Table and the stamping press among them. I am asking for the Museum's written consent to deliver the sixth, Leave Your Story, after opening and no later than June 30, 2027. The price does not change. A finished graphic panel will stand in its place until then. This letter is our written request under section B.9(b) of Exhibit B.

The reason is time. Six stations in three languages, each fully usable by a visitor who cannot see the screen, need more programming hours than we have before February. I would rather move one than deliver six unfinished. I chose this one because your school groups need Set the Table, and because recording visitors needs the most care.

You asked who hears a recording before the public does. Only Grace, and one other person you name. A recording stays on the station until one of them collects it and listens at a desk in your offices. Nothing is used until it is approved, and any recording can be deleted on request.

Here is what we need, all of it people's time and none of it money:

| **What we need**                                                                                                                                                                                                 | **From**                           | **By**      |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|-------------|
| Listen to a short sample of the computer's Arabic voice, which we will email on October 20, and tell us if visitors will understand it easily.                                                                   | Dr. Saleh                          | Fri, Oct 23 |
| One hour to try a correction with us: change a line in Excel, swap a photo, and read one Bangla sentence into an office computer.                                                                                | Grace, Tunde, a Bangla reader      | Fri, Oct 23 |
| Put Leave Your Story in the board's papers for November 17.                                                                                                                                                      | You                                | Tue, Nov 10 |
| Send us the board's written answer.                                                                                                                                                                              | You                                | Wed, Nov 18 |
| Name the second person who may hear recordings, and agree with us how recordings travel from the gallery to Grace's desk.                                                                                        | You, Tunde                         | Wed, Nov 18 |
| Agree in writing that names and clerk's remarks on the ledger cards are read aloud as written, in an English voice, in all three languages. Everything around them will be in the visitor's language.            | You                                | Wed, Nov 18 |
| Name two colleagues who will read Bangla corrections aloud after opening, a few minutes each time. No Bangla voice works without the internet.                                                                   | Grace                              | Wed, Nov 18 |
| Final, approved Arabic and Bangla for every station, plus 287 place, department and job names from the ledger. About a fifth of the wording is approved today. The Bangla goes to the recording studio that day. | Grace, front desk staff, Dr. Saleh | Fri, Dec 4  |

The December date matters most. If the wording is late, the recordings are late, and the stations will not be ready in Bangla. After opening, Grace will make corrections herself, in Excel, the same day.

We will also reinstall your seven gallery computers with a newer Windows, at our cost, because the one on them stops getting security updates before opening. Tunde has agreed. Please call me with any questions.

Sincerely,

Steven Carter  
Principal, Dequindre Exhibit Works LLC

## 26-041\_Toolset\_Decision\_Memo.docx

[Open the file](output/26-041_Toolset_Decision_Memo.docx) · Word document, 123 KB

**Toolset for 26-041, Second Shift**

To: Steven Carter From: Interface design Date: October 16, 2026 Work order: DXW-2291

#### Decision

**Build all six stations in web (TypeScript and Svelte). Run them in Microsoft Edge on the museum's own kiosks, reinstalled with Windows 11 IoT Enterprise LTSC 2024. Open with five. Leave Your Story follows by June 30, 2027, if the museum agrees.**

You are right to want one toolset, but it should not be Unity. Minh is right about web, but the press does not need Unity either. With Leave Your Story moved, the job fits with 12 hours spare out of 470 and \$1,003 left of \$5,320. That is thin, and nothing else on the table fits at all.

I need four things from you:

- **Sign the letter to Laura today.** It is also our formal request under B.9(b), which must reach her by November 20. Her board papers close November 10.

- **Approve \$644 for seven Windows licenses now.** Every route needs them. Keoni confirms the support date first.

- **Find 9 hours of Minh's time next week** for the checks at the end of this memo. Theresa's table starts October 26.

- **Have Theresa hold about 90 of Minh's hours** between March 22 and June 30 for Leave Your Story.

#### Station by station

| **Station**                        | **Built in**                                                                   | **Runs on**                                                                                | **Speaks**                                                                                                                  | **What the museum edits**                                                              |
|------------------------------------|--------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| **All six**                        | TypeScript and Svelte                                                          | Edge, full screen, Windows 11 IoT LTSC 2024. Pages stored on the kiosk. No network needed. | English and Arabic: the voices already on the kiosk. Bangla: studio recordings.                                             | One Excel workbook, a photo folder and a Bangla sound folder on the gallery file share |
| 1 Who Lived on This Block          | As above                                                                       | K1, 4K                                                                                     | As above                                                                                                                    | House stories, addresses, pictures                                                     |
| 2 Shop Floor Voices                | As above, timed captions                                                       | K2                                                                                         | Titles and introductions as above. Histories play as recorded, captioned in all three.                                      | Titles, introductions, photos, caption files                                           |
| 3 Names in the Ledger              | As above. Whole ledger loaded, searched on the kiosk                           | K3                                                                                         | Labels, places, departments and jobs in the visitor's language. Names and clerk's remarks as written, in the English voice. | Grace's own ledger workbook, and the eight panels                                      |
| 4 Set the Table                    | As above                                                                       | K4                                                                                         | As above                                                                                                                    | Dishes, clues, facts, pictures                                                         |
| 5 The Stamping Press               | As above, plus three.js. 3D drawn at 1920 x 1080, text laid over it at full 4K | K5, 4K                                                                                     | As above, including a spoken description of each side of the press                                                          | Labels and text. Not the model.                                                        |
| 6 Leave Your Story (after Opening) | As above                                                                       | K6 with microphone. Recordings wait on K6 until staff collect them.                        | As above. The consent text is read aloud in full.                                                                           | The ten questions                                                                      |

**How Grace makes a change.** She edits a row in Excel, in three languages, and saves. If the Bangla changed, a front desk colleague reads the new line into an office PC and saves the sound file. The stations copy from the share at start-up and every hour, so it shows the same day. A row goes live only when all three languages and the Bangla sound are there. Until then the old one stays up. That rule is how corrections keep to B.7(c). If the share is down, the stations run on the last good copy.

#### What changed the answer

**The press is limited by pixels, not by the browser.** Minh's Unity runs on the kiosk were drawn at 1920 x 1080, a quarter of the panel. His web runs were drawn at full 4K. His 4K Unity run was on his desktop. When Keoni swapped an HDMI extender on September 24, the web press dropped to 1080p for 23 minutes and ran at 59.

(picture)

From the graphics load in those runs I estimate Unity at 4K on this kiosk at about 21 frames a second, so it would fail too. Either tool has to draw the press at 1080p and lay sharp text over it. Exhibit B allows that: only the text must be at native resolution. Once both do it, speed no longer favors Unity.

**Keoni's Windows stops too soon.** Ten years of patches belongs to the IoT edition. The museum has the plain one, which stops January 12, 2027, before we open. The \$68 Windows 10 IoT upgrade stops January 13, 2032, eleven weeks short of B.6(a). Windows 11 IoT LTSC 2024 runs to October 2034. It means wiping every unit; Tunde has agreed to that.

**The Bangla voice Minh liked is an online voice.** The gallery has no internet, so it would be silent. There is no offline Bangla voice on the kiosk. There is an offline Arabic one, and three English. So Bangla must be recorded.

**Unity spells Bangla wrong.** In Minh's screen grab the vowel signs sit in the wrong places and joined letters have come apart. No characters are missing, which is why it looked fine. A Bangla reader would see it at once. B.3(b) rules it out as it stands.

#### Does it fit, and what gives

Hours are Minh's estimates times how his jobs have really come out: 1.15 on web, 1.50 on the two Unity jobs since R.H. left.

|                                                  | **Web, all six** | **Unity, all six** | **Web + Unity press** | **Flutter** | **Paneo** |
|--------------------------------------------------|------------------|--------------------|-----------------------|-------------|-----------|
| Needed by January 29, six stations               | 547              | 831                | 655                   | 975         | 437       |
| Needed, Leave Your Story later                   | 458              | 717                | 565                   | 849         | 351       |
| Have (Jordan counted only on tools Jordan knows) | 470              | 364                | 470                   | 364         | 470       |
| **Spare (short), Leave Your Story later**        | **12**           | **(353)**          | **(95)**              | **(485)**   | **119**   |
| Allowance left (over)                            | \$1,003          | (\$1,402)          | (\$1,402)             | \$1,003     | (\$8,465) |
| Cost to us, all in, to March 2032                | \$36,066         | \$74,091           | \$54,319              | \$82,612    | \$40,307  |
| Cost to the museum after our warranty            | \$0              | \$9,240            | \$9,240               | \$0         | \$4,752   |

Cost to us includes buying hours from Halyard wherever we are short. Paneo's spare hours are not real: its estimate leaves out keypad and speech, because it has neither.

**Leave Your Story gives.** Six stations in web are 77 hours short. Exhibit B lets only station 4 or station 6 come late. Moving Set the Table leaves us 25 hours short, and Laura's school groups need it. Moving Leave Your Story leaves 12 spare. It also has an open question the others do not: gallery machines cannot write to the office side, so Tunde has to agree how recordings reach Grace's desk. Access and languages cannot give; B.2(d) and B.3(a) forbid it. The other way out is Halyard: 117 hours with their learning week, \$11,153.

**Only Bangla goes to the studio.** Of the \$5,320: Windows \$644, Bangla recording \$3,423, graphic panel in place of station 6 about \$250. Recording all three languages would put us \$3,926 over. The studio needs final Bangla by December 4 and delivers in 12 working days, just before the shop closes for Christmas. On October 6 only 78 of 388 lines were approved, so that date is in the letter.

#### Why the others lost

- **Unity for all six.** Short 353 hours, because Jordan does not write C#. Even at R.H.'s accuracy it is short 149. R.H. built Toledo and left last year. Keypad and speech would have to be written from scratch, and the seat is \$2,310 for every year anyone might open the project.

- **Unity for the press only.** The station itself is 18 hours quicker, but it needs a second 76-hour core for language, keypad and speech. Net, 95 hours short. If Unity surprised me and held full 4K on the kiosk, this would still be true.

- **Paneo.** Jordan is right that it is quickest. It has no keypad control and no speech, with no date for either, so it fails B.2. It also costs \$9,468 up front, and Grace would need a paid seat to fix a comma.

- **Flutter.** Text was good. Nobody here knows Dart, and it has no good 3D for the press.

- **Electron and Strapi, inside Minh's plan.** Tunde patches Windows and Edge and nothing else. Electron would go unpatched, and Strapi needs a server and database nobody would look after. Edge and the web server built into Windows are both covered by Tunde's updates, and Grace already works in Excel.

#### What could still prove me wrong

The first four are settled before Minh starts on October 26. The seven units are in our shop.

| **Check**                                                                                                                          | **By**     | **Pass**                                                 | **If it fails**                                                                                                             |
|------------------------------------------------------------------------------------------------------------------------------------|------------|----------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| **Press, real conditions.** 1080p 3D under 4K text, Windows 11, ten hours, doors shut. We have 23 minutes, without the text layer. | Thu Oct 22 | 5th percentile at 45 or better; touch answered in 100 ms | 1600 x 900 and Julia's 25% mesh, rerun over the weekend. Then move the text off the 3D. Not Unity: it meets the same limit. |
| **Arabic voice.** Dr. Saleh listens, network cable out.                                                                            | Fri Oct 23 | Dr. Saleh says visitors will follow it easily            | Arabic goes to the studio too. We are \$2,009 over, out of our pocket. I would pay it.                                      |
| **Windows dates.** I had no internet; they are from memory.                                                                        | Wed Oct 21 | Microsoft's page shows support past March 2032           | Do not order. Nothing else quoted works.                                                                                    |
| **Grace's route.** One text, one photo, one Bangla recording, office to kiosk.                                                     | Fri Oct 23 | All three appear after a restart                         | USB stick until Tunde opens the route                                                                                       |
| **Board consent.**                                                                                                                 | Tue Nov 17 | Written yes                                              | Halyard from November 18. We are \$9,900 over.                                                                              |
| **Pace.** Core and press both working.                                                                                             | Fri Dec 4  | Running together on K5                                   | Halyard for 80 hours, \$7,600                                                                                               |

**The ledger cards need Laura's agreement.** B.2(b) wants speech in the visitor's language; B.3(c) says card entries stay as written. I read that as: names and 1,930 clerk's remarks are read in an English voice for everyone. Nobody could record them all, so I want it in writing. Minh also has to make a name typed on the Bangla or Arabic keyboard find a card in Roman letters. I do not think his 74 hours include that.

**Two risks stay with us.** The hours hold only while web overruns stay under 1.18; Minh's worst web job ran 1.17. And Edge will update itself under the stations for five years. We keep to standard browser features, and Tunde can hold a version back if one breaks something.

**Assumed:** the \$250 panel; Flutter overrunning as Unity does; about 540 extra Bangla words for ledger places, jobs and numbers; Jordan building Shop Floor Voices and Set the Table at Minh's web accuracy; Keoni's time to reinstall seven units, which is in nobody's table. I left warranty labor at zero because the files give no basis for a figure. The money and hours can be changed on the workbook's Inputs sheet.

## 26-041\_Toolset\_Workbook.xlsx

[Open the file](output/26-041_Toolset_Workbook.xlsx) · Excel workbook, 191 KB

**Sheet: Summary**

| 26-041 Second Shift: toolset comparison |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Goes with the decision memo, DXW-2291. Change numbers on the Inputs sheet; this page follows. |   |   |   |   |   |   |
| Plan: all six stations in web (TypeScript, Svelte) in Edge on Windows 11 IoT Enterprise LTSC 2024. |   |   |   |   |   |   |
| After Opening: S6.  Our request must reach the Museum by Nov 20, 2026. |   |   |   |   |   |   |
|   | Web, all six | Unity, all six | Web + Unity press | Flutter | Paneo | Detail on sheet |
| Exhibit B clauses that fail | 0 | 2 | 2 | 2 | 5 | Exhibit B fit |
| Hours needed by Jan 29 | 457.7 | 717 | 565 | 849 | 351 | Hours |
| Hours we have | 470 | 364 | 470 | 364 | 470 | Hours |
| Spare (short) | 12.3 | -353 | -95 | -485 | 119 | Hours |
| Allowance left (over), no contract help | 1003.45 | -1401.55 | -1401.55 | 1003.45 | -8464.55 | Allowance |
| Cost to us, all in | 36065.8 | 74090.6 | 54319.2 | 82611.6 | 40306.9 | Cost to 2032 |
| Cost to the Museum after our warranty, to March 2032 | 0 | 9240 | 9240 | 0 | 4752 | Cost to 2032 |
| Fits people, hours and money? | Yes | No | No | No | No | Both lines above zero |
| The press (station 5), frames a second, 5th percentile, floor 45 |   |   |   |   |   |   |
| Web, full 4K, closed cabinet, ten hours | 16.6 | Measured |   |   |   |   |
| Web, 1080p, same cabinet, 23 minutes | 58.43 | Measured. The plan rests on this: check 1 |   |   |   |   |
| Unity, 1080p, open bench, 28 minutes | 59.17 | Measured. Reported as 60 without saying it was 1080p |   |   |   |   |
| Unity, full 4K, kiosk | 20.9715 | Predicted, not tested |   |   |   |   |
| Web plan: how thin it is |   |   |   |   |   |   |
| Hours spare | 12.3 |   |   |   |   |   |
| Overrun it can take | 1.1809 | Minh's average is 1.15, his worst web job 1.17 |   |   |   |   |
| Allowance left | 1003.45 |   |   |   |   |   |
| ...if the Arabic voice is turned down | -2008.55 | Over, out of our pocket |   |   |   |   |
| ...if the board says no | -9899.55 | Over, out of our pocket |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow cells are yours to change. Everything else in the workbook follows from them. Blue text = typed in; black in a yellow cell = calculated from another sheet, safe to overtype. |   |   |   |
| Input | Value | Unit | Where it comes from |
| The choice that moves the plan |   |   |   |
| Station delivered after Opening | S6 | S4, S6 or None | B.9(b) allows S4 or S6, never both. Pick None to see all six on time. |
| English speech | Kiosk | Studio / Kiosk | Voice already on the machine (David, Zira, Mark), works with no network |
| Arabic speech | Kiosk | Studio / Kiosk | Voice already on the machine (Naayf, ar-SA). Dr. Saleh has to approve it. If not, change this to Studio. |
| Bangla speech | Studio | Studio / Kiosk | No Bangla voice works offline. "Kiosk" is not really available for Bangla; it is here only to show the money. |
| Dates |   |   |   |
| Build starts | 2026-10-26 |   | Work order DXW-2291 |
| Code complete | 2027-01-29 |   | 26-041\_planning, Availability |
| Opening | 2027-03-20 |   | Exhibit B.1 |
| End of Service Life | 2032-03-31 |   | Exhibit B.1 |
| End of our warranty | 2028-03-20 |   | Exhibit B.6(d), twelve months from Opening |
| Notice for a late station | 120 | days | Exhibit B.9(b) |
| Last day our request can reach the Museum | 2026-11-20 |   | Calculated. The board meets Nov 17 and its papers close a week earlier, so the working date is Nov 10. |
| Picture |   |   |   |
| Frame rate floor | 45 | fps | Exhibit B.4(b) |
| Percentile of the one-minute averages | 0.05 |   | Exhibit B.4(b) |
| Development time |   |   |   |
| Overrun, web | 1.15 | x estimate | Minh, six web jobs: actual hours over estimated hours |
| Overrun, Unity | 1.5 | x estimate | Minh, two Unity jobs since R.H. left |
| Overrun, Flutter | 1.5 | x estimate | ASSUMPTION. Nobody here has shipped Flutter. Set equal to Minh outside his daily language. |
| Overrun, Paneo | 1.3 | x estimate | Jordan, one job |
| Jordan can work on it: web | 1 | share of hours | Planning file: HTML, CSS, Svelte components |
| Jordan can work on it: Unity | 0 | share of hours | Planning file: not C# |
| Jordan can work on it: Flutter | 0 | share of hours | Planning file: not Dart |
| Jordan can work on it: Paneo | 1 | share of hours | Planning file: some Paneo |
| Cost of our development time | 58 | \$/hour | Planning file, TI, FY26 |
| Contract developer | 95 | \$/hour | Halyard, Oct 7 |
| Contract developer, minimum | 80 | hours | Halyard, Oct 7 |
| Contract developer, first week learning our code | 40 | hours | Halyard bills the first week and says it goes on learning. 40 hours taken as a week. |
| Speech |   |   |   |
| Studio narration, English | 0.24 | \$/source word | Bridgeway rate card, Oct 5 |
| Studio narration, Arabic | 0.4 | \$/source word | Bridgeway rate card, Oct 5 |
| Studio narration, Bangla | 0.46 | \$/source word | Bridgeway rate card, Oct 5 |
| Studio set-up, per language per booking | 275 | \$ | Bridgeway |
| Studio pick-up session, up to 150 words | 85 | \$ | Bridgeway. 12 working days, so it cannot meet "next opening day" |
| Different birthplaces on the ledger cards | 212 |   | Interactive Schedule, S3 |
| Different departments | 14 |   | Interactive Schedule, S3 |
| Different jobs | 61 |   | Interactive Schedule, S3 |
| Words per place, department or job | 1.5 | words | ASSUMPTION. Grace can count them from the ledger file. |
| Number words (0 to 99, hundred, thousand, a few joiners) | 110 | words | ASSUMPTION. Enough to speak years, card numbers and "{n} cards found". |
| Operating system |   |   |   |
| Units to license | 7 |   | Six stations and the spare, so the spare can be swapped in |
| Windows 11 IoT Enterprise LTSC 2024, entry tier | 92 | \$/unit | Fort Street FS-60318, valid to Nov 16 |
| Tool licenses |   |   |   |
| Unity Pro seat, one year | 2310 | \$/year | Great Lakes 26-10-0077, valid to Oct 31 |
| Right-to-left add-on for Unity | 95 | \$ once | Great Lakes |
| Paneo Creator seat | 1188 | \$/year | Paneo PS-22871, valid to Nov 29. Needed to open or edit anything. |
| Paneo Player, perpetual | 1380 | \$/device | Paneo. The subscription player is ruled out: 30-day check-in, B.5(a) and B.6(b). |
| Paneo players | 6 |   | As quoted |
| Money |   |   |   |
| Allowance in the contract price | 6500 | \$ | Planning file, Outside costs |
| Photogrammetry, paid | 760 | \$ | Planning file |
| Translation top-up, PO 1187, committed | 420 | \$ | Planning file |
| Graphic panel in place of the late station | 250 | \$ | ASSUMPTION. B.9(c) requires a finished panel. Print and mount in our own shop. |
| Museum upkeep |   |   |   |
| Text fixes a year | 43 |   | Grace, Oct 7, counted |
| Photo swaps a year | 12 |   | Grace, Oct 7, "maybe a dozen" |

… (1 more rows in the original file)

**Sheet: Performance**

| Performance: what the bench runs really measured |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B.4(b) wants the 5th percentile of one-minute averages, over a ten-hour day, on the installed Unit, in its closed cabinet, with text at the panel's own resolution. Figures are calculated from the Bench data sheet. |   |   |   |   |   |   |   |   |   |   |   |
| Run | Build | Machine | Where | Drawn at | Minutes | Average fps | 5th pct fps | GPU load | Peak °C | At or above floor? | What it tells us |
| R04 | Unity press, full mesh | K7 | Bench, open | 1920 x 1080 | 28 | 59.8286 | 59.17 | 0.7132 | 62.1 | Yes | NOT the panel's resolution. Unity default settings drew a quarter of the pixels, so the text would be soft too. 28 minutes, open bench. |
| R10 | Unity press, full mesh | Minh's desktop | Desk | 3840 x 2160 | 12 | 59.875 | 59.465 | 0.3117 | 51.1 | Yes | The demo video. Not the kiosk, so it says nothing about the kiosk. |
| R07 | Web press, full mesh | K7 | Closed cabinet | 3840 x 2160 | 577 | 17.282 | 16.6 | 0.9889 | 84.8 | No | Real conditions, full 4K. Fails. |
| R07 | Web press, full mesh, same build | K7 | Closed cabinet | 1920 x 1080 | 23 | 59.187 | 58.43 | 0.8661 | 84 | Yes | 23 minutes when the HDMI extender was swapped and the picture dropped to 1080p. Same build, hot cabinet, near 60. |
| R08 | Web press, 25% mesh | K7 | Closed cabinet | 3840 x 2160 | 180 | 18.3122 | 17.5 | 0.989 | 83.6 | No | Fewer triangles barely help. Pixels are the limit, not the mesh. |
| R01 | Web street map | K7 | Bench, open | 3840 x 2160 | 62 | 58.2242 | 57.405 | 0.6618 | 66.1 | Yes | Passes, but one hour on an open bench. Needs its ten-hour cabinet day (check 6). |
| R03 | Unity street map | K7 | Bench, open | 1920 x 1080 | 26 | 59.8269 | 59.35 | 0.3838 | 57.4 | Yes | Again a quarter of the pixels. Not comparable with R01. |
| R05 | Paneo street map | K7 | Bench, open | 3840 x 2160 | 61 | 51.3508 | 50.6 | 0.8097 | 69.4 | Yes | Passes with the least margin. 81% GPU. |
| R06 | Flutter street map | K7 | Bench, open | 3840 x 2160 | 58 | 55.2638 | 54.485 | 0.7219 | 67.4 | Yes | Passes on the bench. |
| R02 | Web ledger search | K7 | Bench, open | 1920 x 1080 | 31 | 59.7355 | 59.35 | 0.2194 | 51.5 | Yes | Passes. This panel is 1920 x 1080. |
| R09 | Web oral histories | K7 | Closed cabinet | 1920 x 1080 | 1010 | 59.7601 | 59.1 | 0.19 | 59.6 | Yes | Passes over a full night. Memory climbs, see below. |
| Why: the press is limited by pixels, and both tools hit the same wall |   |   |   |   |   |   |   |   |   |   |   |
|   | Build |   |   | Drawn at |   | fps | GPU load | Million pixels/s at full GPU |   |   |   |
|   | Web, hot cabinet |   |   | 8.2944 |   | 17.282 | 0.9889 | 144.954 |   |   | The two web rows agree although one draws four times the pixels. So it is not WebGL and not the model. |
|   | Web, hot cabinet |   |   | 2.0736 |   | 59.187 | 0.8661 | 141.706 |   |   |   |
|   | Unity, cool bench |   |   | 2.0736 |   | 59.8286 | 0.7132 | 173.946 |   |   |   |
|   | Unity at full 4K on the kiosk, predicted fps |   |   |   |   | 20.9715 |   |   |   | No | ESTIMATE, never tested. Worked from R04. Unity would need the same 1080p trick, so speed does not separate the two. |
|   | Web at 1080p, GPU to spare at 60 fps |   |   |   |   | 0.1339 |   |   |   |   | Has to cover laying 4K text over the 3D picture. Not measured yet: that is check 1. |
|   | Largest 3D picture web can hold at the floor, width |   |   |   |   | 2366 |   |   |   |   | Pixels wide at 16:9, before the cost of the text layer. 1920 leaves room. |
|   | Oral histories: memory growth, MB an hour |   |   |   |   | 38.2359 |   |   |   |   | A leak to fix in the soak week. The units power off every night (Tunde), so it never gets far. |
|   | Memory after one gallery day (8:45 to 7:30), MB |   |   |   |   | 1012.04 |   |   |   |   | Of 8 GB fitted. |

**Sheet: Hours**

| Hours: what each route needs against what we have |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Estimates are Minh's, for somebody who knows the tool cold. They are multiplied by how our estimates have really come out. |   |   |   |   |   |   |
| Minh's estimate, hours | Web | Unity |   | Flutter | Paneo | Note |
| Core | 84 | 124 |   | 128 | 28 | Paneo figure leaves out keypad and speech |
| S1 Who Lived on This Block | 62 | 80 |   | 88 | 40 |   |
| S2 Shop Floor Voices | 38 | 52 |   | 56 | 22 |   |
| S3 Names in the Ledger | 74 | 98 |   | 84 | 90 |   |
| S4 Set the Table | 46 | 44 |   | 56 | 24 |   |
| S5 The Stamping Press | 58 | 40 |   | 110 | 36 | Paneo would be a web page in a frame |
| S6 Leave Your Story | 78 | 76 |   | 84 | 66 |   |
| Test fixes and soak | 36 | 40 |   | 44 | 30 |   |
| Total | 476 | 554 |   | 650 | 336 |   |
| Second core if one station uses another tool | 52 | 76 |   | 80 | 22 | The 76 is what Unity for the press alone would add |
| Realistic hours by Jan 29 | Web, all six | Unity, all six | Web + Unity press | Flutter | Paneo | How |
| Overrun factor | 1.15 | 1.5 | both | 1.5 | 1.3 | Inputs sheet |
| Needed: all six at Opening | 547.4 | 831 | 654.7 | 975 | 436.8 | Estimate x factor |
| Needed: S4 Set the Table later | 494.5 | 765 | 601.8 | 891 | 405.6 | S4 taken out |
| Needed: S6 Leave Your Story later | 457.7 | 717 | 565 | 849 | 351 | S6 taken out |
| Hours we have | 470 | 364 | 470 | 364 | 470 | Minh, plus Jordan where Jordan knows the tool |
| Spare (short): all six at Opening | -77.4 | -467 | -184.7 | -611 | 33.2 |   |
| Spare (short): S4 later | -24.5 | -401 | -131.8 | -527 | 64.4 | Moving S4 is not enough even on web |
| Spare (short): S6 later | 12.3 | -353 | -95 | -485 | 119 | The plan |
| Needed, with the station picked on Inputs | 457.7 | 717 | 565 | 849 | 351 | Feeds the cost sheets |
| Spare (short), with the station picked on Inputs | 12.3 | -353 | -95 | -485 | 119 |   |
| Hours moved to after Opening | 89.7 | 114 | 89.7 | 126 | 85.8 | Theresa has to hold these between Mar 22 and Jun 30 |
| Contract hours to close the gap | 0 | 393 | 135 | 525 | 0 | The gap plus the first week, or the 80-hour minimum |
| Highest overrun web can take before S6-later stops fitting | 1.1809 |   |   |   |   | Minh's worst web job ran 1.173, so it still fits |
| Unity with R.H.'s record instead of Minh's, S6 later |   | -149.246 |   |   |   | Short even if Unity went as well as it did for R.H. |
| Hours free, week of | M. Ortiz | J. Vasquez | Both |   |   | Note |
| 2026-10-26 | 32 | 8 | 40 |   |   |   |
| 2026-11-02 | 32 | 8 | 40 |   |   |   |
| 2026-11-09 | 28 | 8 | 36 |   |   | MO dentist, Novi trade show load-in |
| 2026-11-16 | 32 | 8 | 40 |   |   |   |
| 2026-11-23 | 20 | 4 | 24 |   |   | Thanksgiving |
| 2026-11-30 | 32 | 8 | 40 |   |   |   |
| 2026-12-07 | 32 | 10 | 42 |   |   |   |
| 2026-12-14 | 28 | 10 | 38 |   |   | Ypsilanti punch list |
| 2026-12-21 | 12 | 4 | 16 |   |   | Shop closes noon 12/23 |
| 2026-12-28 | 0 | 0 | 0 |   |   | Shop closed |
| 2027-01-04 | 28 | 10 | 38 |   |   |   |
| 2027-01-11 | 32 | 10 | 42 |   |   |   |
| 2027-01-18 | 24 | 8 | 32 |   |   | MLK Day |
| 2027-01-25 | 32 | 10 | 42 |   |   |   |
| By Dec 4: hours used up | 176 | 44 | 220 |   |   | Checkpoint: the core and the press should both be working |
| By Dec 4: core + press need | 163.3 |   |   |   |   | Minh's work |
| Total | 364 | 106 | 470 |   |   | Already net of other jobs and leave (TI, Oct 9) |
| Who does what, web plan | Jordan's share | Jordan | Minh |   |   | Note |
| Core | 0 | 0 | 96.6 |   |   | Minh |
| S1 Who Lived on This Block | 0.1 | 7.13 | 64.17 |   |   | Jordan: some of the house screens |
| S2 Shop Floor Voices | 1 | 43.7 | 0 |   |   | Jordan, Minh reviews |
| S3 Names in the Ledger | 0 | 0 | 85.1 |   |   | Minh |
| S4 Set the Table | 1 | 52.9 | 0 |   |   | Jordan, Minh reviews the keypad pick-up |
| S5 The Stamping Press | 0 | 0 | 66.7 |   |   | Minh |
| S6 Leave Your Story | 0 | 0 | 0 |   |   | Minh, after Opening |
| Test fixes and soak | 0 | 0 | 41.4 |   |   | Minh |
| Needed by Jan 29 |   | 103.73 | 353.97 |   |   |   |
| Have |   | 106 | 364 |   |   |   |
| Spare (short) |   | 2.27 | 10.03 |   |   | Tight for both. Jordan's one timed job (Paneo) ran 1.30. |
| Interface design hours: needed / free | 212 | 236 | 24 |   |   | Same for every tool. The spare covers the S6 panel artwork. |
| Julia, media and 3D: needed / free | 168 | 190 | 22 |   |   | Same for every tool. The spare covers checking the Bangla recordings. |

**Sheet: Allowance**

| Allowance: what we have to buy before Opening |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Fixed price job. Anything below zero is our money. Uses the late station and the speech methods picked on Inputs. |   |   |   |   |   |   |
|   | Web, all six | Unity, all six | Web + Unity press | Flutter | Paneo | Note |
| Left to spend | 5320 | 5320 | 5320 | 5320 | 5320 | \$6,500 less \$760 paid and \$420 committed |
| Windows licenses | 644 | 644 | 644 | 644 | 644 | Seven units |
| Recorded speech | 3422.55 | 3422.55 | 3422.55 | 3422.55 | 3422.55 | No tool supplies an offline Bangla voice |
| Tool licenses, first year | 0 | 2405 | 2405 | 0 | 9468 | Svelte, TypeScript, three.js and Flutter are free |
| Graphic panel for the late station | 250 | 250 | 250 | 250 | 250 | B.9(c) |
| Left in the allowance (over) | 1003.45 | -1401.55 | -1401.55 | 1003.45 | -8464.55 | Before any contract developer |
| Contract developer to close the hours gap | 0 | 37335 | 12825 | 49875 | 0 | Halyard. One person from Nov 9 is about 420 hours at best: Unity would take nearly all of it, Flutter cannot be bought back. |
| Left (over) with the contract developer | 1003.45 | -38736.6 | -14226.5 | -48871.6 | -8464.55 |   |
| What if: web plan |   |   |   |   |   |   |
| Dr. Saleh turns down the Arabic voice and we record it | -2008.55 |   |   |   |   | Out of our pocket. Known by Oct 23, before Minh is committed. |
| The board refuses, all six at Opening | -9899.55 |   |   |   |   | Halyard from mid-November |
| All three languages in the studio | -3925.75 |   |   |   |   | Why only Bangla goes to the studio |

**Sheet: Cost to 2032**

| What it costs us and the Museum, to March 2032 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Same basis for every route: speech, Windows and the late station as picked on Inputs. Our warranty ends twelve months after Opening; the Museum has no money after that, B.6(d). |   |   |   |   |   |   |
| Us | Web, all six | Unity, all six | Web + Unity press | Flutter | Paneo | Note |
| Our hours before Opening | 26546.6 | 21112 | 27260 | 21112 | 20358 | Realistic hours at our cost rate |
| Contract developer | 0 | 37335 | 12825 | 49875 | 0 |   |
| Our hours after Opening, late station | 5202.6 | 6612 | 5202.6 | 7308 | 4976.4 | Not extra work, moved work |
| Windows, speech, panel | 4316.55 | 4316.55 | 4316.55 | 4316.55 | 4316.55 |   |
| Tool licenses to the end of our warranty | 0 | 4715 | 4715 | 0 | 10656 | Renewals below |
| Warranty labor | 0 | 0 | 0 | 0 | 0 | Nothing in the files to base a figure on. Type one in if you carry one. |
| Total, us | 36065.8 | 74090.6 | 54319.2 | 82611.6 | 40306.9 | Paneo looks cheap because keypad and speech are not in it |
| The Museum, after our warranty | Web, all six | Unity, all six | Web + Unity press | Flutter | Paneo | Note |
| To keep the stations running | 0 | 0 | 0 | 0 | 0 | Nothing may need a renewal to run, B.6(b) |
| To change words and pictures | 0 | 0 | 0 | 0 | 4752 | Paneo needs a paid seat to edit anything |
| To let anyone open and change the program | 0 | 9240 | 9240 | 0 | 0 | A Unity seat for as long as anybody will work on it. Paneo is in the row above. |
| Total, Museum | 0 | 9240 | 9240 | 0 | 4752 | Budget for this: none |
| Museum staff time on corrections, hours a year | 13.75 |   |   |   |   | Same job on any tool that lets them do it. Includes reading the Bangla aloud. |
| If Bangla corrections went to the studio instead, monthly, to March 2032 | 5132.81 |   |   |   |   | One pick-up a month. No budget for it, and too slow. |
| Renewals: one seat, paid each year from build start |   |   |   |   |   |   |
| Seat year | Paid on | Unity Pro | Who pays | Paneo Creator |   |   |
| Year 1 | 2026-10-26 | 2310 | Us | 1188 |   |   |
| Year 2 | 2027-10-26 | 2310 | Us | 1188 |   |   |
| Year 3 | 2028-10-26 | 2310 | Museum | 1188 |   |   |
| Year 4 | 2029-10-26 | 2310 | Museum | 1188 |   |   |
| Year 5 | 2030-10-26 | 2310 | Museum | 1188 |   |   |
| Year 6 | 2031-10-26 | 2310 | Museum | 1188 |   |   |

**Sheet: Speech**

| Speech: what has to be said, in what voice, for how much |   |   |   |   |   |
|---|---|---|---|---|---|
| The kiosks never see the internet. Of the voices Minh tested only four are on the machine itself: three English, one Arabic, no Bangla. The one Minh liked is an online voice and would be silent in the gallery. |   |   |   |   |   |
| Words to read aloud, by station | Source words | Files |   |   | Note |
| Shared screens | 272 | 42 |   |   |   |
| S1 Who Lived on This Block | 2860 | 120 |   |   |   |
| S2 Shop Floor Voices | 613 | 36 |   |   | Histories themselves are recordings: captions, no re-reading (B.2(b)) |
| S3 Names in the Ledger | 461 | 42 |   |   | Card entries are not in here, see the next block |
| S4 Set the Table | 808 | 80 |   |   |   |
| S5 The Stamping Press | 917 | 46 |   |   |   |
| S6 Leave Your Story | 371 | 22 |   |   | Recorded in the same booking though the station comes later: saves a set-up and 12 working days |
| Fixed text | 6302 | 388 |   |   |   |
| Ledger: places, departments, jobs | 430.5 | 287 |   |   | Short closed lists, so they can be spoken in every language |
| Ledger: number words | 110 | 110 |   |   | Years, card numbers, counts |
| To record, per studio language | 6842.5 | 785 |   |   | 4,812 names and 1,930 clerk's remarks cannot be recorded. They stay as written and the kiosk's English voice reads them in all three languages. The Museum is asked to agree this in writing. |
| What each language costs | English | Arabic | Bangla | Total | Note |
| Voice on the kiosk that works offline | 3 (David, Mark, Zira) | 1 (Naayf, ar-SA) | none |   | voices\_K7.json, localService = true |
| Method (from Inputs) | Kiosk | Kiosk | Studio |   | Bangla must be Studio |
| If recorded in the studio | 1917.2 | 3012 | 3422.55 | 8351.75 | All three would be far over the money we have |
| What we spend | 0 | 0 | 3422.55 | 3422.55 |   |
| Corrections after Opening | Speaks by itself | Speaks by itself | Front desk staff record it |   | A studio pick-up takes 12 working days; B.7(b) allows one night |
| Can the Museum's correction be heard next day? | Yes | Yes | Yes, if recorded |   | A changed line goes live only when all three texts and the Bangla sound file are there |
| Is the translation ready to record? | Read-aloud lines | Approved | Still open | Approved % | Note |
| Arabic | 388 | 91 | 297 | 0.2345 | Needed final too, so all three languages go live together |
| Bangla | 388 | 78 | 310 | 0.201 | Status Oct 6. Recording needs final, approved text. |

**Sheet: Windows**

| Windows: which edition is patched to the end |   |   |   |   |   |
|---|---|---|---|---|---|
| B.6(a): the publisher must be committed to security updates throughout the Service Life. End dates are Microsoft's published lifecycle dates from memory, not from the job files. Keoni should print the lifecycle pages before the order goes out. |   |   |   |   |   |
| Edition | Updates end | Service Life ends | Days short | Lasts? | Note |
| Windows 10 Enterprise LTSC 2021 (K1-3, K5-7 now) | 2027-01-12 | 2032-03-31 | 1905 | No | The plain LTSC gets five years, not ten. It stops 67 days before we open. |
| Windows 10 Pro (K4 now) | 2025-10-14 | 2032-03-31 | 2360 | No | Already out of support. |
| Windows 10 IoT Enterprise LTSC 2021 | 2032-01-13 | 2032-03-31 | 78 | No | The ten-year one. Cheaper and no reinstall, but it stops eleven weeks early. |
| Windows 11 Pro | No fixed date | 2032-03-31 | n/a | No | Each yearly version gets 24 months and has to be replaced by the next. Nothing committed to 2032. |
| Windows 11 IoT Enterprise LTSC 2024 | 2034-10-10 | 2032-03-31 | 0 | Yes | The only one quoted that covers it. Clean install. Includes Edge and kiosk lockdown. |
| Price | Each | Units | Total |   |   |
| Windows 10 IoT Enterprise LTSC 2021 | 68 | 7 | 476 |   | Fort Street FS-60318 |
| Windows 11 Pro | 139 | 7 | 973 |   | Fort Street FS-60318 |
| Windows 11 IoT Enterprise LTSC 2024 | 92 | 7 | 644 |   | Buy this. Order by Nov 16, when the quote lapses. Every route needs it. |

**Sheet: Exhibit B fit**

| Exhibit B: which routes can be signed for |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Meets = shown by the spikes or follows from how the tool works. Open = possible, not shown. Fails = cannot be delivered as signed. These are judgments, not formulas, except the rows marked calculated. |   |   |   |   |   |   |
| Clause | Web, all six | Unity, all six | Web + Unity press | Flutter | Paneo | Why |
| B.2(a) Keypad and headphones | Meets | Open | Open | Meets | Fails | Unity: "have to write it ourselves". Paneo: no keypad, "on our roadmap, no date". |
| B.2(b) Speech in three languages | Open | Open | Open | Open | Fails | Bangla is recorded on every route. Web plays files and the kiosk's own voices today. Arabic depends on Dr. Saleh (check 2). Paneo has no text to speech. |
| B.2(c) WCAG 2.2 AA | Open | Open | Open | Open | Fails | Browser gives focus, labels, contrast and text size to start from. Tested in acceptance on every route. Paneo has no keypad operation. |
| B.3(b) Bangla correctly composed | Meets | Fails | Fails | Meets | Meets | Unity spike: vowel signs land after the letter they belong before and joined letters come apart. "No missing characters" is not the same as correct. Unity has a newer text system that may fix it. Not tested here. The hybrid fails at the press only. |
| B.3(b) Arabic right to left | Meets | Open | Open | Meets | Fails | Unity: text fixed by the \$95 add-on, layout by hand. Paneo: question mark and full stops sit on the wrong side, and each scene must be duplicated and mirrored by hand. |
| B.4(a) Text at native resolution | Meets | Open | Open | Meets | Open | Unity spike drew the whole screen at 1080p on the 4K unit. Web keeps text separate from the 3D picture. |
| B.4(b) 45 fps, press, 3D at 1080p (calculated) | Open | Open | Open | Fails | Open | Both fast enough so far, neither proven over ten hours with 4K text on top. Check 1 settles web. Full 4K 3D is out for web (measured) and Unity (predicted), see Performance. Flutter has no good 3D. Paneo would show the web build. |
| B.4(d) Touch answered in 100 ms | Open | Open | Open | Open | Open | Nobody has measured it. Check 1 does. |
| B.5(a) Works with no internet | Meets | Meets | Meets | Meets | Open | Web: only if the online voices are never used. Paneo perpetual needs one online activation; the subscription player fails. |
| B.6(b) Nothing to renew to keep running | Meets | Meets | Meets | Meets | Open | Finished Unity builds run without a license. Paneo: perpetual player only. |
| B.6(c) Another firm could maintain it | Meets | Open | Open | Meets | Open | Unity and Paneo projects need a paid seat to open. |
| B.7 Staff edit, next day, all languages | Meets | Meets | Meets | Meets | Fails | Any coded route can read an Excel file from the share; check 4 proves the path. Paneo needs its own paid editor. |
| B.8(b) Recordings heard at staff desks first | Open | Open | Open | Open | Open | Gallery machines cannot write to the office side. An office PC has to fetch from station 6. Tunde has to agree the route (B.5(b)). One more reason this is the station that waits. |
| B.9(a) Ready Feb 1 (calculated) | Meets | Fails | Fails | Fails | Meets | Hours sheet, with the late station picked on Inputs. Paneo passes only because keypad and speech are missing from its estimate. |
| Clauses that fail | 0 | 2 | 2 | 2 | 5 | Web's open items: checks 1 and 2, WCAG testing in acceptance, and the route for station 6 recordings. |

**Sheet: Checks**

| Checks: what could still prove this wrong |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Checks 1 to 4 finish before Minh is committed on Monday, October 26. The seven units are already in our shop. |   |   |   |   |   |   |
| # | Check | Who | By | Pass | If it fails | Minh hrs |
| 1 | Press on a kiosk with Windows 11: 3D at 1920 x 1080, real text in three languages on top at 4K, stroke animation running, ten hours, doors shut. | Minh, Keoni | 2026-10-22 | 5th percentile at or above 45 fps. Text sharp. Touch answered within 100 ms. | Draw the 3D at 1600 x 900 with Julia's 25% mesh and baked shadows, run again Fri Oct 23 over the weekend. That needs under half the pixels the kiosk managed hot. If it still fails, the text layer is the cause: move labels and text panel beside the picture, off the 3D. Unity is not the way out: same … | 4 |
| 2 | Kiosk voices with the network cable out, on Windows 11. Dr. Saleh hears ten lines in the Arabic voice. A Bangla sound file plays. | Minh, Dr. Saleh | 2026-10-23 | English and Arabic both speak offline. Dr. Saleh says visitors will understand it readily. | Arabic goes to the studio with Bangla. Cost over the allowance: see Allowance, row 15. | 2 |
| 3 | Windows lifecycle page printed and filed. Seven licenses ordered. | Keoni | 2026-10-21 | Support past March 31, 2032. | Do not order. No other edition on the quote works. | 0 |
| 4 | One Excel correction, one photo and one Bangla recording go from an office PC through the gallery file share to a kiosk. | Minh, Grace, Tunde | 2026-10-23 | Kiosk shows and speaks all three after a restart. Plumbing only; the finished editor comes with the core. | Grace walks a USB stick to the stations until Tunde opens the route. | 3 |
| 5 | Both side keys on the pad. Keoni's list shows only F10 for two keys. | Keoni | 2026-10-23 | Each key sends something different. | Remap in the pad's settings, or put the second function on a long press. | 0 |
| 6 | Street map: ten hours, doors shut. So far one hour on an open bench. | Minh | 2026-11-06 | 5th percentile at or above 45 fps | Draw the moving layer smaller, as at the press. | 0 |
| 7 | Board consent to Leave Your Story after Opening. | Steven, Laura | 2026-11-17 | Written consent | Halyard from Nov 18. Cost: see Allowance, row 16. | 0 |
| 8 | Core and press both working. | Minh | 2026-12-04 | Language switch, keypad, speech and press run together on K5 | Bring in Halyard for 80 hours while there is still January to use. \$7,600, our money. | 0 |
| 9 | Bangla and Arabic typed into the ledger search. The names are in Roman letters, so a Bangla "Rahman" finds nothing by itself. | Minh, Grace | 2026-12-04 | A name typed in each keyboard finds the card | Sound-alike table. Not in Minh's 74 hours as far as I can tell. | 0 |
|   | Minh's hours before October 26 |   |   |   | Not in Theresa's table, which starts Oct 26. If he has none that week, they come out of the spare on the Hours sheet. | 9 |

**Sheet: Job history**

| Job history: what our estimates are worth |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From timesheets, 26-041\_planning. The factor is actual hours divided by estimated hours. |   |   |   |   |   |   |   |   |
| Job | Piece | Closed | Built in | Lead | Estimated | Actual | Factor | Comment |
| 22-014 | Toledo press hall, 3 tables | 2022-11 | Unity | R.H. | 320 | 338 | 1.0562 | Won the regional award |
| 22-031 | Shop website | 2022-12 | WordPress | freelance | 60 | 118 | 1.9667 | Change of freelancer halfway |
| 23-009 | Port Huron lock simulator | 2023-08 | Unity | R.H. | 410 | 447 | 1.0902 |   |
| 23-018 | Ypsilanti bomber plant timeline | 2023-10 | Web | M. Ortiz | 180 | 205 | 1.1389 |   |
| 24-006 | Donor wall, hospital lobby | 2024-03 | Web | M. Ortiz | 96 | 112 | 1.1667 |   |
| 24-015 | Flint engine cutaway | 2024-07 | Unity | R.H. | 260 | 278 | 1.0692 |   |
| 24-022 | Monroe fur trade, 4 kiosks | 2024-11 | Web | M. Ortiz | 240 | 271 | 1.1292 | English + French |
| 25-011 | Saginaw lumber map | 2025-04 | Web | M. Ortiz | 150 | 176 | 1.1733 |   |
| 25-019 | Dearborn foundry pour | 2025-08 | Unity | M. Ortiz | 140 | 214 | 1.5286 | R.H. left in May |
| 25-027 | Library local history, 3 kiosks | 2025-10 | Web | M. Ortiz | 210 | 243 | 1.1571 |   |
| 25-030 | Trade show spinner | 2025-11 | Paneo Studio | J. Vasquez | 80 | 104 | 1.3 | Trial licence |
| 26-003 | Alpena shipwreck table | 2026-03 | Unity | M. Ortiz | 180 | 266 | 1.4778 | Late, 9 days on site |
| 26-008 | Brewery visitor wall | 2026-06 | Web | M. Ortiz | 124 | 143 | 1.1532 |   |
|   | Minh, web |   | Web | M. Ortiz | 1000 | 1150 | 1.15 | Used for web |
|   | Minh, Unity |   | Unity | M. Ortiz | 320 | 480 | 1.5 | Used for Unity |
|   | R.H., Unity |   | Unity | R.H. | 990 | 1063 | 1.0737 | Not used. R.H. left in May 2025. |
|   | Jordan, Paneo |   | Paneo Studio | J. Vasquez | 80 | 104 | 1.3 | Used for Paneo. One job only. |
|   | Minh's worst web job |   |   |   |   |   | 1.1733 | Compare with the break-even on the Hours sheet |

**Sheet: Strings**

| Strings: the content inventory |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| content\_inventory.xlsx, Oct 6. Text column left out. These rows drive the word counts on the Speech sheet. |   |   |   |   |   |   |   |   |
| ID | Station | Screen | Element | Words | Read aloud | Museum edits | Arabic | Bangla |
| SH-001 | SH | all | button / label | 1 | Y | N | in translation | approved |
| SH-002 | SH | all | button / label | 1 | Y | N | in translation | approved |
| SH-003 | SH | all | button / label | 2 | Y | N | in translation | in translation |
| SH-004 | SH | all | button / label | 3 | Y | N | in translation | approved |
| SH-005 | SH | all | button / label | 1 | Y | N | in translation | approved |
| SH-006 | SH | all | button / label | 1 | Y | N | approved | not sent |
| SH-007 | SH | all | button / label | 1 | Y | N | approved | in translation |
| SH-008 | SH | all | button / label | 1 | Y | N | not sent | in translation |
| SH-009 | SH | all | button / label | 1 | Y | N | not sent | approved |
| SH-010 | SH | all | button / label | 1 | Y | N | not sent | in translation |
| SH-011 | SH | all | button / label | 1 | Y | N | approved | not sent |
| SH-012 | SH | all | button / label | 1 | Y | N | approved | in translation |
| SH-013 | SH | all | button / label | 1 | Y | N | in translation | in translation |
| SH-014 | SH | all | button / label | 1 | Y | N | approved | in translation |
| SH-015 | SH | all | button / label | 3 | Y | N | in translation | in translation |
| SH-016 | SH | all | button / label | 3 | Y | N | in translation | not sent |
| SH-017 | SH | all | button / label | 2 | Y | N | in translation | in translation |
| SH-018 | SH | all | button / label | 2 | Y | N | in translation | in translation |
| SH-019 | SH | all | button / label | 2 | Y | N | in translation | in translation |
| SH-020 | SH | all | button / label | 2 | Y | N | in translation | in translation |
| SH-021 | SH | all | button / label | 1 | Y | N | in translation | approved |
| SH-022 | SH | all | button / label | 1 | Y | N | in translation | in translation |
| SH-023 | SH | all | button / label | 3 | Y | N | not sent | in translation |
| SH-024 | SH | all | button / label | 4 | Y | N | in translation | in translation |
| SH-025 | SH | all | button / label | 2 | Y | N | not sent | in translation |
| SH-026 | SH | all | button / label | 1 | Y | N | in translation | approved |
| SH-027 | SH | all | button / label | 1 | Y | N | in translation | not sent |
| SH-028 | SH | all | button / label | 1 | Y | N | not sent | in translation |
| SH-029 | SH | all | button / label | 4 | Y | N | in translation | approved |
| SH-030 | SH | all | button / label | 5 | Y | N | in translation | approved |
| SH-031 | SH | all | button / label | 5 | Y | N | approved | approved |
| SH-032 | SH | all | button / label | 9 | Y | N | in translation | approved |
| SH-033 | SH | keypad help | help text | 11 | Y | N | in translation | not sent |
| SH-034 | SH | keypad help | help text | 8 | Y | N | approved | in translation |
| SH-035 | SH | keypad help | help text | 10 | Y | N | not sent | not sent |
| SH-036 | SH | keypad help | help text | 12 | Y | N | in translation | in translation |
| SH-037 | SH | keypad help | help text | 13 | Y | N | not sent | in translation |
| SH-038 | SH | keypad help | help text | 10 | Y | N | approved | in translation |
| SH-039 | SH | keypad help | help text | 10 | Y | N | in translation | in translation |
| SH-040 | SH | keypad help | help text | 8 | Y | N | approved | in translation |
| SH-041 | SH | welcome | intro body | 58 | Y | Y | in translation | in translation |
| SH-042 | SH | accessibility | intro body | 64 | Y | N | in translation | in translation |
| S1-001 | S1 | house 1 | address | 3 | Y | Y | in translation | not sent |
| S1-002 | S1 | house 1 | title | 3 | Y | Y | in translation | in translation |
| S1-003 | S1 | house 1 | body | 87 | Y | Y | approved | in translation |
| S1-004 | S1 | house 1 | image description | 13 | Y | Y | not sent | in translation |
| S1-005 | S1 | house 2 | address | 3 | Y | Y | approved | in translation |
| S1-006 | S1 | house 2 | title | 4 | Y | Y | not sent | in translation |
| S1-007 | S1 | house 2 | body | 75 | Y | Y | in translation | approved |
| S1-008 | S1 | house 2 | image description | 16 | Y | Y | not sent | in translation |
| S1-009 | S1 | house 3 | address | 3 | Y | Y | not sent | in translation |
| S1-010 | S1 | house 3 | title | 6 | Y | Y | in translation | approved |
| S1-011 | S1 | house 3 | body | 68 | Y | Y | in translation | in translation |
| S1-012 | S1 | house 3 | image description | 14 | Y | Y | in translation | not sent |
| S1-013 | S1 | house 4 | address | 3 | Y | Y | approved | in translation |
| S1-014 | S1 | house 4 | title | 4 | Y | Y | in translation | not sent |
| S1-015 | S1 | house 4 | body | 78 | Y | Y | in translation | in translation |

… (344 more rows in the original file)

… (1 more sheets in the original file: Bench data)
