# Prompts for: Answer an HOA's wetland complaint letter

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
> Occupation: Conservation Scientists. Manage, improve, and protect natural resources to maximize their use without damaging the environment. May conduct soil surveys and develop plans to eliminate soil erosion or to protect rangelands. May instruct farmers, agricultural production managers, or ranchers in best ways to use crop rotation, contour plowing, or terracing to conserve soil and water; in the number and kind of livestock and forage plants best suited to particular ranges; and in range and farm improvements, such as fencing and reservoirs for stock watering.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Respond to complaints or questions on wetland jurisdiction, providing information or clarification."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Plan soil management or conservation practices, such as crop rotation, reforestation, permanent vegetation, contour plowing, or terracing, to maintain soil or conserve water.
> - Compute design specifications for implementation of conservation practices, using survey or field information, technical guides or engineering manuals.
> - Gather information from geographic information systems (GIS) databases or applications to formulate land use recommendations.
> - Compute cost estimates of different conservation practices, based on needs of land users, maintenance requirements, or life expectancy of practices.
> - Enter local soil, water, or other environmental data into adaptive or Web-based decision tools to identify appropriate analyses or techniques.
> - Analyze results of investigations to determine measures needed to maintain or restore proper soil management.
> - Compile or interpret biodata to determine extent or type of wetlands or to aid in program formulation.
> - Review or approve amendments to comprehensive local water plans or conservation district plans.
> - Review proposed wetland restoration easements or provide technical recommendations.
> - Develop soil maps.
> - Identify or recommend integrated weed and pest management (IPM) strategies, such as resistant plants, cultural or behavioral controls, soil amendments, insects, natural enemies, barriers, or pesticides.
> - Review annual reports of counties, conservation districts, or watershed management organizations, certifying compliance with mandated reporting requirements.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Phoenix, AZ. When: December 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: friendly and a little scattered.
> - Names for anyone who appears: Eric Miller, Alice Meyer, Katherine Vega, Susan Powell, Bryan Peters, Alejandra Wagner, Rebecca Wong, Helen Elliott, Jack Rahman. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Conservation Scientists. Manage, improve, and protect natural resources to maximize their use without damaging the environment. May conduct soil surveys and develop plans to eliminate soil erosion or to protect rangelands. May instruct farmers, agricultural production managers, or ranchers in best ways to use crop rotation, contour plowing, or terracing to conserve soil and water; in the number and kind of livestock and forage plants best suited to particular ranges; and in range and farm improvements, such as fencing and reservoirs for stock watering.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **#drain-7** (Thursday, December 10, 2026)
>
> **Susan Powell** 9:12 AM  
> Morning! So Katherine Vega, the Heron Landing HOA president, wrote in Tuesday night about the Drain 7 cleanout. She thinks we dug up a federal wetland with no permit. Copied Helen on the board too, naturally
>
> **Susan Powell** 9:14 AM  
> Can you write our reply? It goes out under my name, so on our letterhead, Word file, ready for me to sign. She asks a whole string of things. Please answer every one, and where she's right just say so
>
> **Eric Miller** 9:20 AM  
> daily log is in the folder, grade shots too. fyi the piles are gone, hauled everything yesterday
>
> **Susan Powell** 9:23 AM  
> Thank you Eric!! Both 2024 Corps letters are in there too, and Alice's map. Fine to send Katherine all three, list them as enclosures
>
> **Susan Powell** 9:27 AM  
> Two pages max for the letter. She's not a wetlands person and neither is Helen. Then one more page behind it, same file: a table she can hold up at her HOA meeting. Each piece of Drain 7, is it federal or not and why, what we did there this time, permit needed or not
>
> **Rebecca Wong** 9:31 AM  
> I checked the ADEQ protected surface waters list last week. Basin 7 and upper drain 7 aren't on it. The Salt below the outfall is
>
> **Susan Powell** 9:38 AM  
> Oh and the notices! Alice found our mailing list was from 2023, so most of Egret Lane never got one. That's on us, please say sorry. The list is fixed now and they'll get one 30 days ahead next time
>
> **Susan Powell** 9:41 AM  
> Date it Monday the 14th, Alice will email it to her that morning so she has it before Wednesday's board meeting. If I could have it by end of day tomorrow that'd be great. Ok running to the dentist 🦷
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
