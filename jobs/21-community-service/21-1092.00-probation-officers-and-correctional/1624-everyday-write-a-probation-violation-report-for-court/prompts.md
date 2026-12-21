# Prompts for: Write a probation violation report for court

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
> Occupation: Probation Officers and Correctional Treatment Specialists. Provide social services to assist in rehabilitation of law offenders in custody or on probation or parole. Make recommendations for actions involving formulation of rehabilitation plan and treatment of offender, including conditional release and education and employment stipulations.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Recommend remedial action or initiate court action in response to noncompliance with terms of probation or parole."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare and maintain case folder for each assigned inmate or offender.
> - Arrange for medical, mental health, or substance abuse treatment services according to individual needs or court orders.
> - Write reports describing offenders' progress.
> - Arrange for postrelease services, such as employment, housing, counseling, education, and social activities.
> - Develop and prepare packets containing information about social service agencies, assistance organizations, and programs that might be useful for inmates or offenders.
> - Develop rehabilitation programs for assigned offenders or inmates, establishing rules of conduct, goals, and objectives.
> - Recommend appropriate penitentiary for initial placement of an offender.
> - Identify and approve work placements for offenders with community service sentences.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Sioux Falls, SD. When: May 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: plain and specific.
> - Names for anyone who appears: Andrea Bishop, Aisha Hunter, Ravi Novak, Malia Silva, Justin Lockhart, Michael Richardson, Brian Butler, Nadia Alvarez, Pedro Larson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Probation Officers and Correctional Treatment Specialists. Provide social services to assist in rehabilitation of law offenders in custody or on probation or parole. Make recommendations for actions involving formulation of rehabilitation plan and treatment of offender, including conditional release and education and employment stipulations.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Nadia Alvarez, Deputy State's Attorney, Minnehaha County  
> **To:** Andrea Bishop, Probation Officer, Coteau Ridge Community Services (abishop@coteauridge.org)  
> **Date:** Monday, May 18, 2026, 10:42 AM  
> **Subject:** State v. Justin Lockhart, 49CRI25-006218: violation report needed by Thursday
>
> Andrea,
>
> Lockhart was cited on May 2 for driving while revoked. Judge Larson has set that for May 28 at 1:30 p.m. and will take up the probation violation at the same hearing. I need your violation report so I can file the petition this week.
>
> Please send me one Word document, on your CSD-312 form, complete and ready for your signature and Michael Richardson's. I need it by noon on Thursday, May 21. Use May 15 as your cutoff date. Malia Silva represents him and gets a copy, and so does the judge.
>
> I will draft the petition straight from your numbered violations, so for each one give me the condition number, the dates, what happened and what record proves it. Please also cover:
>
> - Missed and positive breath tests, both since sentencing and since the January 28 compliance agreement. If your number differs from the 24/7 log, tell me why.
> - Community service hours done and still owed.
> - What he is behind on the fine and costs, and on supervision fees.
> - What your office has already tried, and how he responded.
>
> Then tell me what you want the court to do, and why. If you want jail time, say how many days and how he would serve it. If you want changed or added conditions, write them out so I can paste them into the proposed order. The judge will ask about his job and his treatment, so please deal with both.
>
> The citation and the September judgment are attached. The rest should be in your file: the chronology, the 24/7 log, the account ledger, the letter from Whetstone, and your response guide and form.
>
> Thank you,
>
> Nadia Alvarez  
> Deputy State's Attorney  
> 605-555-0138
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
