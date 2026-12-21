# Prompts for: Revise the local option tax desk reference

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
> Occupation: Tax Examiners and Collectors, and Revenue Agents. Determine tax liability or collect taxes from individuals or business firms according to prescribed laws and regulations.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Maintain knowledge of tax code changes, and of accounting procedures and theory to properly evaluate financial information."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Send notices to taxpayers when accounts are delinquent.
> - Notify taxpayers of any overpayment or underpayment, and either issue a refund or request further payment.
> - Maintain records for each case, including contacts, telephone numbers, and actions taken.
> - Determine appropriate methods of debt settlement, such as offers of compromise, wage garnishment, or seizure and sale of property.
> - Check tax forms to verify that names and taxpayer identification numbers are correct, that computations have been performed correctly, or that amounts match those on supporting documentation.
> - Examine and analyze tax assets and liabilities to determine resolution of delinquent tax problems.
> - Impose payment deadlines on delinquent taxpayers and monitor payments to ensure that deadlines are met.
> - Review filed tax returns to determine whether claimed tax credits and deductions are allowed by law.
> - Review selected tax returns to determine the nature and extent of audits to be performed on them.
> - Examine accounting systems and records to determine whether accounting methods used were appropriate and in compliance with statutory provisions.
> - Enter tax return information into computers for processing.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Boise, ID. When: December 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: warm.
> - Names for anyone who appears: Soo-ah Romero, Cheyenne Harvey, Steven Fields, Hannah Daniels, Sandra Wong, William Marshall, Kyle Bennett, Cynthia Young, Virginia Guerrero. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Tax Examiners and Collectors, and Revenue Agents. Determine tax liability or collect taxes from individuals or business firms according to prescribed laws and regulations.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Cynthia Young, Technical Support Manager <cyoung@sawtoothjra.org>  
> **To:** Hannah Daniels, Senior Revenue Agent <hdaniels@sawtoothjra.org>  
> **Date:** Thursday, December 10, 2026, 8:52 AM  
> **Subject:** Fwd: Chapter 4 for January
>
> Good morning Hannah,
>
> Kyle's note is below, and he's right. Would you take the Chapter 4 update this year? You know this material better than anyone here, and the field staff trust what you write.
>
> Please send me the full revised chapter in Word, as revision 2027-01, ready to issue on Monday, January 4. It should bring in the three city ordinances and Board Resolution 2026-07, and follow the house rules in 4.0. Some of the changes reach into parts of the chapter beyond the rate tables, so please read it through from start to finish.
>
> Add a worked example for each question marked "Carry" in Kyle's log, in the same form as the ones we have. All the questions can be answered from the ordinances and the rules, so nothing needs to go to counsel.
>
> I'd love to have it by Friday the 18th so I can read it before the holidays. Thank you so much for doing this.
>
> Warmly,  
> Cynthia
>
> ---------- Forwarded message ----------  
> **From:** Kyle Bennett, Field Audit Supervisor <kbennett@sawtoothjra.org>  
> **To:** Cynthia Young <cyoung@sawtoothjra.org>  
> **Date:** Wednesday, December 9, 2026, 4:37 PM  
> **Subject:** Chapter 4 for January
>
> Hi Cynthia,
>
> My folks start January audits on the 5th with the 2026 chapter in hand, and a good part of it will be out of date by then. Most of those audits cover 2024 through 2026, so they'll need the old rules as well as the new ones, with clear dates on each.
>
> I've attached my question log. Eight are waiting on the new revision. Soo-ah, Steven and Virginia gave real numbers, so please use them.
>
> Thanks, as always, for looking after us.
>
> Kyle
>
> **Attachments:**  
> SJRA_Desk_Reference_Ch4_rev_2026-01.docx  
> Alder_Ferry_Ord_2026-11.pdf  
> Osprey_Bay_Ord_584.pdf  
> Tamarack_Falls_Ord_412.pdf  
> SJRA_Board_Resolution_2026-07.pdf  
> Ch4_question_log_2026.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
