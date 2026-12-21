# Prompts for: Build the Ashtabula intake mussel population model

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
> Occupation: Industrial Ecologists. Apply principles and processes of natural ecosystems to develop models for efficient industrial systems. Use knowledge from the physical and social sciences to maximize effective use of natural resources in the production and use of goods and services. Examine societal issues and their relationship with both technical systems and the environment.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Create complex and dynamic mathematical models of population, community, or ecological systems."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Identify environmental impacts caused by products, systems, or projects.
> - Identify or develop strategies or methods to minimize the environmental impact of industrial production processes.
> - Analyze changes designed to improve the environmental performance of complex systems and avoid unintended negative consequences.
> - Conduct environmental sustainability assessments, using material flow analysis (MFA) or substance flow analysis (SFA) techniques.
> - Identify sustainable alternatives to industrial or waste-management practices.
> - Review research literature to maintain knowledge on topics related to industrial ecology, such as physical science, technology, economy, and public policy.
> - Redesign linear, or open-loop, systems into cyclical, or closed-loop, systems so that waste products become inputs for new processes, modeling natural ecosystems.
> - Prepare technical and research reports, such as environmental impact reports, and communicate the results to individuals in industry, government, or the general public.
> - Examine local, regional, or global use and flow of materials or energy in industrial production processes.
> - Build and maintain databases of information about energy alternatives, pollutants, natural environments, industrial processes, and other information related to ecological change.
> - Perform analyses to determine how human behavior can affect, and be affected by, changes in the environment.
> - Recommend methods to protect the environment or minimize environmental damage from industrial production practices.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Cleveland, OH. When: October 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: formal.
> - Names for anyone who appears: Winona Oliver, Russell Holmes, Peter Cooper, Kayla Morris, Sandra Rice, Douglas Cox, Josiah Henry, Jorge Gardner, Janice Hollis. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Industrial Ecologists. Apply principles and processes of natural ecosystems to develop models for efficient industrial systems. Use knowledge from the physical and social sciences to maximize effective use of natural resources in the production and use of goods and services. Examine societal issues and their relationship with both technical systems and the environment.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Winona Oliver, Manager, Utilities, Arden Pigments Corporation, Ashtabula Works  
> **To:** Josiah Henry, Applied Ecology Group, Kestner Water Technologies, Inc., Cleveland, OH <jhenry@kestnerwater.com>  
> **Cc:** Jorge Gardner <jgardner@kestnerwater.com>  
> **Date:** Monday, October 19, 2026  
> **Subject:** Mussel population model for the Ashtabula raw water intake
>
> Dear Mr. Henry,
>
> Further to our agreement with Mr. Gardner, I am writing to request the population model of the mussels in our intake tunnel and pump bay. We will use it to choose the molluscicide schedule for 2027 and 2028.
>
> Please build the model in Excel, on a daily or weekly step, from the November 2024 cleaning through December 31, 2028. It should follow settlement, growth, natural death and treatment kill, with rates drawn from our monitoring records and your firm's side-stream trial. Please show how well it reproduces the 2025 and 2026 plate counts and this month's dive survey.
>
> Please then run it for the four candidate schedules and for no treatment, under both average and warm conditions. For each run and year we need:
>
> - the highest density of live mussels 9.5 mm and longer, and its date
> - the highest live weight in the tunnel and pump bay
> - the weight killed by each treatment
> - whether both operating limits are met
>
> Please state which schedule meets both limits with the fewest treatments.
>
> Our engineers will want to try their own dates. Treatment dates, hours and the choice of water conditions should therefore be inputs, and the workbook should recalculate from them with ordinary formulas and no macros. One sheet should set out the equations, the parameter values and where each came from.
>
> The single workbook (.xlsx) is all we require. I would be grateful to have it by Friday, October 30, ahead of our budget meeting.
>
> The following are enclosed:
>
> - Intake mussel monitoring, 2025–2026 (.xlsx)
> - Treatment log, 2025–2026 (.csv)
> - Trial results KWT-25-118 (.xlsx)
> - Dive survey HMS-2026-87 (.pdf)
> - System data, limits and schedules, AW-UTL-2026-041 (.docx)
>
> Yours sincerely,
>
> Winona Oliver  
> Manager, Utilities  
> Arden Pigments Corporation, Ashtabula Works
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
