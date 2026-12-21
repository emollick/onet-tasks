# Prompts for: Build an animated, sounding clock exhibition guide

[Back to the assignment](README.md) · [all prompts of the study](../../../../prompts/README.md)

Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.

## 1. The AI that wrote the assignment

System prompt:

> You write work assignments that are just like the real work of an occupation. You know how work in each occupation is really done: what people are handed, what they hand back, and what an ordinary week of it looks like. You build each assignment as a small folder of files.
>
> You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **The task**
>
> Occupation: Desktop Publishers. Format typescript and graphic elements using computer software to produce publication-ready material.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Create special effects such as vignettes, mosaics, and image combining, and add elements such as sound and animation to electronic publications."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Operate desktop publishing software and equipment to design, lay out, and produce camera-ready copy.
> - Position text and art elements from a variety of databases in a visually appealing way to design print or web pages, using knowledge of type styles and size and layout patterns.
> - Check preliminary and final proofs for errors and make necessary corrections.
> - View monitors for visual representation of work in progress and for instructions and feedback throughout process, making modifications as necessary.
> - Enter text into computer keyboard and select the size and style of type, column width, and appropriate spacing for printed materials.
> - Prepare sample layouts for approval, using computer software.
> - Import text and art elements, such as electronic clip art or electronic files from photographs that have been scanned or produced with a digital camera, using computer software.
> - Study layout or other design instructions to determine work to be done and sequence of operations.
> - Select number of colors and determine color separations.
> - Convert various types of files for printing or for the Internet, using computer software.
> - Edit graphics and photos, using pixel or bitmap editing, airbrushing, masking, or image retouching.
> - Enter data, such as coordinates of images and color specifications, into system to retouch and make color corrections.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Spokane, WA. When: November 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: formal.
> - Names for anyone who appears: Dylan Castillo, Deborah Edwards, Hector Banks, Graciela Lindqvist, Peggy Santiago, Lawrence Black, Otis Reynolds, Yasmin Hansen, Judy Knight. Email addresses use the employer's own invented domain.
> - Invent organization names that sound like real ones in that trade and place.
>
> **What kind of work**
>
> Make it an ordinary piece of this job's real work: the kind that comes up every week or every month, and that a good, experienced professional working with normal care is expected to do well. Think first of three or four different pieces of work that this line covers in practice, and take one that people in the job would recognize at once as typical.
>
> - **Size.** Give it the size this work really has. Some of it takes an hour, much of it takes half a day, and some takes a day or two.
> - **Product.** Ask for the finished thing this work really produces, at full professional size: the drawing, the program, the schedule, the score, the lesson, the contract, the reconciled ledger. Do not ask for a sample or an outline of it, or for a report about it unless a report is what this work produces. Ask for one thing, or for the few things that normally go out together. Leave out the extra memo or summary unless this person would really want one.
> - **Skill.** It must call for the knowledge of this occupation, not generic office work.
> - **Texture.** Real files have odd cases, abbreviations and old entries, and so may yours, because that is how such files come about. But set no traps. Nothing is there to catch the worker out, nothing is missing that this person would obviously have sent, and the request is not vague on purpose.
> - **Sound.** Everything the work depends on is in the files or is standard knowledge in the occupation. The request can be met, and the files agree with it and with each other. Work out the main answers yourself, with code or careful reasoning, to be sure of that.
>
> **What to build**
>
> **assignment/brief.md** is the request, exactly as the worker would receive it, in 80 to 350 words. It says what is wanted, who it is for and what to hand over, with the file type. It reads as if that person typed it. It does not explain the trade to the worker, describe how the work will be judged, or mention tests, AI or O\*NET.
>
> **assignment/inputs/** holds one to eight files with everything the worker needs, in the formats this job really uses (.xlsx, .csv, .docx, .pdf, .eml, .txt, .png, .dxf, .json and so on). Make them with scripts. Real documents are specific: reference numbers, dates, enough rows or pages to feel like the real thing. Keep the total under 3 MB. If the work needs no source material, supply at least the one document such a request would come with.
>
> **key/card.json** is a private record of the assignment, in this shape:  
> {  
>   "title": "imperative title of 3 to 8 words, such as 'Reconcile the March operating account'",  
>   "summary": "one sentence, under 30 words, telling a general reader what the worker was asked to do",  
>   "employer": "the organization and place, such as 'Harlan Creek Dental Group, Boise, ID'",  
>   "deliverable": "what is handed over, such as 'Excel workbook' or 'Floor plan drawing and parts list'",  
>   "expert_hours": 3.0,  
>   "answers": ["each main answer that can be checked, with its value and how it follows from the files"]  
> }  
> expert_hours is your honest estimate of the hours an experienced professional would normally spend. Give three to eight answers, or fewer where the work is mostly a matter of craft.
>
> Put scratch scripts in scratch/. Nothing from key/ or scratch/ may show up in assignment/, including in file properties, comments, hidden sheets or file names.
>
> **Before you finish**
>
> Open each input file and read it as the worker would. Read the brief once more and check that someone who sees only the brief and the inputs could do all of it. Check that card.json parses. Then reply with the single word done.

## 2. The AI that did the work

Claude Opus 5.6, effort "high". The request and its files were all it got.

System prompt:

> You work in this occupation: Desktop Publishers. Format typescript and graphic elements using computer software to produce publication-ready material.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Deborah Edwards, Exhibitions Chair, Inland Empire Horological Society  
> **To:** Production Desk, Garland Avenue Publication Services <production@garlandavenuepubs.com>  
> **Cc:** Dylan Castillo <dylan@garlandavenuepubs.com>  
> **Date:** Monday, November 16, 2026  
> **Subject:** Electronic guide for "The Striking Hour"
>
> Dear Production Desk,
>
> Further to my conversation with Mr. Castillo, I enclose the materials for the electronic guide to our exhibition, "The Striking Hour: Six Clocks from Spokane Homes," which opens at Latah Hall on Saturday, December 5. Visitors will read it on the gallery's six iPads, held upright, in Apple Books. The gallery has no dependable wireless service, so everything must be contained in the file.
>
> The guide has ten pages. The media schedule sets out what each one requires: a cover mosaic made from our members' dials, soft oval vignettes for three of the clocks, moving pendulums for two, a cuckoo that appears when it calls, and a single picture of all six clocks standing together in the gallery. Each clock's page should also let the visitor hear it strike. Mr. Banks's measurements and notes on the moving parts are in the same workbook.
>
> The text has been approved by our committee, and I ask that it be used as written. Our style sheet gives the colors and general manner of our publications; the page design is otherwise in your hands.
>
> Kindly send us, by Tuesday, November 24:
>
> 1. the finished guide, as a fixed-layout EPUB 3 file, ready to load on the iPads; and
> 2. the finished cover by itself, as a JPEG of 1800 x 2400 pixels, for the Latah Hall events page.
>
> Enclosed are the guide text, media schedule, style sheet, our emblem, Mr. Banks's photographs with a contact sheet, the sound recordings, and the sixty member dials.
>
> With our thanks for your care in this matter, I remain
>
> Yours sincerely,
>
> Deborah Edwards  
> Exhibitions Chair  
> Inland Empire Horological Society
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
