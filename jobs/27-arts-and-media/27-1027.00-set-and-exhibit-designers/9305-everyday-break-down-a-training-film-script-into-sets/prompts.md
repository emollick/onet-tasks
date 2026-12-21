# Prompts for: Break down a training-film script into sets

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
> "Read scripts to determine location, set, and design requirements."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop set designs, based on evaluation of scripts, budgets, research information, and available locations.
> - Prepare rough drafts and scale working drawings of sets, including floor plans, scenery, and properties to be constructed.
> - Prepare preliminary renderings of proposed exhibits, including detailed construction, layout, and material specifications, and diagrams relating to aspects such as special effects or lighting.
> - Submit plans for approval, and adapt plans to serve intended purposes, or to conform to budget or fabrication restrictions.
> - Research architectural and stylistic elements appropriate to the time period to be depicted, consulting experts for information, as necessary.
> - Estimate set- or exhibit-related costs, including materials, construction, and rental of props or locations.
> - Plan for location-specific issues, such as space limitations, traffic flow patterns, and safety concerns.
> - Arrange for outside contractors to construct exhibit structures.
> - Incorporate security systems into exhibit layouts.
> - Provide supportive materials for exhibits and displays, such as press kits, advertising, publicity notices, posters, brochures, catalogues, and invitations.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Manchester, NH. When: November 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: brisk.
> - Names for anyone who appears: Tunde Yazzie, Monique Jenkins, Dennis Khoury, Samuel Hudson, Billy Perry, Ashley Schmidt, Carl Harrison, Vincent Garrett, David Wagner. Email addresses use the employer's own invented domain.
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

> **WORK ORDER 26-14-07**  
> **Cohas Brook Productions, Manchester, NH**
>
> | | |
> |---|---|
> | Production | 26-14, *Hold the Line* |
> | Assigned to | Art department |
> | Opened by | Monique Jenkins, Producer (monique@cohasbrookproductions.com) |
> | Opened | Tue, Nov 17, 2026, 8:52 AM |
> | Due | Fri, Nov 20, 2026, 12:00 PM |
> | Type | Script breakdown, sets and locations |
>
> **Request**
>
> Blue script is out. Read it and give me the set breakdown, all of it, on our AD-2 form. Work from the blue only. The white is dead.
>
> I need:
>
> 1. **Scene breakdown.** Every scene number, what the set needs, what's on it, what has to be readable.
> 2. **Set list.** Every place we have to build or find, with its scenes rolled up and everything the script asks of it, including what people only say or do. Say where you'd shoot each one: stage, our building, location, car.
> 3. **Questions.** What you need from Samuel or me. Short list, please. For each one, tell us what you're assuming so nobody waits on an answer.
>
> Who's using it: Billy scouts from the set list starting Monday afternoon. Dennis plans the kitchen and hall build from it. Ashley pulls dressing from it. They won't all have read the script, so a row has to make sense without it.
>
> Samuel wants the snow scenes called out. Put them wherever they're easiest to find.
>
> Check the stock list before you tell anyone to find something. Dennis and Ashley counted in October.
>
> No drawings and no costs yet. Those get their own work orders after Monday's meeting.
>
> **Hand over:** one Excel workbook (.xlsx), the AD-2 form filled in. Make it print cleanly on 11x17, landscape.
>
> **Attached**
>
> - 26-14_HoldTheLine_Script_BLUE_2026-11-13.pdf
> - 26-14_Production_Notes_2026-11-16.docx
> - AD-2_Script_Breakdown_FORM.xlsx
> - Stage_and_Stock_List_2026-10.xlsx
>
> *Status: OPEN. Priority: normal.*
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
