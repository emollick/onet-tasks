# Prompts for: Draw the 2026 donor health survey sample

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
> Occupation: Epidemiologists. Investigate and describe the determinants and distribution of disease, disability, or health outcomes. May develop the means for prevention and control.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Provide expertise in the design, management and evaluation of study protocols and health status questionnaires, sample selection, and analysis."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Monitor and report incidents of infectious diseases to local and state health agencies.
> - Write articles for publication in professional journals.
> - Identify and analyze public health issues related to foodborne parasitic diseases and their impact on public policies, scientific studies, or surveys.
> - Write grant applications to fund epidemiologic research.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Peoria, IL. When: May 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: harried, written between meetings.
> - Names for anyone who appears: Laura Carter, Beverly Lopez, Charlotte Bailey, Wei Grant, Jordan Hansen, Terrence Morrison, Lisa Ford, Maria Miller, Omar Hall. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Epidemiologists. Investigate and describe the determinants and distribution of disease, disability, or health outcomes. May develop the means for prevention and control.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Ticket DHR-1187** | Queue: Donor Health & Research | Priority: High  
> **Opened:** Tue 12 May 2026, 10:52 | **Requester:** Beverly Lopez | **Assigned:** Wei Grant  
> **Due:** Thu 21 May 2026, end of day  
> **Subject:** DHSS Wave 4: pull the sample
>
> Wei, typing this between budget meetings, sorry. IRB approved v4.0 on 30 April, so we can draw the Wave 4 sample. Jordan ran the donor extract Friday (DR-4471) and it's attached with his field list. Please build the frame and draw per Section 4 of the protocol.
>
> I need three things back:
>
> 1. **Mail file for Galena Road** (CSV), one file, both drops, to Maria Miller's spec. Her cutoff is Friday the 22nd at 5 and I want a day in hand. Put the 21st in the file name and I'll upload it.
> 2. **Wave 4 sample master** (Excel), same columns as Wave 3. Lisa's desk logs returns in it from day one, so leave the disposition columns empty.
> 3. **Appendix C for Wave 4** (Word), same sections as the one Terrence did last year. Omar reviews it, then Charlotte files it with the IRB before we mail. Fill in your own sign-off line and leave theirs blank.
>
> Wave 3 yields and refusals come out of the Wave 3 master. It's closed and final.
>
> The print order covers up to 4,400 packets. If the release comes in over that, stop and tell me before you draw.
>
> Use whatever software you like, just record it and the seed. If a stratum won't make the 6 points, say so plainly in the notes section, because Omar will ask.
>
> In board prep until Thursday. Thanks!  
> Beverly
>
> **Attachments**
> - DHSS_Protocol_v4.0.docx
> - donor_extract_DR-4471_20260508.csv
> - DR-4471_field_list_and_codes.xlsx
> - DHSS_W3_sample_master.xlsx
> - DHSS_W3_AppendixC_Sample_Selection_Record.docx
> - GalenaRoad_Mail_File_Spec_Job_26-0583.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
