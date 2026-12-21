# Prompts for: Estimate the Line 2 blancher rebuild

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
> Occupation: First-Line Supervisors of Mechanics, Installers, and Repairers. Directly supervise and coordinate the activities of mechanics, installers, and repairers. May also advise customers on recommended services. Excludes team or work leaders.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Compute estimates and actual costs of factors such as materials, labor, or outside contractors."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Requisition materials and supplies, such as tools, equipment, or replacement parts.
> - Determine schedules, sequences, and assignments for work activities, based on work priority, quantity of equipment, and skill of personnel.
> - Develop, implement, or evaluate maintenance policies and procedures.
> - Participate in budget preparation and administration, coordinating purchasing and documentation and monitoring departmental expenditures.
> - Compile operational or personnel records, such as time and production records, inventory data, repair or maintenance statistics, or test results.
> - Develop or implement electronic maintenance programs or computer information management systems.
> - Design equipment configurations to meet personnel needs.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Green Bay, WI. When: October 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: friendly and a little scattered.
> - Names for anyone who appears: Tamika Pierce, Isabella Castillo, Rosemary Ward, Rebecca Salazar, Sven West, Tunde Little, Aaron Vandenberg, Doris Taylor, Wei Reed. Email addresses use the employer's own invented domain.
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

> You work in this occupation: First-Line Supervisors of Mechanics, Installers, and Repairers. Directly supervise and coordinate the activities of mechanics, installers, and repairers. May also advise customers on recommended services. Excludes team or work leaders.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Maintenance ticket MT-30412**
>
> - **Opened:** Thu 10/22/2026
> - **From:** Rebecca Salazar, Plant Engineering, Green Bay
> - **Assigned to:** Aaron Vandenberg, Maintenance Supervisor
> - **Needed by:** Thu 10/29/2026
> - **Subject:** Job estimate, Line 2 blancher rebuild (BL-202, WR 26-1187)
>
> Hi Aaron,
>
> Happy end of corn! Can you put together the job estimate for the Line 2 blancher rebuild? Tamika Pierce likes the idea but wants a real number before she signs, and Doris can't open a job number without it. It has to be on Doris's form (MF-14, attached). Fill it in, all the tabs, and send it back to me as Excel.
>
> What's attached:
>
> - Tunde's walkdown. He counted what it needs but didn't price anything.
> - Four quotes Wei chased down: panels and ring machining, drive and trunnions, the crane, and insulation (that one's just an email).
> - The stores price list from Tuesday.
> - The cost detail on the Line 1 blancher from last winter, WO 25-0932.
>
> Line 1 is your best guide for hours. Same machine, just shorter. It did have that mess with the wrong panels and the crane truck dying, so don't carry that time over. We're not planning on it twice!
>
> Tamika WILL ask why this isn't the same number as Line 1, so please fill in the Line 1 actual column too. That one should be what it really cost us, mess and all. Then a few lines in the notes box on what's driving the difference, in plain English.
>
> Oh, and timing: start Monday January 4, three weeks, day shift, straight time. I'll get POs out by mid-November, so the quotes will all still be good. The recirc pump isn't part of this, and we're keeping the VFD we have.
>
> Sorry this is a bit all over the place, it's been that kind of week. Thank you!!
>
> Rebecca
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
