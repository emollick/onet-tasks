# Build the Week 3 Spanish course page

[All jobs](../../../README.md) › [Education](../../README.md) › [Foreign Language and Literature Teachers, Postsecondary](../README.md) › everyday assignment for O\*NET task 20099

> **O\*NET task:** Develop and maintain Web pages for teaching-related purposes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a web page on formal Spanish commands for a health-care Spanish course, with vocabulary, grammar, a translated discharge sheet and self-checking practice, and update the site's home page. |
|:---|:---|
| Employer (invented) | Chuckanut College of Health Sciences, Bellingham, WA |
| To hand over | Zipped course website folder with the new Semana 3 page and updated home page |
| Time a person needs from scratch | **8.5 hours** (three estimates: 7.5, 8.5, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#span-112** · Monday, September 28, 2026
>
> **Evelyn Stallworth** 10:12 AM  
> hey Keisha! any chance you can build the Semana 3 page for the SPAN 112 site? it's mandatos formales week and I'm buried in clinical placements. both sections use it so it's for Patrick's crew too
>
> **Patrick Santiago** 10:14 AM  
> yes please. mine came in last year saying "no tómelo" and left saying "no tómelo" 😂
>
> **Evelyn Stallworth** 10:17 AM  
> everything's in the folder:
> - `sitio/` is the live site (minus Semana 1, you don't need it). Semana 2 is the pattern. same sections, same order, same self-check exercises
> - `semana3_notas.docx` is what to cover, the practice sets and the dates
> - `vocabulario_SPAN112.xlsx`, Semana 3 tab. the mandato column is blank because I always did it live on the board. fill those in on the page, they'll want it to study from
> - Jeanette's English discharge sheet for Thursday's sim. your Spanish version of it is the lectura, and the pharmacy label in `sitio/img` goes with it
>
> you'll have to make up the practice items, I never had good ones. clinic stuff, things they'd actually say to a patient
>
> **Evelyn Stallworth** 10:19 AM  
> oh and on index.html, make Semana 3 a live link and switch the Esta semana box over to it. nav bar too
>
> **Kyle Butler** 10:26 AM  
> just send me a zip of the whole `sitio` folder with `semana-3.html` in it and I'll push it Friday morning. please keep it plain html using the css and js that are already there, the server blocks anything loaded from outside. and most of them open it on their phones fyi
>
> **Evelyn Stallworth** 10:28 AM  
> end of day Thursday is fine. thank you!! 🙏

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SimLab\_Case3\_discharge\_EN.pdf](inputs/SimLab_Case3_discharge_EN.pdf) · PDF, 3 KB
- [semana3\_notas.docx](inputs/semana3_notas.docx) · Word document, 38 KB
- [sitio/estilo.css](inputs/sitio/estilo.css) · style sheet, 4 KB
- [sitio/img/etiqueta-cefalexina.png](inputs/sitio/img/etiqueta-cefalexina.png) · picture, 47 KB
- [sitio/index.html](inputs/sitio/index.html) · web page, 6 KB
- [sitio/practica.js](inputs/sitio/practica.js) · JavaScript code, 4 KB
- [sitio/semana-2.html](inputs/sitio/semana-2.html) · web page, 22 KB
- [vocabulario\_SPAN112.xlsx](inputs/vocabulario_SPAN112.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [sitio.zip](output/sitio.zip) · ZIP archive, 62 KB

Covering note. The graders had it too.

> Semana 3 is ready in `sitio.zip`: the new `semana-3.html`, plus updates to `index.html` and `semana-2.html`. I tested it in desktop Chrome at phone and laptop widths, and every exercise scores correctly. I haven't tried it on an actual phone.
>
> **Kyle, before you push Friday**
> - **Copy these files over the live site; don't replace the whole folder.** The zip has no `semana-1.html` because I wasn't given it, so a straight swap would delete that page.
> - `semana-1.html` needs this line in its nav bar, after Semana 2: `<a href="semana-3.html">Semana 3</a>`
> - The css, the js and the label image are unchanged, and nothing loads from outside. The "Last updated" date on the index and the new page says October 2.
>
> **Evelyn**
> - **Mandatos:** all 35 are filled in. I put the English under the infinitive instead of in its own column, because on a phone the mandato column was cut off.
> - **Práctica 1:** it has no negatives or pronouns, since it's due Wednesday before you teach those.
> - **Práctica 3:** all nine of last fall's mistakes are in there as wrong answers. Some items combine two.
> - **Lectura:** I worded it to avoid anything they'd need the subjunctive for, such as *al sentarse o acostarse* for "when you sit or lie down". Words that aren't on the vocabulary list are in a table under the label.
> - **Index:** besides the link, the nav bar and the Esta semana box, I moved the calendar highlight to week 3.
>
> **Patrick:** "No tómelo" is in the first item of Práctica 3. Práctica 2 also has four negatives where they have to type the pronoun in front.
>
> **For Jeanette, if one of you can ask her**
> - Could she read the Spanish sheet before Thursday's lab? Every dose, time, date and phone number is as she has it.
> - Her ibuprofen line says every 6 hours but no more than 3 tablets in 24 hours. Every 6 hours could mean 4, so a student may ask during the teach-back. I left it as written.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The page is complete, follows the Week 2 pattern, and its commands, doses, dates and exercise answers are right. One phrase about removing stitches is slightly loose Spanish, but everyday clinic speech uses it and nobody would misunderstand.
- **Nothing** (counts). The page is complete, follows last week's pattern, and its doses, dates, exercises and answers are right. One phrase about removing stitches is slightly loose Spanish, but patients and students would understand it.
- **Nothing**. The page follows last week's pattern, the exercises and answers are right, and doses, dates and links match the sources. One phrase about removing stitches is loose grammar, but common in clinics and nobody would misread it.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Spanish discharge sheet says "Vuelva a la clínica… para quitarle los puntos", which grammatically has the patient coming back to remove someone's stitches. It should be "para que le quiten los puntos". The word list repeats the phrase; the meaning, date and time remain clear. *(wording)*

The verdict: The page is complete and ready to use: every command form, dose, date and phone number is right, and all the self-check exercises score correctly. The only flaw is one ungrammatical phrase about having stitches removed, in the Spanish discharge sheet and its word list.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | Every command form, dose, date and exercise answer is right, and the hints explain last year's actual student mistakes without giving the answer away. | The practice sets turn all nine of last fall's counted student errors into wrong choices, with hints that explain the problem without giving the answer. | Every practice item is realistic clinic talk, and the hints explain the error without giving the answer; all nine of last fall's mistakes appear as wrong choices. |
| What holds it back | One sentence in the Spanish discharge sheet, about coming back for stitches removal, is worded ungrammatically and is repeated in the word list. | One discharge-sheet line, "para quitarle los puntos", is loose Spanish that literally has the patient returning to remove someone else's stitches. | One line of the Spanish discharge sheet, "para quitarle los puntos", is ungrammatical for its meaning, and the word list repeats it. |
| Why this grade | The page is ready to publish: it follows last week's pattern, covers everything in the teacher's notes, works on phones and updates the home page. The only flaw is one awkward Spanish phrase whose meaning stays clear. | The page is ready to publish: every command form, dose and date checks out, the exercises work, and it follows last week's pattern. One awkward Spanish phrase is the only slip, and its meaning stays clear. | The page can go live as delivered. It follows last week's pattern, fills in every command correctly, keeps all doses and dates, and its exercises target real student errors. One awkward Spanish phrase is the only slip. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The new page follows last week's pattern. The Spanish commands, exercises and answers are correct, and the discharge sheet matches the English on every dose and date. The site links work, and the message says how to publish it safely.
- **Nothing** (counts). The page covers everything requested in the site's existing format. The Spanish is correct and natural, medical details match the English sheet, and the exercise answers are right. The note clearly tells Kyle how to publish it safely.
- **Nothing**. The page follows last week's pattern, the Spanish is correct and natural, doses and dates match the originals, and the answer keys are right. The message tells Kyle how to publish it without losing the Semana 1 page.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The Semana 3 page is complete and ready to post. The Spanish commands are correct, the discharge sheet keeps every dose, date and phone number, the exercises score properly, and it reads well at phone width. No mistakes were found.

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
| What it does best | A ready-to-publish page with correct commands, natural patient Spanish, and practice built around the exact mistakes students made last fall. | Correct, natural Spanish and well-targeted exercises use last fall's real student errors, with hints that explain the mistake without giving away the answer. | Natural, accurate Spanish discharge sheet and self-checking exercises built directly on last fall's real student errors, all in the site's existing pattern. |
| What holds it back | Some practice choices combine two errors, and the long gloss table sits below the reading, so phone users must scroll back and forth. | The word list under the reading is long and sits below the sheet, so phone users must scroll back and forth. | The verb table merges English under the infinitive, departing slightly from the Semana 2 layout, and it was not tried on a real phone. |
| Why this grade | Everything requested is there and correct: all 35 commands, a faithful Spanish discharge sheet, working exercises with helpful hints, and updated links. It also warns about the missing Week 1 page and a confusing ibuprofen dose. | Everything requested is there, correct and ready to publish. It matches last week's page, works on phones, keeps every medical detail, and warns about the missing Semana 1 file and an unclear ibuprofen instruction. | Everything requested is there and correct: all 35 commands, grammar in the teacher's order, faithful translation, working exercises with useful hints. The message also warns about the missing Semana 1 page and an unclear dosing line. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the zip with the original site: css, js and label image are byte-identical; semana-2.html differs only by the new nav link; index.html has the link, nav bar, Esta semana box, calendar row and date updated correctly
- Checked all 35 usted commands against the yo forms, spelling rules and written accents: all correct, and no verb from the Semana 3 tab is missing
- Compared the 28 other vocabulary entries and notes with the spreadsheet: they match
- Checked the grammar section against the teaching notes: points 1-6 in order, tone note and the one tú/usted line present; ustedes, double pronouns and the word 'subjunctive' left out as asked
- Compared the Lectura with the English discharge sheet line by line: all 13 instructions are there in order, and every dose, time, date, temperature, weight and phone number matches
- Read the Spanish for agreement, command forms, pronoun placement and accents: no errors found
- Checked the practice sets: 12, 8 and 6 items; all four verb groups in Práctica 1; four affirmative and four negative in Práctica 2; all nine of last fall's errors used as wrong answers in Práctica 3
- Ran the page in Chrome at 320, 360, 390 and 1280 px and submitted the keyed answers: 4/4, 12/12, 8/8 and 6/6
- Checked the phone layout: no page-level sideways overflow, the mandato column is visible at 390 px, and wide tables scroll inside their own box
- Checked in-page links (none broken) and confirmed nothing loads from outside
- Checked the week's dates, room, lab time and Quiz 2 date against the notes and index: they match
- Checked the message's claims, including the missing semana-1.html warning and the ibuprofen 6-hour versus 3-tablet question: they are accurate

Inspector 2:

- Diffed the zip against inputs/sitio: css, js and label image are unchanged. semana-2.html gains only the nav link. index.html changes the nav, Esta semana box, calendar link and highlight, and the Last updated date, as the message says.
- Checked the vocabulary against the Semana 3 tab: all 28 words and all 35 verbs are there. I worked out all 35 usted commands separately and every one matches, including accents (esté, dé, lávese, póngase, quítese, siéntese, acuéstese).
- Checked the grammar against the notes: sections are in her order, with the right five irregulars, the spelling reasons, pronoun placement, the accent rule and the closing note on tone. 'Subjunctive' does not appear on the page, and ustedes commands and double pronouns are left out.
- Compared the Lectura line by line with the discharge PDF: all 13 items are in order, and every dose, time, date and phone number matches. It also agrees with the pharmacy label. The commands are in bold and the off-list words are glossed.
- Counted the practice sets: 12 typed items covering all four groups, 8 typed pronoun items (4 affirmative, 4 negative), 6 multiple choice and 4 reading questions. All nine of last fall's mistakes appear as wrong answers.
- Ran every exercise in Chrome at 360, 390 and 1200 px with the keyed answers: 4/4, 12/12, 8/8 and 6/6, with no console errors or failed requests.
- Checked the phone layout: the page does not scroll sideways, the mandato column is fully visible at 390 px, and only the Note column scrolls.
- Checked the dates: Oct 5, 7, 8, 14 and 16, 2026 fall on the weekdays given, and the schedule and Quiz 2 match the notes and the index.
- Checked the claims in the message (missing semana-1.html, nav line to add, 35 commands, no negative commands or pronouns in Práctica 1, the ibuprofen query): all are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Vocabulary table covers the 63 Semana 3 entries with the blank command column filled for all 35 verbs (yo form minus -o plus opposite vowel, spelling changes, five irregulars): tomar → tome, tragar → trague, masticar → mastique, beber → beba, comer → coma, abrir → abra, cerrar → cierre, respirar → respire, toser → tosa, sacar → saque, descansar → descanse, terminar → termine, seguir → siga, mantener → mantenga, lavarse → lávese, tocar → toque, mojar → moje, cambiar → cambie, presionar → presione, poner → ponga, ponerse → póngase, quitarse → quítese, levantar → levante, mover → mueva, sentarse → siéntese, acostarse → acuéstese, llamar → llame, llegar → llegue, venir → venga, traer → traiga, ir → vaya, ser → sea, estar → esté, dar → dé, saber → sepa.
   - The work **agrees**
2. Pronouns attach to affirmative commands and precede the verb in negative ones: Tómela / No la tome; Siéntese / No se siente; Póngase / No se ponga. A written accent is needed when adding one pronoun to a command of two or more syllables (tómelo, siéntese, quítese), but not in deme or dele.
   - The work **agrees**
3. Correct forms for the nine logged student errors: No lo tome con leche; Tome una cápsula cada seis horas; Siéntese, por favor; Tómelo con comida; Trague la cápsula entera; Saque la lengua; Vaya a la sala de emergencias; Póngase la bata; Vuelva el viernes. The wrong versions serve as distractors in Práctica 3.
   - The work **agrees**
4. The Spanish discharge sheet keeps all 13 instructions under 4 headings, in order, with commands in bold and these facts unchanged: cefalexina 500 mg, 1 capsule every 6 hours for 7 days; ibuprofeno 400 mg, 1 tablet every 6 hours if needed, with food, at most 3 tablets in 24 hours; bandage dry for first 2 days, changed once a day; nothing over 10 pounds with the left hand for 1 week; return Friday, October 16 (viernes 16 de octubre), 9:30 am; call 360-555-0142 for 101 °F (38.3 °C) or higher; press for 10 minutes. The label image (28 capsules = 4 a day x 7 days) sits beside it with useful alt text.
   - The work **agrees**
5. Exercise counts and types from the notes: ¿Comprendes? 4 multiple choice; Práctica 1, 12 typed items covering regular, yo/stem-change, spelling and irregular verbs; Práctica 2, 8 typed items, 4 affirmative and 4 negative; Práctica 3, 6 multiple choice. Every item has data-respuesta and a data-pista giving the reason, and is scored correctly by the existing practica.js.
   - The work **agrees**
6. Dates on the page: Mon, Oct 5, forming commands (read vocabulary and Grammar 1–4 first); Wed, Oct 7, negatives and pronouns (Práctica 1 due); Thu, Oct 8, Sim Lab, 3:30–5:00 pm, Room 210, Case 3 (Lectura, Práctica 2 and 3 due); Quiz 2 on Wed, Oct 14.
   - The work **agrees**
7. index.html: calendar row 3 'próximamente' becomes a link to semana-3.html, the highlighted row moves from week 2 to week 3, the Esta semana box shows Semana 3 (October 5–9) with its three dates, and Semana 3 is added to the navigation bar on index.html, semana-2.html and semana-3.html.
   - The work **agrees**
8. Scope limits from the notes: no ustedes commands, no double pronouns, the word 'subjunctive' is not used, tú appears only as a one-line contrast, and nothing is loaded from outside the site folder.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
