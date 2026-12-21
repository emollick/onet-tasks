# Prompts for: Assign routes for the evening departure bank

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
> Occupation: Air Traffic Controllers. Control air traffic on and within vicinity of airport, and movement of air traffic between altitude sectors and control centers, according to established procedures and policies. Authorize, regulate, and control commercial airline flights according to government or company regulations to expedite and ensure flight safety.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Analyze factors such as weather reports, fuel requirements, or maps to determine air routes."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Organize flight plans or traffic management plans to prepare for planes about to enter assigned airspace.
> - Compile information about flights from flight plans, pilot reports, radar, or observations.
> - Relay air traffic information, such as courses, altitudes, or expected arrival times, to control centers.
> - Complete daily activity reports and keep records of messages from aircraft.
> - Review records or reports for clarity and completeness and maintain records or reports, as required under federal law.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Pittsburgh, PA. When: September 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: formal.
> - Names for anyone who appears: Diana Carpenter, Graciela Robinson, Andrea Henderson, Aaron Smith, Samantha Dubois, Wanda Young, Gary Vargas, Frank Gonzales, Darnell Warren. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Air Traffic Controllers. Control air traffic on and within vicinity of airport, and movement of air traffic between altitude sectors and control centers, according to established procedures and policies. Authorize, regulate, and control commercial airline flights according to government or company regulations to expedite and ensure flight safety.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **MONONGAHELA AIR CARGO, INC. | OCC SERVICE DESK**
>
> **Work order:** OCC-26-09173  
> **Opened:** Thu 17 Sep 2026, 1400 EDT (1800Z)  
> **Requested by:** Diana Carpenter, Manager, Evening Dispatch (d.carpenter@monongahelaaircargo.com)  
> **Assigned to:** Air Traffic Desk  
> **Required by:** Thu 17 Sep 2026, 1800 EDT (2200Z)  
> **Subject:** Route plan, PIT evening outbound bank, 17 September
>
> Please prepare the bank route plan for the twelve departures from Pittsburgh tonight, takeoff times 0005Z to 0130Z.
>
> Meteorology expects a line of storms across Ohio and Indiana during the bank, with further activity in Virginia and on the Georgia coast. ATCSCC has issued route advisories that cover some of our flights. Dispatch requires one assigned route for each flight, with release fuel and a weight check, before the releases are built. Where a flight cannot carry its planned payload on the assigned route, please state the reduction so that Aaron Smith in Load Control can act on it.
>
> Please plan to Chapter 7 of the Operations Control Manual (attached). Section 7.5 lists what the plan must contain. The candidate routes are in this afternoon's flight planning system run.
>
> **Deliverables**
>
> 1. Bank route plan, Excel workbook (.xlsx), with the route plan, candidate review, and fuel and weight sheets.
> 2. Bank chart, one landscape page (.pdf), for posting at the dispatch desks.
>
> **Attachments**
>
> - MHC_PIT_evening_bank_17SEP2026.xlsx
> - FPS_candidate_routes_260917-0418.xlsx
> - MET_convective_outlook_26-260-B.pdf
> - MET_convective_outlook_26-260-B.geojson
> - ATCSCC_advisories_17SEP2026.txt
> - TAF_NOTAM_SUA_packet_17SEP2026.txt
> - OCM_Ch7_Bank_Route_Planning_Rev12.pdf
> - chart_base_map.geojson
>
> The eight dispatchers on the evening shift will work directly from the plan. Thank you.
>
> D. Carpenter
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
