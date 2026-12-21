# Prompts for: Analyze cost-effectiveness of Talcott sewer I/I repairs

[Back to the assignment](README.md) · [all prompts of the study](../../../prompts/README.md)

Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.

## 1. The AI that wrote the assignment

System prompt:

> You write work assignments that are just like the real work of an occupation. You know how work in each occupation is really done: what people are handed, what they hand back, and what an ordinary week of it looks like. You build each assignment as a small folder of files.
>
> You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **The task**
>
> Occupation: Hydrologic Technicians. Collect and organize data concerning the distribution and circulation of ground and surface water, and data on its physical, chemical, and biological properties. Measure and report on flow rates and ground water levels, maintain field equipment, collect water samples, install and collect sampling equipment, and process samples for shipment to testing laboratories. May collect data on behalf of hydrologists, engineers, developers, government agencies, or agriculture.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Estimate the costs and benefits of municipal projects, such as hydroelectric power plants, irrigation systems, and wastewater treatment facilities."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze ecological data about the impact of pollution, erosion, floods, and other environmental problems on bodies of water.
> - Assist in designing programs to ensure the proper sealing of abandoned wells.
> - Develop computer models for hydrologic predictions.
> - Locate and deliver information or data as requested by customers, such as contractors, government entities, and members of the public.
> - Perform quality control checks on data to be used by hydrologists.
> - Provide real time data to emergency management and weather service personnel during flood events.
> - Write groundwater contamination reports on known, suspected, or potential hazardous waste sites.
> - Write materials for research publications, such as maps, tables, and reports, to disseminate findings.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Hartford, CT. When: October 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: plain and specific.
> - Names for anyone who appears: Patricia Perry, Kevin Freeman, Jerry Bailey, Logan Contreras, Latoya Berry, Yuki Huang, Samuel Carr, Tiffany Hicks, Douglas Ortiz. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Hydrologic Technicians. Collect and organize data concerning the distribution and circulation of ground and surface water, and data on its physical, chemical, and biological properties. Measure and report on flow rates and ground water levels, maintain field equipment, collect water samples, install and collect sampling equipment, and process samples for shipment to testing laboratories. May collect data on behalf of hydrologists, engineers, developers, government agencies, or agriculture.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Douglas Ortiz <dortiz@keneywebbwater.com>  
> **To:** Tiffany Hicks <thicks@keneywebbwater.com>  
> **Cc:** Jerry Bailey <jbailey@keneywebbwater.com>  
> **Date:** Tuesday, October 20, 2026, 8:47 AM  
> **Subject:** FW: I/I repairs for the November WPCA meeting
>
> Tiffany,
>
> Please do the cost-effectiveness analysis for Talcott, Subareas 3, 7 and 9. The meter record closed September 30 and the Nod Brook rate is adopted, so everything is in hand.
>
> I need two things by Thursday, October 29:
>
> 1. The analysis as an Excel workbook, with Tables 1 to 4 from TM-2 and the calculations behind them. Keep the formulas live, because Patricia's office will change rates later.
> 2. The one-page summary Patricia asks for below, as a PDF.
>
> Follow TM-2 for the method. It is the version she signed off on.
>
> Files attached:
> - TM-2_Basis_of_CE_Analysis.docx
> - Flow_Isolation_Log_Apr2026.xlsx (Logan and Yuki)
> - Meter_Night_Flows_WY2026.csv
> - SSES_Findings_2026.xlsx (Kevin's CCTV review, smoke and dye results)
> - Sewer_Map_SA_3_7_9.pdf
> - Unit_Costs_Sept2026.xlsx (Jerry)
> - NodBrook_FY28_Rate_Notice.pdf
> - Mill_St_PS_Power_FY26.xlsx
>
> Doug
>
> ---------- Forwarded message ----------  
> **From:** Patricia Perry <pperry@talcottwpca.org>  
> **Date:** Monday, October 19, 2026, 3:12 PM  
> **Subject:** I/I repairs for the November WPCA meeting
>
> Doug,
>
> The WPCA meets November 17 and will decide which sewer repairs go in the FY2028 capital plan. The draft plan carries \$325,000 for this work.
>
> For the packet I need one page the members can read in a few minutes: what the full recommended program costs, what it saves, and how that splits among the three subareas. Show how far down the ranked list \$325,000 gets us, taking repairs strictly in order, and what is left for a later year. Please also list the close calls, and tell us how many of the recommended fixes are on private property, since we will need owners' consent for those.
>
> Patricia Perry  
> Superintendent, Town of Talcott WPCA
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
