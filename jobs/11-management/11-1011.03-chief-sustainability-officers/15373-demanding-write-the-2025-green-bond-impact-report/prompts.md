# Prompts for: Write the 2025 green bond impact report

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
> Occupation: Chief Sustainability Officers. Communicate and coordinate with management, shareholders, customers, and employees to address sustainability issues. Enact or oversee a corporate sustainability strategy.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write and distribute financial or environmental impact reports."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Monitor and evaluate effectiveness of sustainability programs.
> - Develop sustainability reports, presentations, or proposals for supplier, employee, academia, media, government, public interest, or other groups.
> - Identify and evaluate pilot projects or programs to enhance the sustainability research agenda.
> - Create and maintain sustainability program documents, such as schedules and budgets.
> - Research environmental sustainability issues, concerns, or stakeholder interests.
> - Evaluate and approve proposals for sustainability projects, considering factors such as cost effectiveness, technical feasibility, and integration with other initiatives.
> - Develop methodologies to assess the viability or success of sustainability initiatives.
> - Review sustainability program objectives, progress, or status to ensure compliance with policies, standards, regulations, or laws.
> - Write project proposals, grant applications, or other documents to pursue funding for environmental initiatives.
> - Identify educational, training, or other development opportunities for sustainability employees or volunteers.
> - Conduct risk assessments related to sustainability and the environment.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: a small town in the Texas Panhandle. When: June 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as notes typed up after a meeting, with this as the action item. Tone: brisk.
> - Names for anyone who appears: Benjamin Morris, Agnieszka Scott, Luz Phillips, Lawrence Cook, Juan Armstrong, Carol Tanaka, Malia Rivera, Patricia Rios, Jorge Fowler. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Chief Sustainability Officers. Communicate and coordinate with management, shareholders, customers, and employees to address sustainability issues. Enact or oversee a corporate sustainability strategy.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Notes: green bond report kickoff**  
> Tuesday 9 June 2026, 2:00 pm, Dalhart head office, third floor  
> In the room: Benjamin Morris (CFO), you, Carol Tanaka, Luz Phillips, Lawrence Cook. Patricia Rios and Jorge Fowler on the phone.
> Typed by Agnieszka Scott, Office of the CFO
>
> **Background**
>
> The fiscal 2025 Green Bond Allocation and Impact Report on the \$500 million 5.35% notes is ours to get out this month. It covers the position at 31 December 2025. Carol's tracker shows all \$492.5 million spent. Lawrence's project sheets add up to a little over 650,000 tonnes a year, against the 636,535 we published last June. Benjamin would like to open the report with both numbers: fully allocated, and bigger than last year.
>
> **Action item 1 (you): write the report and get it ready to send**
>
> Please hand over four files:
>
> 1. **The report**, Word (.docx), 8 to 12 pages. It goes to noteholders and on the public website, so it should be ready to publish apart from the auditor's sign-off. Last year's is in the folder for reference. Malia Rivera at Northlake has sent questions. Holders like her should find their answers in it.
> 2. **The workbook** behind it, Excel (.xlsx), with live formulas. Juan Armstrong's team at Hobart Ames will trace every allocation and impact figure from the report back to the source files.
> 3. **A cover memo to Benjamin**, Word, one page. Tell him what the report says, the calls you made and anything he, Luz or the Committee needs to decide before it goes out.
> 4. **The release notice**, Word, one page: the email to holders and the trustee announcing the report, with who gets it, how and on what date. Add a short reply to Malia that we can send now.
>
> **When**
>
> Drafts of all four to Benjamin by noon on Monday 15 June. They go to Juan the same afternoon.
>
> **Where things are**
>
> Everything is in the folder: the framework, last year's report, the project ledger, Lawrence's sheets, Patricia's operating data and factor register, contract extracts from Luz, Committee minutes, Carol's treasury file, Malia's email, the Hobart Ames letter and the distribution list. Use what is there. Nobody will be adding to it this week.
>
> **Other items**
>
> 2. Lawrence to bring new project candidates to the Committee in the third quarter.
> 3. Next check-in Thursday 11 June, 8:30 am, 15 minutes.
>
> A.S.
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
