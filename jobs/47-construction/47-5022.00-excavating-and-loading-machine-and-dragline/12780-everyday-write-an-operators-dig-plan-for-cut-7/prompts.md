# Prompts for: Write an operator's dig plan for Cut 7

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
> Occupation: Excavating and Loading Machine and Dragline Operators, Surface Mining. Operate or tend machinery at surface mining site, equipped with scoops, shovels, or buckets to excavate and load loose materials.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Become familiar with digging plans, machine capabilities and limitations, and efficient and safe digging procedures in a given application."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Allentown, PA. When: March 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: exacting.
> - Names for anyone who appears: Brittany Jacobs, Homer Delgado, Astrid Watson, Delia Hoffman, Raymond Schmidt, Samir Fuller, Graciela Yazzie, Larry Banks, Lars Medina. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Excavating and Loading Machine and Dragline Operators, Surface Mining. Operate or tend machinery at surface mining site, equipped with scoops, shovels, or buckets to excavate and load loose materials.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **KITTATINNY MINE SERVICES, INC.**  
> Allentown, PA
>
> **MEMO**
>
> **To:** Homer Delgado, Operator, EX-214  
> **From:** Astrid Watson, Superintendent, Mine Planning  
> **Copy:** Larry Banks, Pit Foreman  
> **Date:** Tuesday, March 17, 2026  
> **Re:** Operator's dig plan, Cut 7, Coplay Creek Quarry (work order 26-0417)
>
> You take EX-214 into Cut 7 on Monday, March 23. It is a bigger machine than EX-187 and this is your first cut with it, so I want your dig plan in front of me before anything moves.
>
> Hand over two things by 10:00 Thursday, March 19:
>
> 1. **Operator's dig plan, PDF.** Contents as listed in OP-12 section 8. Four pages at most. Page one goes in the cab.
> 2. **Shift schedule, Excel (.xlsx).** Every shift from March 23 through April 8, also as section 8 sets out. Larry and Brittany will run the trucks from it.
>
> Requirements:
>
> - Follow drawing C7-26-01 Rev B. Destroy any Rev A prints.
> - All three drill patterns are released on or before the dates in the calendar. Delia Hoffman has the drill booked at the customer's cost and those dates do not move.
> - Column 7 is dug inside the line outage. There is no second outage.
> - Take output from EX-214's own load log, not from what EX-187 did. Lars Medina ran it on shake-out last week and loaded some trucks too heavy. Set the passes by OP-12 and do not copy his.
> - Show how you got your numbers. I will check them.
> - If the plan finishes early, show the hours in hand. Do not stretch the work to fill them.
>
> I sign on Friday. A plan that misses a release date or breaks an OP-12 limit comes straight back.
>
> A. Watson
>
> **Attached:** drawing C7-26-01 Rev B; block quantities; shift calendar and haul times; EX-214 machine card; EX-214 load log, March 9 to 12; OP-12 Rev 6; Raymond Schmidt's ground exam of March 16
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
