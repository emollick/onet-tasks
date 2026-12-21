# Prompts for: Revise the security desk alarm response procedure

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
> Occupation: Security Managers. Direct an organization's security functions, including physical security and safety of employees and facilities.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop, recommend, or manage security procedures for operations or processes, such as security call centers, access control, and reporting tools."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop budgets for security operations.
> - Assess risks to mitigate potential consequences of incidents and develop a plan to respond to incidents.
> - Plan security for special and high-risk events.
> - Conduct threat or vulnerability analyses to determine probable frequency, criticality, consequence, or severity of natural or man-made disasters or criminal activity on the organization's profitability or delivery of products or services.
> - Write or review security-related documents, such as incident reports, proposals, and tactical or strategic initiatives.
> - Communicate security status, updates, and actual or potential problems, using established protocols.
> - Purchase security-related supplies, equipment, or technology.
> - Review financial reports to ensure efficiency and quality of security operations.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Utica, NY. When: August 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: formal.
> - Names for anyone who appears: Theresa Alvarado, Kyle Wong, Maxine Banks, Soo-ah Thomas, Jennifer Jordan, Winona Day, Robert Contreras, Larry Fowler, Brandon Jones. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Security Managers. Direct an organization's security functions, including physical security and safety of employees and facilities.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **NAIL CREEK DRUG COMPANY: SERVICE REQUEST**
>
> | | |
> |---|---|
> | Request no. | SR-26-0688 |
> | Opened | Friday, August 14, 2026 |
> | Requested by | Theresa Alvarado, Vice President, Operations |
> | Assigned to | Jennifer Jordan, Security Manager |
> | Category | Security / Procedures |
> | Due | Monday, August 24, 2026 |
>
> **Subject: Revision 5 of SEC-014, Security Desk Alarm Response**
>
> SEC-014 is past its review date, and the East Addition goes into use on September 8 with no alarm instructions on the console. Please prepare the following:
>
> 1. **SEC-014 Revision 5 (Word, .docx).** A complete replacement for Revision 4, ready for signature by you, Maxine Banks and me, with an effective date of September 8, 2026. The desk operators and patrol officers will work from it directly.
> 2. **The console load (Excel, .xlsx).** Complete Brandon Jones's template for every active alarm point, with the call lists and close codes. He will load it on August 31. The instructions on the screen must agree with the procedure.
>
> Please observe the following:
>
> - The four priority levels and their acknowledgment times in Revision 4 remain in force. Please add time limits for officer attendance and for moving to the next contact when a call is not answered.
> - The department comments have been accepted and should be carried into both documents.
> - Please review the held-open time at each door against the July alarm log and set it accordingly.
> - Post staffing will not change. The procedure must work with two officers on site at night.
>
> **Attachments**
>
> - SEC-014_Rev4_Alarm_Response.docx
> - SEC-014_Department_Comments.pdf
> - East_Addition_Alarm_Handover.pdf
> - Alarm_Points_Export_2026-08-10.xlsx
> - Alarm_Log_July_2026.csv
> - Security_Contacts_and_Posts_Aug2026.xlsx
> - Console_Load_Template.xlsx
>
> Theresa Alvarado  
> talvarado@nailcreekdrug.com
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
