# Prompts for: Write setup sheets and cutter list for bearing housing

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
> Occupation: Computer Numerically Controlled Tool Programmers. Develop programs to control machining or processing of materials by automatic machine tools, equipment, or systems. May also set up, operate, or maintain equipment.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write instruction sheets and cutter lists for a machine's controller to guide setup and encode numerical control tapes."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Determine the sequence of machine operations, and select the proper cutting tools needed to machine workpieces into the desired shapes.
> - Analyze job orders, drawings, blueprints, specifications, printed circuit board pattern films, and design data to calculate dimensions, tool selection, machine speeds, and feed rates.
> - Write programs in the language of a machine's controller and store programs on media, such as punch tapes, magnetic tapes, or disks.
> - Determine reference points, machine cutting paths, or hole locations, and compute angular and linear dimensions, radii, and curvatures.
> - Enter computer commands to store or retrieve parts patterns, graphic displays, or programs that transfer data to other media.
> - Revise programs or tapes to eliminate errors, and retest programs to check that problems have been solved.
> - Modify existing programs to enhance efficiency.
> - Sort shop orders into groups to maximize materials utilization and minimize machine setup time.
> - Compare encoded tapes or computer printouts with original part specifications and blueprints to verify accuracy of instructions.
> - Prepare geometric layouts from graphic displays, using computer-assisted drafting software or drafting instruments and graph paper.
> - Order tooling for jobs.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Charlotte, NC. When: January 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: harried, written between meetings.
> - Names for anyone who appears: Russell Russell, Justin Mason, Tuan Guerrero, Hector Hall, Judith Alvarez, Willie Jimenez, Cheyenne Jenkins, Caleb Chavez, Leilani Zhou. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Computer Numerically Controlled Tool Programmers. Develop programs to control machining or processing of materials by automatic machine tools, equipment, or systems. May also set up, operate, or maintain equipment.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Cheyenne Jenkins <cjenkins@sugarcreektmw.com>  
> **To:** CNC Programming <programming@sugarcreektmw.com>  
> **Date:** Tue, Jan 13, 2026, 11:52 AM  
> **Subject:** FW: 20716 housings - no setup sheet
>
> Between meetings so this is quick. See Tuan below. Can you do the setup sheets and cutter list for 20716?
>
> Hector posted and verified all three programs Friday, then went out for his shoulder. Code is good, leave it alone. He just never got to the paperwork.
>
> Use our form, the fill-in notes are on the last tab. One setup page per op with a sketch, one cutter list for the whole job. Tuan needs to get from bare vises to a good first piece without calling anybody. Willie updated the carousel and crib list yesterday so go by that.
>
> Send me the filled-in .xlsx and a PDF of the same pages so I can print it for the machine. Need it by 2 tomorrow, second shift starts at 3. I'll sign the OK box.
>
> Attached:
> - 20716_RevC_Housing.pdf
> - Traveler_26-0118.pdf
> - 20716_OP10_O07161.nc, 20716_OP20_O07162.nc, 20716_OP30_O07163.nc
> - VF2_Tooling_and_Crib.xlsx
> - SetupSheet_Form_R5.xlsx (blank)
> - 20588_SetupSheet_LastJob.pdf (Hector's last one, so you can see how we do it)
>
> Thx  
> CJ
>
> ---------- Forwarded message ----------  
> **From:** Tuan Guerrero  
> **Date:** Mon, Jan 12, 2026, 10:48 PM  
> **Subject:** 20716 housings - no setup sheet
>
> Cheyenne, blanks for 26-0118 are on the cart and the programs are on the USB, but there's no setup sheet in the folder. I don't know what parallels he wanted, which way it flips for op 20, or what goes in 11 and up. I can start it Wednesday night if I have the sheets. Leilani says the customer is down and wants the first 4 on the 20th.
>
> Tuan
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
