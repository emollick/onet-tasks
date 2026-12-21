# Prompts for: Build the weekly CNC program cards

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
> "Enter computer commands to store or retrieve parts patterns, graphic displays, or programs that transfer data to other media."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Determine the sequence of machine operations, and select the proper cutting tools needed to machine workpieces into the desired shapes.
> - Analyze job orders, drawings, blueprints, specifications, printed circuit board pattern films, and design data to calculate dimensions, tool selection, machine speeds, and feed rates.
> - Write programs in the language of a machine's controller and store programs on media, such as punch tapes, magnetic tapes, or disks.
> - Determine reference points, machine cutting paths, or hole locations, and compute angular and linear dimensions, radii, and curvatures.
> - Revise programs or tapes to eliminate errors, and retest programs to check that problems have been solved.
> - Modify existing programs to enhance efficiency.
> - Sort shop orders into groups to maximize materials utilization and minimize machine setup time.
> - Compare encoded tapes or computer printouts with original part specifications and blueprints to verify accuracy of instructions.
> - Prepare geometric layouts from graphic displays, using computer-assisted drafting software or drafting instruments and graph paper.
> - Order tooling for jobs.
> - Write instruction sheets and cutter lists for a machine's controller to guide setup and encode numerical control tapes.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Providence, RI. When: April 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: warm.
> - Names for anyone who appears: Robert Cook, Winona George, Noah Wilson, Jennifer Drummond, Linda Hunter, Austin Goldberg, Anna Kaplan, Christian Green, Jorge Lawson. Email addresses use the employer's own invented domain.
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

> **Ticket NCP-2611 | Program transfer, Cell 4, Week 17**  
> Opened: Thursday, April 16, 2026, 7:20 AM  
> Requested by: Jennifer Drummond, Cell 4 Supervisor (jdrummond@atwellssprinkler.com)  
> Queue: NC Programming  
> Needed by: Friday, April 17, 2:00 PM
>
> Good morning!
>
> Could you please put together the program cards for Cell 4 for next week? It's the usual weekly pull for VM3, VM5 and VM7. Noah's Week 17 schedule is attached. The lathes and HM1 are on it too, but they're all set, so you can skip those.
>
> What I need back:
>
> 1. **WK17_CARDS.zip** with a VM3, a VM5 and a VM7 folder, each holding the files ready to copy to that machine's card or stick.
> 2. **NC-F07_WK17.xlsx**, our load sheet, filled in with one tab per machine. Jorge (VM3), Austin (VM5) and Anna (VM7) will each print theirs and work down it at the control, so it needs to tell them what to clear, what to load and what to leave alone.
>
> Robert exported the Cell 4 library and its index for you this morning, and Winona pulled the directories off all three controls just before first shift. I've asked everyone to leave control memory alone until the cards are in, so those listings will still be good on Friday. Linda's transfer procedure and a blank load sheet are in there too.
>
> VM3 is tight on memory again, so some older programs will have to come off to make room. We're still running the 4 inch seat rings on it, and that job carries into Monday.
>
> Jorge loads first thing Monday and the other two follow. Thank you so much for doing this every week. It makes Monday mornings so much easier down here!
>
> Jennifer
>
> Attachments:
> - CELL4_SCHEDULE_WK17.xlsx
> - NC_LIBRARY_INDEX_CELL4.xlsx
> - NCLIB_CELL4_EXPORT_2026-04-16.zip
> - DIR_VM3_2026-04-16.txt
> - DIR_VM5_2026-04-16.txt
> - DIR_VM7_2026-04-16.txt
> - NC-SOP-07_Program_Transfer.pdf
> - NC-F07_Load_Sheet_blank.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
