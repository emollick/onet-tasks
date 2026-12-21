# Prompts for: Determine CDL licensing eligibility for November class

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
> Occupation: Human Resources Specialists. Recruit, screen, interview, or place individuals within an organization. May perform other activities in multiple human resources areas.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Review and evaluate applicant qualifications or eligibility for specified licensing, according to established guidelines and designated licensing codes."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Interpret and explain human resources policies, procedures, laws, standards, or regulations.
> - Maintain current knowledge of Equal Employment Opportunity (EEO) and affirmative action guidelines and laws, such as the Americans with Disabilities Act (ADA).
> - Prepare or maintain employment records related to events, such as hiring, termination, leaves, transfers, or promotions, using human resources management system software.
> - Review employment applications and job orders to match applicants with job requirements.
> - Inform job applicants of details such as duties and responsibilities, compensation, benefits, schedules, working conditions, or promotion opportunities.
> - Select qualified job applicants or refer them to managers, making hiring recommendations when appropriate.
> - Maintain and update human resources documents, such as organizational charts, employee handbooks or directories, or performance evaluation forms.
> - Contact job applicants to inform them of the status of their applications.
> - Analyze employment-related data and prepare required reports.
> - Develop or implement recruiting strategies to meet current or anticipated staffing needs.
> - Administer employee benefit plans.
> - Evaluate recruitment or selection criteria to ensure conformance to professional, statistical, or testing standards, recommending revisions, as needed.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Cleveland, OH. When: October 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: harried, written between meetings.
> - Names for anyone who appears: Amy Ray, Gloria Mendez, Richard Mejia, Zachary Day, Adaeze Yang, Douglas Murray, Homer Wong, Dwight Hawkins, Rachel George. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Human Resources Specialists. Recruit, screen, interview, or place individuals within an organization. May perform other activities in multiple human resources areas.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Gloria Mendez, Manager, Driver Licensing & Compliance <gmendez@dorschbrosmarkets.com>  
> **To:** HR Licensing Desk <dlp.licensing@dorschbrosmarkets.com>  
> **Date:** Tuesday, October 20, 2026, 11:52 AM  
> **Subject:** Class 26-06 licensing files: determinations by noon Thursday
>
> Between meetings so this is quick. Applications for the November licensing class closed Friday and I need eligibility determinations on all of them. Eight applicants, 14 licensing codes between them. Intake has pulled everything together and it's all attached.
>
> Please go through each file against HR-DL-07 (Rev. 6) and fill in the HR-DL-12 register, all three tabs: Register, Checklist and Bookings.
>
> - One line per code requested, not per person.
> - If somebody asked for the wrong code, put them on the right one and say why.
> - Findings need to say what in the file you relied on (dates, ACD codes, cert expirations). Fleet Safety pulls a few every class and I get the questions.
> - For anyone pending, spell out exactly what they owe us and by when. I'm writing the notices to applicants myself and will lift it straight from your column.
> - Anyone not eligible, tell me the first class they could get into.
>
> Bookings goes to the training academy and the BMV Thursday afternoon, so those counts have to tie to the register. Last class we paid for a seat nobody could use and I heard about it for a month.
>
> Licensing eligibility only please. Who gets which route is Transportation's problem.
>
> Send back the one Excel file, named HR-DL-12_Class_26-06.xlsx, by noon Thursday the 22nd. I'm in budget reviews until then.
>
> Thanks  
> Gloria
>
> Attachments:  
> HR-DL-07_Licensing_Eligibility_Standard_Rev6.docx  
> HR-DL-12_Eligibility_Register_blank.xlsx  
> Class_26-06_Applications.pdf  
> Class_26-06_Driving_Records.pdf  
> Class_26-06_Supporting_Documents.pdf  
> Clearinghouse_Query_Results_2026-10-19.csv
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
