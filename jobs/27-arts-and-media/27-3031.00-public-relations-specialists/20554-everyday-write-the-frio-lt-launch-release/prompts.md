# Prompts for: Write the Frio LT launch release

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
> Occupation: Public Relations Specialists. Promote or create an intended public image for individuals, groups, or organizations. May write or select material for release to various communications media. May specialize in using social media.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write press releases or other media communications to promote clients."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Respond to requests for information from the media or designate an appropriate spokesperson or information source.
> - Post and update content on the company's Web site and social media outlets.
> - Study the objectives, promotional policies, or needs of organizations to develop public relations strategies that will influence public opinion or promote ideas, products, or services.
> - Prepare or edit organizational publications, such as employee newsletters or stockholders' reports, for internal or external audiences.
> - Develop plans or materials to communicate organizational activities that are beneficial to the environment, public safety, or other important social issues.
> - Develop marketing campaigns for environmental technologies or services.
> - Purchase advertising space or time as required to promote client's product or agenda.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: San Antonio, TX. When: February 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: brisk.
> - Names for anyone who appears: Matthew Choi, Anita Maldonado, Kenneth Roberts, Lisa Arnold, Doris Tran, Marvin Harrison, Tyrone Rice, Tiffany Fernandez, Katherine Kim. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Public Relations Specialists. Promote or create an intended public image for individuals, groups, or organizations. May write or select material for release to various communications media. May specialize in using social media.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **TICKET COM-2261** | Corporate Communications | Salado Truck Body Co., San Antonio  
> **Type:** News release  
> **Priority:** High  
> **Opened:** Tue, Feb. 10, 2026, 9:06 a.m.  
> **Requested by:** Anita Maldonado, communications manager  
> **Assigned to:** PR specialist  
> **Due:** Thu, Feb. 12, noon
>
> **Subject: Frio LT launch – news release and trade pitch**
>
> We announce Frio LT, the lightweight refrigerated body, on Tuesday, Feb. 24. Need the release and the email that carries it to trade editors.
>
> **1. News release (Word).** Number is NR-2026-04. Set it for release Tuesday, Feb. 24, 8 a.m. CT. It goes to the truck and foodservice trade list and to San Antonio business desks. It's a product story first. The Plant 2 investment and jobs need to be in there for the local desks, but not up top. Quote Kenneth, Tiffany and Marvin Harrison at Guadalupe Valley. Pull Kenneth's and Tiffany's from my interview notes. Marvin's is already approved. Mention Kansas City.
>
> **2. Pitch email (Word).** One version for the whole trade list. Lisa sends it the morning of the 24th with the release pasted underneath. The ask is to come to the press walkaround or book time with Tiffany at the show. Marvin is also available by phone that week, so offer him.
>
> Both follow the release guide. Doris has finished the claims review, so stay inside it. Last fall's Medina release is attached for format.
>
> I route to Kenneth, Tiffany, Matthew, Doris and Katherine Kim on Thursday afternoon. I want to send them finished copy, not a draft with questions in it.
>
> **Attachments**
> - Frio_LT_Fact_Sheet_rev4.pdf
> - Frio_LT_Specs_and_Pilot.xlsx
> - Interview_Notes_2026-02-05.docx
> - Email_Guadalupe_Valley_Approval.eml
> - Email_NTBES_Show_Details.eml
> - Claims_Review_CR-2026-014.pdf
> - News_Release_Guide_2026.docx
> - NR-2025-17_Medina-11.docx
>
> — Anita
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
