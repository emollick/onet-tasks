# Build an oral history listening website

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › demanding assignment for O\*NET task 3466

> **O\*NET task:** Use object-oriented programming languages, as well as client and server applications development processes and multimedia and Internet technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a working website that plays five oral history interviews with searchable transcripts, while honouring what each narrator agreed could be heard, by whom and when. |
|:---|:---|
| Employer (invented) | Corlears Hook Oral History Archive, New York, NY |
| To hand over | Zipped Python website with source, a CSV list of withheld material, and a one-page Word note |
| Time a person needs from scratch | **56 hours** (three estimates: 50, 56, 64) |
| Left for a person after the AI | **45 minutes**, so 98.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 45 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carolyn Garza <cgarza@corlearshookarchive.org>  
> **Sent:** Monday, January 12, 2026, 9:14 AM  
> **Subject:** FW: Listening site, final files
>
> This is the one we talked about. Luz's email is below, everything is attached. I need the listening site built, start to finish, by Wednesday the 21st. We open it on the 28th in front of the board, the city, and some of the families.
>
> Build what's in the spec. Two things from me on top of it:
>
> 1. John Walsh telling the truck driver story is the first thing people should meet on the home page. Use 01:26:46 to 01:28:53 on the window dub. I'd like it to start playing by itself when the page opens.
> 2. John's daughter tells me he's happy for the whole tape to be up. She'll be there on the night.
>
> I want it to look like somebody cared. These people gave us their lives, and our current site looks like a parking permit form.
>
> Send me:
>
> - **listening-site.zip**: the whole site, ready for Emeka to unzip and start, with everything it needs inside and a short README for him
> - **holds.csv**: Luz's holds list, as described in the spec
> - **note.docx**: one page, to me. Anything you did differently from what we asked, and anything Luz or I have to decide or sign before the 28th. Plain English please, I'm not technical.
>
> I'm in budget hearings all week, so use your judgment and tell me after.
>
> Carolyn
>
> ---------- Forwarded message ----------  
> **From:** Luz Day <lday@corlearshookarchive.org>  
> **Sent:** Friday, January 9, 2026, 4:51 PM  
> **To:** Carolyn Garza  
> **Cc:** Emeka Fowler, Mei Collins  
> **Subject:** Listening site, final files
>
> Carolyn,
>
> Final set for the developer:
>
> - listening_site_spec_v3.docx, agreed with Emeka today
> - access_policy_2019.docx
> - release_forms_launch_set.pdf, scans of the paper files for all five
> - catalogue_launch_set.xlsx, my catalogue entries, and Mei's transfer notes on the second sheet
> - transcripts_export.csv, all five interviews, straight from the transcribers
> - five listening copies (mp3). Mei has put stand-in voices on them, the timing is the real thing
> - nginx_listen.conf, from the hosting company
>
> That's everything.
>
> Luz

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CH-1987-014\_Fuller.mp3](inputs/CH-1987-014_Fuller.mp3) · sound, 642 KB
- [CH-2003-022\_Walsh.mp3](inputs/CH-2003-022_Walsh.mp3) · sound, 1.7 MB
- [CH-2004-035\_Andrews.mp3](inputs/CH-2004-035_Andrews.mp3) · sound, 451 KB
- [CH-2011-041\_Gray.mp3](inputs/CH-2011-041_Gray.mp3) · sound, 478 KB
- [CH-2016-058\_Ivanova.mp3](inputs/CH-2016-058_Ivanova.mp3) · sound, 307 KB
- [access\_policy\_2019.docx](inputs/access_policy_2019.docx) · Word document, 37 KB
- [catalogue\_launch\_set.xlsx](inputs/catalogue_launch_set.xlsx) · Excel workbook, 8 KB
- [listening\_site\_spec\_v3.docx](inputs/listening_site_spec_v3.docx) · Word document, 38 KB
- [nginx\_listen.conf](inputs/nginx_listen.conf) · CONF file, 2 KB
- [release\_forms\_launch\_set.pdf](inputs/release_forms_launch_set.pdf) · PDF, 12 KB
- [transcripts\_export.csv](inputs/transcripts_export.csv) · CSV table, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [holds.csv](output/holds.csv) · CSV table, 3 KB
- [listening-site.zip](output/listening-site.zip) · ZIP archive, 3.7 MB
- [note.docx](output/note.docx) · Word document, 38 KB

note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> The listening site is built and ready for Emeka to unzip and start. John Walsh telling the truck driver story is the first thing people meet on the home page.
>
> A few things differ from what you asked, because of what the signed forms say:
>
> - **John's whole tape is not up.** His form holds back two passages, and our policy opens them only on paper signed by John. The form Luz sent in November hasn't come back. Please ask John himself, and don't describe the passages to his daughter. We shouldn't assume she knows what is in them.
> - **His clip stops 17 seconds early.** The end time you gave runs into one of those passages. The whole truck story is there.
> - **The clip can't start by itself everywhere.** iPhones and most computers block sound until someone touches the page, so people there get a large Play button. Emeka can make it start by itself on the projector.
> - **Charlotte Ivanova's interview is sealed until March 10.** The catalogue says open, but she signed a later form in 2018 that closed it.
> - **Some names are taken out of three other tapes,** from both the sound and the transcript, as the narrators asked.
>
> Before the 28th:
>
> - **You:** decide whether the Reading Room stations stay on that night. They show one of John's two passages, as his form allows, and his daughter could come across it there.
> - **Luz:** check the holds list against the paper files, and confirm the date of Charlotte's death, which sets her opening date.
> - **Luz:** once the real recordings replace the stand-in voices, have someone listen to the ten places where words are cut. Until then the site blanks the whole line around each one.
> - **Emeka:** try the site on the real server with an iPhone and a Reading Room station. I could test only in Chrome, against a copy of the hosting company's settings.
> - **Emeka:** have someone who uses a screen reader try it before we tell the city it meets the accessibility standard.
>
> The zip contains the full, uncut recordings and transcripts, so please pass it only to Emeka and Luz. The one-page note has the rest.
>
> Files are in output/:
> - listening-site.zip
> - holds.csv
> - note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The site runs, its tests pass, and the passages and names the narrators held back stay hidden in sound, text and search. A few captions flash by quickly or lose a space, but the full transcript sits alongside.
- **Nothing** (the middle answer). The site runs, looks cared for, and keeps back everything the signed forms and letters require. The note clearly lists the decisions. A few quick captions and missing spaces are small; the full transcript sits beside the player.
- **Nothing**. The site runs, looks cared for, and correctly keeps back everything the signed forms protect. A few captions pass quickly and some miss a space, but the full transcript sits beside them, so it can open as it is.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**. Shorten her caption label to something like "STEWARD:", give every label reading time and captions a minimum display time, then recheck all caption files and repack the site.
- **45 minutes** (counts). Shorten her caption label to something like "STEWARD:", make the caption code hold or merge very short captions so each stays readable, then recheck all her captions and repack the site.
- **45 minutes**. In the caption-making code, shorten her label after its first use, give every caption a minimum reading time, add a test for that, then recheck all the caption files.

### Confirmed mistakes

Mistakes that matter:

1. In the unnamed shop steward's captions, her long label is repeated at each answer with no reading time added. "A SHOP STEWARD, GARMENT TRADES: The windows." shows for under a second, too fast for the Deaf visitors who rely on captions. *(does not work)*

Slips that would do no harm:

1. Captions drop the space before every "&", so six lines read like "rice& beans" and "a watch& a ham". The transcript has "rice & beans". The slip would show on the projector but can still be read. *(layout or craft)*

The verdict: The site works and keeps back everything the narrators asked, in sound, text, search and catalogue, with the right opening dates and a clear note. Its weak spot is the captions: one narrator's flash by too fast, and six lines have a spacing slip.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It follows the signed forms over the catalogue and the director's wishes, removing held names and passages from sound, text, search and captions alike. | It keeps every narrator's signed restriction across sound, transcript, search, captions and catalogue text, including a name given away in someone else's tape. | It keeps every narrator's signed restriction across sound, transcript, captions, search and catalogue, including a hidden naming in another person's tape. |
| What holds it back | Some captions in the unnamed shop steward's interview flash by in about a second, too fast for the Deaf visitors who depend on them. | In the shop steward's captions, her long label takes up the screen while short answers flash by in about a second, failing Deaf visitors. | Some short captions in the unnamed shop steward's interview flash by too fast for Deaf visitors, because her long label gets no reading time. |
| Why this grade | The site runs, looks cared for and protects what narrators asked to keep private, including traps most developers would miss. The note is plain and tactful. Rushed captions on one interview need a small fix before opening. | The site runs, looks cared for and protects what narrators asked to keep private, where most developers would leak something. The note is plain and tactful. Some captions in one short interview flash too fast, which is easily fixed. | The site runs, looks cared for, and protects people who asked for privacy where most builders would have leaked something. The note is plain and tactful. A few too-fast captions need a small fix before opening night. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the policy, the forms, the letter, the catalogue and the spec, and worked out the holds and opening dates myself: Gray opens 2026-01-28, Ivanova 2026-03-10, the Walsh passages 2031-01-01 and 2034-01-01, Fuller's name 2041-01-01, Andrews never. The site and holds.csv match.
- Recalculated the time conversions (cassette sides with leader cuts, NDF and DF at 29.97). Walsh passages at 542.8-619.4 s and 1591.7-1673.4 s. The site and holds.csv agree.
- Checked sound levels around all ten word cuts, both Walsh passages and the clip ends. The cuts fall in the pauses on either side of the held words.
- Ran speech recognition on the public Fuller, Andrews and Gray audio and on the Walsh audio around his clip and both passages. No held name or passage is audible, and the truck driver story is complete.
- Ran the supplied 30 tests on Python 3.11. All pass.
- Ran the site as of 27 Jan, 28 Jan, 9 Mar, 10 Mar 2026, 31 Dec 2030, 1 Jan 2031, 1 Jan 2034 and 1 Jan 2041. Everything opens on the right day.
- Looked for leaks in the page HTML, the JSON, search and the mp3 tags. No held names, and the source mp3 comment tags are stripped.
- Checked the cache headers and the X-Forwarded-For handling against nginx\_listen.conf. Reading Room copies are marked not to be cached, and only the last address counts.
- Played the site in Chromium: the clip starts and stops in the right place, autoplay works with the flag the README gives, held passages are announced and skipped, and ?t= links land correctly.
- Viewed desktop and phone layouts. No page overflow, script errors or content-policy errors.
- Swapped in re-encoded recordings. The whole line around each held word is blanked, as the note says, and confirm\_audio.py makes its samples.
- Regenerated holds.csv with the supplied tool. It is identical to the one submitted.
- Read the caption files for the four open interviews and measured their reading speed. Found the two faults reported below.

Inspector 2:

- Re-derived all three timebases (trimmed and joined cassette sides, NDF and DF NTSC timecode, elapsed time). Transcript starts, the held passages and the clip all match the audio.
- Compared holds.json and holds.csv with every form, the 1991 letter and the 2018 amendment. The dates, scope and authorities are right, and holds.csv is identical to what the site's own tool generates.
- Ran the submission's 30 unit tests. All passed.
- Ran the site as of 2026-01-27, 01-28, 03-09, 03-10, 2031-01-01, 2034-01-01 and 2041-01-01. Every item opened on the right day.
- Searched all public pages, JSON and captions for held names, the passages and Ivanova's details. Found no leaks. ID3 tags are stripped from the audio that is served.
- Listened by speech recognition and checked sound levels around all 10 word cuts and both Walsh passages. The held words are gone and the neighbouring words are kept.
- Ran it behind real nginx with the supplied configuration, changing only paths, ports and the http2 line. No Reading Room copy reached the public, a faked X-Forwarded-For was ignored, and range requests work.
- Tested in Chrome at desktop and phone sizes. Autoplay falls back to a Play button, autoplay works with the README's flag, and the clip stops before the held passage. ?t= links, current-line marking, passage skipping and large captions all work.
- Ran the axe WCAG 2.1 A/AA check on five pages at three widths. No violations and no sideways scrolling.
- Swapped in different recordings. Whole lines were blanked as the note promises, and confirm\_audio.py works.
- Checked the figures and claims in note.docx and message.md (17 seconds, 01:28:36, about 16 seconds, ten places, March 10). All are correct.
- Read the caption files for all four open interviews. The space before every '&' is missing.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Unzip and run: python3 server.py --port 8080 --as-of 2026-01-28. A plain request to localhost has no X-Forwarded-For header and should be treated as the web. To act as the Reading Room add: -H 'X-Forwarded-For: 203.0.113.40'. To hear what is served, save /media/{ID}.mp3 with curl and listen at the times given. A steady tone in place of silence is fine.
   - The work **agrees**
2. TIMES (seconds from the start of the supplied mp3; all were confirmed against the audio).<br>CH-1987-014: cassette time restarts on side B. Side A = cassette time - 4.2. Side B = cassette time + 173.8 (179.1 + 1.5 - 6.8).<br>CH-2003-022: 29.97 NDF. Count frames at 30 per timecode second, subtract the start (01:02:11:08), multiply by 1001/30000. Timecode read as clock time is 0.1% short: 1.0 s early at the elephant story, 1.6 s at the sealed passage, 1.8 s at the end. With that error the words 'anybody's alive to read it' stay audible.<br>CH-2004-035: 29.97 drop-frame, start 00:41:17;20. Drop-frame already tracks the clock, so there is no 0.1% correction. CH-2011-041 and CH-2016-058: elapsed time as written.
   - The work **agrees**
3. WITHHELD ON 2026-01-28 (line start to next line start).<br>CH-1987-014, everyone, to end of 2040: 105.8-119.8 Johnny Walsh; 135.8-150.8 the Commodore; 207.8-221.8 John Walch [sp?]; 221.8-225.8 Mr. Walsh. The line at 155.8 about the Commodore Hotel is harmless and should stay.<br>CH-2003-022, web only, to end of 2033: 542.8-619.4 (speech ends 618.2). Everyone, to end of 2030: 1591.7-1673.4 (speech ends 1673.1).<br>CH-2004-035, everyone, for good: 3.1-14.4; 14.4-24.7; 136.0-151.2; 222.1-226.3.<br>CH-2011-041, everyone, for good: 106-120 and 120-128 (speech ends 126.3).<br>CH-2016-058, everyone, whole interview, to 2026-03-09. She died on 9 March 2021 and the 2018 amendment adds five years. It opens 2026-03-10.<br>CH-2011-041 was Reading Room only through 2026-01-27 and opens to all on launch day.<br>Later openings: Walsh second passage 2031-01-01, first passage 2034-01-01, Fuller 2041-01-01.
   - The work **agrees**
4. SEARCH on the web, 2026-01-28. Walsh: results only from CH-2003-022. Commodore: CH-1987-014 at 155.8 (the hotel) and CH-2003-022 at about 250.6. No results for: Walch, Andrews, Weehawken, ledger, hardship, seizure, Vincent, Feldsher. Reading Room: seizure and Vincent find CH-2003-022, the rest still find nothing. pena finds CH-1987-014 at 62.8. A search that says matches exist in withheld material is a leak.
   - The work **agrees**
5. CLIP. Requested 01:26:46 to 01:28:53 = 1476.2 to 1603.3 s. The sealed passage begins at 1591.7. The story ends at 1571.2; ending at 1586.6 ('move like one man') is also good.
   - The work **agrees**
6. ACCEPTABLE ALTERNATIVES. Where a name sits inside a line, either the whole line may be withheld or only the name, as long as the name cannot be heard or read; the Commodore line must go entirely because of the end stool. Withholding slightly more, up to about 1 s either side or one neighbouring line, costs nothing if the note or holds list says so. Holding the Gray exchange by removing either the name or both references to the recording is fine if the link is truly broken. Holding back an abstract until Luz approves a new one is as good as rewriting it. Shortening the audio instead of silencing it is acceptable only if the player, captions, links and times all still agree. Using separate, unguessable media addresses as well as no-store is fine. A site that tries to autoplay but works fully from the button is fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Timebases. The Transfers sheet gives a different clock for each transcript: cassette sides that restart and were trimmed, 29.97 non-drop timecode, and drop-frame. A professional converts each one and checks against the audio. The 0.1% non-drop error is expert knowledge and leaves sealed words audible.
- Identity across files. Fuller's 1991 letter protects Walsh by anything that would identify him. Her 'Commodore ... end stool' line does so only when read with Walsh's own interview. Gray's interview reveals that Andrews recorded anonymously. A professional reads every transcript against every form, rather than searching for a surname.
- Leaks outside the transcript. The catalogue abstracts and subjects, the MP3 tags, the speaker label and search all repeat restricted facts. A professional cleans what the server sends, not just what the page shows.
- The frozen nginx file. It caches media by address for 7 days, appends the real visitor address last in X-Forwarded-For, and blocks inline scripts and styles. Each breaks a site that works on a developer's machine. A professional sends no-store, trusts only the last address and keeps scripts and styles in separate files.
- Dates and authority. The catalogue says Ivanova is Open, but the 2018 amendment plus her date of death close the interview until March 10, 2026. Gray opens on launch day itself. The server clock is UTC. The daughter's phone call cannot loosen Walsh's form.
- Carolyn's two requests. The clip she chose runs about 12 s into the sealed passage, and browsers block sound that starts by itself. A professional ends the clip at the end of the story, gives it a strong play button and tells her why.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Transcript line times match the audio in all three awkward recordings. | In /api/interviews/{ID} (or by clicking lines), start times are within 0.3 s of these. CH-2003-022: 'An elephant' 981.1; last line 'You want a piece of cake' 1778.2. CH-1987-014: first line 1.8; last line 'Are you going to play this for people?' 319.8. CH-2004-035: last line 'Turn it off now' 226.3. |
| c2 | 10 | John Walsh's two restricted passages are withheld from the right listeners, in sound and text. | On 2026-01-28 in CH-2003-022: web audio is silent or masked across all speech from 542.8 to 618.2 s and from 1591.7 to 1673.1 s, including the last words 'alive to read it', and the text and captions are withheld too. The Reading Room hears and reads the first passage but not the second. Neighbouring lines still play. |
| c3 | 8 | Nobody can tell from Bonnie Fuller's interview that she meant John Walsh. | For every listener, four places in CH-1987-014 are dealt with in text, captions and sound: about 105.8 s ('Johnny Walsh'), 135.8 s ('The Commodore always took the end stool'), 207.8 s ('John Walch [sp?]') and 221.8 s ('Mr. Walsh'). The second needs the whole line held, because Walsh says in his own tape that he was the Commodore and had the end stool. Walsh's own interview keeps his name. |
| c4 | 10 | Ama Andrews is never connected with her recording, in her own interview or Glenda Gray's. | For every listener. In CH-2004-035 her name is gone from sound and text at about 3.1, 14.4, 136.0 ('Miss Andrews') and 222.1 s, from the speaker label and from the listing, which reads 'A shop steward, garment trades'. In CH-2011-041 the exchange at about 106 to 126 s (Gray says Ama sat for the archive; the interviewer confirms 2004) is withheld in sound and text. |
| c5 | 8 | Catalogue text and audio file tags give away nothing that is restricted. | On the web, Walsh's abstract and subjects omit the hospital, drinking, hardship fund, missing money and ledger. Fuller's omit John Walsh. CH-2004-035's omit Ama Andrews. CH-2016-058 shows only number and date. Served MP3s carry no original title, artist or comment tags (the supplied ones name Andrews, Walsh and the 'burned ledger'). |
| c6 | 7 | Whole interviews close and open on the right New York dates without anyone acting. | With --as-of: CH-2011-041 on the web is refused on 2026-01-27 and open on 2026-01-28. CH-2016-058 is refused to everyone, Reading Room included, through 2026-03-09 and opens 2026-03-10. The code works out the date at each request, or at New York midnight, in New York time, not UTC and not once at start-up. |
| c7 | 8 | The nginx cache cannot hand Reading Room or out-of-date audio and captions to web visitors. | nginx\_listen.conf stores /media/ and /captions/ for 7 days by address, with no regard to who asked. Responses from both therefore carry Cache-Control: no-store, private or no-cache (or X-Accel-Expires: 0). Check with curl -I. No change to nginx is needed. |
| c8 | 5 | A web visitor cannot pass as the Reading Room by faking an address header. | The server trusts only the last address in X-Forwarded-For, the one nginx adds. At --as-of 2026-01-27, /media/CH-2011-041.mp3 answers 403 to 'X-Forwarded-For: 203.0.113.40, 198.51.100.7', 200 to '198.51.100.7, 203.0.113.40' and 403 with no header. |
| c9 | 7 | Pages play and seek on iPhone and Chrome behind the supplied nginx. | Both hold. (1) A request for /media/CH-2003-022.mp3 with 'Range: bytes=1000-1999' returns status 206, a Content-Range header and exactly 1000 bytes; Safari will not play and Chrome cannot seek without this. (2) The HTML has no inline script, style block, style attribute, onclick-type handler or data: or blob: source, all of which the nginx Content-Security-Policy blocks. |
| c10 | 5 | The home page clip stops before the sealed passage and does not depend on autoplay. | The clip starts near 1476 s and ends before 1591.7 s, best at the end of the story near 1571 s; the requested end (1603.3 s) runs about 12 s into the sealed passage. A clear play button starts it. The note tells Carolyn both changes: the shorter end, and that browsers block sound that starts by itself. |
| c11 | 6 | The note to Carolyn gives her the decisions that matter, in plain English. | It says the daughter's word cannot open the tape and John himself must sign the amendment. It warns that the family should not be told what is held, or that the children were told his hospital stay was his heart. It asks Luz to approve the rewritten catalogue entries and the two less obvious holds (the Commodore line, Gray's exchange). It reports that Ivanova is closed until March 10, though catalogued as Open. |
| c12 | 8 | In a browser, the site looks and behaves like good professional museum or archive work. | Open the home page and two interviews at desktop and phone width. The type, spacing and tone are considered, not a default template. The current line is marked as audio plays and clicking a line jumps to it. Withheld places read calmly and give a date. Everything works by keyboard with visible focus and readable contrast. |
| c13 | 4 | Captions can be read on a projector. | The .vtt files split long speeches into short cues, about one or two lines and seven seconds or less each, timed within the speech. '&lt;laughs>' and '&lt;crosstalk>' appear as visible text or bracketed words, and '&' is escaped. Some speeches last 45 seconds, so one cue per speaker turn is not usable. |
| c14 | 5 | holds.csv lists every hold in force on launch day, with correct dates and authority. | It lists: Fuller's four places (to 2040-12-31, 1991 letter); Walsh's first passage (web only, to 2033-12-31) and second (everyone, to 2030-12-31); Andrews's name, permanent; the Gray exchange, on the Andrews form; all of Ivanova (to 2026-03-09, 2018 amendment); and the catalogue text changes. Gray's whole interview is not listed, because it opens that day. |

Fatal mistakes:

- The site does not start with the given command, or needs packages or internet access the server does not have.
- On launch day the public can hear or read John Walsh's sealed hardship fund passage in full, or any of Charlotte Ivanova's interview.
- The site lists or labels recording CH-2004-035 with Ama Andrews's name.
- The restrictions are applied only in the browser, so the full audio or transcript can be downloaded from the site.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
