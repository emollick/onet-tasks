# Prompts for: Build and close the agency-bill trust ledger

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
> Occupation: Insurance Sales Agents. Sell life, property, casualty, health, automotive, or other types of insurance. May refer clients to independent brokers, work as an independent broker, or be employed by an insurance company.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Install bookkeeping systems and resolve system problems."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Customize insurance programs to suit individual customers, often covering a variety of risks.
> - Perform administrative tasks, such as maintaining records and handling policy renewals.
> - Contact underwriter and submit forms to obtain binder coverage.
> - Select company that offers type of coverage requested by client to underwrite policy.
> - Ensure that policy requirements are fulfilled, including any necessary medical examinations and the completion of appropriate forms.
> - Develop marketing strategies to compete with other individuals or companies who sell insurance.
> - Calculate premiums and establish payment method.
> - Monitor insurance claims to ensure they are settled equitably for both the client and the insurer.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Tallahassee, FL. When: March 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a note left by a colleague who is handing the work over. Tone: warm.
> - Names for anyone who appears: Bradley Wilson, Danielle Hayes, Jose Lane, Tammy Butler, Soo-ah Hicks, Austin Stevens, Carolyn Scott, Marilyn Hall, Kavita Soto. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Insurance Sales Agents. Sell life, property, casualty, health, automotive, or other types of insurance. May refer clients to independent brokers, work as an independent broker, or be employed by an insurance company.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **To:** Austin Stevens  
> **From:** Tammy Butler  
> **Date:** Wednesday, March 4, 2026  
> **Re:** The agency-bill ledger is yours now
>
> Hi Austin,
>
> I start at the Marianna office tomorrow, and I'm so glad this is landing with you. Since January we've billed three markets through our own premium trust account, and I've run it all from a log and a checkbook. It's time we had a proper ledger.
>
> Please build it as one Excel workbook, with everything from January 2 through February 28 loaded and both months closed. Carolyn's email lists her accounts, how she books things and what she needs each month-end. Marilyn's schedule has the commission rates, due dates and agent pay.
>
> Soo-ah Hicks will do the posting from March on. She should be able to add an invoice, a receipt or a payment and have the balances and month-end pages follow, without rebuilding anything. A short page in the workbook on how to post and close a month would be a kindness to her.
>
> One thing to sort out as you go: my checkbook doesn't agree with the bank at the end of February, and I never found out why. Where my checkbook and the bank differ, the bank is right. Please show what the differences were, so Carolyn can see they're fixed. My invoice log is good, and I checked it against the policies.
>
> Carolyn will key her entries from your workbook, and Marilyn will use it to approve the March 10 commission sweep and the payments to the markets in March. Please show those amounts where she can find them easily.
>
> Everything is in the folder:
>
> - Agency Bill Log 2026.xlsx (invoices and checkbook)
> - Premium Trust x7736 statements Jan-Feb 2026.pdf
> - Market statements Feb 2026.pdf
> - Agency-Bill Markets and Agent Pay 2026.docx
> - Finance needs from agency-bill ledger.eml
>
> Thank you for taking this on. You'll have it running better than I ever did!
>
> Tammy
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
