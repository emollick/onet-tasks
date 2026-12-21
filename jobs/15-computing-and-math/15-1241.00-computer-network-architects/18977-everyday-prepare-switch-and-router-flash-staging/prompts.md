# Prompts for: Prepare switch and router flash staging files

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
> "Maintain networks by performing activities such as file addition, deletion, or backup."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop disaster recovery plans.
> - Develop or recommend network security measures, such as firewalls, network security audits, or automated security probes.
> - Monitor and analyze network performance and reports on data input or output to detect problems, identify inefficient use of computer resources, or perform capacity planning.
> - Develop network-related documentation.
> - Develop and write procedures for installation, use, or troubleshooting of communications hardware or software.
> - Develop conceptual, logical, or physical network designs.
> - Evaluate network designs to determine whether customer requirements are met efficiently and effectively.
> - Develop plans or budgets for network equipment replacement.
> - Determine specific network hardware or software requirements, such as platforms, interfaces, bandwidths, or routine schemas.
> - Prepare detailed network specifications, including diagrams, charts, equipment configurations, or recommended technologies.
> - Estimate time and materials needed to complete projects.
> - Develop procedures to track, project, or report network availability, reliability, capacity, or utilization.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Tulsa, OK. When: December 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: plain and specific.
> - Names for anyone who appears: Kevin Collins, Teresa Romero, Adaeze Cole, Harold Nelson, Lars Walsh, Jacob Robertson, Keoni Greene, Aaron Watkins, Nathan Sullivan. Email addresses use the employer's own invented domain.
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

> **From:** Teresa Romero <tromero@redforkexchanger.com>  
> **To:** Aaron Watkins <awatkins@redforkexchanger.com>  
> **Cc:** Keoni Greene <kgreene@redforkexchanger.com>  
> **Date:** Thursday, December 10, 2026, 11:20 AM  
> **Subject:** Command files for Tuesday's staging night (CHG-1187)
>
> Aaron,
>
> Tuesday night, December 15, is the Q4 staging night. Keoni starts at 10 PM, after second shift ends at Sapulpa. I need you to prepare the command files he will run on our 12 in-service switches and routers: back up each one, clear the old files off flash, and load the new image. The upgrades themselves are in January under a separate change.
>
> Keoni captured the flash on every device this morning and pulled a listing of the file server. Those are attached with the device list, Lars's approved images list, and the housekeeping standard. Follow the standard for what stays, what goes and what gets copied off first.
>
> Please send me two things by noon Monday:
>
> 1. A zip with one command file per device (.txt), ready for Keoni to run as is.
> 2. An Excel workbook to attach to the change. One sheet lists the files on each flash, with size, what we are doing with each, and why. Stack members are listed separately. A second sheet shows, for each flash, free space now, space cleared, size of the new image, free space after, and whether that meets the standard.
>
> I will go through the workbook before I approve the change, so I should be able to find any file you are deleting and see the reason. The contents of the system folders don't need listing beyond what Keoni captured.
>
> Attached:
> - flash_capture_TUL, _SAP and _CAT (.txt)
> - tul-files02_listing_2026-12-10.txt
> - network_device_list.xlsx
> - approved_images_2026Q4.xlsx
> - NET-STD-07_Flash_Housekeeping_rev4.docx
>
> Thanks,  
> Teresa
>
> Teresa Romero  
> IT Infrastructure Manager  
> Red Fork Exchanger Company, Tulsa, OK
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
