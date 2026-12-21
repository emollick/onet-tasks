# Prompts for: Approve the glycerin separator replacement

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
> Occupation: Biofuels Production Managers. Manage biofuels production and plant operations. Collect and process information on plant production and performance, diagnose problems, and design corrective procedures.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Approve proposals for the acquisition, replacement, or repair of biofuels processing equipment or the implementation of new production processes."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Review logs, datasheets, or reports to ensure adequate production levels or to identify abnormalities with biofuels production equipment or processes.
> - Prepare and manage biofuels plant or unit budgets.
> - Conduct cost, material, and efficiency studies for biofuels production plants or operations.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Tampa, FL. When: June 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: friendly and a little scattered.
> - Names for anyone who appears: Debra Perez, Angela Herrera, Samir Lucas, Jorge Rice, Hannah McCoy, Carlos Austin, Nancy Rios, Eric Grant, Stephanie Jordan. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Biofuels Production Managers. Manage biofuels production and plant operations. Collect and process information on plant production and performance, diagnose problems, and design corrective procedures.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Work request 26-1187**  
> **Opened:** Monday, June 15, 2026, 2:20 PM  
> **From:** Hannah McCoy, Purchasing  
> **Assigned to:** Angela Herrera, Biofuels Production Manager  
> **Copied:** Carlos Austin, Samir Lucas, Nancy Rios  
> **Subject:** CF-301 separator, needs your approval  
> **Needed by:** Wednesday, June 17, end of day
>
> Hi Angela!
>
> OK, the glycerin separator. All three quotes are in and Samir just sent the install numbers, so it's finally yours to decide. Carlos is leaning toward the rebuild, Samir likes the Kestrel machine, and Debra has asked me twice today when we'll be back at full rate, so no pressure, ha.
>
> Could you please do your half of the equipment request (sections 6 to 10) and send it back to me in Word? I write the PO straight from that, so please be exact about which quote and which line items I'm buying, and anything you want changed or promised before I order. Leave the signature line, you can sign when you stop by.
>
> I also need the Bid Tab filled in, in Excel. It's the second sheet in Samir's datasheet file. I started it and then gave up, because the three quotes don't include the same things and I honestly couldn't tell which extras we need and which ones are just nice to have.
>
> Oh, and money: accounting says there is \$310,000 left in capital replacement for this year, and the repair account can take the rebuild if that's the one. So either is fine on that side.
>
> I'd like to get the PO out Thursday the 18th. We're closed Friday for Juneteenth, and Stephanie at Kestrel says somebody else is looking at that machine.
>
> Everything is attached: the request, the datasheet and Bid Tab, the three quotes, the Interbay inspection report, Samir's email, and the approval procedure.
>
> Carlos and the two suppliers we don't pick will want to know why, so a plain reason for each one on the form would save me some phone calls.
>
> Thank you!!  
> Hannah
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
