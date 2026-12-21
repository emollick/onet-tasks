# Prompts for: Analyze sewer capacity for Ellison Farm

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
> Occupation: Environmental Engineers. Research, design, plan, or perform engineering duties in the prevention, control, and remediation of environmental hazards using various engineering disciplines. Work may include waste treatment, site remediation, or pollution control technology.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Provide environmental engineering assistance in network analysis, regulatory analysis, or planning or reviewing database development."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Assess the existing or potential environmental impact of land use projects on air, water, or land.
> - Develop proposed project objectives and targets and report to management on progress in attaining them.
> - Monitor progress of environmental improvement programs.
> - Prepare, review, or update environmental investigation or recommendation reports.
> - Prepare, maintain, or revise quality assurance documentation or procedures.
> - Develop site-specific health and safety protocols, such as spill contingency plans or methods for loading or transporting waste.
> - Provide technical support for environmental remediation or litigation projects, including remediation system design or determination of regulatory applicability.
> - Assist in budget implementation, forecasts, or administration.
> - Obtain, update, or maintain plans, permits, or standard operating procedures.
> - Request bids from suppliers or consultants.
> - Inform company employees or other interested parties of environmental issues.
> - Prepare hazardous waste manifests or land disposal restriction notifications.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Raleigh, NC. When: February 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: friendly and a little scattered.
> - Names for anyone who appears: Olga Rivera, Reggie Delgado, Harold Ward, Brenda Mason, Terry Bennett, Bonnie Price, Keisha Bell, Bradley Ramirez, Katherine Carlson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Environmental Engineers. Research, design, plan, or perform engineering duties in the prevention, control, and remediation of environmental hazards using various engineering disciplines. Work may include waste treatment, site remediation, or pollution control technology.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Olga Rivera <orivera@corbinmillnc.org>  
> **To:** Keisha Bell <keisha.bell@penrosewaterops.com>  
> **Cc:** Bradley Ramirez, PE <bradley.ramirez@penrosewaterops.com>  
> **Date:** Tuesday, February 10, 2026, 4:52 PM  
> **Subject:** Ellison Farm sewer capacity, Buckhorn Branch
>
> Hi Keisha,
>
> Hope the Raleigh office is thawed out! I finally have everything together for Ellison Farm. It's the big one off Weathers Road, three phases, all going to manhole BB-33. Harold Ward's request is attached.
>
> Could you run the downstream capacity analysis for us, BB-33 down to the Buckhorn pump station? Our Section 5 is attached and it's the one to follow. What Council will want to know is which phases we can take as things stand, what has to be fixed and which phase triggers it, and what size the new pipe needs to be. Harold's client also wants to know how much they could build before any off-site work.
>
> Oh, and Reggie's crew found two things wrong in our GIS. His email is in there. Please go with his numbers, I haven't had anyone fix the export or the map. Bonnie brought the allocation ledger up to date for me last week, and Terry's flow meter data is there too.
>
> Two things back, please:
>
> 1. The calculation workbook (Excel, with the formulas live, because Harold will check it)
> 2. The findings memo to me (Word, three pages or less, plus the map with the problem pipes marked). It goes in the Council packet, so plain English up front. Leave a place for Bradley's seal.
>
> You can skip the treatment plant, Brenda Mason is doing that side. No cost estimates yet either. For the pump station I just need to know if it's short and by how much, we'll talk about pumps later.
>
> Council meets March 3 and the packet closes on the 20th, so the 18th would be wonderful.
>
> Thank you!!  
> Olga
>
> Olga Rivera  
> Public Works Director, Town of Corbin Mill
>
> *Attachments:* Ellison_Farm_Allocation_Request.pdf, Utility_Standards_Section_5.pdf, Buckhorn_Sewer_GIS_Export.xlsx, Buckhorn_Basin_Map.pdf, Delgado_GIS_corrections.eml, Flow_Allocation_Ledger.xlsx, Flow_Monitoring_Jan2026.csv, BBPS_Station_Record_and_Drawdown.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
