# Translate a truck-scale kiosk into Spanish

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Interpreters and Translators](../README.md) › everyday assignment for O\*NET task 9339

> **O\*NET task:** Adapt software and accompanying technical documents to another language and culture.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Translate the on-screen text, printed ticket, sign and text messages of a self-serve truck scale, plus its four-page driver guide, into Spanish for mostly Mexican drivers. |
|:---|:---|
| Employer (invented) | Pumpkin Creek Scale & Controls, Bridgeport, NE |
| To hand over | Spanish kiosk text file (.po) and four-page Spanish driver guide (Word) |
| Time a person needs from scratch | **11 hours** (three estimates: 9, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Kiosk meeting, Tuesday 2/10/26**  
> There: Austin, Frances, Jesse, Juan, Emily, me (Cheryl, typing). Adam Henderson from Redington Bean & Grain was on the phone for the first half.
>
> - Adam's new kiosk goes in the first week of March. He figures about half his drivers would sooner read Spanish. Most of them are from Mexico, Chihuahua mainly, and there are a few from Guatemala. Lots of them have never used a kiosk.
> - Right now the ESPAÑOL key doesn't do anything. Austin wants it working in 4.2, for Adam and for everybody after him.
> - The keys and the front panel already have Spanish on them, and those are staying as they are. Adam's panel is made.
> - Juan's advice: keep it polite and short, the way you'd talk to a driver, not like a manual.
>
> **ACTION ITEM: Emily, put RollOn 4.2 into Spanish, by end of day Wednesday 2/18**
>
> Two things to send back:
>
> 1. The kiosk text, everything in `rollon_driver.pot`. That covers the screens, the ticket, the pole sign and the text messages. Send it as `rollon_driver.es_US.po`. Jesse loads it as is Thursday morning, then Juan runs a few pretend trucks through it on the shop kiosk. Jesse's notes on what fits where are in the file.
> 2. The driver guide, as a Word file, `RollOn_Driver_Guide_ES.docx`. Same look as the English one. It has to stay at four pages, since Frances prints it on one 11x17 sheet, folded. The Spanish one is RK-DG-42-ES.
>
> What's in the folder:
>
> - `rollon_driver.pot`
> - `RollOn_Driver_Guide_EN.docx`
> - `RollOn_4.2_screens_EN.pdf`, which Jesse grabbed off the shop kiosk so you can see where things show up
> - `keypad_overlay_PCS-OV-07C.png`, the front panel
>
> Both go to jesse@pumpkincreekscale.com, copy Frances and me.
>
> Next meeting is Tuesday 2/24. Karen's bringing the rolls.
>
> Cheryl

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RollOn\_4.2\_screens\_EN.pdf](inputs/RollOn_4.2_screens_EN.pdf) · PDF, 79 KB
- [RollOn\_Driver\_Guide\_EN.docx](inputs/RollOn_Driver_Guide_EN.docx) · Word document, 61 KB
- [keypad\_overlay\_PCS-OV-07C.png](inputs/keypad_overlay_PCS-OV-07C.png) · picture, 102 KB
- [rollon\_driver.pot](inputs/rollon_driver.pot) · POT file, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [rollon\_driver.es\_US.po](output/rollon_driver.es_US.po) · PO file, 20 KB
- [RollOn\_Driver\_Guide\_ES.docx](output/RollOn_Driver_Guide_ES.docx) · Word document, 62 KB

RollOn\_Driver\_Guide\_ES.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RollOn_Driver_Guide_ES.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RollOn_Driver_Guide_ES.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> The RollOn 4.2 Spanish is done: the kiosk text (all 120 entries) and the driver guide, still four pages. I can't email from here, so both files still need to go to Jesse, with copies to Frances and Cheryl.
>
> Every kiosk line fits Jesse's limits with the blanks filled in. The text messages stay within 160 characters and avoid the accents that split them. Key names match the front panel (ACEPTAR, BORRAR, CANCELAR, AYUDA, boleta). Screen, sign and ticket wording in the guide matches the kiosk text.
>
> **Jesse**
> - **AM/PM may disappear in Spanish.** I left the clock pattern alone as you asked. On the Linux system I tested, Spanish (es_US) has no AM/PM text, so 2:42 PM shows as "2:42". Check the start screen, the ticket, and the times in the messages.
> - **The start screen language line is in English on purpose.** It reads "For English, press ENGLISH".
> - **The translator name in the file header is blank.** Fill it in if you want one there. I dated the header 2/18.
>
> **Juan, please listen for these on the shop kiosk**
> - **Sign:** PULL FORWARD is AVANCE and GO AHEAD is PUEDE SALIR, so drivers can't mix them up.
> - **Crops:** sugar beets are "Betabel azucarero", the Mexican word; Guatemalans may say "remolacha". Light red kidney is "Frijol riñón rojo claro". Hard red winter is "Trigo rojo duro invierno", which drops a "de" to fit.
> - **Yard words:** pit is "fosa", probe is "sonda", and field or bin is "parcela o silo".
> - **Ticket:** test weight is "Peso/bushel", because the usual term was too long. Dockage is "Impurezas", not "descuento", which sounds like money off.
>
> **Frances**
> - **Check it in Word before you print.** I checked the page count in LibreOffice, not Word.
> - **I added a few things for these readers.** There are metric equivalents for 5 mph, 50 feet and 0 °F. There are also dates for Memorial Day, Labor Day and Thanksgiving, since Labor Day is May 1 in Mexico and Guatemala.
>
> **Question for Cheryl or Austin**
> - Is the "Already weighed in" advice right in the English guide? It says to press HELP, but the screen asks "Are you weighing out?" and takes ENTER for yes. I translated both as written. If the guide should change, both languages need it.
>
> Files are in /work/output:
> - rollon_driver.es_US.po
> - RollOn_Driver_Guide_ES.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every kiosk message is translated, fits its space limit and matches the wording on the keys. The guide is accurate, natural Spanish for these drivers, quotes the screens exactly and stays at four pages.
- **Nothing** (counts). Every kiosk line is translated and fits its space, and key names match the panel. The guide stays at four pages, quotes the same screen wording, and reads politely and plainly for Mexican and Guatemalan drivers.
- **Nothing**. Every kiosk line is translated and fits its space. The guide stays at four pages, matches the kiosk wording and front panel, and reads as polite, plain Spanish that Mexican drivers would understand.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The kiosk text is complete, fits every length limit and uses the key names on the panel. The four-page guide quotes the screens, ticket and sign exactly, in polite, plain Spanish suited to drivers. No real mistakes were found; it is ready to load and print.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every kiosk line fits its character limit, matches the printed keys, and reads as natural, polite Mexican Spanish a driver would understand. | Natural, polite Mexican trucking Spanish that fits every character limit and matches the panel keys and the guide word for word. | Every kiosk line fits its character limit in natural, polite Mexican Spanish, and the guide quotes the screens, keys and sign word for word. |
| What holds it back | A few terms, such as the kidney bean name, are literal, and the pole sign table splits across two pages. | A few phrases are stiff or literal, such as the bean class name, and no note flags choices for Juan to check. | A few crop names, such as the literal kidney bean term, are stiff, and no note flags wording choices for Juan to check. |
| Why this grade | Both files are complete and usable as delivered. Text fits the kiosk, text messages follow the accent rule, the guide quotes the screens exactly and stays at four pages. Most professionals would slip somewhere on those limits. | Both files are complete and ready to use. Every line fits its space, text messages avoid the problem accents, the guide stays at four pages and quotes the screens exactly, and the Spanish sounds like someone talking to a driver. | Both files are complete and ready to use. The text fits the tight limits, text messages avoid the problem accents, the guide stays at four pages, and the Spanish sounds like someone talking to a driver. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every kiosk line is translated and fits its space, key names match the panel, and the guide is accurate, natural Spanish on four pages. The shop test already planned covers the points flagged in the message.
- **Nothing** (counts). Every kiosk line is translated, fits its length limit and matches the key names on the panel. The guide is complete, accurate, plainly worded, agrees with the kiosk text and stays at four pages.
- **Nothing**. Every kiosk line is translated, fits its space and uses the names on the keys. The guide matches the screens, keeps its look and stays at four pages. The Spanish is polite, short and natural for these drivers.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The Spanish is complete, polite and natural for these drivers. Every kiosk line fits its space, the guide matches the kiosk wording and panel keys, and it stays at four pages. No real mistakes were found, and the cover message flags the points worth testing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every kiosk line fits its limit and matches the panel and guide, in polite, plain Mexican Spanish that drivers will understand. | Every kiosk line fits its character limit in natural, polite Mexican Spanish, and the guide quotes the screens, keys and sign word for word. | Every kiosk line fits its limit with blanks filled, in natural, polite Mexican Spanish that matches the panel keys and the guide. |
| What holds it back | A few phrases are slightly stiff or squeezed to fit, and the guide's page count was not checked in Word. | A few tight phrases read slightly clipped, such as "Trigo rojo duro invierno", and the page count was not checked in Word. | The guide's page count was not checked in Word, and the sign table splits across pages three and four. |
| Why this grade | Both files are complete and usable as sent. All length and accent rules are met, wording matches across kiosk, panel and guide, and the note flags real risks, such as missing AM/PM, that most translators would miss. | Both files can be used as delivered. The Spanish suits the drivers, all length and accent rules are met, the guide stays at four pages, and the message flags real issues like the vanishing AM/PM. | Both files are complete and ready to load or print. The Spanish sounds like someone talking to a driver, the tight length and accent rules are met, and the note flags real issues such as missing AM/PM. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- PO structure: all 120 entries plus the header are present, with the same msgids, contexts, order and developer comments as the .pot. No entry is empty, the fuzzy flag is removed, and the language and plural header are valid for Spanish. msgfmt was not available, so I checked with my own parser.
- Placeholders: every %(name)s and %(n)d matches the source in all singular and plural forms.
- Length limits with the longest blanks filled in: no line is over. The tightest are 28/28 (text-copy title), 24/24 (wheat), 14/14 (Frijol partido) and 12/12 (A LA OFICINA).
- Text messages: 152, 159 and 152 characters at the longest fill. None uses an accented a, i, o or u.
- Key names: ACEPTAR, BORRAR, CANCELAR, AYUDA, ESPAÑOL, HABLE AQUÍ and BOLETA match the front panel image, and 'oprima' matches the panel's verb.
- Guide against kiosk text: every screen, ticket and sign string quoted in bold in the guide matches a msgstr exactly.
- Guide facts: the phone number, hours, harvest dates, holidays, 56 and 60 lb bushels, 100 lb cwt, 200 lb helper, three tries and two copies match the English. The metric conversions and added holiday dates are correct.
- Guide layout: it renders at four pages in LibreOffice, with the same look as the English. The sign table also splits across pages 3 and 4 in the English original. The footer reads RK-DG-42-ES.
- Safety text (trailer entry, flowing grain, smoking and flame distance, stay in the cab): the meaning is carried over completely.
- Message claims: es\_US has empty AM/PM strings in the system locale file, as stated. The 'Already weighed in' conflict between the guide and the screen is real and is in the English source.

Inspector 2:

- Parsed both .pot and .po: all 120 entries are present, msgids, contexts and comments are unchanged, nothing is empty, placeholders match, and both plural forms are filled in.
- Expanded every blank to Jesse's longest values and measured each line: none goes over its max. The tightest are 28/28, 24/24, 12/12 and 159/160.
- Checked the text messages for accents that split them: no accented a, i, o or u. Only the opening question mark is used, and it is allowed.
- Compared key names with the front panel PNG: ACEPTAR, BORRAR, CANCELAR, AYUDA, HABLE AQUÍ and BOLETA all match.
- Read all 120 translations against the English and Jesse's notes (split load, pit, probe, dockage, empty truck, gender-neutral greeting, English language line on the start screen): the meanings are right.
- Matched every bold kiosk, sign and ticket phrase in the guide to the .po text: all match.
- Compared the guide with the English section by section: all steps, table rows, the danger box, phone number, hours and season dates are there and correct.
- Checked the added conversions and holiday dates: 8 km/h, 15 m, −18 °C, Memorial Day, Labor Day and Thanksgiving are right.
- Rendered the guide in LibreOffice: four pages, same layout as the English, footer RK-DG-42-ES, nothing cut off or overlapping.
- Checked the claims in message.md (entry count, limits, blank translator name, AM/PM warning, the 'Already weighed in' mismatch between guide and screen): no false claim found. The AM/PM behavior was not re-run here because no es\_US locale is installed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Completeness: the .pot has 120 entries (5 with plural forms), so the .po needs 125 filled strings, with msgid and msgctxt unchanged, UTF-8, Language es\_US, Plural-Forms nplurals=2; plural=(n != 1), and no fuzzy flag left on the header. Every %(name)s / %(n)d blank must survive exactly.
   - The work **agrees**
2. Length limits count blanks at their longest value: title 28, body 96, bottom line 44, list 24, field label 20, ticket label 14, ticket line 42, pole sign 12, text message 160. A full trial translation met all of them, e.g. 'Súbase por completo y pare' (26), 'Trigo rojo de invierno' (22), 'A LA OFICINA' (12).
   - The work **agrees**
3. Text messages must avoid á, í, ó and ú (Jesse's note: they split the message), while é, ñ, ü, ¿ and ¡ are allowed: 'Camion', 'bascula'. Filled length 160 or less; the trial versions came to 152, 148 and 147.
   - The work **agrees**
4. Key names must be the ones printed on the panel: ENTER = ACEPTAR, CLEAR = BORRAR, CANCEL = CANCELAR, HELP = AYUDA. The panel also sets ticket = boleta and the formal 'oprima' (usted).
   - The work **agrees**
5. The start-screen line 'Para español, oprima ESPAÑOL' reverses to English in the Spanish file, e.g. 'For English, press ENGLISH', per its comment.
   - The work **agrees**
6. Date pattern '%A, %B %-d, %Y' becomes '%A, %-d de %B de %Y' (martes, 10 de febrero de 2026). The time pattern '%-I:%M %p' stays unchanged.
   - The work **differs, and the work is right**: Only the comma after the weekday is missing; 'martes 10 de febrero de 2026' is normal Mexican usage. Time pattern unchanged.
7. The guide quotes 43 different kiosk strings (screen titles, list choices, ticket labels, sign messages); each must read exactly as in the .po. Ticket labels and sign messages stay in their own short forms.
   - The work **agrees**
8. The guide stays at four pages with the figure, A to J table, numbered steps, danger box and tables kept, and the footer code changed to RK-DG-42-ES. The English layout with 25 percent more text still runs to four pages. Units stay lb, bushel and cwt (100 lb, not a metric quintal of 100 kg).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
