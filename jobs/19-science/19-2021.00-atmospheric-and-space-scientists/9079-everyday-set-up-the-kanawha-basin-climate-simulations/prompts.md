# Prompts for: Set up the Kanawha Basin climate simulations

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
> Occupation: Atmospheric and Space Scientists. Investigate atmospheric phenomena and interpret meteorological data, gathered by surface and air stations, satellites, and radar to prepare reports and forecasts for public and other uses. Includes weather analysts and forecasters whose functions require the detailed knowledge of meteorology.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Conduct numerical simulations of climate conditions to understand and predict global or regional weather patterns."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop or use mathematical or computer models for weather forecasting.
> - Interpret data, reports, maps, photographs, or charts to predict long- or short-range weather conditions, using computer models and knowledge of climate theory, physics, and mathematics.
> - Conduct meteorological research into the processes or determinants of atmospheric phenomena, weather, or climate.
> - Formulate predictions by interpreting environmental data, such as meteorological, atmospheric, oceanic, paleoclimate, climate, or related information.
> - Prepare forecasts or briefings to meet the needs of industry, business, government, or other groups.
> - Gather data from sources such as surface or upper air stations, satellites, weather bureaus, or radar for use in meteorological reports or forecasts.
> - Develop computer programs to collect meteorological data or to present meteorological information.
> - Prepare weather reports or maps for analysis, distribution, or use in weather broadcasts, using computer graphics.
> - Prepare scientific atmospheric or climate reports, articles, or texts.
> - Analyze climate data sets, using techniques such as geophysical fluid dynamics, data assimilation, or numerical modeling.
> - Analyze historical climate information, such as precipitation or temperature records, to help predict future weather or climate trends.
> - Apply meteorological knowledge to issues such as global warming, pollution control, or ozone depletion.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Charleston, WV. When: September 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: formal.
> - Names for anyone who appears: Roger Miller, Alice Hussain, Betty Rodriguez, Debra Sullivan, Lars Adams, Victoria Hill, Wanda Burns, Janice Reynolds, Homer Hunter. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Atmospheric and Space Scientists. Investigate atmospheric phenomena and interpret meteorological data, gathered by surface and air stations, satellites, and radar to prepare reports and forecasts for public and other uses. Includes weather analysts and forecasters whose functions require the detailed knowledge of meteorology.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Roger Miller, Manager, Atmospheric Modeling  
> **To:** Atmospheric Modeling Group, production setup  
> **Date:** Monday, 14 September 2026, 8:52 AM  
> **Subject:** FW: 26-0417 Kanawha Basin downscaling: plan approved
>
> Good morning,
>
> Please see Victoria's message below. I would be grateful if you would prepare the production setup for these simulations, working from the approved plan and the pilot files. Please let me have the following by noon on Thursday, 17 September:
>
> 1. `namelist.wps`, covering the full period for both domains.
> 2. `namelist.input`, set for the first job of chain CTL-A.
> 3. The run schedule as an Excel workbook. It should contain the job-by-job segment schedule for all four chains with planned start and finish times, the domain geometry with the clearances achieved, and the estimates of run time, core-hours and storage against our allocation.
>
> Lars will run WPS from your file on Friday and will load both namelists as delivered, so they should be complete. Janice Reynolds will receive the workbook, and it should therefore be in a condition to send to her.
>
> Thank you,  
> Roger Miller  
> Coalsmouth Consulting Engineers, Inc., Charleston, WV
>
> ---
>
> **From:** Victoria Hill  
> **To:** Roger Miller  
> **Cc:** Debra Sullivan; Lars Adams  
> **Date:** Friday, 11 September 2026, 4:07 PM  
> **Subject:** 26-0417 Kanawha Basin downscaling: plan approved
>
> Roger,
>
> The New–Kanawha Flood Resilience District approved Revision 1 of the simulation plan this afternoon. We may proceed to production for both the control and the warmer-climate cases.
>
> Homer has confirmed our allocation on Gauley from Monday, 28 September. The District expects all model runs to be finished by Friday, 30 October, and Ms. Reynolds has asked to see the domains and the run schedule before the first job starts.
>
> The approved plan, Homer's notice, the subbasin extents and Debra's pilot files are attached.
>
> Regards,  
> Victoria Hill  
> Project Manager  
> vhill@coalsmouth-ce.com
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
