# Prompts for: Choose creek banks to stabilize this winter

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
> "Apply research findings to help minimize the environmental impacts of pollution, waterborne diseases, erosion, and sedimentation."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare reports or presentations describing research results, using illustrations, maps, appendices, and other information.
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
> - Compile and evaluate hydrologic information to prepare navigational charts and maps and to predict atmospheric conditions.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Houston, TX. When: August 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: friendly and a little scattered.
> - Names for anyone who appears: Ryan Jenkins, Pedro Owens, Keoni Burns, Christian Fox, Robert Turner, Christine Campbell, Vincent Jones, Harold Abernathy, Regina Mason. Email addresses use the employer's own invented domain.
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

> **From:** Christine Campbell <christine@loblollystreamworks.com>  
> **To:** Christian Fox <christian@loblollystreamworks.com>  
> **Date:** Thursday, August 13, 2026, 4:52 PM  
> **Subject:** Cutler Branch: which banks to fix for Aubrey Lakes
>
> Hi Christian,
>
> Hope the truck AC is fixed! I told Regina Mason at Aubrey Lakes we'd have their bank plan ready before the board votes on the 26th, and then I promptly got buried, so this one's yours.
>
> Short version: their lake keeps filling with sediment, and they have money this winter to stabilize some of the creek. We need to tell them which banks, what treatment goes on each, and how much sediment it keeps out of the lake. Ryan and Keoni finished the bank survey, and Vincent's bank-pin results are finally written up (TN-14), so please use our own rates and treatment results, not the Colorado curves.
>
> Two things to send back:
>
> 1. An Excel workbook with every surveyed bank: erosion ratings, retreat rate, tons per year, and the treatment you'd put on it. Then the package for this winter with costs against their budget, tons per year before and after, and the FY28 list in order. If a bank gets passed over for a reason other than money, say why right there on its row. Please leave the formulas live, Robert will want to poke at the prices.
>
> 2. A map, one 11 x 17 PDF, showing the banks by how much sediment they give off and which ones we're treating with what. It's for homeowners as much as the board, so keep it easy to read.
>
> My notes from the creek walk have the budget and the ground rules we agreed to. Oh, and Harold's question about how much of the lake sediment really comes from the banks is in there too. Put the answer in the workbook somewhere I can find it. Same for Pedro's footages.
>
> The base map is in the folder, along with the scoring form and Robert's prices. Wednesday the 19th would be great, that gives me a few days to read it before it goes to Regina.
>
> Thank you!!  
> Christine
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
