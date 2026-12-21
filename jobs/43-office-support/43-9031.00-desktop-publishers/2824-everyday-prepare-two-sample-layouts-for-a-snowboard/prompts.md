# Prompts for: Prepare two sample layouts for a snowboard guide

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
> Occupation: Desktop Publishers. Format typescript and graphic elements using computer software to produce publication-ready material.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare sample layouts for approval, using computer software."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Operate desktop publishing software and equipment to design, lay out, and produce camera-ready copy.
> - Position text and art elements from a variety of databases in a visually appealing way to design print or web pages, using knowledge of type styles and size and layout patterns.
> - Check preliminary and final proofs for errors and make necessary corrections.
> - View monitors for visual representation of work in progress and for instructions and feedback throughout process, making modifications as necessary.
> - Enter text into computer keyboard and select the size and style of type, column width, and appropriate spacing for printed materials.
> - Import text and art elements, such as electronic clip art or electronic files from photographs that have been scanned or produced with a digital camera, using computer software.
> - Study layout or other design instructions to determine work to be done and sequence of operations.
> - Select number of colors and determine color separations.
> - Convert various types of files for printing or for the Internet, using computer software.
> - Edit graphics and photos, using pixel or bitmap editing, airbrushing, masking, or image retouching.
> - Enter data, such as coordinates of images and color specifications, into system to retouch and make color corrections.
> - Create special effects such as vignettes, mosaics, and image combining, and add elements such as sound and animation to electronic publications.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Burlington, VT. When: March 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: plain and specific.
> - Names for anyone who appears: Virginia Boudreaux, Emeka Ivanova, Monique Bennett, Ravi Medina, Maria Larson, Vikram Stewart, Ebony Singh, Roy Olson, Rosemary Nunez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Desktop Publishers. Format typescript and graphic elements using computer software to produce publication-ready material.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **MEMO**
>
> **To:** Monique Bennett, Desktop Publishing  
> **From:** Virginia Boudreaux, Publications Production  
> **Date:** Monday, March 16, 2026  
> **Re:** PG27-118, sample layouts for the W27 Product Guide
>
> The Product Guide drops to 7 × 9 this year, so last year's pages won't carry over. Before we build 96 pages I need a layout approved. Please prepare two options, each showing the same two spreads:
>
> - Pages 22–23, the Frost Heave feature. This is the lightest kind of spread we have.
> - Pages 24–25, Class Four, Cordwood, Sugarhouse and Switchyard. This is the fullest.
>
> **Option A:** each board is a self-contained block, with its own size table right beside it. Vikram wants this one.
>
> **Option B:** the boards run together as a lineup, and all the sizes on the spread go in one shared table. Roy's dealers say they flip back and forth to compare sizes, and he wants to see this fixed.
>
> On 22–23 there is only one board, so the table is the same in both. Carry each option's look through to that spread anyway. I want two layouts that look clearly different, not one layout with the table moved, and each has to be good enough that we could run it.
>
> Rosemary Nunez, Vikram Stewart and Roy Olson will choose on Thursday, March 19. I'll print the PDFs at 100 percent on 13 × 19 and they'll mark up and sign the prints, so each spread needs the sign-off slug.
>
> Please send me two PDFs, one per option, by noon Wednesday, March 18. This is round 1. Keep your working files; I'll ask for them once one is picked.
>
> In the folder:
>
> - Format and comp standards (what is fixed and what is open to you)
> - Copy deck v4, final
> - Board line sheet rev 6, for prices, specs and sizes
> - Art package from Ravi Medina (boards, profile diagrams, logo, contour pattern, fonts) and a contact sheet for it
>
> There is no action photography yet. Don't leave holes for it.
>
> Virginia  
> vboudreaux@lonerockboards.com
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
