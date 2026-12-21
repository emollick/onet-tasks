# Prompts for: Code a batch of survey write-ins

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
> Occupation: Social Science Research Assistants. Assist social scientists in laboratory, survey, and other social science research. May help prepare findings for publication and assist in laboratory analysis, quality control, or data management.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Code data in preparation for computer entry."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Design and create special programs for tasks such as statistical analysis and data entry and cleaning.
> - Provide assistance with the preparation of project-related reports, manuscripts, and presentations.
> - Prepare tables, graphs, fact sheets, and written reports summarizing research results.
> - Perform descriptive and multivariate statistical analyses of data, using computer software.
> - Verify the accuracy and validity of data entered in databases, correcting any errors.
> - Prepare, manipulate, and manage extensive databases.
> - Perform data entry and other clerical work as required for project completion.
> - Conduct internet-based and library research.
> - Edit and submit protocols and other required research documentation.
> - Track laboratory supplies and expenses such as participant reimbursement.
> - Provide assistance in the design of survey instruments such as questionnaires.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: a small town in rural Kentucky. When: December 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: plain and specific.
> - Names for anyone who appears: Maxine Hill, Rosa Harrison, Ingrid Murray, Delia Myers, Kai Tesfaye, Steven Andrews, Opal Novak, Ama Wang, Silvia Hudson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Social Science Research Assistants. Assist social scientists in laboratory, survey, and other social science research. May help prepare findings for publication and assist in laboratory analysis, quality control, or data management.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **#needs-survey** · Friday, December 11, 2026
>
> **Rosa Harrison** 8:41 AM  
> Morning Ama. Batch 4 of the household needs survey is ready to code. It's the last one, 132 forms. Ingrid coded the first three before she moved over to Head Start, so this one is yours.
>
> **Rosa Harrison** 8:43 AM  
> Please code all the write-ins: county, job, heating fuel "other", Q14 and Q19. Kai typed them up with the circled answers you need for the skips. Go by codebook v3. The last section has the layout.
>
> **Ingrid Murray** 8:50 AM  
> My decisions log for batches 1 to 3 is in there too. I left a couple of answers at 95 because I only had one or two of each. If batch 4 brings enough of them to open a code, go ahead and open it. Section 7 says how.
>
> **Delia Myers** 8:56 AM  
> I start keying Wednesday morning. I key straight down the sheet, so one row per form and nothing blank please. If any old forms change, put the form numbers in the log and I'll fix them in the file.
>
> **Rosa Harrison** 9:02 AM  
> So what we need back is one Excel workbook (.xlsx) with two sheets:
> 1. Codes: all 132 forms, ready for Delia to key
> 2. Decisions: your batch 4 entries, same columns as Ingrid's, numbered on from hers
>
> Initials are AW. End of day Tuesday is fine.
>
> **Rosa Harrison** 9:03 AM  
> Files:
> - HNS2026_batch4_writeins.xlsx
> - HNS2026_writein_codebook_v3.docx
> - HNS2026_coding_decisions_b1-3.xlsx
> - HNS2026_questionnaire.pdf (blank form, so you can see the questions)
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
