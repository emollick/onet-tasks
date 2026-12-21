# Prompts for: Issue the 18Z airport forecast set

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
> "Interpret data, reports, maps, photographs, or charts to predict long- or short-range weather conditions, using computer models and knowledge of climate theory, physics, and mathematics."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop or use mathematical or computer models for weather forecasting.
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
> - Research the impact of industrial projects or pollution on climate, air quality, or weather phenomena.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Nashville, TN. When: October 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: harried, written between meetings.
> - Names for anyone who appears: Omar Hart, Benjamin Petrov, Luz Wheeler, Chidi Jimenez, Tyler Rivera, Keith Day, Sophia Kennedy, Gabriel Nelson, Oscar Pena. Email addresses use the employer's own invented domain.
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

> **From:** Luz Wheeler <lwheeler@harpethairfreight.com>  
> **To:** Omar Hart <ohart@harpethairfreight.com>  
> **Cc:** Gabriel Nelson <gnelson@harpethairfreight.com>  
> **Date:** Wed, 14 Oct 2026 11:08 AM CDT  
> **Subject:** 18Z TAF set is yours today
>
> Omar,
>
> I'm stuck in budget meetings until about 2, so please take the 18Z set. All five stations (CKV, BNA, MQY, THA, CSV), valid 1418/1518, out by 1740Z. I won't be able to look at it first. It goes straight to dispatch.
>
> Then the forecast discussion by 1810Z, one page. That goes to Gabriel's dispatchers and to Tyler when he comes back on tonight.
>
> The front is the whole story. Tyler's 12Z set is attached with his turnover note. He used the 06Z HRRR for the timing and says himself it needs redoing. Please time it off the obs, then decide how much of the guidance you believe.
>
> Gabriel is already asking about Crossville. He has a Caravan due in there at 0430Z tonight and the same airplane going out at 1100Z. Tell him in the discussion what he'll be looking at for both.
>
> Everything was pulled just after 16Z:
>
> - obs and PIREPs
> - 15Z LAMP and 12Z MAV
> - 12Z HRRR hourly points (I had them add POF and CGI so you can see how it's doing upstream)
> - 12Z OHX sounding
> - chart pack
> - Chapter 6 of the manual, for format and the station notes
>
> What I need from you:
>
> 1. The TAF set as a .txt, named the way Chapter 6 says
> 2. The discussion as a Word doc
>
> Got to run, they're starting again.
>
> Luz
>
> Luz Wheeler  
> Manager, Meteorology  
> Harpeth Air Freight, Nashville
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
