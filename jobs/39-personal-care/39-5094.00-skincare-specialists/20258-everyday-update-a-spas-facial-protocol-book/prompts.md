# Prompts for: Update a spa's facial protocol book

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
> Occupation: Skincare Specialists. Provide skincare treatments to face and body to enhance an individual's appearance. Includes electrologists and laser hair removal specialists.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Stay abreast of latest industry trends, products, research, and treatments."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Keep records of client needs and preferences and the services provided.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Salt Lake City, UT. When: January 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: plain and specific.
> - Names for anyone who appears: Sanjay Yang, Wanda Johnson, Kayla Henderson, Melissa Stallworth, Andrea Fisher, Matthew Harris, Kai Hudson, Charles Guzman, Raul Rodriguez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Skincare Specialists. Provide skincare treatments to face and body to enhance an individual's appearance. Includes electrologists and laser hair removal specialists.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Andrea Fisher, Spa Director, Linden Court Spa  
> **To:** Kayla Henderson, Education, Granary Esthetic Supply <kayla.henderson@granaryesthetic.com>  
> **Cc:** Matthew Harris <matthew.harris@granaryesthetic.com>  
> **Date:** Tuesday, January 13, 2026, 9:12 AM  
> **Subject:** Updating our facial protocol book for the Halden changes
>
> Hi Kayla,
>
> Matthew sent me Halden's 2026 bulletin and your new price list. Nearly every facial we do uses something that is being dropped or reformulated, so I need our protocol book brought up to date. You wrote the June 2025 version with us, and it's attached.
>
> All five rooms switch to the new products on Monday, March 2. From that day we won't have any of the old stock or old formulas on the trolleys.
>
> Please send me one Word document, ready to print on letter paper, with:
>
> 1. The front page (how to use the cards, equipment, house rules, card list), updated where it needs it.
> 2. One page showing what changes on each facial and why, so I can walk my team through it on February 10.
> 3. The five existing cards, revised. Keep each facial as close to what it is now as the new products allow, at the same booked length.
> 4. A new card for the Alpine Renewal Facial, 50 minutes, built around the PDRN ampoule. Guests keep asking about "salmon DNA", so give us wording we can stand behind.
>
> Use the same card layout as now, one page per card, including what to tell the guest, aftercare and product cost. We're still Tier 2, so cost everything at the February 1 prices.
>
> The menu proof is attached too. What it promises needs to happen in the room. We have the same equipment as last year and I'm not buying any more.
>
> I need it by Friday, January 30.
>
> Thanks,  
> Andrea
>
> Andrea Fisher  
> Spa Director, Linden Court Spa, Salt Lake City  
> 801-555-0168
>
> Attachments:
> - Linden_Court_Protocol_Book_Jun2025.docx
> - Halden_2026_Professional_Update_PU-26-01.pdf
> - Halden_Research_Note_RN-26-02_PDRN.pdf
> - Granary_Halden_Price_List_2026.xlsx
> - Linden_Court_Facial_Menu_Mar2026_proof.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
