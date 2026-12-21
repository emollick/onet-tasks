# Prompts for: Design three street pole banner concepts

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
> Occupation: Graphic Designers. Design or create graphics to meet specific commercial or promotional needs, such as packaging, displays, or logos. May use a variety of mediums to achieve artistic or decorative effects.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Create designs, concepts, and sample layouts, based on knowledge of layout principles and esthetic design concepts."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Key information into computer equipment to create layouts for client or supervisor.
> - Review final layouts and suggest improvements, as needed.
> - Determine size and arrangement of illustrative material and copy, and select style and size of type.
> - Develop graphics and layouts for product illustrations, company logos, and Web sites.
> - Use computer software to generate new images.
> - Prepare digital files for printing.
> - Research the target audience of projects.
> - Draw and print charts, graphs, illustrations, and other artwork, using computer.
> - Study illustrations and photographs to plan presentation of materials, products, or services.
> - Maintain archive of images, photos, or previous work products.
> - Prepare notes and instructions for workers who assemble and prepare final layouts for printing.
> - Research new software or design concepts.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Chicago, IL. When: March 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: harried, written between meetings.
> - Names for anyone who appears: Malia Huang, Willie Salazar, Liam Warren, Jordan Wang, Bruce Graham, Thomas Hayes, Donna Weber, Frances Carter, Kathryn Davis. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Graphic Designers. Design or create graphics to meet specific commercial or promotional needs, such as packaging, displays, or logos. May use a variety of mediums to achieve artistic or decorative effects.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **WO-26-0147**
>
> **Client:** Montrose West Merchants Association (MWMA)  
> **Item:** Pole banners, 30 x 84, round 1 concepts  
> **Entered by:** Kathryn Davis, Mon 3/16/26, 11:52 AM  
> **Assigned to:** Design  
> **Due:** Wed 3/18, 3:00 PM (client board votes Thu 3/19, 7 PM)
>
> Typing this between two site visits, sorry.
>
> MWMA is replacing their 2023 banners. Eight trades, 24 poles, theme is Made on Montrose. Donna's email has the copy and what each of her board members wants. They don't agree, so I need three concepts. Three real ideas please, not one idea in three colors.
>
> Show every concept on the same two banners, **Bread** and **Violins**, so they're comparing like with like. The other six get drawn after they pick, but whatever we show has to work for all eight words, so check it against the list before you fall in love with it.
>
> What I need is one PDF, 17 x 11 landscape, four pages:
>
> - **Pages 1 to 3:** one concept per page. Both banners flat at 1 in = 1 ft, plus one of them hanging on the pole (use our elevation file). Give each concept a short name and a few lines for the board: the idea, the typefaces, how it carries to the other six.
> - **Page 4:** all three concepts side by side on the pole, Bread banner, so they can vote off one sheet. Label them A, B, C.
>
> Draw the art properly. I don't want placeholder boxes or "illustration goes here." It should look like something they could say yes to. Willie's spec sheet has the sizes, and please stick to it, because I don't want to sell them something we can't hang.
>
> No print files yet. No prices on it either, I'm sending the quote separately.
>
> Name it `MWMA_banner_concepts_R1.pdf` and attach it here. I'll take it to the meeting as is.
>
> KD
>
> **Attached:** Weber email 3/13, MWMA banner list, spec sheet SS-3084-V, pole elevation, MWMA logos (color, white) and logo sheet, 2023 banner proof
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
