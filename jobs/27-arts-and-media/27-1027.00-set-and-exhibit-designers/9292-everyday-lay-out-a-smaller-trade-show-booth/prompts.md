# Prompts for: Lay out a smaller trade show booth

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
> Occupation: Set and Exhibit Designers. Design special exhibits and sets for film, video, television, and theater productions. May study scripts, confer with directors, and conduct research to determine appropriate architectural styles.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Plan for location-specific issues, such as space limitations, traffic flow patterns, and safety concerns."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop set designs, based on evaluation of scripts, budgets, research information, and available locations.
> - Prepare rough drafts and scale working drawings of sets, including floor plans, scenery, and properties to be constructed.
> - Prepare preliminary renderings of proposed exhibits, including detailed construction, layout, and material specifications, and diagrams relating to aspects such as special effects or lighting.
> - Read scripts to determine location, set, and design requirements.
> - Submit plans for approval, and adapt plans to serve intended purposes, or to conform to budget or fabrication restrictions.
> - Research architectural and stylistic elements appropriate to the time period to be depicted, consulting experts for information, as necessary.
> - Estimate set- or exhibit-related costs, including materials, construction, and rental of props or locations.
> - Arrange for outside contractors to construct exhibit structures.
> - Incorporate security systems into exhibit layouts.
> - Provide supportive materials for exhibits and displays, such as press kits, advertising, publicity notices, posters, brochures, catalogues, and invitations.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Chicago, IL. When: April 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: laid-back.
> - Names for anyone who appears: Sara Walker, Joseph Robinson, Adaeze Guzman, Douglas Kelly, Joe Ryan, Delia Kelley, Hiroshi Le, Soo-ah Martin, Bernice Day. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Set and Exhibit Designers. Design special exhibits and sets for film, video, television, and theater productions. May study scripts, confer with directors, and conduct research to determine appropriate architectural styles.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Sara Walker  
> **To:** Soo-ah Martin  
> **Date:** Tue, April 21, 2026, 4:42 PM  
> **Subject:** Fwd: GLFE booth, new space
>
> Hey Soo-ah,
>
> This one's yours if you're up for it. Adaeze's note is below. We're in a smaller booth this year, with a column in it, and the kit hasn't changed. So it needs a fresh layout.
>
> Could you send me:
>
> - **The layout as a PDF**, 11 x 17, two sheets. Sheet 1 is where everything goes, with dimensions Douglas can tape off from the southwest corner mark. Sheet 2 is the same plan showing people and safety: the demo crowd, the sample line, walkways, ways out, extinguishers, water and drain. The same PDF goes to Delia Kelley at the show for approval, so it needs what's in section 5.11 of the manual.
> - **The DXF** that goes with it, for Douglas's crew.
>
> The "if room" stuff is your call. Just put a note on sheet 1 saying what's staying home.
>
> Monday would be great. It's due at the show May 1 and I'd like a couple of days to look it over.
>
> Thanks!  
> Sara
>
> ---------- Forwarded message ----------  
> **From:** Adaeze Guzman <aguzman@varneyholt.com>  
> **To:** Sara Walker <swalker@varneyholt.com>  
> **Date:** Tue, April 21, 2026, 2:15 PM  
> **Subject:** GLFE booth, new space
>
> Hi Sara,
>
> The show moved us to booth 2418 in Hall B. It's a 40 x 30 island, down from 50 x 40 last year. Good spot though, right on the main aisle.
>
> Everything marked GO on Douglas's list has to be there. Please plan the demo crowd and the sample line for the busiest we saw last year. We got two warnings for people standing in the aisle and I don't want a third. Joe's debrief has the counts, plus what worked and what didn't.
>
> The show's plans and rules are attached, along with the kit list and drawings.
>
> Adaeze
>
> Adaeze Guzman  
> Director, Events  
> Varney-Holt Foodservice Equipment, Chicago
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
