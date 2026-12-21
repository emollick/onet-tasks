# Prompts for: Simulate coil hauler fuel cell cooling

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
> Occupation: Fuel Cell Engineers. Design, evaluate, modify, or construct fuel cell components or systems for transportation, stationary, or portable applications.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Simulate or model fuel cell, motor, or other system information, using simulation software programs."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze fuel cell or related test data, using statistical software.
> - Define specifications for fuel cell materials.
> - Manage fuel cell battery hybrid system architecture, including sizing of components, such as fuel cells, energy storage units, or electric drives.
> - Write technical reports or proposals related to engineering projects.
> - Design fuel cell systems, subsystems, stacks, assemblies, or components, such as electric traction motors or power electronics.
> - Identify or define vehicle and system integration challenges for fuel cell vehicles.
> - Calculate the efficiency or power output of a fuel cell system or process.
> - Coordinate fuel cell engineering or test schedules with departments outside engineering, such as manufacturing.
> - Authorize release of fuel cell parts, components, or subsystems for production.
> - Evaluate the power output, system cost, or environmental impact of new hydrogen or non-hydrogen fuel cell system designs.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Pittsburgh, PA. When: November 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: brisk.
> - Names for anyone who appears: Jordan Riley, Amanda Hawkins, Mei Day, Roy Lee, Roger Torres, Marvin Garrett, Ruben Freeman, Caleb Griffin, Monique Crawford. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Fuel Cell Engineers. Design, evaluate, modify, or construct fuel cell components or systems for transportation, stationary, or portable applications.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Monique Crawford, Turtle Creek Tractor Co. <monique.crawford@turtlecreektractor.com>  
> **To:** Caleb Griffin, Applications Engineering, Stanwix Power Modules <caleb.griffin@stanwixpower.com>  
> **Date:** Tuesday, November 10, 2026, 7:52 AM  
> **Subject:** TC85 hot-day cooling simulation, SPM-80
>
> Caleb,
>
> We need the thermal simulation of your SPM-80 in our TC85 coil hauler. The first customer trucks go to Nueces Bend in south Texas, where the design day is 43 °C. I have to pick the radiator core: the RC-2204 we fit now or the thicker RC-2206.
>
> First, match the model to Ruben's November 5 load bank run on unit 003, within 1 °C on stack outlet during the steady holds. I expect the core maker's tunnel numbers are optimistic on the truck. If so, scale the core heat rejection, tell me the factor, and use the same one for the RC-2206.
>
> Then run the eight cases on the Cases sheet over the Nueces Bend duty cycle, and find the ambient limit for each core. The pass mark is on that sheet.
>
> Please send:
>
> 1. The model, as Python 3 or a live Excel workbook. Roger will rerun it here, so it has to read our files as they are.
> 2. A results workbook (.xlsx) with the load bank comparison, the case table, the ambient limits and the 1-second traces for all eight cases.
> 3. A PDF, two pages at most, with the load bank overlay, the 43 °C plots and which core to buy.
>
> I need it by Thursday, November 19. The core order goes in the next morning.
>
> Attached:
> - SPM-80-ICD-004_RevC.pdf (your ICD, the copy we work from)
> - TC85_cooling_package_rev3.xlsx
> - TC85-5510_HT_loop_RevB.pdf
> - TC85-003_loadbank_2026-11-05.csv
> - TC85_duty_cycle_NuecesBend.csv
>
> Monique Crawford  
> Vehicle Systems Manager  
> Turtle Creek Tractor Co.
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
