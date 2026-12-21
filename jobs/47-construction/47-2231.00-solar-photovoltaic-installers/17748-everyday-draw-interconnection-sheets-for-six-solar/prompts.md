# Prompts for: Draw interconnection sheets for six solar homes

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
> Occupation: Solar Photovoltaic Installers. Assemble, install, or maintain solar photovoltaic (PV) systems on roofs or other structures in compliance with site assessment and schematics. May include measuring, cutting, assembling, and bolting structural framing and solar modules. May perform minor electrical work such as current checks.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Determine connection interfaces for additional subpanels or for connecting photovoltaic (PV) systems with utility services or other power generation sources."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Diagram layouts and locations for photovoltaic (PV) arrays and equipment, including existing building or site features.
> - Determine materials, equipment, and installation sequences necessary to maximize installation efficiency.
> - Determine appropriate sizes, ratings, and locations for all system overcurrent devices, disconnect devices, grounding equipment, and surge suppression equipment.
> - Examine designs to determine current requirements for all parts of the photovoltaic (PV) system electrical circuit.
> - Identify methods for laying out, orienting, and mounting modules or arrays to ensure efficient installation, electrical configuration, or system maintenance.
> - Determine photovoltaic (PV) system designs or configurations based on factors such as customer needs, expectations, and site conditions.
> - Select mechanical designs, installation equipment, or installation plans that conform to environmental, architectural, structural, site, and code requirements.
> - Compile or maintain records of system operation, performance, and maintenance.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Greensboro, NC. When: September 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: warm.
> - Names for anyone who appears: Martha Johnson, Priya Stallworth, Jack Anderson, Tyler Mendez, Layla Soto, Leticia Gardner, Omar Hill, Barbara Henderson, Cynthia Stephens. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Solar Photovoltaic Installers. Assemble, install, or maintain solar photovoltaic (PV) systems on roofs or other structures in compliance with site assessment and schematics. May include measuring, cutting, assembling, and bolting structural framing and solar modules. May perform minor electrical work such as current checks.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Martha Johnson, Solar Operations Manager, Greensboro  
> **Sent:** Monday, September 14, 2026, 7:42 AM  
> **Subject:** Fwd: Interconnection sheets for the 9/11 release
>
> Good morning! Six houses for you this week, and a nice mix of them. Tyler got everything on his surveys, and the design desk has locked the arrays, inverters and breaker sizes, so what's left is the part you do best: how and where each system ties in.
>
> Please put together the interconnection sheets per ES-12, all in one PDF: the IC-0 schedule in front, then one sheet per house, IC-1 through IC-6. 11 x 17, clean enough that a crew can build from them and Priya can send them straight to Triad Light & Power. End of day Wednesday would be perfect.
>
> If a house needs an adder we didn't sell, just show it on the schedule and I'll call the customer myself.
>
> Thank you, truly. These go so much smoother when you've had your hands on them.
>
> Martha
>
> ---
>
> **From:** Priya Stallworth, Permits and Interconnection  
> **Sent:** Friday, September 11, 2026, 4:18 PM  
> **To:** Martha Johnson  
> **Subject:** Interconnection sheets for the 9/11 release
>
> Hi Martha,
>
> The six Greensboro jobs in today's release are ready for points of interconnection: Gardner, Hill, Henderson, Anderson, Soto and Stephens. I'd love to file all six applications Thursday morning. I need the connection code and one-line for each, and I need to know which houses want a utility disconnect so I can book those appointments ahead of the October installs.
>
> Attached are the surveys, the design release, ES-12 and the utility's CG-210.
>
> Have a lovely weekend, and please thank whoever draws these up. Last month's went through without a single question.
>
> Priya
>
> Priya Stallworth  
> Lathrop & Vance Home Services  
> priya.stallworth@lathropvancehome.com
>
> **Attachments:**
> - Site_surveys_GSO_2026-09-08_to_09-11.pdf
> - GSO_design_release_2026-09-11.xlsx
> - ES-12_Point_of_interconnection_residential.docx
> - TLP_CG-210_service_connection_requirements.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
