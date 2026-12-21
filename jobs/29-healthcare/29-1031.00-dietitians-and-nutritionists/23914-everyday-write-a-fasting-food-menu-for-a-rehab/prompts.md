# Prompts for: Write a fasting-food menu for a rehab resident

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
> Occupation: Dietitians and Nutritionists. Plan and conduct food service or nutritional programs to assist in the promotion of health and control of disease. May supervise activities of a department providing quantity food services, counsel individuals, or conduct nutritional research.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Incorporate patient cultural, ethnic, or religious preferences and needs in the development of nutrition plans."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Evaluate laboratory tests in preparing nutrition recommendations.
> - Develop curriculum and prepare manuals, visual aids, course outlines, and other materials used in teaching.
> - Write research reports and other publications to document and communicate research findings.
> - Make recommendations regarding public policy, such as nutrition labeling, food fortification, or nutrition standards for school programs.
> - Purchase food in accordance with health and safety codes.
> - Develop policies for food service or nutritional programs to assist in health promotion and disease control.
> - Prepare and administer budgets for food, equipment, and supplies.
> - Plan and prepare grant proposals to request program funding.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Atlanta, GA. When: June 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: plain and specific.
> - Names for anyone who appears: Amanda Turner, Arthur Moore, Cheyenne Peters, Bonnie Moreno, Janice Carlson, Joan Crawford, Jean Williamson, Joshua Boyd, Brittany Davis. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Dietitians and Nutritionists. Plan and conduct food service or nutritional programs to assist in the promotion of health and control of disease. May supervise activities of a department providing quantity food services, counsel individuals, or conduct nutritional research.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Bonnie Moreno, Director of Clinical Nutrition <bmoreno@candlerridge.org>  
> **To:** Brittany Davis, RDN <bdavis@candlerridge.org>  
> **Date:** Tuesday, June 9, 2026, 1:42 PM  
> **Subject:** FW: 214B not eating, fasting
>
> Brittany,
>
> Please take this one. Jean did the admission assessment while she was covering, and the rest is yours. I need two things by 10:00 Thursday:
>
> 1. A 7-day individual menu for Mrs. T., Sunday June 14 through Saturday June 20, filled in on our individual menu form (Excel). All four tabs: week at a glance, daily detail with nutrient totals, tray card, special order. Three meals, a 2 pm snack and an HS snack every day.
> 2. The nutrition page of her care plan on form CP-06 (Word), one page, for the Thursday conference.
>
> The diet order stays CCHO, NAS. The menu has to be fasting food all week. Use house Week 2 items where they fit and fill in from the Ethiopian vendor and the made-to-order recipes. Arthur Moore's cooks have tested those recipes and can make them any day. He places the vendor order at noon Thursday from your special order tab, so give him whole packs.
>
> Her daughter will read the week at a glance to her, so write the dishes in plain words there.
>
> If you want any order changed, put it on the care plan under requests to provider. Janice Carlson will be at the conference.
>
> Bonnie
>
> ---------- Forwarded message ----------  
> **From:** Cheyenne Peters, Social Services  
> **To:** Bonnie Moreno  
> **Date:** Tuesday, June 9, 2026, 11:35 AM  
> **Subject:** 214B not eating, fasting
>
> Hi Bonnie,
>
> Mrs. T. in 214B is eating about a third of her trays. It isn't her appetite. She is keeping a church fast until July 11 and most of what we send has milk, egg or meat in it. I sat down with her and her daughter yesterday and filled out the preference form. It's attached with the chart printout.
>
> The daughter is coming to the care conference Thursday at 2:00 and would like to see a menu. Can someone write one?
>
> Thanks,  
> Cheyenne
>
> **Attachments:** Preference_Interview_40718.docx, Nutrition_Chart_40718.pdf, Cycle_Menu_Wk2_Jun14-20.xlsx, Food_Item_List.xlsx, Diet_Manual_Excerpt_2026.pdf, Individual_Menu_Form.xlsx, Care_Plan_Form_CP-06.docx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
