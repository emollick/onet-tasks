# Prompts for: Report a disability claim overpayment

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
> Occupation: Claims Adjusters, Examiners, and Investigators. Review settled claims to determine that payments and settlements are made in accordance with company practices and procedures. Confer with legal counsel on claims requiring litigation. May also settle insurance claims.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Report overpayments, underpayments, and other irregularities."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Examine claims forms and other records to determine insurance coverage.
> - Analyze information gathered by investigation and report findings and recommendations.
> - Pay and process claims within designated authority level.
> - Verify and analyze data used in settling claims to ensure that claims are valid and that settlements are made according to company practices and procedures.
> - Enter claim payments, reserves and new claims on computer system, inputting concise yet sufficient file documentation.
> - Adjust reserves or provide reserve recommendations to ensure that reserve activities are consistent with corporate policies.
> - Maintain claim files, such as records of settled claims and an inventory of claims requiring detailed analysis.
> - Refer questionable claims to investigator or claims adjuster for investigation or settlement.
> - Conduct detailed bill reviews to implement sound litigation management and expense control.
> - Communicate with reinsurance brokers to obtain information necessary for processing claims.
> - Prepare reports to be submitted to company's data processing department.
> - Obtain credit information from banks and other credit services.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Hartford, CT. When: May 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: friendly and a little scattered.
> - Names for anyone who appears: Denise Cunningham, Virginia Carr, Marvin Wheeler, Rosemary Petrov, Adam Jackson, Olga Tanaka, Lisa Carter, Ingrid Luna, Wayne Duncan. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Claims Adjusters, Examiners, and Investigators. Review settled claims to determine that payments and settlements are made in accordance with company practices and procedures. Confer with legal counsel on claims requiring litigation. May also settle insurance claims.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Denise Cunningham <dcunningham@parkriver-tpa.com>  
> **To:** Olga Tanaka <otanaka@parkriver-tpa.com>  
> **Date:** Monday, May 11, 2026, 9:06 AM  
> **Subject:** Wayne Duncan overpayment (Hockanum LTD)
>
> Morning Olga!
>
> Hope the weekend was good. Ours was all soccer and I'm still finding mud in the car.
>
> So, Wayne Duncan, LTD-24-03187. The Social Security awards are finally in, his and his son Adam's, and we've been paying him unreduced since day one, so there's an overpayment to work up. Then of course Rosemary at Hockanum wrote last week to say the salary they gave us back in 2024 was wrong, so his gross benefit has been off the whole time too. Please do both together so he gets one number and one letter. I really don't want to write to the poor man twice.
>
> Two things from you:
>
> 1. The variance report on our PV-1 form (Excel), filled in, with the month-by-month calculation as the second sheet. Once I sign it, it goes to Ingrid in Recoveries and to Rosemary for her auditors, so they both need to be able to follow it.
> 2. The letter to Wayne (Word), ready to mail. Date it Wednesday the 13th, and the report too.
>
> Run it through April, since that's the last month we've paid. The May payment is still sitting there scheduled for the 29th at the old amount, and I'll have it changed once I have your report.
>
> Oh, and he did that bit of part-time work last fall. Marvin looked at it back then, but that was on the old salary, so check it again and put a line about it in the explanation.
>
> Everything's in the folder: award notices, his reimbursement agreement, the payment register, claim notes, Rosemary's email, the plan sections, LTD-14 and the blank form. If I could have it by end of day Tuesday, that gives me time to read it properly and sign.
>
> Thanks so much, you're a star!
>
> Denise
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
