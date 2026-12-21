# Prompts for: Map rootworm insecticide zones for planting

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
> Occupation: Precision Agriculture Technicians. Apply geospatial technologies, including geographic information systems (GIS) and Global Positioning System (GPS), to agricultural production or management activities, such as pest scouting, site-specific pesticide application, yield mapping, or variable-rate irrigation. May use computers to develop or analyze maps or remote sensing images to compare physical topography with data on soils, fertilizer, pests, or weather.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Identify areas in need of pesticide treatment by analyzing geospatial data to determine insect movement and damage patterns."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Document and maintain records of precision agriculture information.
> - Use geospatial technology to develop soil sampling grids or identify sampling sites for testing characteristics such as nitrogen, phosphorus, or potassium content, pH, or micronutrients.
> - Divide agricultural fields into georeferenced zones, based on soil characteristics and production potentials.
> - Create, layer, and analyze maps showing precision agricultural data, such as crop yields, soil characteristics, input applications, terrain, drainage patterns, or field management history.
> - Compare crop yield maps with maps of soil test data, chemical application patterns, or other information to develop site-specific crop management plans.
> - Analyze geospatial data to determine agricultural implications of factors such as soil quality, terrain, field productivity, fertilizers, or weather conditions.
> - Identify spatial coordinates, using remote sensing and Global Positioning System (GPS) data.
> - Analyze data from harvester monitors to develop yield maps.
> - Draw or read maps, such as soil, contour, or plat maps.
> - Recommend best crop varieties or seeding rates for specific field areas, based on analysis of geospatial data.
> - Prepare reports in graphical or tabular form, summarizing field productivity or profitability.
> - Analyze remote sensing imagery to identify relationships between soil quality, crop canopy densities, light reflectance, and weather history.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Burlington, VT. When: March 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: exacting.
> - Names for anyone who appears: Marcus Romero, Pedro Salazar, Scott Rahman, Ann Henry, Stephanie Owens, Ruth Dixon, Nadia Whitfield, Walter Hall, Eric Baker. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Precision Agriculture Technicians. Apply geospatial technologies, including geographic information systems (GIS) and Global Positioning System (GPS), to agricultural production or management activities, such as pest scouting, site-specific pesticide application, yield mapping, or variable-rate irrigation. May use computers to develop or analyze maps or remote sensing images to compare physical topography with data on soils, fertilizer, pests, or weather.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **SPLIT ROCK MILK PRODUCERS COOPERATIVE**  
> Agronomy Services, Burlington, Vermont
>
> **MEMO**
>
> **To:** Stephanie Owens, Precision Agriculture Technician  
> **From:** Ruth Dixon, Manager, Agronomy Services  
> **Copy:** Pedro Salazar, Eric Baker  
> **Date:** Monday, March 9, 2026  
> **Subject:** Hall Farm (SR-0417), rootworm insecticide zones for 2026 planting
>
> Walter Hall has approved at-plant rootworm insecticide on his Panton ground, but only where last year's beetles and root damage call for it. Work out where that is and prepare the planter prescription. Follow AS-14, Rev. 4 to the letter. If a field gets nothing, I want the reason on paper.
>
> Hand over two files.
>
> 1. **Hall_CRW_2026_maps.pdf**, landscape letter, in this order:
>    - A whole-farm page for Pedro showing beetles per trap per day at each trap in weeks 1, 3 and 5, with the lodged areas. State in two or three sentences where the beetles built up, which way they moved and what drew them. He will place the 2026 traps from this page.
>    - A treatment table covering all eight fields: treat or not, the reason, field acres, treated acres and pounds of product. Put the farm total and the bag order at the bottom. Walter gets this page, so write it for him.
>    - One field sheet for each treated field, as AS-14 section 9 requires. Eric carries these in the cab.
>
> 2. **Hall_CRW_2026_Rx.zip**, the prescription shapefiles as AS-14 section 8 requires.
>
> Acres and pounds must agree between the sheets, the table and the shapefiles. Show both to one decimal in the PDF.
>
> Both files are due to me by noon on Thursday, March 19. The product order goes in the next morning.
>
> Attached:
> - AS-14_Rootworm_zoning_standard.pdf
> - Hall_CRW_scouting_2025.xlsx (Nadia Whitfield's traps and root digs)
> - Hall_crop_plan_2026.xlsx
> - Hall_GIS_layers.zip (boundaries, Marcus Romero's August flight, water, roads)
>
> R. Dixon
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
