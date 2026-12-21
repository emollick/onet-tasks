# Prompts for: Build a hospice referral diagnosis reference workbook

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
> Occupation: Medical Records Specialists. Compile, process, and maintain medical records of hospital and clinic patients in a manner consistent with medical, administrative, ethical, legal, and regulatory requirements of the healthcare system. Classify medical and healthcare concepts, including diagnosis, procedures, medical services, and equipment, into the healthcare industry's numerical coding system. Includes medical coders.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Consult classification manuals to locate information about disease processes."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Review records for completeness, accuracy, and compliance with regulations.
> - Release information to persons or agencies according to regulations.
> - Enter data, such as demographic characteristics, history and extent of disease, diagnostic procedures, or treatment into computer.
> - Maintain or operate a variety of health record indexes or storage and retrieval systems to collect, classify, store, or analyze information.
> - Process patient admission or discharge documents.
> - Compile and maintain patients' medical records to document condition and treatment and to provide data for research or cost control and care improvement efforts.
> - Identify, compile, abstract, and code patient data, using standard classification systems.
> - Assign the patient to diagnosis-related groups (DRGs), using appropriate computer software.
> - Process and prepare business or government forms.
> - Transcribe medical reports.
> - Schedule medical appointments for patients.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Valdosta, GA. When: March 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: brisk.
> - Names for anyone who appears: Adaeze Bishop, Ingrid Foster, Andrea Barnes, Eric Ellis, Emeka Pruitt, Ann Williamson, Layla Gilbert, Raul Allen, Tiffany Maldonado. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Medical Records Specialists. Compile, process, and maintain medical records of hospital and clinic patients in a manner consistent with medical, administrative, ethical, legal, and regulatory requirements of the healthcare system. Classify medical and healthcare concepts, including diagnosis, procedures, medical services, and equipment, into the healthcare industry's numerical coding system. Includes medical coders.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **To:** Adaeze Bishop, Coding Desk, Alapaha Hospice & Home Care <abishop@alapahahospice.example>  
> **From:** Andrea Barnes, Practice Manager, Troupville Internal Medicine & Geriatrics, Valdosta  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** Hospice referral diagnosis list: need it by Thursday
>
> Adaeze,
>
> Your intake has sent back 11 of our 34 hospice referrals since New Year's, all over the diagnosis line. Our pick list is old and I want it fixed once. Raul Allen says you're the person.
>
> Attached is our list, 42 items, with the codes loaded now and the 11 returns. Raul also sent me his intake notice and your desk's code book pages, so we're all on the same edition.
>
> Please look up every item and send me one Excel workbook I can also print for the exam rooms. For each item, in our numbering:
>
> - the correct code or codes with the book's title, in the order they have to go, one code per cell, since Tiffany loads from it
> - keep or change, against what we have now
> - whether it can go on the terminal diagnosis line
> - what the book counts as the same disease, and what it says is a different one and codes elsewhere
> - what must go ahead of it or along with it
> - what the provider should write to get a better code, in words a doctor would use
> - the extract page, because Dr. Ellis will check
>
> Code the wording as it stands. If a better code needs more from the provider, that goes in the "what to write" column. If a wording could mean two things, say so and give both.
>
> Put the wordings that can't go on the terminal line unless the provider names some other disease on their own tab at the front, with what to write instead. That's the page I'm taping up.
>
> Keep it short enough to read standing up. Providers meet Friday at noon, so I need it by end of day Thursday.
>
> Thanks,
>
> Andrea Barnes  
> 229-555-0142
>
> Attachments:  
> Troupville_HR-02_diagnosis_list.xlsx  
> Alapaha_intake_notice_IN-14.docx  
> ICD-10-CM_FY2026_extract_Alapaha.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
