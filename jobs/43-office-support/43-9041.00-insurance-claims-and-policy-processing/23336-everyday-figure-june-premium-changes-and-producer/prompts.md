# Prompts for: Figure June premium changes and producer statement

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
> Occupation: Insurance Claims and Policy Processing Clerks. Process new insurance policies, modifications to existing policies, and claims forms. Obtain information from policyholders to verify the accuracy and completeness of information on claims forms, applications and related documents, and company records. Update existing policies and company records to reflect changes requested by policyholders and insurance company representatives.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Calculate premiums, refunds, commissions, adjustments, or new reserve requirements, using insurance rate standards."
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
> - Review and verify data, such as age, name, address, and principal sum and value of property, on insurance applications and policies.
> - Compare information from application to criteria for policy reinstatement, and approve reinstatement when criteria are met.
> - Examine letters from policyholders or agents, original insurance applications, and other company documents to determine if changes are needed and effects of changes.
> - Transcribe data to worksheets, and enter data into computer for use in preparing documents and adjusting accounts.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: a small town in central Pennsylvania. When: June 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: friendly and a little scattered.
> - Names for anyone who appears: Aaron Soto, Olivia Mitchell, Adam Kealoha, Bernice Rojas, Bradley Taylor, Margaret Romero, Homer Murray, Theresa Sanders, Jason Hart. Email addresses use the employer's own invented domain.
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

> **From:** Margaret Romero, Hyner Run Insurance Agency, Renovo  
> **To:** Bernice Rojas <brojas@brushvalleycampclub.com>  
> **Date:** Monday, June 22, 2026  
> **Subject:** June changes and my statement
>
> Hi Bernice,
>
> Hope you're staying dry over there. We had a tree down across the road Saturday, so I'm behind on everything.
>
> I finally typed up my June list. Fifteen of them! Some go back into May, sorry, people tell me things when they tell me. It's attached, along with your register from Friday, the rule and rate manual, my commission schedule and the May statement.
>
> Could you work out the additional or return premium on each one, and what it does to my commission? I need two things back:
>
> 1. An Excel workbook with the figuring for each policy: annual premium before and after, the factor you used, and the additional or return premium by coverage part, with my commission. When Homer Murray calls to ask how you got his refund (he will call) I want to be able to walk him through it.
> 2. My June statement as a PDF, laid out like the May one and dated June 30. I bill and refund my people straight off it, so please give each policy its own line even if it comes out to nothing.
>
> May is paid, my check went out on the 10th and Jason said it cleared, so June starts at zero. I have nothing new or renewing with you this month. These fifteen are all of it.
>
> Oh, and Shintown and Tamarack are the same story: the one club is folding into the other, so you'll want to look at those two together.
>
> By Thursday would be wonderful. With all these cancellations I have a feeling you'll owe me for once!
>
> Thanks so much,  
> Margaret
>
> Attached: Brush_Valley_June_changes.xlsx, InForce_Register_0417_2026-06-19.xlsx, Camp_Club_Rule_and_Rate_Manual.pdf, Schedule_A_Producer_Commission_0417.docx, Statement_0417-2605_May_2026.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
