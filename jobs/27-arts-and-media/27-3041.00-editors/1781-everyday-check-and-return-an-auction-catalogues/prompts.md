# Prompts for: Check and return an auction catalogue's second proof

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
> Occupation: Editors. Plan, coordinate, revise, or edit written material. May review proposals and drafts for possible publication.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Review and approve proofs submitted by composing room prior to publication production."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Verify facts, dates, and statistics, using standard reference sources.
> - Write text, such as headlines, stories, articles, editorials, or newsletters.
> - Read copy or proof to detect and correct errors in spelling, punctuation, and syntax.
> - Develop story or content ideas, considering reader or audience appeal.
> - Allocate print space for story text, photos, and illustrations according to space parameters and copy significance, using knowledge of layout principles.
> - Plan the contents of publications according to the publication's style, editorial policy, and publishing requirements.
> - Select local, state, national, and international news items received from wire services, based on assessment of items' significance and interest value.
> - Read material to determine index items and arrange them alphabetically or topically, indicating page or chapter location.
> - Make manuscript acceptance or revision recommendations to the publisher.
> - Arrange for copyright permissions.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: San Francisco, CA. When: February 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: exacting.
> - Names for anyone who appears: Delia Evans, Leilani Martin, Gregory Fields, Alexis Aguilar, Ama Gonzales, Anna Sandoval, Liam Rios, Jordan Snyder, Victoria Alvarado. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Editors. Plan, coordinate, revise, or edit written material. May review proposals and drafts for possible publication.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Delia Evans, Director of Publications, Carrow & Teale  
> **To:** Jordan Snyder, Catalogue Editor  
> **Date:** Monday, February 9, 2026, 9:12 am  
> **Subject:** Sale 2614 second proof: check and return by noon tomorrow
>
> Jordan,
>
> The second proof of the March jewelry catalogue came up from Composing this morning. Ama and I marked the first proof, so you are the second pair of eyes. Please check all 24 pages, decide what can be passed for press and what can't, and get it back to Gregory by noon tomorrow.
>
> Check it against our marked first proof, Ama's late changes of February 5 and the sale list. Gregory says everything has been taken in. I want that confirmed mark by mark, and I want to know that nothing else was disturbed when the pages were re-made. Follow Procedure 4.
>
> This is a check, not another edit. Leave the wording alone unless it is wrong.
>
> Gregory has three queries in his note. Answer them yourself, in terms he can act on without coming back to us.
>
> Two things to hand over, which go to Composing together:
>
> 1. **CT2614_2P_marked.pdf**: the second proof with your corrections marked on the pages, numbered and coded.
> 2. **CT2614_2P_return.docx**: the proof return form, filled in completely, with a status for every page, every correction listed and your release decision. Fill it in under your own name and date it tomorrow.
>
> The plate slot is Friday at 2 pm. I don't want to lose it, but I won't have a wrong estimate or a wrong weight in print either.
>
> Delia
>
> Attached:
> - CT2614_1P_marked.pdf
> - CT2614_2P.pdf
> - Late_changes_2614_020526.docx
> - Sale_list_2614_020626.xlsx
> - Composing_note_020926.eml
> - Procedure_4_Proofs.pdf
> - Proof_return_form.docx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
