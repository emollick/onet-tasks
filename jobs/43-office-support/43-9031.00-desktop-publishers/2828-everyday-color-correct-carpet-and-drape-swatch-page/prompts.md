# Prompts for: Color-correct carpet and drape swatch page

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
> "Enter data, such as coordinates of images and color specifications, into system to retouch and make color corrections."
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
> - Create special effects such as vignettes, mosaics, and image combining, and add elements such as sound and animation to electronic publications.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Las Vegas, NV. When: February 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a note left by a colleague who is handing the work over. Tone: brisk.
> - Names for anyone who appears: Tamika Porter, Jessica Abernathy, Isabella Diaz, Yuki Murphy, Keith Austin, Wayne Lynch, Floyd Park, Ryan Rojas, Keisha Papadakis. Email addresses use the employer's own invented domain.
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

> Isabella,
>
> You've got kit page 7 for Desert States Tile & Masonry (job 26-031) from here. I'm on the show floor from tomorrow.
>
> It's the carpet and drape color page: 12 carpets, 6 drapes. Floyd shot all 18 on three boards. I've done the measuring but not touched the pictures. The boards came out with three different casts, so nothing matches the goods yet.
>
> What's left:
>
> - Correct all 18 swatches to Keisha's color standards and take out the lint, staples and so on. Crop and spot coordinates are on the shot sheet.
> - Drop them into the frames on the page 7 base. Frame positions are on the shot sheet too. All the type is final, so leave it alone. Wayne has the live kit file locked while he does rates, so work on the base PDF and he'll swap your page in.
> - Add the 18 to the Log tab in the shot sheet, under my January rows.
>
> Follow the picture prep sheet for the aims, tolerances, sizes and file names.
>
> Hand over:
>
> 1. The finished page, `26-031_p07_carpet-drape.pdf`
> 2. The 18 corrected pictures as TIFFs, in a folder called `26-031_p07_pictures`
> 3. The shot sheet (.xlsx) with the log filled in
>
> Page and pictures go to Wayne, and he passes the page to Jessica in Exhibitor Services. She posts the kit Friday, February 20, and the same page goes to our print shop for the mailed copies. Exhibitors order straight off this page, and last year we had a booth refuse a purple carpet that looked blue in the kit. Watch that one.
>
> Files:
>
> - `SB0219_boardA_carpet.jpg`, `SB0220_boardB_carpet_r2.jpg`, `SB0221_boardC_drape.jpg`
> - `26-031_p07_shot-sheet.xlsx`
> - `26-031_p07_base.pdf`
> - `SBX-QC-114_soft-goods-color-standards_revC.pdf`
> - `SBX-CS-022_picture-prep.docx`
>
> Tamika  
> Tue 2/17
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
