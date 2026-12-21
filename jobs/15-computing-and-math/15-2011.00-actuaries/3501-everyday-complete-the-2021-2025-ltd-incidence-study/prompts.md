# Prompts for: Complete the 2021-2025 LTD Incidence Study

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
> Occupation: Actuaries. Analyze statistical data, such as mortality, accident, sickness, disability, and retirement rates and construct probability tables to forecast risk and liability for payment of future benefits. May ascertain insurance rates required and cash reserves necessary to ensure payment of future benefits.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Analyze statistical information to estimate mortality, accident, sickness, disability, and retirement rates."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze data to determine premium rates required and cash reserves and liabilities necessary to ensure payment of future benefits.
> - Design, review, and help administer insurance, annuity and pension plans, determining financial soundness and calculating premiums.
> - Construct probability tables for events such as fires, natural disasters, and unemployment, based on analysis of statistical data and other pertinent information.
> - Determine equitable basis for distributing surplus earnings under participating insurance and annuity contracts in mutual companies.
> - Determine policy contract provisions for each type of insurance.
> - Manage credit and help price corporate security offerings.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Lexington, KY. When: December 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: exacting.
> - Names for anyone who appears: Christian Olson, Carolyn Thibodeaux, Daniel Ruiz, Nicole Perry, Stephen Hunter, Douglas Hughes, Jean Morrison, Arjun Alvarado, Curtis Barnes. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Actuaries. Analyze statistical data, such as mortality, accident, sickness, disability, and retirement rates and construct probability tables to forecast risk and liability for payment of future benefits. May ascertain insurance rates required and cash reserves necessary to ensure payment of future benefits.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **#experience-studies** | Cumberland Cooperative Benefits Association, Lexington, KY  
> Monday, December 7, 2026
>
> **Carolyn Thibodeaux** 8:41 AM  
> Arjun, the 2021–2025 LTD incidence study is yours. I need the finished study workbook by noon Thursday. It goes to Douglas for review and then to the Assumptions Committee on the 17th, where they vote on the table that replaces LTD-I-2022 on January 1.
>
> **Carolyn Thibodeaux** 8:43 AM  
> Follow ES-04 to the letter. Section 9 lists what has to be in the workbook. Stephen's 2016–2020 study is in the folder so you can see how we lay out exhibits.
>
> **Daniel Ruiz** 8:50 AM  
> Both extracts are posted, coverage and claims, as of 10/31/2026. Layout, control totals and the known oddities are in BDS-2026-118. Nicole's team brought the claim register up to date before we pulled it, so use the statuses as they stand.
>
> **Carolyn Thibodeaux** 8:56 AM  
> Thanks, Daniel. Arjun, a few specifics:
>
> 1. One Excel file, LTD_Incidence_Study_2021-2025.xlsx. Nothing separate.
> 2. Tie to Daniel's control totals before you calculate anything, and show the tie-out.
> 3. From the cell data tab forward I want live formulas. Douglas will change a selected rate and expect the checks to move. Member-level exposure can be done in whatever you like, but don't paste 18,000 rows into the workbook.
> 4. No COVID exclusions or adjustments. All five years count in full.
> 5. The new table is LTD-I-2027. Same layout as the current one, factors sheet included.
> 6. The Summary has to print on one page and make sense to a committee member who reads nothing else. Last time we said we would look at the Outside factor again. Tell them what we found and what you recommend.
>
> **Arjun Alvarado** 9:02 AM  
> Got it. Noon Thursday.
>
> **Carolyn Thibodeaux** 9:03 AM  
> Good. Incidence rates only. Premium rates and claim reserves are separate work and I don't want them mentioned as if we'd done them.
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
