# Prompts for: Write five health-risk behavior change letters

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
> Occupation: Nurse Practitioners. Diagnose and treat acute, episodic, or chronic illness, independently or as part of a healthcare team. May focus on health promotion and disease prevention. May order, perform, or interpret diagnostic tests such as lab work and x rays. May prescribe medication. Must be registered nurses who have specialized graduate education.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Recommend interventions to modify behavior associated with health risks."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Maintain complete and detailed records of patients' health care plans and prognoses.
> - Develop treatment plans, based on scientific rationale, standards of care, and professional practice guidelines.
> - Analyze and interpret patients' histories, symptoms, physical findings, or diagnostic information to develop appropriate diagnoses.
> - Prescribe medication dosages, routes, and frequencies, based on such patient characteristics as age and gender.
> - Prescribe medications based on efficacy, safety, and cost as legally authorized.
> - Recommend diagnostic or therapeutic interventions with attention to safety, cost, invasiveness, simplicity, acceptability, adherence, and efficacy.
> - Maintain current knowledge of state legal regulations for nurse practitioner practice, including reimbursement of services.
> - Schedule follow-up visits to monitor patients or evaluate health or illness care.
> - Maintain departmental policies and procedures in areas such as safety and infection control.
> - Keep abreast of regulatory processes and payer systems, such as Medicare, Medicaid, managed care, and private sources.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Twin Falls, ID. When: October 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: exacting.
> - Names for anyone who appears: Andre Nelson, Stephen Vandenberg, Gerald Ellis, Joshua Munoz, Vincent Olson, Kelly Torres, Olga Wang, Diana Padilla, Julia Espinoza. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Nurse Practitioners. Diagnose and treat acute, episodic, or chronic illness, independently or as part of a healthcare team. May focus on health promotion and disease prevention. May order, perform, or interpret diagnostic tests such as lab work and x rays. May prescribe medication. Must be registered nurses who have specialized graduate education.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Olga Wang, MD <owang@rockcreekworksitehealth.com>  
> **To:** Diana Padilla, FNP-C <dpadilla@rockcreekworksitehealth.com>  
> **Cc:** Kelly Torres  
> **Date:** Tuesday, October 20, 2026, 7:42 AM  
> **Subject:** FW: New shift hours and benefits sheet, effective Nov 2
>
> Diana,
>
> Five people from the October 6–7 screening at Cedar Draw are in your review queue: Olson, Ellis, Nelson, Munoz, and Espinoza. Please write their follow-up letters.
>
> - Each letter recommends the behavior changes that would do the most for that person's health risk. Work from the questionnaire, Kelly's interview notes, and the screening results.
> - Follow RC-WH-07 exactly, including the two-change limit and the two-page limit.
> - Use Stephen's new hours and benefits sheet, attached. The questionnaires were filled out under the old hours. A class that meets during someone's shift is not a recommendation.
> - Send me one Word file (.docx) with all five letters on our letterhead, each starting on a new page, dated October 26, ready for your signature.
>
> I need it by noon Friday, October 23. Kelly mails them to home addresses on Monday the 26th. Nothing goes to Stephen or anyone else at the plant, including the names.
>
> I sent back letters last year that told people to "eat better and get more exercise." I do not want to read that sentence again. Tell each person what to do, how much, by when, and what to do when it gets hard.
>
> Olga
>
> ---------- Forwarded message ----------  
> **From:** Stephen Vandenberg <svandenberg@cedardrawcreamery.com>  
> **To:** Olga Wang, MD  
> **Date:** Monday, October 19, 2026, 4:18 PM  
> **Subject:** New shift hours and benefits sheet, effective Nov 2
>
> Dr. Wang,
>
> Our crews move to new hours on Monday, November 2. The attached sheet has the hours, the plan benefits, and the updated class and phone list. It replaces the January version. Please have your staff use this one for anything they send to our employees.
>
> Stephen Vandenberg  
> Human Resources Manager, Cedar Draw Creamery
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
