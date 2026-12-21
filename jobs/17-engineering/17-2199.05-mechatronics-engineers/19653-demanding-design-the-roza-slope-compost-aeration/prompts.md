# Prompts for: Design the Roza Slope compost aeration controls

[Back to the assignment](README.md) · [all prompts of the study](../../../../prompts/README.md)

Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.

## 1. The AI that wrote the assignment

System prompt:

> You design work assignments that test how well someone does a real job. You know how work in each occupation is really done: what people are handed, what they hand back, what a seasoned professional notices and a hasty one misses. You build each assignment as a small folder of files, together with a private marking guide that a stranger could use to mark the work fairly.
>
> You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **The task**
>
> Occupation: Mechatronics Engineers. Research, design, develop, or test automation, intelligent systems, smart devices, or industrial systems control.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Design or develop automated control systems for environmental applications, such as waste processing, air quality, or water quality systems."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Create mechanical design documents for parts, assemblies, or finished products.
> - Design advanced precision equipment for accurate or controlled applications.
> - Design engineering systems for the automation of industrial tasks.
> - Maintain technical project files.
> - Identify materials appropriate for mechatronic system designs.
> - Publish engineering reports documenting design details or qualification test results.
> - Upgrade the design of existing devices by adding mechatronic elements.
> - Create mechanical models to simulate mechatronic design concepts.
> - Analyze existing development or manufacturing procedures and suggest improvements.
> - Determine the feasibility, costs, or performance benefits of new mechatronic equipment.
> - Create embedded software design programs.
> - Design advanced electronic control systems for mechanical systems.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Yakima, WA. When: November 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: brisk.
> - Names for anyone who appears: Ronald Hawkins, Amy Alvarez, Thomas Watson, Duane Whitfield, Lori Moreno, Katherine Larson, Liam Kelly, Keoni Berry, Mei Henderson. Email addresses use the employer's own invented domain.
> - Invent organization names that sound like real ones in that trade and place.
>
> **What to build**
>
> **assignment/brief.md** is the request, exactly as the worker would receive it, in 150 to 450 words. It says what is wanted, who it is for and what to hand over, with the file type. It reads as if that person typed it. It does not explain the trade to the worker, list marking criteria, hint that anything in the files is wrong, or mention tests, AI or O\*NET.
>
> **assignment/inputs/** holds three to twelve files with everything the worker needs, in the formats this job really uses (.xlsx, .csv, .docx, .pdf, .eml, .txt, .png, .dxf, .json and so on). Make them with scripts. Real documents are specific and a little untidy: reference numbers, dates, odd cases, enough rows or pages to feel like the real thing. Keep the total under 5 MB. If the work needs no source material, supply at least the one document such a request would come with.
>
> **key/guide.json** is the private marking guide, described below.
>
> Put scratch scripts in scratch/. Nothing from key/ or scratch/ may show up in assignment/, including in file properties, comments, hidden sheets or file names.
>
> **How hard**
>
> Aim for the hard end of this job's real work: the assignment that goes to the best person in the office, that would take a professional with ten years in the job one or two full days, and that most good professionals would not get entirely right. A very capable worker has already done hundreds of ordinary assignments like this one without a slip. They tie out totals, spot stale rates and find the rule tucked in an attachment every time, so traps like those prove nothing. You are writing the one that separates very good from the best.
>
> The difficulty has to come from the work itself. Use several of these, whichever this occupation really has:
> - **Scale.** More to take in, with the facts that matter spread across long or numerous files. More to produce: the whole drawing set, score, manuscript, program, model, filing or campaign at full professional size, not a sample of it.
> - **Parts that interact.** A choice in one place changes the right answer in others. The constraints do not all fit, so something has to give, and the worker must find the best trade-off and defend it.
> - **Knowledge the files do not contain.** Standards, methods, usual values, how things behave in practice, what a regulator, court, editor, patient or client will really accept. Rest at least a quarter of the points on this. Leave it out of the files, but use only what is well established, so a marker can be sure of it.
> - **Judgment.** Evidence that points more than one way, where the obvious professional response is wrong or incomplete, and the right call takes weighing.
> - **Craft.** Where the job makes something to be seen, heard, read or run, the finished thing must stand beside the best professional work of its kind.
>
> Build in three to six complications where people who do this job well still go wrong. At least two must need facts from different files, or from a file and expert knowledge, to be put together. Do not hint at them in the brief.
>
> It must still be fair and real. It is something that does happen in this job, one person can do it at a computer, and it is hard because the work is hard, not because the brief is vague, the files are broken or the answer is arbitrary. Apart from the complications, everything must be right. Work out the correct answers with code or careful reasoning, and check that they follow from the files and established professional knowledge alone.
>
> **The marking guide**
>
> key/guide.json has this shape:  
> {  
>   "title": "imperative title of 3 to 8 words, such as 'Reconcile the March operating account'",  
>   "summary": "one sentence, under 30 words, telling a general reader what the worker was asked to do",  
>   "employer": "the organization and place, such as 'Harlan Creek Dental Group, Boise, ID'",  
>   "deliverable": "what is handed over, such as 'Excel workbook and one-page memo'",  
>   "expert_hours": 12,  
>   "criteria": [  
>     {"id": "c1", "points": 12, "kind": "accuracy | judgment | completeness | craft",  
>      "test": "the one thing to check, under 20 words",  
>      "full": "what earns all the points, with the expected values",  
>      "partial": "what earns about half, or 'none' if it is all or nothing"}  
>   ],  
>   "fatal": ["a mistake that makes the work unusable however good the rest is"],  
>   "complications": ["each planted complication, where it is, and how a professional handles it"],  
>   "answers": "the right answers and how they are reached, with the key figures, so a marker need not rework them; also any acceptable alternatives"
> }
>
> - 10 to 14 criteria, whole-number points adding up to exactly 100.
> - Each criterion is one thing a marker can check by opening the work, with the expected value or finding spelled out.
> - At least 65 points go on substance: right answers, sound judgment, complications handled and, for work made to be seen, heard, read or run, how good it really is. At most 15 go on tidy presentation.
> - Give no points just for including a section, following the requested format, or anything else every worker would do.
> - Ask only for what the brief asks for or what a competent professional would take as given.
> - Write it for someone who does not know the trade.
>
> **Before you finish**
>
> Open each input file and read it as the worker would. Read the brief once more and check that someone seeing only the brief and the inputs could earn every point. Check that guide.json parses and its points total 100. Then reply with the single word done.

## 2. The AI that did the work

Claude Opus 5.6, effort "high". The request and its files were all it got.

System prompt:

> You work in this occupation: Mechatronics Engineers. Research, design, develop, or test automation, intelligent systems, smart devices, or industrial systems control.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **#job-2631-roza-slope** | Cowiche Creek Aeration, Yakima | Thursday, November 12, 2026
>
> **Ronald Hawkins** 7:42 AM  
> Roza Slope is yours. Floor, fan and biofilter are in and they've been running it by hand. I need the automatic control design finished end of day Tuesday so Liam can start code Wednesday.
>
> **Ronald Hawkins** 7:44 AM  
> Three files:
> 1. Control narrative, Word. Modes, loops, sequences, setpoints, alarms, failures, power loss and restart. Liam programs straight from it.
> 2. Design workbook, Excel, live formulas. Heat and airflow basis, hour-by-hour check of the floor and biofilter through the worst of the summer, loop tuning, setpoint and alarm list, cause and effect matrix, I/O list by slot.
> 3. P&ID, one 11x17 sheet, PDF.
>
> **Ronald Hawkins** 7:45 AM  
> Duane wants to know if he can load the way his plan shows. Answer goes on page one of the narrative, in plain language. That's the only page he'll read. The air agency can ask for the rest, so it has to hold up.
>
> **Liam Kelly** 7:51 AM  
> My PLC notes and the rack list are in the folder. Hardware's on the shelf. If something's short tell me what and which slot. I won't be guessing at numbers, so give me all of them.
>
> **Amy Alvarez** 7:58 AM  
> Field notes, as-built layout and the damper bump tests are in there. Also hourly logs from one batch of each mix and last summer's weather from the scale house. Those are raw off the logger.
>
> **Lori Moreno** 8:03 AM  
> Mei's narrative from 2417 is in there too. Keep those section headings so our jobs look alike. Agency order and Duane's email and plan are in the same folder.
>
> **Ronald Hawkins** 8:06 AM  
> No TBDs. Where you have to pick a number, pick it and say why in a line. We're using the equipment that's there. I'm on the road till Tuesday and won't be answering.
>
> ---
>
> **Folder**
> - `Order_2026-NSR-14.pdf`
> - `email_Whitfield_2026-11-09.eml`
> - `load_plan_summer_2027.xlsx`
> - `field_notes_2631_AA.docx`
> - `2631-01_layout_as_built_RevB.pdf`
> - `batch_log_B26-31_zone2.csv`
> - `batch_log_B26-34_zone5.csv`
> - `step_tests_dilution_damper.csv`
> - `weather_scalehouse_2026-06_to_08.csv`
> - `plc_notes_Liam.txt`
> - `panel_CP-1_hardware.xlsx`
> - `narrative_2417_Outlook_Rev2.docx`
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
