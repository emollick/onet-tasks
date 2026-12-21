# Prompts for: Verify 36 life certificates before mailing

[Back to the assignment](README.md) · [all prompts of the study](../../../prompts/README.md)

Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.

## 1. The AI that wrote the assignment

System prompt:

> You write work assignments that are just like the real work of an occupation. You know how work in each occupation is really done: what people are handed, what they hand back, and what an ordinary week of it looks like. You build each assignment as a small folder of files.
>
> You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **The task**
>
> Occupation: Insurance Claims and Policy Processing Clerks. Process new insurance policies, modifications to existing policies, and claims forms. Obtain information from policyholders to verify the accuracy and completeness of information on claims forms, applications and related documents, and company records. Update existing policies and company records to reflect changes requested by policyholders and insurance company representatives.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Review and verify data, such as age, name, address, and principal sum and value of property, on insurance applications and policies."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare insurance claim forms or related documents, and review them for completeness.
> - Calculate amount of claim.
> - Post or attach information to claim file.
> - Transmit claims for payment or further investigation.
> - Review insurance policy to determine coverage.
> - Process and record new insurance policies and claims.
> - Organize or work with detailed office or warehouse records, using computers to enter, access, search or retrieve data.
> - Correspond with insured or agent to obtain information or to inform them of account status or changes.
> - Compare information from application to criteria for policy reinstatement, and approve reinstatement when criteria are met.
> - Examine letters from policyholders or agents, original insurance applications, and other company documents to determine if changes are needed and effects of changes.
> - Transcribe data to worksheets, and enter data into computer for use in preparing documents and adjusting accounts.
> - Notify insurance agent and accounting department of policy cancellation.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Milwaukee, WI. When: February 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: warm.
> - Names for anyone who appears: Paul Rice, Brandon Ruiz, Guadalupe Ward, Alexander Li, Timothy Crawford, Grace Thomas, Albert Vargas, Charlotte Lopez, Mark Diaz. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Insurance Claims and Policy Processing Clerks. Process new insurance policies, modifications to existing policies, and claims forms. Obtain information from policyholders to verify the accuracy and completeness of information on claims forms, applications and related documents, and company records. Update existing policies and company records to reflect changes requested by policyholders and insurance company representatives.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Grace Thomas, New Business Operations <grace.thomas@northernhearthlife.com>  
> **To:** Issue Verification  
> **Date:** Thursday, February 19, 2026, 8:12 AM  
> **Subject:** Fwd: Cycle 2026-08, 36 certificates waiting on you
>
> Good morning!
>
> Charlotte's note is below. Could you take the pre-mail check on cycle 2026-08, please? Imaging was down when these came in, so the whole cycle was keyed by hand from the paper applications. I'd like all 36 data pages checked line by line this time, not sampled: names, birth dates and issue ages, addresses, owners, beneficiaries, face amounts and accidental death principal sums, and the premiums.
>
> Everything is in the folder: the applications, the signed amendments, the underwriting approvals, the data pages as printed, the rate book, and NB-14 if you want it beside you.
>
> What I need back is the verification log, filled in and saved as an Excel file (.xlsx), with both tabs done:
>
> - **Verification Log:** every certificate marked, with the correct age and premiums, a disposition and the counts at the top.
> - **Correction Request:** every line that changes on the pages to be reprinted. Charlotte's team types straight from this tab, so please write each entry just as it should print.
>
> If anything has to be held, put the question in Notes and I'll get it to the agent myself.
>
> Thank you so much for picking this up. I know it's a lot of pages, and I feel much better knowing it's you looking at them.
>
> Grace
>
> ---------- Forwarded message ----------  
> **From:** Charlotte Lopez, Certificate Print & Mail <charlotte.lopez@northernhearthlife.com>  
> **To:** Grace Thomas  
> **Date:** Wednesday, February 18, 2026, 4:26 PM  
> **Subject:** Cycle 2026-08, 36 certificates waiting on you
>
> Hi Grace,
>
> Cycle 2026-08 is printed, certificates 6204417 through 6204452. They're boxed at my desk until your team clears them. The mailroom pickup is Monday morning, so if I have the log by end of day Friday, we can reprint what needs it and send everything else out together.
>
> Thanks, and stay warm!
>
> Charlotte
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
