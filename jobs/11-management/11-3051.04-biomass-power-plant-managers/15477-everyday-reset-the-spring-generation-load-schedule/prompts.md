# Prompts for: Reset the spring generation load schedule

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
> Occupation: Biomass Power Plant Managers. Manage operations at biomass power generation facilities. Direct work activities at plant, including supervision of operations and maintenance staff.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Evaluate power production or demand trends to identify opportunities for improved operations."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Review biomass operations performance specifications to ensure compliance with regulatory requirements.
> - Review logs, datasheets, or reports to ensure adequate production levels and safe production environments or to identify abnormalities with power production equipment or processes.
> - Plan and schedule plant activities, such as wood, waste, or refuse fuel deliveries, ash removal, and regular maintenance.
> - Prepare and manage biomass plant budgets.
> - Prepare reports on biomass plant operations, status, maintenance, and other information.
> - Compile and record operational data on forms or in log books.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Providence, RI. When: February 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: friendly and a little scattered.
> - Names for anyone who appears: Ashley Carroll, Sergio Carpenter, Ama Richardson, Ryan Vega, Sanjay Pierce, Bruce Sullivan, Samuel Garza, Michael Collins, Agnieszka Yoshida. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Biomass Power Plant Managers. Manage operations at biomass power generation facilities. Direct work activities at plant, including supervision of operations and maintenance staff.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **MEMO**
>
> **To:** Sergio Carpenter, Plant Manager  
> **From:** Ashley Carroll, General Manager  
> **Date:** Tuesday, February 17, 2026  
> **Re:** Spring load schedule (SLO-7)
>
> Hi Sergio,
>
> Hope the long weekend was quiet. I was looking at last spring's settlement statements, and it struck me that we still back the unit down every night because of an order Michael wrote in 2019. Agnieszka says the cheap hours aren't where they used to be. So I'd like us to take a proper look before March gets here.
>
> Could you go through the last three springs, see how prices, demand and our own output have moved hour by hour, and work out when we should be at full load and when we shouldn't? I need two things by Tuesday the 24th:
>
> 1. An Excel workbook with the trends, our break-even price, the load you'd run each hour for March, April and May (weekdays, Saturdays, Sundays/Memorial Day), and roughly what that would have earned us last spring compared with how we really ran. Put the answer on the front tab, since I'll have it open at the board meeting on Thursday the 26th.
> 2. SLO-7 Rev 4, in Word, one page, ready for Bruce to post. Same style as Rev 3. It covers March 1 to May 31 only; Rev 3 comes back June 1 and we'll look at summer later.
>
> Everyone's been good about sending things. Sanjay pulled the hourly data and his October load test, Ryan did wood and plant costs, Ama has the members' steam numbers (the linen folks are adding Saturdays!), and Agnieszka's email has power and RECs. Rev 3 is in there too. The limits in section 2 still stand. Oh, and the annual outage moves to October this year, so plan on running all spring.
>
> If you spot anything else in how we've been running that's costing us, add a line or two on the front tab. I have a feeling there's something.
>
> Thanks so much, and there's leftover king cake in the break room.
>
> Ashley
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
