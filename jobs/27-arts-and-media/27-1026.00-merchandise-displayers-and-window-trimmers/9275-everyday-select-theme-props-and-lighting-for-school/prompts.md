# Prompts for: Select theme, props and lighting for school windows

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
> Occupation: Merchandise Displayers and Window Trimmers. Plan and erect commercial displays, such as those in windows and interiors of retail stores and at trade exhibitions.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Select themes, lighting, colors, or props to be used."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Plan commercial displays to entice and appeal to customers.
> - Develop ideas or plans for merchandise displays or window decorations.
> - Use computers to produce signage.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Dallas, TX. When: June 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: plain and specific.
> - Names for anyone who appears: Matthew Willis, Nicholas Wagner, Robert Parker, Joe Barnes, Helen Schmidt, Emily Harper, Hector Murphy, Yolanda Moore, Dylan Chapman. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Merchandise Displayers and Window Trimmers. Plan and erect commercial displays, such as those in windows and interiors of retail stores and at trade exhibitions.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Helen Schmidt <hschmidt@mockingbirdoutfitters.com>  
> **To:** Nicholas Wagner <nwagner@mockingbirdoutfitters.com>  
> **Date:** Tuesday, June 9, 2026, 8:42 AM  
> **Subject:** BTS26 windows, Store 01: theme, color, props and lighting picks
>
> Nicholas,
>
> Yolanda's merchandise is final for the four back-to-school windows at Preston Road, and the forms and their positions are set. I need your picks for everything around them.
>
> Choose one theme from Emily's short list for the whole front. Then for each window choose the background and floor, the accent colors, the props, and the lamp for every track head.
>
> Please send me two files by Monday, June 15:
>
> 1. **Window boards, PDF.** One landscape letter page per window, four pages. Each shows the theme, color chips with card numbers, the floor, the props and where they sit around the forms, and what the light is doing. Robert and Dylan will tape these up in the windows and install from them, so they have to read at arm's length. On the W1 page, put two or three lines on why you picked the theme.
> 2. **Pull and order workbook, Excel.** Three tabs: pull list, order, lamp schedule. Hector pulls from the first, I place the order from the second, and Robert lamps from the third.
>
> You have \$900 for the order, including tax and delivery. It all comes from Turtle Creek. I'll place it Wednesday, June 17, and everything has to be in the prop room by Wednesday, July 1. We install Monday and Tuesday, July 6 and 7, and the windows stay up through August 30.
>
> Joe is doing the signs and the glass lettering, so leave those out.
>
> Attached:
> - store01_window_sheets.pdf
> - BTS26_window_merchandise.xlsx
> - BTS26_fabric_swatches.pdf
> - BTS26_theme_shortlist.docx
> - prop_room_inventory_2026-06-05.xlsx (props, lamps, paint and floor)
> - turtle_creek_price_list_2026.xlsx
> - turtle_creek_color_card.pdf
> - window_standards_rev7.docx
>
> Thanks,  
> Helen
>
> Helen Schmidt  
> Visual Merchandising Manager, Mockingbird School Outfitters
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
