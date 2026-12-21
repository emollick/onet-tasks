# Prompts for: Write the beach recreation value technical report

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
> Occupation: Environmental Economists. Conduct economic analysis related to environmental protection and use of the natural environment, such as water, air, land, and renewable energy resources. Evaluate and quantify benefits, costs, incentives, and impacts of alternative options using economic principles and statistical techniques.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write technical documents or academic articles to communicate study results or economic forecasts."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Conduct research on economic and environmental topics, such as alternative fuel use, public and private land use, soil conservation, air and water pollution control, and endangered species protection.
> - Collect and analyze data to compare the environmental implications of economic policy or practice alternatives.
> - Assess the costs and benefits of various activities, policies, or regulations that affect the environment or natural resource stocks.
> - Develop programs or policy recommendations to achieve environmental goals in cost-effective ways.
> - Develop economic models, forecasts, or scenarios to predict future economic and environmental outcomes.
> - Conduct research to study the relationships among environmental problems and patterns of economic production and consumption.
> - Perform complex, dynamic, and integrated mathematical modeling of ecological, environmental, or economic systems.
> - Write social, legal, or economic impact statements to inform decision makers for natural resource policies, standards, or programs.
> - Develop programs or policy recommendations to promote sustainability and sustainable development.
> - Develop systems for collecting, analyzing, and interpreting environmental and economic data.
> - Write research proposals and grant applications to obtain private or public funding for environmental and economic studies.
> - Examine the exhaustibility of natural resources or the long-term costs of environmental rehabilitation.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Los Angeles, CA. When: March 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: friendly and a little scattered.
> - Names for anyone who appears: Peter Webb, Douglas Schmidt, Walter Nakamura, Jordan Green, Josiah Sullivan, Gary Taylor, Joyce Rogers, Vikram Kelly, Joseph Long. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Environmental Economists. Conduct economic analysis related to environmental protection and use of the natural environment, such as water, air, land, and renewable energy resources. Evaluate and quantify benefits, costs, incentives, and impacts of alternative options using economic principles and statistical techniques.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **#smb-beach-value** · Monday, March 9, 2026
>
> **Joyce Rogers** 9:12 AM  
> Morning Josiah! Hope the weekend was good. So, the beach report. Modeling is finished (hooray Vikram) and it's yours to write now 🎉
>
> **Joyce Rogers** 9:14 AM  
> It's the Task 5 technical report for the Shoreline Authority. I need the full draft in Word, on our template, ready for Douglas to do his senior review Monday the 16th. Goes to Walter at the Authority on the 20th.
>
> **Joyce Rogers** 9:15 AM  
> oh, and the TAC comment sheet goes back with it. Fill in the response column for all nine, a couple of sentences each is fine, and say which section covers it. Same Word file they sent.
>
> **Vikram Kelly** 9:21 AM  
> All numbers are in the v4 workbook. My notes have the equations, the scenario definitions and the limits. No need to re-run anything. Model 2 is the one we report; 3 is there to show who cares about postings.
>
> **Joyce Rogers** 9:24 AM  
> Yes! And please look at the scope before you start, it has the contents list and the page limit. Remember it's two audiences, Peter Webb will read every equation and the city people will read one page and the pictures.
>
> **Joyce Rogers** 9:26 AM  
> Bits for the cover: "Recreational Value of Santa Monica Bay Beaches", report no. CPE-24-0311-05, authors Kelly, Sullivan, Rogers, March 2026, DRAFT.
>
> **Joyce Rogers** 9:27 AM  
> Appendix A is yours. For Appendix B just put in a title page, production will bind the questionnaire behind it. It's in the folder in case you need the wording.
>
> **Vikram Kelly** 9:31 AM  
> Refs are in the .bib. Use the ones you need, not all of them
>
> **Joyce Rogers** 9:33 AM  
> So two Word files back to me: report + comment sheet. Thank you!! ☕
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
