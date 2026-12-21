# Prompts for: Draw the August lake boating chart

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
> Occupation: Hydrologists. Research the distribution, circulation, and physical properties of underground and surface waters; and study the form and intensity of precipitation and its rate of infiltration into the soil, movement through the earth, and return to the ocean and atmosphere.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Compile and evaluate hydrologic information to prepare navigational charts and maps and to predict atmospheric conditions."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare reports or presentations describing research results, using illustrations, maps, appendices, and other information.
> - Apply research findings to help minimize the environmental impacts of pollution, waterborne diseases, erosion, and sedimentation.
> - Conduct research and communicate information to promote the conservation and preservation of water resources.
> - Develop computer models for hydrologic predictions.
> - Study public water supply issues, including flood and drought risks, water quality, wastewater, and impacts on wetland habitats.
> - Evaluate research data in terms of its impact on issues such as soil and water conservation, flood control planning, and water supply forecasting.
> - Conduct short- and long-term climate assessments and study storm occurrences.
> - Study and analyze the physical aspects of the earth in terms of hydrological components, including atmosphere, hydrosphere, and interior structure.
> - Develop or modify methods for conducting hydrologic studies.
> - Prepare hydrogeologic evaluations of known or suspected hazardous waste sites and land treatment and feedlot facilities.
> - Evaluate data and provide recommendations regarding the feasibility of municipal projects, such as hydroelectric power plants, irrigation systems, flood warning systems, and waste treatment facilities.
> - Review applications for site plans and permits and recommend approval, denial, modification, or further investigative action.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: San Diego, CA. When: July 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: harried, written between meetings.
> - Names for anyone who appears: Joshua Dominguez, Monique Campbell, Andrea Perry, George Roberts, Lars Carpenter, Emeka Ward, Thuy Boudreaux, Duane Ellis, Tunde Knight. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Hydrologists. Research the distribution, circulation, and physical properties of underground and surface waters; and study the form and intensity of precipitation and its rate of infiltration into the soil, movement through the earth, and return to the ocean and atmosphere.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Monique Campbell, Water Resources (mcampbell@canadaserenawater.org)  
> **Sent:** Tuesday, July 21, 2026, 11:52 AM  
> **Subject:** FW: August boat chart for Arbolado
>
> Between meetings, so quick. Can you take this one? Need edition 2026-2 of the Arbolado boating chart, good August 1 through Labor Day, September 7. The lake drops a long way once the aqueduct turnout shuts on the 27th, and 2026-1 is only drawn to 672.
>
> Two things back to me by end of day Friday, please:
>
> 1. The chart, 11x17 PDF, ready to print. Andrea Perry sends it to the print shop Monday.
> 2. The buoy work list for the lake crew, Excel, with the daily level run on the second tab.
>
> Follow the conventions doc (Rev 3). George's new raw water plan is in the folder, use that and not the June one. This morning's lake level is in the log. 2026-1 is in there so you can see the look. A consultant drew it and we never got their GIS file, so you're starting from Emeka's survey points. It doesn't have to match line for line, just has to be as easy to read.
>
> Thanks, running.  
> Monique
>
> ---------- Forwarded message ----------  
> **From:** Joshua Dominguez, Lake Recreation (jdominguez@canadaserenawater.org)  
> **Sent:** Monday, July 20, 2026, 4:18 PM  
> **To:** Monique Campbell  
> **Subject:** August boat chart for Arbolado
>
> Monique,
>
> George says we could lose a lot of water before Labor Day. I need the new chart up at both ramps on August 1. Thuy and Duane have the work boat July 29 to 31 to set and move buoys, so they need the list before then. If something has to wait until later in August, put the date on it.
>
> People are already asking which ramps will be open Labor Day weekend. I'd like that right on the chart.
>
> Joshua
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
