# Prompts for: Optimize the distribution center cabling plan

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
> Occupation: Computer Network Architects. Design and implement computer and information networks, such as local area networks (LAN), wide area networks (WAN), intranets, extranets, and other data communications networks. Perform network modeling, analysis, and planning, including analysis of capacity needs for network infrastructures. May also design network and computer security measures. May research and recommend network and data communications hardware and software.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Use network computer-aided design (CAD) software packages to optimize network designs."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop disaster recovery plans.
> - Develop or recommend network security measures, such as firewalls, network security audits, or automated security probes.
> - Maintain networks by performing activities such as file addition, deletion, or backup.
> - Monitor and analyze network performance and reports on data input or output to detect problems, identify inefficient use of computer resources, or perform capacity planning.
> - Develop network-related documentation.
> - Develop and write procedures for installation, use, or troubleshooting of communications hardware or software.
> - Develop conceptual, logical, or physical network designs.
> - Evaluate network designs to determine whether customer requirements are met efficiently and effectively.
> - Develop plans or budgets for network equipment replacement.
> - Determine specific network hardware or software requirements, such as platforms, interfaces, bandwidths, or routine schemas.
> - Prepare detailed network specifications, including diagrams, charts, equipment configurations, or recommended technologies.
> - Estimate time and materials needed to complete projects.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Baltimore, MD. When: March 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: formal.
> - Names for anyone who appears: Bonnie Kelly, Douglas Whitfield, Pedro Watkins, Marilyn Moretti, Larry Hamilton, Steven Romero, Sergio Pena, Tunde Smith, Maria Freeman. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Computer Network Architects. Design and implement computer and information networks, such as local area networks (LAN), wide area networks (WAN), intranets, extranets, and other data communications networks. Perform network modeling, analysis, and planning, including analysis of capacity needs for network infrastructures. May also design network and computer security measures. May research and recommend network and data communications hardware and software.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Bonnie Kelly, RCDD, Principal, Lanvale Technology Design, Inc.  
> **To:** Tunde Smith, Network Designer  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** 26-014 Holabird Avenue DC: optimize T-101 for the 75% CD issue
>
> Mr. Smith,
>
> Please optimize the cabling layout on T-101 for the Colgate Creek distribution center and bring the sheet to 75% CD. Mr. Romero's 50% layout works, but it uses three IDFs, and its tray is a 24-inch placeholder throughout. Mr. Watkins has now answered our questions on the spaces, and his email is in the folder.
>
> The aim is the fewest IDFs that keep every drop within our length limit and, after that, the least horizontal cable. You may use any of the six candidate spaces. The MDF, the device locations and the tray routes R01 to R20 stay where they are. Once the rooms are settled, reassign the drops and size the tray to TDS-04.
>
> Please send me by Friday noon:
>
> 1. The revised drawing, T-101_75CD.dxf, worked up from the 50% file, with the device tags, racks, tray, backbone, sheet schedules, notes and title block all brought up to date.
> 2. A full-size PDF plot of the sheet.
> 3. The updated cable schedule workbook, Cable_Schedule_75CD.xlsx. Please add one tab listing the room combinations you tested, with the longest drop and total cable for each, and a comparison of the 50% and 75% layouts. I expect Mr. Watkins to ask why we chose the rooms we did.
>
> Please date the issue March 16, 2026. I will check the set on Friday afternoon, and it goes to Mr. Watkins on Monday.
>
> Thank you,
>
> Bonnie Kelly
>
> Attachments: T-101_50CD.dxf, T-101_50CD.pdf, Cable_Schedule_50CD.xlsx, TDS-04_Cabling_and_Pathway_Standard.pdf, RE_26-014_telecom_spaces.eml
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
