# Prompts for: Revise the luncheon film script to Draft 3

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
> Occupation: Writers and Authors. Originate and prepare written material, such as scripts, stories, advertisements, and other material.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Revise written material to meet personal standards and to satisfy needs of clients, publishers, directors, or producers."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Write fiction or nonfiction prose, such as short stories, novels, biographies, articles, descriptive or critical analyses, and essays.
> - Edit or rewrite existing written material as necessary, and submit written material for approval by supervisor, editor, or publisher.
> - Vary language and tone of messages based on product and medium.
> - Write articles, bulletins, sales letters, speeches, and other related informative, marketing and promotional material.
> - Write advertising material for use by publication, broadcast, or internet media to promote the sale of goods and services.
> - Write to customers in their terms and on their level so that the script, story, or advertisement message is more readily received.
> - Prepare works in appropriate format for publication, and send them to publishers or producers.
> - Plan project arrangements or outlines, and organize material accordingly.
> - Follow appropriate procedures to get copyrights for completed work.
> - Review advertising trends, consumer surveys, and other data regarding marketing of goods and services to determine the best way to promote products.
> - Invent names for products and write the slogans that appear on packaging, brochures and other promotional material.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Atlanta, GA. When: September 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: harried, written between meetings.
> - Names for anyone who appears: Laura Robertson, Minh Porter, Katherine Adams, Nancy Stephens, Maxine Rice, Mei Vega, Robert Bishop, Justin Pena, Gloria Esposito. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Writers and Authors. Originate and prepare written material, such as scripts, stories, advertisements, and other material.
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
> **TO:** Laura Robertson, Senior Writer, Creative Services  
> **FROM:** Nancy Stephens, Senior Producer  
> **DATE:** Monday, September 14, 2026  
> **RE:** Second Shift, Draft 3 by end of day Wednesday
>
> Laura,
>
> Typing this between the budget meeting and the other budget meeting, so forgive the shape of it.
>
> Everyone's notes on your Draft 2 of the luncheon film are in. They're good notes, and they add up to a real rewrite. Two big things. The luncheon committee cut our slot from eight minutes to six. And Gloria read the script and asked us to take out the car and the apartment, so the opening goes, and you'll need another way in.
>
> I've put all the notes in one sheet. Last column is me and it's final, so if two people want different things, go with that. "Your call" means it's your call.
>
> Please write me Draft 3: the complete script, start to finish, in our usual two-column format with times, as a Word file. It goes straight to Katherine and Gloria to read, then Katherine does her pickup on the 22nd, we record the narrator on the 24th and Justin cuts to it. So it has to be something he can cut from and they can read cold. Reorder anything you like. You're not stuck with the bites in Draft 2, there's much better stuff in the transcripts.
>
> Attached: Draft 2, the notes, Maxine's email with Gloria's message, the interview transcripts, Justin's shot log (with the September 3 shoot added), Robert's new fact sheet, and the format and standards sheet.
>
> The luncheon is Thursday, October 15. 900 people, and Gloria's at table one with her son. I'd like her to love it.
>
> Just the script, no cover memo. Thank you. Running.
>
> Nancy
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
