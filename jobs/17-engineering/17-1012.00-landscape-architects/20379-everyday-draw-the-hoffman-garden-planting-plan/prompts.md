# Prompts for: Draw the Hoffman garden planting plan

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
> Occupation: Landscape Architects. Plan and design land areas for projects such as parks and other recreational facilities, airports, highways, hospitals, schools, land subdivisions, and commercial, industrial, and residential sites.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop planting plans to help clients garden productively or to achieve particular aesthetic effects."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze data on conditions such as site location, drainage, or structure location for environmental reports or landscaping plans.
> - Prepare site plans, specifications, or cost estimates for land development.
> - Integrate existing land features or landscaping into designs.
> - Prepare graphic representations or drawings of proposed plans or designs.
> - Create landscapes that minimize water consumption such as by incorporating drought-resistant grasses or indigenous plants.
> - Develop marketing materials, proposals, or presentations to generate new work opportunities.
> - Prepare conceptual drawings, graphics, or other visual representations of land areas to show predicted growth or development of land areas over time.
> - Identify and select appropriate sustainable materials for use in landscape designs, such as recycled wood or recycled concrete boards for structural elements or recycled tires for playground bedding.
> - Research latest products, technology, or design trends to stay current in the field.
> - Design and integrate rainwater harvesting or gray and reclaimed water systems to conserve water into building or land designs.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Columbia, SC. When: February 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: formal.
> - Names for anyone who appears: Homer Guerrero, Donald Patterson, Alexander Little, Cheryl Huang, Frances Stephens, Brandon Burns, Frank Whitfield, Joyce Berry, Regina Hoffman. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Landscape Architects. Plan and design land areas for projects such as parks and other recreational facilities, airports, highways, hospitals, schools, land subdivisions, and commercial, industrial, and residential sites.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Cheryl Huang, Director of Design <chuang@quininehillgardens.com>  
> **To:** Brandon Burns, Landscape Architect <bburns@quininehillgardens.com>  
> **Date:** Tuesday, 17 February 2026, 8:42 AM  
> **Subject:** 26-014 Hoffman Residence: planting plan for the rear garden
>
> Dear Mr. Burns,
>
> Please prepare the planting plan for Dr. Regina Hoffman's rear garden in Forest Acres. Ms. Stephens, Mr. Patterson and I visited on 10 February. The beds are cut and empty, and I should like you to take the planting from here.
>
> Dr. Hoffman wants a white and blue garden to enjoy from her terrace in the evening, with something in flower in every month of the year. Ms. Stephens's consultation record sets out her wishes bed by bed, and her plant allowance of \$4,500.
>
> I need two items:
>
> 1. The planting plan, sheet L-201, as a PDF at 24 x 36 inches. It should cover all five beds (1, 2, 3A, 3B and 4) on the one sheet, with the plant schedule and our standard notes. Please also include a small month-by-month flowering chart, as Dr. Hoffman will certainly ask about it.
> 2. The plant pull list, completed on the nursery's Excel form, so that Mr. Guerrero can place the stock on hold.
>
> Please choose only from Mr. Guerrero's availability list of 16 February. Mr. Little's crew will install in the week of 23 March and will set out directly from your sheet. Our planting plan standards are attached, together with the site base in DXF and PDF and the soil report.
>
> I shall present the plan to Dr. Hoffman on Friday, 27 February at 10:00 a.m. Kindly let me have both files by noon on Wednesday, 25 February.
>
> Yours sincerely,
>
> Cheryl Huang  
> Director of Design  
> Quinine Hill Nursery & Gardens
>
> Attachments:
> - 26-014_Hoffman_ConsultationRecord.docx
> - 26-014_Hoffman_SiteBase.dxf
> - 26-014_Hoffman_SiteBase_L-101.pdf
> - 26-014_SoilReport_BR-26-00381.pdf
> - QHN_Availability_2026-02-16.xlsx
> - QHN_PlantingPlanStandards.pdf
> - QHN_PullList_Form.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
