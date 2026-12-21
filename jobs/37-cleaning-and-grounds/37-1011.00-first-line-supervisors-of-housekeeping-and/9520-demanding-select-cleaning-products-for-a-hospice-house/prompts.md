# Prompts for: Select cleaning products for a hospice house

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
> Occupation: First-Line Supervisors of Housekeeping and Janitorial Workers. Directly supervise and coordinate work activities of cleaning personnel in hotels, hospitals, offices, and other establishments.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Select the most suitable cleaning materials for different types of linens, furniture, flooring, and surfaces."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Advise managers, desk clerks, or admitting personnel of rooms ready for occupancy.
> - Plan and prepare employee work schedules.
> - Forecast necessary levels of staffing and stock at different times to facilitate effective scheduling and ordering.
> - Maintain required records of work hours, budgets, payrolls, and other information.
> - Recommend or arrange for additional services, such as painting, repair work, renovations, and the replacement of furnishings and equipment.
> - Select and order or purchase new equipment, supplies, or furnishings.
> - Prepare reports on activity, personnel, and information, such as occupancy, hours worked, facility usage, work performed, and departmental expenses.
> - Recommend changes that could improve service and increase operational efficiency.
> - Perform financial tasks, such as estimating costs and preparing and managing budgets.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Atlanta, GA. When: December 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: brisk.
> - Names for anyone who appears: Ann Warren, Lisa Sanders, Gregory Hollis, Keisha Harrison, Danielle Reid, Joe Gonzales, Jeremy Estrada, Madison Thompson, Betty Hudson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: First-Line Supervisors of Housekeeping and Janitorial Workers. Directly supervise and coordinate work activities of cleaning personnel in hotels, hospitals, offices, and other establishments.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Ann Warren, Director of Inpatient Services, Larkmoor Hospice House <awarren@larkmoorhospice.org>  
> **To:** Keisha Harrison, Housekeeping Supervisor, Tanyard Creek Environmental Services <kharrison@tanyardcreekes.com>  
> **Cc:** Danielle Reid; Lisa Sanders, RN; Gregory Hollis  
> **Date:** Monday, December 14, 2026, 7:52 a.m.  
> **Subject:** Cleaning product selection, whole house. Due Friday
>
> Keisha,
>
> Danielle counted 41 chemicals in our closets. Your crew can't keep them straight and I'm paying for the damage. Our accreditation window opens January 11. I want this settled before then.
>
> What I want:
>
> - Twelve chemicals or fewer for the whole house, laundry included. Cloths, pads and mops don't count toward the twelve.
> - Chosen from what is already on the storeroom list. No new purchases.
> - No chlorine bleach. Families complain about it constantly.
> - Lisa's policy IP-07 met in full.
>
> Send me three things by end of day Friday, December 18:
>
> 1. **Selection schedule, Excel.** One line for every tag on the finish schedule and every tag on the linen list. For each surface: product, strength, wet time, and cloth, pad or mop for ordinary days; what the crew changes to under Enteric Precautions and in a GI outbreak; and what must never be used on it. For each textile: product, dose, wash temperature, and what to keep away from it. Add a sheet listing all 41 chemicals, keep or pull, with the reason.
> 2. **Closet chart, PDF, one page, 11 x 17.** This goes on every closet door. Someone on their second day has to be able to work from it. Some of your crew read Spanish first, so put both languages on it.
> 3. **Memo to me, Word, two pages at most.** What we're going to use, what's behind the damage and laundry problems in the log, and what you need me to decide. If I can't have something I asked for, say so at the top and tell me what I get instead.
>
> I'll take the memo to the leadership meeting on Monday the 21st, so write it for people who don't clean for a living.
>
> Everything we have is attached: finish schedule, linen list, storeroom list, product binder, care letters, IP-07, issue log, precautions log, water report, and two emails Gregory forwarded.
>
> Ann
>
> Ann Warren  
> Larkmoor Hospice House, Atlanta  
> 404-555-0116
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
