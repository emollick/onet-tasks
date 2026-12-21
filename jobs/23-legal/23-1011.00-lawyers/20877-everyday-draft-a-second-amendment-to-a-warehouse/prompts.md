# Prompts for: Draft a second amendment to a warehouse lease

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
> Occupation: Lawyers. Represent clients in criminal and civil litigation and other legal proceedings, draw up legal documents, or manage or advise clients on legal transactions. May specialize in a single area or may practice broadly in many areas of law.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare, draft, and review legal documents, such as wills, deeds, patent applications, mortgages, leases, and contracts."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Interpret laws, rulings and regulations for individuals and businesses.
> - Analyze the probable outcomes of cases, using knowledge of legal precedents.
> - Evaluate findings and develop strategies and arguments in preparation for presentation of cases.
> - Examine legal data to determine advisability of defending or prosecuting lawsuit.
> - Study Constitution, statutes, decisions, regulations, and ordinances of quasi-judicial bodies to determine ramifications for cases.
> - Search for and examine public and other legal records to write opinions or establish ownership.
> - Prepare legal briefs and opinions, and file appeals in state and federal courts of appeal.
> - Help develop federal and state programs, draft and interpret laws and legislation, and establish enforcement procedures.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Detroit, MI. When: March 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: laid-back.
> - Names for anyone who appears: Carol Green, Robert Butler, Vincent Graham, Lauren Smith, Earl Chapman, James Petrov, Kathryn Robertson, Ann Stevens, Justin Gibson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Lawyers. Represent clients in criminal and civil litigation and other legal proceedings, draw up legal documents, or manage or advise clients on legal transactions. May specialize in a single area or may practice broadly in many areas of law.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Vincent Graham, General Counsel  
> **To:** Lauren Smith, Staff Attorney  
> **Date:** Wednesday, March 18, 2026  
> **Subject:** Fwd: Poletown Pierogi, Unit 8 ready to paper
>
> Hi Lauren,
>
> Carol got this one done. Can you draft the Second Amendment to their lease? One Word document, in shape to go to Kathryn Robertson (their lawyer) as our first draft.
>
> The deal is the signed LOI plus what Carol and Kathryn settled by email after it. Follow the First Amendment for look and style, but this deal has a lot more in it, so add whatever it needs.
>
> Please put the rent and refrigeration charges in tables with the actual monthly dollars for each year, so nobody has to do the math. Attach Justin's plan, the work scope, a start date certificate for Unit 8, and the guarantors' consent for Ann and James to sign.
>
> Robert signs for us. Leave the date as March __, 2026 and the signature lines blank.
>
> Friday would be great. If you had to make a call on anything, just tell me in the email when you send it over.
>
> Thanks,  
> Vincent
>
> ---------- Forwarded message ----------  
> **From:** Carol Green, Director of Leasing  
> **To:** Vincent Graham  
> **Date:** Tuesday, March 17, 2026  
> **Subject:** Poletown Pierogi, Unit 8 ready to paper
>
> Vincent,
>
> We're all set with Ann. Everything legal should need is attached. The bank approved the deal on the 12th, so no lender contingency. Accounting says they're paid up, and there are no defaults on either side. Ann wants to sign by the end of the month so Justin can order the evaporators.
>
> Carol
>
> Attachments:
> - 01_Lease_Unit6_2019-05-06.pdf
> - 02_First_Amendment_2022-03-14.pdf
> - 03_LOI_signed_2026-03-09.pdf
> - 04_Email_Carol-Kathryn_2026-03-17.eml
> - 05_Plan_Units_6-7-8.pdf
> - 06_Unit_8_Scope_2026-03-12.xlsx
> - 07_Tenant_Card_2026-03-16.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
