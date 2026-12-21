# Prompts for: Draw final exterior elevations and construction details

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
> Occupation: Architects, Except Landscape and Naval. Plan and design structures, such as private residences, office buildings, theaters, factories, and other structural property.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop final construction plans that include aesthetic representations of the structure or details for its construction."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare scale drawings or architectural designs, using computer-aided design or other tools.
> - Plan or design structures such as residences, office buildings, theatres, factories, or other structural properties in accordance with environmental, safety, or other regulations.
> - Prepare contract documents for building contractors.
> - Integrate engineering elements into unified architectural designs.
> - Plan layouts of structural architectural projects.
> - Prepare information regarding design, structure specifications, materials, color, equipment, estimated costs, or construction time.
> - Create three-dimensional or interactive representations of designs, using computer-assisted design software.
> - Design or plan construction of green building projects to minimize adverse environmental impact or conserve energy.
> - Design environmentally sound structural upgrades to existing buildings, such as natural lighting systems, green roofs, or rainwater collection systems.
> - Design structures that incorporate environmentally friendly building practices or concepts, such as Leadership in Energy and Environmental Design (LEED) standards.
> - Perform predesign services, such as feasibility or environmental impact studies.
> - Develop marketing materials, proposals, or presentations to generate new work opportunities.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Miami, FL. When: January 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: friendly and a little scattered.
> - Names for anyone who appears: Isabella Edwards, Gregory Fields, Joseph Mills, Emma Russell, Elizabeth Bergstrom, Jack Yoshida, Gary Green, Willie Bowman, Scott Harper. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Architects, Except Landscape and Naval. Plan and design structures, such as private residences, office buildings, theaters, factories, and other structural property.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Elizabeth Bergstrom <ebergstrom@archcreek-univ.edu>  
> **To:** Jack Yoshida <jyoshida@archcreek-univ.edu>  
> **Cc:** Isabella Edwards <iedwards@archcreek-univ.edu>  
> **Date:** Tuesday, January 20, 2026, 8:12 AM  
> **Subject:** North Fields: the last two sheets
>
> Morning Jack! Hope the long weekend was good. Mine was mostly rain and a birthday party for nine-year-olds.
>
> North Fields Support Building (25-117) is nearly there, and the two sheets left are yours:
>
> - **A-201 Exterior Elevations.** All four sides.
> - **A-301 Wall Section & Details.** 1 is the wall section through the west window at Women 101. Then 2 eave, 3 window head and sill (both in the one detail), 4 base and wainscot cap at the west bed, 5 the issue counter at its sill. The 1 and 5 marks are already on A-101, so please keep those numbers.
>
> These are the real ones, for permit and bid, so finished sheets a contractor can build from. Emma's committee will look at the elevations too, and she loved the stone and the green band, so make them look like the building. You know how we do it.
>
> Everything should be in the folder: your A-101 (PDF and DXF), Gary's S-301, Scott's schedules, Isabella's notes from the 14th, our drawing standard and the blank title block. Oh, and the door frame details are on A-601 and done, so no need to draw those again. Same for site work, that's all on civil.
>
> Please send back:
>
> - one PDF with both sheets, full size 24x36
> - a DXF of each sheet
>
> By end of day Thursday, please. Isabella prints Friday morning and I'd like to read through them with a coffee first. Title block date is the 23rd, same as the rest of the set, with you as drawn and me as checked.
>
> Thank you! And remind me I still owe you a lunch from the Tennis Center job.
>
> Elizabeth
>
> Elizabeth Bergstrom, AIA  
> University Architect  
> Facilities Planning, Design & Construction  
> Arch Creek University, Miami, FL
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
